---
title: "第 6 章 使用 E-R 模型的数据库设计"
---

# 第 6 章　使用 E-R 模型的数据库设计 {#第6章-使用-e-r-模型的数据库设计}

<div class="chap-en">Chapter 6 · Database Design Using the E-R Model</div>

<div class="chap-meta"><span>约 3.4 万字</span><span>阅读约 79 分钟</span><span>图 28</span></div>

> 原书章节：第 6 章 Database Design Using the E-R Model（《Database System Concepts》第 7 版）  
> 术语约定：专业术语首次出现时以「中文（English）」标注，其后按附录术语表统一；SQL、伪代码、变量名、系统名保留原文。

!!! abstract "本章导读"
    本章讲数据库设计的第一阶段：怎样从应用需求出发画出 E-R 图，再把它归约为关系模式。可按六条线索阅读：

    1. **设计的整体流程**：6.1 把设计过程分为概念设计、逻辑设计与物理设计，并比较自顶向下与自底向上的策略。
    2. **E-R 模型的基本构件**：6.2 定义实体集、联系集与属性；6.3 讨论复合属性、多值属性与派生属性。
    3. **约束**：6.4 讲映射基数（一对一、一对多、多对一、多对多），6.5 讲实体集、联系集与弱实体集的主码。
    4. **画图时的取舍**：6.6 说明怎样去掉实体集中的冗余属性。
    5. **从图到模式**：6.7 给出实体集、弱实体集、联系集与复杂属性归约为关系模式的规则，并讨论冗余与模式合并。
    6. **扩展特性与设计问题**：6.8 讲特化、泛化、属性继承、聚集及其归约；6.9 讨论 E-R 设计中的常见错误与若干选择；6.10 介绍其他记号与 UML；6.11 补充功能需求、工作流与模式演化。

到此为止，本书都假定数据库模式已经给定，讨论的是如何表达查询与更新。现在我们要考虑：数据库模式最初应当怎样设计。本章聚焦于实体-联系数据模型（entity-relationship data model，E-R 模型），它提供了一种手段，用来确定数据库中要表示哪些实体，以及这些实体之间如何关联。数据库设计最终要落实为一组关系模式及其相应约束。本章将说明如何把 E-R 设计转换为一组关系模式，以及如何在设计中表达其中的一部分约束。第 7 章将详细讨论一组关系模式究竟是好设计还是坏设计，并在更广泛的约束下研究如何构造好的设计。这两章合起来，覆盖数据库设计的基本概念。

<div class="chapter-map-note">本章篇幅较长，正文已按小节分页，当前页只加载本章开头内容。可按原书顺序阅读，也可直接跳到需要的小节。</div>
<nav class="chapter-parts" aria-label="本章分节阅读">
<div class="chapter-part-pair">
<a class="chapter-part-main" href="61-设计过程概述/"><span class="part-no">6.1</span><span class="part-title">设计过程概述</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="62-实体-联系模型/"><span class="part-no">6.2</span><span class="part-title">实体-联系模型</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="63-复杂属性/"><span class="part-no">6.3</span><span class="part-title">复杂属性</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="64-映射基数/"><span class="part-no">6.4</span><span class="part-title">映射基数</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="65-主码/"><span class="part-no">6.5</span><span class="part-title">主码</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="66-去除实体集中的冗余属性/"><span class="part-no">6.6</span><span class="part-title">去除实体集中的冗余属性</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="67-把-e-r-图归约为关系模式/"><span class="part-no">6.7</span><span class="part-title">把 E-R 图归约为关系模式</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="68-扩展的-e-r-特性/"><span class="part-no">6.8</span><span class="part-title">扩展的 E-R 特性</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="69-e-r-设计中的问题/"><span class="part-no">6.9</span><span class="part-title">E-R 设计中的问题</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="610-数据建模的其他记号/"><span class="part-no">6.10</span><span class="part-title">数据建模的其他记号</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="611-数据库设计的其他方面/"><span class="part-no">6.11</span><span class="part-title">数据库设计的其他方面</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="612-小结/"><span class="part-no">6.12</span><span class="part-title">小结</span><span class="part-kind">正文</span></a>
</div>
</nav>



<script type="application/json" id="book-chapter-anchor-map">{"61-设计过程概述":{"page":"61-设计过程概述/","anchor":"61-设计过程概述"},"611-设计阶段":{"page":"61-设计过程概述/","anchor":"611-设计阶段"},"612-设计选择":{"page":"61-设计过程概述/","anchor":"612-设计选择"},"62-实体-联系模型":{"page":"62-实体-联系模型/","anchor":"62-实体-联系模型"},"621-实体集":{"page":"62-实体-联系模型/","anchor":"621-实体集"},"622-联系集":{"page":"62-实体-联系模型/","anchor":"622-联系集"},"63-复杂属性":{"page":"63-复杂属性/","anchor":"63-复杂属性"},"64-映射基数":{"page":"64-映射基数/","anchor":"64-映射基数"},"65-主码":{"page":"65-主码/","anchor":"65-主码"},"651-实体集":{"page":"65-主码/","anchor":"651-实体集"},"652-联系集":{"page":"65-主码/","anchor":"652-联系集"},"653-弱实体集":{"page":"65-主码/","anchor":"653-弱实体集"},"66-去除实体集中的冗余属性":{"page":"66-去除实体集中的冗余属性/","anchor":"66-去除实体集中的冗余属性"},"67-把-e-r-图归约为关系模式":{"page":"67-把-e-r-图归约为关系模式/","anchor":"67-把-e-r-图归约为关系模式"},"671-强实体集的表示":{"page":"67-把-e-r-图归约为关系模式/","anchor":"671-强实体集的表示"},"672-带复杂属性的强实体集的表示":{"page":"67-把-e-r-图归约为关系模式/","anchor":"672-带复杂属性的强实体集的表示"},"673-弱实体集的表示":{"page":"67-把-e-r-图归约为关系模式/","anchor":"673-弱实体集的表示"},"674-联系集的表示":{"page":"67-把-e-r-图归约为关系模式/","anchor":"674-联系集的表示"},"675-模式的冗余":{"page":"67-把-e-r-图归约为关系模式/","anchor":"675-模式的冗余"},"676-模式的合并":{"page":"67-把-e-r-图归约为关系模式/","anchor":"676-模式的合并"},"68-扩展的-e-r-特性":{"page":"68-扩展的-e-r-特性/","anchor":"68-扩展的-e-r-特性"},"681-特化":{"page":"68-扩展的-e-r-特性/","anchor":"681-特化"},"682-泛化":{"page":"68-扩展的-e-r-特性/","anchor":"682-泛化"},"683-属性继承":{"page":"68-扩展的-e-r-特性/","anchor":"683-属性继承"},"684-特化上的约束":{"page":"68-扩展的-e-r-特性/","anchor":"684-特化上的约束"},"685-聚集":{"page":"68-扩展的-e-r-特性/","anchor":"685-聚集"},"686-归约为关系模式":{"page":"68-扩展的-e-r-特性/","anchor":"686-归约为关系模式"},"6861-泛化的表示":{"page":"68-扩展的-e-r-特性/","anchor":"6861-泛化的表示"},"6862-聚集的表示":{"page":"68-扩展的-e-r-特性/","anchor":"6862-聚集的表示"},"69-e-r-设计中的问题":{"page":"69-e-r-设计中的问题/","anchor":"69-e-r-设计中的问题"},"691-e-r-图中的常见错误":{"page":"69-e-r-设计中的问题/","anchor":"691-e-r-图中的常见错误"},"692-实体集与属性的取舍":{"page":"69-e-r-设计中的问题/","anchor":"692-实体集与属性的取舍"},"693-实体集与联系集的取舍":{"page":"69-e-r-设计中的问题/","anchor":"693-实体集与联系集的取舍"},"694-二元联系集与-n-元联系集":{"page":"69-e-r-设计中的问题/","anchor":"694-二元联系集与-n-元联系集"},"610-数据建模的其他记号":{"page":"610-数据建模的其他记号/","anchor":"610-数据建模的其他记号"},"6101-其他-e-r-记号":{"page":"610-数据建模的其他记号/","anchor":"6101-其他-e-r-记号"},"6102-统一建模语言-uml":{"page":"610-数据建模的其他记号/","anchor":"6102-统一建模语言-uml"},"611-数据库设计的其他方面":{"page":"611-数据库设计的其他方面/","anchor":"611-数据库设计的其他方面"},"6111-功能需求":{"page":"611-数据库设计的其他方面/","anchor":"6111-功能需求"},"6112-数据流与工作流":{"page":"611-数据库设计的其他方面/","anchor":"6112-数据流与工作流"},"6113-模式演化":{"page":"611-数据库设计的其他方面/","anchor":"6113-模式演化"},"612-小结":{"page":"612-小结/","anchor":"612-小结"}}</script>
