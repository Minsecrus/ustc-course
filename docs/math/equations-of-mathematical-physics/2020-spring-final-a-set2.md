---
title: "2020 年春季学期数学物理方程（A）期末试卷（第二套）"
---

# 2020 年春季学期数学物理方程（A）期末试卷（第二套）

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/pdf/2020-spring-final-a-set2.pdf) · [⬇️ 下载 PDF（54 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/equations-of-mathematical-physics/pdf/2020-spring-final-a-set2.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/latex/2020-spring-final-a-set2/2020-spring-final-a-set2.tex) · [🗂️ 原合集（第 7-8 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/raw/mathphys-equations-a-collection-2015-2021.pdf)

</div>

## 一（14 分）

<div class="exam-body" v-pre>
<p>已知二阶方程 <span class="tex-math tex-display">u_{xx} - 4u_{xy} + 3u_{yy} = 0,</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>判断此方程的类型（答案在“双曲型”，“抛物型”和“椭圆型”中选）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求此二阶方程的通解。</p>
</dd>
</dl>
</div>

## 二（12 分）

<div class="exam-body" v-pre>
<p>求定解问题： <span class="tex-math tex-display">\begin{cases}
\dfrac{\partial^2 u}{\partial x \partial y} = x^2 y, \\[8pt]
u(0, y) = y^2,\ u(x, 0) = \sin 3x
\end{cases}</span></p>
</div>

## 三（16 分）

<div class="exam-body" v-pre>
<p>求以下固有值问题的固有值，固有函数。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\begin{cases}
y'' + \lambda y = 0, \quad (0 &lt; x &lt; 5) \\
y(0) = 0,\ y'(5) = 0.
\end{cases}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\begin{cases}
x^2 y'' + x y' + (\lambda x^2 - 25) y = 0, \quad (0 &lt; x &lt; 1) \\
|y(0)| &lt; +\infty,\ y'(1) = 0.
\end{cases}</span></p>
</dd>
</dl>
</div>

## 四（16 分）

<div class="exam-body" v-pre>
<p>利用分离变量法求解定解问题： <span class="tex-math tex-display">\begin{cases}
u_t = 4 u_{xx}, \quad (t &gt; 0,\ 0 &lt; x &lt; 20) \\
u(t, 0) = u(t, 20) = 0, \\
u(0, x) = \varphi(x).
\end{cases}</span></p>
</div>

## 五（14 分）

<div class="exam-body" v-pre>
<p>求解以下定解问题，其中 <span class="tex-math">(r, \theta, \varphi)</span> 为球坐标。 <span class="tex-math tex-display">\begin{cases}
\Delta_3 u = 0, \quad (r &lt; 3) \\
u|_{r=3} = 3 + \cos^2 \theta.
\end{cases}</span></p>
</div>

## 六（16 分）

<div class="exam-body" v-pre>
<p>求解初值问题： <span class="tex-math tex-display">\begin{cases}
u_t = u_{xx} + 20u, \quad (t &gt; 0,\ -\infty &lt; x &lt; +\infty) \\
u|_{t=0} = \varphi(x),
\end{cases}</span> 并求出 <span class="tex-math">\varphi(x) = \delta(x + 2)</span> 时的具体解。</p>
</div>

## 七（12 分）

<div class="exam-body" v-pre>
<p>求解边值问题： <span class="tex-math tex-display">\begin{cases}
\Delta_2 u = 0, \quad (0 &lt; x &lt; 3,\ y &gt; 0) \\
u|_{y=0} = 0,\ u|_{y \to +\infty}\text{ 有界} \\
u|_{x=0} = \varphi_1(y),\ u|_{x=3} = \varphi_2(y).
\end{cases}</span></p>
</div>

## 参考公式

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>直角坐标系：<span class="tex-math">\Delta_3 u = \dfrac{\partial^2 u}{\partial x^2} + \dfrac{\partial^2 u}{\partial y^2} + \dfrac{\partial^2 u}{\partial z^2}</span>，柱坐标系：<span class="tex-math">\Delta_3 u = \dfrac{1}{r}\dfrac{\partial}{\partial r}\!\left(r\dfrac{\partial u}{\partial r}\right) + \dfrac{1}{r^2}\dfrac{\partial^2 u}{\partial \theta^2} + \dfrac{\partial^2 u}{\partial z^2}</span>，</p>
<p>球坐标系：<span class="tex-math">\Delta_3 u = \dfrac{1}{r^2}\dfrac{\partial}{\partial r}\!\left(r^2\dfrac{\partial u}{\partial r}\right) + \dfrac{1}{r^2\sin\theta}\dfrac{\partial}{\partial \theta}\!\left(\sin\theta\dfrac{\partial u}{\partial \theta}\right) + \dfrac{1}{r^2\sin^2\theta}\dfrac{\partial^2 u}{\partial \varphi^2}</span>。</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>若 <span class="tex-math">\omega</span> 是 <span class="tex-math">J_\nu(\omega a) = 0</span> 的一个正根，则有模平方 <span class="tex-math">N_{\nu 1}^2 = \|J_\nu(\omega x)\|_1^2 = \dfrac{a^2}{2} J_{\nu+1}^2(\omega a)</span>。</p>
<p>若 <span class="tex-math">\omega</span> 是 <span class="tex-math">J'_\nu(\omega a) = 0</span> 的一个正根，则有模平方 <span class="tex-math">N_{\nu 2}^2 = \|J_\nu(\omega x)\|_2^2 = \dfrac{1}{2}\!\left[a^2 - \dfrac{\nu^2}{\omega^2}\right] J_\nu^2(\omega a)</span>。</p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p>勒让德多项式：<span class="tex-math">P_n(x) = \dfrac{1}{2^n n!}\dfrac{\mathrm{d}^n}{\mathrm{d}x^n}(x^2 - 1)^n</span>，<span class="tex-math">n = 0, 1, 2, 3, \dots</span>，</p>
<p>母函数：<span class="tex-math">(1 - 2xt + t^2)^{-\frac{1}{2}} = \displaystyle\sum_{n=0}^{+\infty} P_n(x) t^n</span>，递推公式：<span class="tex-math">P'_{n+1}(x) - P'_{n-1}(x) = (2n + 1) P_n(x)</span>。</p>
</dd>
<dt><span>4)</span></dt>
<dd>
<p><span class="tex-math">\dfrac{1}{\pi}\displaystyle\int_0^{+\infty} \mathrm{e}^{-a^2\lambda^2 t}\cos\lambda x \,\mathrm{d}\lambda = \dfrac{1}{2a\sqrt{\pi t}}\exp\!\left(-\dfrac{x^2}{4a^2 t}\right)</span>。</p>
</dd>
<dt><span>5)</span></dt>
<dd>
<p>由 <span class="tex-math">V</span> 内 Poisson 方程第一边值问题的格林函数 <span class="tex-math">G(M; M_0)</span>，求得 Poisson 方程第一边值问题解 <span class="tex-math">u(M)</span> 的公式是： <span class="tex-math tex-display">u(M) = -\iint_S \varphi(M_0)\frac{\partial G}{\partial \vec{n}}(M; M_0)\,\mathrm{d}S + \iiint_V f(M_0) G(M; M_0)\,\mathrm{d}M_0.</span></p>
</dd>
</dl>
</div>
