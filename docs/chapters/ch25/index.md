---
title: "第 25 章 高级应用开发"
---

# 第 25 章　高级应用开发 {#第25章-高级应用开发}

<div class="chap-en">Chapter 25 · Advanced Application Development</div>

<div class="chap-meta"><span>约 2.6 万字</span><span>阅读约 60 分钟</span><span>图 2</span></div>

> 原书章节：第 25 章 Advanced Application Development（《Database System Concepts》第 7 版）  
> 术语约定：专业术语首次出现时以「中文（English）」标注，其后按附录术语表统一；SQL、伪代码、变量名、系统名保留原文。

!!! abstract "本章导读"
    本章讨论应用开发中容易被忽视的工程问题：性能从哪里来、怎样度量、怎样标准化。可按四条线索阅读：

    1. **性能调优**：25.1 从数据库设计、索引、查询重写、事务与锁、应用层缓存、硬件等层面讨论调优手段，并给出“先测量、再优化”的方法。
    2. **基准测试**：25.2 讲 TPC 系列基准（TPC-A/C、TPC-H、TPC-C 等）测什么、怎样读结果。
    3. **应用开发的其他问题**：25.3 讨论连接池、批量更新、长事务与工作流。
    4. **标准化与目录**：25.4 讲 SQL 标准与 ODBC/JDBC；25.5 讲 LDAP 等分布式目录系统；25.6 小结。

应用开发涉及许多任务。第 6 章到第 9 章讨论了怎样设计与构建应用。应用设计的一个方面是预期的性能。事实上，常见的情形是：应用建好之后，运行得比设计者期望的慢，或者每秒处理的事务数达不到要求。一个耗时过多的应用，即使功能正确，也很难让用户满意。

本章讨论应用开发中与性能有关的调优、基准测试，以及标准化与目录服务等话题。

<div class="chapter-map-note">本章篇幅较长，正文已按小节分页，当前页只加载本章开头内容。可按原书顺序阅读，也可直接跳到需要的小节。</div>
<nav class="chapter-parts" aria-label="本章分节阅读">
<div class="chapter-part-pair">
<a class="chapter-part-main" href="251-性能调优/"><span class="part-no">25.1</span><span class="part-title">性能调优</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="252-性能基准测试/"><span class="part-no">25.2</span><span class="part-title">性能基准测试</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="253-应用开发中的其他问题/"><span class="part-no">25.3</span><span class="part-title">应用开发中的其他问题</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="254-标准化/"><span class="part-no">25.4</span><span class="part-title">标准化</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="255-分布式目录系统/"><span class="part-no">25.5</span><span class="part-title">分布式目录系统</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="256-小结/"><span class="part-no">25.6</span><span class="part-title">小结</span><span class="part-kind">正文</span></a>
</div>
</nav>



<script type="application/json" id="book-chapter-anchor-map">{"251-性能调优":{"page":"251-性能调优/","anchor":"251-性能调优"},"2511-调优的动机":{"page":"251-性能调优/","anchor":"2511-调优的动机"},"2512-瓶颈的位置":{"page":"251-性能调优/","anchor":"2512-瓶颈的位置"},"2513-调优的层次":{"page":"251-性能调优/","anchor":"2513-调优的层次"},"2514-物理模式的调优":{"page":"251-性能调优/","anchor":"2514-物理模式的调优"},"25141-索引的调优":{"page":"251-性能调优/","anchor":"25141-索引的调优"},"25142-使用物化视图":{"page":"251-性能调优/","anchor":"25142-使用物化视图"},"25143-关系模式的水平分区":{"page":"251-性能调优/","anchor":"25143-关系模式的水平分区"},"25144-物理设计的自动调优":{"page":"251-性能调优/","anchor":"25144-物理设计的自动调优"},"2515-查询的调优":{"page":"251-性能调优/","anchor":"2515-查询的调优"},"25151-查询计划的调优":{"page":"251-性能调优/","anchor":"25151-查询计划的调优"},"25152-改进集合导向":{"page":"251-性能调优/","anchor":"25152-改进集合导向"},"25153-批量装载与批量更新的调优":{"page":"251-性能调优/","anchor":"25153-批量装载与批量更新的调优"},"2516-逻辑模式的调优":{"page":"251-性能调优/","anchor":"2516-逻辑模式的调优"},"2517-并发事务的调优":{"page":"251-性能调优/","anchor":"2517-并发事务的调优"},"2518-硬件的调优":{"page":"251-性能调优/","anchor":"2518-硬件的调优"},"2519-性能模拟":{"page":"251-性能调优/","anchor":"2519-性能模拟"},"252-性能基准测试":{"page":"252-性能基准测试/","anchor":"252-性能基准测试"},"2521-任务套件":{"page":"252-性能基准测试/","anchor":"2521-任务套件"},"2522-数据库应用的类型":{"page":"252-性能基准测试/","anchor":"2522-数据库应用的类型"},"2523-tpc-基准测试":{"page":"252-性能基准测试/","anchor":"2523-tpc-基准测试"},"253-应用开发中的其他问题":{"page":"253-应用开发中的其他问题/","anchor":"253-应用开发中的其他问题"},"2531-应用的测试":{"page":"253-应用开发中的其他问题/","anchor":"2531-应用的测试"},"2532-应用的迁移":{"page":"253-应用开发中的其他问题/","anchor":"2532-应用的迁移"},"254-标准化":{"page":"254-标准化/","anchor":"254-标准化"},"2541-sql-标准":{"page":"254-标准化/","anchor":"2541-sql-标准"},"2542-数据库连接标准":{"page":"254-标准化/","anchor":"2542-数据库连接标准"},"2543-对象数据库标准":{"page":"254-标准化/","anchor":"2543-对象数据库标准"},"255-分布式目录系统":{"page":"255-分布式目录系统/","anchor":"255-分布式目录系统"},"2551-目录访问协议":{"page":"255-分布式目录系统/","anchor":"2551-目录访问协议"},"2552-ldap轻量级目录访问协议":{"page":"255-分布式目录系统/","anchor":"2552-ldap轻量级目录访问协议"},"25521-ldap-数据模型":{"page":"255-分布式目录系统/","anchor":"25521-ldap-数据模型"},"25522-数据操纵":{"page":"255-分布式目录系统/","anchor":"25522-数据操纵"},"25523-分布式目录树":{"page":"255-分布式目录系统/","anchor":"25523-分布式目录树"},"256-小结":{"page":"256-小结/","anchor":"256-小结"}}</script>
