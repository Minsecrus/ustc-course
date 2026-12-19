---
title: "2019 年秋季学期概率论期末试卷"
---

# 2019 年秋季学期概率论期末试卷

<div class="exam-links">

[下载 PDF（57 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-sms/pdf/2019-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-sms/latex/2019-fall-final/2019-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设随机变量 <span class="tex-math">X, Y</span> 的联合密度函数为 <span class="tex-math tex-display">f(x, y) = \begin{cases}
1, &amp; |y| &lt; x,\; 0 &lt; x &lt; 1; \\
0, &amp; \text{否则}.
\end{cases}</span> 求条件密度函数 <span class="tex-math">f_{Y|X}(y|x)</span> 和条件期望 <span class="tex-math">\mathbb{E}[X|Y]</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>若随机变量 <span class="tex-math">X, Y</span> 独立同分布于正态分布 <span class="tex-math">N(0, 1/2)</span>，则称 <span class="tex-math">Z := X + \mathrm{i}Y</span> 服从标准复高斯分布.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">\mathbb{E}(Z^k \bar{Z}^l) = k! \delta_{kl}</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">Z_1, Z_2</span> 独立同分布于标准复高斯分布，请计算 <span class="tex-math">Z_1/Z_2</span> 的密度函数.</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">X_n, X, Y</span> 均为同一概率空间上的随机变量. 若 <span class="tex-math">X_n \xrightarrow{D} X</span>，<span class="tex-math">X_n \xrightarrow{D} Y</span>. 问：(1) <span class="tex-math">X, Y</span> 是否几乎处处相等？(2) <span class="tex-math">X, Y</span> 是否同分布？</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设随机变量 <span class="tex-math">X</span> 服从参数为正整数 <span class="tex-math">n</span> 的泊松分布. 请选择合适的正数数列 <span class="tex-math">\{a_n\}, \{b_n\}</span> 使得 <span class="tex-math tex-display">\frac{X - a_n}{b_n} \xrightarrow{D} N(0, 1), \quad \text{as } n \to \infty.</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设随机变量列 <span class="tex-math">X_1, \dots, X_n</span> 服从参数为 <span class="tex-math">1</span> 的指数分布<span class="exam-errata">（勘误：原文漏写“相互独立”条件）</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">(X_1 X_2 \cdots X_n)^{1/n} \xrightarrow{\mathrm{a.s.}}</span> 某个正常数 <span class="tex-math">C &gt; 0</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">n / (X_1^{-1} + \dots + X_n^{-1})</span> 的极限分布.</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">A_n := (a_{ij})_{i,j=1}^{n}</span> 是实对称的随机矩阵，各元素 <span class="tex-math">a_{ij}</span> 独立<span class="exam-note">（注：按实对称矩阵惯例，此处指上三角元 <span class="tex-math">\{a_{ij} : 1 \le i \le j \le n\}</span> 相互独立）</span>，且与某个随机变量 <span class="tex-math">Y</span> 同分布. 假设 <span class="tex-math">Y</span> 的所有奇数阶矩都是 <span class="tex-math">0</span>，所有偶数阶矩 <span class="tex-math">M_{2j} := \mathbb{E}[Y^{2j}]</span> 都存在. 令 <span class="tex-math">X_{n,k} := \operatorname{Tr}\!\left(\left(\frac{A_n}{\sqrt{n}}\right)^k\right)</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>计算 <span class="tex-math">\lim_{n \to \infty} \mathbb{E}[X_{n,3}^2]</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：对任意 <span class="tex-math">\delta &gt; 0.5</span>，均有 <span class="tex-math">n^{-\delta} X_{n,3} \xrightarrow{\mathrm{a.s.}} 0</span>.</p>
</dd>
</dl>
</dd>
</dl>
</div>
