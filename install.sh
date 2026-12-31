#!/usr/bin/env bash
# =============================================================
# electrical-skills installer (bash / macOS / Linux / Git Bash)
# Usage:
#   ./install.sh                 # install into every supported user-level skills directory
#   ./install.sh --target claude # install for one target (claude/codex/cursor/gemini/copilot/opencode/agents/all)
#   ./install.sh --scope project # user (default) or project
# One-liner (outside a clone the script downloads the main branch by itself):
#   curl -fsSL https://raw.githubusercontent.com/hsinbsj/electrical-skills/main/install.sh | bash
# Compatible with bash 3.2 (stock macOS): no associative arrays, no ${BASH_SOURCE[0]} under set -u.
# =============================================================
set -euo pipefail

REPO_SLUG="hsinbsj/electrical-skills"
BRANCH="main"
TARBALL_NAME="electrical-skills-${BRANCH}"

HOME_DIR="${HOME:-$USERPROFILE}"
TMP_DIR=""

# ---------- 定位脚本自身（区分「本地运行」与「curl | bash 管道运行」） ----------
# 管道运行时 BASH_SOURCE 为空、$0 为 bash，dirname 会落到当前工作目录；
# 若当前目录恰好有个 skills/（例如别的仓库），会把别人的技能装进去。这里显式区分。
set +u
BASH_SRC="${BASH_SOURCE[0]:-}"
set -u
SCRIPT_PATH=""
if [[ -n "$BASH_SRC" && -f "$BASH_SRC" ]]; then
  SCRIPT_PATH="$BASH_SRC"
elif [[ -f "$0" ]]; then
  SCRIPT_PATH="$0"
fi

SKILLS_SRC=""
if [[ -n "$SCRIPT_PATH" ]]; then
  SCRIPT_DIR="$(cd "$(dirname "$SCRIPT_PATH")" && pwd)"
  SKILLS_SRC="$SCRIPT_DIR/skills"
fi

cleanup() {
  if [[ -n "$TMP_DIR" && -d "$TMP_DIR" ]]; then
    rm -rf "$TMP_DIR"
  fi
}
trap cleanup EXIT

# 平台 → 技能目录（用 case 代替关联数组，兼容 macOS 自带 bash 3.2）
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

is_platform() {
  local p
  for p in "${PLATFORMS[@]}"; do
    if [[ "$p" == "$1" ]]; then return 0; fi
  done
  return 1
}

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
  local found=""
  TMP_DIR="$(mktemp -d)"
  echo "未在本地仓库目录运行（管道方式或脚本旁无 skills/），下载 ${BRANCH} 分支源码……" >&2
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
  if [[ -d "$TMP_DIR/$TARBALL_NAME/skills" ]]; then
    found="$TMP_DIR/$TARBALL_NAME/skills"
  else
    # 兜底：不依赖 find -maxdepth（部分老版本 find 不支持）
    for d in "$TMP_DIR"/*/skills; do
      if [[ -d "$d" ]]; then found="$d"; break; fi
    done
  fi
  if [[ -z "$found" || ! -d "$found" ]]; then
    echo "错误: 下载的源码包里没有 skills/ 目录" >&2
    exit 1
  fi
  SKILLS_SRC="$found"
}

# ---------- 检查技能目录 ----------
if [[ -z "$SKILLS_SRC" || ! -d "$SKILLS_SRC" ]]; then
  download_skills
fi

# 平台列表
if [[ "$TARGET" != "all" ]]; then
  if ! is_platform "$TARGET"; then
    echo "错误: 未知平台 '$TARGET'，可选: ${PLATFORMS[*]} / all" >&2
    exit 1
  fi
  PLATFORMS=("$TARGET")
fi

# ---------- 安装 ----------
installed_count=0
for platform in "${PLATFORMS[@]}"; do
  if [[ "$SCOPE" == "project" ]]; then
    dest="$(project_dir_for "$platform")"
  else
    dest="$(user_dir_for "$platform")"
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
