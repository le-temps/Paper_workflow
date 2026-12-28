"""Recompute paired means or rates from local CSVs without rounding intermediate values."""
import argparse
import csv
from decimal import Decimal
from fractions import Fraction
from hashlib import sha256
from io import StringIO
from pathlib import Path
import re
import sys


def require(ok, message):
    if not ok:
        raise ValueError(message)


def rows(path, needed, optional=()):
    raw = path.read_bytes()
    print(f"{path.name}  SHA-256 {sha256(raw).hexdigest()}")
    reader = csv.reader(StringIO(raw.decode("utf-8-sig"), newline=""), strict=True)
    header = next(reader, [])
    names = set(header)
    required = set(needed.split(","))
    require(len(names) == len(header) and required <= names <= required.union(optional),
            f"需要列 {needed}，可选列 {','.join(optional) or '无'}")
    count = 0
    for cells in reader:
        where = f"{path.name} 行 {reader.line_num}"
        require(len(cells) == len(header), f"{where} 列数错误或空行")
        require(all(c.isprintable() for c in cells), f"{where} 含控制字符")
        count += 1
        yield where, dict(zip(header, (c.strip() for c in cells)))
    require(count, f"{path.name} 无记录")


def number(text, where):
    require(len(text) <= 80 and re.fullmatch(
        r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]{1,3})?", text),
        f"{where} 数值缺失或格式错误")
    decimal = Decimal(text)
    require(abs(decimal.as_tuple().exponent) <= 100, f"{where} 数值超出本工具精度范围")
    return Fraction(decimal)


def display(value, digits, rounding):
    if value is None:
        return "NA"
    scaled = abs(value) * 10 ** digits
    integer, remainder = divmod(scaled.numerator, scaled.denominator)
    tie = remainder * 2 == scaled.denominator
    if remainder * 2 > scaled.denominator or (tie and (rounding == "half-up" or integer % 2)):
        integer += 1
    sign = "-" if value < 0 and integer else ""
    parts = str(integer).zfill(digits + 1)
    return sign + (parts[:-digits] + "." + parts[-digits:] if digits else parts)


def summary(n, baseline, current):
    change = current - baseline
    return {"n": Fraction(n), "baseline": baseline, "current": current,
            "change": change, "distance": abs(change),
            "relative": 100 * change / baseline if baseline > 0 else None}


def aggregate(path, scale):
    ids = set()
    groups = {}
    for where, item in rows(path, "id,group,baseline,current", ("n",)):
        key, group = item["id"], item["group"]
        require(key and key not in ids, f"{where} 编号缺失或重复")
        require(group, f"{where} 分组缺失")
        ids.add(key)
        require(scale != "events" or "n" in item, "events 需要每行提供分母 n")
        size = item.get("n", "1")
        require(re.fullmatch(r"[0-9]{1,18}", size) and int(size) > 0,
                f"{where} n 必须为正整数")
        n = int(size)
        record = groups.setdefault(group, [0, Fraction(0), Fraction(0)])
        record[0] += n
        for i, field in enumerate(("baseline", "current"), 1):
            value = number(item[field], f"{where} {field}")
            if scale != "value":
                maximum = {"events": n, "proportion": 1, "percent": 100}[scale]
                require(0 <= value <= maximum, f"{where} {field} 超出量纲范围")
                if scale == "events":
                    require(value.denominator == 1, f"{where} 事件数必须为整数")
                value = 100 * value / maximum
            record[i] += n * value
    total = sum(n for n, _, _ in groups.values())
    out = {("group", key): summary(n, a / n, b / n) for key, (n, a, b) in groups.items()}
    pooled = [sum(x[i] for x in groups.values()) / total for i in (1, 2)]
    equal = [sum(x[i] / x[0] for x in groups.values()) / len(groups) for i in (1, 2)]
    out["pooled", ""] = summary(total, *pooled)
    out["equal", ""] = summary(total, *equal)
    return out


def compare(report, calculated, units, rounding):
    seen = set()
    failures = 0
    for where, row in rows(report, "scope,group,metric,unit,value,digits"):
        scope = (row["scope"], row["group"])
        field = row["metric"]
        key = (*scope, field)
        require(key not in seen, f"{where} 重复核对项")
        seen.add(key)
        require(scope in calculated, f"{where} 找不到相应范围或组名")
        require(field in units and row["unit"] == units[field], f"{where} 指标或单位错误")
        require(row["digits"] in {str(i) for i in range(11)}, f"{where} digits 须为 0 到 10")
        digits = int(row["digits"])
        require(field != "n" or digits == 0, f"{where} n 不应有小数位")
        actual = display(calculated[scope][field], digits, rounding)
        supplied = row["value"]
        if supplied != "NA":
            parsed = number(supplied, where)
            require((parsed * 10 ** digits).denominator == 1, f"{where} 报告值与 digits 冲突")
            supplied = display(parsed, digits, rounding)
        if supplied != actual:
            failures += 1
            print(f"{where}  {' '.join(key)}  报告 {supplied}  复算 {actual}  {units[field]}")
    print(f"核对 {len(seen)} 项  数值相符 {len(seen) - failures} 项  不符 {failures} 项")
    return int(failures > 0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="CSV with id,group,baseline,current and optional n")
    parser.add_argument("--scale", choices=("value", "proportion", "percent", "events"), required=True)
    parser.add_argument("--digits", type=int, choices=range(11), default=2, help="display only")
    parser.add_argument("--rounding", choices=("half-up", "half-even"), default="half-up")
    parser.add_argument("--reported", type=Path, help="CSV with scope,group,metric,unit,value,digits")
    args = parser.parse_args()
    results = aggregate(args.source, args.scale)
    level, difference = ("value", "value") if args.scale == "value" else ("%", "pp")
    units = {"n": "count", "baseline": level, "current": level, "change": difference,
             "distance": difference, "relative": "%"}
    print(f"输入 {args.scale}  显示 {args.digits} 位小数  舍入 {args.rounding}")
    print("pooled 按样本汇总，equal 按组等权。n 为记录代表的总样本量。")
    print("change 为当前减基准，distance 为差值绝对值。基准非正时 relative 记为 NA。")
    print("scope\tgroup\t" + "\t".join(f"{k}({u})" for k, u in units.items()))
    for key, metrics in results.items():
        values = [display(metrics[k], 0 if k == "n" else args.digits, args.rounding) for k in units]
        print("\t".join((*key, *values)))
    if args.reported:
        return compare(args.reported, results, units, args.rounding)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, csv.Error) as exc:
        print(f"复算未完成。{exc}", file=sys.stderr)
        sys.exit(2)
