---
title: "2023 年微分方程概论期末试卷（回忆版）"
---

# 2023 年微分方程概论期末试卷（回忆版）

<div class="exam-links">

**试题** / [答案](/math/intro-differential-equations/2023-final-answers) / [试题+答案](/math/intro-differential-equations/2023-final-with-answers) · [下载 PDF（60 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/intro-differential-equations/pdf/2023-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/intro-differential-equations/latex/2023-final/2023-final.tex)

</div>

## 一、

<div class="exam-body" v-pre>
<p>Peano 存在定理 <span class="tex-math">+\,\varepsilon-\delta</span> 语言叙述解对初值的连续依赖性。<span class="exam-recall-note">（回忆版注：原回忆版仅记录考点概要，无完整题干）</span></p>
</div>

## 二、

<div class="exam-body" v-pre>
<p>计算。<span class="exam-recall-note">（回忆版注：原回忆版仅记录题型，无具体题目）</span></p>
</div>

## 三、

<div class="exam-body" v-pre>
<p>三阶矩阵常系数微分方程组的初值问题。<span class="exam-recall-note">（回忆版注：原回忆版仅记录考点概要，无完整题干）</span></p>
</div>

## 四、

<div class="exam-body" v-pre>
<p><span class="tex-math tex-display">\frac{\mathrm{d}^2\varphi}{\mathrm{d}t^2} + \frac{\mu}{m}\frac{\mathrm{d}\varphi}{\mathrm{d}t} + \frac{g}{l}\sin\varphi = 0</span> 其中 <span class="tex-math">l</span> 为绳长，<span class="tex-math">m</span> 为质量，<span class="tex-math">g</span> 为重力加速度，<span class="tex-math">\mu</span> 为阻力系数。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p><span class="tex-math">\mu = 0</span> 时画出方程的相图；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p><span class="tex-math">\mu \ge 0</span> 时讨论方程零解的稳定性。</p>
</dd>
</dl>
</div>

## 五、

<div class="exam-body" v-pre>
<p><span class="tex-math tex-display">\begin{cases}
    \dfrac{\mathrm{d}x}{\mathrm{d}t} = x(2y - 1), \\[8pt]
    \dfrac{\mathrm{d}y}{\mathrm{d}t} = y(3 - 4x),
  \end{cases}</span> 且 <span class="tex-math">\varphi(t) = \begin{pmatrix} x(t) \\ y(t) \end{pmatrix}</span> 为方程周期为 <span class="tex-math">\omega</span> 的解，求证： <span class="tex-math tex-display">\int_0^\omega \frac{\varphi(t)}{\omega}\,\mathrm{d}t = \begin{pmatrix} \dfrac{3}{4} \\[6pt] \dfrac{1}{2} \end{pmatrix}.</span></p>
</div>

## 六、

<div class="exam-body" v-pre>
<p>考虑非齐次线性方程组 <span class="tex-math tex-display">x' = Ax + F(x)</span> <span class="tex-math">F</span> 连续且 <span class="tex-math">\displaystyle\int_{x_0}^{+\infty} \|F(x)\|\,\mathrm{d}x</span> 有界<span class="exam-errata">（勘误：自变量应为 <span class="tex-math">t</span>，即 <span class="tex-math">x' = Ax + F(t)</span> 且 <span class="tex-math">\int_{t_0}^{+\infty} \|F(t)\|\,\mathrm{d}t</span> 收敛（有界）；且需说明 <span class="tex-math">A</span> 为常矩阵或补充相应条件）</span>，设其有基本解组 <span class="tex-math">\Phi(t)</span>。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>求证：若 <span class="tex-math">\|\Phi(t)\|</span> 有界，则任意解在 <span class="tex-math">[0,+\infty]</span><span class="exam-errata">（勘误：应为 <span class="tex-math">[t_0, +\infty)</span>，无穷端为开括号）</span> 有界；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>求证：若 <span class="tex-math">\lim\limits_{t\to+\infty} \|\Phi(t)\| = 0</span>，则任意解趋于 <span class="tex-math">0</span>。</p>
</dd>
</dl>
</div>
