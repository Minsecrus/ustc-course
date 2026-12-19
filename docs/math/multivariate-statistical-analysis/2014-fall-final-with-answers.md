---
title: "2014 年秋季学期多元统计分析期末试卷及参考解答"
---

# 2014 年秋季学期多元统计分析期末试卷及参考解答

<div class="exam-links">

[试题](/math/multivariate-statistical-analysis/2014-fall-final) / [答案](/math/multivariate-statistical-analysis/2014-fall-final-answers) / **试题+答案** · [下载 PDF（93 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/multivariate-statistical-analysis/pdf/2014-fall-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/multivariate-statistical-analysis/latex/2014-fall-final/2014-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（16 分）设 <span class="tex-math">\mathbf{X}_1, \mathbf{X}_2, \cdots, \mathbf{X}_{20}</span> 为来自总体 <span class="tex-math">N_6(\mu, \bm{\Sigma})</span>，容量 <span class="tex-math">n = 20</span> 的一个随机样本，试给出下列结果：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\mu</span> 和 <span class="tex-math">\bm{\Sigma}</span> 的极大似然估计；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">(\mathbf{X}_1 - \mu)^T \bm{\Sigma}^{-1} (\mathbf{X}_1 - \mu)</span> 的分布；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">\overline{\mathbf{X}}</span> 和 <span class="tex-math">\sqrt{n}(\overline{\mathbf{X}} - \mu)</span> 的分布；</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">(n - 1)\mathbf{S}</span> 的分布。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle \hat{\mu} = \frac{\sum_{n=1}^{20} X_n}{20}</span>，<span class="tex-math">\displaystyle \hat{\Sigma} = \frac{1}{20}\sum_{n=1}^{20} (X_n - \hat{\mu})(X_n - \hat{\mu})^T</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\chi_6^2</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle \bar{X} \sim N_6\!\left(\mu, \frac{\Sigma}{20}\right)</span>，<span class="tex-math">\sqrt{n}(\bar{X} - \mu) \sim N_6(0, \Sigma)</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>服从自由度为 <span class="tex-math">n - 1</span> 的威沙特分布。<span class="exam-note">（注：更完整地写为 <span class="tex-math">W_6(19, \Sigma)</span>，即自由度为 <span class="tex-math">n - 1 = 19</span>、参数阵为 <span class="tex-math">\Sigma</span> 的 <span class="tex-math">6</span> 维威沙特分布。）</span></p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（12 分）设 <span class="tex-math">A = \begin{bmatrix} 9 &amp; -2 \\ -2 &amp; 6 \end{bmatrix}</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>写出 <span class="tex-math">A</span> 的谱分解；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求 <span class="tex-math">A^{-1}</span> 及 <span class="tex-math">A^{-1}</span> 的特征值和特征向量。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math tex-display">\det(\lambda I - A) = \begin{vmatrix} \lambda - 9 &amp; 2 \\ 2 &amp; \lambda - 6 \end{vmatrix} = (\lambda - 5)(\lambda - 10),</span> <span class="tex-math tex-display">\therefore\ \lambda_1 = 10, \quad \lambda_2 = 5.</span> 解 <span class="tex-math">(A - \lambda_1 I)x = 0</span> 得 <span class="tex-math tex-display">e_1 = \left(\frac{1}{\sqrt{5}}, \frac{2}{\sqrt{5}}\right)^T.</span> 解 <span class="tex-math">(A - \lambda_2 I)x = 0</span> 得 <span class="tex-math tex-display">e_2 = \left(-\frac{2}{\sqrt{5}}, \frac{1}{\sqrt{5}}\right)^T.</span> <span class="exam-errata">（勘误：此处 <span class="tex-math">e_1, e_2</span> 对调：对应 <span class="tex-math">\lambda_1 = 10</span> 的单位特征向量应为 <span class="tex-math">e_1 = \left(-\frac{2}{\sqrt{5}}, \frac{1}{\sqrt{5}}\right)^T</span>（或取其负号），对应 <span class="tex-math">\lambda_2 = 5</span> 的应为 <span class="tex-math">e_2 = \left(\frac{1}{\sqrt{5}}, \frac{2}{\sqrt{5}}\right)^T</span>。）</span> <span class="tex-math tex-display">\therefore\ A = \lambda_1 e_1 e_1^T + \lambda_2 e_2 e_2^T.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{align*}
  A^{-1} &amp;= \lambda_1^{-1} e_1 e_1^T + \lambda_2^{-1} e_2 e_2^T \\
         &amp;= \begin{pmatrix} \dfrac{9}{50} &amp; -\dfrac{1}{25} \\[8pt] -\dfrac{1}{25} &amp; \dfrac{3}{25} \end{pmatrix}.
\end{align*}</span> 特征值为 <span class="tex-math tex-display">\mu_1 = \lambda_1^{-1} = \frac{1}{10}, \qquad \mu_2 = \lambda_2^{-1} = \frac{1}{5}.</span> 对应特征向量仍为 <span class="tex-math tex-display">e_1 = \left(\frac{1}{\sqrt{5}}, \frac{2}{\sqrt{5}}\right)^T, \qquad e_2 = \left(-\frac{2}{\sqrt{5}}, \frac{1}{\sqrt{5}}\right)^T.</span> <span class="exam-errata">（勘误：因第 (1) 问 <span class="tex-math">e_1, e_2</span> 对调，正确结果应为 <span class="tex-math">A^{-1} = \begin{pmatrix} \frac{3}{25} &amp; \frac{1}{25} \\ \frac{1}{25} &amp; \frac{9}{50} \end{pmatrix}</span>；<span class="tex-math">\mu_1 = \frac{1}{10}</span> 对应的单位特征向量应为 <span class="tex-math">\left(-\frac{2}{\sqrt{5}}, \frac{1}{\sqrt{5}}\right)^T</span>，<span class="tex-math">\mu_2 = \frac{1}{5}</span> 对应的应为 <span class="tex-math">\left(\frac{1}{\sqrt{5}}, \frac{2}{\sqrt{5}}\right)^T</span>。）</span></p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">\mathbf{X}</span> 服从 <span class="tex-math">\mu = \begin{bmatrix} 1 \\ -1 \\ 2 \end{bmatrix}</span> 和 <span class="tex-math">\Sigma = \begin{bmatrix} 4 &amp; 1 &amp; -1 \\ 1 &amp; 5 &amp; 0 \\ -1 &amp; 0 &amp; 2 \end{bmatrix}</span> 的 <span class="tex-math">N_3(\mu, \bm{\Sigma})</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求 <span class="tex-math">Y = X_1 + X_2 + X_3</span> 的概率分布；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">X_1</span> 和 <span class="tex-math">X_2 + X_3</span> 相互独立吗？为什么？</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求条件分布 <span class="tex-math">X_1 \mid X_2 = 0.5</span>；</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>求条件分布 <span class="tex-math">X_1 \mid (X_2 = 0.5, X_3 = 3)</span>；</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>求满足 <span class="tex-math">\|\alpha\| = 1</span> 时，<span class="tex-math">\operatorname{Var}(\alpha^T X)</span> 的最大值。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math tex-display">Y = C^T X = \begin{pmatrix} 1 &amp; 1 &amp; 1 \end{pmatrix} \begin{pmatrix} X_1 \\ X_2 \\ X_3 \end{pmatrix}, \qquad \text{其中 } C = \begin{pmatrix} 1 &amp; 1 &amp; 1 \end{pmatrix}^T.</span> <span class="tex-math tex-display">Y \sim N(C^T \mu, C^T \Sigma C),</span> 即 <span class="tex-math tex-display">Y \sim N(2, 11).</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{pmatrix} X_1 \\ X_2 + X_3 \end{pmatrix} = A X, \qquad \text{其中 } A = \begin{pmatrix} 1 &amp; 0 &amp; 0 \\ 0 &amp; 1 &amp; 1 \end{pmatrix}.</span> <span class="tex-math tex-display">\therefore\ \begin{pmatrix} X_1 \\ X_2 + X_3 \end{pmatrix} \sim N(A\mu, A\Sigma A^T),</span> 其中 <span class="tex-math tex-display">A\Sigma A^T = \begin{pmatrix} 4 &amp; 0 \\ 0 &amp; 7 \end{pmatrix}.</span> <span class="tex-math">\therefore</span> 相互独立。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{pmatrix} X_1 \\ X_2 \end{pmatrix} \sim N\!\left(\begin{pmatrix} 1 \\ 7 \end{pmatrix}, \begin{pmatrix} 4 &amp; 1 \\ 1 &amp; 5 \end{pmatrix}\right)</span> <span class="exam-errata">（勘误：原文均值向量第二分量误印为 <span class="tex-math">7</span>，应为 <span class="tex-math">-1</span>（下式已按 <span class="tex-math">-1</span> 算出正确结果）。）</span> <span class="tex-math tex-display">\therefore\ X_1 \mid X_2 = 0.5 \sim N\!\left(\frac{13}{10}, \frac{19}{5}\right).</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{align*}
  E\bigl[X_1 \mid (X_2 = 0.5, X_3 = 3)\bigr] &amp;= 1 + \begin{pmatrix} 1 &amp; -1 \end{pmatrix} \begin{pmatrix} 0.2 &amp; 0 \\ 0 &amp; 0.5 \end{pmatrix} \left[\begin{pmatrix} 0.5 \\ 3 \end{pmatrix} - \begin{pmatrix} -1 \\ 2 \end{pmatrix}\right] = -\frac{1}{5}, \\
  \operatorname{Var}\bigl[X_1 \mid (X_2 = 0.5, X_3 = 3)\bigr] &amp;= 4 - \begin{pmatrix} 1 &amp; -1 \end{pmatrix} \begin{pmatrix} 0.2 &amp; 0 \\ 0 &amp; 0.5 \end{pmatrix} \begin{pmatrix} 1 \\ -1 \end{pmatrix} = \frac{33}{10}.
\end{align*}</span> <span class="tex-math tex-display">\therefore\ X_1 \mid (X_2 = 0.5, X_3 = 3) \sim N\!\left(-\frac{1}{5}, \frac{33}{10}\right).</span> <span class="exam-errata">（勘误：条件期望算式的结果应为 <span class="tex-math">1 + 0.3 - 0.5 = \frac{4}{5}</span>，故条件分布应为 <span class="tex-math">N\!\left(\frac{4}{5}, \frac{33}{10}\right)</span>。）</span></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p><span class="tex-math tex-display">\max_{\|\alpha\| = 1} \operatorname{Var}(\alpha^T X) = \max_{\|\alpha\| = 1} \alpha^T \Sigma \alpha = \lambda_1(\Sigma) = 5.700.</span></p>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（20 分）假设 <span class="tex-math">(X_1, X_2)^T</span> 的协方差阵为 <span class="tex-math">\Sigma = \begin{bmatrix} 8 &amp; 2 \\ 2 &amp; 5 \end{bmatrix}</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求 <span class="tex-math">X_1, X_2</span> 的第一主成分，以及第一主成分的贡献率；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>若有一个正交公因子，试利用主成分方法求负荷矩阵 <span class="tex-math">\Lambda</span>、特殊因子方差矩阵 <span class="tex-math">\Psi</span> 及残差矩阵。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math tex-display">\det(\lambda I - \Sigma) = \begin{vmatrix} \lambda - 8 &amp; -2 \\ -2 &amp; \lambda - 5 \end{vmatrix} = (\lambda - 9)(\lambda - 4),</span> <span class="tex-math tex-display">\therefore\ \lambda_1 = 9, \qquad \lambda_2 = 4.</span> 解 <span class="tex-math">(\Sigma - \lambda_1 I)x = 0</span> 得 <span class="tex-math tex-display">e_1 = \left(\frac{2}{\sqrt{5}}, \frac{1}{\sqrt{5}}\right)^T.</span> <span class="tex-math tex-display">\therefore\ Y_1 = e_1^T X = \frac{2}{\sqrt{5}} X_1 + \frac{1}{\sqrt{5}} X_2.</span> 贡献率为 <span class="tex-math tex-display">\frac{\lambda_1}{\lambda_1 + \lambda_2} = 0.69.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math tex-display">\Lambda = \sqrt{\lambda_1}\, e_1 = \left(\frac{6}{\sqrt{5}} \quad \frac{3}{\sqrt{5}}\right)^T,</span> <span class="tex-math tex-display">\Sigma - \Lambda \Lambda^T = \begin{pmatrix} 8 &amp; 2 \\ 2 &amp; 5 \end{pmatrix} - \begin{pmatrix} \dfrac{36}{5} &amp; \dfrac{18}{5} \\[8pt] \dfrac{18}{5} &amp; \dfrac{9}{5} \end{pmatrix} = \begin{pmatrix} \dfrac{4}{5} &amp; -\dfrac{8}{5} \\[8pt] -\dfrac{8}{5} &amp; \dfrac{16}{5} \end{pmatrix},</span> <span class="tex-math tex-display">\therefore\ \Psi = \begin{pmatrix} \dfrac{4}{5} &amp; 0 \\[8pt] 0 &amp; \dfrac{16}{5} \end{pmatrix}, \qquad E = \begin{pmatrix} 0 &amp; -\dfrac{8}{5} \\[8pt] -\dfrac{8}{5} &amp; 0 \end{pmatrix}.</span></p>
</dd>
</dl>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">\bar{x} = \begin{bmatrix} -1/2 \\ -1/2 \end{bmatrix}</span> 和 <span class="tex-math">S = \begin{bmatrix} 8 &amp; 2 \\ 2 &amp; 5 \end{bmatrix}</span> 分别为来自于总体 <span class="tex-math">N_2(\mu, \Sigma)</span> 一个容量为 <span class="tex-math">n = 30</span> 样本的均值向量和协方差矩阵。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>在显著性水平 <span class="tex-math">\alpha = 0.1</span> 下检验 <span class="tex-math">H_0 : \mu = \mu_{\mathbf{0}} \leftrightarrow H_1 : \mu \neq \mu_{\mathbf{0}}</span>，其中 <span class="tex-math">\mu_{\mathbf{0}} = \begin{bmatrix} -1 \\ 1 \end{bmatrix}</span>；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求 <span class="tex-math">\mu</span> 的置信度为 <span class="tex-math">90\%</span> 的置信椭球及其半长轴和半短轴之长。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{align*}
  n(\bar{x} - \mu_0)^T S^{-1} (\bar{x} - \mu_0) &amp;= 18.54, \\
  \frac{(n - 1)p}{n - p} F_{p, n-p}(\alpha) &amp;= \frac{29 \times 2}{28} F_{2, 28}(0.1) = 5.18,
\end{align*}</span> <span class="tex-math tex-display">n(\bar{x} - \mu_0)^T S^{-1} (\bar{x} - \mu_0) &gt; \frac{(n - 1)p}{n - p} F_{p, n-p}(\alpha).</span> <span class="tex-math">\therefore</span> 在显著性水平 <span class="tex-math">\alpha = 0.1</span> 下拒绝 <span class="tex-math">H_0</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\mu</span> 的 <span class="tex-math">90\%</span> 置信椭球为 <span class="tex-math tex-display">n(\bar{x} - \mu)^T S^{-1} (\bar{x} - \mu) \le \frac{(n - 1)p}{n - p} F_{p, n-p}(\alpha) = 5.18.</span> <span class="tex-math">S</span> 的特征值为 <span class="tex-math tex-display">\lambda_1 = 9, \qquad \lambda_2 = 4.</span> 则长短半轴的长度分别为 <span class="tex-math tex-display">\begin{align*}
  \sqrt{\lambda_1} \sqrt{\frac{(n - 1)p}{n - p} F_{p, n-p}(\alpha)} &amp;= 6.83, \\
  \sqrt{\lambda_2} \sqrt{\frac{(n - 1)p}{n - p} F_{p, n-p}(\alpha)} &amp;= 4.55.
\end{align*}</span> <span class="exam-errata">（勘误：原文漏乘因子 <span class="tex-math">\frac{1}{\sqrt{n}} = \frac{1}{\sqrt{30}}</span>；由 <span class="tex-math">n(\bar{x}-\mu)^T S^{-1}(\bar{x}-\mu) \le c^2</span> 知半长轴、半短轴长度应分别为 <span class="tex-math">\frac{6.83}{\sqrt{30}} \approx 1.25</span> 和 <span class="tex-math">\frac{4.55}{\sqrt{30}} \approx 0.83</span>。）</span></p>
</dd>
</dl>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（12 分）设两个二元随机向量 <span class="tex-math">X^{(1)}</span> 和 <span class="tex-math">X^{(2)}</span> 的联合协方差矩阵为： <span class="tex-math tex-display">\operatorname{Cov}\!\left(\begin{bmatrix} X_1^{(1)} \\ X_2^{(1)} \\ \hline X_1^{(2)} \\ X_2^{(2)} \end{bmatrix}\right)
= \Sigma
= \left(\begin{array}{cc|cc}
64 &amp; 0 &amp; 0 &amp; 0 \\
0 &amp; 1 &amp; 0.6 &amp; 0 \\ \hline
0 &amp; 0.6 &amp; 1 &amp; 0 \\
0 &amp; 0 &amp; 0 &amp; 64
\end{array}\right)</span> 求第一典型相关系数及相应的典型相关变量。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{gather*}
\Sigma_{11}^{-\frac{1}{2}} = \begin{pmatrix} \dfrac{1}{8} &amp; 0 \\[8pt] 0 &amp; 1 \end{pmatrix}, \qquad
\Sigma_{22}^{-1} = \begin{pmatrix} 1 &amp; 0 \\[8pt] 0 &amp; \dfrac{1}{64} \end{pmatrix}, \\
\Sigma_{11}^{-\frac{1}{2}} \Sigma_{12} \Sigma_{22}^{-1} \Sigma_{21} \Sigma_{11}^{-\frac{1}{2}} = \begin{pmatrix} 0 &amp; 0 \\ 0 &amp; 0.36 \end{pmatrix}, \\
\lambda_1 = 0.36, \qquad \lambda_2 = 0, \\
e_1 = \begin{pmatrix} 0 &amp; 1 \end{pmatrix}^T, \\
f_1 \propto \Sigma_{22}^{-\frac{1}{2}} \Sigma_{21} \Sigma_{11}^{-\frac{1}{2}} e_1, \\
\therefore\ f_1 = \begin{pmatrix} 1 &amp; 0 \end{pmatrix}^T.
\end{gather*}</span> 所以第一典型相关系数及相应的典型相关变量为 <span class="tex-math tex-display">\begin{align*}
\therefore\ U_1 &amp;= \begin{pmatrix} 0 &amp; 1 \end{pmatrix} \begin{pmatrix} \dfrac{1}{8} &amp; 0 \\[8pt] 0 &amp; 1 \end{pmatrix} X^{(1)} = X_2^{(1)}, \\
V_1 &amp;= \begin{pmatrix} 1 &amp; 0 \end{pmatrix} \begin{pmatrix} 1 &amp; 0 \\[8pt] 0 &amp; \dfrac{1}{8} \end{pmatrix} X^{(2)} = X_1^{(2)}, \\
\operatorname{Corr}(U_1, V_1) &amp;= \sqrt{\lambda_1} = 0.6.
\end{align*}</span></p>
</dd>
</dl>
<div class="center">
<p>附：<span class="tex-math">F</span> 和 <span class="tex-math">t</span> 分布的部分上 <span class="tex-math">\alpha</span> 分位点：<br />
</p>
<table>
<tbody>
<tr>
<td style="text-align: left;"><span class="tex-math">F_{2,28}(0.1) = 2.503</span>,</td>
<td style="text-align: left;"><span class="tex-math">F_{2,29}(0.1) = 2.495</span>,</td>
<td style="text-align: left;"><span class="tex-math">F_{2,30}(0.1) = 2.489</span>,</td>
<td style="text-align: left;"><span class="tex-math">F_{2,31}(0.1) = 2.482</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">F_{2,28}(0.05) = 3.340</span>,</td>
<td style="text-align: left;"><span class="tex-math">F_{2,29}(0.05) = 3.328</span>,</td>
<td style="text-align: left;"><span class="tex-math">F_{2,30}(0.05) = 3.316</span>,</td>
<td style="text-align: left;"><span class="tex-math">F_{2,31}(0.05) = 3.305</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">t_{28}(0.1) = 1.313</span>,</td>
<td style="text-align: left;"><span class="tex-math">t_{29}(0.1) = 1.311</span>,</td>
<td style="text-align: left;"><span class="tex-math">t_{30}(0.1) = 1.310</span>,</td>
<td style="text-align: left;"><span class="tex-math">t_{31}(0.1) = 1.309</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">t_{28}(0.05) = 1.701</span>,</td>
<td style="text-align: left;"><span class="tex-math">t_{29}(0.05) = 1.699</span>,</td>
<td style="text-align: left;"><span class="tex-math">t_{30}(0.05) = 1.697</span>,</td>
<td style="text-align: left;"><span class="tex-math">t_{31}(0.05) = 1.696</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">t_{28}(0.025) = 2.048</span>,</td>
<td style="text-align: left;"><span class="tex-math">t_{29}(0.025) = 2.045</span>,</td>
<td style="text-align: left;"><span class="tex-math">t_{30}(0.025) = 2.042</span>,</td>
<td style="text-align: left;"><span class="tex-math">t_{31}(0.025) = 2.040</span></td>
</tr>
</tbody>
</table>
</div>
</div>
