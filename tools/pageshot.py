# -*- coding: utf-8 -*-
"""pageshot.py — 只渲染某一章，输出 PNG（用 print 配色，避免系统暗色主题）。

用法: python3 tools/pageshot.py economics-kids/economics.html ch5 /tmp/ch5.png [width] [height]
"""
import os, re, sys, subprocess, tempfile

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def shot(src, cid, png, width=1180, height=2600):
    html = open(src, encoding="utf-8").read()
    # 暗色媒体查询改成 print，强制浅色
    html = re.sub(r"@media\s*\(prefers-color-scheme:\s*dark\)", "@media print", html)
    html = html.replace("</head>", "<style>.chap,.cover{display:none}#%s{display:block}"
                        "aside.toc{display:none}.shell{grid-template-columns:1fr}"
                        "main{padding:0 54px}</style></head>" % cid)
    f = tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8")
    f.write(html)
    f.close()
    subprocess.run([CHROME, "--headless", "--disable-gpu", "--no-sandbox",
                    "--force-color-profile=srgb", "--hide-scrollbars",
                    "--window-size=%d,%d" % (width, height),
                    "--screenshot=" + png, "file://" + f.name], capture_output=True)
    os.unlink(f.name)
    print("ok", png, os.path.getsize(png))


if __name__ == "__main__":
    shot(sys.argv[1], sys.argv[2], sys.argv[3],
         int(sys.argv[4]) if len(sys.argv) > 4 else 1180,
         int(sys.argv[5]) if len(sys.argv) > 5 else 2600)
