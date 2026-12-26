---
title: "第 15 章 查询处理"
---

# 第 15 章　查询处理 {#第15章-查询处理}

<div class="chap-en">Chapter 15 · Query Processing</div>

<div class="chap-meta"><span>约 3.2 万字</span><span>阅读约 75 分钟</span><span>图 8</span></div>

> 原书章节：第 15 章 Query Processing（《Database System Concepts》第 7 版）  
> 术语约定：专业术语首次出现时以「中文（English）」标注，其后按附录术语表统一；SQL、伪代码、变量名、系统名保留原文。

!!! abstract "本章导读"
    本章讨论数据库系统怎样把一条 SQL 查询变成可执行的计划，并按代价挑选较好的计划。可按五条线索阅读：

    1. **处理的三个阶段**：15.1 讲解析与翻译、优化、求值，以及查询求值计划（算子树）的形态。
    2. **代价怎么算**：15.2 以磁盘访问次数为主，辅以 CPU 与传输代价，给出各算法的代价公式。
    3. **选择与排序**：15.3 比较线性搜索、二分查找与索引扫描；15.4 讲外部排序—归并及其代价。
    4. **连接算法**：15.5 依次讨论嵌套循环连接、块嵌套循环连接、归并连接、散列连接与混合散列连接，并比较适用场景。
    5. **其余运算与整体求值**：15.6 覆盖去重、分组聚集、集合运算与外连接；15.7 讲物化与流水线两种表达式求值方式；15.8 讨论主存中的查询处理；15.9 小结。

查询处理（query processing）指的是从数据库中提取数据所涉及的一系列活动，包括把高层数据库语言中的查询转换为可在文件系统物理层使用的表达式、各种查询优化变换，以及对查询的实际求值。

<div class="chapter-map-note">本章篇幅较长，正文已按小节分页，当前页只加载本章开头内容。可按原书顺序阅读，也可直接跳到需要的小节。</div>
<nav class="chapter-parts" aria-label="本章分节阅读">
<div class="chapter-part-pair">
<a class="chapter-part-main" href="151-概述/"><span class="part-no">15.1</span><span class="part-title">概述</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="152-查询代价的度量/"><span class="part-no">15.2</span><span class="part-title">查询代价的度量</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="153-选择运算/"><span class="part-no">15.3</span><span class="part-title">选择运算</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="154-排序/"><span class="part-no">15.4</span><span class="part-title">排序</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="155-连接运算/"><span class="part-no">15.5</span><span class="part-title">连接运算</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="156-其他运算/"><span class="part-no">15.6</span><span class="part-title">其他运算</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="157-表达式的求值/"><span class="part-no">15.7</span><span class="part-title">表达式的求值</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="158-主存中的查询处理/"><span class="part-no">15.8</span><span class="part-title">主存中的查询处理</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="159-小结/"><span class="part-no">15.9</span><span class="part-title">小结</span><span class="part-kind">正文</span></a>
</div>
</nav>



<script type="application/json" id="book-chapter-anchor-map">{"151-概述":{"page":"151-概述/","anchor":"151-概述"},"152-查询代价的度量":{"page":"152-查询代价的度量/","anchor":"152-查询代价的度量"},"153-选择运算":{"page":"153-选择运算/","anchor":"153-选择运算"},"1531-使用文件扫描和索引的选择":{"page":"153-选择运算/","anchor":"1531-使用文件扫描和索引的选择"},"1532-涉及比较的选择":{"page":"153-选择运算/","anchor":"1532-涉及比较的选择"},"1533-复杂选择的实现":{"page":"153-选择运算/","anchor":"1533-复杂选择的实现"},"154-排序":{"page":"154-排序/","anchor":"154-排序"},"1541-外部排序归并算法":{"page":"154-排序/","anchor":"1541-外部排序归并算法"},"1542-外部排序归并的代价分析":{"page":"154-排序/","anchor":"1542-外部排序归并的代价分析"},"155-连接运算":{"page":"155-连接运算/","anchor":"155-连接运算"},"1551-嵌套循环连接":{"page":"155-连接运算/","anchor":"1551-嵌套循环连接"},"1552-块嵌套循环连接":{"page":"155-连接运算/","anchor":"1552-块嵌套循环连接"},"1553-索引嵌套循环连接":{"page":"155-连接运算/","anchor":"1553-索引嵌套循环连接"},"1554-归并连接":{"page":"155-连接运算/","anchor":"1554-归并连接"},"15541-归并连接算法":{"page":"155-连接运算/","anchor":"15541-归并连接算法"},"15542-代价分析":{"page":"155-连接运算/","anchor":"15542-代价分析"},"15543-混合归并连接":{"page":"155-连接运算/","anchor":"15543-混合归并连接"},"1555-散列连接":{"page":"155-连接运算/","anchor":"1555-散列连接"},"15551-基本思想":{"page":"155-连接运算/","anchor":"15551-基本思想"},"15552-递归分区":{"page":"155-连接运算/","anchor":"15552-递归分区"},"15553-溢出的处理":{"page":"155-连接运算/","anchor":"15553-溢出的处理"},"15554-散列连接的代价":{"page":"155-连接运算/","anchor":"15554-散列连接的代价"},"15555-混合散列连接":{"page":"155-连接运算/","anchor":"15555-混合散列连接"},"1556-复杂连接":{"page":"155-连接运算/","anchor":"1556-复杂连接"},"1557-空间数据上的连接":{"page":"155-连接运算/","anchor":"1557-空间数据上的连接"},"156-其他运算":{"page":"156-其他运算/","anchor":"156-其他运算"},"1561-消除重复":{"page":"156-其他运算/","anchor":"1561-消除重复"},"1562-投影":{"page":"156-其他运算/","anchor":"1562-投影"},"1563-集合运算":{"page":"156-其他运算/","anchor":"1563-集合运算"},"1564-外连接":{"page":"156-其他运算/","anchor":"1564-外连接"},"1565-聚集":{"page":"156-其他运算/","anchor":"1565-聚集"},"157-表达式的求值":{"page":"157-表达式的求值/","anchor":"157-表达式的求值"},"1571-物化":{"page":"157-表达式的求值/","anchor":"1571-物化"},"1572-流水线":{"page":"157-表达式的求值/","anchor":"1572-流水线"},"15721-流水线的实现":{"page":"157-表达式的求值/","anchor":"15721-流水线的实现"},"15722-流水线求值算法":{"page":"157-表达式的求值/","anchor":"15722-流水线求值算法"},"1573-连续流数据的流水线":{"page":"157-表达式的求值/","anchor":"1573-连续流数据的流水线"},"158-主存中的查询处理":{"page":"158-主存中的查询处理/","anchor":"158-主存中的查询处理"},"1581-缓存敏感的算法":{"page":"158-主存中的查询处理/","anchor":"1581-缓存敏感的算法"},"1582-查询编译":{"page":"158-主存中的查询处理/","anchor":"1582-查询编译"},"1583-列式存储":{"page":"158-主存中的查询处理/","anchor":"1583-列式存储"},"159-小结":{"page":"159-小结/","anchor":"159-小结"}}</script>
