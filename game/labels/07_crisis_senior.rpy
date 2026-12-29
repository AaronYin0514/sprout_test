# 危机B · 学长照顾 + 研讨会

label crisis_senior_intro:
    scene bg_campus_library with fade
    "另一边，苏晴的变化也很明显。她开始频繁提到一个名字——韩宇。"
    show suqing_excited at sprite_center with dissolve
    sq "韩宇学长真的太厉害了，他给我发了整整二十篇国外内衣设计的资料。"
    scene bg_design_club with dissolve
    show hanyu_smile at sprite_right with dissolve
    hy "你就是苏晴的男朋友吧？她很有才华，你要好好支持她。"

    menu:
        "谢谢学长照顾她。":
            $ affinity += 3
            $ trust += 3
        "你对她，是不是太关心了？":
            $ affinity -= 5
            $ suspicion += 5
        "（沉默旁观）":
            $ affinity -= 6
            $ ntr += 5
            $ flag_ntr_seed = True
    jump crisis_seminar


label crisis_seminar:
    scene bg_seminar_room with fade
    "上次比赛，社团全员落选。韩宇组织了一场复盘研讨会。苏晴拉着我也去了。"
    show hanyu_normal at sprite_right with dissolve
    hy "今天我们请一位『外行』——苏晴的男朋友——从普通人视角说说，你们的问题出在哪。"
    "全场的目光转向我。苏晴紧张地捏着衣角。"
    show suqing_normal at sprite_left with dissolve

    menu:
        "我觉得……你们太想证明技巧，忘了穿的人想要什么。":
            $ affinity += 7
            $ trust += 4
        "挺好的，再接再厉。":
            $ affinity -= 2
        "说实话，我一个男的也看不出来。":
            $ affinity -= 5
        "就这还推荐参赛？":
            $ affinity -= 12
            $ suspicion += 10

    "讨论时，韩宇随手帮苏晴把散下的发丝别到耳后，动作很自然。"
    sq "……谢谢学长。"

    menu:
        "苏晴，过来坐我这边。":
            $ affinity += 4
        "（咽下这口气，当场不说）":
            $ affinity -= 3
            $ ntr += 8
            $ flag_ntr_seed = True
        "（当场发作）":
            $ affinity -= 8
            $ trust -= 5

    scene bg_campus_dorm_night with dissolve
    "回家路上，苏晴问。"
    show suqing_normal at sprite_center with dissolve
    sq "你是不是生气了？学长他只是……"

    menu:
        "我知道，我只是……有点怕失去你。":
            $ affinity += 6
            $ trust += 6
        "没有，我不介意。":
            $ affinity -= 2
            $ suspicion += 5
        "他要是真喜欢你，你会选谁？":
            $ affinity -= 4
            $ ntr += 10
            $ flag_ntr_seed = True
    jump settle_end
