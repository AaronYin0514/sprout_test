# 数值常显 UI（按确认：E1 不隐藏）

screen stats_overlay():
    zorder 100
    frame:
        align (1.0, 0.0)
        xoffset -20
        yoffset 20
        padding (14, 10)
        background "#00000099"
        vbox:
            spacing 2
            text "好感度 [affinity]" size 24 color "#ffd0e0"
            text "NTR    [ntr]" size 24 color "#d0c0ff"
            text "信任   [trust]" size 20 color "#c0e0ff"
            text "怀疑   [suspicion]" size 20 color "#ffd0a0"
