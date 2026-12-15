# -*- coding: utf-8 -*-
"""figs_geo1.py — 地理上卷《为什么这里下雨那里旱？》全部插图（f3401—f3436）"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import svgkit as _sk
from svgkit import svg, T, line, arrow, curve, box, chip, dot, title, sub, axis

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "geo1-kids", "assets")
os.makedirs(A, exist_ok=True)

PAPER = "#f5f1e6"
INK = "#201c18"; INK2 = "#4a443c"; INK3 = "#8b8272"
RED = "#8a3a24"; TEAL = "#2c4f5a"; GOLD = "#a67f28"
LINE = "#d9d0bd"; CARD = "#fdfbf3"; SOFT = "#eee7d6"
BLUE = "#2c4f5a"

_sk.PAPER, _sk.INK, _sk.INK2, _sk.INK3 = PAPER, INK, INK2, INK3
_sk.RED, _sk.TEAL, _sk.GOLD, _sk.LINE, _sk.CARD = RED, TEAL, GOLD, LINE, CARD
_sk.STYLE = ('<style>text{font-family:"PingFang SC","Noto Sans SC",system-ui,sans-serif;fill:%s}'
             '.serif{font-family:"Songti SC","Noto Serif SC",serif}'
             '.h{font-weight:600;fill:%s}.m{fill:%s}'
             '</style>' % (INK, INK, INK2))

FNS = []
def reg(fn):
    FNS.append(fn); return fn

def out(name, w, h, body):
    open(os.path.join(A, name + ".svg"), "w", encoding="utf-8").write(svg(w, h, body))

def axish(x0, y, x1, ticks=(), labels=(), size=10.5):
    o = [line(x0, y, x1, y, INK2, 1.5, marker="ar")]
    step = (x1 - x0 - 20) / max(len(ticks) - 1, 1)
    for i, t in enumerate(ticks):
        xx = x0 + i * step
        o.append(line(xx, y - 4, xx, y + 4, INK2, 1.2))
        if i < len(labels) and labels[i]:
            o.append(T(xx, y + 18, labels[i], size, INK3))
    return "\n".join(o), step

def arc(cx, cy, r, a1, a2, stroke=None, w=1.8):
    import math as _m
    x1 = cx + r * _m.cos(_m.radians(a1)); y1 = cy - r * _m.sin(_m.radians(a1))
    x2 = cx + r * _m.cos(_m.radians(a2)); y2 = cy - r * _m.sin(_m.radians(a2))
    large = 1 if abs(a2 - a1) > 180 else 0
    sweep = 1 if a2 > a1 else 0
    return ('<path d="M%.1f,%.1f A%.1f,%.1f 0 %d %d %.1f,%.1f" fill="none" stroke="%s" stroke-width="%s"/>'
            % (x1, y1, r, r, large, sweep, x2, y2, stroke or INK2, w))

@reg
def f3401_map():
    b = []
    b = [title(56, 40, "全书一条线：八个部件，一台机器", 17),
           sub(56, 62, "分层 → 阳光 → 风 → 水 → 海洋 → 地表 → 植被 → 气候的刻度")]
    b.append(axis(56, 150, 640, ticks=[], labels=[]))
    steps = ["分层", "阳光", "风", "水", "海洋", "地表", "植被", "刻度"]
    cols = [RED, TEAL, GOLD, RED, TEAL, GOLD, RED, TEAL]
    for i, s in enumerate(steps):
        x = 70 + i * 78
        b.append(box(x - 26, 128, 52, 44, [s], CARD, cols[i], cols[i], tsize=12.5))
        if i < 7:
            b.append(arrow(x + 28, 150, x + 50, 150, INK3, 1.6))
    b.append(T(56, 210, "三条线索：水（红）· 热（蓝）· 风（金）——每章都回到「这里下雨那里旱」。", 11, INK2, "start"))
    out("f3401_map", 680, 240, b)


@reg
def f3402_two():
    b = []
    b = [title(56, 40, "同一纬度，两个世界", 17),
           sub(56, 62, "撒哈拉 · 干旱带对亚马逊 · 雨林——差距不在太阳，在太阳之后")]
    b.append(box(70, 90, 250, 130, ["撒哈拉", "副热带高压 · 下沉", "年降水几十毫米", "沙丘 · 绿洲"], CARD, GOLD, GOLD, tsize=13))
    b.append(box(360, 90, 250, 130, ["亚马逊", "赤道低压 · 上升", "年降水两千毫米+", "雨林 · 河网"], CARD, TEAL, TEAL, tsize=13))
    b.append(T(340, 160, "VS", 18, INK3, "middle", "h"))
    b.append(T(56, 240, "同纬度：太阳给的热一样——之后每一步搬运不同。", 11, INK2, "start"))
    out("f3402_two", 680, 260, b)


@reg
def f3403_layers():
    b = []
    b = [title(56, 40, "地表：三层系统的交界面", 17),
           sub(56, 62, "大气圈 · 水圈 · 岩石圈——地理研究这一层「膜」")]
    b.append(box(70, 80, 540, 50, ["大气圈 —— 善变 · 反应最快 · 天气的舞台"], CARD, TEAL, TEAL, tsize=12.5))
    b.append(box(70, 138, 540, 50, ["水圈 —— 稳重 · 三态变化 · 最大的水库"], CARD, RED, RED, tsize=12.5))
    b.append(box(70, 196, 540, 50, ["岩石圈 —— 缓慢 · 百万年节奏 · 一切的底盘"], CARD, GOLD, GOLD, tsize=12.5))
    out("f3403_layers", 680, 260, b)


@reg
def f3404_exchange():
    b = []
    b = [title(56, 40, "三层交换：热 · 水 · 物质", 17),
           sub(56, 62, "每一层都在给别的层打工")]
    b.append(dot(340, 140, 60, SOFT, TEAL, 1.5))
    b.append(T(340, 136, "交换面", 13, INK, "middle", "h"))
    b.append(T(340, 156, "热 · 水 · 物质", 10.5, INK2))
    for ang, lbl, c in [(140, "太阳加热", GOLD), (40, "风吹浪涌", TEAL), (320, "海还热与水", RED)]:
        import math as _m
        x = 340 + 105 * _m.cos(_m.radians(ang)); y = 140 - 105 * _m.sin(_m.radians(ang))
        b.append(arrow(340 + 66 * _m.cos(_m.radians(ang)), 140 - 66 * _m.sin(_m.radians(ang)), x, y, c, 2))
        b.append(T(x + 12 * _m.cos(_m.radians(ang)) + (0 if _m.cos(_m.radians(ang)) >= 0 else -18), y, lbl, 11, c))
    b.append(T(56, 226, "大气的热超过一半来自地面与海面的「二手交付」。", 11, INK2, "start"))
    out("f3404_exchange", 680, 250, b)


@reg
def f3405_mass():
    b = [title(56, 40, "薄薄一层：厚度与质量", 17),
       sub(56, 62, "地球半径六千余公里，三层加起来薄如蛋壳")]
    b.append(box(70, 90, 540, 44, ["大气圈（九成空气在最低十几公里）"], CARD, TEAL, TEAL, tsize=12.5))
    b.append(box(70, 140, 540, 44, ["水圈（平均深约三千米）"], CARD, RED, RED, tsize=12.5))
    b.append(box(70, 190, 540, 44, ["岩石圈（最厚的一层）"], CARD, GOLD, GOLD, tsize=12.5))
    b.append(T(56, 252, "全部城市、农田、河流与沙漠——都在这层比蛋壳还薄的皮上。", 11, INK2, "start"))
    out("f3405_mass", 680, 268, b)


@reg
def f3406_scales():
    b = []
    b = [title(56, 40, "三种时间尺度", 17),
           sub(56, 62, "天气以小时 · 气候以十年 · 地貌以万年")]
    ax, step = axish(70, 160, 610, ticks=[0, 1, 2], labels=["小时—天", "月—十年", "万年—亿年"])
    b.append(T(70 + 0 * step, 140, "天气", 13, RED, "middle", "h"))
    b.append(T(70 + 1 * step, 140, "气候", 13, TEAL, "middle", "h"))
    b.append(T(70 + 2 * step, 140, "地貌", 13, GOLD, "middle", "h"))
    b.append(T(56, 210, "同一颗太阳，照出三种节奏——学科分工由此而来。", 11, INK2, "start"))
    out("f3406_scales", 680, 240, b)


@reg
def f3407_sun():
    b = []
    b = [title(56, 40, "太阳角的两笔账", 17),
           sub(56, 62, "直射管一小块地 · 斜射摊到一大片，还要多交一层「过路费」")]
    for i, (x0, ang, lbl, c) in enumerate([(120, 80, "直射", TEAL), (430, 30, "斜射", GOLD)]):
        import math as _m
        ex = x0 + 140 * _m.cos(_m.radians(ang)); ey = 200 - 140 * _m.sin(_m.radians(ang))
        b.append(line(x0, 200, x0 + 120 * _m.cos(_m.radians(ang)), 200 - 120 * _m.sin(_m.radians(ang)), c, 3, marker="ar"))
        b.append(box(x0 - 60, 202, 120, 22, [lbl], CARD, c, c, tsize=11))
    b.append(T(56, 240, "纬度越高，光越斜：摊得薄、扣得多——热从赤道向两极递减。", 11, INK2, "start"))
    out("f3407_sun", 680, 260, b)


@reg
def f3408_season():
    b = []
    b = [title(56, 40, "四季是「歪」出来的", 17),
           sub(56, 62, "地轴倾斜且方向不变 · 直射点在回归线间摆动")]
    b.append(arc(180, 140, 80, 0, 360, INK2, 1.8))
    b.append(T(180, 140, "☀", 20, GOLD, "middle"))
    b.append(line(180, 40, 180, 240, LINE, 1.2))
    for ang, lbl in [(35, "夏至"), (145, "冬至")]:
        import math as _m
        x = 180 + 80 * _m.cos(_m.radians(ang)); y = 140 - 80 * _m.sin(_m.radians(ang))
        b.append(dot(x, y, 12, SOFT, RED, 1.4))
        b.append(T(x + 0, y - 16, lbl, 11, RED, "middle"))
    b.append(T(330, 110, "春分 · 秋分：直射点过赤道", 11.5, INK2, "start"))
    b.append(T(330, 132, "回归线之间：一年两次太阳当头", 11.5, INK2, "start"))
    b.append(T(330, 154, "「热带」的严格定义由此而来", 11.5, TEAL, "start", "h"))
    out("f3408_season", 680, 240, b)


@reg
def f3409_zone():
    b = []
    b = [title(56, 40, "气候带的第一层骨架", 17),
           sub(56, 62, "太阳角随纬度递变 · 热量从赤道向两极递减")]
    bands = [("热带", RED), ("副热带", GOLD), ("温带", TEAL), ("寒带", INK2)]
    for i, (s, c) in enumerate(bands):
        b.append(box(120, 84 + i * 36, 440, 30, [s + " —— 太阳角 " + ("高" if i == 0 else "低" if i == 3 else "中") + " · 热量" + ("充裕" if i == 0 else "赤字" if i == 3 else "适中")], CARD, c, c, tsize=12))
    b.append(T(56, 226, "骨架只管「热」——「水」的格局要等大气与海洋来盖楼。", 11, INK2, "start"))
    out("f3409_zone", 680, 250, b)


@reg
def f3410_altitude():
    b = []
    b = [title(56, 40, "海拔再改一遍账", 17),
           sub(56, 62, "每升高一千米，平均气温约降六度")]
    for i, (h, t, lbl) in enumerate([(196, "25℃", "山脚 · 常绿林"), (150, "16℃", "半山 · 落叶林"), (104, "7℃", "针叶 · 灌丛"), (60, "0℃", "冰雪带")]):
        c = [RED, GOLD, TEAL, INK2][i]
        b.append(box(80, h - 6, 200, 34, [lbl], CARD, c, c, tsize=11.5))
        b.append(T(302, h + 14, t, 12, c, "start", "h"))
    b.append(line(360, 220, 480, 30, INK2, 2, marker="ar"))
    b.append(T(492, 40, "海拔 ↑", 11, INK2, "start"))
    b.append(T(360, 236, "纬度定骨架，海拔再修一遍——山上的气候带是立起来的纬度。", 11, INK2, "start"))
    out("f3410_altitude", 680, 250, b)


@reg
def f3411_circulation():
    b = []
    b = [title(56, 40, "大气的总循环", 17),
           sub(56, 62, "赤道热空气上升 · 极地冷空气下沉 · 风补位")]
    b.append(T(100, 96, "高空回流", 10.5, TEAL))
    b.append(curve(150, 110, 340, 60, 530, 110, TEAL, 2.2))
    b.append(T(100, 250, "地面回流", 10.5, GOLD))
    b.append(curve(530, 230, 340, 280, 150, 230, GOLD, 2.2))
    b.append(arrow(150, 120, 150, 220, RED, 2.4))
    b.append(arrow(530, 220, 530, 120, RED, 2.4))
    b.append(T(150, 240, "赤道升", 11.5, RED, "middle", "h"))
    b.append(T(530, 104, "极地沉", 11.5, RED, "middle", "h"))
    b.append(T(340, 86, "热往极地搬", 10.5, TEAL, "middle"))
    b.append(T(340, 276, "风往赤道补", 10.5, GOLD, "middle"))
    b.append(T(56, 306, "自转让一圈碎成三圈——下一张图。", 11, INK2, "start"))
    out("f3411_circulation", 680, 316, b)


@reg
def f3412_trade():
    b = []
    b = [title(56, 40, "三圈环流与气压带", 17),
           sub(56, 62, "上升多雨 · 下沉干燥——世界雨旱分布的底稿")]
    b.append(line(340, 70, 340, 270, LINE, 1))
    bands = [(90, "赤道低压带 · 上升 · 多雨", RED), (150, "副热带高压带 · 下沉 · 干燥", GOLD),
             (210, "副极地低压带 · 抬升 · 多雨", RED), (255, "极地高压带 · 下沉 · 干燥", GOLD)]
    for y, s, c in bands:
        b.append(T(80, y, s, 11.5, c, "start", "h"))
    b.append(curve(520, 100, 560, 130, 520, 160, TEAL, 2))
    b.append(curve(520, 165, 555, 195, 520, 225, TEAL, 2))
    b.append(T(500, 92, "低纬圈", 10.5, TEAL, "middle", "h"))
    b.append(T(500, 245, "中纬圈", 10.5, TEAL, "middle", "h"))
    b.append(T(56, 288, "回归线两侧：下沉最盛——撒哈拉的干，是环流写的。", 11, INK2, "start"))
    out("f3412_trade", 680, 300, b)


@reg
def f3413_monsoon():
    b = []
    b = [title(56, 40, "季风的开关", 17),
           sub(56, 62, "半年一换向 · 亚洲把这笔账算得最大")]
    b.append(box(90, 84, 240, 60, ["夏季", "陆热海凉", "海风上陆 → 雨季"], CARD, RED, RED, tsize=12))
    b.append(box(350, 84, 240, 60, ["冬季", "陆冷海温", "陆风下海 → 旱季"], CARD, TEAL, TEAL, tsize=12))
    b.append(arrow(210, 160, 300, 160, RED, 2.4))
    b.append(arrow(470, 160, 380, 160, TEAL, 2.4))
    b.append(T(255, 176, "湿", 12, RED, "middle", "h"))
    b.append(T(425, 176, "干", 12, TEAL, "middle", "h"))
    b.append(T(56, 226, "世界最大的大陆对着最大的大洋——季风最强，数亿人的农时由它安排。", 11, INK2, "start"))
    out("f3413_monsoon", 680, 250, b)


@reg
def f3414_localwind():
    b = []
    b = [title(56, 40, "一叠风图", 17),
           sub(56, 62, "全球环流 · 季风 · 海陆风山谷风——叠起来才是窗前的风")]
    items = [("全球环流", "常年骨架", TEAL), ("季风", "半年换向", RED), ("海陆风", "昼夜换班", GOLD), ("山谷风", "日夜爬滑", TEAL)]
    for i, (s, d, c) in enumerate(items):
        b.append(box(80, 80 + i * 38, 520, 32, [s + " · " + d], CARD, c, c, tsize=12))
    b.append(T(56, 230, "帆船时代沿风带画出「风的高速公路」——一张海图配一张风图，撑起大航海。", 11, INK2, "start"))
    out("f3414_localwind", 680, 250, b)


@reg
def f3415_cycle():
    b = []
    b = [title(56, 40, "水循环全景", 17),
           sub(56, 62, "蒸发上塔 · 凝结成云 · 降落地表 · 分两路归海")]
    b.append(curve(180, 220, 230, 120, 340, 80, TEAL, 2.4))
    b.append(T(196, 140, "蒸发↑", 11.5, TEAL, "start", "h"))
    b.append(box(330, 56, 120, 34, ["云 · 待降水"], CARD, INK2, INK2, tsize=11.5))
    b.append(curve(470, 90, 520, 150, 470, 210, GOLD, 2.4))
    b.append(T(488, 150, "降水↓", 11.5, GOLD, "start", "h"))
    b.append(curve(150, 235, 320, 268, 500, 235, RED, 2.4))
    b.append(T(300, 258, "地表径流 → 归海", 11, RED, "middle", "h"))
    b.append(T(56, 268, "海洋贡献约九成蒸发；蒸发一克水耗约 2500 焦——最贵的一步。", 11, INK2, "start"))
    out("f3415_cycle", 680, 280, b)


@reg
def f3416_river():
    b = []
    b = [title(56, 40, "河流的树", 17),
           sub(56, 62, "流域是一棵倒长的大树 · 分水岭是树冠")]
    trunk = [(340, 240), (340, 180), (340, 130)]
    b.append(line(340, 240, 340, 130, RED, 4))
    branches = [((340, 130), (240, 96)), ((340, 130), (440, 96)), ((340, 180), (260, 155)), ((340, 180), (420, 155))]
    for (x1, y1), (x2, y2) in branches:
        b.append(line(x1, y1, x2, y2, RED, 2.2))
    b.append(T(240, 84, "支流", 11, INK2, "middle"))
    b.append(T(440, 84, "支流", 11, INK2, "middle"))
    b.append(T(340, 258, "干流入海", 11.5, RED, "middle", "h"))
    b.append(line(120, 104, 560, 104, INK2, 1.4))
    b.append(T(570, 108, "分水岭", 10.5, INK2, "start"))
    out("f3416_river", 680, 280, b)


@reg
def f3417_ground():
    b = []
    b = [title(56, 40, "看不见的水库", 17),
           sub(56, 62, "含水层像海绵 · 泉是露头 · 井是取水口")]
    b.append(box(70, 80, 540, 60, ["不透水层之上：土壤与透气带"], SOFT, LINE, None, tsize=12))
    b.append(box(70, 148, 540, 70, ["含水层 —— 孔隙饱含地下水（慢，一天几米）"], "#dce8ea", TEAL, TEAL, tsize=12))
    b.append(dot(480, 148, 8, "#cfe3e6", TEAL, 1.4))
    b.append(T(500, 138, "泉 · 露头", 10.5, TEAL, "start", "h"))
    b.append(line(180, 92, 180, 170, INK2, 2))
    b.append(T(190, 104, "井", 11.5, INK2, "start", "h"))
    b.append(T(56, 236, "旱季河不断流，靠地下水垫底；抽水太快，水位沉降与倒灌跟着来。", 11, INK2, "start"))
    out("f3417_ground", 680, 260, b)


@reg
def f3418_flood():
    b = []
    b = [title(56, 40, "同一场暴雨的两种命运", 17),
           sub(56, 62, "海绵式地面吃水缓洪 · 石板式地面径流暴涨")]
    b.append(box(70, 84, 250, 90, ["海绵式", "湿地 · 森林 · 透水地面", "吃水 · 缓洪 · 匀速释放"], CARD, TEAL, TEAL, tsize=12))
    b.append(box(360, 84, 250, 90, ["石板式", "水泥 · 沥青", "不透水 · 径流暴涨"], CARD, RED, RED, tsize=12))
    b.append(curve(120, 210, 195, 210, 270, 210, TEAL, 2.2))
    b.append(T(195, 226, "下游压力小", 10.5, TEAL, "middle"))
    b.append(curve(410, 210, 485, 198, 560, 210, RED, 2.2))
    b.append(T(485, 226, "下游压力大", 10.5, RED, "middle"))
    out("f3418_flood", 680, 250, b)


@reg
def f3419_ocean():
    b = []
    b = [title(56, 40, "海洋的三重身份", 17),
           sub(56, 62, "水库 · 吸热器 · 传送带")]
    for i, (s, d, c) in enumerate([("水库", "装下 97% 的水", RED), ("吸热器", "收下大部分太阳热", GOLD), ("传送带", "洋流把热搬向两极", TEAL)]):
        b.append(box(80 + i * 180, 92, 160, 80, [s, d], CARD, c, c, tsize=13))
    b.append(T(56, 210, "海温升半度，等于给大气一次大额转账——天气预报与气候预测都要先读海。", 11, INK2, "start"))
    out("f3419_ocean", 680, 250, b)


@reg
def f3420_current():
    b = []
    b = [title(56, 40, "洋流与气候", 17),
           sub(56, 62, "暖流沿岸温润多雨 · 寒流沿岸干燥多雾")]
    b.append(line(70, 150, 610, 150, INK2, 1.2))
    b.append(T(60, 154, "海岸", 10.5, INK2, "end"))
    b.append(curve(120, 190, 220, 100, 380, 110, RED, 2.6, marker="ar"))
    b.append(T(250, 96, "暖流", 12, RED, "middle", "h"))
    b.append(T(250, 80, "多雨", 10.5, RED))
    b.append(curve(480, 190, 560, 130, 590, 200, TEAL, 2.6, marker="ar"))
    b.append(T(556, 120, "寒流", 12, TEAL, "middle", "h"))
    b.append(T(566, 140, "干燥多雾", 10.5, TEAL))
    b.append(T(56, 240, "秘鲁沿岸沙漠紧贴太平洋——寒流的杰作。", 11, INK2, "start"))
    out("f3420_current", 680, 260, b)


@reg
def f3421_airsea():
    b = []
    b = [title(56, 40, "海气交换的日常证据", 17),
           sub(56, 62, "海风昼上陆 · 夜里返回——比热容差异的直播")]
    b.append(box(90, 80, 200, 70, ["白天", "陆地热得快", "海风上岸 · 凉"], CARD, GOLD, GOLD, tsize=12))
    b.append(box(390, 80, 200, 70, ["夜里", "陆地冷得快", "陆风下海 · 稳"], CARD, TEAL, TEAL, tsize=12))
    b.append(arrow(300, 150, 380, 150, RED, 2.2))
    b.append(arrow(380, 172, 300, 172, TEAL, 2.2))
    b.append(T(340, 190, "昼夜轮班", 10.5, INK2, "middle"))
    b.append(T(56, 220, "气候学不在远方，在傍晚的海滩上。", 11, INK2, "start"))
    out("f3421_airsea", 680, 240, b)


@reg
def f3422_enso():
    b = []
    b = [title(56, 40, "换档的地图：厄尔尼诺", 17),
           sub(56, 62, "东太平洋增暖 → 雨带洗牌")]
    b.append(box(70, 84, 250, 80, ["赤道东太平洋", "海温异常增暖", "秘鲁沿岸多雨"], CARD, RED, RED, tsize=12))
    b.append(box(360, 84, 250, 80, ["西太平洋一侧", "相对变冷", "印尼澳洲干旱"], CARD, GOLD, GOLD, tsize=12))
    b.append(arrow(320, 124, 360, 124, INK3, 2))
    b.append(T(56, 196, "渔民叫它「圣婴」——民间经验先于科学观测；反向位相叫拉尼娜。", 11, INK2, "start"))
    b.append(T(56, 218, "年际换档不是气候乱了——是机器的正常档位。", 11, TEAL, "start", "h"))
    out("f3422_enso", 680, 250, b)


@reg
def f3423_tug():
    b = []
    b = [title(56, 40, "地貌是一场拔河", 17),
           sub(56, 62, "内力抬升 vs 外力削平——地形是此刻的比分")]
    b.append(arrow(180, 200, 180, 90, RED, 3))
    b.append(T(180, 80, "内力抬升", 12.5, RED, "middle", "h"))
    b.append(T(180, 224, "板块 · 火山", 10.5, RED))
    b.append(arrow(500, 90, 500, 200, TEAL, 3))
    b.append(T(500, 80, "外力削平", 12.5, TEAL, "middle", "h"))
    b.append(T(500, 224, "风化 · 侵蚀", 10.5, TEAL))
    b.append(box(310, 120, 80, 40, ["山地", "比分"], SOFT, GOLD, GOLD, tsize=12))
    out("f3423_tug", 680, 250, b)


@reg
def f3424_uplift():
    b = []
    b = [title(56, 40, "峡谷现场", 17),
           sub(56, 62, "地面抬升 · 河流下切追赶——河与山赛跑")]
    import math as _m
    b.append(line(140, 80, 340, 230, INK2, 2.5))
    b.append(line(540, 80, 340, 230, INK2, 2.5))
    b.append(curve(340, 230, 300, 140, 360, 60, RED, 2.4, marker="ar"))
    b.append(T(376, 70, "河流下切", 11.5, RED, "start", "h"))
    b.append(T(56, 130, "两岸抬升 ↑", 11.5, INK2, "start"))
    b.append(T(56, 240, "峡谷深度 = 双方都拼尽全力的结果。", 11, INK2, "start"))
    out("f3424_uplift", 680, 250, b)


@reg
def f3425_erosion():
    b = []
    b = [title(56, 40, "外力三道工序", 17),
           sub(56, 62, "风化拆解 · 侵蚀搬运 · 堆积卸货")]
    steps = [("风化", "原地拆散", GOLD), ("侵蚀搬运", "流水冰川风", TEAL), ("堆积", "冲积扇 · 三角洲", RED)]
    for i, (s, d, c) in enumerate(steps):
        x = 80 + i * 200
        b.append(box(x, 92, 170, 70, [s, d], CARD, c, c, tsize=13))
        if i < 2: b.append(arrow(x + 172, 127, x + 198, 127, INK3, 1.8))
    b.append(T(56, 210, "三角洲是河流一生卸下的行李——把卸货速度测出来，可反推全流域侵蚀强度。", 11, INK2, "start"))
    out("f3425_erosion", 680, 250, b)


@reg
def f3426_karst():
    b = []
    b = [title(56, 40, "岩溶：会溶解的地表", 17),
           sub(56, 62, "百万年雨水接力 · 地上石峰 · 地下溶洞暗河")]
    import math as _m
    for i, (x, r) in enumerate([(180, 46), (300, 60), (430, 50)]):
        b.append(arc(x, 190, r, 20, 160, GOLD, 2.4))
        b.append(T(x, 190 - r - 10, "峰", 10.5, GOLD, "middle"))
    b.append(box(140, 210, 380, 30, ["地下：溶洞 · 暗河"], "#dce8ea", TEAL, TEAL, tsize=11.5))
    b.append(T(56, 244, "「五天一场雨，三天被漏光」——地表缺水，地下藏水。", 11, INK2, "start"))
    out("f3426_karst", 680, 260, b)


@reg
def f3427_soil():
    b = []
    b = [title(56, 40, "土壤剖面：一本气候履历", 17),
           sub(56, 62, "四层结构 · 一厘米耕作层可能要上百年")]
    layers = [("腐殖质层", "有机质最富", "#5a4a36", "#f0e6d4"), ("淋溶层", "物质被带走", "#8a6a4a", "#f0e6d4"),
              ("淀积层", "物质在此沉积", "#a67f28", "#f0e6d4"), ("母质层", "风化碎屑打底", "#8b8272", "#f0e6d4")]
    for i, (s, d, c, tc) in enumerate(layers):
        b.append(box(90, 76 + i * 38, 420, 34, [s + " · " + d], c, None, None, tsize=12))
    b.append(T(56, 238, "湿热区偏酸偏红 · 干旱区留盐 · 冷湿区攒黑土——剖面即履历。", 11, INK2, "start"))
    out("f3427_soil", 680, 260, b)


@reg
def f3428_belt():
    b = []
    b = [title(56, 40, "一条纬线的换片带", 17),
           sub(56, 62, "雨林 → 季雨林 → 落叶林 → 针叶林 → 苔原")]
    ax, step = axish(60, 170, 620, ticks=[0, 1, 2, 3, 4], labels=["赤道", "回归线", "温带", "寒温带", "极地"])
    bands = [("雨林", RED), ("季雨林", GOLD), ("落叶林", TEAL), ("针叶林", INK2), ("苔原", "#8b8272")]
    for i, (s, c) in enumerate(bands):
        b.append(T(60 + i * step + step / 2, 146, s, 11.5, c, "middle", "h"))
    b.append(T(56, 220, "没有人换场景，只有纬度在变。", 11, INK2, "start"))
    out("f3428_belt", 680, 250, b)


@reg
def f3429_vertical():
    b = []
    b = [title(56, 40, "垂直带谱：立起来的纬度", 17),
           sub(56, 62, "从山脚到山顶 · 几小时走完赤道到极地")]
    b.append(line(180, 230, 400, 50, INK2, 2.5))
    labels = [(220, "常绿阔叶林", RED), (170, "落叶阔叶林", GOLD), (120, "针叶林", TEAL), (80, "灌丛草甸", INK2), (46, "冰雪带", "#8b8272")]
    for y, s, c in labels:
        b.append(T(412, y, s, 11.5, c, "start", "h"))
    b.append(T(56, 240, "山坡朝向再插一手：迎风多雨，背风干燥——一山两套带谱。", 11, INK2, "start"))
    out("f3429_vertical", 680, 260, b)


@reg
def f3430_desertify():
    b = []
    b = [title(56, 40, "荒漠化的回路", 17),
           sub(56, 62, "植被少 → 地表干 → 蒸发亏 → 更旱")]
    b.append(curve(200, 90, 400, 60, 480, 150, RED, 2.2))
    b.append(curve(480, 170, 400, 250, 200, 200, RED, 2.2))
    b.append(T(340, 52, "植被盖度下降", 11.5, RED, "middle", "h"))
    b.append(T(510, 170, "更旱", 12, RED, "middle", "h"))
    b.append(T(340, 262, "土壤裸露 · 蒸发加剧", 11.5, INK2, "middle"))
    b.append(T(56, 120, "治理 = 反向拨回路：固沙 → 育草 → 控牧 → 保水。", 11.5, TEAL, "start", "h"))
    out("f3430_desertify", 680, 274, b)


@reg
def f3431_two_scales():
    b = []
    b = [title(56, 40, "两把尺子", 17),
           sub(56, 62, "天气论小时 · 气候论几十年——混用是一切争论的源头")]
    b.append(box(80, 84, 240, 80, ["天气", "此刻 · 小时到天", "今天热、今天下雨"], CARD, RED, RED, tsize=13))
    b.append(box(360, 84, 240, 80, ["气候", "多年平均与节律", "年均温 · 雨季几月"], CARD, TEAL, TEAL, tsize=13))
    b.append(T(56, 200, "一次寒潮证明不了变冷；一个暖冬也证明不了变暖。", 11, INK2, "start"))
    out("f3431_two_scales", 680, 240, b)


@reg
def f3432_koppen():
    b = []
    b = [title(56, 40, "气候分类：格子是知识的汇率", 17),
           sub(56, 62, "温度 + 降水两组指标 · 装下全世界的气候")]
    grid = [["A 热带", "B 干旱"], ["C 温带", "D 寒温"], ["E 极地", "高山"]]
    for r in range(3):
        for c in range(2):
            b.append(box(100 + c * 240, 82 + r * 40, 220, 34, [grid[r][c]], CARD, [RED, GOLD, TEAL, TEAL, INK2, INK2][r * 2 + c], None, tsize=12))
    b.append(T(56, 226, "边界是人画的——格子之间永远是过渡带。", 11, INK2, "start"))
    out("f3432_koppen", 680, 250, b)


@reg
def f3433_pheno():
    b = []
    b = [title(56, 40, "物候的账本", 17),
           sub(56, 62, "花开 · 初雪 · 雁来 · 冰融——几亿字日记译出古气候")]
    ax, step = axish(70, 160, 610, ticks=[0, 1, 2, 3], labels=["春 · 花开", "夏 · 雷雨", "秋 · 雁来", "冬 · 冰封"])
    b.append(T(56, 208, "物候是「没有温度计年代的温度计」——个人日记成为气候史料。", 11, INK2, "start"))
    out("f3433_pheno", 680, 240, b)


@reg
def f3434_machine():
    b = [title(56, 40, "机器合拢", 17),
       sub(56, 62, "八个部件各就各位 · 气候是合账 · 分布是输出")]
    parts = [("阳光", TEAL), ("风", GOLD), ("水", RED), ("海洋", TEAL), ("地表", GOLD), ("植被", RED), ("刻度", TEAL), ("气候 = 合账", INK2)]
    for i, (s, c) in enumerate(parts):
        fill = SOFT if s.startswith("气候") else CARD
        b.append(box(66 + (i % 4) * 145, 96 + (i // 4) * 56, 130, 44, [s], fill, c, c, tsize=12.5))
    b.append(T(56, 240, "撒哈拉与亚马逊：同一套规则算出的两个解。", 11.5, INK2, "start", "h"))
    out("f3434_machine", 680, 258, b)


@reg
def f3435_distribution():
    b = []
    b = [title(56, 40, "随身带的机器", 17),
           sub(56, 62, "推给任何地点 · 出来一份「分布的理由清单」")]
    b.append(box(80, 84, 200, 100, ["输入", "一个地点"], SOFT, INK2, None, tsize=13))
    b.append(arrow(286, 134, 330, 134, GOLD, 2.6))
    b.append(T(308, 120, "八部件过账", 10.5, GOLD, "middle"))
    b.append(box(336, 84, 260, 100, ["输出", "热 · 风 · 水 · 海 · 地 · 绿 · 尺", "分步的理由清单"], CARD, TEAL, TEAL, tsize=12))
    b.append(T(56, 216, "分清主次，解释才算完成——只罗列不算。", 11, INK2, "start"))
    out("f3435_distribution", 680, 240, b)


@reg
def f3436_chrono():
    b = []
    b = [title(56, 40, "三千年，二十八个坐标", 17),
           sub(56, 62, "从影子测量到卫星快门 · 观测精度与地理学一起长大")]
    ax, step = axish(60, 160, 620, ticks=list(range(7)),
                     labels=["前3世纪", "唐宋", "明", "19世纪", "20世纪中", "卫星时代", "今天"])
    ups = [("测地", TEAL), ("制图", GOLD), ("游记", RED), ("带谱", TEAL), ("分类", TEAL), ("卫星", RED), ("数据", TEAL)]
    for i, (s, c) in enumerate(ups):
        x = 60 + i * step
        b.append(dot(x, 160, 4.5, PAPER, c, 1.4))
        b.append(T(x, 138, s, 10.5, c, "middle", "h"))
    b.append(T(56, 220, "三个波次：记路画图 → 系统化 → 观测网——每波都把「分布的理由」加固一层。", 11, INK2, "start"))
    out("f3436_chrono", 680, 260, b)


if __name__ == "__main__":
    for f in FNS:
        f()
    print("共 %d 张" % len(FNS))
