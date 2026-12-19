---
title: "2025 年秋季学期偏微分方程期末试卷"
---

# 2025 年秋季学期偏微分方程期末试卷

<div class="exam-links">

**试题** / [答案](/math/ode-and-pde/2025-fall-final-pde-answers) / [试题+答案](/math/ode-and-pde/2025-fall-final-pde-with-answers) · [下载 PDF（68 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/ode-and-pde/pdf/2025-fall-final-pde.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/ode-and-pde/latex/2025-fall-final-pde/2025-fall-final-pde.tex)

</div>

## 试题 1（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\Omega = \mathbb{R}^2 \times (0, +\infty)</span>，<span class="tex-math">g \in C(\partial\Omega)</span> 是给定的有界函数，用格林函数方法求如下方程的<u>有界解</u>。 <span class="tex-math tex-display">\Delta u = 0\ (\bm{x} \in \Omega), \qquad u = g\ (\bm{x} \in \partial\Omega).</span></p>
</div>

## 试题 2（20 分）

<div class="exam-body" v-pre>
<p>考虑热方程的初值问题 <span class="tex-math">\partial_t u - \Delta u = 0\ (t &gt; 0,\ \bm{x} \in \mathbb{R}^d)</span>，<span class="tex-math">u(0, \bm{x}) = \varphi(\bm{x}) \in \mathcal{S}(\mathbb{R}^d)\ (\bm{x} \in \mathbb{R}^d)</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（15 分）用傅立叶变换方法求出<u>有界解</u> <span class="tex-math">u(t, \bm{x})</span> 的表达式。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（5 分）证明：存在常数 <span class="tex-math">C &gt; 0</span>，使得对任意 <span class="tex-math">t &gt; 0,\ \bm{x} \in \mathbb{R}^d</span> 成立 <span class="tex-math">|u(t, \bm{x}) - \varphi(\bm{x})| \leqslant C\sqrt{t}</span>。</p>
</dd>
</dl>
</div>

## 试题 3-1（20 分）

<div class="exam-body" v-pre>
<p>用分离变量法求解方程，其中 <span class="tex-math">\omega &gt; 0</span> 是常数。 <span class="tex-math tex-display">\begin{cases}
u_{tt} - u_{xx} = 2\sin 2x\cos x\cos(\omega t) &amp; t &gt; 0,\ x \in (0, \pi), \\
u(t, 0) = u(t, \pi) = 0 &amp; t \geqslant 0, \\
u(0, x) = u_t(0, x) = 0 &amp; x \in [0, \pi].
\end{cases}</span></p>
</div>

## 试题 3-2（20 分）

<div class="exam-body" v-pre>
<p>用分离变量法求解方程 <span class="tex-math tex-display">\begin{cases}
u_{tt} - u_{xx} = 0 &amp; t &gt; 0,\ x \in (0, \pi), \\
u(t, 0) = 2t,\ u(t, \pi) = 0 &amp; t \geqslant 0, \\
u(0, x) = 0,\ u_t(0, x) = 1 + \cos x &amp; x \in [0, \pi].
\end{cases}</span></p>
</div>

## 试题 4-1（20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">u(t, x)</span> 满足如下热方程，初值 <span class="tex-math">\varphi \in C([0, \pi])</span> 分段可微且满足相容性条件 <span class="tex-math">\varphi(0) = \varphi(\pi) = 0</span>。 <span class="tex-math tex-display">u_t - u_{xx} = 0\ (t &gt; 0,\ x \in (0, \pi)), \qquad u(t, 0) = u(t, \pi) = 0\ (t \geqslant 0), \qquad u(0, x) = \varphi(x)\ (x \in [0, \pi]).</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（15 分）若 <span class="tex-math">\varphi(x) = \begin{cases} x &amp; x \in [0, \frac{\pi}{2}] \\ \pi - x &amp; x \in [\frac{\pi}{2}, \pi] \end{cases}</span>，证明：对任意 <span class="tex-math">t \geqslant 0</span> 有 <span class="tex-math">\mathrm{e}^{-t} \leqslant \max\limits_{x \in [0, \pi]} u(t, x) \leqslant \frac{\pi}{2}\mathrm{e}^{-t}</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（5 分）若已知存在常数 <span class="tex-math">C &gt; 0,\ a &gt; 1</span> 使得 <span class="tex-math">\max\limits_{x \in [0, \pi]} |u(t, x)| \leqslant C\mathrm{e}^{-at}</span> 对任意 <span class="tex-math">t \geqslant 0</span> 成立，则初值 <span class="tex-math">\varphi(x)</span> 在开区间 <span class="tex-math">(0, \pi)</span> 内是否一定有零点？证明你的结论。</p>
</dd>
</dl>
</div>

## 试题 4-2（20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">B_1 \subset \mathbb{R}^3</span> 是单位开球，记 <span class="tex-math">\Omega := \mathbb{R}^3 \setminus \overline{B_1}</span>。已知 <span class="tex-math">u \in C^2(\Omega) \cap C(\overline{\Omega})</span> 是如下定解问题的解 <span class="tex-math tex-display">-\Delta u + c(\bm{x})u = 0\ (\bm{x} \in \Omega), \qquad u = g(\bm{x})\ (\bm{x} \in \partial\Omega), \qquad \lim_{|\bm{x}| \to \infty} u(\bm{x}) = 1.</span> 其中 <span class="tex-math">c(\bm{x}) \geqslant 0</span> 且在 <span class="tex-math">\overline{\Omega}</span> 上局部有界（即在 <span class="tex-math">\overline{\Omega}</span> 的任一紧子集上都有界）。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（15 分）证明：<span class="tex-math">\sup\limits_{\bm{x} \in \Omega} |u(\bm{x})| \leqslant \max\bigl\{1,\, \max\limits_{\bm{x} \in \partial\Omega} |g(\bm{x})|\bigr\}</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（5 分）若 <span class="tex-math">c = 0,\ g = 0</span>，如上方程是否<u>必有解</u>？若有，请构造一个例子；否则请证明不存在。</p>
</dd>
</dl>
</div>

## 试题 5（15 分）

<div class="exam-body" v-pre>
<p>设常数 <span class="tex-math">a &gt; 0</span>，函数 <span class="tex-math">u(t, x)</span> 是如下有限区间 <span class="tex-math">(0, 1)</span> 上的粘性 Burgers 方程的古典解。 <span class="tex-math tex-display">u_t - a u_{xx} + u u_x = 0\ (t &gt; 0,\ x \in (0, 1)), \qquad u(t, 0) = u(t, 1) = 0\ (t \geqslant 0), \qquad u(0, x) = \varphi(x)\ (x \in [0, 1]).</span> 其中初值 <span class="tex-math">\varphi(x) \in C^2([0, 1])</span> 满足相容性条件 <span class="tex-math">\varphi(0) = \varphi(1) = \varphi''(0) = \varphi''(1) = 0</span>。<u>用能量法</u>证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（6 分）若 <span class="tex-math">\varphi(x) = 0</span>，则方程的解 <span class="tex-math">u(t, x) = 0</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（9 分）该方程满足 <span class="tex-math">\max\limits_{t \geqslant 0,\, x \in [0, 1]} |u_x(t, x)| \leqslant 2026</span> 的解 <span class="tex-math">u(t, x)</span> 是唯一的。</p>
</dd>
</dl>
</div>

## 试题 6（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">u \in C^2(\mathbb{R}^3)</span> 是方程 <span class="tex-math">-\Delta u + u = 0\ (\bm{x} \in \mathbb{R}^3)</span> 的<u>有界解</u>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（6 分）若 <span class="tex-math">u</span> 是径向函数，即 <span class="tex-math">u(\bm{x})</span> 的取值仅依赖 <span class="tex-math">r := |\bm{x}|</span>。证明：<span class="tex-math">u</span> 必为零。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（9 分）若去掉 (1) 中“<span class="tex-math">u</span> 是径向函数”的假设，证明：<span class="tex-math">u</span> 仍然必为零。</p>
</dd>
</dl>
<p>提示：证明 (2) 可考虑用 <span class="tex-math">u</span> 在点 <span class="tex-math">\bm{x}</span> 处的球面平均替代 <span class="tex-math">u(\bm{x})</span> 本身。本题亦有多种其它解法不依赖该提示，若用其它方法直接给出 (2) 的正确证明，则仍然可得 15 分。请注意，题设条件不足以使得定义 Fourier 变换的积分式收敛，本题<u>不允许</u>使用缓增分布的 Fourier 变换及其性质证明结论。</p>
</div>

## 试题 7（15 分，附加题）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">d \geqslant 2</span>，函数 <span class="tex-math">u \in C^{\infty}(\mathbb{R}^d)</span> 是方程 <span class="tex-math">\Delta^2 u = 0\ (\bm{x} \in \mathbb{R}^d)</span> 的<u>非负解</u>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（6 分）证明：<span class="tex-math">\Delta u \geqslant 0</span> 在 <span class="tex-math">\mathbb{R}^d</span> 恒成立。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（9 分）证明：<span class="tex-math">u</span> 是次数不超过 <span class="tex-math">2</span> 的多项式。</p>
</dd>
</dl>
<p>提示：回忆平均值原理和梯度估计是怎么证明的，对后者如何利用某些量的非负性？</p>
</div>
