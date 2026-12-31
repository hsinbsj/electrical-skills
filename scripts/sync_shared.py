#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 shared/ 下的单一真源同步到各技能的 references/ 副本。

单一真源：shared/safety.md → skills/*/references/safety.md

用法:
  python3 scripts/sync_shared.py          # 写入所有副本（覆盖为真源内容）
  python3 scripts/sync_shared.py --check  # 只检查是否一致，不一致退出码 1（CI 用）

说明:
  - 行尾按通用换行比较/写入（LF），与仓库 .gitattributes 缺省行为（git 自动规范化）一致，
    Windows 检出 CRLF 不会误报。
  - 只覆盖已知的共享文件，不删除技能目录下的其他文件。
"""
import argparse
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"

# 单一真源 → 技能内相对路径
SHARED_FILES = [
    ("shared/safety.md", "references/safety.md"),
]


def read_norm(path: Path) -> str:
    with open(path, encoding="utf-8", newline=None) as fh:
        return fh.read()


def targets_for(rel: str):
    return sorted(SKILLS.glob(f"*/{rel}"))


def main() -> int:
    ap = argparse.ArgumentParser(description="同步/检查共享文件单一真源")
    ap.add_argument("--check", action="store_true", help="只检查，不写入")
    args = ap.parse_args()

    bad = 0
    for master_rel, target_rel in SHARED_FILES:
        master = ROOT / master_rel
        if not master.exists():
            print(f"错误: 缺少单一真源 {master_rel}", file=sys.stderr)
            return 1
        want = read_norm(master)
        skill_dirs = sorted(d for d in SKILLS.iterdir() if d.is_dir())
        if not skill_dirs:
            print("错误: skills/ 下没有技能目录", file=sys.stderr)
            return 1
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

    if args.check:
        if bad:
            print(f"\n不一致 {bad} 处：请运行 python3 scripts/sync_shared.py 后重新提交")
            return 1
        print(f"✅ 共享文件一致（{len(SHARED_FILES)} 个真源 × {len(skill_dirs)} 个技能）")
        return 0
    print(f"完成：{len(SHARED_FILES)} 个共享文件已同步到 {len(skill_dirs)} 个技能")
    return 0


if __name__ == "__main__":
    sys.exit(main())
