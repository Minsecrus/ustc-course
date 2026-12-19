---
title: "2015 年秋季学期多元统计分析期末试卷及参考解答"
---

# 2015 年秋季学期多元统计分析期末试卷及参考解答

<div class="exam-links">

[试题](/math/multivariate-statistical-analysis/2015-fall-final) / [答案](/math/multivariate-statistical-analysis/2015-fall-final-answers) / **试题+答案** · [下载 PDF（103 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/multivariate-statistical-analysis/pdf/2015-fall-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/multivariate-statistical-analysis/latex/2015-fall-final/2015-fall-final.tex)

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
<p><strong>【解答】</strong> <span class="tex-math tex-display">X_2 \sim N(1, 13).</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">Y = 2X_1 - X_2 + 3X_3</span> 的分布；</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\because\; \begin{pmatrix} Y_1 \\ Y_2 \\ Y \end{pmatrix}
&amp;= \begin{pmatrix} 1 &amp; 1 &amp; 1 \\ 1 &amp; -1 &amp; 2 \\ 2 &amp; -1 &amp; 3 \end{pmatrix}
\begin{pmatrix} X_1 \\ X_2 \\ X_3 \end{pmatrix}, \\
\therefore\; E\begin{pmatrix} Y_1 \\ Y_2 \\ Y \end{pmatrix}
&amp;= \begin{pmatrix} 1 &amp; 1 &amp; 1 \\ 1 &amp; -1 &amp; 2 \\ 2 &amp; -1 &amp; 3 \end{pmatrix}
\begin{pmatrix} 3 \\ 1 \\ 4 \end{pmatrix}
= \begin{pmatrix} 8 \\ 10 \\ 17 \end{pmatrix}, \\
\therefore\; \operatorname{Cov}\begin{pmatrix} Y_1 \\ Y_2 \\ Y \end{pmatrix}
&amp;= \begin{pmatrix} 1 &amp; 1 &amp; 1 \\ 1 &amp; -1 &amp; 2 \\ 2 &amp; -1 &amp; 3 \end{pmatrix}
\begin{pmatrix} 6 &amp; 1 &amp; -2 \\ 1 &amp; 13 &amp; 4 \\ -2 &amp; 4 &amp; 4 \end{pmatrix}
\begin{pmatrix} 1 &amp; 1 &amp; 1 \\ 1 &amp; -1 &amp; 2 \\ 2 &amp; -1 &amp; 3 \end{pmatrix}^T
= \begin{pmatrix} 29 &amp; -1 &amp; 10 \\ -1 &amp; 9 &amp; 12 \\ 10 &amp; 12 &amp; 21 \end{pmatrix}.
\end{align*}</span> 因此 <span class="tex-math">Y \sim N(17, 21)</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求 <span class="tex-math">Y_1 = X_1 + X_2 + X_3</span> 和 <span class="tex-math">Y_2 = X_1 - X_2 + 2X_3</span> 的联合分布；</p>
<p><strong>【解答】</strong> 由 (2) 得 <span class="tex-math tex-display">\begin{pmatrix} Y_1 \\ Y_2 \end{pmatrix}
\sim N_2\left(
\begin{pmatrix} 8 \\ 10 \end{pmatrix},
\begin{pmatrix} 29 &amp; -1 \\ -1 &amp; 9 \end{pmatrix}
\right).</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>求 <span class="tex-math">X_1, X_3</span> 和 <span class="tex-math">\frac{1}{2}(X_1 + X_2)</span> 的联合分布；</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\because\; \begin{pmatrix} X_1 \\ X_3 \\ \frac{1}{2}(X_1 + X_2) \end{pmatrix}
&amp;= \begin{pmatrix} 1 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; 1 \\ \frac{1}{2} &amp; \frac{1}{2} &amp; 0 \end{pmatrix}
\begin{pmatrix} X_1 \\ X_2 \\ X_3 \end{pmatrix}, \\
\therefore\; E\begin{pmatrix} X_1 \\ X_3 \\ \frac{1}{2}(X_1 + X_2) \end{pmatrix}
&amp;= \begin{pmatrix} 1 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; 1 \\ \frac{1}{2} &amp; \frac{1}{2} &amp; 0 \end{pmatrix}
\begin{pmatrix} 3 \\ 1 \\ 4 \end{pmatrix}
= \begin{pmatrix} 3 \\ 4 \\ 2 \end{pmatrix}, \\
\therefore\; \operatorname{Cov}\begin{pmatrix} X_1 \\ X_3 \\ \frac{1}{2}(X_1 + X_2) \end{pmatrix}
&amp;= \begin{pmatrix} 1 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; 1 \\ \frac{1}{2} &amp; \frac{1}{2} &amp; 0 \end{pmatrix}
\begin{pmatrix} 6 &amp; 1 &amp; -2 \\ 1 &amp; 13 &amp; 4 \\ -2 &amp; 4 &amp; 4 \end{pmatrix}
\begin{pmatrix} 1 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; 1 \\ \frac{1}{2} &amp; \frac{1}{2} &amp; 0 \end{pmatrix}^T
= \begin{pmatrix} 6 &amp; -2 &amp; \frac{7}{2} \\ -2 &amp; 4 &amp; 1 \\ \frac{7}{2} &amp; 1 &amp; \frac{21}{4} \end{pmatrix}.
\end{align*}</span> 因此 <span class="tex-math tex-display">\begin{pmatrix} X_1 \\ X_3 \\ \frac{1}{2}(X_1 + X_2) \end{pmatrix}
\sim N_3\left(
\begin{pmatrix} 3 \\ 4 \\ 2 \end{pmatrix},
\begin{pmatrix} 6 &amp; -2 &amp; \frac{7}{2} \\ -2 &amp; 4 &amp; 1 \\ \frac{7}{2} &amp; 1 &amp; \frac{21}{4} \end{pmatrix}
\right).</span></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>求给定 <span class="tex-math">X_1 = x_1, X_2 = x_2</span> 的条件下，<span class="tex-math">X_3</span> 的条件分布；</p>
<p><strong>【解答】</strong> 因为 <span class="tex-math tex-display">\begin{align*}
E(X^{(2)} \mid X^{(1)}) &amp;= \mu^{(2)} + \Sigma_{21}\Sigma_{11}^{-1}(X^{(1)} - \mu^{(1)}), \\
\operatorname{Cov}(X^{(2)} \mid X^{(1)}) &amp;= \Sigma_{22.1} = \Sigma_{22} - \Sigma_{21}\Sigma_{11}^{-1}\Sigma_{12},
\end{align*}</span> 所以 <span class="tex-math tex-display">\begin{align*}
E(X_3 \mid X_1 = x_1, X_2 = x_2)
&amp;= 4 + (-2, 4)\begin{pmatrix} 6 &amp; 1 \\ 1 &amp; 13 \end{pmatrix}^{-1}
\begin{pmatrix} x_1 - 3 \\ x_2 - 1 \end{pmatrix}
= \frac{1}{77}(-30x_1 + 26x_2 + 372), \\
\operatorname{Cov}(X_3 \mid X_1 = x_1, X_2 = x_2)
&amp;= 4 - (-2, 4)\begin{pmatrix} 6 &amp; 1 \\ 1 &amp; 13 \end{pmatrix}^{-1}
\begin{pmatrix} -2 \\ 4 \end{pmatrix}
= \frac{144}{77}.
\end{align*}</span> 因此 <span class="tex-math tex-display">(X_3 \mid X_1 = x_1, X_2 = x_2) \sim N\left(\frac{1}{77}(-30x_1 + 26x_2 + 372), \frac{144}{77}\right).</span></p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>求给定 <span class="tex-math">Y_1 = y_1, Y_2 = y_2</span> 的条件下，<span class="tex-math">Y</span> 的条件分布。</p>
<p><strong>【解答】</strong> 因为 <span class="tex-math tex-display">\begin{pmatrix} Y_1 \\ Y_2 \\ Y \end{pmatrix}
\sim N_3\left(
\begin{pmatrix} 8 \\ 10 \\ 17 \end{pmatrix},
\begin{pmatrix} 29 &amp; -1 &amp; 10 \\ -1 &amp; 9 &amp; 12 \\ 10 &amp; 12 &amp; 21 \end{pmatrix}
\right),</span> 所以 <span class="tex-math tex-display">\begin{align*}
E(Y \mid Y_1 = y_1, Y_2 = y_2)
&amp;= 17 + (10, 12)\begin{pmatrix} 29 &amp; -1 \\ -1 &amp; 9 \end{pmatrix}^{-1}
\begin{pmatrix} y_1 - 8 \\ y_2 - 10 \end{pmatrix} \\
&amp;= \frac{1}{130}(51y_1 + 179y_2 + 12), \\
\operatorname{Cov}(Y \mid Y_1 = y_1, Y_2 = y_2)
&amp;= 21 - (10, 12)\begin{pmatrix} 29 &amp; -1 \\ -1 &amp; 9 \end{pmatrix}^{-1}
\begin{pmatrix} 10 \\ 12 \end{pmatrix}
= \frac{36}{65}.
\end{align*}</span> 因此 <span class="tex-math tex-display">(Y \mid Y_1 = y_1, Y_2 = y_2) \sim N\left(\frac{1}{130}(51y_1 + 179y_2 + 12), \frac{36}{65}\right).</span></p>
</dd>
</dl>
</div>

## 二、（14 分）

<div class="exam-body" v-pre>
<p>已知 <span class="tex-math">Y</span> 是一个随机变量，<span class="tex-math">X</span> 是 <span class="tex-math">p</span> 维随机向量，设 <span class="tex-math">(Y, X^T)^T</span> 的期望和协方差矩阵分别为 <span class="tex-math">(\mu_y, \mu_x^T)^T</span> 和 <span class="tex-math tex-display">\begin{pmatrix}
\sigma_{yy} &amp; \sigma_{yx} \\
\sigma_{xy} &amp; \Sigma_{xx}
\end{pmatrix}</span> 求使得 <span class="tex-math">E[Y - (\beta_0 + \beta^T X)]^2</span> 达到最小的 <span class="tex-math">\beta_0</span> 和 <span class="tex-math">\beta</span>，并给出此最小值。</p>
<p><strong>【解答】</strong> 经计算可得： <span class="tex-math tex-display">\begin{align*}
E[Y - (\beta_0 + \beta^T X)]^2
&amp;= \beta_0^2 + \beta^T(\Sigma_{xx} + \mu_x \mu_x^T)\beta + 2\beta_0 \beta^T \mu_x - 2(\beta_0 \mu_y + \beta^T \sigma_{xy} + \beta^T \mu_x \mu_y) \\
&amp;\quad + \sigma_{yy} + \mu_y^2
\end{align*}</span> 上式右边记为 <span class="tex-math">f(\beta_0, \beta)</span>，对 <span class="tex-math">\beta_0</span> 和 <span class="tex-math">\beta</span> 求导并令其为 <span class="tex-math">0</span> 可得： <span class="tex-math tex-display">\begin{cases}
\dfrac{\partial f}{\partial \beta_0} = 2\beta_0 + 2\beta^T - 2\mu_y = 0, \\[8pt]
\dfrac{\partial f}{\partial \beta} = 2(\Sigma_{xx} + \mu_x \mu_x^T)\beta + 2\beta_0 \mu_x - 2\sigma_{xy} - 2\mu_x \mu_y = 0.
\end{cases}</span> <span class="exam-errata">（勘误：第一式原文漏写 <span class="tex-math">\mu_x</span>，应为 <span class="tex-math">2\beta_0 + 2\beta^T \mu_x - 2\mu_y = 0</span>。）</span></p>
<p>解此方程组可得： <span class="tex-math tex-display">\begin{cases}
\beta_0 = \mu_y - \sigma_{yx}\Sigma_{xx}^{-1}\mu_x, \\
\beta = \Sigma_{xx}^{-1}\sigma_{xy}.
\end{cases}</span> 将 <span class="tex-math">\beta_0</span> 和 <span class="tex-math">\beta</span> 代入 <span class="tex-math">f(\beta_0, \beta)</span> 得： <span class="tex-math tex-display">\min_{\beta_0, \beta} E[Y - (\beta_0 + \beta^T X)]^2 = \sigma_{yy} - \sigma_{yx}\Sigma_{xx}^{-1}\sigma_{xy}.</span></p>
</div>

## 三、（14 分）

<div class="exam-body" v-pre>
<p>人的出汗多少与人体内钠和钾的含量有一定的关系，今测 <span class="tex-math">20</span> 名健康成年女性的出汗多少（<span class="tex-math">X_1</span>）、钠的含量（<span class="tex-math">X_2</span>）和钾（<span class="tex-math">X_3</span>），样本均值向量和样本协方差矩阵分别为：<span class="tex-math">\bar{X} = (4.64, 45.4, 9.965)^T</span> 和 <span class="tex-math tex-display">S = \begin{pmatrix}
55.764 &amp; 177.59 &amp; -32.374 \\
177.59 &amp; 3795.98 &amp; -107.16 \\
-32.374 &amp; -107.16 &amp; 68.9255
\end{pmatrix}</span> 试在水平 <span class="tex-math">\alpha = 0.05</span> 下检验 <span class="tex-math">H_0: \mu = \mu_0 = (4, 50, 10)^T</span>，<span class="tex-math">H_1: \mu \ne \mu_0</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">T^2 = n(\bar{x} - \mu_0)' S^{-1}(\bar{x} - \mu_0) \sim \frac{(n-1)p}{n-p} F_{p, n-p}.</span> 其中 <span class="tex-math">n = 20, p = 3</span>，代入计算得 <span class="tex-math tex-display">T^2 = 0.4715.</span> <span class="exam-errata">（勘误：按题干所给 <span class="tex-math">\bar{X}, S</span> 直接计算 <span class="tex-math">n(\bar{x}-\mu_0)^T S^{-1}(\bar{x}-\mu_0) \approx 0.4627</span>；另注所给 <span class="tex-math">S</span> 数值量级与离差阵相近，若 <span class="tex-math">S</span> 实为离差阵则还应乘 <span class="tex-math">(n-1)</span>，得 <span class="tex-math">T^2 \approx 8.7914</span>，均小于临界值 <span class="tex-math">10.7194</span>。）</span> <span class="tex-math tex-display">\frac{(n-1)p}{n-p} F_{p, n-p}(\alpha) = \frac{19 \times 3}{17} F_{3,17}(0.05) = 10.7194.</span> 因此 <span class="tex-math">T^2 &lt; \dfrac{(n-1)p}{n-p} F_{p, n-p}(\alpha)</span>，接受原假设。</p>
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
<p><strong>【解答】</strong> 因子载荷矩阵 <span class="tex-math tex-display">L = (\sqrt{\lambda_1}\phi_1, \sqrt{\lambda_2}\phi_2)
= \begin{pmatrix}
0.882 &amp; -0.181 \\
0.826 &amp; -0.404 \\
0.714 &amp; 0.693
\end{pmatrix}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>计算变量共同度及公共因子的方差贡献，并说明其统计意义。</p>
<p><strong>【解答】</strong> 共性方差： <span class="tex-math tex-display">\begin{align*}
h_1^2 &amp;= 0.882^2 + 0.181^2 = 0.811, \\
h_2^2 &amp;= 0.826^2 + 0.404^2 = 0.845, \\
h_3^2 &amp;= 0.714^2 + 0.693^2 = 0.969.
\end{align*}</span> <span class="exam-errata">（勘误：<span class="tex-math">h_3^2</span> 原文计算有误，<span class="tex-math">0.714^2 + 0.693^2 \approx 0.990</span>。）</span></p>
<p>第 <span class="tex-math">1</span> 个因子的贡献：<span class="tex-math">\dfrac{\lambda_1}{p} = \dfrac{1.96}{3} = 0.653</span>；</p>
<p>第 <span class="tex-math">2</span> 个因子的贡献：<span class="tex-math">\dfrac{\lambda_2}{p} = \dfrac{0.68}{3} = 0.227</span>。</p>
<p>其统计意义是用少数几个公共因子解释协方差的结构，当后 <span class="tex-math">p - m</span> 个特征值较小时可以略去它们对方差的贡献。</p>
</dd>
</dl>
<h2 class="unnumbered" id="五20-8-6-6-分">五、（<span class="tex-math">20 = 8 + 6 + 6</span> 分）</h2>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>写出多元情形下具有交互效应的两个因素的方差分析模型，并简述相应的假设检验问题；在一元情形下，将该方差分析模型表示为线性模型的形式。</p>
<p><strong>【解答】</strong> 两因素方差分析模型： <span class="tex-math tex-display">y_{ijk} = \mu + \alpha_i + \beta_j + \gamma_{ij} + \varepsilon_{ijk}, \quad i = 1, \ldots, a, \quad j = 1, \ldots, b, \quad k = 1, \ldots, c.</span> <span class="exam-note">（注：原参考解答未写出相应的假设检验问题及一元情形下的线性模型形式。）</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>比较主成分分析与因子分析的异同点。</p>
<p><strong>【解答】</strong> 可以把因子分析看作是主成分分析的一个扩充，两者都力图逼近协方差矩阵。然而基于因子分析模型的近似是更为精细的，因子分析的主要问题是数据是否与一个规定的结构一致。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>简述费希尔判别法的基本思想。</p>
<p><strong>【解答】</strong> 将多元观测值 <span class="tex-math">x</span> 变换成一元观测值 <span class="tex-math">y</span>，使得由总体 <span class="tex-math">\pi_1</span> 和 <span class="tex-math">\pi_2</span> 导出的 <span class="tex-math">y</span> 尽可能地分开。</p>
</dd>
</dl>
</div>

## 六、（12 分）

<div class="exam-body" v-pre>
<p>设抽取五个样品，每个样品只测一个指标，它们是 <span class="tex-math">1, 2, 3.5, 7, 9</span>，试用最短距离法对五个样品进行聚类。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">D =
\begin{array}{r}
1 \\ 2 \\ 3 \\ 4 \\ 5
\end{array}
\begin{bmatrix}
0 &amp; &amp; &amp; &amp; \\
1 &amp; 0 &amp; &amp; &amp; \\
2.5 &amp; 1.5 &amp; 0 &amp; &amp; \\
6 &amp; 5 &amp; 3.5 &amp; 0 &amp; \\
8 &amp; 7 &amp; 5.5 &amp; 2.5 &amp; 0
\end{bmatrix}</span> <span class="exam-errata">（勘误：初始距离矩阵中 <span class="tex-math">d_{54} = 2.5</span> 有误，按数据 <span class="tex-math">|9 - 7| = 2</span>，下文各步距离矩阵均已按 <span class="tex-math">2</span> 计算。）</span></p>
<p>由于 <span class="tex-math">\min_{i,k}(d_{ik}) = d_{12} = 1</span>，所以对象 <span class="tex-math">1</span> 和 <span class="tex-math">2</span> 合并形成聚类 <span class="tex-math">(12)</span>。 <span class="tex-math tex-display">\begin{align*}
d_{(12)3} &amp;= \min\{d_{13}, d_{23}\} = \min\{2.5, 1.5\} = 1.5, \\
d_{(12)4} &amp;= \min\{d_{14}, d_{24}\} = \min\{6, 5\} = 5, \\
d_{(12)3} &amp;= \min\{d_{15}, d_{25}\} = \min\{8, 7\} = 7.
\end{align*}</span> <span class="exam-errata">（勘误：第三式左端原文下标有误，应为 <span class="tex-math">d_{(12)5}</span>。）</span></p>
<p>新的距离矩阵为： <span class="tex-math tex-display">\begin{array}{r}
(12) \\ 3 \\ 4 \\ 5
\end{array}
\begin{bmatrix}
0 &amp; &amp; &amp; \\
1.5 &amp; 0 &amp; &amp; \\
5 &amp; 3.5 &amp; 0 &amp; \\
7 &amp; 5.5 &amp; 2 &amp; 0
\end{bmatrix}</span> 将 <span class="tex-math">(12)</span> 和 <span class="tex-math">3</span> 聚类为 <span class="tex-math">(123)</span>： <span class="tex-math tex-display">\begin{align*}
d_{(123)4} &amp;= \min\{d_{(12)4}, d_{34}\} = \min\{5, 3.5\} = 3.5, \\
d_{(123)5} &amp;= \min\{d_{(12)5}, d_{35}\} = \min\{7, 5.5\} = 5.5.
\end{align*}</span> 新的距离矩阵为： <span class="tex-math tex-display">\begin{array}{r}
(123) \\ 4 \\ 5
\end{array}
\begin{bmatrix}
0 &amp; &amp; \\
3.5 &amp; 0 &amp; \\
5.5 &amp; 2 &amp; 0
\end{bmatrix}</span> 将 <span class="tex-math">4</span> 和 <span class="tex-math">5</span> 聚类为 <span class="tex-math">(45)</span>： <span class="tex-math tex-display">d_{(123)(45)} = \min\{d_{(123)4}, d_{(123)5}\} = \min\{3.5, 5.5\} = 3.5.</span> 最终的距离矩阵变为： <span class="tex-math tex-display">\begin{array}{r}
(123) \\ (45)
\end{array}
\begin{bmatrix}
0 &amp; \\
3.5 &amp; 0
\end{bmatrix}</span> 最后聚为一类 <span class="tex-math">(12345)</span>。</p>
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
