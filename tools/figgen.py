# -*- coding: utf-8 -*-
"""figgen.py — 第三辑扩批四册共享的图版渲染引擎。

只依赖 svgkit，提供几种稳健图型；数据由各册 figs_*.py 以紧凑字典给出。
布局统一宽 680，左右边距 56；所有图元素避开 checkfigs 的「溢出 / 字叠 / 压线」。
"""
import os
import svgkit as K

PAPER = "#f5f1e6"
INK = "#201c18"; INK2 = "#4a443c"; INK3 = "#8b8272"
RED = "#8a3a24"; TEAL = "#2c4f5a"; GOLD = "#a67f28"
LINE = "#d9d0bd"; CARD = "#fdfbf3"; SOFT = "#eee7d6"
COL = {"red": RED, "teal": TEAL, "gold": GOLD, "ink": INK3}
K.PAPER, K.INK, K.INK2, K.INK3 = PAPER, INK, INK2, INK3
K.RED, K.TEAL, K.GOLD, K.LINE, K.CARD = RED, TEAL, GOLD, LINE, CARD
K.STYLE = ('<style>text{font-family:"PingFang SC","Noto Sans SC",system-ui,sans-serif;fill:%s}'
           '.serif{font-family:"Songti SC","Noto Serif SC",serif}'
           '.h{font-weight:600;fill:%s}.m{fill:%s}.f{fill:%s}'
           '.r{fill:%s}.t{fill:%s}.g{fill:%s}</style>'
           % (INK2, INK, INK3, INK3, RED, TEAL, GOLD))

T = K.T
title = K.title


def rect(x, y, w, h, fill=None, stroke=None, rx=3, wd=1.1):
    return ('<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s" stroke="%s" stroke-width="%s"/>'
            % (x, y, w, h, rx, fill or "none", stroke or LINE, wd))


def box(x, y, w, h, items, color=None, tsize=13.5, bsize=11.5, align="middle"):
    """圆角卡片 + 左侧色条 + 多行文字（第一行加粗）。"""
    c = COL.get(color, INK3)
    o = [rect(x, y, w, h, CARD, c, 4, 1.2)]
    o.append('<path d="M%s,%s v%s" stroke="%s" stroke-width="3.4" stroke-linecap="round"/>'
             % (x + 1.8, y + 9, h - 18, c))
    if isinstance(items, str):
        items = [items]
    lh = bsize * 1.62
    total = tsize + (len(items) - 1) * lh
    cy = y + h / 2 - total / 2 + tsize * 0.72
    cx = x + 15 if align == "start" else x + w / 2
    anc = "start" if align == "start" else "middle"
    for i, s in enumerate(items):
        o.append(T(cx, cy + i * lh, s, tsize if i == 0 else bsize,
                   INK if i == 0 else INK2, anc, "h" if i == 0 else ""))
    return "\n".join(o)


def note(y, s):
    return T(56, y, s, 10.5, INK2, "start")


def _foot(y, s):
    return note(y, s) if s else ""


def flow(cfg):
    """横向流程：cfg.items 为 [标签, ...] 或 [[主,副], ...]。"""
    items = cfg.get("items", [])
    n = len(items)
    b = [title(56, 46, cfg["title"], 16 if len(cfg["title"]) > 26 else 17)]
    gap = 20; bw = (568 - (n - 1) * gap) / n; bh = 92; y = 104
    for i, it in enumerate(items):
        x = 56 + i * (bw + gap)
        color = cfg.get("colors", ["red", "teal", "gold", "ink"])[i % 4]
        lines = it if isinstance(it, list) else [it]
        b.append(box(x, y, bw, bh, lines, color, tsize=min(14, 13.5), bsize=10.5))
        if i < n - 1:
            b.append(K.arrow(x + bw + 2, y + bh / 2, x + bw + gap - 2, y + bh / 2, INK3))
    b.append(_foot(y + bh + 34, cfg.get("note", "")))
    return 680, y + bh + (44 if cfg.get("note") else 20), "\n".join(b)


def rows(cfg):
    """分层长条：cfg.rows 为 [(标签, 说明), ...]。"""
    rs = cfg.get("rows", [])
    b = [title(56, 46, cfg["title"], 16 if len(cfg["title"]) > 26 else 17)]
    y = 84; rh = 48
    for i, r in enumerate(rs):
        color = cfg.get("colors", ["red", "teal", "gold", "ink"])[i % 4]
        c = COL.get(color, INK3)
        b.append(rect(56, y, 568, rh - 6, CARD, LINE, 3, 1.1))
        b.append('<path d="M57,%s v%s" stroke="%s" stroke-width="3.2" stroke-linecap="round"/>'
                 % (y + 8, rh - 22, c))
        lab = r[0] if isinstance(r, (list, tuple)) else r
        desc = r[1] if isinstance(r, (list, tuple)) and len(r) > 1 else ""
        b.append(T(74, y + 25, lab, 12.2, c, "start", "h"))
        if desc:
            b.append(T(198, y + 25, desc, 11, INK2, "start"))
        y += rh
    b.append(_foot(y + 4, cfg.get("note", "")))
    return 680, y + (34 if cfg.get("note") else 12), "\n".join(b)


def compare(cfg):
    """左右对照：cfg.left/right 为 [标题, 行1, 行2, ...]。"""
    b = [title(56, 46, cfg["title"], 16 if len(cfg["title"]) > 26 else 17)]
    y = 92; h = 178; bw = 268
    b.append(box(56, y, bw, h, cfg["left"], "red", align="start"))
    b.append(box(356, y, bw, h, cfg["right"], "teal", align="start"))
    b.append(K.arrow(324, y + h / 2, 354, y + h / 2, INK3))
    b.append(_foot(y + h + 32, cfg.get("note", "")))
    return 680, y + h + (42 if cfg.get("note") else 22), "\n".join(b)


def three(cfg):
    """三卡并列：cfg.cards 为 [[标题, 行1, 行2], ...]。"""
    cards = cfg.get("cards", [])
    n = len(cards)
    b = [title(56, 46, cfg["title"], 16 if len(cfg["title"]) > 26 else 17)]
    gap = 20; bw = (568 - (n - 1) * gap) / n; y = 100; h = cfg.get("h", 156)
    for i, card in enumerate(cards):
        color = cfg.get("colors", ["red", "teal", "gold"])[i % 3]
        b.append(box(56 + i * (bw + gap), y, bw, h, card, color, tsize=13, bsize=10.8))
    b.append(_foot(y + h + 30, cfg.get("note", "")))
    return 680, y + h + (40 if cfg.get("note") else 20), "\n".join(b)


def table(cfg):
    """表格：cfg.cols 列宽，cfg.head 表头，cfg.rows 数据行。"""
    cols = cfg["cols"]
    b = [title(56, 46, cfg["title"], 16 if len(cfg["title"]) > 26 else 17)]
    x0 = 56; y = 88; hh = 32; rh = cfg.get("rh", 34)
    b.append(rect(x0, y, sum(cols), hh, SOFT, LINE))
    xx = x0
    for i, c in enumerate(cols):
        b.append(T(xx + cols[i] / 2, y + 21, cfg["head"][i], 11.8, TEAL, "middle", "h"))
        xx += cols[i]
    for j, row in enumerate(cfg["rows"]):
        ry = y + hh + j * rh
        b.append(rect(x0, ry, sum(cols), rh, CARD if j % 2 == 0 else PAPER, LINE, 1, 1))
        xx = x0
        for i, cell in enumerate(row):
            b.append(T(xx + cols[i] / 2, ry + rh / 2 + 4, cell, 10.6, INK2, "middle"))
            xx += cols[i]
    yy = y + hh + len(cfg["rows"]) * rh
    b.append(_foot(yy + 24, cfg.get("note", "")))
    return 680, yy + (36 if cfg.get("note") else 14), "\n".join(b)


def steps(cfg):
    """纵向步骤：cfg.items 为 [主, 副] 列表。"""
    items = cfg.get("items", [])
    b = [title(56, 46, cfg["title"], 16 if len(cfg["title"]) > 26 else 17)]
    y = 88; h = 60; gap = 12
    for i, it in enumerate(items):
        color = cfg.get("colors", ["red", "teal", "gold", "ink"])[i % 4]
        c = COL.get(color, INK3)
        b.append(K.badge(84, y + h / 2, i + 1, c, 13))
        lines = it if isinstance(it, list) else [it]
        b.append(box(112, y, 512, h - 4, lines, color, align="start", tsize=12.5, bsize=10.5))
        y += h + gap - 4
    b.append(_foot(y + 4, cfg.get("note", "")))
    return 680, y + (30 if cfg.get("note") else 8), "\n".join(b)


def quad(cfg):
    """四格矩阵：cfg.cells 为 [[标题, 副], ...]（2×2）。"""
    b = [title(56, 46, cfg["title"], 16 if len(cfg["title"]) > 26 else 17)]
    y = 92; cw = 274; ch = 96; gx = 20; gy = 16
    cols = ["red", "teal", "gold", "ink"]
    for i, cell in enumerate(cfg["cells"][:4]):
        x = 56 + (i % 2) * (cw + gx)
        yy = y + (i // 2) * (ch + gy)
        lines = cell if isinstance(cell, list) else [cell]
        b.append(box(x, yy, cw, ch, lines, cfg.get("colors", cols)[i], tsize=13, bsize=10.8))
    yy = y + 2 * ch + gy
    b.append(_foot(yy + 26, cfg.get("note", "")))
    return 680, yy + (36 if cfg.get("note") else 16), "\n".join(b)


KINDS = {"flow": flow, "rows": rows, "compare": compare,
         "three": three, "table": table, "steps": steps, "quad": quad}


def emit(out_dir, slug, name, cfg):
    kind = cfg["kind"]
    w, h, body = KINDS[kind](cfg)
    path = os.path.join(out_dir, name + ".svg")
    open(path, "w", encoding="utf-8").write(K.svg(w, h, body, bg=PAPER))
    return name, w, h
