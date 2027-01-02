#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 shared/ 下的单一真源同步到各技能副本。

两类共享内容：
1. 整文件同步：shared/safety.md → skills/*/references/safety.md
2. 区块同步：shared/lookup-fallback.md 中的中文块 / 英文块，
   写入各技能 SKILL.md 与 i18n/SKILL.en.md 的
   <!-- shared:lookup-fallback:start --> … <!-- shared:lookup-fallback:end --> 之间
   （技能专属检索渠道写在标记块之外，不受同步影响）

用法:
  python3 scripts/sync_shared.py          # 写入所有副本（覆盖为真源内容）
  python3 scripts/sync_shared.py --check  # 只检查是否一致，不一致退出码 1（CI 用）

说明:
  - 行尾按通用换行比较/写入（LF），与仓库 .gitattributes 缺省行为（git 自动规范化）一致，
    Windows 检出 CRLF 不会误报。
  - 只覆盖已知的共享文件与标记块，不删除技能目录下的其他内容。
"""
import argparse
import re
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"

# 单一真源 → 技能内相对路径（整文件同步）
SHARED_FILES = [
    ("shared/safety.md", "references/safety.md"),
]

# 单一真源 → (语言块标记, 技能内目标文件, 语言)
BLOCK_START = "<!-- shared:lookup-fallback:start -->"
BLOCK_END = "<!-- shared:lookup-fallback:end -->"
SHARED_BLOCKS = [
    ("shared/lookup-fallback.md", "zh", "SKILL.md"),
    ("shared/lookup-fallback.md", "en", "i18n/SKILL.en.md"),
]


def read_norm(path: Path) -> str:
    with open(path, encoding="utf-8", newline=None) as fh:
        return fh.read()


def extract_source_block(text: str, lang: str) -> str:
    """从 shared/lookup-fallback.md 取出 <!-- block:<lang>:start --> 与 end 之间的内容。"""
    m = re.search(
        r"<!-- block:" + re.escape(lang) + r":start -->\n(.*?)\n<!-- block:" + re.escape(lang) + r":end -->",
        text,
        re.S,
    )
    if not m:
        raise ValueError(f"缺少语言块 {lang}")
    return m.group(1).strip("\n")


def split_target(text: str):
    """把目标文件拆成 (前段, 块内内容, 后段)；无标记返回 None。"""
    i = text.find(BLOCK_START)
    j = text.find(BLOCK_END)
    if i == -1 or j == -1 or j < i:
        return None
    return text[: i + len(BLOCK_START)], text[i + len(BLOCK_START) : j], text[j:]


def main() -> int:
    ap = argparse.ArgumentParser(description="同步/检查共享文件单一真源")
    ap.add_argument("--check", action="store_true", help="只检查，不写入")
    args = ap.parse_args()

    bad = 0
    skill_dirs = sorted(d for d in SKILLS.iterdir() if d.is_dir())
    if not skill_dirs:
        print("错误: skills/ 下没有技能目录", file=sys.stderr)
        return 1

    # 1) 整文件同步
    for master_rel, target_rel in SHARED_FILES:
        master = ROOT / master_rel
        if not master.exists():
            print(f"错误: 缺少单一真源 {master_rel}", file=sys.stderr)
            return 1
        want = read_norm(master)
        for sd in skill_dirs:
            target = sd / target_rel
            if args.check:
                if not target.exists():
                    print(f"[MISSING] {target.relative_to(ROOT)}")
                    bad += 1
                    continue
                if read_norm(target) != want:
                    print(f"[DIFF]    {target.relative_to(ROOT)} 与 {master_rel} 不一致")
                    bad += 1
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                with open(target, "w", encoding="utf-8", newline="\n") as fh:
                    fh.write(want)
                print(f"[SYNC]    {target.relative_to(ROOT)}")

    # 2) 标记块同步
    for master_rel, lang, target_rel in SHARED_BLOCKS:
        master = ROOT / master_rel
        if not master.exists():
            print(f"错误: 缺少单一真源 {master_rel}", file=sys.stderr)
            return 1
        want = extract_source_block(read_norm(master), lang)
        for sd in skill_dirs:
            target = sd / target_rel
            if not target.exists():
                print(f"[MISSING] {target.relative_to(ROOT)}")
                bad += 1
                continue
            text = read_norm(target)
            parts = split_target(text)
            if parts is None:
                print(f"[NO-MARK] {target.relative_to(ROOT)} 缺少同步标记块（{BLOCK_START} / {BLOCK_END}）")
                bad += 1
                continue
            head, inner, tail = parts
            if args.check:
                if inner.strip("\n") != want:
                    print(f"[DIFF]    {target.relative_to(ROOT)} 的 {lang} 同步块与 {master_rel} 不一致")
                    bad += 1
            else:
                new_text = head + "\n" + want + "\n" + tail
                with open(target, "w", encoding="utf-8", newline="\n") as fh:
                    fh.write(new_text)
                print(f"[SYNC]    {target.relative_to(ROOT)} ({lang})")

    if args.check:
        if bad:
            print(f"\n不一致 {bad} 处：请运行 python3 scripts/sync_shared.py 后重新提交")
            return 1
        print(f"✅ 共享文件一致（{len(SHARED_FILES)} 个整文件真源 + {len(SHARED_BLOCKS)} 个标记块真源 × {len(skill_dirs)} 个技能）")
        return 0
    print(f"完成：{len(SHARED_FILES)} 个共享文件 + {len(SHARED_BLOCKS)} 个标记块已同步到 {len(skill_dirs)} 个技能")
    return 0


if __name__ == "__main__":
    sys.exit(main())
