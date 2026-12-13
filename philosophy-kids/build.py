# -*- coding: utf-8 -*-
"""
build.py — 《为什么世界是这样的？》构建脚本
Markdown（src/*.md） + 内联 SVG（assets/*.svg） → 单文件 philosophy.html
无第三方依赖，直接 python3 build.py

src/*.md front matter 字段：id / no / title / question / era / color / line
  era 是章节头的年代标签（如「前 600 — 前 450」），只渲染正文章节；
  封面小字「给 12 — 15 岁」写在下面的 COVER 常量里，不占 front matter。
  注意与后四卷 bookkit.py 的区别：那边 kicker 是 book.json 里的封面小字。
"""
import os, re, sys, html

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "src")
ASSETS = os.path.join(ROOT, "assets")
OUT = os.path.join(ROOT, "philosophy.html")

# ---------------- 人物数据 ----------------
PEOPLE = {
 "thales": dict(nm="泰勒斯", en="THALES", yr="前 624 — 前 546", robe="#3f6470", disc="#ece5d5",
     hair="bald", beard="full", face="wide",
     q="万物是水。", qs="亚里士多德《形而上学》A.3 · 转述", kw=["水", "自然", "预测日食"]),
 "anaximander": dict(nm="阿那克西曼德", en="ANAXIMANDROS", yr="前 610 — 前 546", robe="#7d4a33", disc="#e9e6da",
     hair="long", beard="pointed", face="wide",
     q="本原是「无定」——不指定它是什么。", qs="《论自然》残篇 · 转述", kw=["无定", "宇宙图", "演化"]),
 "pythagoras": dict(nm="毕达哥拉斯", en="PYTHAGORAS", yr="前 570 — 前 495", robe="#8a6d22", disc="#ece7d0",
     hair="baldlong", beard="full", face="narrow", band=True, bandcol="#b8912f",
     q="数是万物的原型。", qs="学派内部传承 · 转述", kw=["数", "和谐", "灵魂轮回"]),
 "heraclitus": dict(nm="赫拉克利特", en="HERAKLEITOS", yr="前 535 — 前 475", robe="#5d3a2a", disc="#eae3d3",
     hair="cap", beard="full", face="narrow",
     q="人不能两次踏进同一条河流。", qs="柏拉图《克拉底鲁篇》402a · 转述", kw=["火", "流变", "逻各斯"]),
 "parmenides": dict(nm="巴门尼德", en="PARMENIDES", yr="前 515 — 前 450", robe="#2c4a52", disc="#e8e5d8",
     hair="long", beard="full", face="wide",
     q="思想与存在是同一的。", qs="《论自然》残篇 B3", kw=["存在", "不变", "反感官"]),
 "zeno": dict(nm="芝诺", en="ZENON", yr="前 490 — 前 430", robe="#3d5a44", disc="#e9e7d6",
     hair="cap", beard="short", face="narrow",
     q="运动不存在——你追不上乌龟。", qs="亚里士多德《物理学》卷六 · 转述", kw=["悖论", "无限", "辩护"]),
 "democritus": dict(nm="德谟克利特", en="DEMOKRITOS", yr="前 460 — 前 370", robe="#4a4058", disc="#e7e4d9",
     hair="baldlong", beard="short", face="wide",
     q="愉快是生活的起点，也是终点。", qs="残篇 B188 · 转述", kw=["原子", "虚空", "必然"]),
 "protagoras": dict(nm="普罗泰戈拉", en="PROTAGORAS", yr="约前 490 — 前 420", robe="#6b4a2e", disc="#ebe6d6",
     hair="receding", beard="pointed", face="wide",
     q="人是万物的尺度。", qs="柏拉图《泰阿泰德篇》152a · 引述", kw=["相对", "修辞", "收费授课"]),
 "augustine": dict(nm="奥古斯丁", en="AUGUSTINUS", yr="354 — 430", robe="#4a3f5c", disc="#e9e2d1",
     hair="cap", beard="short", face="narrow",
     q="爱，然后做你想做的。", qs="《约翰一书释义》7.8", kw=["内在人", "原罪", "上帝之城"]),
 "anselm": dict(nm="安瑟尔谟", en="ANSELMUS", yr="1033 — 1109", robe="#6b5334", disc="#ece7d8",
     hair="baldlong", beard="full", face="wide",
     q="信仰寻求理解。", qs="《宣讲》前言 · 转述", kw=["本体论证明", "坎特伯雷", "先信后懂"]),
 "abelard": dict(nm="阿伯拉尔", en="ABELARDUS", yr="1079 — 1142", robe="#3d5a44", disc="#eae6d6",
     hair="receding", beard="pointed", face="narrow",
     q="通过怀疑，我们开始提问。", qs="《是与否》序 · 转述", kw=["是与否", "辩证法", "海萝丽丝"]),
 "aquinas": dict(nm="阿奎那", en="THOMAS AQUINAS", yr="1225 — 1274", robe="#7a2f26", disc="#ece5d5",
     hair="cap", beard="short", face="wide",
     q="恩典不取消自然，而是成全它。", qs="《神学大全》I.1.8 · 转述", kw=["五路证明", "双重真理", "神学大全"]),
 "ockham": dict(nm="奥卡姆的威廉", en="OCCHAM", yr="1287 — 1347", robe="#2c4a52", disc="#e8e5d8",
     hair="bald", beard="full", face="narrow",
     q="如无必要，勿增实体。", qs="后世概括 · 非原话", kw=["剃刀", "唯名论", "个体优先"]),
 "bacon": dict(nm="弗朗西斯·培根", en="FRANCIS BACON", yr="1561 — 1626", robe="#3d5a44", disc="#e9e6d6",
     hair="receding", beard="pointed", face="narrow",
     q="知识本身就是力量。", qs="《沉思录》1597 · 转述", kw=["四假象", "新工具", "归纳法"]),
 "descartes": dict(nm="笛卡尔", en="DESCARTES", yr="1596 — 1650", robe="#1f4b57", disc="#e8e5d8",
     hair="cap", beard="pointed", face="narrow",
     q="我思，故我在。", qs="《方法论》第四部分", kw=["怀疑", "二元论", "解析几何"]),
 "spinoza": dict(nm="斯宾诺莎", en="SPINOZA", yr="1632 — 1677", robe="#5d4a33", disc="#ebe6d6",
     hair="long", beard="short", face="wide",
     q="神或自然。", qs="《伦理学》第四部分前言", kw=["一元论", "必然", "磨镜片"]),
 "locke": dict(nm="洛克", en="LOCKE", yr="1632 — 1704", robe="#7a2f26", disc="#ece5d5",
     hair="long", beard="short", face="wide",
     q="人心最初是一张白纸。", qs="《人类理解论》II.1.2", kw=["白板", "经验", "政府论"]),
 "berkeley": dict(nm="贝克莱", en="BERKELEY", yr="1685 — 1753", robe="#4a4058", disc="#e9e2d1",
     hair="cap", beard="short", face="narrow",
     q="存在就是被感知。", qs="《人类知识原理》§3", kw=["观念论", "反物质", "主教"]),
 "hume": dict(nm="休谟", en="HUME", yr="1711 — 1776", robe="#2c4a52", disc="#e8e5d8",
     hair="baldlong", beard="short", face="wide",
     q="因果只是习惯。", qs="《人性论》第一卷 · 转述", kw=["经验论", "归纳问题", "同情"]),
 "leibniz": dict(nm="莱布尼茨", en="LEIBNIZ", yr="1646 — 1716", robe="#8a6d22", disc="#ece7d0",
     hair="long", beard="pointed", face="narrow",
     q="这是所有可能世界中最好的一个。", qs="《神义论》· 转述", kw=["单子", "充足理由", "微积分"]),
 "kant": dict(nm="康德", en="KANT", yr="1724 — 1804", robe="#2c4a52", disc="#e8e5d8",
     hair="bald", beard="short", face="narrow",
     q="要限制知识，为信仰留出地盘。", qs="《纯粹理性批判》二版序", kw=["现象与物自体", "先天综合", "绝对命令"]),
 "hegel": dict(nm="黑格尔", en="HEGEL", yr="1770 — 1831", robe="#7a2f26", disc="#ece5d5",
     hair="receding", beard="short", face="wide",
     q="密涅瓦的猫头鹰要到黄昏才起飞。", qs="《法哲学原理》序", kw=["辩证法", "绝对精神", "历史"]),
 "schopenhauer": dict(nm="叔本华", en="SCHOPENHAUER", yr="1788 — 1860", robe="#4a4058", disc="#e9e2d1",
     hair="baldlong", beard="short", face="wide",
     q="人生在痛苦与无聊之间摇摆。", qs="《作为意志和表象的世界》· 转述", kw=["意志", "悲观", "审美解脱"]),
 "kierkegaard": dict(nm="克尔凯郭尔", en="KIERKEGAARD", yr="1813 — 1855", robe="#3d5a44", disc="#eae6d6",
     hair="receding", beard="short", face="narrow",
     q="真理是主观性。", qs="《最后的非科学性附言》· 转述", kw=["存在", "跳跃", "三阶段"]),
 "marx": dict(nm="马克思", en="MARX", yr="1818 — 1883", robe="#7a2f26", disc="#ece5d5",
     hair="cap", beard="full", face="wide",
     q="社会存在决定意识。", qs="《政治经济学批判》序言", kw=["异化", "阶级", "资本"]),
 "nietzsche": dict(nm="尼采", en="NIETZSCHE", yr="1844 — 1900", robe="#2c4a52", disc="#e8e5d8",
     hair="cap", beard="full", face="narrow",
     q="上帝死了。", qs="《快乐的科学》§125", kw=["重估价值", "超人", "永恒轮回"]),
 "freud": dict(nm="弗洛伊德", en="FREUD", yr="1856 — 1939", robe="#5d4a33", disc="#ebe6d6",
     hair="bald", beard="full", face="wide",
     q="自我不是自己家里的主人。", qs="《一种错觉的未来》· 转述", kw=["无意识", "本我自我超我", "谈话治疗"]),
 "heidegger": dict(nm="海德格尔", en="HEIDEGGER", yr="1889 — 1976", robe="#3f3830", disc="#e8e5d8",
     hair="receding", beard="short", face="narrow",
     q="此在是被抛的存在。", qs="《存在与时间》· 转述", kw=["此在", "常人", "向死而在"]),
 "sartre": dict(nm="萨特", en="SARTRE", yr="1905 — 1980", robe="#1f4b57", disc="#e8e5d8",
     hair="cap", beard="short", face="wide", band=False,
     q="存在先于本质。", qs="《存在主义是一种人道主义》", kw=["自由", "自欺", "他人即地狱"]),
 "camus": dict(nm="加缪", en="CAMUS", yr="1913 — 1960", robe="#8a6d22", disc="#ece7d0",
     hair="receding", beard="short", face="wide",
     q="必须想象西西弗是幸福的。", qs="《西西弗神话》结尾", kw=["荒诞", "反抗", "阳光"]),
 "beauvoir": dict(nm="波伏娃", en="BEAUVOIR", yr="1908 — 1986", robe="#6b4a2e", disc="#ebe6d6",
     hair="bun", beard="none", face="narrow",
     q="女人不是天生的，而是被造成的。", qs="《第二性》", kw=["第二性", "成为", "他者"]),
 "frege": dict(nm="弗雷格", en="FREGE", yr="1848 — 1925", robe="#2c4a52", disc="#e8e5d8",
     hair="bald", beard="full", face="wide",
     q="句子才是真假的最小单位。", qs="《概念文字》· 转述", kw=["意义与指称", "现代逻辑", "算术基础"]),
 "russell": dict(nm="罗素", en="RUSSELL", yr="1872 — 1970", robe="#4a4058", disc="#e9e2d1",
     hair="long", beard="short", face="narrow",
     q="法国国王是秃子——这句话假，但不需要一个国王。", qs="《论指称》1905 · 大意", kw=["摹状词", "逻辑原子论", "和平主义"]),
 "wittgenstein": dict(nm="维特根斯坦", en="WITTGENSTEIN", yr="1889 — 1951", robe="#3f3830", disc="#e8e5d8",
     hair="receding", beard="none", face="narrow",
     q="对于不可说的，必须保持沉默。", qs="《逻辑哲学论》命题 7", kw=["语言图像", "语言游戏", "沉默"]),
 "popper": dict(nm="波普尔", en="POPPER", yr="1902 — 1994", robe="#7a2f26", disc="#ece5d5",
     hair="receding", beard="short", face="wide",
     q="能被打败的，才算科学。", qs="《科学发现的逻辑》· 转述", kw=["可证伪", "开放社会", "证伪主义"]),
 "kuhn": dict(nm="库恩", en="KUHN", yr="1922 — 1996", robe="#8a6d22", disc="#ece7d0",
     hair="cap", beard="short", face="narrow",
     q="科学不是爬楼梯，是换眼镜。", qs="《科学革命的结构》· 转述", kw=["范式", "常规科学", "不可通约"]),
 "rawls": dict(nm="罗尔斯", en="RAWLS", yr="1921 — 2002", robe="#1f4b57", disc="#e8e5d8",
     hair="receding", beard="short", face="wide",
     q="不平等只有在最有利于最不利者时才正当。", qs="《正义论》· 转述", kw=["无知之幕", "差异原则", "正义论"]),
 "nozick": dict(nm="诺齐克", en="NOZICK", yr="1938 — 2002", robe="#7a2f26", disc="#ece5d5",
     hair="long", beard="short", face="narrow",
     q="只要来路正当，它就是你的。", qs="《无政府、国家与乌托邦》· 转述", kw=["资格理论", "最小国家", "自我所有权"]),
 "singer": dict(nm="辛格", en="SINGER", yr="1946 —", robe="#3d5a44", disc="#eae6d6",
     hair="receding", beard="none", face="narrow",
     q="感受苦乐的能力，才是道德的门槛。", qs="《动物解放》· 转述", kw=["动物伦理", "有效利他", "饥荒"]),
 "chalmers": dict(nm="查尔默斯", en="CHALMERS", yr="1966 —", robe="#4a4058", disc="#e9e2d1",
     hair="cap", beard="short", face="wide",
     q="为什么信息处理会伴随着「感觉」？", qs="《直面意识问题》1995 · 转述", kw=["困难问题", "哲学僵尸", "意识"]),
 "dennett": dict(nm="丹尼特", en="DENNETT", yr="1942 — 2024", robe="#2c4a52", disc="#e8e5d8",
     hair="bald", beard="full", face="wide",
     q="意识不是加在上面的一层，它就是这些过程。", qs="《意识的解释》· 转述", kw=["取消论", "意向立场", "演化"]),
 "parfit": dict(nm="帕菲特", en="PARFIT", yr="1942 — 2017", robe="#8a6d22", disc="#ece7d0",
     hair="receding", beard="short", face="narrow",
     q="同一性不是「是或不是」，是程度问题。", qs="《理与人》· 转述", kw=["人格同一性", "传送机", "未来世代"]),
 "socrates": dict(nm="苏格拉底", en="SOKRATES", yr="前 469 — 前 399", robe="#1f4b57", disc="#ece5d5",
     hair="bald", beard="full", face="wide",
     q="未经省察的人生，不值得过。", qs="《申辩篇》38a", kw=["诘问法", "自知无知", "德性即知识"]),
 "plato": dict(nm="柏拉图", en="PLATO", yr="前 427 — 前 347", robe="#a84b2f", disc="#ece3d2",
     hair="cap", beard="pointed", face="wide", band=True,
     q="你见过的每一匹马都会老死，但「马本身」不会。", qs="《理想国》卷十 · 转述", kw=["理念论", "洞穴", "灵魂三分"]),
 "aristotle": dict(nm="亚里士多德", en="ARISTOTLE", yr="前 384 — 前 322", robe="#b8912f", disc="#ece7d0",
     hair="receding", beard="short", face="narrow",
     q="吾爱吾师，吾更爱真理。", qs="后世转述 · 非原话", kw=["四因说", "三段论", "中道"]),
}

SKIN = "#f6edda"

def avatar(k):
    p = PEOPLE[k]
    face = p.get("face", "wide")
    cx, cy, rx, ry = (100, 76, 44, 46) if face == "wide" else (100, 80, 40, 43)
    o = []
    a = o.append
    a('<svg viewBox="0 0 200 200" role="img" aria-label="%s 头像">' % p["nm"])
    a('<rect width="200" height="200" fill="#f6f2e8"/>')
    a('<circle cx="100" cy="94" r="68" fill="%s"/>' % p["disc"])
    a('<path d="M24,200 Q32,150 100,150 Q168,150 176,200 Z" fill="%s"/>' % p["robe"])
    a('<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="%s"/>' % (cx, cy, rx, ry, SKIN))
    h = p["hair"]
    hair_col = p.get("haircol", "#5a4a33")
    if h == "bald":
        a('<path d="M57,68 q-1,-23 21,-30 q-14,15 -15,33 z" fill="#c3ae86"/>')
        a('<path d="M143,68 q1,-23 -21,-30 q14,15 15,33 z" fill="#c3ae86"/>')
    elif h == "cap":
        a('<path d="M56,88 q-5,-50 44,-50 q49,0 44,50 q-8,-19 -23,-25 q-21,10 -42,0 q-15,6 -23,25 z" fill="%s"/>' % hair_col)
    elif h == "receding":
        a('<path d="M62,84 q-2,-44 38,-44 q40,0 38,44 q-12,-22 -20,-26 q-18,6 -36,0 q-8,4 -20,26 z" fill="%s"/>' % hair_col)
    elif h == "baldlong":
        a('<path d="M56,70 q-2,-26 22,-34 q-12,18 -13,36 z" fill="#c3ae86"/>')
        a('<path d="M144,70 q2,-26 -22,-34 q12,18 13,36 z" fill="#c3ae86"/>')
        a('<path d="M52,96 q-4,-26 4,-36 l9,5 q-8,13 -6,31 z" fill="%s"/>' % hair_col)
        a('<path d="M148,96 q4,-26 -4,-36 l-9,5 q8,13 6,31 z" fill="%s"/>' % hair_col)
    elif h == "bun":
        a('<path d="M56,86 q-4,-48 44,-48 q48,0 44,48 q-8,-18 -23,-24 q-21,10 -42,0 q-15,6 -23,24 z" fill="%s"/>' % hair_col)
        a('<circle cx="146" cy="70" r="15" fill="%s"/>' % hair_col)
    elif h == "long":
        a('<path d="M56,88 q-5,-50 44,-50 q49,0 44,50 q-8,-19 -23,-25 q-21,10 -42,0 q-15,6 -23,25 z" fill="%s"/>' % hair_col)
        a('<path d="M54,92 q-5,-24 5,-36 l9,5 q-9,13 -6,31 z" fill="%s"/>' % hair_col)
        a('<path d="M146,92 q5,-24 -5,-36 l-9,5 q9,13 6,31 z" fill="%s"/>' % hair_col)
    if p.get("band"):
        a('<path d="M60,58 q40,11 80,-2 l3,11 q-43,13 -86,2 z" fill="%s"/>' % p.get("bandcol", "#a84b2f"))
    ey = cy + 7
    a('<path d="M%d,%d q8,-4 16,-1" fill="none" stroke="#8a7350" stroke-width="2.6" stroke-linecap="round"/>' % (cx - 22, ey - 6))
    a('<path d="M%d,%d q-8,-4 -16,-1" fill="none" stroke="#8a7350" stroke-width="2.6" stroke-linecap="round"/>' % (cx + 22, ey - 6))
    a('<ellipse cx="%d" cy="%d" rx="4.6" ry="4" fill="#3b352c"/>' % (cx - 14, ey))
    a('<ellipse cx="%d" cy="%d" rx="4.6" ry="4" fill="#3b352c"/>' % (cx + 14, ey))
    a('<path d="M%d,%d v9" stroke="#d8bf99" stroke-width="2.8" stroke-linecap="round" fill="none"/>' % (cx, ey - 5))
    a('<path d="M%d,%d q5,4 10,0" stroke="#d8bf99" stroke-width="2.8" stroke-linecap="round" fill="none"/>' % (cx - 5, ey + 4))
    b = p["beard"]
    bc = p.get("beardcol", "#b5a381")
    if b == "full":
        a('<path d="M64,96 q3,50 36,54 q33,-4 36,-54 q-15,15 -36,15 q-21,0 -36,-15 z" fill="%s"/>' % bc)
        a('<path d="M83,101 q17,10 34,0 q-6,11 -17,11 q-11,0 -17,-11 z" fill="#9d8a6a"/>')
    elif b == "pointed":
        a('<path d="M70,98 q4,42 30,48 q26,-6 30,-48 q-14,16 -30,16 q-16,0 -30,-16 z" fill="%s"/>' % bc)
        a('<path d="M86,104 q14,9 28,0 q-5,10 -14,10 q-9,0 -14,-10 z" fill="#8f7f66"/>')
    elif b == "short":
        a('<path d="M78,106 q3,26 22,31 q19,-5 22,-31 q-11,9 -22,9 q-11,0 -22,-9 z" fill="%s"/>' % bc)
        a('<path d="M90,112 q10,7 20,0 q-4,8 -10,8 q-6,0 -10,-8 z" fill="#83745c"/>')
    a('</svg>')
    return "\n".join(o)

def person_card(k):
    p = PEOPLE[k]
    kw = "".join('<span>%s</span>' % x for x in p["kw"])
    qs = '<small>%s</small>' % p["qs"] if p["qs"] else ""
    return ('<div class="person"><div class="port">%s</div><div class="b">'
            '<div class="nm">%s</div><div class="en">%s</div><div class="yr">%s</div>'
            '<div class="q">「%s」%s</div><div class="kw">%s</div></div></div>'
            % (avatar(k), p["nm"], p["en"], p["yr"], p["q"], qs, kw))

# ---------------- 行内格式 ----------------
def scope_svg(svg, pref):
    """把每张图内部 CSS 类名加上图编号前缀，避免多图内联时互相覆盖。"""
    names = set(re.findall(r"\.([a-zA-Z][\w-]*)\s*[,{]", svg))
    for nm in names:
        svg = svg.replace(".%s{" % nm, ".%s-%s{" % (pref, nm))
        svg = svg.replace(".%s," % nm, ".%s-%s," % (pref, nm))
    def fix(m):
        cls = [c for c in m.group(2).split() if c]
        return m.group(1) + " ".join("%s-%s" % (pref, c) for c in cls) + m.group(3)
    return re.sub(r'(class=")([^"]*)(")', fix, svg)

def inline(t):
    t = re.sub(r'"([^"<>]{1,60})"', r"“\1”", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\*(?!\s)(.+?)\*", r"<i>\1</i>", t)
    t = re.sub(r"`(.+?)`", r"<code>\1</code>", t)
    return t

# ---------------- 解析 ----------------
def parse_front(txt):
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", txt, re.S)
    if not m:
        return {}, txt
    meta = {}
    for line in m.group(1).split("\n"):
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    return meta, txt[m.end():]

BLOCK = re.compile(r"^(#{3,4})\s+(.*)$|^:::\s*(\w+)\s*(.*)$|^\{\{(FIG|PEOPLE):([^}|]+)(?:\|(.*?))?\}\}$")

def slug(t, n):
    a = re.sub(r"[^\w\u4e00-\u9fa5]+", "-", t).strip("-")[:26]
    return a or ("s%d" % n)

def parse_blocks(body, heads=None):
    if heads is None: heads = []
    lines = body.split("\n")
    out, i, n = [], 0, len(lines)
    while i < n:
        ln = lines[i]
        s = ln.strip()
        if not s:
            i += 1; continue
        # 围栏块
        m = re.match(r"^:::\s*(\w+)\s*(.*)$", s)
        if m:
            typ, title = m.group(1), m.group(2).strip()
            i += 1; buf = []
            while i < n and not lines[i].strip().startswith(":::"):
                buf.append(lines[i]); i += 1
            i += 1
            inner = parse_blocks("\n".join(buf), heads)
            if typ == "deep":
                out.append('<details class="deep"><summary>%s</summary><div class="in">%s</div></details>' % (inline(title), inner))
            elif typ == "one":
                out.append('<aside class="aside one"><h4>%s</h4>%s</aside>' % (inline(title), inner))
            elif typ == "status":
                # 与后四卷（tools/bookkit.py）保持一致：状态标注是灰底小字，不是大卡片
                out.append('<aside class="status"><b>%s</b>%s</aside>' % (inline(title), inner))
            else:
                out.append('<aside class="aside %s"><h4>%s</h4>%s</aside>' % (typ, inline(title), inner))
            continue
        # 图 / 人物
        m = re.match(r"^\{\{FIG:([^}|]+)(?:\|(.*?))?\}\}$", s)
        if m:
            name, cap = m.group(1).strip(), (m.group(2) or "")
            path = os.path.join(ASSETS, name + ".svg")
            svg = open(path, encoding="utf-8").read().strip() if os.path.exists(path) else \
                  "<!-- MISSING %s -->" % name
            if svg.startswith("<svg"):
                svg = scope_svg(svg, "g" + name.split("_")[0])
            c = '<figcaption>%s</figcaption>' % inline(cap) if cap else ""
            out.append('<figure class="plate">%s%s</figure>' % (svg, c))
            i += 1; continue
        m = re.match(r"^\{\{PEOPLE:([^}]+)\}\}$", s)
        if m:
            ks = [x.strip() for x in m.group(1).split(",") if x.strip()]
            out.append('<div class="people">%s</div>' % "".join(person_card(k) for k in ks))
            i += 1; continue
        # 标题
        m = re.match(r"^(#{2,4})\s+(.*)$", s)
        if m:
            hlv = len(m.group(1)); t = m.group(2)
            lv = 3 if hlv == 2 else 4
            if lv == 3:
                sid = slug(t, len(heads))
                heads.append((t, sid))
                out.append('<h3 id="%s">%s</h3>' % (sid, inline(t)))
            else:
                out.append("<h4>%s</h4>" % inline(t))
            i += 1; continue
        # 表格
        if s.startswith("|"):
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append(lines[i].strip()); i += 1
            cells = [[c.strip() for c in r.strip("|").split("|")] for r in rows]
            cells = [c for c in cells if not all(re.fullmatch(r":?-{2,}:?", x or "-") for x in c)]
            if cells:
                th = "".join("<th>%s</th>" % inline(x) for x in cells[0])
                tb = "".join("<tr>" + "".join("<td>%s</td>" % inline(x) for x in r) + "</tr>" for r in cells[1:])
                out.append("<table><thead><tr>%s</tr></thead><tbody>%s</tbody></table>" % (th, tb))
            continue
        # 引文
        if s.startswith(">"):
            buf = []
            while i < n and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip()[1:].strip()); i += 1
            body_q, cite = [], ""
            for b in buf:
                if b.startswith("——") or b.startswith("--"):
                    cite = b.lstrip("-—").strip()
                elif b:
                    body_q.append(b)
            q = " ".join(body_q)
            c = "<cite>——%s</cite>" % inline(cite) if cite else ""
            out.append("<blockquote><p>%s</p>%s</blockquote>" % (inline(q), c))
            continue
        # 列表
        if re.match(r"^[-*]\s+", s):
            buf = []
            while i < n and re.match(r"^[-*]\s+", lines[i].strip()):
                buf.append("<li>%s</li>" % inline(re.sub(r"^[-*]\s+", "", lines[i].strip()))); i += 1
            out.append("<ul>%s</ul>" % "".join(buf)); continue
        if re.match(r"^\d+\.\s+", s):
            buf = []
            while i < n and re.match(r"^\d+\.\s+", lines[i].strip()):
                buf.append("<li>%s</li>" % inline(re.sub(r"^\d+\.\s+", "", lines[i].strip()))); i += 1
            out.append("<ol>%s</ol>" % "".join(buf)); continue
        # 段落
        buf = []
        while i < n and lines[i].strip() and not re.match(r"^(#{2,4}\s|:::|>|\{\{|\||[-*]\s|\d+\.\s)", lines[i].strip()):
            buf.append(lines[i].strip()); i += 1
        para = " ".join(buf)
        cls = ' class="drop"' if para.startswith("!") else ""
        para = para.lstrip("!")
        out.append("<p%s>%s</p>" % (cls, inline(para)))
    return "\n".join(out)

def chapter(md_path, first=False):
    raw = open(md_path, encoding="utf-8").read()
    meta, body = parse_front(raw)
    cid = meta.get("id", os.path.basename(md_path).split(".")[0])
    no = meta.get("no", "")
    title = meta.get("title", "")
    q = meta.get("question", "")
    era = meta.get("era", "")
    color = meta.get("color", "red")
    lines = ["red", "teal", "gold"]
    on = meta.get("line", "red")
    bars = "".join('<span class="%s"></span>' % ("on" if c == on else "") for c in lines)
    # era 是年代标签（前 600 — 前 450 之类），只对正文章节有意义。
    # 字段名用 era 而不是 kicker：kicker 在后四卷的 book.json 里是「给 12 — 15 岁」的封面小字，
    # 同一字段两种语义容易踩坑；era 既对齐这里渲染出的 <span class="era">，也和封面 kicker 分开。
    # 序章 / 尾声 / 附录的 era 是类型标签（序章 / 今天 / 工具页），与 chap-no 重复或不表达年代，不显示。
    kick = ('<span class="era">%s</span>' % era) if (era and no.startswith("第")) else ""
    cover = ('<div class="chap-head"%s><div class="chap-no">%s%s</div><h2>%s</h2>'
             '<p class="q">%s</p><div class="lines3" style="color:var(--%s)">%s</div></div>'
             % ("" if not first else ' style="margin-top:8px"', no, kick, title, inline(q), color, bars))
    heads = []
    html_body = parse_blocks(body, heads)
    sec = ('<section class="chap" id="%s">%s%s</section>' % (cid, cover, html_body))
    toc = [('<li><a href="#%s"><span class="n">%s</span>%s</a></li>' % (cid, no, title))]
    for t, sid in heads:
        t2 = re.sub(r"[*`]", "", t)
        toc.append('<li><a class="sub" href="#%s">%s</a></li>' % (sid, t2))
    return sec, "".join(toc), cid

# ---------------- Markdown 版导出 ----------------
MD_OUT = os.path.join(ROOT, "philosophy.md")

def plain(t):
    """去掉行内标记，用于图片 alt 等只能放纯文本的地方。"""
    t = re.sub(r"\*\*(.+?)\*\*", r"\1", t)
    t = re.sub(r"\*(?!\s)(.+?)\*", r"\1", t)
    return t.replace("`", "").replace("[", "（").replace("]", "）")

def md_fig(name, cap):
    alt = plain(cap) if cap else name
    s = "![%s](assets/%s.svg)" % (alt, name)
    if cap:
        # 图注统一去掉粗体再包斜体，避免 ** 与 * 嵌套产生 *** 这种坏标记
        s += "\n\n*%s*" % plain(cap)
    return s

def md_people(ks):
    rows = ["| 人物 | 生卒 | 一句话主张 | 出处 | 关键词 |",
            "| --- | --- | --- | --- | --- |"]
    for k in ks:
        p = PEOPLE[k]
        rows.append("| **%s**<br>%s | %s | %s | %s | %s |"
                    % (p["nm"], p["en"].title(), p["yr"], p["q"], p["qs"] or "—", "、".join(p["kw"])))
    return "\n".join(rows)

def md_render(body):
    """把带自定义标记的正文转成纯 Markdown（图走 assets/ 相对链接）。"""
    lines = body.split("\n")
    out, i, n = [], 0, len(lines)
    while i < n:
        s = lines[i].strip()
        if not s:
            out.append(""); i += 1; continue
        # 围栏块
        m = re.match(r"^:::\s*(\w+)\s*(.*)$", s)
        if m:
            typ, title = m.group(1), m.group(2).strip()
            i += 1; buf = []
            while i < n and not lines[i].strip().startswith(":::"):
                buf.append(lines[i]); i += 1
            i += 1
            inner = md_render("\n".join(buf)).strip("\n")
            if typ == "deep":
                out += ["<details>", "<summary><b>%s</b></summary>" % plain(title),
                        "", inner, "", "</details>", ""]
            else:
                out.append("> **%s**" % title)
                out.append(">")
                for b in inner.split("\n"):
                    out.append(("> " + b) if b.strip() else ">")
                out.append("")
            continue
        # 整版图
        m = re.match(r"^\{\{FIG:([^}|]+)(?:\|(.*?))?\}\}$", s)
        if m:
            out.append(md_fig(m.group(1).strip(), (m.group(2) or "").strip()))
            out.append(""); i += 1; continue
        # 人物卡组 → 表格
        m = re.match(r"^\{\{PEOPLE:([^}]+)\}\}$", s)
        if m:
            ks = [x.strip() for x in m.group(1).split(",") if x.strip()]
            out.append(md_people(ks)); out.append(""); i += 1; continue
        # 首字下沉标记：md 不需要
        if s.startswith("!") and not s.startswith("!["):
            s = s[1:].lstrip()
        out.append(s); i += 1
    return "\n".join(out)

def export_md(files):
    parts = ["# 为什么世界是这样的？", "",
             "> 西方哲学 2600 年 · 25 个想不通的问题  ",
             "> 给 12—15 岁 · 第一册 哲学卷", "",
             "---", "",
             "<!-- 本文件由 build.py 自动生成，请勿直接编辑；改动请改 src/*.md 后重新构建。",
             "     图片为 assets/ 目录下的 SVG 相对链接，需与 assets 一起分发。 -->", "",
             "## 目录", ""]
    metas = []
    for f in files:
        meta, body = parse_front(open(os.path.join(SRC, f), encoding="utf-8").read())
        metas.append((meta, body))
        q = meta.get("question", "")
        parts.append("- **%s　%s**%s" % (meta.get("no", ""), meta.get("title", ""),
                                        ("　—　" + q) if q else ""))
    parts += ["", "---", ""]
    for meta, body in metas:
        parts += ["", "# %s　%s" % (meta.get("no", ""), meta.get("title", "")), ""]
        if meta.get("question"):
            parts += ["> %s" % meta["question"], ""]
        parts += [md_render(body).strip("\n"), "", "---", ""]
    md = "\n".join(parts) + "\n"
    # 与 HTML 版一致：成对的英文双引号换成中文引号
    md = re.sub(r'"([^"\n]{1,80})"', "“\\1”", md)
    open(MD_OUT, "w", encoding="utf-8").write(md)
    return md

COVER = ('<div class="cover"><div class="kicker">给 12 — 15 岁</div>'
         '<h1>为什么世界<br><em>是这样的？</em></h1>'
         '<div class="sub">西方哲学 2600 年 · 25 个想不通的问题</div>'
         '<div class="meta">第一册 · 哲学卷 &nbsp;|&nbsp; 八章 · 四十五张人物卡 · 2600 年</div>'
         '<div class="byline">作者 kimmking　·　版本 20261213-v1</div></div>')

def export_pdf():
    """调本机 Chrome 无头模式打印 A4 横版 PDF（走 template 里的 @media print）。"""
    chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    if not os.path.exists(chrome):
        print("跳过 PDF：未找到 Chrome（macOS 路径）"); return None
    import subprocess
    pdf = os.path.join(ROOT, "philosophy.pdf")
    cmd = [chrome, "--headless", "--no-sandbox", "--disable-gpu", "--no-first-run",
           "--no-pdf-header-footer", "--print-to-pdf=" + pdf,
           "--virtual-time-budget=12000", "file://" + OUT]
    r = subprocess.run(cmd, stderr=subprocess.PIPE, stdout=subprocess.PIPE)
    if not os.path.exists(pdf):
        # 旧版参数名兼容
        cmd[6] = "--print-to-pdf-no-header"
        subprocess.run(cmd, stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL)
    if os.path.exists(pdf):
        data = open(pdf, "rb").read()
        pages = len(re.findall(rb"/Type\s*/Page[^s]", data))
        print("built %s  %.1f KB  (%d 页)" % (pdf, len(data) / 1024, pages))
        return pages
    print("PDF 生成失败"); return None


def main():
    files = sorted([f for f in os.listdir(SRC) if f.endswith(".md")])
    secs, tocs = [], []
    for idx, f in enumerate(files):
        s, t, _ = chapter(os.path.join(SRC, f), first=(idx == 0))
        secs.append(s); tocs.append(t)
    tpl = open(os.path.join(ROOT, "template.html"), encoding="utf-8").read()
    html_out = (tpl.replace("{{TOC}}", "<ol>%s</ol>" % "".join(tocs))
                   .replace("{{CONTENT}}", COVER + "\n".join(secs))
                   .replace("{{KICK}}", "第一册 · 哲学卷")
                   .replace("{{TITLE}}", "为什么世界是这样的？"))
    open(OUT, "w", encoding="utf-8").write(html_out)
    md_out = export_md(files)
    print("built %s  %.1f KB  (%d 章)" % (OUT, len(html_out) / 1024, len(files)))
    print("built %s  %.1f KB" % (MD_OUT, len(md_out.encode("utf-8")) / 1024))
    if "--pdf" in sys.argv or "-p" in sys.argv:
        export_pdf()

if __name__ == "__main__":
    main()
