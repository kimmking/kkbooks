# -*- coding: utf-8 -*-
"""
build_design.py — 系列设计文档构建：Markdown（design/*.md）→ 单文件 HTML
无第三方依赖。只支持设计文档用到的 Markdown 子集。
"""
import os, re, html

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "系列设计方案.md")
OUT = os.path.join(ROOT, "系列设计方案.html")

# ---------------- 插图（手写内联 SVG） ----------------
SVGS = {}

SVGS["matrix"] = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 470" role="img" aria-label="五卷与三条主线的对应关系">
<rect width="1100" height="470" fill="#f6f2e8"/>
<text x="40" y="42" font-family="Songti SC,serif" font-size="19" font-weight="600" fill="#1b1a17">同一个骨架，五套镜头</text>
<text x="40" y="64" font-family="PingFang SC,sans-serif" font-size="12" fill="#8a8478">每卷都是「序 + 八章 + 尾声 + 附录」。底色条里的数字，是这条线索贯穿的章号。</text>
<line x1="40" y1="80" x2="1060" y2="80" stroke="#d8d0bd"/>
<g font-family="PingFang SC,sans-serif">
  <text x="40" y="112" font-size="10" fill="#a09a8c" letter-spacing=".1em">卷 / 学科</text>
  <text x="262" y="112" font-size="10" fill="#a09a8c" letter-spacing=".1em">第一条线</text>
  <text x="548" y="112" font-size="10" fill="#a09a8c" letter-spacing=".1em">第二条线</text>
  <text x="834" y="112" font-size="10" fill="#a09a8c" letter-spacing=".1em">第三条线</text>
</g>
<line x1="40" y1="122" x2="1060" y2="122" stroke="#d8d0bd"/>

<g font-family="Songti SC,serif" font-size="13" fill="#1b1a17">
  <text x="40" y="156">一 哲学</text>
  <text x="40" y="212">二 心理学</text>
  <text x="40" y="268">三 经济学</text>
  <text x="40" y="324">四 生物学</text>
  <text x="40" y="380">五 天文学</text>
</g>
<g font-family="PingFang SC,sans-serif" font-size="10.5" fill="#8a8478">
  <text x="40" y="172">已完成 · 39 图</text>
  <text x="40" y="228">拟做 · 38 图</text>
  <text x="40" y="284">拟做 · 36 图</text>
  <text x="40" y="340">拟做 · 38 图</text>
  <text x="40" y="396">拟做 · 36 图</text>
</g>

<g font-family="PingFang SC,sans-serif" font-size="11.5" fill="#f6f2e8" text-anchor="middle">
  <!-- 一 哲学 -->
  <rect x="256" y="136" width="270" height="34" fill="#a84b2f"/><text x="391" y="158">本体 · 1 2 3</text>
  <rect x="530" y="136" width="270" height="34" fill="#1f4b57"/><text x="665" y="158">认识 · 4 5 7</text>
  <rect x="804" y="136" width="256" height="34" fill="#b8912f"/><text x="932" y="158">伦理政治 · 2 6 8</text>
  <!-- 二 心理学 -->
  <rect x="256" y="192" width="270" height="34" fill="#1f4b57"/><text x="391" y="214">脑 · 2 3 4</text>
  <rect x="530" y="192" width="270" height="34" fill="#a84b2f"/><text x="665" y="214">行为 · 1 7</text>
  <rect x="804" y="192" width="256" height="34" fill="#b8912f"/><text x="932" y="214">关系 · 5 6 8</text>
  <!-- 三 经济学 -->
  <rect x="256" y="248" width="270" height="34" fill="#a84b2f"/><text x="391" y="270">激励 · 1 4 7</text>
  <rect x="530" y="248" width="270" height="34" fill="#1f4b57"/><text x="665" y="270">均衡 · 2 3 6</text>
  <rect x="804" y="248" width="256" height="34" fill="#b8912f"/><text x="932" y="270">时间 · 5 8</text>
  <!-- 四 生物学 -->
  <rect x="256" y="304" width="270" height="34" fill="#a84b2f"/><text x="391" y="326">机制 · 1 2 3 4</text>
  <rect x="530" y="304" width="270" height="34" fill="#1f4b57"/><text x="665" y="326">演化 · 5 6</text>
  <rect x="804" y="304" width="256" height="34" fill="#b8912f"/><text x="932" y="326">生态 · 7 8</text>
  <!-- 五 天文学 -->
  <rect x="256" y="360" width="270" height="34" fill="#a84b2f"/><text x="391" y="382">尺度 · 1 2 3 7</text>
  <rect x="530" y="360" width="270" height="34" fill="#1f4b57"/><text x="665" y="382">机制 · 4 5 6</text>
  <rect x="804" y="360" width="256" height="34" fill="#b8912f"/><text x="932" y="382">未知 · 5 8</text>
</g>
<line x1="40" y1="416" x2="1060" y2="416" stroke="#d8d0bd"/>
<text x="40" y="442" font-family="PingFang SC,sans-serif" font-size="12" fill="#3b352c">只有天文学卷把「未知」当成一条正式线索——暗物质、暗能量、费米悖论，书里一律写成「这是现象的名字，不是解释」。</text>
<text x="40" y="460" font-family="PingFang SC,sans-serif" font-size="11" fill="#8a8478">哲学卷按实际成书章节回填；四卷按本方案拟定的章节走线，定稿后可微调。</text>
</svg>"""

FIG_CAP = {
    "matrix": "同一个骨架，五套镜头：每卷三条线索各带哪几章，一眼看清。",
}

# ---------------- mermaid LR 流程图 → 内联 SVG（零 JS） ----------------
_MM_SEQ = [0]


def mermaid_svg(src):
    """只支持这套设计文档用到的 flowchart LR 子集：节点 [标签] + --> / -.文字.-> 边。"""
    nodes, edges, order = {}, [], []
    for raw in src.splitlines():
        line = raw.strip()
        if not line or line.startswith(("flowchart", "graph", "subgraph")) or line == "end":
            continue
        parts = re.split(r"(\s*-\.[^\n]*?\.\->\s*|\s*-->\s*)", line)
        segs, seps = parts[0::2], parts[1::2]
        ids = []
        for seg in segs:
            m = re.match(r"^(\w+)(?:\[([^\]]*)\])?$", seg.strip())
            if not m:
                continue
            nid, label = m.group(1), m.group(2) or m.group(1)
            if nid not in nodes:
                order.append(nid)
                nodes[nid] = label.replace("<br>", "\n")
            elif m.group(2):
                nodes[nid] = label.replace("<br>", "\n")
            ids.append(nid)
        for k, sep in enumerate(seps):
            if k + 1 >= len(ids):
                continue
            d = re.search(r"-\.(.*?)\.\->", sep)
            edges.append((ids[k], ids[k + 1], "dotted" if d else "solid",
                          d.group(1).strip() if d else ""))
    if not nodes:
        return ""
    col = {k: 0 for k in nodes}
    for _ in range(len(nodes)):
        for a, b, _, _ in edges:
            col[b] = max(col[b], col[a] + 1)
    bycol = {}
    for nid in order:
        bycol.setdefault(col[nid], []).append(nid)
    pos = {nid: (c, i) for c, ns in bycol.items() for i, nid in enumerate(ns)}
    maxc, maxr = max(bycol), max(len(v) for v in bycol.values())
    CW, RH = 232, 92
    width, height = 100 + (maxc + 1) * CW, 70 + maxr * RH
    _MM_SEQ[0] += 1
    mk = "mm%d" % _MM_SEQ[0]
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" role="img" aria-label="流程关系图">'
         % (width, height),
         '<defs><marker id="%s_ar" markerWidth="9" markerHeight="9" refX="8" refY="3" orient="auto">'
         '<path d="M0,0 L9,3 L0,6 z" fill="#8a8478"/></marker></defs>' % mk]
    for a, b, style, lab in edges:
        if a not in pos or b not in pos:
            continue
        ca, ra = pos[a]; cb, rb = pos[b]
        x1, y1 = 70 + ca * CW + 196, 34 + ra * RH + 24
        x2, y2 = 70 + cb * CW, 34 + rb * RH + 24
        dash = ' stroke-dasharray="5 4"' if style == "dotted" else ""
        o.append('<path d="M%d,%d C%d,%d %d,%d %d,%d" fill="none" stroke="#8a8478" '
                 'stroke-width="1.4" marker-end="url(#%s_ar)"%s/>'
                 % (x1, y1, (x1 + x2) // 2, y1, (x1 + x2) // 2, y2, x2, y2, mk, dash))
        if lab:
            o.append('<text x="%d" y="%d" text-anchor="middle" font-size="11" fill="#a09a8c">%s</text>'
                     % ((x1 + x2) // 2, min(y1, y2) - 9, html.escape(lab)))
    pal = ["#a84b2f", "#1f4b57", "#b8912f"]
    for nid, label in nodes.items():
        c, r = pos[nid]
        x, y = 70 + c * CW, 34 + r * RH
        lines = label.split("\n")
        h = 40 + (len(lines) - 1) * 17
        colr = pal[c % 3]
        o.append('<rect x="%d" y="%d" width="196" height="%d" rx="3" fill="#fcfbf7" stroke="%s" stroke-width="1.6"/>'
                 % (x, y, h, colr))
        for k, ln in enumerate(lines):
            o.append('<text x="%d" y="%d" text-anchor="middle" font-size="13" font-weight="600" fill="#1b1a17">%s</text>'
                     % (x + 98, y + 24 + k * 17, html.escape(ln)))
    o.append("</svg>")
    return "".join(o)


# ---------------- Markdown 子集解析 ----------------
DOTS = {"\U0001F7E5": ("r", "赭红"), "\U0001F7E6": ("b", "青"), "\U0001F7E8": ("y", "金")}


def dot(t):
    for ch, (cls, name) in DOTS.items():
        t = t.replace(ch, '<span class="sw %s" title="%s"></span>' % (cls, name))
    return t


def inline(t):
    t = html.escape(t, quote=False)
    t = dot(t)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", r"<em>\1</em>", t)
    return t


def slug(txt, n):
    return "s%d" % n


def blocks(lines):
    out, i, n = [], 0, len(lines)
    while i < n:
        ln = lines[i]
        s = ln.strip()
        if not s:
            i += 1; continue
        if s == "---":
            out.append("<hr>"); i += 1; continue
        m = re.match(r"^(#{1,4})\s+(.*)$", s)
        if m:
            lvl = len(m.group(1)); txt = m.group(2)
            if lvl == 1:
                out.append("<h1>%s</h1>" % inline(txt))
            else:
                out.append('<h%d id="%s">%s</h%d>' % (lvl, slug(txt, i), inline(txt), lvl))
            i += 1; continue
        if s.startswith("```"):
            lang = s[3:].strip().lower()
            j = i + 1
            buf = []
            while j < n and not lines[j].strip().startswith("```"):
                buf.append(lines[j].strip()); j += 1
            if lang == "mermaid":
                svg = mermaid_svg("\n".join(buf))
                if svg:
                    out.append('<figure class="plate">%s<figcaption>关系图（源码以 mermaid 内嵌于 MD）。</figcaption></figure>' % svg)
            i = j + 1
            continue
        m = re.match(r"^\{\{FIG:(\w+)\|(.*)\}\}$", s)
        if m:
            nm, cap = m.group(1), m.group(2)
            if nm in SVGS:
                out.append('<figure class="plate">%s<figcaption>%s</figcaption></figure>'
                           % (scope(SVGS[nm], nm), inline(cap)))
            i += 1; continue
        if s.startswith("|"):
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append(lines[i].strip()); i += 1
            out.append(table(rows)); continue
        if s.startswith("> "):
            buf = []
            while i < n and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip()[1:].strip()); i += 1
            out.append("<blockquote>%s</blockquote>" % "".join("<p>%s</p>" % inline(x) for x in buf if x))
            continue
        if re.match(r"^[-*]\s+", s):
            buf = []
            while i < n and re.match(r"^[-*]\s+", lines[i].strip()):
                buf.append(re.sub(r"^[-*]\s+", "", lines[i].strip())); i += 1
            out.append("<ul>%s</ul>" % "".join("<li>%s</li>" % inline(x) for x in buf))
            continue
        if re.match(r"^\d+\.\s+", s):
            buf = []
            while i < n and re.match(r"^\d+\.\s+", lines[i].strip()):
                buf.append(re.sub(r"^\d+\.\s+", "", lines[i].strip())); i += 1
            out.append("<ol>%s</ol>" % "".join("<li>%s</li>" % inline(x) for x in buf))
            continue
        buf = []
        while i < n:
            t = lines[i].strip()
            if not t or t.startswith("#") or t.startswith("|") or t.startswith("> ") \
               or re.match(r"^[-*]\s+", t) or re.match(r"^\d+\.\s+", t) or t == "---" or t.startswith("{{"):
                break
            buf.append(t); i += 1
        cls = ' class="drop"' if buf and buf[0].startswith("!") else ""
        if cls:
            buf[0] = buf[0][1:]
        out.append("<p%s>%s</p>" % (cls, inline(" ".join(buf))))
    return "\n".join(out)


def table(rows):
    def cells(r):
        return [c.strip() for c in r.strip("|").split("|")]
    head, body = cells(rows[0]), [cells(r) for r in rows[1:] if not re.match(r"^\|[\s:|-]+\|$", r)]
    th = "".join("<th>%s</th>" % inline(c) for c in head)
    tb = "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % inline(c) for c in r) for r in body)
    return "<table><thead><tr>%s</tr></thead><tbody>%s</tbody></table>" % (th, tb)


def scope(svg, pref):
    """给内联 SVG 的 CSS 类名加前缀，避免多图 <style> 互相覆盖。"""
    names = set(re.findall(r"\.[A-Za-z][\w-]*", svg))
    css = re.search(r"<style>(.*?)</style>", svg, re.S)
    if not css:
        return svg
    body = css.group(1)
    for nm in sorted(names, key=len, reverse=True):
        body = body.replace(nm + "{", ".%s_%s{" % (pref, nm[1:]))
    return svg.replace(css.group(1), body)


def build_toc(md):
    items = []
    for m in re.finditer(r"^(#{2,3})\s+(.*)$", md, re.M):
        lvl, txt = len(m.group(1)), m.group(2).strip()
        # 找到对应 slug：用行号匹配 blocks() 里的 i
        idx = md[:m.start()].count("\n")
        cls = "sub" if lvl == 3 else ""
        items.append('<li><a class="%s" href="#%s">%s</a></li>' % (cls, slug(txt, idx), inline(txt)))
    return "<ol>%s</ol>" % "".join(items)


TPL = """<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<title>{{TITLE}}</title>
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<style>
  :root{--paper:#f6f2e8;--ink:#1b1a17;--ink2:#4a453b;--ink3:#8a8478;--line:#d8d0bd;
        --red:#a84b2f;--teal:#1f4b57;--gold:#b8912f;
        --serif:"Songti SC","Noto Serif SC","Source Han Serif SC",Georgia,serif;
        --sans:"PingFang SC","Noto Sans SC","Hiragino Sans GB",system-ui,sans-serif;}
  @media (prefers-color-scheme:dark){
    :root{--paper:#14130f;--ink:#ece7db;--ink2:#b8b2a5;--ink3:#918a7c;--line:#3a362e;
          --red:#d4765a;--teal:#5da3b0;--gold:#d9b455;}
  }
  *{box-sizing:border-box;margin:0;padding:0}
  html{scroll-behavior:smooth}
  body{background:var(--paper);color:var(--ink);font-family:var(--sans);
       font-size:16px;line-height:1.9;-webkit-font-smoothing:antialiased}
  .shell{display:grid;grid-template-columns:250px 1fr;max-width:1320px;margin:0 auto}
  aside{position:sticky;top:0;height:100vh;overflow-y:auto;padding:34px 18px 60px 26px;
        border-right:1px solid var(--line);font-size:12.5px}
  aside .bk{font-family:var(--serif);font-size:14.5px;line-height:1.5;letter-spacing:.04em}
  aside .bk small{display:block;font-size:10.5px;color:var(--ink3);letter-spacing:.16em;margin-top:5px}
  aside ol{list-style:none;margin-top:20px}
  aside li{margin-bottom:7px}
  aside a{color:var(--ink2);text-decoration:none;display:block;padding-left:11px;
          border-left:2px solid transparent;line-height:1.5}
  aside a:hover{color:var(--ink)}
  aside a.sub{padding-left:22px;font-size:11.5px;color:var(--ink3);letter-spacing:-.01em}
  main{padding:0 34px}
  .wrap{max-width:960px;margin:0 auto;padding:40px 0 90px}
  h1{font-family:var(--serif);font-size:31px;line-height:1.35;letter-spacing:-.01em;
     margin:8px 0 22px;padding-bottom:16px;border-bottom:2px solid var(--ink)}
  h2{font-family:var(--serif);font-size:23px;line-height:1.4;margin:52px 0 16px;
     padding-top:14px;border-top:1px solid var(--line)}
  h3{font-family:var(--serif);font-size:18px;line-height:1.5;margin:30px 0 12px;color:var(--ink)}
  h3::before{content:"·";color:var(--red);margin-right:8px;font-weight:700}
  p{margin-bottom:14px;max-width:840px}
  .drop::first-letter{font-weight:700;color:var(--red);font-size:1.06em}
  strong{font-weight:600}
  em{font-style:normal;border-bottom:1px solid var(--red);padding-bottom:1px}
  ul,ol{margin:8px 0 18px;padding-left:1.4em;max-width:840px}
  li{margin-bottom:6px}
  code{font-family:"SF Mono",Menlo,monospace;font-size:13px;background:rgba(120,110,90,.14);
       padding:1px 5px;border-radius:3px}
  hr{border:0;border-top:1px solid var(--line);margin:38px 0}
  table{width:100%;border-collapse:collapse;margin:22px 0;font-size:14px;line-height:1.6}
  th,td{border-bottom:1px solid var(--line);padding:9px 11px;text-align:left;vertical-align:top}
  th{font-family:var(--serif);font-weight:600;font-size:14.5px;border-bottom:2px solid var(--ink);
     white-space:nowrap}
  td:first-child{white-space:nowrap;font-weight:600}
  blockquote{margin:20px 0;padding:12px 18px;border-left:3px solid var(--gold);
             background:rgba(184,145,47,.07);color:var(--ink2);font-size:14.5px}
  blockquote p:last-child{margin-bottom:0}
  .sw{display:inline-block;width:9px;height:9px;border-radius:2px;margin-right:2px;
      vertical-align:1px}
  .sw.r{background:#a84b2f}.sw.b{background:#1f4b57}.sw.y{background:#b8912f}
  figure.plate{margin:28px 0;background:#f6f2e8;border:1px solid var(--line)}
  figure.plate svg{display:block;width:100%;height:auto}
  figcaption{font-size:12.5px;color:var(--ink3);padding:9px 14px 11px;line-height:1.7;
             border-top:1px solid var(--line);background:rgba(246,242,232,.02)}
  @media (max-width:900px){.shell{grid-template-columns:1fr}aside{position:static;height:auto;
    border-right:0;border-bottom:1px solid var(--line)}main{padding:0 20px}}
  @media print{aside{display:none}.shell{display:block}main{padding:0}.wrap{padding:0}}
</style></head>
<body><div class="shell">
<aside><div class="bk">系列设计 · 卷二至卷五<small>心理学 / 经济学 / 生物学 / 天文学</small></div>
{{TOC}}</aside>
<main><div class="wrap">
<h1>系列设计 · 卷二至卷五</h1>
{{CONTENT}}
</div></main></div></body></html>
"""


def main():
    import sys
    src = sys.argv[1] if len(sys.argv) > 1 else SRC
    out_path = sys.argv[2] if len(sys.argv) > 2 else OUT
    title = sys.argv[3] if len(sys.argv) > 3 else "系列设计 · 卷二至卷五"
    aside = sys.argv[4] if len(sys.argv) > 4 else "心理学 / 经济学 / 生物学 / 天文学"
    md = open(src, encoding="utf-8").read()
    # 去掉 h1 之后的重复标题
    body = re.sub(r"^#\s+.*\n", "", md, count=1)
    content = blocks(body.split("\n"))
    out = (TPL.replace("{{TITLE}}", title)
              .replace("{{TOC}}", build_toc(body))
              .replace("{{CONTENT}}", content))
    out = out.replace("系列设计 · 卷二至卷五<small>心理学 / 经济学 / 生物学 / 天文学</small>",
                      "%s<small>%s</small>" % (title, aside))
    open(out_path, "w", encoding="utf-8").write(out)
    print("built %s  %.1f KB" % (out_path, len(out.encode("utf-8")) / 1024))


if __name__ == "__main__":
    main()
