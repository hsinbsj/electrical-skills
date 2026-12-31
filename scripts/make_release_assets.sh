#!/usr/bin/env bash
# =============================================================
# 生成发布资产：dist/electrical-skills-<tag>.tar.gz / .zip + dist/SHA256SUMS
# 用法: scripts/make_release_assets.sh v0.11.2
# 之后把 dist/ 下三个文件上传到对应 GitHub Release 的 assets；
# install.sh / install.ps1 的 --ref vX.Y.Z 会下载这些资产并校验 SHA256SUMS。
# 兼容 macOS bash 3.2。
# =============================================================
set -euo pipefail

TAG="${1:-}"
if [[ -z "$TAG" ]]; then
  echo "用法: scripts/make_release_assets.sh <tag>（如 v0.11.2）" >&2
  exit 1
fi

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

if ! git rev-parse -q --verify "refs/tags/${TAG}" >/dev/null 2>&1; then
  echo "错误: 本地不存在标签 ${TAG}，请先 git tag ${TAG} 并推送" >&2
  exit 1
fi

mkdir -p dist
TAR="electrical-skills-${TAG}.tar.gz"
ZIP="electrical-skills-${TAG}.zip"

git archive --format=tar.gz --prefix="electrical-skills-${TAG}/" -o "dist/${TAR}" "${TAG}"
git archive --format=zip --prefix="electrical-skills-${TAG}/" -o "dist/${ZIP}" "${TAG}"

sha256_of() {
  if command -v sha256sum >/dev/null 2>&1; then
    sha256sum "$1" | awk '{print $1}'
  else
    shasum -a 256 "$1" | awk '{print $1}'
  fi
}

(
  cd dist
  {
    echo "$(sha256_of "${TAR}")  ${TAR}"
    echo "$(sha256_of "${ZIP}")  ${ZIP}"
  } > SHA256SUMS
)

echo "已生成发布资产:"
ls -l "dist/${TAR}" "dist/${ZIP}" "dist/SHA256SUMS"
echo "上传命令示例: gh release upload ${TAG} dist/${TAR} dist/${ZIP} dist/SHA256SUMS --clobber"
