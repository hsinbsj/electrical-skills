#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""审计正文中的数值判据是否标了出处。

范围：skills/*/SKILL.md（速查表与判据）与 skills/*/references/*.md（详细参考）。

规则（按可信度从高到低）：
  line    当前行自带出处（标准号 / 手册名 / 章节号 / 官方 FAQ / 厂商样本等）
  section 所在小节的标题或引导语带出处（表格整体归属某手册某一章）
  file    仅文件末尾「资料来源」列了手册，缺条款/页码（弱出处）
  none    全篇无出处
  noted   该行已声明「未核实 / 以手册为准 / 经验值」，属于诚实标注，不计为需补出处

用法：
  python scripts/audit_claims.py                 # 控制台汇总
  python scripts/audit_claims.py --list none     # 列出无出处条目
  python scripts/audit_claims.py --out ../claims-audit.md
  python scripts/audit_claims.py --strict          # CI 模式：仅文件级或全篇无出处均非零退出
"""
import argparse
import glob
import io
import os
import re
import sys
from collections import OrderedDict

SKIP_SECTIONS = ("收口话术", "资料来源", "查不到时怎么办", "参考来源")
CODE_TOKEN = re.compile(r"[A-Za-z][A-Za-z0-9]*(?:[./-][A-Za-z0-9]+)*\d[A-Za-z0-9]*(?:[./-][A-Za-z0-9]+)*")
DIGIT = re.compile(r"\d")

DISCLAIMER = re.compile(
    r"以(?:随机|该机型随机|厂商|厂家|设备|品牌)?(?:手册|说明书|样本|设计规范|规格书)?为准"
    r"|以\s*[^，。；\s]{0,12}为准"
    r"|未核实|经验值|经验参考|工程经验|现场经验|经验|仅供参考|按厂家|按厂商|按规程|按厂商规定"
)
SOURCE = re.compile(
    r"GB/T?\s?\d|GB\s?\d|DL/T?\s?\d|JGJ\s?\d|IEC\s?\d|EN\s?\d|ISO\s?\d"
    r"|手册|说明书|指南|FAQ|样本|规范|标准|条文|条款|第\s?[\d.]+\s?(?:章|节|条|页)"
    r"|Operating Guide|Manual|Rockwell|Danfoss|官方"
)


def strip_disclaimers(text):
    return DISCLAIMER.sub("", text)


def has_source(text):
    return bool(SOURCE.search(strip_disclaimers(text)))


LIST_MARK = re.compile(r"^(?:\d+[.)]\s+|-\s+|\*\s+|>\s+|\[ \]\s*)")


def strip_row_number(line):
    """去掉有序列表序号与表格第一列的纯序号，避免把「1. 准备」「| 1 | 变压器 |」当成数值判据。"""
    line = LIST_MARK.sub("", line)
    if line.startswith("|"):
        cells = line.split("|")
        if len(cells) > 3 and re.fullmatch(r"\s*\d+\s*", cells[1]):
            cells[1] = " "
            line = "|".join(cells)
    return line


def has_digit_value(text):
    """去掉 Err02 / F0001 / MD500 这类代码标识后再看是否还有数字。"""
    return bool(DIGIT.search(CODE_TOKEN.sub("", strip_row_number(text))))


def classify_file(path):
    lines = io.open(path, encoding="utf-8").read().splitlines()
    in_fence = False
    skip_level = None            # 正在跳过的大节级别
    heading = ""                 # 当前小标题
    section_source = False       # 当前小节标题/引导语是否带出处
    lead_source = False          # 小节内引导语（> / 说明句）是否带出处
    rows = []

    in_front = False          # 跳过 YAML frontmatter
    for idx, raw in enumerate(lines, 1):
        line = raw.strip()
        if idx == 1 and line == '---':
            in_front = True
            continue
        if in_front:
            if line == '---':
                in_front = False
            continue
        if line.startswith("```"):
            in_fence = not in_fence
            continue
        m = re.match(r"^(#{2,4})\s+(.*)$", line)
        if m:
            level = len(m.group(1))
            title = m.group(2)
            if skip_level is not None and level <= skip_level:
                skip_level = None
            if skip_level is None and any(k in title for k in SKIP_SECTIONS):
                skip_level = level
                continue
            if skip_level is None:
                heading = title
                section_source = has_source(title)
                lead_source = False
            continue
        if skip_level is not None:
            continue
        if not line or set(line) <= set("|-: "):
            continue
        if line.startswith("#"):
            continue
        # 小节开头的说明性文字 / 引用块可作为整张表的出处
        if line.startswith(">") or (not line.startswith("|") and line.endswith(("：", ":"))):
            if has_source(line):
                lead_source = True
            if not has_digit_value(line):
                continue
        if not has_digit_value(line):
            continue

        stated = has_source(line)
        noted = bool(DISCLAIMER.search(line))
        if stated:
            tier = "line"
        elif noted:
            tier = "noted"
        elif section_source or lead_source:
            tier = "section"
        else:
            tier = "pending"
        rows.append((idx, tier, line))
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--list", choices=["none", "file", "section"], default=None)
    ap.add_argument("--out", default=None)
    ap.add_argument("--strict", action="store_true",
                    help="CI 模式：仅文件级出处或全篇无出处的条数不为 0 时退出码 1")
    args = ap.parse_args()

    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    files = sorted(glob.glob(os.path.join(root, "skills", "*", "SKILL.md")) +
                   glob.glob(os.path.join(root, "skills", "*", "references", "*.md")))

    by_content = OrderedDict()
    for f in files:
        content = io.open(f, encoding="utf-8").read()
        by_content.setdefault(content, []).append(f)

    totals = {k: 0 for k in ("line", "section", "file", "none", "noted")}
    report = []
    detail = []
    report.append("# 数值判据出处审计\n")
    report.append("| 文件 | 条数 | 行内出处 | 段落出处 | 仅文件级 | 无出处 | 已声明未核实/为准 |")
    report.append("|---|---:|---:|---:|---:|---:|---:|")

    for content, paths in by_content.items():
        rel = os.path.relpath(paths[0], root)
        rows = classify_file(paths[0])
        # 无行内/段落出处时，若文件有「资料来源」则降为弱出处（file）
        has_src_section = "资料来源" in content or "参考来源" in content
        counts = {"line": 0, "section": 0, "file": 0, "none": 0, "noted": 0}
        for idx, tier, line in rows:
            if tier == "pending":
                tier = "file" if has_src_section else "none"
            counts[tier] += 1
            if tier in ("file", "none"):
                detail.append((rel, idx, tier, line))
        for k in totals:
            totals[k] += counts[k]
        extra = ""
        if len(paths) > 1:
            extra = f"（{len(paths)} 份内容相同，按 1 份计）"
        report.append(
            f"| {rel}{extra} | {len(rows)} | {counts['line']} | {counts['section']} | {counts['file']} | {counts['none']} | {counts['noted']} |"
        )

    total = sum(totals.values())
    report.append(
        f"| **合计** | **{total}** | **{totals['line']}** | **{totals['section']}** | **{totals['file']}** | **{totals['none']}** | **{totals['noted']}** |"
    )
    report.append("")
    report.append(
        f"口径：行内出处 {totals['line']} + 段落出处 {totals['section']} = 有可核对出处 {totals['line'] + totals['section']} 条（{(totals['line'] + totals['section']) / total:.0%}）；"
        f"仅文件级 {totals['file']} 条；完全无出处 {totals['none']} 条；已声明未核实/以手册为准 {totals['noted']} 条。"
    )

    print("\n".join(report))
    if args.list:
        want = {"file": ("file",), "section": ("section", "file", "none"), "none": ("none", "file", "section")}[args.list]
        print(f"\n## 明细（tier={args.list}）")
        for rel, idx, tier, line in detail:
            if tier in want:
                print(f"{rel}:{idx} [{tier}] {line[:160]}")

    if args.out:
        with io.open(args.out, "w", encoding="utf-8", newline="\n") as fh:
            fh.write("\n".join(report) + "\n")
            fh.write("\n## 无行内/段落出处的条目\n\n")
            for rel, idx, tier, line in detail:
                fh.write(f"- `{rel}:{idx}` [{tier}] {line}\n")
        print(f"\n已写出 {args.out}")

    if args.strict:
        bad = totals["file"] + totals["none"]
        if bad:
            print("[strict] FAIL: file-level %d, unsourced %d (both must be 0)"
                  % (totals["file"], totals["none"]))
            print("hint: cite standard/manual/section on the line, or declare it as experience")
            sys.exit(1)
        print("[strict] OK: file-level 0, unsourced 0")


if __name__ == "__main__":
    main()
