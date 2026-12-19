---
title: "2019 年秋季学期图论期末试卷"
---

# 2019 年秋季学期图论期末试卷

<div class="exam-links">

**试题** / [答案](/cs/graph-theory/2019-fall-final-answers) / [试题+答案](/cs/graph-theory/2019-fall-final-with-answers) · [下载 PDF（53 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/graph-theory/pdf/2019-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/graph-theory/latex/2019-fall-final/2019-fall-final.tex)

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
</div>

## 六

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>下图给出了一个网络以及该网络上的一个流函数，请求出一条可增载轨道 <span class="tex-math">P</span>，求出可增载的流量 <span class="tex-math">l(p)</span>，并且更新流函数。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/graph-theory/2019-fall-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>任给网络 <span class="tex-math">N</span> 的流函数 <span class="tex-math">f</span>，<span class="tex-math">P</span> 为关于 <span class="tex-math">f</span> 的可增载轨道，定义 <span class="tex-math">N</span> 上新的边权函数 <span class="tex-math">f^*</span> 为： <span class="tex-math tex-display">f^*(e)=\begin{cases}
f(e), &amp; e\text{ 不是 }P\text{ 上的边},\\
f(e)+l(p), &amp; e\text{ 是 }P\text{ 上的正向边},\\
f(e)-l(p), &amp; e\text{ 是 }P\text{ 上的反向边}.
\end{cases}</span> 证明：<span class="tex-math">f^*</span> 为 <span class="tex-math">N</span> 上的流函数。</p>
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
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/graph-theory/2019-fall-final-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
</div>
