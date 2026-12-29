# 初恋练习册（Ren'Py 恋爱 Galgame）

基于 `Galgame.md` 故事大纲开发的成人向 18+ 恋爱 Galgame。

## 运行游戏

项目使用本机已安装的 Ren'Py 8.5.3 SDK：`/Users/aaron/renpy-sdk`

```bash
# 启动游戏
/Users/aaron/renpy-sdk/renpy.sh /Users/aaron/Documents/sprout/sprout_test

# 语法 / 素材检查（推荐改完脚本后跑一次）
/Users/aaron/renpy-sdk/renpy.sh /Users/aaron/Documents/sprout/sprout_test lint
```

进入项目目录后也可以简写：

```bash
cd /Users/aaron/Documents/sprout/sprout_test
/Users/aaron/renpy-sdk/renpy.sh .        # 启动
/Users/aaron/renpy-sdk/renpy.sh . lint   # 检查
```

## 素材

所有图片 / 视频按 [docs/素材清单.md](docs/素材清单.md) 的**文件名**生成，放入对应目录即可自动生效，**无需改代码**：

```
game/images/bg/      背景（1920×1080）
game/images/char/    立绘（约 1000×1600，透明底 PNG）
game/images/cg/      特殊 CG（1920×1080）
game/movies/         特殊视频（mp4 / webm，5–15s）
```

素材缺失时游戏会显示带文件名的占位图，仍可正常跑通全部剧情。

## 文档

- [docs/执行方案.md](docs/执行方案.md) — 架构、变量与阈值、结局判定、实施步骤
- [docs/故事脚本.md](docs/故事脚本.md) — 完整可读剧本（含所有分支与数值）
- [docs/素材清单.md](docs/素材清单.md) — 所有素材文件名 + AI 生成提示词
