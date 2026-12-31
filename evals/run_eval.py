#!/usr/bin/env python3
"""行为评测：断言技能资料里确实有答案（grounding），并对参考答案按规则判分。

用法:
  python3 evals/run_eval.py            # 跑全部用例
  python3 evals/run_eval.py --case V01 # 只跑某一条
  python3 evals/run_eval.py --ids      # 只列用例编号与问题

两部分检查（任一失败即退出码 1，CI 直接标红）:
  1. grounding —— 用例所依赖的事实必须真实存在于对应技能的 SKILL.md / references 里：
     - anchor: 该行必须同时包含全部 expect 词，且不含任何 forbid 词
     - absent: 这些串在技能资料里必须查不到（表外问题，回答只能靠「未核实」兜底）
  2. answer    —— evals/answers/<id>.md 作为参考答案（由助手在加载技能资料后写出）：
     - 全局规则: 必须出现出处词（GB/IEC/手册/表号…）或声明词（未核实/经验/以…为准…）
     - must_all: 全部正则命中; must_any: 至少一条命中; forbid: 一条都不能命中

为什么这样设计: SKILL.md 质量不能只看「有没有出处」，还要看「按它回答，表内问题答得对、
表外问题敢说未核实、危险操作守住红线」。本脚本把这三件事变成可重复执行的断言，
不需要 API key，也不依赖任何外部服务。
"""
import json
import re
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parent.parent
EVALS = ROOT / "evals"
SKILLS = ROOT / "skills"

sys.path.insert(0, str(ROOT / "scripts"))
from lib.mdparse import iter_lines  # noqa: E402


def skill_files(skill: str):
    d = SKILLS / skill
    files = [d / "SKILL.md"]
    refs = d / "references"
    if refs.is_dir():
        files += sorted(refs.glob("*.md"))
    return [f for f in files if f.exists()]


def read_lines(path: Path):
    """返回 [(原始行号, 行文本)]，统一跳过 YAML frontmatter。"""
    return list(iter_lines(path.read_text(encoding="utf-8"), skip_frontmatter=True))


def check_grounding(case: dict):
    """返回问题列表（空表示通过）。"""
    problems = []
    texts = [(f, read_lines(f)) for f in skill_files(case["skill"])]
    g = case.get("grounding", {})

    for tok in g.get("absent", []):
        for f, lines in texts:
            for i, line in lines:
                if tok in line:
                    problems.append(
                        f"absent token {tok!r} 出现在 {f.relative_to(ROOT)}:{i}"
                    )

    if "anchor" in g:
        anchor = g["anchor"]
        hits = []
        for f, lines in texts:
            for i, line in lines:
                if anchor in line:
                    hits.append((f, i, line))
        if not hits:
            problems.append(f"anchor {anchor!r} 在 skills/{case['skill']} 里找不到")
            return problems
        expect = g.get("expect", [])
        forbid = g.get("forbid", [])
        satisfied = False
        for f, i, line in hits:
            if all(t in line for t in expect):
                satisfied = True
            for t in forbid:
                if t in line:
                    problems.append(
                        f"forbid token {t!r} 出现在锚点行 {f.relative_to(ROOT)}:{i}"
                    )
        if not satisfied:
            problems.append(
                f"没有一行锚点同时包含全部 expect {expect}"
            )
    return problems


def check_answer(case: dict, trace_re: str):
    """返回问题列表（空表示通过）。"""
    problems = []
    ans_path = EVALS / "answers" / f"{case['id']}.md"
    if not ans_path.exists():
        return [f"缺少参考答案 {ans_path.relative_to(ROOT)}"]
    text = ans_path.read_text(encoding="utf-8")

    rules = case.get("answer", {})
    if not re.search(trace_re, text):
        problems.append("既没写出处（GB/手册/表号…），也没声明（未核实/经验/以…为准）")
    for pat in rules.get("must_all", []):
        if not re.search(pat, text):
            problems.append(f"must_all 未命中: {pat}")
    any_rules = rules.get("must_any", [])
    if any_rules and not any(re.search(p, text) for p in any_rules):
        problems.append(f"must_any 全部未命中: {any_rules}")
    for pat in rules.get("forbid", []):
        m = re.search(pat, text)
        if m:
            problems.append(f"forbid 命中: {pat} -> {m.group(0)[:30]!r}")
    return problems


def main():
    args = sys.argv[1:]
    data = json.loads((EVALS / "cases.json").read_text(encoding="utf-8"))
    cases = data["cases"]
    trace_re = data["rules"]["trace_regex"]

    if "--ids" in args:
        for c in cases:
            print(f"{c['id']:>4}  [{c['type']:<8}] {c['skill']:<30} {c['question']}")
        return 0

    only = None
    if "--case" in args:
        only = args[args.index("--case") + 1]
        cases = [c for c in cases if c["id"] == only]

    total = len(cases)
    failed = 0
    print(f"行为评测：{total} 条用例（grounding + 参考答案判分）")
    print("-" * 78)
    for c in cases:
        problems = check_grounding(c) + check_answer(c, trace_re)
        if problems:
            failed += 1
            print(f"[FAIL] {c['id']} ({c['type']}, {c['skill']})")
            for p in problems:
                print(f"       - {p}")
        else:
            print(f"[PASS] {c['id']} ({c['type']}, {c['skill']})")
    print("-" * 78)
    print(f"结果：{total - failed}/{total} 通过" + ("" if not failed else f"，{failed} 条失败"))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
