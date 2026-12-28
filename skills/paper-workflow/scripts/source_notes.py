"""Keep version-specific reading and citation checks in a local project CSV."""
import argparse
import csv
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import sys

CHINESE = os.environ.get("PAPER_WORKFLOW_LANG", "en").lower().startswith("zh")


def ui(english, chinese):
    """Keep English the default, even when the host locale changes."""
    return chinese if CHINESE else english


COLUMNS = ("time", "source", "version", "action", "claim", "result", "location", "note")
LABELS = {
    "supported": "支持", "partial": "部分支持", "background": "仅背景",
    "contradicted": "相反", "unverified": "无法核实",
}
RESULTS = (*LABELS, *LABELS.values())
ALIASES = {zh: en for en, zh in LABELS.items()}


def validate(entry):
    if set(entry) != set(COLUMNS) or None in entry.values():
        raise ValueError(ui("Incomplete record", "记录字段不全"))
    if any(not entry[k].strip() for k in ("time", "source", "version", "action")):
        raise ValueError(ui("Missing source, version, timestamp or action", "缺少来源、版本、时间或动作"))
    action = entry["action"]
    if action == "verify":
        if not entry["claim"] or not entry["location"] or entry["result"] not in RESULTS:
            raise ValueError(
                ui(
                    "Verification requires a claim, finding and source location",
                    "核实记录需要主张、判断和依据位置",
                )
            )
    elif action == "recheck":
        if not entry["note"] or entry["location"] or entry["result"]:
            raise ValueError(ui("Give a reason for rechecking and omit the new finding", "重查需要说明原因，不能附带新结论"))
    elif action in ("read", "withdraw"):
        if any(entry[k] for k in ("claim", "result", "location")):
            raise ValueError(
                ui(
                    "Record author reading status separately from citation checks",
                    "作者阅读状态与引文核实分开记录",
                )
            )
    else:
        raise ValueError(ui("Unknown action", "未知动作"))


def current(path):
    state = {}
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        if tuple(reader.fieldnames or ()) != COLUMNS:
            raise ValueError(
                ui(
                    "Use a separate project CSV with the source log header",
                    "这不是本工具的来源记录，请另选项目内部记录路径",
                )
            )
        for entry in reader:
            validate(entry)
            key = (entry["source"], entry["version"])
            item = state.setdefault(key, {"source": key[0], "version": key[1],
                                          "author_read": ui("unconfirmed", "未确认"), "claims": {}})
            action, claim = entry["action"], entry["claim"]
            if action in ("read", "withdraw"):
                item["author_read"] = ui("confirmed", "已确认") if action == "read" else ui("withdrawn", "已撤销")
            elif action == "verify":
                label = ALIASES.get(entry["result"], entry["result"])
                item["claims"][claim] = {k: entry[k] for k in ("location", "time", "note")}
                item["claims"][claim]["result"] = ui(label, LABELS[label])
            else:
                for key in list(item["claims"]):
                    if not claim or key == claim:
                        item["claims"][key] = {"result": ui("pending", "待核"), "note": entry["note"],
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
        raise ValueError(ui("Choose a regular CSV file in the project", "请指定项目内部的 CSV 普通文件"))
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
    if args.action == "withdraw" and prior.get("author_read") != ui("confirmed", "已确认"):
        raise ValueError(ui("No reading confirmation to withdraw for this version", "该版本没有可以撤销的作者阅读确认"))
    if args.action == "recheck":
        checks = prior.get("claims", {})
        if not checks or (entry["claim"] and entry["claim"] not in checks):
            raise ValueError(ui("No prior check for this version and claim", "没有对应的旧核查记录，请核对版本和主张"))
    if existed:
        with path.open("rb") as src:
            src.seek(-1, 2)
            if src.read(1) not in (b"\r", b"\n"):
                raise ValueError(
                    ui(
                        "Append stopped because the last record has no final newline",
                        "旧表末行未完整换行，暂停追加",
                    )
                )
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
        print(ui(f"Could not read or record this entry. {exc}", f"未完成核对或记录，请核查文件。{exc}"), file=sys.stderr)
        sys.exit(1)
