---
title: "10.4 超越 MapReduce：代数运算"
---

<div class="section-context"><a class="section-back" href="../"><span aria-hidden="true">←</span> 第 10 章目录</a><span>第 10 章 大数据</span></div>

# 10.4 超越 MapReduce：代数运算 {#104-超越-mapreduce代数运算}

<div class="chap-meta section-meta"><span>约 4456 字</span><span>阅读约 10 分钟</span></div>

关系代数构成了关系查询处理的基础，它使查询可以被建模为运算树。通过支持这样的代数运算符——它们能作用于含有复杂数据类型记录的数据集，并返回含有类似复杂数据类型记录的数据集——这一思想被推广到了数据类型更复杂的环境。换句话说，查询仍然被表示为一张由运算符构成的图，只是这些运算符不再局限于关系代数原有的那几个，而是可以接受并产生带有任意类型属性的记录；原有的关系运算仍然保留，只是成了这套更大的运算符集合中的一部分。

## 10.4.1 代数运算的动因 {#1041-代数运算的动因}

正如 10.3.6 节所见，关系运算可以用一系列 map 和 reduce 步骤来表达。用这种方式表达任务可能相当繁琐。例如，如果程序员需要计算两个输入的连接，他们应当能够把这件事表达为一个代数运算，而不必通过 map 和 reduce 函数间接地表达。能够使用连接这样的函数，可以大大简化程序员的工作：程序员只需说明“要连接哪两个输入、按什么条件连接”，至于怎么并行、怎么分发数据，则交给系统。

连接运算可以并行执行，所用技术多种多样，我们将在 22.3 节看到。这些技术各有适用条件，但共同的目标都是让多台机器分担连接的工作量。事实上，这样做可能比用 map 和 reduce 函数实现连接高效得多。因此，即使是像 Hive 这样程序员并不直接编写 MapReduce 代码的系统，也能从直接支持连接这类运算中获益。

因此，后几代的并行数据处理系统增加了对其他关系运算的支持，例如连接（包括外连接、半连接这样的变体），以及各种支持数据分析的其他运算。例如，许多机器学习模型可以被建模为这样的运算符：它们以一组记录为输入，输出一组记录，其中多出一个属性，该属性含有模型根据记录的其他属性预测出的值。机器学习算法本身也可以被建模为运算符：它们以一组训练记录为输入，输出一个学到的模型。数据处理往往涉及多个步骤，这些步骤可以被建模为运算符的序列（流水线）或树。

把这些运算统一起来的一个框架，是把它们看作代数运算：以一个或多个数据集为输入，输出一个或多个数据集。按照这种看法，连接、聚集、机器学习模型的训练与应用，乃至用户自己写的任意变换，都只不过是同一类东西的不同实例；一个数据处理任务于是被描述为这些运算所构成的图，执行引擎则负责把这张图并行地跑起来。

回忆一下，在关系代数中（2.6 节），每个运算以一个或多个关系为输入，输出一个关系。这些后几代的并行查询处理系统基于同样的思想，但有几个差别。一个关键差别是，输入数据可以是任意类型，而不像关系模型中那样只由具有原子数据类型的列组成。回忆一下，为支持 SQL 而扩展的关系代数可以把自己限制在简单的算术、字符串和布尔表达式上。相比之下，新一代的代数运算符需要支持更复杂的表达式，因而需要程序设计语言的完整能力。举例来说，某个运算符的“参数”可能就是一个用 Java 或 Scala 写的函数，它可以做任意计算，而不只是比较两个列值的大小。

有若干框架支持对复杂数据做代数运算；如今使用最广的是 Apache Tez 和 Apache Spark。二者定位不同：一个面向系统实现者，一个面向应用开发者。

Apache Tez 提供了一个低层 API，适合系统实现者使用。例如，运行在 Tez 上的 Hive 把 SQL 查询编译成在 Tez 上运行的代数运算。Tez 程序员可以创建由结点构成的树（或者更一般地，DAG），并提供要在每个结点上执行的代码。输入结点从数据源读入数据，并把数据传给其他结点，由这些结点对数据做运算。数据可以划分到多台机器上，每个结点的代码可以在每台机器上执行。由于 Tez 并不是为应用程序员直接使用而设计的，我们不再进一步描述它。

然而，Apache Spark 提供了适合应用程序员使用的高层 API。下面我们更详细地描述 Spark。

## 10.4.2 Spark 中的代数运算 {#1042-spark-中的代数运算}

Apache Spark 是一个被广泛使用的并行数据处理系统，支持多种代数运算。数据可以从各种存储系统输入，也可以输出到各种存储系统。正如关系数据库用关系作为数据表示的主要抽象，Spark 使用一种称为**弹性分布式数据集**（resilient distributed dataset，RDD）的表示，它是可以存放在多台机器上的记录集合。“分布式”一词指的是记录存放在不同的机器上，“弹性”则指对故障的弹性：即使其中一台机器发生故障，记录仍可从存放它们的其他机器上取回。换句话说，RDD 对程序员呈现为一个整体，可以像操作单机上的集合那样对它做变换，而它实际的数据分片、副本存放与故障恢复都由系统负责。

Spark 中的运算符以一个或多个 RDD 为输入，输出也是一个 RDD，这一点与关系代数中运算以关系为输入、输出关系如出一辙。RDD 中存放的记录的类型不是预先定义的，可以是应用期望的任何类型；正因为如此，Spark 并不要求数据先被装入某种固定的表结构，程序可以直接对文件中的原始记录做变换。Spark 还支持一种称为 DataSet 的关系数据表示，我们稍后描述。

Spark 为 Java、Scala 和 Python 提供 API。我们对 Spark 的讲述基于 Java API；三种语言的 API 在概念上一一对应，只是写法不同。

图 10.10 给出了用 Apache Spark 以 Java 编写的词频统计应用；这个程序使用 RDD 数据表示，其 Java 类型称为 `JavaRDD`。注意，`JavaRDD` 需要用尖括号（`<>`）为记录指定类型。在程序中，我们用到的 RDD 是 Java 字符串的 RDD。程序里还用到了 `JavaPairRDD` 类型，它存放带有两个指定类型属性的记录。具有多个属性的记录可以用结构化数据类型而不是基本数据类型来表示。虽然可以使用任何用户定义的数据类型，但预定义的数据类型 `Tuple2`（存放两个属性）、`Tuple3`（存放三个属性）和 `Tuple4`（存放四个属性）被广泛使用；在词频统计中，单词是字符串，计数是整数，所以第二个属性的类型取 Integer。

用 Spark 处理数据的第一步，是把数据从输入表示转换成 RDD 表示，这由 `spark.read().textFile()` 函数完成，它为输入中的每一行创建一条记录。注意，输入可以是一个文件，也可以是含有多个文件的目录；运行在多个结点上的 Spark 系统实际上会把 RDD 划分到多台机器上，尽管程序（在大多数用途上）可以把它当作单台机器上的数据结构来对待。在图 10.10 的示例代码中，结果是一个名为 `lines` 的 RDD，其中的每条记录就是文件中的一行文本。

Spark 程序的下一步是把每一行切分成一个单词数组，办法是对该行调用 `s.split(" ")`；这个函数按空格切分该行，返回一个单词数组；更完整的函数还会按句点、分号等其他标点符号切分输入。对输入 RDD 中的每一行，都可以通过调用 `map()` 函数来施加 split 函数，Spark 中的 `map()` 对每条输入记录返回一条记录。在我们的例子里，我们改用了一个名为 `flatMap()` 的变体，它的工作方式如下：与 `map()` 一样，`flatMap()` 对每条输入记录调用一个用户定义的函数；该函数应当返回一个迭代器。Java 的迭代器支持 `next()` 函数，可以多次调用该函数来取得多个结果。`flatMap()` 函数调用用户定义的函数得到一个迭代器，反复对迭代器调用 `next()` 函数取得多个值，然后返回一个 RDD，其中含有所有输入记录上全部值的并集。因此，`flatMap()` 可以看作“先映射、再展平”两步合一。

!!! tip "map() 与 flatMap() 的区别"
    Spark 的 `map()` 对每条输入记录恰好产出一条记录，记录类型可以任意；`flatMap()` 则要求用户函数返回一个迭代器，它把迭代器中的每个元素都展平为输出 RDD 中的一条记录，因而一条输入记录可以产生零条、一条或多条输出记录。词频统计里“一行 → 多个单词”正是展平操作，所以必须用 `flatMap()`；若误用 `map()`，得到的就是“每行一个单词数组”的 RDD，后续 `mapToPair()` 就无法按键做并行聚合。

```java
import java.util.Arrays;
import java.util.List;

import scala.Tuple2;

import org.apache.spark.api.java.JavaPairRDD;
import org.apache.spark.api.java.JavaRDD;
import org.apache.spark.sql.SparkSession;

public class WordCount {
    public static void main(String[] args) throws Exception {
        if (args.length < 1) {
            System.err.println("Usage: WordCount <file-or-directory-name>");
            System.exit(1);
        }

        SparkSession spark =
                SparkSession.builder().appName("WordCount").getOrCreate();

        JavaRDD<String> lines = spark.read().textFile(args[0]).javaRDD();
        JavaRDD<String> words = lines.flatMap(s -> Arrays.asList(s.split(" ")).iterator());
        JavaPairRDD<String, Integer> ones = words.mapToPair(s -> new Tuple2<>(s, 1));
        JavaPairRDD<String, Integer> counts = ones.reduceByKey((i1, i2) -> i1 + i2);

        counts.saveAsTextFile("outputDir");   // 把输出文件保存在这个目录中

        List<Tuple2<String, Integer>> output = counts.collect();
        for (Tuple2<String, Integer> tuple : output) {
            System.out.println(tuple);
        }
        spark.stop();
    }
}
```

<p class="book-caption">图 10.10　用 Spark 编写的词频统计程序。</p>

图 10.10 中的代码使用了 Java 8 引入的“lambda 表达式”语法，它允许紧凑地定义函数，甚至不必给函数起名字；在这段 Java 代码中，语法

```java
s -> Arrays.asList(s.split(" ")).iterator()
```

定义了一个函数，它接受一个参数 `s`，返回一个表达式，该表达式做下面的事情：对 `s` 施加前面描述的 split 函数，创建一个单词数组；然后用 `Arrays.asList` 把数组转换成一个列表；最后对列表施加 `iterator()` 方法，创建一个迭代器。`flatMap()` 函数按前面描述的方式作用于这个迭代器。

上述步骤的结果是一个名为 `words` 的 RDD，其中每条记录包含一个单词。也就是说，原来的一行已经被拆成了若干条记录。

下一步是创建一个名为 `ones` 的 `JavaPairRDD`，其中含有 `words` 中每个单词所对应的形如“(word, 1)”的对；如果某个单词在输入文件中出现了多次，那么 `words` 和 `ones` 中相应地就有多少条记录。

最后，代数运算 `reduceByKey()` 实现一个分组与聚集步骤。在示例代码中，我们通过把 lambda 函数 `(i1, i2) -> i1 + i2` 传给 `reduceByKey()` 函数，指定用加法来做聚集。`reduceByKey()` 函数作用于一个 `JavaPairRDD`，按第一个属性分组，并用提供的 lambda 函数对第二个属性的值做聚集。当它作用于 `ones` RDD 时，分组依据是单词，也就是第一个属性，而第二个属性的值（在 `ones` RDD 中全是 1）被相加。结果存放在 `JavaPairRDD` 类型的 `counts` 中。注意，`reduceByKey()` 本身就带有分组语义，键相同的记录自然被归到一起，不必像 SQL 那样另外写出分组子句。

一般说来，任何二元函数都可以用来做聚集，只要它对一组值施加时的结果与应用顺序无关。例如求和、求最大值都满足这一要求，而求平均值则不行，因为它还需要知道元素的个数。

最后，`counts` RDD 由 `saveAsTextFile()` 存到文件系统中。这个函数并不只创建一个文件：如果 RDD 本身被划分到多台机器上，它就会创建多个文件。因此，输出目录里通常是一组文件而不是一个文件，后续读取时要把整个目录当作输出来处理。

理解并行处理是如何实现的关键，在于理解下面两点：

- RDD 可以被划分并存放在多台机器上；
- 每个运算都可以在多台机器上并行执行，作用于该机器上已有的那部分 RDD。运算可能会先对其输入重新分区，把相关的记录集中到同一台机器上，然后再并行执行。

例如，`reduceByKey()` 会对输入 RDD 重新分区，把属于同一组的所有记录集中到同一台机器上；不同组的记录可以位于不同的机器上。

Spark 的另一个重要方面是：代数运算未必在函数调用时立即求值，尽管代码看上去像是在这样做。实际上，图中所列的代码创建了一棵运算树；在我们的代码中，叶运算 `textFile()` 从文件读取数据；下一个运算 `flatMap()` 以 `textFile()` 运算为子结点；`mapToPair()` 又以 `flatMap()` 为子结点，依此类推。从关系的角度可以把这些运算符看作定义视图：视图在定义时并不立即执行，而是稍后才执行。因此，代码中各个运算的书写顺序只规定了数据之间的依赖关系，并不规定它们何时真正运行。

整棵运算树实际上只有在某些运算要求对它求值时才被求值。例如，`saveAsTextFile()` 会强制对这棵树求值；其他这类函数还包括 `collect()`，它对树求值并把所有记录带到单台机器上，随后就可以在那里处理这些记录，例如把它们打印出来。

这种对树的**惰性求值**（lazy evaluation，即树在需要时才求值，而不是在定义时求值）的一个重要好处是：在实际求值之前，查询优化器有可能把这棵树改写成另一棵树，它计算相同的结果，但可能执行得更快。我们将在第 16 章学习的查询优化技术，可以用来优化这样的树。例如，优化器可以调整运算的顺序、合并相邻的运算，或者决定哪些中间结果值得留在内存里。

虽然前面的例子创建的是一棵运算树，但一般说来，如果某个运算的结果被一个以上的其他运算使用，这些运算可能构成 DAG 结构。这将导致运算有不止一个父结点，从而可能不再是树；而树中的运算至多只有一个父结点。换句话说，树是 DAG 的一个特例：DAG 允许一个结果被多个下游运算共享，从而不必重复计算。

虽然 RDD 很适合表示某些数据类型（例如文本数据），但很大一部分大数据应用需要处理结构化数据，其中每条记录可能有多个属性。因此 Spark 引入了 DataSet 类型，它支持带有属性的记录。DataSet 类型与广泛使用的 Parquet、ORC 和 Avro 文件格式配合良好（这些格式将在 13.6 节中更详细地讨论），它们正是为了以压缩方式存放具有多个属性的记录而设计的。Spark 还支持 JDBC 连接器，可以从数据库中读取关系。这样，存放在数据仓库或业务数据库中的关系数据，就可以与文件系统中的数据在同一个程序里一起处理。

下面的代码说明如何在 Spark 中读取和处理 Parquet 格式的数据，其中 `spark` 是先前已经打开的 Spark 会话。

```java
Dataset<Row> instructor = spark.read().parquet("...");
Dataset<Row> department = spark.read().parquet("...");
instructor.filter(instructor.col("salary").gt(100000))
          .join(department, instructor.col("dept_name")
                  .equalTo(department.col("dept_name")))
          .groupBy(department.col("building"))
          .agg(count(instructor.col("ID")));
```

上面的 `DataSet<Row>` 类型使用了 `Row` 类型，它允许按列名访问列值。这段代码从 Parquet 文件（文件名在上面的代码中省略）读取 `instructor` 和 `department` 两个关系；Parquet 文件除了存放值之外，还存放列名之类的元数据，这使 Spark 能够为这些关系创建模式。随后，Spark 代码对 `instructor` 关系施加一个过滤（选择）运算，只保留工资高于 100000 的教师；再把结果与 `department` 关系按 `dept_name` 属性做连接；按 `building` 属性（`department` 关系的一个属性）做分组；并对每个组（这里是每座建筑）计算 `ID` 值的个数。

对许多应用来说，能够定义新的代数运算，并在查询中使用这些运算，被证明是非常有用的；也正是这一点，使 Spark 得到了广泛的采用。Spark 系统还支持把 Hive SQL 查询编译成 Spark 的运算树，然后再执行这些运算树。

Spark 还允许 DataSet 使用 `Row` 之外的类。为此，Spark 提出了一项要求：对于该类中的每个属性 `Attr_k`，都必须定义方法 `getAttr_k()` 与 `setAttr_k()`，以便读取和存放该属性的值。假设我们已经创建了一个 `Instructor` 类，并且手上有一个 Parquet 文件，其属性与该类的属性一一对应。那么就可以按如下方式从 Parquet 文件读取数据：

```java
Dataset<Instructor> instructor = spark.read().parquet("...")
    .as(Encoders.bean(Instructor.class));
```

在这种情况下，由 Parquet 提供输入文件中的属性名，Spark 用这些名字把文件中的取值映射到 `Instructor` 类的相应属性上。这一点与 `Row` 不同：使用 `Row` 时，各列的类型在编译时是未知的；而 `Instructor` 各属性的类型在编译时就是已知的，因此可以比使用 `Row` 类型时表示得更紧凑。此外，可以直接用 `Instructor` 类的方法来访问属性；例如，可以用 `getSalary()` 而不必用 `col("salary")`，这样就避免了在运行时把属性名映射为底层记录中位置的开销。关于如何使用这些构造的更多信息，可以参见 Spark 的在线文档 spark.apache.org。

我们对 Spark 的介绍集中在数据库运算上，但如前所述，Spark 还支持许多其他代数运算，例如与机器学习有关的那些运算；这些运算都可以在 DataSet 类型上调用。

<nav class="section-pager" aria-label="章节翻页">
<a class="section-pager__link section-pager__prev" href="../103-mapreduce-范式/"><span>上一页 <span aria-hidden="true">←</span></span><strong>10.3 MapReduce 范式</strong></a>
<a class="section-pager__link section-pager__next" href="../105-流数据/"><span>下一页 <span aria-hidden="true">→</span></span><strong>10.5 流数据</strong></a>
</nav>
