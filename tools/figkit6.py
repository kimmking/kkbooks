#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""figkit6.py — 第六辑三册共用图版构建器。

以「图号 → 版式 + 内容」的规格表批量产图，版式均为经 checkfigs 检验的保守布局：
chain / compare / stairs / quad / cards / tline / ring / funnel / fanout / stat / ladder / rows
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import svgkit as _sk
from svgkit import svg, T, line, arrow, curve, box, chip, dot, title, sub

PAPER = "#f5f1e6"
INK = "#201c18"; INK2 = "#4a443c"; INK3 = "#8b8272"
RED = "#8a3a24"; TEAL = "#2c4f5a"; GOLD = "#a67f28"
LINE = "#d9d0bd"; CARD = "#fdfbf3"; SOFT = "#eee7d6"
_sk.PAPER, _sk.INK, _sk.INK2, _sk.INK3 = PAPER, INK, INK2, INK3
_sk.RED, _sk.TEAL, _sk.GOLD, _sk.LINE, _sk.CARD = RED, TEAL, GOLD, LINE, CARD
_sk.STYLE = ('<style>text{font-family:"PingFang SC","Noto Sans SC",system-ui,sans-serif;fill:%s}'
             '.serif{font-family:"Songti SC","Noto Serif SC",serif}'
             '</style>' % INK)

def out(assets, name, w, h, body):
    open(os.path.join(assets, name + ".svg"), "w", encoding="utf-8").write(svg(w, h, body))

def _clip(s, n):
    s = s.replace("：", " ", 1)
    return s

# ---------- 版式 ----------
def L_chain(ttl, sub_, items, note=None, col=INK3):
    W = 680
    n = len(items)
    per = min(n, 4)
    rows = (n + 3) // 4
    bw, gap = (min(560, 150 * n if n <= 4 else 4 * 152), 22)
    bw = 140 if n <= 4 else 130
    H = 120 + rows * 84 + 44
    b = [title(56, 40, ttl, 17), sub(56, 62, sub_)]
    for i, it in enumerate(items):
        r, c = divmod(i, 4)
        x = 56 + (i % 4) * 152
        y = 96 + (i // 4) * 84
        b.append(box(x, y, 130, 56, [it[:12]], CARD, col, col, tsize=12.5, bsize=10.5))
        if i % 4 != 3 and i < n - 1:
            b.append(arrow(x + 132, y + 28, x + 148, y + 28, INK3, 1.5))
    b.append(T(340, H - 26, note or "", 11.5, INK3))
    return 680, H, b

def L_compare(ttl, sub_, l_title, l_lines, r_title, r_lines, note, lcol=GOLD, rcol=TEAL):
    b = [title(56, 40, ttl, 17), sub(56, 62, sub_)]
    b.append(box(60, 96, 272, 110, [l_title] + list(l_lines), CARD, lcol, lcol, tsize=13, bsize=10.5))
    b.append(box(348, 96, 272, 110, [r_title] + list(r_lines), CARD, rcol, rcol, tsize=12, bsize=10.5))
    b.append(arrow(300, 140, 240, 160, INK3, 1.3))
    b.append(arrow(380, 140, 460, 160, INK3, 1.3))
    b.append(T(340, 268, note, 11.5, INK3))
    return 680, 300, b

def L_stairs(ttl, sub_, items, note, col=GOLD):
    b = [title(56, 40, ttl, 17), sub(56, 62, sub_)]
    n = len(items)
    for i, it in enumerate(items):
        x = 56 + i * 150
        y = 230 - i * 46
        b.append(box(x, y, 140, 62, [it[:10]], CARD, col, col, tsize=12.5))
        if i < len(items) - 1:
            b.append(arrow(x + 142, y - 10, x + 158, y - 26, INK3, 1.4))
    b.append(T(340, 268, note, 11.5, INK3))
    return 680, 300, b

def L_quad(ttl, sub_, cells, note, col=TEAL):
    b = [title(56, 40, ttl, 17), sub(56, 62, sub_)]
    for i, (nm, s) in enumerate(cells):
        x = 96 + (i % 2) * 260
        y = 92 + (i // 2) * 84
        b.append(box(x, y, 240, 68, [nm, s], CARD, col, col, tsize=13, bsize=10.5))
    b.append(T(340, 292, note, 11.5, INK3))
    return 680, 324, b

def L_cards(ttl, sub_, cells, note, col=GOLD):
    b = [title(56, 40, ttl, 17), sub(56, 62, sub_)]
    for i, (nm, s) in enumerate(cells):
        x = 56 + (i % 3) * 196
        y = 96 + (i // 3) * 84
        b.append(box(x, y, 176, 66, [nm, s], CARD, col, col, tsize=12.5, bsize=10.2))
    b.append(T(340, 272, note, 11.5, INK3))
    return 680, 300, b

def L_tline(ttl, sub_, items, note, col=TEAL):
    b = [title(56, 40, ttl, 17), sub(56, 62, sub_)]
    b.append(line(120, 92, 120, 96 + len(items) * 34, INK3, 1.5))
    for i, (yr, s) in enumerate(items):
        y = 112 + i * 34
        b.append(dot(120, y - 4, 4, col))
        b.append(T(96, y + 4, yr, 11, INK3, "end"))
        b.append(T(142, y + 4, s[:26], 11.5, INK2, "start"))
    b.append(T(340, 126 + len(items) * 34, note, 11.5, INK3))
    return 680, 150 + len(items) * 34, b

def L_ring(ttl, sub_, items, note, col=TEAL):
    b = [title(56, 40, ttl, 17), sub(56, 62, sub_)]
    import math
    cx, cy, R = 340, 190, 96
    n = len(items)
    pos = []
    for i in range(n):
        a = -90 + i * (360 / n)
        x = 340 + R * 0.98 * __import__("math").cos(a * 3.14159 / 180)
        y = 176 + R * 0.62 * __import__("math").sin(a * 3.14159 / 180)
        pos.append((x, y))
    for i in range(n):
        x, y = pos[i]
        nx, ny = pos[(i + 1) % n]
        b.append(arrow(x + (18 if nx > x else -18), y, nx - (18 if nx > x else -18), ny, INK3, 1.4))
        b.append(box(x - 62, y - 20, 124, 40, [items[i][:9]], CARD, col, col, tsize=11.5))
    b.append(T(340, 268, note, 11.5, INK3))
    return 680, 300, b

def L_funnel(ttl, sub_, items, note, col=TEAL):
    b = [title(56, 40, ttl, 17), sub(56, 62, sub_)]
    w0, dw, y0, hh = 420, 52, 92, 46
    for i, s in enumerate(items):
        w = w0 - i * dw
        x = 340 - w / 2
        y = y0 + i * 58
        b.append(box(x, y, w, 44, [s[:14]], CARD, col, col, tsize=12.5))
        if i < len(items) - 1:
            b.append(arrow(340, y + 46, 340, y + 66, INK3, 1.4))
    b.append(T(340, y0 + len(items) * 58 + 26, note, 11.5, INK3))
    return 680, y0 + len(items) * 58 + 66, b

def L_fanout(ttl, sub_, root, kids, note, col=TEAL):
    b = [title(56, 40, ttl, 17), sub(56, 62, sub_)]
    b.append(box(250, 92, 180, 46, [root[:12]], SOFT, INK3, INK3, tsize=12.5))
    n = len(kids)
    for i, s in enumerate(kids):
        x = 60 + i * (560 // n)
        y = 200
        b.append(box(x, y, 560 // n - 18, 52, [s[:6]] if len(s) <= 6 else [s[:6], s[6:12]],
                     CARD, col, col, tsize=12, bsize=10.2))
        b.append(arrow(340, 138, x + (560 // n) / 2, y - 4, INK3, 1.3))
    b.append(T(340, 286, note, 11.5, INK3))
    return 680, 316, b

def L_stat(ttl, sub_, num, label, note, col=GOLD):
    b = [title(56, 40, ttl, 17), sub(56, 62, sub_)]
    b.append(T(340, 176, num, 66, col, "middle", "h"))
    b.append(box(170, 196, 340, 52, [label[:16]], SOFT, INK3, INK3, tsize=12.5))
    b.append(T(340, 268, note, 11.5, INK3))
    return 680, 300, b

def L_ladder(ttl, sub_, items, note, col=INK2):
    b = [title(56, 40, ttl, 17), sub(56, 62, sub_)]
    n = len(items)
    for i, (nm, s) in enumerate(items):
        y = 96 + i * 46
        b.append(box(56, y, 150, 40, [nm[:6]], SOFT, col, col, tsize=12))
        b.append(box(230, y, 200, 40, [s[:14]], CARD, INK3, None, tsize=11.5))
        if i < n - 1:
            b.append(arrow(340, y + 40, 340, y + 62, INK3, 1.3))
    b.append(T(340, 126 + n * 46, note, 11.5, INK3))
    return 680, 156 + n * 46, b

def L_rows(ttl, sub_, items, note, col=RED):
    b = [title(56, 40, ttl, 17), sub(56, 62, sub_)]
    for i, (nm, s) in enumerate(items):
        y = 96 + i * 52
        b.append(box(56, y, 150, 44, [nm[:6]], SOFT, col, col, tsize=12))
        b.append(box(224, y, 400, 44, [s[:18]], CARD, LINE, INK2, tsize=11.5))
    b.append(T(340, 126 + len(items) * 52, note, 11.5, INK3))
    return 680, 156 + len(items) * 52, b

def L_vs(ttl, sub_, items, note, col=RED):
    """items: [(lab, desc), ...] 两列对比，每列最多 3 行"""
    b = [title(56, 40, ttl, 17), sub(56, 62, sub_)]
    cols = [(56, RED), (352, TEAL)]
    for ci in range(2):
        lab, lines = items[ci]
        b.append(box(56 + ci * 296, 92, 268, 30 + 22 * (1 + len(lines)),
                     [lab] + lines, CARD, col, col, tsize=12.5, bsize=10.5))
    b.append(T(340, 252, note, 11.5, INK3))
    return 680, 286, b
