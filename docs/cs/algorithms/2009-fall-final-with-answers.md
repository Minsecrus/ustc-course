---
title: "2009 年秋季学期算法基础期末试卷及参考解答"
---

# 2009 年秋季学期算法基础期末试卷及参考解答

<div class="exam-links">

[试题](/cs/algorithms/2009-fall-final) / [答案](/cs/algorithms/2009-fall-final-answers) / **试题+答案** · [下载 PDF（121 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/algorithms/pdf/2009-fall-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/algorithms/latex/2009-fall-final/2009-fall-final.tex)

</div>

## 一、基本题（20 分，每小题 5 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>已知 <span class="tex-math">f(n)=n+2\sqrt{n}</span>，<span class="tex-math">g(n)=n^{2}</span>，请证明 <span class="tex-math">f(n)=O(g(n))</span>；</p>
<p><strong>【解答】</strong> <strong>a. 方法一（极限法）</strong></p>
<p>证明：因为 <span class="tex-math tex-display">\lim_{n\to\infty}\frac{f(n)}{g(n)}=\lim_{n\to\infty}\frac{n+2\sqrt{n}}{n^{2}}=\lim_{n\to\infty}\frac{n^{-\frac12}}{n}=\lim_{n\to\infty}\frac{1}{n^{\frac32}}=0,</span> 所以 <span class="tex-math">f(n)=O(g(n))</span>。</p>
<p><strong>b. 方法二（定义法）</strong></p>
<p>证明：当 <span class="tex-math">n&gt;1</span> 时，有 <span class="tex-math">0\le f(n)\le c\,g(n)</span>。</p>
<p>取 <span class="tex-math">c=2</span> 时，设 <span class="tex-math">h(n)=c\,g(n)-f(n)=2n^{2}-n-2\sqrt{n}</span>。</p>
<p>当 <span class="tex-math">n&gt;1</span> 时，<span class="tex-math">h'(n)=4n-1-\dfrac{1}{\sqrt{n}}&gt;0</span>；</p>
<p>又因为 <span class="tex-math">h(2)=8-2-2\sqrt{2}&gt;0</span>，</p>
<p>所以当 <span class="tex-math">n&gt;1</span> 时，<span class="tex-math">h(n)&gt;0</span>，故 <span class="tex-math">f(n)=O(g(n))</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>请举例说明存在函数 <span class="tex-math">f(n)</span>，使得 <span class="tex-math">f(n)\ne O(n)</span> 且 <span class="tex-math">f(n)\ne\Omega(n)</span>；</p>
<p><strong>【解答】</strong> 1）<span class="tex-math">f(n)=n^{2}(1+\sin(n))</span>；</p>
<p>2）<span class="tex-math">f(n)=\begin{cases}1, &amp; n\text{ 为奇数},\\ n^{2}, &amp; n\text{ 为偶数};\end{cases}</span></p>
<p>3）<span class="tex-math">f(n)=n^{(1+\sin n)}</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求解递归方程 <span class="tex-math">T(n)=8\cdot T(n/2)+n</span>（给出量级和推导过程）</p>
<p><strong>【解答】</strong> 主定理 case 1。 <span class="tex-math tex-display">\begin{aligned}
&amp;\mathrm{T}(n)=8\,\mathrm{T}(n/2)+n,\\
&amp;a=8,\ b=2,\quad \log_b a=\log_2 8=3;\\
&amp;\text{取 }\varepsilon=2&gt;0\text{，有 }f(n)=O(n^{3-2});\\
&amp;\text{所以 }\mathrm{T}(n)=\Theta(n^{3}).
\end{aligned}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>求解递归方程 <span class="tex-math">T(n)=9\cdot T(n/3)+n^{3}\log n</span>（给出量级和推导过程）</p>
<p><strong>【解答】</strong> 主定理 case 3。 <span class="tex-math tex-display">\begin{aligned}
&amp;\mathrm{T}(n)=9\,\mathrm{T}(n/3)+n^{3}\log n,\\
&amp;a=9,\ b=3,\quad \log_b a=\log_3 9=2;\\
&amp;\text{存在 }\varepsilon&gt;0\text{，使得 }f(n)=n^{3}\log n=\Omega(n^{\log_b a+\varepsilon})=\Omega(n^{2+\varepsilon});\\
&amp;\text{取 }c=\tfrac13&lt;1\text{，得 }af(n/b)=9f(n/3)=\frac{n^{3}}{3}\log\frac{n}{3}=\frac{n^{3}\log n}{3}-\frac{n^{3}\log 3}{3}\\
&amp;\qquad&lt;\frac13 n^{3}\log n=cf(n)\text{；满足条件 }af(n/b)&lt;cf(n)\text{，所以 }\mathrm{T}(n)=\Theta(n^{3}\log n).
\end{aligned}</span></p>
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
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2009-fall-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> 过程如下：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2009-fall-final-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2009-fall-final-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2009-fall-final-with-answers-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2009-fall-final-with-answers-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2009-fall-final-with-answers-fig-06.svg" alt="图 6" loading="lazy" /></span></div>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2009-fall-final-with-answers-fig-07.svg" alt="图 7" loading="lazy" /></span></div>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2009-fall-final-with-answers-fig-08.svg" alt="图 8" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知有两个序列 <span class="tex-math">\bm{X}=\text{“11201012”}</span>，<span class="tex-math">\bm{Y}=\text{“21011021”}</span>，计算出 <span class="tex-math">\bm{X}</span> 和 <span class="tex-math">\bm{Y}</span> 的一个最长公共子序列（给出计算过程）。</p>
<p><strong>【解答】</strong> 最长公共子序列为：<strong>2 0 1 1 2</strong> 或 <strong>2 0 1 0 1</strong> 或 <strong>1 0 1 1 2</strong> 或 <strong>2 1 0 1 2</strong> 或 <strong>1 0 1 0 2</strong>。</p>
<p>最长公共子序列长度为 5。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知有一段电文，共出现了 8 种字符，各字符出现次数分别为：A 3 次，B 5 次，C 12 次，D 15 次，E 6 次，F 2 次，G 9 次，H 4 次，现在要求对此段电文进行 3 进制编码（采用前缀码），如何编码才能使编码后的电文总长度最小？请给出你的编码方案（给出编码树）。</p>
<p><strong>【解答】</strong> 编码树如下：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2009-fall-final-with-answers-fig-09.svg" alt="图 9" loading="lazy" /></span></div>
</div>
<div class="center">
<table>
<tbody>
<tr>
<td style="text-align: left;"><strong>A：0 0 2</strong></td>
<td style="text-align: left;"><strong>B：0 2</strong></td>
<td style="text-align: left;"><strong>C：1 2</strong></td>
<td style="text-align: left;"><strong>D：2</strong></td>
</tr>
<tr>
<td style="text-align: left;"><strong>E：1 0</strong></td>
<td style="text-align: left;"><strong>F：0 0 1</strong></td>
<td style="text-align: left;"><strong>G：1 1</strong></td>
<td style="text-align: left;"><strong>H：0 1最优：102/56</strong></td>
</tr>
</tbody>
</table>
</div>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>请给出下图的一棵最小生成树，图中给出了顶点编号和边的权值：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2009-fall-final-with-answers-fig-10.svg" alt="图 10" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> 最小生成树：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2009-fall-final-with-answers-fig-11.svg" alt="图 11" loading="lazy" /></span></div>
</div>
<p>总权值为：81</p>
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
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{aligned}
r(n)&amp;=\sum_{1\le i\le n}\sum_{1\le j\le i}\sum_{j\le k\le i+j}1=\sum_{1\le i\le n}\sum_{1\le j\le i}(i+1)=\sum_{1\le i\le n}i(i+1)=\sum_{1\le i\le n}i^{2}+\sum_{1\le i\le n}1\\
&amp;=\frac16 n(n+1)(2n+1)+\frac12 n(n+1)\\
&amp;=\frac13 n(n+1)(n+2)
\end{aligned}</span> <span class="exam-errata">（勘误：第一行最后一个等号处原文写作 <span class="tex-math">\sum i^{2}+\sum 1</span>，应为 <span class="tex-math">\sum i^{2}+\sum i</span>；其后计算按后者进行，结果正确）</span></p>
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
<p><strong>【解答】</strong> </p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">序列</th>
<th style="text-align: center;"><strong>A</strong></th>
<th style="text-align: center;"><strong>A</strong></th>
<th style="text-align: center;"><strong>B</strong></th>
<th style="text-align: center;"><strong>C</strong></th>
<th style="text-align: center;"><strong>A</strong></th>
<th style="text-align: center;"><strong>A</strong></th>
<th style="text-align: center;"><strong>A</strong></th>
<th style="text-align: center;"><strong>B</strong></th>
<th style="text-align: center;"><strong>C</strong></th>
<th style="text-align: center;"><strong>A</strong></th>
<th style="text-align: center;"><strong>A</strong></th>
<th style="text-align: center;"><strong>A</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><strong>i</strong></td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">2</td>
<td style="text-align: center;">3</td>
<td style="text-align: center;">4</td>
<td style="text-align: center;">5</td>
<td style="text-align: center;">6</td>
<td style="text-align: center;">7</td>
<td style="text-align: center;">8</td>
<td style="text-align: center;">9</td>
<td style="text-align: center;">10</td>
<td style="text-align: center;">11</td>
<td style="text-align: center;">12</td>
</tr>
<tr>
<td style="text-align: center;"><strong>j</strong></td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">2</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">2</td>
<td style="text-align: center;">3</td>
<td style="text-align: center;">3</td>
<td style="text-align: center;">4</td>
<td style="text-align: center;">5</td>
<td style="text-align: center;">6</td>
<td style="text-align: center;">7</td>
<td style="text-align: center;">8</td>
</tr>
<tr>
<td style="text-align: center;"><strong>next</strong></td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">2</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">2</td>
<td style="text-align: center;">3</td>
<td style="text-align: center;">3</td>
<td style="text-align: center;">4</td>
<td style="text-align: center;">5</td>
<td style="text-align: center;">6</td>
<td style="text-align: center;">7</td>
</tr>
</tbody>
</table>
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
<p><strong>【解答】</strong> a. 算法思想</p>
<p>按照题目的要求本题应该写出两个子过程，一个是 Preprocessing，一个是 Query。其中 Preprocessing 采用 Counting Sort 的思想实现，但只计数不排序，Query 实现时需要注意边界问题。</p>
<p>b. 伪码</p>
<div class="minipage">
<div class="tabbing">
<p><strong>Preprocessing</strong>(A, 100)<br />
<strong>for</strong> i <span class="tex-math">\leftarrow</span> 0 to 100<br />
<strong>do</strong> C[i] <span class="tex-math">\leftarrow</span> 0<br />
<strong>for</strong> j <span class="tex-math">\leftarrow</span> 1 to length[A]<br />
<strong>do</strong> C[A[j]] <span class="tex-math">\leftarrow</span> C[A[j]]+1<br />
<strong>for</strong> i <span class="tex-math">\leftarrow</span> 1 to 100<br />
<strong>do</strong> C[i] <span class="tex-math">\leftarrow</span> C[i]+C[i<span class="tex-math">-</span>1]</p>
</div>
</div>
<div class="minipage">
<div class="tabbing">
<p><strong>Query</strong>(C,100,a,b)<br />
<strong>if</strong> (b<span class="tex-math">-</span>1) <span class="tex-math">&lt;</span> a or b <span class="tex-math">&lt;</span> 1 or a <span class="tex-math">&gt;</span> k <strong>then return</strong> 0<br />
<strong>if</strong> a <span class="tex-math">&lt;</span> 0 <strong>then</strong> a <span class="tex-math">\leftarrow</span> 0<br />
<strong>if</strong> (b<span class="tex-math">-</span>1) <span class="tex-math">&gt;</span> k <strong>then</strong> b <span class="tex-math">\leftarrow</span> k+1<br />
<strong>if</strong> a <span class="tex-math">\ne</span> 0 <strong>then return</strong> C[b<span class="tex-math">-</span>1]<span class="tex-math">-</span>C[a<span class="tex-math">-</span>1] and<br />
(C[b<span class="tex-math">-</span>1]<span class="tex-math">-</span>C[a<span class="tex-math">-</span>1])/ C[100]*100<br />
<strong>else return</strong> C[b<span class="tex-math">-</span>1] and C[b<span class="tex-math">-</span>1] / C[100]*100</p>
</div>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知有一个带权的无向图 <span class="tex-math">G</span>，该图表示一个网络，其顶点表示路由器，边表示连接两个路由器的链路（双向），边上的权值表示链路的带宽，图中任意两顶点之间均有路径相通，路径的带宽定义为路径上所有边的最小权值（最小带宽），设 <span class="tex-math">a</span> 和 <span class="tex-math">b</span> 是图 <span class="tex-math">G</span> 上给定的两顶点，请设计算法，求出由 <span class="tex-math">a</span> 至 <span class="tex-math">b</span> 的一条最大带宽路径。</p>
<p><strong>【解答】</strong> a. 算法思想</p>
<p>根据题意，修改 Dijkstra 算法。</p>
<p>带宽：路径上所有边的最小权值（最小带宽）。</p>
<p>要求：求出 a 到 b 的一条最大带宽路径。</p>
<p>b. 伪码</p>
<div class="minipage">
<div class="tabbing">
<p><strong>Modify-Dijkstra</strong>(G, w, a)<br />
Īnitialize(G, a)<br />
S <span class="tex-math">\leftarrow\emptyset</span><br />
Q <span class="tex-math">\leftarrow</span> V[G]<br />
<strong>while</strong> Q <span class="tex-math">\ne\emptyset</span><br />
<strong>do</strong> u <span class="tex-math">\leftarrow</span> Extract-MAX(Q)<br />
S̄ <span class="tex-math">\leftarrow</span> S <span class="tex-math">\cup</span> {u}<br />
<strong>for</strong> each vertex <span class="tex-math">v\in</span> Adj[u]<br />
<strong>do</strong> Relax(u, v, w)</p>
</div>
</div>
<div class="minipage">
<div class="tabbing">
<p><strong>Initialize</strong>(G, a)<br />
<strong>for</strong> each vertex v <span class="tex-math">\in</span> V[G]<br />
<strong>do</strong> d[v] <span class="tex-math">\leftarrow</span> 0<br />
pi[v] <span class="tex-math">\leftarrow</span> Nil<br />
d[a] <span class="tex-math">\leftarrow</span> MAX<br />
<strong>Relax</strong>(u, v, w)<br />
t = min {d[u], w(u, v)}<br />
<strong>if</strong> d[v] <span class="tex-math">&lt;</span> t<br />
then d[v] <span class="tex-math">\leftarrow</span> t<br />
//在优先队列中要加上 increasekey 操作<br />
pi[v] <span class="tex-math">\leftarrow</span> u</p>
</div>
</div>
</dd>
</dl>
</div>
