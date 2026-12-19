---
title: "2019 年春季学期数据库系统及应用期末试卷（回忆版）参考解答"
---

# 2019 年春季学期数据库系统及应用期末试卷（回忆版）参考解答

<div class="exam-links">

[试题](/cs/database-systems/2019-spring-final) / **答案** / [试题+答案](/cs/database-systems/2019-spring-final-with-answers) · [下载 PDF（87 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/database-systems/pdf/2019-spring-final-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/database-systems/latex/2019-spring-final/2019-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<h2 class="unnumbered" id="一选择题5times-2">一、选择题（<span class="tex-math">5\times 2\%</span>）</h2>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>C <span class="exam-note">（注：本卷答案为整理者个人答案，仅供参考。）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>A</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>A</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>A</p>
</dd>
</dl>
<h2 class="unnumbered" id="二判断题10times-2">二、判断题（<span class="tex-math">10\times 2\%</span>）</h2>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>F</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>F</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>T</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>F</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>T</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>F</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>T</p>
</dd>
<dt><span>8.</span></dt>
<dd>
</dd>
<dt><span>9.</span></dt>
<dd>
</dd>
<dt><span>10.</span></dt>
<dd>
</dd>
</dl>
</div>

## 三、回答以下数据库体系结构的问题（15%）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
</dd>
<dt><span>2.</span></dt>
<dd>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>当概念模式发生改变时，只要修改外模式/模式映象，可保持外模式不变，从而保持用户应用程序不变，保证了数据与用户程序的逻辑独立性。</p>
</dd>
</dl>
</div>

## 四、回答以下数据库并发的问题（15%）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>(1) 事务在对任何数据进行读写之前，首先要获得该数据上的锁；(2) 在释放一个锁之后，事务不再获得任何锁。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>(1) 保证事务在事务内部如果重复访问同一数据（记录集），数据不会发生改变。即，事务在访问数据时，其他事务不能修改正在访问的那部分数据。</p>
<p>(2) 可重复读可以防止脏读和不可重复读取，但不能防止幻像。</p>
<p>(3) 事务必须在所访问数据上加 S 锁，防止其他事务修改数据，而且 S 锁必须保持到事务结束。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>否。</p>
</dd>
</dl>
<h2 class="unnumbered" id="五fato-bc-bto-ce-ato-b-abto-c-acto-de-eto-a16">五、<span class="tex-math">F=\{A\to BC,\ B\to CE,\ A\to B,\ AB\to C,\ AC\to DE,\ E\to A\}</span>（16%）</h2>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>(1) 将右边写成单属性并去除重复 FD（分解律）：</p>
<p><span class="tex-math">A\to BC</span> 分为 <span class="tex-math">A\to B</span>，<span class="tex-math">A\to C</span>；<span class="tex-math">B\to CE</span> 分为 <span class="tex-math">B\to C</span>，<span class="tex-math">B\to E</span>；<span class="tex-math">AC\to DE</span> 分为 <span class="tex-math">AC\to D</span>，<span class="tex-math">AC\to E</span>。 <span class="tex-math tex-display">F=\{A\to B,\ A\to C,\ B\to C,\ B\to E,\ AC\to D,\ AC\to E,\ E\to A\}.</span></p>
<p>(2) 消去左部冗余属性：</p>
<p><span class="tex-math">A\to C</span>，则 <span class="tex-math">AA\to AC</span>，即 <span class="tex-math">A\to AC</span>，又 <span class="tex-math">AC\to D</span>，所以 <span class="tex-math">A\to D</span>，所以可以去除 <span class="tex-math">AC\to D</span>。同理，加入 <span class="tex-math">A\to E</span>，去除 <span class="tex-math">AC\to E</span>。 <span class="tex-math tex-display">F=\{A\to B,\ A\to C,\ B\to C,\ B\to E,\ A\to D,\ A\to E,\ E\to A\}.</span></p>
<p>(3) 消去冗余函数依赖：</p>
<p><span class="tex-math">A\to C</span> 可由 <span class="tex-math">A\to B</span> 和 <span class="tex-math">B\to C</span> 推出，<span class="tex-math">A\to E</span> 可由 <span class="tex-math">A\to B</span> 和 <span class="tex-math">B\to E</span> 推出。 <span class="tex-math tex-display">F=\{A\to B,\ B\to C,\ B\to E,\ A\to D,\ E\to A\}.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">U=\{A,B,C,D,E\}</span>，由于 <span class="tex-math">\{A\}\to U</span> 属于 <span class="tex-math">F^+</span>，所以 <span class="tex-math">\{A\}</span> 是超码，又显然不存在 <span class="tex-math">\{A\}</span> 的真子集 <span class="tex-math">Y</span> 使得 <span class="tex-math">Y\to U</span>，所以 <span class="tex-math">\{A\}</span> 是候选码。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>只要是关系模式就满足 1NF；由于 <span class="tex-math">A\to B</span>，<span class="tex-math">A\to C</span>，<span class="tex-math">A\to D</span>，<span class="tex-math">A\to E</span>，所以非主属性都完全函数依赖于主码 <span class="tex-math">\{A\}</span>，故满足 2NF；由于 <span class="tex-math">A\to B</span>，<span class="tex-math">B\to E</span>，<span class="tex-math">E</span> 传递依赖于 <span class="tex-math">A</span>，故不满足 3NF。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>保持函数依赖：对 <span class="tex-math">F</span> 按相同的左部分组，并将每组涉及的所有属性作为一个关系模式输出。 <span class="tex-math tex-display">\{A\to B,\ A\to D\},\quad \{B\to C,\ B\to E\},\quad \{E\to A\},</span> <span class="tex-math tex-display">\rho=\{R_1(A,B,D),\ R_2(B,C,E),\ R_3(A,E)\}.</span> 无损连接：主码为 <span class="tex-math">\{A\}</span>，<span class="tex-math">R_4(A)</span> 应该加入 <span class="tex-math">\rho</span>，但 <span class="tex-math">R_4</span> 是 <span class="tex-math">R_1</span> 的子集，因此去除。</p>
<p>最后 <span class="tex-math">\rho=\{R_1(A,B,D),\ R_2(B,C,E),\ R_3(A,E)\}</span>。</p>
</dd>
</dl>
</div>

## 六、学生表 student(sid#, sname, department)，课程表 course(cid#, cname, ctype)，选课表 SC(sid#, cid#, score)，按要求编写 SQL 语句（17%）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<pre><code>select sid, sname
from student
where sname like &#39;李%&#39;</code></pre>
</dd>
<dt><span>2.</span></dt>
<dd>
<pre><code>select cid, cname
from student S, course C, SC
where S.sid = &#39;S001&#39; and S.sid = SC.sid and SC.cid = C.cid</code></pre>
</dd>
<dt><span>3.</span></dt>
<dd>
<pre><code>select department, count(*) as snum
from student S, course C, SC
where C.cname = &#39;DB&#39; and SC.score is null and S.sid = SC.sid
      and SC.cid = C.cid</code></pre>
<p><span class="exam-errata">（勘误：原答案缺少 <code>group by department</code> 子句）</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<pre><code>select S.sid, S.sname
from student S, course C1, SC SC1, course C2, SC SC2
where C1.cname = &#39;DB&#39; and C2.cname = &#39;WEB&#39; and SC1.score = SC2.score
      and S.sid = SC1.sid and SC1.cid = C1.cid and S.sid = SC2.sid
      and SC2.cid = C2.cid</code></pre>
</dd>
<dt><span>5.</span></dt>
<dd>
<pre><code>select S.sid, S.sname, count(cid) as cnum, avg(SC.score) as avg_score
from student S, SC
where S.sid = SC.sid
group by S.sid, S.sname
having count(cid) &gt;= 5 and min(score) &gt;= 90</code></pre>
<p><span class="exam-errata">（勘误：原答案缺少 <code>order by avg_score desc</code> 子句）</span></p>
</dd>
</dl>
</div>

## 七、关系数据库的缺点，举出 3 点并详细说明（7%）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>可扩展性较差，无法较好支持海量数据存储；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>无法满足数据高并发的需求；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>事务机制影响系统的整体性能等。</p>
</dd>
</dl>
</div>
