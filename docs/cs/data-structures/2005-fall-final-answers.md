---
title: "2005 年秋季学期数据结构期末试卷参考解答"
---

# 2005 年秋季学期数据结构期末试卷参考解答

<div class="exam-links">

[试题](/cs/data-structures/2005-fall-final) / **答案** / [试题+答案](/cs/data-structures/2005-fall-final-with-answers) · [下载 PDF（64 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/data-structures/pdf/2005-fall-final-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/data-structures/latex/2005-fall-final/2005-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<p><span class="exam-note">（注：原卷标注日期为 2005.11.25；本卷所附解答均为原卷上的学生手写作答与批注，未经核对，仅供参考。原卷所附扫描页不完整：填空题第 4 题后半与第 5 题、算法设计第 3 题缺失，应用题所引图 (a)、图 (b) 及第 5、8 题的图亦未见于原卷。）</span></p>
</div>

## 一、选择题（每个空只有一个正确答案）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（手写）B</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（手写）C。页边批注：线性：线性表、栈、队列；非线性：图、树。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（手写）A。页边批注：用特值法，即找最后一个结点的父结点。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（手写）A</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（手写）D</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（手写）B。（A 旁批注“广度优先”。）</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（手写）B。页边批注：有序时插入，即退化为单支树；随机输入时平衡（p227）。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>（手写）B</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>（手写）B</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>（手写）A</p>
</dd>
</dl>
</div>

## 二、填空题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（手写）<span class="tex-math">\dfrac{i(i-1)}{2}+j</span>（旁有推导 <span class="tex-math">(1+\cdots+(i-1))+j</span>）。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>（手写）10（旁注 <span class="tex-math">2n-1=19</span>）。</p>
<p><span class="exam-note">（注：原卷此题编号即为 8，排在第 1、2 题之间。）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（手写）<span class="tex-math">n</span>（旁注 <span class="tex-math">\min\{m,n\}=n</span>）。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（手写）<span class="tex-math">200+[3\times4+1]\times2=226</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（手写）4</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（手写）<span class="tex-math">\dfrac{m}{2}</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>（手写）<span class="tex-math">m</span></p>
</dd>
</dl>
</div>

## 三、应用题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（手写）前序：ABDEGCFH；中序：DBGEACHF；后序：DGEBHFCA。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（手写）1,2,3；2,1,3；3,2,1；2,3,1；1,3,2。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（手写）所画哈夫曼树（左分支为 0、右分支为 1）：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/data-structures/2005-fall-final-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>编码：a（8）：1111；b（11）：110；c（13）：010；d（5）：1110；e（17）：011；f（25）：00；g（21）：10。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（手写）(1) 邻接表： <span class="tex-math tex-display">\begin{aligned}
&amp;1\to4\to3\\
&amp;2\to5\to1\to3\\
&amp;3\to5\to4\to2\to1\\
&amp;4\to1\to3\\
&amp;5\to2\to3
\end{aligned}</span> (2) DFS：4 1 2 5 3；BFS：4 1 3 2 5。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（手写）快速排序各趟：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\{17\ 24\ 18\ 7\}\ 40\ \{85\ 73\ 65\ 60\}</span>（第一趟有涂改，括号前另写有“32”，<span class="exam-illegible">[原卷字迹不清：部分数字]</span>）</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\{7\ 17\ 24\ 18\}\ 32\ 40\ \{60\ 73\ 65\}\ 85</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">7\ \{17\ 24\ 18\}\ 32\ 40\ 60\ \{73\ 65\}\ 85</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">7\ 17\ \{24\ 18\}\ 32\ 40\ 60\ 65\ 73\ 85</span></p>
</dd>
</dl>
<p>建小根堆部分仅有一幅以 40 为根的草图，<span class="exam-illegible">[原卷字迹不清]</span>，未转录。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（手写）题末“查找成功”下写有“26”，“不成功”下写有“6”，无过程。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
</dd>
</dl>
</div>

## 四、算法设计

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（手写，前有一段划掉的草稿）</p>
<pre><code>Search(T, k){
    if(!T) return NULL;
    if(T-&gt;data==k) return T;
    else if(!search(T-&gt;lchild,k))
        return search(T-&gt;rchild,k);
    else return search(T-&gt;lchild,k);
}</code></pre>
<p>（未写时间复杂度分析。）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
</dd>
<dt><span>5.</span></dt>
<dd>
</dd>
</dl>
</div>
