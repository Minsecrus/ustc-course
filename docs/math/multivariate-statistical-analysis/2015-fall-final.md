---
title: "2015 年秋季学期多元统计分析期末试卷"
---

# 2015 年秋季学期多元统计分析期末试卷

<div class="exam-links">

**试题** / [答案](/math/multivariate-statistical-analysis/2015-fall-final-answers) / [试题+答案](/math/multivariate-statistical-analysis/2015-fall-final-with-answers) · [下载 PDF（60 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/multivariate-statistical-analysis/pdf/2015-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/multivariate-statistical-analysis/latex/2015-fall-final/2015-fall-final.tex)

</div>

## 一、（24 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">(X_1, X_2, X_3)^T \sim N_3(\mu, \Sigma)</span>，其中 <span class="tex-math">\mu = (3, 1, 4)^T</span>， <span class="tex-math tex-display">\Sigma = \begin{pmatrix}
6 &amp; 1 &amp; -2 \\
1 &amp; 13 &amp; 4 \\
-2 &amp; 4 &amp; 4
\end{pmatrix}.</span> 试求：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">X_2</span> 的分布；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">Y = 2X_1 - X_2 + 3X_3</span> 的分布；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求 <span class="tex-math">Y_1 = X_1 + X_2 + X_3</span> 和 <span class="tex-math">Y_2 = X_1 - X_2 + 2X_3</span> 的联合分布；</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>求 <span class="tex-math">X_1, X_3</span> 和 <span class="tex-math">\frac{1}{2}(X_1 + X_2)</span> 的联合分布；</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>求给定 <span class="tex-math">X_1 = x_1, X_2 = x_2</span> 的条件下，<span class="tex-math">X_3</span> 的条件分布；</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>求给定 <span class="tex-math">Y_1 = y_1, Y_2 = y_2</span> 的条件下，<span class="tex-math">Y</span> 的条件分布。</p>
</dd>
</dl>
</div>

## 二、（14 分）

<div class="exam-body" v-pre>
<p>已知 <span class="tex-math">Y</span> 是一个随机变量，<span class="tex-math">X</span> 是 <span class="tex-math">p</span> 维随机向量，设 <span class="tex-math">(Y, X^T)^T</span> 的期望和协方差矩阵分别为 <span class="tex-math">(\mu_y, \mu_x^T)^T</span> 和 <span class="tex-math tex-display">\begin{pmatrix}
\sigma_{yy} &amp; \sigma_{yx} \\
\sigma_{xy} &amp; \Sigma_{xx}
\end{pmatrix}</span> 求使得 <span class="tex-math">E[Y - (\beta_0 + \beta^T X)]^2</span> 达到最小的 <span class="tex-math">\beta_0</span> 和 <span class="tex-math">\beta</span>，并给出此最小值。</p>
</div>

## 三、（14 分）

<div class="exam-body" v-pre>
<p>人的出汗多少与人体内钠和钾的含量有一定的关系，今测 <span class="tex-math">20</span> 名健康成年女性的出汗多少（<span class="tex-math">X_1</span>）、钠的含量（<span class="tex-math">X_2</span>）和钾（<span class="tex-math">X_3</span>），样本均值向量和样本协方差矩阵分别为：<span class="tex-math">\bar{X} = (4.64, 45.4, 9.965)^T</span> 和 <span class="tex-math tex-display">S = \begin{pmatrix}
55.764 &amp; 177.59 &amp; -32.374 \\
177.59 &amp; 3795.98 &amp; -107.16 \\
-32.374 &amp; -107.16 &amp; 68.9255
\end{pmatrix}</span> 试在水平 <span class="tex-math">\alpha = 0.05</span> 下检验 <span class="tex-math">H_0: \mu = \mu_0 = (4, 50, 10)^T</span>，<span class="tex-math">H_1: \mu \ne \mu_0</span>。</p>
</div>

## 四、（16 分）

<div class="exam-body" v-pre>
<p>设变量 <span class="tex-math">X_1, X_2, X_3</span> 的相关系数矩阵为 <span class="tex-math tex-display">R = \begin{pmatrix}
1.00 &amp; 0.63 &amp; 0.45 \\
0.63 &amp; 1.00 &amp; 0.35 \\
0.45 &amp; 0.35 &amp; 1.00
\end{pmatrix},</span> <span class="tex-math">R</span> 的特征值和单位化特征向量分别为：<span class="tex-math">\lambda_1 = 1.96, \phi_1 = (0.63, 0.59, 0.51)^T</span>；<span class="tex-math">\lambda_2 = 0.68, \phi_2 = (-0.22, -0.49, 0.84)^T</span>；<span class="tex-math">\lambda_3 = 0.37, \phi_3 = (0.75, -0.64, -0.18)^T</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>取公共因子个数为 <span class="tex-math">2</span>，求因子载荷矩阵；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>计算变量共同度及公共因子的方差贡献，并说明其统计意义。</p>
</dd>
</dl>
<h2 class="unnumbered" id="五20-8-6-6-分">五、（<span class="tex-math">20 = 8 + 6 + 6</span> 分）</h2>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>写出多元情形下具有交互效应的两个因素的方差分析模型，并简述相应的假设检验问题；在一元情形下，将该方差分析模型表示为线性模型的形式。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>比较主成分分析与因子分析的异同点。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>简述费希尔判别法的基本思想。</p>
</dd>
</dl>
</div>

## 六、（12 分）

<div class="exam-body" v-pre>
<p>设抽取五个样品，每个样品只测一个指标，它们是 <span class="tex-math">1, 2, 3.5, 7, 9</span>，试用最短距离法对五个样品进行聚类。</p>
<div class="center">
<p>附：<span class="tex-math">F</span> 和 <span class="tex-math">t</span> 分布的部分上 <span class="tex-math">\alpha</span> 分位点：</p>
</div>
<p><span class="tex-math tex-display">\begin{array}{llll}
F_{3,16}(0.01) = 5.292, &amp; F_{3,17}(0.01) = 5.185, &amp; F_{3,18}(0.01) = 5.092, &amp; F_{3,19}(0.01) = 5.010 \\
F_{3,16}(0.05) = 3.239, &amp; F_{3,17}(0.05) = 3.197, &amp; F_{3,18}(0.05) = 3.160, &amp; F_{3,19}(0.05) = 3.127 \\
t_{16}(0.01) = 2.583, &amp; t_{17}(0.01) = 2.567, &amp; t_{18}(0.01) = 2.552, &amp; t_{19}(0.01) = 2.539 \\
t_{16}(0.05) = 1.746, &amp; t_{17}(0.05) = 1.740, &amp; t_{18}(0.05) = 1.734, &amp; t_{19}(0.05) = 1.729
\end{array}</span></p>
</div>
