---
title: "2026 年秋季学期数学分析 A3 期中试卷（回忆版）"
---

# 2026 年秋季学期数学分析 A3 期中试卷（回忆版）

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-a3/2026-fall-midterm-answers) / [试题+答案](/math/mathematical-analysis-a3/2026-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/pdf/2026-fall-midterm.pdf) · [⬇️ 下载 PDF（55 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a3/pdf/2026-fall-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/latex/2026-fall-midterm/2026-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/raw/2026-fall-midterm.pdf)

</div>

## T1正项级数与相邻项几何平均数

<div class="exam-body" v-pre>
<p>设数列 <span class="tex-math">\{a_n\}</span> 满足 <span class="tex-math">a_n&gt;0</span>（<span class="tex-math">n\ge 1</span>），且正项级数 <span class="tex-math">\sum_{n=1}^{\infty}a_n</span> 收敛。证明级数 <span class="tex-math tex-display">\sum_{n=1}^{\infty}\sqrt{a_na_{n+1}}</span> 也收敛。并说明反向命题不成立，即 <span class="tex-math">\sum\sqrt{a_na_{n+1}}</span> 收敛不能推出 <span class="tex-math">\sum a_n</span> 收敛。</p>
</div>

## T2交错级数的敛散性

<div class="exam-body" v-pre>
<p>对参数 <span class="tex-math">\alpha&gt;0</span>，讨论级数 <span class="tex-math tex-display">\sum_{n=1}^{\infty}(-1)^n\bigl(\sqrt[n]{n}-1\bigr)^{\alpha}</span> 的敛散性，并判断它何时绝对收敛、何时条件收敛。</p>
</div>

## T3反正切复合函数的幂级数展开

<div class="exam-body" v-pre>
<p>设 <span class="tex-math tex-display">f(x)=\arctan\frac{2x}{1-x^2},\qquad -1&lt;x&lt;1,</span> 其中 <span class="tex-math">\arctan</span> 取主值。求 <span class="tex-math">f(x)</span> 在 <span class="tex-math">x=0</span> 处的麦克劳林展开。</p>
</div>

## T4幂级数的收敛区间与和函数

<div class="exam-body" v-pre>
<p>求幂级数 <span class="tex-math tex-display">\sum_{n=1}^{\infty}\frac{(-1)^n}{n(2n-1)}x^{2n}</span> 的收敛区间，并求其和函数。</p>
</div>

## T5非一致收敛级数的逐项积分

<div class="exam-body" v-pre>
<p>对 <span class="tex-math">0&lt;x&lt;1</span>，定义 <span class="tex-math tex-display">S_1(x)=\sum_{n=1}^{\infty}x^{2n}\ln x.</span></p>
<p>（1）证明该级数在 <span class="tex-math">(0,1)</span> 上逐点收敛但不一致收敛；</p>
<p>（2）计算广义积分 <span class="tex-math tex-display">\int_0^1 S_1(x)\,dx,</span> 并通过计算各项的原函数、证明所得函数项级数一致收敛，说明逐项积分的合法性。</p>
</div>

## T6函数列的一致有界性与连续函数复合

<div class="exam-body" v-pre>
<p>设函数列 <span class="tex-math">\{f_n\}</span> 中每个 <span class="tex-math">f_n</span> 都在紧区间 <span class="tex-math">[-a,a]</span> 上连续，并且 <span class="tex-math tex-display">f_n\longrightarrow f</span> 在 <span class="tex-math">[-a,a]</span> 上一致收敛。</p>
<p>（1）证明函数列 <span class="tex-math">\{f_n\}</span> 一致有界，即存在常数 <span class="tex-math">M&gt;0</span>，使得对任意 <span class="tex-math">n\ge 1</span> 及 <span class="tex-math">x\in[-a,a]</span>，均有 <span class="tex-math tex-display">|f_n(x)|\le M.</span></p>
<p>（2）设 <span class="tex-math">g</span> 在包含所有 <span class="tex-math">f_n(x)</span> 和 <span class="tex-math">f(x)</span> 取值的某个闭有界区间 <span class="tex-math">[-M,M]</span> 上连续。证明 <span class="tex-math tex-display">g(f_n(x))\longrightarrow g(f(x))</span> 在 <span class="tex-math">[-a,a]</span> 上一致收敛。</p>
</div>

## T7递增数列有界性与级数收敛的等价关系

<div class="exam-body" v-pre>
<p>设数列 <span class="tex-math">\{a_n\}</span> 严格递增且 <span class="tex-math">a_1&gt;1</span>。证明 <span class="tex-math tex-display">\{a_n\}\text{ 有界}\quad\Longleftrightarrow\quad\sum_{n=1}^{\infty}\frac{a_{n+1}-a_n}{a_n\ln a_{n+1}}\text{ 收敛}.</span></p>
</div>
