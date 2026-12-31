# -*- coding: utf-8 -*-
"""scripts/lib/mdparse.py 的边界用例测试。

覆盖 4 类边界：有 frontmatter、有 fenced code、CRLF、表格列数不齐。
运行：python -m pytest tests -q
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from lib.mdparse import (  # noqa: E402
    is_separator,
    iter_lines,
    iter_tables,
    split_frontmatter,
    split_row,
)


# ---------- 1. frontmatter ----------

def test_split_frontmatter_present():
    text = "---\nname: demo\ndescription: x\n---\n# Title\nbody\n"
    fm, body_start, body = split_frontmatter(text)
    assert "name: demo" in fm
    assert body_start == 4
    assert body.startswith("# Title")


def test_split_frontmatter_absent():
    text = "# Title\nbody\n"
    fm, body_start, body = split_frontmatter(text)
    assert fm is None
    assert body_start == 0
    assert body == text


def test_split_frontmatter_unclosed_raises():
    import pytest

    with pytest.raises(ValueError):
        split_frontmatter("---\nname: demo\n# no closing\n")


def test_iter_lines_skips_frontmatter():
    text = "---\nname: demo\n---\nline one\nline two\n"
    got = list(iter_lines(text, skip_frontmatter=True))
    assert [l for _, l in got] == ["line one", "line two"]
    assert [n for n, _ in got] == [4, 5]


# ---------- 2. fenced code ----------

def test_fenced_code_is_skipped_and_table_inside_ignored():
    text = (
        "# Doc\n\n"
        "```markdown\n"
        "| 代码 | 含义 | 处理 |\n"
        "| --- | --- | --- |\n"
        "| E01 | 假表 | 不应被解析 |\n"
        "```\n\n"
        "## 1. 品牌A\n\n"
        "### 系列X\n\n"
        "| 代码 | 含义 | 处理 |\n"
        "| --- | --- | --- |\n"
        "| E02 | 真表 | 应被解析 |\n"
    )
    tables = list(iter_tables(text))
    assert len(tables) == 1
    assert tables[0]["header"] == ["代码", "含义", "处理"]
    assert tables[0]["rows"] == [(15, ["E02", "真表", "应被解析"])]
    assert tables[0]["h2"] == "1. 品牌A"
    assert tables[0]["h3"] == "系列X"

    lines = list(iter_lines(text, skip_fences=True))
    assert all("假表" not in line for _, line in lines)


# ---------- 3. CRLF ----------

def test_crlf_frontmatter_and_tables():
    text = (
        "---\r\n"
        "name: demo\r\n"
        "---\r\n"
        "## 品牌B\r\n"
        "### 系列Y\r\n"
        "| 代码 | 含义 | 处理 |\r\n"
        "| --- | --- | --- |\r\n"
        "| E10 | 过流 | 查手册 |\r\n"
    )
    tables = list(iter_tables(text))
    assert len(tables) == 1
    assert tables[0]["header"] == ["代码", "含义", "处理"]
    assert tables[0]["rows"][0][1] == ["E10", "过流", "查手册"]
    assert tables[0]["h2"] == "品牌B"
    assert tables[0]["h3"] == "系列Y"


# ---------- 4. 表格列数不齐 ----------

def test_ragged_table_rows_are_preserved_for_caller():
    text = (
        "## 品牌C\n\n"
        "### 系列Z\n\n"
        "| 代码 | 含义 | 处理 |\n"
        "| --- | --- | --- |\n"
        "| E20 | 少一列 |\n"
        "| E21 | 正常 | 换模块 | 多一列 |\n"
    )
    tables = list(iter_tables(text))
    assert len(tables) == 1
    rows = tables[0]["rows"]
    assert len(rows[0][1]) == 2   # 少一列：原样保留，交给调用方报错
    assert len(rows[1][1]) == 4   # 多一列：原样保留
    assert len(tables[0]["header"]) == 3


def test_split_row_and_separator():
    assert split_row("| a | b | c |") == ["a", "b", "c"]
    assert split_row("| a | b | c") == ["a", "b", "c"]
    assert split_row("not a row") is None
    assert is_separator("| --- | :---: | ---: |")
    assert not is_separator("| a | b |")
