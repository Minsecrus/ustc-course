---
title: "2015 年高等概率论期末试卷"
---

# 2015 年高等概率论期末试卷

<div class="exam-links">

[下载 PDF（66 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/advanced-probability/pdf/2015-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/advanced-probability/latex/2015-final/2015-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">Z(\omega)</span> 是概率空间 <span class="tex-math">(\Omega, \mathcal{F}, \mathbb{P})</span> 下的一个随机变量，且 <span class="tex-math">Z &gt; 0</span>，<span class="tex-math">\text{a.e.}</span> 以及 <span class="tex-math">\mathbb{E}[Z] = 1</span>。对任意 <span class="tex-math">A \in \mathcal{F}</span>，定义如下集函数： <span class="tex-math tex-display">\mathbb{Q}(A) = \mathbb{E}[Z \mathbf{1}_A].</span> 试回答以下问题：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 <span class="tex-math">\mathbb{Q}</span> 是定义在 <span class="tex-math">(\Omega, \mathcal{F})</span> 上的一个概率测度。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明 <span class="tex-math">\mathbb{Q} \sim \mathbb{P}</span>，即证明 <span class="tex-math">\mathbb{P} \ll \mathbb{Q}</span> 以及 <span class="tex-math">\mathbb{Q} \ll \mathbb{P}</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">N(\omega)</span> 为 <span class="tex-math">(\Omega, \mathcal{F}, \mathbb{P})</span> 上的一个服从参数为 <span class="tex-math">\lambda &gt; 0</span> 的 Poisson 分布的随机变量，设 <span class="tex-math">b &gt; -1</span>，计算数学期望：<span class="tex-math">\mathbb{E}\bigl[(1 + b)^N\bigr]</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>试建立一个 <span class="tex-math">(\Omega, \mathcal{F})</span> 上的概率测度 <span class="tex-math">\mathbb{Q}</span> 满足如下的性质：</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">\mathbb{Q} \sim \mathbb{P}</span>；</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>在概率空间 <span class="tex-math">(\Omega, \mathcal{F}, \mathbb{Q})</span> 下，<span class="tex-math">N(\omega)</span> 仍为一个服从 Poisson 分布的随机变量，且 <span class="tex-math tex-display">\int_{\Omega} N(\omega)\, d\mathbb{Q}(\omega) = (1 + b)\lambda,</span> 其中 <span class="tex-math">b &gt; -1</span>。</p>
</dd>
</dl>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">X = \{X_t;\; t \ge 0\}</span> 是概率空间 <span class="tex-math">(\Omega, \mathcal{F}, \mathbb{P})</span> 下一个具有连续样本轨道的连续时间非负随机过程且初始值 <span class="tex-math">X_0 = x_0 &gt; 0</span>。设 <span class="tex-math">a \in (0, +\infty)</span>，定义随机变量： <span class="tex-math tex-display">\tau_a(\omega) = \inf \{t \in [0, T];\; X_t(\omega) = a\}, \qquad \omega \in \Omega,</span> 其中记 <span class="tex-math">\inf \emptyset = +\infty</span>。已知随机过程 <span class="tex-math">\{M_{t \wedge \tau_a};\; t \ge 0\}</span> 是一个 <span class="tex-math">\{\mathcal{F}_t^X;\; t \ge 0\}</span>-鞅，其中 <span class="tex-math">\mathcal{F}_t^X = \sigma(X_s;\; s \in [0, t])</span>，这里 <span class="tex-math">t \wedge \tau_a = \min\{t, \tau_a\}</span>，以及 <span class="tex-math tex-display">M_t = f(t, X_t) - f(0, x_0) - \int_0^t \left( \frac{\partial f(s, X_s)}{\partial s} + \mu \frac{\partial f(s, X_s)}{\partial x} + \frac{\sigma^2}{2} \frac{\partial^2 f(s, X_s)}{\partial x^2} \right) ds, \quad t \in [0, T],</span> 其中 <span class="tex-math">f(t, x) \in C^{1,2}([0, \infty) \times [0, \infty))</span> 是任意的且满足 <span class="tex-math">\left.\dfrac{\partial f(t, x)}{\partial x}\right|_{x=0} = 0</span>。如果 <span class="tex-math">x_0 &lt; a</span>，计算数学期望 <span class="tex-math">\mathbb{E}\bigl[e^{-\lambda \tau_a}\bigr]</span>，其中 <span class="tex-math">\lambda &gt; 0, \mu \in \mathbb{R}, \sigma &gt; 0</span> 是已知常数。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">X \in L^2(\Omega, \mathcal{F}, \mathbb{P})</span> 以及一列单增 <span class="tex-math">\sigma</span>-代数 <span class="tex-math">\mathcal{G}_n \subset \mathcal{F}</span>，<span class="tex-math">n = 1, 2, \dots</span>。定义 <span class="tex-math">Y_n = \mathbb{E}[X \mid \mathcal{G}_n]</span>，<span class="tex-math">n = 1, 2, \dots</span>。试回答以下问题：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明对任意 <span class="tex-math">m, n = 1, 2, \dots</span>，<span class="tex-math">\mathbb{E}[Y_{n+m} \mid \mathcal{G}_n] = Y_n</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明随机变量列 <span class="tex-math">\{Y_n;\; n = 1, 2, \dots\}</span> 是一致可积的。如果 <span class="tex-math">X</span> 仅仅是可积的（即 <span class="tex-math">X \in L^1(\Omega, \mathcal{F}, \mathbb{P})</span>），判别 <span class="tex-math">\{Y_n;\; n = 1, 2, \dots\}</span> 是否还是一致可积的？如果是，请给出证明。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>定义条件方差 <span class="tex-math">\operatorname{CVar}_n(X) = \mathbb{E}[(X - Y_n)^2 \mid \mathcal{G}_n]</span>，<span class="tex-math">n = 1, 2, \dots</span>。求证：</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>对每一个 <span class="tex-math">n = 1, 2, \dots</span>，随机变量 <span class="tex-math">X</span> 的方差： <span class="tex-math tex-display">\operatorname{Var}(X) = \mathbb{E}\bigl[\operatorname{CVar}_n(X)\bigr] + \operatorname{Var}(Y_n).</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><span class="tex-math">n \to \operatorname{Var}(X) - \operatorname{Var}(Y_n)</span> 是一个单减数列。</p>
</dd>
</dl>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>证明如下的结论：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">X, Y</span> 是定义在概率空间 <span class="tex-math">(\Omega, \mathcal{F}, \mathbb{P})</span> 上取实值的随机变量以及 <span class="tex-math">F_X(\cdot), F_Y(\cdot)</span> 分别表示它们的分布函数，用 <span class="tex-math">\mathcal{P}_X, \mathcal{P}_Y</span> 分别表示它们的分布，即对任意 <span class="tex-math">B \in \mathcal{B}_{\mathbb{R}}</span>，<span class="tex-math">\mathcal{P}_X(B) = \mathbb{P}(X \in B)</span> 和 <span class="tex-math">\mathcal{P}_Y(B) = \mathbb{P}(Y \in B)</span>，则 <span class="tex-math tex-display">F_X(x) = F_Y(x), \quad \forall x \in \mathbb{R} \implies \mathcal{P}_X = \mathcal{P}_Y, \quad \text{on } \mathcal{B}_{\mathbb{R}}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">(\Omega, \mathcal{F}, \mathbb{P})</span> 为一概率空间，且 <span class="tex-math">\mathcal{A}_1, \mathcal{A}_2, \mathcal{A}_3</span> 是包含在事件域 <span class="tex-math">\mathcal{F}</span> 中相互独立的 <span class="tex-math">\pi</span>-类，则 <span class="tex-math">\sigma(\mathcal{A}_1), \sigma(\mathcal{A}_2), \sigma(\mathcal{A}_3)</span> 为包含在事件域 <span class="tex-math">\mathcal{F}</span> 中相互独立的 <span class="tex-math">\sigma</span>-代数。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">X, X_n, Y_n</span>，<span class="tex-math">n = 1, 2, \dots</span> 为概率空间 <span class="tex-math">(\Omega, \mathcal{F}, \mathbb{P})</span> 上取实值的一列随机变量，<span class="tex-math">c \in \mathbb{R}</span> 表示一常数，<span class="tex-math">\mu_n(B) = \mathbb{P}(X_n \in B)</span> 其中 <span class="tex-math">B \in \mathcal{B}_{\mathbb{R}}</span>。证明如下的结论：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>如果 <span class="tex-math">\sup_{n \ge 1} \mathbb{E}[|X_n|] &lt; +\infty</span>，则 <span class="tex-math">\{\mu_n : n \ge 1\}</span> 是一致胎紧的。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>如果 <span class="tex-math">|X_n - Y_n| \xrightarrow{\mathbb{P}} 0</span> 且 <span class="tex-math">X_n \xrightarrow{d} X</span>，则 <span class="tex-math">Y_n \xrightarrow{d} X</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>如果 <span class="tex-math">X_n \xrightarrow{d} X</span> 及 <span class="tex-math">Y_n \xrightarrow{d} c</span>，则 <span class="tex-math">(X_n, Y_n) \xrightarrow{d} (X, c)</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>
