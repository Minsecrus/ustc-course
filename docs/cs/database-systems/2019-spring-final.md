---
title: "2019 年春季学期数据库系统及应用期末试卷（回忆版）"
---

# 2019 年春季学期数据库系统及应用期末试卷（回忆版）

<div class="exam-links">

**试题** / [答案](/cs/database-systems/2019-spring-final-answers) / [试题+答案](/cs/database-systems/2019-spring-final-with-answers) · [下载 PDF（81 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/database-systems/pdf/2019-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/database-systems/latex/2019-spring-final/2019-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<h2 class="unnumbered" id="一选择题5times-2">一、选择题（<span class="tex-math">5\times 2\%</span>）</h2>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>下面哪个不是数据库系统相对于文件系统的优点（）</p>
<dl class="exam-list">
<dt><span>A.</span></dt>
<dd>
<p>一致性高</p>
</dd>
<dt><span>B.</span></dt>
<dd>
<p>冗余小</p>
</dd>
<dt><span>C.</span></dt>
<dd>
<p>独立性高</p>
</dd>
<dt><span>D.</span></dt>
<dd>
<p>结构化程度高</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>现实世界中的一个实体是通过关系数据库中的<span class="blank"></span>来表示的（）</p>
<dl class="exam-list">
<dt><span>A.</span></dt>
<dd>
<p>元组</p>
</dd>
<dt><span>B.</span></dt>
<dd>
<p>关系</p>
</dd>
<dt><span>C.</span></dt>
<dd>
<p>主码</p>
</dd>
<dt><span>D.</span></dt>
<dd>
<p>候选码</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>Student 表的 gender 属性要求不为空，如果插入时为空，则自动填充“NA”，下面哪种方式无法实现该功能（）</p>
<dl class="exam-list">
<dt><span>A.</span></dt>
<dd>
<p>触发器</p>
</dd>
<dt><span>B.</span></dt>
<dd>
<p>存储过程</p>
</dd>
<dt><span>C.</span></dt>
<dd>
<p>Default</p>
</dd>
<dt><span>D.</span></dt>
<dd>
<p>Check 约束</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>下面哪个操作不能在视图上操作（）</p>
<dl class="exam-list">
<dt><span>A.</span></dt>
<dd>
<p>创建视图</p>
</dd>
<dt><span>B.</span></dt>
<dd>
<p>删除记录</p>
</dd>
<dt><span>C.</span></dt>
<dd>
<p>聚集查询</p>
</dd>
<dt><span>D.</span></dt>
<dd>
<p>修改记录</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>建立索引不需要考虑的步骤是（）</p>
<dl class="exam-list">
<dt><span>A.</span></dt>
<dd>
<p>决定索引文件的具体存储位置</p>
</dd>
<dt><span>B.</span></dt>
<dd>
<p>在哪些表上建立索引</p>
</dd>
<dt><span>C.</span></dt>
<dd>
<p>在哪些列上建立索引</p>
</dd>
<dt><span>D.</span></dt>
<dd>
<p>采用哪种索引结构</p>
</dd>
</dl>
</dd>
</dl>
<h2 class="unnumbered" id="二判断题10times-2">二、判断题（<span class="tex-math">10\times 2\%</span>）</h2>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>ER 模型的实体不能只有一个属性。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>市面上主流的数据库一般都采用自主访问控制。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>数据库日志将事务对数据库的详细操作都记录下来。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>SQL 的基本表可以没有 Foreign Key 约束，但是必须要有 Primary Key 约束。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>外码参照的属性必须被 Primary Key 约束或者 Unique 约束。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>按 Redo 日志，数据一旦 write 就马上存储到磁盘。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>如果 DBMS 不支持多粒度锁，就没必要支持意向锁。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p><span class="exam-recall-note">（回忆版注：原回忆版缺此题题干。）</span></p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p><span class="exam-recall-note">（回忆版注：原回忆版缺此题题干。）</span></p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p><span class="exam-recall-note">（回忆版注：原回忆版缺此题题干。）</span></p>
</dd>
</dl>
</div>

## 三、回答以下数据库体系结构的问题（15%）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>数据库的三级模式在关系数据库中是如何实现的？</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>关系数据库中操作三种模式的语句有哪些？（三种分开写）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>解释逻辑独立性并举例。</p>
</dd>
</dl>
</div>

## 四、回答以下数据库并发的问题（15%）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>什么是两阶段锁？</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>隔离级别“可重复读”的含义是什么？</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>采用两阶段锁的事务是否一定不会出现不可重复读的问题？若是，说明理由，若否，举反例。</p>
</dd>
</dl>
<h2 class="unnumbered" id="五fato-bc-bto-ce-ato-b-abto-c-acto-de-eto-a16">五、<span class="tex-math">F=\{A\to BC,\ B\to CE,\ A\to B,\ AB\to C,\ AC\to DE,\ E\to A\}</span>（16%）</h2>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求最小函数依赖集；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求候选码；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>满足第几范式？为什么？</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>无损且保持函数依赖地分解到 3NF。</p>
</dd>
</dl>
</div>

## 六、学生表 student(sid#, sname, department)，课程表 course(cid#, cname, ctype)，选课表 SC(sid#, cid#, score)，按要求编写 SQL 语句（17%）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>姓‘李’的学生学号、姓名；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>学号为 ’S001’ 的学生选修的课程的课程号、课程名；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>按照 department 统计选了 ’DB’ 课程但没有成绩的学生人数（结果两列，department 和人数）；</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>选了 ’DB’ 课程和 ’WEB’ 课程且分数一样的学生的学号、姓名；</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>选修课程数不小于 5 且每门课分数都不低于 90 分的学生的学号、姓名、选修课程数、平均成绩，结果按平均成绩降序排序（结果四列）。</p>
</dd>
</dl>
</div>

## 七、关系数据库的缺点，举出 3 点并详细说明（7%）

<div class="exam-body" v-pre>
<p>关系数据库的缺点，举出 3 点并详细说明。</p>
</div>
