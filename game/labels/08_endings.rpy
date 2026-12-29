# 结局分支：结算 + 美好 / 坏 / NTR / 将就 + 中途分手

label settle_end:
    "时间飞快。大一结束，大二开始。"
    if affinity < 20 and ntr >= NTR_HIGH and flag_ntr_seed:
        jump ending_ntr
    elif affinity < AFF_BAD and ntr < NTR_LOW:
        jump ending_bad
    elif affinity >= AFF_LOVE_END and ntr < NTR_NOT:
        jump ending_happy
    else:
        jump ending_ok


# ---------- 美好结局 ----------
label ending_happy:
    scene bg_campus_year2_spring with fade
    "大二开学。梧桐又绿了。我和苏晴，还在一起。"
    show suqing_smile at sprite_center with dissolve
    sq "我参加了新一届比赛。这次，我要拿冠军。"
    mc "那我继续当你的头号评委。"
    sq "成交。"
    scene cg_happy_ending with dissolve
    "有些喜欢，是可以慢慢练习，然后一辈子的。"
    scene black with fade
    "—— 完 ——"
    return


# ---------- 坏结局 ----------
label ending_bad:
    scene bg_campus_year2_night with fade
    "大二。我开始失眠。她的手机总是扣着放，身上有不属于我的香水味。"
    "那天，我在咖啡馆的角落，看见了她和韩宇。她笑得那么开心，是我很久没见过的样子。"
    scene cg_bad_ending_confront with dissolve
    "当晚，我摊牌了。"
    mc "苏晴，你和韩宇，到底是什么关系？"
    show suqing_sad at sprite_center with dissolve
    sq "……你就只会在这种时候，才想起问我。"
    sq "你什么时候，认真听我说过一句话？你说支持我的梦想，可我所有的兴奋，都是对别人讲的啊！"
    "我们都没有错。又好像，都错了。"
    scene cg_breakup with dissolve
    "我们输给了「理所当然」。"
    scene black with fade
    "—— 完 ——"
    return


# ---------- NTR 隐藏结局 ----------
label ending_ntr:
    scene bg_campus_year2_night with fade
    "我承认，我从没真正阻止过什么。那些暧昧的话语、纵容的眼神，我都默许了。"
    "甚至——有一种隐秘的、羞耻的期待。"
    show suqing_normal at sprite_center with dissolve
    sq "陆屿。你不是不爱我。你是……不敢爱我。又不想放手。"
    sq "那就，我替你做决定吧。"
    scene bg_apartment_door with fade
    "三天后，我收到一条短信。是她发的，只有一个定位。"
    "和一件……我在抽屉里找了很久的东西——那套生日内衣，不见了。"
    "我到了那个地址。门虚掩着。"
    scene cg_ntr_clue with dissolve
    "门缝里，我看见了她。她穿着那件深红色的内衣。她知道我会来。她故意的。"
    "她回头，隔着门缝，看了我一眼。眼神里什么都没有，又好像什么都有。"
    scene cg_ntr_peek with dissolve
    "她终于得到了她想要的——一个亲眼看见的、无法否认的答案。而我，得到了我「想要」的。"
    scene black with fade
    "—— 完 ——"
    return


# ---------- 将就结局 ----------
label ending_ok:
    scene bg_campus_year2_night with fade
    "大二开学。我们还在一起，只是话越来越少。"
    show suqing_normal at sprite_center with dissolve
    sq "……下课后，你有空吗？"
    mc "嗯，有。"
    "她笑了笑，没再说别的。有些东西，我们都心照不宣地没去碰。"
    "就这样吧。走一步，看一步。"
    scene black with fade
    "—— 完 ——"
    return


# ---------- 中途分手（低好感兜底） ----------
label breakup_mid:
    scene bg_campus_rain with fade
    "她站在雨里，很平静。"
    show suqing_sad at sprite_center with dissolve
    sq "陆屿，我们……算了吧。你连我要什么，都不知道。"
    "她转身走了，没有回头。我站在原地，雨很大。"
    scene black with fade
    "有些感情，还没开始，就已经结束了。"
    "—— 完 ——"
    return
