---
title: "2022 年秋季学期计算方法期末试卷参考解答"
---

# 2022 年秋季学期计算方法期末试卷参考解答

<div class="exam-links">

阅读：[试题](/math/numerical-methods/2022-fall-final) / **答案** / [试题+答案](/math/numerical-methods/2022-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2022-fall-final-answers.pdf) · [⬇️ 下载 PDF（84 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2022-fall-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2022-fall-final/2022-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2022-fall-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2022-fall-final-2.pdf)

</div>

## 1（12 分）填空题

<div class="exam-body" v-pre>
<p>（1）</p>
<p><span class="tex-math">\|A\|_1=13</span>，<span class="tex-math">\|A\|_\infty=11</span>，谱半径 <span class="tex-math">=2+3\sqrt3</span>； <span class="tex-math tex-display">Q=\begin{pmatrix}1&amp;0&amp;0\\0&amp;0.8&amp;-0.6\\0&amp;-0.6&amp;-0.8\end{pmatrix},\qquad
R=\begin{pmatrix}6&amp;0.5&amp;-2\\0&amp;5&amp;7.2\\0&amp;0&amp;4.6\end{pmatrix}.</span></p>
<p>（2）</p>
<p><span class="tex-math">z=-z'</span>，<span class="tex-math">-x_1</span> 替代 <span class="tex-math">x_1</span>，<span class="tex-math">x_3=x_4-x_5</span>，<span class="tex-math">x_6</span> 为松弛变量，标准形式为： <span class="tex-math tex-display">\begin{align*}
\min_{x_1,x_2,x_4,x_5}\ &amp; z=2x_1+x_2-4x_4+4x_5+0x_6\\
\text{subject to: } &amp; -x_1+x_2+x_4-x_5=4,\\
&amp; 2x_1+x_2-x_4+x_5+x_6=6,\\
&amp; x_1\ge 0,\ x_2\ge 0,\ x_4\ge 0,\ x_5\ge 0
\end{align*}</span></p>
</div>

## 2（13 分）

<div class="exam-body" v-pre>
<p>(1) <span class="tex-math">\dfrac{8}{\pi}-\dfrac{24}{\pi^2}+\Bigl(\dfrac{96}{\pi^3}-\dfrac{24}{\pi^2}\Bigr)x\approx 0.1148+0.6644x</span>；</p>
<p>(2) <span class="tex-math">\dfrac{\sqrt{1-(\frac{2}{\pi})^2}}{2}-\dfrac{1}{\pi}\arccos\dfrac{2}{\pi}+\dfrac{2}{\pi}x\approx 0.1053+0.6366x</span></p>
</div>

## 3（10 分）

<div class="exam-body" v-pre>
<p><strong>证明：</strong>Jacobi 迭代法的迭代矩阵为 <span class="tex-math">M_1=I-D^{-1}A</span>，JOR 方法的迭代矩阵为 <span class="tex-math">M_2=I-\omega D^{-1}A</span>，则 <span class="tex-math">\rho(M_1)&lt;1\Rightarrow\rho(D^{-1}A)&lt;2\Rightarrow\rho(M_2)&lt;1</span>。</p>
</div>

## 4（15 分）

<div class="exam-body" v-pre>
<p>（1）</p>
<p>Lagrange 插值形式： <span class="tex-math tex-display">\begin{align*}
H_3(x)={}&amp;\Bigl(1-2\frac{x-x_0}{x_0-x_1}\Bigr)\Bigl(\frac{x-x_1}{x_0-x_1}\Bigr)^2f(x_0)+\Bigl(1-2\frac{x-x_1}{x_1-x_0}\Bigr)\Bigl(\frac{x-x_0}{x_1-x_0}\Bigr)^2f(x_1)\\
&amp;+(x-x_0)\Bigl(\frac{x-x_1}{x_0-x_1}\Bigr)^2f'(x_0)+(x-x_1)\Bigl(\frac{x-x_0}{x_1-x_0}\Bigr)^2f'(x_1)
\end{align*}</span> 或 Newton 插值形式： <span class="tex-math tex-display">\begin{align*}
&amp;H_3(x)=f(x_0)+f[x_0,x_0](x-x_0)+f[x_0,x_0,x_1](x-x_0)^2\\
&amp;\quad+f[x_0,x_0,x_1,x_1](x-x_0)^2(x-x_1)\\
&amp;f[x_0,x_1,\cdots,x_n]=\begin{cases}
\dfrac{f[x_1,x_2,\cdots,x_n]-f[x_0,x_1,\cdots,x_{n-1}]}{x_n-x_0}, &amp; x_0\ne x_n,\\[2ex]
\dfrac{f^n(x_0)}{n!}, &amp; x_0=x_n
\end{cases}
\end{align*}</span></p>
<p>（2）</p>
<p>由于 <span class="tex-math">\{x_i\}_{i=0}^n</span> 为 <span class="tex-math">R(x)</span> 的根，可以设 <span class="tex-math">R(x)=k(x)\prod_{i=0}^n(x-x_i)</span>，引入 <span class="tex-math tex-display">\varphi(t)=f(t)-H(t)-k(x)\prod_{i=0}^{n}(t-x_i)</span> 则 <span class="tex-math">\varphi(t)</span> 在 <span class="tex-math">[a,b]</span> 上至少有 n+2 个零点（不要忘了 x），由于 f 充分光滑，有 Rolle 定理，<span class="tex-math">\varphi'(t)</span> 在相邻的两个零点之间至少有一个零点，即 <span class="tex-math">\varphi'(t)</span> 至少有 n+1 个不同于 <span class="tex-math">\{x_i\}_{i=0}^n</span> 的零点，也即 <span class="tex-math">\varphi'(t)</span> 至少有 2n+2 个不同的零点，反复利用 Rolle 定理可得：<span class="tex-math">\varphi^{2n+2}(t)</span> 至少有一个零点 <span class="tex-math">\xi</span>，于是： <span class="tex-math tex-display">\varphi^{(2n+2)}(t)=f^{(2n+2)}(t)-k(x)(2n+2)!</span> 令 <span class="tex-math">t=\xi</span>，有：<span class="tex-math">k(x)=\frac{f^{(2n+2)}(\xi)}{(2n+2)!}</span>，于是原结论得证。</p>
</div>

## 5（10 分）

<div class="exam-body" v-pre>
<p><strong>分析：</strong>仍采用课本上分析 Newton 迭代格式时采用的 Taylor 展开的方法。</p>
<p><strong>解答：</strong> <span class="tex-math tex-display">\begin{align*}
x_{k+1}-s&amp;=\varphi(x_k)-\varphi(s)\\
&amp;=(x_k-s)\varphi'(s)+\frac{(x_k-s)^2}{2!}\varphi''(s)+\frac{(x_k-s)^3}{3!}\varphi'''(s)+\ldots
\end{align*}</span> 由于要求至少三阶收敛，可以得到关系式： <span class="tex-math tex-display">\begin{align*}
&amp;\begin{cases}\varphi'(s)&amp;=0\\ \varphi''(s)&amp;=0\end{cases}
\Rightarrow
\begin{cases}a(s)f'(s)&amp;=1\\ -(2a'(s)f'(s)+a(s)f''(s))+2b(s)f'(s)^2&amp;=0\end{cases}\\
&amp;\qquad\Rightarrow
\begin{cases}a(x)&amp;=\frac{1}{f'(x)}\\[0.5ex] b(x)&amp;=-\frac{f''(x)}{f'(x)^3}\end{cases}
\text{（注意这只是一组容易得到的解）}
\end{align*}</span></p>
</div>

## 6（15 分）

<div class="exam-body" v-pre>
<p>（1）</p>
<p>（2）</p>
<p><strong>分析：</strong>本题的关键是注意到对 <span class="tex-math">A</span> 进行一步 Gauss 消去后剩下待处理的 <span class="tex-math">(n-1)\times(n-1)</span> 矩阵仍为严格列对角占优，这自然也保证了每步 Gauss 消去需要寻找的“列主元”就是对角线上的元素，于是归纳法保证了原结论成立，另外有一个去年考试很多同学犯的错误是只证明了对 <span class="tex-math">A</span> 的第一列进行一步 Gauss 消去后第二列仍满足严格对角占优，并没有点出剩下待处理的 <span class="tex-math">(n-1)\times(n-1)</span> 矩阵是严格列对角占优（虽然它们之间只差了一个“依此类推”），这样归纳法实际上是进行不下去的。</p>
<p><strong>证明：</strong>首先证明一个引理：若 <span class="tex-math">A</span> 严格列对角占优，则对 <span class="tex-math">A</span> 进行一步 Gauss 消去后剩下待处理的 <span class="tex-math">(n-1)\times(n-1)</span> 矩阵仍为严格列对角占优。</p>
<p>设 <span class="tex-math">A=A^{(0)}=(a_{ij}^{(0)})_{i,j=1}^n</span>，一步 Gauss 消去后得到的矩阵为 <span class="tex-math">A^{(1)}=(a_{ij}^{(1)})_{i,j=1}^n</span>，则我们需要证明 <span class="tex-math">\forall i=2,3,\cdots,n</span>，有 <span class="tex-math">|a_{jj}^{(1)}|&gt;\sum_{i=2,i\ne j}^n|a_{ij}((1)|</span>（原文如此），事实上， <span class="tex-math tex-display">\begin{align*}
&amp;|a_{jj}^{(1)}|&gt;\sum_{i=2,i\ne j}^{n}|a_{ij}^{(1)}|\\
\Leftrightarrow{}&amp;\Bigl|a_{jj}^{(0)}-a_{1j}^{(0)}\frac{a_{j1}^{(0)}}{a_{11}^{(0)}}\Bigr|&gt;\sum_{i=2,i\ne j}^{n}\Bigl|a_{ij}^{(0)}-a_{1j}^{(0)}\frac{a_{i1}^{(0)}}{a_{11}^{(0)}}\Bigr|\\
\Leftarrow{}&amp;|a_{jj}^{(0)}|-\Bigl|a_{1j}^{(0)}\frac{a_{j1}^{(0)}}{a_{11}^{(0)}}\Bigr|&gt;\sum_{i=2,i\ne j}^{n}\Bigl(|a_{ij}^{(0)}|+\Bigl|a_{1j}^{(0)}\frac{a_{i1}^{(0)}}{a_{11}^{(0)}}\Bigr|\Bigr)\\
\Leftrightarrow{}&amp;|a_{jj}^{(0)}|&gt;\sum_{i=2,i\ne j}^{n}|a_{ij}^{(0)}|+\sum_{i=1,i\ne j}\Bigl|a_{1j}^{(0)}\frac{a_{i1}^{(0)}}{a_{11}^{(0)}}\Bigr|\\
\Leftarrow{}&amp;|a_{jj}^{(0)}|&gt;\sum_{i=1,i\ne j}^{n}|a_{ij}^{(0)}|
\end{align*}</span> 于是由归纳法可以保证原结论成立（考试时不要这样省略）。</p>
</div>

## 7（15 分）

<div class="exam-body" v-pre>
<p>（1）计算可得 <span class="tex-math">\omega(x)</span> 下的正交多项式为： <span class="tex-math tex-display">\begin{align*}
g_0(x)&amp;=1\\
g_1(x)&amp;=x-\frac{\int_{-2}^{2}\frac{x}{\sqrt{4-x^2}}dx}{\int_{-2}^{2}\frac{1}{\sqrt{4-x^2}}dx}=x\\
g_2(x)&amp;=\Biggl(x-\frac{\int_{-2}^{2}\frac{x^3}{\sqrt{4-x^2}}dx}{\int_{-2}^{2}\frac{x^2}{\sqrt{4-x^2}}dx}\Biggr)x-\frac{\int_{-2}^{2}\frac{x^2}{\sqrt{4-x^2}}dx}{\int_{-2}^{2}\frac{1}{\sqrt{4-x^2}}dx}=x^2-2
\end{align*}</span> 于是 <span class="tex-math">x_0=-\sqrt2</span>，<span class="tex-math">x_1=\sqrt2</span>，<span class="tex-math">A=\int_{-2}^{2}\frac{1}{\sqrt{4-x^2}}\frac{x-\sqrt2}{-2\sqrt2}dx=\frac{\pi}{2}</span>，<span class="tex-math">B=\int_{-2}^{2}\frac{1}{\sqrt{4-x^2}}\frac{x+\sqrt2}{2\sqrt2}dx=\frac{\pi}{2}</span>，验证可得：此时代数精度为 3。（考试时最好验证一下）</p>
<p>（2）由 Gauss 公式的积分余项可得：<span class="tex-math">E=\frac{f^{(4)}(\epsilon)}{4!}\int_{-2}^{2}\frac{1}{\sqrt{4-x^2}}(x^2-2)^2dx=\frac{\pi}{12}f^{(4)}(\epsilon)</span>，<span class="tex-math">\epsilon\in(-2,2)</span></p>
</div>

## 8（10 分）

<div class="exam-body" v-pre>
<p>（1）<span class="tex-math">y_{n+1}=y_n+hf(x_n,y_n)</span></p>
<p>（2）设 <span class="tex-math">e_n=|y(x_n)-y_n|</span>，则 <span class="tex-math">e_0=0</span> <span class="tex-math tex-display">\begin{align*}
e_n&amp;=\Bigl|y(x_{n-1})+hf(x_{n-1},y(x_{n-1}))+\frac{h^2}{2}f''(\epsilon)-y_{n-1}-hf(x_{n-1},y_{n-1})\Bigr|\\
&amp;\le(1+hL)e_{n-1}+\frac{h^2M}{2}\\
&amp;\le\cdots\\
&amp;\le(1+hL)^ne_0+\sum_{i=0}^{n-1}\frac{h^2M}{2}(1+hL)^i\\
&amp;=\frac{hM}{2L}\bigl((1+hL)^n-1\bigr)\\
&amp;\le\frac{hM}{2L}\bigl(e^{nhL}-1\bigr)\\
&amp;=\frac{hM}{2L}\bigl(e^{L(b-a)}-1\bigr)
\end{align*}</span></p>
</div>
