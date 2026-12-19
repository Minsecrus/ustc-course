---
title: "2023 年春季学期概率论与数理统计期末试卷参考解答"
---

# 2023 年春季学期概率论与数理统计期末试卷参考解答

<div class="exam-links">

[试题](/math/probability-and-statistics/2023-spring-final) / **答案** / [试题+答案](/math/probability-and-statistics/2023-spring-final-with-answers) · [下载 PDF（87 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2023-spring-final-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2023-spring-final/2023-spring-final.tex)

</div>

## 一、填空题或单选题（30 分，每小题 3 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\dfrac{p}{p+q}</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>B.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>A.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">14.7</span>.</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>D.</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>A.</p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p>C.</p>
</dd>
<dt><span>(8)</span></dt>
<dd>
<p><span class="tex-math">(35.174, 36.826)</span>.</p>
</dd>
<dt><span>(9)</span></dt>
<dd>
<p>不能.<span class="exam-errata">（勘误：若按原卷 <span class="tex-math">\alpha = 0.5</span>，临界值 <span class="tex-math">t_{24}(0.5)=0</span>，而检验统计量 <span class="tex-math">t = \frac{32.8-30}{20.8/5} \approx 0.673 &gt; 0</span>，应拒绝原假设；此处参考答案对应 <span class="tex-math">\alpha = 0.05</span>，此时 <span class="tex-math">t \approx 0.673 &lt; t_{24}(0.05) = 1.711</span>，不能拒绝原假设。）</span></p>
</dd>
<dt><span>(10)</span></dt>
<dd>
<p><span class="tex-math">[\overline{X}-1, \overline{X}+1]</span>.</p>
</dd>
</dl>
</div>

## 二、（20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="exam-note">（注：本题每小题 5 分。）</span>对任一 <span class="tex-math">y &gt; 0</span>，由 <span class="tex-math">\mathrm{P}(Y &gt; y) = [\mathrm{P}(X_1 &gt; y)]^n = \mathrm{e}^{-n\lambda y}</span>，可知 <span class="tex-math">Y \sim \operatorname{Exp}(n\lambda)</span>，即 <span class="tex-math">Y</span> 服从参数为 <span class="tex-math">n\lambda</span> 的指数分布.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>由对称性可知 <span class="tex-math">\mathrm{P}(X_1 = Y) = \cdots = \mathrm{P}(X_n = Y)</span>，且各项之和为 <span class="tex-math">1</span>. 从而所求概率为 <span class="tex-math tex-display">\mathrm{P}(X_1 = Y) = \frac{1}{n}.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>当 <span class="tex-math">0 &lt; y &lt; x</span> 时，由独立性可知 <span class="tex-math tex-display">\begin{align*}
\mathrm{P}(X_1 \le x, Y &gt; y)
&amp;= \mathrm{P}(y &lt; X_1 \le x, X_2 &gt; y, \cdots, X_n &gt; y) \\
&amp;= (\mathrm{e}^{-\lambda y} - \mathrm{e}^{-\lambda x})\mathrm{e}^{-(n-1)\lambda y} \\
&amp;= \mathrm{e}^{-n\lambda y} - \mathrm{e}^{-\lambda[x + (n-1)\lambda y]}.
\end{align*}</span> 从而， <span class="tex-math tex-display">\begin{align*}
\mathrm{P}(X_1 \le x, Y \le y)
&amp;= \mathrm{P}(X_1 \le x) - \mathrm{P}(X_1 \le x, Y &gt; y) \\
&amp;= 1 - \mathrm{e}^{-\lambda x} - \mathrm{e}^{-n\lambda y} + \mathrm{e}^{-\lambda[x + (n-1)\lambda y]}.
\end{align*}</span> 而当 <span class="tex-math">0 &lt; x \le y</span> 时，<span class="tex-math">\mathrm{P}(X_1 \le x, Y \le y) = \mathrm{P}(X_1 \le x) = 1 - \mathrm{e}^{-\lambda x}</span>. 综上可知，随机向量 <span class="tex-math">(X_1, Y)</span> 的联合分布函数为 <span class="tex-math tex-display">F(x, y) = \begin{cases}
1 - \mathrm{e}^{-\lambda x} - \mathrm{e}^{-n\lambda y} + \mathrm{e}^{-\lambda[x + (n-1)\lambda y]}, &amp; 0 &lt; y &lt; x; \\
1 - \mathrm{e}^{-\lambda x}, &amp; 0 &lt; x \le y; \\
0, &amp; \text{其它}.
\end{cases}</span> <span class="exam-errata">（勘误：以上三处指数中的 <span class="tex-math">[x + (n-1)\lambda y]</span> 均多写了一个 <span class="tex-math">\lambda</span>，应为 <span class="tex-math">[x + (n-1)y]</span>。）</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>由 (2) 及指数分布的无记忆性可知 <span class="tex-math tex-display">\mathrm{E}[X_1 \mid Y = y] = y \cdot \frac{1}{n} + \left(y + \frac{1}{\lambda}\right)\frac{n-1}{n} = y + \frac{n-1}{n\lambda}.</span></p>
</dd>
</dl>
</div>

## 三、（14 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="exam-note">（注：本题每小题 7 分。）</span>由计算可知 Jacobi 行列式绝对值为 <span class="tex-math">1</span>，且 <span class="tex-math">u^2 + v^2 + w^2 = x^2 + y^2 + z^2</span>，故由密度变换公式可知随机向量 <span class="tex-math">(U, V, W)</span> 的概率密度函数为 <span class="tex-math tex-display">f(u, v, w) = \frac{1}{(2\pi)^{3/2}} \exp\left\{-\frac{u^2 + v^2 + w^2}{2}\right\}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>由上式中的概率密度函数 <span class="tex-math">f(u, v, w)</span> 可分离变量即知随机变量 <span class="tex-math">U, V, W</span> 相互独立.</p>
</dd>
</dl>
</div>

## 四、（21 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="exam-note">（注：本题每小题 7 分。）</span>首先，可计算得 <span class="tex-math tex-display">\mathrm{E}T = \theta + c, \quad \mathrm{Var}(T) = \theta^2.</span> 然后通过联立方程 <span class="tex-math tex-display">\mathrm{E}T = \bar{t} = \frac{1}{n}\sum_{i=1}^n t_i, \quad \mathrm{Var}(T) = s^2 = \frac{1}{n-1}\sum_{i=1}^n (t_i - \bar{t})^2,</span> 可得 <span class="tex-math">\alpha</span><span class="exam-errata">（勘误：应为 <span class="tex-math">\theta</span>）</span>和 <span class="tex-math">c</span> 的矩估计值分别为 <span class="tex-math">\hat{\theta}_1 = s,\quad \hat{c}_1 = \bar{t} - s</span>.</p>
<p><span class="exam-note">（注：在本小题中，可将样本方差 <span class="tex-math">s^2</span> 替换成样本中心二阶矩 <span class="tex-math">m_2 = \frac{1}{n}\sum_{i=1}^n (t_i - \bar{t})^2</span>.）</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>可得似然函数为 <span class="tex-math tex-display">L(\theta, c) = \frac{1}{\theta^n}\exp\left\{-\frac{1}{\theta}\sum_{i=1}^n (t_i - c)\right\}, \quad c \le t_1 &lt; t_2 &lt; \cdots &lt; t_n.</span> 由于该函数关于 <span class="tex-math">c</span> 单调递增，可知参数 <span class="tex-math">c</span> 的极大似然估计值为 <span class="tex-math">\hat{c}_2 = t_1</span>. 然后，可求得对数似然函数为 <span class="tex-math tex-display">l(\alpha, c) = -n\ln\theta - \frac{1}{\theta}\sum_{i=1}^n (t_i - c).</span> <span class="exam-errata">（勘误：左端 <span class="tex-math">l(\alpha, c)</span> 应为 <span class="tex-math">l(\theta, c)</span>；将 <span class="tex-math">c = \hat{c}_2 = t_1</span> 代入后对 <span class="tex-math">\theta</span> 求导。）</span></p>
<p>故通过令 <span class="tex-math">\dfrac{\partial l(\theta, c)}{\partial \theta} = 0</span>，可得 <span class="tex-math">\theta</span> 的极大似然估计值为 <span class="tex-math">\hat{\theta}_2 = \bar{t} - t_1</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>否. 若 <span class="tex-math">\theta = 1/2</span>，则可求得估计量 <span class="tex-math">\hat{c}_2 = T_1</span> 的概率密度函数为 <span class="tex-math tex-display">g(t) = 2n\mathrm{e}^{-2n(t-c)}I_{(c,\infty)}(t).</span> 由此可求得 <span class="tex-math">\mathrm{E}[\hat{c}_2] = c + \frac{1}{2n}</span>，从而 <span class="tex-math">\hat{c}_2</span> 不是 <span class="tex-math">c</span> 的无偏估计，但可修正为 <span class="tex-math">\hat{c}_2^* = t_1 - \frac{1}{2n}</span>.</p>
</dd>
</dl>
</div>

## 五、（15 分）

<div class="exam-body" v-pre>
<p>拟合优度检验. 原假设为每组投中的次数服从二项分布 <span class="tex-math">B(4, p)</span>，其中 <span class="tex-math">0 &lt; p &lt; 1</span> 为某个常数. 我们先估计参数 <span class="tex-math">p</span>，利用极大似然估计或者矩估计，均有 <span class="tex-math tex-display">\hat{p} = \frac{1}{80 \times 5 \times 4}(25 + 118 \times 1 + 139 \times 2 + 93 \times 3 + 25 \times 4) = \frac{775}{1600} = 0.4844.</span> <span class="exam-errata">（勘误：括号中第一项“<span class="tex-math">25</span>”应为“<span class="tex-math">25 \times 0</span>”，后续分子 <span class="tex-math">775</span> 及 <span class="tex-math">\hat{p}=0.4844</span> 均正确。）</span></p>
<p>由此可计算得出投中次数 <span class="tex-math">0, 1, 2, 3, 4</span> 的理论频数分别为 <span class="tex-math">28.3, 106.2, 149.7, 93.8, 22.0</span>. 从而，由检验统计量 <span class="tex-math tex-display">\chi^2 = \frac{(25 - 28.3)^2}{28.3} + \cdots + \frac{(25 - 22.0)^2}{22.0} = 2.877 &lt; \chi_3^2(0.05) = 7.815,</span> 故我们应接受每组投中次数服从二项分布的说法.</p>
<p><span class="exam-note">（注：步骤分：估计 <span class="tex-math">p</span>，5 分；计算出检验统计量的值，5 分；临界值，3 分；统计决策，2 分。）</span></p>
</div>
