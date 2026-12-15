# -*- coding: utf-8 -*-
"""figs_music2.py — 音乐下卷《音乐是怎么走到你耳朵里的？》全部插图（f3301—f3336）"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import svgkit as _sk
from svgkit import (svg, T, line, arrow, curve, box, chip, dot, title, sub, axis)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "music2-kids", "assets")
os.makedirs(A, exist_ok=True)

PAPER = "#f5f1e6"
INK = "#201c18"; INK2 = "#4a443c"; INK3 = "#8b8272"
RED = "#8a3a24"; TEAL = "#2c4f5a"; GOLD = "#a67f28"
LINE = "#d9d0bd"; CARD = "#fdfbf3"; SOFT = "#eee7d6"

_sk.PAPER, _sk.INK, _sk.INK2, _sk.INK3 = PAPER, INK, INK2, INK3
_sk.RED, _sk.TEAL, _sk.GOLD, _sk.LINE, _sk.CARD = RED, TEAL, GOLD, LINE, CARD
_sk.STYLE = '<style>text{font-family:"PingFang SC","Noto Sans SC",system-ui,sans-serif;fill:%s}.h{font-weight:600}</style>' % INK

FNS = []
def reg(fn):
    FNS.append(fn); return fn

def out(name, w, h, body):
    open(os.path.join(A, name + ".svg"), "w", encoding="utf-8").write(svg(w, h, body))

def rect(x, y, w, h, fill=None, stroke=None, rx=2, wd=1.1):
    return '<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s" stroke="%s" stroke-width="%s"/>' % (
        x, y, w, h, rx, fill or "none", stroke or LINE, wd)

def flow(items, x0, y, w, colors, boxh=44):
    n = len(items); gap = 26
    bw = (w - gap * (n - 1)) / n
    b = []
    for i, (s, c) in enumerate(zip(items, colors)):
        x = x0 + i * (bw + gap)
        b.append(box(x, y, bw, boxh, [s], CARD, c, c, tsize=11))
        if i < n - 1:
            b.append(arrow(x + bw + 3, y + boxh / 2, x + bw + gap - 3, y + boxh / 2, INK3, 1.4))
    return b



@reg
def f3301_lifelines():
    b = [title(56, 46, "三条生命线", 17), sub(56, 66, "口传（人对人）、谱传（纸对纸）、录音（机器对人）。")]
    rows = [("口传", RED, "最古老 · 最贴身", "怕断链：死一环丢一段"), ("谱传", TEAL, "最远 · 最稳", "丢味：装饰语气进不来"), ("录音", GOLD, "最真 · 最年轻", "载体脆弱：格式会过时")]
    y = 100
    for name, c, m1, m2 in rows:
        b.append(box(60, y, 84, 56, [name], CARD, c, c, tsize=12.5))
        b.append(box(154, y, 190, 56, [m1], CARD, None, None, tsize=11))
        b.append(box(354, y, 266, 56, [m2], SOFT, None, c, tsize=10.5))
        y += 70
    b.append(T(56, 322, "三条线是接力关系：口传的曲子被写成谱，谱传的被录成音——一首老曲子通常三条都走过。", 10, INK2, "start"))
    out("f3301_lifelines", 680, 346, b)


@reg
def f3302_journey():
    b = [title(56, 46, "一条曲子的旅程", 17), sub(56, 66, "创作 → 记谱 → 演出 → 唱片 → 广播 → 认定 → 流传。")]
    b += flow(["创作", "记谱", "演出", "唱片", "广播", "认定", "流传"], 50, 120, 580, [INK2, RED, RED, GOLD, GOLD, TEAL, TEAL], 46)
    who = ["作曲家", "抄谱人", "厅堂", "工厂", "电台", "守门人", "你"]
    for i, s in enumerate(who):
        bw = (580 - 26 * 6) / 7
        x = 50 + i * (bw + 26)
        b.append(T(x + bw / 2, 190, s, 9.5, INK3, "middle"))
    b.append(T(56, 226, "每一站都有新的人接手——曲子的命运，是一整条链合力的结果。", 10, INK2, "start"))
    out("f3302_journey", 680, 250, b)


@reg
def f3303_neume():
    b = [title(56, 46, "最早的记谱", 17), sub(56, 66, "一条线，几个点——不是声音本身，是「声音的地图」。")]
    b.append(rect(80, 130, 520, 3, INK2, INK2, 0))
    pts = [(140, 122), (200, 126), (260, 118), (330, 124), (400, 114), (470, 120), (540, 112)]
    for x, y in pts:
        b.append(dot(x, y, 5, "#8a3a24", "#8a3a24", 0))
    b.append(T(80, 108, "圣咏歌词上方的「纽姆符」：只提示走向，不定音高", 9.5, INK3, "start"))
    b.append(T(80, 176, "照它唱出来的，是「大概的样子」——真正的声音要靠会唱的人还原。", 10, INK2, "start"))
    b.append(T(80, 202, "记谱从诞生起就是「有损压缩」。", 10, RED, "start"))
    out("f3303_neume", 680, 226, b)


@reg
def f3304_notation():
    b = [title(56, 46, "记谱的进化", 17), sub(56, 66, "纽姆符 → 线谱 → 有量记谱 → 现代总谱。")]
    b += flow(["纽姆符", "线谱", "有量记谱", "现代总谱"], 90, 110, 500, [INK3, RED, GOLD, TEAL], 46)
    d = ["只标走向", "音高定址（圭多）", "节奏进账本", "全景账本"]
    for i, s in enumerate(d):
        bw = (500 - 26 * 3) / 4
        x = 90 + i * (bw + 26)
        b.append(T(x + bw / 2, 182, s, 9.5, INK3, "middle"))
    b.append(T(56, 216, "每进一步，对演奏传统的依赖就小一分——但「味道」的流失也多一分。", 10, INK2, "start"))
    out("f3304_notation", 680, 240, b)


@reg
def f3305_printmusic():
    b = [title(56, 46, "乐谱印刷三件事", 17), sub(56, 66, "1501 年彼得鲁奇的威尼斯作坊——音乐第一次「远程拥有」。")]
    b += flow(["谱面统一", "流通加速", "作者署名"], 130, 116, 420, [TEAL, TEAL, GOLD], 52)
    b.append(box(110, 206, 460, 96, ["署名是版权的前身", "「这是谁写的」第一次有了凭证", "第三章的生意经，第一页写在这里"], CARD, GOLD, GOLD, tsize=12))
    out("f3305_printmusic", 680, 336, b)


@reg
def f3306_gqin():
    b = [title(56, 46, "减字谱：记「动作」的谱", 17), sub(56, 66, "一整块符号 = 一个指法动作——中国传统的「谱简传细」。")]
    b.append(box(70, 100, 280, 160, ["减字谱", "每块符号 = 指 + 弦 + 徽位", "记的是「怎么做」", "不直接给音高节奏"], CARD, RED, RED, tsize=12))
    b.append(box(370, 100, 250, 160, ["工尺谱", "记音高与板眼", "细节靠师父口传", "谱面留骨架"], CARD, TEAL, TEAL, tsize=12))
    b.append(T(56, 296, "两种策略殊途同归：谱面留骨架，活儿在人身上——「教过程，不教结果」。", 10, INK2, "start"))
    out("f3306_gqin", 680, 320, b)


@reg
def f3307_venues():
    b = [title(56, 46, "听场的变迁", 17), sub(56, 66, "教堂 → 宫廷 → 音乐厅 → 唱片 → 耳机——每种墙养一种音乐。")]
    walls = [("教堂", "长混响 · 庄严", RED), ("宫廷", "小厅 · 体面", GOLD), ("音乐厅", "公共 · 戏剧性", TEAL), ("唱片/耳机", "贴耳 · 细节", INK2)]
    for i, (s, d, c) in enumerate(walls):
        x = 66 + i * 142
        b.append(box(x, 100, 128, 110, [s, d], CARD, c, c, tsize=12))
    b.append(T(56, 240, "墙决定声学，声学决定形态——换墙如换生态。", 10, INK2, "start"))
    out("f3307_venues", 680, 264, b)


@reg
def f3308_concerthall():
    b = [title(56, 46, "「认真听」的发明", 17), sub(56, 66, "十八世纪末的公共音乐厅——安静是后来才有的礼仪。")]
    before = ["宫廷听乐：交谈走动", "教堂听乐：跟着仪式唱", "戏园：喝茶叫好"]
    after = ["安静入座", "专注聆听", "乐章间不鼓掌"]
    b.append(box(70, 100, 270, 150, ["礼仪定型前", before[0], before[1], before[2]], CARD, GOLD, GOLD, tsize=11))
    b.append(arrow(350, 175, 380, 175, INK3, 1.4))
    b.append(box(390, 100, 230, 150, ["礼仪定型后", after[0], after[1], after[2]], CARD, TEAL, TEAL, tsize=11))
    b.append(T(56, 288, "「专注聆听」作为一种文化行为，被音乐厅发明出来——礼仪有自己的出生日期。", 10, INK2, "start"))
    out("f3308_concerthall", 680, 312, b)


@reg
def f3309_east():
    b = [title(56, 46, "东方舞台的平行线", 17), sub(56, 66, "厅堂昆曲、市井戏园、茶园听戏——一种墙养一种戏。")]
    rows = [("厅堂园林", "昆曲水磨调", "慢 · 雅 · 细"), ("市井戏园", "京剧乱弹", "热 · 火 · 亮"), ("茶园书场", "评弹说唱", "亲 · 近 · 日常")]
    y = 98
    for name, m, d in rows:
        b.append(chip(80, y + 5, name, color=TEAL))
        b.append(box(180, y, 200, 40, [m], CARD, None, None, tsize=11))
        b.append(box(390, y, 210, 40, [d], SOFT, None, TEAL, tsize=11))
        y += 54
    b.append(T(56, 288, "「名角制」与欧洲「明星制」结构相似：角儿就是票房。", 10, INK2, "start"))
    out("f3309_east", 680, 312, b)


@reg
def f3310_stars():
    b = [title(56, 46, "明星的诞生", 17), sub(56, 66, "「人」成了票房——演奏家从服务者变成主角。")]
    b += flow(["帕格尼尼", "李斯特", "克拉拉", "谭梅"], 90, 116, 500, [GOLD, GOLD, RED, RED], 48)
    d = ["「魔鬼」传说省广告费", "发明独奏会仪式", "曲目单即权力", "角儿制跑码头"]
    for i, s in enumerate(d):
        bw = (500 - 26 * 3) / 4
        x = 90 + i * (bw + 26)
        for j, ln in enumerate(s.split(" ")):
            pass
        b.append(T(x + bw / 2, 190, s[:6], 9.5, INK3, "middle"))
        b.append(T(x + bw / 2, 206, s[6:] if len(s) > 6 else "", 9.5, INK3, "middle"))
    b.append(T(56, 240, "明星制改写经济结构：票钱第一次大头流向「人」而不是「场合」。", 10, INK2, "start"))
    out("f3310_stars", 680, 264, b)


@reg
def f3311_economy():
    b = [title(56, 46, "音乐的经济骨架", 17), sub(56, 66, "票房、经纪、版权——三条管道让音乐可持续。")]
    b += flow(["观众付钱", "经纪调度", "版权收费"], 130, 116, 420, [RED, GOLD, TEAL], 52)
    b.append(box(110, 206, 460, 100, ["风险的位置", "宫廷俸禄 = 预付费（雇主担风险）", "票房 = 按场结算（音乐家担风险）"], CARD, RED, RED, tsize=12))
    b.append(T(56, 340, "听众基数是所有产业链的地基——中产买票，音乐才有大众市场。", 10, INK2, "start"))
    out("f3311_economy", 680, 364, b)


@reg
def f3312_tour():
    b = [title(56, 46, "巡演的物流", 17), sub(56, 66, "琴、海报、行程、分成——名气第一次可以「跑」起来。")]
    b += flow(["排行程", "运乐器", "贴海报", "卖票", "分账"], 70, 116, 540, [GOLD, RED, RED, TEAL, TEAL], 46)
    b.append(T(56, 200, "一个城市的成功案例，在下个城市变成预告片——口碑有了物流系统。", 10, INK2, "start"))
    b.append(T(56, 226, "东方对应：戏班「跑码头」，名角的「码头价」形成市场行情。", 10, INK3, "start"))
    out("f3312_tour", 680, 250, b)


@reg
def f3313_copyright():
    b = [title(56, 46, "版权三件事", 17), sub(56, 66, "出版收费、演出分成、复制付酬——「作品」第一次成为资产。")]
    b += flow(["出版收费", "演出分成", "复制付酬"], 130, 116, 420, [TEAL, TEAL, GOLD], 52)
    b.append(box(110, 206, 460, 96, ["独立人格的一半是制度给的", "作曲家可以不依附宫廷，靠作品使用费生活", "舒曼、门德尔松一代是第一批「版权时代」作曲家"], CARD, TEAL, TEAL, tsize=12))
    out("f3313_copyright", 680, 336, b)


@reg
def f3314_leverage():
    b = [title(56, 46, "唱片杠杆", 17), sub(56, 66, "一次演唱，无限次售卖——音乐经济史上最大的杠杆。")]
    axisline = axis(90, 220, 590, ticks=[90, 340, 590], labels=["巡演时代", "唱片时代", "流媒体时代"])
    b.append(axisline)
    for i, (x, h, c) in enumerate([(140, 40, GOLD), (340, 90, RED), (540, 140, TEAL)]):
        b.append(rect(x, 200 - h, 70, h, c, c, 2))
    b.append(T(175, 90, "场次×票价", 10, INK2, "middle"))
    b.append(T(375, 40, "复制×版税", 10, INK2, "middle"))
    b.append(T(575, -6 + 40, "播放×分账", 10, INK2, "middle"))
    b.append(T(56, 250, "市场半径从城市扩到星球——卡鲁索的唱片卖到百万张。", 10, INK2, "start"))
    out("f3314_leverage", 680, 274, b)


@reg
def f3315_invention():
    b = [title(56, 46, "录音三件套", 17), sub(56, 66, "1877 圆筒留声 → 1887 圆盘唱片 → 1906 电波广播。")]
    b += flow(["圆筒留声", "圆盘唱片", "电波广播"], 130, 116, 420, [RED, GOLD, TEAL], 52)
    d = ["声音第一次被留住", "复制与工业", "同时性：千万人同听"]
    for i, s in enumerate(d):
        bw = (420 - 26 * 2) / 3
        x = 130 + i * (bw + 26)
        b.append(T(x + bw / 2, 196, s, 9.5, INK3, "middle"))
    b.append(T(56, 232, "存储 → 复制 → 分发：这套三段式后来在图像、视频、文字上全部重演。", 10, INK2, "start"))
    out("f3315_invention", 680, 256, b)


@reg
def f3316_disc():
    b = [title(56, 46, "圆盘对圆筒", 17), sub(56, 66, "贝林纳的圆盘赢了——好复制、好存放、好运输。")]
    import math as _m
    cx, cy = 200, 190
    b.append('<circle cx="%d" cy="%d" r="90" fill="%s" stroke="%s" stroke-width="1.4"/>' % (cx, cy, CARD, GOLD))
    b.append('<circle cx="%d" cy="%d" r="26" fill="%s" stroke="%s" stroke-width="1.2"/>' % (cx, cy, SOFT, GOLD))
    for r in range(34, 90, 8):
        b.append('<circle cx="%d" cy="%d" r="%d" fill="none" stroke="%s" stroke-width="0.7"/>' % (cx, cy, r, LINE))
    b.append(T(320, 140, "圆盘的优势", 11, GOLD, "start", "h"))
    b.append(T(320, 168, "好复制：一版模压千张", 10.5, INK2, "start"))
    b.append(T(320, 196, "好存放：平放不滚", 10.5, INK2, "start"))
    b.append(T(320, 224, "好运输：薄且轻", 10.5, INK2, "start"))
    b.append(T(56, 296, "赢的标准常常不是最好的技术，是最方便的生态——磁带、CD、MP3 都在重演这条定律。", 10, INK2, "start"))
    out("f3316_disc", 680, 320, b)


@reg
def f3317_radio():
    b = [title(56, 46, "广播：声音装上翅膀", 17), sub(56, 66, "1906 年费森登的电波——一场演出，千万人同听。")]
    b.append(dot(120, 150, 16, PAPER, TEAL, 1.6))
    for a in range(-60, 61, 30):
        r = 60
        x = 120 + r * 2
        b.append(curve(120, 150, 200, 150 - a, 260, 150, TEAL, 1.2, marker=""))
    b.append(T(300, 120, "电台", 11, TEAL, "start", "h"))
    b.append(T(300, 148, "它播什么，你听什么", 10.5, INK2, "start"))
    b.append(T(300, 176, "DJ 与节目单 = 新守门人", 10.5, INK3, "start"))
    b.append(T(56, 240, "广播改写「同时性」：此刻正在发生——直播语法从这里长出来。", 10, INK2, "start"))
    b.append(T(56, 266, "周璇的电波、谭梅的唱片——媒介穿透了所有墙。", 10, INK3, "start"))
    out("f3317_radio", 680, 290, b)


@reg
def f3318_recording():
    b = [title(56, 46, "录音改变的三件事", 17), sub(56, 66, "传统被冻结、「最好版本」出现、第二舞台诞生。")]
    rows = [("传统冻结", "卡鲁索成了教材", RED), ("最好版本", "剪辑拼出「永不失误」", GOLD), ("第二舞台", "录音室思维的演奏", TEAL)]
    y = 100
    for name, d, c in rows:
        b.append(chip(80, y + 5, name, color=c))
        b.append(box(180, y, 440, 44, [d], CARD, None, c, tsize=11))
        y += 60
    b.append(T(56, 292, "录音把音乐从「事件」变成「文本」——事件只有一次，文本可以研读。", 10, INK2, "start"))
    out("f3318_recording", 680, 316, b)


@reg
def f3319_eartraining():
    b = [title(56, 46, "唱片的三重训练", 17), sub(56, 66, "细节被放大、重复变无限、期待被抬高。")]
    b += flow(["细节放大", "重复无限", "期待抬高"], 150, 116, 380, [RED, TEAL, GOLD], 52)
    b.append(box(110, 206, 460, 96, ["耳朵换了成长环境", "麦克风怼到琴弦前 · 想听几遍听几遍", "「完美」成了默认值——现场压力陡增"], CARD, GOLD, GOLD, tsize=12))
    out("f3319_eartraining", 680, 336, b)


@reg
def f3320_micro():
    b = [title(56, 46, "显微镜耳朵", 17), sub(56, 66, "麦克风怼到琴弦前——杂音、气口、踏板声全部进入声音。")]
    b.append(box(90, 100, 240, 150, ["进入唱片的东西", "手指杂音", "呼吸起伏", "踏板沙沙"], CARD, TEAL, TEAL, tsize=12))
    b.append(box(360, 100, 240, 150, ["新的品质词", "干净 · 精准 · 透明", "「录音室派」美学", "现场的粗粝成了缺点"], CARD, RED, RED, tsize=12))
    b.append(T(56, 288, "反向流派也来了：低保真故意留噪声——「不完美」成了一种风格签名。", 10, INK2, "start"))
    out("f3320_micro", 680, 312, b)


@reg
def f3321_versions():
    b = [title(56, 46, "版本比较的诞生", 17), sub(56, 66, "同一首交响曲，家里摆出十个版本。")]
    discs = [(110, RED), (170, TEAL), (230, GOLD), (290, RED), (350, TEAL), (410, GOLD), (470, RED), (530, TEAL)]
    for i, (x, c) in enumerate(discs):
        b.append('<circle cx="%d" cy="160" r="24" fill="%s" stroke="%s" stroke-width="1.2"/>' % (x, CARD, c))
        b.append(T(x, 164, "v%d" % (i + 1), 9.5, c, "middle"))
    b.append(T(56, 210, "唱片之前，「版本」这个概念根本不存在——你只能听「这一次」。", 10, INK2, "start"))
    b.append(T(56, 236, "「这版的第二乐章快了半分钟」——比较式聆听成了乐迷的日常。", 10, INK3, "start"))
    out("f3321_versions", 680, 260, b)


@reg
def f3322_global():
    b = [title(56, 46, "全球听", 17), sub(56, 66, "一张唱片全球上架——耳朵的母语开始多语化。")]
    b += flow(["本地声音", "唱片出口", "全球耳朵", "融合音乐"], 90, 116, 500, [RED, TEAL, GOLD, TEAL], 48)
    b.append(box(110, 206, 460, 92, ["双面账", "正面：拉格、甘美兰、爵士进了一个耳朵", "反面：谁录的、归谁、给谁钱——录音也是权力关系"], CARD, TEAL, TEAL, tsize=12))
    out("f3322_global", 680, 330, b)


@reg
def f3323_gatekeepers():
    b = [title(56, 46, "认定的四道门", 17), sub(56, 66, "批评、奖项、排行榜、学院——一首曲子要过四道门。")]
    gates = [("批评", "定调 · 靠说服", RED), ("奖项", "盖章 · 评委共识", GOLD), ("排行榜", "计票 · 市场用脚", TEAL), ("学院", "立谱 · 写进教材", INK2)]
    for i, (s, d, c) in enumerate(gates):
        x = 66 + i * 142
        b.append(box(x, 100, 128, 110, [s, d], CARD, c, c, tsize=12))
    b.append(T(56, 240, "四道门各有节奏：批评快、奖项慢、榜单实时、学院滞后——恰好互相纠偏。", 10, INK2, "start"))
    out("f3323_gatekeepers", 680, 264, b)


@reg
def f3324_twometers():
    b = [title(56, 46, "两套计票器", 17), sub(56, 66, "奖项（评委共识）vs 排行榜（销量计票）——经常吵架的两条腿。")]
    b.append(box(70, 100, 280, 160, ["奖项制", "一群内行投票", "权威来自专业共识", "评奖热门常卖不动"], CARD, GOLD, GOLD, tsize=12))
    b.append(box(370, 100, 240, 160, ["排行榜制", "销量与播放自动计票", "权威来自大众投票", "畅销的常被批评冷落"], CARD, TEAL, TEAL, tsize=12))
    b.append(T(56, 296, "两套计票器各管一段——步调不一致是常态，也是纠偏。", 10, INK2, "start"))
    out("f3324_twometers", 680, 320, b)


@reg
def f3325_academy():
    b = [title(56, 46, "学院的谱系权", 17), sub(56, 66, "教材排谁、课程收谁——「正典」在这里被书写与改写。")]
    b += flow(["教学大纲", "研究课题", "教材名单", "保护名录"], 80, 116, 520, [TEAL, TEAL, TEAL, GOLD], 46)
    b.append(T(56, 200, "「古典音乐」这个概念就是学院谱系的产物——排谁、不排谁，就是认可与遗忘。", 10, INK2, "start"))
    b.append(T(56, 226, "二十世纪起，爵士、摇滚、民族音乐进课堂——围墙被逐块拆掉。", 10, INK3, "start"))
    out("f3325_academy", 680, 250, b)


@reg
def f3326_converge():
    b = [title(56, 46, "四道门合流", 17), sub(56, 66, "全链路通过 = 「大经典」。")]
    b += flow(["批评立论", "奖项盖章", "榜单计票", "学院收编"], 90, 116, 500, [RED, GOLD, TEAL, INK2], 48)
    b.append(box(110, 206, 460, 92, ["错位时会出现「悬案」", "有奖无销 · 有销无奖 · 慢热经典", "梵高式的故事在音乐里同样存在"], CARD, TEAL, TEAL, tsize=12))
    b.append(T(56, 330, "认定系统的地图还在重画：歌单、短视频配乐位、AI 推荐——守门人仍在增加。", 10, INK2, "start"))
    out("f3326_converge", 680, 354, b)


@reg
def f3327_rhapsody():
    b = [title(56, 46, "《蓝色狂想曲》的剧本", 17), sub(56, 66, "舞厅乐队的音调进了音乐厅——新声音三段式开场。")]
    b += flow(["被骂", "被讨论", "被收编"], 180, 116, 320, [RED, GOLD, TEAL], 52)
    b.append(box(110, 206, 460, 92, ["首演细节", "格什温自己弹钢琴——「不专业」成了传奇的一部分", "几年后进了音乐学院教材"], CARD, TEAL, TEAL, tsize=12))
    out("f3327_rhapsody", 680, 330, b)


@reg
def f3328_armstrong():
    b = [title(56, 46, "爵士靠唱片长大", 17), sub(56, 66, "阿姆斯特朗的录音是爵士的「活教材」。")]
    b += flow(["新奥尔良街头", "唱片", "全球耳朵"], 130, 116, 420, [RED, GOLD, TEAL], 52)
    b.append(box(110, 206, 460, 92, ["传承的「音频源」换了", "后来的乐手不是照谱学爵士，是照唱片学", "口传与录音在此握手"], CARD, GOLD, GOLD, tsize=12))
    out("f3328_armstrong", 680, 330, b)


@reg
def f3329_electronic():
    b = [title(56, 46, "电子的接受史", 17), sub(56, 66, "特雷门的电场 → 穆格的琴键 → 施托克豪森的棚。")]
    b += flow(["特雷门琴", "穆格合成器", "电子音乐棚"], 110, 116, 460, [TEAL, GOLD, RED], 52)
    d = ["不碰它也能响", "电子装进琴键", "声音从零开始造"]
    for i, s in enumerate(d):
        bw = (460 - 26 * 2) / 3
        x = 110 + i * (bw + 26)
        b.append(T(x + bw / 2, 196, s, 9.5, INK3, "middle"))
    b.append(T(56, 232, "「乐器」的定义被重新谈判：振荡器也是乐器，程序也是乐谱。", 10, INK2, "start"))
    out("f3329_electronic", 680, 256, b)


@reg
def f3330_threestage():
    b = [title(56, 46, "新声音三段式", 17), sub(56, 66, "被骂（合法性）→ 被讨论（另立标准）→ 被收编（进教材）。")]
    b += flow(["被骂", "被讨论", "被收编"], 180, 110, 320, [RED, GOLD, TEAL], 52)
    rows = [("合法性", "「这算音乐吗」→ 算，边界更宽", RED), ("技术标准", "「不符传统」→ 另立标准", GOLD), ("文化边界", "「谁的传统」→ 至今在谈", TEAL)]
    y = 196
    for name, d, c in rows:
        b.append(chip(100, y + 4, name, color=c))
        b.append(box(180, y, 430, 40, [d], CARD, None, c, tsize=10.5))
        y += 52
    b.append(T(56, 356, "剧本不是保证书——它描述环境，质量要作品自己证明。", 10, INK2, "start"))
    out("f3330_threestage", 680, 380, b)


@reg
def f3331_threelives():
    b = [title(56, 46, "三条命", 17), sub(56, 66, "口传给温度，谱传给骨架，录音给照片。")]
    rows = [("口传", "最贴身", "软肋：链条断一环就消失", RED), ("谱传", "最稳定", "软肋：丢味道", TEAL), ("录音", "最忠实", "软肋：载体与格式", GOLD)]
    y = 98
    for name, m, d, c in rows:
        b.append(chip(80, y + 5, name, color=c))
        b.append(box(180, y, 130, 40, [m], SOFT, None, c, tsize=10.5))
        b.append(box(320, y, 290, 40, [d], CARD, None, None, tsize=10.5))
        y += 54
    b.append(T(56, 288, "最优策略是三条都走——口传给温度，谱传给骨架，录音给照片。", 10, INK2, "start"))
    out("f3331_threelives", 680, 312, b)


@reg
def f3332_erquan():
    b = [title(56, 46, "三命齐备：《二泉映月》", 17), sub(56, 66, "街头（口传）+ 1950 抢救录音 + 记谱出版。")]
    b += flow(["街头演奏", "1950 录音", "记谱出版"], 130, 116, 420, [RED, GOLD, TEAL], 52)
    b.append(box(110, 206, 460, 96, ["抢救的细节", "临时场所、简陋设备、病中的阿炳", "「不完美的档案」胜过「完美的遗忘」"], CARD, GOLD, GOLD, tsize=12))
    b.append(T(56, 336, "三命齐备的曲子从此不朽——这是流传史的教科书案例。", 10, INK2, "start"))
    out("f3332_erquan", 680, 360, b)


@reg
def f3333_digitalage():
    b = [title(56, 46, "数字时代的三命新引擎", 17), sub(56, 66, "口传上视频、谱传上云端、录音上流媒体。")]
    b += flow(["视频教学", "云端曲谱", "流媒体曲库"], 130, 116, 420, [RED, TEAL, GOLD], 52)
    b.append(box(110, 206, 460, 92, ["新关卡：注意力", "「存下来了」≠「会被听见」", "平台的兴衰决定曲库的存亡——多环备份"], CARD, TEAL, TEAL, tsize=12))
    b.append(T(56, 330, "流传史上的最大扩容，配一道从未有过的考题。", 10, INK2, "start"))
    out("f3333_digitalage", 680, 354, b)


@reg
def f3334_missed():
    b = [title(56, 46, "错过名单", 17), sub(56, 66, "每个田野工作者都有一份来不及录的清单。")]
    b.append(box(80, 100, 250, 160, ["和时间赛跑", "老艺人在离世", "传统在断链", "设备在路上"], CARD, RED, RED, tsize=12))
    b.append(box(360, 100, 240, 160, ["档案学第一课", "优先级 > 完美", "先留影再整理", "预防式采样"], CARD, RED, RED, tsize=12))
    b.append(T(56, 296, "抢救是「输了部分也算分」的比赛——它教会档案学的第一课：出手要早。", 10, INK2, "start"))
    out("f3334_missed", 680, 320, b)


@reg
def f3335_relay():
    b = [title(56, 46, "流传的接力棒", 17), sub(56, 66, "记谱 → 印刷 → 听场 → 票房 → 唱片 → 广播 → 认定 → 档案 → 你。")]
    b += flow(["记谱", "印刷", "听场", "票房", "唱片", "广播", "认定", "档案", "你"], 40, 120, 600, [RED, RED, GOLD, RED, GOLD, GOLD, TEAL, RED, INK2], 44)
    b.append(T(56, 196, "每一棒都有人——曲子到你耳朵里的每一步，都有人付出了选择与劳动。", 10, INK2, "start"))
    b.append(T(56, 222, "最后一棒此刻在你手里。", 10, RED, "start"))
    out("f3335_relay", 680, 246, b)


@reg
def f3336_chrono():
    b = [title(56, 46, "流传史的一千年", 17), sub(56, 66, "红＝纸与唱片，蓝＝场与电波，金＝认定与档案。轴上间隔不等比。")]
    o = [line(70, 150, 620, 150, INK2, 1.5, marker="ar")]
    labels = ["1025", "1300", "1501", "1834", "1877", "1887", "1906", "1923", "1948", "1964", "1999", "今天"]
    ticks = ["线谱", "有量", "印刷", "批评", "留声", "圆盘", "广播", "采风", "磁带", "合成器", "流媒体", "本书"]
    step = (620 - 70 - 20) / (len(labels) - 1)
    for i, lb in enumerate(labels):
        xx = 70 + i * step
        o.append(line(xx, 146, xx, 154, INK2, 1.2))
        o.append(T(xx, 170, lb, 8.6, INK3))
        c = [TEAL, TEAL, RED, GOLD, RED, RED, TEAL, GOLD, RED, GOLD, TEAL, INK2][i]
        o.append(dot(xx, 150, 4, PAPER, c, 1.5))
        o.append(T(xx, 128, ticks[i], 8.8, c, "middle", "h"))
    b += o
    b.append(T(70, 210, "接力棒一路换手——每次换手，曲子都走得更快、更远。", 10, INK2, "start"))
    out("f3336_chrono", 680, 234, b)

if __name__ == "__main__":
    for f in FNS:
        f()
    print("共 %d 张" % len(FNS))
