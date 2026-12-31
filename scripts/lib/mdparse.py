#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""共享的 markdown 解析工具。

四个门禁脚本（validate / audit_claims / gen_demo / run_eval）统一用这里的函数，
避免各自手写遍历导致 frontmatter、围栏代码块、CRLF、表格列数处理不一致。

提供的函数：
  split_frontmatter(text) -> (fm, body_start_line, body)
  iter_lines(text, skip_frontmatter=True, skip_fences=False) -> yields (1-based lineno, line)
  iter_tables(text, skip_frontmatter=True) -> yields dict(line, header, rows, h2, h3)
  split_row(line) / is_separator(line)
"""
import re

_SEP_RE = re.compile(r"\|[\s:\-|]+\|?")
_FENCE_RE = re.compile(r"^\s*```")


def split_frontmatter(text):
    """拆分 YAML frontmatter。

    返回 (frontmatter_text 或 None, 正文起始行号 0-based, 正文 text)。
    有开头 `---` 但找不到闭合 `---` 时抛 ValueError。
    """
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, 0, text
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return "\n".join(lines[1:i]), i + 1, "\n".join(lines[i + 1:])
    raise ValueError("frontmatter 未闭合（缺少结束的 ---）")


def iter_lines(text, skip_frontmatter=True, skip_fences=False):
    """逐行产出 (1-based 行号, 原始行文本)。

    skip_frontmatter: 跳过文件开头的 YAML frontmatter 块。
    skip_fences: 跳过 ``` 围栏代码块及其中的内容（围栏行本身也不产出）。
    """
    lines = text.splitlines()
    start = 0
    if skip_frontmatter and lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                start = i + 1
                break
    in_fence = False
    for i in range(start, len(lines)):
        line = lines[i]
        if skip_fences:
            if _FENCE_RE.match(line):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
        yield i + 1, line


def split_row(line):
    """把 markdown 表格行拆成单元格列表；不是表格行返回 None。"""
    s = line.strip()
    if not s.startswith("|"):
        return None
    if s.endswith("|"):
        s = s[:-1]
    return [c.strip() for c in s[1:].split("|")]


def is_separator(line):
    """是否为表格分隔行（| --- | :---: |）。"""
    s = line.strip()
    return bool(s) and s.startswith("|") and _SEP_RE.fullmatch(s) is not None


def iter_tables(text, skip_frontmatter=True):
    """产出 markdown 表格。

    每张表为 dict:
      line   : 表头所在行号（1-based，原文件行号）
      header : 表头单元格列表
      rows   : [(行号, 单元格列表), ...]（列数不齐的行原样保留，由调用方校验）
      h2, h3 : 表格之前最近的 ## / ### 标题文本（不含 # 号）
    自动跳过 frontmatter 与围栏代码块。
    """
    h2 = ""
    h3 = ""
    lines = list(iter_lines(text, skip_frontmatter=skip_frontmatter, skip_fences=True))
    n = len(lines)
    i = 0
    while i < n:
        lineno, raw = lines[i]
        s = raw.strip()
        if s.startswith("## "):
            h2 = s[3:].strip()
        elif s.startswith("### "):
            h3 = s[4:].strip()
        elif s.startswith("|") and i + 1 < n and is_separator(lines[i + 1][1]):
            header = split_row(s)
            rows = []
            j = i + 2
            while j < n and lines[j][1].strip().startswith("|"):
                rows.append((lines[j][0], split_row(lines[j][1])))
                j += 1
            yield {"line": lineno, "header": header, "rows": rows, "h2": h2, "h3": h3}
            i = j
            continue
        i += 1
