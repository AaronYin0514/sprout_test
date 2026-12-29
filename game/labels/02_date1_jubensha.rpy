# 热恋① · 恐怖剧本杀

label date1_intro:
    scene bg_street_weekend with fade
    show suqing_normal at sprite_center with dissolve
    sq "就是这家！我朋友说他们家《魇楼》特别吓人，我早就想来了。"
    mc "你不怕？"
    sq "我可是看过全国恐怖片的人！再说……不是有你嘛。"
    scene bg_jubensha_lobby with dissolve
    show suqing_excited at sprite_center with dissolve
    "我们被分到“民国凶宅”主题。店员压低声音：进楼之后，请服从 NPC 的指引，不要单独行动。"

    menu:
        "怕的话随时抓着我。":
            $ affinity += 4
        "要是你尖叫，我给你录下来当铃声。":
            $ affinity += 1
        "手给我，先进去。":
            $ affinity += 6
            $ trust += 3
    jump date1_scare


label date1_scare:
    scene bg_jubensha_room_dark with fade
    "一盏灯“啪”地熄灭。腐木门在背后自己关上了。"
    "NPC 突然从柜子里窜出来。"
    show suqing_scared at sprite_center with dissolve
    sq "啊——！"
    "她一把攥住我的胳膊，整个人缩到我身后。"

    menu:
        "站我后面，我来挡。":
            $ affinity += 8
            $ trust += 5
        "别怕别怕，都是人扮的。":
            $ affinity += 3
        "你抓太紧了……轻点。":
            $ affinity -= 6

    scene bg_jubensha_corridor with dissolve
    "回廊尽头，NPC 缓缓逼近，一步，两步。"

    menu:
        "跑！":
            $ affinity += 5
        "冷静，我们看剧本里那扇暗门。":
            $ affinity += 7
            $ trust += 3
        "你先跑，我断后。":
            $ affinity += 6
            $ trust += 5

    scene cg_jubensha_hug with dissolve
    show suqing_shy at sprite_center with dissolve
    sq "……你刚刚，真的第一时间就挡在前面了。"
    mc "废话，你是我的女朋友啊。"

    menu:
        "以后都这样。":
            $ affinity += 5
        "那你要怎么谢我？":
            $ affinity += 3
    jump date1_after


label date1_after:
    scene bg_jubensha_entrance with fade
    "出来时下起了雨。我们都没带伞，挤在便利店屋檐下等雨小。"
    scene bg_street_rain with dissolve
    "马路对面，一个撑着黑伞的身影走过。职业装，长发，步态从容——是顾曼学姐。她没有看见我们。"
    show guman_normal at sprite_right with dissolve
    mct "顾曼，系里那位很照顾人的学姐。"
    hide guman_normal with dissolve
    show suqing_normal at sprite_center with dissolve
    sq "你认识？"
    mc "我们系的一个学姐。人挺好的，就是……太照顾人了。"

    menu:
        "就是普通的学姐而已。":
            $ affinity += 2
        "她帮过我不少忙。":
            $ affinity -= 1
            $ suspicion += 3
        "不接话。":
            $ affinity -= 3
            $ suspicion += 5

    $ flag_senpai_met = True
    "那天晚上她没多问，但我知道她记住了“顾曼”这两个字。"
    sq "我以后想做内衣设计师。别人觉得奇怪，但我觉得……内衣是离人心最近的衣服。"

    menu:
        "很棒，我支持你。":
            $ affinity += 3
            $ trust += 3
        "内衣设计师？这行赚钱吗？":
            $ affinity -= 5
    jump date2_intro
