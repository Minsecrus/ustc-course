---
title: "2007 年秋季学期计算方法期末试卷参考解答"
---

# 2007 年秋季学期计算方法期末试卷参考解答

<div class="exam-links">

[试题](/math/numerical-methods/2007-fall-final) / **答案** / [试题+答案](/math/numerical-methods/2007-fall-final-with-answers) · [下载 PDF（49 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2007-fall-final-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2007-fall-final/2007-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<p>说明：计算中保留 4 位小数。</p>
</div>

## 一、填空题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>是（2 分），是（2 分），否（2 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>jacobi（3 分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>2（3 分）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>5（3 分）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">\dfrac{3}{4}x_k+\dfrac{5}{4x_k^3}</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><span class="tex-math">(x+1)^3</span>（3 分）</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p><span class="tex-math">\dfrac{f^{(6)}(\xi)}{6!}(x-\alpha)^2(x)^2(x-\alpha)^2,\ \xi\in[a,c]</span><span class="exam-errata">（勘误：首因子应为 <span class="tex-math">(x+\alpha)^2</span>，且区间 <span class="tex-math">[a,c]</span> 未定义（应含 <span class="tex-math">x,-\alpha,\alpha</span>））</span>（4 分）</p>
</dd>
</dl>
</div>

## 二、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>8.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{pmatrix} 3 &amp; \sum x_i^2\\ \sum x_i^2 &amp; \sum x_i^4\end{pmatrix}
\begin{pmatrix} a\\ b\end{pmatrix}
=\begin{pmatrix} \sum y_i\\ \sum x_i^2 y_i\end{pmatrix}</span> <span class="tex-math tex-display">\begin{pmatrix} 3 &amp; 6\\ 6 &amp; 18\end{pmatrix}
\begin{pmatrix} a\\ b\end{pmatrix}
=\begin{pmatrix} 5\\ 11\end{pmatrix}\quad\text{（6 分）}</span> <span class="tex-math tex-display">\begin{pmatrix} a\\ b\end{pmatrix}
=\begin{pmatrix} 9\\ 10\end{pmatrix}\quad\text{（4 分）}</span> <span class="exam-errata">（勘误：由上一式解得 <span class="tex-math">(a,b)^T=(\frac{4}{3},\frac{1}{6})^T</span>）</span></p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{aligned}
&amp;K_1=0\ \text{（2 分）}\\
&amp;K_2=0.04207\ \text{（2 分）}\\
&amp;K_3=0.04213\ \text{（2 分）}\\
&amp;K_4=0.08437\ \text{（2 分）}\\
&amp;y(0.1)=1.00421\ \text{（2 分）}
\end{aligned}</span></p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p><span class="tex-math tex-display">L=\begin{pmatrix} 1 &amp; &amp; \\ -1/2 &amp; 1 &amp; \\ -1/3 &amp; 4/13 &amp; 1\end{pmatrix},\quad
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
<p>1)（5 分）（原答案未给出迭代格式）</p>
<p>2) <span class="tex-math tex-display">\begin{pmatrix}
0 &amp; -1/2 &amp; 1/4\\
0 &amp; 1/10 &amp; -13/20\\
0 &amp; 3/20 &amp; 1/40
\end{pmatrix}\quad\text{（5 分）}</span></p>
<p>3) 收敛，对角占优（3 分）</p>
</dd>
<dt><span>12.</span></dt>
<dd>
<p>1) <span class="tex-math tex-display">\begin{cases}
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
<p><span class="tex-math tex-display">\begin{aligned}
f[x_0,x_{n+1}]&amp;=\frac{f(x_0)-f(x_{n+1})}{x_0-x_{n+1}}\\
f[x_0,x_1,x_{n+1}]&amp;=\frac{f[x_0,x_1]-f[x_0,x_{n+1}]}{x_1-x_{n+1}}\\
f[x_0,x_1,x_2,x_{n+1}]&amp;=\frac{f[x_0,x_1,x_2]-f[x_0,x_1,x_{n+1}]}{x_2-x_{n+1}}\\
&amp;\cdots\\
f[x_0,x_1,\cdots,x_{n+1}]&amp;=\frac{f[x_0,\cdots,x_n]-f[x_0,\cdots,x_{n-1},x_{n+1}]}{x_n-x_{n+1}}
\end{aligned}</span></p>
</dd>
</dl>
</div>
