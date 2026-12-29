#!/usr/bin/env bash
#
# 启动本项目（用 Ren'Py SDK 运行当前目录下的 game/）。
#
# 用法：
#   ./run.sh            # 启动游戏
#   ./run.sh lint       # 只做脚本校验，不进游戏
#
# 可用环境变量覆盖 SDK 路径：
#   RENPY_SDK=/path/to/renpy ./run.sh

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
RENPY_SDK="${RENPY_SDK:-/Users/aaron/Documents/Applications/renpy}"
RENPY_SH="$RENPY_SDK/renpy.sh"

if [ ! -x "$RENPY_SH" ]; then
    echo "错误：找不到可执行的 Ren'Py 启动脚本 $RENPY_SH" >&2
    echo "请设置 RENPY_SDK 指向你的 Ren'Py SDK 目录，例如：" >&2
    echo "  RENPY_SDK=/path/to/renpy $0" >&2
    exit 1
fi

exec "$RENPY_SH" "$SCRIPT_DIR" "$@"
