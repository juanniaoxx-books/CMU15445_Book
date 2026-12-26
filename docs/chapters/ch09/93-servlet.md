---
title: "9.3 Servlet"
---

<div class="section-context"><a class="section-back" href="../"><span aria-hidden="true">←</span> 第 9 章目录</a><span>第 9 章 应用开发</span></div>

# 9.3 Servlet {#93-servlet}

<div class="chap-meta section-meta"><span>约 2392 字</span><span>阅读约 6 分钟</span></div>

Java Servlet 规范定义了一套应用编程接口，用于在 Web 服务器/应用服务器与应用程序之间通信。Java 中的 `HttpServlet` 类实现了 Servlet API 规范；用来实现具体功能的 Servlet 类，都定义为这个类的子类[^3]。人们常常用「Servlet」一词来指代实现 Servlet 接口的 Java 程序（以及相应的类）。图 9.7 给出了一个 Servlet 示例；稍后我们会详细解释它。

Servlet 的代码在服务器启动时被装入 Web 服务器/应用服务器，或者在服务器收到执行某个特定 Servlet 的远程 HTTP 请求时被装入。Servlet 的任务是处理这样的请求，这可能涉及访问数据库以取得所需的信息，并动态生成一个要返回给客户端浏览器的 HTML 页面。

## 9.3.1 Servlet 示例 {#931-servlet-示例}

Servlet 常用来对 HTTP 请求生成动态响应。它们可以访问通过 HTML 表单提供的输入，运用「业务逻辑」决定应当给出什么响应，然后生成 HTML 输出并送回浏览器。Servlet 代码在 Web 服务器或应用服务器上执行。

图 9.7 给出了一个实现图 9.3 中表单的 Servlet 代码示例。这个 Servlet 名为 `PersonQueryServlet`，而表单中规定 `action="PersonQuery"`。必须告知 Web 服务器/应用服务器：这个 Servlet 将用来处理对 PersonQuery 的请求，这是通过代码中显示的注解 `@WebServlet("PersonQuery")` 完成的。该表单规定用 HTTP `get` 机制传送参数，因此被调用的是代码中定义的 Servlet 的 `doGet()` 方法。

```java
import java.io.*;
import javax.servlet.*;
import javax.servlet.http.*;

@WebServlet("PersonQuery")
public class PersonQueryServlet extends HttpServlet {
    public void doGet(HttpServletRequest request,
            HttpServletResponse response)
            throws ServletException, IOException
    {
        response.setContentType("text/html");
        PrintWriter out = response.getWriter();
        ... 检查用户是否已登录 ...
        out.println("<HEAD><TITLE> Query Result</TITLE></HEAD>");
        out.println("<BODY>");
        String persontype = request.getParameter("persontype");
        String name = request.getParameter("name");
        if(persontype.equals("student")) {
            ... 查找指定姓名学生的代码 ...
            ... 使用 JDBC 与数据库通信 ..
            ... 假设已取到 ResultSet rs，并且
            ... 它含有属性 ID、name 和 department name
            String headers = new String[]{"ID", "Name", "Department Name"};
            Util::resultSetToHTML(rs, headers, out);
        }
        else {
            ... 同上，但针对教师 ...
        }
        out.println("</BODY>");
        out.close();
    }
}
```

<p class="book-caption">图 9.7　Servlet 代码示例。</p>

每个 Servlet 请求都会产生一个新线程，调用就在这个线程内执行，因此多个请求可以被并行处理。网页上表单菜单与输入字段中的值，以及 cookie，都通过为本次请求创建的 `HttpServletRequest` 类的对象传入；对请求的回复则通过 `HttpServletResponse` 类的对象传出。

示例中的 `doGet()` 方法用 `request.getParameter()` 提取参数 `persontype` 和 `name` 的值，并用这些值对数据库执行查询。用于访问数据库以及从查询结果中取得属性值的代码没有给出；关于如何使用 JDBC 访问数据库的细节，请参见 5.1.1.5 节。我们假定，查询结果以 JDBC `ResultSet` 的形式放在变量 `resultset` 中。

Servlet 代码把查询结果输出到 `HttpServletResponse` 对象 `response` 上，从而把结果返回给请求者。把结果输出到 `response` 的做法是：先从 `response` 取得一个 `PrintWriter` 对象 `out`，再把查询结果以 HTML 格式打印到 `out` 上。在我们的例子中，查询结果是通过调用函数 `Util::resultSetToHTML(resultset, header, out)` 打印的，该函数见图 9.8。这个函数利用 `ResultSet` `rs` 上的 JDBC **元数据**（metadata）函数，算出需要打印多少列。同时，一个列标题数组被传给该函数，用于打印表头；列名本来可以用 JDBC 元数据取得，但数据库中的列名未必适合显示给用户，所以我们自己向该函数提供有意义的列名。

```java
import java.io.*;
import javax.servlet.*;
import javax.servlet.http.*;

public class Util {
    public static void resultSetToHTML(ResultSet rs,
            String headers[], PrintWriter out) {
        ResultSetMetaData rsmd = rs.getMetaData();
        int numCols = rsmd.getColumnCount();
        out.println("<table border=1>");
        out.println("<tr>");
        for (int i=0; i < numCols; i++)
            out.println("<th>" + headers[i] + "</th>");
        out.println("</tr>");
        while (rs.next()) {
            out.println("<tr>");
            for (int i=0; i < numCols; i++)
                out.println("<td>" + rs.getString(i) + "</td>");
            out.println("</tr>");
        }
    }
}
```

<p class="book-caption">图 9.8　把 ResultSet 输出为表格的工具函数。</p>

!!! warning "图 9.7、图 9.8 代码中的几处原文写法"
    - 图 9.7 调用工具函数时写作 `Util::resultSetToHTML(...)`。按 Java 语法，静态方法应当写作 `Util.resultSetToHTML(...)`；译文按原书排版照录，未作改动。
    - 图 9.8 的循环变量 `i` 从 0 开始，而 JDBC 的列编号从 1 开始，取列值本应写作 `rs.getString(i+1)`。原书写作 `rs.getString(i)`，译文照录。
    - 图 9.8 在打印完所有行之后没有再输出 `</table>`，译文亦未作增补。

## 9.3.2 Servlet 会话 {#932-servlet-会话}

回忆一下，浏览器与 Web 服务器/应用服务器之间的交互是**无状态**的。也就是说，浏览器每次向服务器发出请求，都需要连接服务器、请求一些信息，然后与服务器断开连接。cookie 可以用来识别某个请求与先前的某个请求来自同一个浏览器会话。然而，cookie 只是一种底层机制，程序员需要更好的抽象来处理会话。

Servlet API 提供了一种跟踪会话并存储与之相关信息的方法。调用 `HttpServletRequest` 类的 `getSession(false)` 方法，可以取回与发出该请求的浏览器相对应的 `HttpSession` 对象。如果参数值为 `true`，那就表示：如果这是一个新请求，就必须创建一个新的会话对象。

当 `getSession()` 方法被调用时，服务器首先要求客户端送回一个具有指定名字的 cookie。如果客户端没有该名字的 cookie，或者返回的值与任何进行中的会话都不匹配，那么这个请求就不属于一个进行中的会话。在这种情况下，`getSession()` 会返回空值（`null`），而 Servlet 可以把用户引导到登录页面。

登录页面可以让用户提供用户名和口令。与登录页面对应的 Servlet 可以验证口令与该用户是否匹配；例如，用用户名从数据库中取出对应的口令，再检查用户输入的口令与存储的口令是否一致[^4]。

如果用户正确地通过了身份验证，登录 Servlet 就执行 `getSession(true)`，它会返回一个新的会话对象。为了创建新会话，服务器内部会完成以下工作：在客户端浏览器中设置一个 cookie（例如名为 `sessionId`），其关联值为某个会话标识符；创建一个新的会话对象；并把该会话标识符的值与该会话对象关联起来。

Servlet 代码还可以在 `HttpSession` 对象中存储和查找（属性名，值）对，以便在一次会话的多个请求之间保持状态。例如，在用户通过身份验证、会话对象已经创建之后，登录 Servlet 可以执行方法

```java
session.setAttribute("userid", userid)
```

把该用户的用户标识存储为一个会话参数；这里假定 Java 变量 `userid` 中存放着该用户的标识。

如果该请求属于一个进行中的会话，浏览器就会送回 cookie 值，而 `getSession()` 会返回相应的会话对象。Servlet 随后可以执行方法

```java
session.getAttribute("userid")
```

从刚才返回的会话对象中取出用户标识等会话参数。如果属性 `userid` 没有被设置，该函数就返回空值，这表示客户端用户尚未通过身份验证。

考虑图 9.7 的 Servlet 代码中「... 检查用户是否已登录 ...」那一行。下面的代码实现了这一检查：如果用户没有登录，它就输出一条错误消息，并在 5 秒钟的间隔之后把用户重定向到登录页面。

```java
Session session = request.getSession(false);
if (session == null || session.getAttribute(userid) == null) {
    out.println("You are not logged in.");
    response.setHeader("Refresh", "5;url=login.html");
    return();
}
```

## 9.3.3 Servlet 生命周期 {#933-servlet-生命周期}

Servlet 的生命周期由部署该 Servlet 的 Web 服务器/应用服务器控制。当出现对某个特定 Servlet 的客户端请求时，服务器首先检查该 Servlet 的一个实例是否已经存在。如果不存在，服务器就把该 Servlet 的类装入 Java 虚拟机（Java virtual machine，JVM），并创建该 Servlet 类的一个实例。此外，服务器还会调用 `init()` 方法来初始化这个 Servlet 实例。注意，每个 Servlet 实例只在被装入时初始化一次。

在确认 Servlet 实例确实存在之后，服务器调用该 Servlet 的 `service` 方法，并把请求对象和响应对象作为参数传入。默认情况下，服务器会创建一个新的线程来执行 `service` 方法；因此，对同一个 Servlet 的多个请求可以并行执行，不必等待先前的请求执行完毕。`service` 方法会视情况调用 `doGet` 或 `doPost`。

当不再需要某个 Servlet 时，可以调用 `destroy()` 方法把它关闭。服务器可以设置成：如果在一段超时时间内没有对某个 Servlet 发出任何请求，就自动关闭它；这个超时时间是一个服务器参数，可以按应用的需要来设置。

## 9.3.4 应用服务器 {#934-应用服务器}

许多应用服务器对 Servlet 提供内置支持。其中最流行的一个，是 Apache Jakarta 项目的 Tomcat 服务器。其他支持 Servlet 的应用服务器还包括 Glassfish、JBoss、BEA Weblogic Application Server、Oracle Application Server，以及 IBM 的 WebSphere Application Server。

开发 Servlet 应用的最佳方式，是使用 Eclipse 或 NetBeans 之类的集成开发环境（integrated development environment，IDE），这类环境内置了 Tomcat 或 Glassfish 服务器。

除了基本的 Servlet 支持之外，应用服务器通常还提供多种有用的服务。它们允许部署应用或停止应用，并提供监视应用服务器状态的功能，其中包括性能统计信息。许多应用服务器还支持 Java 2 企业版（Java 2 Enterprise Edition，J2EE）平台，该平台为多种任务提供支持和 API，例如处理对象，以及在多个应用服务器之间进行并行处理。

[^3]: Servlet 接口也可以支持非 HTTP 请求，尽管我们的例子只用到 HTTP。

[^4]: 在数据库中存储未加密的口令不是好做法，因为任何能够访问数据库内容的人（例如系统管理员或黑客）都可能窃取口令。相反，应当对口令施加一个散列函数，并把结果存入数据库；即使有人看到数据库中存储的散列结果，也很难推断出原始口令是什么。对用户提供的口令施加同一个散列函数，再把结果与存储的散列结果进行比较。此外，为了确保即使两个用户使用相同的口令、其散列值也不相同，口令系统通常为每个用户存储一个不同的随机串（称为**盐值**，salt），并在计算散列值之前把这个随机串附加到口令上。因此，口令关系的关系模式为 `userpassword(user, salt, passwordhash)`，其中 `passwordhash` 由 `hash(append(password, salt))` 生成。加密将在 9.9.1 节中更详细地讨论。

<nav class="section-pager" aria-label="章节翻页">
<a class="section-pager__link section-pager__prev" href="../92-web-基础/"><span>上一页 <span aria-hidden="true">←</span></span><strong>9.2 Web 基础</strong></a>
<a class="section-pager__link section-pager__next" href="../94-其他服务器端框架/"><span>下一页 <span aria-hidden="true">→</span></span><strong>9.4 其他服务器端框架</strong></a>
</nav>
