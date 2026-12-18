---
title: "2019 年秋季学期微分方程 I 期末试卷"
---

# 2019 年秋季学期微分方程 I 期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/ode-and-pde/2019-fall-final-answers) / [试题+答案](/math/ode-and-pde/2019-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/ode-and-pde/pdf/2019-fall-final.pdf) · [⬇️ 下载 PDF（63 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/ode-and-pde/pdf/2019-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/ode-and-pde/latex/2019-fall-final/2019-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<div class="center">
<p><span>考试日期：2020 年 1 月 14 日授课教师：张永兵</span></p>
</div>
</div>

## 一、简答题（只需结果，每小题 5 分，共 30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>设 <span class="tex-math">\Phi(x) = \Phi(|x|)</span> 为 <span class="tex-math">\mathbb{R}^3 - \{0\}</span> 上的调和函数，并且 <span class="tex-math tex-display">\lim_{r := |x| \to \infty} \Phi(x) = 0, \qquad \int_{\partial B_R(0)} \frac{\partial \Phi}{\partial r}\, dS = -1.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>给出 <span class="tex-math">\Phi(x),\, x \in \mathbb{R}^3 - \{0\}</span> 具体表达式。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">f \in C_0^\infty(\mathbb{R}^3)</span>，给出 <span class="tex-math">\triangle u = f</span> 的一个有界解 <span class="tex-math">u(x)</span>。</p>
</dd>
</dl>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>设 <span class="tex-math">x = (x_1, x_2, x_3) \in \mathbb{R}_+^3,\, \widetilde{x} = (x_1, x_2, -x_3),\, g \in C_0^\infty(\partial \mathbb{R}_+^3)</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>给出 <span class="tex-math">\mathbb{R}_+^3</span> 上拉普拉斯算子的 Green 函数 <span class="tex-math">G(x,y)</span> 以及 <span class="tex-math">\frac{\partial G}{\partial y_3}</span> 的表达式。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>给出 <span class="tex-math">\begin{cases} \triangle u = 0, &amp; \text{in } \mathbb{R}_+^3 \\ u = g, &amp; \text{on } \partial \mathbb{R}_+^3 \end{cases}</span> 的一个解 <span class="tex-math">u(x)</span>。</p>
</dd>
</dl>
</dd>
<dt><span>3、</span></dt>
<dd>
<p>定义 <span class="tex-math">\Phi(x,t) = \frac{1}{(4\pi t)^{\frac{n}{2}}} e^{-\frac{|x|^2}{4t}},\, x \in \mathbb{R}^n,\, t &gt; 0</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>分别计算 <span class="tex-math">\frac{\partial \Phi}{\partial t}</span> 与 <span class="tex-math">\triangle_x \Phi</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>给出初值问题 <span class="tex-math">\begin{cases} u_t - \triangle_x u = 0, &amp; \text{in } \mathbb{R}^n \times (0,\infty) \\ u = g, &amp; \text{on } \mathbb{R}^n \times \{t = 0\} \end{cases}</span> 的一个解 <span class="tex-math">u(x,t)</span>。</p>
</dd>
</dl>
</dd>
</dl>
<h2 class="unnumbered" id="二1510-分">二（<span class="tex-math">15+10</span> 分）</h2>
<p>设 <span class="tex-math">a, b, h, l</span> 为正常数，并且 <span class="tex-math">b &lt; l</span>。</p>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>求如下初边值问题的解 <span class="tex-math">u(t,x)</span> <span class="tex-math tex-display">\begin{cases}
    u_{tt} = a^2 u_{xx}, \quad t &gt; 0,\, 0 &lt; x &lt; l, \\
    u(t,0) = u(t,l) = 0, \\
    u_t(0,x) = 0, \\
    u(0,x) = \begin{cases}
      \dfrac{h}{b}x, &amp; 0 \le x \le b; \\[0.5em]
      \dfrac{h}{l-b}(l - x), &amp; b \le x \le l.
    \end{cases}
  \end{cases}</span></p>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>利用能量方法证明如上初边值问题的解唯一。</p>
</dd>
</dl>
</div>

## 三（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">u \in C^2(U) \cap C(\overline{U})</span>。建立固有值问题，并利用固有值问题的解求解 <span class="tex-math tex-display">\begin{cases}
    \triangle_3 u = 0, &amp; \text{in } U := \{(x,y,z) \in \mathbb{R}^3 \mid x^2 + y^2 + z^2 &lt; 1\}, \\
    u = (1 + z)^2, &amp; \text{on } \partial U.
  \end{cases}</span></p>
</div>

## 四（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">U = \{(x,y) \in \mathbb{R}^2 \mid x^2 + y^2 &lt; 1,\, y &gt; 0\}</span>，<span class="tex-math">u \in C^2(U) \cap C(\overline{U})</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">\begin{cases} \triangle_2 u = u_{xx} + u_{yy} = 0, &amp; \text{in } U \\ u = 0, &amp; \text{on } \partial U \cap \{y = 0\} \end{cases}</span> 的通解。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求解 <span class="tex-math">\begin{cases} \triangle_2 u = u_{xx} + u_{yy} = 0, &amp; \text{in } U \\ u = y(10 - 12y^2), &amp; \text{on } \partial U. \end{cases}</span></p>
</dd>
</dl>
</div>

## 五（20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>设 <span class="tex-math">U \subset \mathbb{R}^n</span> 为有界开集，<span class="tex-math">u \in C^\infty(\overline{U})</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">\triangle u = 0</span>，证明 <span class="tex-math tex-display">\max_{\partial U} |Du|^2 = \max_{\overline{U}} |Du|^2.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">\begin{cases} \triangle u = f, &amp; \text{in } U \\ u = g, &amp; \text{on } \partial U. \end{cases}</span> 证明存在常数 <span class="tex-math">C(U,n) &gt; 0</span> 使得 <span class="tex-math tex-display">\max_{\overline{U}} |u| \le C(U,n)\left(\max_{\overline{U}} |f| + \max_{\partial U} |g|\right).</span></p>
</dd>
</dl>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>设 <span class="tex-math">u : \mathbb{R}^n \to \mathbb{R}</span> 为调和函数。记 <span class="tex-math">\omega_n</span> 为单位球体积。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>利用调和函数平均值公式证明 <span class="tex-math tex-display">\frac{\partial u}{\partial x_i}(x_0) = \frac{1}{\omega_n R^n} \int_{B_R(x_0)} \frac{\partial u}{\partial x_i}(y)\, dy.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">u \ge 0</span>。证明 <span class="tex-math">u</span> 为常值函数。</p>
</dd>
</dl>
</dd>
</dl>
</div>

### 参考公式

<div class="exam-body" v-pre>
<p>极坐标 <span class="tex-math">(r,\theta)</span> 下，<span class="tex-math">\triangle_2 u = u_{rr} + \frac{1}{r} u_r + \frac{1}{r^2} u_{\theta\theta}</span>。</p>
<p>球坐标 <span class="tex-math">(r,\theta,\varphi)</span> 下（其中 <span class="tex-math">(x,y,z) = (r\sin\theta\cos\varphi,\, r\sin\theta\sin\varphi,\, r\cos\theta)</span>）， <span class="tex-math tex-display">\triangle_3 u = \frac{1}{r^2} \frac{\partial}{\partial r}\left(r^2 \frac{\partial u}{\partial r}\right) + \frac{1}{r^2 \sin\theta} \frac{\partial}{\partial \theta}\left(\sin\theta \frac{\partial u}{\partial \theta}\right) + \frac{1}{r^2 \sin^2\theta} \frac{\partial^2 u}{\partial \varphi^2}.</span></p>
<p>Legendre 多项式的 Rodrigues 公式： <span class="tex-math tex-display">P_n(x) = \frac{1}{2^n n!} \frac{d^n}{dx^n}(x^2 - 1)^n, \quad n \ge 0.</span></p>
<p>最大值原理：设 <span class="tex-math">U \subset \mathbb{R}^n</span> 为有界开集，<span class="tex-math">u \in C^2(\overline{U})</span>，<span class="tex-math">\triangle u \ge 0</span> in <span class="tex-math">U</span>，则 <span class="tex-math tex-display">\max_{\overline{U}} u = \max_{\partial U} u.</span></p>
</div>
