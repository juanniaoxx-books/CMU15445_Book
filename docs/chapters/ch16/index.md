---
title: "第 16 章 查询优化"
---

# 第 16 章　查询优化 {#第16章-查询优化}

<div class="chap-en">Chapter 16 · Query Optimization</div>

<div class="chap-meta"><span>约 3.0 万字</span><span>阅读约 71 分钟</span><span>图 6</span></div>

> 原书章节：第 16 章 Query Optimization（《Database System Concepts》第 7 版）  
> 术语约定：专业术语首次出现时以「中文（English）」标注，其后按附录术语表统一；SQL、伪代码、变量名、系统名保留原文。

!!! abstract "本章导读"
    本章讨论查询优化的两个层次：怎样把表达式改写成等价而更高效的形式，以及怎样在众多候选计划中挑出代价最低的一个。可按五条线索阅读：

    1. **优化的两个层次**：16.1 用例子说明关系代数层的等价变换与物理层的计划选择，给出查询优化器的总体结构。
    2. **等价变换**：16.2 列出一组关系代数等价规则（选择下推、投影下推、连接交换与结合等），并说明启发式优化的做法。
    3. **统计估计**：16.3 讲怎样估计中间结果的大小——选择度、直方图与连接结果的基数估计。
    4. **计划选择**：16.4 讲基于代价的优化，包括连接顺序的动态规划、左深连接树、启发式剪枝，以及把物理算法一并纳入选择。
    5. **物化视图与高级话题**：16.5 讲物化视图的选择与维护；16.6 讨论多层查询、嵌套子查询等高级优化；16.7 小结。

查询优化（query optimization）指的是：对于一个给定查询（尤其是复杂查询），在通常可能存在的众多处理策略中，选出最高效的查询求值计划的过程。我们并不指望用户按便于高效处理的方式来写查询；相反，我们希望系统构造出让查询求值代价最小的计划，这正是查询优化发挥作用之处。

优化的一个方面发生在关系代数层：系统试图找出一个与给定表达式等价、但执行起来更高效的表达式。另一个方面是为查询的处理选择具体的策略，例如选用执行某个运算的算法、选用哪些索引，等等。

好的策略与坏的策略在代价（求值时间）上的差别往往很大，可能相差几个数量级。因此，即使查询只执行一次，系统也值得花相当多的时间为它挑选好的处理策略。

<div class="chapter-map-note">本章篇幅较长，正文已按小节分页，当前页只加载本章开头内容。可按原书顺序阅读，也可直接跳到需要的小节。</div>
<nav class="chapter-parts" aria-label="本章分节阅读">
<div class="chapter-part-pair">
<a class="chapter-part-main" href="161-概述/"><span class="part-no">16.1</span><span class="part-title">概述</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="162-关系表达式的变换/"><span class="part-no">16.2</span><span class="part-title">关系表达式的变换</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="163-表达式结果的统计估计/"><span class="part-no">16.3</span><span class="part-title">表达式结果的统计估计</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="164-求值计划的选择/"><span class="part-no">16.4</span><span class="part-title">求值计划的选择</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="165-物化视图/"><span class="part-no">16.5</span><span class="part-title">物化视图</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="166-查询优化的高级话题/"><span class="part-no">16.6</span><span class="part-title">查询优化的高级话题</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="167-小结/"><span class="part-no">16.7</span><span class="part-title">小结</span><span class="part-kind">正文</span></a>
</div>
</nav>



<script type="application/json" id="book-chapter-anchor-map">{"161-概述":{"page":"161-概述/","anchor":"161-概述"},"162-关系表达式的变换":{"page":"162-关系表达式的变换/","anchor":"162-关系表达式的变换"},"1621-等价规则":{"page":"162-关系表达式的变换/","anchor":"1621-等价规则"},"1622-变换的例子":{"page":"162-关系表达式的变换/","anchor":"1622-变换的例子"},"1623-连接顺序":{"page":"162-关系表达式的变换/","anchor":"1623-连接顺序"},"1624-等价表达式的枚举":{"page":"162-关系表达式的变换/","anchor":"1624-等价表达式的枚举"},"163-表达式结果的统计估计":{"page":"163-表达式结果的统计估计/","anchor":"163-表达式结果的统计估计"},"1631-目录信息":{"page":"163-表达式结果的统计估计/","anchor":"1631-目录信息"},"1632-选择运算结果大小的估计":{"page":"163-表达式结果的统计估计/","anchor":"1632-选择运算结果大小的估计"},"1633-连接结果大小的估计":{"page":"163-表达式结果的统计估计/","anchor":"1633-连接结果大小的估计"},"1634-其他运算结果大小的估计":{"page":"163-表达式结果的统计估计/","anchor":"1634-其他运算结果大小的估计"},"1635-不同值个数的估计":{"page":"163-表达式结果的统计估计/","anchor":"1635-不同值个数的估计"},"164-求值计划的选择":{"page":"164-求值计划的选择/","anchor":"164-求值计划的选择"},"1641-基于代价的连接顺序选择":{"page":"164-求值计划的选择/","anchor":"1641-基于代价的连接顺序选择"},"1642-使用等价规则的基于代价的优化":{"page":"164-求值计划的选择/","anchor":"1642-使用等价规则的基于代价的优化"},"1643-优化中的启发式规则":{"page":"164-求值计划的选择/","anchor":"1643-优化中的启发式规则"},"1644-嵌套子查询的优化":{"page":"164-求值计划的选择/","anchor":"1644-嵌套子查询的优化"},"165-物化视图":{"page":"165-物化视图/","anchor":"165-物化视图"},"1651-视图维护":{"page":"165-物化视图/","anchor":"1651-视图维护"},"1652-增量视图维护":{"page":"165-物化视图/","anchor":"1652-增量视图维护"},"16521-连接运算":{"page":"165-物化视图/","anchor":"16521-连接运算"},"16522-选择与投影运算":{"page":"165-物化视图/","anchor":"16522-选择与投影运算"},"16523-聚集运算":{"page":"165-物化视图/","anchor":"16523-聚集运算"},"16524-其他运算":{"page":"165-物化视图/","anchor":"16524-其他运算"},"16525-表达式的处理":{"page":"165-物化视图/","anchor":"16525-表达式的处理"},"1653-查询优化与物化视图":{"page":"165-物化视图/","anchor":"1653-查询优化与物化视图"},"1654-物化视图与索引的选择":{"page":"165-物化视图/","anchor":"1654-物化视图与索引的选择"},"166-查询优化的高级话题":{"page":"166-查询优化的高级话题/","anchor":"166-查询优化的高级话题"},"1661-top-k-优化":{"page":"166-查询优化的高级话题/","anchor":"1661-top-k-优化"},"1662-连接最小化":{"page":"166-查询优化的高级话题/","anchor":"1662-连接最小化"},"1663-更新操作的优化":{"page":"166-查询优化的高级话题/","anchor":"1663-更新操作的优化"},"1664-多查询优化与共享扫描":{"page":"166-查询优化的高级话题/","anchor":"1664-多查询优化与共享扫描"},"1665-参数化查询优化":{"page":"166-查询优化的高级话题/","anchor":"1665-参数化查询优化"},"1666-自适应查询处理":{"page":"166-查询优化的高级话题/","anchor":"1666-自适应查询处理"},"167-小结":{"page":"167-小结/","anchor":"167-小结"}}</script>
