# -*- coding: utf-8 -*-
"""mksoc1.py — 生成 soc1-kids/book.json(30 卡)"""
import json, os, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = collections.OrderedDict()

def card(k, nm, en, yr, robe, disc, hair, beard, face, glasses, q, qs, kw, **ex):
    p = {"nm": nm, "en": en, "yr": yr, "robe": robe, "disc": disc,
         "hair": hair, "beard": beard, "face": face, "glasses": glasses,
         "q": q, "qs": qs, "kw": kw}
    p.update(ex)
    P[k] = p

B1, B2, B3 = "#5a3d2e", "#4a443c", "#3d4a52"
D1, D2, D3, D4 = "#e9dfc9", "#eee4cf", "#e5d9c2", "#f0e6d4"

card("ferguson", "弗格森", "ADAM FERGUSON", "1723 — 1816", B1, D1, "receding", "short", "wide", False,
     "钟表匠不认识秩序，秩序却自己排齐了。", "1767 年论文", ["自发秩序", "道德哲学"])
card("tarde", "塔德", "GABRIEL TARDE", "1843 — 1904", B2, D2, "cap", "full", "wide", True,
     "社会就是模仿的世界——一层浪追着一层浪。", "模仿律", ["模仿", "浪潮"])
card("thomas", "托马斯", "W. I. THOMAS", "1863 — 1947", B3, D3, "wavy", "short", "wide", False,
     "人把情境定义成真，后果就是真的。", "情境定义", ["情境定义", "波兰农民"])
card("mead", "米德", "GEORGE H. MEAD", "1863 — 1931", B2, D3, "receding", "none", "wide", True,
     "自己跟自己说话——「我」就是这么生出来的。", "概化他人", ["概化他人", "符号互动论"])
card("cooley", "库利", "CHARLES COOLEY", "1864 — 1929", B1, D2, "cap", "full", "wide", False,
     "我在你的眼睛里看见的，就是我。", "镜中我", ["镜中我", "初级群体"])
card("dewey", "杜威", "JOHN DEWEY", "1859 — 1952", B3, D1, "receding", "full", "wide", False,
     "教育不是灌满，是经验的重新编排。", "做中学", ["民主与教育", "经验"], beardcol="#cfc4ae")
card("goffman", "戈夫曼", "ERVING GOFFMAN", "1922 — 1982", B2, D4, "cap", "none", "wide", False,
     "幕布一拉开，人人都在演。", "前台与后台", ["拟剧论", "面子工夫"])
card("linton", "林顿", "RALPH LINTON", "1893 — 1953", B3, D2, "cap", "none", "wide", False,
     "地位是位置，角色是坐法。", "人的研究", ["地位与角色", "文化与人格"])
card("turner", "特纳", "VICTOR TURNER", "1920 — 1983", B1, D3, "wavy", "none", "narrow", False,
     "门里谁也不是——同路人就是这么结的。", "阈限", ["阈限", "同路人"])
card("simmel", "齐美尔", "GEORG SIMMEL", "1858 — 1918", B2, D2, "cap", "pointed", "wide", False,
     "多一个人，就多三种站位。", "二元与三元", ["二元三元", "陌生人"], beardcol="#9a9082")
card("coser", "科泽", "LEWIS COSER", "1913 — 2003", B3, D4, "receding", "none", "wide", True,
     "共同的敌人，是群体内部的胶水。", "社会冲突的功能", ["冲突功能", "外群体"])
card("homans", "霍曼斯", "GEORGE HOMANS", "1910 — 1989", B1, D2, "cap", "none", "wide", True,
     "小群体，就是每个人都来得及跟每个人说话。", "人类群体", ["小群体", "交换"])
card("sorokin", "索罗金", "PITIRIM SOROKIN", "1889 — 1968", B2, D3, "receding", "short", "wide", False,
     "爬、滑、横着走——流动有三个方向。", "社会流动", ["社会流动", "分层"])
card("bourdieu", "布迪厄", "PIERRE BOURDIEU", "1930 — 2002", B3, D1, "wild", "none", "wide", False,
     "品味也是资本——最不露脸的那种。", "区分", ["文化资本", "区分"])
card("warner", "华纳", "W. LLOYD WARNER", "1898 — 1970", B1, D3, "cap", "none", "wide", True,
     "六级台阶，耶基城一级一级量过去。", "耶基城", ["社会阶层", "耶基城"])
card("whyte", "怀特", "WILLIAM F. WHYTE", "1914 — 2000", B2, D2, "receding", "none", "wide", False,
     "拄着拐走遍街角，把街头写成了书。", "街角社会", ["参与观察", "科纳维尔"])
card("gans", "甘斯", "HERBERT GANS", "1927 — 2025", B3, D4, "receding", "none", "wide", True,
     "同一个小区三种活法——「社区丧失」只是其一。", "莱维敦人", ["社区", "莱维敦"])
card("oldenburg", "奥登堡", "RAY OLDENBURG", "1932 — 2022", B1, D2, "cap", "stubble", "wide", False,
     "家和办公室之外，人还差一个据点。", "大美好地方", ["第三地方", "非正式公共生活"])
card("selznick", "塞尔兹尼克", "PHILIP SELZNICK", "1919 — 2010", B2, D3, "receding", "none", "wide", True,
     "组织不只是机器，它会长出自己的灵魂。", "TVA 与草根", ["制度化", "TVA"])
card("gouldner", "古德纳", "ALVIN GOULDNER", "1920 — 1980", B3, D2, "wavy", "stubble", "wide", False,
     "监工攥着两样工人，各有一本账。", "野猫矿工", ["世界主义", "本地主义"])
card("blau", "布劳", "PETER BLAU", "1918 — 2002", B1, D4, "cap", "none", "wide", True,
     "五把尺子，量出任何组织的骨架。", "组织结构", ["科层", "交换与权力"])
card("comte", "孔德", "AUGUSTE COMTE", "1798 — 1857", B2, D1, "receding", "full", "wide", False,
     "同一个问题，三代问法：神、自然、规律。", "三阶段", ["实证主义", "三阶段律"], beardcol="#b0a68f")
card("ogburn", "奥格本", "W. F. OGBURN", "1886 — 1959", B3, D3, "cap", "none", "wide", True,
     "技术跑在前，规矩追在后——缺口就是麻烦。", "文化滞后", ["文化滞后", "社会变迁"])
card("tonnies", "腾尼斯", "F. TÖNNIES", "1855 — 1936", B1, D2, "receding", "full", "wide", False,
     "血缘与契约——两种把人编在一起的办法。", "共同体与社会", ["共同体", "社会"])
card("mills", "米尔斯", "C. W. MILLS", "1916 — 1962", B2, D4, "wavy", "none", "narrow", True,
     "传记与历史摆一起，愁就换了形状。", "社会学的想象力", ["想象力", "权力精英"])
card("schutz", "舒茨", "ALFRED SCHUTZ", "1899 — 1959", B3, D2, "cap", "none", "wide", True,
     "同一个动作，三个方向问出三种答案。", "生活世界", ["生活世界", "因为与为了"])
card("garfinkel", "加芬克尔", "HAROLD GARFINKEL", "1917 — 2011", B1, D3, "receding", "stubble", "wide", False,
     "破坏一次规则，看不见的规则就显形。", "民族方法学", ["民族方法学", "破绽实验"])
card("parsons", "帕森斯", "TALCOTT PARSONS", "1902 — 1979", B2, D1, "cap", "none", "wide", False,
     "一套理论接住全部——行动、系统、秩序。", "社会系统", ["大理论", "社会系统"])
card("merton", "默顿", "R. K. MERTON", "1910 — 2003", B3, D4, "receding", "none", "wide", True,
     "魔术师的艺名，后来把「中程」做成了名气。", "社会理论与社会结构", ["中程理论", "显潜功能"])
card("fei", "费孝通", "FEI HSIAO-TONG", "1910 — 2005", B1, D2, "cap", "none", "wide", True,
     "以自己为中心一圈圈推出去——波纹一样的格局。", "乡土中国", ["差序格局", "乡土中国"])

# ---- assemble ----
pal = json.load(open(os.path.join(ROOT, "stat2-kids", "book.json")))["palette"]
book = collections.OrderedDict()
book["title"] = "一群人是怎么「社会」起来的？"
book["sub"] = "从社会化到社会学的想象力 · 25 个关于「群体与结构」的问题"
book["vol"] = "第三十九册 · 社会上"
book["kicker"] = "给 12 — 15 岁"
book["coverA"] = "一群人是怎么"
book["coverB"] = "「社会」起来的？"
book["meta"] = "第三十九册 · 社会上 &nbsp;|&nbsp; 八章 · 三十张人物卡 · 三十六张图 · 一条群体线"
book["out"] = "soc1"
book["footer"] = "<b>《一群人是怎么「社会」起来的？》</b>· 第三十九册 社会上 · 全本 · 序章至附录"
book["lines"] = ["red", "teal", "gold"]
book["palette"] = pal
book["people"] = P

dst = os.path.join(ROOT, "soc1-kids", "book.json")
open(dst, "w", encoding="utf-8").write(json.dumps(book, ensure_ascii=False, indent=1))
print("people:", len(P), "→", dst)