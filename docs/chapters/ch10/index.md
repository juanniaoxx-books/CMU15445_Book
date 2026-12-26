---
title: "第 10 章 大数据"
---

# 第 10 章　大数据 {#第10章-大数据}

<div class="chap-en">Chapter 10 · Big Data</div>

<div class="chap-meta"><span>约 3.3 万字</span><span>阅读约 77 分钟</span><span>图 5</span></div>

> 原书章节：第 10 章 Big Data（《Database System Concepts》第 7 版）  
> 术语约定：专业术语首次出现时以「中文（English）」标注，其后按附录术语表统一；SQL、伪代码、变量名、系统名保留原文。

!!! abstract "本章导读"
    本章讨论传统关系数据库之外的大规模数据管理技术，可按五条线索阅读：

    1. **大数据的由来**：10.1 说明 Web 与传感器带来的数据量、数据形态与产生速度的变化，以及单机关系数据库在处理这类数据时的局限。
    2. **存储系统**：10.2 讲分布式文件系统（HDFS）、键值存储、文档存储、列族存储与图存储的特点，以及分片、副本与一致性上的取舍。
    3. **MapReduce 范式**：10.3 用词频统计等例子说明 map、shuffle、reduce 三个阶段的执行过程，以及 Hadoop 中的实现、并行与容错。
    4. **超越 MapReduce**：10.4 讨论把连接、分组等代数运算放进大数据系统，以及 Spark 等基于内存与数据流的引擎。
    5. **流数据与图数据**：10.5 讲流处理、窗口与发布-订阅；10.6 讲属性图模型与图数据库；10.7 小结。

关系数据库的传统应用建立在结构化数据之上，处理的是来自单一企业的数据。现代数据管理应用常常要处理未必是关系形式的数据；而且，这类应用还要处理远超单个企业所能产生的数据量。本章研究管理这类数据（通常称为大数据，Big Data）的技术。

<div class="chapter-map-note">本章篇幅较长，正文已按小节分页，当前页只加载本章开头内容。可按原书顺序阅读，也可直接跳到需要的小节。</div>
<nav class="chapter-parts" aria-label="本章分节阅读">
<div class="chapter-part-pair">
<a class="chapter-part-main" href="101-动机/"><span class="part-no">10.1</span><span class="part-title">动机</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="102-大数据存储系统/"><span class="part-no">10.2</span><span class="part-title">大数据存储系统</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="103-mapreduce-范式/"><span class="part-no">10.3</span><span class="part-title">MapReduce 范式</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="104-超越-mapreduce代数运算/"><span class="part-no">10.4</span><span class="part-title">超越 MapReduce：代数运算</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="105-流数据/"><span class="part-no">10.5</span><span class="part-title">流数据</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="106-图数据库/"><span class="part-no">10.6</span><span class="part-title">图数据库</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="107-小结/"><span class="part-no">10.7</span><span class="part-title">小结</span><span class="part-kind">正文</span></a>
</div>
</nav>



<script type="application/json" id="book-chapter-anchor-map">{"101-动机":{"page":"101-动机/","anchor":"101-动机"},"1011-大数据的来源与用途":{"page":"101-动机/","anchor":"1011-大数据的来源与用途"},"1012-查询大数据":{"page":"101-动机/","anchor":"1012-查询大数据"},"102-大数据存储系统":{"page":"102-大数据存储系统/","anchor":"102-大数据存储系统"},"1021-分布式文件系统":{"page":"102-大数据存储系统/","anchor":"1021-分布式文件系统"},"1022-分片":{"page":"102-大数据存储系统/","anchor":"1022-分片"},"1023-键值存储系统":{"page":"102-大数据存储系统/","anchor":"1023-键值存储系统"},"1024-并行与分布式数据库":{"page":"102-大数据存储系统/","anchor":"1024-并行与分布式数据库"},"1025-副本与一致性":{"page":"102-大数据存储系统/","anchor":"1025-副本与一致性"},"103-mapreduce-范式":{"page":"103-mapreduce-范式/","anchor":"103-mapreduce-范式"},"1031-为什么使用-mapreduce":{"page":"103-mapreduce-范式/","anchor":"1031-为什么使用-mapreduce"},"1032-mapreduce-示例一词频统计":{"page":"103-mapreduce-范式/","anchor":"1032-mapreduce-示例一词频统计"},"1033-mapreduce-示例二日志处理":{"page":"103-mapreduce-范式/","anchor":"1033-mapreduce-示例二日志处理"},"1034-mapreduce-任务的并行处理":{"page":"103-mapreduce-范式/","anchor":"1034-mapreduce-任务的并行处理"},"1035-hadoop-中的-mapreduce":{"page":"103-mapreduce-范式/","anchor":"1035-hadoop-中的-mapreduce"},"1036-mapreduce-上的-sql":{"page":"103-mapreduce-范式/","anchor":"1036-mapreduce-上的-sql"},"104-超越-mapreduce代数运算":{"page":"104-超越-mapreduce代数运算/","anchor":"104-超越-mapreduce代数运算"},"1041-代数运算的动因":{"page":"104-超越-mapreduce代数运算/","anchor":"1041-代数运算的动因"},"1042-spark-中的代数运算":{"page":"104-超越-mapreduce代数运算/","anchor":"1042-spark-中的代数运算"},"105-流数据":{"page":"105-流数据/","anchor":"105-流数据"},"1051-流数据的应用":{"page":"105-流数据/","anchor":"1051-流数据的应用"},"1052-查询流数据":{"page":"105-流数据/","anchor":"1052-查询流数据"},"10521-流数据对-sql-的扩展":{"page":"105-流数据/","anchor":"10521-流数据对-sql-的扩展"},"1053-流上的代数运算":{"page":"105-流数据/","anchor":"1053-流上的代数运算"},"106-图数据库":{"page":"106-图数据库/","anchor":"106-图数据库"},"107-小结":{"page":"107-小结/","anchor":"107-小结"}}</script>
