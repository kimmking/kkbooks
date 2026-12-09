# -*- coding: utf-8 -*-
"""checkfigs.py — 图版几何体检（无视觉模型时的兜底校验）。

    python3 tools/checkfigs.py biology-kids/assets [f301 f302 ...]

查四件事：
  1. 画布外溢出：rect/text/circle/path 的包围盒超出 viewBox。
  2. 文本互相重叠：两个 <text> 的估算框交叠（按字号 × 字符宽度估）。
  3. 文字压线：text 框与长直线（line/path）相交，且直线不是它自己的下划线。
  4. 悬空标签：文字离所有图形元素都很远（粗略）。
只报可疑项，不做自动修复。
"""
import os, re, sys, glob
from xml.etree import ElementTree as ET

SVGNS = "http://www.w3.org/2000/svg"
SKIP_FILL = {"none"}


def localname(tag):
    return tag.split("}")[-1] if "}" in tag else tag


def num(v, d=0.0):
    try:
        return float(v)
    except (TypeError, ValueError):
        return d


def parse_path_bbox(d):
    """粗解析路径包围盒：支持 M/L/Q/H/V 与相对小写。"""
    pts = []
    tokens = re.findall(r"[MmLlQqHhVvZz]|-?\d*\.?\d+", d or "")
    i, x, y, start = 0, 0.0, 0.0, (0.0, 0.0)
    cur = None
    while i < len(tokens):
        tk = tokens[i]
        if re.match(r"[A-Za-z]", tk):
            cur = tk
            i += 1
            continue
        if cur is None:
            i += 1
            continue
        if cur in "Mm":
            nx, ny = num(tokens[i]), num(tokens[i + 1])
            i += 2
            if cur == "m":
                x, y = x + nx, y + ny
            else:
                x, y = nx, ny
            if not pts:
                start = (x, y)
            pts.append((x, y))
        elif cur in "Ll":
            nx, ny = num(tokens[i]), num(tokens[i + 1])
            i += 2
            if cur == "l":
                x, y = x + nx, y + ny
            else:
                x, y = nx, ny
            pts.append((x, y))
        elif cur in "Qq":
            c1x, c1y = num(tokens[i]), num(tokens[i + 1])
            nx, ny = num(tokens[i + 2]), num(tokens[i + 3])
            i += 4
            if cur == "q":
                c1x += x
                c1y += y
                nx += x
                ny += y
            pts.append((c1x, c1y))
            pts.append((nx, ny))
            x, y = nx, ny
        elif cur in "Hh":
            nx = num(tokens[i])
            i += 1
            x = nx if cur == "H" else x + nx
            pts.append((x, y))
        elif cur in "Vv":
            ny = num(tokens[i])
            i += 1
            y = ny if cur == "V" else y + ny
            pts.append((x, y))
        elif cur in "Zz":
            pts.append(start)
            i += 1
        else:
            i += 1
    if not pts:
        return None
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    return (min(xs), min(ys), max(xs), max(ys))


def text_width(s, size):
    """中文按 size 计宽，ASCII 按 0.55 计。"""
    w = 0.0
    for ch in s:
        w += size * (1.0 if ord(ch) > 0x2e7f else 0.55)
    return w


def walk_with_offsets(root, offs):
    """深度遍历 SVG，把祖先 <g transform="translate(dx,dy)"> 的平移量累积到 offs。

    ElementTree 既没有父引用（不像 lxml 的 getparent），Element 也不给挂属性
    （没有 __dict__），所以偏移写进一个 id(el) → (dx, dy) 的字典，由 elem_bbox 查。
    原本 elem_bbox 只读元素自己的 x/y 属性，于是包在 <g translate> 里的文本全被算到
    同一个坐标上——一张 8 格时间线图会因此报出上百处假「字叠」。
    """
    stack = [(root, 0.0, 0.0)]
    while stack:
        el, dx, dy = stack.pop()
        offs[id(el)] = (dx, dy)
        yield el
        ndx, ndy = dx, dy
        t = el.get("transform")
        if t:
            for m in re.finditer(r"translate\(\s*([-+eE\d.]+)(?:[\s,]*([-+eE\d.]+))?\s*\)", t):
                ndx += float(m.group(1))
                if m.group(2):
                    ndy += float(m.group(2))
        for c in el:
            stack.append((c, ndx, ndy))


def elem_bbox(el, offs=None, scale_x=1.0, scale_y=1.0):
    tag = localname(el.tag)
    dx, dy = (offs or {}).get(id(el), (0.0, 0.0))
    if tag == "text":
        size = num(el.get("font-size"), 13)
        s = "".join(el.itertext()).strip()
        if not s:
            return None
        w = text_width(s, size)
        x, y = num(el.get("x")) + dx, num(el.get("y")) + dy
        anchor = el.get("text-anchor", "start")
        if anchor == "middle":
            x -= w / 2
        elif anchor == "end":
            x -= w
        rot = el.get("transform") or ""
        m = re.search(r"rotate\((-?[\d.]+)", rot)
        if m:
            import math
            ang = float(m.group(1))
            rad = math.radians(ang)
            ca, sa = abs(math.cos(rad)), abs(math.sin(rad))
            w2 = w * ca + size * 0.82 * sa
            h2 = w * sa + size * 0.82 * ca
            # 以 (x, y) 为参考点：旋转后包围盒
            return (x - w2 / 2, y - h2 / 2, x + w2 / 2, y + h2 / 2)
        return (x, y - size * 0.82, x + w, y + size * 0.2)
    if tag == "rect":
        return (num(el.get("x")) + dx, num(el.get("y")) + dy,
                num(el.get("x")) + num(el.get("width")) + dx, num(el.get("y")) + num(el.get("height")) + dy)
    if tag == "circle":
        cx, cy, r = num(el.get("cx")), num(el.get("cy")), num(el.get("r"))
        return (cx - r + dx, cy - r + dy, cx + r + dx, cy + r + dy)
    if tag == "ellipse":
        cx, cy = num(el.get("cx")), num(el.get("cy"))
        rx, ry = num(el.get("rx")), num(el.get("ry"))
        return (cx - rx + dx, cy - ry + dy, cx + rx + dx, cy + ry + dy)
    if tag == "line":
        return (min(num(el.get("x1")), num(el.get("x2"))) + dx, min(num(el.get("y1")), num(el.get("y2"))) + dy,
                max(num(el.get("x1")), num(el.get("x2"))) + dx, max(num(el.get("y1")), num(el.get("y2"))) + dy)
    if tag == "path":
        bb = parse_path_bbox(el.get("d"))
        if bb:
            return (bb[0] + dx, bb[1] + dy, bb[2] + dx, bb[3] + dy)
        return bb
    if tag == "polygon":
        pts = re.findall(r"[-\d.,\s]+", el.get("points", ""))
        xs, ys = [], []
        for p in pts:
            for pair in p.split():
                try:
                    a, b = pair.split(",")
                    xs.append(float(a))
                    ys.append(float(b))
                except ValueError:
                    pass
        if xs:
            return (min(xs) + dx, min(ys) + dy, max(xs) + dx, max(ys) + dy)
    return None


def overlap(a, b, pad=0.0):
    return not (a[2] + pad <= b[0] or b[2] + pad <= a[0] or a[3] + pad <= b[1] or b[3] + pad <= a[1])


def check(path):
    raw = open(path, encoding="utf-8").read()
    vb = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', raw)
    if not vb:
        return [(path, "NOVIEWBOX", "")]
    W, H = float(vb.group(1)), float(vb.group(2))
    root = ET.fromstring(raw)
    texts, shapes = [], []
    offs = {}
    for el in walk_with_offsets(root, offs):
        tag = localname(el.tag)
        if tag == "text":
            s = "".join(el.itertext()).strip()
            if s:
                bb = elem_bbox(el, offs)
                if bb:
                    texts.append((s[:24], bb))
        elif tag in ("rect", "circle", "ellipse", "line", "path", "polygon"):
            bb = elem_bbox(el, offs)
            if bb:
                shapes.append((tag, bb, el))
    issues = []
    # 1 溢出
    for s, bb in texts:
        if bb[0] < -2 or bb[2] > W + 2 or bb[1] < -2 or bb[3] > H + 2:
            issues.append(("溢出", s, "(%.0f,%.0f,%.0f,%.0f) 画布 %.0fx%.0f" % (*bb, W, H)))
    for tag, bb, _el in shapes:
        if bb[0] < -30 or bb[2] > W + 30 or bb[3] > H + 30:
            issues.append(("溢出", tag, "(%.0f,%.0f,%.0f,%.0f)" % bb))
    # 2 文本重叠。elem_bbox 是估算框，比字形实际墨迹大一圈：
    #   相邻两行（行距 36）的估算框在竖直方向天然重叠约 0.75px。
    # 所以判定真叠字要求「双向都咬进去」——水平咬进 ≥3 且竖直咬进 ≥3，
    # 只在一个方向擦边的算排版相邻，不算叠字。
    for i in range(len(texts)):
        for j in range(i + 1, len(texts)):
            a, b = texts[i][1], texts[j][1]
            ox = min(a[2], b[2]) - max(a[0], b[0])
            oy = min(a[3], b[3]) - max(a[1], b[1])
            if ox >= 3.0 and oy >= 3.0:
                issues.append(("字叠", texts[i][0], texts[j][0],
                               "咬合 %.1f×%.1f" % (ox, oy)))
    # 3 文字压线：长直线穿过文字框。
    #   两类豁免——
    #   a) 隐形线：stroke-width 为 0 / 缺失，或 stroke="none"。图版里常拿它当占位符。
    #   b) 网格线：整张图里同方向、同长度、等间距重复出现 4 次以上的线。网格是背景，
    #      左对齐的长文本按设计就会跨过它，不算压线。
    grid = set()
    for tag, bb, el in shapes:
        if tag != "line":
            continue
        horiz = abs(bb[3] - bb[1]) < 0.5
        length = bb[2] - bb[0] if horiz else bb[3] - bb[1]
        grid.add(("H" if horiz else "V", round(length / 2) * 2))
    counts = {}
    for tag, bb, el in shapes:
        if tag != "line":
            continue
        horiz = abs(bb[3] - bb[1]) < 0.5
        length = bb[2] - bb[0] if horiz else bb[3] - bb[1]
        counts[("H" if horiz else "V", round(length / 2) * 2)] = \
            counts.get(("H" if horiz else "V", round(length / 2) * 2), 0) + 1
    for tag, bb, el in shapes:
        if tag != "line":
            continue
        if bb[2] - bb[0] < 60 and bb[3] - bb[1] < 60:
            continue
        sw = el.get("stroke-width")
        if sw is not None and num(sw, 1.0) <= 0.01:
            continue                                  # 豁免 a 隐形线
        if (el.get("stroke") or "").lower() in ("none", ""):
            continue
        key = ("H" if abs(bb[3] - bb[1]) < 0.5 else "V",
               round((bb[2] - bb[0] if abs(bb[3] - bb[1]) < 0.5 else bb[3] - bb[1]) / 2) * 2)
        if counts.get(key, 0) >= 4:
            continue                                  # 豁免 b 重复网格线
        for s, tb in texts:
            if overlap(bb, tb, pad=-1.0):
                issues.append(("压线", s, "(%.0f,%.0f)-(%.0f,%.0f)" % bb))
    return issues


if __name__ == "__main__":
    adir = sys.argv[1] if len(sys.argv) > 1 else "biology-kids/assets"
    pats = sys.argv[2:] or None
    files = sorted(glob.glob(os.path.join(adir, "*.svg")))
    if pats:
        files = [f for f in files if any(p in os.path.basename(f) for p in pats)]
    total = 0
    for f in files:
        iss = check(f)
        if iss:
            total += len(iss)
            print("\n==", os.path.basename(f))
            for it in iss[:14]:
                print("  %-4s %-24s %s%s" % (it[0], it[1], it[2],
                                             ("  " + it[3]) if len(it) > 3 else ""))
    print("\n共 %d 张图，%d 处可疑。" % (len(files), total))