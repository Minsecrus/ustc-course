---
pageClass: material-page
title: "数理方程 · 补充题合集"
---

# 数理方程 · 补充题合集

<div class="exam-links">

[全部资料](/materials/) · [数学物理方程（A/B）](/math/equations-of-mathematical-physics/) · [下载 PDF（72 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/math-review/pdf/math-physics-supplement.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/math-review/math-physics-supplement.tex)

</div>

> **专题练习**　10 道补充题，涉及方程分类、特征线、分离变量、格林函数、热传导与波动方程。 节选自杨光灿烂整理的《数理方程历年真题汇总》2020 年版第 37–38 页，完整重排 10 题。

<div class="exam-body" v-pre>
<p><span class="exam-note">（注：节选自杨光灿烂整理的《数理方程历年真题汇总》2020 年版第 37–38 页，完整重排 10 题。）</span></p>
</div>

## 一、模型与方程分类

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>若电报方程 <span class="tex-math tex-display">u_{xx}=CLu_{tt}+(CR+LG)u_t+GRu,\qquad C,L,R,G\ \text{为常数},</span> 有形如 <span class="tex-math">u(x,t)=A(t)f(x-at)</span> 的解（称为阻尼波），其中 <span class="tex-math">f</span> 是任意函数，试求此时 <span class="tex-math">C,L,R,G</span> 之间应满足的关系。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>半径为 <span class="tex-math">a</span> 的半圆形平板表面绝热，圆周边界保持常温 <span class="tex-math">u_0</span>，直径边界保持常温 <span class="tex-math">u_1</span>。求平板处于稳恒状态（即与时间无关的状态）时的温度分布。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>考虑方程 <span class="tex-math">x^2u_{xx}-y^2u_{yy}=0</span>。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>讨论该方程在实平面 <span class="tex-math">\mathbb{R}^2</span> 上所属的类型。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>在右半平面 <span class="tex-math">\{(x,y)\mid x&gt;0,\ -\infty&lt;y&lt;+\infty\}</span> 上将方程化为标准形式。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>在区域 <span class="tex-math">M=\{(x,y)\mid 1&lt;x&lt;\mathrm{e},\ -\infty&lt;y&lt;+\infty\}</span> 上给定边界条件 <span class="tex-math">u(1,y)=u(\mathrm{e},y)=0</span>，写出由此构成的定解问题。考虑应用分离变量法所得的 Sturm–Liouville 问题，找出所有固有值及固有函数。</p>
</dd>
</dl>
<p><span class="exam-note">（注：在 <span class="tex-math">y=0</span> 处方程退化，换元时需单独考虑。）</span></p>
</dd>
</dl>
</div>

## 二、初边值问题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>4.</span></dt>
<dd>
<p>分别在 (a) <span class="tex-math">f(t,x)=0</span>，(b) <span class="tex-math">f(t,x)=1</span>，(c) <span class="tex-math">f(t,x)=t^2x</span> 时，求解 <span class="tex-math tex-display">\begin{cases}
u_t-4u_x+f(t,x)u=0,&amp;t&gt;0,\ -\infty&lt;x&lt;+\infty,\\
u|_{t=0}=x^2+\ln x.
\end{cases}</span> <span class="exam-note">（注：初值中的实对数只在 <span class="tex-math">x&gt;0</span> 有定义。沿特征线回溯需满足 <span class="tex-math">x+4t&gt;0</span>。）</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>求解圆柱内的定解问题 <span class="tex-math tex-display">\begin{cases}
\Delta_3u=0,&amp; r&lt;1,\ 0&lt;z&lt;1,\\
u|_{r=0}\ \text{有界},\quad u_r|_{r=1}=0,\\
u|_{z=0}=0,\quad u|_{z=1}=3J_0(ar)+5J_0(br).
\end{cases}</span> 其中 <span class="tex-math">r=\sqrt{x^2+y^2}</span>，<span class="tex-math">0&lt;a&lt;b</span>，且 <span class="tex-math">J_0'(a)=J_0'(b)</span>。 <span class="exam-note">（注：原题仅给出两导数相等。若要直接将这两项各自作为满足侧壁条件的本征函数，还须两导数均为零。）</span></p>
</dd>
</dl>
</div>

## 三、热方程与格林函数

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>6.</span></dt>
<dd>
<p>求解定解问题 <span class="tex-math tex-display">\begin{cases}
u_t=u_{xx}+3u+a^2u_{yy},\\
u|_{t=0}=\varphi(x,y),
\end{cases}</span> 并求出 <span class="tex-math">a=0</span>，<span class="tex-math">\varphi(x,y)=\delta(x)</span> 时的解。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>已知区域 <span class="tex-math">V=\{(x,y,z)\mid x&gt;0,\ x^2+y^2+z^2&lt;1\}</span>，求其 Green 函数。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>求解定解问题 <span class="tex-math tex-display">\begin{cases}
\Delta_2u=0,\\
u|_{r=1}=0,\quad u|_{r=\mathrm{e}}=0,\\
u|_{\theta=0}=0,\quad u|_{\theta=\pi/3}=r.
\end{cases}</span></p>
</dd>
</dl>
</div>

## 四、波动方程

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>9.</span></dt>
<dd>
<p>求解定解问题 <span class="tex-math tex-display">\begin{cases}
u_{tt}=u_{xx}+2u_x+\delta(t-1,x-2),&amp;0&lt;x&lt;3,\ t&gt;0,\\
u(t,0)=0,\quad u(t,3)=0,\\
u(0,x)=1,\quad u_t(0,x)=0.
\end{cases}</span> <span class="exam-note">（注：第 8、9 题的边界数据或初边值在角点处不相容。使用级数解时注意区分区间内部与端点。）</span></p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>考察定解问题 <span class="tex-math tex-display">\begin{cases}
u_{tt}=4u_{xx}+f(t,x),&amp;0&lt;x&lt;\pi,\ t&gt;0,\\
u|_{x=0}=0,\quad u|_{x=\pi}=0,&amp;t&gt;0,\\
u|_{t=0}=\phi(x),\quad u_t|_{t=0}=\psi(x),&amp;0&lt;x&lt;\pi.
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>当 <span class="tex-math">f(t,x)=0</span> 时，求此定解问题的解 <span class="tex-math">u_1</span>。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>当 <span class="tex-math">f(t,x)=\sin 2x\sin\omega t</span>（其中 <span class="tex-math">\omega\ne4</span>），<span class="tex-math">\phi(x)=0</span>，<span class="tex-math">\psi(x)=0</span> 时，求此定解问题的解 <span class="tex-math">u_2</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>
