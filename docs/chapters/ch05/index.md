---
title: "第 5 章 高级 SQL"
---

# 第 5 章　高级 SQL {#第5章-高级-sql}

<div class="chap-en">Chapter 5 · Advanced SQL</div>

<div class="chap-meta"><span>约 2.8 万字</span><span>阅读约 64 分钟</span><span>图 5 · 表 4</span></div>

> 原书章节：第 5 章 Advanced SQL（《Database System Concepts》第 7 版）  
> 术语约定：专业术语首次出现时以「中文（English）」标注，其后按附录术语表统一；SQL、伪代码、变量名、系统名保留原文。

!!! abstract "本章导读"
    本章从「程序如何访问数据库」讲到 SQL 的高级特性，可按五条线索阅读：

    1. **怎样从通用语言里访问数据库**：5.1 讲 JDBC、Python 数据库 API、ODBC 与嵌入式 SQL，并覆盖连接、提交语句、异常处理、结果集、预备语句、可调用语句与元数据等细节。
    2. **怎样把过程逻辑放进数据库**：5.2 讲 SQL 函数与过程的声明与调用、过程语言的构造（变量、循环、条件、异常），以及用外部语言（Java、C 等）编写例程。
    3. **怎样让数据库自动响应事件**：5.3 讲触发器的动机、语法（before/after、行级/语句级）、典型应用，以及滥用触发器的代价。
    4. **怎样写递归查询**：5.4 先用迭代求传递闭包，再给出 SQL 的 `recursive` 视图写法。
    5. **怎样做高级聚集**：5.5 覆盖排名（rank、dense_rank、row_number）、窗口（windowing）、透视（pivot）以及 rollup 与 cube。

第 3 章和第 4 章详细讨论了 SQL 的基本结构。本章首先讨论如何从通用编程语言访问 SQL，这对于构建用数据库管理数据的应用至关重要；然后介绍 SQL 的一些高级特性，先从过程化代码在数据库内的执行讲起：既可以扩展 SQL 语言以支持过程化动作，也可以让用过程语言定义的函数在数据库内执行。接着介绍触发器，它用于规定在某些事件发生时自动执行的动作，例如对指定关系中的元组做插入、删除或更新。最后讨论 SQL 支持的递归查询与高级聚集特性。

<div class="chapter-map-note">本章篇幅较长，正文已按小节分页，当前页只加载本章开头内容。可按原书顺序阅读，也可直接跳到需要的小节。</div>
<nav class="chapter-parts" aria-label="本章分节阅读">
<div class="chapter-part-pair">
<a class="chapter-part-main" href="51-从编程语言访问-sql/"><span class="part-no">5.1</span><span class="part-title">从编程语言访问 SQL</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="52-函数与过程/"><span class="part-no">5.2</span><span class="part-title">函数与过程</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="53-触发器/"><span class="part-no">5.3</span><span class="part-title">触发器</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="54-递归查询/"><span class="part-no">5.4</span><span class="part-title">递归查询</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="55-高级聚集特性/"><span class="part-no">5.5</span><span class="part-title">高级聚集特性</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="56-小结/"><span class="part-no">5.6</span><span class="part-title">小结</span><span class="part-kind">正文</span></a>
</div>
</nav>



<script type="application/json" id="book-chapter-anchor-map">{"51-从编程语言访问-sql":{"page":"51-从编程语言访问-sql/","anchor":"51-从编程语言访问-sql"},"511-jdbc":{"page":"51-从编程语言访问-sql/","anchor":"511-jdbc"},"5111-连接数据库":{"page":"51-从编程语言访问-sql/","anchor":"5111-连接数据库"},"5112-向数据库系统发送-sql-语句":{"page":"51-从编程语言访问-sql/","anchor":"5112-向数据库系统发送-sql-语句"},"5113-异常与资源管理":{"page":"51-从编程语言访问-sql/","anchor":"5113-异常与资源管理"},"5114-获取查询结果":{"page":"51-从编程语言访问-sql/","anchor":"5114-获取查询结果"},"5115-预备语句":{"page":"51-从编程语言访问-sql/","anchor":"5115-预备语句"},"5116-可调用语句":{"page":"51-从编程语言访问-sql/","anchor":"5116-可调用语句"},"5117-元数据特性":{"page":"51-从编程语言访问-sql/","anchor":"5117-元数据特性"},"5118-其他特性":{"page":"51-从编程语言访问-sql/","anchor":"5118-其他特性"},"512-从-python-访问数据库":{"page":"51-从编程语言访问-sql/","anchor":"512-从-python-访问数据库"},"513-odbc":{"page":"51-从编程语言访问-sql/","anchor":"513-odbc"},"514-嵌入式-sql":{"page":"51-从编程语言访问-sql/","anchor":"514-嵌入式-sql"},"52-函数与过程":{"page":"52-函数与过程/","anchor":"52-函数与过程"},"521-声明与调用-sql-函数和过程":{"page":"52-函数与过程/","anchor":"521-声明与调用-sql-函数和过程"},"522-过程与函数的语言构造":{"page":"52-函数与过程/","anchor":"522-过程与函数的语言构造"},"523-外部语言例程":{"page":"52-函数与过程/","anchor":"523-外部语言例程"},"53-触发器":{"page":"53-触发器/","anchor":"53-触发器"},"531-触发器的必要性":{"page":"53-触发器/","anchor":"531-触发器的必要性"},"532-sql-中的触发器":{"page":"53-触发器/","anchor":"532-sql-中的触发器"},"533-何时不宜使用触发器":{"page":"53-触发器/","anchor":"533-何时不宜使用触发器"},"54-递归查询":{"page":"54-递归查询/","anchor":"54-递归查询"},"541-使用迭代的传递闭包":{"page":"54-递归查询/","anchor":"541-使用迭代的传递闭包"},"542-sql-中的递归":{"page":"54-递归查询/","anchor":"542-sql-中的递归"},"55-高级聚集特性":{"page":"55-高级聚集特性/","anchor":"55-高级聚集特性"},"551-排名":{"page":"55-高级聚集特性/","anchor":"551-排名"},"552-窗口":{"page":"55-高级聚集特性/","anchor":"552-窗口"},"553-透视":{"page":"55-高级聚集特性/","anchor":"553-透视"},"554-rollup-与-cube":{"page":"55-高级聚集特性/","anchor":"554-rollup-与-cube"},"56-小结":{"page":"56-小结/","anchor":"56-小结"}}</script>
