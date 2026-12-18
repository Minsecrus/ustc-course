---
title: "2007 年秋季学期计算方法期末试卷"
---

# 2007 年秋季学期计算方法期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/numerical-methods/2007-fall-final-answers) / [试题+答案](/math/numerical-methods/2007-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2007-fall-final.pdf) · [⬇️ 下载 PDF（59 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2007-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2007-fall-final/2007-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2007-fall-final.pdf)

</div>

<div class="exam-body" v-pre>
<p>说明：计算中保留 4 位小数。</p>
</div>

## 一、填空题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（6 分）设 <span class="tex-math">X=(x_1,x_2,x_3)^T</span>，则如下的三种公式能否成为向量范数，</p>
<p><span class="tex-math">|x_1|+2|x_2|+4|x_3|</span><span class="blank"></span>，<span class="tex-math">|x_1|+3|x_2+x_1|+2|x_3|</span><span class="blank"></span>，<span class="tex-math">|x_1|+3|x_2|</span><span class="blank"></span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（3 分）设 <span class="tex-math">A</span> 为实的对称阵，则<span class="blank"></span>方法可以求出它的所有特征值。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（3 分）设 <span class="tex-math">f(x)=2x^4-6x^2+1</span>，则 <span class="tex-math">f[-1,0,2,4,9]=</span><span class="blank"></span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（3 分）设 <span class="tex-math">A=\begin{pmatrix} 1 &amp; 2\\ -3 &amp; 3\end{pmatrix}</span>，则 <span class="tex-math">\|A\|_1=</span><span class="blank"></span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（3 分）给出用 Newton 迭代求 <span class="tex-math">\sqrt[4]{5}</span> 的格式<span class="blank"></span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（6 分）设 <span class="tex-math">l_0(x)</span>，<span class="tex-math">l_1(x)</span>，<span class="tex-math">l_2(x)</span>，<span class="tex-math">l_3(x)</span> 是以互异的 <span class="tex-math">x_0,x_1,x_2,x_3</span> 为节点的 Lagrange 插值基函数，则 <span class="tex-math">\displaystyle\sum_{j=0}^{3} l_j(x)(x_j+1)^3=</span><span class="blank"></span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（6 分）写出以 <span class="tex-math">(-\alpha,f(-\alpha),f'(-\alpha))</span>，<span class="tex-math">(0,f(0),f'(0))</span>，<span class="tex-math">(\alpha,f(\alpha),f'(\alpha))</span> 为插值点构造的插值多项式的截断误差：</p>
<p><span class="blank"></span>。</p>
</dd>
</dl>
</div>

## 二、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>8.</span></dt>
<dd>
<p>（10 分）设有数据 <span class="tex-math">\begin{array}{c|ccc}
x_i &amp; -1 &amp; 1 &amp; 2\\ \hline
f(x_i) &amp; 0 &amp; 3 &amp; 2
\end{array}</span>， 求其形如 <span class="tex-math">a+bx^2</span> 的拟合多项式。</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>（10 分）考虑常微分方程初值问题 <span class="tex-math">\begin{cases}
y'=x^2\sin y\,,\ 0\leqslant x\leqslant 1\\
y(0)=1
\end{cases}</span> 用 4 阶经典的 Runge-Kutta 公式求 <span class="tex-math">y(0.1)</span> 的近似，取步长 <span class="tex-math">h=0.1</span> <span class="tex-math tex-display">\begin{cases}
y_{n+1}=y_n+\dfrac{h}{6}\left(K_1+2K_2+2K_3+K_4\right)\\[1ex]
K_1=f(x_n,y_n)\\[1ex]
K_2=f(x_n+\dfrac{1}{2}h,\ y_n+\frac{1}{2}hK_1)\\[1ex]
K_3=f(x_n+\dfrac{1}{2}h,\ y_n+\frac{1}{2}hK_2)\\[1ex]
K_4=f(x_n+h,\ y_n+hK_3)
\end{cases}</span></p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>（15 分）用 <span class="tex-math">LDL^T</span> 分解求解下列方程组 <span class="tex-math tex-display">\begin{cases}
-6x_1+3x_2+2x_3=-5\\
3x_1+5x_2+x_3=20\\
2x_1+x_2+6x_3=1
\end{cases}</span></p>
</dd>
<dt><span>11.</span></dt>
<dd>
<p>（15 分）用 Gauss-Seidel 方法求解下列方程组 <span class="tex-math tex-display">\begin{cases}
4x_1+2x_2-x_3=5\\
x_1+5x_2+3x_3=-4\\
2x_1+x_2+6x_3=2
\end{cases}</span> 1) 写出迭代格式，2) 求迭代矩阵；3) 讨论迭代矩阵是否收敛？</p>
</dd>
<dt><span>12.</span></dt>
<dd>
<p>（15 分）</p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>（10 分）确定参数 <span class="tex-math">A</span>，<span class="tex-math">B</span>，<span class="tex-math">C</span> 和 <span class="tex-math">\alpha</span>，使得数值积分公式 <span class="tex-math tex-display">\int_{-2}^{2} f(x)\,dx\approx Af(\alpha)+Bf(0)+Cf(-\alpha)</span> 具有尽可能高的代数精度，并求这个代数精度。</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>（5 分）若 <span class="tex-math">f(x)</span> 足够光滑，求这个数值积分公式的误差</p>
</dd>
</dl>
</dd>
<dt><span>13.</span></dt>
<dd>
<p>（5 分）在做 Newton 插值时，已知节点组 <span class="tex-math">\{x_0,x_1,\cdots,x_n\}</span> 和各阶差商 <span class="tex-math">\{f(x_0), f[x_0,x_1], f[x_0,x_1,x_2], \cdots, f[x_0,x_1,x_2,\cdots,x_n]\}</span>；现增加了节点 <span class="tex-math">(x_{n+1},f(x_{n+1}))</span>，试给出求差商 <span class="tex-math">f[x_0,x_1,\cdots,x_n,x_{n+1}]</span> 的算法。</p>
</dd>
</dl>
</div>
