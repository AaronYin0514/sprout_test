# 变量与阈值

# ---- 结局判定阈值 ----
define AFF_LOVE_END = 70   # 美好结局：好感度 >= 该值
define AFF_BAD = 40        # 坏结局：好感度 < 该值
define NTR_HIGH = 45       # NTR 结局：NTR 值 >= 该值（理论峰值 51）
define NTR_LOW = 50        # 坏结局：NTR 值 < 该值
define NTR_NOT = 40        # 美好结局：NTR 值 < 该值

# ---- 阶段底线（低于则提前分手）----
define AFF_HOT_MIN = 10    # 热恋阶段结束
define AFF_SHOW_MIN = 15   # 高潮阶段结束

# ---- 主线数值 ----
default affinity = 0       # 好感度（核心）
default ntr = 0            # NTR 倾向值
default trust = 0          # 女主对男主的信任
default suspicion = 0      # 女主对男主的怀疑
default senpai_favor = 0   # 学姐好感（隐藏）

# ---- 关键旗标 ----
default flag_senpai_met = False     # 已见过 / 听过学姐
default flag_senpai_reject = False  # 已明确拒绝学姐
default flag_senpai_cross = False   # 已与学姐越界
default flag_senpai_ambig = False   # 与学姐暧昧
default flag_ntr_seed = False       # NTR 种子（影响隐藏结局）

# ---- 剧情过程旗标 ----
default did_first_love = False
default did_secret_love = False
