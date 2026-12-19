---
title: "2019 年秋季学期线性代数 B1 期末试卷及参考解答"
---

# 2019 年秋季学期线性代数 B1 期末试卷及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-b1/2019-fall-final) / [答案](/math/linear-algebra-b1/2019-fall-final-answers) / **试题+答案** · [下载 PDF（131 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2019-fall-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2019-fall-final/2019-fall-final.tex)

</div>

## 一、填空题（每题 4 分，共 24 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设三维向量 <span class="tex-math">\alpha, \beta</span> 满足 <span class="tex-math">\alpha^T \beta = 2</span>，则 <span class="tex-math">\beta \alpha^T</span> 的特征值为 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\beta\alpha^T</span> 与 <span class="tex-math">\alpha^T\beta</span> 的非零特征值相同，而 <span class="tex-math">\alpha^T\beta = 2</span> 是一个实数，所以它的特征值就是本身。因此 <span class="tex-math">\beta\alpha^T</span> 的特征值为 <span class="tex-math">0, 2</span>，代数重数分别是 <span class="tex-math">2, 1</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">4</span> 阶矩阵 <span class="tex-math">A</span> 与 <span class="tex-math">B</span> 相似，<span class="tex-math">I</span> 为单位矩阵。若矩阵 <span class="tex-math">A</span> 的特征值为 <span class="tex-math">1, 2, 3, 4</span>，则行列式 <span class="tex-math">|B^{-1} - I| =</span> <span class="blank"></span>。</p>
<p><strong>【解答】</strong> 因为 <span class="tex-math">A</span> 与 <span class="tex-math">B</span> 相似，所以它们的特征值相同，即 <span class="tex-math">B</span> 的特征值是 <span class="tex-math">1, 2, 3, 4</span>。下面证明 <span class="tex-math">B^{-1}</span> 的特征值就是 <span class="tex-math">B</span> 的特征值的倒数，因为这是一个可以普遍使用的结论，所以下面把它写成命题的形式。</p>
<p><strong>命题.</strong> 若 <span class="tex-math">A</span> 可逆，有非零特征值 <span class="tex-math">\lambda</span>，则 <span class="tex-math">\dfrac{1}{\lambda}</span> 是 <span class="tex-math">A^{-1}</span> 的特征值。</p>
<p><strong>证明：</strong>设 <span class="tex-math">\lambda</span> 对应的特征向量为 <span class="tex-math">x</span>，则有 <span class="tex-math">Ax = \lambda x</span>。两边同时乘 <span class="tex-math">A^{-1}</span> 得到 <span class="tex-math tex-display">x = A^{-1}Ax = \lambda A^{-1}x.</span> 因为这里 <span class="tex-math">\lambda \neq 0</span>，那么我们就可以把它除到左侧： <span class="tex-math tex-display">\frac{1}{\lambda} x = A^{-1}x,</span> 即 <span class="tex-math">\dfrac{1}{\lambda}</span> 是 <span class="tex-math">A^{-1}</span> 的特征值，且 <span class="tex-math">x</span> 是对应的特征向量。</p>
<p>那么利用这个结论我们就可以知道 <span class="tex-math">B^{-1}</span> 的特征值为 <span class="tex-math">1, \frac{1}{2}, \frac{1}{3}, \frac{1}{3}</span><span class="exam-errata">（勘误：末项应为 <span class="tex-math">\frac{1}{4}</span>）</span>，而 <span class="tex-math">B^{-1} - I</span> 的特征值就是 <span class="tex-math">B^{-1}</span> 的特征值减 <span class="tex-math">1</span>，所以 <span class="tex-math">B^{-1} - I</span> 的特征值是 <span class="tex-math">0, -\frac{1}{2}, -\frac{2}{3}, -\frac{3}{4}</span>，从而 <span class="tex-math">B^{-1} - I</span> 的行列式就是特征值的乘积，就是 <span class="tex-math">0</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知矩阵 <span class="tex-math tex-display">\begin{pmatrix}
    -2 &amp; 0 &amp; 0 \\
    2 &amp; a &amp; 2 \\
    3 &amp; 1 &amp; 1
  \end{pmatrix}, \quad
  \begin{pmatrix}
    -1 &amp; 0 &amp; 0 \\
    0 &amp; 2 &amp; 0 \\
    0 &amp; 0 &amp; b
  \end{pmatrix}</span> 相似，则 <span class="tex-math">a + b =</span> <span class="blank"></span>。</p>
<p><strong>【解答】</strong> 由两个矩阵相似可得两个矩阵的特征值相同，而 <span class="tex-math">-2</span> 显然是 <span class="tex-math">A</span> 的特征值，从而 <span class="tex-math">-2</span> 是 <span class="tex-math">B</span> 的特征值，因此 <span class="tex-math">b = -2</span>。由两矩阵相似还可以得到 <span class="tex-math">\operatorname{tr}(A) = \operatorname{tr}(B)</span>，即 <span class="tex-math">a - 1 = b + 1</span>。所以 <span class="tex-math">a = 0</span>。因此 <span class="tex-math">a + b = -2</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设矩阵 <span class="tex-math tex-display">A = \begin{pmatrix}
    1 &amp; 0 &amp; 2 \\
    0 &amp; 1 &amp; 0 \\
    0 &amp; 0 &amp; 1
  \end{pmatrix},</span> 则 <span class="tex-math">A^{-1} =</span> <span class="blank"></span>。</p>
<p><strong>【解答】</strong> 直接计算即可： <span class="tex-math tex-display">A^{-1} = \begin{pmatrix}
    1 &amp; 0 &amp; -2 \\
    0 &amp; 1 &amp; 0 \\
    0 &amp; 0 &amp; 1
  \end{pmatrix}.</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math tex-display">A = \begin{pmatrix}
    2 &amp; -3 &amp; 1 \\
    1 &amp; a &amp; 1 \\
    5 &amp; 0 &amp; 3
  \end{pmatrix},</span> 且 <span class="tex-math">A</span> 的秩为 <span class="tex-math">2</span>，则 <span class="tex-math">a =</span> <span class="blank"></span>。</p>
<p><strong>【解答】</strong> 做初等变换： <span class="tex-math tex-display">A \longrightarrow \begin{pmatrix}
    0 &amp; -3 - 2a &amp; -1 \\
    1 &amp; a &amp; 1 \\
    0 &amp; -5a &amp; -2
  \end{pmatrix}.</span> 由于 <span class="tex-math">\operatorname{rank}(A) = 2</span>，所以行列式等于 <span class="tex-math">0</span>，计算可得 <span class="tex-math tex-display">6 + 4a - 5a = 0,</span> 则 <span class="tex-math">a = 6</span>。</p>
<p><strong>注.</strong> 如果是解答题的话，严谨来说还要验证 <span class="tex-math">a = 6</span> 时 <span class="tex-math">\operatorname{rank}(A)</span> 是否等于 <span class="tex-math">2</span>，因为由行列式等于 <span class="tex-math">0</span> 还可以推出 <span class="tex-math">\operatorname{rank}(A) = 1</span>。但是因为这是填空，解出来也只有一个解，所以可以偷个懒。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设三阶矩阵 <span class="tex-math">A = (a_{ij})</span> 满足 <span class="tex-math">A^* = A^T</span>，且 <span class="tex-math">a_{11} = a_{12} = a_{13}</span>，则 <span class="tex-math">a_{11} =</span> <span class="blank"></span>。</p>
<p><strong>【解答】</strong> 假设 <span class="tex-math">a_{11} = a_{12} = a_{13} = a</span>，下面对 <span class="tex-math">a</span> 的正负性进行讨论。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>若 <span class="tex-math">a = 0</span>，则由 <span class="tex-math">A^* = A^T</span> 可得 <span class="tex-math tex-display">a_{11} = A_{11}, \quad a_{12} = A_{12}, \quad a_{13} = A_{13},</span> 从而 <span class="tex-math">A_{11} = A_{12} = A_{13} = 0</span>。而若 <span class="tex-math">i &gt; 1</span>，则 <span class="tex-math">A_{ij}</span> 的第一行全零，从而 <span class="tex-math">A_{ij} = 0</span>。则 <span class="tex-math">A</span> 的所有二阶代数余子式全为 <span class="tex-math">0</span>，从而 <span class="tex-math">\operatorname{rank}(A) &lt; 2</span>。若 <span class="tex-math">\operatorname{rank}(A) = 1</span>，则有 <span class="tex-math">\operatorname{rank}(A^*) = 0</span>，这与 <span class="tex-math">A^T = A^*</span> 矛盾，因此 <span class="tex-math">\operatorname{rank}(A) = 0</span>，所以 <span class="tex-math">a_{11} = 0</span> 满足条件。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>若 <span class="tex-math">a \neq 0</span>，则类似 (1)<span class="exam-errata">（勘误：应指 (a)）</span> 可以得到 <span class="tex-math tex-display">A_{11} = A_{12} = A_{13} = a &gt; 0,</span> <span class="exam-errata">（勘误：由 <span class="tex-math">a \neq 0</span> 不能推出 <span class="tex-math">a &gt; 0</span>，漏讨论 <span class="tex-math">a &lt; 0</span>）</span> 所以 <span class="tex-math">|A| = a_{11}A_{11} + a_{12}A_{12} + a_{13}A_{13} = 3a^2 &gt; 0</span>。由 <span class="tex-math">A^T = A^*</span> 可知 <span class="tex-math tex-display">|A| = |A^*| = |A|^2,</span> 所以 <span class="tex-math">|A| = 1</span>，则 <span class="tex-math">3a^2 = 1</span>，结合 <span class="tex-math">a &gt; 0</span> 可知 <span class="tex-math">a = \pm\dfrac{\sqrt{3}}{3}</span><span class="exam-errata">（勘误：与上文“结合 <span class="tex-math">a &gt; 0</span>”矛盾；实际 <span class="tex-math">a</span> 可正可负，故 <span class="tex-math">a = \pm\frac{\sqrt{3}}{3}</span>）</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>

## 二、判断题（每题 5 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>下列两矩阵是否相似？是否相合？说明理由。 <span class="tex-math tex-display">A = \begin{pmatrix}
    2 &amp; -1 &amp; -1 \\
    -1 &amp; 2 &amp; -1 \\
    -1 &amp; -1 &amp; 2
  \end{pmatrix}, \quad
  B = \begin{pmatrix}
    1 &amp; 0 &amp; 0 \\
    0 &amp; 1 &amp; 0 \\
    0 &amp; 0 &amp; 0
  \end{pmatrix}.</span></p>
<p><strong>【解答】</strong> 不相似，相合。</p>
<p>考察 <span class="tex-math">A</span> 的特征值即可。计算可得 <span class="tex-math">A</span> 的特征值为 <span class="tex-math tex-display">\lambda_1 = 3, \quad \lambda_2 = 3, \quad \lambda_3 = 0.</span> 因此 <span class="tex-math">A</span> 与 <span class="tex-math">B</span> 不相似，考察正负惯性指数可得 <span class="tex-math">A</span> 与 <span class="tex-math">B</span> 相合。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 为 <span class="tex-math">m \times n</span> 矩阵，<span class="tex-math">B</span> 为 <span class="tex-math">n \times m</span> 的矩阵，<span class="tex-math">AB = I</span>，其中 <span class="tex-math">I</span> 为 <span class="tex-math">m</span> 阶单位矩阵。则秩<span class="tex-math">(A)</span>是否一定等于秩<span class="tex-math">(B)</span>？说明理由。</p>
<p><strong>【解答】</strong> 成立。下面证明 <span class="tex-math">\operatorname{rank}(A) = \operatorname{rank}(B) = m</span>。</p>
<p>首先，一定有 <span class="tex-math">m \leqslant n</span>，否则若 <span class="tex-math">m &gt; n</span>，则有 <span class="tex-math tex-display">\operatorname{rank}(AB) \leqslant \min\{\operatorname{rank}(A), \operatorname{rank}(B)\} &lt; n &lt; m,</span> 这与 <span class="tex-math">AB = I_m</span> 矛盾。所以 <span class="tex-math">m \leqslant n</span>。这就导致了 <span class="tex-math">\operatorname{rank}(A) \leqslant m</span>，<span class="tex-math">\operatorname{rank}(B) \leqslant m</span>，再利用一遍上面的不等式： <span class="tex-math tex-display">m \geqslant \min\{\operatorname{rank}(A), \operatorname{rank}(B)\} \geqslant \operatorname{rank}(AB) = m,</span> 这迫使 <span class="tex-math">\operatorname{rank}(A) = \operatorname{rank}(B) = m</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">a_{ij} = \dfrac{i}{j}</span>，<span class="tex-math">i, j = 1, \dots, n</span>。二次型 <span class="tex-math">f(x_1, \dots, x_n) = \sum_{i=1}^{n} (a_{i1} x_1 + \dots + a_{in} x_n)^2</span> 的符号差是否为 <span class="tex-math">n</span>？说明理由。</p>
<p><strong>【解答】</strong> 不是。</p>
<p>注意到 <span class="tex-math">f(x_1, \dots, x_n) \geqslant 0</span>，所以负惯性指数一定为 <span class="tex-math">0</span>。因此考虑符号差只需要考虑正惯性指数是否为 <span class="tex-math">n</span>，即 <span class="tex-math">f</span> 是否正定。下面通过证明存在 <span class="tex-math">x \neq 0</span>，使得 <span class="tex-math">f(x) = 0</span> 来证明 <span class="tex-math">f</span> 不是正定的。</p>
<p>考虑方程组 <span class="tex-math tex-display">\sum_{j=1}^{n} a_{ij} x_j = 0, \quad i = 1, \dots, n,</span> 它对应的矩阵是 <span class="tex-math tex-display">A = \begin{pmatrix}
    a_{11} &amp; a_{12} &amp; \cdots &amp; a_{1n} \\
    a_{21} &amp; a_{22} &amp; \cdots &amp; a_{2n} \\
    \vdots &amp; \vdots &amp; &amp; \vdots \\
    a_{n1} &amp; a_{n2} &amp; \cdots &amp; a_{nn}
  \end{pmatrix}.</span> 注意到由 <span class="tex-math">a_{ij}</span> 的定义，<span class="tex-math">A</span> 可以写成 <span class="tex-math tex-display">A = \begin{pmatrix}
    1 \\ 2 \\ \vdots \\ n
  \end{pmatrix}
  \begin{pmatrix}
    1 &amp; \dfrac{1}{2} &amp; \cdots &amp; \dfrac{1}{n}
  \end{pmatrix}.</span> 因此 <span class="tex-math">\operatorname{rank}(A) = 1</span>，从而存在 <span class="tex-math">x \neq 0</span>，使得 <span class="tex-math">Ax = 0</span>。因此 <span class="tex-math">f</span> 不是正定的，从而它的正惯性指数不是 <span class="tex-math">n</span>，从而符号差不是 <span class="tex-math">n</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设方阵 <span class="tex-math">A</span> 的每行元素之和都为 <span class="tex-math">1</span>。那么 <span class="tex-math">A^5</span> 的每行元素之和是否为 <span class="tex-math">1</span>？说明理由。</p>
<p><strong>【解答】</strong> 是。</p>
<p>由题可得 <span class="tex-math tex-display">A \begin{pmatrix} 1 \\ 1 \\ \vdots \\ 1 \end{pmatrix} = \begin{pmatrix} 1 \\ 1 \\ \vdots \\ 1 \end{pmatrix},</span> 归纳即得 <span class="tex-math tex-display">A^k \begin{pmatrix} 1 \\ 1 \\ \vdots \\ 1 \end{pmatrix} = \begin{pmatrix} 1 \\ 1 \\ \vdots \\ 1 \end{pmatrix},</span> 从而 <span class="tex-math">A^k</span> 的每行元素之和为 <span class="tex-math">1</span>。</p>
</dd>
</dl>
</div>

## 三、计算及证明题（共 56 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（8 分）设 <span class="tex-math">3</span> 阶实对称正交矩阵 <span class="tex-math">A</span> 非负定<span class="exam-errata">（勘误：“非负定”与特征值 <span class="tex-math">-1</span> 及 <span class="tex-math">|A| = -1</span> 矛盾）</span>，<span class="tex-math">|A| = -1</span>，且 <span class="tex-math">(1, 1, 1)^T</span> 为对应于特征值 <span class="tex-math">-1</span> 的特征向量，求 <span class="tex-math">A</span>。</p>
<p><strong>【解答】</strong> 由于 <span class="tex-math">A</span> 是实对称阵，所以 <span class="tex-math">A</span> 的特征值全是实数。由于 <span class="tex-math">A</span> 非负定，所以 <span class="tex-math">A</span> 的特征值不全为负数<span class="exam-errata">（勘误：非负定应指全部特征值非负）</span>。由于 <span class="tex-math">A</span> 是正交阵，所以 <span class="tex-math">A</span> 的特征值的模长为 <span class="tex-math">1</span>，结合 <span class="tex-math">A</span> 的特征值全是实数可知 <span class="tex-math">A</span> 的特征值只能是 <span class="tex-math">1</span> 或 <span class="tex-math">-1</span>。又由于 <span class="tex-math">A</span> 非负定，所以 <span class="tex-math">A</span> 的特征值不全为负数<span class="exam-errata">（勘误：同上，非负定应指全部特征值非负）</span>。从而 <span class="tex-math">A</span> 有一个特征值是 <span class="tex-math">1</span>。由题可得 <span class="tex-math">-1</span> 是 <span class="tex-math">A</span> 的特征值，下面考虑第三个特征值。若第三个特征值是 <span class="tex-math">-1</span>，则 <span class="tex-math">\det(A) = \prod_{i=1}^3 \lambda_i = 1</span>，矛盾，所以第三个特征值一定是 <span class="tex-math">1</span>。</p>
<p>我们已经求出了 <span class="tex-math">A</span> 的特征值，下面来考虑特征向量。我们知道实对称矩阵的属于不同特征值的特征向量彼此正交，所以属于 <span class="tex-math">1</span> 的特征向量 <span class="tex-math">x = (x_1, x_2, x_3)^T</span> 一定满足 <span class="tex-math tex-display">x_1 + x_2 + x_3 = 0.</span> 这个方程组的解空间的一组基为 <span class="tex-math tex-display">\alpha_1 = \begin{pmatrix} 1 \\ -1 \\ 0 \end{pmatrix}, \quad
  \alpha_2 = \begin{pmatrix} 1 \\ 0 \\ -1 \end{pmatrix}.</span> 而因为实对称阵一定可以相似对角化，所以一定有 <span class="tex-math">3</span> 个线性无关的特征向量，所以 <span class="tex-math">\alpha_1, \alpha_2</span> 就是特征值 <span class="tex-math">1</span> 的特征向量。所以记 <span class="tex-math tex-display">P = \begin{pmatrix}
    1 &amp; 1 &amp; 1 \\
    1 &amp; -1 &amp; 0 \\
    1 &amp; 0 &amp; -1
  \end{pmatrix},</span> 则有 <span class="tex-math tex-display">A = P \begin{pmatrix}
    -1 &amp; 0 &amp; 0 \\
    0 &amp; 1 &amp; 0 \\
    0 &amp; 0 &amp; 1
  \end{pmatrix} P^{-1}.</span> 计算可得 <span class="tex-math tex-display">A = \begin{pmatrix}
    \frac{1}{3} &amp; -\frac{2}{3} &amp; -\frac{2}{3} \\[4pt]
    -\frac{2}{3} &amp; \frac{1}{3} &amp; -\frac{2}{3} \\[4pt]
    -\frac{2}{3} &amp; -\frac{2}{3} &amp; \frac{1}{3}
  \end{pmatrix}.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（8 分）令 <span class="tex-math tex-display">A = \begin{pmatrix}
    1 &amp; \frac{1}{2} &amp; 0 \\[4pt]
    \frac{1}{2} &amp; 1 &amp; -\frac{1}{2} \\[4pt]
    \frac{1}{2} &amp; \frac{1}{2} &amp; \frac{1}{2}
  \end{pmatrix},</span> <span class="tex-math">\alpha = (3, -1, 2)^T</span>。求 <span class="tex-math">\lim_{n \to +\infty} |A^n \alpha|</span>。这里 <span class="tex-math">|\cdot|</span> 表示向量的长度。</p>
<p><strong>【解答】</strong> <strong>法一：</strong>正常按照 B1 的思想，这题的做法应该是计算 <span class="tex-math">A</span> 的相似对角化，这样 <span class="tex-math">A^n</span> 就能够用一个统一的形式表示出来。但是通过计算可得这个矩阵是无法相似对角化的，特征值 <span class="tex-math">1</span> 的代数重数与几何重数不相等。个人认为本题（原文印作“本体”）比较自然的一个想法是归纳，也就是算前几项观察一下，你可能就能够发现 <span class="tex-math tex-display">A^n \alpha = \begin{pmatrix}
    2 + \frac{1}{2^n} \\[4pt]
    -\frac{1}{2^n} \\[4pt]
    2
  \end{pmatrix},</span> 归纳证明即可。</p>
<p><strong>法二：</strong>有位同学为我提供了另一种方法，计算可得 <span class="tex-math">A</span> 有两个特征值，<span class="tex-math">1</span> 与 <span class="tex-math">\frac{1}{2}</span>。<span class="tex-math">1</span> 对应的特征向量是 <span class="tex-math tex-display">\alpha_1 = \begin{pmatrix} 1 \\ 0 \\ 1 \end{pmatrix},</span> <span class="tex-math">\frac{1}{2}</span> 对应的特征向量是 <span class="tex-math tex-display">\alpha_2 = \begin{pmatrix} 1 \\ -1 \\ 0 \end{pmatrix}.</span> 所以我们就能将 <span class="tex-math">\alpha</span> 分解为特征向量的线性组合 <span class="tex-math">\alpha = 2\alpha_1 + \alpha_2</span>，这样也能得到 <span class="tex-math tex-display">A^n \alpha = \begin{pmatrix}
    2 + \frac{1}{2^n} \\[4pt]
    -\frac{1}{2^n} \\[4pt]
    2
  \end{pmatrix}.</span> <span class="exam-note">（注：原解答此处止于 <span class="tex-math">A^n\alpha</span>，未继续写出最终极限值。）</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（8 分）设 <span class="tex-math">T</span> 是 <span class="tex-math">n</span> 维线性空间 <span class="tex-math">V</span> 的线性变换，<span class="tex-math">n &gt; 1</span>，<span class="tex-math">\alpha \in V</span>。设 <span class="tex-math">T^n \alpha = 0</span>，但是 <span class="tex-math">T^{n-1} \alpha \neq 0</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求证：向量组 <span class="tex-math">\alpha, T\alpha, \dots, T^{n-1}\alpha</span> 线性无关。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求证：<span class="tex-math">T</span> 不能对角化。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>假设向量组线性相关，则存在一系列常数使得 <span class="tex-math tex-display">\lambda_0 \alpha + \dots + \lambda_{n-1} T^{n-1}\alpha = 0.</span> 两边同时作用 <span class="tex-math">n - 1, n - 2, \dots, 1</span> 次<span class="exam-errata">（勘误：应作用 <span class="tex-math">T^{n-1}, T^{n-2}, \dots, T, I</span>（最后还需用原式得 <span class="tex-math">\lambda_{n-1}=0</span>））</span> 即可依次得到 <span class="tex-math">\lambda_i = 0</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>假设 <span class="tex-math">T</span> 可对角化。首先，因为 <span class="tex-math">T^{n-1}\alpha \neq 0</span>，所以 <span class="tex-math">T \neq 0</span>，所以 <span class="tex-math">T</span> 的特征值不全为 <span class="tex-math">0</span>（<span class="tex-math">T</span> 可对角化）。则存在向量 <span class="tex-math">x</span>，使得 <span class="tex-math">T^n x \neq 0</span>，这里只需要取 <span class="tex-math">x</span> 是非零特征值的特征向量即可。在 (1) 中已经证明了向量组 <span class="tex-math">\alpha, T\alpha, \dots, T^{n-1}\alpha</span> 线性无关，结合 <span class="tex-math">\dim(V) = n</span> 可得这个向量组是 <span class="tex-math">V</span> 的一组基，从而 <span class="tex-math">x</span> 可以被这组基线性表示，即 <span class="tex-math tex-display">x = \mu_0 \alpha + \dots + \mu_{n-1} T^{n-1}\alpha,</span> 于是可以得到 <span class="tex-math">T^n x = 0</span>（原文印作 <span class="tex-math">Tx = 0</span>），矛盾。从而 <span class="tex-math">T</span> 不可对角化。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（6 分）设 <span class="tex-math">K</span> 为集合 <span class="tex-math">\{c_1 + c_2 x + c_3 \cos x : c_1, c_2, c_3 \in \mathbb{R}\}</span> 在通常的函数加法和数乘下构成的线性空间。定义内积 <span class="tex-math">\langle f, g \rangle = \int_{-\pi}^{\pi} f(x) g(x) \,\mathrm{d}x</span>。从 <span class="tex-math">1, x, \cos x</span> 出发，构造 <span class="tex-math">K</span> 的一个标准正交基。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
  e_1 &amp;= \frac{1}{|1|} = \frac{1}{\sqrt{2\pi}}, \\
  \alpha_2 &amp;= x - \langle x, e_1 \rangle e_1 = x, \\
  e_2 &amp;= \frac{x}{|x|} = \frac{\sqrt{6}\,x}{2\pi^{\frac{3}{2}}}, \\
  \alpha_3 &amp;= \cos x - \langle \cos x, e_1 \rangle e_1 - \langle x, e_2 \rangle e_2 = \cos x, \\
  e_3 &amp;= \frac{\cos x}{\sqrt{\pi}}.
\end{align*}</span> <span class="exam-errata">（勘误：<span class="tex-math">\alpha_3</span> 式中最后一项内积应为 <span class="tex-math">\langle \cos x, e_2 \rangle</span>）</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（8 分）设 <span class="tex-math tex-display">A = \begin{pmatrix}
    10 &amp; 1 &amp; 2 &amp; 3 &amp; 3 \\
    1 &amp; 10 &amp; 2 &amp; 1 &amp; 0 \\
    2 &amp; 2 &amp; 10 &amp; 3 &amp; x \\
    3 &amp; 1 &amp; 3 &amp; 10 &amp; x \\
    3 &amp; 0 &amp; x &amp; x &amp; 10
  \end{pmatrix}.</span> 证明：当 <span class="tex-math">|x| &lt; 3</span> 时，<span class="tex-math">|A| &lt; 10^5</span>。</p>
<p><strong>【解答】</strong> 先来证明一个引理。</p>
<p><strong>引理.</strong> 设 <span class="tex-math">A</span> 的对角元全正，且 <span class="tex-math">A</span> 是严格主对角占优的对称矩阵，即对任意的 <span class="tex-math">i</span>，有 <span class="tex-math tex-display">|a_{ii}| &gt; \sum_{j=1,\, j\neq i}^{n} |a_{ij}|,</span> 则 <span class="tex-math">A &gt; 0</span>。</p>
<p>先来证明 <span class="tex-math">A</span> 可逆。假设 <span class="tex-math">|A| = 0</span>，则方程组 <span class="tex-math">Ax = 0</span> 有非零解 <span class="tex-math">w = (w_1, w_2, \dots, w_n)^T</span>，记 <span class="tex-math">|w_i| = \max_{j=1}^{n} |w_j|</span>，考察第 <span class="tex-math">i</span> 个方程： <span class="tex-math tex-display">a_{i1} w_1 + \dots + a_{in} w_n = 0.</span> 注意到 <span class="tex-math">w_i \neq 0</span>，则 <span class="tex-math tex-display">-a_{ii} = a_{i1}\frac{w_1}{w_i} + \dots + a_{i,i-1}\frac{w_{i-1}}{w_i} + a_{i,i+1}\frac{w_{i+1}}{w_i} + \dots + a_{i,n}\frac{w_n}{w_i}.</span> 等式两边同时取绝对值，由绝对值的三角不等式可得 <span class="tex-math tex-display">|a_{ii}| \leqslant \sum_{k=1,\, k\neq i}^{n} |a_{ik}| |c_i| \leqslant \sum_{k=1,\, k\neq i}^{n} |a_{ik}|,</span> <span class="exam-errata">（勘误：<span class="tex-math">|c_i|</span> 未定义，应为 <span class="tex-math">|w_k/w_i|</span>）</span> 这与 <span class="tex-math">A</span> 的严格主对角占优性质矛盾。因此 <span class="tex-math">|A| \neq 0</span>。下面考虑 <span class="tex-math">A</span> 的特征值。对 <span class="tex-math">A</span> 的特征多项式 <span class="tex-math">\det(\lambda I - A)</span>，当 <span class="tex-math">\lambda \leqslant 0</span> 时， <span class="tex-math tex-display">\det(\lambda I - A) = (-1)^n \det(-\lambda I + A),</span> 其中 <span class="tex-math">-\lambda \geqslant 0</span>，从而 <span class="tex-math">-\lambda I + A</span> 是严格主对角占优矩阵。由上面的结论可知，<span class="tex-math">-\lambda I + A</span> 可逆，从而 <span class="tex-math">\det(\lambda I - A) = (-1)^n \det(-\lambda I + A) \neq 0</span>。于是 <span class="tex-math">A</span> 的特征值不可能小于等于 <span class="tex-math">0</span>，而对称阵的特征值一定是实数，所以 <span class="tex-math">A</span> 的特征值全正。所以 <span class="tex-math">A</span> 正定。</p>
<p>下面来回到这道题。注意到 <span class="tex-math">A</span> 是一个对称阵，所以 <span class="tex-math">A</span> 的特征值都是实数。对于这题的结论，我们可以联想到均值不等式： <span class="tex-math tex-display">\sqrt[5]{\prod_{i=1}^{5} \lambda_i} \leqslant \frac{\sum_{i=1}^{5} \lambda_i}{5}.</span> 假如能够使用均值不等式（条件是 <span class="tex-math">\lambda_i \geqslant 0</span>），那么结合 <span class="tex-math tex-display">|A| = \prod_{i=1}^{5} \lambda_i, \qquad \operatorname{tr}(A) = \sum_{i=1}^{5} \lambda_i</span> 就可以得到结论。那么问题就是均值不等式的使用条件是否成立。注意到，在题目条件下，<span class="tex-math">A</span> 一定是一个严格主对角占优矩阵，可以得到 <span class="tex-math">A</span> 正定从而 <span class="tex-math">A</span> 的特征值全部大于 <span class="tex-math">0</span>。再利用均值不等式即得 <span class="tex-math tex-display">|A| \leqslant 10^5,</span> 其中等号成立当且仅当 <span class="tex-math">A</span> 有五个相同的特征值，结合 <span class="tex-math">A</span> 是实对称阵，可以得到 <span class="tex-math">A</span> 相似于 <span class="tex-math">10I</span>，但是我们知道与 <span class="tex-math">10I</span> 相似的只有它本身，导致矛盾，因此等号无法取到。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（8 分）设 <span class="tex-math">t</span> 为参数，讨论以下二次曲面的类型： <span class="tex-math tex-display">x_1^2 + x_2^2 + t x_3^2 + 4 x_1 x_2 + 2 x_1 x_3 + x_3 - 10 = 0.</span></p>
<p><strong>【解答】</strong> 左侧配方得到 <span class="tex-math tex-display">(2x_1 + x_2)^2 - \left(\sqrt{3}\,x_1 - \frac{\sqrt{3}}{3} x_3\right)^2 + \left(t + \frac{1}{3}\right)x_3^2 + x_3 - 10 = 0.</span> 下面对 <span class="tex-math">t</span> 的取值进行讨论。</p>
<p><strong>情况 1：</strong><span class="tex-math">t &gt; -\dfrac{1}{3}</span>。此时左侧可以继续配方得到 <span class="tex-math tex-display">(2x_1 + x_2)^2 - \left(\sqrt{3}\,x_1 - \frac{\sqrt{3}}{3} x_3\right)^2 + \left(\sqrt{t + \frac{1}{3}}\,x_3 + \frac{1}{2\sqrt{t + \frac{1}{3}}}\right)^2 = 10 + \frac{1}{4\left(t + \frac{1}{3}\right)}.</span> 则进行对应换元后可以得到这个二次型的规范型为 <span class="tex-math tex-display">\tilde{x}^2 + \tilde{y}^2 - \tilde{z}^2 = 1,</span> 对应着的二次曲面为单叶双曲面。</p>
<p><strong>情况 2：</strong><span class="tex-math">t = -\dfrac{1}{3}</span>。此时原等式化为 <span class="tex-math tex-display">(2x_1 + x_2)^2 - \left(\sqrt{3}\,x_1 - \frac{\sqrt{3}}{3} x_3\right)^2 + x_3 - 10 = 0.</span> 进行对应换元后，这个等式就可以化为 <span class="tex-math tex-display">\tilde{x}^2 - \tilde{y}^2 = \tilde{z},</span> 对应的曲面是双曲抛物面。</p>
<p><strong>情况 3：</strong><span class="tex-math">t &lt; -\dfrac{1}{3}</span>。则可以继续配方得到 <span class="tex-math tex-display">(2x_1 + x_2)^2 - \left(\sqrt{3}\,x_1 - \frac{\sqrt{3}}{3} x_3\right)^2 - \left(\sqrt{-t - \frac{1}{3}}\,x_3 - \frac{1}{2\sqrt{-t - \frac{1}{3}}}\right)^2 = 10 + \frac{1}{4\left(t + \frac{1}{3}\right)}.</span> 此时我们还需要继续分类：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><strong>情况 3.1：</strong><span class="tex-math">t &lt; -\dfrac{1}{3}</span> 且 <span class="tex-math">10 + \dfrac{1}{4\left(t + \frac{1}{3}\right)} &gt; 0</span>。此时进行相应换元后，原等式等价于 <span class="tex-math tex-display">\tilde{x}^2 - \tilde{y}^2 - \tilde{z}^2 = 1,</span> 这对应着双叶双曲面，此时的 <span class="tex-math">t</span> 的取值范围是 <span class="tex-math">t &lt; -\dfrac{43}{120}</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><strong>情况 3.2：</strong><span class="tex-math">t = -\dfrac{43}{120}</span>。则进行相应换元之后原等式等价于 <span class="tex-math tex-display">\tilde{x}^2 + \tilde{y}^2 = \tilde{z}^2,</span> 这对应着一个圆锥。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><strong>情况 3.3：</strong><span class="tex-math">-\dfrac{43}{120} &lt; t &lt; -\dfrac{1}{3}</span>。进行对应换元后原等式等价于 <span class="tex-math tex-display">\tilde{x}^2 + \tilde{y}^2 - \tilde{z}^2 = 1,</span> 这对应着单叶双曲面。</p>
</dd>
</dl>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">K</span> 是次数小于 <span class="tex-math">3</span> 的实系数多项式在通常的数乘及加法运算下构成的线性空间。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 <span class="tex-math">1, x + 2, x^2 + x + 3</span> 是 <span class="tex-math">K</span> 的一个基；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求线性变换 <span class="tex-math tex-display">T f := f'' - f</span> 在这个基底下的矩阵；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求 <span class="tex-math">T</span> 的特征向量。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>考虑这个向量组到自然基的过渡矩阵： <span class="tex-math tex-display">\begin{pmatrix} 1 &amp; x + 2 &amp; x^2 + x + 3 \end{pmatrix}
    = \begin{pmatrix} 1 &amp; x &amp; x^2 \end{pmatrix}
    \begin{pmatrix}
      1 &amp; 2 &amp; 3 \\
      0 &amp; 1 &amp; 1 \\
      0 &amp; 0 &amp; 1
    \end{pmatrix}.</span> 过渡矩阵是一个对角元非零的上三角阵，从而可逆。所以这个向量组是一组基。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{align*}
    T(1) &amp;= -1, \\
    T(x + 2) &amp;= -(x + 2), \\
    T(x^2 + x + 3) &amp;= 2 - (x^2 + x + 3).
\end{align*}</span> 则有 <span class="tex-math tex-display">T\begin{pmatrix} 1 &amp; x + 2 &amp; x^2 + x + 3 \end{pmatrix}
    = \begin{pmatrix} 1 &amp; x + 2 &amp; x^2 + x + 3 \end{pmatrix}
    \begin{pmatrix}
      -1 &amp; 0 &amp; 2 \\
      0 &amp; -1 &amp; 0 \\
      0 &amp; 0 &amp; -1
    \end{pmatrix},</span> 即在这组基下的矩阵为 <span class="tex-math tex-display">\begin{pmatrix}
      -1 &amp; 0 &amp; 2 \\
      0 &amp; -1 &amp; 0 \\
      0 &amp; 0 &amp; -1
    \end{pmatrix}.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>在 (2) 中我们已经求出了 <span class="tex-math">T</span> 在一组基下的矩阵，所以我们可以先计算这个矩阵的特征向量。显然这个矩阵有唯一特征值 <span class="tex-math">-1</span>。考察方程组 <span class="tex-math">(-I - A)x = 0</span> 可得特征向量为 <span class="tex-math tex-display">\alpha_1 = \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix}, \quad
    \alpha_2 = \begin{pmatrix} 0 \\ 1 \\ 0 \end{pmatrix},</span> 对应到 <span class="tex-math">V</span> 中的特征向量就是 <span class="tex-math">1, x</span><span class="exam-errata">（勘误：该基下第二基向量为 <span class="tex-math">x+2</span>，故应为 <span class="tex-math">1, x+2</span>）</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>
