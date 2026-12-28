"""Record a revision against pre-written criteria and verify consecutive rounds."""
import argparse
import csv
import hashlib
import json
import os
from pathlib import Path
import sys

CHINESE = os.environ.get("PAPER_WORKFLOW_LANG", "en").lower().startswith("zh")


def ui(english, chinese):
    """Keep English the default, even when the host locale changes."""
    return chinese if CHINESE else english


DECISIONS = {
    "修改": "revise", "部分修改": "revise_partially",
    "保留原文": "retain", "待作者": "pending_author",
}
STATES = {
    "已解决": "resolved", "部分解决": "partial", "未解决": "unresolved",
    "改后更差": "worse", "材料不足": "unverifiable",
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(path):
    require(path.is_file(), ui(f"File missing or unreadable {path}", f"文件不存在或不可读 {path}"))
    h = hashlib.sha256()
    with path.open("rb") as source:
        for block in iter(lambda: source.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def reference(folder, path):
    return {"path": Path(os.path.relpath(path, folder)).as_posix(), "sha256": digest(path)}


def table(path, names):
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f, strict=True)
        require(
            sorted(reader.fieldnames or []) == sorted(names.split(",")),
            ui(f"Required columns {names}", f"需要表头 {names}"),
        )
        data = {}
        for row in reader:
            require(
                None not in row and None not in row.values(),
                ui(f"Wrong column count at line {reader.line_num}", f"第 {reader.line_num} 行列数有误"),
            )
            row = {k: v.strip() for k, v in row.items()}
            key = row.pop("id")
            require(key and key not in data, ui(f"Blank or duplicate ID {key}", f"空白或重复编号 {key}"))
            data[key] = row
        require(data, ui(f"Empty table {path}", f"空表 {path}"))
        return data


def document(path, kind):
    with path.open(encoding="utf-8") as f:
        obj = json.load(f)
    require(
        isinstance(obj, dict) and obj.get("kind") == kind,
        ui(f"Unexpected file type {path}", f"文件类型错误 {path}"),
    )
    return obj


def linked(folder, item):
    path = folder / item["path"]
    require(digest(path) == item["sha256"], ui(f"File contents changed {path}", f"文件内容已变化 {path}"))
    return path


def criteria(path):
    rows = table(path, "id,criterion")
    for key, row in rows.items():
        require(row["criterion"], ui(f"{key}  Missing criterion", f"{key} 缺少判据"))
    return rows


def changes(result, old):
    now = {k: STATES.get(v, v) for k, v in result["status"].items()}
    old = {k: STATES.get(v, v) for k, v in old.items()}
    added = sorted(now.keys() - old.keys()) if old else []
    closed = sorted(k for k in old if old[k] != "resolved" and now[k] == "resolved")
    reopened = sorted(k for k in old if old[k] == "resolved" and now[k] != "resolved")
    pending = sorted(k for k in now if now[k] != "resolved")
    print(
        ui(
            f"Round {result['round']}  Issues {len(now)}  Pending {len(pending)}",
            f"第 {result['round']} 轮，问题 {len(now)}，按记录待核 {len(pending)}",
        )
    )
    for label, ids in (
        (ui("Added", "新增"), added),
        (ui("Resolved this round", "本轮解决"), closed),
        (ui("Reopened", "需重新核查"), reopened),
        (ui("Pending", "待核"), pending),
    ):
        if ids:
            print(label, ", ".join(ids))
    return bool(pending)


def make_plan(folder, before, questions, prior, seen):
    items = criteria(questions)
    obj = {"kind": "criteria", "round": 1, "before": reference(folder, before),
           "criteria": reference(folder, questions), "prior": None}
    old = {}
    if prior:
        last, previous, _ = replay(prior, seen)
        require(last["after"]["sha256"] == obj["before"]["sha256"],
                ui("The baseline differs from the final document in the previous round", "本轮基线与上一轮定稿内容不符"))
        for key, item in previous.items():
            require(key in items, ui(f"Missing issue from the previous round {key}", f"遗漏上轮问题 {key}"))
            require(
                items[key] == item,
                ui(
                    f"Criterion changed for {key}. Keep the original and add the new requirement separately.",
                    f"原判据已变更 {key}，请保留并另列新要求",
                ),
            )
        obj.update(prior=reference(folder, prior), round=last["round"] + 1)
        old = last["status"]
    return obj, items, old


def make_result(folder, plan_path, after, findings, seen):
    plan = document(plan_path, "criteria")
    base = plan_path.parent
    prior = linked(base, plan["prior"]) if plan["prior"] else None
    expected, items, old = make_plan(base, linked(base, plan["before"]),
                                     linked(base, plan["criteria"]), prior, seen)
    require(plan == expected, ui(f"Plan mismatch {plan_path}", f"计划信息不一致 {plan_path}"))
    rows = table(findings, "id,decision,status,evidence,reason")
    mismatch = sorted(rows.keys() ^ items.keys())
    require(not mismatch, ui(f"Criteria and findings have different IDs {mismatch}", f"判据与复核编号不符 {mismatch}"))
    result = {"kind": "review", "round": plan["round"], "plan": reference(folder, plan_path),
              "after": reference(folder, after), "findings": reference(folder, findings),
              "status": {}, "evidence": {}}
    for key, row in rows.items():
        status = STATES.get(row["status"], row["status"])
        decision = DECISIONS.get(row["decision"], row["decision"])
        require(
            status in STATES.values() and decision in DECISIONS.values(),
            ui(f"{key}  Unknown status or decision", f"{key} 状态或决定错误"),
        )
        require(row["reason"], ui(f"{key}  State the reason", f"{key} 缺少具体理由"))
        evidence = [v.strip() for v in row["evidence"].split("|") if v.strip()]
        require(evidence or status == "unverifiable", ui(f"{key}  Missing evidence", f"{key} 缺少证据"))
        if status == "resolved":
            require(
                decision != "pending_author",
                ui(
                    f"{key}  A pending author decision cannot be marked resolved",
                    f"{key} 待作者决定，不能标为已解决",
                ),
            )
            if decision in {"revise", "revise_partially"}:
                require(
                    set(evidence) - {"before"},
                    ui(f"{key}  Include evidence from this revision", f"{key} 修改后需要本轮证据"),
                )
                require(
                    result["after"]["sha256"] != plan["before"]["sha256"]
                    or set(evidence) - {"before", "after"},
                    ui(f"{key}  No change or additional evidence found", f"{key} 未发现改动或附加证据"),
                )
        for name in evidence:
            if name not in ("before", "after") and name not in result["evidence"]:
                result["evidence"][name] = reference(folder, findings.parent / name)
        # Preserve the recorded spelling so historical rounds replay exactly.
        result["status"][key] = row["status"]
    return result, items, old


def replay(path, seen):
    actual = path.resolve()
    require(actual not in seen, ui("Cyclic reference between records", "记录循环引用"))
    seen.add(actual)
    saved = document(path, "review")
    folder = path.parent
    for item in saved["evidence"].values():
        linked(folder, item)
    recomputed, items, old = make_result(folder, linked(folder, saved["plan"]),
                                         linked(folder, saved["after"]),
                                         linked(folder, saved["findings"]), seen)
    require(saved == recomputed, ui(f"Round or review record mismatch {path}", f"轮次或复核记录不一致 {path}"))
    return saved, items, old


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    actions = cli.add_subparsers(dest="command", required=True)
    plan = actions.add_parser("plan", help=ui("record baseline and criteria", "固定基线和复核问题"))
    record = actions.add_parser("record", help=ui("save the findings for this round", "保存本轮复核记录"))
    check = actions.add_parser("check", help=ui("verify linked files and all prior rounds", "核查全部关联文件与轮次"))
    for action in (plan, record, check):
        action.add_argument("file", type=Path)
    plan.add_argument("before", type=Path)
    plan.add_argument("criteria", type=Path)
    plan.add_argument("--prior", type=Path)
    record.add_argument("plan", type=Path)
    record.add_argument("after", type=Path)
    record.add_argument("findings", type=Path)
    args = cli.parse_args()
    folder = args.file.parent
    if args.command == "check":
        saved, _, old = replay(args.file, set())
        print(ui("Versions and records agree. Assess scientific adequacy separately.", "版本与记录相符。科学判断须另行核实。"))
        return int(changes(saved, old))
    if args.command == "plan":
        saved, _, old = make_plan(folder, args.before, args.criteria, args.prior, set())
    else:
        saved, _, old = make_result(folder, args.plan, args.after, args.findings, set())
    with args.file.open("x", encoding="utf-8") as file:
        json.dump(saved, file, ensure_ascii=False, indent=2)
        file.write("\n")
    print(ui(f"Saved {args.file}", f"已保存 {args.file}"))
    if args.command == "record":
        changes(saved, old)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, KeyError, TypeError, AttributeError, OSError, csv.Error, RecursionError) as exc:
        print(ui(f"Check incomplete. {exc}", f"核查未完成。{exc}"), file=sys.stderr)
        sys.exit(2)
