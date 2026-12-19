---
title: "2021 年春季学期复分析（H）期中试卷（回忆版）"
---

# 2021 年春季学期复分析（H）期中试卷（回忆版）

<div class="exam-links">

[下载 PDF（56 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/complex-analysis/pdf/2021-spring-midterm-h.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/complex-analysis/latex/2021-spring-midterm-h/2021-spring-midterm-h.tex)

</div>

## 一、计算题（20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>求 <span class="tex-math">\operatorname{Log}\dfrac{z - 1}{z - 2}</span> 各单值分支 <span class="tex-math">|z| &gt; 2</span> 中的 Laurent 展开</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>计算 <span class="tex-math tex-display">\int_{|z|=\frac{3}{2}} \frac{z^{10}}{(z^5 + 1)^2(z + 2)}\,\mathrm{d}z</span></p>
</dd>
</dl>
</div>

## 二、（10 分）

<div class="exam-body" v-pre>
<p>是否存在 <span class="tex-math">\mathbb{D}</span> 上的调和函数，但它不是全纯函数的实部？请详细说明理由。</p>
</div>

## 三、（10 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>叙述四个点 <span class="tex-math">z_1, z_2, z_3, z_4</span> 交比的定义</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>利用分式线性变换将广义圆周映为广义圆周证明：四个点 <span class="tex-math">z_1, z_2, z_3, z_4</span> 共圆当且仅当 <span class="tex-math tex-display">\operatorname{Im}(z_1, z_2, z_3, z_4) = 0</span></p>
</dd>
</dl>
</div>

## 四、（10 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>设 <span class="tex-math">F(z) = \sqrt[3]{z^2(1 - z)},\ D = \mathbb{C}\setminus [0, 1]</span>。<span class="tex-math">\gamma</span> 是 <span class="tex-math">D</span> 内任一简单闭曲线，证明 <span class="tex-math">\Delta_\gamma F(z) = 0</span>，因此 <span class="tex-math">F</span> 可以在 <span class="tex-math">D</span> 内取出全纯的单值分支。（要有详细计算，不得直接套用课上相关结论）</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>设 <span class="tex-math">f(z)</span> 是 <span class="tex-math">F(z)</span> 在 <span class="tex-math">(0, 1)</span> 上方极限为正值的单值分支，计算 <span class="tex-math">f(-2),\ f'(-2)</span>。</p>
</dd>
</dl>
</div>

## 五、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f \in H(B(0, 1))</span>，<span class="tex-math">f(0) = 0</span>，<span class="tex-math">f(B(0, 1)) \subset B(0, 1)</span>。证明：若存在 <span class="tex-math">z_1, z_2 \in B(0, 1)</span>，使得 <span class="tex-math">z_1 \neq z_2,\ |z_1| = |z_2|,\ f(z_1) = f(z_2)</span>，则 <span class="tex-math tex-display">|f(z_1)| = |f(z_2)| \le |z_1|^2 \le |z_2|^2</span></p>
</div>

## 六、（15 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>叙述有界区域上全纯函数的最大模原理；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{H}</span> 为上半平面，<span class="tex-math">f</span> 在 <span class="tex-math">\mathbb{H}</span> 上全纯，且在 <span class="tex-math">\partial \mathbb{H}</span> 上有界连续。若 <span class="tex-math">\sup_{z \in \partial \mathbb{H}} |f(z)| \le 1</span>，利用有界区域上全纯函数的最大模原理证明： <span class="tex-math tex-display">\sup_{z \in \mathbb{H}} |f(z)| \le 1</span></p>
</dd>
</dl>
</div>

## 七、（15 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>设 <span class="tex-math">\gamma</span> 为简单闭曲线，<span class="tex-math">f, g</span> 在 <span class="tex-math">\gamma</span> 上连续，在 <span class="tex-math">\gamma</span> 内全纯，且 <span class="tex-math">f</span> 在 <span class="tex-math">\gamma</span> 上无零点。设 <span class="tex-math">f</span> 在 <span class="tex-math">\gamma</span> 内全部零点为 <span class="tex-math">z_1, z_2, \ldots, z_n</span>，其中没有相同的，且相应零点的重数为 <span class="tex-math">k_1, k_2, \ldots, k_n</span>。证明： <span class="tex-math tex-display">\frac{1}{2\pi i}\int_\gamma g(z)\frac{f'(z)}{f(z)}\,\mathrm{d}z = k_1 g(z_1) + k_2 g(z_2) + \cdots + k_n g(z_n)</span></p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>设 <span class="tex-math">D = \{z \mid |z - a| &lt; R\}</span>，<span class="tex-math">f</span> 在包含 <span class="tex-math">D</span> 的区域 <span class="tex-math">U</span> 上全纯单叶。设 <span class="tex-math">\Omega = f(D)</span>，<span class="tex-math">f</span> 在 <span class="tex-math">\Omega</span> 上的反函数为 <span class="tex-math">f^{-1}(w)</span>。证明： <span class="tex-math tex-display">f^{-1}(w) = \frac{1}{2\pi i}\int_{|z-a|=R} \frac{z f'(z)}{f(z) - w}\,\mathrm{d}z,\quad \forall w \in \Omega</span></p>
</dd>
</dl>
<p>（题目为回忆版，叙述和条件可能会有出入）</p>
</div>
