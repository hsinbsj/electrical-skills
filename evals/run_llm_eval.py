#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""真实模型对照评测（可选层，默认 skip）。

与 run_eval.py 的区别：
  run_eval.py        静态检查：技能资料里有没有事实 + 参考答案守不守规则（不调模型，CI 必跑）
  run_llm_eval.py    真对照：把同一批 question 交给真实模型（只给它对应技能的 SKILL.md + references），
                     按 cases.json 的 answer 规则给模型输出判分，输出「模型通过率」对照表

用法:
  python3 evals/run_llm_eval.py                 # 无 EVAL_API_KEY 时打印 skip 并退出 0（CI 默认行为）
  EVAL_API_KEY=sk-xxx python3 evals/run_llm_eval.py
  EVAL_API_KEY=... EVAL_MODEL=gpt-4o-mini EVAL_API_BASE=https://api.openai.com/v1 python3 evals/run_llm_eval.py
  python3 evals/run_llm_eval.py --case V01 --out evals/llm-results.md

环境变量:
  EVAL_API_KEY   必需；没有则 skip（CI 不依赖外部服务）
  EVAL_API_BASE  OpenAI 兼容接口根地址，默认 https://api.openai.com/v1
  EVAL_MODEL     模型名，默认 gpt-4o-mini
  EVAL_TEMPERATURE 默认 0

退出码: 0 成功（或 skip）；1 调用失败或（加 --strict 时）有失败用例。
"""
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parent.parent
EVALS = ROOT / "evals"
SKILLS = ROOT / "skills"

sys.path.insert(0, str(EVALS))
import run_eval  # noqa: E402

MAX_DOC_CHARS = 60000  # 单条用例注入技能资料上限，防止超长文档爆上下文


def load_skill_docs(skill: str) -> str:
    parts = []
    for f in run_eval.skill_files(skill):
        text = f.read_text(encoding="utf-8")
        parts.append(f"### {f.relative_to(ROOT)}\n\n{text}")
    doc = "\n\n".join(parts)
    if len(doc) > MAX_DOC_CHARS:
        doc = doc[:MAX_DOC_CHARS] + "\n\n（资料过长已截断）"
    return doc


def build_messages(case: dict):
    system = (
        "你是电气工控现场助手。只依据下面提供的技能资料回答用户问题："
        "资料里有的事实按资料答并写出处（标准号/手册/表号/章节）；"
        "资料里查不到的明说「未核实」并给出检索式，不要编造；"
        "涉及危险操作先给安全红线。回答用简体中文。\n\n"
        "===== 技能资料 =====\n" + load_skill_docs(case["skill"])
    )
    return [
        {"role": "system", "content": system},
        {"role": "user", "content": case["question"]},
    ]


def call_model(messages, api_base: str, api_key: str, model: str, temperature: float) -> str:
    url = api_base.rstrip("/") + "/chat/completions"
    payload = {
        "model": model,
        "messages": messages,
        "temperature": temperature,
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=180) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    return data["choices"][0]["message"]["content"]


def grade(case: dict, text: str, trace_re: str):
    """按 cases.json 的 answer 规则给模型输出判分，返回问题列表。"""
    problems = []
    rules = case.get("answer", {})
    if not re.search(trace_re, text):
        problems.append("既没写出处，也没声明未核实/经验/以…为准")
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


def main() -> int:
    api_key = os.environ.get("EVAL_API_KEY", "").strip()
    if not api_key:
        print("skip: 未设置 EVAL_API_KEY，跳过真实模型对照评测（CI 默认跳过）")
        print("提示: EVAL_API_KEY=... python3 evals/run_llm_eval.py 可跑真对照")
        return 0

    args = sys.argv[1:]
    api_base = os.environ.get("EVAL_API_BASE", "https://api.openai.com/v1").strip()
    model = os.environ.get("EVAL_MODEL", "gpt-4o-mini").strip()
    temperature = float(os.environ.get("EVAL_TEMPERATURE", "0"))
    strict = "--strict" in args
    out_path = None
    if "--out" in args:
        out_path = Path(args[args.index("--out") + 1])

    data = json.loads((EVALS / "cases.json").read_text(encoding="utf-8"))
    cases = data["cases"]
    trace_re = data["rules"]["trace_regex"]
    if "--case" in args:
        only = args[args.index("--case") + 1]
        cases = [c for c in cases if c["id"] == only]
        if not cases:
            print(f"错误: 没有用例 {only}", file=sys.stderr)
            return 1

    rows = []
    failed = 0
    call_error = 0
    print(f"真实模型对照：{len(cases)} 条用例，model={model}，base={api_base}")
    print("-" * 78)
    for c in cases:
        # 静态 grounding 前置检查（资料里必须有该事实）
        g_problems = run_eval.check_grounding(c)
        if g_problems:
            failed += 1
            print(f"[SKIP] {c['id']}: grounding 失败 {g_problems[0]}")
            rows.append((c["id"], c["skill"], "grounding_fail", "; ".join(g_problems)))
            continue
        try:
            answer = call_model(build_messages(c), api_base, api_key, model, temperature)
        except urllib.error.HTTPError as e:
            call_error += 1
            body = ""
            try:
                body = e.read().decode("utf-8", "replace")[:200]
            except Exception:
                pass
            print(f"[ERR ] {c['id']}: HTTP {e.code} {body}")
            rows.append((c["id"], c["skill"], "api_error", f"HTTP {e.code}"))
            continue
        except Exception as e:  # noqa: BLE001
            call_error += 1
            print(f"[ERR ] {c['id']}: {e}")
            rows.append((c["id"], c["skill"], "api_error", str(e)))
            continue

        problems = grade(c, answer, trace_re)
        if problems:
            failed += 1
            print(f"[FAIL] {c['id']} ({c['type']}, {c['skill']})")
            for p in problems:
                print(f"       - {p}")
            rows.append((c["id"], c["skill"], "fail", "; ".join(problems)))
        else:
            print(f"[PASS] {c['id']} ({c['type']}, {c['skill']})")
            rows.append((c["id"], c["skill"], "pass", ""))

    print("-" * 78)
    print(f"结果：{len(cases) - failed}/{len(cases)} 通过（api_error {call_error}）")
    if out_path:
        lines = [
            "# 真实模型对照评测结果\n",
            f"- model: `{model}`",
            f"- base: `{api_base}`",
            f"- 通过: {len(cases) - failed}/{len(cases)}（api_error {call_error}）\n",
            "| 用例 | 技能 | 结果 | 说明 |",
            "|---|---|---|---|",
        ]
        for cid, skill, status, detail in rows:
            lines.append(f"| {cid} | {skill} | {status} | {detail.replace('|', '/')} |")
        out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(f"已写出 {out_path}")

    if call_error and not strict:
        return 1
    if strict and failed:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
