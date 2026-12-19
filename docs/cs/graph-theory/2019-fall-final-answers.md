---
title: "2019 年秋季学期图论期末试卷参考解答"
---

# 2019 年秋季学期图论期末试卷参考解答

<div class="exam-links">

[试题](/cs/graph-theory/2019-fall-final) / **答案** / [试题+答案](/cs/graph-theory/2019-fall-final-with-answers) · [下载 PDF（62 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/graph-theory/pdf/2019-fall-final-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/graph-theory/latex/2019-fall-final/2019-fall-final.tex)

</div>

## 一

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>利用平面图的性质：若 <span class="tex-math">G</span> 是连通的简单平面图，则有 <span class="tex-math">v-\varepsilon+\phi=2</span>，<span class="tex-math">\varepsilon\le 3v-6</span>，<span class="tex-math">\delta\le 5</span>。</p>
<p><span class="tex-math">K_5</span> 中，<span class="tex-math">10=\varepsilon&gt;3v-6=3\times 5-6=9</span>，矛盾。</p>
<p>拓展：证明 <span class="tex-math">K_{3,3}</span> 不是平面图。 <span class="tex-math tex-display">4\phi\le\sum \deg(f)=2\varepsilon=18\Rightarrow \phi\le 4,
\qquad
2=v-\varepsilon+\phi\le 6-9+4=1,</span> 矛盾。</p>
</dd>
</dl>
</div>

## 二

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/graph-theory/2019-fall-final-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
</dd>
</dl>
</div>

## 三

<div class="exam-body" v-pre>
<p>考虑给 <span class="tex-math">G</span> 的任意一个顶点着色时，<span class="tex-math">v</span> 最多有 <span class="tex-math">\Delta(G)</span> 个相邻顶点，至多会使用 <span class="tex-math">\Delta(G)</span> 种颜色，则对 <span class="tex-math">v</span> 使用第 <span class="tex-math">\Delta(G)+1</span> 种颜色可保障不会有同颜色顶点相邻。</p>
</div>

## 四

## 五

<div class="exam-body" v-pre>
<p>反证法。</p>
<p>由最长轨道可知，<span class="tex-math">v_1</span> 和 <span class="tex-math">v_k</span> 只能和 <span class="tex-math">v_1,\dots,v_k</span> 中的点相连，否则会与最长轨道矛盾。</p>
<p>则 <span class="tex-math">v_1,v_k</span> 会与 <span class="tex-math">v_1,\dots,v_k</span> 中的点至少连了 <span class="tex-math">k</span> 条边。</p>
<p>然后再考虑 <span class="tex-math">(v_1v_2,v_1v_k),(v_1v_3,v_2v_k),\dots,(v_1v_k,v_{k-1}v_k)</span>，这 <span class="tex-math">k-1</span> 个二元组，如果二元组中的两个都包含在这 <span class="tex-math">k</span> 条边里面，矛盾，所以每个二元组中两个里面只能取一个。又由于只有 <span class="tex-math">k-1</span> 个二元组，但要取出 <span class="tex-math">k</span> 条边，所以必定会有一个二元组里面的两条边都取到。</p>
</div>

## 六

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>利用流函数的定义： <span class="tex-math tex-display">\begin{aligned}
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
<p>第 3 小问利用如下定理：</p>
<p><strong>定理 10.15.</strong> 设 <span class="tex-math">G</span> 是无环连通无向图，将 <span class="tex-math">G</span> 的每条边任意定向，得到一个有向图 <span class="tex-math">D</span>。则有 <span class="tex-math">G</span> 的生成树个数为 <span class="tex-math tex-display">\tau(G)=\det\bigl(B_f(D)\times B_f^{T}(D)\bigr).</span> <span class="exam-note">（注：原参考解答仅给出所用定理，未给出具体计算。）</span></p>
</div>
