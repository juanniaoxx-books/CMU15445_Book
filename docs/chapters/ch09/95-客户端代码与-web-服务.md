---
title: "9.5 客户端代码与 Web 服务"
---

<div class="section-context"><a class="section-back" href="../"><span aria-hidden="true">←</span> 第 9 章目录</a><span>第 9 章 应用开发</span></div>

# 9.5 客户端代码与 Web 服务 {#95-客户端代码与-web-服务}

<div class="chap-meta section-meta"><span>约 5182 字</span><span>阅读约 12 分钟</span><span>图 1</span></div>

当今使用最广泛的两类用户界面，是 Web 界面和移动应用界面。

早期的 Web 浏览器只能显示 HTML 代码，页面上显示什么、能怎么交互，完全由服务器决定。但人们很快就感到需要让代码在浏览器上运行。**客户端脚本语言**（client-side scripting language）就是为在客户端的 Web 浏览器上执行而设计的语言。这类脚本语言的主要动机，是与用户灵活地交互，提供超出 HTML 和 HTML 表单那点有限的交互能力之外的特性。此外，与把每次交互都送到服务器端处理、等服务器算完再把整页发回来相比，在客户端执行程序可以大大加快交互速度：不必往返网络，界面就能立刻作出响应。

JavaScript 语言是迄今为止使用最广泛的客户端脚本语言。当前这一代 Web 界面大量使用 JavaScript 脚本语言来构造复杂的用户界面。

任何客户端界面都需要向后端存放和取回数据。直接访问数据库不是一个好主意，因为这样做不仅暴露了底层细节，还把数据库暴露在攻击之下。作为替代，后端通过 Web 服务提供存放和取回数据的访问途径。我们在 9.5.2 节讨论 Web 服务。

移动应用使用非常广泛，面向移动设备的用户界面在今天非常重要。虽然本书不涉及移动应用的开发，但我们在 9.5.4 节给出一些移动应用开发框架的指引。

## 9.5.1 JavaScript {#951-javascript}

JavaScript 可用于多种任务，包括校验、灵活的用户界面以及与 Web 服务的交互，下面分别介绍。

### 9.5.1.1 输入校验 {#9511-输入校验}

用 JavaScript 编写的函数可以对用户输入执行错误检查（也就是**校验**，validation），例如检查日期字符串的格式是否正确，或者检查输入的值（例如年龄）是否落在合适的范围内。这些检查是在数据被输入时就在浏览器上进行的，甚至早于数据被发送到 Web 服务器，因此用户不必等一次网络往返就能看到错误提示。

采用 HTML5 时，许多校验约束可以作为 `input` 标签的一部分直接指定。例如，下面的 HTML 代码：

```html
<input type="number" name="credits" size="2" min="1" max="15">
```

这段代码确保参数 “credits” 的输入是 1 到 15 之间的一个数。至于更复杂的、用 HTML5 特性无法完成的校验，最好用 JavaScript 来做，例如检查两个日期谁先谁后，或者把输入的取值与另一处的取值作对照。

图 9.11 给出了一个表单的示例，其中用一个 JavaScript 函数来校验表单输入。该函数在 HTML 文档的 head 部分声明。这个表单接收一个起始日期和一个结束日期。

```html
<html>
<head>
<script type="text/javascript">
function validate() {
    var startdate = new Date(document.getElementById("start").value);
    var enddate = new Date(document.getElementById("end").value);
    if(startdate > enddate) {
        alert("Start date is > end date");
        return false;
    }
}
</script>
</head>
<body>
<form action="submitDates" onsubmit="return validate()">
Start Date: <input type="date" id="start"><br />
End Date : <input type="date" id="end"><br />
<input type="submit" value="Submit">
</form>
</body>
</html>
```

<p class="book-caption">图 9.11　用 JavaScript 校验表单输入的示例。</p>

校验函数确保起始日期不晚于结束日期。`form` 标签指定在提交表单时调用这个校验函数。如果校验失败，就向用户显示一个警告框；如果校验成功，表单就提交给服务器。注意 `onsubmit` 的返回值：处理函数返回 `false` 时，浏览器会取消这次提交，页面不跳转；返回其他值时才真正把表单发送出去。

!!! warning "客户端校验不能替代服务器端校验"
    图 9.11 中的校验只在浏览器里执行。用户可以关闭 JavaScript，也可以绕开表单直接构造 HTTP 请求，因此任何影响数据正确性或安全性的检查，都必须在服务器端（或者由数据库的完整性约束）再执行一遍。客户端校验的价值在于尽早发现错误、改善使用体验，而不是保证数据合法。

### 9.5.1.2 响应式用户界面 {#9512-响应式用户界面}

JavaScript 最重要的好处，是能够在浏览器内用它创建响应性很高的用户界面——所谓响应性高，是指用户一操作，界面就能立刻给出反馈，不必等整页刷新。构建这类用户界面的关键，是能够用 JavaScript 动态修改正在显示的 HTML 代码。

浏览器把 HTML 代码解析为一种内存中的树结构：页面上的每个元素、每段文本，都是这棵树上的一个节点。这种结构由称为**文档对象模型**（Document Object Model，DOM）的标准定义。JavaScript 代码可以修改这棵树结构，以此完成某些操作。例如，假设用户需要输入若干行数据，比如一张账单中的多个条目。此时可以用一个含文本框和其他表单输入手段的表格来收集用户输入。该表格可以有一个默认的行数，但如果需要更多行，用户可以点击一个标有（例如）“Add Item” 的按钮。这个按钮可以设置为调用一个 JavaScript 函数，由该函数在表格中增加一行，从而修改 DOM 树。

虽然 JavaScript 语言已经标准化，但不同浏览器之间仍然存在差异，尤其是在 DOM 模型的细节上：同样一个页面元素，在不同浏览器里的取法和行为可能并不一样。因此，在一台浏览器上能用的 JavaScript 代码，在另一台上未必能用。为避免这类问题，最好使用 JavaScript 库，例如 jQuery 库，它允许以与浏览器无关的方式编写代码。在库的内部，函数可以判断当前使用的是哪种浏览器，并向浏览器发送相应生成的 JavaScript。

像 jQuery 这样的 JavaScript 库提供了许多现成的界面元素，例如菜单、选项卡、滑块之类的小部件，以及自动补全之类的特性，它们都可以直接用库函数创建和执行。

HTML5 标准支持许多实现丰富用户交互的特性，包括拖放，以及地理位置（在用户许可下把用户的位置提供给应用，从而可以按位置定制数据/界面）。HTML5 还支持**服务器端事件**（Server-Side Events，SSE），它允许后端在某个事件发生时通知前端。

### 9.5.1.3 与 Web 服务交互 {#9513-与-web-服务交互}

如今，JavaScript 被广泛用于创建动态网页，所用的是几种合起来称为 **Ajax** 的技术。用 JavaScript 编写的程序可以异步地与 Web 服务器通信：所谓异步，就是在后台通信，请求发出去之后用户仍可继续操作页面，不会被阻塞；等数据取回之后，再把它显示出来。8.1.2 节介绍的 **JavaScript 对象表示法**（JavaScript Object Notation，JSON）是传输数据时使用最广的数据格式，不过 XML 等其他格式也有人使用。

上述任务所需的代码运行在应用服务器上，它的作用是把数据发送给 JavaScript 代码，再由后者把数据渲染到浏览器上。这类后端服务扮演着可被调用以取得所需数据的函数的角色，它们称为 **Web 服务**（web service）。这样的服务可以用 Java Servlet、Python 或许多其他语言框架来实现。

作为使用 Ajax 的一个例子，考虑许多 Web 应用都实现的自动补全特性。当用户在文本框中输入一个值时，系统就对正在输入的值提示可能的补全。当候选值很多、用下拉列表不现实时，这种自动补全对于帮助用户选值非常有用，许多网站搜索框里一输入就弹出的候选列表，背后就是这套机制。像 jQuery 这样的库通过把一个函数关联到文本框上来支持自动补全；该函数接受框中已经输入的部分内容，连接 Web 后端取得可能的补全，再把这些补全作为建议显示出来。

图 9.12 中的 JavaScript 代码使用 jQuery 库实现自动补全，并使用 jQuery 库的 DataTables 插件以表格形式显示数据。这段 HTML 代码中有一个用于输入名字的文本框，其 `id` 属性被设为 `name`。脚本用 jQuery 的 `$("#name")` 语法找到 id 为 “name” 的文本框对应的 DOM 节点，然后把 jQuery 库的自动补全函数关联到该节点上。传给该函数的属性 `source` 指明为取得自动补全取值而必须调用的 Web 服务。我们假定已经定义了 Servlet `/autocomplete_name`，它接受参数 `term`，其中含有用户迄今（甚至在用户仍在输入时）键入的字母。该 Servlet 应当返回一个 JSON 数组，数组中的学生/教师名字与 `term` 参数中的字母相匹配。

这段 JavaScript 代码还说明了如何从 Web 服务取回数据并加以显示。我们的示例代码使用 DataTables 这个 jQuery 插件；除此之外，还有许多别的库可用于显示表格数据。我们假定图中未给出的 Servlet `person_query_ajax` 返回具有给定名字的学生或教师的 ID、姓名和系名，如我们先前在图 9.7 中所见，但以 JSON 编码为一个对象，该对象带有属性 `data`，其中含有一个行数组；每一行是一个 JSON 对象，带有属性 `id`、`name` 和 `dept_name`。

```html
<html><head>
<script src="https://code.jquery.com/jquery-3.3.1.js"></script>
<script src="https://cdn.datatables.net/1.10.19/js/jquery.dataTables.min.js"></script>
<script src="https://code.jquery.com/ui/1.12.1/jquery-ui.min.js"></script>
<script src="https://cdn.datatables.net/1.10.19/js/jquery.dataTables.min.js"></script>
<link rel="stylesheet"
      href="https://code.jquery.com/ui/1.12.1/themes/base/jquery-ui.css" />
<link rel="stylesheet"
      href="https://cdn.datatables.net/1.10.19/css/jquery.dataTables.min.css"/>
<script>
var myTable;
$(document).ready(function() {
    $("#name").autocomplete({ source: "/autocomplete_name" });
    myTable = $("#personTable").DataTable({
        columns: [{data:"id"}, {data:"name"}, {data:"dept_name"}]
    });
});
function loadTableAsync() {
    var params = {persontype: $("#persontype").val(), name: $("#name").val()};
    var url = "/person_query_ajax?" + jQuery.param(params);
    myTable.ajax.url(url).load();
}
</script>
</head><body>
Search for:
<select id="persontype">
<option value="student" selected>Student </option>
<option value="instructor"> Instructor </option>
</select><br>
Name: <input type=text size=20 id="name">
<button onclick="loadTableAsync()"> Show details </button>
<table id="personTable" border="1">
<thead>
<tr><th>ID</th><th>Name</th><th>Dept. Name</th></tr>
</thead>
</table>
</body></html>
```

<p class="book-caption">图 9.12　使用 JavaScript 与 Ajax 的 HTML 页面。</p>

以 `myTable` 开头的那一行，说明了 jQuery 插件 DataTable 如何与图中后面出现的那个 HTML 表格相关联，后者的标识符是 `personTable`。当点击按钮 “Show details” 时，函数 `loadTableAsync()` 被调用。该函数首先创建一个 URL 字符串 `url`，用来调用 `person_query_ajax`，并给出 `persontype` 与 `name` 的取值。在 `myTable` 上调用 `ajax.url(url).load()`，会用从上述 URL 的 Web 服务取回的 JSON 数据填充表格的各行。这一过程是异步的；也就是说，函数立即返回，但当数据取回之后，表格的各行就被返回的数据填充。`jQuery.param()` 的作用，是把参数对象串接成 `persontype=student&name=Brown` 这样的查询串，接在 URL 的问号之后。

图 9.13 是浏览器显示图 9.12 中代码所生成结果的截图。

<figure class="book-figure">
  <img class="zoomable" src="../../../images/ch09/fig-9-13.png" alt="图 9.13 图 9.12 生成的显示效果截图。" loading="lazy" decoding="async">
  <figcaption>图 9.13　图 9.12 生成的显示效果截图。</figcaption>
</figure>

作为使用 Ajax 的另一个例子，考虑这样一个网站：它的表单让你选择一个国家，选定国家之后，你就可以从该国的州列表中选一个州。在选定国家之前，州的下拉列表是空的。Ajax 框架使得在选定国家时可以在后台从网站下载州列表，而列表一取回就加入下拉列表，于是就可以选州了。

## 9.5.2 Web 服务 {#952-web-服务}

**Web 服务**是一种可以通过 Web 调用的应用组件，它实际上就像一个应用编程接口。一个 Web 服务请求用 HTTP 协议发送出去，在应用服务器上执行，结果再送回调用它的程序。调用方不必知道对方是用什么语言写的、跑在哪台机器上，只要按约定的 URL 和参数格式把请求发出去即可。

实现 Web 服务有两种广泛使用的做法。较简单的一种称为**表述性状态转移**（Representation State Transfer，REST），其中 Web 服务函数调用是通过向应用服务器上某个 URL 发出标准 HTTP 请求来执行的，参数则作为标准 HTTP 请求参数发送。应用服务器执行该请求（这可能涉及更新服务器上的数据库），生成并编码结果，再把结果作为该 HTTP 请求的结果返回。如今对结果使用最广的编码是 JSON 表示，不过我们先前在 8.1.3 节见到的 XML 也有人使用。请求方解析返回的页面，以取得返回的数据；对调用方来说，拿到的就是一个普通的 HTTP 响应，与取一个网页并没有本质区别。

在许多使用这类 RESTful Web 服务（即使用 REST 的 Web 服务，RESTful 就是“符合 REST 风格”的意思）的应用中，请求方就是运行在 Web 浏览器中的 JavaScript 代码；这段代码用函数调用的结果去更新浏览器屏幕。例如，当你在 Web 地图界面上滚动显示时，需要新显示出来的那部分地图，就可以由 JavaScript 代码通过 RESTful 接口取回，然后显示在屏幕上。

虽然有些 Web 服务没有公开文档、只在特定应用内部使用，但另一些 Web 服务的接口是有文档的，任何应用都可以使用。这类服务可能允许不受限制地使用，可能要求用户先登录才能访问，也可能要求用户或应用开发者向 Web 服务提供方付费，以获得使用该服务的权利。

如今可用的 RESTful Web 服务种类极多，大多数前端应用都使用一个或多个这类服务来完成后端活动。例如，你的基于 Web 的电子邮件系统、你的社交媒体网页或者你的基于 Web 的地图服务，几乎肯定是用 JavaScript 代码来渲染的，并且会使用后端 Web 服务来取数据以及完成更新。同样，任何在后端存放数据的移动应用，几乎肯定要使用 Web 服务来取数据和完成更新。

Web 服务在后端也越来越多地被使用，以便利用其他后端系统所提供的功能。例如，基于 Web 的存储系统提供用于存放和取回数据的 Web 服务 API；这类服务由 Amazon S3、Google Cloud Storage 和 Microsoft Azure 等众多提供方提供。它们很受应用开发者欢迎，因为它们允许存放极大量的数据，并且每秒支持极大量的操作，可扩展性远远超出集中式数据库所能支持的程度，开发者不必自己搭建机房，也不必为容量规划操心。

还有更多这类 Web 服务 API。例如，文本转语音、语音识别和视觉 Web 服务 API，使开发者只需极少的开发工作，就能构建出包含语音和图像识别的应用。

另一种更复杂、使用也不那么广泛的做法，有时称为“大 Web 服务”（Big Web Services）。它对参数和结果都使用 XML 编码，用一种专门的语言给出 Web API 的形式化定义，并使用构建在 HTTP 协议之上的协议层。两种做法面对的场景不同，并不是新的一定比旧的好。

## 9.5.3 断开连接时的操作 {#953-断开连接时的操作}

许多应用希望即使在客户端与应用服务器断开连接时，也能支持某些操作。例如，学生可能希望即使笔记本电脑已经断网，也能把一份申请表填完，并在重新连上网络后把它保存回去。再如，如果电子邮件客户端是作为 Web 应用构建的，用户可能希望即使笔记本断网也能撰写邮件，并在重新连上后把它发出去。构建这样的应用，需要客户端机器上的本地存储：数据先落在本地，等网络恢复之后再同步回服务器。

HTML5 标准支持**本地存储**（local storage），可以用 JavaScript 访问。下面的代码：

```javascript
if (typeof(Storage) !== "undefined") { // 浏览器支持本地存储
    ...
}
```

检查浏览器是否支持本地存储。如果支持，就可以用下列函数存放、装入或删除给定键对应的值；如果不支持，这段代码就被跳过，应用只能退回服务器端保存。

```javascript
localStorage.setItem(key, value)
localStorage.getItem(key)
localStorage.deleteItem(key)
```

为避免存放过多数据，浏览器可能限制一个网站最多只能存放一定量的数据；默认上限通常是 5 MB。

上述接口只允许存放/取回键/值对。取回时必须提供键；否则就必须扫描整个键/值对集合，才能找到所需的值。换句话说，这种存储只适合按键直接查，不适合按内容筛选。应用可能需要存放按多个属性索引的元组，以便能高效地按其中任一属性的值来访问。HTML5 支持 IndexedDB，它允许存放带多属性索引的 JSON 对象。IndexedDB 还支持模式版本，并允许开发者提供代码，把数据从一个模式版本迁移到下一个版本。

## 9.5.4 移动应用平台 {#954-移动应用平台}

移动应用（简称移动 app）如今使用广泛，它们构成了很大一类用户的主要用户界面。如今使用最广的两个移动平台是 Android 和 iOS。这两个平台都提供了构建带图形用户界面的应用的方式，这些界面是为小型触摸屏设备量身定制的。图形用户界面提供菜单、列表、按钮、复选框、进度条等多种标准 GUI 特性，以及显示文本、图像和视频的能力。

移动应用可以一次下载下来、长期存放在设备上，以后再使用。因此，用户可以在连接高速网络时把应用下载好，然后在速度较低的网络上使用这个应用。相比之下，Web 应用可能在被使用时才下载，当用户连接的是速度较低的网络、或者数据传输费用昂贵的网络时，这会导致大量的数据传输。此外，与 Web 应用相比，移动应用可以更好地针对小尺寸设备进行调整，其用户界面在小设备上也能很好地工作。移动应用还可以编译为机器码，因而比 Web 应用功耗更低。更重要的是，与（上一代）Web 应用不同，移动应用可以在本地存放数据，从而支持离线使用。进一步说，移动应用有发展成熟的授权模型，使其在用户授权之下可以使用位置、摄像头、联系人等信息和设备特性。

然而，使用移动应用界面的缺点之一，是为 Android 平台编写的代码只能在该平台上运行，不能在 iOS 上运行，反之亦然。结果，开发者被迫把每个应用写两遍，一遍给 Android，一遍给 iOS；除非他们决定完全放弃其中一个平台，而这并不太可取。两套代码意味着加倍的开发量与维护成本，两个版本的行为也容易渐渐不一致。

能够创建这样的应用——同一份高层代码既可在 Android 上运行、又可在 iOS 上运行——显然非常重要。Facebook 开发的、基于 JavaScript 的 React Native 框架，以及 Google 开发的、基于 Dart 语言的 Flutter 框架，就是为支持跨平台开发而设计的。（Dart 是一门为开发用户界面而优化的语言，提供异步函数调用、作用于流上的函数等特性。）这两个框架都允许把应用代码的很大一部分在 Android 和 iOS 上共用，但某些功能如果在框架的平台无关部分中不受支持，也可以做成与底层平台相关的。

随着高速移动网络的普及，用移动应用取代 Web 应用的某些动机（例如能够提前下载）已不再那么重要。新一代 Web 应用称为**渐进式 Web 应用**（Progressive Web App，PWA），它把移动应用与 Web 应用的优点结合起来，使用正日益增多。这类应用用 JavaScript 和 HTML5 构建，并针对移动设备做了调整，用户用浏览器打开即可使用，不必经过应用商店分发。

PWA 的一项关键使能特性，是 HTML5 对本地数据存储的支持，它使应用即使在设备离线时也能使用。所谓使能特性，就是缺了它这件事根本做不成的那种底层支持。另一项使能特性是对 JavaScript 代码编译的支持；编译只限于遵循受限语法的代码，因为编译任意的 JavaScript 代码并不现实。这种编译通常是即时（just-in-time）进行的，也就是说，当代码需要执行时才进行编译，或者在代码已经执行过多次之后进行编译。因此，只要用允许编译的那些 JavaScript 特性来编写 Web 应用中 CPU 负担重的部分，就能确保代码在移动设备上以高效利用 CPU 和能源的方式执行。

PWA 还利用 HTML5 的**服务工作线程**（service worker），它允许脚本在浏览器后台运行，与网页相互独立。这类服务工作线程可以用来在本地存储与 Web 服务之间执行后台同步操作，也可以用来接收后端服务发来的通知或推送通知。HTML5 还允许应用取得设备位置（在用户授权之后），使 PWA 能够使用位置信息。

因此，PWA 的使用很可能越来越多，取代移动应用的许多（但肯定不是全部）用例。

<nav class="section-pager" aria-label="章节翻页">
<a class="section-pager__link section-pager__prev" href="../94-其他服务器端框架/"><span>上一页 <span aria-hidden="true">←</span></span><strong>9.4 其他服务器端框架</strong></a>
<a class="section-pager__link section-pager__next" href="../96-应用体系结构/"><span>下一页 <span aria-hidden="true">→</span></span><strong>9.6 应用体系结构</strong></a>
</nav>
