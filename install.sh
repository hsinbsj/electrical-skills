#!/usr/bin/env bash
# =============================================================
# electrical-skills installer (bash / macOS / Linux / Git Bash)
# Usage:
#   ./install.sh                    # install into platforms that already exist on this machine
#   ./install.sh --target claude    # install for one target (claude/codex/cursor/gemini/copilot/opencode/agents/all)
#   ./install.sh --scope project    # user (default) or project
#   ./install.sh --dry-run          # show what would be done, touch nothing
#   ./install.sh --ref v0.14.0      # install a tagged release (verifies SHA256SUMS)
#   ./install.sh --ref main         # install current main branch (no checksum: moving target)
#   ./install.sh --profile nec      # silent standard profile: iec(default)|gb|nec|en|skip
#   ELECTRICAL_SKILLS_PROFILE=iec ./install.sh   # silent standard profile (alias for --profile)
# One-liner (outside a clone the script downloads the ref by itself):
#   curl -fsSL https://raw.githubusercontent.com/hsinbsj/electrical-skills/main/install.sh | bash
#   curl -fsSL https://raw.githubusercontent.com/hsinbsj/electrical-skills/main/install.sh | bash -s -- --ref v0.14.0
# Compatible with bash 3.2 (stock macOS): no associative arrays, no ${BASH_SOURCE[0]} under set -u.
# =============================================================
set -euo pipefail

REPO_SLUG="hsinbsj/electrical-skills"
REF="main"
DRY_RUN=0
NO_VERIFY=0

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

TARGET=""
SCOPE="${SCOPE:-user}"
PROFILE_OPT=""

# ---------- 参数解析 ----------
while [[ $# -gt 0 ]]; do
  case "$1" in
    --target)
      if [[ $# -lt 2 ]]; then echo "错误: --target 需要一个参数" >&2; exit 1; fi
      TARGET="$2"; shift 2 ;;
    --scope)
      if [[ $# -lt 2 ]]; then echo "错误: --scope 需要一个参数" >&2; exit 1; fi
      SCOPE="$2"; shift 2 ;;
    --ref)
      if [[ $# -lt 2 ]]; then echo "错误: --ref 需要一个参数（如 v0.14.0 或 main）" >&2; exit 1; fi
      REF="$2"; shift 2 ;;
    --dry-run)
      DRY_RUN=1; shift ;;
    --no-verify)
      NO_VERIFY=1; shift ;;
    --profile)
      if [[ $# -lt 2 ]]; then echo "错误: --profile 需要一个参数" >&2; exit 1; fi
      PROFILE_OPT="$2"; shift 2 ;;
    -h|--help)
      echo "用法: ./install.sh [--target claude|codex|cursor|gemini|copilot|opencode|agents|all] [--scope user|project] [--ref <tag|main>] [--profile iec|gb|nec|en|skip] [--dry-run] [--no-verify]"
      echo "  不指定 --target 时，只安装到本机已存在的平台目录；一个都没有时回退到通用 agents 目录。"
      echo "  --ref vX.Y.Z 安装指定发布版本（下载 release 资产并校验 SHA256SUMS）；--ref main 安装主分支最新。"
      echo "  --dry-run 只打印将执行的操作，不写任何文件。"
      echo "  --profile 或 ELECTRICAL_SKILLS_PROFILE 可静默指定标准体系（iec 默认 / gb / nec / en / skip），跳过交互菜单。"
      echo "  升级时若两者均未指定，自动沿用已安装目录 PROFILE.md 中记录的标准体系。"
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

# 标准体系参数白名单校验（命令行优先于环境变量）
EFFECTIVE_PROFILE="${PROFILE_OPT:-${ELECTRICAL_SKILLS_PROFILE:-}}"
if [[ -n "$EFFECTIVE_PROFILE" ]]; then
  case "$EFFECTIVE_PROFILE" in
    iec|gb|nec|en|skip) ;;
    *) echo "错误: 标准体系只接受 iec / gb / nec / en / skip，当前为 '$EFFECTIVE_PROFILE'" >&2; exit 1 ;;
  esac
fi

sha256_of() {
  # $1 = 文件路径；输出小写十六进制摘要
  if command -v sha256sum >/dev/null 2>&1; then
    sha256sum "$1" | awk '{print $1}'
  elif command -v shasum >/dev/null 2>&1; then
    shasum -a 256 "$1" | awk '{print $1}'
  else
    echo "错误: 需要 sha256sum 或 shasum 校验下载包" >&2
    return 1
  fi
}

# ---------- 通过管道运行时，下载指定 ref 源码 ----------
download_skills() {
  local is_tag=0
  case "$REF" in
    v[0-9]*) is_tag=1 ;;
  esac

  local tarball="electrical-skills-${REF}.tar.gz"
  local url
  if [[ "$is_tag" == "1" ]]; then
    url="https://github.com/${REPO_SLUG}/releases/download/${REF}/${tarball}"
  else
    url="https://github.com/${REPO_SLUG}/archive/refs/heads/${REF}.tar.gz"
  fi

  TMP_DIR="$(mktemp -d)"
  echo "未在本地仓库目录运行（管道方式或脚本旁无 skills/），下载 ${REF} 源码……" >&2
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

  # 发布版本强制校验 SHA256SUMS；主分支是移动目标，仅提示不校验
  if [[ "$is_tag" == "1" ]]; then
    if [[ "$NO_VERIFY" == "1" ]]; then
      echo "警告: 已指定 --no-verify，跳过 ${REF} 的 SHA256 校验" >&2
    else
      local sums_url="https://github.com/${REPO_SLUG}/releases/download/${REF}/SHA256SUMS"
      if command -v curl >/dev/null 2>&1; then
        curl -fsSL "$sums_url" -o SHA256SUMS || { popd >/dev/null; echo "错误: 无法获取 ${REF} 的 SHA256SUMS；如确需跳过校验请加 --no-verify" >&2; exit 1; }
      else
        wget -qO SHA256SUMS "$sums_url" || { popd >/dev/null; echo "错误: 无法获取 ${REF} 的 SHA256SUMS；如确需跳过校验请加 --no-verify" >&2; exit 1; }
      fi
      local want got
      want="$(awk -v f="$tarball" '$2==f || $2=="*"f {print $1; exit}' SHA256SUMS)"
      if [[ -z "$want" ]]; then
        popd >/dev/null
        echo "错误: SHA256SUMS 中没有 ${tarball} 的记录" >&2
        exit 1
      fi
      got="$(sha256_of repo.tar.gz)"
      if [[ "$want" != "$got" ]]; then
        popd >/dev/null
        echo "错误: ${tarball} 校验失败（期望 $want，实际 $got），已中止安装" >&2
        exit 1
      fi
      echo "校验通过: ${tarball} sha256=$got" >&2
    fi
  else
    echo "提示: --ref ${REF} 为主分支/非版本标签，不做校验和校验；要可复现安装请用 --ref vX.Y.Z" >&2
  fi

  if ! tar -xzf repo.tar.gz; then
    popd >/dev/null
    echo "错误: 源码包解压失败" >&2
    exit 1
  fi
  popd >/dev/null

  local found=""
  if [[ -d "$TMP_DIR/electrical-skills-${REF}/skills" ]]; then
    found="$TMP_DIR/electrical-skills-${REF}/skills"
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

# ---------- 确定安装目标 ----------
if [[ -n "$TARGET" && "$TARGET" != "all" ]]; then
  if ! is_platform "$TARGET"; then
    echo "错误: 未知平台 '$TARGET'，可选: ${PLATFORMS[*]} / all" >&2
    exit 1
  fi
  PLATFORMS=("$TARGET")
elif [[ -z "$TARGET" ]]; then
  # 默认：只装本机已存在的平台目录（判断其父目录是否存在，如 ~/.claude）
  DETECTED=()
  for p in "${PLATFORMS[@]}"; do
    d="$(dir_for "$p")"
    parent="$(dirname "$d")"
    if [[ -d "$parent" ]]; then
      DETECTED+=("$p")
    fi
  done
  if [[ ${#DETECTED[@]} -gt 0 ]]; then
    PLATFORMS=("${DETECTED[@]}")
    echo "检测到已安装平台: ${PLATFORMS[*]}（可用 --target 指定其他平台，--target all 装全部）"
  else
    PLATFORMS=(agents)
    echo "未检测到已安装的 AI 助手平台目录，默认安装到通用 agents 目录；如需其他平台请用 --target 指定" >&2
  fi
fi
# TARGET=all 时保持 PLATFORMS 全量

# ---------- 升级沿用已安装的标准体系（必须在清理 PROFILE.md 前读取） ----------
read_saved_profile() {
  local f="$1/electrical-skills-standards/PROFILE.md"
  [[ -f "$f" ]] || return 0
  sed -n 's/.*\*\*当前体系\*\*[:：][[:space:]]*\([a-z][a-z]*\).*/\1/p' "$f" | head -1
}
SAVED_PROFILE=""
if [[ -z "$EFFECTIVE_PROFILE" ]]; then
  for platform in "${PLATFORMS[@]}"; do
    p="$(read_saved_profile "$(dir_for "$platform")")"
    case "$p" in
      iec|gb|nec|en|skip) SAVED_PROFILE="$p"; break ;;
    esac
  done
fi

# ---------- 安装 ----------
installed_count=0
for platform in "${PLATFORMS[@]}"; do
  dest="$(dir_for "$platform")"
  if [[ "$DRY_RUN" == "1" ]]; then
    echo "[DRY-RUN] $platform -> $dest"
  else
    mkdir -p "$dest"
  fi
  for skill_dir in "$SKILLS_SRC"/*/; do
    skill_name="$(basename "$skill_dir")"
    # 幂等安装：先删旧目录再整目录复制，避免升级后残留已删除的旧文件（如旧的 references/）
    if [[ "$DRY_RUN" == "1" ]]; then
      echo "  [DRY-RUN] 同步技能 $skill_name（先清理旧目录再复制）"
    else
      rm -rf -- "$dest/$skill_name"
      mkdir -p "$dest/$skill_name"
      cp -R "$skill_dir"/. "$dest/$skill_name"/
    fi
    installed_count=$((installed_count + 1))
  done
  # 同步标准体系对照表（select-standard 使用，当前选择记录在其 PROFILE.md）
  STANDARDS_SRC=""
  if [[ -n "$SKILLS_SRC" ]]; then STANDARDS_SRC="$(dirname "$SKILLS_SRC")/standards"; fi
  if [[ "$DRY_RUN" == "1" ]]; then
    echo "  [DRY-RUN] 同步 standards -> $dest/electrical-skills-standards"
  elif [[ -d "$STANDARDS_SRC" ]]; then
    rm -rf -- "$dest/electrical-skills-standards"
    mkdir -p "$dest/electrical-skills-standards"
    cp -R "$STANDARDS_SRC"/. "$dest/electrical-skills-standards"/
  fi
  if [[ "$DRY_RUN" != "1" ]]; then
    echo "[OK] $platform -> $dest"
  fi
done

# ---------- 标准体系选择（默认 IEC 国际参照；只改标注，绝不修改判据数值） ----------
if [[ "$DRY_RUN" != "1" && -n "$SKILLS_SRC" ]]; then
  SEL_SCRIPT="$(dirname "$SKILLS_SRC")/scripts/select-standard.sh"
  SEL_ARGS=(--scope "$SCOPE")
  if [[ -n "$TARGET" && "$TARGET" != "all" ]]; then
    SEL_ARGS+=(--target "$TARGET")
  fi
  if [[ -f "$SEL_SCRIPT" ]]; then
    if [[ -n "$EFFECTIVE_PROFILE" ]]; then
      bash "$SEL_SCRIPT" --profile "$EFFECTIVE_PROFILE" --yes "${SEL_ARGS[@]}" || echo "标准体系标注失败，可稍后手动重跑 $SEL_SCRIPT" >&2
    elif [[ -n "$SAVED_PROFILE" ]]; then
      echo "沿用已安装的标准体系: $SAVED_PROFILE"
      bash "$SEL_SCRIPT" --profile "$SAVED_PROFILE" --yes "${SEL_ARGS[@]}" || echo "标准体系标注失败，可稍后手动重跑 $SEL_SCRIPT" >&2
    elif [[ -t 0 ]]; then
      bash "$SEL_SCRIPT" "${SEL_ARGS[@]}" || echo "标准体系选择已取消/失败，可稍后重跑 $SEL_SCRIPT" >&2
    else
      echo "提示: 未选择标准体系（默认参照 IEC 国际）。可随时重跑 scripts/select-standard.sh 选择。"
    fi
  else
    echo "提示: 未找到 select-standard.sh，跳过标准体系选择（默认参照 IEC 国际）。"
  fi
fi

if [[ "$DRY_RUN" == "1" ]]; then
  echo "完成（dry-run，未写入任何文件）：将安装 ${installed_count} 个技能到 ${#PLATFORMS[@]} 个平台（scope=$SCOPE）"
  if [[ -n "$EFFECTIVE_PROFILE" ]]; then
    echo "  [DRY-RUN] 标准体系: $EFFECTIVE_PROFILE（显式指定）"
  elif [[ -n "$SAVED_PROFILE" ]]; then
    echo "  [DRY-RUN] 将沿用已安装的标准体系: $SAVED_PROFILE"
  fi
else
  echo "完成：共安装 ${installed_count} 个技能到 ${#PLATFORMS[@]} 个平台（scope=$SCOPE）"
  echo "提示：若目标工具未立即识别新技能，重启该工具会话即可。"
fi
