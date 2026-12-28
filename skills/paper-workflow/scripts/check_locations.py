"""Read-only literal checks of working citations, edits and proof annotations."""
import argparse
import csv
from functools import lru_cache
from io import BytesIO
import os
from pathlib import Path
import re
import sys
import unicodedata
from xml.etree import ElementTree
from zipfile import ZipFile

CHINESE = os.environ.get("PAPER_WORKFLOW_LANG", "en").lower().startswith("zh")


def ui(english, chinese):
    """Keep English the default, even when the host locale changes."""
    return chinese if CHINESE else english


FIELDS = ("id", "file", "where", "quote")
TEXT = {".tex", ".bib", ".txt", ".md", ".csv", ".sty", ".cls", ".bbl", ".tsv"}
LIMIT = 256 * 1024 * 1024


def normalize(value):
    return " ".join(unicodedata.normalize("NFKC", value).split())


def word_paragraphs(data):
    with ZipFile(BytesIO(data)) as doc:
        raw = member(doc, "word/document.xml")
    if b"<!DOCTYPE" in raw.upper():
        raise ValueError(
            ui(
                "Custom XML declaration found. Check the document manually.",
                "文档含自定义 XML 声明，需另行核对",
            )
        )
    root = ElementTree.fromstring(raw)
    if not root.tag.endswith("}document"):
        raise ValueError(ui("Unrecognized Word document", "无法识别 Word 正文"))
    ns = root.tag[:-len("document")]
    body = root.find(ns + "body")
    if body is None:
        raise ValueError(ui("Word document body missing", "无 Word 正文"))
    skipped = {ns + tag for tag in ("del", "moveFrom", "txbxContent")}

    def segments(obj):
        for elm in obj:
            if elm.tag in skipped:
                continue
            if elm.tag == ns + "p":
                yield elm
            else:
                yield from segments(elm)

    def strings(obj):
        for elm in obj:
            if elm.tag in skipped or elm.tag == ns + "p":
                continue
            if elm.tag == ns + "t":
                yield elm.text or ""
            elif elm.tag in {ns + "br", ns + "tab", ns + "cr"}:
                yield " "
            else:
                yield from strings(elm)
    return ["".join(strings(p)) for p in segments(body)]


def member(archive, filename):
    matches = [i for i in archive.infolist() if i.filename == filename and not i.is_dir()]
    if len(matches) != 1:
        raise ValueError(ui("Missing or duplicate ZIP entry", "压缩包内成员不存在或有重名"))
    info = matches[0]
    if info.file_size > LIMIT:
        raise ValueError(ui("File exceeds the size limit", "文件超过本工具的读取上限"))
    if info.flag_bits & 1:
        raise ValueError(ui("An accessible copy of this encrypted file is required", "加密文件需先由作者提供可读版本"))
    return archive.read(info)


def pdf_content(data):
    try:
        import pymupdf as pdf
    except ImportError:
        try:
            from pypdf import PdfReader
        except ImportError as exc:
            raise ValueError(
                ui(
                    "PDF not checked. This environment needs PyMuPDF or pypdf.",
                    "当前环境缺少 PyMuPDF 或 pypdf，未核对 PDF",
                )
            ) from exc
        doc = PdfReader(BytesIO(data))
        if doc.is_encrypted:
            raise ValueError(ui("Cannot open encrypted PDF", "无法打开加密 PDF"))
        pages, annotations = [], []
        for page in doc.pages:
            pages.append(page.extract_text() or "")
            notes = []
            for ref in page.annotations or []:
                obj = ref.get_object()
                kind = str(obj.get("/Subtype", "")).lstrip("/")
                if kind not in ("Link", "Popup", "Widget"):
                    notes.append((kind, str(obj.get("/Contents") or "")))
            annotations.append(notes)
        return pages, annotations
    pages, annotations = [], []
    with pdf.open(stream=data, filetype="pdf") as doc:
        if doc.needs_pass:
            raise ValueError(ui("Cannot open encrypted PDF", "无法打开加密 PDF"))
        for page in doc:
            pages.append(page.get_text("text"))
            annotations.append([(a.type[1], a.info.get("content") or "")
                                for a in (page.annots() or ())])
    return pages, annotations


@lru_cache(maxsize=12)
def read(pathname, inside):
    path = Path(pathname)
    if inside:
        if path.suffix.lower() != ".zip":
            raise ValueError(ui("Entry selection requires a ZIP archive", "只有 ZIP 支持成员定位"))
        with ZipFile(path) as archive:
            data = member(archive, inside)
        ext = Path(inside).suffix.lower()
    else:
        ext = path.suffix.lower()
        if ext == ".zip":
            with ZipFile(path) as archive:
                return "zip", [x.filename for x in archive.infolist() if not x.is_dir()], []
        if path.stat().st_size > LIMIT:
            raise ValueError(ui("File exceeds the size limit", "文件超过本工具的读取上限"))
        data = path.read_bytes()
    if ext in TEXT:
        return "line", data.decode("utf-8-sig").splitlines(), []
    if ext == ".docx":
        return "paragraph", word_paragraphs(data), []
    if ext == ".pdf":
        pages, annotations = pdf_content(data)
        return "page", pages, annotations
    raise ValueError(ui("Unsupported file type", "不支持该文件类型"))


def load(base, filename):
    path, bang, item = filename.partition("!")
    if not path or (bang and not item):
        raise ValueError(ui("Missing path or ZIP entry name", "文件路径或 ZIP 成员名为空"))
    return read(str((base / path).resolve(strict=True)), item)


def select(document, position):
    kind, chunks, annotations = document
    if kind == "zip":
        raise ValueError(ui("Specify a file inside the ZIP archive", "请指定 ZIP 内的文件名"))
    if position == "text":
        return ["\n".join(chunks)]
    m = re.fullmatch(r"(line|page|note|paragraph):([1-9]\d*)(?:-([1-9]\d*))?", position)
    if not m:
        raise ValueError(ui("Invalid locator format", "位置格式错误"))
    unit = m[1]
    if kind != unit and not (kind == "page" and unit == "note"):
        raise ValueError(ui("Locator type does not match file type", "位置类型与文件不匹配"))
    start, end = int(m[2]), int(m[3] or m[2])
    if not 1 <= start <= end <= len(chunks):
        raise ValueError(ui("Locator out of bounds", "位置已越界"))
    if unit == "note":
        return [text for group in annotations[start-1:end] for _, text in group]
    return ["\n".join(chunks[start-1:end])]


def inspect(files):
    failed = False
    for filename in files:
        try:
            kind, chunks, notes = load(Path.cwd(), filename)
            print(f"{filename}  {kind}={len(chunks)}")
            if kind == "zip":
                for entry in chunks:
                    print("  " + entry)
            if kind == "page":
                print("  annotations=" + str(sum(map(len, notes))))
                for index, group in enumerate(notes, 1):
                    if group:
                        n = sum(bool(normalize(t)) for _, t in group)
                        types = ", ".join(a for a, _ in group)
                        print(f"  page={index}  with_content={n}/{len(group)}  {types}")
        except Exception as exc:
            failed = True
            print(ui(f"{filename}  Unverified  {exc}", f"{filename}  未核实  {exc}"), file=sys.stderr)
    return int(failed)


def table(path, fields, optional=()):
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f, strict=True)
        if sorted(reader.fieldnames or ()) != sorted(fields):
            raise ValueError(ui("Expected columns ", "表头需要 ") + ",".join(fields))
        rows = list(reader)
    if not rows:
        raise ValueError(ui("No rows in the checklist", "核对表没有记录"))
    indexed = {}
    for i, row in enumerate(rows, 2):
        if None in row or None in row.values() or any(
            not normalize(v) for k, v in row.items() if k not in optional
        ):
            raise ValueError(ui(f"Missing or extra fields in row {i}", f"记录 {i} 存在空字段或多余字段"))
        key = row["id"].strip()
        if key in indexed:
            raise ValueError(ui(f"Duplicate ID {key}", f"重复标识 {key}"))
        indexed[key] = {k: v.strip() for k, v in row.items()}
    return indexed


def locate(path):
    rows = table(path, FIELDS)
    found = set()
    matched = missing = unavailable = 0
    for key, row in rows.items():
        try:
            texts = select(load(path.parent, row["file"]), row["where"])
            if any(normalize(row["quote"]) in normalize(chunk) for chunk in texts):
                matched += 1
                found.add(key)
                print(ui(f"{key}  Match", f"{key}  匹配"))
            elif not any(normalize(v) for v in texts):
                unavailable += 1
                print(
                    ui(
                        f"{key}  Unverified  No extractable text at this location",
                        f"{key}  未核实  指定范围没有可提取的文字",
                    )
                )
            else:
                missing += 1
                print(ui(f"{key}  No match", f"{key}  未匹配"))
        except Exception as exc:
            unavailable += 1
            print(ui(f"{key}  Unverified  {exc}", f"{key}  未核实  {exc}"))
    print(
        ui(
            f"Total {len(rows)}  Matched {matched}  No match {missing}  Unverified {unavailable}",
            f"总数 {len(rows)}  匹配 {matched}  未匹配 {missing}  未核实 {unavailable}",
        )
    )
    return found, set(rows) - found


def coverage(requests, replies, locations):
    original = table(requests, ("id", "request"))
    answers = table(replies, ("id", "answer", "evidence", "status", "checks"),
                    optional=("answer", "evidence", "checks"))
    found, failed = locate(locations) if locations else (set(), set())
    extra = set(answers) - set(original)
    for key in sorted(extra):
        print(ui(f"{key}  Missing from original questions", f"{key}  未在原始意见表中找到"))
    unresolved = 0
    referenced = set()
    for key in original:
        reasons = []
        if key not in answers:
            reasons.append(ui("Unanswered", "漏答"))
        else:
            item = answers[key]
            if not item["answer"]:
                reasons.append(ui("Missing answer", "缺少答复"))
            if not item["evidence"]:
                reasons.append(ui("Missing evidence or reason for retaining the original", "缺少依据或未改理由"))
            if item["status"] not in {"resolved", "已解决"}:
                reasons.append(ui("Pending ", "待处理 ") + item["status"])
            ids = {v.strip() for v in item["checks"].split("|") if v.strip()}
            if item["checks"] and not ids:
                reasons.append(ui("Empty locator ID", "定位标识为空"))
            referenced.update(ids)
            if ids - found:
                reasons.append(ui("Unverified locations ", "位置未核实 ") + ", ".join(sorted(ids - found)))
        if reasons:
            unresolved += 1
            print(f"{key}  " + ui(", ", "，").join(reasons))
    unused = (found | failed) - referenced
    if unused:
        print(ui("Unlinked locations ", "未关联的定位项 ") + ", ".join(sorted(unused)))
    print(ui(f"Questions {len(original)}  Complete and marked resolved {len(original) - unresolved}"
             f"  Review {unresolved}  Extra {len(extra)}",
             f"子问 {len(original)}  记录齐全且标为已解决 {len(original) - unresolved}"
             f"  需复查 {unresolved}  额外记录 {len(extra)}"))
    return int(bool(extra or unresolved or failed or unused))


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    mode = cli.add_subparsers(dest="action", required=True)
    mode.add_parser("inspect").add_argument("files", nargs="+")
    mode.add_parser("check").add_argument("csv", type=Path)
    review = mode.add_parser("coverage")
    review.add_argument("requests", type=Path)
    review.add_argument("replies", type=Path)
    review.add_argument("--locations", type=Path)
    args = cli.parse_args()
    if args.action == "inspect":
        return inspect(args.files)
    if args.action == "coverage":
        return coverage(args.requests, args.replies, args.locations)
    return int(bool(locate(args.csv)[1]))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, csv.Error, ValueError) as exc:
        print(ui(f"Not checked  {exc}", f"未执行  {exc}"), file=sys.stderr)
        sys.exit(2)
