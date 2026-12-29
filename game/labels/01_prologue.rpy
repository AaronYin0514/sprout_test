# 序幕 · 表白

label prologue:
    scene bg_campus_evening with fade
    "九月的尾巴，晚风里有桂花味。我把苏晴约到了湖边。"
    mc "那个……苏晴，我喜欢你。从新生报到那天起就是。"

    menu:
        "直球表白，眼神不躲":
            $ affinity += 5
        "掏出一张写满话的纸念":
            $ affinity += 3
        "紧张到结巴，但很真诚":
            $ affinity += 4

    scene bg_campus_lake with dissolve
    show suqing_shy at sprite_center with dissolve
    sq "……嗯。其实，我也在等你先开口。"
    "她伸出手。我握住。她的手有点凉，指尖却烫。"
    mc "那……我们现在，算是在一起了吗？"
    sq "算。"

    menu:
        "以后我会对你很好。真的。":
            $ affinity += 3
        "我们先从一起吃顿好的开始吧。":
            $ affinity += 2
            $ trust += 2
        "别反悔啊，我可是认真的。":
            $ affinity += 2

    scene cg_prologue_hold_hands with dissolve
    "就这样，我和苏晴，开始了大一的第一段恋爱。"
    show text "{size=72}初 恋 练 习 册{/size}" with flash
    pause 1.2
    hide text with dissolve
    "那时候我还不知道，系里那位总爱说“我顺路”的顾曼学姐，会在往后的日子里，一步步走进我的生活。"
    jump date1_intro
