---
title: "9.2 Web 基础"
---

<div class="section-context"><a class="section-back" href="../"><span aria-hidden="true">←</span> 第 9 章目录</a><span>第 9 章 应用开发</span></div>

# 9.2 Web 基础 {#92-web-基础}

<div class="chap-meta section-meta"><span>约 3165 字</span><span>阅读约 7 分钟</span><span>图 4</span></div>

本节回顾万维网（World Wide Web）背后的一些基础技术，供不熟悉 Web 底层技术的读者阅读。

## 9.2.1 统一资源定位符 {#921-统一资源定位符}

**统一资源定位符**（uniform resource locator，URL）是 Web 上每个可以访问的文档的全局唯一名字。URL 的一个例子是：

`http://www.acm.org/sigmod`

URL 的第一部分指明该文档应当以何种方式访问：`http` 表示该文档要通过**超文本传输协议**（HyperText Transfer Protocol，HTTP）访问，这是一种用来传送 HTML 文档的协议；`https` 则表示必须使用 HTTP 协议的安全版本，这也是如今更可取的访问方式。URL 的第二部分给出某台运行 Web 服务器的机器的名字。URL 的其余部分，则是文件在这台机器上的路径名，或者是该机器中某个文档的其他唯一标识。

URL 中也可以包含位于 Web 服务器机器上的某个程序的标识，以及要传给该程序的参数。这类 URL 的一个例子是

`https://www.google.com/search?q=silberschatz`

这个 URL 表示：应当在服务器 www.google.com 上执行程序 search，并把参数 q=silberschatz 传给它。收到对这类 URL 的请求之后，Web 服务器就用给定的参数执行该程序。程序把一份 HTML 文档返回给 Web 服务器，Web 服务器再把它送回前端。

## 9.2.2 超文本标记语言 {#922-超文本标记语言}

图 9.1 是用 HTML 格式表示的一张表的例子，图 9.2 则展示了浏览器根据该表的 HTML 表示所生成的显示结果。这段 HTML 源码用到了少数几个 HTML 标签（tag）。每个 HTML 页面都应当包含在一个 `html` 标签之中，页面的主体则包含在 `body` 标签之中。表格由 `table` 标签指明，表格中包含由 `tr` 标签指明的行。表格的表头行中，表头单元格由 `th` 标签指明；普通行中，单元格由 `td` 标签指明。这里不再更详细地讨论这些标签；包含更详细 HTML 描述的参考文献，见文献注释。

```html
<html>
<body>
<table border>
<tr> <th>ID</th>        <th>Name</th>     <th>Department</th> </tr>
<tr> <td>00128</td>     <td>Zhang</td>    <td>Comp. Sci.</td> </tr>
<tr> <td>12345</td>     <td>Shankar</td>   <td>Comp. Sci.</td> </tr>
<tr> <td>19991</td>     <td>Brandt</td>    <td>History</td> </tr>
</table>
</body>
</html>
```

<p class="book-caption">图 9.1　用 HTML 格式表示的表格数据。</p>

<figure class="book-figure">
  <img class="zoomable" src="../../../images/ch09/fig-9-2.png" alt="图 9.2 图 9.1 中 HTML 源码的显示效果。" loading="lazy" decoding="async">
  <figcaption>图 9.2　图 9.1 中 HTML 源码的显示效果。</figcaption>
</figure>

图 9.3 说明了如何指定一个 HTML **表单**（form），让用户从菜单中选择人员类型（student 或 instructor），并在文本框中输入一个编号。图 9.4 展示了上述表单在 Web 浏览器中显示出来的样子。该表单演示了两种接收输入的方式，不过 HTML 还支持其他若干种输入方式。`form` 标签的 `action` 属性规定：当表单被提交（也就是点击 submit 按钮）时，表单数据应当被发送到 URL PersonQuery（该 URL 相对于页面自身的 URL）。Web 服务器的配置使得：当这个 URL 被访问时，相应的应用程序被调用，并带上用户为参数 `persontype` 和 `name` 所提供的值（这两个参数分别在 `select` 字段和 `input` 字段中指定）。应用程序生成一份 HTML 文档，这份文档随后被送回，并显示给用户；本章稍后将说明如何编写这样的程序。

```html
<html>
<body>
<form action="PersonQuery" method=get>
Search for:
<select name="persontype">
    <option value="student" selected>Student </option>
    <option value="instructor"> Instructor </option>
</select> <br>
Name: <input type=text size=20 name="name">
<input type=submit value="submit">
</form>
</body>
</html>
```

<p class="book-caption">图 9.3　一个 HTML 表单。</p>

<figure class="book-figure">
  <img class="zoomable" src="../../../images/ch09/fig-9-4.png" alt="图 9.4 图 9.3 中 HTML 源码的显示效果。" loading="lazy" decoding="async">
  <figcaption>图 9.4　图 9.3 中 HTML 源码的显示效果。</figcaption>
</figure>

HTTP 定义了两种方式，用来把用户在浏览器中输入的值送往 Web 服务器。`get` 方法把这些值编码为 URL 的一部分。例如，假设 Google 的搜索页面使用一个表单，其中有一个名为 `q` 的输入参数，并且采用 `get` 方法；如果用户键入字符串「silberschatz」并提交表单，浏览器就会向 Web 服务器请求下面这个 URL：

`https://www.google.com/search?q=silberschatz`

`post` 方法则改为对 URL https://www.google.com 发出请求，并把参数值作为 Web 服务器与浏览器之间 HTTP 协议交换的一部分发送出去。图 9.3 中的表单规定该表单使用 `get` 方法。

!!! tip "get 与 post 的取舍"
    用 `get` 提交时，参数值会出现在 URL 中：便于收藏、分享与调试，但会被写入浏览器历史和服务器访问日志，而且 URL 长度有限，因此不适合传送口令之类的敏感数据。用 `post` 提交时，参数值随 HTTP 请求体一起发送，不出现在 URL 中，适合传送较长或较敏感的数据。无论采用哪种方法，表单数据在传输途中都可能被旁观，真正的安全传输仍要依靠 HTTPS。

虽然可以用纯文本编辑器来编写 HTML 代码，但有不少编辑器允许借助图形界面直接生成 HTML 文本。使用这类编辑器，你可以从菜单中选择表单、菜单、表格等构件，把它们插入 HTML 文档，而不必手工键入生成这些构件所需的代码。

HTML 支持**样式表**（stylesheet），样式表可以改变 HTML 格式构件默认的显示方式，也可以设置页面背景色等其他显示属性。**层叠样式表**（cascading stylesheet，CSS）标准允许多个 HTML 文档共用同一个样式表，从而使一个网站上的所有页面都具有统一而有特色的外观。关于样式表的更多信息可以在网上找到，例如在 www.w3schools.com/css/ 上。

2014 年发布的 HTML5 标准提供了多种表单输入类型，其中包括：

- 日期与时间的选择，使用 `<input type="date" name="abc">` 和 `<input type="time" name="xyz">`。对于这类输入字段，浏览器通常显示一个图形化的日期选择器或时间选择器；输入值保存在表单属性 `abc` 和 `xyz` 中。可选属性 `min` 和 `max` 可以用来指定允许选择的最小值和最大值。
- 文件的选择，使用 `<input type="file", name="xyz">`，它允许选择一个文件，并把文件名保存在表单属性 `xyz` 中。
- 对各种输入类型的输入限制（约束），包括最小值、最大值、与正则表达式相匹配的格式，等等。例如，`<input type="number" name="start" min="0" max="55" step="5" value="0">` 允许用户从 0、5、10、15 等一直选到 55，默认值为 0。

## 9.2.3 Web 服务器与会话 {#923-web-服务器与会话}

Web 服务器是运行在服务器机器上的一个程序，它接受来自 Web 浏览器的请求，并以 HTML 文档的形式把结果送回。浏览器与 Web 服务器之间通过 HTTP 通信。除了简单地传送文档之外，Web 服务器还提供强大的功能。其中最重要的功能，是能够执行程序（程序的参数由用户提供），并把执行结果作为 HTML 文档送回。

因此，Web 服务器可以充当中间媒介，为多种信息服务提供访问入口。只要编写并安装一个提供某项服务的应用程序，就可以创建一项新的服务。**公共网关接口**（common gateway interface，CGI）标准规定了 Web 服务器与应用程序之间如何通信。应用程序通常通过 ODBC、JDBC 或其他协议与数据库服务器通信，以便取得数据或存入数据。

图 9.5 展示了一个用**三层体系结构**（three-layer architecture）构建的 Web 应用，其中包含 Web 服务器、应用服务器和数据库服务器。使用多层服务器会增加系统开销；CGI 接口会为每个请求启动一个新进程来提供服务，这带来的开销更大。

<figure class="book-figure">
  <img class="zoomable" src="../../../images/ch09/fig-9-5.png" alt="图 9.5 三层 Web 应用体系结构。" loading="lazy" decoding="async">
  <figcaption>图 9.5　三层 Web 应用体系结构。</figcaption>
</figure>

因此，如今大多数 Web 应用采用**两层 Web 应用体系结构**（two-layer architecture），把 Web 服务器和应用服务器合并成单个服务器，如图 9.6 所示。基于两层体系结构的系统，我们将在随后几节中更详细地讨论。

<figure class="book-figure">
  <img class="zoomable" src="../../../images/ch09/fig-9-6.png" alt="图 9.6 两层 Web 应用体系结构。" loading="lazy" decoding="async">
  <figcaption>图 9.6　两层 Web 应用体系结构。</figcaption>
</figure>

客户端与 Web 服务器之间没有持续的连接。Web 服务器收到请求时，会临时建立一条连接，用来发送请求并接收来自 Web 服务器的响应；但连接随后可能被关闭，而下一次请求可能经由一条新的连接到来。相反，当用户登录到一台计算机上，或者使用 ODBC、JDBC 连接数据库时，会创建一个**会话**（session），会话信息在服务器端和客户端都一直保留，直到会话被终止——这类信息包括用户的用户标识，以及用户所设置的会话选项等。HTTP 之所以采用无连接的方式，一个重要原因是：大多数计算机对能够同时容纳的连接数目都有上限；如果 Web 上大量站点都向同一台服务器打开连接，这个上限就会被突破，从而使后来的用户得不到服务。采用无连接协议时，请求一旦得到满足，连接就可以断开，把连接留给其他请求使用[^1]。

然而，大多数 Web 应用都需要会话信息，才能进行有意义的用户交互。例如，应用通常限制对信息的访问，因而需要对用户进行身份验证。身份验证每个会话只应做一次，会话中后续的交互不应再要求重新验证。

要在连接不断被关闭的情况下实现会话，就必须在客户端保存一些额外的信息，并在一次会话的每次请求中把这些信息送回；服务器用这些信息来判断某个请求是否属于某个用户会话。此外，关于该会话的额外信息也必须在服务器端维护。

这些额外信息通常以 **cookie** 的形式保存在客户端。cookie 不过是一小段文本，其中含有标识信息，并有一个与之关联的名字。例如，google.com 可能设置一个名为 `prefs` 的 cookie，其中编码了用户设置的偏好，例如首选的语言、每页显示的答案条数。在每次搜索请求时，google.com 都可以从用户浏览器取回名为 `prefs` 的 cookie，并按照所指定的偏好来显示结果。一个域（domain，即 Web 站点）只允许取回它自己设置的 cookie，不能取回其他域设置的 cookie；而 cookie 的名字可以在不同域之间重复使用。

为了跟踪用户会话，应用可以生成一个**会话标识符**（session identifier，通常是一个当前未被用作会话标识符的随机数），并发送一个名为 `sessionid`（举例而言）的 cookie，其中含有该会话标识符。这个会话标识符同时也保存在服务器本地。当一个请求到来时，应用服务器向客户端索取名为 `sessionid` 的 cookie。如果客户端没有保存该 cookie，或者返回的值在服务器上并没有被记录为有效的会话标识符，应用就判定该请求不属于当前会话。如果 cookie 的值与某个已存储的会话标识符相匹配，该请求就被认定为某个进行中的会话的一部分。

如果应用需要安全地识别用户，它可以只在用户通过身份验证之后才设置 cookie；例如，只有当用户提交了有效的用户名和口令时，才认为该用户通过了验证[^2]。

对于安全性要求不高的应用，例如公开可用的新闻站点，cookie 可以长期保存在浏览器和服务器上；当用户以后再次访问同一站点时，这些 cookie 就能识别出用户，而不需要键入任何身份信息。对于安全性要求较高的应用，服务器可以在一段超时时间之后，或者在用户注销时，使会话失效（丢弃）。（用户通常通过点击注销按钮来注销，这会提交一个注销表单，而该表单的动作就是使当前会话失效。）使一个会话失效，不过是从应用服务器的活动会话列表中删去该会话的标识符而已。

[^1]: 出于性能考虑，连接可能会保持打开一小段时间，以便后续请求复用该连接。但并不能保证连接会一直保持打开，因此应用在设计时必须假定：请求一旦得到处理，连接就可能被关闭。

[^2]: 用户标识也可以保存在客户端，例如放在一个名为 `userid` 的 cookie 中。这类 cookie 可用于安全性要求不高的应用，例如由免费网站用来识别其用户。然而，对于安全性要求较高的应用，这种机制会造成安全风险：恶意用户可以在浏览器中修改 cookie 的值，从而冒充另一个用户。把 cookie（例如名为 `sessionid`）设置为一个随机生成的会话标识符（取自一个很大的数空间），用户几乎不可能冒充（也就是假扮成）另一个用户；相反，如果会话标识符是顺序生成的，就容易被冒充。

<nav class="section-pager" aria-label="章节翻页">
<a class="section-pager__link section-pager__prev" href="../91-应用程序与用户界面/"><span>上一页 <span aria-hidden="true">←</span></span><strong>9.1 应用程序与用户界面</strong></a>
<a class="section-pager__link section-pager__next" href="../93-servlet/"><span>下一页 <span aria-hidden="true">→</span></span><strong>9.3 Servlet</strong></a>
</nav>
