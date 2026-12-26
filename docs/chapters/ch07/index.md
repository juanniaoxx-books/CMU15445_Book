---
title: "第 7 章 关系数据库设计"
---

# 第 7 章　关系数据库设计 {#第7章-关系数据库设计}

<div class="chap-en">Chapter 7 · Relational Database Design</div>

<div class="chap-meta"><span>约 3.4 万字</span><span>阅读约 79 分钟</span><span>图 17</span></div>

> 原书章节：第 7 章 Relational Database Design（《Database System Concepts》第 7 版）  
> 术语约定：专业术语首次出现时以「中文（English）」标注，其后按附录术语表统一；SQL、伪代码、变量名、系统名保留原文。

!!! abstract "本章导读"
    本章解决“什么样的关系模式是好设计”这一问题，并给出把它做好的形式化工具。可按五条线索阅读：

    1. **好设计的标准**：7.1 用大学示例说明信息重复带来的更新异常与信息丢失，指出分解是消除冗余的手段，并说明有损分解与依赖保持两种代价。
    2. **用函数依赖刻画约束**：7.2 定义函数依赖、超码与候选码，给出无损分解与依赖保持的判据。
    3. **范式**：7.3 依次讨论第一范式、第二范式、第三范式与 BCNF，并比较 BCNF 与 3NF 在依赖保持上的取舍。
    4. **函数依赖理论**：7.4 给出 Armstrong 公理、属性闭包、无关属性与正则覆盖，为算法提供依据；7.5 据此给出 BCNF 与 3NF 的分解算法，以及判定依赖保持与无损性的方法。
    5. **多值依赖与实践**：7.6–7.7 讨论多值依赖与 4NF 等更强的范式；7.8–7.10 回到工程实践，讨论原子域与第一范式、设计过程以及时态数据的建模；7.11 小结。

本章讨论关系数据库的模式设计问题。其中许多问题，与第 6 章用 E-R 模型讨论的设计问题相似。

一般来说，关系数据库设计的目标是得到一组关系模式，使我们既能存储信息而不产生不必要的冗余，又能方便地检索信息。要做到这一点，就要把模式设计成适当的范式（normal form）。要判断一个关系模式是否属于所需的某种范式，我们需要关于数据库所建模的现实企业的信息。这些信息有一部分已经体现在设计良好的 E-R 图中，但还可能需要关于该企业的其他信息。

本章介绍一种基于函数依赖（functional dependency）概念的关系数据库设计的形式化方法，然后用函数依赖及其他类型的数据依赖来定义范式。不过在此之前，我们先从由给定 E-R 设计导出的模式出发，来考察关系设计问题。

<div class="chapter-map-note">本章篇幅较长，正文已按小节分页，当前页只加载本章开头内容。可按原书顺序阅读，也可直接跳到需要的小节。</div>
<nav class="chapter-parts" aria-label="本章分节阅读">
<div class="chapter-part-pair">
<a class="chapter-part-main" href="71-好的关系设计的特征/"><span class="part-no">7.1</span><span class="part-title">好的关系设计的特征</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="72-用函数依赖进行分解/"><span class="part-no">7.2</span><span class="part-title">用函数依赖进行分解</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="73-范式/"><span class="part-no">7.3</span><span class="part-title">范式</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="74-函数依赖理论/"><span class="part-no">7.4</span><span class="part-title">函数依赖理论</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="75-用函数依赖进行分解的算法/"><span class="part-no">7.5</span><span class="part-title">用函数依赖进行分解的算法</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="76-用多值依赖进行分解/"><span class="part-no">7.6</span><span class="part-title">用多值依赖进行分解</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="77-更多范式/"><span class="part-no">7.7</span><span class="part-title">更多范式</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="78-原子域与第一范式/"><span class="part-no">7.8</span><span class="part-title">原子域与第一范式</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="79-数据库设计过程/"><span class="part-no">7.9</span><span class="part-title">数据库设计过程</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="710-时态数据建模/"><span class="part-no">7.10</span><span class="part-title">时态数据建模</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="711-小结/"><span class="part-no">7.11</span><span class="part-title">小结</span><span class="part-kind">正文</span></a>
</div>
</nav>



<script type="application/json" id="book-chapter-anchor-map">{"71-好的关系设计的特征":{"page":"71-好的关系设计的特征/","anchor":"71-好的关系设计的特征"},"711-分解":{"page":"71-好的关系设计的特征/","anchor":"711-分解"},"712-无损分解":{"page":"71-好的关系设计的特征/","anchor":"712-无损分解"},"713-规范化理论":{"page":"71-好的关系设计的特征/","anchor":"713-规范化理论"},"72-用函数依赖进行分解":{"page":"72-用函数依赖进行分解/","anchor":"72-用函数依赖进行分解"},"721-记号约定":{"page":"72-用函数依赖进行分解/","anchor":"721-记号约定"},"722-码与函数依赖":{"page":"72-用函数依赖进行分解/","anchor":"722-码与函数依赖"},"723-无损分解与函数依赖":{"page":"72-用函数依赖进行分解/","anchor":"723-无损分解与函数依赖"},"73-范式":{"page":"73-范式/","anchor":"73-范式"},"731-boyce-codd-范式":{"page":"73-范式/","anchor":"731-boyce-codd-范式"},"7311-定义":{"page":"73-范式/","anchor":"7311-定义"},"7312-bcnf-与依赖保持":{"page":"73-范式/","anchor":"7312-bcnf-与依赖保持"},"732-第三范式":{"page":"73-范式/","anchor":"732-第三范式"},"733-bcnf-与-3nf-的比较":{"page":"73-范式/","anchor":"733-bcnf-与-3nf-的比较"},"734-更高级的范式":{"page":"73-范式/","anchor":"734-更高级的范式"},"74-函数依赖理论":{"page":"74-函数依赖理论/","anchor":"74-函数依赖理论"},"741-函数依赖集的闭包":{"page":"74-函数依赖理论/","anchor":"741-函数依赖集的闭包"},"742-属性集的闭包":{"page":"74-函数依赖理论/","anchor":"742-属性集的闭包"},"743-正则覆盖":{"page":"74-函数依赖理论/","anchor":"743-正则覆盖"},"744-依赖保持":{"page":"74-函数依赖理论/","anchor":"744-依赖保持"},"75-用函数依赖进行分解的算法":{"page":"75-用函数依赖进行分解的算法/","anchor":"75-用函数依赖进行分解的算法"},"751-bcnf-分解":{"page":"75-用函数依赖进行分解的算法/","anchor":"751-bcnf-分解"},"7511-bcnf-的检验":{"page":"75-用函数依赖进行分解的算法/","anchor":"7511-bcnf-的检验"},"7512-bcnf-分解算法":{"page":"75-用函数依赖进行分解的算法/","anchor":"7512-bcnf-分解算法"},"752-3nf-分解":{"page":"75-用函数依赖进行分解的算法/","anchor":"752-3nf-分解"},"753-3nf-算法的正确性":{"page":"75-用函数依赖进行分解的算法/","anchor":"753-3nf-算法的正确性"},"76-用多值依赖进行分解":{"page":"76-用多值依赖进行分解/","anchor":"76-用多值依赖进行分解"},"761-多值依赖":{"page":"76-用多值依赖进行分解/","anchor":"761-多值依赖"},"762-第四范式":{"page":"76-用多值依赖进行分解/","anchor":"762-第四范式"},"763-4nf-分解":{"page":"76-用多值依赖进行分解/","anchor":"763-4nf-分解"},"77-更多范式":{"page":"77-更多范式/","anchor":"77-更多范式"},"78-原子域与第一范式":{"page":"78-原子域与第一范式/","anchor":"78-原子域与第一范式"},"79-数据库设计过程":{"page":"79-数据库设计过程/","anchor":"79-数据库设计过程"},"791-e-r-模型与规范化":{"page":"79-数据库设计过程/","anchor":"791-e-r-模型与规范化"},"792-属性与联系的命名":{"page":"79-数据库设计过程/","anchor":"792-属性与联系的命名"},"793-为性能而反规范化":{"page":"79-数据库设计过程/","anchor":"793-为性能而反规范化"},"794-其他设计问题":{"page":"79-数据库设计过程/","anchor":"794-其他设计问题"},"710-时态数据建模":{"page":"710-时态数据建模/","anchor":"710-时态数据建模"},"711-小结":{"page":"711-小结/","anchor":"711-小结"}}</script>
