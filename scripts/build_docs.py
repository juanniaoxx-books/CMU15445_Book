#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从根目录的章节源文件（c1.md … c24.md）生成 MkDocs 站点源文件。

生成内容
    docs/chapters/chNN.md   章节页：补充章英文名/字数统计、统一插图版式、补全标题锚点
    docs/contents.md        完整目录页（卷 → 章 → 节，两栏）
    docs/glossary.md        术语表（从正文中自动抽取「中文（English）」）
    docs/images/            插图（从 images/ 同步）
并刷新 docs/index.md 中 VOLUMES 与 STATS 标记区间。

用法
    python scripts/build_docs.py
"""

from __future__ import annotations

import html
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
CHAPTERS_DIR = DOCS / "chapters"
IMAGES_SRC = ROOT / "images"
IMAGES_OUT = DOCS / "images"

# ---------------------------------------------------------------------------
# 站点结构：卷 → 章
# ---------------------------------------------------------------------------

VOLUMES = [
    {"no": "第一卷", "zh": "关系模型与 SQL", "en": "Relational Model and SQL"},
    {"no": "第二卷", "zh": "数据库设计", "en": "Database Design"},
    {"no": "第三卷", "zh": "应用与大数据", "en": "Applications and Big Data"},
    {"no": "第四卷", "zh": "数据分析", "en": "Data Analytics"},
    {"no": "第五卷", "zh": "存储与索引", "en": "Storage and Indexing"},
    {"no": "第六卷", "zh": "查询处理", "en": "Query Processing"},
    {"no": "第七卷", "zh": "事务管理", "en": "Transaction Management"},
    {"no": "第八卷", "zh": "并行与分布式", "en": "Parallel and Distributed Databases"},
    {"no": "第九卷", "zh": "高级专题", "en": "Advanced Topics"},
]

CHAPTERS = [
    {"num": 1, "src": "c1.md", "vol": 0, "zh": "引言", "en": "Introduction"},
    {"num": 2, "src": "c2.md", "vol": 0, "zh": "关系模型简介", "en": "Introduction to the Relational Model"},
    {"num": 3, "src": "c3.md", "vol": 0, "zh": "SQL 简介", "en": "Introduction to SQL"},
    {"num": 4, "src": "c4.md", "vol": 0, "zh": "中级 SQL", "en": "Intermediate SQL"},
    {"num": 5, "src": "c5.md", "vol": 0, "zh": "高级 SQL", "en": "Advanced SQL"},
    {"num": 6, "src": "c6.md", "vol": 1, "zh": "使用 E-R 模型的数据库设计", "en": "Database Design Using the E-R Model"},
    {"num": 7, "src": "c7.md", "vol": 1, "zh": "关系数据库设计", "en": "Relational Database Design"},
    {"num": 8, "src": "c8.md", "vol": 2, "zh": "复杂数据类型", "en": "Complex Data Types"},
    {"num": 9, "src": "c9.md", "vol": 2, "zh": "应用开发", "en": "Application Development"},
    {"num": 10, "src": "c10.md", "vol": 2, "zh": "大数据", "en": "Big Data"},
    {"num": 11, "src": "c11.md", "vol": 3, "zh": "数据分析", "en": "Data Analytics"},
    {"num": 12, "src": "c12.md", "vol": 4, "zh": "物理存储系统", "en": "Physical Storage Systems"},
    {"num": 13, "src": "c13.md", "vol": 4, "zh": "数据存储结构", "en": "Data Storage Structures"},
    {"num": 14, "src": "c14.md", "vol": 4, "zh": "索引", "en": "Indexing"},
    {"num": 15, "src": "c15.md", "vol": 5, "zh": "查询处理", "en": "Query Processing"},
    {"num": 16, "src": "c16.md", "vol": 5, "zh": "查询优化", "en": "Query Optimization"},
    {"num": 17, "src": "c17.md", "vol": 6, "zh": "事务", "en": "Transactions"},
    {"num": 18, "src": "c18.md", "vol": 6, "zh": "并发控制", "en": "Concurrency Control"},
    {"num": 19, "src": "c19.md", "vol": 6, "zh": "恢复系统", "en": "Recovery System"},
    {"num": 20, "src": "c20.md", "vol": 7, "zh": "数据库系统体系结构", "en": "Database-System Architectures"},
    {"num": 21, "src": "c21.md", "vol": 7, "zh": "并行与分布式存储", "en": "Parallel and Distributed Storage"},
    {"num": 22, "src": "c22.md", "vol": 7, "zh": "并行与分布式查询处理", "en": "Parallel and Distributed Query Processing"},
    {"num": 23, "src": "c23.md", "vol": 7, "zh": "并行与分布式事务处理", "en": "Parallel and Distributed Transaction Processing"},
    {"num": 24, "src": "c24.md", "vol": 8, "zh": "高级索引技术", "en": "Advanced Indexing Techniques"},
    {"num": 25, "src": "c25.md", "vol": 8, "zh": "高级应用开发", "en": "Advanced Application Development"},
    {"num": 26, "src": "c26.md", "vol": 8, "zh": "区块链数据库", "en": "Blockchain Databases"},
]

H_RE = re.compile(r'^(#{1,6})[ \t]+(.+?)[ \t]*#*[ \t]*$')
ID_RE = re.compile(r'[ \t]*\{#([^}]+)\}[ \t]*$')
FIG_RE = re.compile(r'^(?P<indent>[ ]{0,8})!\[(?P<alt>[^\]]*)\]\((?P<src>[^)\s]+)(?:\s+"[^"]*")?\)[ \t]*$')
CAP_RE = re.compile(r'^(?P<indent>[ ]{0,8})\*(?P<cap>.+?)\*[ \t]*$')
TABLE_RE = re.compile(r'^[ \t]*\|?[\s:|-]*-{3,}[\s:|-]*$')
CAPONLY_RE = re.compile(r'^(?P<indent>[ ]{0,8})\*(?P<cap>图\s*\d+\.\d+[^*\n]*)\*[ \t]*$')
SEC_RE = re.compile(r'^\d+\.\d+')
TERM_RE = re.compile(r'\*\*([^*\n]{1,24})\*\*（([A-Za-z][^）\n]{0,80})）')
LINK_RE = re.compile(r'\((?:/|\.\./)*(?:Book_Chinese/)?(c\d+)\.md(#[^)\s]*)?\)')


def rewrite_links(text):
    def repl(m):
        num = int(m.group(1)[1:])
        return "(%s%s)" % ("ch%02d.md" % num, m.group(2) or "")

    return LINK_RE.sub(repl, text)

FENCE = chr(96) * 3


def chapter_slug(ch):
    return "ch%02d" % ch["num"]


def make_slug(text):
    t = text.lower().strip()
    t = re.sub(r'\s+', '-', t)
    t = re.sub(r'[^\w\-]', '', t)
    t = re.sub(r'-{2,}', '-', t).strip('-')
    return t or 'section'


def cjk_count(text):
    return len(re.findall(r'[\u4e00-\u9fff]', text))


def fmt_words(n):
    if n >= 10000:
        return "约 %.1f 万字" % (n / 10000)
    return "约 %d 字" % n


def transform_chapter(ch):
    """返回 (markdown 文本, 节列表, 统计信息)。"""
    src = ROOT / ch["src"]
    lines = src.read_text(encoding="utf-8").splitlines()
    # 章首「原书章节 / 术语约定」两行之间加硬换行，避免合并成一段
    for k in range(len(lines) - 1):
        if lines[k].startswith("> 原书章节") and lines[k + 1].startswith("> 术语约定"):
            lines[k] = lines[k] + "  "

    body = "\n".join(lines)
    stats = {
        "cjk": cjk_count(body),
        "figures": len(re.findall(r'!\[[^\]]*\]\([^)]+\)', body)),
        "tables": sum(1 for ln in lines if "|" in ln and TABLE_RE.match(ln)),
    }

    out = []
    sections = []
    used = {}
    in_fence = False

    def unique(slug):
        if slug not in used:
            used[slug] = 1
            return slug
        used[slug] += 1
        return "%s-%d" % (slug, used[slug])

    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if stripped.startswith(FENCE) or stripped.startswith("~~~"):
            in_fence = not in_fence
            out.append(line)
            i += 1
            continue

        if not in_fence:
            m = FIG_RE.match(line)
            if m:
                j = i + 1
                while j < len(lines) and not lines[j].strip():
                    j += 1
                cap = None
                cap_line = None
                if j < len(lines):
                    cm = CAP_RE.match(lines[j])
                    if cm:
                        cap = cm.group("cap").strip()
                        cap_line = j
                raw_src = m.group("src")
                if raw_src.startswith(("http://", "https://", "/")):
                    src_path = raw_src
                else:
                    # 章节页 URL 为 /chapters/chNN/，图片位于 /images/
                    src_path = "../../" + raw_src
                indent = m.group("indent") or ""
                alt = html.escape(m.group("alt"), quote=True)
                out.append(indent + '<figure class="book-figure">')
                out.append(indent + '  <img class="zoomable" src="%s" alt="%s" loading="lazy" decoding="async">' % (src_path, alt))
                if cap:
                    out.append(indent + '  <figcaption>%s</figcaption>' % html.escape(cap))
                out.append(indent + "</figure>")
                i = (cap_line + 1) if cap_line is not None else i + 1
                continue

            cm = CAPONLY_RE.match(line)
            if cm:
                indent = cm.group("indent") or ""
                out.append(indent + '<p class="book-caption">%s</p>' % html.escape(cm.group("cap").strip()))
                i += 1
                continue

            hm = H_RE.match(line)
            if hm:
                level = len(hm.group(1))
                text = hm.group(2).strip()
                explicit = ID_RE.search(text)
                if explicit:
                    anchor = explicit.group(1)
                    text = ID_RE.sub("", text).strip()
                else:
                    anchor = unique(make_slug(text))
                if level == 1:
                    mm = re.match(r'^第\s*(\d+)\s*章\s*(.*)$', text)
                    if mm:
                        text = "第 %s 章　%s" % (mm.group(1), mm.group(2).strip())
                    out.append("# %s {#%s}" % (text, anchor))
                    out.append("")
                    out.append('<div class="chap-en">Chapter %s · %s</div>' % (ch["num"], html.escape(ch["en"])))
                    out.append("")
                    parts = ["图 %d" % stats["figures"]] if stats["figures"] else []
                    if stats["tables"]:
                        parts.append("表 %d" % stats["tables"])
                    metrics = " · ".join(parts) if parts else "无图表"
                    out.append(
                        '<div class="chap-meta"><span>%s</span><span>阅读约 %d 分钟</span>'
                        "<span>%s</span></div>"
                        % (fmt_words(stats["cjk"]), max(1, round(stats["cjk"] / 430)), metrics)
                    )
                    i += 1
                    continue
                if level in (2, 3):
                    sections.append({"level": level, "text": text, "anchor": anchor})
                out.append("%s %s {#%s}" % ("#" * level, text, anchor))
                i += 1
                continue

        out.append(line)
        i += 1

    return rewrite_links("\n".join(out)), sections, stats


def write_chapters():
    CHAPTERS_DIR.mkdir(parents=True, exist_ok=True)
    info = {}
    for ch in CHAPTERS:
        md, sections, stats = transform_chapter(ch)
        path = CHAPTERS_DIR / (chapter_slug(ch) + ".md")
        path.write_text(md + "\n", encoding="utf-8")
        info[ch["num"]] = {"sections": sections, "stats": stats}
    return info


def build_volume_cards():
    cards = []
    for vi, vol in enumerate(VOLUMES):
        chapters = [c for c in CHAPTERS if c["vol"] == vi]
        if not chapters:
            continue
        items = "<br>".join("第 %d 章　%s" % (c["num"], html.escape(c["zh"])) for c in chapters)
        cards.append(
            '<a class="vol-card" href="chapters/%s/">'
            '<div class="vol-no">%s</div>'
            '<div class="vol-title">%s</div>'
            '<div class="vol-en">%s</div>'
            '<div class="vol-chap">%s</div>'
            "</a>" % (chapter_slug(chapters[0]), vol["no"], html.escape(vol["zh"]), html.escape(vol["en"]), items)
        )
    return "\n".join(cards)


def build_stats(info):
    total_cjk = sum(v["stats"]["cjk"] for v in info.values())
    figs = sum(v["stats"]["figures"] for v in info.values())
    tables = sum(v["stats"]["tables"] for v in info.values())
    secs = sum(1 for v in info.values() for s in v["sections"] if s["level"] == 2 and SEC_RE.match(s["text"]))
    return (
        "<span><b>%d</b> 章</span><span><b>%d</b> 节</span><span><b>%.1f</b> 万字</span>"
        "<span><b>%d</b> 幅插图</span><span><b>%d</b> 张表格</span>"
        % (len(CHAPTERS), secs, total_cjk / 10000, figs, tables)
    )


def update_region(text, start, end, payload):
    if start not in text or end not in text:
        return text
    pre, rest = text.split(start, 1)
    _, post = rest.split(end, 1)
    return pre + start + "\n" + payload + "\n" + end + post


def update_index(info):
    path = DOCS / "index.md"
    if not path.exists():
        return
    text = path.read_text(encoding="utf-8")
    text = update_region(text, "<!-- VOLUMES:START -->", "<!-- VOLUMES:END -->", build_volume_cards())
    text = update_region(text, "<!-- STATS:START -->", "<!-- STATS:END -->", build_stats(info))
    path.write_text(text, encoding="utf-8")


def build_contents(info):
    prefix = "../"
    chunks = [
        "---",
        "title: 完整目录",
        "hide:",
        "  - toc",
        "---",
        "",
        "# 完整目录",
        "",
        '<p class="page-lead">全书 %d 章、%d 卷。点击章名进入正文，点击节名直达该节。</p>'
        % (len(CHAPTERS), len(VOLUMES)),
        "",
    ]
    for vi, vol in enumerate(VOLUMES):
        chapters = [c for c in CHAPTERS if c["vol"] == vi]
        if not chapters:
            continue
        chunks.append('<div class="toc-vol">')
        chunks.append('<h2 id="vol-%d">%s　%s</h2>' % (vi + 1, vol["no"], html.escape(vol["zh"])))
        chunks.append('<p class="toc-vol-en">Volume %d · %s</p>' % (vi + 1, html.escape(vol["en"])))
        for ch in chapters:
            slug = chapter_slug(ch)
            chunks.append(
                '<a class="toc-ch" href="%schapters/%s/">'
                '<span class="toc-ch-no">第 %d 章</span>'
                '<span class="toc-ch-title">%s</span>'
                '<span class="toc-ch-en">%s</span>'
                "</a>" % (prefix, slug, ch["num"], html.escape(ch["zh"]), html.escape(ch["en"]))
            )
            secs = [s for s in info[ch["num"]]["sections"] if s["level"] == 2 and SEC_RE.match(s["text"])]
            if secs:
                chunks.append('<div class="toc-secs">')
                for s in secs:
                    chunks.append('<a href="%schapters/%s/#%s">%s</a>' % (prefix, slug, s["anchor"], html.escape(s["text"])))
                chunks.append("</div>")
        chunks.append("</div>")
    return "\n".join(chunks)


def build_glossary():
    """由 data/glossary.tsv 生成附录术语表：按卷分组、英文排序。"""
    src = ROOT / "data" / "glossary.tsv"
    rows = []
    if src.exists():
        for line in src.read_text(encoding="utf-8").splitlines()[1:]:
            cells = line.split("\t")
            if len(cells) < 4:
                continue
            en, zh, note, ch = cells[0].strip(), cells[1].strip(), cells[2].strip(), cells[3].strip()
            try:
                ch_num = int(ch)
            except ValueError:
                ch_num = 0
            rows.append((en, zh, note, ch_num))

    chapter_vol = {c["num"]: c["vol"] for c in CHAPTERS}
    groups = {}
    for en, zh, note, ch_num in rows:
        vol = chapter_vol.get(ch_num, 0)
        groups.setdefault(vol, []).append((en, zh, note, ch_num))

    blocks = [
        "---",
        "title: 术语表",
        "hide:",
        "  - toc",
        "---",
        "",
        "# 术语表",
        "",
        '<p class="page-lead">全书术语按卷汇集，卷内按英文条目排序；「章」列为该词首次出现的章节，'
        "说明中的「—」表示该词条来自正文标注、暂未单独释义。</p>",
        "",
    ]
    for vi, vol in enumerate(VOLUMES):
        entries = groups.get(vi)
        if not entries:
            continue
        blocks.append('<h2 id="g-vol-%d">%s　%s</h2>' % (vi + 1, vol["no"], html.escape(vol["zh"])))
        blocks.append("")
        blocks.append("| English | 中文 | 说明 | 章 |")
        blocks.append("|---|---|---|---|")
        for en, zh, note, ch_num in sorted(entries, key=lambda r: r[0].lower()):
            blocks.append(
                "| %s | %s | %s | %s |"
                % (
                    html.escape(en).replace("|", "\\|"),
                    html.escape(zh).replace("|", "\\|"),
                    (html.escape(note) if note else "—").replace("|", "\\|"),
                    ch_num or "—",
                )
            )
        blocks.append("")
    return "\n".join(blocks)


def sync_images():
    if not IMAGES_SRC.exists():
        return
    if IMAGES_OUT.exists():
        shutil.rmtree(IMAGES_OUT)
    shutil.copytree(IMAGES_SRC, IMAGES_OUT)


def main():
    info = write_chapters()
    (DOCS / "contents.md").write_text(build_contents(info) + "\n", encoding="utf-8")
    (DOCS / "glossary.md").write_text(build_glossary() + "\n", encoding="utf-8")
    update_index(info)
    sync_images()
    print("已生成 %d 个章节页、目录页、术语表，并同步插图。" % len(CHAPTERS))
    for ch in CHAPTERS:
        s = info[ch["num"]]
        print("  第 %2d 章  %6d 字  图 %2d  表 %2d" % (ch["num"], s["stats"]["cjk"], s["stats"]["figures"], s["stats"]["tables"]))


if __name__ == "__main__":
    main()
    from split_sections import split_long_chapters
    split_long_chapters()
