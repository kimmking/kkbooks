# -*- coding: utf-8 -*-
"""figs_astro.py — 天文学卷全部插图（f401—f436）"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import *

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "astronomy-kids", "assets")
os.makedirs(A, exist_ok=True)

PAPER = "#eef0f2"
INK = "#191d24"
INK2 = "#42495a"
INK3 = "#7e8598"
RED = "#8d3b3b"
TEAL = "#2b4a6f"
GOLD = "#a8822f"
LINE = "#ccd2dd"
CARD = "#f7f8fa"


import svgkit as _sk
_sk.LINE = LINE
_sk.CARD = CARD
_sk.PAPER = PAPER


def out(name, w, h, body):
    open(os.path.join(A, name + ".svg"), "w", encoding="utf-8").write(svg(w, h, body, bg=PAPER))
    print(" ", name, w, "x", h)


def starfield(x0, y0, w, h, n, seed=5, r=1.5, col=INK3, op=.8):
    """一小片星点：给银河、天区之类的图垫底。"""
    import random
    random.seed(seed)
    o = []
    for _ in range(n):
        px = x0 + random.uniform(4, w - 4)
        py = y0 + random.uniform(4, h - 4)
        o.append(dot(px, py, r * random.uniform(.55, 1.35), col, op=op))
    return "\n".join(o)


# ---------------- 序 · 抬头看到的不是「上面」 ----------------
def f401_ruler():
    """一把尺：全书地图，从 1 米到 10^26 米"""
    b = [title(70, 52, "一把尺", 19),
         sub(70, 74, "全书地图：每章换一个尺度。每翻一章，上一章的东西就缩成一个点。")]
    rows = [
        ("1 米", "你", 8),
        ("38 万公里", "地月距离 · 1.3 秒光", 18),
        ("1.5 亿公里", "日地距离 · 8 分 20 秒光", 30),
        ("10¹⁴ 米", "海王星轨道 · 4 小时光", 42),
        ("10¹⁶ 米", "奥尔特云 · 太阳引力的边界", 56),
        ("4.2 光年", "比邻星 · 最近的恒星邻居", 84),
        ("1000 光年", "肉眼能看到的恒星大多在这一层", 118),
        ("10 万光年", "银河系的直径", 168),
        ("250 万光年", "仙女座星系 · 最近的旋涡邻居", 208),
        ("1 亿光年", "室女座星系团", 248),
        ("10 亿光年", "拉尼亚凯亚超星系团", 292),
        ("138 亿光年", "可观测宇宙的边界 · 光走了多久", 350),
    ]
    x0 = 290
    b.append(line(x0, 108, x0, 460, LINE, 1.4))
    for i, (lab, ev, w) in enumerate(rows):
        y = 124 + i * 28
        b.append(T(x0 - 12, y + 4, lab, 11, INK2, "end", "h"))
        b.append('<rect x="%d" y="%d" width="%d" height="7" rx="2" fill="%s"/>'
                 % (x0 + 8, y - 4, w, TEAL if i < 8 else (GOLD if i < 10 else RED)))
        b.append(T(x0 + w + 16, y + 3, ev, 11, INK3, "start"))
    b.append(T(x0 - 12, 486, "指数每涨一格，就换一章。", 11, INK3, "end"))
    out("f401_ruler", 1060, 500, b)


def f402_celestial():
    """天球：抬头看到的是球的内壁，不是「上面」"""
    b = [title(70, 52, "天球", 19),
         sub(70, 74, "抬头看到的不是「上面」，是一张球的内壁——星星钉在球上，球跟着你转。")]
    # 左：人站在地上看球
    cx, cy, r = 250, 290, 130
    b.append('<circle cx="%d" cy="%d" r="%d" fill="none" stroke="%s" stroke-width="1.6"/>' % (cx, cy, r, LINE))
    # 地平线
    b.append(line(cx - r, cy, cx + r, cy, LINE, 1.4))
    b.append(T(cx - r + 4, cy - 8, "地平线", 10.5, INK3, "start"))
    # 星点
    import random
    random.seed(7)
    for _ in range(16):
        ang = random.uniform(0, 2 * math.pi)
        rr = random.uniform(20, r - 14)
        px, py = cx + rr * math.cos(ang), cy + rr * math.sin(ang)
        if py < cy + 6 and py > cy - r + 8:
            b.append(dot(px, py, random.uniform(1.6, 3), INK2))
    b.append(T(cx, cy + r + 26, "你站在球心", 12, INK, "middle", "h"))
    b.append(T(cx, cy + r + 46, "星星远近不同，但看起来都钉在同一个球面上", 10.5, INK3, "middle"))
    # 箭头：天球自转
    b.append(curve(cx - r + 10, cy - 70, cx, cy - r - 34, cx + r - 10, cy - 70, TEAL, 1.6, None, "at"))
    b.append(T(cx, cy - r - 30, "一天转一圈", 10.5, TEAL, "middle"))
    # 右：三条结论
    items = [("看到的位置", "方向，不是距离"),
             ("球为什么转", "其实是地球在转"),
             ("北极星", "几乎不动，因为正好对着地轴")]
    for i, (h, d) in enumerate(items):
        b.append(box(520, 130 + i * 92, 460, 74, [h, d], accent=TEAL, tsize=15, bsize=12.5))
    b.append(T(520, 420, "天球不是真的球——是「把所有方向都投影到一个球上」的办法。", 11.5, INK3, "start"))
    out("f402_celestial", 1060, 470, b)


def f403_nested():
    """三层嵌套：地心 → 日心 → 无中心"""
    b = [title(70, 52, "三层嵌套", 19),
         sub(70, 74, "地心 → 日心 → 无中心：每一层都把上一层的中心，挪到边上。")]
    panels = [
        ("地心说 · 托勒密", "地球在中心，本轮套均轮", RED, 150),
        ("日心说 · 哥白尼", "太阳在中心，地球绕着跑", TEAL, 250),
        ("无中心 · 哈勃之后", "没有中心——处处是中心", GOLD, 350),
    ]
    for i, (nm, d, col, w) in enumerate(panels):
        x = 60 + i * 330
        b.append(box(x, 110, 300, 250, [], fill=CARD, stroke=LINE))
        b.append(T(x + 150, 136, nm, 14, col, "middle", "h"))
        b.append(T(x + 150, 156, d, 10.5, INK3, "middle"))
        cx, cy = x + 150, 250
        if i == 0:
            b.append('<circle cx="%d" cy="%d" r="86" fill="none" stroke="%s" stroke-width="1.4"/>' % (cx, cy, LINE))
            b.append('<circle cx="%d" cy="%d" r="52" fill="none" stroke="%s" stroke-width="1.2"/>' % (cx, cy, LINE))
            b.append(dot(cx, cy, 6, GOLD))
            b.append(T(cx, cy + 16, "地", 10, GOLD, "middle"))
            # 本轮
            bx, by = cx + 52, cy
            b.append('<circle cx="%d" cy="%d" r="16" fill="none" stroke="%s" stroke-width="1.2"/>' % (bx, by, RED))
            b.append(dot(bx, by - 16, 3.4, RED))
            b.append(T(bx + 2, by + 30, "本轮", 9.5, RED, "middle"))
        elif i == 1:
            b.append('<circle cx="%d" cy="%d" r="86" fill="none" stroke="%s" stroke-width="1.4"/>' % (cx, cy, LINE))
            b.append('<circle cx="%d" cy="%d" r="52" fill="none" stroke="%s" stroke-width="1.2"/>' % (cx, cy, LINE))
            b.append(dot(cx, cy, 8, GOLD))
            b.append(T(cx, cy + 20, "日", 10, GOLD, "middle"))
            b.append(dot(cx + 52, cy, 4, TEAL))
            b.append(T(cx + 52, cy - 12, "地", 9.5, TEAL, "middle"))
        else:
            for gx, gy in [(cx - 60, cy - 40), (cx + 55, cy - 55), (cx + 70, cy + 45), (cx - 45, cy + 60), (cx + 5, cy + 5)]:
                b.append(dot(gx, gy, 4, INK2))
                b.append('<circle cx="%d" cy="%d" r="16" fill="none" stroke="%s" stroke-width="1" stroke-dasharray="3 3"/>' % (gx, gy, LINE))
            b.append(T(cx, cy + 96, "每个点都以为自己是中心", 10.5, INK3, "middle"))
        b.append(T(x + 150, 388, ["把地球放中间，解释看得见的", "把太阳放中间，数字更省", "连中心都不需要了"][i], 10.5, INK2, "middle"))
    out("f403_nested", 1060, 420, b)


def f404_spectrum():
    """光谱条：一条吸收线往红端挪了多少，就是跑得多快"""
    b = [title(70, 52, "光谱条", 19),
         sub(70, 74, "一条吸收线，往红端挪了多少，就是跑得多快——红移是速度的读数。")]
    # 光谱条
    x0, y0, w, h = 120, 150, 820, 46
    stops = ["紫", "蓝", "青", "绿", "黄", "橙", "红"]
    cols = ["#6d5a9e", "#4a6fa5", "#3f8f8a", "#5f9a5a", "#c9a83a", "#c97a3a", "#a84b2f"]
    for i, c in enumerate(cols):
        b.append('<rect x="%d" y="%d" width="%d" height="%d" fill="%s"/>' % (x0 + i * w / 7, y0, w / 7, h, c))
    b.append('<rect x="%d" y="%d" width="%d" height="%d" fill="none" stroke="%s" stroke-width="1.4"/>' % (x0, y0, w, h, INK))
    b.append(T(x0 + 30, y0 + h + 20, "紫端（波长短）", 11, INK3, "start"))
    b.append(T(x0 + w - 30, y0 + h + 20, "红端（波长长）", 11, INK3, "end"))
    # 三条线：静止、中等、远
    for lab, lx, note in [("静止的线", 0.30, "不动的星"), ("挪了一格", 0.55, "中等距离"), ("挪了两格", 0.82, "很远的星系")]:
        px = x0 + lx * w
        b.append(line(px, y0 - 12, px, y0 + h + 12, INK, 2.4))
        b.append(T(px, y0 - 20, lab, 11.5, INK, "middle", "h"))
        b.append(T(px, y0 + h + 42, note, 10.5, INK3, "middle"))
    # 右：公式感
    b.append(box(700, 280, 300, 96, ["挪多少 = 跑多快", "红移量 ÷ 原波长 = 退行速度 ÷ 光速"], accent=TEAL, tsize=14, bsize=11.5))
    b.append(T(70, 320, "1912 年，勒维特在哈佛算星表；", 12, INK2, "start"))
    b.append(T(70, 340, "1914 年，斯里弗开始量星系的光谱——", 12, INK2, "start"))
    b.append(T(70, 360, "他发现：几乎所有星系的光谱线，都往红端偏。", 12, INK2, "start"))
    out("f404_spectrum", 1060, 400, b)


def f405_starledger():
    """恒星的账本：质量、燃料、寿命"""
    b = [title(70, 52, "恒星的账本", 19),
         sub(70, 74, "质量、燃料、寿命，三者的换算关系——太阳烧 100 亿年，大个子里外翻 100 倍。")]
    rows = [
        ("质量", "燃料的总量", "恒星有多大，就有多少氢"),
        ("燃料", "烧什么", "氢 → 氦，四个质子变一个氦核"),
        ("寿命", "烧多快", "越重烧越猛：寿命 ∝ 质量 ÷ 烧率"),
    ]
    for i, (h, m, d) in enumerate(rows):
        y = 118 + i * 88
        b.append(box(70, y, 250, 68, [h], accent=TEAL, tsize=16, bsize=12))
        b.append(T(340, y + 26, m, 12.5, INK2, "start", "h"))
        b.append(T(340, y + 46, d, 11.5, INK3, "start"))
        if i < 2:
            b.append(arrow(195, y + 68, 195, y + 88, LINE, 1.6))
    # 右：三个例子
    b.append(T(700, 116, "换算成具体数字", 13, INK, "start", "h"))
    ex = [("太阳", "1 个太阳质量", "约 100 亿年", GOLD),
          ("大质量星", "20 个太阳质量", "约 1000 万年", RED),
          ("红矮星", "0.2 个太阳质量", "上万亿年", TEAL)]
    for i, (nm, m, life, col) in enumerate(ex):
        y = 140 + i * 62
        b.append(box(700, y, 300, 50, [], fill=CARD, stroke=LINE))
        b.append(T(716, y + 20, nm, 13, col, "start", "h"))
        b.append(T(716, y + 38, m, 10.5, INK3, "start"))
        b.append(T(984, y + 30, life, 12, INK, "end", "h"))
    b.append(T(70, 400, "一句话：越重的星越亮，也越短命——亮是烧得猛，不是烧得多。", 12, INK3, "start"))
    out("f405_starledger", 1060, 430, b)


def f406_hertzsprung():
    """赫罗图：一张散点图，恒星分群"""
    b = [title(70, 52, "赫罗图", 19),
         sub(70, 74, "一张散点图：横着是温度（反着排），竖着是亮度。恒星自己分成几群，太阳在中间那条带上。")]
    x0, y0, w, h = 150, 120, 560, 300
    b.append('<rect x="%d" y="%d" width="%d" height="%d" fill="none" stroke="%s" stroke-width="1.2"/>' % (x0, y0, w, h, LINE))
    # 轴
    b.append(T(x0 + w / 2, y0 + h + 26, "温度（左低右高，反着排）→", 11, INK3, "middle"))
    b.append(T(x0 - 14, y0 + h / 2, "亮度 ↑", 11, INK3, "middle", rot=-90))
    # 主序带
    pts = []
    import random
    random.seed(3)
    for i in range(46):
        t = i / 45
        px = x0 + 40 + t * (w - 90)
        py = y0 + h - 30 - t * (h - 80) + random.uniform(-14, 14)
        pts.append((px, py))
    for px, py in pts:
        b.append(dot(px, py, 3, TEAL))
    b.append(T(x0 + 130, y0 + h - 60, "主序带", 12, TEAL, "middle", "h"))
    # 红巨星群（右上）
    for _ in range(9):
        px = x0 + w - 90 + random.uniform(-40, 30)
        py = y0 + 60 + random.uniform(-20, 20)
        b.append(dot(px, py, 3.4, RED))
    b.append(T(x0 + w - 80, y0 + 34, "红巨星", 11.5, RED, "middle", "h"))
    # 白矮星群（左下）
    for _ in range(7):
        px = x0 + 60 + random.uniform(-20, 30)
        py = y0 + h - 40 + random.uniform(-16, 16)
        b.append(dot(px, py, 3, GOLD))
    b.append(T(x0 + 80, y0 + h - 4, "白矮星", 11.5, GOLD, "middle", "h"))
    # 太阳
    b.append(dot(x0 + 300, y0 + 150, 5.5, INK))
    b.append(line(x0 + 300, y0 + 150, x0 + 360, y0 + 120, INK3, 1.2))
    b.append(T(x0 + 366, y0 + 118, "太阳", 11.5, INK, "start", "h"))
    # 右：读法
    items = [("横轴是反的", "越往右越热"),
             ("主序带", "九成恒星在这儿"),
             ("红巨星", "烧完了，膨胀"),
             ("白矮星", "剩下的核")]
    for i, (h2, d) in enumerate(items):
        b.append(box(760, 130 + i * 78, 250, 62, [h2, d], accent=TEAL, tsize=13.5, bsize=11.5))
    out("f406_hertzsprung", 1060, 480, b)


def f407_cepheid():
    """造父变星：周期 → 真实亮度 → 距离，三步"""
    b = [title(70, 52, "造父变星", 19),
         sub(70, 74, "一颗会变亮变暗的星：闪得越慢，本身越亮。知道真实亮度，再对比看起来的亮度，就能算距离。")]
    # 左：光变曲线
    x0, y0, w, h = 110, 150, 300, 180
    b.append('<rect x="%d" y="%d" width="%d" height="%d" fill="none" stroke="%s" stroke-width="1.2"/>' % (x0, y0, w, h, LINE))
    b.append(T(x0 - 12, y0 + 10, "亮", 11, INK3, "end"))
    b.append(T(x0 - 12, y0 + h, "暗", 11, INK3, "end"))
    b.append(T(x0 + w / 2, y0 + h + 22, "时间 →", 11, INK3, "middle"))
    # 锯齿波
    import random
    random.seed(11)
    path = []
    for i in range(60):
        t = i / 59
        px = x0 + 14 + t * (w - 28)
        # 快速上升慢速下降
        ph = (t * 3) % 1
        val = ph ** 0.35 if ph < 0.35 else (1 - (ph - 0.35) / 0.65)
        py = y0 + h - 14 - val * (h - 40)
        path.append((px, py))
    d = "M%.1f,%.1f " % path[0] + " ".join("L%.1f,%.1f" % p for p in path[1:])
    b.append('<path d="%s" fill="none" stroke="%s" stroke-width="2"/>' % (d, TEAL))
    b.append(T(x0 + w / 2, y0 - 14, "闪得慢 = 本身亮", 11, TEAL, "middle", "h"))
    # 中：三步
    steps = [("① 量周期", "闪一圈要几天"),
             ("② 查表", "周期 → 真实亮度"),
             ("③ 比亮度", "真实 ÷ 看起来 → 距离")]
    for i, (h2, d2) in enumerate(steps):
        y = 130 + i * 82
        b.append(box(470, y, 250, 64, [h2, d2], accent=GOLD, tsize=13.5, bsize=11.5))
        if i < 2:
            b.append(arrow(595, y + 64, 595, y + 82, LINE, 1.6))
    # 右：勒维特
    b.append(box(760, 130, 250, 190, [], fill=CARD, stroke=LINE, accent=RED))
    b.append(T(885, 156, "勒维特的 1777 颗", 13.5, RED, "middle", "h"))
    b.append(T(885, 180, "1908—1912 年，她在哈佛天文台", 11, INK2, "middle"))
    b.append(T(885, 200, "按星表编号数了 1777 颗造父变星，", 11, INK2, "middle"))
    b.append(T(885, 220, "发现周期和亮度的关系：", 11, INK2, "middle"))
    b.append(T(885, 246, "越亮，闪得越慢", 12.5, INK, "middle", "h"))
    b.append(T(885, 276, "——周光关系", 11, INK3, "middle"))
    b.append(T(70, 372, "哈勃后来用这把尺量星系：勒维特给尺子，哈勃拿去量宇宙。", 12, INK3, "start"))
    out("f407_cepheid", 1060, 400, b)


def f408_expansion():
    """宇宙膨胀：一个正在被拉长的网格"""
    b = [title(70, 52, "宇宙膨胀", 19),
         sub(70, 74, "星系不是自己在跑，是网格在被拉长——每个点看别的点，都在退。")]
    # 左：小网格（过去）
    b.append(T(230, 120, "早先", 12, INK3, "middle", "h"))
    for i in range(4):
        for j in range(4):
            b.append(dot(120 + i * 58, 150 + j * 52, 3.4, INK2))
    for i in range(4):
        b.append(line(120, 150 + i * 52, 120 + 3 * 58, 150 + i * 52, LINE, 1))
    for j in range(4):
        b.append(line(120 + j * 58, 150, 120 + j * 58, 150 + 3 * 52, LINE, 1))
    b.append(T(230, 380, "点少，间距小", 11, INK3, "middle"))
    # 中：箭头
    b.append(arrow(400, 250, 480, 250, TEAL, 2))
    b.append(T(440, 236, "空间在拉长", 11.5, TEAL, "middle", "h"))
    # 右：大网格（现在）
    b.append(T(760, 120, "现在", 12, INK3, "middle", "h"))
    for i in range(4):
        for j in range(4):
            b.append(dot(560 + i * 100, 140 + j * 72, 3.4, INK2))
    for i in range(4):
        b.append(line(560, 140 + i * 72, 560 + 3 * 100, 140 + i * 72, LINE, 1))
    for j in range(4):
        b.append(line(560 + j * 100, 140, 560 + j * 100, 140 + 3 * 72, LINE, 1))
    b.append(T(760, 380, "点没多，间距大了", 11, INK3, "middle"))
    # 哈勃定律
    b.append(box(70, 420, 920, 62, ["哈勃定律：退行速度 ∝ 距离——越远的星系，红移越大",
                                    "1929 年哈勃发现；不是星系在跑，是它们之间的空间在变多"], accent=GOLD, tsize=13.5, bsize=11.5))
    out("f408_expansion", 1060, 500, b)


def f409_rotation():
    """旋转曲线：实测转速 vs 应该的转速"""
    b = [title(70, 52, "旋转曲线", 19),
         sub(70, 74, "星系外缘的恒星转得跟内缘一样快——按看得见的物质算，早就该甩出去了。差的那部分，就是「看不见的」。")]
    x0, y0, w, h = 140, 130, 620, 250
    b.append('<rect x="%d" y="%d" width="%d" height="%d" fill="none" stroke="%s" stroke-width="1.2"/>' % (x0, y0, w, h, LINE))
    b.append(T(x0 + w / 2, y0 + h + 24, "离星系中心的距离 →", 11, INK3, "middle"))
    b.append(T(x0 - 12, y0 + h / 2, "转速", 11, INK3, "middle", rot=-90))
    # 应该的曲线（下降）
    import math
    p1, p2 = [], []
    for i in range(40):
        t = i / 39
        px = x0 + 20 + t * (w - 60)
        v1 = h - 30 - 90 * math.exp(-t * 4) * (1 + t)  # 可见物质：先升后降
        v2 = h - 30 - 110 * (1 - math.exp(-t * 2.2))    # 实测：升了之后平
        p1.append((px, max(y0 + 20, v1)))
        p2.append((px, max(y0 + 20, v2)))
    d1 = "M%.1f,%.1f " % p1[0] + " ".join("L%.1f,%.1f" % p for p in p1[1:])
    d2 = "M%.1f,%.1f " % p2[0] + " ".join("L%.1f,%.1f" % p for p in p2[1:])
    b.append('<path d="%s" fill="none" stroke="%s" stroke-width="2" stroke-dasharray="6 4"/>' % (d1, INK3))
    b.append('<path d="%s" fill="none" stroke="%s" stroke-width="2.4"/>' % (d2, RED))
    b.append(T(x0 + 250, y0 + 60, "按看得见的物质算", 11, INK3, "middle"))
    b.append(T(x0 + 430, y0 + 40, "实测", 11.5, RED, "middle", "h"))
    # 差值阴影提示
    b.append(T(x0 + 480, y0 + 150, "差的那一截", 11, RED, "middle"))
    b.append(T(x0 + 480, y0 + 168, "= 看不见的物质", 11, INK2, "middle"))
    # 右：结论
    items = [("兹威基 1933", "后发座星系团：星系跑太快"),
             ("鲁宾 1970", "旋涡星系旋转曲线：外缘不减速"),
             ("结论", "有东西拽着——但看不见")]
    for i, (h2, d) in enumerate(items):
        b.append(box(800, 140 + i * 80, 210, 64, [h2, d], accent=TEAL, tsize=12.5, bsize=10.5))
    b.append(T(70, 428, "注意：「暗物质」是观测到的现象的名字，不是解释。解释还在找。", 11.5, INK3, "start"))
    out("f409_rotation", 1060, 450, b)


def f410_elements():
    """元素来源：氢氦 → 恒星核聚变 → 超新星 → 你身体里的碳氧铁"""
    b = [title(70, 52, "元素来源", 19),
         sub(70, 74, "你身体里的碳、氧、铁，是哪颗星做的——一条从大爆炸到你的生产线。")]
    stages = [
        ("大爆炸 · 3 分钟", "氢、氦、一点锂", "宇宙里 98% 的原子", TEAL),
        ("恒星核心", "氢 → 氦 → 碳 → 氧", "烧到铁为止", GOLD),
        ("超新星", "铁往上的重元素", "一次爆发，造出半个周期表", RED),
        ("你", "碳、氧、铁、钙", "身体里的重元素，全是星尘", INK),
    ]
    for i, (nm, d, note, col) in enumerate(stages):
        x = 70 + i * 240
        b.append(box(x, 130, 210, 120, [nm, d], accent=col, tsize=14, bsize=11.5))
        b.append(T(x + 105, 270, note, 10.5, INK3, "middle"))
        if i < 3:
            b.append(arrow(x + 210, 190, x + 240, 190, LINE, 1.8))
    b.append(T(70, 330, "证据：陨石里的氦、太阳的谱线、恒星演化模型算出来的比例——都对得上。", 11.5, INK3, "start"))
    out("f410_elements", 1060, 360, b)


def f411_corridor():
    """时间走廊：138 亿年压成 100 米，人类在最后 1 毫米"""
    b = [title(70, 52, "时间走廊", 19),
         sub(70, 74, "把 138 亿年压成一条 100 米的走廊：人类文明，在最后 1 毫米。")]
    x0, y = 80, 200
    b.append(line(x0, y, x0 + 900, y, LINE, 2))
    marks = [
        (0, "大爆炸", TEAL),
        (0.012, "第一批恒星亮起", GOLD),
        (0.055, "银河系成形", GOLD),
        (0.30, "太阳诞生 · 46 亿年前", TEAL),
        (0.68, "最早的生命 · 38 亿年前", TEAL),
        (0.955, "人类出现 · 30 万年前", RED),
        (0.9995, "文明 · 1 万年", RED),
    ]
    for i, (t, lab, col) in enumerate(marks):
        px = x0 + t * 900
        b.append(dot(px, y, 4, col))
        up = (i % 2 == 0)
        ty = y - 26 if up else y + 30
        b.append(line(px, y, px, y - 12 if up else y + 12, LINE, 1.1))
        b.append(T(px, ty, lab, 10.5, col, "middle", "h"))
    b.append(T(x0, y + 66, "0", 10.5, INK3, "middle"))
    b.append(T(x0 + 900, y + 66, "138 亿年", 10.5, INK3, "middle"))
    b.append(T(x0 + 450, y + 100, "走廊全长 100 米。人类文明那 1 万年，占最后 0.00007%——不到 1 毫米。", 12, INK2, "middle"))
    b.append(T(x0 + 450, y + 124, "你站在走廊尽头，回头看不见起点，只看得见最近的一盏灯。", 11.5, INK3, "middle"))
    out("f411_corridor", 1060, 360, b)


def f412_drake():
    """德雷克方程：四个因子连乘"""
    b = [title(70, 52, "德雷克方程", 19),
         sub(70, 74, "把「有多少文明」拆成几个因子相乘——每个都不确定，乘出来从 0.0001 到几百万。")]
    factors = [
        ("恒星形成率", "每年多少颗", "1—10 颗/年"),
        ("有行星的恒星", "比例", "约一半以上"),
        ("宜居行星", "每颗恒星几个", "0.1—3 个"),
        ("真能出现生命", "比例", "？"),
        ("智慧生命", "比例", "？"),
        ("能通讯的文明", "持续多久", "？"),
    ]
    for i, (nm, d, v) in enumerate(factors):
        x = 70 + (i % 3) * 320
        y = 130 + (i // 3) * 92
        b.append(box(x, y, 290, 72, [nm, d], accent=TEAL, tsize=13.5, bsize=11))
        b.append(T(x + 274, y + 56, v, 11.5, GOLD if "？" not in v else RED, "end", "h"))
    b.append(box(70, 330, 920, 66, ["连乘起来：N = R× f p× n e× f l× f i× f c",
                                    "每个因子给区间，结果从 0.0001 到几百万——方程不是答案，是把「不知道」摆出来"], accent=GOLD, tsize=13, bsize=11.5))
    out("f412_drake", 1060, 420, b)


# ---------------- 一 · 地球不是中心 ----------------
def f413_retro():
    """逆行：本轮解释 vs 地球超车"""
    b = [title(70, 52, "逆行", 19),
         sub(70, 74, "火星有时往后走——地心说用本轮解释，日心说用「超车」解释。同一个现象，两套机械。")]
    # 左：本轮
    b.append(T(240, 116, "地心说：本轮", 13, RED, "middle", "h"))
    cx, cy = 240, 250
    b.append('<circle cx="%d" cy="%d" r="96" fill="none" stroke="%s" stroke-width="1.4"/>' % (cx, cy, LINE))
    b.append(dot(cx, cy, 6, GOLD))
    b.append(T(cx, cy + 16, "地", 10, GOLD, "middle"))
    bx, by = cx + 96, cy
    b.append('<circle cx="%d" cy="%d" r="26" fill="none" stroke="%s" stroke-width="1.2"/>' % (bx, by, RED))
    b.append(dot(bx, by, 4, RED))
    b.append(T(bx, by + 42, "本轮：火星绕着本轮上的一点转，本轮再绕地球", 9.5, INK3, "middle"))
    # 中段轨迹示意
    b.append(curve(bx - 26, by, bx, by - 26, bx + 26, by, RED, 1.6, None, None))
    b.append(T(bx, by - 34, "看起来：打个结", 10, RED, "middle"))
    # 右：超车
    b.append(T(760, 116, "日心说：超车", 13, TEAL, "middle", "h"))
    cx2, cy2 = 760, 250
    b.append('<circle cx="%d" cy="%d" r="96" fill="none" stroke="%s" stroke-width="1.4"/>' % (cx2, cy2, LINE))
    b.append('<circle cx="%d" cy="%d" r="58" fill="none" stroke="%s" stroke-width="1.2"/>' % (cx2, cy2, LINE))
    b.append(dot(cx2, cy2, 7, GOLD))
    b.append(T(cx2, cy2 + 18, "日", 10, GOLD, "middle"))
    b.append(dot(cx2 - 58, cy2, 4, TEAL))
    b.append(T(cx2 - 58, cy2 - 12, "地", 9.5, TEAL, "middle"))
    b.append(dot(cx2 + 58, cy2, 4, RED))
    b.append(T(cx2 + 58, cy2 - 12, "火", 9.5, RED, "middle"))
    # 背景星
    b.append(dot(cx2 + 150, cy2 - 40, 2.4, INK3))
    b.append(dot(cx2 + 150, cy2, 2.4, INK3))
    b.append(dot(cx2 + 150, cy2 + 40, 2.4, INK3))
    b.append(line(cx2 - 58, cy2, cx2 + 150, cy2 - 40, INK3, 1, "3 3"))
    b.append(line(cx2 - 58, cy2, cx2 + 150, cy2, INK3, 1, "3 3"))
    b.append(line(cx2 - 58, cy2, cx2 + 150, cy2 + 40, INK3, 1, "3 3"))
    b.append(T(cx2 + 150, cy2 + 66, "从地球看火星：超车时打个结", 10, INK3, "middle"))
    b.append(T(70, 400, "两个模型预测同一件事——但一个用本轮堆，一个用几何。开普勒后来选了后者。", 12, INK3, "start"))
    out("f413_retro", 1060, 430, b)


def f414_parallax():
    """视差：伸拇指测距离，反过来量恒星"""
    b = [title(70, 52, "视差", 19),
         sub(70, 74, "闭上一只眼再睁开，拇指会「跳」一下——地球绕太阳跑半年，近星也会跳。跳多少，就是多远。")]
    # 左：拇指实验
    b.append(T(230, 116, "伸拇指", 13, INK, "middle", "h"))
    b.append(T(230, 136, "同一只拇指，两只眼睛看，位置不同", 10.5, INK3, "middle"))
    b.append(line(150, 180, 310, 180, LINE, 1.4))
    b.append(T(150, 200, "左眼", 10, INK3, "middle"))
    b.append(T(310, 200, "右眼", 10, INK3, "middle"))
    b.append(dot(230, 250, 7, INK2))
    b.append(T(230, 272, "拇指", 10, INK3, "middle"))
    b.append(line(150, 180, 216, 250, INK3, 1.2, "3 3"))
    b.append(line(310, 180, 244, 250, INK3, 1.2, "3 3"))
    b.append(T(230, 300, "两只眼睛的视线差一点 → 位置差一点", 10, INK3, "middle"))
    # 右：地球轨道
    b.append(T(700, 116, "地球轨道", 13, TEAL, "middle", "h"))
    b.append(T(700, 136, "半年跑一条直径 3 亿公里的基线", 10.5, INK3, "middle"))
    ex, ey = 620, 230
    b.append(dot(ex, ey, 8, GOLD))
    b.append(T(ex, ey + 20, "太阳", 10, GOLD, "middle"))
    b.append('<ellipse cx="760" cy="230" rx="150" ry="52" fill="none" stroke="%s" stroke-width="1.4"/>' % LINE)
    b.append(dot(610, 230, 4.5, TEAL))
    b.append(T(610, 214, "地球 A", 10, TEAL, "middle"))
    b.append(dot(910, 230, 4.5, TEAL))
    b.append(T(910, 214, "地球 B", 10, TEAL, "middle"))
    sx, sy = 760, 120
    b.append(dot(sx, sy, 4, RED))
    b.append(T(sx, sy - 12, "近星", 10, RED, "middle"))
    b.append(line(610, 230, sx, sy, INK3, 1.2, "3 3"))
    b.append(line(910, 230, sx, sy, INK3, 1.2, "3 3"))
    b.append(T(760, 168, "两条视线夹角 = 视差", 10.5, INK2, "middle"))
    b.append(T(760, 310, "夹角越小，星越远。角度小于一角秒 → 基线 3 亿公里也量不出来", 10.5, INK3, "middle"))
    b.append(T(70, 380, "1838 年贝塞尔第一次量出恒星的视差（天鹅座 61 星）——太阳到它约 11 光年。", 11.5, INK3, "start"))
    out("f414_parallax", 1060, 410, b)


def f415_inquisition():
    """日心说为什么难接受：四个反对意见"""
    b = [title(70, 52, "日心说为什么难接受", 19),
         sub(70, 74, "1543 年哥白尼出版《天球运行论》，1616 年上禁书目录——中间隔了七十年，四个反对意见一直没人能驳。")]
    objs = [
        ("要是地球在动，石头为什么落在脚边？", "伽利略的回答：一起动，感觉不出来"),
        ("为什么没看到恒星的视差？", "因为恒星太远——视差小于一角秒（1838 年才量到）"),
        ("月亮为什么不掉下来？", "它在「掉」，只是横向速度够快，一直掉不拢"),
        ("地球动了，我们怎么不知道？", "运动是相对的——船离岸，你看的是岸在退"),
    ]
    for i, (q, a) in enumerate(objs):
        x = 70 + (i % 2) * 470
        y = 120 + (i // 2) * 118
        b.append(box(x, y, 440, 96, [q], accent=RED, tsize=12.5, bsize=11))
        b.append(T(x + 220, y + 66, a, 11, TEAL, "middle"))
        b.append(arrow(x + 220, y + 40, x + 220, y + 52, LINE, 1.4))
    b.append(T(70, 380, "四个意见都不致命——但要驳倒它们，得先有望远镜、有引力、有视差。哥白尼只有几何。", 11.5, INK3, "start"))
    out("f415_inquisition", 1060, 410, b)


def f416_telescope():
    """望远镜：四件东西，一次看穿"""
    b = [title(70, 52, "望远镜", 19),
         sub(70, 74, "1609 年伽利略把望远镜指向天上，一次看了四样东西——每一样都在拆地心说。")]
    items = [
        ("月面的山", "月亮不是完美的球", "天也分「天上」和「地下」了"),
        ("木星的四颗卫", "有东西绕着木星转", "不是所有东西都绕地球"),
        ("金星的盈亏", "金星绕太阳转", "本轮的来历被看见"),
        ("银河散成星", "银河不是雾，是亿万个点", "银河比想象的大得多"),
    ]
    for i, (nm, d, why) in enumerate(items):
        x = 70 + i * 240
        b.append(box(x, 120, 210, 110, [nm, d], accent=TEAL, tsize=13.5, bsize=11))
        b.append(T(x + 105, 252, why, 10, INK3, "middle"))
    b.append(T(70, 320, "四件事凑在一起：地球不是中心，太阳在中间——「上面」和「下面」的区别没了。", 12, INK2, "start"))
    b.append(T(70, 346, "代价：1633 年，伽利略 70 岁，在审判庭上跪着读自己的书。", 11.5, INK3, "start"))
    out("f416_telescope", 1060, 380, b)


# ---------------- 二 · 太阳只是普通一颗 ----------------
def f417_fusion():
    """核聚变：四个质子变一个氦核，缺的质量变成光"""
    b = [title(70, 52, "核聚变", 19),
         sub(70, 74, "恒星不是烧煤，是核聚变：四个氢核合成一个氦核，中间缺的一点质量，按 E=mc² 变成了光。")]
    # 左：原料
    b.append(T(200, 120, "原料", 13, INK, "middle", "h"))
    b.append(box(90, 140, 220, 70, ["4 个质子", "每个质量 1.0073 单位"], accent=TEAL, tsize=13, bsize=11))
    b.append(arrow(310, 175, 380, 175, LINE, 1.8))
    # 中：炉子
    b.append(box(380, 140, 300, 70, ["恒星核心", "1500 万度 · 挤在一起"], accent=GOLD, tsize=13, bsize=11))
    b.append(arrow(680, 175, 750, 175, LINE, 1.8))
    # 右：产物
    b.append(T(880, 120, "产物", 13, INK, "middle", "h"))
    b.append(box(750, 140, 240, 70, ["1 个氦核", "质量 1.0042 单位"], accent=RED, tsize=13, bsize=11))
    b.append(T(880, 230, "差 0.0031 单位", 11, INK3, "middle"))
    b.append(T(880, 248, "= 一点质量没了", 11, INK3, "middle"))
    # 下：账
    b.append(box(70, 290, 920, 74, ["E = mc²：少的那点质量，变成了光和热",
                                    "太阳每秒把约 400 万吨质量变成光——烧了 46 亿年，还没烧完"], accent=TEAL, tsize=13, bsize=11.5))
    b.append(T(70, 392, "贝特 1939 年算出这条链；霍伊尔补上了「碳怎么造出来」的共振能级。", 11, INK3, "start"))
    out("f417_fusion", 1060, 420, b)


def f418_balance():
    """恒星的平衡：向外的辐射压 vs 向内的重力"""
    b = [title(70, 52, "恒星的平衡", 19),
         sub(70, 74, "恒星一生都在打架：核聚变往外顶，重力往里压。顶住的那天，它就不动也不灭。")]
    cx = 530
    # 恒星
    b.append('<circle cx="%d" cy="230" r="80" fill="%s" stroke="%s" stroke-width="1.6"/>' % (cx, "#e8c25a", GOLD))
    b.append(T(cx, 230, "恒星", 13, INK, "middle", "h"))
    # 向外箭头
    for ang in [-60, -20, 20, 60, 180, 140, 220, 260]:
        a = math.radians(ang)
        x1, y1 = cx + 88 * math.cos(a), 230 + 88 * math.sin(a)
        x2, y2 = cx + 128 * math.cos(a), 230 + 128 * math.sin(a)
        b.append(arrow(x1, y1, x2, y2, RED, 1.8))
    b.append(T(cx, 116, "辐射压 · 往外顶", 11.5, RED, "middle", "h"))
    # 向内箭头
    for ang in [-40, 0, 40, 120, 180, 240]:
        a = math.radians(ang)
        x1, y1 = cx + 175 * math.cos(a), 230 + 175 * math.sin(a)
        x2, y2 = cx + 135 * math.cos(a), 230 + 135 * math.sin(a)
        b.append(arrow(x1, y1, x2, y2, TEAL, 1.8))
    b.append(T(cx, 372, "重力 · 往里压", 11.5, TEAL, "middle", "h"))
    # 右注
    b.append(box(760, 150, 250, 150, ["平衡的代价", "燃料烧完 → 顶不住 → 塌",
                                      "塌了再烧 → 膨胀 / 爆炸"], accent=GOLD, tsize=13, bsize=11))
    b.append(T(70, 400, "爱丁顿说：恒星就是一场打了一百亿年的平手。平手一断，就是超新星。", 11.5, INK3, "start"))
    out("f418_balance", 1060, 430, b)


def f419_lifecycle():
    """恒星的一生：从星云到白矮星或中子星"""
    b = [title(70, 52, "恒星的一生", 19),
         sub(70, 74, "出生在同一团星云，结局看质量：轻的慢慢熄，重的炸开。")]
    stages = [
        ("星云", "引力塌缩", "一团气体和尘埃"),
        ("主序星", "氢聚变", "烧九成寿命，太阳在这儿"),
        ("红巨星", "壳层燃烧", "膨胀几十倍，吞掉内行星"),
        ("结局", "看质量", "轻→白矮星，重→中子星 / 黑洞"),
    ]
    for i, (nm, d, note) in enumerate(stages):
        x = 70 + i * 240
        col = TEAL if i == 0 else (GOLD if i < 3 else RED)
        b.append(box(x, 120, 210, 96, [nm, d], accent=col, tsize=14, bsize=11))
        b.append(T(x + 105, 238, note, 10, INK3, "middle"))
        if i < 3:
            b.append(arrow(x + 210, 168, x + 240, 168, LINE, 1.8))
    # 分叉
    b.append(T(530, 300, "分叉点：8 个太阳质量", 11.5, INK2, "middle", "h"))
    b.append(arrow(430, 310, 300, 340, LINE, 1.6))
    b.append(arrow(630, 310, 760, 340, LINE, 1.6))
    b.append(box(180, 340, 240, 64, ["白矮星", "地球大小，慢慢冷"], accent=GOLD, tsize=13, bsize=11))
    b.append(box(640, 340, 240, 64, ["中子星 / 黑洞", "核心塌缩，超新星爆开"], accent=RED, tsize=13, bsize=11))
    b.append(T(70, 430, "太阳 46 亿岁，正烧到一半——它的主序寿命约 100 亿年。", 11, INK3, "start"))
    out("f419_lifecycle", 1060, 460, b)


def f420_solar():
    """太阳系：八个行星的排位与尺度"""
    b = [title(70, 52, "太阳系", 19),
         sub(70, 74, "八颗行星，排成一条线——轨道半径差三个量级，越往外越稀。")]
    x0, y = 130, 235
    b.append(line(x0, y, x0 + 840, y, LINE, 1.4))
    b.append(dot(x0, y, 11, GOLD))
    b.append(T(x0 - 6, y - 20, "太阳", 10.5, GOLD, "end", "h"))
    planets = [
        ("水星", 0.39, 2.5), ("金星", 0.72, 4), ("地球", 1.0, 4.2), ("火星", 1.52, 3.2),
        ("木星", 5.2, 9), ("土星", 9.58, 8), ("天王星", 19.2, 6), ("海王星", 30.1, 6),
    ]
    for i, (nm, au, r) in enumerate(planets):
        px = x0 + 70 + (au ** 0.5) * 95
        col = TEAL if nm in ("地球", "火星") else (GOLD if i < 4 else INK2)
        dy = 16 if i % 2 == 0 else 48
        b.append(dot(px, y, r, col))
        b.append(line(px, y + r + 3, px, y + r + dy, LINE, 1))
        b.append(T(px, y + r + dy + 12, nm, 10, INK2, "middle", "h"))
        b.append(T(px, y + r + dy + 29, "%.2f" % au if au < 10 else "%.1f" % au, 8.5, INK3, "middle"))
    b.append(T(x0 + 840, y + 84, "单位 AU = 日地距离 · 约 1.5 亿公里", 10.5, INK3, "end"))
    b.append(box(70, 330, 920, 62, ["小行星带在火星和木星之间；海王星往外，柯伊伯带里还有一圈冰矮星",
                                    "冥王星 2006 年被「降级」：它没变，是分类标准变了"], accent=TEAL, tsize=12.5, bsize=11))
    out("f420_solar", 1060, 420, b)


# ---------------- 三 · 银河只是普通一个 ----------------
def f421_milkyway():
    """银河剖面：我们住在盘上，不在中间"""
    b = [title(70, 52, "银河剖面", 19),
         sub(70, 74, "侧着看：一个盘，中间鼓。我们住在盘上，离中心两万六千光年——不在中间。")]
    cx, cy = 300, 235
    # 盘面（侧视：扁椭圆）
    b.append('<ellipse cx="%d" cy="%d" rx="215" ry="26" fill="%s" stroke="%s" stroke-width="1.4"/>' % (cx, cy, CARD, LINE))
    b.append('<ellipse cx="%d" cy="%d" rx="62" ry="52" fill="%s" stroke="%s" stroke-width="1.2" opacity=".55"/>' % (cx, cy, GOLD, LINE))
    b.append(starfield(cx - 205, cy - 22, 410, 44, 120, 7, 1.3, INK3, .75))
    b.append(T(cx, cy + 96, "侧视：盘 + 核球", 11, INK3, "middle", "h"))
    b.append(dot(cx, cy, 7, RED))
    b.append(T(cx + 12, cy - 12, "银心 2.6 万光年", 10.5, RED, "start", "h"))
    b.append(dot(cx + 172, cy, 5, TEAL))
    b.append(line(cx + 172, cy, cx + 172, cy - 34, TEAL, 1.2))
    b.append(T(cx + 172, cy - 42, "太阳", 10.5, TEAL, "middle", "h"))
    b.append(T(cx + 172, cy + 46, "离中心 2.6 万光年", 9.5, INK3, "middle"))
    # 右：俯视 + 三条
    b.append(T(700, 132, "俯视", 13, INK, "start", "h"))
    b.append('<circle cx="800" cy="235" r="98" fill="none" stroke="%s" stroke-width="1.3"/>' % LINE)
    b.append(starfield(706, 141, 188, 188, 90, 11, 1.4, INK3, .7))
    b.append(dot(800, 235, 6, GOLD))
    b.append(T(800, 224, "银心", 10, GOLD, "middle"))
    b.append('<circle cx="866" cy="180" r="5" fill="%s"/>' % TEAL)
    b.append(line(866, 180, 906, 152, TEAL, 1.2))
    b.append(T(910, 150, "太阳", 10.5, TEAL, "start", "h"))
    b.append(T(800, 356, "直径 10 万光年 · 一两千亿颗星", 10.5, INK3, "middle"))
    b.append(box(70, 400, 920, 62, ["「银河」这条亮带不是形状，是我们在盘里往外看",
                                    "盘面上恒星密、尘埃多 → 看起来是一条雾带；垂直看过去就散开了"], accent=TEAL, tsize=12.5, bsize=11))
    out("f421_milkyway", 1060, 500, b)


def f422_shapley():
    """沙普利的位置：用球状星团的不对称定中心"""
    b = [title(70, 52, "沙普利的位置", 19),
         sub(70, 74, "1918 年，沙普利数了 93 个球状星团——它们的分布不对称，不对称就说明中心不在我们这边。")]
    # 左：星团分布
    b.append(T(300, 128, "球状星团的分布", 13, INK, "middle", "h"))
    b.append('<circle cx="300" cy="250" r="112" fill="none" stroke="%s" stroke-width="1.2"/>' % LINE)
    b.append(line(188, 250, 412, 250, LINE, 1, "3 3"))
    b.append(line(300, 138, 300, 362, LINE, 1, "3 3"))
    cx, cy = 348, 214          # 假想中心（偏右上）
    import random
    random.seed(19)
    for _ in range(46):
        # 以 cx,cy 为中心、半径按 1-r^2 衰减，制造不对称
        rr = 132 * math.sqrt(random.uniform(0, 1))
        aa = random.uniform(0, 2 * math.pi)
        px, py = cx + rr * math.cos(aa) * .92, cy + rr * math.sin(aa) * .92
        if 188 < px < 412 and 138 < py < 362:
            b.append(dot(px, py, random.uniform(1.8, 3.4), TEAL))
    b.append(dot(cx, cy, 6, RED))
    b.append(T(cx, cy - 14, "假想中心", 10.5, RED, "middle", "h"))
    b.append(dot(268, 268, 5, GOLD))
    b.append(T(268, 286, "我们在这一头", 10.5, GOLD, "middle"))
    b.append(T(300, 386, "星团不是均匀罩着我们：右上方密、左下方疏", 10.5, INK3, "middle"))
    # 右：三步
    b.append(box(560, 150, 430, 92, ["三步", "① 用造父变星量出 93 个球状星团的距离",
                                     "② 画出来：分布偏向一个方向", "③ 结论：中心在那边，我们不在中心"], accent=TEAL, tsize=13, bsize=11))
    b.append(box(560, 256, 430, 78, ["代价", "沙普利把太阳放到离银心很远的地方",
                                     "柯蒂斯不同意——1920 年那场辩论"], accent=RED, tsize=13, bsize=11))
    b.append(T(70, 400, "1920 年大辩论：沙普利说宇宙只有银河系那么大；柯蒂斯说那些旋涡星云是「岛宇宙」。", 11.5, INK2, "start"))
    out("f422_shapley", 1060, 430, b)


def f423_debate():
    """1920 大辩论：两边各拿一堆证据"""
    b = [title(70, 52, "1920 年，一场辩论", 19),
         sub(70, 74, "华盛顿，美国科学院会堂。柯蒂斯与沙普利各拿一堆证据，吵的是同一个问题：旋涡星云离多远。")]
    b.append(box(70, 130, 440, 150, ["沙普利：它们都在银河系里",
                                     "① 球状星团绕着银心转 → 银河系很大",
                                     "② 新星的「慢速度」 → 距离近",
                                     "③ 旋涡星云像小星系的「婴儿期」"], accent=TEAL, tsize=13.5, bsize=11))
    b.append(box(550, 130, 440, 150, ["柯蒂斯：它们是独立的星系",
                                      "① 旋涡星云里的新星很亮 → 距离远",
                                      "② 径向速度大 → 更说明远",
                                      "③ 旋涡结构只能是自己的盘"], accent=RED, tsize=13.5, bsize=11))
    b.append(arrow(510, 205, 550, 205, LINE, 1.8))
    b.append(arrow(550, 235, 510, 235, LINE, 1.8))
    b.append(T(530, 196, "对撞", 11, INK3, "middle", "h"))
    b.append(box(70, 310, 920, 74, ["结果：两边都没全赢",
                                    "1923 年，哈勃在仙女座星云里找到了造父变星——距离 90 万光年，超出银河系。柯蒂斯那一半对了"],
                 accent=GOLD, tsize=13, bsize=11.5))
    b.append(T(70, 424, "但「宇宙只有银河系那么大」和「宇宙里有上亿个星系」，中间隔着一整个尺度——这个尺度马上要被量出来。", 11.5, INK3, "start"))
    out("f423_debate", 1060, 460, b)


# ---------------- 四 · 宇宙在膨胀 ----------------
def f424_rewind():
    """勒梅特的倒放：把电影倒回去，所有星系挤到一起"""
    b = [title(70, 52, "勒梅特的倒放", 19),
         sub(70, 74, "哈勃说星系都在退。勒梅特把电影倒放：退回去，所有东西挤在同一团——那就有一个起点。")]
    # 左：现在
    b.append(T(230, 126, "现在", 13, INK, "middle", "h"))
    b.append('<rect x="90" y="150" width="280" height="180" fill="none" stroke="%s" stroke-width="1.2"/>' % LINE)
    b.append(starfield(96, 156, 268, 168, 16, 21, 4, TEAL, .85))
    b.append(T(230, 350, "点之间：距离大", 10.5, INK3, "middle"))
    # 中：倒放箭头
    b.append(arrow(390, 240, 470, 240, GOLD, 2.4))
    b.append(T(430, 226, "倒放", 11.5, GOLD, "middle", "h"))
    b.append(T(430, 262, "时间往回走", 10.5, INK3, "middle"))
    # 右：过去
    b.append(T(700, 126, "一百多亿年前", 13, INK, "middle", "h"))
    b.append('<rect x="560" y="150" width="280" height="180" fill="none" stroke="%s" stroke-width="1.2"/>' % LINE)
    b.append(starfield(566, 156, 268, 168, 16, 21, 4, GOLD, .9))
    b.append(T(700, 350, "点之间：距离小", 10.5, INK3, "middle"))
    b.append(box(70, 386, 920, 62, ["点没多，也没少——是空间本身在拉长",
                                    "所以每个星系看别人都在退：没有中心，人人都是「中心」"], accent=TEAL, tsize=12.5, bsize=11))
    out("f424_rewind", 1060, 470, b)


def f425_cmb():
    """微波背景：最老的光，今天还在"""
    b = [title(70, 52, "最老的光", 19),
         sub(70, 74, "1964 年，两个天线工程师拆不掉一段噪声。后来知道：那是大爆炸留下的一层余温，38 万年时放出来的。")]
    # 左：全天天图
    b.append(T(300, 128, "全天图（摩尔维豪图式的冷热点）", 12.5, INK, "middle", "h"))
    b.append('<rect x="120" y="150" width="360" height="170" fill="%s" stroke="%s" stroke-width="1.2"/>' % (CARD, LINE))
    import random
    random.seed(31)
    for _ in range(150):
        px = random.uniform(124, 476)
        py = random.uniform(154, 316)
        cold = random.random() < .5
        b.append('<rect x="%.1f" y="%.1f" width="14" height="12" fill="%s" opacity=".55"/>'
                 % (px, py, TEAL if cold else "#c9a06a"))
    b.append(T(300, 336, "冷点 / 热点：千分之几度的温差", 10.5, INK3, "middle"))
    # 右：四步
    steps = [("38 万年", "电子和核结合成原子，光第一次跑出来"),
             ("一百多亿年", "空间拉长，波长被拉成微波"),
             ("2.7 K", "今天测到的温度：绝对零度上 2.7 度"),
             ("1964", "彭齐亚斯和威尔逊拆噪声，拆出了它")]
    for i, (k, v) in enumerate(steps):
        y = 140 + i * 56
        b.append(chip(560, y, k, 96, 26, LINE, LINE, 11, INK))
        b.append(T(672, y + 18, v, 11, INK2, "start"))
    b.append(box(70, 372, 920, 62, ["这层光是「往回看」的证据：它来自宇宙还年轻时",
                                    "它的存在，是膨胀 + 热大爆炸两个预测里最硬的那一个"], accent=GOLD, tsize=12.5, bsize=11))
    out("f425_cmb", 1060, 460, b)


# ---------------- 五 · 看不见的比看得见的多 ----------------
def f426_evidence():
    """两条证据线：兹威基的星系团 与 鲁宾的旋转曲线"""
    b = [title(70, 52, "两条证据线", 19),
         sub(70, 74, "同一样东西，从两头摸：一头是星系团里星系跑得太快，一头是星系外面转得太快。")]
    # 左：兹威基
    b.append(box(70, 130, 440, 168, ["1933 兹威基 · 后发座星系团",
                                     "① 量星系的速度弥散：几百到一千公里/秒",
                                     "② 用速度算「该有多少质量」",
                                     "③ 把发光气体、恒星都算上，差几十倍",
                                     "④ 当时叫「缺的质量」，后来叫暗物质"], accent=TEAL, tsize=13, bsize=11))
    # 右：鲁宾
    b.append(box(550, 130, 440, 168, ["1970 鲁宾 · 旋涡星系",
                                      "① 沿旋臂量恒星的转速随距离变化",
                                      "② 该掉的地方不掉，一路平着走",
                                      "③ 平的那一段 = 外面还包着一圈质量",
                                      "④ 后来叫它「暗物质晕」"], accent=RED, tsize=13, bsize=11))
    b.append(T(530, 214, "各走各的", 11, INK3, "middle", "h"))
    b.append(box(70, 320, 920, 74, ["两条线互不相干，指向同一件事",
                                    "星系团缺的、星系数出来的，都落在同一个方向：看得见的不算数"], accent=GOLD, tsize=13, bsize=11.5))
    b.append(T(70, 434, "中间隔了三十七年。兹威基 1933 年的话没人接；鲁宾 1970 年的曲线一出来，才被回头翻出来。", 11.5, INK3, "start"))
    out("f426_evidence", 1060, 470, b)


def f427_lensing():
    """引力透镜：不用发光也能称重"""
    b = [title(70, 52, "引力透镜", 19),
         sub(70, 74, "质量让光线拐弯。背景星系被前面一团东西拧成弧——弯多少，就知道那团东西有多重。")]
    # 左：光被弯
    b.append(T(280, 126, "几何", 13, INK, "middle", "h"))
    b.append(line(110, 250, 450, 250, LINE, 1, "4 4"))
    b.append(T(112, 240, "背景星系", 10, INK3, "start"))
    b.append(T(448, 240, "我们", 10, INK3, "end"))
    b.append('<circle cx="280" cy="250" r="52" fill="%s" stroke="%s" stroke-width="1.3" opacity=".7"/>' % (CARD, GOLD))
    b.append(T(280, 254, "透镜", 11, GOLD, "middle", "h"))
    b.append(curve(140, 200, 280, 168, 420, 200, TEAL, 1.8))
    b.append(curve(140, 300, 280, 332, 420, 300, TEAL, 1.8))
    b.append(T(280, 172, "上下的像被拧开", 10.5, TEAL, "middle"))
    b.append(T(280, 350, "弯多少 ∝ 透镜的质量", 10.5, INK3, "middle"))
    # 右：三条
    b.append(box(560, 150, 430, 92, ["为什么这条证据最硬", "它不靠发光，只靠「光走了几条路」",
                                     "发光多少、有没有气体，都不影响它"], accent=TEAL, tsize=13, bsize=11))
    b.append(box(560, 256, 430, 78, ["1979 年第一次", "两个类星体的像被同一个星系拧成双像",
                                     "后来用它称星系团、称黑洞"], accent=GOLD, tsize=13, bsize=11))
    b.append(T(70, 400, "透镜是「称」出来的：把光当秤，质量当砝码。", 11.5, INK2, "start"))
    out("f427_lensing", 1060, 430, b)


def f428_budget():
    """那 95% 是什么：普通物质 / 暗物质 / 暗能量"""
    b = [title(70, 52, "那 95% 是什么", 19),
         sub(70, 74, "把宇宙的东西摊开算一遍：看得见的不到一成，剩下两成是暗物质，七成是暗能量。")]
    rows = [("普通物质", "5%", "质子、中子、电子——恒星、行星、你、星系里的热气", TEAL),
            ("暗物质", "27%", "不发光、不挡光，只出力。名字不是解释", GOLD),
            ("暗能量", "68%", "让膨胀变快的东西。同样只是名字", RED)]
    for i, (nm, pc, d, col) in enumerate(rows):
        y = 130 + i * 78
        w = 90 + float(pc.strip('%')) * 6.2
        b.append(T(70, y + 26, nm, 14, col, "start", "h"))
        b.append('<rect x="180" y="%d" width="%d" height="34" rx="3" fill="%s" opacity=".22"/>' % (y, w, col))
        b.append('<rect x="180" y="%d" width="%d" height="34" rx="3" fill="none" stroke="%s" stroke-width="1.2"/>' % (y, w, col))
        b.append(T(196, y + 23, pc, 13, col, "start", "h"))
        b.append(T(180 + w + 20, y + 23, d, 11.5, INK3, "start"))
    b.append(box(70, 380, 920, 74, ["「暗」是什么意思：只说「我们不知道它是什么」",
                                    "不说「它不存在」——两者都靠可检验的预测撑着（旋转曲线、透镜、微波背景的功率谱）"], accent=GOLD, tsize=13, bsize=11.5))
    out("f428_budget", 1060, 470, b)


def f429_accel():
    """加速膨胀：1998 年，两种超新星，同一个结论"""
    b = [title(70, 52, "膨胀在加速", 19),
         sub(70, 74, "1998 年两个小组量远处的 Ia 型超新星——它们该变暗，结果没那么暗：外面在把宇宙拽开。")]
    # 左：距离-红移
    x0, y0, w, h = 120, 140, 380, 190
    b.append('<rect x="%d" y="%d" width="%d" height="%d" fill="none" stroke="%s" stroke-width="1.2"/>' % (x0, y0, w, h, LINE))
    b.append(T(x0 + w / 2, y0 + h + 24, "红移（越远）→", 11, INK3, "middle"))
    b.append(T(x0 - 12, y0 + h / 2, "亮度偏差", 11, INK3, "middle", rot=-90))
    b.append(curve(x0 + 20, y0 + h - 20, x0 + 190, y0 + 120, x0 + 360, y0 + 60, LINE, 1.4, marker=None))
    b.append(T(x0 + 120, y0 + h - 34, "减速（该这样）", 10.5, INK3, "middle"))
    b.append(curve(x0 + 20, y0 + h - 20, x0 + 200, y0 + 96, x0 + 360, y0 + 26, RED, 2.2, marker=None))
    b.append(T(x0 + 250, y0 + 46, "实测：更亮 = 更远", 10.5, RED, "middle", "h"))
    # 右：三步
    b.append(box(560, 140, 430, 96, ["Ia 型超新星是标准蜡烛", "白矮星吸到 1.4 倍太阳质量就炸",
                                     "炸的亮度一样 → 看它多暗就知道多远"], accent=TEAL, tsize=13, bsize=11))
    b.append(box(560, 250, 430, 82, ["1998 里斯 / 1999 佩尔穆特", "两个小组独立做，结论一样",
                                     "2011 年诺贝尔奖"], accent=GOLD, tsize=13, bsize=11))
    b.append(T(70, 396, "注意：加速膨胀不等于「宇宙在变大」——是「变大的速度在变快」。拽它的是什么，名字还叫暗能量。", 11.5, INK3, "start"))
    out("f429_accel", 1060, 430, b)


def f430_supernova():
    """超新星：一颗星的收场，一堆元素的出厂"""
    b = [title(70, 52, "超新星", 19),
         sub(70, 74, "一颗大质量星的收场：核心塌下去，外面炸开来。炸完扔出去的，就是你身上的碳、氧、铁。")]
    # 左：塌缩与炸开
    b.append(T(280, 126, "一场爆炸", 13, INK, "middle", "h"))
    b.append('<circle cx="280" cy="245" r="86" fill="none" stroke="%s" stroke-width="1.2" stroke-dasharray="5 4"/>' % LINE)
    b.append(dot(280, 245, 16, GOLD))
    b.append(T(280, 249, "核", 10, INK, "middle", "h"))
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        b.append(arrow(280 + 92 * math.cos(a), 245 + 92 * math.sin(a),
                       280 + 128 * math.cos(a), 245 + 128 * math.sin(a), RED, 1.8))
    b.append(T(392, 152, "炸开的壳层", 10.5, RED, "start"))
    b.append(T(280, 372, "核心塌成中子星或黑洞，壳层往外扔", 10.5, INK3, "middle"))
    # 右：元素阶梯
    b.append(T(620, 126, "扔出来什么", 13, INK, "start", "h"))
    lad = [("氢、氦", "大爆炸就造好了"), ("碳、氧", "恒星核心慢慢烧"),
           ("硅、钙、铁", "大质量星的核心"), ("金、铀", "中子星并合、爆炸里现造")]
    for i, (el, src) in enumerate(lad):
        y = 148 + i * 56
        b.append(chip(620, y, el, 128, 30, LINE, LINE, 12, INK))
        b.append(T(762, y + 20, src, 11, INK2, "start"))
    b.append(box(70, 400, 920, 62, ["一次爆炸，够把半个星系的重元素翻一遍",
                                    "你骨头里的钙、血里的铁，都是某颗星的尸体"], accent=GOLD, tsize=12.5, bsize=11))
    out("f430_supernova", 1060, 480, b)


# ---------------- 六 · 我们从星尘里来 ----------------
def f431_dustbody():
    """从星尘到你：六步，每一步都隔着几十亿年"""
    b = [title(70, 52, "从星尘到你", 19),
         sub(70, 74, "你身体里的碳、氧、钙、铁，没有一样是地球造的——都是某颗星造的，然后寄过来的。")]
    steps = [("① 星云", "一团氢和氦，还带一点上一代星扔下的灰"),
             ("② 恒星核心", "氢烧成氦，氦烧成碳、氧"),
             ("③ 大质量星", "核心一层层烧到铁——铁是尽头"),
             ("④ 超新星", "炸开：铁以后的重元素在爆炸里现造"),
             ("⑤ 新一代", "残骸聚成第二代星、行星、你"),
             ("⑥ 你", "骨头里的钙、血里的铁、牙里的磷")]
    for i, (k, v) in enumerate(steps):
        x = 70 + (i % 3) * 320
        y = 130 + (i // 3) * 108
        b.append(box(x, y, 300, 88, [k, v], accent=TEAL, tsize=13, bsize=10.5))
        if i % 3 < 2:
            b.append(arrow(x + 300, y + 44, x + 320, y + 44, LINE, 1.6))
        if i == 2:
            b.append(arrow(x + 150, y + 88, x + 150, y + 108, LINE, 1.6))
    b.append(box(70, 358, 920, 74, ["每一环都不是猜的",
                                    "光谱给出元素的种类，恒星的年龄给出时间，陨石给出同位素的比例"], accent=GOLD, tsize=13, bsize=11.5))
    b.append(T(70, 466, "所以「我们从星尘里来」不是一句诗，是一句可以查账的话。", 11.5, INK2, "start"))
    out("f431_dustbody", 1060, 500, b)


def f432_metals():
    """天文学家的行话：金属量"""
    b = [title(70, 52, "「金属量」", 19),
         sub(70, 74, "天文学家管氢和氦以外的一切叫「金属」——所以越老的星，金属越少。")]
    # 左：丰度条
    x0, y0, w = 110, 150, 520
    b.append(T(x0, y0 - 22, "按质量数：宇宙里几乎只有氢和氦", 12, INK, "start", "h"))
    rows = [("氢", 74, TEAL), ("氦", 24, GOLD), ("氧、碳、氖、铁", 2, RED)]
    for i, (nm, pc, col) in enumerate(rows):
        y = y0 + i * 62
        b.append(T(x0, y + 20, nm, 12, INK2, "start", "h"))
        ww = max(10, w * pc / 100)
        b.append('<rect x="%d" y="%d" width="%.0f" height="34" rx="3" fill="%s" opacity=".75"/>' % (x0, y, ww, col))
        b.append(T(x0 + max(ww, 104) + 14, y + 23, "%.0f%%" % pc, 11.5, INK, "start", "h"))
    b.append(T(x0, y0 + 200, "剩下 2% 里，藏着全书所有故事", 11, INK3, "start"))
    # 右：金属量 = 年龄
    b.append(box(680, 150, 310, 100, ["怎么读一颗星的年龄", "金属少 → 形成得早",
                                      "金属多 → 它是第二代、第三代"], accent=TEAL, tsize=13, bsize=11))
    b.append(box(680, 264, 310, 86, ["球状星团", "金属量极低 → 一百多亿年前",
                                     "银盘里的星 → 金属量高 → 年轻"], accent=GOLD, tsize=13, bsize=11))
    b.append(T(70, 400, "一颗星的「成分表」就是它的出生证明：里面有多少上一代留下的灰。", 11.5, INK2, "start"))
    out("f432_metals", 1060, 430, b)


# ---------------- 七 · 时间也是尺度 ----------------
def f433_lightlag():
    """光的时差：看出去的每一眼，都是过去"""
    b = [title(70, 52, "看出去的每一眼，都是过去", 19),
         sub(70, 74, "光跑得快，但不是无限快。距离一换成「光走多久」，望远镜就变成了时光机。")]
    rows = [("1 光秒", "30 万公里", "你看到太阳要等 8 分 20 秒"),
            ("1 光分", "太阳到地球", "月亮：1.3 秒前"),
            ("1 光时", "海王星轨道", "太阳闪一下，一小时后才到"),
            ("1 光年", "9.46 万亿公里", "比邻星：4.2 年前"),
            ("1 万光年", "银河系尺度", "看到的是几万年前的天空"),
            ("1300 万光年", "著名的三角座星系", "看到它时，人类还没出现")]
    for i, (u, d, note) in enumerate(rows):
        y = 130 + i * 44
        b.append(chip(70, y, u, 132, 30, LINE, LINE, 11.5, INK))
        b.append(T(218, y + 20, d, 11, INK2, "start"))
        b.append(T(430, y + 20, note, 11.5, INK3, "start"))
        if i < 5:
            b.append(line(70 + 66, y + 30, 70 + 66, y + 44, LINE, 1))
    b.append(box(700, 140, 290, 190, ["所以「多远」和「多久」", "是同一个数字的两种写法",
                                      "越远 = 越早", "所以没有一台望远镜，", "能同时看到宇宙的现在"], accent=TEAL, tsize=13, bsize=11))
    b.append(T(70, 410, "推论：如果有个星系在 100 亿光年外，你看到的是它 100 亿年前的样子——那时候地球还没有。", 11.5, INK2, "start"))
    out("f433_lightlag", 1060, 440, b)


def f434_age():
    """宇宙的年龄：三个互相独立的数字"""
    b = [title(70, 52, "138 亿年怎么量出来", 19),
         sub(70, 74, "不是一条证据，是三条——三条独立的路，落在同一个数字附近，才敢写进教科书。")]
    cols = [("① 膨胀往回推", "哈勃常数 + 退行速度", "把膨胀倒放，回到一点的时间", "138 亿年"),
            ("② 最老的星", "球状星团里的白矮星", "冷却到某个温度就不再多亮", "120—130 亿年"),
            ("③ 微波背景的功率谱", "Planck 卫星的温差图", "冷热点的大小定出年龄", "138 亿年")]
    for i, (k, m, how, res) in enumerate(cols):
        x = 70 + i * 320
        b.append(box(x, 130, 300, 168, [k, m, how], accent=TEAL, tsize=13.5, bsize=11))
        b.append(T(x + 150, 322, res, 15, GOLD, "middle", "h"))
    b.append(T(530, 336, "三条互相校验", 11, INK3, "middle"))
    b.append(box(70, 356, 920, 62, ["三条独立，落在同一个数附近——这是「量出来」的意思",
                                    "任何一条单独都不算数：它们互相校验"], accent=GOLD, tsize=12.5, bsize=11))
    out("f434_age", 1060, 440, b)


# ---------------- 八 · 我们在找什么 ----------------
def f435_exoplanet():
    """怎么找到别的太阳：两招"""
    b = [title(70, 52, "怎么找到别的太阳", 19),
         sub(70, 74, "恒星太小、行星不发光——所以只能靠两招：看行星挡掉一点光，看恒星被拽得一抖一抖。")]
    # 左：凌星法
    b.append(T(280, 126, "凌星法：光变暗一点", 13, INK, "middle", "h"))
    x0, y0, w, h = 110, 160, 340, 130
    b.append('<rect x="%d" y="%d" width="%d" height="%d" fill="none" stroke="%s" stroke-width="1.2"/>' % (x0, y0, w, h, LINE))
    b.append(T(x0 + w / 2, y0 + h + 22, "时间 →", 11, INK3, "middle"))
    b.append(T(x0 - 10, y0 + h / 2, "亮度", 11, INK3, "middle", rot=-90))
    b.append(line(x0 + 10, y0 + 40, x0 + w - 10, y0 + 40, INK, 1.8))
    for cx in (x0 + 90, x0 + 210):
        b.append('<path d="M%d,%d l14,26 l28,0 l14,-26" fill="none" stroke="%s" stroke-width="1.8"/>' % (cx - 28, y0 + 40, RED))
    b.append(T(x0 + 118, y0 + 96, "行星挡过去的那几十分钟", 10.5, RED, "middle"))
    b.append(T(280, 344, "开普勒和 TESS 就是靠这个：盯住几万个点，数暗下去的规律", 10.5, INK3, "middle"))
    # 右：视向速度
    b.append(T(780, 126, "视向速度：星被拽得晃", 13, INK, "middle", "h"))
    b.append('<circle cx="740" cy="215" r="26" fill="%s" stroke="%s" stroke-width="1.4"/>' % ("#e8c25a", GOLD))
    b.append('<circle cx="880" cy="215" r="8" fill="%s"/>' % TEAL)
    b.append(curve(820, 200, 850, 186, 880, 215, TEAL, 1.6, marker=None))
    b.append(curve(880, 215, 910, 244, 820, 230, TEAL, 1.6, marker=None))
    b.append(T(740, 258, "恒星", 10.5, GOLD, "middle"))
    b.append(T(880, 258, "行星", 10.5, TEAL, "middle"))
    b.append(T(780, 300, "光谱线来回偏 = 它在晃", 10.5, INK3, "middle"))
    b.append(box(70, 356, 920, 62, ["两招都要重复出现才敢认：凌星要周期性挡光，视向速度要周期性偏摆",
                                    "1995 年第一颗绕类日恒星的行星，2018 年 TESS 接管搜索"], accent=GOLD, tsize=12, bsize=11))
    out("f435_exoplanet", 1060, 440, b)


def f436_fermi():
    """费米悖论：该到处是，为什么一个都没有"""
    b = [title(70, 52, "该到处是，为什么一个都没有", 19),
         sub(70, 74, "银河系一百多亿年，够文明发展很久。可是我们至今没收到一条可信的信号。")]
    b.append(box(70, 130, 440, 150, ["两边都成立",
                                     "① 星系有一两千亿颗恒星，行星应该很多",
                                     "② 银河系年龄一百多亿年，比地球老得多",
                                     "③ 光走一千光年，横着走一遍也用不了太久"], accent=TEAL, tsize=13.5, bsize=11))
    b.append(box(550, 130, 440, 150, ["可能的解释（都还没被排除）",
                                      "① 生命起步极难——稀有地球",
                                      "② 大过滤器在后面：文明活不长",
                                      "③ 我们听的方式太窄：只听了五十年、一个频段"], accent=RED, tsize=13.5, bsize=11))
    b.append(arrow(510, 205, 550, 205, LINE, 1.8))
    b.append(arrow(550, 235, 510, 235, LINE, 1.8))
    b.append(box(70, 310, 920, 74, ["注意它是什么性质的问题",
                                    "不是「有外星人」的证明，也不是反证——是「我们的数字还太粗」的提醒"], accent=GOLD, tsize=13, bsize=11.5))
    b.append(T(70, 424, "德雷克方程里三个因子是问号，费米悖论就是那三个问号在喊：先别急着连乘。", 11.5, INK3, "start"))
    out("f436_fermi", 1060, 460, b)


ALL = [f401_ruler, f402_celestial, f403_nested, f404_spectrum, f405_starledger, f406_hertzsprung,
       f407_cepheid, f408_expansion, f409_rotation, f410_elements, f411_corridor, f412_drake,
       f413_retro, f414_parallax, f415_inquisition, f416_telescope,
       f417_fusion, f418_balance, f419_lifecycle, f420_solar,
       f421_milkyway, f422_shapley, f423_debate, f424_rewind, f425_cmb,
       f426_evidence, f427_lensing, f428_budget, f429_accel, f430_supernova,
       f431_dustbody, f432_metals, f433_lightlag, f434_age,
       f435_exoplanet, f436_fermi]

if __name__ == "__main__":
    for f in ALL:
        f()
