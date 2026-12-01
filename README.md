# 数据库系统概念 · 中文译注（MkDocs 版）

把全书 26 章的 Markdown（`c1.md` … `c26.md`）编排成一本可以连续阅读、可全文检索的电子书，并通过 GitHub Pages 发布。全书约 **70 万字**、9 卷、**288 幅插图**，附录术语表收录 **900 余条**术语。版式对照 [ospp-zh](https://stx-x.github.io/ospp-zh/)（《操作系统：原理与实践》中文讲义）复刻：封面页、分卷导航、章末目录、字号调节与插图放大。

在线地址（部署后）：<https://wearybird.github.io/dbsc-zh/>

## 预览

| 封面 | 正文 |
| --- | --- |
| ![封面](screenshots/home.jpg) | ![正文](screenshots/chapter.jpg) |

| 完整目录 | 深色模式 |
| --- | --- |
| ![目录](screenshots/contents.jpg) | ![深色模式](screenshots/dark.jpg) |

| 第 18 章 并发控制 | 第 26 章 区块链数据库 |
| --- | --- |
| ![并发控制](screenshots/chapter18.jpg) | ![区块链](screenshots/chapter26.jpg) |

## 目录结构

```
.
├── c1.md … c26.md          # 章节源文件（正文，唯一的内容来源）
├── TRANSLATION_GUIDE.md    # 译文规范（术语、图表、代码、提示块的写法）
├── data/glossary.tsv       # 全书术语表（en / zh / note / chapter）
├── cs-book-kit/            # 可复用套件：把同一流程套到别的书上
├── images/                 # 插图源文件（按章分目录）
├── scripts/build_docs.py   # 生成脚本：章节页 / 目录 / 术语表 / 插图
├── scripts/check_chapters.py  # 结构检查：节号、脚注、插图、锚点
├── docs/                   # MkDocs 源目录（静态文件手写，章节页由脚本生成）
│   ├── index.md            # 封面页
│   ├── chapters/chNN.md    # 章节页（生成）
│   ├── contents.md         # 完整目录（生成）
│   ├── glossary.md         # 术语表（生成）
│   ├── about.md            # 关于本书
│   └── assets/             # 样式、脚本、字体、图标
├── overrides/              # Material 主题覆写（页头、404）
├── mkdocs.yml              # 站点配置
├── requirements.txt        # Python 依赖
└── .github/workflows/deploy.yml   # GitHub Pages 自动部署
```

## 本地预览

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python scripts/build_docs.py      # 由章节源文件生成 docs/ 内容
.venv/bin/mkdocs serve                      # 打开 http://127.0.0.1:8000/dbsc-zh/
```

预览地址带 `/dbsc-zh/` 前缀，是因为 `mkdocs.yml` 里的 `site_url` 指向 GitHub Pages 的项目路径，这样本地预览与线上路径一致。

## 修改内容

1. 直接编辑根目录的 `c1.md`、`images/` 等源文件（只改这些，`docs/chapters/` 是生成物）；
2. 运行 `.venv/bin/python scripts/check_chapters.py` 检查节号、脚注、插图是否配对；
3. 重新运行 `.venv/bin/python scripts/build_docs.py`；
3. 章名、卷名、章节归属在 `scripts/build_docs.py` 顶部的 `CHAPTERS`、`VOLUMES` 中维护；
5. 封面上的卷卡片与统计数字由脚本自动写入 `docs/index.md` 的两个标记区间（VOLUMES:START、STATS:START），不要手动改这两个区间里的内容。

抽取与分片过程产生的临时文件（`work/`，已 gitignore）可以随时删除；需要改某一段时直接改 `cN.md` 即可，不必回到草稿。

新增一章时：把源文件放到根目录，在 `CHAPTERS` 中登记（`num`、`src`、`vol`、`zh`、`en`），并在 `mkdocs.yml` 的 `nav` 与 `extra.booknav` 中补上入口。

## 发布到 GitHub Pages

1. 在 GitHub 新建仓库（示例名 `dbsc-zh`），把本目录推送到 `main` 分支；
2. 修改 `mkdocs.yml` 中的 `site_url` 与 `extra.repo` 为你的仓库地址（现为 `WearyBird/dbsc-zh` 占位）；
3. 仓库 **Settings → Pages → Build and deployment → Source** 选择 **GitHub Actions**；
4. 推送后 `.github/workflows/deploy.yml` 会自动生成内容、构建并发布，地址形如 `https://<用户名>.github.io/dbsc-zh/`。

## 实现要点

- **排版**：正文用宋体、标题用黑体，2em 首行缩进、两端对齐；代码用等宽字体并带语言角标；表格沿用书籍的三线表样式。
- **导航**：页头为「首页 / 目录 / 九卷 / 附录 / GitHub」，与侧栏的卷-章结构对应；右侧为「本页目录」。
- **阅读增强**：右下角 A A A 调节字号（记忆在 localStorage），顶部阅读进度条，点击插图放大，Ctrl/⌘ + K 搜索。
- **搜索**：Material 本地搜索 + jieba 中文分词。

## 说明

译文仅供学习交流，原书版权归 Abraham Silberschatz、Henry F. Korth、S. Sudarshan 与 McGraw-Hill 所有。
