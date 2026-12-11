# -*- coding: utf-8 -*-
"""
build_review.py — 数学三册连贯性复查构建：Markdown（design/数学三册连贯性复查.md）→ 单文件 HTML
复用 build_design.py 的渲染器（同一套 CSS / TOC / 表格 / 代码块规则），
只换标题、侧栏书脊和入口。无第三方依赖。

用法：python3 build_review.py
"""
import os, re, importlib.util
from html import escape as _esc

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "数学三册连贯性复查.md")
OUT = os.path.join(ROOT, "数学三册连贯性复查.html")
TITLE = "数学三册连贯性复查"

# 复用 build_design.py 里的 inline / slug / blocks / build_toc / TPL
_spec = importlib.util.spec_from_file_location(
    "_bd", os.path.join(ROOT, "build_design.py"))
_bd = importlib.util.module_from_spec(_spec)
_bd.__name__ = "_bd"          # 防止触发它的 main()
_spec.loader.exec_module(_bd)

def lift_fences(md):
    """把 ``` 围栏代码块换成占位段落，渲染后再替换回 <pre><code>。

    build_design.py 的 blocks() 不认代码围栏（会把 ``` 当普通段落吞掉），
    但交付清单里有六段可复算代码，必须原样保留。这里在 blocks() 之前把围栏
    抽出来存进 CODES，正文里换成 \\x00CODE0\\x00 独占一行的标记，
    blocks() 会把它当普通段落输出，最后再整段替换。
    """
    global CODES
    CODES = []

    def sub(m):
        CODES.append(m.group(1))
        return "\n\x00CODE%d\x00\n" % (len(CODES) - 1)

    md = re.sub(r"^```[a-z]*\n((?:(?!^```).)*?)^```[ \t]*$", sub, md, flags=re.M | re.S)
    return md


def lift_toc(md):
    """md 里手写的「## 目录」段在 html 里由侧栏承担，抽掉它（正文只留一份目录）。"""
    return re.sub(r"^##\s*目录\s*\n(?:(?!^##\s).*\n)*", "", md, count=1, flags=re.M)


def drop_fences(html):
    def back(m):
        code = _esc(CODES[int(m.group(1))], quote=False).rstrip("\n")
        return '<pre class="code"><code>%s</code></pre>' % code
    return re.sub(r"<p>\x00CODE(\d+)\x00</p>", back, html)


CSS_EXTRA = """
  pre.code{margin:18px 0 22px;padding:14px 18px;background:rgba(120,110,90,.10);
           border-left:3px solid var(--teal);border-radius:0 4px 4px 0;overflow-x:auto;
           max-width:900px}
  pre.code code{background:none;padding:0;font-size:12.8px;line-height:1.85;
                color:var(--ink2);white-space:pre}
  td code,li code{white-space:nowrap}
"""


TPL = """<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<title>__TITLE__</title>
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<style>
__CSS__
</style></head>
<body><div class="shell">
<aside><div class="bk">__SPINE__<small>__SUB__</small></div>
__TOC__</aside>
<main><div class="wrap">
<h1>__TITLE__</h1>
__CONTENT__
</div></main></div></body></html>
"""


CODES = []


def main():
    md = open(SRC, encoding="utf-8").read()
    md = lift_toc(lift_fences(md))
    body = re.sub(r"^#\s+.*\n", "", md, count=1)      # 去掉 h1（模板里已有）
    content = drop_fences(_bd.blocks(body.split("\n")))
    css = _bd.TPL.split("<style>")[1].split("</style>")[0] + CSS_EXTRA
    out = (TPL.replace("__CSS__", css)
              .replace("__TITLE__", TITLE)
              .replace("__SPINE__", "连贯性复查 · 数学三册")
              .replace("__SUB__", "86,806 字 · 428 页 · 108 图 · 95 卡 · 改 27 处")
              .replace("__TOC__", _bd.build_toc(body))
              .replace("__CONTENT__", content))
    open(OUT, "w", encoding="utf-8").write(out)
    print("built %s  %.1f KB" % (OUT, len(out.encode("utf-8")) / 1024))


if __name__ == "__main__":
    main()