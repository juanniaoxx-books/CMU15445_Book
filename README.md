# 数据库系统概念

**Database System Concepts**

中文译注 · Abraham Silberschatz、Henry F. Korth、S. Sudarshan · McGraw-Hill, 2020 · 第七版

[书库首页](https://juanniaoxx.github.io/CS-Books-Chinese/) · [开始阅读](https://juanniaoxx-books.github.io/CMU15445_Book/) · [完整目录](https://juanniaoxx-books.github.io/CMU15445_Book/contents/) · [术语表](https://juanniaoxx-books.github.io/CMU15445_Book/glossary/) · [GitHub 源码](https://github.com/juanniaoxx-books/CMU15445_Book)

> 关系模型、SQL、存储索引、查询优化与事务，数据库课程与内核入门。

## 导读

Silberschatz 等的《数据库系统概念》是数据库课程的经典教材。它从关系模型与 SQL 出发，讲数据库设计（E-R、函数依赖与范式）、应用开发与大数据、物理存储与索引、查询处理与优化、事务与并发控制、恢复系统，再到并行/分布式数据库、高级索引与区块链数据库等专题。

这本书的强项是「从使用者到实现者」的连续视角：先学会用 SQL 描述问题，再理解优化器、存储引擎和事务管理器如何把它执行出来。26 章编为 9 卷，适合课程学习，也适合作为数据库内核的入门地图。

**适合读者**：计算机专业学生、数据库课程学习者；想理解数据库内核的后端工程师；准备数据库方向面试的读者。

**阅读建议**

- 第 1–5 章 SQL 与关系模型，第 6–7 章数据库设计。
- 第 12–16 章存储、索引、查询处理与优化，第 17–19 章事务、并发与恢复。
- 第 20–26 章并行/分布式与高级专题；术语表适合反查中英文对照。

## 内容概览

第 1–26 章正文全译（9 卷）。

| 卷 | 主题 | 范围 | 篇数 |
| --- | --- | --- | --- |
| 第一卷 | 关系模型与 SQL | 第 1–5 章 | 5 |
| 第二卷 | 数据库设计 | 第 6–7 章 | 2 |
| 第三卷 | 应用与大数据 | 第 8–10 章 | 3 |
| 第四卷 | 数据分析 | 第 11 章 | 1 |
| 第五卷 | 存储与索引 | 第 12–14 章 | 3 |
| 第六卷 | 查询处理 | 第 15–16 章 | 2 |
| 第七卷 | 事务管理 | 第 17–19 章 | 3 |
| 第八卷 | 并行与分布式 | 第 20–23 章 | 4 |
| 第九卷 | 高级专题 | 第 24–26 章 | 3 |

<details>
<summary>展开完整章目（26 篇）</summary>

**第一卷　关系模型与 SQL**

- 第 1 章　引言
- 第 2 章　关系模型简介
- 第 3 章　SQL 简介
- 第 4 章　中级 SQL
- 第 5 章　高级 SQL

**第二卷　数据库设计**

- 第 6 章　使用 E-R 模型的数据库设计
- 第 7 章　关系数据库设计

**第三卷　应用与大数据**

- 第 8 章　复杂数据类型
- 第 9 章　应用开发
- 第 10 章　大数据

**第四卷　数据分析**

- 第 11 章　数据分析

**第五卷　存储与索引**

- 第 12 章　物理存储系统
- 第 13 章　数据存储结构
- 第 14 章　索引

**第六卷　查询处理**

- 第 15 章　查询处理
- 第 16 章　查询优化

**第七卷　事务管理**

- 第 17 章　事务
- 第 18 章　并发控制
- 第 19 章　恢复系统

**第八卷　并行与分布式**

- 第 20 章　数据库系统体系结构
- 第 21 章　并行与分布式存储
- 第 22 章　并行与分布式查询处理
- 第 23 章　并行与分布式事务处理

**第九卷　高级专题**

- 第 24 章　高级索引技术
- 第 25 章　高级应用开发
- 第 26 章　区块链数据库

</details>

## 译本特色

- 26 章、9 卷，从关系模型与 SQL 到事务、分布式与区块链数据库。
- 288 幅插图、42 张表，图表编号沿用原书。
- 术语首次出现写作「中文（English）」，书末[术语表](https://juanniaoxx-books.github.io/CMU15445_Book/glossary/)收录 919 条。
- 全文可检索，支持浅色/深色模式、字号调节与阅读进度；插图可点击放大；代码块可一键复制。

## 书库导航

同一书架上的全部书目：

| 分类 | 书目 |
| --- | --- |
| 系统与底层 | [操作系统：三个简单部分](https://juanniaoxx-books.github.io/OSTEP_Chinese/) · [UNIX 环境高级编程](https://juanniaoxx-books.github.io/APUN-Chinese/) · [Linux/UNIX 系统编程接口](https://juanniaoxx-books.github.io/Linux-UNIX-/) · [深入理解计算机系统](https://juanniaoxx-books.github.io/CSAPP-Chinese/) · [计算机程序的构造和解释](https://juanniaoxx-books.github.io/SICP-Chinese/) |
| C++ 语言与工程 | [C++ Primer 第 5 版](https://juanniaoxx-books.github.io/C-Primer_Chinese/) · [Effective C++ 双卷中文译注](https://juanniaoxx-books.github.io/Effective-morden-C-Chinese-Version/) · [C++ 模板：完整指南](https://juanniaoxx-books.github.io/Cpp_Templates-Chinese-Version/) · [C++ 并发编程实战](https://juanniaoxx-books.github.io/C-Concurrency-in-Action-Chinese-Version/) · [STL源码剖析](https://juanniaoxx-books.github.io/STL-/) |
| 数据、网络与算法 | **数据库系统概念** · [数据密集型应用系统设计](https://juanniaoxx-books.github.io/DDIA-Chinese/) · [算法导论](https://juanniaoxx-books.github.io/CLRS-Chinese/) · [深入浅出 SQL](https://juanniaoxx-books.github.io/Head-First-SQL-Chinese/) · [计算机网络：自顶向下方法](https://juanniaoxx-books.github.io/ComputerNetwork_Top_to_Down_Chinese/) · [破解编程面试：189 道编程题与解答](https://juanniaoxx-books.github.io/CTCI-Chinese-Version/) |
| 数学基础 | [具体数学](https://juanniaoxx-books.github.io/Concrete-Mathematics-Chinese/) |

## 版权说明

本书译文仅供学习交流。原书版权归 Abraham Silberschatz、Henry F. Korth、S. Sudarshan 与 McGraw-Hill, 2020 所有，请勿用于商业用途。
