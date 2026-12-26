---
title: "第 9 章 应用开发"
---

# 第 9 章　应用开发 {#第9章-应用开发}

<div class="chap-en">Chapter 9 · Application Development</div>

<div class="chap-meta"><span>约 3.2 万字</span><span>阅读约 74 分钟</span><span>图 6</span></div>

> 原书章节：第 9 章 Application Development（《Database System Concepts》第 7 版）  
> 术语约定：专业术语首次出现时以「中文（English）」标注，其后按附录术语表统一；SQL、伪代码、变量名、系统名保留原文。

!!! abstract "本章导读"
    本章讨论怎样用数据库构建应用，围绕“请求如何从界面走到数据、又怎样安全地返回”这条主线展开：

    1. **应用与界面**：9.1 说明应用程序的组成、两层与三层结构的差别，以及 Web 与移动应用两类界面。
    2. **Web 基础**：9.2 讲 URL、HTTP 请求与响应、HTML 表单、Cookie 与会话。
    3. **服务端**：9.3 用 Java Servlet 展示服务端程序如何接收请求、查询数据库并生成页面；9.4 介绍 JSP、Django 等其他框架；9.6 归纳 Web 应用的体系结构。
    4. **客户端与 Web 服务**：9.5 讲 JavaScript、DOM、Ajax 以及 SOAP、REST 风格的 Web 服务。
    5. **性能与安全**：9.7 讨论连接池、缓存与并行处理；9.8 讨论 SQL 注入、跨站脚本与请求伪造、口令、认证与授权、审计与隐私；9.9 讨论加密、数字签名与数字证书在应用中的用法。

几乎所有的数据库使用都发生在应用程序内部。相应地，用户与数据库的交互几乎都是间接的，要经由应用程序。

本章研究构建应用所用的工具与技术，重点是那些用数据库存取数据的交互式应用。

任何以用户为中心的应用，关键要求之一是良好的用户界面。今天，数据库应用最常见的两类用户界面是 Web 界面与移动应用界面。

本章开头先介绍应用程序与用户界面（9.1 节）、Web 技术（9.2 节）。然后讨论 Web 应用的开发：后端使用广泛采用的 Java Servlet 技术（9.3 节），以及其他框架（9.4 节）。用 JavaScript 或移动应用技术实现的客户端代码，对于构建响应迅速的用户界面至关重要，我们讨论其中的一些技术（9.5 节）。之后概述 Web 应用体系结构（9.6 节），并讨论构建大型 Web 应用时的性能问题（9.7 节）。最后讨论应用安全问题（9.8 节）以及加密及其在应用中的使用（9.9 节），这些对于让应用能够抵御攻击至关重要。

<div class="chapter-map-note">本章篇幅较长，正文已按小节分页，当前页只加载本章开头内容。可按原书顺序阅读，也可直接跳到需要的小节。</div>
<nav class="chapter-parts" aria-label="本章分节阅读">
<div class="chapter-part-pair">
<a class="chapter-part-main" href="91-应用程序与用户界面/"><span class="part-no">9.1</span><span class="part-title">应用程序与用户界面</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="92-web-基础/"><span class="part-no">9.2</span><span class="part-title">Web 基础</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="93-servlet/"><span class="part-no">9.3</span><span class="part-title">Servlet</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="94-其他服务器端框架/"><span class="part-no">9.4</span><span class="part-title">其他服务器端框架</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="95-客户端代码与-web-服务/"><span class="part-no">9.5</span><span class="part-title">客户端代码与 Web 服务</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="96-应用体系结构/"><span class="part-no">9.6</span><span class="part-title">应用体系结构</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="97-应用性能/"><span class="part-no">9.7</span><span class="part-title">应用性能</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="98-应用安全/"><span class="part-no">9.8</span><span class="part-title">应用安全</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="99-加密及其应用/"><span class="part-no">9.9</span><span class="part-title">加密及其应用</span><span class="part-kind">正文</span></a>
</div>
<div class="chapter-part-pair">
<a class="chapter-part-main" href="910-小结/"><span class="part-no">9.10</span><span class="part-title">小结</span><span class="part-kind">正文</span></a>
</div>
</nav>



<script type="application/json" id="book-chapter-anchor-map">{"91-应用程序与用户界面":{"page":"91-应用程序与用户界面/","anchor":"91-应用程序与用户界面"},"92-web-基础":{"page":"92-web-基础/","anchor":"92-web-基础"},"921-统一资源定位符":{"page":"92-web-基础/","anchor":"921-统一资源定位符"},"922-超文本标记语言":{"page":"92-web-基础/","anchor":"922-超文本标记语言"},"923-web-服务器与会话":{"page":"92-web-基础/","anchor":"923-web-服务器与会话"},"93-servlet":{"page":"93-servlet/","anchor":"93-servlet"},"931-servlet-示例":{"page":"93-servlet/","anchor":"931-servlet-示例"},"932-servlet-会话":{"page":"93-servlet/","anchor":"932-servlet-会话"},"933-servlet-生命周期":{"page":"93-servlet/","anchor":"933-servlet-生命周期"},"934-应用服务器":{"page":"93-servlet/","anchor":"934-应用服务器"},"94-其他服务器端框架":{"page":"94-其他服务器端框架/","anchor":"94-其他服务器端框架"},"941-服务器端脚本":{"page":"94-其他服务器端框架/","anchor":"941-服务器端脚本"},"9411-java-server-pages":{"page":"94-其他服务器端框架/","anchor":"9411-java-server-pages"},"9412-php":{"page":"94-其他服务器端框架/","anchor":"9412-php"},"942-web-应用框架":{"page":"94-其他服务器端框架/","anchor":"942-web-应用框架"},"943-django-框架":{"page":"94-其他服务器端框架/","anchor":"943-django-框架"},"95-客户端代码与-web-服务":{"page":"95-客户端代码与-web-服务/","anchor":"95-客户端代码与-web-服务"},"951-javascript":{"page":"95-客户端代码与-web-服务/","anchor":"951-javascript"},"9511-输入校验":{"page":"95-客户端代码与-web-服务/","anchor":"9511-输入校验"},"9512-响应式用户界面":{"page":"95-客户端代码与-web-服务/","anchor":"9512-响应式用户界面"},"9513-与-web-服务交互":{"page":"95-客户端代码与-web-服务/","anchor":"9513-与-web-服务交互"},"952-web-服务":{"page":"95-客户端代码与-web-服务/","anchor":"952-web-服务"},"953-断开连接时的操作":{"page":"95-客户端代码与-web-服务/","anchor":"953-断开连接时的操作"},"954-移动应用平台":{"page":"95-客户端代码与-web-服务/","anchor":"954-移动应用平台"},"96-应用体系结构":{"page":"96-应用体系结构/","anchor":"96-应用体系结构"},"961-业务逻辑层":{"page":"96-应用体系结构/","anchor":"961-业务逻辑层"},"962-数据访问层与对象-关系映射":{"page":"96-应用体系结构/","anchor":"962-数据访问层与对象-关系映射"},"9621-hibernate-orm":{"page":"96-应用体系结构/","anchor":"9621-hibernate-orm"},"9622-django-orm":{"page":"96-应用体系结构/","anchor":"9622-django-orm"},"97-应用性能":{"page":"97-应用性能/","anchor":"97-应用性能"},"971-通过缓存减少开销":{"page":"97-应用性能/","anchor":"971-通过缓存减少开销"},"972-并行处理":{"page":"97-应用性能/","anchor":"972-并行处理"},"98-应用安全":{"page":"98-应用安全/","anchor":"98-应用安全"},"981-sql-注入":{"page":"98-应用安全/","anchor":"981-sql-注入"},"982-跨站脚本与请求伪造":{"page":"98-应用安全/","anchor":"982-跨站脚本与请求伪造"},"983-口令泄露":{"page":"98-应用安全/","anchor":"983-口令泄露"},"984-应用级认证":{"page":"98-应用安全/","anchor":"984-应用级认证"},"985-应用级授权":{"page":"98-应用安全/","anchor":"985-应用级授权"},"986-审计追踪":{"page":"98-应用安全/","anchor":"986-审计追踪"},"987-隐私":{"page":"98-应用安全/","anchor":"987-隐私"},"99-加密及其应用":{"page":"99-加密及其应用/","anchor":"99-加密及其应用"},"991-加密技术":{"page":"99-加密及其应用/","anchor":"991-加密技术"},"992-数据库对加密的支持":{"page":"99-加密及其应用/","anchor":"992-数据库对加密的支持"},"993-加密与认证":{"page":"99-加密及其应用/","anchor":"993-加密与认证"},"9931-数字签名":{"page":"99-加密及其应用/","anchor":"9931-数字签名"},"9932-数字证书":{"page":"99-加密及其应用/","anchor":"9932-数字证书"},"910-小结":{"page":"910-小结/","anchor":"910-小结"}}</script>
