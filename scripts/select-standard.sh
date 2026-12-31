#!/usr/bin/env bash
# =============================================================
# select-standard: 选择 electrical-skills 判据参照的标准体系
# 用法:
#   scripts/select-standard.sh                       # 交互式菜单（直接回车 = 1 IEC 国际，默认）
#   scripts/select-standard.sh --profile iec --yes   # 非交互指定: iec / gb / nec / en / skip
#   scripts/select-standard.sh --scope project       # 与 install.sh 一致的 scope（user/project）
#   scripts/select-standard.sh --target agents       # 只处理一个平台（默认全部已安装平台）
# 环境变量: ELECTRICAL_SKILLS_PROFILE=iec 等价于 --profile iec --yes
# 原则: 只插入/移除标注块与对照说明，绝不修改任何判据数值；可反复重跑（幂等）。
# 兼容 macOS 自带 bash 3.2：不用关联数组、不用 mapfile。
# =============================================================
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
STD_SRC="$SCRIPT_DIR/../standards"

HOME_DIR="${HOME:-$USERPROFILE}"
SCOPE="${SCOPE:-user}"
TARGET=""
PROFILE="${ELECTRICAL_SKILLS_PROFILE:-}"
YES=0

# ---------- 参数解析 ----------
while [[ $# -gt 0 ]]; do
  case "$1" in
    --profile)
      if [[ $# -lt 2 ]]; then echo "错误: --profile 需要一个参数（iec/gb/nec/en/skip）" >&2; exit 1; fi
      PROFILE="$2"; shift 2 ;;
    --scope)
      if [[ $# -lt 2 ]]; then echo "错误: --scope 需要一个参数（user/project）" >&2; exit 1; fi
      SCOPE="$2"; shift 2 ;;
    --target)
      if [[ $# -lt 2 ]]; then echo "错误: --target 需要一个参数" >&2; exit 1; fi
      TARGET="$2"; shift 2 ;;
    --yes|-y)
      YES=1; shift ;;
    -h|--help)
      echo "用法: scripts/select-standard.sh [--profile iec|gb|nec|en|skip] [--scope user|project] [--target claude|codex|cursor|gemini|copilot|opencode|agents|all] [--yes]"
      echo "  交互式运行时不带参数即可；直接回车选择默认体系 iec（IEC 国际参照）。"
      echo "  作用: 在已安装技能的 SKILL.md 顶部插入/移除体系标注块（幂等），并在 electrical-skills-standards/PROFILE.md 记录选择。"
      echo "  红线: 不修改任何判据数值。"
      exit 0 ;;
    *)
      echo "警告: 忽略未知参数 '$1'" >&2; shift ;;
  esac
done

case "$SCOPE" in
  user|project) ;;
  *) echo "错误: --scope 只接受 user 或 project，当前为 '$SCOPE'" >&2; exit 1 ;;
esac

# ---------- 平台目录映射（与 install.sh 保持一致） ----------
PLATFORMS=(claude codex cursor gemini copilot opencode agents)

user_dir_for() {
  case "$1" in
    claude)   echo "$HOME_DIR/.claude/skills" ;;
    codex)    echo "$HOME_DIR/.codex/skills" ;;
    cursor)   echo "$HOME_DIR/.cursor/skills" ;;
    gemini)   echo "$HOME_DIR/.gemini/skills" ;;
    copilot)  echo "$HOME_DIR/.copilot/skills" ;;
    opencode) echo "$HOME_DIR/.config/opencode/skills" ;;
    agents)   echo "$HOME_DIR/.agents/skills" ;;
    *)        return 1 ;;
  esac
}

project_dir_for() {
  case "$1" in
    claude)   echo ".claude/skills" ;;
    codex)    echo ".codex/skills" ;;
    cursor)   echo ".cursor/skills" ;;
    gemini)   echo ".gemini/skills" ;;
    copilot)  echo ".github/skills" ;;
    opencode) echo ".opencode/skills" ;;
    agents)   echo ".agents/skills" ;;
    *)        return 1 ;;
  esac
}

dir_for() {
  if [[ "$SCOPE" == "project" ]]; then
    project_dir_for "$1"
  else
    user_dir_for "$1"
  fi
}

is_platform() {
  local p
  for p in "${PLATFORMS[@]}"; do
    if [[ "$p" == "$1" ]]; then return 0; fi
  done
  return 1
}

# 判断某技能目录是否属于本仓库（按 v0.12.0 起的统一免责声明行识别）
is_our_skill() {
  grep -q "本技能仅整理公开标准与经验资料供参考\|region-profile" "$1/SKILL.md" 2>/dev/null
}

# ---------- 交互式菜单（默认 1 = IEC 国际） ----------
if [[ -z "$PROFILE" ]]; then
  if [[ "$YES" == "1" ]]; then
    PROFILE="iec"
    echo "非交互模式且未指定 --profile，采用默认体系: iec（IEC 国际参照）"
  elif [[ -t 0 ]]; then
    echo ""
    echo "请选择判据参照的标准体系（直接回车 = 1）:"
    echo "  [1] IEC 国际（默认，全球通用）"
    echo "  [2] 中国大陆 GB（仓库基线）"
    echo "  [3] 北美 NEC / NFPA 70"
    echo "  [4] 欧洲 EN / BS 7671"
    echo "  [5] 跳过（不改动，可稍后重跑本脚本）"
    printf "选择 [1-5]: "
    read -r ans || ans=""
    case "$ans" in
      ""|1) PROFILE="iec" ;;
      2)    PROFILE="gb" ;;
      3)    PROFILE="nec" ;;
      4)    PROFILE="en" ;;
      5)    echo "已跳过，未做任何改动。"; exit 0 ;;
      *)    echo "错误: 无效选择 '$ans'" >&2; exit 1 ;;
    esac
  else
    echo "提示: 非交互环境且未指定体系，跳过标准体系选择（默认参照 IEC 国际）。可重跑 scripts/select-standard.sh 选择。" >&2
    exit 0
  fi
fi

case "$PROFILE" in
  iec|gb|nec|en|skip) ;;
  *) echo "错误: --profile 只接受 iec / gb / nec / en / skip，当前为 '$PROFILE'" >&2; exit 1 ;;
esac

if [[ "$PROFILE" == "skip" ]]; then
  echo "已跳过，未做任何改动。"
  exit 0
fi

# ---------- 确定目标平台 ----------
if [[ -n "$TARGET" && "$TARGET" != "all" ]]; then
  if ! is_platform "$TARGET"; then
    echo "错误: 未知平台 '$TARGET'，可选: ${PLATFORMS[*]} / all" >&2
    exit 1
  fi
  PLATFORMS=("$TARGET")
elif [[ -n "$TARGET" && "$TARGET" == "all" ]]; then
  :
else
  # 默认：只处理已安装本仓库技能的平台目录
  DETECTED=()
  for p in "${PLATFORMS[@]}"; do
    d="$(dir_for "$p")"
    found=0
    if [[ -d "$d" ]]; then
      for s in "$d"/*/; do
        [[ -d "$s" && -f "$s/SKILL.md" ]] || continue
        if is_our_skill "$s"; then found=1; break; fi
      done
    fi
    if [[ "$found" == "1" ]]; then DETECTED+=("$p"); fi
  done
  if [[ ${#DETECTED[@]} -eq 0 ]]; then
    echo "错误: 未在任何平台目录找到本仓库技能（scope=$SCOPE）。请先用 install.sh 安装，或用 --target/--scope 指定位置。" >&2
    exit 1
  fi
  PLATFORMS=("${DETECTED[@]}")
fi

# ---------- 体系标注块 ----------
BLOCK_TITLE_IEC="标准体系：IEC 国际参照（默认）"
BLOCK_BODY_IEC="等同采用 IEC 的中国标准（如电缆载流量 GB/T 16895.6-2014 ≡ IEC 60364-5-52:2009）数值与 IEC 一致，可国际参考；照明、防雷、应急照明等中国自有规范的数值仅适用于中国大陆。国际对照方向：防雷 IEC 62305、室内照明 EN 12464-1、应急照明 EN 1838 / IEC 60364-5-56。跨体系只对照标准编号、不做数值换算（对照表见安装目录 electrical-skills-standards/cross-reference.md）。切换体系：重跑 scripts/select-standard.sh（Windows: scripts/select-standard.ps1）。"
BLOCK_TITLE_GB="标准体系：中国大陆 GB"
BLOCK_BODY_GB="判据数值按中国现行国家标准（GB / GB/T 及强制性工程建设规范）整理，仅适用于中国大陆；其他地区请对照 IEC / EN / NEC 等当地标准。切换体系：重跑 scripts/select-standard.sh（Windows: scripts/select-standard.ps1）。"
BLOCK_TITLE_NEC="标准体系：北美 NEC（NFPA 70）参照"
BLOCK_BODY_NEC="本套技能整理自中国 GB / IEC 体系资料；电缆载流量等北美数值未转录，请对照 NEC（NFPA 70）及当地法规。照明、防雷、应急照明等中国规范数值仅适用于中国大陆（国际对照：防雷 IEC 62305、照明 EN 12464-1）。跨体系只对照标准编号、不做数值换算（对照表见安装目录 electrical-skills-standards/cross-reference.md）。切换体系：重跑 scripts/select-standard.sh（Windows: scripts/select-standard.ps1）。"
BLOCK_TITLE_EN="标准体系：欧洲 EN / BS 7671 参照"
BLOCK_BODY_EN="本套技能整理自中国 GB / IEC 体系资料；低压装置对照 BS 7671，防雷对照 IEC/EN 62305，室内照明对照 EN 12464-1，应急照明对照 EN 1838；本仓库未转录上述体系的数值。照明、防雷、应急照明等中国规范数值仅适用于中国大陆。跨体系只对照标准编号、不做数值换算（对照表见安装目录 electrical-skills-standards/cross-reference.md）。切换体系：重跑 scripts/select-standard.sh（Windows: scripts/select-standard.ps1）。"

case "$PROFILE" in
  iec) BLOCK_TITLE="$BLOCK_TITLE_IEC"; BLOCK_BODY="$BLOCK_BODY_IEC" ;;
  gb)  BLOCK_TITLE="$BLOCK_TITLE_GB";  BLOCK_BODY="$BLOCK_BODY_GB"  ;;
  nec) BLOCK_TITLE="$BLOCK_TITLE_NEC"; BLOCK_BODY="$BLOCK_BODY_NEC" ;;
  en)  BLOCK_TITLE="$BLOCK_TITLE_EN";  BLOCK_BODY="$BLOCK_BODY_EN"  ;;
esac

# ---------- CRLF 显式管理 ----------
# 不同 awk/sed 实现对 \r 的读写行为不一致（MSYS 剥 \r、BSD sed 不认替换里的 \r），
# 因此统一策略：探测用 tr（二进制安全）；处理一律在 LF 空间进行；
# 输出端用 awk 显式补 \r（awk 字符串 \r 转义在各实现均可靠）。

# $1 = 文件；返回 0 表示文件含 CR（按 CRLF 处理）
has_crlf() {
  [ "$(tr -cd '\r' < "$1" | wc -c)" -gt 0 ]
}

# $1 = 文件；$2 = 0/1 输出是否统一为 CRLF（会整体归一，不保留混合换行）
finalize_crlf() {
  if [[ "$2" == "1" ]]; then
    awk '{sub(/\r$/, ""); printf "%s\r\n", $0}' "$1" > "$1.tmp2" && mv "$1.tmp2" "$1"
  else
    awk '{sub(/\r$/, ""); printf "%s\n", $0}' "$1" > "$1.tmp2" && mv "$1.tmp2" "$1"
  fi
}

# $1 = SKILL.md；$2 = 标注块文件（LF）；$3 = 0/1 输出 CRLF
# 幂等：先移除旧标注块（如有），再在免责声明行（回退：第一个一级标题）之后插入新块
apply_block() {
  awk -v crlf="$3" '
    function emit(s) {
      if (crlf == "1") printf "%s\r\n", s; else printf "%s\n", s
    }
    FNR == NR { block[++n] = $0; next }
    {
      line = $0; sub(/\r$/, "", line)
      if (line ~ /<!-- region-profile:start -->/) { skip = 1; next }
      if (skip) {
        if (line ~ /<!-- region-profile:end -->/) { skip = 0; skipblank = 1 }
        next
      }
      if (skipblank && line ~ /^[[:space:]]*$/) { next }
      skipblank = 0
      if (!inserted && line ~ /^> \*\*免责声明\*\*/) {
        emit(line); emit("")
        for (i = 1; i <= n; i++) emit(block[i])
        emit("")
        inserted = 1; skipblank = 1; next
      }
      if (!inserted && line ~ /^# /) {
        emit(line); emit("")
        for (i = 1; i <= n; i++) emit(block[i])
        emit("")
        inserted = 1; skipblank = 1; next
      }
      emit(line)
    }
  ' "$2" "$1" > "$1.tmp" && mv "$1.tmp" "$1"
}

STAMP="$(date '+%Y-%m-%d %H:%M %Z')"
PLATFORM_LIST="${PLATFORMS[*]}"

# 标注块临时文件：只创建一次，循环内用 > 截断复用；结尾清理失败不中止（受限环境/沙箱下 rm 可能不可用）
BLOCK_FILE="$(mktemp "${TMPDIR:-/tmp}/esk_block.XXXXXX")"

changed_total=0
for platform in "${PLATFORMS[@]}"; do
  dest="$(dir_for "$platform")"
  if [[ ! -d "$dest" ]]; then
    echo "跳过 $platform: 目录不存在 $dest"
    continue
  fi
  std_dest="$dest/electrical-skills-standards"
  mkdir -p "$std_dest"
  if [[ -d "$STD_SRC" && -f "$STD_SRC/cross-reference.md" ]]; then
    cp "$STD_SRC/cross-reference.md" "$std_dest/cross-reference.md"
  fi

  count=0
  for s in "$dest"/*/; do
    [[ -d "$s" && -f "$s/SKILL.md" ]] || continue
    is_our_skill "$s" || continue
    skill_md="$s/SKILL.md"
    crlf=0
    if has_crlf "$skill_md"; then crlf=1; fi

    if [[ "$PROFILE" == "gb" ]]; then
      if grep -q "region-profile:end" "$skill_md"; then
        awk -v crlf="$crlf" '
          function emit(s) {
            if (crlf == "1") printf "%s\r\n", s; else printf "%s\n", s
          }
          {
            line = $0; sub(/\r$/, "", line)
            if (line ~ /<!-- region-profile:start -->/) { skip = 1; next }
            if (skip) {
              if (line ~ /<!-- region-profile:end -->/) { skip = 0; skipblank = 1 }
              next
            }
            if (skipblank && line ~ /^[[:space:]]*$/) { next }
            skipblank = 0
            emit(line)
          }
        ' "$skill_md" > "$skill_md.tmp" && mv "$skill_md.tmp" "$skill_md"
        count=$((count+1))
      fi
    else
      {
        echo "<!-- region-profile:start -->"
        echo "> **$BLOCK_TITLE**"
        echo "> $BLOCK_BODY"
        echo "<!-- region-profile:end -->"
      } > "$BLOCK_FILE"
      apply_block "$skill_md" "$BLOCK_FILE" "$crlf"
      count=$((count+1))
    fi
  done

  cat > "$std_dest/PROFILE.md" <<PROFILE_EOF
# electrical-skills 标准体系选择记录

- **当前体系**：$PROFILE
- **设置时间**：$STAMP
- **设置范围**：scope=$SCOPE；平台：$PLATFORM_LIST
- **切换方式**：重跑 \`scripts/select-standard.sh\`（Windows: \`scripts/select-standard.ps1\`）
- 体系含义与对照方向见本目录 \`cross-reference.md\`；该选择只影响标注与对照说明，不影响任何判据数值。
PROFILE_EOF

  echo "[OK] $platform -> $dest（$count 个技能标注为 $PROFILE）"
  changed_total=$((changed_total+count))
done

rm -f "$BLOCK_FILE" 2>/dev/null || true

if [[ "$PROFILE" == "gb" ]]; then
  echo "完成：已恢复中国大陆 GB 基线（移除体系标注块），共处理 $changed_total 个技能。"
else
  echo "完成：已按 $PROFILE 体系标注 $changed_total 个技能（未改动任何判据数值）。"
fi
echo "提示：AI 助手需重启会话才会重新读取 SKILL.md。"
