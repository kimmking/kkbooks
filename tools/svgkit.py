# -*- coding: utf-8 -*-
"""
svgkit.py — 手写 SVG 的原语库（系列共用）

只做四件事：画布、文字、方框、箭头。所有插图都由这几个原语拼出来，
这样五卷的图型语言一致：同样的圆角、同样的描边、同样的字重。

用法：
    from svgkit import *
    b = [box(80, 60, 220, 90, ["巴甫洛夫的狗", "听见铃声 → 分泌唾液"]),
         arrow(300, 105, 380, 105)]
    open("assets/f102_pavlov.svg", "w").write(svg(640, 300, b))
"""

PAPER = "#f6f2e8"
INK = "#1b1a17"
INK2 = "#4a463f"
INK3 = "#8a8478"
RED = "#a84b2f"
TEAL = "#1f4b57"
GOLD = "#b8912f"
LINE = "#d8d0bd"
CARD = "#fdfaf1"
SERIF = 'font-family="Songti SC,Noto Serif SC,Source Han Serif SC,serif"'
SANS = 'font-family="PingFang SC,Noto Sans SC,system-ui,sans-serif"'

STYLE = """<style>
text{font-family:"PingFang SC","Noto Sans SC",system-ui,sans-serif;fill:%s}
.serif{font-family:"Songti SC","Noto Serif SC",serif}
.h{font-weight:600;fill:%s}
.m{fill:%s}
.f{fill:%s}
.r{fill:%s}.t{fill:%s}.g{fill:%s}
</style>""" % (INK2, INK, INK3, INK3, RED, TEAL, GOLD)


def svg(w, h, body, bg=PAPER):
    """画布。三个箭头 marker（灰/青/金），跨图内联时由 bookkit 统一加前缀。"""
    if isinstance(body, (list, tuple)):
        body = "\n".join(body)
    head = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ' + str(w) + ' ' + str(h) +
            '" role="img">\n<defs>')
    for mid, col in (("ar", INK3), ("at", TEAL), ("ag", GOLD)):
        head += ('<marker id="' + mid + '" viewBox="0 0 10 10" refX="8.5" refY="5" '
                 'markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
                 '<path d="M0,1 L9,5 L0,9 z" fill="' + col + '"/></marker>')
    head += '</defs><rect width="' + str(w) + '" height="' + str(h) + '" fill="' + bg + '"/>' + STYLE
    return head + "\n" + body + "\n</svg>"


def T(x, y, s, size=13, fill=None, anchor="middle", cls="", weight=None, rot=None):
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    a = ' text-anchor="%s"' % anchor
    if fill:
        a += ' fill="%s"' % fill
    if cls:
        a += ' class="%s"' % cls
    if weight:
        a += ' font-weight="%s"' % weight
    if rot:
        a += ' transform="rotate(%s %s %s)"' % (rot, x, y)
    return '<text x="%s" y="%s" font-size="%s"%s>%s</text>' % (x, y, size, a, s)


def line(x1, y1, x2, y2, stroke=None, w=1.6, dash=None, marker=None, op=None):
    a = ' stroke="%s" stroke-width="%s"' % (stroke or LINE, w)
    if dash:
        a += ' stroke-dasharray="%s"' % dash
    if marker:
        a += ' marker-end="url(#%s)"' % marker
    if op:
        a += ' stroke-opacity="%s"' % op
    return '<path d="M%s,%s L%s,%s" fill="none"%s stroke-linecap="round"/>' % (x1, y1, x2, y2, a)


def arrow(x1, y1, x2, y2, stroke=None, w=1.7, dash=None, marker="ar"):
    return line(x1, y1, x2, y2, stroke or INK3, w, dash, marker)


def curve(x1, y1, cx, cy, x2, y2, stroke=None, w=1.7, dash=None, marker="ar", fill="none"):
    a = ' stroke="%s" stroke-width="%s"' % (stroke or INK3, w)
    if dash:
        a += ' stroke-dasharray="%s"' % dash
    if marker:
        a += ' marker-end="url(#%s)"' % marker
    return '<path d="M%s,%s Q%s,%s %s,%s" fill="%s"%s/>' % (x1, y1, cx, cy, x2, y2, fill, a)


def box(x, y, w, h, items=None, fill=CARD, stroke=None, accent=None, rx=3,
        tsize=14, bsize=12.5, pad=14, anchor="middle", align="middle"):
    """方框 + 若干行文字。第一行按标题处理（加粗、字号 tsize）。"""
    o = ['<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s" stroke="%s" stroke-width="1.2"/>'
         % (x, y, w, h, rx, fill, stroke or LINE)]
    if accent:
        o.append('<path d="M%s,%s v%s" stroke="%s" stroke-width="3.5" stroke-linecap="round"/>'
                 % (x + 1.6, y + 8, h - 16, accent))
    if items:
        if isinstance(items, str):
            items = [items]
        n = len(items)
        lh = bsize * 1.62
        total = tsize + (n - 1) * lh
        cy = y + h / 2 - total / 2 + tsize * 0.72
        cx = x + pad if align == "start" else x + w / 2
        anc = "start" if align == "start" else anchor
        for i, s in enumerate(items):
            o.append(T(cx, cy + i * lh, s, tsize if i == 0 else bsize,
                       INK if i == 0 else INK2, anc, "h" if i == 0 else ""))
    return "\n".join(o)


def chip(x, y, s, w=None, h=26, fill=None, stroke=None, size=11.5, color=None):
    w = w or max(38, len(s) * size + 20)
    return ('<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s" stroke="%s" stroke-width="1"/>'
            % (x, y, w, h, h / 2, fill or "none", stroke or LINE)
            + T(x + w / 2, y + h / 2 + size * 0.36, s, size, color or INK2))


def dot(x, y, r=5, fill=None, stroke=None, op=None):
    a = ' fill="%s"' % (fill or "none")
    if stroke:
        a += ' stroke="%s" stroke-width="1.6"' % stroke
    if op:
        a += ' fill-opacity="%s"' % op
    return '<circle cx="%s" cy="%s" r="%s"%s/>' % (x, y, r, a)


def title(x, y, s, size=17, anchor="start", fill=None):
    return T(x, y, s, size, fill or INK, anchor, "h serif")


def sub(x, y, s, size=12, anchor="start"):
    return T(x, y, s, size, INK3, anchor)


def wrap(s, n):
    """按 n 个字符粗暴折行，中文够用；英文词不拆。"""
    out, cur = [], ""
    for ch in s:
        cur += ch
        if len(cur) >= n and ch not in "，。、；：）」":
            out.append(cur)
            cur = ""
    if cur:
        out.append(cur)
    return out


# ---------------- 数学三册新增（只加不改，旧五卷不受影响） ----------------
def axis(x0, y, x1, ticks=(), labels=(), stroke=None, w=1.5, size=10.5,
         above=False, arrow_head=True):
    """横轴：从 x0 到 x1，ticks 是刻度位置，labels 与之一一对应。"""
    o = [line(x0, y, x1, y, stroke or INK2, w, marker=("ar" if arrow_head else None))]
    for i, tx in enumerate(ticks):
        o.append(line(tx, y - 5, tx, y + 5, stroke or INK2, 1.2))
        if i < len(labels) and labels[i]:
            o.append(T(tx, y - 11 if above else y + 20, labels[i], size, INK3))
    return "\n".join(o)


def axisv(x, y0, y1, ticks=(), labels=(), stroke=None, w=1.5, size=10.5):
    """纵轴：从 y0 到 y1（y1 在上），刻度按 ticks 给。"""
    o = [line(x, y0, x, y1, stroke or INK2, w, marker="ar")]
    for ty in ticks:
        o.append(line(x - 5, ty, x + 5, ty, stroke or INK2, 1.2))
    for i, ty in enumerate(ticks):
        if i < len(labels) and labels[i]:
            o.append(T(x - 9, ty + 4, labels[i], size, INK3, "end"))
    return "\n".join(o)


def grid(x, y, cell, n, m, paint=None, stroke=None, w=1):
    """n 列 × m 行的方格。paint(col,row) 返回填充色，None 则留白。"""
    o = []
    for j in range(m):
        for i in range(n):
            f = paint(i, j) if paint else None
            o.append('<rect x="%s" y="%s" width="%s" height="%s" fill="%s" stroke="%s" stroke-width="%s"/>'
                     % (x + i * cell, y + j * cell, cell, cell, f or "none",
                        stroke or LINE, w))
    return "\n".join(o)


def bracket(x1, x2, y, label, up=True, size=10.5, stroke=None):
    """量尺括号：标明 x1—x2 那段有多长。"""
    s = stroke or INK3
    h = 7 if up else -7
    o = ['<path d="M%s,%s v%s h%s v%s" fill="none" stroke="%s" stroke-width="1.2"/>'
         % (x1, y, -h, x2 - x1, h, s)]
    o.append(T((x1 + x2) / 2, y + (18 if up else 20), label, size, s))
    return "\n".join(o)


def badge(x, y, s, col=None, r=13, size=12):
    """圆形编号（章节号、步号）。"""
    col = col or TEAL
    return ('<circle cx="%s" cy="%s" r="%s" fill="%s" opacity=".12"/>' % (x, y, r, col)
            + '<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="1.4"/>'
            % (x, y, r, col)
            + T(x, y + size * 0.36, str(s), size, col, "middle", "h"))
