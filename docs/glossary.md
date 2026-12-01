---
title: 术语表
hide:
  - toc
---

# 术语表

<p class="page-lead">全书术语按卷汇集，卷内按英文条目排序；「章」列为该词首次出现的章节，说明中的「—」表示该词条来自正文标注、暂未单独释义。</p>

<h2 id="g-vol-1">第一卷　关系模型与 SQL</h2>

| English | 中文 | 说明 | 章 |
|---|---|---|---|
| aggregate function | 聚集函数 | 以值集合（或多重集）为输入、返回单个值的函数，如 avg、min、max、sum、count。 | 3 |
| aggregation | 聚集 | 在取值集合或分组上计算函数 | 2 |
| application server | 应用服务器 | 承载业务逻辑的中间层 | 1 |
| arity | 元数 | 关系的属性数目 | 2 |
| assertion | 断言 | 要求数据库始终满足的声明式谓词 | 4 |
| assignment | 赋值 | ←，把表达式结果赋给临时关系变量 | 2 |
| atomic domain | 原子域 | 域中元素被视为不可再分的单位 | 2 |
| atomicity | 原子性 | 全做或全不做 | 1 |
| attribute | 属性 | 表中的一列 | 2 |
| authorization | 授权 | 规定用户可执行何种访问 | 1 |
| authorization graph | 授权图 | 表示权限传递关系的有向图 | 4 |
| blob | blob | 二进制大对象类型（保留原文） | 4 |
| buffer manager | 缓冲区管理器 | 在磁盘与主存间搬运并缓存数据 | 1 |
| callable statement | 可调用语句 | 用于调用 SQL 过程或函数的语句 | 5 |
| candidate key | 候选码 | 不含仍是超码的真子集的超码 | 2 |
| Cartesian product | 笛卡尔积 | ×，元组拼接 | 2 |
| cascade | 级联 | 把删除或更新传播到引用元组 | 4 |
| cascading revocation | 级联收回 | 收回权限时连带收回经其转授的权限 | 4 |
| catalog | 目录 | 命名层次的最上层，可包含模式 | 4 |
| check clause | check 子句 | 规定每个元组都必须满足的谓词 | 4 |
| clob | clob | 字符大对象类型（保留原文） | 4 |
| commit | 提交 | 使事务的更新在数据库中永久化 | 4 |
| compatible relation | 相容关系 | 属性数目相同且对应属性类型相同的关系 | 2 |
| composition | 复合 | 把关系运算组合成关系代数表达式 | 2 |
| concurrency-control manager | 并发控制管理器 | 控制并发事务的相互作用 | 1 |
| consistency | 一致性 | 事务保持数据库约束 | 1 |
| constraint | 约束 | 对数据库状态施加的限制，违反约束的更新会被拒绝。 | 3 |
| correlated subquery | 相关子查询 | 使用外层查询相关名（如 exists 中的 S.course id）的子查询。 | 3 |
| correlation name | 相关名 | 给关系起的替代名（如 T、S），亦称表别名、相关变量或元组变量。 | 3 |
| cross join | 交叉连接 | 笛卡尔积的同义表达，第 4 章介绍。 | 3 |
| cross-tabulation | 交叉表 | 行值与列值交叉汇总得到的表 | 5 |
| cube | 立方体 | 按属性所有子集生成分组 | 5 |
| current role | 当前角色 | 会话中作为授权者的角色 | 4 |
| data abstraction | 数据抽象 | 隐藏存储与维护细节 | 1 |
| data analytics | 数据分析 | 处理数据以得出结论 | 1 |
| data definition language (DDL) | 数据定义语言 | 定义、删除和修改关系模式的命令集合。 | 3 |
| data dictionary | 数据字典 | 存放元数据的系统表 | 1 |
| data inconsistency | 数据不一致 | 同一数据的多个副本不相符 | 1 |
| data manipulation language (DML) | 数据操纵语言 | 查询、插入、删除和修改元组的命令集合。 | 3 |
| data mining | 数据挖掘 | 知识发现与大规模高效实现 | 1 |
| data model | 数据模型 | 描述数据、关系、语义与约束的概念工具 | 1 |
| data redundancy | 数据冗余 | 同一信息在多地重复 | 1 |
| data type | 数据类型 | char、varchar、int、numeric 等属性取值类型。 | 3 |
| data-definition language (DDL) | 数据定义语言 | 指定模式与数据属性 | 1 |
| data-definition language, DDL | 数据定义语言 | — | 1 |
| data-manipulation language (DML) | 数据操纵语言 | 表达查询与更新 | 1 |
| data-manipulation language, DML | 数据操纵语言 | — | 1 |
| database | 数据库 | 通常指 DBMS 所管理的数据集合 | 1 |
| database administrator (DBA) | 数据库管理员 | 对系统拥有集中控制权 | 1 |
| database administrator, DBA | 数据库管理员 | — | 1 |
| database instance | 数据库实例 | 数据库在某一时刻的数据快照 | 2 |
| database schema | 数据库模式 | 数据库的逻辑设计 | 2 |
| database-management system (DBMS) | 数据库管理系统 | 相互关联的数据集合 + 访问这些数据的程序 | 1 |
| database-management system, DBMS | 数据库管理系统 | — | 1 |
| declarative | 声明式 | 只描述所需信息的查询语言类别 | 2 |
| degree | 度 | 关系的度，即属性数目，与元数同义 | 2 |
| dictionary | 字典 | 存放元数据与约束名的系统表（数据字典） | 4 |
| distinct type | distinct 类型 | 不允许隐式相互赋值的用户定义类型 | 4 |
| domain | 域 | 属性所允许取值的集合 | 2 |
| domain constraint | 域约束 | 属性取值必须属于其域 | 1 |
| duplicate | 重复 | 关系或结果中出现的相同元组；SQL 默认保留重复，可用 distinct 消除。 | 3 |
| durability | 持久性 | 提交后的结果持久保留 | 1 |
| dynamic SQL | 动态 SQL | 在运行时构造并提交 SQL 语句 | 5 |
| embedded SQL | 嵌入式 SQL | 在通用编程语言中直接书写 SQL | 5 |
| entity-relationship model | 实体-联系模型 | 用实体及实体间联系建模 | 1 |
| evaluation plan | 求值计划 | 查询的底层执行指令序列 | 1 |
| eventual consistency | 最终一致性 | 副本最终收敛 | 1 |
| except | 差 | 出现在第一个输入而不出现在第二个输入中的元组；except all 按重复数目之差保留重复。 | 3 |
| file manager | 文件管理器 | 管理磁盘空间分配与文件结构 | 1 |
| file-processing system | 文件处理系统 | 用操作系统文件保存记录 | 1 |
| foreign key | 外码 | 引用另一关系主码的属性集 | 2 |
| foreign-key constraint | 外码约束 | 外码取值必须存在于被引用关系的主码中 | 2 |
| full outer join | 全外连接 | 同时保留两侧关系中的不匹配元组 | 4 |
| functional | 函数式 | 以无副作用函数求值描述计算的查询语言类别 | 2 |
| grant | 授予 | 把权限赋予用户或角色 | 4 |
| group by | 分组 | 按指定属性把元组划入若干分组的子句。 | 3 |
| having clause | having 子句 | 在分组形成之后对分组施加条件的子句，其中可以使用聚集函数。 | 3 |
| imperative | 命令式 | 以运算序列描述计算的查询语言类别 | 2 |
| index | 索引 | 指向数据项的辅助数据结构 | 1 |
| inner join | 内连接 | 只保留匹配元组的连接，与本章 where 匹配的语义一致。 | 3 |
| instance | 实例 | 某一时刻数据库中的信息集合 | 1 |
| integrity constraint | 完整性约束 | 数据库必须满足的条件，如主码、外码和 not null。 | 3 |
| intersect | 交 | 两个关系元组的交集；intersect all 按重复数目的较小者保留重复。 | 3 |
| JDBC | JDBC | Java 语言的数据库访问 API | 5 |
| join | 连接 | ⋈，选择与笛卡尔积的合并 | 2 |
| join condition | 连接条件 | 规定被连接元组如何匹配的谓词 | 4 |
| join type | 连接类型 | 内连接与左外连接、右外连接、全外连接 | 4 |
| key | 码 | 主码、候选码、超码的统称 | 2 |
| large object | 大对象 | 存放照片、图像、视频等大数据项的类型 | 4 |
| left outer join | 左外连接 | 只保留左侧关系中的不匹配元组 | 4 |
| logical level | 逻辑层 | 描述存了什么数据及关系 | 1 |
| logical schema | 逻辑模式 | 逻辑层的数据库设计 | 1 |
| materialized view | 物化视图 | 结果被实际存储的视图。 | 3 |
| metadata | 元数据 | 关于数据的数据 | 1 |
| multiset | 多重集 | 允许包含重复元素的集合 | 2 |
| multiset relational algebra | 多重集关系代数 | 允许重复的扩展关系代数，用于刻画 SQL 的语义。 | 3 |
| naive users | 普通用户 | 通过预定义界面交互 | 1 |
| natural join | 自然连接 | 对公共属性取相等值的隐式连接 | 2 |
| nested subquery | 嵌套子查询 | 出现在外层查询 where 或 from 等子句中的子查询。 | 3 |
| no action | 无动作 | 约束被违反时不采取补救动作 | 4 |
| not null | 非空 | 禁止属性取空值的约束 | 4 |
| null | 空值 | 表示取值未知或不存在 | 2 |
| object-based data model | 基于对象的数据模型 | 融合封装、方法与对象标识 | 1 |
| ODBC | ODBC | 最初面向 C 语言的开放数据库连接 API | 5 |
| on condition | on 条件 | 连接表达式中给出连接谓词的部分。 | 3 |
| online transaction processing | 联机事务处理 | 大量用户、小量读写 | 1 |
| ordering | 排序 | 用 order by 子句按属性升序或降序排列结果元组。 | 3 |
| outer join | 外连接 | 用空值保留未匹配元组 | 2 |
| pattern matching | 模式匹配 | 用 like 运算符与 %、_ 通配符对字符串进行的匹配。 | 3 |
| physical data independence | 物理数据独立性 | 应用不依赖物理模式 | 1 |
| physical level | 物理层 | 描述数据实际如何存储 | 1 |
| physical schema | 物理模式 | 物理层的数据库设计 | 1 |
| pivot | 透视 | 把某一属性的取值转为结果中的列 | 5 |
| prepared statement | 预备语句 | 预先编译、可带参数的 SQL 语句 | 5 |
| primary key | 主码 | 设计者选定的候选码 | 2 |
| primary key constraint | 主码约束 | 主码所代表的现实世界约束 | 2 |
| privilege | 权限 | 具体的读、插、改、删等许可 | 4 |
| projection | 投影 | Π，保留指定属性并去除重复 | 2 |
| query | 查询 | 请求检索信息的语句 | 1 |
| query language | 查询语言 | DML 中涉及检索的部分 | 1 |
| query optimization | 查询优化 | 选择代价最低的求值计划 | 1 |
| query processor | 查询处理器 | 编译并执行 DDL/DML | 1 |
| ranking | 排名 | 用 rank、dense_rank、row_number 等为行排序编号 | 5 |
| recovery manager | 恢复管理器 | 检测故障并恢复数据库 | 1 |
| recursive view | 递归视图 | 在定义中引用自身的视图 | 5 |
| referenced relation | 被引用关系 | 被外码引用的关系 r₂ | 2 |
| referencing relation | 引用关系 | 含有外码的关系 r₁ | 2 |
| referential integrity | 参照完整性 | 外码值必须存在于被参照关系中 | 1 |
| referential integrity constraint | 参照完整性约束 | — | 4 |
| referential-integrity constraint | 参照完整性约束 | — | 2 |
| relation | 关系 | 表和关系是同义词 | 2 |
| relation instance | 关系实例 | 关系在某一时刻所含的一组元组 | 2 |
| relation schema | 关系模式 | 关系的逻辑设计，含属性及其域 | 2 |
| relational algebra | 关系代数 | 以关系为输入输出的一组运算 | 2 |
| relational database | 关系数据库 | — | 2 |
| relational model | 关系模型 | 用表（关系）表示数据 | 1 |
| rename | 更名 | ρ，为关系或属性命名 | 2 |
| restrict | 限制 | 存在级联影响时拒绝收回操作 | 4 |
| result set | 结果集 | 查询返回的元组集合，可逐行取用 | 5 |
| revoke | 收回 | 撤销先前授予的权限 | 4 |
| right outer join | 右外连接 | 只保留右侧关系中的不匹配元组 | 4 |
| role | 角色 | 一组权限的集合，可授予用户或其他角色 | 4 |
| rollback | 回滚 | 撤销事务已执行的全部更新 | 4 |
| rollup | 上卷 | 按属性前缀逐层生成分组 | 5 |
| row constructor | 行构造器 | (v1, …, vn) 形式的元组记法，可用于元组比较与 in 测试。 | 3 |
| row-level authorization | 行级授权 | 在元组（行）粒度上限制访问 | 4 |
| row-level trigger | 行级触发器 | 对每个受影响的元组各执行一次 | 5 |
| scalar subquery | 标量子查询 | 只返回单个属性、单个元组的子查询，可出现在任何允许返回值表达式的位置。 | 3 |
| schema | 模式 | 数据库的整体设计；与程序的变量声明类比 | 1 |
| schema diagram | 模式图 | 显示关系、属性及主码外码的图形 | 2 |
| section | 课程段 | 课程的一次单独开设 | 2 |
| selection | 选择 | σ，按谓词选出元组 | 2 |
| semi-structured data model | 半结构化数据模型 | 同类数据项可有不同属性集 | 1 |
| set difference | 差 | −，需相容关系 | 2 |
| set intersection | 交 | ∩，需相容关系 | 2 |
| set null | 置空 | 约束被违反时把引用字段置为空值 | 4 |
| set operation | 集合运算 | union、intersect、except 等作用于关系的运算。 | 3 |
| sophisticated users | 熟练用户 | 用查询语言或分析工具交互 | 1 |
| SQL environment | SQL 环境 | 每个连接对应的默认目录、模式与用户标识 | 4 |
| statement-level trigger | 语句级触发器 | 对每条触发语句执行一次 | 5 |
| storage manager | 存储管理器 | 底层数据与应用程序/查询之间的接口 | 1 |
| stored procedure | 存储过程 | 存储在数据库中、可被调用的过程 | 5 |
| string operation | 字符串运算 | 连接、取子串、求长度、大小写转换、trim 等字符串函数以及 like 匹配。 | 3 |
| subquery | 子查询 | 嵌套在另一个查询内部的 select-from-where 表达式。 | 3 |
| subschema | 子模式 | 视图层的模式 | 1 |
| superkey | 超码 | 能唯一标识元组的属性集 | 2 |
| table | 表 | 关系在 SQL 与商用系统中的通常说法 | 2 |
| table function | 表函数 | 返回一张表（多行）的函数 | 5 |
| theta join | θ 连接 | ⋈_θ，带谓词 θ 的连接 | 2 |
| three-tier architecture | 三层体系结构 | 客户端—应用服务器—数据库 | 1 |
| three-valued logic | 三值逻辑 | 真值取 true、false、unknown 的逻辑体系。 | 3 |
| transaction | 事务 | 执行单一逻辑功能的操作集合 | 1 |
| transition table | 迁移表 | 触发器内引用受影响元组的临时表 | 5 |
| transitive closure | 传递闭包 | 由关系反复复合得到的关系 | 5 |
| trigger | 触发器 | 在指定事件发生时自动执行的动作 | 5 |
| tuple | 元组 | 表中的一行 | 2 |
| two-tier architecture | 两层体系结构 | 客户端应用直接调用数据库 | 1 |
| union | 并 | ∪，需相容关系 | 2 |
| unique | 唯一 | 声明所列属性构成超码 | 4 |
| unknown | 未知 | 涉及空值的比较所得的逻辑值，是 true、false 之外的第三个真值。 | 3 |
| updatable view | 可更新视图 | 允许在其上执行插入、更新、删除的视图 | 4 |
| user-defined type | 用户定义类型 | 用 create type 定义的类型 | 4 |
| using clause | using 子句 | 连接表达式中指定同名连接属性的子句。 | 3 |
| view | 视图 | 由查询定义的虚关系，其定义由 SQL DDL 中的命令给出。 | 3 |
| view level | 视图层 | 只描述数据库的一部分 | 1 |
| view maintenance | 视图维护 | 底层关系变化时更新物化视图的过程 | 4 |
| virtual private database (VPD) | 虚拟专用数据库 | Oracle 提供的行级授权机制 | 4 |
| window function | 窗口函数 | 在一组相关行（窗口）上求值的函数 | 5 |
| with check option | 检查选项 | 置于视图定义末尾，拒绝不满足 where 条件的插入或更新 | 4 |
| with clause | with 子句 | 为当前查询定义临时关系的子句，由 SQL:1999 引入。 | 3 |

<h2 id="g-vol-2">第二卷　数据库设计</h2>

| English | 中文 | 说明 | 章 |
|---|---|---|---|
| Armstrong&#x27;s axioms | Armstrong 公理 | 自反、增广、传递三条推理规则 | 7 |
| attribute closure | 属性闭包 | 由属性集 α 在函数依赖集 F 下能推出的全部属性 | 7 |
| attribute inheritance | 属性继承 | 子实体集自动拥有上层实体集的属性 | 6 |
| binary relationship | 二元联系 | 涉及两个实体集的联系 | 6 |
| Boyce-Codd normal form | BCNF | 对每个非平凡函数依赖 α → β，α 都是超码 | 7 |
| canonical cover | 正则覆盖 | 与 F 等价、且右边单一且无冗余属性的最小依赖集 | 7 |
| completeness constraint | 完备性约束 | 规定高层实体是否必须属于某个低层实体集 | 6 |
| composite attribute | 复合属性 | 可再分为若干子属性的属性 | 6 |
| conceptual design | 概念设计 | 用高层模型（如 E-R 模型）刻画企业数据 | 6 |
| containment relationship | 包含关系 | 高层实体集包含低层实体集的关系 | 6 |
| dependency preservation | 依赖保持 | 所有函数依赖都能在分解后的某个模式上检查 | 7 |
| derived attribute | 派生属性 | 取值由其他属性计算得到的属性 | 6 |
| discriminator | 分辨符 | 弱实体集用以区分同一标识实体下各实体的属性 | 6 |
| disjoint specialization | 不相交特化 | 一个实体至多属于一个子实体集 | 6 |
| entity set | 实体集 | 具有相同性质（属性）的实体的集合 | 6 |
| existence dependent | 存在依赖 | 弱实体集的存在依赖于标识性实体集 | 6 |
| extraneous attribute | 无关属性 | 可从函数依赖中删去而不改变闭包的属性 | 7 |
| first normal form | 第一范式 | 所有属性的域都是原子的 | 7 |
| fourth normal form | 第四范式 | 对每个非平凡多值依赖 α →→ β，α 是超码 | 7 |
| functional dependency | 函数依赖 | 若两个元组在 α 上取值相同，则它们在 β 上也必相同，记作 α → β | 7 |
| generalization | 泛化 | 把若干实体集的共同特征合并为上层实体集 | 6 |
| identifying attribute | 标识属性 | 弱实体集主码中用于区分的属性 | 6 |
| identifying entity set | 标识性实体集 | 弱实体集所依赖的强实体集 | 6 |
| identifying relationship | 识别联系 | 把弱实体集与其标识性实体集联系起来的联系 | 6 |
| ISA relationship | ISA 联系 | 表示“是一种”的父类与子类联系 | 6 |
| lattice | 格 | 多重继承形成的偏序结构 | 6 |
| logical design | 逻辑设计 | 把概念模型映射为具体数据模型的模式 | 6 |
| lossless decomposition | 无损分解 | 分解后自然连接能还原原关系，不丢失信息 | 7 |
| lossy decomposition | 有损分解 | 分解后自然连接产生多余元组，丢失信息 | 7 |
| mapping cardinality | 映射基数 | 一个实体能与多少实体通过联系集相关联 | 6 |
| minimal superkey | 最小超码 | 不含多余属性的超码，即候选码 | 6 |
| multiple inheritance | 多重继承 | 一个子类可以有多个父类，形成格 | 6 |
| multivalued attribute | 多值属性 | 一个实体可以有多个取值的属性 | 6 |
| multivalued dependency | 多值依赖 | α →→ β：α 的取值决定一组 β 值，与其余属性无关 | 7 |
| multivalued dependency closure | 多值依赖闭包 | 由多值依赖集能推出的全部依赖 | 7 |
| normal form | 范式 | 关系模式满足的一类约束条件 | 7 |
| normalization | 规范化 | 把模式分解为满足某种范式的一系列模式 | 7 |
| overlapping specialization | 重叠特化 | 一个实体可同时属于多个子实体集 | 6 |
| partial participation | 部分参与 | 实体集中只有部分实体参与该联系集 | 6 |
| physical design | 物理设计 | 决定数据在存储介质上的组织与访问方式 | 6 |
| quaternary relationship set | 四元联系集 | 涉及四个实体集的联系集 | 6 |
| redundancy | 冗余 | 模式或图中重复表达的信息 | 6 |
| relationship set | 联系集 | 若干实体集之间的关联 | 6 |
| repetition of information | 信息重复 | 同一事实在多个元组中重复出现，导致更新异常 | 7 |
| role indicator | 角色指示符 | 在联系集上标明实体所扮演角色的记号 | 6 |
| second normal form | 第二范式 | 每个非主属性都完全依赖于候选码 | 7 |
| single inheritance | 单继承 | 一个子类只有一个父类 | 6 |
| specialization | 特化 | 在实体集内按区分特征划分出子实体集 | 6 |
| subclass | 子类 | 特化得到的下层实体集 | 6 |
| superclass | 超类 | 泛化得到的上层实体集 | 6 |
| ternary relationship | 三元联系 | 涉及三个实体集的联系 | 6 |
| third normal form | 第三范式 | 对每个非平凡函数依赖 α → β，α 是超码或 β 的每个属性都属于某个候选码 | 7 |
| time slot | 时间段 | 一节课的开始时间、结束时间与星期 | 6 |
| total participation | 全部参与 | 实体集中的每个实体都参与该联系集 | 6 |
| transaction time | 事务时间 | 事实被记录到数据库中的时间 | 7 |
| UML class diagram | UML 类图 | 用统一建模语言表示的类与关联 | 6 |
| valid time | 有效时间 | 事实在现实世界中成立的时间区间 | 7 |
| weak entity set | 弱实体集 | 没有足够属性构成主码、依赖标识性实体集的实体集 | 6 |

<h2 id="g-vol-3">第三卷　应用与大数据</h2>

| English | 中文 | 说明 | 章 |
|---|---|---|---|
| Ajax | Ajax | 不刷新页面即可与服务器交换数据的客户端技术 | 9 |
| application performance | 应用性能 | 应用对请求的响应时间与吞吐能力 | 9 |
| asymmetric-key encryption | 非对称密钥加密 | 加密与解密使用不同密钥 | 9 |
| audit trail | 审计追踪 | 记录敏感操作的日志链 | 9 |
| authentication | 认证 | 确认用户身份的过程 | 9 |
| big data | 大数据 | 数据量、形态与速度超出传统关系数据库处理能力的数据 | 10 |
| bulk synchronous processing | 整体同步处理 | 按超步同步推进的图计算模型，即 BSP | 10 |
| business logic | 业务逻辑 | 实现业务规则与计算的代码 | 9 |
| cache eviction | 缓存淘汰 | 缓存满时按策略移除条目的过程 | 9 |
| cascading stylesheet | 层叠样式表 | 控制网页呈现样式的规则集，即 CSS | 9 |
| certification authority | 认证机构 | 签发并管理数字证书的机构 | 9 |
| challenge-response | 质询-响应 | 服务器发出随机质询、客户端用密钥应答的认证方式 | 9 |
| clear text | 明文 | 未加密的原始数据 | 9 |
| column-family store | 列族存储 | 按列族组织稀疏数据的存储 | 10 |
| combiner | 合并函数 | 在 map 端对中间结果做局部归约的函数 | 10 |
| common gateway interface | 公共网关接口 | 早期让 Web 服务器调用外部程序的接口，即 CGI | 9 |
| complex event processing | 复杂事件处理 | 在事件流上匹配模式并触发动作的技术 | 10 |
| connection pool | 连接池 | 复用数据库连接的缓冲池，避免频繁建立连接 | 9 |
| connection pool manager | 连接池管理器 | 统一分配与回收数据库连接的组件 | 9 |
| continuous query | 连续查询 | 持续运行、对新到数据不断求值的查询 | 10 |
| cookie | Cookie | 服务器存放在浏览器中的小段状态数据 | 9 |
| cross-site request forgery | 跨站请求伪造 | 诱使已登录用户的浏览器发出非预期请求 | 9 |
| cross-site scripting | 跨站脚本 | 把脚本注入页面并在他人浏览器中执行 | 9 |
| Cypher | Cypher | 面向属性图的查询语言 | 10 |
| data sink | 数据汇 | 流处理中接收输出的终点 | 10 |
| data-at-rest | 静态数据 | 已持久存储、不再变化的数据 | 10 |
| dataflow engine | 数据流引擎 | 以有向无环图组织算子、按数据流执行的引擎 | 10 |
| denial-of-service attack | 拒绝服务攻击 | 用大量请求耗尽服务资源的攻击 | 10 |
| dictionary attack | 字典攻击 | 逐一尝试常见口令以猜测用户口令 | 9 |
| digital certificate | 数字证书 | 由认证机构签发、绑定身份与公钥的凭证 | 9 |
| digital signature | 数字签名 | 用私钥生成、可用公钥验证的签名 | 9 |
| directed acyclic graph | 有向无环图 | 流处理中描述算子与数据流向的图 | 10 |
| discretized stream | 离散化流 | 把流按小批次切分后当作 RDD 序列处理 | 10 |
| Document Object Model | 文档对象模型 | 把 HTML/XML 文档表示为可编程对象树的接口，即 DOM | 9 |
| document store | 文档存储 | 以 JSON/BSON 等文档为单位存放数据的存储 | 10 |
| encryption | 加密 | 用密钥把明文变换为密文 | 9 |
| fault tolerance | 容错 | 节点失败时重新执行任务、保证作业完成的能力 | 10 |
| fine-grained authorization | 细粒度授权 | 授权到具体记录或字段 | 9 |
| graph database | 图数据库 | 以顶点与边为核心数据模型的数据库 | 10 |
| graph store | 图存储 | 以顶点与边组织数据的存储 | 10 |
| grouping key | 分组键 | reduce 阶段按此键把中间结果分组 | 10 |
| Hadoop Distributed File System | Hadoop 分布式文件系统 | Hadoop 的分布式存储层，以块为单位多副本存放数据 | 10 |
| hopping window | 跳跃窗口 | 长度固定、按步长滑动且可重叠的窗口 | 10 |
| HyperText Markup Language | 超文本标记语言 | 用标签描述网页结构的语言，即 HTML | 9 |
| HyperText Transfer Protocol | 超文本传输协议 | Web 客户端与服务器之间传输请求与响应的协议，即 HTTP | 9 |
| information retrieval | 信息检索 | 在非结构化文本中定位相关文档的技术 | 8 |
| initialization vector | 初始化向量 | 分组加密时与首块异或的随机值 | 9 |
| inverted index | 倒排索引 | 从词项映射到包含该词项的文档或位置 | 8 |
| Java Persistence API | Java 持久化 API | Java 中对象持久化的标准接口，即 JPA | 9 |
| Java Server Pages | Java 服务器页面 | 在 HTML 中嵌入 Java 代码的服务端页面技术，即 JSP | 9 |
| JSON | JSON | JavaScript 对象表示法，一种半结构化的文本格式 | 8 |
| key-value pair | 键值对 | map 阶段输出的中间数据单位 | 10 |
| key-value store | 键值存储 | 按键取值的一类 NoSQL 存储 | 10 |
| keyword query | 关键词查询 | 以若干词项表达检索需求 | 8 |
| lambda architecture | λ 架构 | 批处理层与流处理层并用的架构 | 10 |
| lambda expression | lambda 表达式 | 可作为值传递的匿名函数 | 10 |
| lazy evaluation | 惰性求值 | 仅在结果被需要时才执行计算 | 10 |
| man-in-the-middle attack | 中间人攻击 | 攻击者截获并可能篡改双方通信 | 9 |
| map function | map 函数 | 把输入记录转换为若干键值对的函数 | 10 |
| map task | map 任务 | 处理一个输入分片的 map 阶段任务 | 10 |
| MapReduce | MapReduce | 以 map 与 reduce 两阶段处理大规模数据的编程模型 | 10 |
| master node | 主节点 | 调度任务、跟踪作业状态的节点 | 10 |
| model-view-controller | 模型-视图-控制器 | 把数据、界面与流程分离的架构模式，即 MVC | 9 |
| nonrepudiation | 不可否认性 | 签名者事后无法否认其签名 | 9 |
| NoSQL | NoSQL | 不以关系模型为核心的数据库系统的统称 | 10 |
| object identifier | 对象标识 | 对象的唯一标识，独立于其属性取值 | 8 |
| object orientation | 面向对象 | 以对象、类与继承组织数据的设计方式 | 8 |
| object-relational mapping | 对象-关系映射 | 在关系元组与程序对象之间自动转换的技术，即 ORM | 9 |
| object-relational system | 对象关系系统 | 在关系数据库中加入对象特性的系统 | 8 |
| one-time password | 一次性口令 | 每次使用后即失效的口令 | 9 |
| path expression | 路径表达式 | 用路径定位嵌套数据中的字段 | 8 |
| presentation logic | 表示逻辑 | 生成并格式化用户界面的代码 | 9 |
| privacy | 隐私 | 个人数据的收集、使用与保护 | 9 |
| private key | 私钥 | 非对称加密中保密的密钥 | 9 |
| Progressive Web App | 渐进式 Web 应用 | 具备离线与类原生体验的 Web 应用，即 PWA | 9 |
| property graph | 属性图 | 顶点与边都可带属性的图模型 | 10 |
| pseudocode | 伪代码 | 描述算法逻辑、不针对具体语言的写法 | 10 |
| pub-sub system | 发布-订阅系统 | 生产者发布主题、消费者订阅主题的消息系统 | 10 |
| public key | 公钥 | 非对称加密中公开的密钥 | 9 |
| publish-subscribe | 发布-订阅 | 生产者发布消息、多个消费者订阅的消息分发方式 | 10 |
| punctuation | 标点 | 标记流中一段时间内不再有数据到来的信号 | 10 |
| query-result caching | 查询结果缓存 | 缓存查询结果，减少重复计算与数据库访问 | 9 |
| RDD | RDD | 弹性分布式数据集的简称 | 10 |
| reduce function | reduce 函数 | 对同一键的一组值做归约的函数 | 10 |
| reduce key | reduce 键 | map 输出中用于分组的键 | 10 |
| reduce task | reduce 任务 | 处理一组键的 reduce 阶段任务 | 10 |
| region query | 区域查询 | 找出与给定区域相交的空间对象 | 8 |
| relevance ranking | 相关度排序 | 按文档与查询的相关程度排序结果 | 8 |
| repartition | 重新分区 | 改变数据在分区之间分布的操作 | 10 |
| replication | 副本 | 在多个节点保存数据副本以提高可用性与读吞吐 | 10 |
| Representation State Transfer | 表述性状态转移 | 以资源与统一接口为核心的 Web 服务风格，即 REST | 9 |
| resilient distributed dataset | 弹性分布式数据集 | Spark 中以不可变分区集合表示的内存数据抽象 | 10 |
| salt | 盐 | 加密口令时附加的随机值 | 9 |
| semi-structured data | 半结构化数据 | 模式灵活、结构可嵌套的数据，如 JSON 与 XML | 8 |
| servlet | Servlet | Java 中处理 HTTP 请求的服务端组件 | 9 |
| servlet container | Servlet 容器 | 运行 Servlet、管理其生命周期的服务器组件 | 9 |
| session | 会话 | 同一用户多次请求之间保持的状态 | 9 |
| session identifier | 会话标识符 | Cookie 中标识一次会话的值 | 9 |
| session window | 会话窗口 | 按活动间隙切分的窗口 | 10 |
| sharding | 分片 | 按键范围或散列把数据划分到多个节点 | 10 |
| shuffle | 洗牌 | 按 key 把 map 输出分发到各 reducer 的过程 | 10 |
| shuffle step | 洗牌步骤 | 按 reduce 键把 map 输出分发到各 reducer 的过程 | 10 |
| simple object access protocol | 简单对象访问协议 | 基于 XML 的远程调用协议，即 SOAP | 9 |
| single sign-on | 单点登录 | 一次认证后访问多个应用 | 9 |
| sliding window | 滑动窗口 | 以事件为触发、覆盖最近一段数据的窗口 | 10 |
| Spark | Spark | 基于内存与数据流的大数据计算引擎 | 10 |
| spatial data | 空间数据 | 描述点、线、区域等几何对象的数据 | 8 |
| SQL injection | SQL 注入 | 把恶意 SQL 片段注入应用拼接的语句 | 9 |
| storage adapter | 存储适配器 | 把作业连接到具体存储系统的组件 | 10 |
| streaming data | 流数据 | 持续到达、需即时处理的数据 | 10 |
| superstep | 超步 | 整体同步处理中一次迭代的全部计算 | 10 |
| symmetric-key encryption | 对称密钥加密 | 加密与解密使用同一密钥 | 9 |
| textual data | 文本数据 | 以自然语言文本为主体的数据 | 8 |
| three-layer architecture | 三层体系结构 | 界面层、业务逻辑层与数据层的划分 | 9 |
| topic | 主题 | 发布-订阅系统中消息的分类通道 | 10 |
| tumbling window | 滚动窗口 | 长度固定且不重叠的时间窗口 | 10 |
| two-factor authentication | 双因素认证 | 结合口令与另一种凭证的认证 | 9 |
| two-layer architecture | 两层体系结构 | 界面层直接访问数据层的结构 | 9 |
| type inheritance | 类型继承 | 子类型自动拥有父类型的属性与方法 | 8 |
| uniform resource locator | 统一资源定位符 | 标识网上资源位置的字符串，即 URL | 9 |
| web service | Web 服务 | 通过 HTTP 暴露的、可供其他程序调用的服务 | 9 |
| window | 窗口 | 流处理中对最近一段时间或若干条记录的划分 | 10 |
| word count | 词频统计 | 统计每个词出现次数的经典 MapReduce 示例 | 10 |
| XML | XML | 可扩展标记语言，用标签描述层次结构 | 8 |

<h2 id="g-vol-4">第四卷　数据分析</h2>

| English | 中文 | 说明 | 章 |
|---|---|---|---|
| association rule | 关联规则 | 形如“若 A 则 B”的共现规则 | 11 |
| backpropagation | 反向传播 | 按预测误差微调网络权值的训练算法 | 11 |
| Bayes&#x27; theorem | 贝叶斯定理 | 由先验与条件概率计算后验概率的公式 | 11 |
| business intelligence (BI) | 商业智能 | 与数据分析大体同义的宽泛说法 | 11 |
| centroid | 质心 | 各维坐标取簇内所有点平均值的点 | 11 |
| classification | 分类 | 预测新实例所属类别的任务 | 11 |
| clustering | 聚类 | 把相似的点归入同一簇的任务 | 11 |
| collaborative filtering | 协同过滤 | 用户互相协作为彼此筛选信息的推荐方式 | 11 |
| column-oriented storage | 列式存储 | 每个属性单独存放在一个文件中 | 11 |
| confidence | 置信度 | 前件为真时后件为真的比例 | 11 |
| cross-tab | 交叉表 | 一个属性作列标题、另一个作行标题导出的表 | 11 |
| curve fitting | 曲线拟合 | 找出拟合数据的曲线 | 11 |
| dashboard | 仪表盘 | 同屏展示多个关键指标图表的界面 | 11 |
| data cleansing | 数据清洗 | 纠正与预处理数据中不一致的任务 | 11 |
| data cube | 数据立方体 | 多维数据按各维子集分组汇总的结果 | 11 |
| data lake | 数据湖 | 可按多种格式存放数据的仓储，不要求统一模式 | 11 |
| data warehouse | 数据仓库 | 单一站点上按统一模式汇集多个来源数据的仓储 | 11 |
| data warehousing | 数据仓库技术 | 构建与维护数据仓库的技术与过程 | 11 |
| decision support | 决策支持 | 侧重报表与聚集、不含机器学习的分析 | 11 |
| decision tree | 决策树 | 内部结点为谓词、叶结点为类别的分类树 | 11 |
| deduplication | 去重 | 消除重复记录的另一种说法 | 11 |
| deep learning | 深度学习 | 构建并训练多层神经网络的机器学习技术 | 11 |
| destination-driven architecture | 目的驱动体系结构 | 由数据仓库周期性向数据源索取新数据 | 11 |
| dicing | 切块 | 固定多个维取值时的切片 | 11 |
| dimension attribute | 维属性 | 度量与汇总结果据以分组、观察的维 | 11 |
| dimension table | 维表 | 供事实表外码引用、描述维取值的表 | 11 |
| drill-down | 下钻 | 由粗粒度数据转向更细粒度数据 | 11 |
| ELT | 抽取-装载-变换 | extract, load, transform，先装载后变换 | 11 |
| entity recognition | 实体识别 | 识别文本中的实体提及并消歧 | 11 |
| ETL | 抽取-转换-装载 | extract, transform, load，先抽取再变换后装载 | 11 |
| extract, transform and load，ETL | 抽取-转换-装载 | — | 11 |
| fact table | 事实表 | 记录单个事件、通常极大的表 | 11 |
| feature | 特征 | 作为模型输入的实例属性 | 11 |
| fuzzy lookup | 模糊查找 | 借助近似匹配纠正名称、地址等错误 | 11 |
| grouping sets | grouping sets | SQL 中显式列出所需分组的构造 | 11 |
| hierarchical clustering | 层次聚类 | 在不同层次上把相关条目归并的聚类 | 11 |
| hierarchy | 层次 | 同一属性不同细节层次的等级组织 | 11 |
| HOLAP | 混合 OLAP | 内存与关系数据库混合存放的 OLAP | 11 |
| householding | 按户归并 | 把同一住户的记录合并，使每户只寄一份邮件 | 11 |
| information extraction | 信息抽取 | 从非结构化文本生成结构化信息 | 11 |
| kernel function | 核函数 | 对输入点做变换以找出非线性分隔曲线 | 11 |
| knowledge discovery in databases (KDD) | 数据库知识发现 | 数据挖掘所属的更大过程 | 11 |
| knowledge graph | 知识图谱 | 表示实体及其关系的图 | 11 |
| linear regression | 线性回归 | 拟合线性多项式的回归 | 11 |
| maximum margin line | 最大间隔线 | 到两类最近点距离最大的分割线 | 11 |
| measure attribute | 度量属性 | 存储可聚集定量信息的属性 | 11 |
| merge–purge | 合并-清除 | 消除多来源地址列表中重复项的操作 | 11 |
| MOLAP | 多维 OLAP | 用内存多维数组存放数据立方体的 OLAP | 11 |
| multidimensional data | 多维数据 | 用维属性与度量属性建模的数据 | 11 |
| naive Bayes | 朴素贝叶斯 | 假定属性分布相互独立的贝叶斯分类器 | 11 |
| neural network | 神经网络 | 多层神经元构成的模型 | 11 |
| OLAP | 联机分析处理 | online analytical processing，交互式多维分析 | 11 |
| online analytical processing，OLAP | 联机分析处理 | — | 11 |
| pivot-table | 透视表 | 交叉表的另一种称法 | 11 |
| population | 总体 | 关联规则所针对的实例集合 | 11 |
| predictive model | 预测模型 | 由训练数据学得、用于预测新实例的模型 | 11 |
| regression | 回归 | 预测一个值而非一个类别的任务 | 11 |
| report generator | 报表生成器 | 从数据库生成格式化汇总报表的工具 | 11 |
| ROLAP | 关系 OLAP | 基于关系数据库的 OLAP | 11 |
| roll-up | 上卷 | 由细粒度数据聚集得到粗粒度数据 | 11 |
| row-oriented storage | 行式存储 | 一个元组的所有属性连续存放 | 11 |
| sentiment analysis | 情感分析 | 判定文本的正面、负面或中性倾向 | 11 |
| slicing | 切片 | 固定某些维的取值以查看数据立方体的一部分 | 11 |
| snowflake schema | 雪花模式 | 维表自身还引用其他维表的模式 | 11 |
| source-driven architecture | 源驱动体系结构 | 由数据源主动传送新数据的汇集方式 | 11 |
| star schema | 星形模式 | 一个事实表加多个维表构成的模式 | 11 |
| support | 支持度 | 总体中同时满足前件与后件的比例 | 11 |
| support vector machine (SVM) | 支持向量机 | 选择最大间隔线的分类器 | 11 |
| test set | 测试集 | 用于检验模型预测效果的实例集合 | 11 |
| text mining | 文本挖掘 | 把数据挖掘技术用于文本文档 | 11 |
| training set | 训练集 | 类别已知、用于学习模型的实例集合 | 11 |

<h2 id="g-vol-5">第五卷　存储与索引</h2>

| English | 中文 | 说明 | 章 |
|---|---|---|---|
| access time | 访问时间 | 寻道时间与旋转延迟之和，即从发出请求到数据传输开始的时间。 | 12 |
| B+-tree | B+ 树 | 平衡树索引，所有叶结点等深，非叶结点只作导航 | 14 |
| B-tree | B 树 | 搜索码值只存一次、非叶结点另带记录指针的平衡树 | 14 |
| B-tree file organization | B 树文件组织 | 用 B 树族（本书为 B+ 树）的叶层直接存放记录 | 14 |
| bit-level striping | 位级条带化 | 把每个字节的各个比特分散到多块磁盘上，实践中不再使用。 | 12 |
| bitmap index | 位图索引 | 为每个取值维护一个比特数组的索引 | 14 |
| bitmap intersection | 位图交集 | 对多个位图做逻辑与，用于多条件选择 | 14 |
| block | 块 | 定长存储单元，既是分配单位也是传输单位 | 13 |
| block-level striping | 块级条带化 | 把逻辑块按 (i mod n) + 1 分散到多块磁盘上。 | 12 |
| Bloom filter | 布隆过滤器 | 用位图高效判定某键不在某棵树中 | 14 |
| bottom-up construction | 自底向上构造 | 由叶层逐层向上建树，用于初始为空的 B+ 树 | 14 |
| bounding box | 包围盒 | 包含结点内全部对象的、平行于坐标轴的最小矩形 | 14 |
| bucket | 桶 | 能存放一个或多个记录的存储单位 | 14 |
| bucket overflow | 桶溢出 | 桶空间不足以容纳待插入记录 | 14 |
| buffer | 缓冲区 | 内存中暂存从磁盘读出的块、以满足后续请求的区域。 | 12 |
| buffer pool | 缓冲池 | 可用于存放磁盘块副本的内存区域 | 13 |
| buffer tree | 缓冲树 | 每个内部结点带缓冲区、批量下推更新的树 | 14 |
| buffering | 缓冲 | 把读出的块暂存于内存以服务后续请求的技术。 | 12 |
| bulk loading | 批量装载 | 先排序再一次性建索引，避免逐项随机 I/O | 14 |
| cache line | 缓存行 | CPU 缓存与主存之间传输的连续字节块 | 13 |
| closed addressing / closed hashing | 闭地址法 / 闭散列 | 冲突时在桶内或溢出链中解决的散列方案 | 14 |
| cluster key | 聚簇键 | 定义哪些记录存放在一起的属性 | 13 |
| clustered | 聚簇 | — | 13 |
| clustering index | 聚簇索引 | 搜索码顺序与文件顺序一致的索引 | 14 |
| column store | 列存储 | 使用列式存储的数据库 | 13 |
| columnar storage | 列式存储 | 列式存储的另一种称呼 | 13 |
| composite key / composite search key | 复合码 / 复合搜索码 | 由多个属性组成的搜索码，按字典序比较 | 14 |
| compression | 压缩 | 缩减数据体积以节省空间与 I/O | 13 |
| covering index | 覆盖索引 | 额外存储非搜索码属性值，使查询无需回表 | 14 |
| cylinder | 柱面 | 所有盘片上编号相同的磁道的总称。 | 12 |
| database buffer | 数据库缓冲区 | — | 13 |
| deletion entry / update entry | 删除项 / 更新项 | LSM 树中表示删除或更新的特殊索引项 | 14 |
| dense index | 稠密索引 | 为文件中每个搜索码值都设一个索引项 | 14 |
| dirty bit | 脏位 | 标记块自上次写回后是否被修改 | 13 |
| disk arm | 磁盘臂 | 承载所有读写头并使其一起移动的组件。 | 12 |
| disk block | 磁盘块 | 存储分配和检索的逻辑单位，通常 4 到 16 千字节。 | 12 |
| disk head / read-write head | 磁头／读写头 | 悬浮于盘片表面上方、用于读写扇区的部件。 | 12 |
| disk-arm scheduling | 磁盘臂调度 | 对访问磁道的顺序排序，以减少磁盘臂移动。 | 12 |
| dynamic hashing | 动态散列 | 桶数可渐进增加，如线性散列、可扩充散列 | 14 |
| elevator algorithm | 电梯算法 | 磁盘臂像电梯一样来回扫描、沿途服务请求的调度算法。 | 12 |
| erase block | 擦除块 | 闪存中擦除操作的最小单位，包含若干页。 | 12 |
| evict | 淘汰 | 把块从缓冲区中移出 | 13 |
| exclusive lock | 排他锁 | 同一时刻只允许一个进程持有的写锁 | 13 |
| extent | 区段 | 一次分配给文件的若干连续块。 | 12 |
| fanout | 扇出 | 一个结点中指针（孩子）的数目 | 14 |
| file | 文件 | 由操作系统维护、逻辑上为记录序列的存储单位 | 13 |
| file header | 文件头 | 文件开头存放文件级信息的若干字节 | 13 |
| file organization | 文件组织 | 决定记录在文件中如何布局的方式 | 13 |
| fixed-length record | 定长记录 | 所有记录长度相同的文件 | 13 |
| flash memory | 闪存 | 非易失半导体存储，分为 NOR 与 NAND 两类。 | 12 |
| flash translation layer | 闪存转换层 | 完成逻辑页到物理页映射与擦除管理的软件层。 | 12 |
| forced output | 强制输出 | 为保证一致性而必须立即写盘的块输出 | 13 |
| fragmentation | 碎片化 | 文件的块散布在磁盘各处，导致顺序访问需要多次寻道。 | 12 |
| frame | 帧 | 缓冲区中存放一个块的槽位 | 13 |
| free list | 空闲列表 | 把被删除记录串成链表以复用其空间 | 13 |
| free space map | 空闲空间图 | 按块记录空闲空间比例的数组 | 13 |
| hash function | 散列函数 | 从搜索码值集合到桶地址集合的函数 | 14 |
| hash index | 散列索引 | 用散列函数把搜索码映射到桶的索引 | 14 |
| heap file | 堆文件 | 记录可放在文件中任何有空间位置的存储方式 | 13 |
| hot swapping | 热插拔 | 在不断电的情况下更换故障磁盘。 | 12 |
| hybrid row/column store | 混合行/列存储 | 同时提供行式与列式存储的数据库 | 13 |
| index entry / index record | 索引项 / 索引记录 | 由搜索码值和指向记录的指针组成 | 14 |
| index tuning wizard / advisor | 索引调优向导 / 索引顾问 | 依据查询与更新频率推荐索引的工具 | 14 |
| index-sequential file | 索引顺序文件 | 按某搜索码顺序存储并带聚簇索引的文件 | 14 |
| indirection table | 间接表 | 存放指向各物理数组指针的表 | 13 |
| internal node / nonleaf node | 内部结点 / 非叶结点 | 存放键值与子树指针的导航结点 | 14 |
| interval B+-tree | 区间 B+ 树 | 专为一维区间索引设计、复杂性保证更好的索引 | 14 |
| IOPS | 每秒 I/O 操作数 | 磁盘每秒能满足的随机块访问次数。 | 12 |
| journaling file system | 日志文件系统 | 借助日志实现快速一致重启的文件系统 | 13 |
| k-d tree | k-d 树 | 逐层轮换维度二分空间的树 | 14 |
| k-d-B tree | k-d-B 树 | 允许内部结点有多个孩子的 k-d 树 | 14 |
| late materialization | 延迟物化 | 推迟重建元组直到确实需要其值 | 13 |
| latent failure / bit rot | 潜在故障／位衰减 | 先前写入成功的扇区后来变为不可读。 | 12 |
| leaf node | 叶结点 | 存放索引项（或记录）的最底层结点 | 14 |
| log disk | 日志磁盘 | 按写发生顺序顺序记录写操作的磁盘 | 13 |
| log-structured merge tree，LSM tree | 日志结构合并树 | — | 14 |
| LRU | 最近最少使用 | 淘汰最近最少被引用块的策略 | 13 |
| LSM tree | 日志结构合并树 | 由内存树与多层磁盘树组成、写优化的索引 | 14 |
| magnetic disk | 磁盘 | 数据长期在线存储的主要介质，亦称硬盘驱动器（HDD）。 | 12 |
| main-memory database | 主存数据库 | 全部数据驻留内存并据此优化的数据库 | 13 |
| mean time to failure, MTTF | 平均无故障时间 | — | 12 |
| mirroring | 镜像 | 每块盘都复制一份的冗余方式，亦称影子。 | 12 |
| MRU | 最近最常使用 | 淘汰最近被使用块的策略 | 13 |
| MTTF / mean time to failure | 平均无故障时间 | 平均可期望系统连续无故障运行的时间。 | 12 |
| multilevel index | 多级索引 | 在索引之上再建索引，含两级或更多级 | 14 |
| multitable clustering | 多表聚簇 | 把多个关系的相关记录存于同一块 | 13 |
| NAND flash | NAND 闪存 | 主要用于数据存储的闪存变体，按页读取。 | 12 |
| nearest neighbor query | 最邻近查询 | 取回距给定位置最近的对象 | 14 |
| node coalesce | 结点合并 | 结点过空时与兄弟结点合并 | 14 |
| node split | 结点分裂 | 结点过满时将其项分到两个结点 | 14 |
| non-volatile | 非易失 | 断电后内容仍保留的性质，如闪存、磁盘、光盘、磁带。 | 12 |
| nonclustering index | 非聚簇索引 | 搜索码顺序与文件顺序不一致的索引 | 14 |
| nonunique search key | 非唯一搜索码 | 允许多个记录取同一值的搜索码 | 14 |
| null bitmap | 空值位图 | 指出记录中哪些属性为空值 | 13 |
| NVRAM | 非易失随机存取存储器 | 断电不丢失的 RAM，用于非易失写缓冲。 | 12 |
| occupancy | 占用率 | 结点中实际存放的项数与其容量的比值 | 14 |
| open addressing | 开地址法 | 冲突时探测其他槽位的散列方案，不利于删除 | 14 |
| ordered index | 有序索引 | 按搜索码值的排序顺序存储索引项 | 14 |
| overflow block | 溢出块 | 顺序文件中存放无法插入原块的新记录的块 | 13 |
| overflow bucket | 溢出桶 | 桶已满时为该桶追加的桶 | 14 |
| overflow chaining | 溢出链 | 把溢出桶链接成链表，又称闭地址法 | 14 |
| page | 页 | 与块同义的存储单位，也指一个缓冲区块 | 13 |
| page directory | 页目录 | 记录各页空间使用情况、用于定位空闲页的结构 | 13 |
| parity | 奇偶校验 | 由一组块按位异或得到的冗余信息，可恢复单个丢失块。 | 12 |
| partitioning | 分区 | 把关系按属性值划分为分别存储的更小关系 | 13 |
| pin | 钉住 | 标记块正在使用，使其不被淘汰 | 13 |
| pin count | 钉住计数 | 记录块被钉住次数的计数器 | 13 |
| platter | 盘片 | 磁盘中两面均覆有磁性材料的扁平圆形盘片。 | 12 |
| prefetching | 预取 | 提前取入预期将要访问的数据。 | 12 |
| prefix compression | 前缀压缩 | 非叶结点只存足以区分子树的关键码前缀 | 14 |
| primary index | 主索引 | 聚簇索引的别名，不一定是主码上的索引 | 14 |
| primary storage | 主存储器 | 层次结构中最快的存储，如高速缓存与主存。 | 12 |
| quadtree | 四叉树 | 每个结点把二维空间分为四个象限 | 14 |
| R-tree | R 树 | 用包围盒组织空间对象的平衡树 | 14 |
| RAID | 独立磁盘冗余阵列 | redundant arrays of independent disks，用多盘冗余与并行提升可靠性和性能。 | 12 |
| read-ahead | 预读 | 访问某块时提前把同磁道后续块读入内存。 | 12 |
| record | 记录 | 文件中逻辑上的一条数据，通常小于一个块 | 13 |
| recovery | 恢复 | 崩溃后把数据库恢复到一致状态 | 13 |
| redistribution | 重新分配 | 在结点与兄弟之间搬移项以避免分裂或合并 | 14 |
| redundant arrays of independent disks, RAID | 独立磁盘冗余阵列 | — | 12 |
| reordering of writes | 写重排 | 实际写盘顺序与逻辑写顺序不同 | 13 |
| reorganization | 重组 | 重建文件或索引以恢复顺序性与空间利用率 | 14 |
| replacement strategy | 替换策略 | 决定淘汰哪个块的规则 | 13 |
| root | 根 | 树的最顶层结点，至少两个孩子（除非只有一个结点） | 14 |
| rotational latency | 旋转延迟 | 等待目标扇区随盘片旋转到达磁头下方的时间，平均为半圈。 | 12 |
| rotational latency time | 旋转延迟时间 | — | 12 |
| row store | 行存储 | 使用行式存储的数据库 | 13 |
| row-oriented | 行式 | 把元组所有属性存放在一起的布局 | 13 |
| scrubbing | 清洗 | 空闲时扫描所有扇区，发现不可读扇区即从其余磁盘恢复。 | 12 |
| search key | 查找键 | 用于决定顺序文件记录顺序的属性或属性集 | 13 |
| secondary index | 辅助索引 | 非聚簇索引的别称，必须稠密 | 14 |
| secondary storage / online storage | 辅助存储器／联机存储器 | 层次结构中的下一层，如闪存与磁盘。 | 12 |
| sector | 扇区 | 磁道细分出的最小可读写单位，通常 512 字节。 | 12 |
| seek time | 寻道时间 | 把磁盘臂重新定位到目标磁道所需的时间。 | 12 |
| sequential file | 顺序文件 | 按查找键顺序存放并用指针链接记录的文件 | 13 |
| shadowing | 影子 | 镜像的另一种叫法。 | 12 |
| shared lock | 共享锁 | 允许多个进程同时持有的读锁 | 13 |
| skew | 偏斜 | 记录在各桶间分布不均 | 14 |
| slotted page | 分槽页 | 用页头槽项间接定位块内变长记录的结构 | 13 |
| solid-state disk (SSD) | 固态盘 | 内部使用 NAND 闪存、对外提供面向块接口的存储设备。 | 12 |
| solid-state drive, SSD | 固态盘 | — | 12 |
| sparse index | 稀疏索引 | 只为部分搜索码值设索引项，仅可用于聚簇索引 | 14 |
| spatial index | 空间索引 | 为二维及以上空间数据建立的索引 | 14 |
| static hashing | 静态散列 | 桶数在索引创建时固定 | 14 |
| stepped-merge index | 阶梯合并索引 | 每层允许多棵树、满 b 棵再合并的 LSM 变体 | 14 |
| storage class memory | 存储级内存 | 可按字节或字直接访问的非易失内存，如 3D-XPoint。 | 12 |
| storage media | 存储介质 | 承载数据的物理介质，按速度、单位数据成本与可靠性分类。 | 12 |
| stripe | 条带 | ORC 文件中一个列式表示单元 | 13 |
| striping | 条带化 | 把数据分散到多块磁盘上以提高传输速率。 | 12 |
| system catalog | 系统目录 | 数据字典的另一种称呼 | 13 |
| temporal data | 时态数据 | 带有效时间区间的数据 | 14 |
| temporal index | 时态索引 | 为时间点/时间区间查询建立的索引 | 14 |
| tertiary storage / offline storage | 第三级存储器／脱机存储器 | 层次结构中最低层，如磁带与光盘库。 | 12 |
| time interval | 时间区间 | 由起止时间及其开闭性确定的时段 | 14 |
| toss-immediate | 立即丢弃 | 块用完最后一次即释放其缓冲区空间 | 13 |
| track | 磁道 | 盘片表面逻辑划分出的同心圆。 | 12 |
| transfer rate | 传输速率 | 数据从磁盘检索或存入磁盘的速率。 | 12 |
| uniquifier attribute | 唯一化属性 | 与搜索码组成唯一复合码的附加属性 | 14 |
| variable-length record | 变长记录 | 含变长字段或重复字段、长度可变的记录 | 13 |
| vector processing | 向量处理 | 一条 CPU 指令并行作用于多个数组元素 | 13 |
| volatile | 易失 | 断电或系统崩溃后内容即丢失的性质，如主存。 | 12 |
| wear leveling | 磨损均衡 | 把擦除操作均匀分布到各物理块，以延长闪存寿命。 | 12 |

<h2 id="g-vol-6">第六卷　查询处理</h2>

| English | 中文 | 说明 | 章 |
|---|---|---|---|
| adaptive query processing | 自适应查询处理 | 运行时根据实际数据调整执行计划 | 16 |
| anti-semijoin | 反半连接 | 只保留左关系中不存在匹配元组的连接变体 | 16 |
| block nested-loop join | 块嵌套循环连接 | 以块为单位减少外层扫描次数的嵌套循环连接 | 15 |
| blocking operation | 阻塞运算 | 必须读完全部输入才能产生输出的运算 | 15 |
| build input | 构建输入 | 散列连接中用于建立散列表的输入关系 | 15 |
| cache-conscious algorithm | 缓存敏感算法 | 针对缓存层级与缺失代价设计的算法 | 15 |
| cardinality estimation | 基数估计 | 估计中间结果元组数的方法 | 16 |
| cost estimate | 代价估计 | 对执行计划所需磁盘访问、CPU 与传输开销的估算 | 15 |
| cost-based optimization | 基于代价的优化 | 枚举候选计划并按代价选择的方法 | 16 |
| cost-based optimizer | 基于代价的优化器 | 按代价比较候选计划的优化器 | 16 |
| decorrelation | 去相关 | 把相关子查询改写为连接或半连接的过程 | 16 |
| deferred view maintenance | 延迟视图维护 | 事务提交后再批量更新物化视图 | 16 |
| demand-driven evaluation | 需求驱动求值 | 由上层运算按需拉取数据的求值方式 | 15 |
| demand-driven pipeline | 需求驱动流水线 | 由上层按需拉取数据的流水线 | 15 |
| double buffering | 双缓冲 | 在一块缓冲被处理时预取下一块的机制 | 15 |
| double-pipelined join | 双流水线连接 | 两个输入都不必完全物化的连接算法 | 15 |
| dynamic programming | 动态规划 | 按子集枚举并保存最优子计划的优化算法 | 16 |
| equi-depth histogram | 等深直方图 | 每个桶包含大致相同元组数的直方图 | 16 |
| equi-width histogram | 等宽直方图 | 每个桶覆盖等宽取值范围的直方图 | 16 |
| equivalence rule | 等价规则 | 把一个表达式改写为等价表达式的变换规则 | 16 |
| external sorting | 外部排序 | 数据量超出内存时的排序—归并方法 | 15 |
| Halloween problem | 万圣节问题 | 更新过程中新写入的元组被再次处理的问题 | 16 |
| hash join | 散列连接 | 按连接属性散列分区后逐分区连接的算法 | 15 |
| heuristic optimization | 启发式优化 | 按经验规则改写查询、不逐一比较代价的优化方式 | 16 |
| hint | 提示 | 给优化器的建议，用于影响计划选择 | 16 |
| histogram | 直方图 | 用分桶统计近似描述属性值分布的统计信息 | 16 |
| hybrid hash join | 混合散列连接 | 部分分区常驻内存的散列连接变体 | 15 |
| hybrid merge join | 混合归并连接 | 结合排序与索引的归并连接变体 | 15 |
| immediate view maintenance | 立即视图维护 | 在事务内立即更新物化视图 | 16 |
| incremental view maintenance | 增量视图维护 | 只根据变化量更新物化视图 | 16 |
| indexed nested-loop join | 索引嵌套循环连接 | 内层关系带索引的嵌套循环连接 | 15 |
| inner relation | 内层关系 | 嵌套循环连接中被反复扫描的关系 | 15 |
| interesting order | 感兴趣的序 | 排序或分组可利用的属性顺序 | 16 |
| iterator | 迭代器 | 每次调用返回一个元组、支持流水线的接口 | 15 |
| join enumeration | 连接枚举 | 列出所有可能连接顺序的过程 | 16 |
| join minimization | 连接最小化 | 消除冗余连接以简化查询的技术 | 16 |
| join order | 连接顺序 | 多个关系连接时的先后次序 | 16 |
| left-deep join order | 左深连接顺序 | 连接树左侧可嵌套、右侧为基关系的顺序 | 16 |
| left-deep join tree | 左深连接树 | 连接树的右子树都是基关系的一类计划 | 16 |
| materialization | 物化 | 把中间结果写入临时关系后再供上层使用 | 15 |
| materialized evaluation | 物化求值 | 把中间结果写入临时关系再求值的方式 | 15 |
| memoization | 记忆化 | 缓存已算出的子计划以避免重复计算 | 16 |
| merge join | 归并连接 | 利用两个关系已排序的性质做归并的连接算法 | 15 |
| most frequent value | 最频繁值 | 出现频率特别高的取值，常单独统计 | 16 |
| multiquery optimization | 多查询优化 | 对一组查询统一优化、共享公共计算 | 16 |
| nested-loop join | 嵌套循环连接 | 对外层每个元组扫描内层关系的连接算法 | 15 |
| outer relation | 外层关系 | 嵌套循环连接中被逐元组扫描的关系 | 15 |
| parametric query optimization | 参数化查询优化 | 为不同参数预先规划好一组计划 | 16 |
| pipelined evaluation | 流水线求值 | 运算结果直接交给上层、不落盘的求值方式 | 15 |
| pipelining | 流水线 | 把运算结果直接交给上层运算、避免中间结果落盘 | 15 |
| plan caching | 计划缓存 | 缓存已编译的执行计划供相同查询复用 | 16 |
| probe input | 探测输入 | 散列连接中用于探测散列表的输入关系 | 15 |
| producer-driven pipeline | 生产者驱动流水线 | 由下层主动推送数据的流水线 | 15 |
| query compilation | 查询编译 | 把查询计划编译为机器码以加速执行 | 15 |
| query evaluation plan | 查询求值计划 | 由关系代数运算构成的执行方案（算子树） | 15 |
| query execution engine | 查询执行引擎 | 按计划调度运算符、管理缓冲的执行部件 | 15 |
| query processing | 查询处理 | 把查询解析、优化并求值为结果的全过程 | 15 |
| query rewrite | 查询重写 | 在不改变结果的前提下改写查询 | 16 |
| run | 有序段 | 外部排序中已排好序的一段数据 | 15 |
| selection operation | 选择运算 | 按谓词挑出元组的运算及其实现算法 | 15 |
| selectivity | 选择度 | 满足谓词的元组占全体的比例 | 16 |
| semijoin | 半连接 | 只保留左关系中存在匹配元组的连接变体 | 16 |
| shared scan | 共享扫描 | 多条查询共用一次关系扫描 | 16 |
| sort–merge | 排序—归并 | 先分段排序再归并的外部排序 | 15 |
| workload | 工作负载 | 系统需要处理的一组查询与更新 | 16 |

<h2 id="g-vol-7">第七卷　事务管理</h2>

| English | 中文 | 说明 | 章 |
|---|---|---|---|
| ABA problem | ABA 问题 | 值回到原状导致 CAS 误判的并发问题 | 18 |
| analysis pass | 分析阶段 | 确定崩溃时的活动事务与脏页 | 19 |
| ARIES | ARIES | 分析、重做、撤销三趟的经典恢复算法 | 19 |
| buffer management | 缓冲区管理 | 恢复系统对缓冲池的钉住与刷写策略 | 19 |
| cascadeless schedule | 无级联调度 | 事务只读取已提交数据，避免级联回滚 | 17 |
| cascading rollback | 级联回滚 | 一个事务回滚导致依赖它的事务也必须回滚 | 17 |
| checkpoint | 检查点 | 定期把缓冲区内容与日志落盘、缩短恢复时间的标记 | 19 |
| cloud computing | 云计算 | 按需提供计算与存储资源的模式 | 19 |
| compare-and-swap | 比较并交换 | 原子地比较并写入的硬件指令，即 CAS | 18 |
| compatibility function | 相容函数 | 判断两种锁模式能否同时持有的函数 | 18 |
| compensating transaction | 补偿事务 | 撤销已发生的外部动作的事务 | 17 |
| concurrency control | 并发控制 | 管理并发事务、保证隔离性的机制 | 18 |
| conflict | 冲突 | 两个操作访问同一数据项且至少一个是写 | 17 |
| conflict equivalent | 冲突等价 | 可由交换非冲突操作互相转换的两个调度 | 17 |
| conflict serializable | 冲突可串行化 | 可由交换非冲突操作得到串行调度的调度 | 17 |
| cursor stability | 游标稳定性 | 游标当前行在读取期间保持稳定的协议 | 18 |
| data item | 数据项 | 事务读写的单位，可以是元组、页或关系 | 17 |
| deadlock | 死锁 | 多个事务循环等待对方持有的锁 | 18 |
| deadlock prevention | 死锁预防 | 通过排序或抢占避免死锁的策略 | 18 |
| deferred-modification | 延迟修改 | 事务提交前不写数据库、只写日志的策略 | 19 |
| degree of concurrency | 并发度 | 同时执行的事务数量 | 17 |
| degree-two consistency | 二级一致性 | 只锁写操作、不锁读操作的弱一致性 | 18 |
| dirty write | 脏写 | 覆盖了未提交数据的写操作 | 17 |
| failure classification | 故障分类 | 事务故障、系统崩溃、介质故障等类别 | 19 |
| first committer wins | 先提交者胜 | 快照隔离中先提交者成功、后提交者中止 | 18 |
| force output | 强制输出 | 提交时强制把日志（或数据）写盘 | 19 |
| fuzzy checkpoint | 模糊检查点 | 不停止事务的检查点 | 19 |
| granularity hierarchy | 粒度层次 | 数据库、区域、文件、记录等锁粒度构成的层次 | 18 |
| growing phase | 增长阶段 | 两阶段封锁中只加锁的阶段 | 18 |
| immediate-modification | 立即修改 | 事务执行期间就写数据库的策略 | 19 |
| increment lock | 增量锁 | 允许并发累加的锁模式 | 18 |
| index locking | 索引封锁 | 在索引项上加锁以避免幻象的协议 | 18 |
| intention lock | 意向锁 | 表明在更低粒度上加锁意图的锁 | 18 |
| isolation | 隔离性 | 并发事务互不干扰，效果如同串行执行 | 17 |
| isolation level | 隔离级别 | 可串行化、可重复读、读已提交、读未提交四级 | 17 |
| latch | 闩锁 | 保护内存数据结构的短时锁 | 18 |
| latch-free data structure | 无闩锁数据结构 | 用原子指令代替闩锁的数据结构 | 18 |
| lock | 锁 | 事务访问数据项前必须取得的权限 | 18 |
| lock conversion | 锁转换 | 在共享锁与排他锁之间升级或降级 | 18 |
| lock point | 封锁点 | 两阶段封锁中事务取得最后一个锁的时刻 | 18 |
| lock table | 锁表 | 记录数据项当前锁持有者的内存结构 | 18 |
| log record | 日志记录 | 记录事务标识、数据项、旧值与新值的日志条目 | 17 |
| logical undo | 逻辑撤销 | 按操作语义而非物理页撤销修改 | 19 |
| long-duration transaction | 长事务 | 运行时间长、持有资源久的事务 | 18 |
| media failure | 介质故障 | 磁盘等非易失存储损坏导致的故障 | 19 |
| multilevel cache | 多级缓存 | 寄存器、缓存、内存构成的多层存储 | 19 |
| multiple granularity | 多粒度 | 允许按不同粒度（元组、页、表）加锁 | 18 |
| multiversion concurrency control | 多版本并发控制 | 为数据项保留多个版本以支持并发读写 | 18 |
| multiversion timestamp ordering | 多版本时间戳排序 | 按时间戳选择版本的多版本协议 | 18 |
| observable external write | 可观察的外部写 | 数据库之外的实体能看到的输出 | 17 |
| phantom | 幻象 | 同一查询两次执行得到不同元组集合的现象 | 18 |
| phantom tuple | 幻象元组 | 查询两次执行之间出现的、满足谓词的新元组 | 18 |
| physical undo | 物理撤销 | 按页与字节恢复旧值的撤销方式 | 19 |
| precedence graph | 优先图 | 用有向边表示事务间冲突先后关系的图 | 17 |
| predicate locking | 谓词封锁 | 按谓词而不是数据项加锁 | 18 |
| predicate read | 谓词读 | 按谓词而非按数据项读取数据 | 18 |
| read-only transaction | 只读事务 | 不修改数据的事务 | 18 |
| real-time system | 实时系统 | 对响应时间有硬性要求的系统 | 18 |
| recoverable schedule | 可恢复调度 | 事务只在读取过的数据提交之后才提交 | 17 |
| recovery scheme | 恢复方案 | 故障后把数据库恢复到一致状态的机制 | 19 |
| recovery system | 恢复系统 | 负责故障后恢复数据库的部件 | 17 |
| redo | 重做 | 按日志重新执行已提交事务的修改 | 19 |
| remote backup | 远程备份 | 在异地保存副本以便接管的高可用方案 | 19 |
| remote backup site | 远程备份站点 | 主站点故障时接管的异地副本 | 19 |
| rigorous two-phase locking | 强两阶段封锁 | 所有锁都持有到提交的两阶段封锁 | 18 |
| savepoint | 保存点 | 事务内可回滚到的中间标记 | 17 |
| schedule | 调度 | 多个事务的操作在时间上的交错顺序 | 17 |
| serial schedule | 串行调度 | 一个事务执行完再执行另一个事务的调度 | 17 |
| serializable | 可串行化 | 与某个串行调度等价的一类并发调度 | 17 |
| serializable snapshot isolation | 可串行化快照隔离 | 在快照隔离之上增加串行化检查 | 17 |
| shared-disk architecture | 共享磁盘体系结构 | 多节点共享磁盘的并行结构 | 19 |
| shared-nothing architecture | 无共享体系结构 | 各节点独立内存与磁盘的并行结构 | 19 |
| shrinking phase | 收缩阶段 | 两阶段封锁中只解锁的阶段 | 18 |
| snapshot isolation | 快照隔离 | 事务读取事务开始时的快照、提交时检查写冲突 | 18 |
| stable storage | 稳定存储 | 即使发生故障也不会丢失数据的理想存储 | 17 |
| starvation | 饿死 | 事务长期得不到所需资源而无法推进 | 18 |
| storage-area network | 存储区域网 | 用专用网络连接存储设备的架构 | 19 |
| strict two-phase locking | 严格两阶段封锁 | 事务持有全部排他锁直到提交的两阶段封锁 | 18 |
| Thomas&#x27; write rule | 托马斯写规则 | 忽略过时写操作的时间戳规则 | 18 |
| timestamp | 时间戳 | 给事务分配的唯一次序标记 | 18 |
| topological sort | 拓扑排序 | 把优先图排成线性次序的算法 | 17 |
| tree protocol | 树协议 | 按数据库图的树形结构加锁的协议 | 18 |
| two-phase commit | 两阶段提交 | 分布式事务的提交协议 | 19 |
| two-phase locking | 两阶段封锁 | 先只加锁、后只解锁的协议 | 18 |
| undo | 撤销 | 按日志回滚未提交事务的修改 | 19 |
| undo logging | 撤销日志 | 先写日志再写数据、失败时按日志撤销的策略 | 19 |
| validation | 验证 | 提交前检查是否与其他事务冲突的协议 | 18 |
| validation protocol | 验证协议 | 提交前检查读写冲突的并发控制方案 | 18 |
| victim | 牺牲者 | 死锁恢复中被选中回滚的事务 | 18 |
| view equivalence | 视图等价 | 对所有可能的初始状态产生相同结果的调度 | 17 |
| view serializability | 视图可串行化 | 与某个串行调度视图等价的调度 | 17 |
| wait-die | 等待—死亡 | 老事务等待、新事务回滚的死锁预防方案 | 18 |
| wait-for graph | 等待图 | 用有向边表示事务等待关系的图 | 18 |
| wound-wait | 伤害—等待 | 老事务抢占、新事务等待的死锁预防方案 | 18 |
| write skew | 写偏斜 | 两个事务各写不同数据却共同破坏约束的异常 | 18 |
| write-ahead log | 预写日志 | 先把修改写入日志再写数据库的协议 | 17 |
| write-ahead logging | 预写日志 | 日志必须先于数据落盘 | 19 |

<h2 id="g-vol-8">第八卷　并行与分布式</h2>

| English | 中文 | 说明 | 章 |
|---|---|---|---|
| anti-entropy | 反熵 | 节点间比对并修复副本差异的过程 | 23 |
| asymmetric fragment-and-replicate | 非对称分片—复制 | 只复制一个关系的分片—复制方案 | 22 |
| backup coordinator | 备用协调器 | 协调器故障时接管的节点 | 23 |
| blocking operator | 阻塞运算符 | 必须读完输入才能产生输出的运算符 | 22 |
| blocking problem | 阻塞问题 | 参与者等待协调器决定而无法推进 | 23 |
| bully algorithm | 霸凌算法 | 按优先级选举协调器的算法 | 23 |
| centralized database system | 集中式数据库系统 | 在单台机器上运行的数据库系统 | 20 |
| client-server architecture | 客户-服务器体系结构 | 客户进程请求、服务器进程提供数据与服务 | 20 |
| cloud service | 云服务 | 通过网络按需提供的计算与存储服务 | 20 |
| consistent hashing | 一致性散列 | 把键与节点散列到同一环上的分区方案 | 21 |
| coordinator | 协调器 | 负责协调分布式事务提交的节点 | 23 |
| coordinator selection | 协调器选举 | 选出协调器并容忍其故障的算法 | 23 |
| data partitioning | 数据分区 | 把关系划分为若干部分放到不同节点 | 21 |
| data server | 数据服务器 | 向客户返回页或元组、由客户执行查询的服务器 | 20 |
| data skew | 数据偏斜 | 数据在各分区之间分布不均 | 21 |
| database-system architecture | 数据库系统体系结构 | 数据库系统所依托的硬件与软件结构 | 20 |
| datanode | 数据节点 | HDFS 中存放数据块的节点 | 21 |
| distributed consensus | 分布式共识 | 多个节点就某个值达成一致的算法 | 23 |
| distributed deadlock detection | 分布式死锁检测 | 跨站点检测死锁的机制 | 23 |
| distributed file system | 分布式文件系统 | 跨节点存储文件并提供统一访问的存储层 | 21 |
| distributed hash table | 分布式散列表 | 以一致性散列实现的对等路由表 | 21 |
| distributed lock manager | 分布式锁管理器 | 在多个节点间协调锁的组件 | 23 |
| distributed query processing | 分布式查询处理 | 跨多个站点的查询处理 | 22 |
| distributed system | 分布式系统 | 地理上分散、通过网络协作的多个站点 | 20 |
| distributed transaction | 分布式事务 | 跨多个节点执行的事务 | 23 |
| exchange operator | 交换运算符 | 在并行计划中重分区数据流的运算符 | 22 |
| execution skew | 执行偏斜 | 负载在各节点之间分布不均 | 21 |
| false cycle | 假环 | 局部等待图拼接造成的虚假环路 | 23 |
| follower | 跟随者 | 共识协议中复制日志的节点 | 23 |
| fragment-and-replicate | 分片—复制 | 把一个关系分片、另一个关系复制到各节点的连接方案 | 22 |
| global index | 全局索引 | 覆盖全表、按索引键分区的索引 | 21 |
| global primary index | 全局主索引 | 按主码分区、覆盖全表的索引 | 21 |
| global secondary index | 全局辅助索引 | 按辅助键分区、覆盖全表的索引 | 21 |
| global wait-for graph | 全局等待图 | 汇总各站点等待关系的图 | 23 |
| hash partitioning | 散列分区 | 按分区属性的散列值划分数据 | 21 |
| IaaS | 基础设施即服务 | 提供虚拟机与存储的云服务模式 | 20 |
| in-doubt transaction | 存疑事务 | 已准备但提交决定未知的事务 | 23 |
| interconnection network | 互连网络 | 并行系统中处理器与存储之间的连接结构 | 20 |
| leader | 领导者 | 共识协议中负责接受请求的节点 | 23 |
| lease | 租约 | 带期限的授权，到期自动失效 | 23 |
| linearizability | 线性一致性 | 并发操作效果等同于某个实时顺序 | 23 |
| local index | 本地索引 | 每个节点只索引本节点数据的索引 | 21 |
| Merkle tree | Merkle 树 | 用哈希树高效比对副本差异的结构 | 23 |
| namenode | 名字节点 | HDFS 中管理元数据的节点 | 21 |
| PaaS | 平台即服务 | 提供运行环境与数据库平台的云服务模式 | 20 |
| parallel external sort-merge | 并行外部排序—归并 | 并行版的外部排序 | 22 |
| parallel index | 并行索引 | 分布在多个节点上的索引 | 21 |
| parallel sort | 并行排序 | 在多个节点上完成的排序 | 22 |
| participant | 参与者 | 分布式事务中执行局部操作的节点 | 23 |
| partition table | 分区表 | 记录各分区所在节点的元数据 | 21 |
| partitioned join | 分区连接 | 两个关系按连接属性分区后逐分区连接 | 22 |
| partitioning vector | 分区向量 | 记录各分区边界取值的数组 | 21 |
| Paxos | Paxos | 经典的分布式共识协议 | 23 |
| persistent messaging | 持久消息传递 | 用持久队列保证消息不丢失的通信方式 | 23 |
| primary copy | 主副本 | 唯一负责更新的副本 | 23 |
| producer-consumer | 生产者—消费者 | 用缓冲区连接相邻运算符的流水线模型 | 22 |
| query decomposition | 查询分解 | 把分布式查询拆成各站点子查询 | 22 |
| query plan | 查询计划 | 描述运算顺序与算法的执行方案 | 22 |
| quorum | 仲裁 | 读写需要满足的副本数条件 | 23 |
| quorum consensus protocol | 仲裁共识协议 | 按读写仲裁保证一致性的协议 | 23 |
| Raft | Raft | 以日志复制实现共识的协议 | 23 |
| range partitioning | 范围分区 | 按分区属性的取值区间划分数据 | 21 |
| range-partitioning sort | 范围分区排序 | 先按范围分区、再各节点局部排序 | 22 |
| ready state | 就绪状态 | 参与者完成准备、等待最终决定的阶段 | 23 |
| reconfiguration | 重配置 | 副本集成员变更并达成一致的过程 | 23 |
| repartitioning | 重分区 | 按新的分区方式重新分布数据 | 22 |
| replicated state machine | 复制状态机 | 用共识复制日志、使各副本执行相同命令 | 23 |
| router | 路由器 | 接收请求并按分区表转发的组件 | 21 |
| SaaS | 软件即服务 | 直接提供应用软件的云服务模式 | 20 |
| scaleup | 规模扩展 | 资源与任务规模同比增加时保持性能的能力 | 20 |
| shared disk | 共享磁盘 | 多个处理器各有内存、共享磁盘的并行结构 | 20 |
| shared memory | 共享内存 | 多个处理器访问同一内存的并行结构 | 20 |
| shared nothing | 无共享 | 各处理器各有内存与磁盘、通过网络协作的结构 | 20 |
| shared-memory architecture | 共享内存体系结构 | 多处理器共享内存的并行结构 | 22 |
| speedup | 加速比 | 增加资源后处理同一任务的提速倍数 | 20 |
| stream routing | 流路由 | 决定流数据发往哪些下游运算符 | 22 |
| tablet | 子表 | 分区表中的一个分区单位 | 21 |
| three-phase commit | 三阶段提交 | 减少阻塞的三阶段提交协议 | 23 |
| transaction server | 事务服务器 | 执行事务并返回结果的服务器 | 20 |
| virtual node | 虚拟节点 | 用多个虚拟节点均衡数据分布的机制 | 21 |

<h2 id="g-vol-9">第九卷　高级专题</h2>

| English | 中文 | 说明 | 章 |
|---|---|---|---|
| batch update | 批量更新 | 把多条更新合并成一批执行 | 25 |
| benchmark | 基准测试 | 用标准化负载度量系统性能 | 25 |
| benchmark suite | 基准测试套件 | 一组覆盖典型操作的基准任务 | 25 |
| bit array | 位数组 | 位图的本体，元素为 0/1 的数组。 | 24 |
| bit-sliced | 位切片 | 本章未涉及；按全书统一译法列出。 | 24 |
| bitmap | 位图 | 一位代表一条记录是否具有某属性值的位数组。 | 24 |
| blockchain | 区块链 | 用哈希链与共识维护的分布式账本 | 26 |
| bottleneck | 瓶颈 | 限制系统性能的关键环节 | 25 |
| bucket address table | 桶地址表 | 可扩充散列中按散列前缀索引桶的表。 | 24 |
| bucket skew | 桶偏斜 | 各桶分配到的记录数不均。 | 24 |
| Byzantine failure | 拜占庭故障 | 节点可能任意出错或作恶 | 26 |
| Byzantine fault tolerance | 拜占庭容错 | 在存在恶意节点时仍能达成一致的机制 | 26 |
| compaction | 合并 | 把多层、多棵树归并为一棵的过程；本章称 merge。 | 24 |
| cryptographic hash function | 密码学哈希函数 | 把任意输入映射为定长摘要的单向函数 | 26 |
| decentralization | 去中心化 | 没有单一机构控制账本 | 26 |
| deletion entry | 删除条目 | 插入 LSM 树以标记某索引条目被删除的条目。 | 24 |
| digital ledger | 数字账本 | 记录交易、由多方共同维护的账本 | 26 |
| directory | 目录 | 其他文献对桶地址表的称法；其规模由全局深度（global depth，本章的 i）决定。 | 24 |
| directory system | 目录系统 | 按层次组织、供查询用户与资源的服务 | 25 |
| double-spending | 双重支付 | 同一笔资产被花费两次 | 26 |
| existence bitmap | 存在位图 | 第 i 位表示记录 i 是否存在的位图，补运算与删除都要用到。 | 24 |
| extendible hashing | 可扩充散列 | 通过分裂、合并桶并按需加倍桶地址表实现的动态散列。 | 24 |
| false positive | 假阳性 | 元素不在集合中，却被判定为“可能存在”。 | 24 |
| fudge factor | 修正因子 | 计算桶数 (n&lt;sub&gt;r&lt;/sub&gt;/f&lt;sub&gt;r&lt;/sub&gt;)(1 + d) 时的 d，通常约 0.2。 | 24 |
| full node | 全节点 | 保存完整账本并验证交易的节点 | 26 |
| global depth | 全局深度 | 其他文献对本章 i 的称法，即桶地址表所用的散列位数。 | 24 |
| harmonic mean | 调和平均数 | 各速率倒数的平均的倒数 | 25 |
| immutability | 不可篡改性 | 已写入的数据无法被悄悄修改 | 26 |
| LDAP | LDAP | 轻量级目录访问协议 | 25 |
| legacy system | 遗留系统 | 难以替换的旧应用 | 25 |
| level | 层 | LSM 树中树所在的层级，对应 L0…Lk 的下标 k。 | 24 |
| light node | 轻节点 | 只保存区块头、按需查询的节点 | 26 |
| linear hashing | 线性散列 | 无需额外一层间接的动态散列，可能有更多溢出桶。 | 24 |
| linear probing | 线性探测 | 开地址法中按循环顺序找下一个有空位的桶。 | 24 |
| local depth | 局部深度 | 其他文献对本章 i&lt;sub&gt;j&lt;/sub&gt; 的称法，即桶的共同散列前缀长度。 | 24 |
| log-structured merge tree (LSM tree) | 日志结构合并树 | 由内存树 L0 与磁盘树 L1…Lk 组成的写优化索引。 | 24 |
| log-structured merge tree，LSM | 日志结构合并树 | — | 24 |
| memtable | 内存表 | 内存中的有序表，即本章的内存树 L0。 | 24 |
| minimum bounding rectangle (MBR) | 最小外接矩形 | 边界框的正式名称。 | 24 |
| mining | 挖矿 | 通过计算竞争记账权 | 26 |
| nonce | 随机数 | 挖矿时反复尝试的随机值 | 26 |
| open addressing / open hashing | 开地址法 / 开散列 | 桶集合固定、把记录放进其他桶的散列，删除麻烦。 | 24 |
| performance tuning | 性能调优 | 通过调整设计、索引与参数提高应用性能 | 25 |
| permissioned blockchain | 许可区块链 | 仅授权节点可参与的区块链 | 26 |
| point query | 点查询 | 检索搜索键取指定值的记录。 | 24 |
| power test | 功率测试 | 在固定时间内完成尽可能多事务的基准 | 25 |
| PR quadtree | PR 四叉树 | 按区域而非按点集划分、用于存储点的四叉树。 | 24 |
| practical Byzantine fault tolerance | 实用拜占庭容错 | 可实用的 BFT 共识算法 | 26 |
| proof of stake | 权益证明 | 按持有权益分配记账权的共识机制 | 26 |
| proof of work | 工作量证明 | 通过计算难题争取记账权的共识机制 | 26 |
| public blockchain | 公有区块链 | 任何人都可参与的区块链 | 26 |
| quadratic split | 二次分裂 | R 树结点分裂启发式，耗时与条目数的平方成正比。 | 24 |
| queueing theory | 排队论 | 研究队列与等待时间的理论 | 25 |
| range query | 范围查询 | 检索搜索键值落在给定区间内的记录。 | 24 |
| re-engineering | 再工程 | 在保留数据的前提下重构系统 | 25 |
| region quadtree | 区域四叉树 | 存储栅格数据，按区域内数组值是否全同决定是否细分。 | 24 |
| regression testing | 回归测试 | 修改后重跑测试以防功能退化 | 25 |
| reverse engineering | 逆向工程 | 从现有系统提取设计与模式 | 25 |
| rolling merge | 滚动合并 | 持续把 L&lt;sub&gt;i&lt;/sub&gt; 的若干页增量并入 L&lt;sub&gt;i+1&lt;/sub&gt; 的合并方式。 | 24 |
| scale factor | 规模因子 | 基准数据库中数据的相对规模 | 25 |
| sidechain | 侧链 | 与主链并行、可相互转移资产的链 | 26 |
| smart contract | 智能合约 | 部署在链上、按条件自动执行的程序 | 26 |
| space-filling curve | 空间填充曲线 | 本章未涉及；按全书统一译法列出。 | 24 |
| spatial join | 空间连接 | 按空间相交条件做的连接；四叉树实现比 R 树简单。 | 24 |
| SSTable | 排序字符串表 | 不可变的有序磁盘表，即本章写到磁盘的 L0 树；保留英文 SSTable。 | 24 |
| sybil attack | 女巫攻击 | 伪造大量身份影响共识 | 26 |
| throughput test | 吞吐量测试 | 在响应时间约束下测最大吞吐 | 25 |
| tombstone | 墓碑标记 | 标记删除的条目，对应本章的删除条目（deletion entry）。 | 24 |
| TPC | TPC | 事务处理性能委员会的基准系列 | 25 |
| update entry | 更新条目 | 插入 LSM 树以表示更新的条目，查找时返回其最新值。 | 24 |
| workflow | 工作流 | 由多个事务与服务组成的业务流程 | 25 |
| write amplification | 写放大 | 插入一个条目所写入的总字节数除以条目大小。 | 24 |

