# -*- coding: utf-8 -*-
"""
bookkit.py — 系列共用构建链（卷一到卷五共用一套，不做 fork）

    python3 build.py            # book.json + src/*.md + assets/*.svg → <out>.html + <out>.md
    python3 build.py --pdf      # 再加一步，调本机 Chrome 无头打印 A4 横版 PDF

一本书需要：book.json（书名、副标题、配色、人物卡）、src/*.md、assets/*.svg、build.py（两行）。
Markdown 只支持本书用到的子集，标记就这几个：

    --- front matter: id / no / title / question / kicker / color / line ---
    ## 小节标题 / ### 小标题
    !段落       → 首字下沉
    {{FIG:name|caption}} / {{PEOPLE:key1,key2}}
    :::cn 标题 / :::do 标题 / :::shadow 标题 / :::deep 标题 / :::one 标题 / :::status 标题
    :::                                          ← 三种围栏都以单独一行 ::: 收尾
    | 表格 | ; > 引文 ; - 列表 ; **粗** *斜* `码`
"""
import os, re, sys, html, json, subprocess

ROOT = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.dirname(ROOT)          # 系列根目录（tools/ 的上一层）

# 全系列统一的封面署名与版本号；单册可在 book.json 里用 author / version 覆盖
AUTHOR = "kimmking"
VERSION = "20261213-v1"


# ---------------- 人物卡头像 ----------------
def _skin(p):
    return p.get("skin", "#f6edda")


def avatar(p):
    """参数化头像：发式 × 胡须 × 脸型 × 衣袍 × 肤色 × 眼镜。"""
    face = p.get("face", "wide")
    cx, cy, rx, ry = (100, 76, 44, 46) if face == "wide" else (100, 80, 40, 43)
    sk = _skin(p)
    o, a = [], None
    a = o.append
    a('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" role="img" aria-label="%s 头像">' % p["nm"])
    a('<rect width="200" height="200" fill="#f6f2e8"/>')
    a('<circle cx="100" cy="94" r="68" fill="%s"/>' % p["disc"])
    a('<path d="M24,200 Q32,150 100,150 Q168,150 176,200 Z" fill="%s"/>' % p["robe"])
    # 衣领（部分人物）
    if p.get("collar"):
        a('<path d="M84,152 L100,178 L116,152 L100,160 Z" fill="%s"/>' % p.get("collarcol", "#f0e9d8"))
    a('<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="%s"/>' % (cx, cy, rx, ry, sk))
    h = p.get("hair", "bald")
    hc = p.get("haircol", "#5a4a33")
    if h == "bald":
        a('<path d="M57,68 q-1,-23 21,-30 q-14,15 -15,33 z" fill="%s"/>' % _shade(sk))
        a('<path d="M143,68 q1,-23 -21,-30 q14,15 15,33 z" fill="%s"/>' % _shade(sk))
    elif h == "cap":
        a('<path d="M56,88 q-5,-50 44,-50 q49,0 44,50 q-8,-19 -23,-25 q-21,10 -42,0 q-15,6 -23,25 z" fill="%s"/>' % hc)
    elif h == "receding":
        a('<path d="M62,84 q-2,-44 38,-44 q40,0 38,44 q-12,-22 -20,-26 q-18,6 -36,0 q-8,4 -20,26 z" fill="%s"/>' % hc)
    elif h == "baldlong":
        a('<path d="M56,70 q-2,-26 22,-34 q-12,18 -13,36 z" fill="%s"/>' % _shade(sk))
        a('<path d="M144,70 q2,-26 -22,-34 q12,18 13,36 z" fill="%s"/>' % _shade(sk))
        a('<path d="M52,96 q-4,-26 4,-36 l9,5 q-8,13 -6,31 z" fill="%s"/>' % hc)
        a('<path d="M148,96 q4,-26 -4,-36 l-9,5 q8,13 6,31 z" fill="%s"/>' % hc)
    elif h == "bun":
        a('<path d="M56,86 q-4,-48 44,-48 q48,0 44,48 q-8,-18 -23,-24 q-21,10 -42,0 q-15,6 -23,24 z" fill="%s"/>' % hc)
        a('<circle cx="146" cy="70" r="15" fill="%s"/>' % hc)
    elif h == "long":
        a('<path d="M56,88 q-5,-50 44,-50 q49,0 44,50 q-8,-19 -23,-25 q-21,10 -42,0 q-15,6 -23,25 z" fill="%s"/>' % hc)
        a('<path d="M54,92 q-5,-24 5,-36 l9,5 q-9,13 -6,31 z" fill="%s"/>' % hc)
        a('<path d="M146,92 q5,-24 -5,-36 l-9,5 q9,13 6,31 z" fill="%s"/>' % hc)
    elif h == "shortbob":
        a('<path d="M54,96 q-8,-56 46,-56 q54,0 46,56 q-5,-2 -7,-10 q-3,-26 -39,-26 q-36,0 -39,26 q-2,8 -7,10 z" fill="%s"/>' % hc)
        a('<path d="M52,92 q-6,16 -2,26 l10,-2 q-4,-12 -2,-22 z" fill="%s"/>' % hc)
        a('<path d="M148,92 q6,16 2,26 l-10,-2 q4,-12 2,-22 z" fill="%s"/>' % hc)
    elif h == "wavy":
        a('<path d="M54,90 q-6,-52 46,-52 q52,0 46,52 q-6,-14 -16,-20 q-30,10 -60,0 q-10,6 -16,20 z" fill="%s"/>' % hc)
        a('<path d="M50,94 q-10,22 -2,38 q9,4 12,-4 q-6,-16 -2,-30 z" fill="%s"/>' % hc)
        a('<path d="M150,94 q10,22 2,38 q-9,4 -12,-4 q6,-16 2,-30 z" fill="%s"/>' % hc)
    elif h == "updo":
        a('<path d="M56,86 q-4,-46 44,-46 q48,0 44,46 q-8,-16 -22,-22 q-22,10 -44,0 q-14,6 -22,22 z" fill="%s"/>' % hc)
        a('<ellipse cx="138" cy="52" rx="20" ry="14" fill="%s"/>' % hc)
        a('<ellipse cx="138" cy="52" rx="12" ry="8" fill="%s" opacity=".25"/>' % _shade(hc))
    elif h == "braid":
        a('<path d="M56,88 q-5,-48 44,-48 q49,0 44,48 q-8,-18 -23,-24 q-21,10 -42,0 q-15,6 -23,24 z" fill="%s"/>' % hc)
        for i in range(4):
            a('<ellipse cx="%d" cy="%d" rx="7" ry="6" fill="%s"/>' % (58, 96 + i * 12, hc))
        a('<ellipse cx="58" cy="144" rx="5" ry="4" fill="%s"/>' % _shade(hc))
    elif h == "wild":
        a('<path d="M52,84 q-2,-50 48,-50 q50,0 48,50 q-12,-14 -22,-16 q-8,10 -18,4 q-10,8 -20,2 q-12,2 -16,10 q-10,-2 -20,0 z" fill="%s"/>' % hc)
    elif h == "monk":
        a('<path d="M58,80 q0,-40 42,-40 q42,0 42,40 q-14,-14 -42,-14 q-28,0 -42,14 z" fill="%s"/>' % hc)
    if p.get("band"):
        a('<path d="M60,58 q40,11 80,-2 l3,11 q-43,13 -86,2 z" fill="%s"/>' % p.get("bandcol", "#a84b2f"))
    ey = cy + 7
    a('<path d="M%d,%d q8,-4 16,-1" fill="none" stroke="%s" stroke-width="2.6" stroke-linecap="round"/>' % (cx - 22, ey - 6, _brow(sk)))
    a('<path d="M%d,%d q-8,-4 -16,-1" fill="none" stroke="%s" stroke-width="2.6" stroke-linecap="round"/>' % (cx + 22, ey - 6, _brow(sk)))
    a('<ellipse cx="%d" cy="%d" rx="4.6" ry="4" fill="#3b352c"/>' % (cx - 14, ey))
    a('<ellipse cx="%d" cy="%d" rx="4.6" ry="4" fill="#3b352c"/>' % (cx + 14, ey))
    if p.get("glasses"):
        gc = p.get("glasscol", "#4a463f")
        a('<circle cx="%d" cy="%d" r="12" fill="none" stroke="%s" stroke-width="2"/>' % (cx - 14, ey, gc))
        a('<circle cx="%d" cy="%d" r="12" fill="none" stroke="%s" stroke-width="2"/>' % (cx + 14, ey, gc))
        a('<path d="M%d,%d h4" stroke="%s" stroke-width="2"/>' % (cx - 2, ey, gc))
    a('<path d="M%d,%d v9" stroke="%s" stroke-width="2.8" stroke-linecap="round" fill="none"/>' % (cx, ey - 5, _shade(sk)))
    a('<path d="M%d,%d q5,4 10,0" stroke="%s" stroke-width="2.8" stroke-linecap="round" fill="none"/>' % (cx - 5, ey + 4, _shade(sk)))
    b = p.get("beard", "none")
    bc = p.get("beardcol", "#b5a381")
    if b == "full":
        a('<path d="M64,96 q3,50 36,54 q33,-4 36,-54 q-15,15 -36,15 q-21,0 -36,-15 z" fill="%s"/>' % bc)
        a('<path d="M83,101 q17,10 34,0 q-6,11 -17,11 q-11,0 -17,-11 z" fill="%s"/>' % _shade(bc))
    elif b == "pointed":
        a('<path d="M70,98 q4,42 30,48 q26,-6 30,-48 q-14,16 -30,16 q-16,0 -30,-16 z" fill="%s"/>' % bc)
        a('<path d="M86,104 q14,9 28,0 q-5,10 -14,10 q-9,0 -14,-10 z" fill="%s"/>' % _shade(bc))
    elif b == "short":
        a('<path d="M78,106 q3,26 22,31 q19,-5 22,-31 q-11,9 -22,9 q-11,0 -22,-9 z" fill="%s"/>' % bc)
        a('<path d="M90,112 q10,7 20,0 q-4,8 -10,8 q-6,0 -10,-8 z" fill="%s"/>' % _shade(bc))
    elif b == "stubble":
        a('<path d="M74,104 q6,26 26,30 q20,-4 26,-30 q-14,10 -26,10 q-14,0 -26,-10 z" fill="%s" opacity=".55"/>' % bc)
    a('</svg>')
    return "\n".join(o)


def _shade(sk):
    """把肤色压深一档，用作阴影与唇色。"""
    if sk.startswith("#f6"):
        return "#d8bf99"
    return {"#e8cfa8": "#c9a877", "#d6ad86": "#b58a63", "#a9784f": "#875c38"}.get(sk, "#c9a877")


def _brow(sk):
    return {"#f6edda": "#8a7350", "#e8cfa8": "#6d5535", "#d6ad86": "#543f26", "#a9784f": "#3a2a19"}.get(sk, "#8a7350")


def person_card(p):
    kw = "".join("<span>%s</span>" % x for x in p["kw"])
    qs = "<small>%s</small>" % p["qs"] if p.get("qs") else ""
    return ('<div class="person"><div class="port">%s</div><div class="b">'
            '<div class="nm">%s</div><div class="en">%s</div><div class="yr">%s</div>'
            '<div class="q">「%s」%s</div><div class="kw">%s</div></div></div>'
            % (avatar(p), p["nm"], p["en"], p["yr"], p["q"], qs, kw))


# ---------------- 行内格式 ----------------
def scope_svg(svg, pref):
    """多张 SVG 内联到同一页时，class 与 id 都会互相覆盖 → 统一加图名前缀。"""
    names = set(re.findall(r"\.([a-zA-Z][\w-]*)\s*[,{]", svg))
    for nm in names:
        svg = svg.replace(".%s{" % nm, ".%s-%s{" % (pref, nm))
        svg = svg.replace(".%s," % nm, ".%s-%s," % (pref, nm))
        svg = svg.replace(".%s " % nm, ".%s-%s " % (pref, nm))
    ids = set(re.findall(r'\bid="([\w-]+)"', svg))
    for i in ids:
        svg = svg.replace('id="%s"' % i, 'id="%s-%s"' % (pref, i))
        svg = svg.replace("url(#%s)" % i, "url(#%s-%s)" % (pref, i))
        svg = svg.replace('href="#%s"' % i, 'href="#%s-%s"' % (pref, i))

    def fix(m):
        cls = [c for c in m.group(2).split() if c]
        return m.group(1) + " ".join("%s-%s" % (pref, c) for c in cls) + m.group(3)
    return re.sub(r'(class=")([^"]*)(")', fix, svg)


def inline(t):
    t = re.sub(r'"([^"<>]{1,70})"', r"“\1”", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\*(?!\s)(.+?)\*", r"<i>\1</i>", t)
    t = re.sub(r"`(.+?)`", r"<code>\1</code>", t)
    return t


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


def slug(t, n):
    s = re.sub(r"[^\w\u4e00-\u9fa5]+", "-", t).strip("-")[:26]
    return s or ("s%d" % n)


def parse_blocks(body, ctx, heads=None):
    if heads is None:
        heads = []
    lines = body.split("\n")
    out, i, n = [], 0, len(lines)
    while i < n:
        ln = lines[i]
        s = ln.strip()
        if not s:
            i += 1
            continue
        # 围栏块
        m = re.match(r"^:::\s*(\w+)\s*(.*)$", s)
        if m:
            typ, title = m.group(1), m.group(2).strip()
            i += 1
            buf = []
            while i < n and not lines[i].strip().startswith(":::"):
                buf.append(lines[i]); i += 1
            i += 1
            inner = parse_blocks("\n".join(buf), ctx, heads)
            if typ == "deep":
                out.append('<details class="deep"><summary>%s</summary><div class="in">%s</div></details>'
                           % (inline(title), inner))
            elif typ == "one":
                out.append('<aside class="aside one"><h4>%s</h4>%s</aside>' % (inline(title), inner))
            elif typ == "status":
                out.append('<aside class="status"><b>%s</b>%s</aside>' % (inline(title), inner))
            else:
                out.append('<aside class="aside %s"><h4>%s</h4>%s</aside>' % (typ, inline(title), inner))
            continue
        # 图
        m = re.match(r"^\{\{FIG:([^}|]+)(?:\|(.*?))?\}\}$", s)
        if m:
            name, cap = m.group(1).strip(), (m.group(2) or "")
            path = os.path.join(ctx["assets"], name + ".svg")
            svg = open(path, encoding="utf-8").read().strip() if os.path.exists(path) else \
                "<!-- MISSING %s -->" % name
            if svg.startswith("<svg"):
                svg = scope_svg(svg, "g" + name.split("_")[0])
            c = "<figcaption>%s</figcaption>" % inline(cap) if cap else ""
            out.append('<figure class="plate">%s%s</figure>' % (svg, c))
            i += 1
            continue
        # 人物卡
        m = re.match(r"^\{\{PEOPLE:([^}]+)\}\}$", s)
        if m:
            ks = [x.strip() for x in m.group(1).split(",") if x.strip()]
            miss = [k for k in ks if k not in ctx["people"]]
            if miss:
                out.append("<!-- MISSING PEOPLE %s -->" % ",".join(miss))
            out.append('<div class="people">%s</div>'
                       % "".join(person_card(ctx["people"][k]) for k in ks if k in ctx["people"]))
            i += 1
            continue
        # 标题
        m = re.match(r"^(#{2,4})\s+(.*)$", s)
        if m:
            hlv = len(m.group(1)); t = m.group(2)
            if hlv == 2:
                sid = slug(t, len(heads))
                heads.append((t, sid))
                out.append('<h3 id="%s">%s</h3>' % (sid, inline(t)))
            else:
                out.append("<h4>%s</h4>" % inline(t))
            i += 1
            continue
        # 表格
        if s.startswith("|"):
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append(lines[i].strip()); i += 1
            cells = [[c.strip() for c in r.strip("|").split("|")] for r in rows]
            cells = [c for c in cells if not all(re.fullmatch(r":?-{2,}:?", x or "-") for x in c)]
            if cells:
                th = "".join("<th>%s</th>" % inline(x) for x in cells[0])
                tb = "".join("<tr>" + "".join("<td>%s</td>" % inline(x) for x in r) + "</tr>"
                             for r in cells[1:])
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
        # 孤立的收尾围栏：解析已失衡时跳过，避免死循环
        if s.startswith(":::"):
            i += 1
            continue
        # 段落
        buf = []
        while i < n and lines[i].strip() and not re.match(
                r"^(#{2,4}\s|:::|>|\{\{|\||[-*]\s|\d+\.\s)", lines[i].strip()):
            buf.append(lines[i].strip()); i += 1
        if not buf:
            i += 1
            continue
        para = " ".join(buf)
        cls = ' class="drop"' if para.startswith("!") else ""
        para = para.lstrip("!")
        out.append("<p%s>%s</p>" % (cls, inline(para)))
    return "\n".join(out)


def chapter(path, ctx, first=False):
    meta, body = parse_front(open(path, encoding="utf-8").read())
    cid = meta.get("id", os.path.basename(path).split(".")[0])
    no, title = meta.get("no", ""), meta.get("title", "")
    q, color, on = meta.get("question", ""), meta.get("color", "red"), meta.get("line", "red")
    lines = ctx["lines"]
    bars = "".join('<span class="%s"></span>' % ("on" if c == on else "") for c in lines)
    cover = ('<div class="chap-head"%s><div class="chap-no">%s</div><h2>%s</h2>'
             '<p class="q">%s</p><div class="lines3" style="color:var(--%s)">%s</div></div>'
             % ("" if not first else ' style="margin-top:8px"', no, title, inline(q), color, bars))
    heads = []
    html_body = parse_blocks(body, ctx, heads)
    sec = '<section class="chap" id="%s">%s%s</section>' % (cid, cover, html_body)
    toc = [('<li><a href="#%s"><span class="n">%s</span>%s</a></li>' % (cid, no, title))]
    for t, sid in heads:
        toc.append('<li><a class="sub" href="#%s">%s</a></li>' % (sid, re.sub(r"[*`]", "", t)))
    return sec, "".join(toc), cid


# ---------------- Markdown 版 ----------------
def plain(t):
    t = re.sub(r"\*\*(.+?)\*\*", r"\1", t)
    t = re.sub(r"\*(?!\s)(.+?)\*", r"\1", t)
    return t.replace("`", "").replace("[", "（").replace("]", "）")


def md_fig(name, cap):
    alt = plain(cap) if cap else name
    s = "![%s](assets/%s.svg)" % (alt, name)
    if cap:
        s += "\n\n*%s*" % plain(cap)
    return s


def md_people(ks, people):
    rows = ["| 人物 | 生卒 | 一句话主张 | 出处 | 关键词 |", "| --- | --- | --- | --- | --- |"]
    for k in ks:
        p = people[k]
        rows.append("| **%s**<br>%s | %s | %s | %s | %s |"
                    % (p["nm"], p["en"].title(), p["yr"], p["q"], p.get("qs") or "—",
                       "、".join(p["kw"])))
    return "\n".join(rows)


def md_render(body, ctx):
    lines = body.split("\n")
    out, i, n = [], 0, len(lines)
    while i < n:
        s = lines[i].strip()
        if not s:
            out.append(""); i += 1; continue
        m = re.match(r"^:::\s*(\w+)\s*(.*)$", s)
        if m:
            typ, title = m.group(1), m.group(2).strip()
            i += 1
            buf = []
            while i < n and not lines[i].strip().startswith(":::"):
                buf.append(lines[i]); i += 1
            i += 1
            inner = md_render("\n".join(buf), ctx).strip("\n")
            if typ == "deep":
                out += ["<details>", "<summary><b>%s</b></summary>" % plain(title), "",
                        inner, "", "</details>", ""]
            elif typ == "status":
                out += ["> **%s**　%s" % (title, inner.replace("\n", " ")) if inner else
                        "> **%s**" % title, ""]
            else:
                out.append("> **%s**" % title)
                out.append(">")
                for b in inner.split("\n"):
                    out.append(("> " + b) if b.strip() else ">")
                out.append("")
            continue
        m = re.match(r"^\{\{FIG:([^}|]+)(?:\|(.*?))?\}\}$", s)
        if m:
            out.append(md_fig(m.group(1).strip(), (m.group(2) or "").strip()))
            out.append(""); i += 1; continue
        m = re.match(r"^\{\{PEOPLE:([^}]+)\}\}$", s)
        if m:
            ks = [x.strip() for x in m.group(1).split(",") if x.strip()]
            out.append(md_people([k for k in ks if k in ctx["people"]], ctx["people"]))
            out.append(""); i += 1; continue
        if s.startswith("!") and not s.startswith("!["):
            s = s[1:].lstrip()
        out.append(s); i += 1
    return "\n".join(out)


def export_md(files, ctx, bk):
    parts = ["# %s" % bk["title"], "",
             "> %s  " % bk["sub"],
             "> %s" % bk["vol"], "",
             "---", "",
             "<!-- 本文件由 tools/bookkit.py 自动生成，请勿直接编辑；改动请改 src/*.md 后重新构建。",
             "     图片为 assets/ 目录下的 SVG 相对链接，需与 assets 一起分发。 -->", "",
             "## 目录", ""]
    metas = []
    for f in files:
        meta, body = parse_front(open(os.path.join(ctx["src"], f), encoding="utf-8").read())
        metas.append((meta, body))
        q = meta.get("question", "")
        parts.append("- **%s　%s**%s" % (meta.get("no", ""), meta.get("title", ""),
                                        ("　—　" + q) if q else ""))
    parts += ["", "---", ""]
    for meta, body in metas:
        parts += ["", "# %s　%s" % (meta.get("no", ""), meta.get("title", "")), ""]
        if meta.get("question"):
            parts += ["> %s" % meta["question"], ""]
        parts += [md_render(body, ctx).strip("\n"), "", "---", ""]
    md = "\n".join(parts) + "\n"
    md = re.sub(r'"([^"\n]{1,80})"', "“\\1”", md)
    open(ctx["md_out"], "w", encoding="utf-8").write(md)
    return md


# ---------------- 汇编 ----------------
def cover(bk):
    return ('<div class="cover"><div class="kicker">%s</div>'
            '<h1>%s<br><em>%s</em></h1>'
            '<div class="sub">%s</div><div class="meta">%s</div>'
            '<div class="byline">作者 %s　·　版本 %s</div></div>'
            % (bk["kicker"], bk["coverA"], bk["coverB"], bk["sub"], bk["meta"],
               bk.get("author", AUTHOR), bk.get("version", VERSION)))


def build(bookdir, want_pdf=False):
    bk = json.load(open(os.path.join(bookdir, "book.json"), encoding="utf-8"))
    ctx = dict(src=os.path.join(bookdir, "src"), assets=os.path.join(bookdir, "assets"),
               people=bk["people"], lines=bk["lines"],
               md_out=os.path.join(bookdir, bk["out"] + ".md"))
    out_html = os.path.join(bookdir, bk["out"] + ".html")

    files = sorted(f for f in os.listdir(ctx["src"]) if f.endswith(".md"))
    secs, tocs = [], []
    for idx, f in enumerate(files):
        s, t, _ = chapter(os.path.join(ctx["src"], f), ctx, first=(idx == 0))
        secs.append(s); tocs.append(t)

    pal = bk["palette"]
    css = ":root{--paper:%s;--ink:%s;--ink2:%s;--ink3:%s;--line:%s;--red:%s;--teal:%s;--gold:%s}" % (
        pal.get("paper", "#f6f2e8"), pal.get("ink", "#1b1a17"), pal.get("ink2", "#4a463f"),
        pal.get("ink3", "#8a8478"), pal.get("line", "#d8d0bd"),
        pal["red"], pal["teal"], pal["gold"])
    dark = ('@media (prefers-color-scheme:dark){:root{--paper:%s;--ink:%s;--ink2:%s;--ink3:%s;'
            '--line:%s;--red:%s;--teal:%s;--gold:%s}}'
            % (pal.get("dark_paper", "#14130f"), pal.get("dark_ink", "#ece7db"),
               pal.get("dark_ink2", "#b8b2a5"), pal.get("dark_ink3", "#918a7c"),
               pal.get("dark_line", "#3a362e"), pal.get("dark_red", pal["red"]),
               pal.get("dark_teal", pal["teal"]), pal.get("dark_gold", pal["gold"])))

    tpl = open(os.path.join(TOOLS, "tools", "template.html"), encoding="utf-8").read()
    html_out = (tpl.replace("{{PAL}}", css + "\n  " + dark)
                   .replace("{{TITLE}}", bk["title"])
                   .replace("{{BK}}", bk["title"])
                   .replace("{{KICK}}", bk["kicker"] + " · " + bk["vol"])
                   .replace("{{FOOT}}", bk.get("footer", ""))
                   .replace("{{TOC}}", "<ol>%s</ol>" % "".join(tocs))
                   .replace("{{CONTENT}}", cover(bk) + "\n".join(secs)))
    open(out_html, "w", encoding="utf-8").write(html_out)
    md = export_md(files, ctx, bk)
    print("built %s  %.1f KB  (%d 章)" % (out_html, len(html_out) / 1024, len(files)))
    print("built %s  %.1f KB" % (ctx["md_out"], len(md.encode("utf-8")) / 1024))
    if want_pdf:
        export_pdf(bookdir, bk, out_html)


def export_pdf(bookdir, bk, html_path):
    chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    if not os.path.exists(chrome):
        print("跳过 PDF：未找到 Chrome（macOS 路径）"); return None
    pdf = os.path.join(bookdir, bk["out"] + ".pdf")
    cmd = [chrome, "--headless", "--no-sandbox", "--disable-gpu", "--no-first-run",
           "--no-pdf-header-footer", "--print-to-pdf=" + pdf,
           "--virtual-time-budget=12000", "file://" + html_path]
    subprocess.run(cmd, stderr=subprocess.PIPE, stdout=subprocess.PIPE)
    if not os.path.exists(pdf):
        cmd[6] = "--print-to-pdf-no-header"
        subprocess.run(cmd, stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL)
    if os.path.exists(pdf):
        data = open(pdf, "rb").read()
        pages = len(re.findall(rb"/Type\s*/Page[^s]", data))
        print("built %s  %.1f MB  (%d 页)" % (pdf, len(data) / 1048576, pages))
        return pages
    print("PDF 生成失败"); return None
