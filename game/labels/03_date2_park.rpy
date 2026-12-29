# 热恋② · 游乐场生日

label date2_intro:
    scene bg_park_day with fade
    "十月十六号，苏晴生日。"
    show suqing_smile at sprite_center with dissolve
    mc "送你一天。从开园到闭园。"
    sq "你居然记得……我生日朋友圈都没发。"

    menu:
        "先玩，礼物晚上再给。":
            $ affinity += 4
        "现在就想给你看。":
            $ affinity += 3
    jump date2_ride


label date2_ride:
    scene bg_park_roller_coaster with dissolve
    "过山车、旋转木马、鬼屋、抓娃娃。"

    menu:
        "坐第一排！":
            $ affinity += 3
        "你怕就坐我旁边，我抓着你。":
            $ affinity += 5
            $ trust += 3
        "我恐高，你陪我坐别的吧。":
            $ affinity += 2
            $ trust += 4

    scene bg_park_carousel with dissolve
    menu:
        "认真抓，抓到送她。":
            $ affinity += 4
        "抓不到就算了，我给你买。":
            $ affinity += 2
        "抓不到就撒娇让她帮忙。":
            $ affinity += 3

    show suqing_normal at sprite_center with dissolve
    sq "对了，我们社团有位韩宇学长，给我发了好多设计资料，人特别好。"
    mct "那时候，这个名字还没在我心里留下任何重量。"
    sq "陆屿，我好久没这么开心了。谢谢你。"
    jump date2_gift


label date2_gift:
    scene bg_park_dusk with fade
    "天色暗下来。我从包里拿出一个精心包装的盒子。"
    mc "打开看看。"
    scene bg_park_night with dissolve
    show suqing_surprised at sprite_center with dissolve
    "盒子里，是一套我打了两个月工才买下的——性感的女士内衣。蕾丝，深红，还带着一张卡片，上面是我手写的：愿你的梦想，也从这里开始。"
    scene cg_gift_lingerie with dissolve
    sq "……你，你怎么知道我想要这种……"
    mc "你上次翻手机看设计图的时候，收藏了类似的款。"
    sq "你连这个都记得……"
    show suqing_shy at sprite_center with dissolve

    menu:
        "我知道你的梦想。这套，算是提前交的学费。":
            $ affinity += 8
            $ trust += 5
        "因为我想看你穿上它。":
            $ affinity += 4
            $ ntr += 3
        "不喜欢我再去换。":
            $ affinity -= 3
    jump date2_fireworks


label date2_fireworks:
    scene bg_park_fireworks with fade
    "八点整，烟花在头顶炸开。"
    "周围所有人都在抬头。只有我，在看她。她被烟花照亮的侧脸，比烟花还好看。"
    show suqing_smile at sprite_center with dissolve
    sq "……你看我干嘛，看烟花啊。"
    mc "烟花哪有你好看。"

    menu:
        "吻她。":
            pass
        "生日快乐。":
            $ affinity += 2

    scene cg_fireworks_kiss with dissolve
    if renpy.loadable("movies/video_fireworks.webm"):
        scene video_fireworks with dissolve
        pause 6.0
    "烟花一朵接一朵。我们谁也没说话。那一刻，我以为会是一辈子。"

    show suqing_normal at sprite_center with dissolve
    "手机震了一下。是顾曼学姐：学弟，今天玩得开心吗？记得防晒。——隔了一整天，才发的问候。"
    menu:
        "谢谢学姐关心。":
            $ affinity += 2
        "秒回并聊起来。":
            $ senpai_favor += 6
        "假装没看到。":
            $ trust += 3
    jump date3_intro
