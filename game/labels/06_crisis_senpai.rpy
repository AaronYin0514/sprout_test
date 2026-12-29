# 危机A · 学姐勾引

label crisis_senpai_intro:
    scene bg_campus_office with fade
    "期末临近。顾曼学姐「顺路」的事越来越多。"
    show guman_normal at sprite_center with dissolve
    gm "学弟，帮我搬下箱子呗？"
    gm "笔记借你抄，姐姐的字好看吧？"
    gm "这么晚还没吃？姐姐请你。"
    mct "每一次，她都会多看我一眼。每一次，我都会在心里对自己说：我有女朋友了。"

    menu:
        "保持距离，公事公办。":
            $ trust += 5
        "帮点小忙，正常相处。":
            $ senpai_favor += 3
        "越发依赖学姐的照顾。":
            $ senpai_favor += 8
            $ suspicion += 5
    jump crisis_senpai_temp


label crisis_senpai_temp:
    scene bg_senpai_apartment with fade
    "那天她说电脑坏了，让我去她家看看。"
    show guman_seductive at sprite_center with dissolve
    gm "坐啊，别站着。"
    scene cg_senpai_temptation with dissolve
    gm "苏晴那个小丫头……懂你吗？我看得出来，你其实很累。"
    "她靠得很近。近到我能闻到她身上的香水味。"

    menu:
        "学姐，我有女朋友了。":
            $ affinity += 6
            $ trust += 5
            $ flag_senpai_reject = True
        "学姐你喝多了，我改天再来。":
            $ affinity += 3
            $ trust += 3
        "……就一次的话。":
            $ ntr += 20
            $ affinity -= 8
            $ flag_senpai_cross = True
            $ flag_ntr_seed = True
        "再多待一会儿。":
            $ ntr += 10
            $ suspicion += 8
            $ flag_senpai_ambig = True
            $ flag_ntr_seed = True
    jump crisis_senpai_expose


label crisis_senpai_expose:
    if suspicion >= 20 or flag_senpai_cross:
        scene bg_campus_dorm_night with fade
        "宿舍楼下，夜。苏晴站在那儿，手里攥着一样东西。"
        "我的外套袖口上，沾着不属于她的香水味；或者，是没删干净的聊天记录。"
        show suqing_sad at sprite_center with dissolve
        sq "陆屿，你告诉我，这是什么？"

        menu:
            "坦白并道歉。":
                $ affinity -= 15
                $ trust += 5
            "撒谎搪塞。":
                $ affinity -= 25
                $ suspicion += 20
            "反过来说她多疑。":
                $ affinity -= 30
                $ suspicion += 25
        "无论哪种，这一夜都掉了一大截好感。她没再说话，转身上了楼。"
    jump crisis_senior_intro
