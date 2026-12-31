#!/usr/bin/env python3
"""electrical-skills 合规验证器。

检查内容：
1. 每个技能目录必须有 SKILL.md 且含合法 YAML frontmatter（name/description 必填）
2. 所有 markdown 文件必须为 UTF-8 且可正常解码
3. references 目录存在且非空
4. 全库敏感信息扫描：私有路径、个人信息、内部标记（可配置白名单）
5. 仓库不含机密关键词

用法: python3 scripts/validate.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"

# 敏感模式：命中即告警（作为开源仓库不允许出现）
SENSITIVE_PATTERNS = [
    (r"changtao", "作者私有标识"),
    (r"李长涛|长涛", "作者真实姓名"),
    (r"\.workbuddy", "本机私有工具路径"),
    (r"_skillhub", "私有技能元数据"),
    (r"[Cc]:\\\\Users\\\\[^\\\\]+", "本机用户目录路径"),
    (r"sk-[A-Za-z0-9]{20,}", "疑似 API 密钥"),
    (r"password\s*=\s*['\"][^'\"]+['\"]", "疑似密码"),
]

errors, warnings = [], []


def check_frontmatter(path: Path, expected_name: str = "") -> bool:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        errors.append(f"{path}: SKILL.md 必须以 YAML frontmatter 开头")
        return False
    # 提取 frontmatter 块
    m = re.match(r"^---\s*\n(.*?)\n---", text, re.S)
    if not m:
        errors.append(f"{path}: frontmatter 未闭合")
        return False
    fm = m.group(1)
    for field in ("name:", "description:"):
        if not re.search(rf"^{field}", fm, re.M):
            errors.append(f"{path}: 缺少必填字段 {field}")
    # name 与目录名一致性 + kebab-case 规范（Agent Skills 约定）
    nm = re.search(r"^name:\s*(\S+)\s*$", fm, re.M)
    if nm:
        name_val = nm.group(1)
        if expected_name and name_val != expected_name:
            errors.append(f"{path}: frontmatter name '{name_val}' 与目录名 '{expected_name}' 不一致")
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,63}", name_val):
            errors.append(f"{path}: name '{name_val}' 不符合 kebab-case 规范（小写字母/数字/连字符，≤64 字符）")
        elif "--" in name_val or name_val.startswith("-") or name_val.endswith("-"):
            errors.append(f"{path}: name '{name_val}' 不符合规范（禁双连字符、首尾连字符）")
    # description 必须单物理行（多行块标量在部分运行时加载失败）且 ≥120 字符（触发信息量下限）
    dm = re.search(r"^description:\s*(.+)$", fm, re.M)
    if dm:
        desc_val = dm.group(1).strip()
        if desc_val in ("|", ">", "|-", ">-") or desc_val == "":
            errors.append(f"{path}: description 必须为单物理行，禁止 YAML 块标量")
        elif len(desc_val) < 120:
            errors.append(f"{path}: description 仅 {len(desc_val)} 字符，低于 120 字符下限（触发信息不足）")
        elif len(desc_val) > 1024:
            errors.append(f"{path}: description 超过 1024 字符（当前 {len(desc_val)}）")
    return True


def check_unknown_lookup(path: Path, skill_name: str) -> None:
    """每个技能必须包含「查不到时怎么办」小节（本地资料未覆盖时先查官方手册/国标，查不到明说未核实）。"""
    text = path.read_text(encoding="utf-8")
    m = re.search(r"^## 查不到时怎么办\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not m:
        errors.append(f"{path}: 缺少「## 查不到时怎么办」小节（检索规则是每个技能的必填项）")
        return
    body = m.group(1)
    for kw in ("未核实", "手册", "出处"):
        if kw not in body:
            errors.append(f"{path}: 「查不到时怎么办」小节缺少关键要求 '{kw}'")


def validate():
    if not SKILLS_DIR.exists():
        errors.append(f"缺少技能目录: {SKILLS_DIR}")
        return
    for skill_dir in sorted(SKILLS_DIR.iterdir()):
        if not skill_dir.is_dir():
            continue
        skill_name = skill_dir.name
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.exists():
            errors.append(f"{skill_name}: 缺少 SKILL.md")
            continue
        check_frontmatter(skill_md, skill_name)
        check_unknown_lookup(skill_md, skill_name)
        # references 非空
        refs = skill_dir / "references"
        if not refs.exists() or not any(refs.iterdir()):
            warnings.append(f"{skill_name}: references 目录为空或不存在")

    # 全库扫描（覆盖 markdown/脚本/配置；排除验证器与批注工具自身——它们的源码必然包含敏感模式定义文本）
    SKIP_SELF = {"validate.py"}
    scanned = 0
    for f in sorted(ROOT.rglob("*")):
        if ".git" in f.parts or not f.is_file():
            continue
        if f.suffix.lower() not in (".md", ".py", ".sh", ".ps1", ".yml", ".yaml", ".html", ".js", ".gitignore") and f.name != ".gitignore":
            continue
        if f.name in SKIP_SELF:
            continue
        try:
            text = f.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            errors.append(f"{f}: 非 UTF-8 编码")
            continue
        scanned += 1
        for pattern, desc in SENSITIVE_PATTERNS:
            m = re.search(pattern, text)
            if m and should_report(f, m.group(0)):
                errors.append(f"{f}: 命中敏感模式 [{desc}]: {m.group(0)[:60]}")

    # 输出
    for w in warnings:
        print(f"  ⚠️  {w}")
    if errors:
        for e in errors:
            print(f"  ❌  {e}")
        print(f"\n共 {len(errors)} 个错误，{len(warnings)} 个警告 — 验证失败（扫描 {scanned} 个文件）")
        sys.exit(1)
    if warnings:
        # 运营门禁要求 0 错误 0 警告：存在警告同样判失败
        print(f"\n共 {len(warnings)} 个警告 — 验证失败（要求 0 警告，扫描 {scanned} 个文件）")
        sys.exit(1)
    print(f"✅ 合规验证通过：{len([d for d in SKILLS_DIR.iterdir() if d.is_dir()])} 个技能，0 错误，0 警告（扫描 {scanned} 个文件）")
    sys.exit(0)


def should_report(f: Path, matched: str) -> bool:
    """判断该敏感词命中是否需要上报（返回 True=上报）。README 内容说明中的否定句属于正常措辞，放行。"""
    if f.name == "README.md" and "不包含任何特定工厂" in matched:
        return False
    return True


if __name__ == "__main__":
    validate()