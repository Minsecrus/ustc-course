---
title: "2026 年春季学期非参数统计期中试卷（回忆版）"
---

# 2026 年春季学期非参数统计期中试卷（回忆版）

<div class="exam-links">

[下载 PDF（63 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/nonparametric-statistics/pdf/2026-spring-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/nonparametric-statistics/latex/2026-spring-midterm/2026-spring-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span><strong>一、</strong></span></dt>
<dd>
<p>判断题</p>
</dd>
<dt><span><strong>二、</strong></span></dt>
<dd>
<p>对于一组给出数值的样本 <span class="tex-math">X_1, \cdots, X_n</span>，计算其均值 <span class="tex-math">\bar{X}</span> 的方差的 Jackknife 估计，并说明 Jackknife 与 Bootstrap 的区别</p>
</dd>
<dt><span><strong>三、</strong></span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对于有 ties 的两个独立样本 <span class="tex-math">X_1, \cdots, X_{n_1}</span> 与 <span class="tex-math">Y_1, \cdots, Y_{n_2}</span>，计算 Wilcoxon 秩和统计量，并说明为什么有 ties 的情况比没有 ties 的情况的统计量的方差更小</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对于 Wilcoxon 统计量 <span class="tex-math">W_X</span> 与 Mann–Whitney U 统计量 <span class="tex-math tex-display">W_{YX} = \sum_{j=1}^{n_2} \sum_{i=1}^{n_1} \mathbb{I}(Y_j &lt; X_i),</span> 证明： <span class="tex-math tex-display">W_X = W_{YX} + \frac{n_1(n_1 + 1)}{2}.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>对于 Wilcoxon 检验，在 <span class="tex-math">H_0: F = G</span> 下且总体连续、无结值时，证明： <span class="tex-math tex-display">\mathbb{E}(W_X) = \frac{n_1(N + 1)}{2}, \qquad \operatorname{Var}(W_X) = \frac{n_1 n_2(N + 1)}{12}.</span> 其中 <span class="tex-math">N = n_1 + n_2</span></p>
</dd>
</dl>
</dd>
<dt><span><strong>四、</strong></span></dt>
<dd>
<p>对于一个给出数值的列联表，计算其独立性 Pearson 卡方检验的统计量，并说明 Pearson 卡方检验和 Fisher 精确检验有什么区别</p>
</dd>
<dt><span><strong>五、</strong></span></dt>
<dd>
<p>设 <span class="tex-math">X_1, \ldots, X_n</span> 为来自总体 <span class="tex-math">F</span> 的独立同分布样本，且 <span class="tex-math">\mathbb{E}(X^2) &lt; \infty</span>。对于参数 <span class="tex-math">\theta = \operatorname{Var}(X)</span> 的 <span class="tex-math">U</span> 统计量 <span class="tex-math">U_n</span>，证明 <span class="tex-math">U_n</span> 与无偏样本方差完全相同，即 <span class="tex-math tex-display">U_n = \frac{1}{n - 1} \sum_{i=1}^n (X_i - \bar{X})^2 = S^2.</span></p>
</dd>
<dt><span><strong>六、</strong></span></dt>
<dd>
<p>设 <span class="tex-math">X_1, \ldots, X_n \stackrel{\text{i.i.d.}}{\sim} F</span>，其中 <span class="tex-math">F</span> 为总体分布函数。对任意固定的 <span class="tex-math">x \in \mathbb{R}</span>，定义经验分布函数 <span class="tex-math tex-display">\widehat{F}_n(x) = \frac{1}{n} \sum_{i=1}^n \mathbb{I}(X_i \le x),</span> 其中 <span class="tex-math">\mathbb{I}(\cdot)</span> 为示性函数，即 <span class="tex-math tex-display">\mathbb{I}(X_i \le x) = \begin{cases}
1, &amp; X_i \le x, \\
0, &amp; X_i &gt; x.
\end{cases}</span> 证明对于任意固定的 <span class="tex-math">x \in \mathbb{R}</span>，经验分布函数满足 <span class="tex-math tex-display">\mathbb{E}[\widehat{F}_n(x)] = F(x),</span> 以及 <span class="tex-math tex-display">\operatorname{Var}(\widehat{F}_n(x)) = \frac{F(x)[1 - F(x)]}{n}.</span></p>
</dd>
<dt><span><strong>七、</strong></span></dt>
<dd>
<p>设 <span class="tex-math tex-display">X_1, \ldots, X_m \stackrel{\text{i.i.d.}}{\sim} F, \qquad Y_1, \ldots, Y_n \stackrel{\text{i.i.d.}}{\sim} G,</span> 且两组样本相互独立，并假设总体分布函数 <span class="tex-math">F</span> 与 <span class="tex-math">G</span> 均为连续分布函数。记两组样本的经验分布函数分别为 <span class="tex-math tex-display">\widehat{F}_m(x) = \frac{1}{m} \sum_{i=1}^m \mathbb{I}(X_i \le x), \qquad \widehat{G}_n(x) = \frac{1}{n} \sum_{j=1}^n \mathbb{I}(Y_j \le x),</span> 定义 <span class="tex-math tex-display">\widehat{H}_{m+n}(x) = \frac{m\widehat{F}_m(x) + n\widehat{G}_n(x)}{m + n}.</span> 两样本 Cramér–von Mises 统计量定义为 <span class="tex-math tex-display">T_{m,n} = \frac{mn}{m + n} \int_{-\infty}^{\infty} [\widehat{F}_m(x) - \widehat{G}_n(x)]^2 \,\mathrm{d}\widehat{H}_{m+n}(x).</span> 将 <span class="tex-math">X</span> 组和 <span class="tex-math">Y</span> 组样本分别从小到大排列，两组次序统计量分别记为 <span class="tex-math tex-display">X_{(1)} &lt; \cdots &lt; X_{(m)}, \qquad Y_{(1)} &lt; \cdots &lt; Y_{(n)}.</span> 记 <span class="tex-math">R_i</span> 为 <span class="tex-math">X_{(i)}</span> 在全部 <span class="tex-math">m + n</span> 个合并样本中的秩，记 <span class="tex-math">S_j</span> 为 <span class="tex-math">Y_{(j)}</span> 在全部 <span class="tex-math">m + n</span> 个合并样本中的秩。定义 <span class="tex-math tex-display">U = m \sum_{i=1}^m (R_i - i)^2 + n \sum_{j=1}^n (S_j - j)^2.</span> 证明两样本 Cramér–von Mises 统计量具有如下秩表示： <span class="tex-math tex-display">T_{m,n} = \frac{U}{mn(m + n)} - \frac{4mn - 1}{6(m + n)}</span></p>
</dd>
<dt><span><strong>八、</strong></span></dt>
<dd>
<p>设 <span class="tex-math">X</span> 与 <span class="tex-math">Y</span> 相互独立，分布函数分别为 <span class="tex-math">F</span> 与 <span class="tex-math">G</span>，且均具有有限一阶绝对矩。令 <span class="tex-math">X'</span> 为 <span class="tex-math">X</span> 的独立同分布副本，<span class="tex-math">Y'</span> 为 <span class="tex-math">Y</span> 的独立同分布副本，定义一维能量距离 <span class="tex-math tex-display">\mathcal{E}(X, Y) = 2\mathbb{E}|X - Y| - \mathbb{E}|X - X'| - \mathbb{E}|Y - Y'|.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 <span class="tex-math tex-display">\mathcal{E}(X, Y) = 2 \int_{\mathbb{R}} [F(x) - G(x)]^2 \,\mathrm{d}x.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">X \sim \operatorname{Exp}(\lambda)</span>，<span class="tex-math">Y \sim \operatorname{Exp}(\beta)</span>。证明 <span class="tex-math tex-display">\mathcal{E}(X, Y) = \frac{(\lambda - \beta)^2}{\lambda\beta(\lambda + \beta)}</span> <strong>提示</strong><span class="exam-recall-note">（回忆版注：本提示可能与原卷有出入）</span>：设 <span class="tex-math">Z \sim \operatorname{Exp}(\lambda)</span>，则对任意 <span class="tex-math">t \ge 0</span>， <span class="tex-math tex-display">\int_0^t z\lambda \mathrm{e}^{-\lambda z} \,\mathrm{d}z = \frac{1 - (1 + \lambda t)\mathrm{e}^{-\lambda t}}{\lambda}.</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
