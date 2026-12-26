---
title: "第 23 章 并行与分布式事务处理"
---

# 第 23 章　并行与分布式事务处理 {#第23章-并行与分布式事务处理}

<div class="chap-en">Chapter 23 · Parallel and Distributed Transaction Processing</div>

<div class="chap-meta"><span>约 4.8 万字</span><span>阅读约 111 分钟</span><span>图 10 · 表 1</span></div>

> 原书章节：第 23 章 Parallel and Distributed Transaction Processing（《Database System Concepts》第 7 版）  
> 术语约定：专业术语首次出现时以「中文（English）」标注，其后按附录术语表统一；SQL、伪代码、变量名、系统名保留原文。

!!! abstract "本章导读"
    本章讨论并行与分布式环境下的事务处理：提交协议、分布式并发控制、副本一致性与容错共识。可按六条线索阅读：

    1. **分布式事务**：23.1 说明分布式事务的结构、协调器与参与者，以及“部分提交”的困难。
    2. **提交协议**：23.2 讲两阶段提交（2PC）的流程、故障处理与阻塞问题，以及三阶段提交与持久消息。
    3. **分布式并发控制**：23.3 讲分布式封锁、全局等待图与死锁检测的假环问题、分布式时间戳。
    4. **副本**：23.4 讲主副本与多副本协议、读写仲裁；23.5 讲扩展的并发控制协议；23.6 讲弱一致性下的副本（包括反熵与 Merkle 树）。
    5. **协调器与共识**：23.7 讲协调器的选举；23.8 讲分布式共识（Paxos、Raft）与复制状态机。
    6. **小结**：23.9 归纳全章。

前面已经研究了集中式数据库中的事务处理：第 18 章讲并发控制，第 19 章讲恢复。本章研究在并行与分布式数据库中怎样进行事务处理。除并发控制与恢复之外，并行与分布式数据库中的事务处理还必须处理数据副本带来的问题，以及部分节点故障带来的问题。

并行数据库与分布式数据库都有多个节点，各节点可能独立发生故障。从事务处理的角度看，两者的主要区别在于：分布式数据库的远程访问延迟高得多、带宽低得多，而并行数据库的所有节点都在同一个数据中心里。节点故障与网络分区因此成为本章反复出现的主题。

<div class="chapter-map-note">本章篇幅较长，正文已按小节分页，当前页只加载本章开头内容。可按原书顺序阅读，也可直接跳到需要的小节。</div>
<nav class="chapter-parts" aria-label="本章分节阅读">
<div class="chapter-part-pair">
<a class="chapter-part-main" href="231-分布式事务/"><span class="part-no">23.1</span><span class="part-title">分布式事务</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="232-提交协议/"><span class="part-no">23.2</span><span class="part-title">提交协议</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="233-分布式数据库中的并发控制/"><span class="part-no">23.3</span><span class="part-title">分布式数据库中的并发控制</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="234-副本/"><span class="part-no">23.4</span><span class="part-title">副本</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="235-扩展的并发控制协议/"><span class="part-no">23.5</span><span class="part-title">扩展的并发控制协议</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="236-弱一致性下的副本/"><span class="part-no">23.6</span><span class="part-title">弱一致性下的副本</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="237-协调器选举/"><span class="part-no">23.7</span><span class="part-title">协调器选举</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="238-分布式系统中的共识/"><span class="part-no">23.8</span><span class="part-title">分布式系统中的共识</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="239-小结/"><span class="part-no">23.9</span><span class="part-title">小结</span><span class="part-kind">正文</span></a>
</div>
</nav>



<script type="application/json" id="book-chapter-anchor-map">{"231-分布式事务":{"page":"231-分布式事务/","anchor":"231-分布式事务"},"2311-系统结构":{"page":"231-分布式事务/","anchor":"2311-系统结构"},"2312-系统故障模式":{"page":"231-分布式事务/","anchor":"2312-系统故障模式"},"232-提交协议":{"page":"232-提交协议/","anchor":"232-提交协议"},"2321-两阶段提交":{"page":"232-提交协议/","anchor":"2321-两阶段提交"},"23211-提交协议":{"page":"232-提交协议/","anchor":"23211-提交协议"},"23212-故障的处理":{"page":"232-提交协议/","anchor":"23212-故障的处理"},"23213-恢复与并发控制":{"page":"232-提交协议/","anchor":"23213-恢复与并发控制"},"2322-提交过程中避免阻塞":{"page":"232-提交协议/","anchor":"2322-提交过程中避免阻塞"},"2323-事务处理的替代模型":{"page":"232-提交协议/","anchor":"2323-事务处理的替代模型"},"233-分布式数据库中的并发控制":{"page":"233-分布式数据库中的并发控制/","anchor":"233-分布式数据库中的并发控制"},"2331-封锁协议":{"page":"233-分布式数据库中的并发控制/","anchor":"2331-封锁协议"},"23311-单锁管理器方法":{"page":"233-分布式数据库中的并发控制/","anchor":"23311-单锁管理器方法"},"23312-分布式锁管理器":{"page":"233-分布式数据库中的并发控制/","anchor":"23312-分布式锁管理器"},"2332-死锁处理":{"page":"233-分布式数据库中的并发控制/","anchor":"2332-死锁处理"},"2333-租约":{"page":"233-分布式数据库中的并发控制/","anchor":"2333-租约"},"2334-基于时间戳的分布式协议":{"page":"233-分布式数据库中的并发控制/","anchor":"2334-基于时间戳的分布式协议"},"2335-时间戳的生成":{"page":"233-分布式数据库中的并发控制/","anchor":"2335-时间戳的生成"},"2336-分布式时间戳排序":{"page":"233-分布式数据库中的并发控制/","anchor":"2336-分布式时间戳排序"},"2337-分布式验证":{"page":"233-分布式数据库中的并发控制/","anchor":"2337-分布式验证"},"234-副本":{"page":"234-副本/","anchor":"234-副本"},"2341-副本的一致性":{"page":"234-副本/","anchor":"2341-副本的一致性"},"2342-带副本的并发控制":{"page":"234-副本/","anchor":"2342-带副本的并发控制"},"23421-主副本":{"page":"234-副本/","anchor":"23421-主副本"},"23422-多数协议":{"page":"234-副本/","anchor":"23422-多数协议"},"23423-偏斜协议":{"page":"234-副本/","anchor":"23423-偏斜协议"},"23424-仲裁共识协议":{"page":"234-副本/","anchor":"23424-仲裁共识协议"},"2343-处理故障":{"page":"234-副本/","anchor":"2343-处理故障"},"23431-用基于多数的协议实现健壮性":{"page":"234-副本/","anchor":"23431-用基于多数的协议实现健壮性"},"23432-降低读取代价":{"page":"234-副本/","anchor":"23432-降低读取代价"},"2344-重配置与重新集成":{"page":"234-副本/","anchor":"2344-重配置与重新集成"},"235-扩展的并发控制协议":{"page":"235-扩展的并发控制协议/","anchor":"235-扩展的并发控制协议"},"2351-多版本两阶段封锁与全局一致的时间戳":{"page":"235-扩展的并发控制协议/","anchor":"2351-多版本两阶段封锁与全局一致的时间戳"},"2352-分布式快照隔离":{"page":"235-扩展的并发控制协议/","anchor":"2352-分布式快照隔离"},"2353-联邦数据库系统中的并发控制":{"page":"235-扩展的并发控制协议/","anchor":"2353-联邦数据库系统中的并发控制"},"236-弱一致性下的副本":{"page":"236-弱一致性下的副本/","anchor":"236-弱一致性下的副本"},"2361-以一致性换取可用性":{"page":"236-弱一致性下的副本/","anchor":"2361-以一致性换取可用性"},"2362-异步复制":{"page":"236-弱一致性下的副本/","anchor":"2362-异步复制"},"2363-异步视图维护":{"page":"236-弱一致性下的副本/","anchor":"2363-异步视图维护"},"2364-检测不一致的更新":{"page":"236-弱一致性下的副本/","anchor":"2364-检测不一致的更新"},"2365-解决冲突更新":{"page":"236-弱一致性下的副本/","anchor":"2365-解决冲突更新"},"2366-用-merkle-树检测集合之间的差异":{"page":"236-弱一致性下的副本/","anchor":"2366-用-merkle-树检测集合之间的差异"},"237-协调器选举":{"page":"237-协调器选举/","anchor":"237-协调器选举"},"2371-备用协调器":{"page":"237-协调器选举/","anchor":"2371-备用协调器"},"2372-协调器选举":{"page":"237-协调器选举/","anchor":"2372-协调器选举"},"23721-分布式协调服务":{"page":"237-协调器选举/","anchor":"23721-分布式协调服务"},"238-分布式系统中的共识":{"page":"238-分布式系统中的共识/","anchor":"238-分布式系统中的共识"},"2381-问题概述":{"page":"238-分布式系统中的共识/","anchor":"2381-问题概述"},"2382-paxos-共识协议":{"page":"238-分布式系统中的共识/","anchor":"2382-paxos-共识协议"},"2383-raft-共识协议":{"page":"238-分布式系统中的共识/","anchor":"2383-raft-共识协议"},"2384-使用复制状态机的容错服务":{"page":"238-分布式系统中的共识/","anchor":"2384-使用复制状态机的容错服务"},"2385-使用共识实现两阶段提交":{"page":"238-分布式系统中的共识/","anchor":"2385-使用共识实现两阶段提交"},"239-小结":{"page":"239-小结/","anchor":"239-小结"}}</script>
