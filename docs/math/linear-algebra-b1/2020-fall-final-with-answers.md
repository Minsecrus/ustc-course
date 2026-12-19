---
title: "2020 年秋季学期线性代数 B1 期末试卷及参考解答"
---

# 2020 年秋季学期线性代数 B1 期末试卷及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-b1/2020-fall-final) / [答案](/math/linear-algebra-b1/2020-fall-final-answers) / **试题+答案** · [下载 PDF（80 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2020-fall-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2020-fall-final/2020-fall-final.tex)

</div>

## 一、填空题（共 25 分，每空 5 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>方阵 <span class="tex-math">\begin{pmatrix} 0 &amp; 0 &amp; 1 \\ 0 &amp; 2 &amp; 0 \\ 3 &amp; 0 &amp; 0 \end{pmatrix}</span> 的特征值是 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\sqrt{3},\ -\sqrt{3},\ 2</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">3</span> 阶实对称矩阵组成的集合恰有 <span class="blank"></span> 个相合等价类。</p>
<p><strong>【解答】</strong> <span class="tex-math">10</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>实二次型 <span class="tex-math">Q(x_1, x_2, x_3, x_4) = \displaystyle\sum_{1\le i&lt;j\le 4} (x_i - x_j)^2</span> 的正惯性指数等于 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">3</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{R}^3</span> 中的线性变换 <span class="tex-math">\mathscr{A}</span> 满足 <span class="tex-math">\mathscr{A}\!\begin{pmatrix} x_1 \\ x_2 \\ x_3 \end{pmatrix} = \begin{pmatrix} x_1 \\ 0 \\ x_3 \end{pmatrix}</span>，其中 <span class="tex-math">\begin{pmatrix} x_1 \\ x_2 \\ x_3 \end{pmatrix}</span> 是 <span class="tex-math">\mathbb{R}^3</span> 中任意的向量，则 <span class="tex-math">\mathscr{A}</span> 在自然基下的矩阵是 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\operatorname{diag}(1, 0, 1)</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathscr{A}</span> 是 <span class="tex-math">n</span> 维欧氏空间 <span class="tex-math">V</span> 上的线性变换：<span class="tex-math">\mathscr{A}(\alpha) = \alpha - 2(\alpha, \gamma)\gamma</span>，其中 <span class="tex-math">\gamma</span> 是 <span class="tex-math">V</span> 中给定的单位向量，则 <span class="tex-math">\mathscr{A}</span> 的 <span class="tex-math">n</span> 个特征值为 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">-1,\ 1</span>（<span class="tex-math">n - 1</span> 重）。</p>
</dd>
</dl>
</div>

## 二、判断题（共 25 分，每题 5 分。判断结论正确与否，并简要说明理由）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">n</span> 维线性空间 <span class="tex-math">V</span> 中同一个线性变换在两组不同的基下的矩阵彼此相合。</p>
<p><strong>【解答】</strong> 错，<span class="tex-math">n</span> 维线性空间 <span class="tex-math">V</span> 中同一个线性变换在两组不同的基下的矩阵彼此相似。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>任何一个 <span class="tex-math">n</span> 阶实方阵都实相似于上三角矩阵。</p>
<p><strong>【解答】</strong> 错，因为实方阵的特征值未必是实数。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>每一个正交矩阵都正交相似于对角矩阵。</p>
<p><strong>【解答】</strong> 错，因为正交方阵的特征值未必是实数。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">A, B</span> 都是 <span class="tex-math">n</span> 阶实方阵。若 <span class="tex-math">A</span> 可逆，则 <span class="tex-math">AB</span> 与 <span class="tex-math">BA</span> 相似。</p>
<p><strong>【解答】</strong> 正确。因为 <span class="tex-math">A^{-1}(AB)A = BA</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 是 <span class="tex-math">n</span> 阶实对称方阵，若 <span class="tex-math">A</span> 的每一个顺序主子式都是非负的，则 <span class="tex-math">A</span> 半正定。</p>
<p><strong>【解答】</strong> 错，例如 <span class="tex-math">A = \begin{pmatrix} 0 &amp; 0 \\ 0 &amp; -1 \end{pmatrix}</span>。</p>
</dd>
</dl>
</div>

## 三、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{R}^3</span> 的线性变换 <span class="tex-math">\mathscr{A}</span> 将 <span class="tex-math">\alpha_1 = (2, 3, 5)^T</span>，<span class="tex-math">\alpha_2 = (0, 1, 2)^T</span>，<span class="tex-math">\alpha_3 = (1, 0, 0)^T</span> 变换为 <span class="tex-math">\beta_1 = (1, 2, 0)^T</span>，<span class="tex-math">\beta_2 = (2, 4, -1)^T</span>，<span class="tex-math">\beta_3 = (3, 0, 5)^T</span>。（12分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathscr{A}</span> 在基 <span class="tex-math">\beta_1, \beta_2, \beta_3</span> 下的矩阵；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathscr{A}</span> 在自然基下的矩阵。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>令 <span class="tex-math tex-display">(\beta_1, \beta_2, \beta_3) = (\alpha_1, \alpha_2, \alpha_3)P,</span> 所以 <span class="tex-math">P = (\alpha_1, \alpha_2, \alpha_3)^{-1}(\beta_1, \beta_2, \beta_3)</span>。</p>
<p>再令 <span class="tex-math tex-display">\mathscr{A}(\alpha_1, \alpha_2, \alpha_3) = (\alpha_1, \alpha_2, \alpha_3)A,</span> 即 <span class="tex-math">(\beta_1, \beta_2, \beta_3) = (\alpha_1, \alpha_2, \alpha_3)A</span>，从而 <span class="tex-math">A = P</span>。</p>
<p>最后令 <span class="tex-math tex-display">\mathscr{A}(\beta_1, \beta_2, \beta_3) = (\beta_1, \beta_2, \beta_3)B,</span> 所以 <span class="tex-math tex-display">B = P^{-1}AP = P = (\alpha_1, \alpha_2, \alpha_3)^{-1}(\beta_1, \beta_2, \beta_3)
    = \begin{pmatrix}
      4 &amp; 9 &amp; -5 \\
      -10 &amp; -23 &amp; 15 \\
      -7 &amp; -16 &amp; 13
    \end{pmatrix}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>令 <span class="tex-math">\mathscr{A}</span> 在自然基下的矩阵是 <span class="tex-math">M</span>，从而 <span class="tex-math tex-display">M(\alpha_1, \alpha_2, \alpha_3) = (\beta_1, \beta_2, \beta_3).</span> 所以 <span class="tex-math tex-display">M = (\beta_1, \beta_2, \beta_3)(\alpha_1, \alpha_2, \alpha_3)^{-1}
    = \begin{pmatrix}
      1 &amp; 2 &amp; 3 \\
      2 &amp; 4 &amp; 0 \\
      0 &amp; -1 &amp; 5
    \end{pmatrix}
    \begin{pmatrix}
      0 &amp; 2 &amp; -1 \\
      0 &amp; -5 &amp; 3 \\
      1 &amp; -4 &amp; 2
    \end{pmatrix}
    = \begin{pmatrix}
      3 &amp; 20 &amp; 11 \\
      0 &amp; -16 &amp; 10 \\
      5 &amp; -15 &amp; 7
    \end{pmatrix}</span> <span class="exam-errata">（勘误：<span class="tex-math">(1,2)</span> 元应为 <span class="tex-math">-20</span>）</span>。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">V</span> 是 <span class="tex-math">3</span> 维欧几里得空间，由基 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 给出的度量矩阵 <span class="tex-math">G</span> 为 <span class="tex-math tex-display">G = \begin{pmatrix}
    1 &amp; 0 &amp; 1 \\
    0 &amp; 10 &amp; -2 \\
    1 &amp; -2 &amp; 2
  \end{pmatrix}.</span> 请由 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 按现在的顺序进行 Schmidt 正交化给出一组标准正交基。（16分）</p>
<p><strong>【解答】</strong> 先作 Schmidt 正交化：令 <span class="tex-math tex-display">\begin{align*}
  \beta_1 &amp;= \alpha_1, \\
  \beta_2 &amp;= \alpha_2 - \frac{(\alpha_2, \beta_1)}{(\beta_1, \beta_1)}\beta_1 = \alpha_2 - \frac{0}{1}\beta_1 = \alpha_2, \\
  \beta_3 &amp;= \alpha_3 - \frac{(\alpha_3, \beta_1)}{(\beta_1, \beta_1)}\beta_1 - \frac{(\alpha_3, \beta_2)}{(\beta_2, \beta_2)}\beta_2 \\
          &amp;= \alpha_3 - \frac{1}{1}\beta_1 - \frac{-2}{10}\beta_2 \\
          &amp;= -\alpha_1 + \frac{1}{5}\alpha_2 + \alpha_3.
\end{align*}</span> 再单位化：令 <span class="tex-math tex-display">\begin{align*}
  \eta_1 &amp;= \frac{1}{|\beta_1|}\beta_1 = \frac{1}{1}\alpha_1 = \alpha_1, \\
  \eta_2 &amp;= \frac{1}{|\beta_2|}\beta_2 = \frac{1}{\sqrt{10}}\alpha_2, \\
  \eta_3 &amp;= \frac{1}{|\beta_3|}\beta_3.
\end{align*}</span> 由于 <span class="tex-math tex-display">(\beta_3, \beta_3) = \left(-1, \frac{1}{5}, 1\right) G \left(-1, \frac{1}{5}, 1\right)^T = \frac{3}{5},</span> 所以 <span class="tex-math tex-display">\eta_3 = \sqrt{\frac{5}{3}}\left(-\alpha_1 + \frac{1}{5}\alpha_2 + \alpha_3\right)
  = -\frac{\sqrt{15}}{3}\alpha_1 + \frac{\sqrt{15}}{15}\alpha_2 + \frac{\sqrt{15}}{3}\alpha_3.</span> 于是求得 <span class="tex-math">V</span> 的一个标准正交基：<span class="tex-math">\alpha_1,\ \dfrac{\sqrt{10}}{10}\alpha_2,\ -\dfrac{\sqrt{15}}{3}\alpha_1 + \dfrac{\sqrt{15}}{15}\alpha_2 + \dfrac{\sqrt{15}}{3}\alpha_3</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>给定二次曲面在直角坐标系下的方程是 <span class="tex-math tex-display">2x^2 + 6y^2 + 2z^2 + 8xz = 1.</span> 将它通过正交变换化为标准方程，并指出这曲面的类型。（12分）</p>
<p><strong>【解答】</strong> 令 <span class="tex-math tex-display">A = \begin{pmatrix}
    2 &amp; 0 &amp; 4 \\
    0 &amp; 6 &amp; 0 \\
    4 &amp; 0 &amp; 2
  \end{pmatrix}.</span> 从 <span class="tex-math">\det(\lambda I - A) = 0</span> 解出的特征值为 <span class="tex-math">\lambda_1 = \lambda_2 = 6</span>，<span class="tex-math">\lambda_3 = -2</span>。</p>
<p>对特征值 <span class="tex-math">6</span>，求出 <span class="tex-math">(6I - A)X = 0</span> 一个基础解系 <span class="tex-math">X_1 = (0, 1, 0)^T</span>，<span class="tex-math">X_2 = (1, 0, 1)^T</span>。</p>
<p>对特征值 <span class="tex-math">-2</span>，求出 <span class="tex-math">(-2I - A)X = 0</span> 的一个基础解系 <span class="tex-math">X_3 = (1, 0, -1)^T</span>。</p>
<p>令 <span class="tex-math tex-display">P = \begin{pmatrix}
    0 &amp; \frac{\sqrt{2}}{2} &amp; \frac{\sqrt{2}}{2} \\
    1 &amp; 0 &amp; 0 \\
    0 &amp; \frac{\sqrt{2}}{2} &amp; -\frac{\sqrt{2}}{2}
  \end{pmatrix}.</span> 令 <span class="tex-math tex-display">\begin{pmatrix} x \\ y \\ z \end{pmatrix} = P \begin{pmatrix} u \\ v \\ w \end{pmatrix}.</span> 则在新的坐标系中，曲面的方程为 <span class="tex-math">6u^2 + 6v^2 - 2w^2 = 1</span>，这是单叶双曲面。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">A, B</span> 是两个 <span class="tex-math">n</span> 阶实对称矩阵，满足条件 <span class="tex-math">AB = BA</span>。求证：存在 <span class="tex-math">n</span> 阶正交方阵 <span class="tex-math">P</span>，使得 <span class="tex-math">P^T AP</span> 与 <span class="tex-math">P^T BP</span> 都是对角矩阵。（10分）</p>
<p><strong>【解答】</strong> <strong>证</strong>因为 <span class="tex-math">A</span> 是 <span class="tex-math">n</span> 阶实对称矩阵，所以存在 <span class="tex-math">n</span> 阶正交矩阵 <span class="tex-math">P_1</span>，使得 <span class="tex-math tex-display">P_1^T A P_1 = \operatorname{diag}(\lambda_1 I_{n_1}, \lambda_2 I_{n_2}, \cdots, \lambda_m I_{n_m}),</span> 其中 <span class="tex-math">\lambda_1, \lambda_2, \cdots, \lambda_m</span> 是 <span class="tex-math">A</span> 的全部不同的特征值。由于 <span class="tex-math">AB = BA</span>，所以 <span class="tex-math tex-display">(P_1^T A P_1)(P_1^T B P_1) = (P_1^T B P_1)(P_1^T A P_1).</span> 从而不难明白 <span class="tex-math tex-display">P_1^T B P_1 = \operatorname{diag}(B_1, B_2, \cdots, B_m),</span> 其中 <span class="tex-math">B_i</span> 是 <span class="tex-math">n_i</span> 阶实对称矩阵，<span class="tex-math">i = 1, 2, \cdots, m</span>。于是存在 <span class="tex-math">n_i</span> 阶正交矩阵 <span class="tex-math">T_i</span>，使得 <span class="tex-math">T_i' B_i T_i</span> 为对角矩阵，<span class="tex-math">i = 1, 2, \cdots, m</span>。令 <span class="tex-math">P = P_1 P_2</span>，其中 <span class="tex-math tex-display">P_2 = \operatorname{diag}(T_1, T_2, \cdots, T_m).</span> 显然 <span class="tex-math">P_2</span> 是<span class="exam-errata">（勘误：此处缺“正交矩阵”）</span>，从而 <span class="tex-math">P</span> 也是 <span class="tex-math">n</span> 阶正交矩阵，且 <span class="tex-math tex-display">\begin{align*}
  P^T AP &amp;= P_2^T P_1^T A P_1 P_2 = P_2^T \operatorname{diag}(\lambda_1 I_{n_1}, \lambda_2 I_{n_2}, \cdots, \lambda_m I_{n_m}) P_2 \\
         &amp;= \operatorname{diag}(T_1'(\lambda_1)I_{n_1}, T_2'(\lambda_2)I_{n_2} \cdots, T_m'(\lambda_m)I_{n_m}) \\
         &amp;= \operatorname{diag}(\lambda_1 I_{n_1}, \lambda_2 I_{n_2}, \cdots, \lambda_m I_{n_m}),
\end{align*}</span> <span class="exam-errata">（勘误：上式第二行各块右侧缺 <span class="tex-math">T_i</span>（且应写作 <span class="tex-math">T_i'(\lambda_i I_{n_i})T_i</span>））</span> <span class="tex-math tex-display">\begin{align*}
  P^T BP &amp;= P_2^T P_1^T B P_1 P_2 = P_2^T \operatorname{diag}(B_1, B_2, \cdots, B_m) P_2 \\
         &amp;= \operatorname{diag}(T_1' B_1 T_1, T_2' B_2 T_2, \cdots, T_m' B_m T_m).
\end{align*}</span> 即 <span class="tex-math">P^T AP</span> 与 <span class="tex-math">P^T BP</span> 都是对角矩阵。</p>
</dd>
</dl>
</div>
