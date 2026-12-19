---
title: "多元统计分析期末试卷及参考解答"
---

# 多元统计分析期末试卷及参考解答

<div class="exam-links">

[试题](/math/multivariate-statistical-analysis/undated-final) / [答案](/math/multivariate-statistical-analysis/undated-final-answers) / **试题+答案** · [下载 PDF（95 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/multivariate-statistical-analysis/pdf/undated-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/multivariate-statistical-analysis/latex/undated-final/undated-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">X = (X_1, X_2, X_3)' \sim N_3(\mu, \Sigma)</span>，其中 <span class="tex-math tex-display">\mu' = (2, -3, 1), \qquad
  \Sigma = \begin{pmatrix}
    1 &amp; 1 &amp; 1 \\
    1 &amp; 3 &amp; 2 \\
    1 &amp; 2 &amp; 2
  \end{pmatrix}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>试求 <span class="tex-math">3X_1 - 2X_2 + X_3</span> 的分布；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>构造向量 <span class="tex-math">a_{2\times 1}</span> 使 <span class="tex-math">X_2</span> 和 <span class="tex-math">X_2 - a'\begin{pmatrix} X_1 \\ X_3 \end{pmatrix}</span> 为独立的；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">Y_1 = X_1 - X_2,\ Y_2 = X_1 + X_2 + X_3</span>，求 <span class="tex-math">Y_1</span> 和 <span class="tex-math">Y_2</span> 的相关系数；</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>求条件分布 <span class="tex-math">(X_2 \mid X_1 = 2.5,\ X_3 = 1.5)</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">3X_1 - 2X_2 + X_3 = (3, -2, 1)X \sim N(\mu, \sigma^2)</span>，其中 <span class="tex-math">\mu = 13,\ \sigma^2 = 9</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">a' = (a_1, a_2)</span>，这样 <span class="tex-math">X_2 = (0, 1, 0)X,\ X_2 - a'\begin{pmatrix} X_1 \\ X_3 \end{pmatrix} = (-a_1, 1, -a_2)X</span>。要 <span class="tex-math">X_2</span> 和 <span class="tex-math">X_2 - a'\begin{pmatrix} X_1 \\ X_3 \end{pmatrix}</span> 相互独立，只需 <span class="tex-math">(0, 1, 0)\Sigma(-a_1, 1, -a_2)' = 0</span> 即可。即 <span class="tex-math">a_1, a_2</span> 满足 <span class="tex-math">a_1 + 2a_2 = 3</span>。故可取 <span class="tex-math">a_1 = 1,\ a_2 = 1</span>，即 <span class="tex-math">a' = (1, 1)</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math tex-display">Z = \begin{pmatrix} Y_1 \\ Y_2 \end{pmatrix}
      = \begin{pmatrix} X_1 - X_2 \\ X_1 + X_2 + X_3 \end{pmatrix}
      = \begin{pmatrix} 1 &amp; -1 &amp; 0 \\ 1 &amp; 1 &amp; 1 \end{pmatrix}
        \begin{pmatrix} X_1 \\ X_2 \\ X_3 \end{pmatrix}
      = AX,</span> 所以 <span class="tex-math">Z</span> 为二元正态分布 <span class="tex-math">N_2(\mu_Z, \Sigma_Z)</span>，其中均值为 <span class="tex-math tex-display">\mu_Z = A\mu
          = \begin{pmatrix} 1 &amp; -1 &amp; 0 \\ 1 &amp; 1 &amp; 1 \end{pmatrix}
            \begin{pmatrix} 2 \\ -3 \\ 1 \end{pmatrix}
          = \begin{pmatrix} 5 \\ 0 \end{pmatrix},</span> 协差阵为 <span class="tex-math tex-display">\Sigma_Z = A\Sigma A'
             = \begin{pmatrix} 1 &amp; -1 &amp; 0 \\ 1 &amp; 1 &amp; 1 \end{pmatrix}
               \begin{pmatrix}
                 1 &amp; 1 &amp; 1 \\
                 1 &amp; 3 &amp; 2 \\
                 1 &amp; 2 &amp; 2
               \end{pmatrix}
               \begin{pmatrix}
                 1 &amp; 1 \\
                 -1 &amp; 1 \\
                 0 &amp; 1
               \end{pmatrix}
             = \begin{pmatrix} 2 &amp; -3 \\ -3 &amp; 14 \end{pmatrix}.</span> 这样可算出 <span class="tex-math">Y_1</span> 与 <span class="tex-math">Y_2</span> 之间的相关系数为 <span class="tex-math tex-display">\rho_{Y_1 Y_2}
      = \frac{\operatorname{cov}(Y_1, Y_2)}{\sqrt{\operatorname{var}(Y_1)\operatorname{var}(Y_2)}}
      = \frac{-3}{\sqrt{2 \cdot 14}}
      = -0.567.</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{aligned}
      E(X_2 \mid X_1 = 2.5,\ X_3 = 1.5)
        &amp;= -3 + (0, 0)\begin{pmatrix} 1 &amp; 1 \\ 1 &amp; 2 \end{pmatrix}^{-1}
           \begin{pmatrix} 2.5 - 2 \\ 1.5 - 1 \end{pmatrix}
         = -2.5, \\
      \operatorname{Var}(X_2 \mid X_1 = 2.5,\ X_3 = 1.5)
        &amp;= 3 - (1, 2)\begin{pmatrix} 1 &amp; 1 \\ 1 &amp; 2 \end{pmatrix}^{-1}
           \begin{pmatrix} 1 \\ 2 \end{pmatrix}
         = 1.
    \end{aligned}</span> <span class="exam-errata">（勘误：原件第一式此处印作 <span class="tex-math">(0, 0)</span>，按后文计算实为 <span class="tex-math">(1, 2)</span>）</span></p>
<p>所以我们有 <span class="tex-math">(X_2 \mid X_1 = 2.5,\ X_3 = 1.5) \sim N(-2.5, 1)</span>。#</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>考虑三个总体的 Bayes 判别问题，设先验概率、误判损失以及密度函数在新的样本点 <span class="tex-math">x_0</span> 处的值如下表：</p>
<div class="center">
<table>
<tbody>
<tr>
<td colspan="2" style="text-align: center;"></td>
<td colspan="3" style="text-align: center;">真实总体</td>
</tr>
<tr>
<td colspan="2" style="text-align: center;"></td>
<td style="text-align: center;"><span class="tex-math">G_1</span></td>
<td style="text-align: center;"><span class="tex-math">G_2</span></td>
<td style="text-align: center;"><span class="tex-math">G_3</span></td>
</tr>
<tr>
<td style="text-align: center;">分</td>
<td style="text-align: center;"><span class="tex-math">G_1</span></td>
<td style="text-align: center;"><span class="tex-math">c(1 \mid 1) = 0</span></td>
<td style="text-align: center;"><span class="tex-math">c(1 \mid 2) = 500</span></td>
<td style="text-align: center;"><span class="tex-math">c(1 \mid 3) = 100</span></td>
</tr>
<tr>
<td style="text-align: center;"></td>
<td style="text-align: center;"><span class="tex-math">G_2</span></td>
<td style="text-align: center;"><span class="tex-math">c(2 \mid 1) = 10</span></td>
<td style="text-align: center;"><span class="tex-math">c(2 \mid 2) = 0</span></td>
<td style="text-align: center;"><span class="tex-math">c(2 \mid 3) = 50</span></td>
</tr>
<tr>
<td style="text-align: center;">类</td>
<td style="text-align: center;"><span class="tex-math">G_3</span></td>
<td style="text-align: center;"><span class="tex-math">c(3 \mid 1) = 50</span></td>
<td style="text-align: center;"><span class="tex-math">c(3 \mid 2) = 200</span></td>
<td style="text-align: center;"><span class="tex-math">c(3 \mid 3) = 0</span></td>
</tr>
<tr>
<td colspan="2" style="text-align: center;">先验概率</td>
<td style="text-align: center;"><span class="tex-math">q_1 = 0.05</span></td>
<td style="text-align: center;"><span class="tex-math">q_2 = 0.6</span></td>
<td style="text-align: center;"><span class="tex-math">q_3 = 0.35</span></td>
</tr>
<tr>
<td colspan="2" style="text-align: center;"><span class="tex-math">p_i(x_0)</span></td>
<td style="text-align: center;"><span class="tex-math">p_1(x_0) = 0.01</span></td>
<td style="text-align: center;"><span class="tex-math">p_2(x_0) = 0.85</span></td>
<td style="text-align: center;"><span class="tex-math">p_3(x_0) = 2</span></td>
</tr>
</tbody>
</table>
</div>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>利用 <span class="tex-math">\mathrm{ECM}</span> 最小的规则，应该把 <span class="tex-math">x_0</span> 判给哪一个总体？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若所有的误判损失相同，此时 <span class="tex-math">x_0</span> 应判给哪一个总体？并计算其后验概率，根据后验概率最大原则，<span class="tex-math">x_0</span> 应判给哪一个总体？</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">h_j(x) = \displaystyle\sum_{i=1}^{3} q_i p_i(x)\, c(j \mid i),\ j = 1, 2, 3</span>，分别算得 <span class="tex-math tex-display">\begin{align*}
    h_1(x_0) &amp;= q_2 p_2(x_0) c(1 \mid 2) + q_3 p_3(x_0) c(1 \mid 3)
              = 0.6 \times 0.85 \times 500 + 0.35 \times 2 \times 100 = 195, \\
    h_2(x_0) &amp;= q_1 p_1(x_0) c(2 \mid 1) + q_3 p_3(x_0) c(2 \mid 3)
              = 0.05 \times 0.01 \times 10 + 0.35 \times 2 \times 50 = 35, \\
    h_3(x_0) &amp;= q_1 p_1(x_0) c(3 \mid 1) + q_2 p_2(x_0) c(3 \mid 2)
              = 0.05 \times 0.01 \times 100 + 0.6 \times 0.85 \times 200 = 102.
\end{align*}</span> 故根据 <span class="tex-math">\mathrm{ECM}</span> 最小的规则，应把 <span class="tex-math">x_0</span> 判 <span class="tex-math">G_2</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若所有的误判损失都相等，记作 <span class="tex-math">c</span>，则我们可以计算得 <span class="tex-math tex-display">\begin{align*}
    h_1(x_0) &amp;= 0.6 \times 0.85 \times c + 0.35 \times 2 \times c = 1.21c, \\
    h_2(x_0) &amp;= 0.05 \times 0.01 \times c + 0.35 \times 2 \times c = 0.7005c, \\
    h_3(x_0) &amp;= 0.05 \times 0.01 \times c + 0.6 \times 0.85 \times c = 0.5105c.
\end{align*}</span> 故把 <span class="tex-math">x_0</span> 判 <span class="tex-math">G_3</span>。</p>
<p>现在来计算后验概率：<span class="tex-math">P(G_i \mid x) = q_i p_i(x) \Big/ \displaystyle\sum_{l=1}^{k} q_l p_l(x)</span> <span class="tex-math tex-display">\begin{align*}
    P(G_1 \mid x) &amp;= (0.05 \times 0.01) / (0.05 \times 0.01 + 0.6 \times 0.85 + 0.35 \times 2) = 0.0005 / 1.2105 \\
    P(G_2 \mid x) &amp;= (0.6 \times 0.85) / (0.05 \times 0.01 + 0.6 \times 0.85 + 0.35 \times 2) = 0.51 / 1.2105 \\
    P(G_3 \mid x) &amp;= (0.35 \times 2) / (0.05 \times 0.01 + 0.6 \times 0.85 + 0.35 \times 2) = 0.7 / 1.2105
\end{align*}</span> 故把 <span class="tex-math">x_0</span> 判 <span class="tex-math">G_3</span>。#</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>对标准化变量 <span class="tex-math">Z_1, Z_2</span> 和 <span class="tex-math">Z_3</span>，相关阵为 <span class="tex-math tex-display">R = \begin{pmatrix}
    1.0 &amp; 0.63 &amp; 0.45 \\
    0.63 &amp; 1.0 &amp; 0.35 \\
    0.45 &amp; 0.35 &amp; 1.0
  \end{pmatrix}</span> 算得 <span class="tex-math">R</span> 的特征根和特征向量为 <span class="tex-math tex-display">\begin{alignat*}
{2}
  \lambda_1 &amp;= 1.96, &amp;\qquad e_1' &amp;= (0.625,\ 0.593,\ 0.507); \\
  \lambda_2 &amp;= 0.68, &amp;\qquad e_2' &amp;= (-0.219,\ -0.491,\ 0.843); \\
  \lambda_3 &amp;= 0.36, &amp;\qquad e_1' &amp;= (0.749,\ -0.638,\ -0.177).
\end{alignat*}</span> <span class="exam-errata">（勘误：原件第三行印作 <span class="tex-math">e_1'</span>，应为 <span class="tex-math">e_3'</span>）</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>考虑 <span class="tex-math">m = 1</span> 正交因子模型，用主成分法估计因子载荷阵 <span class="tex-math">A</span> 和特殊方差阵 <span class="tex-math">\Psi</span>。并把估计值代入写出正交因子模型。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若考虑 <span class="tex-math">m = 2</span> 正交因子模型，做 (1) 要求的问题。并求两个公因子所能解释的总方差的比例是多少？</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math tex-display">\widehat{A} = \sqrt{\lambda_1}\, e_1
                = \sqrt{1.96}\begin{pmatrix} 0.625 \\ 0.593 \\ 0.507 \end{pmatrix}
                = \begin{pmatrix} 0.875 \\ 0.830 \\ 0.710 \end{pmatrix},</span> <span class="tex-math tex-display">\widehat{A}\widehat{A}' = \begin{pmatrix}
      0.766 &amp; 0.726 &amp; 0.621 \\
      0.726 &amp; 0.689 &amp; 0.589 \\
      0.621 &amp; 0.589 &amp; 0.504
    \end{pmatrix}, \qquad
    \widehat{\Psi} = \operatorname{diag}(R - \widehat{A}\widehat{A}') = \begin{pmatrix}
      0.234 &amp; 0 &amp; 0 \\
      0 &amp; 0.311 &amp; 0 \\
      0 &amp; 0 &amp; 0.496
    \end{pmatrix}.</span> 把估计值代入因子模型为 <span class="tex-math tex-display">\begin{cases}
      Z_1 = 0.875 F_1 + \epsilon_1 \\
      Z_2 = 0.830 F_1 + \epsilon_2 \\
      Z_3 = 0.710 F_1 + \epsilon_3
    \end{cases}</span> 且满足 <span class="tex-math tex-display">\left\{
    \begin{aligned}
      &amp;E(F) = 0,\quad \operatorname{cov}(F_1) = 1 \\
      &amp;E(\varepsilon) = (0, 0, 0)',\quad \operatorname{cov}(\varepsilon) = \Psi = \operatorname{diag}(0.234, 0.311, 0.496) \\
      &amp;\operatorname{cov}(\varepsilon, F_1) = 0
    \end{aligned}
    \right.,</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math tex-display">\widehat{A} = (\sqrt{\lambda_1}\, e_1,\ \sqrt{\lambda_2}\, e_2)
                = \begin{pmatrix}
                    0.875 &amp; -0.181 \\
                    0.830 &amp; -0.405 \\
                    0.710 &amp; 0.695
                  \end{pmatrix},</span> <span class="tex-math tex-display">\widehat{A}\widehat{A}' = \begin{pmatrix}
      0.798 &amp; 0.804 &amp; 0.489 \\
      0.804 &amp; 0.853 &amp; 0.308 \\
      0.489 &amp; 0.308 &amp; 0.987
    \end{pmatrix}, \qquad
    \widehat{\Psi} = \operatorname{diag}(R - \widehat{A}\widehat{A}') = \begin{pmatrix}
      0.202 &amp; 0 &amp; 0 \\
      0 &amp; 0.147 &amp; 0 \\
      0 &amp; 0 &amp; 0.013
    \end{pmatrix}.</span> 把估计值代入因子模型为<span class="exam-errata">（勘误：原件此处各方程末项前漏印 <span class="tex-math">+</span> 号）</span> <span class="tex-math tex-display">\begin{cases}
      Z_1 = 0.875 F_1 - 0.181 F_2 \epsilon_1 \\
      Z_2 = 0.830 F_1 - 0.405 F_2 \epsilon_2 \\
      Z_3 = 0.710 F_1 + 0.695 F_2 \epsilon_3
    \end{cases}</span> 且满足<span class="exam-errata">（勘误：原件此处印作 <span class="tex-math">0.108</span>，按上文 <span class="tex-math">\Psi</span> 对角元应为 <span class="tex-math">0.202</span>）</span> <span class="tex-math tex-display">\left\{
    \begin{aligned}
      &amp;E(F) = 0,\quad \operatorname{cov}(F_1) = 1 \\
      &amp;E(\varepsilon) = (0, 0, 0)',\quad \operatorname{cov}(\varepsilon) = \Psi = \operatorname{diag}(0.108, 0.147, 0.013) \\
      &amp;\operatorname{cov}(\varepsilon, F_1) = 0
    \end{aligned}
    \right.,</span></p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>五个样本两两之间的距离矩阵是 <span class="tex-math tex-display">D_0 = \begin{array}{c|ccccc}
&amp; 1 &amp; 2 &amp; 3  &amp; 4 &amp; 5 \\
\hline
1 &amp; 0 &amp;   &amp;    &amp;   &amp; \\
2 &amp; 4 &amp; 0 &amp;    &amp;   &amp; \\
3 &amp; 6 &amp; 9 &amp; 0  &amp;   &amp; \\
4 &amp; 1 &amp; 7 &amp; 10 &amp; 0 &amp; \\
5 &amp; 6 &amp; 3 &amp; 5  &amp; 8 &amp; 0 \\
\end{array}</span> 试用最短距离法将这五个样本进行分类。</p>
<p><strong>【解答】</strong> </p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"></th>
<th style="text-align: center;"><span class="tex-math">G_1</span></th>
<th style="text-align: center;"><span class="tex-math">G_2</span></th>
<th style="text-align: center;"><span class="tex-math">G_3</span></th>
<th style="text-align: center;"><span class="tex-math">G_4</span></th>
<th style="text-align: center;"><span class="tex-math">G_5</span></th>
<th style="text-align: center;"><span class="tex-math">G_6 = \{G_1, G_4\}</span></th>
<th style="text-align: center;"><span class="tex-math">G_7 = \{G_2, G_5\}</span></th>
<th style="text-align: center;"><span class="tex-math">G_8 = \{G_6, G_7\}</span></th>
<th style="text-align: center;"><span class="tex-math">G_9\{G_3, G_8\}</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">G_1</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">G_2</span></td>
<td style="text-align: center;"><span class="tex-math">4</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">G_3</span></td>
<td style="text-align: center;"><span class="tex-math">6</span></td>
<td style="text-align: center;"><span class="tex-math">9</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">G_4</span></td>
<td style="text-align: center;"><span class="tex-math">\mathbf{1}</span></td>
<td style="text-align: center;"><span class="tex-math">7</span></td>
<td style="text-align: center;"><span class="tex-math">10</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">G_5</span></td>
<td style="text-align: center;"><span class="tex-math">6</span></td>
<td style="text-align: center;"><span class="tex-math">\mathbf{3}</span></td>
<td style="text-align: center;"><span class="tex-math">5</span></td>
<td style="text-align: center;"><span class="tex-math">8</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">G_6</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">4</span></td>
<td style="text-align: center;"><span class="tex-math">6</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">6</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">G_7</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">5</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">\mathbf{4}</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">G_8</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">\mathbf{5}</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">G_8</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
</tr>
</tbody>
</table>
</div>
<p><span class="exam-errata">（勘误：原件表头末列印作 <span class="tex-math">G_9\{G_3, G_8\}</span>（漏“<span class="tex-math">=</span>”），末行印作 <span class="tex-math">G_8</span>，实为 <span class="tex-math">G_9</span>）</span></p>
<p>将上述并类过程画成系统聚类图如下：<span class="exam-note">（注：原件此处未附系统聚类图）</span></p>
<p>这样若取阈值 <span class="tex-math">T = 3.5</span>，则分成三类 <span class="tex-math">\{1, 4\}, \{2, 5\}, \{3\}</span>。但若取阈值 <span class="tex-math">T = 4.2</span>，则分成两类 <span class="tex-math">\{1, 4, 2, 5\}, \{3\}</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">X = (X_1, X_2, X_3)'</span> 的协差阵为 <span class="tex-math tex-display">\Sigma = \begin{pmatrix}
    \sigma^2 &amp; \sigma^2 \rho &amp; 0 \\
    \sigma^2 \rho &amp; \sigma^2 &amp; \sigma^2 \rho \\
    0 &amp; \sigma^2 \rho &amp; \sigma^2
  \end{pmatrix}, \qquad
  -\frac{1}{\sqrt{2}} &lt; \rho &lt; \frac{1}{\sqrt{2}}.</span> 试求三个主成分及每个主成分的方差贡献率。</p>
<p><strong>【解答】</strong> （原卷未附本题解答。）</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>求 <span class="tex-math">\mu_1</span> 和 <span class="tex-math">\mu_1 - \mu_2</span> 的同时区间（Bonferroni 方法）和联合置信区间（<span class="tex-math">\alpha = 0.05</span>），其中样本观察矩阵为 <span class="tex-math tex-display">X = \begin{pmatrix} X_1' \\ X_2' \\ X_3' \\ X_4' \end{pmatrix}
    = \begin{pmatrix}
        3 &amp; 6 \\
        4 &amp; 4 \\
        5 &amp; 7 \\
        4 &amp; 7
      \end{pmatrix}.</span> （<span class="tex-math">F_{2,2}(0.05) = 19,\quad t_3(0.0125) = 4.1765</span>）</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\overline{X} = \frac{1}{4}\sum_{k=1}^{4} X_i = \begin{pmatrix} 4 \\ 6 \end{pmatrix}, \qquad
  A = \sum_{k=1}^{4} (X_i - \overline{X})(X_i - \overline{X})' = \begin{pmatrix} 2 &amp; 1 \\ 1 &amp; 6 \end{pmatrix}.</span> <span class="tex-math tex-display">\mu_1 = (1, 0)\begin{pmatrix} \mu_1 \\ \mu_2 \end{pmatrix} := a_1'\mu, \qquad
  \mu_1 - \mu_2 = (1, -1)\begin{pmatrix} \mu_1 \\ \mu_2 \end{pmatrix} := a_2'\mu.</span> 联合置信区间为（<span class="tex-math">n = 4,\ p = 2</span>）： <span class="tex-math tex-display">\begin{align*}
  \mu_1 &amp;\in a_1'\overline{X} \pm \sqrt{\frac{p}{n(n-p)} F_{p, n-p}(\alpha)\, a_1' A a_1} \\
        &amp;= (1, 0)\begin{pmatrix} 4 \\ 6 \end{pmatrix}
           \pm \sqrt{\frac{2}{2 \cdot 4} F_{2,2}(0.05) \cdot 2}
         = 4 \pm 3.08 = (0.92, 7.08) \\
  \mu_1 - \mu_2 &amp;\in a_2'\overline{X} \pm \sqrt{\frac{p}{n(n-p)} F_{p, n-p}(\alpha)\, a_2' A a_2} \\
        &amp;= (1, -1)\begin{pmatrix} 4 \\ 6 \end{pmatrix}
           \pm \sqrt{\frac{2}{2 \cdot 4} F_{2,2}(0.05) \cdot 6}
         = -2 \pm 5.34 = (-7.34, 3.34)
\end{align*}</span></p>
<p>同时置信区间为： <span class="tex-math tex-display">\begin{align*}
  \mu_1 &amp;\in a_1'\overline{X} \pm t_{n-1}(\alpha / 2k)\sqrt{a_1' A a_1} / \sqrt{n(n-1)} \\
        &amp;= 4 \pm t_3(0.0125)\sqrt{a_{11}} / \sqrt{4 \cdot 3}
         = 4 \pm 1.705 = (2.295, 5.705), \\
  \mu_1 - \mu_2 &amp;\in a_2'\overline{X} \pm t_{n-1}(\alpha / 2k)\sqrt{a_2' A a_2} / \sqrt{n(n-1)} \\
        &amp;= -2 \pm t_3(0.0125)\sqrt{6} / \sqrt{4 \cdot 3}
         = -2 \pm 2.953 = (-4.953, 0.953),
\end{align*}</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>简要回答：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>Wishart 分布和 Wilks 分布的定义；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">T^2</span> 分布。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>Wishart 分布：设 <span class="tex-math">X_i = (X_{i1}, \cdots, X_{ip})' \sim N_p(\mu_i, \Sigma),\ i = 1, \cdots, n</span>，且相互独立，则由 <span class="tex-math">X_i,\ i = 1, \cdots, n</span> 组成的随机矩阵 <span class="tex-math tex-display">W_{p \times p} = \sum_{i=1}^{n} X_i X_i'.</span> <span class="tex-math">W</span> 的分布为非中心的 Wishart 分布，记为 <span class="tex-math">W_p(n, \Sigma, \Delta)</span>，其中 <span class="tex-math">\Delta = \displaystyle\sum_{i=1}^{n} \mu_i \mu_i'</span>。</p>
<p>Wilks 分布：若 <span class="tex-math">A \sim W_p(n, \Sigma)</span> 与 <span class="tex-math">B \sim W_p(m, \Sigma)</span> 独立，<span class="tex-math">n &gt; p,\ m &gt; p,\ \Sigma &gt; 0</span>，则称 <span class="tex-math tex-display">\Lambda = \frac{|A|}{|A + B|}</span> 服从 Wilks 分布，记作 <span class="tex-math">\Lambda \sim \Lambda_{p, n, m}</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>Hotelling <span class="tex-math">T^2</span> 分布：设 <span class="tex-math">A \sim W_p(n, I_p)</span> 与 <span class="tex-math">\mu \sim N_p(\mu, I_p)</span> 独立，<span class="tex-math">n &gt; p</span>，称 <span class="tex-math tex-display">T^2 = n \mu' A^{-1} \mu</span> 为服从非中心的 Hotelling <span class="tex-math">T^2</span> 分布，记作 <span class="tex-math">T^2 \sim T^2_{p, n, \mu}</span>。若 <span class="tex-math">\mu = 0</span>，称 <span class="tex-math">T^2</span> 服从（中心）的 <span class="tex-math">T^2</span> 分布，记作 <span class="tex-math">T^2 \sim T_{p, n}</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>
