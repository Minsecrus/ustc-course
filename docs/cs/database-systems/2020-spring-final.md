---
title: "2020 年春季学期数据库系统及应用期末试卷"
---

# 2020 年春季学期数据库系统及应用期末试卷

<div class="exam-links">

[下载 PDF（100 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/database-systems/pdf/2020-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/database-systems/latex/2020-spring-final/2020-spring-final.tex)

</div>

## 一、单项选择题（10 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>下面哪一项是数据库技术与文件系统相比的优点？（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A. 支持数据共享</td>
<td style="text-align: left;">B. 数据一致性高</td>
<td style="text-align: left;">C. 数据无冗余</td>
<td style="text-align: left;">D. 支持海量数据存储</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>在关系数据模型中，现实世界中的一个实体是通过下面哪一个概念进行表示的？（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A. 元组</td>
<td style="text-align: left;">B. 超码</td>
<td style="text-align: left;">C. 主码</td>
<td style="text-align: left;">D. 候选码</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>现有一个 student 表，其中有个字符串类型的字段 gender 要求不能为空。因此，我们希望在插入一条 student 记录时，如果 gender 为空则自动填上“NA”，请问下列哪一项技术无法实现这一功能？（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A. 触发器</td>
<td style="text-align: left;">B. Default 值</td>
<td style="text-align: left;">C. 存储过程</td>
<td style="text-align: left;">D. Check 约束</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>下列哪个操作不可能在视图上执行？（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A. 定义新视图</td>
<td style="text-align: left;">B. 通过视图修改基本表结构</td>
<td style="text-align: left;">C. 聚集查询</td>
<td style="text-align: left;">D. 删除记录</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>下面哪一项不是数据库物理设计阶段的任务？（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A. 设计必要的存储过程和触发器</td>
<td style="text-align: left;">B. 确定某个表的哪些列需要设计索引</td>
</tr>
<tr>
<td style="text-align: left;">C. 确定索引文件的具体存储位置</td>
<td style="text-align: left;">D. 确定数据库文件的磁盘块大小</td>
</tr>
</tbody>
</table>
</dd>
</dl>
<h2 class="unnumbered" id="二判断题正确的打-surd错误的打-times20-分">二、判断题。正确的打 <span class="tex-math">\surd</span>，错误的打 <span class="tex-math">\times</span>（20 分）</h2>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>事务的“可重复读”隔离级别意味着一个事务内部重复执行同一条 Select 语句必定返回相同的记录集。 （）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>如果 DBMS 不支持多粒度锁，则没必要实现意向锁。 （）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>按照 Redo 日志，事务在执行 write 操作后可以立即将更新的数据写入磁盘。 （）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>安全 DBMS 或者可信 DBMS 要求必须实现强制访问控制，且达到 B1 安全级别。 （）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>一个 SQL 基本表可以没有 Unique 约束，但不能没有 Primary Key 约束。 （）</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>在数据库系统中，对用户使用的数据视图的描述称为概念模式。 （）</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>任何一个满足 BCNF 的关系模式也必定满足 3NF。 （）</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>SQL 中的 Foreign Key 所引用的列必须要有 Unique 或者 Primary Key 约束。 （）</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>在 ER 模型中，不允许出现只包含一个属性的实体。 （）</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>如果调度中的事务都遵循 2PL，则该调度必定可串，但不一定冲突可串。 （）</p>
</dd>
</dl>
</div>

## 三、（10 分）回答下面关于数据库体系结构的问题：

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>数据库三级模式结构在 SQL 数据库中是如何实现的？</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>什么是数据的逻辑独立性？请举例说明。</p>
</dd>
</dl>
</div>

## 四、（15 分）请回答下面关于事务和日志的问题：

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>事务日志是否需要记录事务的所有 DML 操作？为什么？</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>目前许多 DBMS 例如 MySQL 都默认不支持嵌套事务（即在一个事务内部又启动了另一个事务），请分析一下：如果 DBMS 支持嵌套事务，将面临哪些问题（至少写出 2 点并且要给出自己的分析）？</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>若 DBMS 同时采用 Redo 日志和 2PL，还会出现脏读问题吗？如果会出现，请给出一个例子；如果不会出现，请给出证明。</p>
</dd>
</dl>
</div>

## 五、（15 分）

<div class="exam-body" v-pre>
<p>已知有关系模式 <span class="tex-math">R(A,B,C,D,E)</span>，<span class="tex-math">R</span> 上的一个函数依赖集如下： <span class="tex-math tex-display">F=\{A\to BD,\ BC\to D,\ DCE\to A,\ D\to B,\ E\to D\}</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求出 <span class="tex-math">F</span> 的最小函数依赖集；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求 <span class="tex-math">R</span> 的候选码；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">R</span> 属于第几范式？为什么？</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>请将 <span class="tex-math">R</span> 无损连接并且保持函数依赖地分解到 3NF。</p>
</dd>
</dl>
</div>

## 六、（20 分）

<div class="exam-body" v-pre>
<p>给定下面的基本表：学生（<strong>student</strong>）、课程（<strong>course</strong>）、系（<strong>department</strong>）、教师（<strong>faculty</strong>）和选课（<strong>SC</strong>）： <strong>student</strong>(<u><em>sid</em></u>, <em>sname, did</em>)， <strong>course</strong>(<u><em>cid</em></u>, <em>cname, room, fid</em>)， <strong>department</strong>(<u><em>did</em></u>, <em>dname, location</em>)， <strong>faculty</strong>(<u><em>fid</em></u>, <em>fname, sex, did</em>)， <strong>SC</strong>(<u><em>sid, cid</em></u>, <em>score</em>)。</p>
<p>其中加下划线的字段是主键，<em>score</em> 字段是整型，其它字段都是字符串类型。</p>
<p>请用 SQL 语句完成下列查询（要求：只能用一个 SQL 语句）：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>查询在“3C102”上课的所有姓“赵”的“计算机”系老师姓名；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>查询选过课的学生中只选了“张三”老师所授课程的学生学号和姓名；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>查询每个系选修了“DB”课程但缺少成绩的学生人数，要求返回两列：一列显示系名称（department），另一列显示学生人数，并且查询结果按学生人数降序排列；</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>查询选修过“DB”和“AI”课程但“DB”课程成绩不低于“AI”成绩的学生学号和姓名；</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>查询选课数不少于 4 门并且各科成绩均不低于 95 的学生姓名、选修课程数和平均成绩。</p>
</dd>
</dl>
</div>

## 七、（10 分）

<div class="exam-body" v-pre>
<p>假设我们准备设计一个数据库用于存储高校的相关信息。已知该数据库有下面的一些特性：1）每所高校需要记录校名以及一个唯一的 ID；2）每所高校至少要有一名学生和一位校长；3）每名学生需要记录姓名和唯一的 ID；一名学生可以属于一个或多个高校；我们还需要记录每名学生进入某所高校的日期以及身份（本科生还是研究生）；4）学生可以是全日制的，也可以是非全日制的：对于非全日制学生，需要记录他们每周的最少学时数；对于全日制学生，需要记录他们已经取得的总学分；5）校长需要记录其姓名和一个唯一的 ID，且只能担任一所学校的校长；6）每所学校可以设置一名学生会主席和若干名副主席，要求学生会主席或副主席只能是非全日制学生，并且一名学生只能担任一所学校的学生会主席或副主席。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>请根据上述需求画出 ER 图（使用传统的 ER 图符号）；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>将 ER 模型转换为关系模型。</p>
</dd>
</dl>
</div>
