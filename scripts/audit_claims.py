#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""审计正文中的数值判据是否标了出处。

范围：skills/*/SKILL.md（速查表与判据）、skills/*/i18n/SKILL.en.md（英文参考译本）与 skills/*/references/*.md（详细参考）。

规则（按可信度从高到低）：
  line    当前行自带强出处（标准号 / 表号 / 条款号 / 附录 / 《手册名》 / OSHA 等）
  weak    当前行只有弱出处（「手册」「规范」「标准」「样本」「厂商」等泛词，无标准号/表号/条款）
  noted   该行已声明「未核实 / 以手册为准 / 经验值」等，属于诚实标注，不计为需补出处
  section 所在小节的标题或引导语带强出处（表格整体归属某标准某一章）
  file    仅文件末尾「资料来源」列了手册，缺条款/页码（弱出处）
  none    全篇无出处

用法:
  python scripts/audit_claims.py                 # 控制台汇总
  python scripts/audit_claims.py --list weak     # 列出弱出处条目
  python scripts/audit_claims.py --list none     # 列出无出处条目
  python scripts/audit_claims.py --out ../claims-audit.md
  python scripts/audit_claims.py --strict        # CI 模式：弱出处/仅文件级/全篇无出处均须为 0
  python scripts/audit_claims.py --strict --max-weak 120   # CI 基线模式：弱出处不得超过基线
"""
import argparse
import glob
import io
import os
import re
import sys
from collections import OrderedDict
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib.mdparse import iter_lines  # noqa: E402

SKIP_SECTIONS = ("收口话术", "资料来源", "查不到时怎么办", "参考来源", "查询路由", "Query routing",
                 "When information is unavailable", "References", "Sources")
CODE_TOKEN = re.compile(r"[A-Za-z][A-Za-z0-9]*(?:[./-][A-Za-z0-9]+)*\d[A-Za-z0-9]*(?:[./-][A-Za-z0-9]+)*")
DIGIT = re.compile(r"\d")

DISCLAIMER = re.compile(
    r"以(?:随机|该机型随机|厂商|厂家|设备|品牌)?(?:手册|说明书|样本|设计规范|规格书)?为准"
    r"|以\s*[^，。；\s]{0,12}为准"
    r"|未核实|经验值|经验参考|工程经验|现场经验"
    r"|经验(?:判据|取值|估算|配置|建议|备量|量级|规律|做法|范围|公式|\*{0,2}[：:])"
    r"|（经验）|\(经验\)"
    r"|仅供参考|按厂家|按厂商|按规程|按厂商规定"
    # English equivalents used in SKILL.en.md reference translations (case-insensitive)
    r"|(?i:\b(?:subject to|per|according to|in accordance with|refer to|as specified in|as required by)\b[^|;]{0,90}?\b(?:manual|handbook|specification|instructions?|standards?|codes?|regulations?|nameplate|data sheets?|drawings?|documents?|rules?|requirements?|catalog(?:s|ue)?|tables?|guides?|manufacturer(?:'?s?)?|design|conditions?|manuals)\b)"
    r"|(?i:\bsubject to\b[^|;]{0,60})"
    r"|(?i:\b(?:unverified|not verified|rule[- ]of[- ]thumb|empirical(?:ly)?|field experience|for reference only|not a standard|not a code|not a mandatory|not a fixed|coarse estimate|rough estimate|engineering estimate|estimated|non-standard|order of magnitude|commonly|typically|usually|per the manufacturer|manufacturer'?s? (?:declared maximum|specification|maintenance manual|design guide))\b)"
)
# 强出处：可定位到具体标准/表/条款/附录/书名/法规
STRONG_SOURCE = re.compile(
    r"GB/T?\s?\d|GB\s?\d|DL/T?\s?\d|JGJ\s?\d|AQ\s?\d|IEC\s?\d|EN\s?\d|ISO\s?\d|OSHA\s?[\d.]+|29\s?CFR|TIA/EIA-[\dA-Z-]+"
    r"|第\s?[\d.]+\s?(?:章|节|条|页)"
    r"|表\s?[0-9A-Z]+(?:[-.][0-9]+)?"
    r"|附录\s?[A-Z0-9]+"
    r"|《[^》]{2,40}》"
    # English equivalents
    r"|\b(?:Table|Clause|Appendix|Section|Chapters?)\s?[0-9A-Z]+(?:[-.][0-9]+)?"
)
# 弱出处：只有泛称，没有可核对的位置（中文/英文分列，避免英文 "fault codes"/"standard capacity" 误报）
WEAK_SOURCE_CN = re.compile(
    r"手册|说明书|指南|FAQ|样本|规范|标准|条文|条款|官方|Operating Guide|Manual|Rockwell|Danfoss|厂商|厂家"
)
WEAK_SOURCE_EN = re.compile(
    r"\b(?:manuals?|handbooks?|specifications?|manufacturer'?s?|manufacturers?|FAQ|guides?|guidelines?|regulations?|data sheets?|catalog(?:s|ue)?|drawings?)\b"
    r"|\b(?:electrical|building|design|national|local|inspection|acceptance|safety|applicable|relevant|current|the)\s+codes?\b"
    r"|\b(?:national|local|industry|design|inspection|acceptance|safety|applicable|relevant|current|the)\s+standards?\b"
    r"|\bstandard (?:citations?|sources?|capacity series)\b",
    re.I,
)


def strip_disclaimers(text):
    return DISCLAIMER.sub("", text)


def has_strong(text):
    return bool(STRONG_SOURCE.search(strip_disclaimers(text)))


def has_weak(text):
    s = strip_disclaimers(text)
    return bool(WEAK_SOURCE_CN.search(s) or WEAK_SOURCE_EN.search(s))


def has_source(text):
    """兼容旧接口：强或弱任一命中。"""
    s = strip_disclaimers(text)
    return bool(STRONG_SOURCE.search(s) or has_weak(s))


LIST_MARK = re.compile(r"^(?:\d+[.)]\s+|-\s+|\*\s+|>\s+|\[ \]\s*)")
# 物理量/量词：判定一行是否真的含「数值判据」（用于把纯交叉引用句排除在外）
UNIT_VALUE = re.compile(
    r"\d+(?:\.\d+)?\s*(?:mm²|mm2|mm|m²|m2|m|kV|kVA|kvar|kW|mV|mA|V|A|MΩ|mΩ|Ω|lx|cd|℃|°C|%|Hz|kHz|r/min|rpm|MPa|kPa|Pa|kg|h|s|min|小时|天|年|个月|倍|级|档|次|只|盏|台|根)"
)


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
    skip_level = None            # 正在跳过的大节级别
    heading = ""                 # 当前小标题
    section_strong = False       # 当前小节标题是否带强出处
    section_weak = False         # 当前小节标题是否只有弱出处
    lead_strong = False          # 小节内引导语（> / 说明句）是否带强出处
    lead_weak = False            # 小节内引导语是否只有弱出处
    rows = []

    for idx, raw in iter_lines("\n".join(lines), skip_frontmatter=True, skip_fences=True):
        line = raw.strip()
        m = re.match(r"^(#{2,4})\s+(.*)$", line)
        if m:
            level = len(m.group(1))
            title = m.group(2)
            if skip_level is not None and level <= skip_level:
                skip_level = None
            if skip_level is None and (any(k in title for k in SKIP_SECTIONS) or title.strip() == "目录"):
                skip_level = level
                continue
            if skip_level is None:
                heading = title
                section_strong = has_strong(title)
                section_weak = (not section_strong) and has_weak(title)
                lead_strong = False
                lead_weak = False
            continue
        if skip_level is not None:
            continue
        if not line or set(line) <= set("|-: "):
            continue
        if line.startswith("#"):
            continue
        if re.match(r"^-\s+\[.*\]\(#", line):
            continue  # 目录导航行不是判据（标题里的数字只是章节编号/摘要）
        # 小节开头的说明性文字 / 引用块可作为整张表的出处
        if line.startswith(">") or (not line.startswith("|") and line.endswith(("：", ":"))):
            if has_strong(line):
                lead_strong = True
            elif has_weak(line):
                lead_weak = True
            if not has_digit_value(line):
                continue
        if not has_digit_value(line):
            continue
        # 指向 references 的交叉引用句（“详见 references/xxx 第 N 节”）不含判据值，章节号不算数值判据
        if "references/" in line and not UNIT_VALUE.search(CODE_TOKEN.sub(" ", line)):
            continue

        if has_strong(line):
            tier = "line"
        elif has_weak(line):
            tier = "weak"
        elif DISCLAIMER.search(line):
            tier = "noted"
        elif section_strong or lead_strong:
            tier = "section"
        elif section_weak or lead_weak:
            tier = "weak"
        else:
            tier = "pending"
        rows.append((idx, tier, line))
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--list", choices=["none", "file", "weak", "section"], default=None)
    ap.add_argument("--out", default=None)
    ap.add_argument("--strict", action="store_true",
                    help="CI 模式：弱出处、仅文件级出处、全篇无出处的条数超出允许值即退出码 1")
    ap.add_argument("--max-weak", type=int, default=0,
                    help="--strict 下允许的弱出处条数上限（基线棘轮：只应下降，不应上升）")
    args = ap.parse_args()

    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    files = sorted(glob.glob(os.path.join(root, "skills", "*", "SKILL.md")) +
                   glob.glob(os.path.join(root, "skills", "*", "i18n", "SKILL.en.md")) +
                   glob.glob(os.path.join(root, "skills", "*", "references", "*.md")))

    by_content = OrderedDict()
    for f in files:
        content = io.open(f, encoding="utf-8").read()
        by_content.setdefault(content, []).append(f)

    totals = {k: 0 for k in ("line", "section", "weak", "file", "none", "noted")}
    file_counts = {}
    report = []
    detail = []
    report.append("# 数值判据出处审计\n")
    report.append("> 生成命令：`python3 scripts/audit_claims.py --out docs/claims-audit.md`；弱出处基线（棘轮）与口径见 README「校验」节。\n")
    report.append("| 文件 | 条数 | 行内强出处 | 段落强出处 | 弱出处 | 仅文件级 | 无出处 | 已声明未核实/为准 |")
    report.append("|---|---:|---:|---:|---:|---:|---:|---:|")

    for content, paths in by_content.items():
        rel = os.path.relpath(paths[0], root).replace(os.sep, "/")
        rows = classify_file(paths[0])
        # 无行内/段落出处时，若文件有「资料来源」则降为弱出处（file）
        has_src_section = ("资料来源" in content or "参考来源" in content
                           or "## References" in content)
        counts = {"line": 0, "section": 0, "weak": 0, "file": 0, "none": 0, "noted": 0}
        for idx, tier, line in rows:
            if tier == "pending":
                tier = "file" if has_src_section else "none"
            counts[tier] += 1
            if tier in ("weak", "file", "none"):
                detail.append((rel, idx, tier, line))
        file_counts[rel] = counts
        for k in totals:
            totals[k] += counts[k]
        extra = ""
        if len(paths) > 1:
            extra = f"（{len(paths)} 份内容相同，按 1 份计）"
        report.append(
            f"| {rel}{extra} | {len(rows)} | {counts['line']} | {counts['section']} | {counts['weak']} | {counts['file']} | {counts['none']} | {counts['noted']} |"
        )

    # 中英对照去重：SKILL.md 与 i18n/SKILL.en.md 是同一技能同一套判据的平行译本，
    # 弱出处按每技能取两者较大值计一次，避免双语双计；file/none 仍逐文件全量严格检查。
    paired = set()
    dedup_weak = 0
    for rel, counts in file_counts.items():
        if os.path.basename(rel) == "SKILL.md":
            en_rel = os.path.dirname(rel).replace(os.sep, "/") + "/i18n/SKILL.en.md"
            if en_rel in file_counts:
                dedup_weak += max(counts["weak"], file_counts[en_rel]["weak"])
                paired.add(rel)
                paired.add(en_rel)
    dedup_weak += sum(c["weak"] for rel, c in file_counts.items() if rel not in paired)
    raw_weak = totals["weak"]
    totals["weak"] = dedup_weak

    total = sum(totals.values())
    strong = totals["line"] + totals["section"]
    report.append(
        f"| **合计** | **{total}** | **{totals['line']}** | **{totals['section']}** | **{totals['weak']}** | **{totals['file']}** | **{totals['none']}** | **{totals['noted']}** |"
    )
    report.append("")
    report.append(
        f"口径：强出处（行内 {totals['line']} + 段落 {totals['section']}）= {strong} 条（{strong / total:.0%}）；"
        f"弱出处 {totals['weak']} 条（仅有「手册/规范/标准」等泛称，无标准号/表号/条款；中英 SKILL 平行译本按技能去重，逐文件合计 {raw_weak} 条）；"
        f"仅文件级 {totals['file']} 条；完全无出处 {totals['none']} 条；已声明未核实/以手册为准/经验值 {totals['noted']} 条。"
    )

    print("\n".join(report))
    if args.list:
        want = {
            "file": ("file",),
            "weak": ("weak",),
            "none": ("none", "file", "weak"),
            "section": ("section",),
        }[args.list]
        print(f"\n## 明细（tier={args.list}）")
        for rel, idx, tier, line in detail:
            if tier in want:
                print(f"{rel}:{idx} [{tier}] {line[:160]}")

    if args.out:
        with io.open(args.out, "w", encoding="utf-8", newline="\n") as fh:
            fh.write("\n".join(report) + "\n")
            fh.write("\n## 弱出处/仅文件级/无出处条目\n\n")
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
        if totals["weak"] > args.max_weak:
            print("[strict] FAIL: weak-source %d exceeds baseline %d"
                  % (totals["weak"], args.max_weak))
            print("hint: 把弱出处补成标准号/表号/条款，或声明为经验值；基线只降不升")
            sys.exit(1)
        print("[strict] OK: file-level 0, unsourced 0, weak %d/%d"
              % (totals["weak"], args.max_weak))


if __name__ == "__main__":
    main()
