---
title: "10.3 MapReduce 范式"
---

<div class="section-context"><a class="section-back" href="../"><span aria-hidden="true">←</span> 第 10 章目录</a><span>第 10 章 大数据</span></div>

# 10.3 MapReduce 范式 {#103-mapreduce-范式}

<div class="chap-meta section-meta"><span>约 7384 字</span><span>阅读约 17 分钟</span><span>图 3</span></div>

**MapReduce 范式**（MapReduce paradigm）刻画的是并行处理中一种常见的情形：由 `map()` 函数所标识的某种处理被施加到大量输入记录中的每一条记录之上，随后由 `reduce()` 函数所标识的某种形式的聚集被施加到 `map()` 函数的结果之上。`map()` 函数还可以指定分组键（grouping key），使得 `reduce()` 函数中指定的聚集在 `map()` 输出的、由分组键标识的每一个组内分别进行。本节余下部分将详细考察 MapReduce 范式以及 `map()` 和 `reduce()` 函数。

用于并行处理的 MapReduce 范式有着悠久的历史，在函数式编程与并行处理领域可以追溯到几十年前（例如 Lisp 语言就支持 map 和 reduce 函数）。

## 10.3.1 为什么使用 MapReduce？ {#1031-为什么使用-mapreduce}

作为使用 MapReduce 范式的一个引发动机的例子，我们考察下面这个**词频统计**（word count）应用：它以大量文件作为输入，输出每个单词在所有这些文件中出现的次数。所谓“词频统计”，就是数一数每个单词到底出现了多少次。在这里，输入是存放在某个目录中的、数量可能非常多的文件。

我们先考虑只有一个文件的情形。在这种情况下，编写一个程序是直截了当的：它读入文件中的单词，并维护一个内存中的数据结构，记录到目前为止遇到的所有单词及其出现次数。问题在于，如何把上述本质上是顺序执行的算法，推广到这样的环境：其中有数以万计的文件，每个文件包含几十兆到几百兆字节的数据。以顺序方式处理如此巨大的数据量是不可行的。

一种解决办法是把上述方案改写成一个并行程序，让它在多台机器上运行，每台机器处理这些文件中的一部分。随后必须把每台机器上局部算出的计数合并起来，得到最终的计数。需要注意的是，每台机器只看到自己分到的那部分文件，它算出的计数只是全局计数的一部分，因此还需要一套机制把各台机器上的局部结果汇总到一起。在这种情况下，程序员要负责所有“管道”式的基础工作：在不同的机器上启动作业、协调它们，并算出最终答案。此外，这些“管道”代码还必须设法保证：即使机器发生故障，程序仍能完成。也就是说，一旦某台机器在运行途中失效，它承担的那部分工作要能在别的机器上重新做过，而最终结果既不能因此出错，也不能悄悄漏掉一部分。当参与的机器数量很大（比如数以千计）、程序运行时间又很长时，故障是相当频繁的，因此这一点绝不是可有可无的细节。

实现上述要求所需的“管道”代码相当复杂；把它只写一次、然后复用于所有需要的应用，是合理的做法。这正是 MapReduce 系统存在的意义：把通用的部分沉淀下来，让应用开发者只关心自己那一点计算。

MapReduce 系统为程序员提供了一种只指定应用所需核心逻辑的方式，前面提到的那些“管道”细节则由 MapReduce 系统处理。程序员只需提供 `map()` 和 `reduce()` 函数，另外还可以选择性地提供读写数据的函数。程序员提供的 `map()` 和 `reduce()` 函数由 MapReduce 系统施加到数据之上，从而并行地处理数据。程序员无需了解这些“管道”及其复杂性；事实上，在大多数情况下，她可以完全不去理会“程序将在多台机器上并行执行”这一事实。她写下的代码看起来就像是在处理一条一条的记录，至于这些记录分布在哪台机器上、作业如何调度、失败之后如何重试，统统交给系统去管。

MapReduce 方法可以用来为各种各样的应用处理海量数据。上面提到的词频统计程序只是一类文本与文档处理应用的一个玩具式例子。例如，考虑那些接收关键词、返回包含这些关键词的文档的搜索引擎：MapReduce 就可以用来处理文档并建立文本索引，随后再用这些索引高效地找出包含指定关键词的文档。

## 10.3.2 MapReduce 示例一：词频统计 {#1032-mapreduce-示例一词频统计}

我们的词频统计应用可以用下面这些函数在 MapReduce 框架中实现，这些函数我们用伪代码给出。注意，我们的伪代码并不属于任何特定的程序设计语言，它的目的是引入概念。至于如何用特定的语言编写 MapReduce 代码，我们在后面几节中描述。这里先用伪代码把 map-reduce 作业的结构讲清楚，具体的语言细节可以留到需要时再看。

1. 在 MapReduce 范式中，程序员提供的 `map()` 函数被施加到每一条输入记录上，并发出（emit）零个或多个输出数据项，这些数据项随后被传给 `reduce()` 函数。首先要问的是：什么是记录？MapReduce 系统提供了默认做法，把每个输入文件的每一行当作一条记录；这样的默认做法对我们的词频统计应用来说很合适：它简单而通用，大多数按行组织的文本文件都能直接使用。但程序员也可以指定自己的函数，把输入文件切分成记录。

    对词频统计应用而言，`map()` 函数可以把每条记录（每一行）切分成一个个单词，并输出若干条记录，每条记录是一个对 `(word, count)`，其中 `count` 是该单词在这条记录中出现的次数。事实上，在我们这个简化实现中，`map()` 函数做的工作还要少一些：它每找到一个单词就把它输出，计数为 1。这些计数稍后由 `reduce()` 累加起来。至于一条记录与一个单词如何对应，取决于切分方式：若采用默认的按行切分，一行里往往有多个单词，`map()` 就把它们逐个拆开发出；若程序员自定义了切分函数，一条记录也可能是别的东西，例如一份 XML 文档或一条日志项，`map()` 同样只需按自己的需要把它拆成 `(key, value)` 对。词频统计程序中 `map()` 函数的伪代码如图 10.3 所示。

    该函数把记录（一行）切分成一个个单词[^2]。每找到一个单词，`map()` 函数就发出（输出）一条记录 `(word, 1)`。因此，如果文件里只有下面这一句话：

    “One a penny, two a penny, hot cross buns.”

    那么 `map()` 函数输出的记录就是

    ("one", 1), ("a", 1), ("penny", 1), ("two", 1), ("a", 1), ("penny", 1), ("hot", 1), ("cross", 1), ("buns", 1)。

2. MapReduce 系统把 `map()` 函数发出的所有 `(key, value)` 对取来，对它们排序（或者至少是把它们分组），使得具有某个特定键的所有记录聚集在一起。键相同的记录被归为一组，并由与之关联的全部值构成一个列表。随后，这些 `(key, list)` 对被传给 `reduce()` 函数。可见，map 阶段只负责把数据打散成一条条键值对，真正的收拢与聚集发生在 reduce 阶段；这也解释了为什么 map 的输出必须带键：键正是后续分组的依据。

    在我们的词频统计例子中，每个键是一个单词，关联的列表则是为不同文件的不同行生成的计数所构成的列表。用前面的示例数据，这一步的结果如下：

    ("a", [1,1]), ("buns", [1]), ("cross", [1]), ("hot", [1]), ("one", [1]), ("penny", [1,1]), ("two", [1])

    本例中的 `reduce()` 函数把单词计数的列表相加，从而合并这些计数，并输出 `(word, total-count)` 对。对上面的示例输入，`reduce()` 函数输出的记录如下：

    ("one", 1), ("a", 2), ("penny", 2), ("two", 1), ("hot", 1), ("cross", 1), ("buns", 1)。

    `reduce()` 函数的伪代码同样在图 10.3 中给出。由于 `map()` 函数生成的计数全是 1，`reduce()` 函数本来只要数一数列表中有多少个值就够了，但把各个值相加可以带来一些优化，我们后面会看到。

    这里的一个关键问题是：文件很多时，同一个单词可能在不同文件中出现很多次。要把某个特定键的全部值聚到一起，就需要重新组织 `map()` 函数的输出。在拥有许多机器的并行系统中，这需要在机器之间交换属于不同 reduce 键的数据，使得任一特定 reduce 键的所有值都能在同一台机器上获得。这项工作由**洗牌**（shuffle）步骤完成：它在机器之间交换数据，然后对 `(key, value)` 对排序，把同一个键的所有值聚到一起。注意在我们的例子中，单词实际上已经按字母序排好了。对 `map()` 的输出记录进行排序，是系统把一个单词的所有出现聚到一起的一种办法；每个单词对应的列表就是由排好序的记录生成的。

    默认情况下，`reduce()` 函数的输出被送到一个或多个文件，但 MapReduce 系统允许程序员控制输出的去向。

```text
map(String record) {
    for each word in record
        emit(word, 1)
}

reduce(String key, List value_list) {
    String word = key;
    int count = 0;
    for each value in value_list
        count = count + value
    output(word, count)
}
```

<p class="book-caption">图 10.3　在一组文件中进行词频统计的 map-reduce 作业的伪代码。</p>

## 10.3.3 MapReduce 示例二：日志处理 {#1033-mapreduce-示例二日志处理}

作为使用 MapReduce 范式的另一个例子——这个例子更接近传统的数据库查询处理——假定我们有一个记录对某个网站的访问情况的日志文件，其结构如图 10.4 所示。我们的文件访问计数应用的目标是：找出 `slide-dir` 目录下的每个文件在 2013/01/01 到 2013/01/31 之间被访问了多少次。这个应用展示了分析人员利用 Web 日志文件中的数据可能提出的众多问题中的一种。日志中的每一行记录了一次文件访问，含有访问发生的日期、时间和被访问文件的路径。

<figure class="book-figure">
  <img class="zoomable" src="../../../images/ch10/fig-10-4.png" alt="图 10.4 日志文件。" loading="lazy" decoding="async">
  <figcaption>图 10.4　日志文件。</figcaption>
</figure>

对我们的日志文件处理应用而言，输入文件的每一行都可以当作一条记录。`map()` 函数要做的事情如下：它先把输入记录切分成一个个字段，即日期、时间和文件名。如果日期落在要求的日期范围之内，`map()` 函数就发出一条记录 `(filename, 1)`，表示该文件名在这条记录中出现了一次。这个例子中 `map()` 函数的伪代码如图 10.5 所示。

```text
map(String record) {
    String attribute[3];
    break up record into tokens (based on space character), and
        store the tokens in array attribute
    String date = attribute[0];
    String time = attribute[1];
    String filename = attribute[2];
    if (date between 2013/01/01 and 2013/01/31
            and filename starts with "http://db-book.com/slide-dir")
        emit(filename, 1)
}
```

<p class="book-caption">图 10.5　对文件访问进行计数的 map 函数的伪代码。</p>

洗牌步骤把某个特定 reduce 键（在我们的例子中是一个文件名）的所有值聚成一个列表。随后，对每个 reduce 键值都要调用一次程序员提供的 `reduce()` 函数（如图 10.6 所示）。`reduce()` 的第一个参数是 reduce 键本身，第二个参数是一个列表，其中含有 `map()` 函数为该 reduce 键发出的那些记录中的值。在我们的例子中，某个特定键的各个值被相加，得到该文件被访问的总次数。这个数目随后由 `reduce()` 函数输出。注意，`reduce()` 的一次调用只处理一个键：它收到的列表里全是同一个文件名的记录，不会混进别的文件名。

```text
reduce(String key, List value_list) {
    String filename = key;
    int count = 0;
    for each value in value_list
        count = count + value
    output(filename, count)
}
```

<p class="book-caption">图 10.6　对文件访问进行计数的 reduce 函数的伪代码。</p>

如果我们直接使用 `map()` 函数生成的值，那么所有发出的记录的值都是“1”，我们本来只要数一数列表中元素的个数就够了。然而，MapReduce 系统支持一些优化，例如在重新分发之前先对每个输入文件中的值做部分相加。在这种情况下，`reduce()` 函数收到的值未必都是 1，因此我们把各个值相加。

图 10.7 示意性地给出了键和值流经 `map()` 与 `reduce()` 函数的过程。图中 `mk_i` 表示 map 键，`mv_i` 表示 map 输入值，`rk_i` 表示 reduce 键，`rv_i` 表示 reduce 输入值。reduce 的输出没有画出。

<figure class="book-figure">
  <img class="zoomable" src="../../../images/ch10/fig-10-7.png" alt="图 10.7 MapReduce 作业中键与值的流动。" loading="lazy" decoding="async">
  <figcaption>图 10.7　MapReduce 作业中键与值的流动。</figcaption>
</figure>

## 10.3.4 MapReduce 任务的并行处理 {#1034-mapreduce-任务的并行处理}

到目前为止，我们对 `map()` 和 `reduce()` 函数的描述都没有涉及并行处理的问题。不考虑并行处理，我们也能够理解 MapReduce 代码的含义。然而，使用 MapReduce 范式的目的正是要实现并行处理。因此，MapReduce 系统在多台机器上并行地执行 `map()` 函数，每个 map 任务处理数据的一部分，例如某些文件，或者在输入文件非常大时甚至处理一个文件的一部分。这样，map 阶段的工作量就被分摊到许多台机器上，各台机器之间不必互相等待。

类似地，`reduce()` 函数也在多台机器上并行执行，每个 reduce 任务处理 reduce 键的一个子集（注意，对 `reduce()` 函数的某一次具体调用仍然只针对一个 reduce 键）。不同的 reduce 键由不同的 reduce 任务负责，彼此互不干扰，因而 reduce 阶段同样可以并行地完成。

map 任务与 reduce 任务的并行执行如图 10.8 所示。图中，标为 `Part i` 的输入文件分片可以是文件，也可以是文件的一部分。标为 `Map i` 的结点是 map 任务，标为 `Reduce i` 的结点是 reduce 任务。主节点（master node）把 `map()` 和 `reduce()` 代码的副本发送给各个 map 任务和 reduce 任务。map 任务执行这些代码，并把输出数据写到任务所在机器的本地文件中；在写出之前，数据已经按 reduce 键值排好序并分了区，每个 map 结点上为每个 reduce 任务分别创建文件。这些文件由 reduce 任务通过网络取回；一个 reduce 任务取回的文件（来自不同的 map 任务）被合并并排序，以保证某个特定 reduce 键的所有出现都在排好序的文件中聚在一起。随后，reduce 键和值被送给 `reduce()` 函数。这里，map 任务与 reduce 任务之间的数据传递要跨越网络：中间结果先落到执行 map 任务的那台机器的本地磁盘上，一个 reduce 任务则可能要从许多台机器上取回属于自己那几个 reduce 键的数据，再统一交给 `reduce()` 函数。

<figure class="book-figure">
  <img class="zoomable" src="../../../images/ch10/fig-10-8.png" alt="图 10.8 MapReduce 作业的并行处理。" loading="lazy" decoding="async">
  <figcaption>图 10.8　MapReduce 作业的并行处理。</figcaption>
</figure>

MapReduce 系统还需要把文件的输入和输出并行化到多台机器上；否则，存放数据的那一台机器就会成为瓶颈——即使计算本身已经分散到许多台机器上，数据的进出仍可能卡在一处。文件输入输出的并行化可以借助分布式文件系统来完成，例如 Hadoop 分布式文件系统（Hadoop Distributed File System，HDFS）。正如 10.2 节所见，分布式文件系统让若干台机器合作存放文件，把文件划分到这些机器上。此外，文件系统的数据在若干台（通常是三台）机器上做副本，这样即使其中几台机器发生故障，数据仍可从存有故障机器数据副本的其他机器上获得。

如今，除了 HDFS 这样的分布式文件系统之外，MapReduce 系统还借助存储适配器（storage adapter），支持从 HBase、MongoDB、Cassandra 和 Amazon Dynamo 等各种大数据存储系统读入数据；输出同样可以送往这些存储系统中的任何一个。这样一来，MapReduce 作业就可以直接读写存放在这些系统中的数据，而不必先把数据搬到 HDFS 上。

## 10.3.5 Hadoop 中的 MapReduce {#1035-hadoop-中的-mapreduce}

Hadoop 项目用 Java 语言提供了一个被广泛使用的 MapReduce 开源实现。这里我们用 Hadoop 提供的 Java 应用编程接口（application program interface，API）概括其主要特征。我们注意到，Hadoop 还提供了若干其他语言的 MapReduce API，例如 Python 和 C++。

与我们的 MapReduce 伪代码不同，Hadoop 这样的真实实现要求为 `map()` 函数的输入键和输入值、以及输出键和输出值指定类型（伪代码里这些类型都省略了，因为在那里我们只关心逻辑）。类似地，`reduce()` 函数的输入键和值以及输出键和值的类型也需要指定。Hadoop 要求程序员把 `map()` 和 `reduce()` 函数实现为类的成员函数，这些类分别扩展 Hadoop 的 Mapper 类和 Reducer 类。也就是说，程序员并不是直接写两个孤立的函数，而是写两个类，把 map 或 reduce 的逻辑放在类的成员函数里，作业运行时由框架创建这些类的实例并调用相应的方法。Hadoop 允许程序员提供函数把文件切分成记录，或者指定该文件属于 Hadoop 内置了切分函数的那几种文件类型之一。记录如何切分直接影响 map 的输入单位：切得太粗，单个 map 任务就要处理过多数据；切得太细，调度开销又会上升。例如，`TextInputFormat` 指定文件应当按行切分，每一行是一条单独的记录。压缩文件格式如今被广泛使用，其中 Avro、ORC 和 Parquet 是 Hadoop 世界中最常用的压缩文件格式（压缩文件格式在第 13.6 节讨论）。解压缩由系统完成，编写查询的程序员只需指定受支持的类型之一，解压后的表示就会被提供给实现该查询的代码。

Hadoop 中的输入文件可以来自单台机器的文件系统，但对于大型数据集，单机上的文件系统会成为性能瓶颈，因为所有读写都要经过同一台机器。Hadoop MapReduce 允许把输入文件和输出文件存放在 HDFS 这样的分布式文件系统中，从而让多台机器并行地读写数据。这也意味着，输入数据不必先搬进数据库，作业可以直接对文件系统中的文件运行。

除 `reduce()` 函数之外，Hadoop 还允许程序员定义 `combine()` 函数，它可以在执行 `map()` 函数的结点上完成 `reduce()` 操作的一部分。在我们的词频统计例子中，`combine()` 函数会与我们先前看到的 `reduce()` 函数相同。这样，`reduce()` 函数收到的就是某个单词的一组部分计数；由于词频统计的 `reduce()` 函数是把各个值相加，所以即使配合 `combine()` 函数，它也能正确工作。使用 `combine()` 函数的一个好处是减少了必须通过网络传送的数据量：每个运行 map 任务的结点对每个单词只需通过网络发送一个条目，而不必发送多个条目。换句话说，`reduce()` 收到的可能是一组部分计数，而不是每个单词的一串 1；正因为 `reduce()` 做的事情是把各个值相加，它对输入里究竟是原始计数还是部分计数并不在意。

!!! note "注 10.2　combine() 不等于 reduce()"
    `combine()` 只在单个 map 任务的输出上运行，它的输入仍是“一个键 + 该键在本地的若干值”，因此它输出的只是局部结果；真正的全局结果仍需由 `reduce()` 汇总。也正因为如此，`combine()` 只适用于满足结合律与交换律的聚集（如求和、求最大值），对求平均这类需要看到全部数据才能算出的聚集，则不能直接替代 `reduce()`。

Hadoop 中的一个 MapReduce 步骤执行一个 map 函数和一个 reduce 函数。一个程序可以有多个 MapReduce 步骤，每个步骤有自己的 map 和 reduce 函数。Hadoop API 允许一个程序执行多个这样的 MapReduce 步骤。每个步骤的 `reduce()` 输出被写入（分布式）文件系统，并在下一步骤中再读回来。Hadoop 还允许程序员控制作业中并行运行的 map 任务和 reduce 任务的数目：任务数太少，机器就闲着；任务数太多，调度和启动的开销又会盖过收益。

本节余下部分假定读者具备 Java 的基本知识（如果你不熟悉 Java，可以跳过本节余下部分，不会影响后续内容的连贯性；后面关于 Spark 的代码同样用 Java 书写，读起来与这里大同小异）。

图 10.9 给出了我们前面看到的词频统计应用在 Hadoop 中的 Java 实现。为简洁起见，我们省略了 Java 的 import 语句。这段代码定义了两个类，一个实现 Mapper 接口，另一个实现 Reducer 接口。Mapper 类和 Reducer 类是泛型类，它们以键和值的类型作为参数。具体说来，泛型的 Mapper 和 Reducer 接口都接受四个类型参数，分别指定输入键、输入值、输出键和输出值的类型；换句话说，这四个类型参数把 map 的输入与输出、reduce 的输入与输出统统写在了类型里。

图 10.9 中 Map 类的类型定义实现了 Mapper 接口，它指定 map 键的类型为 `LongWritable`（基本上就是一个长整数），而值（即一份文档的全部或一部分）的类型为 `Text`。map 的输出键类型为 `Text`，因为键是一个单词；输出值的类型为 `IntWritable`，即一个整数值。

```java
public class WordCount {
    public static class Map extends Mapper<LongWritable, Text, Text, IntWritable> {
        private final static IntWritable one = new IntWritable(1);
        private Text word = new Text();

        public void map(LongWritable key, Text value, Context context)
                throws IOException, InterruptedException {
            String line = value.toString();
            StringTokenizer tokenizer = new StringTokenizer(line);
            while (tokenizer.hasMoreTokens()) {
                word.set(tokenizer.nextToken());
                context.write(word, one);
            }
        }
    }

    public static class Reduce extends Reducer<Text, IntWritable, Text, IntWritable> {
        public void reduce(Text key, Iterable<IntWritable> values, Context context)
                throws IOException, InterruptedException {
            int sum = 0;
            for (IntWritable val : values) {
                sum += val.get();
            }
            context.write(key, new IntWritable(sum));
        }
    }

    public static void main(String[] args) throws Exception {
        Configuration conf = new Configuration();
        Job job = new Job(conf, "wordcount");
        job.setOutputKeyClass(Text.class);
        job.setOutputValueClass(IntWritable.class);
        job.setMapperClass(Map.class);
        job.setReducerClass(Reduce.class);
        job.setInputFormatClass(TextInputFormat.class);
        job.setOutputFormatClass(TextOutputFormat.class);
        FileInputFormat.addInputPath(job, new Path(args[0]));
        FileOutputFormat.setOutputPath(job, new Path(args[1]));
        job.waitForCompletion(true);
    }
}
```

<p class="book-caption">图 10.9　用 Hadoop 编写的词频统计程序。</p>

词频统计例子的 `map()` 代码用 `StringTokenizer` 把输入的文本值切分成一个个单词，然后对每个单词调用 `context.write(word, one)` 来输出一个键值对；注意 `one` 是一个数值为 1 的 `IntWritable` 对象。

所有 `map()` 调用中具有某个特定键（在我们的例子中是一个单词）的输出值，由 MapReduce 系统的基础设施收集成一个列表。要做到这一点，需要在多个 map 任务与多个 reduce 任务之间交换数据；在分布式环境中，数据必须通过网络传送。为确保某个特定键的所有值都聚到一起，MapReduce 系统通常会对 map 函数输出的键排序，从而保证某个特定键的所有值在排序之后彼此相邻。每个键对应的这个值列表被提供给 `reduce()` 函数。

`reduce()` 输入键的类型与 map 输出键的类型相同。在我们的例子中，`reduce()` 的输入值是一个 Java 的 `Iterable<IntWritable>` 对象，其中含有 map 输出值的列表（`IntWritable` 是 map 输出值的类型）。`reduce()` 的输出键是一个单词，类型为 `Text`；输出值是一个词频，类型为 `IntWritable`。

在我们的例子中，`reduce()` 只是把它在输入中收到的值相加，得到总计数；`reduce()` 用 `context.write()` 函数写出单词和总计数。

注意，在我们这个简单的例子中，各个值都是 1，所以 `reduce()` 只需要数一数它收到多少个值就行了。然而，一般来说 Hadoop 允许程序员声明一个 Combiner 类，它的 `combine()` 函数对单个 map 作业的输出运行；该函数的输出用一个值取代某个键的多个 map 输出值。在我们的例子中，`combine()` 函数只要数一数每个单词出现的次数并输出单个值即可，这个值就是该 map 任务上的局部词频。这些输出随后被传给 `reduce()` 函数，由它把各局部计数相加得到总计数。Combiner 的作用是减少网络上的流量。

一个 MapReduce 作业运行一个 map 步骤和一个 reduce 步骤。一个程序可以有多个 MapReduce 步骤，每个步骤对 map 和 reduce 函数有自己的设置。也就是说，前一步骤的 `reduce()` 输出会作为后一步骤的输入被重新读入，多个步骤串起来就构成一条更长的处理流程。`main()` 函数为每个 MapReduce 作业设置参数，然后执行它。

图 10.9 中的示例代码执行单个 MapReduce 作业，该作业的参数如下：

- 作业中存放 map 和 reduce 函数的类，由方法 `setMapperClass` 和 `setReducerClass` 设置。
- 作业输出键和输出值的类型，分别由方法 `setOutputKeyClass` 和 `setOutputValueClass` 设置为 `Text`（用于单词）和 `IntWritable`（用于计数）。
- 作业的输入格式，由方法 `job.setInputFormatClass` 设置为 `TextInputFormat`。Hadoop 中的默认输入格式就是 `TextInputFormat`，它产生的 map 键的值是文件中的一个字节偏移量，map 值则是文件中一行的内容。由于文件允许大于 4 GB，偏移量的类型是 `LongWritable`。程序员可以为输入格式类提供自己的实现，由它处理输入文件并把文件切分成记录。
- 作业的输出格式，由方法 `job.setOutputFormatClass` 设置为 `TextOutputFormat`。
- 存放输入文件的目录，以及必须创建输出文件的目录，由方法 `addInputPath` 和 `addOutputPath` 设置。

Hadoop 为 MapReduce 作业支持的参数还有很多，例如作业中并行运行的 map 任务和 reduce 任务的数目，分配给每个 map 任务和 reduce 任务的内存量，等等。

## 10.3.6 MapReduce 上的 SQL {#1036-mapreduce-上的-sql}

MapReduce 的许多应用是针对大量非关系数据的并行处理，所用的计算难以用 SQL 表达。例如，我们的词频统计程序就很难用 SQL 表达。现实世界中还有很多 MapReduce 的用法是 SQL 表达不了的，例子包括计算“倒排索引”（inverted index）——所谓倒排索引就是以单词为键、以包含该单词的文档清单为值的索引，而它正是 Web 搜索引擎高效回答关键词查询的关键；另一个例子是计算 Google 的 PageRank（它是衡量网站重要性的一个重要指标，被用来对 Web 搜索查询的答案排序）。这类计算的特点是：要处理的数据量极大，而计算本身又不适合用“表加 SQL 查询”的形式来表达。

然而，也有大量应用曾用 MapReduce 范式做各种数据处理，而它们的逻辑其实很容易用 SQL 表达。如果数据存放在数据库中，那么用 SQL 写这类查询、并在并行数据库系统上执行它们是合理的（并行数据库系统将在第 22 章详细讨论）。对用户来说，用 SQL 比用 MapReduce 范式编写代码容易得多，毕竟 SQL 是声明式的：用户只说明想要什么结果，而不必交代该用哪些 map 和 reduce 步骤去算。但是，许多这类应用的数据存放在文件系统中，而把它们装载进数据库需要耗费可观的时间和空间。

关系运算可以用 map 和 reduce 步骤实现，下面几个例子说明了这一点：选择、分组与聚集、连接这三类核心运算，都可以这样表达。

- 关系选择运算可以用单个 `map()` 函数实现，不需要 `reduce()` 函数（或者用一个只是原样输出其输入、不做任何改动的 `reduce()` 函数）。
- 关系分组与聚集运算 γ 可以用单个 MapReduce 步骤实现：`map()` 输出记录，其 reduce 键取分组属性的值；`reduce()` 函数收到某个分组键对应的全部属性值构成的列表，并对输入列表中的值计算所需的聚集。
- 连接运算可以用单个 MapReduce 步骤实现。考虑等值连接运算 r ⋈ s，其中连接条件是 r.A = s.A。我们定义一个 `map()` 函数，它对每条输入记录 r_i 输出一个对 `(r_i.A, r_i)`，对每条输入记录 s_i 类似地输出一个对 `(s_i.A, s_i)`；map 的输出中还带一个标记，用以说明该输出来自哪个关系（r 还是 s）。对每个连接属性值，`reduce()` 函数被调用一次，它收到的列表中含有具有该连接属性值的全部 r_i 和 s_i 记录。该函数把 r 元组和 s 元组分开，然后输出 r 元组与 s 元组的笛卡尔积，因为这些元组的连接属性值都相同。换句话说，reduce 阶段要做的事情，就是把一个连接属性值所对应的两边记录配成对。

详细过程我们留作练习（习题 10.4）。更复杂的任务，例如含多个运算的查询，可以用多个阶段的 map 和 reduce 任务来表达。

虽然用 MapReduce 范式表达关系查询确实是可行的，但让人亲手这么写可能非常繁琐。用 SQL 写查询要简洁得多，也容易理解，但传统数据库既不允许从文件中访问数据，也不支持对这类查询做并行处理。一边是容易写却跑不动的 SQL，另一边是跑得动却难写的 MapReduce，用户不得不在两者之间做取舍。于是一代新的系统被开发出来，它们允许用 SQL 语言（的变体）编写的查询在存放在文件系统中的数据上并行执行。这些系统包括 Apache Hive（最初由 Facebook 开发）、微软开发的 SCOPE（二者都使用 SQL 的变体），以及 Apache Pig（最初由 Yahoo! 开发），后者使用一种基于关系代数的、名为 Pig Latin 的声明式语言。所有这些系统都允许直接从文件系统读取数据，同时允许程序员定义函数把输入数据转换成记录格式。

所有这些系统都为给定的查询生成一个包含一系列 map 和 reduce 任务的程序，也就是说，SQL 语句最终还是落在 MapReduce 上执行。这些程序被编译，并在 Hadoop 这样的 MapReduce 框架上执行。这些系统变得非常流行，如今用它们编写的查询远多于直接用 MapReduce 范式编写的查询。

如今，Hive 的实现提供了一个选项，可以把 SQL 代码编译成一棵代数运算树，在并行环境中执行。Apache Tez 和 Spark 是两个被广泛使用的平台，它们支持在并行环境中执行代数运算树，或者更一般地，执行**有向无环图**（directed acyclic graph，DAG），我们将在下一节 10.4 中考察它们。

[^2]: 我们省略了一行如何切分成单词的细节。在实际实现中，会先去掉非字母字符，并把大写字母映射为小写，然后按空格切分该行，生成一个单词列表。

<nav class="section-pager" aria-label="章节翻页">
<a class="section-pager__link section-pager__prev" href="../102-大数据存储系统/"><span>上一页 <span aria-hidden="true">←</span></span><strong>10.2 大数据存储系统</strong></a>
<a class="section-pager__link section-pager__next" href="../104-超越-mapreduce代数运算/"><span>下一页 <span aria-hidden="true">→</span></span><strong>10.4 超越 MapReduce：代数运算</strong></a>
</nav>
