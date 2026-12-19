---
title: "2024 年春季学期线性代数 B1 期中试卷（A 卷）及参考解答"
---

# 2024 年春季学期线性代数 B1 期中试卷（A 卷）及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-b1/2024-spring-midterm-a) / [答案](/math/linear-algebra-b1/2024-spring-midterm-a-answers) / **试题+答案** · [下载 PDF（118 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2024-spring-midterm-a-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2024-spring-midterm-a/2024-spring-midterm-a.tex)

</div>

## 一、填空题（30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>在关于 <span class="tex-math">x</span> 的多项式 <span class="tex-math">f(x) = \begin{vmatrix}
    2 &amp; x &amp; -5 &amp; 3 \\
    1 &amp; 2 &amp; 3 &amp; 4 \\
    -1 &amp; 0 &amp; -2 &amp; -3 \\
    -1 &amp; 7 &amp; -2 &amp; -2
  \end{vmatrix}</span> 中，一次项的系数是 <span class="blank"></span>.</p>
<p><strong>【解答】</strong> 注意到行列式中仅有一个 <span class="tex-math">x</span>，所以按照第一行展开就可以得到一次项的系数是 <span class="tex-math tex-display">A_{12} = -\begin{vmatrix}
      1 &amp; 3 &amp; 4 \\
      -1 &amp; -2 &amp; -3 \\
      -1 &amp; -2 &amp; -2
    \end{vmatrix} = -1.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>方程 <span class="tex-math">\bm{X} \begin{pmatrix} 1 &amp; 0 \\ 1 &amp; 1 \end{pmatrix} = \begin{pmatrix} 2 &amp; 1 \\ 1 &amp; -1 \end{pmatrix}</span> 的解为 <span class="tex-math">\bm{X} = \underline{\hspace{3cm}}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\bm{X} = \begin{pmatrix} 2 &amp; 1 \\ 1 &amp; -1 \end{pmatrix} \begin{pmatrix} 1 &amp; 0 \\ 1 &amp; 1 \end{pmatrix}^{-1} = \begin{pmatrix} 1 &amp; 1 \\ 2 &amp; -1 \end{pmatrix}.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\begin{pmatrix}
    2 &amp; 1 &amp; 0 \\
    0 &amp; 2 &amp; 1 \\
    0 &amp; 0 &amp; 2
  \end{pmatrix}^n = \underline{\hspace{4.5cm}}</span>.</p>
<p><strong>【解答】</strong> 归纳或者记住约当型矩阵的幂次结论，答案是 <span class="tex-math tex-display">\begin{pmatrix}
      2^n &amp; n 2^{n-1} &amp; n(n-1) 2^{n-3} \\
      0 &amp; 2^n &amp; n 2^{n-1} \\
      0 &amp; 0 &amp; 2^n
    \end{pmatrix}.</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>对于行列式 <span class="tex-math">|\bm{A}| = \begin{vmatrix}
    2 &amp; 2 &amp; 3 \\
    1 &amp; 1 &amp; 2 \\
    2 &amp; x &amp; y
  \end{vmatrix}</span>，若其代数余子式的和 <span class="tex-math">A_{11} + A_{12} + A_{13} = 1</span>，则 <span class="tex-math">|\bm{A}| = \underline{\hspace{2.2cm}}</span>.</p>
<p><strong>【解答】</strong> 题目的条件等价于 <span class="tex-math tex-display">\begin{vmatrix}
      1 &amp; 1 &amp; 1 \\
      1 &amp; 1 &amp; 2 \\
      2 &amp; x &amp; y
    \end{vmatrix} = 1.</span> 而 <span class="tex-math tex-display">\begin{vmatrix}
      1 &amp; 1 &amp; 1 \\
      1 &amp; 1 &amp; 2 \\
      2 &amp; x &amp; y
    \end{vmatrix} = \begin{vmatrix}
      1 &amp; 1 &amp; 1 \\
      0 &amp; 0 &amp; 1 \\
      2 &amp; x &amp; y
    \end{vmatrix} = 2 - x,</span> 所以可以得到 <span class="tex-math">x = 1</span>。再将原行列式按照第一列展开， <span class="tex-math tex-display">|\bm{A}| = 2A_{11} + 2A_{12} + 3A_{13} = 2 + A_{13} = 1.</span></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>对于矩阵 <span class="tex-math">\bm{A} = \begin{pmatrix}
    1 &amp; -1 &amp; 2 &amp; -1 \\
    2 &amp; 3 &amp; 4 &amp; 1 \\
    1 &amp; -6 &amp; 2 &amp; a
  \end{pmatrix}</span>，若存在列向量 <span class="tex-math">\bm{b} \in \mathbb{R}^3</span> 使得线性方程组 <span class="tex-math">\bm{A}\bm{x} = \bm{b}</span> 无解，则 <span class="tex-math">a = \underline{\hspace{3cm}}</span>.</p>
<p><strong>【解答】</strong> 线性方程组 <span class="tex-math">\bm{A}\bm{x} = \bm{b}</span> 有解的条件是 <span class="tex-math">\operatorname{rank}(\bm{A}) = \operatorname{rank}\begin{pmatrix}\bm{A} &amp; \bm{b}\end{pmatrix}</span>。而如果 <span class="tex-math">\operatorname{rank}(\bm{A}) = 3</span>，则 <span class="tex-math">\operatorname{rank}\begin{pmatrix}\bm{A} &amp; \bm{b}\end{pmatrix} \ge \operatorname{rank}(\bm{A}) = 3</span>，另一方面受行数的限制 <span class="tex-math">\operatorname{rank}\begin{pmatrix}\bm{A} &amp; \bm{b}\end{pmatrix} \le 3</span>，所以 <span class="tex-math">\operatorname{rank}\begin{pmatrix}\bm{A} &amp; \bm{b}\end{pmatrix} = \operatorname{rank}(\bm{A}) = 3</span>，从而方程组有解。因此这里 <span class="tex-math">\operatorname{rank}(\bm{A}) &lt; 3</span>。对 <span class="tex-math">\bm{A}</span> 做初等变换： <span class="tex-math tex-display">\begin{align*}
    \begin{pmatrix}
      1 &amp; -1 &amp; 2 &amp; -1 \\
      2 &amp; 3 &amp; 4 &amp; 1 \\
      1 &amp; -6 &amp; 2 &amp; a
    \end{pmatrix}
    &amp;\to \begin{pmatrix}
      1 &amp; -1 &amp; 2 &amp; -1 \\
      0 &amp; 5 &amp; 0 &amp; 3 \\
      0 &amp; -5 &amp; 0 &amp; a+1
    \end{pmatrix} \\
    &amp;\to \begin{pmatrix}
      1 &amp; -1 &amp; 2 &amp; -1 \\
      0 &amp; 5 &amp; 0 &amp; 3 \\
      0 &amp; 0 &amp; 0 &amp; a+4
    \end{pmatrix},
\end{align*}</span> 则 <span class="tex-math">a = -4</span>。</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>线性空间 <span class="tex-math">\mathbb{R}^{2\times 2}</span> 中向量组 <span class="tex-math">\begin{pmatrix} 1 &amp; 2 \\ 3 &amp; 1 \end{pmatrix},
  \begin{pmatrix} 1 &amp; 1 \\ 2 &amp; 0 \end{pmatrix},
  \begin{pmatrix} 1 &amp; 0 \\ 1 &amp; -1 \end{pmatrix},
  \begin{pmatrix} 1 &amp; 3 \\ 4 &amp; 2 \end{pmatrix}</span> 的秩是 <span class="blank"></span>.</p>
<p><strong>【解答】</strong> 取 <span class="tex-math">\mathbb{R}^{2\times 2}</span> 中的自然基 <span class="tex-math">E_{11}, E_{12}, E_{21}, E_{22}</span>，则原向量组的坐标为 <span class="tex-math tex-display">\begin{pmatrix} 1 \\ 2 \\ 3 \\ 1 \end{pmatrix},\;
    \begin{pmatrix} 1 \\ 1 \\ 2 \\ 0 \end{pmatrix},\;
    \begin{pmatrix} 1 \\ 0 \\ 1 \\ -1 \end{pmatrix},\;
    \begin{pmatrix} 1 \\ 3 \\ 4 \\ 2 \end{pmatrix}.</span> 原向量组的秩等于坐标的秩，因此只需要考虑对应的矩阵 <span class="tex-math tex-display">\begin{pmatrix}
      1 &amp; 1 &amp; 1 &amp; 1 \\
      2 &amp; 1 &amp; 0 &amp; 3 \\
      3 &amp; 2 &amp; 1 &amp; 4 \\
      1 &amp; 0 &amp; -1 &amp; 2
    \end{pmatrix},</span> 它的秩是 <span class="tex-math">2</span>，所以原向量组的秩是 <span class="tex-math">2</span>。</p>
</dd>
</dl>
</div>

## 二、判断下面的说法是否正确，并简要说明理由或者举出反例（20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">\bm{A}</span> 为 <span class="tex-math">n \times n</span> 方阵，<span class="tex-math">\bm{b}</span> 为 <span class="tex-math">n</span> 维列向量. 若线性方程组 <span class="tex-math">\bm{A}\bm{x} = \bm{b}</span> 只有唯一解，则线性方程组 <span class="tex-math">\bm{A}^T \bm{x} = \bm{b}</span> 也只有唯一解.</p>
<p><strong>【解答】</strong> 正确的。由 <span class="tex-math">\bm{A}\bm{x} = \bm{b}</span> 有唯一解得到 <span class="tex-math">\bm{A}</span> 可逆，从而 <span class="tex-math">\bm{A}^T</span> 可逆，所以 <span class="tex-math">\bm{A}^T \bm{x} = \bm{b}</span> 有唯一解。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对于任意 <span class="tex-math">m \times n</span> 矩阵 <span class="tex-math">\bm{A}</span> 与 <span class="tex-math">n \times m</span> 矩阵 <span class="tex-math">\bm{B}</span>，有 <span class="tex-math">\det(\bm{A}\bm{B}) = \det(\bm{B}\bm{A})</span>.</p>
<p><strong>【解答】</strong> 错误的。考虑反例 <span class="tex-math tex-display">\bm{A} = \begin{pmatrix} 1 &amp; 1 \end{pmatrix},\qquad
    \bm{B} = \begin{pmatrix} 1 \\ 1 \end{pmatrix}.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">n \times n</span> 矩阵 <span class="tex-math">\bm{A}</span> 满足 <span class="tex-math">\bm{A}^2 = \bm{I}_n</span>，则 <span class="tex-math">\bm{A} = \bm{I}_n</span> 或 <span class="tex-math">\bm{A} = -\bm{I}_n</span>.</p>
<p><strong>【解答】</strong> 错误的。考虑反例 <span class="tex-math tex-display">\bm{A} = \begin{pmatrix} 1 &amp; 0 \\ 0 &amp; -1 \end{pmatrix}.</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设 <span class="tex-math">\bm{\alpha}_1, \bm{\alpha}_2, \bm{\alpha}_3</span> 是齐次线性方程组 <span class="tex-math">\bm{A}\bm{x} = \bm{0}</span> 的基础解系，则 <span class="tex-math tex-display">\bm{\alpha}_1 + 2\bm{\alpha}_2 + \bm{\alpha}_3,\;
    2\bm{\alpha}_1 + \bm{\alpha}_2 + 2\bm{\alpha}_3,\;
    \bm{\alpha}_1 + \bm{\alpha}_2 + \bm{\alpha}_3</span> 也是齐次线性方程组 <span class="tex-math">\bm{A}\bm{x} = \bm{0}</span> 的基础解系.</p>
<p><strong>【解答】</strong> 错误的。给出的向量组线性相关，验证这点即可。</p>
</dd>
</dl>
</div>

## 三、（12 分）

<div class="exam-body" v-pre>
<p>当 <span class="tex-math">a</span> 为何值时，如下的线性方程组有解？当有解时，求出它的所有解. <span class="tex-math tex-display">\begin{cases}
    a x_1 + x_2 + x_3 + x_4 = 1, \\
    x_1 + a x_2 + x_3 + x_4 = a, \\
    x_1 + x_2 + a x_3 + x_4 = a^2, \\
    x_1 + x_2 + x_3 + a x_4 = a^3.
  \end{cases}</span></p>
<p><strong>【解答】</strong> 考察方程组对应的增广矩阵： <span class="tex-math tex-display">\begin{pmatrix}
    a &amp; 1 &amp; 1 &amp; 1 &amp; 1 \\
    1 &amp; a &amp; 1 &amp; 1 &amp; a \\
    1 &amp; 1 &amp; a &amp; 1 &amp; a^2 \\
    1 &amp; 1 &amp; 1 &amp; a &amp; a^3
  \end{pmatrix}.</span> 做初等变换如下： <span class="tex-math tex-display">\to \begin{pmatrix}
    a &amp; 1 &amp; 1 &amp; 1 &amp; 1 \\
    1-a &amp; a-1 &amp; 0 &amp; 0 &amp; a-1 \\
    1-a &amp; 0 &amp; a-1 &amp; 0 &amp; a^2-1 \\
    1-a^2 &amp; 1-a &amp; 1-a &amp; 0 &amp; a^3-a
  \end{pmatrix}.</span> <strong>Case 1:</strong> <span class="tex-math">a = 1</span>。</p>
<p>此时原方程组等价于方程 <span class="tex-math">x_1 + x_2 + x_3 + x_4 = 1</span>，从而此时方程组有解，解为 <span class="tex-math tex-display">\bm{x} = \begin{pmatrix} 1 \\ 0 \\ 0 \\ 0 \end{pmatrix}
  + t_1 \begin{pmatrix} 1 \\ -1 \\ 0 \\ 0 \end{pmatrix}
  + t_2 \begin{pmatrix} 1 \\ 0 \\ -1 \\ 0 \end{pmatrix}
  + t_3 \begin{pmatrix} 1 \\ 0 \\ 0 \\ -1 \end{pmatrix}.</span></p>
<p><strong>Case 2:</strong> <span class="tex-math">a \ne 1</span>。</p>
<p>此时继续对原方程做初等变换： <span class="tex-math tex-display">\begin{align*}
  &amp;\to \begin{pmatrix}
    a &amp; 1 &amp; 1 &amp; 1 &amp; 1 \\
    1 &amp; -1 &amp; 0 &amp; 0 &amp; -1 \\
    1 &amp; 0 &amp; -1 &amp; 0 &amp; -a-1 \\
    a+1 &amp; 1 &amp; 1 &amp; 0 &amp; -a^2-a
  \end{pmatrix} \\
  &amp;\to \begin{pmatrix}
    a &amp; 1 &amp; 1 &amp; 1 &amp; 1 \\
    1 &amp; -1 &amp; 0 &amp; 0 &amp; -1 \\
    1 &amp; 0 &amp; -1 &amp; 0 &amp; -a-1 \\
    a+2 &amp; 1 &amp; 0 &amp; 0 &amp; -a^2-a
  \end{pmatrix} \\
  &amp;\to \begin{pmatrix}
    a &amp; 1 &amp; 1 &amp; 1 &amp; 1 \\
    1 &amp; -1 &amp; 0 &amp; 0 &amp; -1 \\
    1 &amp; 0 &amp; -1 &amp; 0 &amp; -a-1 \\
    a+3 &amp; 0 &amp; 0 &amp; 0 &amp; -a^2-a
  \end{pmatrix}.
\end{align*}</span> <span class="exam-errata">（勘误：做行变换累加第二、三行时，后两步最后一行的右端项实际应依次为 <span class="tex-math">-a^2-2a-1</span> 与 <span class="tex-math">-a^2-2a-2</span>）</span></p>
<p><strong>Case 2.1:</strong> <span class="tex-math">a = -3</span><span class="exam-errata">（勘误：原文误印为 <span class="tex-math">a \ne -3</span>）</span>。</p>
<p>此时注意到增广矩阵的最后一行对应的方程是 <span class="tex-math">0 = -12</span><span class="exam-errata">（勘误：按正确右端项 <span class="tex-math">-a^2-2a-2</span> 代入 <span class="tex-math">a = -3</span> 应得 <span class="tex-math">0 = -5</span>）</span>，矛盾，从而方程组无解。</p>
<p><strong>Case 2.2:</strong> <span class="tex-math">a \ne 1, -3</span>。</p>
<p>此时系数矩阵的行列式非零（我们通过初等变换已经几乎将系数矩阵变换成了一个对角阵），所以原方程有唯一解，解为 <span class="tex-math tex-display">\bm{x} = \begin{pmatrix}
    \dfrac{-a^2-2a-2}{a+3} \\[8pt]
    \dfrac{-a^2-a+1}{a+3} \\[8pt]
    \dfrac{2a+1}{a+3} \\[8pt]
    \dfrac{a^3+3a^2+2a+1}{a+3}
  \end{pmatrix}.</span></p>
</div>

## 四、（8 分）

<div class="exam-body" v-pre>
<p>计算 <span class="tex-math">4</span> 阶行列式 <span class="tex-math tex-display">\begin{vmatrix}
    1 &amp; -1 &amp; 1 &amp; x - 1 \\
    1 &amp; -1 &amp; x + 1 &amp; -1 \\
    1 &amp; x - 1 &amp; 1 &amp; -1 \\
    x + 1 &amp; -1 &amp; 1 &amp; -1
  \end{vmatrix}.</span></p>
<p><strong>【解答】</strong> <strong>法一：</strong></p>
<p>交换 <span class="tex-math">1, 4</span> 列，再交换 <span class="tex-math">2, 3</span> 列，得到原行列式等于 <span class="tex-math tex-display">\begin{vmatrix}
    1 &amp; -1 &amp; 1 &amp; x - 1 \\
    1 &amp; -1 &amp; x + 1 &amp; -1 \\
    1 &amp; x - 1 &amp; 1 &amp; -1 \\
    x + 1 &amp; -1 &amp; 1 &amp; -1
  \end{vmatrix}
  = \begin{vmatrix}
    x - 1 &amp; 1 &amp; -1 &amp; 1 \\
    -1 &amp; x + 1 &amp; -1 &amp; 1 \\
    -1 &amp; 1 &amp; x - 1 &amp; 1 \\
    -1 &amp; 1 &amp; -1 &amp; x + 1
  \end{vmatrix}.</span> 记变换后的矩阵为 <span class="tex-math">D</span>，则有如下等式成立： <span class="tex-math tex-display">D = xI + \begin{pmatrix} 1 \\ 1 \\ 1 \\ 1 \end{pmatrix} \begin{pmatrix} -1 &amp; 1 &amp; -1 &amp; 1 \end{pmatrix}.</span> 给出如下结论：</p>
<p><strong>Prop.</strong> 设 <span class="tex-math">\bm{A} \in \mathbb{C}^{m\times n},\; \bm{B} \in \mathbb{C}^{n\times m}</span>，则下列等式成立（在多项式相等的意义下）： <span class="tex-math tex-display">x^n |xI_m + \bm{A}\bm{B}| = x^m |xI_n + \bm{B}\bm{A}|.</span> 结合上面的结论可以得到 <span class="tex-math tex-display">x\det(D) = x^4 \left(x + \begin{pmatrix} -1 &amp; 1 &amp; -1 &amp; 1 \end{pmatrix} \begin{pmatrix} 1 \\ 1 \\ 1 \\ 1 \end{pmatrix}\right) = x^5.</span> 两边同时约去 <span class="tex-math">x</span>（注意，这里是在多项式意义下的约去，所以不需要讨论 <span class="tex-math">x</span> 是否为 <span class="tex-math">0</span>），得到 <span class="tex-math">\det(D) = x^4</span>。</p>
<p><strong>法二：</strong> <span class="tex-math tex-display">\begin{align*}
  \begin{vmatrix}
    1 &amp; -1 &amp; 1 &amp; x - 1 \\
    1 &amp; -1 &amp; x + 1 &amp; -1 \\
    1 &amp; x - 1 &amp; 1 &amp; -1 \\
    x + 1 &amp; -1 &amp; 1 &amp; -1
  \end{vmatrix}
  &amp;= \begin{vmatrix}
    x &amp; -1 &amp; 1 &amp; x - 1 \\
    x &amp; -1 &amp; x + 1 &amp; -1 \\
    x &amp; x - 1 &amp; 1 &amp; -1 \\
    x &amp; -1 &amp; 1 &amp; -1
  \end{vmatrix} \\
  &amp;= x \begin{vmatrix}
    1 &amp; -1 &amp; 1 &amp; x - 1 \\
    1 &amp; -1 &amp; x + 1 &amp; -1 \\
    1 &amp; x - 1 &amp; 1 &amp; -1 \\
    1 &amp; -1 &amp; 1 &amp; -1
  \end{vmatrix} \\
  &amp;= x \begin{vmatrix}
    1 &amp; 0 &amp; 0 &amp; x \\
    1 &amp; 0 &amp; x &amp; 0 \\
    1 &amp; x &amp; 0 &amp; 0 \\
    1 &amp; 0 &amp; 0 &amp; 0
  \end{vmatrix}
  = x^4.
\end{align*}</span> <span class="exam-errata">（勘误：将第 <span class="tex-math">4</span> 行从前 <span class="tex-math">3</span> 行减去后，第 <span class="tex-math">1</span> 列前 <span class="tex-math">3</span> 项应为 <span class="tex-math">0</span>，行列式结果仍为 <span class="tex-math">x^4</span>）</span></p>
</div>

## 五、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\bm{A} = \begin{pmatrix}
  2 &amp; 2 &amp; 2 &amp; 2 \\
  0 &amp; 1 &amp; 1 &amp; 1 \\
  0 &amp; 0 &amp; 1 &amp; 1 \\
  0 &amp; 0 &amp; 0 &amp; 1
\end{pmatrix}</span>，求它的伴随矩阵 <span class="tex-math">\bm{A}^*</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\det(\bm{A}) = 2</span>，从而 <span class="tex-math">\bm{A}</span> 可逆且 <span class="tex-math">\bm{A}^* = 2\bm{A}^{-1}</span>。下面求 <span class="tex-math">\bm{A}^{-1}</span>： <span class="tex-math tex-display">\begin{align*}
  \begin{pmatrix}
    2 &amp; 2 &amp; 2 &amp; 2 &amp; 1 &amp; 0 &amp; 0 &amp; 0 \\
    0 &amp; 1 &amp; 1 &amp; 1 &amp; 0 &amp; 1 &amp; 0 &amp; 0 \\
    0 &amp; 0 &amp; 1 &amp; 1 &amp; 0 &amp; 0 &amp; 1 &amp; 0 \\
    0 &amp; 0 &amp; 0 &amp; 1 &amp; 0 &amp; 0 &amp; 0 &amp; 1
  \end{pmatrix}
  &amp;\to \begin{pmatrix}
    2 &amp; 0 &amp; 0 &amp; 0 &amp; 1 &amp; -2 &amp; 0 &amp; 0 \\
    0 &amp; 1 &amp; 1 &amp; 1 &amp; 0 &amp; 1 &amp; 0 &amp; 0 \\
    0 &amp; 0 &amp; 1 &amp; 1 &amp; 0 &amp; 0 &amp; 1 &amp; 0 \\
    0 &amp; 0 &amp; 0 &amp; 1 &amp; 0 &amp; 0 &amp; 0 &amp; 1
  \end{pmatrix} \\
  &amp;\to \begin{pmatrix}
    2 &amp; 0 &amp; 0 &amp; 0 &amp; 1 &amp; -2 &amp; 0 &amp; 0 \\
    0 &amp; 1 &amp; 0 &amp; 0 &amp; 0 &amp; 1 &amp; -1 &amp; 0 \\
    0 &amp; 0 &amp; 1 &amp; 1 &amp; 0 &amp; 0 &amp; 1 &amp; 0 \\
    0 &amp; 0 &amp; 0 &amp; 1 &amp; 0 &amp; 0 &amp; 0 &amp; 1
  \end{pmatrix} \\
  &amp;\to \begin{pmatrix}
    2 &amp; 0 &amp; 0 &amp; 0 &amp; 1 &amp; -2 &amp; 0 &amp; 0 \\
    0 &amp; 1 &amp; 0 &amp; 0 &amp; 0 &amp; 1 &amp; -1 &amp; 0 \\
    0 &amp; 0 &amp; 1 &amp; 0 &amp; 0 &amp; 0 &amp; 1 &amp; -1 \\
    0 &amp; 0 &amp; 0 &amp; 1 &amp; 0 &amp; 0 &amp; 0 &amp; 1
  \end{pmatrix} \\
  &amp;\to \begin{pmatrix}
    1 &amp; 0 &amp; 0 &amp; 0 &amp; \frac{1}{2} &amp; -1 &amp; 0 &amp; 0 \\
    0 &amp; 1 &amp; 0 &amp; 0 &amp; 0 &amp; 1 &amp; -1 &amp; 0 \\
    0 &amp; 0 &amp; 1 &amp; 0 &amp; 0 &amp; 0 &amp; 1 &amp; -1 \\
    0 &amp; 0 &amp; 0 &amp; 1 &amp; 0 &amp; 0 &amp; 0 &amp; 1
  \end{pmatrix}.
\end{align*}</span> 所以 <span class="tex-math tex-display">\bm{A}^{-1} = \begin{pmatrix}
    \frac{1}{2} &amp; -1 &amp; 0 &amp; 0 \\
    0 &amp; 1 &amp; -1 &amp; 0 \\
    0 &amp; 0 &amp; 1 &amp; -1 \\
    0 &amp; 0 &amp; 0 &amp; 1
  \end{pmatrix},</span> 从而 <span class="tex-math tex-display">\bm{A}^* = 2\bm{A}^{-1} = \begin{pmatrix}
    1 &amp; -2 &amp; 0 &amp; 0 \\
    0 &amp; 2 &amp; -2 &amp; 0 \\
    0 &amp; 0 &amp; 2 &amp; -2 \\
    0 &amp; 0 &amp; 0 &amp; 2
  \end{pmatrix}.</span></p>
</div>

## 六、（12 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">n \ge 2</span> 为正整数，<span class="tex-math">\mathbb{R}_{n-1}[x]</span> 表示次数小于 <span class="tex-math">n</span> 的所有实系数多项式构成的线性空间. 对于正整数 <span class="tex-math">k</span>，用 <span class="tex-math">V_k</span> 表示 <span class="tex-math">\mathbb{R}_{n-1}[x]</span> 中满足 <span class="tex-math">\int_0^k f(x)\,\mathrm{d}x = 0</span> 的多项式的集合.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">V_k</span> 是 <span class="tex-math">\mathbb{R}_{n-1}[x]</span> 的线性子空间.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对于 <span class="tex-math">j = 1, \dots, n - 1</span>，设 <span class="tex-math">f_j(x) = 1 - \dfrac{j+1}{k^j} x^j</span>. 证明：<span class="tex-math">f_1, \dots, f_{n-1}</span> 是 <span class="tex-math">V_k</span> 的一组基.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设多项式 <span class="tex-math">f(x)</span> 满足 <span class="tex-math">f(x) \in \bigcap_{k=1}^n V_k</span>. 证明：<span class="tex-math">f(x) = 0</span>.</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>由积分的线性性可以得到 <span class="tex-math">V_k</span> 是 <span class="tex-math">\mathbb{R}_{n-1}[x]</span> 的子空间。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>容易验证 <span class="tex-math">f_j(x) \in V_k</span>。下面先验证它们线性无关。事实上这点也是比较显然的，因为 <span class="tex-math">f_j(x)</span> 的次数不相同。假设存在一系列常数 <span class="tex-math">\{\alpha_1, \dots, \alpha_{n-1}\}</span>，使得 <span class="tex-math tex-display">\sum_{j=1}^{n-1} \alpha_j f_j(x) = 0.</span> 比较两边各次项系数就可以得到 <span class="tex-math">\alpha_j = 0</span>，从而 <span class="tex-math">f_j(x)</span> 线性无关。</p>
<p>假设 <span class="tex-math">g(x) = a_0 + a_1 x + \cdots + a_{n-1} x^{n-1} \in V_k</span>，那么就可以得到 <span class="tex-math tex-display">\int_0^k f(x)\,\mathrm{d}x = \sum_{i=0}^{n-1} \frac{k^{i+1}}{i+1} a_i = 0.</span> <span class="exam-errata">（勘误：上式 <span class="tex-math">f(x)</span> 应为 <span class="tex-math">g(x)</span>）</span> 很容易发现这是一个关于 <span class="tex-math">a_0, \dots, a_{n-1}</span> 的线性方程，并且解空间（即 <span class="tex-math">V_k</span>）的维数是 <span class="tex-math">n - 1</span>。而我们已经证明向量组 <span class="tex-math">\{f_1, \dots, f_{n-1}\}</span> 线性无关，而恰好其中有 <span class="tex-math">n - 1</span> 个向量，从而它们就是 <span class="tex-math">V_k</span> 的一组基。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><strong>法一：</strong> 假设 <span class="tex-math">g(x) = a_0 + a_1 x + \cdots + a_{n-1} x^{n-1} \in \bigcap_{k=1}^n V_k</span>，则有 <span class="tex-math tex-display">\int_0^k f(x)\,\mathrm{d}x = \sum_{i=0}^{n-1} \frac{k^{i+1}}{i+1} a_i = 0,\qquad k = 1, \dots, n.</span> <span class="exam-errata">（勘误：上式 <span class="tex-math">f(x)</span> 应为 <span class="tex-math">g(x)</span>）</span>对应的线性方程组可以写成如下的形式： <span class="tex-math tex-display">\begin{pmatrix}
      1 &amp; 1 &amp; \cdots &amp; 1 \\
      2 &amp; 2^2 &amp; \cdots &amp; 2^n \\
      \vdots &amp; \vdots &amp; &amp; \vdots \\
      n &amp; n^2 &amp; \cdots &amp; n^n
    \end{pmatrix}
    \begin{pmatrix}
      a_0 \\
      \frac{a_1}{2} \\
      \vdots \\
      \frac{a_{n-1}}{n}
    \end{pmatrix} = \bm{0}.</span> 注意到系数矩阵是 Vandermonde 矩阵，所以它的行列式非零，从而该方程组有唯一解，即零解。</p>
<p><strong>法二：</strong> 法一中有一步在我看来是比较巧妙的，就是在最后将线性方程组的未知数转化成了 <span class="tex-math">\dfrac{a_i}{i+1}</span>。这一步可能不是那么容易能想到。下面提供一种在我看来更加自然的想法。</p>
<p>对 <span class="tex-math">g(x) \in \bigcap_{k=1}^n V_k,\; g(x) \ne 0</span>，我们由积分的线性性可以得到 <span class="tex-math tex-display">\int_i^{i+1} g(x)\,\mathrm{d}x = 0,\qquad i = 0, \dots, n - 1.</span> 由积分中值定理得到存在 <span class="tex-math">\xi_0, \dots, \xi_{n-1}</span>，使得 <span class="tex-math tex-display">g(\xi_i) = 0,\qquad i = 0, \dots, n - 1,</span> 其中 <span class="tex-math">\xi_i \in (i, i+1)</span>。但是由于 <span class="tex-math">g(x) \ne 0</span> 是一个次数小于 <span class="tex-math">n</span> 的多项式，所以它至多有 <span class="tex-math">n - 1</span> 个零点，矛盾。所以 <span class="tex-math">g(x) = 0</span>。</p>
</dd>
</dl>
</div>

## 七、（8 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设矩阵 <span class="tex-math">\bm{A}, \bm{B}, \bm{C}</span> 依次为 <span class="tex-math">m \times n, n \times s, s \times t</span> 矩阵. 证明下列关于矩阵的秩的不等式： <span class="tex-math tex-display">r(\bm{A}\bm{B}\bm{C}) \ge r(\bm{A}\bm{B}) + r(\bm{B}\bm{C}) - r(\bm{B}).</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">\bm{A}</span> 是 <span class="tex-math">n</span> 阶方阵. 证明： <span class="tex-math tex-display">r(\bm{A}^n) = r(\bm{A}^{n+1}) = r(\bm{A}^{n+2}) = \cdots.</span></p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>考虑分块初等变换如下： <span class="tex-math tex-display">\begin{align*}
    \begin{pmatrix} \bm{A}\bm{B}\bm{C} &amp; \bm{0} \\ \bm{0} &amp; \bm{B} \end{pmatrix}
    &amp;\to \begin{pmatrix} \bm{A}\bm{B}\bm{C} &amp; \bm{A}\bm{B} \\ \bm{0} &amp; \bm{B} \end{pmatrix} \\
    &amp;\to \begin{pmatrix} \bm{0} &amp; \bm{A}\bm{B} \\ -\bm{B}\bm{C} &amp; \bm{B} \end{pmatrix} \\
    &amp;\to \begin{pmatrix} \bm{A}\bm{B} &amp; \bm{0} \\ \bm{B} &amp; \bm{B}\bm{C} \end{pmatrix}.
\end{align*}</span> 由此可得 <span class="tex-math tex-display">r(\bm{A}\bm{B}\bm{C}) + r(\bm{B}) = r\begin{pmatrix} \bm{A}\bm{B}\bm{C} &amp; \bm{0} \\ \bm{0} &amp; \bm{B} \end{pmatrix} = r\begin{pmatrix} \bm{A}\bm{B} &amp; \bm{0} \\ \bm{B} &amp; \bm{B}\bm{C} \end{pmatrix} \ge r(\bm{A}\bm{B}) + r(\bm{B}\bm{C}).</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>首先，我们证明如果存在一个 <span class="tex-math">k \in \mathbb{N}_+</span>，使得 <span class="tex-math">r(\bm{A}^k) = r(\bm{A}^{k+1})</span>，那么 <span class="tex-math tex-display">r(\bm{A}^k) = r(\bm{A}^{k+1}) = r(\bm{A}^{k+2}) = \cdots.</span> 根据归纳法，我们只需要证明 <span class="tex-math">r(\bm{A}^{k+1}) = r(\bm{A}^{k+2})</span> 即可。首先 <span class="tex-math tex-display">r(\bm{A}^{k+2}) = r(\bm{A}^{k+1} \cdot \bm{A}) \le r(\bm{A}^{k+1}).</span> 下面只需要证明 <span class="tex-math">r(\bm{A}^{k+2}) \ge r(\bm{A}^{k+1})</span>。考虑下面三个线性方程组： <span class="tex-math tex-display">\bm{A}^k \bm{x} = \bm{0},\qquad \bm{A}^{k+1} \bm{x} = \bm{0},\qquad \bm{A}^{k+2} \bm{x} = \bm{0}.</span> 它们的解空间分别记作 <span class="tex-math">V_0, V_1, V_2</span>。注意到有一个显然的包含关系 <span class="tex-math">V_0 \subseteq V_1 \subseteq V_2</span>。</p>
<p>结合 <span class="tex-math">r(\bm{A}^k) = r(\bm{A}^{k+1})</span> 得到 <span class="tex-math">\dim(V_0) = \dim(V_1)</span>，从而 <span class="tex-math">V_0 = V_1</span>。那么我们接下来证明 <span class="tex-math">V_2 \subseteq V_1</span>。对任意 <span class="tex-math">\bm{x} \in V_2</span>，有 <span class="tex-math tex-display">\bm{A}^{k+2} \bm{x} = \bm{A}^{k+1} \cdot \bm{A}\bm{x} = \bm{0},</span> 从而我们得到 <span class="tex-math">\bm{A}\bm{x} \in V_1</span>。结合 <span class="tex-math">V_0 = V_1</span> 得到 <span class="tex-math">\bm{A}\bm{x} \in V_0</span>，于是有 <span class="tex-math tex-display">\bm{A}^k \cdot \bm{A}\bm{x} = \bm{0},</span> 即 <span class="tex-math">\bm{A}^{k+1}\bm{x} = \bm{0}</span>，所以 <span class="tex-math">\bm{x} \in V_1</span>。这就证明了 <span class="tex-math">V_2 \subseteq V_1</span>，于是 <span class="tex-math">\dim(V_2) \le \dim(V_1)</span>，所以就得到了 <span class="tex-math">\operatorname{rank}(\bm{A}^{k+2}) \ge \operatorname{rank}(\bm{A}^{k+1})</span>。再结合之前已经证明过的 <span class="tex-math">\operatorname{rank}(\bm{A}^{k+2}) \le \operatorname{rank}(\bm{A}^{k+1})</span>，我们就得到了 <span class="tex-math">\operatorname{rank}(\bm{A}^{k+1}) = \operatorname{rank}(\bm{A}^{k+2})</span>。</p>
<p>现在我们距离本题中得到的结论还差一步，那就是证明存在一个 <span class="tex-math">k \le n</span>，使得 <span class="tex-math">r(\bm{A}^k) = r(\bm{A}^{k+1})</span>。首先，如果 <span class="tex-math">\bm{A}</span> 可逆，那么 <span class="tex-math">\bm{A}^k</span> 可逆（<span class="tex-math">\forall\, k</span>），这样的话题目中的结论就自然成立了，所以我们下面只考虑 <span class="tex-math">\bm{A}</span> 不可逆的情况。我们假设这样的 <span class="tex-math">k</span> 不存在，那么就有 <span class="tex-math">r(\bm{A}^k) &gt; r(\bm{A}^{k+1})</span>。（注意，按照逻辑来讲，这里得到的应该是 <span class="tex-math">r(\bm{A}^k) \ne r(\bm{A}^{k+1})</span>，但是之前已经证明过了 <span class="tex-math">r(\bm{A}^k) \le r(\bm{A}^{k+1})</span><span class="exam-errata">（勘误：实际已证得的是 <span class="tex-math">r(\bm{A}^k) \ge r(\bm{A}^{k+1})</span>）</span>，所以这里就直接得到了 <span class="tex-math">r(\bm{A}^k) &gt; r(\bm{A}^{k+1})</span>。）将这个结论稍微变形一下就得到了 <span class="tex-math tex-display">r(\bm{A}^{k+1}) \le r(\bm{A}^k) - 1.</span> 那么利用归纳法（或者只是简单的递推）就可以得到 <span class="tex-math tex-display">r(\bm{A}^n) \le r(\bm{A}) - (n - 1).</span> 由于 <span class="tex-math">\bm{A}</span> 不可逆，所以 <span class="tex-math">r(\bm{A}) \le n - 1</span>，从而 <span class="tex-math">r(\bm{A}^n) \le 0</span>，这迫使 <span class="tex-math">r(\bm{A}^n) = 0</span>，即 <span class="tex-math">\bm{A}</span> 是零矩阵<span class="exam-errata">（勘误：应为 <span class="tex-math">\bm{A}^n</span> 是零矩阵）</span>，那么题目中的结论自然成立。综上，我们得到了原结论成立。</p>
</dd>
</dl>
</div>
