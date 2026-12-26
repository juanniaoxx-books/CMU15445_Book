---
title: "第 22 章 并行与分布式查询处理"
---

# 第 22 章　并行与分布式查询处理 {#第22章-并行与分布式查询处理}

<div class="chap-en">Chapter 22 · Parallel and Distributed Query Processing</div>

<div class="chap-meta"><span>约 3.9 万字</span><span>阅读约 90 分钟</span><span>图 8</span></div>

> 原书章节：第 22 章 Parallel and Distributed Query Processing（《Database System Concepts》第 7 版）  
> 术语约定：专业术语首次出现时以「中文（English）」标注，其后按附录术语表统一；SQL、伪代码、变量名、系统名保留原文。

!!! abstract "本章导读"
    本章讨论怎样把查询拆到多个节点上并行执行。可按五条线索阅读：

    1. **总览**：22.1 说明并行的三种来源（数据、流水线、独立查询）与代价的度量。
    2. **并行排序与连接**：22.2 讲范围分区排序与并行外部排序；22.3 讲分区连接、分片—复制连接及其代价；22.4 讲其他关系运算的并行化与 MapReduce。
    3. **计划求值**：22.5 讲交换运算符、流水线与阻塞边，以及并行计划的空间划分。
    4. **共享内存与优化**：22.6 讲共享内存结构下的查询处理；22.7 讨论并行执行计划的代价估计与选择。
    5. **流数据与分布式查询**：22.8 讲流数据的并行处理与路由；22.9 讲分布式查询处理（半连接、查询分解）；22.10 小结。

本章讨论并行数据库系统中的查询处理算法。我们假定查询是只读的，重点放在决策支持系统中的查询处理：这类系统需要在极大量的数据上执行查询，把查询并行地分布到多个节点上，对于在可接受的响应时间内完成查询至关重要。

本章前半部分关注关系查询处理；后半部分考察流数据与分布式查询处理。

<div class="chapter-map-note">本章篇幅较长，正文已按小节分页，当前页只加载本章开头内容。可按原书顺序阅读，也可直接跳到需要的小节。</div>
<nav class="chapter-parts" aria-label="本章分节阅读">
<div class="chapter-part-pair">
<a class="chapter-part-main" href="221-概述/"><span class="part-no">22.1</span><span class="part-title">概述</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="222-并行排序/"><span class="part-no">22.2</span><span class="part-title">并行排序</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="223-并行连接/"><span class="part-no">22.3</span><span class="part-title">并行连接</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="224-其他运算/"><span class="part-no">22.4</span><span class="part-title">其他运算</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="225-查询计划的并行求值/"><span class="part-no">22.5</span><span class="part-title">查询计划的并行求值</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="226-共享内存体系结构上的查询处理/"><span class="part-no">22.6</span><span class="part-title">共享内存体系结构上的查询处理</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="227-并行执行的查询优化/"><span class="part-no">22.7</span><span class="part-title">并行执行的查询优化</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="228-流数据的并行处理/"><span class="part-no">22.8</span><span class="part-title">流数据的并行处理</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="229-分布式查询处理/"><span class="part-no">22.9</span><span class="part-title">分布式查询处理</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="2210-小结/"><span class="part-no">22.10</span><span class="part-title">小结</span><span class="part-kind">正文</span></a>
</div>
</nav>



<script type="application/json" id="book-chapter-anchor-map">{"221-概述":{"page":"221-概述/","anchor":"221-概述"},"222-并行排序":{"page":"222-并行排序/","anchor":"222-并行排序"},"2221-范围分区排序":{"page":"222-并行排序/","anchor":"2221-范围分区排序"},"2222-并行外部排序归并":{"page":"222-并行排序/","anchor":"2222-并行外部排序归并"},"223-并行连接":{"page":"223-并行连接/","anchor":"223-并行连接"},"2231-分区连接":{"page":"223-并行连接/","anchor":"2231-分区连接"},"2232-分片复制连接":{"page":"223-并行连接/","anchor":"2232-分片复制连接"},"2233-并行连接中的偏斜处理":{"page":"223-并行连接/","anchor":"2233-并行连接中的偏斜处理"},"224-其他运算":{"page":"224-其他运算/","anchor":"224-其他运算"},"2241-其他关系运算":{"page":"224-其他运算/","anchor":"2241-其他关系运算"},"2242-map-与-reduce-运算":{"page":"224-其他运算/","anchor":"2242-map-与-reduce-运算"},"225-查询计划的并行求值":{"page":"225-查询计划的并行求值/","anchor":"225-查询计划的并行求值"},"2251-运算间并行":{"page":"225-查询计划的并行求值/","anchor":"2251-运算间并行"},"22511-流水线并行":{"page":"225-查询计划的并行求值/","anchor":"22511-流水线并行"},"22512-独立并行":{"page":"225-查询计划的并行求值/","anchor":"22512-独立并行"},"2252-交换运算符模型":{"page":"225-查询计划的并行求值/","anchor":"2252-交换运算符模型"},"2253-综合起来":{"page":"225-查询计划的并行求值/","anchor":"2253-综合起来"},"2254-查询计划中的容错":{"page":"225-查询计划的并行求值/","anchor":"2254-查询计划中的容错"},"226-共享内存体系结构上的查询处理":{"page":"226-共享内存体系结构上的查询处理/","anchor":"226-共享内存体系结构上的查询处理"},"227-并行执行的查询优化":{"page":"227-并行执行的查询优化/","anchor":"227-并行执行的查询优化"},"2271-并行查询计划空间":{"page":"227-并行执行的查询优化/","anchor":"2271-并行查询计划空间"},"2272-并行查询求值的代价":{"page":"227-并行执行的查询优化/","anchor":"2272-并行查询求值的代价"},"2273-选择并行查询计划":{"page":"227-并行执行的查询优化/","anchor":"2273-选择并行查询计划"},"2274-数据的同置":{"page":"227-并行执行的查询优化/","anchor":"2274-数据的同置"},"2275-物化视图的并行维护":{"page":"227-并行执行的查询优化/","anchor":"2275-物化视图的并行维护"},"228-流数据的并行处理":{"page":"228-流数据的并行处理/","anchor":"228-流数据的并行处理"},"2281-元组的路由":{"page":"228-流数据的并行处理/","anchor":"2281-元组的路由"},"2282-流运算的并行处理":{"page":"228-流数据的并行处理/","anchor":"2282-流运算的并行处理"},"2283-流数据的容错":{"page":"228-流数据的并行处理/","anchor":"2283-流数据的容错"},"229-分布式查询处理":{"page":"229-分布式查询处理/","anchor":"229-分布式查询处理"},"2291-多数据源的数据集成":{"page":"229-分布式查询处理/","anchor":"2291-多数据源的数据集成"},"2292-模式集成与数据集成":{"page":"229-分布式查询处理/","anchor":"2292-模式集成与数据集成"},"2293-跨多个数据源的查询处理":{"page":"229-分布式查询处理/","anchor":"2293-跨多个数据源的查询处理"},"22931-连接位置与连接顺序":{"page":"229-分布式查询处理/","anchor":"22931-连接位置与连接顺序"},"22932-半连接策略":{"page":"229-分布式查询处理/","anchor":"22932-半连接策略"},"22933-分布式查询优化":{"page":"229-分布式查询处理/","anchor":"22933-分布式查询优化"},"2294-分布式目录系统":{"page":"229-分布式查询处理/","anchor":"2294-分布式目录系统"},"2210-小结":{"page":"2210-小结/","anchor":"2210-小结"}}</script>
