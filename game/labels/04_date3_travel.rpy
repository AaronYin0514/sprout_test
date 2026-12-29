# 热恋③ · 旅行 + 情趣酒店

label date3_intro:
    scene bg_train with fade
    "十一月，我们翘了一个周末，去山里的小镇旅行。"
    scene bg_travel_scenic with dissolve
    show suqing_smile at sprite_center with dissolve
    sq "这是我第一次和喜欢的人一起出远门。"
    "她发了条旅行的朋友圈。很快，顾曼学姐点了个赞，还评论：风景真好，注意安全。"
    mct "我盯着那行评论看了两秒，又划走了。苏晴没注意到。"

    menu:
        "全程拎包、规划路线。":
            $ affinity += 6
            $ trust += 4
        "跟着我就行。":
            $ affinity += 1
        "让她自己查攻略。":
            $ affinity -= 4
    jump date3_day


label date3_day:
    scene bg_travel_old_street with dissolve
    "拍照、逛老街、露台烧烤。"
    scene cg_travel_photos with dissolve
    menu:
        "你站那别动，光刚刚好。":
            $ affinity += 5
        "拍得全是糊的。":
            $ affinity -= 2

    scene bg_travel_bbq with dissolve
    menu:
        "把烤好的第一串先给她。":
            $ affinity += 4
        "自己先吃。":
            $ affinity -= 5

    scene bg_travel_night_mountain with dissolve
    "夜里玩到忘了时间，一看表——快十一点。"
    mc "糟了，酒店……我好像，忘记订了。"
    show suqing_surprised at sprite_center with dissolve
    sq "你不是说都安排好了吗！"
    jump date3_hotel


label date3_hotel:
    scene bg_street_night_cold with fade
    "连问五家，全满。只剩最后一家——情侣情趣酒店，还有一间。"
    scene bg_love_hotel_room with dissolve
    "前台暧昧地笑：就剩一间主题房了哦。要不要？"
    show suqing_shy at sprite_center with dissolve
    sq "……只有一间？"

    menu:
        "开吧，我们是一起的，怕什么。":
            $ affinity += 3
        "你要是不愿意，我们再想办法。":
            $ trust += 6
            $ affinity += 2
        "不然我去网吧将就，你睡酒店？":
            $ trust += 8
            $ affinity += 2

    "最终，我们还是走进了那间房。"
    scene cg_love_hotel with dissolve
    "迷幻的灯光在天花板上缓缓流动。她坐在床边，抱着膝盖，没说话。空气里全是心跳声。"
    show suqing_shy at sprite_center with dissolve
    sq "陆屿……我们是不是，太快了？"

    menu:
        "不想的话，我们就抱着睡。":
            $ trust += 8
            $ affinity += 4
        "我喜欢你，从第一天就是。你愿意吗？":
            $ affinity += 6
            $ did_first_love = True
        "都到这一步了。":
            $ affinity -= 8
            $ trust -= 10

    if did_first_love:
        call scene_first_love

    "清晨，苏晴手机亮起：韩宇学长——参加“新锐内衣设计大赛”的初稿，记得这周交我帮你看看。"
    show suqing_normal at sprite_center with dissolve
    sq "是韩宇学长，我们设计社团的团长。他特别照顾我们，这次比赛也是他推荐的。"

    menu:
        "有学长带你们，挺好的。":
            $ affinity += 3
        "他对你……未免也太上心了。":
            $ suspicion += 5
            $ affinity -= 3
        "那我得好好谢谢他。":
            $ affinity += 1
            $ suspicion += 3
    jump settle_hot


label scene_first_love:
    scene cg_first_love with dissolve
    "她的呼吸乱了。我低下头，吻上她的锁骨，她轻轻攥住我的手腕，却没有推开……"
    "那一夜很长，又很短。我只记得她的呼吸，和我自己震耳的心跳。"
    scene black with dissolve
    return


label settle_hot:
    if affinity < AFF_HOT_MIN:
        jump breakup_mid
    jump show_intro
