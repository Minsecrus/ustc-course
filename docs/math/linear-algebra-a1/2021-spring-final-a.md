---
title: "2021 年春季学期线性代数 A1 期末试卷（A 卷）"
---

# 2021 年春季学期线性代数 A1 期末试卷（A 卷）

<div class="exam-links">

**试题** / [答案](/math/linear-algebra-a1/2021-spring-final-a-answers) / [试题+答案](/math/linear-algebra-a1/2021-spring-final-a-with-answers) · [下载 PDF（61 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a1/pdf/2021-spring-final-a.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a1/latex/2021-spring-final-a/2021-spring-final-a.tex)

</div>

<div class="exam-body" v-pre>
<p>说明：1．若某题有 a、b 两个版本，则选择其中 1 个版本，多做不得分．</p>
<p>2．不得使用计算器等电子设备．</p>
</div>

## 一、简答题（每小题 6 分，共 36 分）

<div class="exam-body" v-pre>
<p>需简要说明理由或举出例子，结果需化简．</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>写出一个 <span class="tex-math">2</span> 阶实方阵 <span class="tex-math">A</span>，满足 <span class="tex-math">A^4 - A^2 + I = O</span>．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知复方阵 <span class="tex-math">A</span> 的特征多项式为 <span class="tex-math">x^4 + x^3 + 1</span>．写出 <span class="tex-math">A^3</span> 的特征多项式．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知复方阵 <span class="tex-math">A</span> 的 Jordan 标准形为 <span class="tex-math">J_{2021}(0)</span>．写出 <span class="tex-math">A^{100}</span> 的 Jordan 标准形．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>对于任意复方阵 <span class="tex-math">A</span>，是否一定存在复方阵 <span class="tex-math">B</span>，使得 <span class="tex-math">B^2 = A</span>？</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>若 <span class="tex-math">n</span> 阶复方阵 <span class="tex-math">A, B</span> 都可以相似成对角阵，则 <span class="tex-math">AB</span> 是否一定可以相似成对角阵？</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>若 <span class="tex-math">n</span> 阶复方阵 <span class="tex-math">A, B</span> 满足对于任意 <span class="tex-math">x \in \mathbb{C}</span> 和 <span class="tex-math">k \in \mathbb{N}</span> 都有 <span class="tex-math">\operatorname{rank}(xI - A^k) = \operatorname{rank}(xI - B^k)</span>，则 <span class="tex-math">A</span> 与 <span class="tex-math">B</span> 是否一定相似？</p>
</dd>
</dl>
</div>

## 二、解答题（每小题 16 分，共 64 分）

<div class="exam-body" v-pre>
<p>需给出详细解答和证明过程．</p>
<dl class="exam-list">
<dt><span>7.</span></dt>
<dd>
<p>设复方阵 <span class="tex-math">A, B</span> 的特征多项式都等于其最小多项式，即 <span class="tex-math">\varphi_A = d_A, \varphi_B = d_B</span>．证明：当且仅当 <span class="tex-math">\varphi_B</span> 整除 <span class="tex-math">\varphi_A</span> 时，存在列满秩矩阵 <span class="tex-math">P</span> 使得 <span class="tex-math">AP = PB</span>．</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>设 <span class="tex-math">m, n</span> 是正整数，映射 <span class="tex-math">f\colon \mathbb{C}^{m\times m} \to \mathbb{C}^{n\times n}</span> 满足：对于任意 <span class="tex-math">X, Y \in \mathbb{C}^{m\times m}</span> 和 <span class="tex-math">\lambda \in \mathbb{C}</span>，有 <span class="tex-math">f(X + Y) = f(X) + f(Y)</span>，<span class="tex-math">f(\lambda X) = \lambda f(X)</span>，<span class="tex-math">f(XY) = f(X)f(Y)</span>，<span class="tex-math">f(I_m) = I_n</span>．</p>
<p>证明：<span class="tex-math">f</span> 是单射并且 <span class="tex-math">m</span> 整除 <span class="tex-math">n</span>．</p>
</dd>
<dt><span>9a.</span></dt>
<dd>
<p>（1）把实方阵 <span class="tex-math">A = \begin{pmatrix} 2 &amp; 2 &amp; 1 \\ 1 &amp; 3 &amp; 1 \\ 1 &amp; 2 &amp; 3 \end{pmatrix}</span> 表示成 <span class="tex-math">A = QR</span> 的形式，其中 <span class="tex-math">Q</span> 是正交方阵，<span class="tex-math">R</span> 是上三角方阵，<span class="tex-math">R</span> 的对角元素都是正数．（2）证明上述表示方式是唯一的．</p>
</dd>
<dt><span>9b.</span></dt>
<dd>
<p>设 <span class="tex-math">m, n</span> 是正整数，<span class="tex-math">f(x) = \prod_{i=1}^m (x - u_i)</span> 和 <span class="tex-math">g(x) = \prod_{j=1}^n (x - v_j)</span> 是给定的复系数多项式，<span class="tex-math">V</span> 是次数 <span class="tex-math">\leq m + n - 1</span> 的复系数多项式全体构成的复线性空间，<span class="tex-math">V</span> 上的线性变换 <span class="tex-math">\rho\colon x^i \mapsto x^i g(x)</span>，<span class="tex-math">x^{m+j} \mapsto x^j f(x)</span>，<span class="tex-math">\forall i = 0, 1, \cdots, m - 1</span>，<span class="tex-math">j = 0, 1, \cdots, n - 1</span>．</p>
<p>（1）求 <span class="tex-math">\rho</span> 在 <span class="tex-math">V</span> 的基 <span class="tex-math">x^{m+n-1}, \cdots, x, 1</span> 下的矩阵 <span class="tex-math">A</span>．（2）证明：<span class="tex-math">\det(A) = \prod_{i,j}(u_i - v_j)</span>．</p>
</dd>
<dt><span>10a.</span></dt>
<dd>
<p>设实二次型 <span class="tex-math">Q(x_1, x_2, x_3) = ax_1^2 + x_2^2 + x_3^2 + x_1 x_2 + x_1 x_3 + ax_2 x_3</span>．</p>
<p>（1）求 <span class="tex-math">a = 0</span> 时 <span class="tex-math">Q</span> 的相合标准形．（2）求所有实数 <span class="tex-math">a</span> 使得 <span class="tex-math">Q</span> 是正定的．</p>
</dd>
<dt><span>10b.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathscr{A}</span> 是线性空间 <span class="tex-math">V</span> 上的线性变换，<span class="tex-math">U_1, U_2, U_3</span> 分别是 <span class="tex-math">\alpha, \beta, \alpha + \beta \in V</span> 生成的 <span class="tex-math">\mathscr{A}</span> 循环子空间．证明：若 <span class="tex-math">\alpha, \beta</span> 相对于 <span class="tex-math">\mathscr{A}</span> 的最小多项式 <span class="tex-math">d_\alpha, d_\beta</span> 互素，则 <span class="tex-math">U_3 = U_1 \oplus U_2</span>．</p>
</dd>
</dl>
</div>
