---
title: "2019 年秋季学期图论期末试卷及参考解答"
---

# 2019 年秋季学期图论期末试卷及参考解答

<div class="exam-links">

[试题](/cs/graph-theory/2019-fall-final) / [答案](/cs/graph-theory/2019-fall-final-answers) / **试题+答案** · [下载 PDF（80 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/graph-theory/pdf/2019-fall-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/graph-theory/latex/2019-fall-final/2019-fall-final.tex)

</div>

## 一

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>给出 <span class="tex-math">K_5-e</span> 与 <span class="tex-math">K_{3,3}-e</span> 的一种平面嵌入，其中 <span class="tex-math">e</span> 为 <span class="tex-math">K_5</span> 或 <span class="tex-math">K_{3,3}</span> 的任意一条边。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>证明：<span class="tex-math">K_5</span> 不是平面图。</p>
<p><strong>【解答】</strong> 利用平面图的性质：若 <span class="tex-math">G</span> 是连通的简单平面图，则有 <span class="tex-math">v-\varepsilon+\phi=2</span>，<span class="tex-math">\varepsilon\le 3v-6</span>，<span class="tex-math">\delta\le 5</span>。</p>
<p><span class="tex-math">K_5</span> 中，<span class="tex-math">10=\varepsilon&gt;3v-6=3\times 5-6=9</span>，矛盾。</p>
<p>拓展：证明 <span class="tex-math">K_{3,3}</span> 不是平面图。 <span class="tex-math tex-display">4\phi\le\sum \deg(f)=2\varepsilon=18\Rightarrow \phi\le 4,
\qquad
2=v-\varepsilon+\phi\le 6-9+4=1,</span> 矛盾。</p>
</dd>
</dl>
</div>

## 二

<div class="exam-body" v-pre>
<p>某公司有 4 个员工 <span class="tex-math">x_1,x_2,x_3,x_4</span>，四份工作 <span class="tex-math">y_1,y_2,y_3,y_4</span>，每个人适合做的工作分别为： <span class="tex-math tex-display">\begin{aligned}
&amp;x_1: y_1,y_2,y_3\\
&amp;x_2: y_1,y_2\\
&amp;x_3: y_3,y_4\\
&amp;x_4: y_3
\end{aligned}</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>请将该问题抽象为二分图；</p>
<p><strong>【解答】</strong> </p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/graph-theory/2019-fall-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>以 <span class="tex-math">M=x_1y_1</span> 为初始匹配求出最佳工作分配方案，给出计算过程。</p>
</dd>
</dl>
</div>

## 三

<div class="exam-body" v-pre>
<p>证明：任意图 <span class="tex-math">G</span> 的顶点着色的色数 <span class="tex-math">\le \Delta(G)+1</span>，其中 <span class="tex-math">\Delta(G)</span> 为 <span class="tex-math">G</span> 的最大度数。</p>
<p><strong>【解答】</strong> 考虑给 <span class="tex-math">G</span> 的任意一个顶点着色时，<span class="tex-math">v</span> 最多有 <span class="tex-math">\Delta(G)</span> 个相邻顶点，至多会使用 <span class="tex-math">\Delta(G)</span> 种颜色，则对 <span class="tex-math">v</span> 使用第 <span class="tex-math">\Delta(G)+1</span> 种颜色可保障不会有同颜色顶点相邻。</p>
</div>

## 四

<div class="exam-body" v-pre>
<p>我们将图 <span class="tex-math">G</span> 中所有顶点的度数按照从大到小的顺序排列，称为图 <span class="tex-math">G</span> 的度数序列。证明：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">6,6,5,4,3,3,2</span> 和 <span class="tex-math">6,6,5,4,3,3,1</span> 都不是简单图的度数序列；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>若 <span class="tex-math">d_1,d_2,\dots,d_n</span> 是简单图的度数序列，则 <span class="tex-math">d_1+d_2+\cdots+d_n</span> 是偶数。</p>
</dd>
</dl>
</div>

## 五

<div class="exam-body" v-pre>
<p>假设 <span class="tex-math">P=v_1v_2\dots v_k</span> 是简单图 <span class="tex-math">G</span> 中的最长轨道，且 <span class="tex-math">\deg(v_1)+\deg(v_k)\ge k</span>。证明：存在 <span class="tex-math">2\le i\le k</span>，使得 <span class="tex-math">v_1v_i</span> 与 <span class="tex-math">v_{i-1}v_k</span> 是简单图 <span class="tex-math">G</span> 的边。</p>
<p><strong>【解答】</strong> 反证法。</p>
<p>由最长轨道可知，<span class="tex-math">v_1</span> 和 <span class="tex-math">v_k</span> 只能和 <span class="tex-math">v_1,\dots,v_k</span> 中的点相连，否则会与最长轨道矛盾。</p>
<p>则 <span class="tex-math">v_1,v_k</span> 会与 <span class="tex-math">v_1,\dots,v_k</span> 中的点至少连了 <span class="tex-math">k</span> 条边。</p>
<p>然后再考虑 <span class="tex-math">(v_1v_2,v_1v_k),(v_1v_3,v_2v_k),\dots,(v_1v_k,v_{k-1}v_k)</span>，这 <span class="tex-math">k-1</span> 个二元组，如果二元组中的两个都包含在这 <span class="tex-math">k</span> 条边里面，矛盾，所以每个二元组中两个里面只能取一个。又由于只有 <span class="tex-math">k-1</span> 个二元组，但要取出 <span class="tex-math">k</span> 条边，所以必定会有一个二元组里面的两条边都取到。</p>
</div>

## 六

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>下图给出了一个网络以及该网络上的一个流函数，请求出一条可增载轨道 <span class="tex-math">P</span>，求出可增载的流量 <span class="tex-math">l(p)</span>，并且更新流函数。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/graph-theory/2019-fall-final-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>任给网络 <span class="tex-math">N</span> 的流函数 <span class="tex-math">f</span>，<span class="tex-math">P</span> 为关于 <span class="tex-math">f</span> 的可增载轨道，定义 <span class="tex-math">N</span> 上新的边权函数 <span class="tex-math">f^*</span> 为： <span class="tex-math tex-display">f^*(e)=\begin{cases}
f(e), &amp; e\text{ 不是 }P\text{ 上的边},\\
f(e)+l(p), &amp; e\text{ 是 }P\text{ 上的正向边},\\
f(e)-l(p), &amp; e\text{ 是 }P\text{ 上的反向边}.
\end{cases}</span> 证明：<span class="tex-math">f^*</span> 为 <span class="tex-math">N</span> 上的流函数。</p>
<p><strong>【解答】</strong> 利用流函数的定义： <span class="tex-math tex-display">\begin{aligned}
&amp;(1)\ \text{任给 } e\in E(D),\ \text{都有 } c(e)\ge f(e)\ge 0;\\
&amp;(2)\ \text{任给 } v\in V(D)-\{s,t\},\ \text{都有 } \sum_{e\in\alpha(v)} f(e)-\sum_{e\in\beta(v)} f(e)=0.
\end{aligned}</span> 利用可增载量的定义： <span class="tex-math tex-display">l(e)=\begin{cases}
c(e)-f(e), &amp; e\text{ 是正向边},\\
f(e), &amp; e\text{ 是反向边},
\end{cases}
\qquad
l(P)=\min_{e\in E(P)} l(e).</span> 证明时，</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>对于流函数定义中的 (1)，对于 <span class="tex-math">e</span>，讨论 <span class="tex-math">e</span> 不在 <span class="tex-math">P</span> 上，<span class="tex-math">e</span> 是 <span class="tex-math">P</span> 上的正向边，<span class="tex-math">e</span> 是 <span class="tex-math">P</span> 上的反向边三种情况；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>对于流函数定义中的 (2)，对于 <span class="tex-math">v</span>，讨论 <span class="tex-math">v</span> 不在 <span class="tex-math">P</span> 上，<span class="tex-math">v</span> 在 <span class="tex-math">P</span> 上。对于 <span class="tex-math">v</span> 在 <span class="tex-math">P</span> 上时，要讨论 <span class="tex-math">P</span> 上与 <span class="tex-math">v</span> 相邻的边 <span class="tex-math">e_1</span> 和 <span class="tex-math">e_2</span>，<span class="tex-math">e_1\in\alpha(v)</span>，<span class="tex-math">e_2\in\beta(v)</span> 是正向边或者反向边共四种情况（情况还是很多的）。</p>
</dd>
</dl>
<p>由于 <span class="tex-math">e_1</span> 和 <span class="tex-math">e_2</span> 都是正向边，<span class="tex-math">e_1\in\alpha(v)</span>，<span class="tex-math">e_2\in\beta(v)</span>，且 <span class="tex-math">\overline{f}(e_1)=f(e_1)+l(P)</span>，<span class="tex-math">\overline{f}(e_2)=f(e_2)+l(P)</span>。对于 <span class="tex-math">\alpha(v)</span> 和 <span class="tex-math">\beta(v)</span> 中其余的边 <span class="tex-math">e</span>，则有 <span class="tex-math">\overline{f}(e)=f(e)</span>。因此 <span class="tex-math tex-display">\begin{aligned}
&amp;\sum_{e\in\alpha(v)}\overline{f}(e)-\sum_{e\in\beta(v)}\overline{f}(e)\\
={}&amp;\Bigl[\sum_{e\in\alpha(v)-\{e_1\}}\overline{f}(e)+\overline{f}(e_1)\Bigr]-\Bigl[\sum_{e\in\beta(v)-\{e_2\}}\overline{f}(e)+\overline{f}(e_2)\Bigr]\\
={}&amp;\Bigl[\sum_{e\in\alpha(v)-\{e_1\}}f(e)+\bigl(f(e_1)+l(P)\bigr)\Bigr]-\Bigl[\sum_{e\in\beta(v)-\{e_2\}}f(e)+\bigl(f(e_2)+l(P)\bigr)\Bigr]\\
={}&amp;\Bigl[\sum_{e\in\alpha(v)}f(e)+l(P)\Bigr]-\Bigl[\sum_{e\in\beta(v)}f(e)+l(P)\Bigr]\\
={}&amp;0.
\end{aligned}</span></p>
</dd>
</dl>
</div>

## 七

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>请将下图随意定向成有向图；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>给出你所定向的有向图的关联矩阵；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>用有向图的关联矩阵求出下图的生成图个数。</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/graph-theory/2019-fall-final-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> 第 3 小问利用如下定理：</p>
<p><strong>定理 10.15.</strong> 设 <span class="tex-math">G</span> 是无环连通无向图，将 <span class="tex-math">G</span> 的每条边任意定向，得到一个有向图 <span class="tex-math">D</span>。则有 <span class="tex-math">G</span> 的生成树个数为 <span class="tex-math tex-display">\tau(G)=\det\bigl(B_f(D)\times B_f^{T}(D)\bigr).</span> <span class="exam-note">（注：原参考解答仅给出所用定理，未给出具体计算。）</span></p>
</div>
