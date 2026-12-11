# -*- coding: utf-8 -*-
"""renum.py — 把一册里所有二级标题的小节号按出现顺序重排。

用法：
    python3 tools/renum.py phys2-kids/src        # 预演，只打印
    python3 tools/renum.py phys2-kids/src --fix  # 落盘

规则：
  1. 只处理行首 `## ` 且后面跟中文数字（或占位符 `§`）的标题；
  2. 其余 `## ` 标题（如没有编号的）不动；
  3. 编号按文件内出现顺序从「一」开始；
  4. 只增节不删节时，插一节后跑一次即可，不用手改后续编号。
"""
import os, re, sys, glob

NUM = "一二三四五六七八九十十一十二十三十四十五十六十七十八十九二十"
CN = ["一", "二", "三", "四", "五", "六", "七", "八", "九", "十",
      "十一", "十二", "十三", "十四", "十五", "十六", "十七", "十八", "十九", "二十",
      "二十一", "二十二", "二十三", "二十四", "二十五"]

H = re.compile(r"^## (?:[一二三四五六七八九十]+|§) (.+)$")


def fix_file(path):
    lines = open(path, encoding="utf-8").read().split("\n")
    out, i, changed = [], 0, 0
    for ln in lines:
        m = H.match(ln)
        if m:
            new = "## %s %s" % (CN[i], m.group(1))
            if new != ln:
                changed += 1
            out.append(new)
            i += 1
        else:
            out.append(ln)
    return "\n".join(out), i, changed


def main():
    root = sys.argv[1]
    do_fix = "--fix" in sys.argv
    for f in sorted(glob.glob(os.path.join(root, "*.md"))):
        txt, n, c = fix_file(f)
        print(os.path.basename(f), "节数", n, "改动", c)
        if do_fix and c:
            open(f, "w", encoding="utf-8").write(txt)


if __name__ == "__main__":
    main()
