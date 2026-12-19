---
title: "2024 年秋季学期高等概率论期末试卷"
---

# 2024 年秋季学期高等概率论期末试卷

<div class="exam-links">

[下载 PDF（63 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/advanced-probability/pdf/2024-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/advanced-probability/latex/2024-fall-final/2024-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<p><span class="exam-note">（注：满分 130 分：第 1 至 5 题每题 20 分，第 6 题 30 分。）</span></p>
<dl class="exam-list">
<dt></dt>
<dd>
<p>设 <span class="tex-math">X</span> 为概率空间 <span class="tex-math">(\Omega, \mathcal{F}, \Pr)</span> 上的一可积随机变量，而 <span class="tex-math">\mathcal{L}</span> 为 <span class="tex-math">\mathcal{F}</span> 的若干子 <span class="tex-math">\sigma</span> 代数组成的一个 <span class="tex-math">\sigma</span> 代数族。证明下面一族随机变量是一致可积的：（20分） <span class="tex-math tex-display">\{\mathbb{E}[X \mid \mathcal{G}] : \mathcal{G} \in \mathcal{L}\}</span></p>
</dd>
<dt></dt>
<dd>
<p>证明一列概率测度 <span class="tex-math">\{\mu_n\}_{n \ge 1}</span> 弱收敛到另一概率测度 <span class="tex-math">\mu</span> 当且仅当：（20分） <span class="tex-math tex-display">\lim_{n \to \infty} \int_{\mathbb{R}} f \,\mathrm{d}\mu_n = \int_{\mathbb{R}} f \,\mathrm{d}\mu,\quad \forall f \in C_c^{\infty}(\mathbb{R})</span> 其中 <span class="tex-math">C_c^{\infty}(\mathbb{R})</span> 表示 <span class="tex-math">\mathbb{R}</span> 上的光滑紧支撑函数族。</p>
</dd>
<dt></dt>
<dd>
<p>一列概率测度 <span class="tex-math">\{\mu_n\}_{n \ge 1}</span> 弱收敛到另一概率测度 <span class="tex-math">\mu</span>。而 <span class="tex-math">\mu_n</span> 对应的特征函数为 <span class="tex-math">\phi_n</span>，<span class="tex-math">\mu</span> 对应的特征函数为 <span class="tex-math">\phi</span>。证明 <span class="tex-math">\phi_n</span> 在 <span class="tex-math">[-1, 1]</span> 上一致收敛到 <span class="tex-math">\phi</span>。（20分）</p>
</dd>
<dt></dt>
<dd>
<p>设 <span class="tex-math">\{X_n\}_{n \ge 1}</span> 为一列随机变量，且 <span class="tex-math">X_n \sim \mathcal{N}(0, \sigma_n^2)</span>，<span class="tex-math">\forall n \in \mathbb{N}^+</span>。若存在另一随机变量 <span class="tex-math">X</span>，使得 <span class="tex-math">X_n \xrightarrow{d} X</span>。证明 <span class="tex-math">X</span> 存在有限的方差 <span class="tex-math">\sigma^2</span>，且有 <span class="tex-math">\sigma_n^2 \to \sigma^2</span>，<span class="tex-math">n \to \infty</span>。（20分）</p>
</dd>
<dt></dt>
<dd>
<p>设 <span class="tex-math">\{X_n\}_{n \ge 1}</span> 是一列独立同分布的随机变量，且其分布都是均值为 <span class="tex-math">1</span> 的 Poisson 分布。设 <span class="tex-math">S_n = X_1 + \cdots + X_n</span>，对于任何的 <span class="tex-math">a &gt; 1</span>，计算如下极限：（20分） <span class="tex-math tex-display">\lim_{n \to \infty} \frac{1}{n} \log \Pr(S_n &gt; na)</span></p>
</dd>
<dt></dt>
<dd>
<p>设 <span class="tex-math">\{X_n\}_{n \ge 1}</span> 是一列独立同分布的随机变量，且有：（30分） <span class="tex-math tex-display">\frac{1}{\sqrt{n}} \sum_{i=1}^n X_i \xrightarrow{d} \mathcal{N}(0, 1)</span></p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>设 <span class="tex-math">\{Y_n\}_{n \ge 1}</span> 为另一列独立同分布的随机变量，并且 <span class="tex-math">\{X_n\}_{n \ge 1}, \{Y_n\}_{n \ge 1}</span> 相互独立<span class="exam-errata">（勘误：此处疑漏条件“与 <span class="tex-math">\{X_n\}_{n \ge 1}</span> 同分布”（即独立拷贝，或满足 <span class="tex-math">\frac{1}{\sqrt{n}} \sum_{i=1}^n Y_i \xrightarrow{d} \mathcal{N}(0, 1)</span>））</span>，证明： <span class="tex-math tex-display">\frac{1}{\sqrt{n}} \sum_{i=1}^n (X_i + Y_i) \xrightarrow{d} \mathcal{N}(0, 2)</span></p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>证明 <span class="tex-math">\mathbb{E}[X_1^2] &lt; +\infty</span>（提示：存在常数 <span class="tex-math">c &gt; 0</span> 使得：<span class="tex-math">t^2 \mathbb{E}[X_1^2;\, |X_1| &lt; 1/t] \le c(1 - \operatorname{Re}(\phi(t)))</span>，<span class="tex-math">\forall t \in \mathbb{R}^+</span>）。<span class="exam-note">（注：此处 <span class="tex-math">\phi</span> 为 <span class="tex-math">X_1</span> 的特征函数）</span></p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>证明 <span class="tex-math">\frac{1}{n} \sum_{i=1}^n X_i \xrightarrow{\Pr} 0</span>，与 <span class="tex-math">\mathbb{E}[X_1] = 0</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>
