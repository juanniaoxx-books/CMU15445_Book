---
title: "第 20 章 数据库系统体系结构"
---

# 第 20 章　数据库系统体系结构 {#第20章-数据库系统体系结构}

<div class="chap-en">Chapter 20 · Database-System Architectures</div>

<div class="chap-meta"><span>约 2.6 万字</span><span>阅读约 60 分钟</span><span>图 11</span></div>

> 原书章节：第 20 章 Database-System Architectures（《Database System Concepts》第 7 版）  
> 术语约定：专业术语首次出现时以「中文（English）」标注，其后按附录术语表统一；SQL、伪代码、变量名、系统名保留原文。

!!! abstract "本章导读"
    本章讨论数据库系统跑在什么样的硬件与系统结构之上，以及这些结构如何决定系统的能力边界。可按五条线索阅读：

    1. **总览**：20.1 从集中式讲到客户-服务器、并行与分布式，给出全章地图。
    2. **集中式与服务器体系**：20.2 讲单机多任务；20.3 讲事务服务器、数据服务器与多层结构。
    3. **并行系统**：20.4 比较共享内存、共享磁盘、无共享三类并行结构，讨论加速比、规模扩展与互连网络。
    4. **分布式系统**：20.5 讲分布式数据存储与自治站点；20.6 讨论并行与分布式环境下的事务处理。
    5. **云服务**：20.7 讲 IaaS、PaaS、SaaS 与云上部署的取舍；20.8 小结。

数据库系统的体系结构在很大程度上受它所运行的底层计算机系统的影响，尤其是处理器与内存体系结构、网络，以及并行与分布式的需求。本章给出数据库体系结构的高层视图，重点在于底层硬件以及并行与分布式处理需求如何影响这些结构。

<div class="chapter-map-note">本章篇幅较长，正文已按小节分页，当前页只加载本章开头内容。可按原书顺序阅读，也可直接跳到需要的小节。</div>
<nav class="chapter-parts" aria-label="本章分节阅读">
<div class="chapter-part-pair">
<a class="chapter-part-main" href="201-概述/"><span class="part-no">20.1</span><span class="part-title">概述</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="202-集中式数据库系统/"><span class="part-no">20.2</span><span class="part-title">集中式数据库系统</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="203-服务器系统体系结构/"><span class="part-no">20.3</span><span class="part-title">服务器系统体系结构</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="204-并行系统/"><span class="part-no">20.4</span><span class="part-title">并行系统</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="205-分布式系统/"><span class="part-no">20.5</span><span class="part-title">分布式系统</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="206-并行与分布式系统中的事务处理/"><span class="part-no">20.6</span><span class="part-title">并行与分布式系统中的事务处理</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="207-基于云的服务/"><span class="part-no">20.7</span><span class="part-title">基于云的服务</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="208-小结/"><span class="part-no">20.8</span><span class="part-title">小结</span><span class="part-kind">正文</span></a>
</div>
</nav>



<script type="application/json" id="book-chapter-anchor-map">{"201-概述":{"page":"201-概述/","anchor":"201-概述"},"202-集中式数据库系统":{"page":"202-集中式数据库系统/","anchor":"202-集中式数据库系统"},"203-服务器系统体系结构":{"page":"203-服务器系统体系结构/","anchor":"203-服务器系统体系结构"},"2031-事务服务器体系结构":{"page":"203-服务器系统体系结构/","anchor":"2031-事务服务器体系结构"},"2032-数据服务器与数据存储系统":{"page":"203-服务器系统体系结构/","anchor":"2032-数据服务器与数据存储系统"},"2033-客户端缓存":{"page":"203-服务器系统体系结构/","anchor":"2033-客户端缓存"},"204-并行系统":{"page":"204-并行系统/","anchor":"204-并行系统"},"2041-采用并行数据库的动机":{"page":"204-并行系统/","anchor":"2041-采用并行数据库的动机"},"2042-并行系统的性能度量":{"page":"204-并行系统/","anchor":"2042-并行系统的性能度量"},"2043-互连网络":{"page":"204-并行系统/","anchor":"2043-互连网络"},"2044-并行数据库体系结构":{"page":"204-并行系统/","anchor":"2044-并行数据库体系结构"},"2045-共享内存":{"page":"204-并行系统/","anchor":"2045-共享内存"},"20451-共享内存体系结构":{"page":"204-并行系统/","anchor":"20451-共享内存体系结构"},"20452-缓存一致性":{"page":"204-并行系统/","anchor":"20452-缓存一致性"},"2046-共享磁盘":{"page":"204-并行系统/","anchor":"2046-共享磁盘"},"2047-无共享":{"page":"204-并行系统/","anchor":"2047-无共享"},"2048-层次结构":{"page":"204-并行系统/","anchor":"2048-层次结构"},"205-分布式系统":{"page":"205-分布式系统/","anchor":"205-分布式系统"},"206-并行与分布式系统中的事务处理":{"page":"206-并行与分布式系统中的事务处理/","anchor":"206-并行与分布式系统中的事务处理"},"207-基于云的服务":{"page":"207-基于云的服务/","anchor":"207-基于云的服务"},"2071-云服务模式":{"page":"207-基于云的服务/","anchor":"2071-云服务模式"},"2072-云服务的优势与局限":{"page":"207-基于云的服务/","anchor":"2072-云服务的优势与局限"},"208-小结":{"page":"208-小结/","anchor":"208-小结"}}</script>
