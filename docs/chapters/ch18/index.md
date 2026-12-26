---
title: "第 18 章 并发控制"
---

# 第 18 章　并发控制 {#第18章-并发控制}

<div class="chap-en">Chapter 18 · Concurrency Control</div>

<div class="chap-meta"><span>约 3.9 万字</span><span>阅读约 91 分钟</span><span>图 23</span></div>

> 原书章节：第 18 章 Concurrency Control（《Database System Concepts》第 7 版）  
> 术语约定：专业术语首次出现时以「中文（English）」标注，其后按附录术语表统一；SQL、伪代码、变量名、系统名保留原文。

!!! abstract "本章导读"
    本章讨论并发事务的管理，即在不发生故障的前提下保证隔离性。可按五条线索阅读：

    1. **封锁协议**：18.1 从共享锁与排他锁出发，讲两阶段封锁、严格两阶段封锁、锁转换、锁表实现与树协议，并用调度例子说明各种协议的保证与代价。
    2. **死锁处理**：18.2 讲死锁的预防（时间戳、等待—死亡）、检测（等待图）与恢复。
    3. **多粒度与谓词**：18.3 讲多粒度封锁中的意向锁；18.4 讨论插入、删除操作带来的幻象问题与谓词读。
    4. **时间戳与验证**：18.5 讲基于时间戳的协议与 Thomas 写规则；18.6 讲基于验证的协议。
    5. **多版本、快照与弱一致性**：18.7–18.8 讲多版本并发控制与快照隔离；18.9 讨论实践中的弱一致性级别；18.10 涉及高级话题（无锁结构、增量锁等）；18.11 小结。

第 17 章已经说明，事务的基本性质之一是隔离性。然而，当多个事务并发执行时，隔离性可能无法保持。为了确保隔离性，系统必须控制并发事务之间的相互作用；这种控制由各种称为**并发控制方案**（concurrency-control scheme）的机制之一来实现。本章讨论并发执行事务的管理，并忽略故障；第 19 章将说明系统如何从故障中恢复。

我们将会看到，并发控制方案多种多样，没有哪一种明显最优，各有优点。实践中，最常用的方案是两阶段封锁与快照隔离。

<div class="chapter-map-note">本章篇幅较长，正文已按小节分页，当前页只加载本章开头内容。可按原书顺序阅读，也可直接跳到需要的小节。</div>
<nav class="chapter-parts" aria-label="本章分节阅读">
<div class="chapter-part-pair">
<a class="chapter-part-main" href="181-基于封锁的协议/"><span class="part-no">18.1</span><span class="part-title">基于封锁的协议</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="182-死锁处理/"><span class="part-no">18.2</span><span class="part-title">死锁处理</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="183-多粒度/"><span class="part-no">18.3</span><span class="part-title">多粒度</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="184-插入操作删除操作与谓词读/"><span class="part-no">18.4</span><span class="part-title">插入操作、删除操作与谓词读</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="185-基于时间戳的协议/"><span class="part-no">18.5</span><span class="part-title">基于时间戳的协议</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="186-基于验证的协议/"><span class="part-no">18.6</span><span class="part-title">基于验证的协议</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="187-多版本方案/"><span class="part-no">18.7</span><span class="part-title">多版本方案</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="188-快照隔离/"><span class="part-no">18.8</span><span class="part-title">快照隔离</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="189-实践中的弱一致性级别/"><span class="part-no">18.9</span><span class="part-title">实践中的弱一致性级别</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="1810-并发控制的高级话题/"><span class="part-no">18.10</span><span class="part-title">并发控制的高级话题</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="1811-小结/"><span class="part-no">18.11</span><span class="part-title">小结</span><span class="part-kind">正文</span></a>
</div>
</nav>



<script type="application/json" id="book-chapter-anchor-map">{"181-基于封锁的协议":{"page":"181-基于封锁的协议/","anchor":"181-基于封锁的协议"},"1811-锁":{"page":"181-基于封锁的协议/","anchor":"1811-锁"},"1812-锁的授予":{"page":"181-基于封锁的协议/","anchor":"1812-锁的授予"},"1813-两阶段封锁协议":{"page":"181-基于封锁的协议/","anchor":"1813-两阶段封锁协议"},"1814-封锁的实现":{"page":"181-基于封锁的协议/","anchor":"1814-封锁的实现"},"1815-基于图的协议":{"page":"181-基于封锁的协议/","anchor":"1815-基于图的协议"},"182-死锁处理":{"page":"182-死锁处理/","anchor":"182-死锁处理"},"1821-死锁预防":{"page":"182-死锁处理/","anchor":"1821-死锁预防"},"1822-死锁检测与恢复":{"page":"182-死锁处理/","anchor":"1822-死锁检测与恢复"},"18221-死锁检测":{"page":"182-死锁处理/","anchor":"18221-死锁检测"},"18222-从死锁中恢复":{"page":"182-死锁处理/","anchor":"18222-从死锁中恢复"},"183-多粒度":{"page":"183-多粒度/","anchor":"183-多粒度"},"184-插入操作删除操作与谓词读":{"page":"184-插入操作删除操作与谓词读/","anchor":"184-插入操作删除操作与谓词读"},"1841-删除":{"page":"184-插入操作删除操作与谓词读/","anchor":"1841-删除"},"1842-插入":{"page":"184-插入操作删除操作与谓词读/","anchor":"1842-插入"},"1843-谓词读与幻象现象":{"page":"184-插入操作删除操作与谓词读/","anchor":"1843-谓词读与幻象现象"},"185-基于时间戳的协议":{"page":"185-基于时间戳的协议/","anchor":"185-基于时间戳的协议"},"1851-时间戳":{"page":"185-基于时间戳的协议/","anchor":"1851-时间戳"},"1852-时间戳排序协议":{"page":"185-基于时间戳的协议/","anchor":"1852-时间戳排序协议"},"1853-托马斯写规则":{"page":"185-基于时间戳的协议/","anchor":"1853-托马斯写规则"},"186-基于验证的协议":{"page":"186-基于验证的协议/","anchor":"186-基于验证的协议"},"187-多版本方案":{"page":"187-多版本方案/","anchor":"187-多版本方案"},"1871-多版本时间戳排序":{"page":"187-多版本方案/","anchor":"1871-多版本时间戳排序"},"1872-多版本两阶段封锁":{"page":"187-多版本方案/","anchor":"1872-多版本两阶段封锁"},"188-快照隔离":{"page":"188-快照隔离/","anchor":"188-快照隔离"},"1881-快照隔离中的多版本技术":{"page":"188-快照隔离/","anchor":"1881-快照隔离中的多版本技术"},"1882-更新事务的验证步骤":{"page":"188-快照隔离/","anchor":"1882-更新事务的验证步骤"},"1883-可串行化问题及其解决方案":{"page":"188-快照隔离/","anchor":"1883-可串行化问题及其解决方案"},"189-实践中的弱一致性级别":{"page":"189-实践中的弱一致性级别/","anchor":"189-实践中的弱一致性级别"},"1891-二级一致性":{"page":"189-实践中的弱一致性级别/","anchor":"1891-二级一致性"},"1892-游标稳定性":{"page":"189-实践中的弱一致性级别/","anchor":"1892-游标稳定性"},"1893-跨用户交互的并发控制":{"page":"189-实践中的弱一致性级别/","anchor":"1893-跨用户交互的并发控制"},"1810-并发控制的高级话题":{"page":"1810-并发控制的高级话题/","anchor":"1810-并发控制的高级话题"},"18101-联机索引创建":{"page":"1810-并发控制的高级话题/","anchor":"18101-联机索引创建"},"18102-索引结构中的并发":{"page":"1810-并发控制的高级话题/","anchor":"18102-索引结构中的并发"},"18103-主存数据库中的并发控制":{"page":"1810-并发控制的高级话题/","anchor":"18103-主存数据库中的并发控制"},"18104-长事务":{"page":"1810-并发控制的高级话题/","anchor":"18104-长事务"},"18105-基于操作的并发控制":{"page":"1810-并发控制的高级话题/","anchor":"18105-基于操作的并发控制"},"18106-实时事务系统":{"page":"1810-并发控制的高级话题/","anchor":"18106-实时事务系统"},"1811-小结":{"page":"1811-小结/","anchor":"1811-小结"}}</script>
