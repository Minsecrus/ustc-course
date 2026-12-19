---
title: "2009 年秋季学期算法基础期末试卷"
---

# 2009 年秋季学期算法基础期末试卷

<div class="exam-links">

**试题** / [答案](/cs/algorithms/2009-fall-final-answers) / [试题+答案](/cs/algorithms/2009-fall-final-with-answers) · [下载 PDF（76 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/algorithms/pdf/2009-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/algorithms/latex/2009-fall-final/2009-fall-final.tex)

</div>

## 一、基本题（20 分，每小题 5 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>已知 <span class="tex-math">f(n)=n+2\sqrt{n}</span>，<span class="tex-math">g(n)=n^{2}</span>，请证明 <span class="tex-math">f(n)=O(g(n))</span>；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>请举例说明存在函数 <span class="tex-math">f(n)</span>，使得 <span class="tex-math">f(n)\ne O(n)</span> 且 <span class="tex-math">f(n)\ne\Omega(n)</span>；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求解递归方程 <span class="tex-math">T(n)=8\cdot T(n/2)+n</span>（给出量级和推导过程）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>求解递归方程 <span class="tex-math">T(n)=9\cdot T(n/3)+n^{3}\log n</span>（给出量级和推导过程）</p>
</dd>
</dl>
</div>

## 二、计算题（40 分，每小题 10 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>有下图所示的二项堆，请给出在该二项堆中执行 Extract-Min 操作的过程。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2009-fall-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知有两个序列 <span class="tex-math">\bm{X}=\text{“11201012”}</span>，<span class="tex-math">\bm{Y}=\text{“21011021”}</span>，计算出 <span class="tex-math">\bm{X}</span> 和 <span class="tex-math">\bm{Y}</span> 的一个最长公共子序列（给出计算过程）。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知有一段电文，共出现了 8 种字符，各字符出现次数分别为：A 3 次，B 5 次，C 12 次，D 15 次，E 6 次，F 2 次，G 9 次，H 4 次，现在要求对此段电文进行 3 进制编码（采用前缀码），如何编码才能使编码后的电文总长度最小？请给出你的编码方案（给出编码树）。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>请给出下图的一棵最小生成树，图中给出了顶点编号和边的权值：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2009-fall-final-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</div>

## 三、阅读并分析算法（20 分，每小题 10 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>给出下述函数的运行结果，将其表示成 <span class="tex-math">n</span> 的函数：</p>
<div class="tabbing">
<p><strong>Function</strong>Pesky(<span class="tex-math">n</span>)<br />
.̄<span class="tex-math">r:=0</span>;<br />
.<strong>for</strong> <span class="tex-math">i:=1</span> <strong>to</strong> <span class="tex-math">n</span> <strong>do</strong><br />
.<strong>for</strong> <span class="tex-math">j:=1</span> <strong>to</strong> <span class="tex-math">i</span> <strong>do</strong><br />
.<strong>for</strong> <span class="tex-math">k:=j</span> <strong>to</strong> <span class="tex-math">i+j</span> <strong>do</strong><br />
.<span class="tex-math">r:=r+1</span><br />
.return(<span class="tex-math">r</span>)</p>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知下述算法被调用时的初值为 P[1..12] = “AABCAAABCAAA”，数组 Next[1..12] 全为 0，请给出算法运行后数组 Next[1..12] 的值。</p>
<div class="tabbing">
<p>N̄ewPass(P)<br />
.j̄ <span class="tex-math">\leftarrow</span> 0;<br />
.m <span class="tex-math">\leftarrow</span> Length(P);<br />
.For i <span class="tex-math">\leftarrow</span> 1 to m do<br />
.Next[i] <span class="tex-math">\leftarrow</span> j;<br />
.While j <span class="tex-math">&gt;</span> 0 and P[i] <span class="tex-math">\ne</span> P[j] do<br />
.j <span class="tex-math">\leftarrow</span> Next[j];<br />
.j <span class="tex-math">\leftarrow</span> j + 1;<br />
.Return</p>
</div>
</dd>
</dl>
</div>

## 四、算法设计（20 分，每题 10 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>已知某班共有 <span class="tex-math">n</span> 个同学参加算法课程考试，课程的成绩从 0 至 100，由于学校教务部门要求任课教师根据考试成绩进行试卷分析，也就是对任意输入的整数 <span class="tex-math">a</span> 和 <span class="tex-math">b</span>（注：<span class="tex-math">0\le a&lt;b\le 100</span>）要求统计出成绩<strong>大于等于</strong> <span class="tex-math">a</span> 且<strong>小于</strong> <span class="tex-math">b</span> 的<strong>学生数</strong>和占总人数的<strong>百分比</strong>。为了便于快速完成统计工作，现要求编写算法：对学生考试成绩做预处理，预处理所需时间不超过 <span class="tex-math">O(n)</span>，使得在预处理后，能够对任意输入的整数 <span class="tex-math">a</span> 和 <span class="tex-math">b</span>（注：<span class="tex-math">0\le a&lt;b\le 100</span>），只需 <span class="tex-math">O(1)</span> 的时间就能统计出成绩<strong>大于等于</strong> <span class="tex-math">a</span> 且<strong>小于</strong> <span class="tex-math">b</span> 的<strong>学生数</strong>和占总人数的<strong>百分比</strong>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知有一个带权的无向图 <span class="tex-math">G</span>，该图表示一个网络，其顶点表示路由器，边表示连接两个路由器的链路（双向），边上的权值表示链路的带宽，图中任意两顶点之间均有路径相通，路径的带宽定义为路径上所有边的最小权值（最小带宽），设 <span class="tex-math">a</span> 和 <span class="tex-math">b</span> 是图 <span class="tex-math">G</span> 上给定的两顶点，请设计算法，求出由 <span class="tex-math">a</span> 至 <span class="tex-math">b</span> 的一条最大带宽路径。</p>
</dd>
</dl>
</div>
