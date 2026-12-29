# 立绘位置与转场
#
# 立绘原图为 1000×1600 全身照，屏幕高 1080，直接底部对齐会把头部截掉。
# 这里统一裁到「上半身」（截取图片顶部 1000×1080 区域）再底部对齐，使头部可见。
# 若日后换成上半身构图的立绘，把 crop 去掉 / 调整即可。

transform sprite_left:
    xalign 0.15
    yalign 1.0
    crop (0, 0, 1000, 1080)

transform sprite_center:
    xalign 0.5
    yalign 1.0
    crop (0, 0, 1000, 1080)

transform sprite_right:
    xalign 0.85
    yalign 1.0
    crop (0, 0, 1000, 1080)

# 白闪（用于标题浮现等）
define flash = Fade(0.15, 0.0, 0.15, color="#ffffff")
