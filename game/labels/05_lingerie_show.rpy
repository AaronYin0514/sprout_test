# 高潮 · 内衣作品鉴赏 + 隐藏剧情

label show_intro:
    scene bg_design_room with fade
    "比赛前一夜。苏晴把我和闺蜜周淼叫到工作室。"
    show suqing_excited at sprite_center with dissolve
    sq "我设计了二十个作品。想先给你们看。周淼当模特，你……当评委。"
    show zhoushui_playful at sprite_right with dissolve
    zs "来来来，专业模特已就位！陆屿你眼睛别乱看啊。"

    menu:
        "放心，我一定认真评。":
            $ affinity += 4
        "这么多？我从第一件开始打分。":
            $ affinity += 5
        "哇，场面有点大。":
            $ affinity += 2
    jump show_scoring


label show_scoring:
    scene cg_lingerie_show with dissolve
    "二十件作品依次展示。灯光、音乐、周淼的台步。"
    show suqing_proud at sprite_center with dissolve

    menu:
        "贴合你梦想的那几件，是有灵魂的。":
            $ affinity += 8
        "颜色搭配不错，就是有点保守。":
            $ affinity += 2
        "内衣不都差不多嘛，好看就行。":
            $ affinity -= 8
        "我觉得第一件不如别穿了。":
            $ affinity -= 12

    "周淼换到一套大红色作品，台步一摆，冲我眨眼。"
    zs "怎么样，陆大评委？比你女朋友那件还合适我吧？"

    menu:
        "你还是穿苏晴衣服的时候最合适——因为那是她做的。":
            $ affinity += 7
        "（直勾勾多看两眼）":
            $ affinity -= 10
            $ suspicion += 10
        "各有各的好。":
            $ affinity -= 2
            $ suspicion += 3

    "苏晴凑过来，小声地。"
    sq "……你刚刚，是不是看得有点久？"

    menu:
        "没有，我一直在看她做的衣服。":
            $ affinity += 5
        "你这么漂亮，我哪还有心思看别人。":
            $ affinity += 6
        "人家是模特，看看怎么了。":
            $ affinity -= 10
            $ suspicion += 8
    jump show_hidden


label show_hidden:
    if affinity >= 55:
        scene bg_hotel_competition_night with fade
        "我们在会场附近住下，准备明天的比赛。"
        show suqing_smile at sprite_center with dissolve
        sq "白天那二十件……其实都不是我的秘密武器。"
        "她从袋子里抽出一件——"
        scene cg_secret_weapon with dissolve
        sq "这件，我本来打算留到决赛。但今晚……我想让你第一个看。"

        menu:
            "它一定配得上冠军。就像你。":
                $ affinity += 10
            "穿上它给我看看。":
                $ affinity += 6
                $ ntr += 5
                $ did_secret_love = True
            "太惊艳了，我都不敢碰。":
                $ affinity += 4

        if did_secret_love:
            call scene_secret_love
    jump settle_show


label scene_secret_love:
    scene cg_secret_love with dissolve
    "那晚的灯很暖。她只穿给我一个人看，也只想属于我……"
    "她的手指穿过我的发梢，呼吸落在我耳边。我听见自己的心跳，比任何时候都清楚。"
    scene black with dissolve
    return


label settle_show:
    if affinity < AFF_SHOW_MIN:
        jump breakup_mid
    jump crisis_senpai_intro
