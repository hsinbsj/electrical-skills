#!/usr/bin/env bash
# =============================================================
# electrical-skills installer (bash / macOS / Linux / Git Bash)
# Usage:
#   ./install.sh                 # install into every supported user-level skills directory
#   ./install.sh --target claude # install for one target (claude/codex/cursor/gemini/copilot/opencode/agents/all)
#   ./install.sh --scope project # user (default) or project
# One-liner (outside a clone the script downloads the main branch by itself):
#   curl -fsSL https://raw.githubusercontent.com/hsinbsj/electrical-skills/main/install.sh | bash
# =============================================================
set -euo pipefail

REPO_SLUG="hsinbsj/electrical-skills"
BRANCH="main"

SCRIPT_PATH="${BASH_SOURCE[0]:-$0}"
SCRIPT_DIR="$(cd "$(dirname "$SCRIPT_PATH")" 2>/dev/null && pwd || pwd)"
SKILLS_SRC="$SCRIPT_DIR/skills"
HOME_DIR="${HOME:-$USERPROFILE}"
TMP_DIR=""

cleanup() {
  if [[ -n "$TMP_DIR" && -d "$TMP_DIR" ]]; then
    rm -rf "$TMP_DIR"
  fi
}
trap cleanup EXIT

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
      echo "也可通过管道运行（无需先克隆）: curl -fsSL https://raw.githubusercontent.com/$REPO_SLUG/main/install.sh | bash -s -- --target claude"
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

# ---------- 通过管道运行时，下载 main 分支源码 ----------
download_skills() {
  local url="https://github.com/${REPO_SLUG}/archive/refs/heads/${BRANCH}.tar.gz"
  local found
  TMP_DIR="$(mktemp -d)"
  echo "本地未找到 skills/ 目录（可能是管道方式运行），下载 ${BRANCH} 分支源码……" >&2
  # 在临时目录内用相对文件名调用 curl/tar，避免 Git Bash 下绝对路径被转换成 C:/... 导致 tar 解析失败
  pushd "$TMP_DIR" >/dev/null
  if command -v curl >/dev/null 2>&1; then
    curl -fsSL "$url" -o repo.tar.gz
  elif command -v wget >/dev/null 2>&1; then
    wget -qO repo.tar.gz "$url"
  else
    popd >/dev/null
    echo "错误: 需要 curl 或 wget 才能下载仓库；或先 git clone https://github.com/${REPO_SLUG}.git 后在仓库目录运行 ./install.sh" >&2
    exit 1
  fi
  if ! tar -xzf repo.tar.gz; then
    popd >/dev/null
    echo "错误: 源码包解压失败" >&2
    exit 1
  fi
  popd >/dev/null
  found="$(find "$TMP_DIR" -maxdepth 2 -type d -name skills -print -quit)"
  if [[ -z "$found" || ! -d "$found" ]]; then
    echo "错误: 下载的源码包里没有 skills/ 目录" >&2
    exit 1
  fi
  SKILLS_SRC="$found"
}

# ---------- 检查技能目录 ----------
if [[ ! -d "$SKILLS_SRC" ]]; then
  download_skills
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
    # 复制目录内容而不是目录本身：重复安装时覆盖同名文件，不会产生 <skill>/<skill>/ 嵌套
    mkdir -p "$dest/$skill_name"
    cp -R "$skill_dir"/. "$dest/$skill_name"/
    installed_count=$((installed_count + 1))
  done
  echo "[OK] $platform -> $dest"
done

echo "完成：共安装 ${installed_count} 个技能到 ${#PLATFORMS[@]} 个平台（scope=$SCOPE）"
echo "提示：若目标工具未立即识别新技能，重启该工具会话即可。"
