# 素材绑定：把 game/images 与 game/movies 下的文件名绑定为 Ren'Py 图像名。
# 关键：素材缺失时自动使用占位图，保证剧本可以无条件跑通。
# 你生成好素材后，按 素材清单.md 的命名放入对应文件夹即可自动生效，无需改代码。

init -10 python:

    def _ph(name, w=1920, h=1080, bg="#22303c", fg="#ffffff", size=48):
        """生成一个带名称的占位图。"""
        return Fixed(
            Solid(bg),
            Text("【" + name + "】", size=size, color=fg,
                 outlines=[(3, "#000000", 0, 0)], xalign=0.5, yalign=0.5),
            xysize=(w, h),
        )

    def _find(path, exts=(".png", ".jpg", ".jpeg", ".webp")):
        """按 extension 依次探测真实文件，返回存在的路径或 None。"""
        if renpy.loadable(path):
            return path
        base = path.rsplit(".", 1)[0]
        for e in exts:
            if renpy.loadable(base + e):
                return base + e
        return None

    def _asset(path, name, kind="bg"):
        """存在则用真实图片，否则用占位图。"""
        found = _find(path)
        if found:
            return found
        if kind == "char":
            # 立绘：透明底占位，避免挡住背景
            return _ph(name, 1000, 1600, "#00000000", "#ffffff", 36)
        if kind == "video":
            return _ph(name, 1920, 1080, "#000000", "#ffffff", 48)
        return _ph(name, 1920, 1080, "#22303c", "#ffffff", 48)

    def _video(path, name):
        """存在则用 Movie 播放，否则用占位图。"""
        found = _find(path, (".webm", ".mp4", ".ogv"))
        if found:
            return Movie(play=found, loop=True)
        return _ph(name, 1920, 1080, "#000000", "#ffffff", 48)


# ---------------- 背景 game/images/bg/ ----------------
image bg_campus_evening = _asset("images/bg/bg_campus_evening.png", "bg_campus_evening", "bg")
image bg_campus_lake = _asset("images/bg/bg_campus_lake.png", "bg_campus_lake", "bg")
image bg_street_weekend = _asset("images/bg/bg_street_weekend.png", "bg_street_weekend", "bg")
image bg_jubensha_entrance = _asset("images/bg/bg_jubensha_entrance.png", "bg_jubensha_entrance", "bg")
image bg_jubensha_lobby = _asset("images/bg/bg_jubensha_lobby.png", "bg_jubensha_lobby", "bg")
image bg_jubensha_room_dark = _asset("images/bg/bg_jubensha_room_dark.png", "bg_jubensha_room_dark", "bg")
image bg_jubensha_corridor = _asset("images/bg/bg_jubensha_corridor.png", "bg_jubensha_corridor", "bg")
image bg_street_rain = _asset("images/bg/bg_street_rain.png", "bg_street_rain", "bg")
image bg_park_day = _asset("images/bg/bg_park_day.png", "bg_park_day", "bg")
image bg_park_gate = _asset("images/bg/bg_park_gate.png", "bg_park_gate", "bg")
image bg_park_roller_coaster = _asset("images/bg/bg_park_roller_coaster.png", "bg_park_roller_coaster", "bg")
image bg_park_carousel = _asset("images/bg/bg_park_carousel.png", "bg_park_carousel", "bg")
image bg_park_dusk = _asset("images/bg/bg_park_dusk.png", "bg_park_dusk", "bg")
image bg_park_night = _asset("images/bg/bg_park_night.png", "bg_park_night", "bg")
image bg_park_fireworks = _asset("images/bg/bg_park_fireworks.png", "bg_park_fireworks", "bg")
image bg_train = _asset("images/bg/bg_train.png", "bg_train", "bg")
image bg_travel_scenic = _asset("images/bg/bg_travel_scenic.png", "bg_travel_scenic", "bg")
image bg_travel_old_street = _asset("images/bg/bg_travel_old_street.png", "bg_travel_old_street", "bg")
image bg_travel_bbq = _asset("images/bg/bg_travel_bbq.png", "bg_travel_bbq", "bg")
image bg_travel_night_mountain = _asset("images/bg/bg_travel_night_mountain.png", "bg_travel_night_mountain", "bg")
image bg_street_night_cold = _asset("images/bg/bg_street_night_cold.png", "bg_street_night_cold", "bg")
image bg_love_hotel_room = _asset("images/bg/bg_love_hotel_room.png", "bg_love_hotel_room", "bg")
image bg_design_room = _asset("images/bg/bg_design_room.png", "bg_design_room", "bg")
image bg_hotel_competition_night = _asset("images/bg/bg_hotel_competition_night.png", "bg_hotel_competition_night", "bg")
image bg_campus_office = _asset("images/bg/bg_campus_office.png", "bg_campus_office", "bg")
image bg_cafe_night = _asset("images/bg/bg_cafe_night.png", "bg_cafe_night", "bg")
image bg_senpai_apartment = _asset("images/bg/bg_senpai_apartment.png", "bg_senpai_apartment", "bg")
image bg_campus_dorm_night = _asset("images/bg/bg_campus_dorm_night.png", "bg_campus_dorm_night", "bg")
image bg_campus_library = _asset("images/bg/bg_campus_library.png", "bg_campus_library", "bg")
image bg_design_club = _asset("images/bg/bg_design_club.png", "bg_design_club", "bg")
image bg_seminar_room = _asset("images/bg/bg_seminar_room.png", "bg_seminar_room", "bg")
image bg_campus_year2_spring = _asset("images/bg/bg_campus_year2_spring.png", "bg_campus_year2_spring", "bg")
image bg_campus_year2_night = _asset("images/bg/bg_campus_year2_night.png", "bg_campus_year2_night", "bg")
image bg_apartment_door = _asset("images/bg/bg_apartment_door.png", "bg_apartment_door", "bg")
image bg_campus_rain = _asset("images/bg/bg_campus_rain.png", "bg_campus_rain", "bg")
image bg_menu = _asset("images/bg/bg_menu.png", "bg_menu", "bg")

# ---------------- 立绘 game/images/char/（透明底 PNG） ----------------
image suqing_normal = _asset("images/char/suqing_normal.png", "suqing_normal", "char")
image suqing_smile = _asset("images/char/suqing_smile.png", "suqing_smile", "char")
image suqing_shy = _asset("images/char/suqing_shy.png", "suqing_shy", "char")
image suqing_excited = _asset("images/char/suqing_excited.png", "suqing_excited", "char")
image suqing_scared = _asset("images/char/suqing_scared.png", "suqing_scared", "char")
image suqing_surprised = _asset("images/char/suqing_surprised.png", "suqing_surprised", "char")
image suqing_proud = _asset("images/char/suqing_proud.png", "suqing_proud", "char")
image suqing_sad = _asset("images/char/suqing_sad.png", "suqing_sad", "char")
image suqing_angry = _asset("images/char/suqing_angry.png", "suqing_angry", "char")
image suqing_rain = _asset("images/char/suqing_rain.png", "suqing_rain", "char")
image suqing_lingerie = _asset("images/char/suqing_lingerie.png", "suqing_lingerie", "char")
image guman_normal = _asset("images/char/guman_normal.png", "guman_normal", "char")
image guman_smile = _asset("images/char/guman_smile.png", "guman_smile", "char")
image guman_seductive = _asset("images/char/guman_seductive.png", "guman_seductive", "char")
image hanyu_normal = _asset("images/char/hanyu_normal.png", "hanyu_normal", "char")
image hanyu_smile = _asset("images/char/hanyu_smile.png", "hanyu_smile", "char")
image zhoushui_normal = _asset("images/char/zhoushui_normal.png", "zhoushui_normal", "char")
image zhoushui_playful = _asset("images/char/zhoushui_playful.png", "zhoushui_playful", "char")

# ---------------- 特殊 CG game/images/cg/ ----------------
image cg_prologue_hold_hands = _asset("images/cg/cg_prologue_hold_hands.png", "cg_prologue_hold_hands", "cg")
image cg_jubensha_hug = _asset("images/cg/cg_jubensha_hug.png", "cg_jubensha_hug", "cg")
image cg_gift_lingerie = _asset("images/cg/cg_gift_lingerie.png", "cg_gift_lingerie", "cg")
image cg_fireworks_kiss = _asset("images/cg/cg_fireworks_kiss.png", "cg_fireworks_kiss", "cg")
image cg_park_ride = _asset("images/cg/cg_park_ride.png", "cg_park_ride", "cg")
image cg_travel_photos = _asset("images/cg/cg_travel_photos.png", "cg_travel_photos", "cg")
image cg_love_hotel = _asset("images/cg/cg_love_hotel.png", "cg_love_hotel", "cg")
image cg_first_love = _asset("images/cg/cg_first_love.png", "cg_first_love", "cg")
image cg_lingerie_show = _asset("images/cg/cg_lingerie_show.png", "cg_lingerie_show", "cg")
image cg_secret_weapon = _asset("images/cg/cg_secret_weapon.png", "cg_secret_weapon", "cg")
image cg_secret_love = _asset("images/cg/cg_secret_love.png", "cg_secret_love", "cg")
image cg_senpai_temptation = _asset("images/cg/cg_senpai_temptation.png", "cg_senpai_temptation", "cg")
image cg_bad_ending_confront = _asset("images/cg/cg_bad_ending_confront.png", "cg_bad_ending_confront", "cg")
image cg_breakup = _asset("images/cg/cg_breakup.png", "cg_breakup", "cg")
image cg_ntr_clue = _asset("images/cg/cg_ntr_clue.png", "cg_ntr_clue", "cg")
image cg_ntr_peek = _asset("images/cg/cg_ntr_peek.png", "cg_ntr_peek", "cg")
image cg_happy_ending = _asset("images/cg/cg_happy_ending.png", "cg_happy_ending", "cg")

# ---------------- 特殊视频 game/movies/ ----------------
image video_opening = _video("movies/video_opening.webm", "video_opening")
image video_fireworks = _video("movies/video_fireworks.webm", "video_fireworks")
image video_first_love = _video("movies/video_first_love.webm", "video_first_love")
image video_ending_happy = _video("movies/video_ending_happy.webm", "video_ending_happy")
image video_ntr = _video("movies/video_ntr.webm", "video_ntr")
