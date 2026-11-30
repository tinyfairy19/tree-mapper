# -*- coding: utf-8 -*-
"""
把 INPUT_DIR 下所有 CSV（*_field_match.csv）转换为 *_survey2026.csv。

输入列（大小写/下划线/空格不敏感）:
    lidar_id  real_id  x  y  x_shifted  y_shifted
    dbh  height  branch_height  window  notes

输出列（固定顺序）:
    Real_ID  LiDAR_ID  X(m)  Y(m)
    [DBH_manual(cm)]  [Growth_Window_manual(mm)]
    [Branch_Height_manual(m)]  [Tree_Height(m)]  [Notes]

- X(m)/Y(m) 优先取 x_shifted/y_shifted，缺失时回退到 x/y（见 FALLBACK_TO_RAW_XY）
- 方括号列由下方 INCLUDE_* 开关控制: 0 = 不输出（默认），1 = 输出
- 文件名: *_field_match.csv -> *_survey2026.csv；其它名字追加 _survey2026
"""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

# ========================= 手动设置区 =========================
INPUT_DIR = Path(r"D:\pku\codes\Treemapper\input")
OUTPUT_DIR = Path(r"D:\pku\codes\Treemapper\output")

# 1 = 该列进入新表，0 = 不进入（默认全部不进入）
INCLUDE_DBH = 0            # dbh          -> DBH_manual(cm)
INCLUDE_WINDOW = 0         # window       -> Growth_Window_manual(mm)
INCLUDE_BRANCH_HEIGHT = 0  # branch_height-> Branch_Height_manual(m)
INCLUDE_HEIGHT = 0         # height       -> Tree_Height(m)
INCLUDE_NOTES = 0          # notes        -> Notes

RECURSIVE = True           # 是否递归处理 input 的子文件夹
FALLBACK_TO_RAW_XY = True  # x_shifted/y_shifted 为空时是否回退到 x/y
# =============================================================


def norm_key(name: str) -> str:
    """列名归一化：去 BOM/空格/下划线/连字符，转小写。"""
    name = (name or "").replace("\ufeff", "").strip().lower()
    return re.sub(r"[^a-z0-9]", "", name)


# 输入逻辑名 -> 可接受的归一化别名
ALIASES = {
    "lidar_id": {"lidarid", "lidar", "lidaruid"},
    "real_id": {"realid", "real"},
    "x": {"x", "xm"},
    "y": {"y", "ym"},
    "x_shifted": {"xshifted", "shiftedx", "xshift"},
    "y_shifted": {"yshifted", "shiftedy", "yshift"},
    "dbh": {"dbh", "dbhcm", "dbhmanual"},
    "height": {"height", "treeheight", "heightm", "treem"},
    "branch_height": {"branchheight", "branchheightm", "greenheight", "branch"},
    "window": {"window", "growthwindow", "growthwindowmm"},
    "notes": {"notes", "note", "remark", "remarks", "comment"},
}

# 输出列: (是否启用, 输出表头, 输入逻辑名)
OPTIONAL_FIELDS = [
    (INCLUDE_DBH, "DBH_manual(cm)", "dbh"),
    (INCLUDE_WINDOW, "Growth_Window_manual(mm)", "window"),
    (INCLUDE_BRANCH_HEIGHT, "Branch_Height_manual(m)", "branch_height"),
    (INCLUDE_HEIGHT, "Tree_Height(m)", "height"),
    (INCLUDE_NOTES, "Notes", "notes"),
]


def read_text(path: Path) -> str:
    """读文件：先 UTF-8(BOM)，再 GBK。"""
    raw = path.read_bytes()
    for enc in ("utf-8-sig", "gbk"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            continue
    return raw.decode("utf-8", errors="replace")


def detect_delimiter(text: str) -> str:
    """按首行出现次数判断分隔符（制表符/逗号/分号）。"""
    first = text.splitlines()[0] if text.splitlines() else ""
    counts = {d: first.count(d) for d in ("\t", ",", ";")}
    delim = max(counts, key=counts.get)
    return delim if counts[delim] > 0 else ","


def resolve_columns(header: list[str]) -> dict[str, int]:
    """把输入表头映射到逻辑名 -> 列索引。"""
    norm = [norm_key(h) for h in header]
    mapping: dict[str, int] = {}
    for logical, names in ALIASES.items():
        for i, key in enumerate(norm):
            if key in names:
                mapping[logical] = i
                break
    return mapping


def cell(row: list[str], idx: int | None) -> str:
    if idx is None or idx >= len(row):
        return ""
    return (row[idx] or "").strip()


def pick_xy(row: list[str], cols: dict[str, int], axis: str) -> str:
    shifted = cell(row, cols.get(f"{axis}_shifted"))
    if shifted or not FALLBACK_TO_RAW_XY:
        return shifted
    return cell(row, cols.get(axis))


def output_name(path: Path) -> str:
    """*_field_match.csv -> *_survey2026.csv，其它 -> *_survey2026.csv"""
    stem = path.stem
    if stem.lower().endswith("_field_match"):
        stem = stem[: -len("_field_match")]
    return f"{stem}_survey2026.csv"


def convert_file(src: Path, dst: Path) -> tuple[int, list[str]]:
    text = read_text(src)
    delim = detect_delimiter(text)
    rows = list(csv.reader(text.splitlines(), delimiter=delim))
    if not rows:
        return 0, [f"{src.name}: 空文件，跳过"]

    header, data = rows[0], rows[1:]
    cols = resolve_columns(header)

    warnings: list[str] = []
    missing = [k for k in ("lidar_id", "real_id") if k not in cols]
    if missing:
        warnings.append(f"{src.name}: 缺少列 {missing}")
    if "x_shifted" not in cols or "y_shifted" not in cols:
        warnings.append(f"{src.name}: 缺少 x_shifted/y_shifted，已回退到 x/y")

    out_header = ["Real_ID", "LiDAR_ID", "X(m)", "Y(m)"]
    out_header += [title for flag, title, _ in OPTIONAL_FIELDS if flag]

    dst.parent.mkdir(parents=True, exist_ok=True)
    written = 0
    with dst.open("w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.writer(fh)
        writer.writerow(out_header)

        for row in data:
            real_id = cell(row, cols.get("real_id"))
            lidar_id = cell(row, cols.get("lidar_id"))
            x = pick_xy(row, cols, "x")
            y = pick_xy(row, cols, "y")

            # 跳过完全空行
            if not any((real_id, lidar_id, x, y)):
                continue

            out_row = [real_id, lidar_id, x, y]
            out_row += [cell(row, cols.get(key)) for flag, _, key in OPTIONAL_FIELDS if flag]
            writer.writerow(out_row)
            written += 1

    return written, warnings


def main() -> int:
    if not INPUT_DIR.is_dir():
        print(f"[错误] 输入目录不存在: {INPUT_DIR}")
        return 1

    pattern = "*.csv" if not RECURSIVE else "**/*.csv"
    files = sorted(p for p in INPUT_DIR.glob(pattern) if p.is_file())
    if not files:
        print(f"[提示] {INPUT_DIR} 下没有找到 CSV 文件")
        return 0

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    total = 0
    enabled = [title for flag, title, _ in OPTIONAL_FIELDS if flag]
    print(f"输入目录: {INPUT_DIR}")
    print(f"输出目录: {OUTPUT_DIR}")
    print(f"附带列  : {enabled if enabled else '无（仅 Real_ID / LiDAR_ID / X / Y）'}")
    print("-" * 60)

    for src in files:
        dst = OUTPUT_DIR / src.relative_to(INPUT_DIR).with_name(output_name(src))
        try:
            count, warnings = convert_file(src, dst)
        except Exception as exc:  # noqa: BLE001
            print(f"[失败] {src.name}: {exc}")
            continue
        for w in warnings:
            print(f"[警告] {w}")
        print(f"[完成] {src.name} -> {dst.name}  ({count} 行)")
        total += count

    print("-" * 60)
    print(f"共处理 {len(files)} 个文件，输出 {total} 行")
    return 0


if __name__ == "__main__":
    sys.exit(main())
