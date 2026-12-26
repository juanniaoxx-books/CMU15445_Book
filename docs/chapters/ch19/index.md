---
title: "第 19 章 恢复系统"
---

# 第 19 章　恢复系统 {#第19章-恢复系统}

<div class="chap-en">Chapter 19 · Recovery System</div>

<div class="chap-meta"><span>约 3.1 万字</span><span>阅读约 73 分钟</span><span>图 10</span></div>

> 原书章节：第 19 章 Recovery System（《Database System Concepts》第 7 版）  
> 术语约定：专业术语首次出现时以「中文（English）」标注，其后按附录术语表统一；SQL、伪代码、变量名、系统名保留原文。

!!! abstract "本章导读"
    本章讨论故障之后如何把数据库恢复到一致状态，以及如何保证高可用。可按五条线索阅读：

    1. **故障与存储**：19.1 对故障分类；19.2 区分易失存储、非易失存储与稳定存储，说明块写与校验。
    2. **日志与原子性**：19.3 用日志记录旧值/新值，讲延迟修改与立即修改两种策略、检查点与恢复的基本流程。
    3. **恢复算法**：19.4 给出基于日志的恢复算法（重做与撤销）；19.5 讨论缓冲区管理（钉住、强制输出、日志先行）；19.6 讨论非易失存储也丢失时的应对。
    4. **高可用与逻辑撤销**：19.7 讲远程备份系统与接管；19.8 讨论早期锁释放与逻辑撤销操作。
    5. **ARIES 与主存数据库**：19.9 完整介绍 ARIES 的三趟恢复（分析、重做、撤销）与相关数据结构；19.10 讨论主存数据库的恢复；19.11 小结。

计算机系统与任何其他设备一样，会因各种原因发生故障：磁盘崩溃、断电、软件错误、机房失火，甚至人为破坏。任何故障都可能造成信息丢失。因此，数据库系统必须事先采取措施，保证第 17 章介绍的事务的原子性与持久性。数据库系统不可分割的一部分就是**恢复方案**（recovery scheme），它能把数据库恢复到故障发生之前那个一致性状态。

恢复方案还必须支持**高可用性**（high availability），也就是说，数据库在绝大部分时间里都应可用；为此，系统需要把数据复制到远程站点，并在主站点失效时接管。

<div class="chapter-map-note">本章篇幅较长，正文已按小节分页，当前页只加载本章开头内容。可按原书顺序阅读，也可直接跳到需要的小节。</div>
<nav class="chapter-parts" aria-label="本章分节阅读">
<div class="chapter-part-pair">
<a class="chapter-part-main" href="191-故障分类/"><span class="part-no">19.1</span><span class="part-title">故障分类</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="192-存储/"><span class="part-no">19.2</span><span class="part-title">存储</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="193-恢复与原子性/"><span class="part-no">19.3</span><span class="part-title">恢复与原子性</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="194-恢复算法/"><span class="part-no">19.4</span><span class="part-title">恢复算法</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="195-缓冲区管理/"><span class="part-no">19.5</span><span class="part-title">缓冲区管理</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="196-非易失存储丢失时的故障/"><span class="part-no">19.6</span><span class="part-title">非易失存储丢失时的故障</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="197-用远程备份实现高可用/"><span class="part-no">19.7</span><span class="part-title">用远程备份实现高可用</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="198-早期锁释放与逻辑撤销操作/"><span class="part-no">19.8</span><span class="part-title">早期锁释放与逻辑撤销操作</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="199-aries/"><span class="part-no">19.9</span><span class="part-title">ARIES</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="1910-主存数据库中的恢复/"><span class="part-no">19.10</span><span class="part-title">主存数据库中的恢复</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="1911-小结/"><span class="part-no">19.11</span><span class="part-title">小结</span><span class="part-kind">正文</span></a>
</div>
</nav>



<script type="application/json" id="book-chapter-anchor-map">{"191-故障分类":{"page":"191-故障分类/","anchor":"191-故障分类"},"192-存储":{"page":"192-存储/","anchor":"192-存储"},"1921-稳定存储的实现":{"page":"192-存储/","anchor":"1921-稳定存储的实现"},"1922-数据访问":{"page":"192-存储/","anchor":"1922-数据访问"},"193-恢复与原子性":{"page":"193-恢复与原子性/","anchor":"193-恢复与原子性"},"1931-日志记录":{"page":"193-恢复与原子性/","anchor":"1931-日志记录"},"1932-数据库修改":{"page":"193-恢复与原子性/","anchor":"1932-数据库修改"},"1933-并发控制与恢复":{"page":"193-恢复与原子性/","anchor":"1933-并发控制与恢复"},"1934-事务的提交":{"page":"193-恢复与原子性/","anchor":"1934-事务的提交"},"1935-用日志重做与撤销事务":{"page":"193-恢复与原子性/","anchor":"1935-用日志重做与撤销事务"},"1936-检查点":{"page":"193-恢复与原子性/","anchor":"1936-检查点"},"194-恢复算法":{"page":"194-恢复算法/","anchor":"194-恢复算法"},"1941-事务回滚":{"page":"194-恢复算法/","anchor":"1941-事务回滚"},"1942-系统崩溃后的恢复":{"page":"194-恢复算法/","anchor":"1942-系统崩溃后的恢复"},"1943-优化提交处理":{"page":"194-恢复算法/","anchor":"1943-优化提交处理"},"195-缓冲区管理":{"page":"195-缓冲区管理/","anchor":"195-缓冲区管理"},"1951-日志记录缓冲":{"page":"195-缓冲区管理/","anchor":"1951-日志记录缓冲"},"1952-数据库缓冲":{"page":"195-缓冲区管理/","anchor":"1952-数据库缓冲"},"1953-操作系统在缓冲区管理中的作用":{"page":"195-缓冲区管理/","anchor":"1953-操作系统在缓冲区管理中的作用"},"1954-模糊检查点":{"page":"195-缓冲区管理/","anchor":"1954-模糊检查点"},"196-非易失存储丢失时的故障":{"page":"196-非易失存储丢失时的故障/","anchor":"196-非易失存储丢失时的故障"},"197-用远程备份实现高可用":{"page":"197-用远程备份实现高可用/","anchor":"197-用远程备份实现高可用"},"198-早期锁释放与逻辑撤销操作":{"page":"198-早期锁释放与逻辑撤销操作/","anchor":"198-早期锁释放与逻辑撤销操作"},"1981-逻辑操作":{"page":"198-早期锁释放与逻辑撤销操作/","anchor":"1981-逻辑操作"},"1982-逻辑撤销日志记录":{"page":"198-早期锁释放与逻辑撤销操作/","anchor":"1982-逻辑撤销日志记录"},"1983-带逻辑撤销的事务回滚":{"page":"198-早期锁释放与逻辑撤销操作/","anchor":"1983-带逻辑撤销的事务回滚"},"1984-逻辑撤销中的并发问题":{"page":"198-早期锁释放与逻辑撤销操作/","anchor":"1984-逻辑撤销中的并发问题"},"199-aries":{"page":"199-aries/","anchor":"199-aries"},"1991-数据结构":{"page":"199-aries/","anchor":"1991-数据结构"},"1992-恢复算法":{"page":"199-aries/","anchor":"1992-恢复算法"},"19921-分析阶段":{"page":"199-aries/","anchor":"19921-分析阶段"},"19922-重做阶段":{"page":"199-aries/","anchor":"19922-重做阶段"},"19923-撤销阶段与事务回滚":{"page":"199-aries/","anchor":"19923-撤销阶段与事务回滚"},"1993-其他特性":{"page":"199-aries/","anchor":"1993-其他特性"},"1910-主存数据库中的恢复":{"page":"1910-主存数据库中的恢复/","anchor":"1910-主存数据库中的恢复"},"1911-小结":{"page":"1911-小结/","anchor":"1911-小结"}}</script>
