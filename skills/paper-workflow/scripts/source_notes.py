"""Keep version-specific reading and citation checks in a local project CSV."""
import argparse
import csv
from datetime import datetime, timezone
import json
from pathlib import Path
import sys

COLUMNS = ("time", "source", "version", "action", "claim", "result", "location", "note")
RESULTS = ("支持", "部分支持", "仅背景", "相反", "无法核实")


def validate(entry):
    if set(entry) != set(COLUMNS) or None in entry.values():
        raise ValueError("记录字段不全")
    if any(not entry[k].strip() for k in ("time", "source", "version", "action")):
        raise ValueError("缺少来源、版本、时间或动作")
    action = entry["action"]
    if action == "verify":
        if not entry["claim"] or not entry["location"] or entry["result"] not in RESULTS:
            raise ValueError("核实记录需要主张、判断和依据位置")
    elif action == "recheck":
        if not entry["note"] or entry["location"] or entry["result"]:
            raise ValueError("重查需要说明原因，不能附带新结论")
    elif action in ("read", "withdraw"):
        if any(entry[k] for k in ("claim", "result", "location")):
            raise ValueError("作者阅读状态与引文核实分开记录")
    else:
        raise ValueError("未知动作")


def current(path):
    state = {}
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        if tuple(reader.fieldnames or ()) != COLUMNS:
            raise ValueError("这不是本工具的来源记录，请另选项目内部记录路径")
        for entry in reader:
            validate(entry)
            key = (entry["source"], entry["version"])
            item = state.setdefault(key, {"source": key[0], "version": key[1],
                                          "author_read": "未确认", "claims": {}})
            action, claim = entry["action"], entry["claim"]
            if action in ("read", "withdraw"):
                item["author_read"] = "已确认" if action == "read" else "已撤销"
            elif action == "verify":
                item["claims"][claim] = {k: entry[k] for k in ("result", "location", "time", "note")}
            else:
                for key in list(item["claims"]):
                    if not claim or key == claim:
                        item["claims"][key] = {"result": "待核", "note": entry["note"],
                                               "time": entry["time"]}
    return state


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("file", type=Path)
    actions = cli.add_subparsers(dest="action", required=True)
    actions.add_parser("show")
    for action in ("read", "withdraw", "verify", "recheck"):
        item = actions.add_parser(action)
        item.add_argument("source")
        item.add_argument("version")
        item.add_argument("--note", default="", required=action == "recheck")
        if action in ("recheck", "verify"):
            item.add_argument("--claim", default="", required=action == "verify")
        if action == "verify":
            item.add_argument("--where", dest="location", required=True)
            item.add_argument("--result", choices=RESULTS, required=True)
    args = cli.parse_args()
    path = args.file
    if path.suffix.lower() != ".csv" or path.is_symlink():
        raise ValueError("请指定项目内部的 CSV 普通文件")
    if args.action == "show":
        print(json.dumps(list(current(path).values()), ensure_ascii=False, indent=2))
        return
    entry = {k: getattr(args, k, "").strip() for k in COLUMNS}
    entry["time"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
    validate(entry)
    existed = path.exists()
    previous = current(path) if existed else {}
    key = entry["source"], entry["version"]
    prior = previous.get(key, {})
    if args.action == "withdraw" and prior.get("author_read") != "已确认":
        raise ValueError("该版本没有可以撤销的作者阅读确认")
    if args.action == "recheck":
        checks = prior.get("claims", {})
        if not checks or (entry["claim"] and entry["claim"] not in checks):
            raise ValueError("没有对应的旧核查记录，请核对版本和主张")
    if existed:
        with path.open("rb") as src:
            src.seek(-1, 2)
            if src.read(1) not in (b"\r", b"\n"):
                raise ValueError("旧表末行未完整换行，暂停追加")
    with path.open("a" if existed else "x", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, COLUMNS)
        if not existed:
            writer.writeheader()
        writer.writerow(entry)
    print(f"{args.action}  {key[0]}  {key[1]}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, csv.Error, ValueError) as exc:
        print(f"未完成核对或记录，请核查文件。{exc}", file=sys.stderr)
        sys.exit(1)
