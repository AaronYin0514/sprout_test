#!/usr/bin/env bash
#
# 备份 game/images 到桌面，然后把图片批量缩放到目标尺寸。
#
# 目标尺寸（按子目录区分）：
#   bg/    -> 1920 x 1080
#   cg/    -> 1920 x 1080
#   char/  -> 1000 x 1600
#
# 依赖：macOS 自带的 sips 命令。
#
# 用法：直接执行即可（默认处理脚本所在项目下的 game/images）：
#   ./resize_images.sh
# 也可传入自定义图片目录：
#   ./resize_images.sh /path/to/game/images

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
IMAGES_DIR="${1:-$SCRIPT_DIR/game/images}"

if [ ! -d "$IMAGES_DIR" ]; then
    echo "错误：找不到图片目录 $IMAGES_DIR" >&2
    exit 1
fi

if ! command -v sips >/dev/null 2>&1; then
    echo "错误：未找到 sips（本脚本依赖 macOS 自带命令）" >&2
    exit 1
fi

# ---------- 1. 备份到桌面 ----------
BACKUP_DIR="$HOME/Desktop/sprout_test_images_backup_$(date +%Y%m%d_%H%M%S)"
mkdir -p "$BACKUP_DIR"
cp -R "$IMAGES_DIR/." "$BACKUP_DIR/"
echo "已备份到：$BACKUP_DIR"

# ---------- 2. 按目录缩放到目标尺寸 ----------
# sips -z 的参数顺序是「高 宽」
resize_dir() {
    local subdir="$1" width="$2" height="$3"
    local dir="$IMAGES_DIR/$subdir"
    [ -d "$dir" ] || return 0

    local count=0 f
    for f in "$dir"/*; do
        [ -f "$f" ] || continue
        case "${f##*.}" in
            png|PNG|jpg|JPG|jpeg|JPEG|webp|WEBP) ;;
            *) continue ;;
        esac
        sips -z "$height" "$width" "$f" >/dev/null
        count=$((count + 1))
    done
    echo "  $subdir/ : $count 张 -> ${width}x${height}"
}

echo "开始缩放："
resize_dir bg   1920 1080
resize_dir cg   1920 1080
resize_dir char 1000 1600

echo "完成。原图备份在：$BACKUP_DIR"
