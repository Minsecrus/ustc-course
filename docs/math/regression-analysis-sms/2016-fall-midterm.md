---
title: "2016 年秋季学期回归分析期中试卷"
---

# 2016 年秋季学期回归分析期中试卷

<div class="exam-links">

[下载 PDF（68 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/regression-analysis-sms/pdf/2016-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/regression-analysis-sms/latex/2016-fall-midterm/2016-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<p><span><strong>一问答题</strong></span></p>
<p>考虑如下两模型： <span class="tex-math tex-display">\begin{align*}
  \text{模型 1：}\quad Y &amp;= \beta_0 + \beta_1 X_1 \phantom{{} + \beta_2 X_2} + e \\
  \text{模型 2：}\quad Y &amp;= \beta_0 + \beta_1 X_1 + \beta_2 X_2 + e
\end{align*}</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">(8')</span> 记 <span class="tex-math">\hat{\beta}_2</span> 为模型 2 中 <span class="tex-math">\beta_2</span> 的 OLS 估计，<span class="tex-math">\rho_{12}</span> 为 <span class="tex-math">X_1</span> 与 <span class="tex-math">X_2</span> 的样本相关系数，证明 <span class="tex-math tex-display">\operatorname{Var}(\hat{\beta}_2) = \frac{1}{(1 - \rho_{12}^2)} \frac{\sigma^2}{SX_2 X_2}.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">(8')</span> 分别记在模型 1 和模型 2 下系数 <span class="tex-math">\beta_1</span> 的最小二乘 (OLS) 估计为 <span class="tex-math">\tilde{\beta}_1</span> 和 <span class="tex-math">\hat{\beta}_1</span>。什么情况下，<span class="tex-math">\tilde{\beta}_1</span> 和 <span class="tex-math">\hat{\beta}_1</span> 相等？说明理由。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">(8')</span> 对于模型 1，在 <span class="tex-math">\sigma^2</span> 未知情形下，试证明 <span class="tex-math">F = t^2</span>，其中 <span class="tex-math">F</span> 为检验回归方程显著性的 <span class="tex-math">F</span> 统计量，<span class="tex-math">t</span> 为假设检验 <span class="tex-math">H\colon \beta_1 = 0</span> 的 <span class="tex-math">t</span> 统计量。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">(12')</span> 假设模型 1 正确，并且 <span class="tex-math">\bm{y} \sim N(\beta_0 \bm{1}_n + \beta_1 \bm{x}_1, \sigma^2 I_n)</span>。分别记在模型 1 和模型 2 下的拟合值向量为 <span class="tex-math">\hat{\bm{y}}_1</span> 和 <span class="tex-math">\hat{\bm{y}}_2</span>，残差平方和为 <span class="tex-math">\mathrm{RSS}_1</span> 和 <span class="tex-math">\mathrm{RSS}_2</span>，证明：</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">\Delta = \hat{\bm{y}}_1 - \hat{\bm{y}}_2</span> 与 <span class="tex-math">\mathrm{RSS}_2</span> 相互独立；</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><span class="tex-math">\mathrm{RSS}_2</span> 与 <span class="tex-math">\mathrm{RSS}_1 - \mathrm{RSS}_2</span> 相互独立。</p>
</dd>
</dl>
</dd>
</dl>
<p><span><strong>二计算题（写出必要的计算过程）</strong></span></p>
<p>下表是某年度 <span class="tex-math">22</span> 名学生的统计课三次考试成绩，包括期末 <span class="tex-math">Y</span>，两次预考 <span class="tex-math">X_1</span> 和 <span class="tex-math">X_2</span>。</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><strong>行号</strong></th>
<th style="text-align: center;"><span class="tex-math">\bm{Y}</span></th>
<th style="text-align: center;"><span class="tex-math">\bm{X_1}</span></th>
<th style="text-align: center;"><span class="tex-math">\bm{X_2}</span></th>
<th style="text-align: center;"><strong>行号</strong></th>
<th style="text-align: center;"><span class="tex-math">\bm{Y}</span></th>
<th style="text-align: center;"><span class="tex-math">\bm{X_1}</span></th>
<th style="text-align: center;"><span class="tex-math">\bm{X_2}</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><strong>1</strong></td>
<td style="text-align: center;">68</td>
<td style="text-align: center;">74</td>
<td style="text-align: center;">67</td>
<td style="text-align: center;"><strong>12</strong></td>
<td style="text-align: center;">75</td>
<td style="text-align: center;">74</td>
<td style="text-align: center;">76</td>
</tr>
<tr>
<td style="text-align: center;"><strong>2</strong></td>
<td style="text-align: center;">75</td>
<td style="text-align: center;">75</td>
<td style="text-align: center;">76</td>
<td style="text-align: center;"><strong>13</strong></td>
<td style="text-align: center;">81</td>
<td style="text-align: center;">82</td>
<td style="text-align: center;">80</td>
</tr>
<tr>
<td style="text-align: center;"><strong>3</strong></td>
<td style="text-align: center;">85</td>
<td style="text-align: center;">81</td>
<td style="text-align: center;">79</td>
<td style="text-align: center;"><strong>14</strong></td>
<td style="text-align: center;">91</td>
<td style="text-align: center;">95</td>
<td style="text-align: center;">90</td>
</tr>
<tr>
<td style="text-align: center;"><strong>4</strong></td>
<td style="text-align: center;">94</td>
<td style="text-align: center;">94</td>
<td style="text-align: center;">96</td>
<td style="text-align: center;"><strong>15</strong></td>
<td style="text-align: center;">80</td>
<td style="text-align: center;">76</td>
<td style="text-align: center;">82</td>
</tr>
<tr>
<td style="text-align: center;"><strong>5</strong></td>
<td style="text-align: center;">86</td>
<td style="text-align: center;">88</td>
<td style="text-align: center;">90</td>
<td style="text-align: center;"><strong>16</strong></td>
<td style="text-align: center;">94</td>
<td style="text-align: center;">94</td>
<td style="text-align: center;">93</td>
</tr>
<tr>
<td style="text-align: center;"><strong>6</strong></td>
<td style="text-align: center;">90</td>
<td style="text-align: center;">92</td>
<td style="text-align: center;">83</td>
<td style="text-align: center;"><strong>17</strong></td>
<td style="text-align: center;">94</td>
<td style="text-align: center;">95</td>
<td style="text-align: center;">93</td>
</tr>
<tr>
<td style="text-align: center;"><strong>7</strong></td>
<td style="text-align: center;">86</td>
<td style="text-align: center;">93</td>
<td style="text-align: center;">95</td>
<td style="text-align: center;"><strong>18</strong></td>
<td style="text-align: center;">97</td>
<td style="text-align: center;">90</td>
<td style="text-align: center;">96</td>
</tr>
<tr>
<td style="text-align: center;"><strong>8</strong></td>
<td style="text-align: center;">68</td>
<td style="text-align: center;">68</td>
<td style="text-align: center;">69</td>
<td style="text-align: center;"><strong>19</strong></td>
<td style="text-align: center;">79</td>
<td style="text-align: center;">80</td>
<td style="text-align: center;">82</td>
</tr>
<tr>
<td style="text-align: center;"><strong>9</strong></td>
<td style="text-align: center;">55</td>
<td style="text-align: center;">66</td>
<td style="text-align: center;">67</td>
<td style="text-align: center;"><strong>20</strong></td>
<td style="text-align: center;">84</td>
<td style="text-align: center;">81</td>
<td style="text-align: center;">87</td>
</tr>
<tr>
<td style="text-align: center;"><strong>10</strong></td>
<td style="text-align: center;">69</td>
<td style="text-align: center;">69</td>
<td style="text-align: center;">72</td>
<td style="text-align: center;"><strong>21</strong></td>
<td style="text-align: center;">65</td>
<td style="text-align: center;">68</td>
<td style="text-align: center;">64</td>
</tr>
<tr>
<td style="text-align: center;"><strong>11</strong></td>
<td style="text-align: center;">91</td>
<td style="text-align: center;">90</td>
<td style="text-align: center;">92</td>
<td style="text-align: center;"><strong>22</strong></td>
<td style="text-align: center;">83</td>
<td style="text-align: center;">83</td>
<td style="text-align: center;">82</td>
</tr>
</tbody>
</table>
</div>
<p>部分回归输出结果如下：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">均值</th>
<th style="text-align: center;"><span class="tex-math">\bar{y}\colon</span></th>
<th style="text-align: center;"><span class="tex-math">81.364</span></th>
<th style="text-align: center;"><span class="tex-math">\bar{x}_1\colon</span></th>
<th style="text-align: center;"><span class="tex-math">82.182</span></th>
<th style="text-align: center;"><span class="tex-math">\bar{x}_2\colon</span></th>
<th style="text-align: center;"><span class="tex-math">82.318</span></th>
</tr>
</thead>
<tbody>
</tbody>
</table>
</div>
<p>增广矩阵 <span class="tex-math tex-display">\begin{align*}
  \begin{bmatrix}
    x_c^T x_c &amp; x_c^T y \\
    y^T x_c   &amp; SYY
  \end{bmatrix}
  &amp;=
  \begin{bmatrix}
    2047.273 &amp; 1951.818 &amp; 2169.545 \\
    1951.818 &amp; 2182.773 &amp; 2220.455 \\
    2169.545 &amp; 2220.455 &amp; 2611.091
  \end{bmatrix}, \\[0.5em]
  (x_c^T x_c)^{-1}
  &amp;=
  \begin{bmatrix}
    3.312 &amp; -2.96 \\
    -2.96 &amp; 3.106
  \end{bmatrix} \times 10^{-3}.
\end{align*}</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">(18')</span> 利用最小二乘估计法分别对模型 1 和模型 2 拟合这 <span class="tex-math">22</span> 组数据，给出拟合回归方程，并分别计算两者的残差均方 <span class="tex-math">\hat{\sigma}^2</span> 和测定系数 <span class="tex-math">R^2</span>。哪个模型拟合效果好？说明理由。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">(16')</span> 对于模型 1，假设随机误差项 <span class="tex-math">\bm{e} \sim N(\bm{0}, \sigma^2 I_n)</span>。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>检验其回归方程的显著性，检验水平 <span class="tex-math">\alpha = 0.05</span>。（给出临界值并得出结论）</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>检验其回归方程是否经过原点，检验水平 <span class="tex-math">\alpha = 0.05</span>。（同上要求）</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">(8')</span> 对于模型 2，假设 <span class="tex-math">\beta_1 + \beta_2 = 1</span> 成立，求此时的拟合回归方程。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">(12')</span> 新的一年度第一次预考成绩已出来，全班平均成绩为 <span class="tex-math">80</span>，请预测第二次预考的平均成绩。期末平均成绩预测又是多少？分别利用模型 1 和模型 2 进行预测。两者是否一致？</p>
<p><span>（原件手写批注：作业：对于【原件此处模糊】中，证明两模型下的预测值相等）</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">(10')</span> 利用最小二乘估计法用过原点的模型 <span class="tex-math tex-display">Y = \beta_1 X_1 + \beta_2 X_2 + e</span> 拟合这 <span class="tex-math">22</span> 组数据，给出拟合回归方程。另外，</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>其残差均方自由度为多少？</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>其与模型 2 相比，你选择哪个模型？（置信水平 <span class="tex-math">95\%</span>，给出临界值）</p>
</dd>
</dl>
</dd>
</dl>
</div>
