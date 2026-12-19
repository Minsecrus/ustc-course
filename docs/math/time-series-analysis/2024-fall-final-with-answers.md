---
title: "2024 年秋季学期时间序列分析期末试卷及参考解答"
---

# 2024 年秋季学期时间序列分析期末试卷及参考解答

<div class="exam-links">

[试题](/math/time-series-analysis/2024-fall-final) / [答案](/math/time-series-analysis/2024-fall-final-answers) / **试题+答案** · [下载 PDF（82 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/time-series-analysis/pdf/2024-fall-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/time-series-analysis/latex/2024-fall-final/2024-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<p><span class="exam-note">（注：原卷仅存参考解答，无独立试题页；各题题干均缺失。）</span></p>
</div>

## 一、填空题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="exam-note">（注：原题干缺失。）</span></p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{\sum_{j=1}^{K} \cos(w_j(t-s))}{K}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="exam-note">（注：原题干缺失。）</span></p>
<p><strong>【解答】</strong> <span class="tex-math">\{b \mid -0.5 &lt; b &lt; 1,\ b \neq 0\}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="exam-note">（注：原题干缺失。）</span></p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{a_0}{1 - a_2}</span>；<span class="tex-math">0</span>；<span class="tex-math">a_2</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="exam-note">（注：原题干缺失。）</span></p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{\sigma^2}{2\pi}|1 - 0.6\mathrm{e}^{\mathrm{i}\lambda}|^2,\ \lambda \in [-\pi, \pi]</span>；<span class="tex-math">\epsilon_t = \sum_{j=0}^{\infty} 0.6^j X_{t-j} - 2.5\mu</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="exam-note">（注：原题干缺失。）</span></p>
<p><strong>【解答】</strong> <span class="tex-math">12</span>；<span class="tex-math">\mathrm{ARIMA}(0,0,1) \times (1,0,0)_{12}</span>；<span class="tex-math">\sigma^2 \dfrac{1 + \theta^2}{1 - \Phi^2}</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><span class="exam-note">（注：原题干缺失。）</span></p>
<p><strong>【解答】</strong> <span class="tex-math">-3.635</span>，<span class="tex-math">4.520</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p><span class="exam-note">（注：原题干缺失。）</span></p>
<p><strong>【解答】</strong> <span class="tex-math">\sigma^2 \dfrac{1 + b^2 + 2ab}{1 - a^2}</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p><span class="exam-note">（注：原题干缺失。）</span></p>
<p><strong>【解答】</strong> 用 <span class="tex-math">\{X_t, t \le n\}</span> 对 <span class="tex-math">X_{n+1}</span> 做线性预测误差非 <span class="tex-math">0</span>；用 <span class="tex-math">\{X_t, t \le n\}</span> 对 <span class="tex-math">X_{n+k}</span> 做线性预测的误差 <span class="tex-math">\sigma_k^2</span> 满足 <span class="tex-math">\lim_{k\to\infty} \sigma_k^2 = \gamma_0</span></p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p><span class="exam-note">（注：原题干缺失。）</span></p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{\sigma^2}{2\pi |1 - 0.9\mathrm{e}^{\mathrm{i}\lambda}|^2},\ \lambda \in [-\pi, \pi]</span>；<span class="tex-math">\dfrac{\sigma^2 (1 + 2\cos\lambda)^2}{18\pi |1 - 0.9\mathrm{e}^{\mathrm{i}\lambda}|^2},\ \lambda \in [-\pi, \pi]</span></p>
</dd>
</dl>
</div>

## 二、计算题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="exam-note">（注：原题干缺失（含 (1)、(2)、(3) 三小问）。）</span></p>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{align*}
X_t &amp;= a_1 X_{t-1} + \epsilon_t \\
&amp;= a_1(a_1 X_{t-2} + \epsilon_{t-1}) + \epsilon_t \\
&amp;= a_1^2 X_{t-2} + a_1 \epsilon_{t-1} + \epsilon_t \\
&amp;= \cdots = \sum_{j=0}^{t-1} a_1^j \epsilon_{t-j} + a_1^t X_0 \\
&amp;= \sum_{j=0}^{t-1} a_1^j \epsilon_{t-j}, \qquad t \ge 1
\end{align*}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{align*}
\mu(t) &amp;= E(X_t) = E\!\left(\sum_{j=0}^{t-1} a_1^j \epsilon_{t-j}\right) = \sum_{j=0}^{t-1} a_1^j E(\epsilon_{t-j}) = 0 \\
\gamma(t,s) &amp;= \operatorname{Cov}\!\left(\sum_{j=0}^{t-1} a_1^j \epsilon_{t-j},\, \sum_{l=0}^{s-1} a_1^l \epsilon_{s-l}\right) \\
&amp;= \sum_{j=0}^{t-1} \sum_{l=0}^{s-1} a_1^{j+l} \operatorname{Cov}(\epsilon_{t-j}, \epsilon_{s-l}) \\
&amp;= \sigma^2 \sum_{j=0}^{s \wedge t - 1} a_1^{2j + |t-s|}
\end{align*}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>由 (2) 可以看出，<span class="tex-math">\{X_t, t = 1, 2, \cdots\}</span> 的自协方差函数不仅与 <span class="tex-math">|t-s|</span> 有关，还与 <span class="tex-math">s \wedge t</span> 有关，所以不平稳。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="exam-note">（注：原题干缺失（含 (1)、(2)、(3) 三小问）。）</span></p>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\epsilon_t \mid \epsilon_{t-1}, h_{t-1} = v_t\sqrt{0.02 + 0.03\epsilon_{t-1}^2 + 0.024 h_{t-1}}</span>。因为 <span class="tex-math">v_t \sim N(0,1)</span> 且正态分布做线性变换仍然为正态分布，所以 <span class="tex-math tex-display">\epsilon_t \mid \epsilon_{t-1}, h_{t-1} \sim N\bigl(0,\, 0.02 + 0.03\epsilon_{t-1}^2 + 0.024 h_{t-1}\bigr)</span> <span class="tex-math tex-display">\begin{align*}
&amp;\quad E(Y_t \mid X_t = 0.1,\, \epsilon_{t-1} = 0.6,\, h_{t-1} = 0.2) \\
&amp;= 0.1 + 0.03 \times 0.1 + E(\epsilon_t \mid \epsilon_{t-1}, h_{t-1}) \\
&amp;= 0.1 + 0.003 + 0 = 0.103
\end{align*}</span> <span class="exam-note">（注：原解答第 (1)、(2) 问条件均写作 <span class="tex-math">X_t = 0.1</span>，而第 (3) 问写作 <span class="tex-math">0.1 + 0.03 X_{t-1}</span>，无原题干可供核对。）</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{align*}
&amp;\quad \operatorname{Var}(Y_t \mid X_t = 0.1,\, \epsilon_{t-1} = 0.6,\, h_{t-1} = 0.2) \\
&amp;= \operatorname{Var}(\epsilon_t \mid \epsilon_{t-1}, h_{t-1}) \\
&amp;= 0.02 + 0.03 \times 0.6^2 + 0.024 \times 0.2 = 0.0356
\end{align*}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>是正态分布。因为给定 <span class="tex-math">X_t, h_{t-1}, \epsilon_{t-1}</span> 下，<span class="tex-math">\epsilon_t</span> 服从正态分布，所以加上常数 <span class="tex-math">0.1 + 0.03 X_{t-1}</span> 是线性变换，仍然服从正态分布。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="exam-note">（注：原题干缺失（含 (1)、(2)、(3)、(4) 四小问）。）</span></p>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{align*}
\gamma(s) &amp;= E[X_{t+s} X_t] \\
&amp;= E\bigl[(A\cos(\omega(t+s)) + B\sin(\omega(t+s)))(A\cos\omega t + B\sin\omega t)\bigr] \\
&amp;= \sigma^2 \cos\omega s
\end{align*}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{align*}
a &amp;= \frac{1}{\gamma_0}\gamma_1 = \cos\omega \\
L(X_{n+1} \mid X_n) &amp;= \cos\omega X_n \\
\sigma_1^2 &amp;= E\bigl[(X_{n+1} - \cos\omega X_n) X_{n+1}\bigr] \\
&amp;= \gamma_0 - \cos\omega \gamma_1 \\
&amp;= \sigma^2 \sin^2(\omega)
\end{align*}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{align*}
\begin{pmatrix} a_1 \\ a_2 \end{pmatrix}
&amp;= \begin{pmatrix} 1 &amp; \cos\omega \\ \cos\omega &amp; 1 \end{pmatrix}^{-1} \begin{pmatrix} \cos\omega \\ \cos 2\omega \end{pmatrix} \\
&amp;= \frac{1}{\sin^2\omega} \begin{pmatrix} 1 &amp; -\cos\omega \\ \cos\omega &amp; 1 \end{pmatrix} \begin{pmatrix} \cos\omega \\ \cos 2\omega \end{pmatrix}
= \begin{pmatrix} 2\cos\omega \\ -1 \end{pmatrix}
\end{align*}</span> <span class="exam-errata">（勘误：原文伴随矩阵左下角元素漏负号，应为 <span class="tex-math">-\cos\omega</span>（最终结果 <span class="tex-math">(2\cos\omega, -1)^{\mathsf{T}}</span> 正确）。）</span> <span class="tex-math tex-display">\begin{align*}
L(X_{n+1} \mid X_n, X_{n-1}) &amp;= 2\cos\omega X_n - X_{n-1} \\
\sigma_2^2 &amp;= E\bigl[(X_{n+1} - 2\cos\omega X_n + X_{n-1}) X_{n+1}\bigr] \\
&amp;= \gamma_0 - 2\cos\omega \gamma_1 + \gamma_2 \\
&amp;= 0
\end{align*}</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>因为 <span class="tex-math">\sigma_2^2 = 0</span> 所以 <span class="tex-math">L(X_{n+1} \mid X_n, X_{n-1}, \ldots, X_{n-p+1}) = L(X_{n+1} \mid X_n, X_{n-1})</span>，<span class="tex-math">\sigma_p^2 = \sigma_2^2 = 0</span>；<span class="tex-math">p \ge 2</span>。</p>
<p>我们也可以直接证明。注意到当 <span class="tex-math">n \ge 3</span> 时 <span class="tex-math tex-display">\begin{align*}
\sigma^{-2n}\det(\Gamma_n)
&amp;= \det\begin{pmatrix}
\cos(\omega - \omega) &amp; \cos(\omega - 2\omega) &amp; \cdots &amp; \cos(\omega - n\omega) \\
\cos(2\omega - \omega) &amp; \cos(2\omega - 2\omega) &amp; \cdots &amp; \cos(2\omega - n\omega) \\
\vdots &amp; \vdots &amp; \ddots &amp; \vdots \\
\cos(n\omega - \omega) &amp; \cos(n\omega - 2\omega) &amp; \cdots &amp; \cos(n\omega - n\omega)
\end{pmatrix} \\
&amp;= \det\begin{pmatrix}
\cos(\omega)\cos(\omega) &amp; \cos(\omega - 2\omega) &amp; \cdots &amp; \cos(\omega - n\omega) \\
\cos(2\omega)\cos(\omega) &amp; \cos(2\omega - 2\omega) &amp; \cdots &amp; \cos(2\omega - n\omega) \\
\vdots &amp; \vdots &amp; \ddots &amp; \vdots \\
\cos(n\omega)\cos(\omega) &amp; \cos(n\omega - 2\omega) &amp; \cdots &amp; \cos(n\omega - n\omega)
\end{pmatrix} \\
&amp;\quad + \det\begin{pmatrix}
\sin(\omega)\sin(\omega) &amp; \cos(\omega - 2\omega) &amp; \cdots &amp; \cos(\omega - n\omega) \\
\sin(2\omega)\sin(\omega) &amp; \cos(2\omega - 2\omega) &amp; \cdots &amp; \cos(2\omega - n\omega) \\
\vdots &amp; \vdots &amp; \ddots &amp; \vdots \\
\sin(n\omega)\sin(\omega) &amp; \cos(n\omega - 2\omega) &amp; \cdots &amp; \cos(n\omega - n\omega)
\end{pmatrix} \\
&amp;= \det(\cos(\omega))\begin{pmatrix}
\cos(\omega) &amp; \cos(\omega - 2\omega) &amp; \cdots &amp; \cos(\omega - n\omega) \\
\cos(2\omega) &amp; \cos(2\omega - 2\omega) &amp; \cdots &amp; \cos(2\omega - n\omega) \\
\vdots &amp; \vdots &amp; \ddots &amp; \vdots \\
\cos(n\omega) &amp; \cos(n\omega - 2\omega) &amp; \cdots &amp; \cos(n\omega - n\omega)
\end{pmatrix} \\
&amp;\quad + \det(\sin(\omega))\begin{pmatrix}
\sin(\omega) &amp; \cos(\omega - 2\omega) &amp; \cdots &amp; \cos(\omega - n\omega) \\
\sin(2\omega) &amp; \cos(2\omega - 2\omega) &amp; \cdots &amp; \cos(2\omega - n\omega) \\
\vdots &amp; \vdots &amp; \ddots &amp; \vdots \\
\sin(n\omega) &amp; \cos(n\omega - 2\omega) &amp; \cdots &amp; \cos(n\omega - n\omega)
\end{pmatrix} \\
&amp;= \det(\cos(\omega))\begin{pmatrix}
\cos(\omega) &amp; -\sin(\omega)\sin(2\omega) &amp; \cdots &amp; -\sin(\omega)\sin(n\omega) \\
\cos(2\omega) &amp; -\sin(2\omega)\sin(2\omega) &amp; \cdots &amp; -\sin(2\omega)\sin(n\omega) \\
\vdots &amp; \vdots &amp; \ddots &amp; \vdots \\
\cos(n\omega) &amp; -\sin(n\omega)\sin(2\omega) &amp; \cdots &amp; -\sin(n\omega)\sin(n\omega)
\end{pmatrix} \\
&amp;\quad + \det(\sin(\omega))\begin{pmatrix}
\sin(\omega) &amp; \cos(\omega)\cos(2\omega) &amp; \cdots &amp; \cos(\omega)\cos(n\omega) \\
\sin(2\omega) &amp; \cos(2\omega)\cos(2\omega) &amp; \cdots &amp; \cos(2\omega)\cos(n\omega) \\
\vdots &amp; \vdots &amp; \ddots &amp; \vdots \\
\sin(n\omega) &amp; \cos(n\omega)\cos(2\omega) &amp; \cdots &amp; \cos(n\omega)\cos(n\omega)
\end{pmatrix}
\end{align*}</span> <span class="exam-errata">（勘误：原文后两步将 <span class="tex-math">\cos(\omega)\det(\cdots)</span> 与 <span class="tex-math">\sin(\omega)\det(\cdots)</span> 误写为 <span class="tex-math">\det(\cos(\omega))(\cdots)</span> 与 <span class="tex-math">\det(\sin(\omega))(\cdots)</span>；且最后一步第一项矩阵第 <span class="tex-math">2,\ldots,n</span> 列由 <span class="tex-math">\cos(j\omega - k\omega) - \cos(j\omega)\cos(k\omega) = +\sin(j\omega)\sin(k\omega)</span> 得，原文多出负号（不影响列线性相关及行列式为零的结论）。）</span></p>
<p>注意到上面两个矩阵均列线性相关，故行列式都为零。</p>
<p>所以 <span class="tex-math">\det(\Gamma_n) = 0</span>，<span class="tex-math">n \ge 3</span>。故 <span class="tex-math">(X_n, X_{n-1}, \ldots, X_{n-p+1})</span> 线性相关，<span class="tex-math">L(X_{n+1} \mid X_n, X_{n-1}, \ldots, X_{n-p+1}) = L(X_{n+1} \mid X_n, X_{n-1}, \ldots, X_{n-p+2}) = \cdots = L(X_{n+1} \mid X_n, X_{n-1})</span>。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="exam-note">（注：原题干缺失（含 (1)、(2) 两小问）。）</span></p>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math tex-display">\hat{X}_t(l) = 0.8\hat{X}_t(l-1) - 0.16\hat{X}_t(l-2)</span> 故有 <span class="tex-math">\hat{X}_t(l) - 0.4\hat{X}_t(l-1) = 0.4\bigl[\hat{X}_t(l-1) - 0.4\hat{X}_t(l-2)\bigr]</span>。</p>
<p>计算可得 <span class="tex-math">\hat{X}_t(l) = 0.4^l\bigl[(l+1)X_t - 0.4 l X_{t-1}\bigr]</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{align*}
E\bigl[e_t(l)^2\bigr] &amp;= E\bigl[e_t(l)(X_{t+l})\bigr] \\
&amp;= \gamma_0 - 0.4^l(l+1)\gamma_l + 0.4^{l+1} l \gamma_{l+1}.
\end{align*}</span> 也可以直接展开： <span class="tex-math tex-display">\begin{align*}
E\bigl[e_t(l)^2\bigr] &amp;= E\bigl(X_{t+l} - \hat{X}_t(l)\bigr)^2 \\
&amp;= E\bigl(X_{t+l} - (l+1)0.4^l X_t + l\, 0.4^{l+1} X_{t-1}\bigr)^2 \\
&amp;= \bigl(1 + (l+1)^2 0.4^{2l} + l^2 0.4^{2l+2}\bigr)\gamma_0 + 2l\, 0.4^{l+1}\gamma_{l+1} \\
&amp;\quad - 2(l+1)0.4^l \gamma_l - 2l(l+1)0.4^{2l+1}\gamma_1.
\end{align*}</span> 两式值实际上是相同的。</p>
</dd>
</dl>
</dd>
</dl>
</div>
