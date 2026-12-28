"""Read-only, source-level LaTeX citation inventory. No TeX expansion or compilation."""
import argparse
from collections import defaultdict
import os
from pathlib import Path
import re
import sys

CHINESE = os.environ.get("PAPER_WORKFLOW_LANG", "en").lower().startswith("zh")


def ui(english, chinese):
    """Keep English the default, even when the host locale changes."""
    return chinese if CHINESE else english


COMMAND = re.compile(r"\\([a-zA-Z@]+|.)")
CITES = set("""cite citep citet citealp citealt citeauthor citeyear citeyearpar
citenum citefullauthor citen citeonline onlinecite upcite
parencite textcite autocite supercite footcite footcitetext smartcite fullcite
footfullcite citeurl citetitle citedate volcite pvolcite fvolcite tvolcite""".split())
MULTI = set("cites parencites textcites autocites footcites smartcites supercites".split())
HIDDEN = {"verbatim", "verbatim*", "lstlisting", "minted", "comment", "verbatimout"}
DEFS = {"newcommand", "renewcommand", "providecommand", "declarerobustcommand"}
KEY = re.compile(r"[^,{}\\#%\s]+")
CLEAN = re.compile(r"\\verb\*?([^a-zA-Z\s]).*?\1|\\.|%[^\n]*")


def spaces(s, i):
    while i < len(s) and s[i].isspace():
        i += 1
    return i


def group(s, i, start="{"):
    i = spaces(s, i)
    if not s.startswith(start, i):
        raise ValueError(ui("Expected a literal argument in braces", "参数不是字面量或缺少括号"))
    end = {"{": "}", "[": "]", "(": ")"}[start]
    depth, j = 1, i + 1
    while j < len(s):
        ch = s[j]
        if ch == "\\":
            j += 2
            continue
        if ch == "{" and start != "{":
            _, j = group(s, j)
            continue
        if ch == start:
            depth += 1
        if ch == end:
            depth -= 1
            if not depth:
                return s[i + 1:j].strip(), j + 1
        j += 1
    raise ValueError(ui("Unclosed delimiter", "括号未闭合"))


def options(s, i, allowed="["):
    i = spaces(s, i)
    while i < len(s) and s[i] in allowed:
        _, i = group(s, i, s[i])
        i = spaces(s, i)
    return i


def entries(s):
    """Read entry headers, skipping delimited fields, strings and comments."""
    i = 0
    head = re.compile(r"(?m)^[ \t]*%[^\n]*|@([a-zA-Z]+)\s*([{(])")
    while match := head.search(s, i):
        i = match.end()
        if not match[1]:
            continue
        kind, opening = match[1].lower(), match[2]
        if kind not in {"comment", "preamble", "string"}:
            key = re.match(r"\s*([^,{}\s()]+)\s*(?:,|[})])", s[i:])
            if not key:
                raise ValueError(ui("Cannot read bibliography key", "无法读取文献键"))
            yield key[1], match.start()
        quoted = False
        while i < len(s):
            ch = s[i]
            if ch == "\\":
                i += 2
            elif ch == "{":
                _, i = group(s, i)
            elif ch == ("}" if opening == "{" else ")") and not quoted:
                i += 1
                break
            else:
                if ch == '"' and kind != "comment":
                    quoted = not quoted
                i += 1
        else:
            raise ValueError(ui("Unclosed bibliography entry", "文献记录未闭合"))


class Audit:
    def __init__(self, main, args):
        self.root, self.args = main.parent, args
        self.first, self.requested = {}, {}
        self.sources = []
        self.items, self.library, self.compiled = (defaultdict(list) for _ in range(3))
        self.hints, self.errors = {}, []
        self.labels = {}
        self.all_items = self.biblatex = False
        self.visits = 0

    def unknown(self, why):
        self.hints[why] = None

    def inside(self, name, extension, label, user_path=False):
        path = Path(name)
        if (not name or (not user_path and any(c in name for c in "\\#$%\x00"))
                or name.startswith(("//", "\\\\")) or (path.anchor and not user_path)):
            self.unknown(ui(f"{label}  Cannot resolve dynamic path", f"{label} 路径不可静态读取"))
            return None
        try:
            if not path.suffix:
                path = path.with_suffix(extension)
            candidate = (self.root / path).resolve()
            if not candidate.is_relative_to(self.root):
                self.unknown(
                    ui(
                        f"{label}  Skipped path outside the manuscript directory",
                        f"{label} 路径越界，已跳过",
                    )
                )
            elif not candidate.is_file():
                self.unknown(ui(f"{label}  File not found {name}", f"{label} 找不到 {name}"))
            else:
                return candidate
        except (OSError, RuntimeError, ValueError):
            self.unknown(ui(f"{label}  Invalid path", f"{label} 路径无效"))
        return None

    def scan(self, path, ancestors=(), bbl=False):
        short = path.relative_to(self.root)
        self.visits += 1
        if path in ancestors or len(ancestors) >= 64 or self.visits > 1000:
            self.unknown(ui(f"{short}  Cyclic input or too many expanded files", f"{short} 循环引用或文件展开过多"))
            return
        s = path.read_text(encoding="utf-8-sig")
        s = CLEAN.sub(lambda m: "" if m[1] or m[0].startswith("%") else m[0], s)
        refs = self.compiled if bbl else self.items
        i = 0
        while match := COMMAND.search(s, i):
            cmd = match[1].lower()
            i = spaces(s, match.end())
            if s.startswith("*", i):
                i = spaces(s, i + 1)
            loc = f"{short}:{s.count(chr(10), 0, match.start()) + 1}"
            try:
                if cmd in ("begin", "end"):
                    env, i = group(s, i)
                    if cmd == "end" and env == "document":
                        break
                    if cmd == "begin" and env.lower() in HIDDEN:
                        end = re.compile(r"\\end\s*{" + re.escape(env) + "}").search(s, i)
                        if not end:
                            raise ValueError(ui("Unclosed example environment", "示例环境未闭合"))
                        i = end.end()
                    if cmd == "begin" and env in ("refsection", "refsegment", "bibunit"):
                        self.unknown(
                            ui(
                                f"{loc}  Check separate bibliographies in the typeset manuscript",
                                f"{loc} 独立文献区需按排印稿核查",
                            )
                        )
                elif cmd == "endinput":
                    break
                elif cmd in DEFS or cmd in ("def", "gdef", "edef", "xdef"):
                    if s.startswith("{", i):
                        _, i = group(s, i)
                    else:
                        macro = COMMAND.match(s, i)
                        if not macro:
                            raise ValueError(ui("Cannot parse macro definition", "无法解析宏定义"))
                        i = macro.end()
                    if cmd not in DEFS:
                        i = s.index("{", i)
                    body, i = group(s, options(s, i))
                    if re.search(r"\\(?:\w*cite\w*|input|include|bibitem|bibliography)\b", body, re.I):
                        self.unknown(
                            ui(
                                f"{loc}  Verify the expanded citations in this macro",
                                f"{loc} 宏内引用需核查展开结果",
                            )
                        )
                elif cmd == "bibitem" or (cmd == "entry" and bbl):
                    label = ""
                    if s.startswith("[", i):
                        label, i = group(s, i, "[")
                    key, i = group(s, i)
                    if not KEY.fullmatch(key):
                        raise ValueError(ui("Dynamic bibliography key", "动态文献键"))
                    refs[key].append(loc)
                    if cmd == "entry":
                        self.biblatex = True
                    elif label.isascii() and label.isdecimal():
                        self.labels[(bbl, key)] = int(label)
                elif bbl:
                    continue
                elif cmd in CITES or cmd in MULTI or cmd == "nocite":
                    if cmd in MULTI:
                        i = options(s, i, "(")
                    while True:
                        i = options(s, i)
                        if cmd.endswith("volcite"):
                            _, i = group(s, i)
                            i = options(s, i)
                        names, i = group(s, i)
                        for name in map(str.strip, names.split(",")):
                            if cmd == "nocite" and name == "*":
                                self.all_items = True
                            elif KEY.fullmatch(name):
                                self.requested.setdefault(name, loc)
                                if cmd != "nocite":
                                    self.first.setdefault(name, loc)
                            else:
                                self.unknown(
                                    ui(
                                        f"{loc}  Empty citation key or key containing a macro",
                                        f"{loc} 引用键为空或含宏",
                                    )
                                )
                        i = spaces(s, i)
                        if cmd not in MULTI or not s.startswith(("[", "{"), i):
                            break
                elif cmd in ("input", "include"):
                    if s.startswith("{", i):
                        name, i = group(s, i)
                    else:
                        end = re.match(r"[^\s\\{}]+", s[i:])
                        if not end:
                            raise ValueError(ui("Dynamic input file path", "动态子文件路径"))
                        name, i = end[0], i + end.end()
                    if not self.args.follow_inputs:
                        self.unknown(
                            ui(
                                f"{loc}  Input files skipped. Consider --follow-inputs.",
                                f"{loc} 未展开子文件，可选 --follow-inputs",
                            )
                        )
                    elif child := self.inside(name, ".tex", loc):
                        self.scan(child, ancestors + (path,))
                elif cmd in ("bibliography", "addbibresource", "addglobalbib", "addsectionbib"):
                    names, i = group(s, options(s, i))
                    self.sources.extend(n.strip() for n in names.split(","))
                elif cmd in ("includeonly", "iftrue", "iffalse") or (
                        "cite" in cmd and cmd not in {"citestyle", "setcitestyle", "citetext", "bibpunct"}):
                    self.unknown(ui(f"{loc}  Unexpanded command {match[0]}", f"{loc} 未展开命令 {match[0]}"))
            except ValueError as exc:
                self.unknown(f"{loc} {exc}")
                i = max(i, match.end())

    def load_libraries(self):
        seen = set()
        for name in self.args.bib or self.sources:
            path = self.inside(name, ".bib", ui("database", "文献库"), bool(self.args.bib))
            if path and path not in seen:
                seen.add(path)
                s = path.read_text(encoding="utf-8-sig")
                try:
                    for key, pos in entries(s):
                        self.library[key].append(f"{path.relative_to(self.root)}:{s.count(chr(10), 0, pos) + 1}")
                except ValueError as exc:
                    self.unknown(f"{path.name} {exc}")
        if self.args.bbl:
            path = self.inside(self.args.bbl, ".bbl", ui("compiled bibliography", "排印文献"), True)
            if path:
                self.scan(path, bbl=True)
                if not self.compiled:
                    self.unknown(
                        ui(
                            "Cannot read bibliography entries from the specified bbl",
                            "无法从指定 bbl 读取文献",
                        )
                    )
        if self.items and self.compiled:
            self.unknown(
                ui(
                    "Both manual and generated bibliographies found. Check the final version.",
                    "同时存在手工和生成的文献表，需确认最终版本",
                )
            )

    def order(self, refs):
        if not refs or self.biblatex or (self.items and self.compiled):
            self.unknown(
                ui(
                    "Numbering requires one unambiguous bibitem list. Check the typeset manuscript.",
                    "编号顺序缺少可判定的单一 bibitem 文献表，请查排印稿",
                )
            )
            return
        if any(len(v) != 1 for v in refs.values()):
            self.unknown(ui("Duplicate keys make citation numbering ambiguous", "文献键重复，编号顺序无法唯一确定"))
            return
        previous = 0
        ranks = {k: self.labels.get((refs is self.compiled, k), n)
                 for n, k in enumerate(refs, 1)}
        if len(set(ranks.values())) < len(ranks):
            self.unknown(ui("Duplicate bibliography numbers", "文献表存在重复编号"))
        for key, loc in self.first.items():
            if key not in ranks:
                continue
            rank = ranks[key]
            if rank <= previous:
                self.errors.append(
                    ui(
                        f"Out of order {key} {loc} number {rank}, prior maximum {previous}",
                        f"首引逆序 {key} {loc} 编号 {rank}，此前最大编号 {previous}",
                    )
                )
            previous = max(previous, rank)

    def report(self):
        print(
            ui(
                f"First citations {len(self.first)}  Database keys {len(self.library)}  Bibliography keys {len(self.compiled or self.items)}",
                f"首引 {len(self.first)}  文献库键 {len(self.library)}  文献表键 {len(self.compiled or self.items)}",
            )
        )
        if self.first:
            print(ui("First citations in source order", "源码首引顺序"), ", ".join(self.first))
        elif not self.requested and not self.all_items:
            self.unknown(ui("No citations detected. Check commands and input files.", "未识别到引用，需确认命令与文件范围"))
        refs = self.compiled or self.items
        if not self.library and not refs:
            self.unknown(ui("No bibliography or database to compare", "没有可核对的文献表或文献库"))
        for title, collection in ((ui("database", "文献库"), self.library), (ui("bibliography", "文献表"), refs)):
            if not collection:
                continue
            for key, locs in collection.items():
                if len(locs) > 1:
                    self.errors.append(
                        ui(f"Duplicate {title} {key} ", f"重复 {title} {key} ") + ", ".join(locs)
                    )
                if not self.all_items and key not in self.requested:
                    self.errors.append(
                        ui(
                            f"Not cited directly {title} {key} {locs[0]}",
                            f"未直接引用 {title} {key} {locs[0]}",
                        )
                    )
            for key, loc in self.requested.items():
                if key not in collection:
                    self.errors.append(ui(f"Missing {title} {key} {loc}", f"缺失 {title} {key} {loc}"))
        if self.args.numeric:
            self.order(refs)
        else:
            print(ui("Numbering check not requested", "未要求编号顺序检查"))
        for item in self.errors:
            print(item)
        for why in self.hints:
            print(ui("Undetermined", "未判定"), why)
        if self.hints:
            print(
                ui(
                    "Only literal source text was checked. Review missing and uncited entries.",
                    "结果只覆盖已读取的字面内容，缺失和未引用项须复核。",
                )
            )
            return 2
        return int(bool(self.errors))


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("main", type=Path)
    cli.add_argument(
        "--bib",
        action="append",
        help=ui(
            "bibliography relative to the main file, repeat to override discovery",
            "文献库，按主文件目录解析，可重复，覆盖自动发现",
        ),
    )
    cli.add_argument("--bbl", help=ui("current bbl relative to the main file", "本轮生成的 bbl，按主文件目录解析"))
    cli.add_argument(
        "--numeric",
        action="store_true",
        help=ui(
            "check increasing bibitem numbers in source citation order",
            "按源文首引与 bibitem 比对编号递增",
        ),
    )
    cli.add_argument(
        "--follow-inputs",
        action="store_true",
        help=ui("follow local input files in document order", "按正文顺序展开主文件目录内的子文件"),
    )
    args = cli.parse_args()
    try:
        main_file = args.main.resolve(strict=True)
        audit = Audit(main_file, args)
        audit.scan(main_file)
        audit.load_libraries()
        return audit.report()
    except (OSError, ValueError, RuntimeError) as exc:
        print(ui("Undetermined", "未判定"), exc, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
