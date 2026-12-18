---
title: "2021 年春季学期概率论期末试卷"
---

# 2021 年春季学期概率论期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-sms/pdf/2021-spring-final.pdf) · [⬇️ 下载 PDF（60 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-sms/pdf/2021-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-sms/latex/2021-spring-final/2021-spring-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-sms/raw/2021-spring-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-sms/raw/2021-spring-final-2.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（15分）设 <span class="tex-math">\{X_k : 1 \le k \le n\}</span> 独立同分布且方差有限的随机变量列，记 <span class="tex-math tex-display">\overline{X} = \frac{1}{n} \sum_{k=1}^{n} X_k,</span> 求协方差 <span class="tex-math">\operatorname{Cov}(\overline{X}, X_k - \overline{X})</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（15分）<span class="tex-math">(X, Y)</span> 联合密度为 <span class="tex-math tex-display">f(x, y) = c x (y - x) \mathrm{e}^{-y}, \quad 0 \le x \le y &lt; \infty.</span> 求常数 <span class="tex-math">c</span>，条件密度 <span class="tex-math">f_{X|Y}(x|y)</span> 与条件期望 <span class="tex-math">\mathbb{E}(Y|X)</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（15分）设 <span class="tex-math">U, V</span> 为独立地均匀地取自 <span class="tex-math">n</span> 维单位超立方体上两点，<span class="tex-math">X_n</span> 表示两点欧氏距离。证明 <span class="tex-math tex-display">\mathbb{E}(X_n)/\sqrt{n} \to 1/\sqrt{6}, \quad n \to \infty.</span> （注：另一版本作『单位超立方体内部两点』。）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（15分）设 <span class="tex-math">\{X_k\}</span> 相互独立且服从指数分布，<span class="tex-math">\mathbb{E}(X_k) = \mu_k</span>。证明若 <span class="tex-math tex-display">\lim_{n \to \infty} \frac{\max\{\mu_1, \dots, \mu_n\}}{\sum_{k=1}^{n} \mu_k} = 0,</span> 则 <span class="tex-math tex-display">\frac{1}{\sqrt{\sum_{k=1}^{n} \mu_k^2}} \sum_{k=1}^{n} (X_k - \mu_k) \xrightarrow{\mathrm{D}} N(0, 1).</span> （注：另一版本附勘误：条件改为 <span class="tex-math">\displaystyle \lim_{n \to +\infty} \frac{\max\{\mu_1, \cdots, \mu_n\}}{\sqrt{\sum_{k=1}^{n} \mu_k^2}} = 0</span>。）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（15分）对所有取正整数值的随机变量 <span class="tex-math">X</span>，若给定 <span class="tex-math">\mathbb{E}(X) = 1/p</span>（<span class="tex-math">p \in (0, 1)</span>），问何时 <span class="tex-math">X</span> 的熵最大？并求最大熵。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（10分）对某概率空间上随机变量 <span class="tex-math">X, X_n</span> 和 <span class="tex-math">N_k</span>，其中 <span class="tex-math">N_k</span> 服从参数为正整数 <span class="tex-math">k</span> 的 Poisson 分布。若 <span class="tex-math">X_n \xrightarrow{\mathrm{D}} X</span> 且 <span class="tex-math">\{X_n\}</span> 与 <span class="tex-math">N_k</span> 独立，试证明 <span class="tex-math tex-display">X_{N_k} \xrightarrow{\mathrm{D}} X, \quad k \to \infty.</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（15分）高斯随机矩阵定义为 <span class="tex-math">A_n = (a_{ij}^{(n)})_{i,j=1}^{2}</span>，其中 <span class="tex-math">\{a_{ij}^{(n)} : 1 \le i, j \le 2,\, n = 1, 2, \dots\}</span> 为独立同标椎（原文如此）正态分布随机变量列。<span class="tex-math">|\mathbf{x}|</span> 表示 <span class="tex-math">2</span> 维列向量 <span class="tex-math">\mathbf{x}</span> 的标准欧氏范数，试回答</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>若非零随机向量 <span class="tex-math">\mathbf{x}</span>（可能退化为一固定向量）与 <span class="tex-math">A_1</span> 独立，则 <span class="tex-math">|A_1 \mathbf{x}|</span> 与 <span class="tex-math">\mathbf{x}</span> 独立；</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>任给非零 <span class="tex-math">2</span> 维向量 <span class="tex-math">\mathbf{x}</span>，试证明 <span class="tex-math tex-display">\frac{1}{n} \log \left( \frac{|A_n A_{n-1} \cdots A_1 \mathbf{x}|}{|\mathbf{x}|} \right)</span> 的极限存在且与 <span class="tex-math">\mathbf{x}</span> 无关（不必求出精确的值）。</p>
</dd>
</dl>
</dd>
</dl>
</div>
