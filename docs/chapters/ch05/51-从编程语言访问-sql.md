---
title: "5.1 从编程语言访问 SQL"
---

<div class="section-context"><a class="section-back" href="../"><span aria-hidden="true">←</span> 第 5 章目录</a><span>第 5 章 高级 SQL</span></div>

# 5.1 从编程语言访问 SQL {#51-从编程语言访问-sql}

<div class="chap-meta section-meta"><span>约 9433 字</span><span>阅读约 22 分钟</span><span>表 1</span></div>

SQL 提供了强大的声明式（declarative）查询语言。所谓声明式，是指程序员只需说明想要得到什么结果，而不必说明应当如何一步步地计算。正因如此，用 SQL 编写查询，通常要比用通用编程语言（general-purpose programming language）编写同样的查询容易得多。然而，数据库程序员仍然必须能够使用通用编程语言，这至少有两个原因：

1. 并非所有查询都能用 SQL 表达，因为 SQL 并不提供通用编程语言所具有的全部表达能力。也就是说，确实存在这样的查询：它们可以用 C、Java 或 Python 之类的语言表达出来，却无法用 SQL 表达。为了编写这类查询，我们可以把 SQL 嵌入一种表达能力更强的语言之中。
2. 非声明式动作——例如打印一份报表、与用户交互，或者把查询结果发送到图形用户界面——无法在 SQL 内部完成。一个应用程序通常由若干构件组成，而查询或更新数据只是其中的一个构件；其他构件则用通用编程语言编写。因此，要构成一个完整的集成应用，就必须有某种手段把 SQL 与通用编程语言结合起来。

从通用编程语言访问 SQL，有两种途径：

1. **动态 SQL**（dynamic SQL）：一个通用程序可以利用一组函数（对于过程式语言而言）或一组方法（对于面向对象语言而言）来连接数据库服务器，并与数据库服务器通信。动态 SQL 允许程序在运行时把 SQL 查询构造为一个字符串，提交该查询，然后一次一个元组地把查询结果取到程序变量中。SQL 的动态 SQL 组件允许程序在运行时构造并提交 SQL 查询。

    本节将考察两种用于连接 SQL 数据库并执行查询和更新的标准。一种是 JDBC（5.1.1 节），它是 Java 语言的应用编程接口（application program interface，API）。另一种是 ODBC（5.1.3 节），它最初是为 C 语言开发的应用编程接口，后来又扩展到 C++、C#、Ruby、Go、PHP 和 Visual Basic 等其他语言。我们还将说明：用 Python 编写的程序如何借助 Python 数据库 API 连接数据库（5.1.2 节）。

    为 Visual Basic .NET 和 C# 语言设计的 ADO.NET API 提供了访问数据所需的函数；从较高的层次上看，这些函数与 JDBC 函数相似，只是具体细节有所不同。ADO.NET API 还可以用于某些非关系数据源。关于 ADO.NET 的细节，可以在网上提供的手册中找到，本章不再进一步讨论。

2. **嵌入式 SQL**（embedded SQL）：与动态 SQL 一样，嵌入式 SQL 也提供了程序与数据库服务器交互的手段。不过，在嵌入式 SQL 方式下，SQL 语句在编译时就要由预处理器（preprocessor）识别，预处理器把用嵌入式 SQL 表达的请求翻译成函数调用。到了运行时，这些函数调用使用某个 API 连接数据库；该 API 提供动态 SQL 的功能，但可能是正在使用的那个数据库所专有的。5.1.4 节简要介绍嵌入式 SQL。

把 SQL 与通用编程语言混用时，一个主要难题在于这两种语言处理数据的方式并不匹配。[^4] 在 SQL 中，基本的数据类型是关系：SQL 语句对关系进行运算，并以关系作为结果返回。而编程语言通常一次只处理一个变量，这些变量大致对应于关系中某个元组的一个属性值。因此，要把这两类语言集成到同一个应用之中，就必须提供一种机制，使查询结果能以程序可以处理的方式返回。

本节的示例假定：我们访问的是运行数据库系统的服务器上的数据库。另一种途径是使用嵌入式数据库，相关内容在注 5.1 中讨论。

!!! tip "动态 SQL 与嵌入式 SQL 的取舍"
    两种方式的核心差别，在于 SQL 语句在什么时候被确定、又在什么时候被检查：

    | 方面 | 动态 SQL | 嵌入式 SQL |
    |---|---|---|
    | 语句确定时机 | 运行时构造，可随输入变化 | 编译前由预处理器识别，结构固定 |
    | 错误发现 | 运行时 | 预处理阶段可发现部分错误 |
    | 可读性 | 语句与宿主代码混在一起 | 查询更接近 SQL 原貌 |
    | 依赖 | 只需 JDBC 或 ODBC 驱动程序 | 需要特定语言的预处理器 |
    | 调试 | 相对直接 | 预处理生成的代码可能干扰调试 |

    动态 SQL 灵活，JDBC、ODBC 等接口都建立在这一方式之上；代价是语句直到运行时才被解析，语法和类型错误也只能在运行时发现。嵌入式 SQL 则可以提前发现部分错误，代码也更易读；但它依赖特定的预处理器，预处理器引入的构造还可能干扰调试。在 JDBC 中，动态 SQL 由 `Statement` 和 `PreparedStatement` 实现；在 ODBC 中，对应的则是 `SQLExecDirect` 和带参数的语句，二者在概念上一一对应。

## 5.1.1 JDBC {#511-jdbc}

JDBC 标准定义了一个应用编程接口，Java 程序可以用它来连接数据库服务器。（JDBC 一词原本是 Java Database Connectivity 的缩写，但这一全称如今已不再使用。）

图 5.1 给出了使用 JDBC 接口的 Java 示例代码。Java 程序必须导入 `java.sql.*`，这个包中包含 JDBC 所提供各项功能的接口定义。

```java
public static void JDBCexample(String userid, String passwd)
{
    try (
        Connection conn = DriverManager.getConnection(
            "jdbc:oracle:thin:@db.yale.edu:1521:univdb",
            userid, passwd);
        Statement stmt = conn.createStatement();
    ) {
        try {
            stmt.executeUpdate(
                "insert into instructor values('77987','Kim','Physics',98000)");
        }
        catch (SQLException sqle) {
            System.out.println("Could not insert tuple. " + sqle);
        }
        ResultSet rset = stmt.executeQuery(
            "select dept_name, avg (salary) " +
            " from instructor " +
            " group by dept_name");
        while (rset.next()) {
            System.out.println(rset.getString("dept_name") + " " +
                rset.getFloat(2));
        }
    }
    catch (Exception sqle) {
        System.out.println("Exception : " + sqle);
    }
}
```

<p class="book-caption">图 5.1　JDBC 代码示例。</p>

### 5.1.1.1 连接数据库 {#5111-连接数据库}

Java 程序访问数据库的第一步，是打开一个与数据库之间的连接。之所以需要这一步，是为了选定要使用哪一个数据库，例如运行在你本机上的一个 Oracle 实例，或者运行在另一台机器上的一个 PostgreSQL 数据库。只有在打开连接之后，Java 程序才能执行 SQL 语句。

连接是通过 `DriverManager` 类（位于 `java.sql` 包中）的 `getConnection()` 方法打开的。该方法接受三个参数。[^1] 这三个参数分别回答三个问题：连接到哪个数据库、以哪个用户身份连接，以及用什么口令认证。

1. `getConnection()` 调用的第一个参数是一个字符串，用于指明服务器运行所在的 URL（或机器名）（在我们的示例中为 `db.yale.edu`），并且还可能包含其他一些信息，例如与数据库通信所使用的协议（在我们的示例中为 `jdbc:oracle:thin:`；稍后我们就会看到为什么需要它）、数据库系统用于通信的端口号（在我们的示例中为 2000）[^5]，以及服务器上要使用的具体数据库（在我们的示例中为 `univdb`）。请注意，JDBC 只规定 API，并不规定通信协议。换句话说，JDBC 只规定程序应当以什么方式发出请求，而把与数据库通信时实际采用的协议留给驱动程序和数据库厂商去决定。一个 JDBC 驱动程序可能支持多种协议，而我们必须指定一种数据库和驱动都支持的协议。协议的具体细节由厂商决定。在这个连接串中，依次包含了协议、主机名、端口号和数据库名等信息。
2. `getConnection()` 的第二个参数是数据库用户标识符，它是一个字符串。
3. 第三个参数是口令，它同样是一个字符串。（请注意：如果未经授权的人能够访问你的 Java 代码，那么在 JDBC 代码中直接写出口令就会带来安全风险。）

在图中的示例里，我们创建了一个 `Connection` 对象，它的句柄是 `conn`。

每个支持 JDBC 的数据库产品（所有主要的数据库厂商的产品都支持 JDBC）都会提供一个 JDBC 驱动程序；要想从 Java 访问该数据库，就必须动态装载这个驱动程序。事实上，装载驱动程序必须在连接数据库之前完成。如果已经从厂商的网站下载了合适的驱动程序，并且它位于类路径（classpath）之中，那么 `getConnection()` 方法就能找到所需的驱动程序。[^2] 驱动程序负责把与产品无关的 JDBC 调用翻译成正在使用的特定数据库管理系统所需的产品相关调用。与数据库交换信息时实际使用的协议取决于所用的驱动程序，而不是由 JDBC 标准定义的。有些驱动程序支持多种协议，因此必须根据特定数据库产品所支持的协议来选择一种合适的协议。在我们的示例中，打开数据库连接时，字符串 `jdbc:oracle:thin:` 指定了 Oracle 所支持的一种特定协议。MySQL 中与之对应的写法是 `jdbc:mysql:`。

### 5.1.1.2 向数据库系统发送 SQL 语句 {#5112-向数据库系统发送-sql-语句}

数据库连接打开之后，程序就可以利用它把 SQL 语句发送给数据库系统执行。这一工作是通过 `Statement` 类的一个实例完成的。

`Statement` 对象并不是 SQL 语句本身，而是一个对象，它使 Java 程序能够调用若干方法，把作为参数给出的 SQL 语句发送出去，交由数据库系统执行。我们的示例在连接 `conn` 上创建了一个 `Statement` 句柄（`stmt`）。

要执行一条语句，我们可以调用 `executeQuery()` 方法，也可以调用 `executeUpdate()` 方法，具体取决于该 SQL 语句是一条查询，还是一条 `update`、`insert`、`delete` 或 `create table` 之类的非查询语句：查询会返回**结果集**（result set），非查询语句则不返回结果集。在我们的示例中，`stmt.executeUpdate()` 执行一条更新语句，把元组插入 `instructor` 关系。它返回一个整数，给出插入、更新或删除的元组数目。对于 DDL 语句，返回值为 0。

### 5.1.1.3 异常与资源管理 {#5113-异常与资源管理}

执行任何 SQL 方法都可能抛出异常。`try { … }` 与 `catch { … }` 结构使我们能够捕获进行 JDBC 调用时出现的任何异常（错误情况），并采取适当的处理措施。在 JDBC 编程中，把 `SQLException`（SQL 专用的异常）与一般的 `Exception`（它可能是任何 Java 异常，例如空指针异常或数组下标越界异常）区分开来，可能是有用的。我们在图 5.1 中展示了这两种情况。在实际编程中，异常处理器会写得比我们的示例代码更完整（示例代码为了简洁而有所省略）。

打开连接、打开语句以及创建其他 JDBC 对象，都是消耗系统资源的动作。程序员必须注意确保程序关闭所有这些资源。否则，数据库系统的资源池就可能被耗尽，使系统在超时时间到期之前无法访问或无法工作。一种做法是显式地编写关闭连接和语句的调用。但是，如果代码因异常而退出，从而跳过了带有 `close` 调用的那条 Java 语句，这种做法就会失效。为此，更可取的做法是使用 Java 中的 try-with-resources 结构。在图 5.1 的示例中，连接对象和语句对象都是在圆括号内打开的，而不是在 `try` 的花括号主体中打开的。在圆括号内的代码中打开的资源，会在 `try` 块结束时自动关闭：无论 `try` 块是正常结束还是异常退出，这些资源都会被关闭。这可以保护我们，不留下未关闭的连接或语句。与在 `finally` 块中手工关闭资源相比，这种写法更简洁，也更不容易遗漏。由于关闭一个语句会隐式地关闭为该语句打开的对象（即下一节将要讨论的 `ResultSet` 对象），这种编码习惯可以保护我们，不留下未关闭的资源。[^3] 在图 5.1 的示例中，我们本可以用语句 `conn.close()` 显式关闭连接，并用 `stmt.close()` 显式关闭语句，不过在我们的示例中这样做并非必需。

### 5.1.1.4 获取查询结果 {#5114-获取查询结果}

图 5.1 的示例代码使用 `stmt.executeQuery()` 执行一个查询。它把结果中的元组集合取到一个 `ResultSet` 对象 `rset` 中，然后一次一个元组地把它们取出来。结果集上的 `next()` 方法测试结果集中是否还剩下至少一个尚未取出的元组，如果还有，就取出该元组。`next()` 方法的返回值是一个布尔值，表明它是否取到了一个元组。取出的元组中的属性，用名字以 `get` 开头的各种方法读取。`getString()` 方法可以读取任何基本 SQL 数据类型（并把值转换为 Java 的 `String` 对象），不过也可以使用限制更严的方法，例如 `getFloat()`。各种 `get` 方法的参数，既可以是用字符串给出的属性名，也可以是表示所需属性在元组中位置的整数。图 5.1 展示了读取元组中属性值的两种方式：使用属性名（`dept_name`），以及使用属性的位置（2，表示第二个属性）。

### 5.1.1.5 预备语句 {#5115-预备语句}

我们可以创建**预备语句**（prepared statement），其中的某些值用 `?` 代替，从而指明实际值将在以后提供。数据库系统在准备语句时就会编译该查询。此后每次执行该查询时（用新值替换各个 `?`），数据库系统都可以重用先前编译好的查询形式，并把新值作为参数应用上去，而不必重新解析和编译整条语句。这种“一次编译、多次执行”的方式，正是预备语句的基本思想。图 5.2 的代码片段展示了如何使用预备语句。

```java
PreparedStatement pStmt = conn.prepareStatement(
    "insert into instructor values(?,?,?,?)");
pStmt.setString(1, "88877");
pStmt.setString(2, "Perry");
pStmt.setString(3, "Finance");
pStmt.setInt(4, 125000);
pStmt.executeUpdate();
pStmt.setString(1, "88878");
pStmt.executeUpdate();
```

<p class="book-caption">图 5.2　JDBC 代码中的预备语句。</p>

`Connection` 类的 `prepareStatement()` 方法定义一条可能包含参数值的查询；有些 JDBC 驱动程序会在执行该方法的过程中把查询提交给数据库编译，而另一些驱动程序此时并不与数据库联系。该方法返回一个 `PreparedStatement` 类的对象。此时，尚未执行任何 SQL 语句。真正执行语句的是 `PreparedStatement` 类的 `executeQuery()` 和 `executeUpdate()` 方法。但在调用它们之前，我们必须使用 `PreparedStatement` 类的方法为各个 `?` 参数赋值。`setString()` 方法以及针对其他基本 SQL 类型的类似方法（例如 `setInt()`）使我们能够指定参数的值。第一个参数指明我们正在为哪一个 `?` 参数赋值（参数下标从 1 开始，这与大多数从 0 开始计数的 Java 构造不同）。第二个参数给出要赋的值。

在图 5.2 的示例中，我们准备了一条 `insert` 语句，设置各个 `?` 参数，然后调用 `executeUpdate()`。示例的最后两行表明，参数赋值会保持不变，直到我们特意重新给它们赋值。因此，最后一条调用 `executeUpdate()` 的语句插入的元组是（"88878", "Perry", "Finance", 125000）。与第一次插入相比，只有第一个参数由 "88877" 改成了 "88878"，其余参数沿用前一次赋值的结果。

在同一条查询可以编译一次、然后用不同的参数值运行多次的情况下，预备语句可以带来更高的执行效率。然而，预备语句还有一个更为重要的优点，正是这个优点使得只要用到用户输入的值，就应优先采用预备语句来执行 SQL 查询，即使该查询只运行一次。设想我们读入一个用户输入的值，然后用 Java 的字符串操作来构造 SQL 语句。

如果用户输入了某些特殊字符，例如单引号，那么除非我们在检查输入时格外小心，否则得到的 SQL 语句在语法上就可能是错误的。`setString()` 方法会自动为我们完成这项检查，并插入所需的转义字符，以保证语法正确。

在我们的示例中，假设用户已经输入了变量 `ID`、`name`、`dept_name` 和 `salary` 的值，并且要把相应的行插入 `instructor` 关系。假设我们不使用预备语句，而是用下面这个 Java 表达式拼接字符串来构造查询：

```java
"insert into instructor values('" + ID + "','" + name + "'," +
    "'" + dept_name + "'," + salary + ")"
```

然后用 `Statement` 对象的 `executeQuery()` 方法直接执行该查询。请注意字符串中单引号的使用：在生成的 SQL 查询中，这些单引号将包围 `ID`、`name` 和 `dept_name` 的值。

现在，如果用户在 `ID` 或 `name` 字段中输入了一个单引号，查询字符串就会出现语法错误。教师的名字中完全可能有引号（例如 "O'Henry"）。

上述例子也许只算是一个小麻烦，但情况可能糟糕得多。恶意黑客可以利用一种称为 **SQL 注入**（SQL injection）的技术来窃取数据，或者破坏数据库。

假设一个 Java 程序读入字符串 `name`，并构造如下查询：

```java
"select * from instructor where name = '" + name + "'"
```

如果用户不输入名字，而是输入 `X' or 'Y' = 'Y`，那么得到的语句就变成：

```text
"select * from instructor where name = '" + "X' or 'Y' = 'Y" + "'"
```

也就是：

```sql
select * from instructor where name = 'X' or 'Y' = 'Y'
```

在得到的查询中，`where` 子句恒为真，于是整个 `instructor` 关系都会被返回。

更狡猾的恶意用户可以设法输出更多的数据，包括口令之类的凭据，从而让自己能够连接数据库并执行任何想要执行的操作。针对更新语句的 SQL 注入攻击，可以用来改变存储在被更新列中的值。事实上，现实世界中已经发生过许多利用 SQL 注入的攻击；针对多个金融网站的攻击就通过 SQL 注入窃取了大笔资金。

使用预备语句可以防止这一问题，因为输入字符串中会被插入转义字符，于是得到的查询变为：

```text
"select * from instructor where name = 'X\'or\'Y\'=\'Y'"
```

这个查询是无害的，并且返回空关系。

程序员只能通过预备语句的参数把用户输入的字符串传给数据库；把用户输入的值拼接进字符串来创建 SQL 查询，是极其严重的安全风险，任何程序都不应这样做。

!!! warning "SQL 注入：参数化，而不是拼接"
    只要 SQL 语句中含有用户输入，就应通过预备语句的参数传入，而不要用字符串拼接。参数值会被当作数据而不是 SQL 代码，驱动程序还会自动转义引号等特殊字符。此外，应关闭 JDBC 驱动的多语句执行选项，并让应用以最小权限的数据库用户连接数据库，以缩小注入一旦成功所造成的破坏范围。另外，占位符只能用来代替值，不能用来代替表名或列名；这类标识符如果确实需要动态拼装，必须对照白名单进行校验。在 Java 中，`PreparedStatement` 会自动完成转义；在 Python 中，`psycopg2` 的 `%s` 参数化也能起到同样的作用。

有些数据库系统允许在单个 JDBC 执行方法中执行多条 SQL 语句，语句之间用分号分隔。某些 JDBC 驱动程序默认关闭了这一特性，因为它使恶意黑客能够利用 SQL 注入插入完整的 SQL 语句。例如，在前面的 SQL 注入示例中，恶意用户可以输入 `X'; drop table instructor; --`，这样就会向数据库提交一个包含两条语句（用分号分隔）的查询字符串。由于这些语句是以 JDBC 连接所使用的数据库用户标识符的权限运行的，因此诸如 `drop table` 这样的破坏性 SQL 语句，或者对用户所选任何表的更新，都可能被执行。然而，有些数据库仍然允许像上面那样执行多条语句；因此，正确使用预备语句以避免 SQL 注入的风险是非常重要的。

### 5.1.1.6 可调用语句 {#5116-可调用语句}

JDBC 还提供了 `CallableStatement` 接口，用来调用 SQL 存储过程（stored procedure）和函数（将在 5.2 节描述）。它们对于函数和过程所起的作用，与 `prepareStatement` 对于查询所起的作用相同。

```java
CallableStatement cStmt1 = conn.prepareCall("{? = call some function(?)}");
CallableStatement cStmt2 = conn.prepareCall("{call some procedure(?,?)}");
```

函数返回值以及过程的输出参数（out 参数）的数据类型，必须用 `registerOutParameter()` 方法注册，并且可以用类似于结果集的 `get` 方法读取。更多细节请参阅 JDBC 手册。

### 5.1.1.7 元数据特性 {#5117-元数据特性}

正如前面所指出的，Java 应用程序并不包含对数据库中存储的数据的声明。这些声明是 SQL DDL 语句的一部分。因此，使用 JDBC 的 Java 程序要么把关于数据库模式的假设硬编码在程序之中，要么在运行时直接从数据库系统获取这些信息。后一种做法通常更可取，因为它使应用程序对数据库模式的变化更为稳健。

回忆一下，当我们用 `executeQuery()` 方法提交查询时，查询结果包含在一个 `ResultSet` 对象中。接口 `ResultSet` 有一个方法 `getMetaData()`，它返回一个 `ResultSetMetaData` 对象，其中包含关于结果集的元数据（metadata）。所谓元数据，就是关于数据的数据：在这里，它描述结果集包含哪些列、每列叫什么名字、每列又是什么类型。`ResultSetMetaData` 提供了若干方法，用于查找这类元数据信息，例如结果中的列数、指定列的名称，或者指定列的类型。这样一来，即使事先不知道结果的模式，我们也能够编写执行查询的代码。

下面的 Java 代码段使用 JDBC 打印出结果集所有列的名称和类型。代码中的变量 `rs` 假定引用一个通过执行查询得到的 `ResultSet` 实例。

```java
ResultSetMetaData rsmd = rs.getMetaData();
for(int i=1; i<= rsmd.getColumnCount(); i++) {
    System.out.println(rsmd.getColumnName(i));
    System.out.println(rsmd.getColumnTypeName(i));
}
```

`getColumnCount()` 方法返回结果关系的元数（即属性的数目）。这使我们能够遍历每一个属性（注意我们从 1 开始，这是 JDBC 的惯例）。对于每个属性，我们分别用 `getColumnName()` 和 `getColumnTypeName()` 方法取得它的名称和数据类型。

`DatabaseMetaData` 接口提供了查找数据库元数据的方法。接口 `Connection` 有一个方法 `getMetaData()`，它返回一个 `DatabaseMetaData` 对象。`DatabaseMetaData` 接口又提供了数量非常多的方法，用于获取关于数据库以及应用程序所连接的数据库系统的元数据。

例如，有些方法返回数据库系统的产品名称和版本号。另一些方法则让应用程序能够询问数据库系统支持哪些特性。

还有一些方法返回关于数据库本身的信息。图 5.3 中的代码展示了如何查找数据库中关系的列（属性）信息。假定变量 `conn` 是一个已经打开的数据库连接的句柄。`getColumns()` 方法接受四个参数：目录名（`null` 表示忽略目录名）、模式名的匹配模式、表名的匹配模式和列名的匹配模式。模式名、表名和列名的匹配模式，既可以给出一个确切的名字，也可以包含通配符。匹配模式可以使用 SQL 字符串匹配的特殊字符 `%` 和 `_`；例如，模式 `"%"` 匹配所有名字。只有那些所属模式满足指定名字或匹配模式的表，其列才会被检索出来。结果集中的每一行包含关于一列的信息。注意，`getColumns()` 的返回值本身也是一个 `ResultSet`，因此可以像遍历普通查询结果那样遍历它。这些行有若干列，例如目录名、模式名、表名和列名，列的类型，等等。

```java
DatabaseMetaData dbmd = conn.getMetaData();
ResultSet rs = dbmd.getColumns(null, "univdb", "department", "%");
// getColumns 的参数：目录、模式匹配模式、表匹配模式、列匹配模式
// 返回：每列一行；每行有若干属性，例如 COLUMN_NAME、TYPE_NAME
while( rs.next()) {
    System.out.println(rs.getString("COLUMN_NAME"),
        rs.getString("TYPE_NAME"));
}
```

<p class="book-caption">图 5.3　用 DatabaseMetaData 在 JDBC 中查找列信息。</p>

`getTables()` 方法使你能够取得数据库中所有表的列表。`getTables()` 的前三个参数与 `getColumns()` 相同。第四个参数可用于限制返回的表类型；如果把它设为 `null`，则返回所有表，包括系统内部表，但也可以把该参数设置为只返回用户创建的表。

`DatabaseMetaData` 提供的其他用于给出数据库信息的方法还包括：关于主码的方法（`getPrimaryKeys()`）、关于外码引用的方法（`getCrossReference()`）、关于授权信息的方法，以及关于数据库限制（例如最大连接数）的方法，等等。

元数据接口可以用于多种任务。例如，可以用它们编写一个数据库浏览器，让用户查找数据库中的表、查看表的模式、查看表中的行、施加选择以查看所需的行，等等。元数据信息可以用来使完成这些任务的代码具有通用性；例如，显示关系中各行的代码，可以写成对所有可能的关系都能工作的形式，而不论这些关系的模式如何。类似地，也可以编写这样的代码：它接受一个查询字符串，执行该查询，并把结果打印成格式化的表格；无论提交的实际查询是什么，这段代码都能工作。

### 5.1.1.8 其他特性 {#5118-其他特性}

JDBC 还提供了若干其他特性，例如**可更新结果集**（updatable result set）。它可以根据对数据库关系进行选择和/或投影的查询，创建一个可更新结果集。此后，对结果集中元组的更新，就会导致数据库关系中相应元组的更新。

回忆 4.3 节，事务（transaction）使多个动作可以当作一个原子单位来处理，这个单位可以提交（commit），也可以回滚（rollback）。默认情况下，每条 SQL 语句都被当作一个单独的事务，并自动提交。JDBC 的 `Connection` 接口中的 `setAutoCommit()` 方法允许打开或关闭这一行为。因此，如果 `conn` 是一个已打开的连接，那么 `conn.setAutoCommit(false)` 就关闭自动提交。此后，必须用 `conn.commit()` 或 `conn.rollback()` 显式地提交或回滚事务。`conn.setAutoCommit(true)` 则打开自动提交。

JDBC 提供了处理大对象（large object）的接口，而不需要在内存中创建整个大对象。所谓大对象，是指照片、音频、视频或很长的文本等体积可能非常大的数据。为了读取大对象，`ResultSet` 接口提供了 `getBlob()` 和 `getClob()` 方法，它们类似于 `getString()` 方法，但分别返回 `Blob` 类型和 `Clob` 类型的对象。这些对象并不存储整个大对象，而是存储大对象的**定位器**（locator），即指向数据库中实际大对象的逻辑指针。由于大对象可能非常大，定位器机制避免了一次就把整个对象装入内存。从这些对象中读取数据，非常像从文件或输入流中读取数据，可以用 `getBytes()` 和 `getSubString()` 之类的方法完成。

反过来，要把大对象存入数据库，`PreparedStatement` 类允许用 `setBlob(int parameterIndex, InputStream inputStream)` 方法，把类型为 blob 的数据库列与一个输入流（例如已经打开的文件）关联起来。执行预备语句时，数据从输入流中读出，并写入数据库中的 blob。类似地，可以用 `setClob()` 方法设置 clob 列，该方法的参数是一个参数下标和一个字符流。

JDBC 还包含**行集**（row set）特性，它允许把结果集收集起来并发送给其他应用程序。行集既可以向前扫描，也可以向后扫描，并且可以被修改。这使它适合在组件之间、甚至进程之间传递结果集。

## 5.1.2 从 Python 访问数据库 {#512-从-python-访问数据库}

从 Python 访问数据库，可以像图 5.4 所示的方法那样进行。包含 `insert` 查询的那条语句展示了如何使用相当于 JDBC 预备语句的 Python 写法：参数在 SQL 查询中用 `%s` 标识，参数值则以一个列表的形式提供。这里的 `%s` 虽然与 Python 字符串格式化中的写法相同，但它由数据库驱动按参数处理，而不是先拼接成 SQL 文本。更新不会自动提交到数据库；需要调用 `commit()` 方法才能提交一次更新。

```python
import psycopg2

def PythonDatabaseExample(userid, passwd):
    try:
        conn = psycopg2.connect(host="db.yale.edu", port=5432,
            dbname="univdb", user=userid, password=passwd)
        cur = conn.cursor()
        try:
            cur.execute("insert into instructor values(%s, %s, %s, %s)",
                ("77987","Kim","Physics",98000))
            conn.commit()
        except Exception as sqle:
            print("Could not insert tuple. ", sqle)
            conn.rollback()
        cur.execute(("select dept_name, avg (salary) "
            " from instructor group by dept_name"))
        for dept in cur:
            print(dept[0], dept[1])
    except Exception as sqle:
        print("Exception : ", sqle)
```

<p class="book-caption">图 5.4　从 Python 访问数据库</p>

程序中的 `cur` 是一个游标对象，用来执行语句并遍历查询结果。`try:`、`except …:` 块展示了如何捕获异常，并打印关于该异常的信息。`for` 循环展示了如何遍历一次查询执行的结果，以及如何访问某一行的各个属性。

前面的程序使用了 `psycopg2` 驱动程序，它用于连接 PostgreSQL 数据库，并在程序的第一行导入。驱动程序通常与具体数据库相关：连接 MySQL 要用 `MySQLdb` 驱动，连接 Oracle 要用 `cx_Oracle`；而 `pyodbc` 驱动则可以连接大多数支持 ODBC 的数据库。程序使用的 Python Database API 由许多数据库的驱动程序实现，但与 JDBC 不同，不同驱动程序之间的 API 存在细微差别，尤其是在 `connect()` 函数的参数方面。

## 5.1.3 ODBC {#513-odbc}

**开放数据库互连**（Open Database Connectivity，ODBC）标准定义了一个 API，应用程序可以用它打开与数据库的连接、发送查询和更新，并取回结果。图形用户界面、统计软件包和电子表格之类的应用程序，可以利用同一套 ODBC API 连接任何支持 ODBC 的数据库服务器。也就是说，应用程序不必为每一种数据库分别编写一套访问代码，只要该数据库服务器支持 ODBC 即可。

每个支持 ODBC 的数据库系统都提供一个库，该库必须与客户程序链接。当客户程序进行 ODBC API 调用时，库中的代码就与服务器通信，执行所请求的动作并取回结果。

图 5.5 给出了使用 ODBC API 的 C 代码示例。

```c
void ODBCexample()
{
    RETCODE error;
    HENV env;            /* 环境 */
    HDBC conn;           /* 数据库连接 */
    SQLAllocEnv(&env);
    SQLAllocConnect(env, &conn);
    SQLConnect(conn, "db.yale.edu", SQL_NTS, "avi", SQL_NTS,
        "avipasswd", SQL_NTS);
    {
        char deptname[80];
        float salary;
        int lenOut1, lenOut2;
        HSTMT stmt;
        char *sqlquery = "select dept_name, sum (salary) "
            "from instructor "
            "group by dept_name";
        SQLAllocStmt(conn, &stmt);
        error = SQLExecDirect(stmt, sqlquery, SQL_NTS);
        if (error == SQL_SUCCESS) {
            SQLBindCol(stmt, 1, SQL_C_CHAR, deptname, 80, &lenOut1);
            SQLBindCol(stmt, 2, SQL_C_FLOAT, &salary, 0, &lenOut2);
            while (SQLFetch(stmt) == SQL_SUCCESS) {
                printf (" %s %g\n", deptname, salary);
            }
        }
        SQLFreeStmt(stmt, SQL_DROP);
    }
    SQLDisconnect(conn);
    SQLFreeConnect(conn);
    SQLFreeEnv(env);
}
```

<p class="book-caption">图 5.5　ODBC 代码示例。</p>

使用 ODBC 与服务器通信的第一步，是与服务器建立连接。为此，程序首先分配一个 SQL 环境，然后分配一个数据库连接句柄。ODBC 定义了 `HENV`、`HDBC` 和 `RETCODE` 类型。接着，程序用 `SQLConnect` 打开数据库连接。这个调用接受若干参数，包括连接句柄、要连接的服务器、用户标识符以及数据库口令。常量 `SQL_NTS` 表示前一个参数是一个以空字符结尾的字符串。从这段代码也可以看出 ODBC 的典型调用顺序：先分配环境句柄，再分配连接句柄和语句句柄；使用完毕后，再按相反的顺序释放。

连接建立之后，程序就可以用 `SQLExecDirect` 向数据库发送 SQL 命令。C 语言变量可以绑定到查询结果的属性上，这样，当用 `SQLFetch` 取出一个结果元组时，它的属性值就存入相应的 C 变量。`SQLBindCol` 函数完成这一任务；第二个参数标识属性在查询结果中的位置，第三个参数指出所需要的从 SQL 到 C 的类型转换。下一个参数给出变量的地址。对于字符数组这样的变长类型，最后两个参数给出变量的最大长度，以及取出元组时存放实际长度的位置。长度字段返回负值，表示该值为空值。对于整数或浮点数这样的定长类型，最大长度字段被忽略，而长度字段返回负值同样表示空值。

`SQLFetch` 语句位于一个 `while` 循环中，循环一直执行到 `SQLFetch` 返回的值不是 `SQL_SUCCESS` 为止。每次取数时，程序按 `SQLBindCol` 调用所规定的方式把值存入 C 变量，并把这些值打印出来。

会话结束时，程序释放语句句柄，断开与数据库的连接，并释放连接句柄和 SQL 环境句柄。良好的编程风格要求检查每一次函数调用的结果，以确保没有错误；为简洁起见，我们省略了其中大部分检查。

也可以创建带参数的 SQL 语句；例如，考虑语句 `insert into department values(?,?,?)`。问号是占位符，它们的值将在以后提供。上述语句可以被“准备”，也就是在数据库处编译，然后通过为占位符提供实际值来反复执行——在本例中，就是为 `department` 关系提供系名、建筑和预算。

ODBC 为多种任务定义了函数，例如查找数据库中的所有关系，以及查找查询结果或数据库中某个关系的列的名称和类型。

默认情况下，每条 SQL 语句都被当作一个单独的事务，并自动提交。`SQLSetConnectOption(conn, SQL_AUTOCOMMIT, 0)` 关闭连接 `conn` 上的自动提交，此后必须用 `SQLTransact(conn, SQL_COMMIT)` 显式提交事务，或用 `SQLTransact(conn, SQL_ROLLBACK)` 回滚事务。

ODBC 标准定义了**一致性级别**（conformance level），它们规定了标准所定义功能的子集。所谓一致性级别，是指一个 ODBC 实现至少要支持标准中的哪些功能。一个 ODBC 实现可以只提供核心级特性，也可以提供更高级的（1 级或 2 级）特性。1 级要求支持读取目录信息，例如有哪些关系存在、这些关系的属性各是什么类型。2 级要求更多的特性，例如能够发送和取回参数值数组，以及能够取回更详细的目录信息。

SQL 标准定义了一个与 ODBC 接口类似的**调用级接口**（call level interface，CLI）。

## 5.1.4 嵌入式 SQL {#514-嵌入式-sql}

SQL 标准定义了 SQL 在多种编程语言中的嵌入方式，这些语言包括 C、C++、Cobol、Pascal、Java、PL/I 和 Fortran。嵌入 SQL 查询的语言称为**宿主语言**（host language），而宿主语言中允许使用的 SQL 结构则构成**嵌入式 SQL**。换句话说，SQL 并不是作为一个独立的程序来编写和编译的，而是穿插在宿主语言的程序之中。

用宿主语言编写的程序，可以使用嵌入式 SQL 语法来访问和更新数据库中存储的数据。嵌入式 SQL 程序在编译之前，必须由一个专门的预处理器来处理。预处理器把嵌入式 SQL 请求替换成宿主语言的声明和过程调用，使数据库访问能够在运行时执行。然后，得到的程序再由宿主语言编译器编译。预处理器的输出仍然是宿主语言代码，因此后续的编译和链接过程与普通程序并无不同。这是嵌入式 SQL 与 JDBC 或 ODBC 的主要区别。也就是说，前者的 SQL 语句在编译之前就已知晓，后者的 SQL 语句则要到运行时才提交给数据库。

为了让预处理器识别嵌入式 SQL 请求，我们使用 `EXEC SQL` 语句；它的形式是：

```text
EXEC SQL <embedded SQL statement>;
```

在执行任何 SQL 语句之前，程序必须首先连接到数据库。宿主语言的变量可以在嵌入式 SQL 语句中使用，但它们前面必须加一个冒号（`:`），以便与 SQL 变量区分开。

要遍历嵌入式 SQL 查询的结果，我们必须声明一个**游标**（cursor）变量，它可以看作指向查询结果中某一行的指针；然后可以打开这个游标，并在宿主语言循环中发出 `fetch` 命令，以取出查询结果中连续的行。一行的各个属性可以取到宿主语言变量中。也可以利用关系上的游标遍历该关系的行，来执行数据库更新，还可以选用 `where` 子句，只遍历被选中的行。嵌入式 SQL 命令可用于更新游标当前所指的那一行。

嵌入式 SQL 请求的确切语法，取决于 SQL 被嵌入到哪一种语言中。更多细节，可以参阅你所使用的具体语言嵌入方式的手册。

在 JDBC 中，SQL 语句是在运行时才被解释的（即使是用预备语句特性创建的也是如此）。使用嵌入式 SQL 时，则有可能在预处理阶段就发现某些与 SQL 相关的错误（包括数据类型错误）。嵌入式 SQL 程序中的 SQL 查询，也比使用动态 SQL 的程序更容易理解。然而，嵌入式 SQL 也有一些缺点。预处理器会生成新的宿主语言代码，这可能使程序的调试复杂化。预处理器用来识别 SQL 语句的那些构造，可能与宿主语言后续版本引入的语法发生冲突。因此，目前大多数系统使用动态 SQL，而不使用嵌入式 SQL。一个例外是 Microsoft 的语言集成查询（Language Integrated Query，LINQ）设施，它扩展宿主语言以支持查询，而不是用预处理器把嵌入式 SQL 查询翻译成宿主语言。

!!! note "注 5.1　嵌入式数据库"
    JDBC 和 ODBC 都假定：在承载数据库的数据库系统上运行着一个服务器。有些应用程序所使用的数据库完全存在于应用程序内部。这类应用程序只为内部使用而维护数据库，除了通过应用程序本身之外，不提供对数据库的任何访问途径。在这种情况下，可以使用嵌入式数据库，并使用若干软件包中的某一个；这些软件包实现了可在编程语言内部访问的 SQL 数据库。常见的选择包括 Java DB、SQLite、HSQLDB 和 H2。MySQL 也有嵌入式版本。

    嵌入式数据库系统缺少完整的、基于服务器的数据库系统所具有的许多特性，但对于那些能够从数据库抽象中获益、又不需要支持超大型数据库或大规模事务处理的应用程序来说，它们具有自己的优势。

    不要把嵌入式数据库与嵌入式 SQL 混淆；后者是连接运行在服务器上的数据库的一种手段。

[^1]: `getConnection()` 方法有多个版本，它们接受的参数不同。这里给出的是最常用的版本。

[^2]: 在版本 4 之前，定位驱动程序需要手动完成：在调用 `getConnection` 之前的一行代码中，用一个参数调用 `Class.forName`，该参数指定实现 `java.sql.Driver` 接口的具体类。

[^3]: 这个 Java 特性称为 try-with-resources，是在 Java 7 中引入的。

[^4]: 数据库界通常把这种不匹配称为阻抗失配（impedance mismatch）。

[^5]: 示例代码的连接串中写的是 1521，正文这里写的是 2000；原书两处不一致，译文照录。

<nav class="section-pager" aria-label="章节翻页">
<a class="section-pager__link section-pager__prev" href="../"><span>上一页 <span aria-hidden="true">←</span></span><strong>第 5 章 高级 SQL</strong></a>
<a class="section-pager__link section-pager__next" href="../52-函数与过程/"><span>下一页 <span aria-hidden="true">→</span></span><strong>5.2 函数与过程</strong></a>
</nav>
