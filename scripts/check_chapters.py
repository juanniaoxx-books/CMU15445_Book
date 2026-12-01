#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""检查各章源文件（cN.md）的结构完整性。

用法：
    python scripts/check_chapters.py            # 检查全书
    python scripts/check_chapters.py 17 18      # 只查指定章

检查项：章标题、本章导读、二级节号唯一且连续、HTML 注释残留、
脚注引用与定义配对、插图文件存在、未使用显式锚点。
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIG_RE = re.compile(r"!\[[^\]]*\]\(([^)\s]+)\)")
FOOT_REF = re.compile(r"\[\^([^\]]+)\]")
FOOT_DEF = re.compile(r"^\[\^([^\]]+)\]:", re.M)
SEC_RE = re.compile(r"^## (\d+)\.(\d+)\s", re.M)


def check(n: int) -> list:
    p = ROOT / ("c%d.md" % n)
    if not p.exists():
        return ["缺少源文件 c%d.md" % n]
    t = p.read_text(encoding="utf-8")
    issues = []
    if not re.match(r"# 第\s*%d\s*章" % n, t):
        issues.append("章标题缺失")
    if "!!! abstract" not in t:
        issues.append("缺本章导读")
    if "<!--" in t:
        issues.append("残留 HTML 注释")
    if re.search(r"\{#[^}]+\}", t):
        issues.append("残留显式锚点 {#...}")

    secs = [(int(a), int(b)) for a, b in SEC_RE.findall(t)]
    dup = {s for s in secs if secs.count(s) > 1}
    if dup:
        issues.append("重复节号 " + ", ".join("%d.%d" % s for s in sorted(dup)))
    for i in range(1, len(secs)):
        if secs[i][0] == secs[i - 1][0] and secs[i][1] != secs[i - 1][1] + 1:
            issues.append("节号跳号 %d.%d → %d.%d" % (secs[i - 1] + secs[i]))

    refs = {m for m in FOOT_REF.findall(t)}
    defs = set(FOOT_DEF.findall(t))
    if refs - defs:
        issues.append("脚注缺定义 " + ", ".join(sorted(refs - defs)))
    if defs - refs:
        issues.append("脚注未被引用 " + ", ".join(sorted(defs - refs)))

    for src in FIG_RE.findall(t):
        if src.startswith(("http://", "https://", "/")):
            continue
        if not (ROOT / src).exists():
            issues.append("缺图 " + src)
    return issues


def main():
    nums = [int(x) for x in sys.argv[1:]] or list(range(1, 27))
    total = 0
    for n in nums:
        issues = check(n)
        total += len(issues)
        print("第 %2d 章  %s" % (n, "通过" if not issues else "；".join(issues)))
    print("\n检查 %d 章，问题 %d 个" % (len(nums), total))
    raise SystemExit(0 if total == 0 else 1)


if __name__ == "__main__":
    main()
