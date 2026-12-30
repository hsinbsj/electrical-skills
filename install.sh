#!/usr/bin/env bash
# =============================================================
# electrical-skills installer (bash / macOS / Linux / Git Bash)
# Usage:
#   ./install.sh                 # detect installed assistants, install at user scope
#   ./install.sh --target claude # install for one target (claude/codex/cursor/gemini/copilot/opencode/all)
#   ./install.sh --scope user    # user (default) or project
# =============================================================
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILLS_SRC="$REPO_DIR/skills"
HOME_DIR="${HOME:-$USERPROFILE}"

# 平台 → 用户级技能目录（项目级目录见 PROJECT_DIRS）
declare -A USER_DIRS=(
  [claude]="$HOME_DIR/.claude/skills"
  [codex]="$HOME_DIR/.codex/skills"
  [cursor]="$HOME_DIR/.cursor/skills"
  [gemini]="$HOME_DIR/.gemini/skills"
  [copilot]="$HOME_DIR/.copilot/skills"
  [opencode]="$HOME_DIR/.config/opencode/skills"
  [agents]="$HOME_DIR/.agents/skills"
)
declare -A PROJECT_DIRS=(
  [claude]=".claude/skills"
  [codex]=".codex/skills"
  [cursor]=".cursor/skills"
  [gemini]=".gemini/skills"
  [copilot]=".github/skills"
  [opencode]=".opencode/skills"
  [agents]=".agents/skills"
)

TARGET="${TARGET:-all}"
SCOPE="${SCOPE:-user}"

# ---------- 参数解析 ----------
while [[ $# -gt 0 ]]; do
  case "$1" in
    --target)
      if [[ $# -lt 2 ]]; then echo "错误: --target 需要一个参数" >&2; exit 1; fi
      TARGET="$2"; shift 2 ;;
    --scope)
      if [[ $# -lt 2 ]]; then echo "错误: --scope 需要一个参数" >&2; exit 1; fi
      SCOPE="$2"; shift 2 ;;
    -h|--help)
      echo "用法: ./install.sh [--target claude|codex|cursor|gemini|copilot|opencode|agents|all] [--scope user|project]"
      exit 0 ;;
    *)
      echo "警告: 忽略未知参数 '$1'" >&2
      shift ;;
  esac
done

# SCOPE 白名单校验（防止拼写错误静默降级）
case "$SCOPE" in
  user|project) ;;
  *) echo "错误: --scope 只接受 user 或 project，当前为 '$SCOPE'" >&2; exit 1 ;;
esac

# ---------- 检查技能目录 ----------
if [[ ! -d "$SKILLS_SRC" ]]; then
  echo "错误: 找不到技能目录 $SKILLS_SRC" >&2
  exit 1
fi

# 平台列表
PLATFORMS=(claude codex cursor gemini copilot opencode agents)
if [[ "$TARGET" != "all" ]]; then
  if [[ -z "${USER_DIRS[$TARGET]:-}" ]]; then
    echo "错误: 未知平台 '$TARGET'，可选: ${PLATFORMS[*]}" >&2
    exit 1
  fi
  PLATFORMS=("$TARGET")
fi

# ---------- 安装 ----------
installed_count=0
for platform in "${PLATFORMS[@]}"; do
  if [[ "$SCOPE" == "project" ]]; then
    dest="${PROJECT_DIRS[$platform]}"
  else
    dest="${USER_DIRS[$platform]}"
  fi
  mkdir -p "$dest"
  for skill_dir in "$SKILLS_SRC"/*/; do
    skill_name="$(basename "$skill_dir")"
    cp -r "$skill_dir" "$dest/$skill_name"
    installed_count=$((installed_count + 1))
  done
  echo "[OK] $platform -> $dest"
done

echo "完成：共安装 ${installed_count} 个技能到 ${#PLATFORMS[@]} 个平台（scope=$SCOPE）"
echo "提示：Claude Code 2.1+ 支持热加载，无需重启；其他工具如未生效请重启会话。"
