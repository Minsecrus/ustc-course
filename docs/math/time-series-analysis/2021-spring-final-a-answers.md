---
title: "2021 年春季学期时间序列分析期末试卷（A 卷）参考解答"
---

# 2021 年春季学期时间序列分析期末试卷（A 卷）参考解答

<div class="exam-links">

[试题](/math/time-series-analysis/2021-spring-final-a) / **答案** / [试题+答案](/math/time-series-analysis/2021-spring-final-a-with-answers) · [下载 PDF（105 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/time-series-analysis/pdf/2021-spring-final-a-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/time-series-analysis/latex/2021-spring-final-a/2021-spring-final-a.tex)

</div>

## 一、填空选择题（共 32 分；每题只有 1 空的每空 3 分，有两空的每空 2 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\rho_1 = 0.8</span>，<span class="tex-math">\rho_k = \dfrac{0.6k + 1}{2^k}</span>（原参考答案印刷作 <span class="tex-math">\dfrac{0.8k + 1}{k^2}</span>，卷面手写划去并订正为“<span class="tex-math">\rho_{k-1} - 0.25\rho_{k-2} = \dfrac{0.6k + 1}{2^k}</span>”）。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">\mathrm{ARIMA}(0, 1, 1)</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>A</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">\dfrac{2}{1 + 3^{-p}}</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><span class="tex-math">\dfrac{\min\{t, s\}}{\sqrt{ts}}</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{cases}
    \sigma^2(1 + b_1^2 + \dots + b_{l-1}^2), &amp; l \le q, \\
    \sigma^2(1 + b_1^2 + \dots + b_q^2), &amp; l &gt; q.
  \end{cases}</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p><span class="tex-math">\dfrac{7}{32}</span></p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p><span class="tex-math">236.3</span>，<span class="tex-math">285.95</span></p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p><span class="tex-math">-1 &lt; \theta_2 &lt; 0</span></p>
</dd>
</dl>
</div>

## 二、（20 分）

<div class="exam-body" v-pre>
<p>（1）<span class="tex-math">A(z) = 1 - 0.8z + 0.64z^2</span>，<span class="tex-math">a_1 = 0.8</span>，<span class="tex-math">a_2 = -0.64</span>，则 <span class="tex-math">|a_2| &lt; 1</span>，<span class="tex-math">a_2 \pm a_1 &lt; 1</span>，该模型平稳。</p>
<p>令 <span class="tex-math">e_t = \varepsilon_t - 0.4\varepsilon_{t-1}</span>，则 <span class="tex-math">X_t = aX_{t-1} - a^2 X_{t-2} + e_t</span>，其中 <span class="tex-math">a = 0.8</span>。设 <span class="tex-math">X_t = \sum_{j=0}^{\infty} \psi_j^* e_{t-j}</span>，则有 <span class="tex-math tex-display">\begin{align*}
  \psi_0^* &amp;= 1, \\
  \psi_j^* &amp;= a\psi_{t-1}^* - a^2\psi_{t-2}^* \\
           &amp;= \begin{cases}
             (-1)^n a^j, &amp; j = 3n, \\
             (-1)^n a^j, &amp; j = 3n + 1, \\
             0, &amp; i = 3n + 2.
           \end{cases}
\end{align*}</span> <span class="exam-errata">（勘误：下标 <span class="tex-math">t-1, t-2</span> 及条件 <span class="tex-math">i = 3n + 2</span> 应为 <span class="tex-math">j-1, j-2</span> 与 <span class="tex-math">j = 3n + 2</span>）</span>从而 <span class="tex-math tex-display">\begin{align*}
  X_t &amp;= \sum_{n=0}^{\infty} (-1)^n a^{3n} e_{t-3n} + \sum_{n=0}^{\infty} (-1)^n a^{3n+1} e_{t-3n-1} \\
      &amp;= \sum_{n=0}^{\infty} (-1)^n a^{3n}(\varepsilon_{t-3n} - 0.4\varepsilon_{t-3n-1}) + \sum_{n=0}^{\infty} (-1)^n a^{3n+1}(\varepsilon_{t-3n-1} - 0.4\varepsilon_{t-3n-2}) \\
      &amp;= \sum_{n=0}^{\infty} (-1)^n 0.8^{3n}\varepsilon_{t-3n} + 0.4\sum_{n=0}^{\infty} (-1)^n 0.8^{3n}\varepsilon_{t-3n-1} - 0.4\sum_{n=0}^{\infty} (-1)^n 0.8^{3n+1}\varepsilon_{t-3n-2}.
\end{align*}</span> 即设传递形式为 <span class="tex-math">X_t = \sum_{j=0}^{\infty} \psi_j \varepsilon_{t-j}</span>，有： <span class="tex-math tex-display">\psi_j = \begin{cases}
    (-1)^n 0.8^j, &amp; j = 3n, \\
    0.4(-1)^n 0.8^j, &amp; j = 3n + 1, \\
    0.4(-1)^n 0.8^{j+1}, &amp; j = 3n + 2.
  \end{cases}</span> <span class="exam-errata">（勘误：按上式展开结果，<span class="tex-math">j = 3n + 1</span> 项系数为 <span class="tex-math">0.4(-1)^n 0.8^{j-1}</span>，<span class="tex-math">j = 3n + 2</span> 项系数为 <span class="tex-math">-0.4(-1)^n 0.8^{j-1}</span>）</span></p>
<p><strong>另解：</strong>由前文中 Wold 系数的递推式，考虑对应线性差分方程的特征多项式 <span class="tex-math tex-display">\lambda^2 - 0.8\lambda + 0.64 = 0.</span> 其根为 <span class="tex-math tex-display">\lambda_1 = 0.4 - 0.4\sqrt{3}\mathrm{i}, \quad \lambda_2 = 0.4 + 0.4\sqrt{3}\mathrm{i}.</span> 则该差分方程的通解为 <span class="tex-math">\psi_j = c_1\lambda_1^j + c_2\lambda_2^j</span>。由 <span class="tex-math">\psi_0 = 1</span>，<span class="tex-math">\psi_1 = 0.4</span>，解得 <span class="tex-math">c_1 = c_2 = 0.5</span>，故 <span class="tex-math">\psi_j = \dfrac{0.4^j}{2}\bigl[(1 - \sqrt{3}\mathrm{i})^j + (1 + \sqrt{3}\mathrm{i})^j\bigr]</span>。</p>
<p>（2）由于 <span class="tex-math">\varepsilon_t = \dfrac{A(L)}{B(L)}X_t = X_t - 0.4X_{t-1} + 0.48\sum_{j=2}^{\infty} 0.4^j X_{t-j}</span><span class="exam-errata">（勘误：应为 <span class="tex-math">0.48\sum_{j=0}^{\infty} 0.4^j X_{t-2-j}</span>）</span>，则 <span class="tex-math">X_{t+l}</span> 的最佳线性预测为： <span class="tex-math tex-display">\begin{align*}
  L(X_{t+l} \mid X_t, \dots)
  &amp;= \sum_{j=0}^{l} \psi_j \hat{\varepsilon}_{t+l-j} \\
  &amp;= \sum_{j=0}^{l} \psi_j\left(X_{t-j} - 0.4X_{t-1-j} + 3\sum_{k=2}^{\infty} 0.4^k X_{t-j-k}\right)
\end{align*}</span> 从而 <span class="tex-math">X_{t+l} - L(X_{t+l} \mid X_t, \dots) = \sum_{j=0}^{l} \psi_j \varepsilon_{t+l-j}</span>。故 <span class="tex-math">X_{t+l}</span> 的 <span class="tex-math">95\%</span> 置信区间为 <span class="tex-math tex-display">\left[L(X_{t+l} \mid X_t, \dots) - 1.96\sigma\sqrt{\sum_{j=0}^{l} \psi_j^2},\; L(X_{t+l} \mid X_t, \dots) + 1.96\sigma\sqrt{\sum_{j=0}^{l} \psi_j^2}\right].</span> <span class="exam-errata">（勘误：求和上标 <span class="tex-math">l</span> 应为 <span class="tex-math">l-1</span>，预测未来项应为 <span class="tex-math">\sum_{j=0}^{l-1}\psi_j\varepsilon_{t+l-j}</span> 及 <span class="tex-math">\sum_{j=0}^{l-1}\psi_j^2</span>）</span></p>
<p>（3）<span class="tex-math">X_t</span> 的谱密度为 <span class="tex-math tex-display">\begin{align*}
  f(\lambda) &amp;= \frac{\sigma^2}{2\pi}\frac{|1 - 0.4\mathrm{e}^{-\mathrm{i}\lambda}|^2}{|1 - 0.8\mathrm{e}^{-\mathrm{i}\lambda} + 0.64\mathrm{e}^{-2\mathrm{i}\lambda}|^2} \\
             &amp;= \frac{\sigma^2}{2\pi}\frac{1.16 - 0.8\cos\lambda}{3.0496 + 1.28\cos 2\lambda + 0.512\cos\lambda}.
\end{align*}</span> <span class="exam-errata">（勘误：分母化简应为 <span class="tex-math">2.0496 + 1.28\cos 2\lambda - 2.624\cos\lambda</span>）</span></p>
</div>

## 三、（18 分）

<div class="exam-body" v-pre>
<p>（1）移项后有 <span class="tex-math">\hat{X}_t(l) = a\hat{X}_t(l) - \dfrac{a^2}{4}\hat{X}_t(l-1)</span><span class="exam-errata">（勘误：应为 <span class="tex-math">\hat{X}_t(l) = a\hat{X}_t(l-1) - \dfrac{a^2}{4}\hat{X}_t(l-2)</span>）</span>。易知 <span class="tex-math">\hat{X}_t(l) - \dfrac{a}{2}\hat{X}_t(l-1)</span> 是一个公比 <span class="tex-math">q = \dfrac{a}{2}</span> 的等比数列。计算整理后可得 <span class="tex-math tex-display">\hat{X}_t(l) = \left(\frac{a}{2}\right)^l\left((l + 1)X_t - \frac{la}{2}X_{t-1}\right).</span></p>
<p>（2） <span class="tex-math tex-display">\begin{align*}
  E[e_t(l)^2] &amp;= E\bigl(X_{t+l} - \hat{X}_t(l)\bigr)^2 \\
              &amp;= E\left(X_{t+l} - (l+1)\left(\frac{a}{2}\right)^l X_t + l\left(\frac{a}{2}\right)^{l+1} X_{t-1}\right)^2 \\
              &amp;= \left(1 + (l+1)^2\left(\frac{a}{2}\right)^{2l} + l^2\left(\frac{a}{2}\right)^{2l+2}\right)\gamma_0 + 2l\left(\frac{a}{2}\right)^{l+1}\gamma_{l+1} \\
              &amp;\quad - 2(l+1)\left(\frac{a}{2}\right)^l \gamma_l - 2l(l+1)\left(\frac{a}{2}\right)^{2l+1}\gamma_1.
\end{align*}</span></p>
<p>（3）由于 <span class="tex-math">|a| &lt; 2</span>， <span class="tex-math tex-display">\lim_{l \to \infty} E[e_t(l)^2] = \gamma_0.</span></p>
</div>

## 四、（15 分）

<div class="exam-body" v-pre>
<p>（1）证明是线性平稳序列。</p>
<p>不妨先假设 <span class="tex-math">m &gt; n</span>，当 <span class="tex-math">m, n \to \infty</span> 时则有 <span class="tex-math tex-display">\begin{align*}
  \|Y_m - Y_n\|_2^2
  &amp;= \left\|\sum_{n &lt; j \le m} h_j X_{t-j}\right\|_2^2
   = \sum_{n &lt; i, j \le m} h_i h_j \langle X_{t-i}, X_{t-j}\rangle \\
  &amp;= \sum_{n &lt; i, j \le m} h_i h_j \gamma(i - j)
   \le \gamma(0)\sum_{n &lt; i \le m} |h_i|^2 \to 0.
\end{align*}</span> <span class="exam-errata">（勘误：最后一步放缩有误，严格应由 Cauchy–Schwarz/三角不等式得 <span class="tex-math">\|Y_m - Y_n\|_2 \le \sqrt{\gamma(0)}\sum_{n&lt;i\le m}|h_i| \to 0</span>）</span> <span class="tex-math tex-display">\begin{align*}
  EY_t &amp;= \lim_{n \to \infty} EY_n = \lim_{n \to \infty} E\sum_{j=0}^{n} h_j X_{t-j} \\
       &amp;= \lim_{n \to \infty} \sum_{j=0}^{n} h_j EX_{t-j} \\
       &amp;= \sum_{j=0}^{+\infty} h_j EX_{t-j} = EX_t \sum_{j=0}^{+\infty} h_j = 0, \\
  E(Y_t Y_{t+h})
       &amp;= \lim_{n \to \infty} \left\langle \sum_{j=0}^{n} h_j X_{t-j},\, \sum_{j=0}^{n} h_j X_{t+h-j}\right\rangle \\
       &amp;= \lim_{n \to \infty} \sum_{i, j=0}^{n} h_i h_j \langle X_{t-i}, X_{t+h-j}\rangle \\
       &amp;= \lim_{n \to \infty} \sum_{i, j=0}^{n} h_i h_j \gamma(h + i - j).
\end{align*}</span> 因为 <span class="tex-math">X_t</span> 是平稳的，故而 <span class="tex-math">E(Y_t Y_{t+h})</span> 只依赖于 <span class="tex-math">h</span>，因此 <span class="tex-math">Y_t</span> 是平稳的。</p>
<p>（2）计算谱密度。</p>
<p>直接使用书本上 (7.11) 公式，可以得到绝对可和的保时线性滤波器的谱密度为： <span class="tex-math tex-display">f_Y(\lambda) = |H(\mathrm{e}^{-\mathrm{i}\lambda})|^2 f_X(\lambda).</span> 其中 <span class="tex-math">H(z) = \sum_{j=0}^{\infty} h_j z^j</span>，<span class="tex-math">|z| \le 1</span>。</p>
<p>由于 <span class="tex-math">|\phi| &lt; 1</span><span class="exam-errata">（勘误：此处 <span class="tex-math">\phi</span> 实指 <span class="tex-math">\phi_1</span>）</span>，<span class="tex-math">\{X_t\}</span> 是平稳的，因此 <span class="tex-math tex-display">EX_t = 0, \qquad \gamma(0) = \phi^2 \gamma(0) + \sigma^2,</span> 因此得到 <span class="tex-math">\gamma(0) = \dfrac{\sigma^2}{1 - \phi^2}</span>。 <span class="tex-math tex-display">\begin{align*}
  \gamma(h) &amp;= E(X_{t+h} X_t) \\
            &amp;= E\bigl[(\varepsilon_{t+h} + \phi\varepsilon_{t+h-1} + \cdots + \phi^h\varepsilon_t + \cdots)(\varepsilon_t + \phi\varepsilon_{t-1} + \cdots)\bigr] \\
            &amp;= \phi^h (1 + \phi^2 + \phi^4 + \cdots)\sigma^2 \\
            &amp;= \frac{\phi^h}{1 - \phi^2}\sigma^2.
\end{align*}</span> 因此，自相关系数为 <span class="tex-math">\rho(h) = \phi^h</span>，则 <span class="tex-math tex-display">f_X(\lambda) = \sum_{h=-\infty}^{\infty} \gamma(h)\mathrm{e}^{-\mathrm{i}h\lambda} = \frac{\sigma^2}{2\pi}(1 - 2\phi\cos\lambda + \phi^2)^{-1}</span> <span class="exam-errata">（勘误：中间求和前漏写系数 <span class="tex-math">\frac{1}{2\pi}</span>）</span>或者直接套用书本上的推论 3.2，可以直接得出 <span class="tex-math tex-display">f_X(\lambda) = \frac{1}{2\pi}\sum_{k=-\infty}^{\infty} \gamma_k \mathrm{e}^{-\mathrm{i}k\lambda} = \frac{\sigma^2}{2\pi|1 - \phi_1(\mathrm{e}^{\mathrm{i}\lambda})|^2} = \frac{\sigma^2}{2\pi}(1 - 2\phi\cos\lambda + \phi^2)^{-1}.</span> <span class="exam-errata">（勘误：<span class="tex-math">1 - \phi_1(\mathrm{e}^{\mathrm{i}\lambda})</span> 应为 <span class="tex-math">1 - \phi_1\mathrm{e}^{\mathrm{i}\lambda}</span>）</span></p>
</div>

## 五、（15 分）

<div class="exam-body" v-pre>
<p>（1）计算谱密度函数。<span class="tex-math">\mathrm{AR}(p)</span> 模型的谱密度函数为： <span class="tex-math tex-display">f_X(\omega) = \frac{1}{2\pi}\sum_{k=-\infty}^{\infty} \gamma_k \mathrm{e}^{-\mathrm{i}k\omega}.</span> 按照上面思路求出来自相关函数就可以。此外，书本上 p67 有推论 3.2，<span class="tex-math">\mathrm{AR}(p)</span> 有谱密度： <span class="tex-math tex-display">f_X(\omega) = \frac{1}{2\pi}\sum_{k=-\infty}^{\infty} \gamma_k \mathrm{e}^{-\mathrm{i}k\omega} = \frac{\sigma^2}{2\pi |A(\mathrm{e}^{\mathrm{i}\omega})|^2}.</span> 在这道题目中，<span class="tex-math">A(z) = 1 - a_1 z - \cdots - a_p z^p</span>。</p>
<p>（2）验证是 <span class="tex-math">\mathrm{MA}(p)</span> 序列。首先，知道 <span class="tex-math">Y</span> 的谱密度函数为 <span class="tex-math tex-display">f_Y(\omega) = \frac{1}{4\pi^2 f_Y(\omega)} = \frac{|A(\mathrm{e}^{\mathrm{i}\omega})|^2}{2\pi \sigma^2}.</span> <span class="exam-errata">（勘误：分母中 <span class="tex-math">f_Y(\omega)</span> 应为 <span class="tex-math">f_X(\omega)</span>）</span>利用 p90 的定理 1.1 可以得到这个就是 <span class="tex-math">\mathrm{MA}(p)</span> 序列的谱密度函数形式，因此得到 <span class="tex-math">Y_t</span> 是一个 <span class="tex-math">\mathrm{MA}(p)</span> 序列。</p>
<p>（3）注意是计算相关函数，不是自协方差函数。由前面验证的谱密度函数可以直接得出来 <span class="tex-math tex-display">Y_t = A(B)\epsilon_t = \epsilon_t - a_1\epsilon_{t-1} - \cdots - a_p\epsilon_{t-p}.</span> 计算相关系数就可以。计算得出： <span class="tex-math tex-display">\begin{align*}
  \gamma_k &amp;= 0, \quad |k| &gt; p, \\
  \gamma_k &amp;= \sigma^2\sum_{j=0}^{p-k} a_j a_{j+k} \quad (\text{where } a_0 = 1), \quad 0 \le k \le p,
\end{align*}</span> 就可以的计算出来自相关函数（注意上面，当 <span class="tex-math">-p \le k &lt; 0</span> 时，需要把上面的表达式 <span class="tex-math">k</span> 换成 <span class="tex-math">-k</span>）。或者利用谱密度函数的定义： <span class="tex-math tex-display">\gamma_k = \int_{-\pi}^{\pi} f_Y(\lambda)\mathrm{e}^{\mathrm{i}k\lambda}\,\mathrm{d}\lambda</span> 来计算自协方差函数。<span class="exam-errata">（勘误：未再将 <span class="tex-math">\gamma_k</span> 除以 <span class="tex-math">\gamma_0</span>，且对 <span class="tex-math">j \ge 1</span> 未写出 <span class="tex-math">-a_j</span> 的符号细节）</span></p>
</div>
