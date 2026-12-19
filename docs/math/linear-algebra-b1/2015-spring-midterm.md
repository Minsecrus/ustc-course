---
title: "2015 年春季学期线性代数 B1 期中试卷"
---

# 2015 年春季学期线性代数 B1 期中试卷

<div class="exam-links">

**试题** / [答案](/math/linear-algebra-b1/2015-spring-midterm-answers) / [试题+答案](/math/linear-algebra-b1/2015-spring-midterm-with-answers) · [下载 PDF（56 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2015-spring-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2015-spring-midterm/2015-spring-midterm.tex)

</div>

## 一、填空题（共 20 分，每空 4 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">a, b</span> 为 <span class="tex-math">\mathbb{R}^3</span> 中向量，<span class="tex-math">|a| = \sqrt{3},\, |b| = 1</span>，数量积 <span class="tex-math">a \cdot b = \frac{\sqrt{3}}{2}</span>．则以 <span class="tex-math">a + 2b</span> 和 <span class="tex-math">a + b</span> 为邻边的平行四边形的面积为 <span class="blank"></span>．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>过点 <span class="tex-math">(1, -1, 1)</span> 和 <span class="tex-math">(2, 0, -1)</span>，且与 <span class="tex-math">x</span> 轴平行的平面方程为 <span class="blank"></span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>令 <span class="tex-math">A = S_{ij} D_i(\lambda) T_{ij}(\lambda)</span>，其中 <span class="tex-math">S_{ij}, D_i(\lambda), T_{ij}(\lambda)</span> 是三种初等方阵．则 <span class="tex-math">A^{-1} = \underline{\hspace{3.5cm}}</span>．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">A, B</span> 为三阶可逆方阵，<span class="tex-math">|A| = \lambda,\, |B| = \mu</span>，<span class="tex-math">M = \begin{pmatrix} O &amp; A^* \\ 2B &amp; O \end{pmatrix}</span>，其中 <span class="tex-math">A^*</span> 为 <span class="tex-math">A</span> 的伴随矩阵．则 <span class="tex-math">|M| = \underline{\hspace{2cm}}</span>．</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 为 <span class="tex-math">n</span> 阶方阵，<span class="tex-math">|A| = \lambda</span>，<span class="tex-math">A</span> 的每行元素之和为 <span class="tex-math">\mu \neq 0</span>，<span class="tex-math">A_{ij}</span> 为 <span class="tex-math">a_{ij}</span> 的代数余子式．则 <span class="tex-math">A_{11} + A_{21} + \cdots + A_{n1} = \underline{\hspace{2cm}}</span>．</p>
</dd>
</dl>
</div>

## 二、判断题（共 20 分，每题 5 分）：对的请简单说明理由，错的请举出反例．

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>三个向量 <span class="tex-math">a, b, c</span> 共面，则 <span class="tex-math">a</span> 能写成 <span class="tex-math">b, c</span> 的线性组合．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>若线性方程组变元的个数多于方程的个数，则方程组一定有无穷组解．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>两个 <span class="tex-math">n</span> 阶上三角方阵的乘积仍为上三角阵．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>初等变换不会改变矩阵的秩．</p>
</dd>
</dl>
</div>

## 三、（8 分）

<div class="exam-body" v-pre>
<p>直线 <span class="tex-math tex-display">\begin{cases}
A_1 x + B_1 y + C_1 z + D_1 = 0, \\
A_2 x + B_2 y + C_2 z + D_2 = 0
\end{cases}</span> 的系数满足什么条件才能使直线在坐标平面 <span class="tex-math">Oxz</span> 内？</p>
</div>

## 四、（8 分）

<div class="exam-body" v-pre>
<p>方阵 <span class="tex-math">A</span> 交换第 <span class="tex-math">k, l</span> 行得到 <span class="tex-math">B</span>，则伴随矩阵 <span class="tex-math">B^*</span> 可由 <span class="tex-math">A^*</span> 经过怎样的初等变换得到？</p>
</div>

## 五、（12 分）

<div class="exam-body" v-pre>
<p><span class="tex-math">\lambda</span> 为何值时，方程组 <span class="tex-math tex-display">\begin{cases}
\lambda x_1 + x_2 + x_3 = 1, \\
x_1 + \lambda x_2 + x_3 = \lambda, \\
x_1 + x_2 + \lambda x_3 = \lambda^2
\end{cases}</span> 无解，有唯一解，有无穷多解？有解时，解出这个方程组．</p>
</div>

## 六、（12 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A</span> 是元素全为 <span class="tex-math">1</span> 的 <span class="tex-math">n</span> 阶方阵，<span class="tex-math">B = \operatorname{diag}(a_1, a_2, \cdots, a_n)</span>，其中 <span class="tex-math">a_1 a_2 \cdots a_n \neq 0</span>，求 <span class="tex-math">A + B</span> 的行列式与逆．</p>
</div>

## 七、（10 分）

<div class="exam-body" v-pre>
<p><span class="tex-math">A, B</span> 分别为 <span class="tex-math">m \times n</span> 和 <span class="tex-math">n \times p</span> 阶矩阵且 <span class="tex-math">A \cdot B = O</span>．求证：<span class="tex-math">\operatorname{rank}(A) + \operatorname{rank}(B) \le n</span>．</p>
</div>

## 八、（10 分）

<div class="exam-body" v-pre>
<p><span class="tex-math">A \in F^{m \times n}</span>．则 <span class="tex-math">\operatorname{rank}(A) = r \Longleftrightarrow</span> 存在列满秩的矩阵 <span class="tex-math">B \in F^{m \times r}</span> 和行满秩的矩阵 <span class="tex-math">C \in F^{r \times n}</span> 使得 <span class="tex-math">A = B \cdot C</span>（此事实称为矩阵的满秩分解定理）．</p>
</div>
