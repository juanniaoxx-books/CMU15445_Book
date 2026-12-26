---
title: "第 14 章 索引"
---

# 第 14 章　索引 {#第14章-索引}

<div class="chap-en">Chapter 14 · Indexing</div>

<div class="chap-meta"><span>约 3.3 万字</span><span>阅读约 77 分钟</span><span>图 25 · 表 3</span></div>

> 原书章节：第 14 章 Indexing（《Database System Concepts》第 7 版）
>
> 术语约定：专业术语首次出现时以“中文（English）”标注，其后按附录术语表统一；SQL、伪代码、变量名、系统名保留原文。

!!! abstract "本章导读"
    本章按下列线索展开：

    1. **为什么需要索引**：14.1 说明索引的作用、评价一种索引技术时看哪些指标（访问类型、访问时间、插入时间、删除时间、空间开销），并给出搜索码的定义。
    2. **两种基础的有序索引**：14.2 讲稠密索引与稀疏索引的取舍、多级索引、索引更新、辅助索引以及复合搜索码上的索引。
    3. **B+ 树这条主线**：14.3–14.4 讲 B+ 树的结构、查询与更新，并延伸到文件组织、辅助索引与记录重定位、字符串索引、批量装载、B 树、闪存与主存中的索引。
    4. **其余索引技术**：14.5–14.10 覆盖散列索引、多键访问与覆盖索引、索引的创建、写优化的 LSM 树与缓冲树、位图索引，以及空间数据与时态数据的索引。
    5. **小结**：14.11 归纳全章要点。

许多查询只涉及文件中很小一部分记录。例如，“找出物理系的所有教师”或“找出 ID 为 22201 的学生已获得的总学分数”这样的查询，只涉及 instructor 或 student 记录中的一小部分。系统若为了检查 dept_name 的值是否为“Physics”而读取 instructor 关系中的每个元组，效率是很低的；同样，为了找出 ID 为“22201”的那一个元组而读取整个 student 关系，效率也很低。理想情况下，系统应当能够直接定位这些记录。为了支持这类访问形式，我们设计与文件相关联的附加结构。

<div class="chapter-map-note">本章篇幅较长，正文已按小节分页，当前页只加载本章开头内容。可按原书顺序阅读，也可直接跳到需要的小节。</div>
<nav class="chapter-parts" aria-label="本章分节阅读">
<div class="chapter-part-pair">
<a class="chapter-part-main" href="141-基本概念/"><span class="part-no">14.1</span><span class="part-title">基本概念</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="142-有序索引/"><span class="part-no">14.2</span><span class="part-title">有序索引</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="143-b-树索引文件/"><span class="part-no">14.3</span><span class="part-title">B+ 树索引文件</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="144-b-树的扩展/"><span class="part-no">14.4</span><span class="part-title">B+ 树的扩展</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="145-散列索引/"><span class="part-no">14.5</span><span class="part-title">散列索引</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="146-多键访问/"><span class="part-no">14.6</span><span class="part-title">多键访问</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="147-索引的创建/"><span class="part-no">14.7</span><span class="part-title">索引的创建</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="148-写优化的索引结构/"><span class="part-no">14.8</span><span class="part-title">写优化的索引结构</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="149-位图索引/"><span class="part-no">14.9</span><span class="part-title">位图索引</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="1410-空间数据与时态数据的索引/"><span class="part-no">14.10</span><span class="part-title">空间数据与时态数据的索引</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="1411-小结/"><span class="part-no">14.11</span><span class="part-title">小结</span><span class="part-kind">正文</span></a>
</div>
</nav>



<script type="application/json" id="book-chapter-anchor-map">{"141-基本概念":{"page":"141-基本概念/","anchor":"141-基本概念"},"142-有序索引":{"page":"142-有序索引/","anchor":"142-有序索引"},"1421-稠密索引与稀疏索引":{"page":"142-有序索引/","anchor":"1421-稠密索引与稀疏索引"},"1422-多级索引":{"page":"142-有序索引/","anchor":"1422-多级索引"},"1423-索引更新":{"page":"142-有序索引/","anchor":"1423-索引更新"},"14231-插入":{"page":"142-有序索引/","anchor":"14231-插入"},"14232-删除":{"page":"142-有序索引/","anchor":"14232-删除"},"1424-辅助索引":{"page":"142-有序索引/","anchor":"1424-辅助索引"},"1425-多码上的索引":{"page":"142-有序索引/","anchor":"1425-多码上的索引"},"143-b-树索引文件":{"page":"143-b-树索引文件/","anchor":"143-b-树索引文件"},"1431-b-树的结构":{"page":"143-b-树索引文件/","anchor":"1431-b-树的结构"},"1432-b-树上的查询":{"page":"143-b-树索引文件/","anchor":"1432-b-树上的查询"},"1433-b-树上的更新":{"page":"143-b-树索引文件/","anchor":"1433-b-树上的更新"},"14331-插入":{"page":"143-b-树索引文件/","anchor":"14331-插入"},"14332-删除":{"page":"143-b-树索引文件/","anchor":"14332-删除"},"1434-b-树更新的复杂性":{"page":"143-b-树索引文件/","anchor":"1434-b-树更新的复杂性"},"1435-非唯一搜索码":{"page":"143-b-树索引文件/","anchor":"1435-非唯一搜索码"},"144-b-树的扩展":{"page":"144-b-树的扩展/","anchor":"144-b-树的扩展"},"1441-b-树文件组织":{"page":"144-b-树的扩展/","anchor":"1441-b-树文件组织"},"1442-辅助索引与记录重定位":{"page":"144-b-树的扩展/","anchor":"1442-辅助索引与记录重定位"},"1443-字符串的索引":{"page":"144-b-树的扩展/","anchor":"1443-字符串的索引"},"1444-b-树索引的批量装载":{"page":"144-b-树的扩展/","anchor":"1444-b-树索引的批量装载"},"1445-b-树索引文件":{"page":"144-b-树的扩展/","anchor":"1445-b-树索引文件"},"1446-闪存上的索引":{"page":"144-b-树的扩展/","anchor":"1446-闪存上的索引"},"1447-主存中的索引":{"page":"144-b-树的扩展/","anchor":"1447-主存中的索引"},"145-散列索引":{"page":"145-散列索引/","anchor":"145-散列索引"},"146-多键访问":{"page":"146-多键访问/","anchor":"146-多键访问"},"1461-使用多个单键索引":{"page":"146-多键访问/","anchor":"1461-使用多个单键索引"},"1462-多码上的索引":{"page":"146-多键访问/","anchor":"1462-多码上的索引"},"1463-覆盖索引":{"page":"146-多键访问/","anchor":"1463-覆盖索引"},"147-索引的创建":{"page":"147-索引的创建/","anchor":"147-索引的创建"},"148-写优化的索引结构":{"page":"148-写优化的索引结构/","anchor":"148-写优化的索引结构"},"1481-lsm-树":{"page":"148-写优化的索引结构/","anchor":"1481-lsm-树"},"1482-缓冲树":{"page":"148-写优化的索引结构/","anchor":"1482-缓冲树"},"149-位图索引":{"page":"149-位图索引/","anchor":"149-位图索引"},"1410-空间数据与时态数据的索引":{"page":"1410-空间数据与时态数据的索引/","anchor":"1410-空间数据与时态数据的索引"},"14101-空间数据的索引":{"page":"1410-空间数据与时态数据的索引/","anchor":"14101-空间数据的索引"},"14102-时态数据的索引":{"page":"1410-空间数据与时态数据的索引/","anchor":"14102-时态数据的索引"},"1411-小结":{"page":"1411-小结/","anchor":"1411-小结"}}</script>
