---
title: "2007 年秋季学期计算方法期末试卷及参考解答"
---

# 2007 年秋季学期计算方法期末试卷及参考解答

<div class="exam-links">

[试题](/math/numerical-methods/2007-fall-final) / [答案](/math/numerical-methods/2007-fall-final-answers) / **试题+答案** · [下载 PDF（75 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2007-fall-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2007-fall-final/2007-fall-final.tex)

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
<p><strong>【解答】</strong> 是（2 分），是（2 分），否（2 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（3 分）设 <span class="tex-math">A</span> 为实的对称阵，则<span class="blank"></span>方法可以求出它的所有特征值。</p>
<p><strong>【解答】</strong> jacobi（3 分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（3 分）设 <span class="tex-math">f(x)=2x^4-6x^2+1</span>，则 <span class="tex-math">f[-1,0,2,4,9]=</span><span class="blank"></span>。</p>
<p><strong>【解答】</strong> 2（3 分）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（3 分）设 <span class="tex-math">A=\begin{pmatrix} 1 &amp; 2\\ -3 &amp; 3\end{pmatrix}</span>，则 <span class="tex-math">\|A\|_1=</span><span class="blank"></span>。</p>
<p><strong>【解答】</strong> 5（3 分）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（3 分）给出用 Newton 迭代求 <span class="tex-math">\sqrt[4]{5}</span> 的格式<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{3}{4}x_k+\dfrac{5}{4x_k^3}</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（6 分）设 <span class="tex-math">l_0(x)</span>，<span class="tex-math">l_1(x)</span>，<span class="tex-math">l_2(x)</span>，<span class="tex-math">l_3(x)</span> 是以互异的 <span class="tex-math">x_0,x_1,x_2,x_3</span> 为节点的 Lagrange 插值基函数，则 <span class="tex-math">\displaystyle\sum_{j=0}^{3} l_j(x)(x_j+1)^3=</span><span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">(x+1)^3</span>（3 分）</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（6 分）写出以 <span class="tex-math">(-\alpha,f(-\alpha),f'(-\alpha))</span>，<span class="tex-math">(0,f(0),f'(0))</span>，<span class="tex-math">(\alpha,f(\alpha),f'(\alpha))</span> 为插值点构造的插值多项式的截断误差：</p>
<p><span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{f^{(6)}(\xi)}{6!}(x-\alpha)^2(x)^2(x-\alpha)^2,\ \xi\in[a,c]</span><span class="exam-errata">（勘误：首因子应为 <span class="tex-math">(x+\alpha)^2</span>，且区间 <span class="tex-math">[a,c]</span> 未定义（应含 <span class="tex-math">x,-\alpha,\alpha</span>））</span>（4 分）</p>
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
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{pmatrix} 3 &amp; \sum x_i^2\\ \sum x_i^2 &amp; \sum x_i^4\end{pmatrix}
\begin{pmatrix} a\\ b\end{pmatrix}
=\begin{pmatrix} \sum y_i\\ \sum x_i^2 y_i\end{pmatrix}</span> <span class="tex-math tex-display">\begin{pmatrix} 3 &amp; 6\\ 6 &amp; 18\end{pmatrix}
\begin{pmatrix} a\\ b\end{pmatrix}
=\begin{pmatrix} 5\\ 11\end{pmatrix}\quad\text{（6 分）}</span> <span class="tex-math tex-display">\begin{pmatrix} a\\ b\end{pmatrix}
=\begin{pmatrix} 9\\ 10\end{pmatrix}\quad\text{（4 分）}</span> <span class="exam-errata">（勘误：由上一式解得 <span class="tex-math">(a,b)^T=(\frac{4}{3},\frac{1}{6})^T</span>）</span></p>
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
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{aligned}
&amp;K_1=0\ \text{（2 分）}\\
&amp;K_2=0.04207\ \text{（2 分）}\\
&amp;K_3=0.04213\ \text{（2 分）}\\
&amp;K_4=0.08437\ \text{（2 分）}\\
&amp;y(0.1)=1.00421\ \text{（2 分）}
\end{aligned}</span></p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>（15 分）用 <span class="tex-math">LDL^T</span> 分解求解下列方程组 <span class="tex-math tex-display">\begin{cases}
-6x_1+3x_2+2x_3=-5\\
3x_1+5x_2+x_3=20\\
2x_1+x_2+6x_3=1
\end{cases}</span></p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">L=\begin{pmatrix} 1 &amp; &amp; \\ -1/2 &amp; 1 &amp; \\ -1/3 &amp; 4/13 &amp; 1\end{pmatrix},\quad
D=\begin{pmatrix} -6 &amp; &amp; \\ &amp; 13/2 &amp; \\ &amp; &amp; 236/39\end{pmatrix}</span> 或 <span class="tex-math tex-display">L=\begin{pmatrix} 1 &amp; &amp; \\ -0.5 &amp; 1 &amp; \\ -0.3333 &amp; 0.3077 &amp; 1\end{pmatrix},\quad
D=\begin{pmatrix} -6 &amp; &amp; \\ &amp; 6.5 &amp; \\ &amp; &amp; 6.0513\end{pmatrix}\quad\text{（6 分）}</span> <span class="tex-math tex-display">\begin{cases}
Ly=b\\
Dz=y\\
L^Tx=z
\end{cases}
\Longrightarrow
y=\begin{pmatrix} -5\\ 35/2\\ -236/39\end{pmatrix},\quad
z=\begin{pmatrix} 5/6\\ 35/13\\ -1\end{pmatrix},\quad
x=\begin{pmatrix} 2\\ 3\\ -1\end{pmatrix}</span> 或 <span class="tex-math tex-display">y=\begin{pmatrix} -5\\ 17.5\\ -6.0513\end{pmatrix},\quad
z=\begin{pmatrix} 0.8333\\ 2.6923\\ -1.0\end{pmatrix},\quad
x=\begin{pmatrix} 2.0\\ 3.0\\ -1.0\end{pmatrix}\quad\text{（9 分）}</span></p>
</dd>
<dt><span>11.</span></dt>
<dd>
<p>（15 分）用 Gauss-Seidel 方法求解下列方程组 <span class="tex-math tex-display">\begin{cases}
4x_1+2x_2-x_3=5\\
x_1+5x_2+3x_3=-4\\
2x_1+x_2+6x_3=2
\end{cases}</span> 1) 写出迭代格式，2) 求迭代矩阵；3) 讨论迭代矩阵是否收敛？</p>
<p><strong>【解答】</strong> 1)（5 分）（原答案未给出迭代格式）</p>
<p>2) <span class="tex-math tex-display">\begin{pmatrix}
0 &amp; -1/2 &amp; 1/4\\
0 &amp; 1/10 &amp; -13/20\\
0 &amp; 3/20 &amp; 1/40
\end{pmatrix}\quad\text{（5 分）}</span></p>
<p>3) 收敛，对角占优（3 分）</p>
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
<p><strong>【解答】</strong> 1) <span class="tex-math tex-display">\begin{cases}
A+B+C=\int_{-2}^{2}x^0\,dx=4\\[0.5ex]
A(-\alpha)+C(\alpha)=\int_{-2}^{2}x^1\,dx=0\\[0.5ex]
A(-\alpha)^2+C(\alpha)^2=\int_{-2}^{2}x^2\,dx=\dfrac{16}{3}\\[0.5ex]
A(-\alpha)^3+C(\alpha)^3=\int_{-2}^{2}x^3\,dx=0\\[0.5ex]
A(-\alpha)^4+C(\alpha)^4=\int_{-2}^{2}x^4\,dx=\dfrac{64}{5}
\end{cases}
\qquad
\begin{cases}
A=\dfrac{10}{9}\\[1ex]
B=\dfrac{16}{9}\\[1ex]
C=\dfrac{10}{9}\\[1ex]
\alpha=\sqrt{\dfrac{12}{5}}
\end{cases}</span></p>
<p>2) <span class="tex-math tex-display">\int_{-2}^{2}\frac{f^{(6)}(\xi)}{6!}(x+\alpha)^2x^2(x-\alpha)^2
=\frac{1024}{175}\,\frac{f^{(6)}(\xi)}{6!}=\frac{64}{7875}f^{(6)}(\xi)</span></p>
</dd>
<dt><span>13.</span></dt>
<dd>
<p>（5 分）在做 Newton 插值时，已知节点组 <span class="tex-math">\{x_0,x_1,\cdots,x_n\}</span> 和各阶差商 <span class="tex-math">\{f(x_0), f[x_0,x_1], f[x_0,x_1,x_2], \cdots, f[x_0,x_1,x_2,\cdots,x_n]\}</span>；现增加了节点 <span class="tex-math">(x_{n+1},f(x_{n+1}))</span>，试给出求差商 <span class="tex-math">f[x_0,x_1,\cdots,x_n,x_{n+1}]</span> 的算法。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{aligned}
f[x_0,x_{n+1}]&amp;=\frac{f(x_0)-f(x_{n+1})}{x_0-x_{n+1}}\\
f[x_0,x_1,x_{n+1}]&amp;=\frac{f[x_0,x_1]-f[x_0,x_{n+1}]}{x_1-x_{n+1}}\\
f[x_0,x_1,x_2,x_{n+1}]&amp;=\frac{f[x_0,x_1,x_2]-f[x_0,x_1,x_{n+1}]}{x_2-x_{n+1}}\\
&amp;\cdots\\
f[x_0,x_1,\cdots,x_{n+1}]&amp;=\frac{f[x_0,\cdots,x_n]-f[x_0,\cdots,x_{n-1},x_{n+1}]}{x_n-x_{n+1}}
\end{aligned}</span></p>
</dd>
</dl>
</div>
