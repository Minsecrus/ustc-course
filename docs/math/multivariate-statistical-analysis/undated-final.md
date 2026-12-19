---
title: "多元统计分析期末试卷"
---

# 多元统计分析期末试卷

<div class="exam-links">

**试题** / [答案](/math/multivariate-statistical-analysis/undated-final-answers) / [试题+答案](/math/multivariate-statistical-analysis/undated-final-with-answers) · [下载 PDF（62 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/multivariate-statistical-analysis/pdf/undated-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/multivariate-statistical-analysis/latex/undated-final/undated-final.tex)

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
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">X = (X_1, X_2, X_3)'</span> 的协差阵为 <span class="tex-math tex-display">\Sigma = \begin{pmatrix}
    \sigma^2 &amp; \sigma^2 \rho &amp; 0 \\
    \sigma^2 \rho &amp; \sigma^2 &amp; \sigma^2 \rho \\
    0 &amp; \sigma^2 \rho &amp; \sigma^2
  \end{pmatrix}, \qquad
  -\frac{1}{\sqrt{2}} &lt; \rho &lt; \frac{1}{\sqrt{2}}.</span> 试求三个主成分及每个主成分的方差贡献率。</p>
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
</dd>
</dl>
</div>
