---
title: "2022 年秋季学期计算方法期末试卷及参考解答"
---

# 2022 年秋季学期计算方法期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/numerical-methods/2022-fall-final) / [答案](/math/numerical-methods/2022-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2022-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（107 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2022-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2022-fall-final/2022-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2022-fall-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2022-fall-final-2.pdf)

</div>

## 1（12 分）填空题

<div class="exam-body" v-pre>
<p>（1） 设矩阵 <span class="tex-math">A=\begin{pmatrix}6&amp;\frac12&amp;-2\\0&amp;4&amp;3\\0&amp;-3&amp;-8\end{pmatrix}</span> 则其范数 <span class="tex-math">\|A\|_1=\underline{\hspace{2cm}}</span>，<span class="tex-math">\|A\|_\infty=\underline{\hspace{2cm}}</span>，谱半径 <span class="tex-math">=\underline{\hspace{2cm}}</span>；若利用 Householder 变换求该矩阵的 QR 分解，则 <span class="tex-math">Q=\underline{\hspace{2cm}}</span>，<span class="tex-math">R=\underline{\hspace{2cm}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\|A\|_1=13</span>，<span class="tex-math">\|A\|_\infty=11</span>，谱半径 <span class="tex-math">=2+3\sqrt3</span>； <span class="tex-math tex-display">Q=\begin{pmatrix}1&amp;0&amp;0\\0&amp;0.8&amp;-0.6\\0&amp;-0.6&amp;-0.8\end{pmatrix},\qquad
R=\begin{pmatrix}6&amp;0.5&amp;-2\\0&amp;5&amp;7.2\\0&amp;0&amp;4.6\end{pmatrix}.</span></p>
<p>（2） 将线性规划问题 <span class="tex-math tex-display">\begin{align*}
\min_{x_1,x_2,x_3}\ &amp; z=2x_1+x_2-4x_3\\
\text{subject to: } &amp; -x_1+x_2+x_3=4,\\
&amp; -2x_1+x_2-x_3\le 6,\\
&amp; x_1\le 0,\ x_2\ge 0,\ x_3\text{无约束。}
\end{align*}</span> 化为<strong>标准形式</strong>。</p>
<p><strong>【解答】</strong> <span class="tex-math">z=-z'</span>，<span class="tex-math">-x_1</span> 替代 <span class="tex-math">x_1</span>，<span class="tex-math">x_3=x_4-x_5</span>，<span class="tex-math">x_6</span> 为松弛变量，标准形式为： <span class="tex-math tex-display">\begin{align*}
\min_{x_1,x_2,x_4,x_5}\ &amp; z=2x_1+x_2-4x_4+4x_5+0x_6\\
\text{subject to: } &amp; -x_1+x_2+x_4-x_5=4,\\
&amp; 2x_1+x_2-x_4+x_5+x_6=6,\\
&amp; x_1\ge 0,\ x_2\ge 0,\ x_4\ge 0,\ x_5\ge 0
\end{align*}</span></p>
</div>

## 2（13 分）

<div class="exam-body" v-pre>
<p>在线性空间 <span class="tex-math">\mathbf{P}_1[x]=span\{1,x\}</span> 中，求 <span class="tex-math">f(x)=\sin x</span> 在区间 <span class="tex-math">[0,\frac{\pi}{2}]</span> 上的：</p>
<p>（1）一次最佳平方逼近多项式（设权函数为 1）；（2）一次最佳一致逼近多项式。</p>
<p><strong>【解答】</strong> (1) <span class="tex-math">\dfrac{8}{\pi}-\dfrac{24}{\pi^2}+\Bigl(\dfrac{96}{\pi^3}-\dfrac{24}{\pi^2}\Bigr)x\approx 0.1148+0.6644x</span>；</p>
<p>(2) <span class="tex-math">\dfrac{\sqrt{1-(\frac{2}{\pi})^2}}{2}-\dfrac{1}{\pi}\arccos\dfrac{2}{\pi}+\dfrac{2}{\pi}x\approx 0.1053+0.6366x</span></p>
</div>

## 3（10 分）

<div class="exam-body" v-pre>
<p>给定线性方程组 <span class="tex-math">Ax=b</span>，其中 A 可逆，D 为 A 的对角元构成的对角阵，在 Jacobi 迭代法中引入迭代参数 <span class="tex-math">\omega&gt;0</span>，即： <span class="tex-math tex-display">x_{k+1}=x_k-\omega D^{-1}(Ax_k-b)</span> 称之为 Jacobi 松弛法（简称 JOR 方法），证明：若此时 Jacobi 迭代法收敛且 <span class="tex-math">0&lt;\omega&lt;1</span>，则 JOR 方法收敛。</p>
<p><strong>【解答】</strong> <strong>证明：</strong>Jacobi 迭代法的迭代矩阵为 <span class="tex-math">M_1=I-D^{-1}A</span>，JOR 方法的迭代矩阵为 <span class="tex-math">M_2=I-\omega D^{-1}A</span>，则 <span class="tex-math">\rho(M_1)&lt;1\Rightarrow\rho(D^{-1}A)&lt;2\Rightarrow\rho(M_2)&lt;1</span>。</p>
</div>

## 4（15 分）

<div class="exam-body" v-pre>
<p>（1） 构造一个次数不高于三次的多项式 <span class="tex-math">H(x)\in\mathcal{P}_3[x]</span>，使之满足 <span class="tex-math tex-display">H(x_i)=f(x_i),\ H'(x_i)=f'(x_i),\ i=0,1</span> 其中 <span class="tex-math">a\le x_0\le x_1\le b</span>。</p>
<p><strong>【解答】</strong> Lagrange 插值形式： <span class="tex-math tex-display">\begin{align*}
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
<p>（2） 给定节点 <span class="tex-math">a\le x_0&lt;x_1&lt;\cdots&lt;x_n\le b</span> 上的函数 <span class="tex-math">f(x_i)\ (i=0,1,\cdots,n)</span> 及一阶导数值 <span class="tex-math">f'(x_i)\ (i=0,1,\cdots,n)</span>，设 <span class="tex-math">H(x)\in\mathcal{P}_{2n+1}[x]</span> 为相应的 Hermite 插值多项式，即 <span class="tex-math">H(x)</span> 满足 <span class="tex-math">H(x_i)=f(x_i),\ H'(x_i)=f'(x_i),\ i=0,1,\cdots,n</span> 且 <span class="tex-math">f(x)</span> 充分光滑，</p>
<p>证明：此时插值误差 <span class="tex-math">R(x)=f(x)-H(x)</span> 满足 <span class="tex-math tex-display">R(x)=\frac{f^{(2n+2)}(\xi(x))}{(2n+2)!}[w_{n+1}(x)]^2,</span> 其中 <span class="tex-math">w_{n+1}(x)=\prod_{i=0}^{n}(x-x_i)</span>，<span class="tex-math">\xi(x)\in(x_0,x_n)</span>。（注：<u>不可利用差商与导数的关系式</u>）</p>
<p><strong>【解答】</strong> 由于 <span class="tex-math">\{x_i\}_{i=0}^n</span> 为 <span class="tex-math">R(x)</span> 的根，可以设 <span class="tex-math">R(x)=k(x)\prod_{i=0}^n(x-x_i)</span>，引入 <span class="tex-math tex-display">\varphi(t)=f(t)-H(t)-k(x)\prod_{i=0}^{n}(t-x_i)</span> 则 <span class="tex-math">\varphi(t)</span> 在 <span class="tex-math">[a,b]</span> 上至少有 n+2 个零点（不要忘了 x），由于 f 充分光滑，有 Rolle 定理，<span class="tex-math">\varphi'(t)</span> 在相邻的两个零点之间至少有一个零点，即 <span class="tex-math">\varphi'(t)</span> 至少有 n+1 个不同于 <span class="tex-math">\{x_i\}_{i=0}^n</span> 的零点，也即 <span class="tex-math">\varphi'(t)</span> 至少有 2n+2 个不同的零点，反复利用 Rolle 定理可得：<span class="tex-math">\varphi^{2n+2}(t)</span> 至少有一个零点 <span class="tex-math">\xi</span>，于是： <span class="tex-math tex-display">\varphi^{(2n+2)}(t)=f^{(2n+2)}(t)-k(x)(2n+2)!</span> 令 <span class="tex-math">t=\xi</span>，有：<span class="tex-math">k(x)=\frac{f^{(2n+2)}(\xi)}{(2n+2)!}</span>，于是原结论得证。</p>
</div>

## 5（10 分）

<div class="exam-body" v-pre>
<p>考虑用 <span class="tex-math">x_{k+1}=\varphi(x_k)</span> 求非线性函数 f(x) 的单重根 s。其中 <span class="tex-math">\varphi(x)=x-a(x)f(x)+b(x)f^2(x)</span>。试确定一组 <span class="tex-math">a(x)</span> 和 <span class="tex-math">b(x)</span> 使得该迭代公式在根 s 附近至少是三阶收敛的。</p>
<p><strong>【解答】</strong> <strong>分析：</strong>仍采用课本上分析 Newton 迭代格式时采用的 Taylor 展开的方法。</p>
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
<p>（1） 用 LU 分解求解线性方程组 <span class="tex-math">\left\{\begin{aligned}
x_1+x_2+3x_3&amp;=-1\\
2x_1+4x_2+6x_3&amp;=0\\
3x_1+5x_2-2x_3&amp;=10
\end{aligned}\right.</span>，其中 L 是单位下三角矩阵，U 是上三角矩阵。</p>
<p>（2） 设 <span class="tex-math">A=(a_{ij})\in R^{n\times n}</span> 是<u>严格对角占优矩阵</u>，即 <span class="tex-math">A</span> 满足 <span class="tex-math tex-display">|a_{kk}|&gt;\sum_{j=1,j\ne k}^{n}|a_{jk}|,\quad k=1,2,\cdots,n,</span> 证明：对 <span class="tex-math">Ax=b</span> 用 Gauss 顺序消元法得到的上三角阵方程组与用 Gauss 列主元消元法得到的上三角阵方程组是完全相同的。</p>
<p><strong>【解答】</strong> <strong>分析：</strong>本题的关键是注意到对 <span class="tex-math">A</span> 进行一步 Gauss 消去后剩下待处理的 <span class="tex-math">(n-1)\times(n-1)</span> 矩阵仍为严格列对角占优，这自然也保证了每步 Gauss 消去需要寻找的“列主元”就是对角线上的元素，于是归纳法保证了原结论成立，另外有一个去年考试很多同学犯的错误是只证明了对 <span class="tex-math">A</span> 的第一列进行一步 Gauss 消去后第二列仍满足严格对角占优，并没有点出剩下待处理的 <span class="tex-math">(n-1)\times(n-1)</span> 矩阵是严格列对角占优（虽然它们之间只差了一个“依此类推”），这样归纳法实际上是进行不下去的。</p>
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
<p>设 <span class="tex-math">f(x)</span> 充分可微，设有数值积分公式 <span class="tex-math tex-display">\int_{-2}^{2}\omega(x)f(x)dx=Af(x_0)+Bf(x_1)</span> 其中 <span class="tex-math">\omega(x)=(4-x^2)^{-0.5}</span>。</p>
<p>（1）试确定常数 <span class="tex-math">A,B,x_0,x_1</span> 使其达到<u>最高阶</u>的代数精度；给出此时的代数精度。</p>
<p>（2）试求第一问中数值积分公式的截断误差。</p>
<p><strong>【解答】</strong> （1）计算可得 <span class="tex-math">\omega(x)</span> 下的正交多项式为： <span class="tex-math tex-display">\begin{align*}
g_0(x)&amp;=1\\
g_1(x)&amp;=x-\frac{\int_{-2}^{2}\frac{x}{\sqrt{4-x^2}}dx}{\int_{-2}^{2}\frac{1}{\sqrt{4-x^2}}dx}=x\\
g_2(x)&amp;=\Biggl(x-\frac{\int_{-2}^{2}\frac{x^3}{\sqrt{4-x^2}}dx}{\int_{-2}^{2}\frac{x^2}{\sqrt{4-x^2}}dx}\Biggr)x-\frac{\int_{-2}^{2}\frac{x^2}{\sqrt{4-x^2}}dx}{\int_{-2}^{2}\frac{1}{\sqrt{4-x^2}}dx}=x^2-2
\end{align*}</span> 于是 <span class="tex-math">x_0=-\sqrt2</span>，<span class="tex-math">x_1=\sqrt2</span>，<span class="tex-math">A=\int_{-2}^{2}\frac{1}{\sqrt{4-x^2}}\frac{x-\sqrt2}{-2\sqrt2}dx=\frac{\pi}{2}</span>，<span class="tex-math">B=\int_{-2}^{2}\frac{1}{\sqrt{4-x^2}}\frac{x+\sqrt2}{2\sqrt2}dx=\frac{\pi}{2}</span>，验证可得：此时代数精度为 3。（考试时最好验证一下）</p>
<p>（2）由 Gauss 公式的积分余项可得：<span class="tex-math">E=\frac{f^{(4)}(\epsilon)}{4!}\int_{-2}^{2}\frac{1}{\sqrt{4-x^2}}(x^2-2)^2dx=\frac{\pi}{12}f^{(4)}(\epsilon)</span>，<span class="tex-math">\epsilon\in(-2,2)</span></p>
</div>

## 8（10 分）

<div class="exam-body" v-pre>
<p>设二元函数 <span class="tex-math">f(x,y)</span> 在 <span class="tex-math">a\le x\le b,\ -\infty&lt;y&lt;\infty</span> 上连续，且对 <span class="tex-math">y</span> 满足 Lipschitz 条件，即 <span class="tex-math">|f(x,y_1)-f(x,y_2)|\le L|y_1-y_2|</span>，设常微分方程初值问题 <span class="tex-math tex-display">\begin{cases}
\frac{dy}{dx}=f(x,y),\\[0.5ex]
y(a)=y_0.
\end{cases}
\qquad a\le x\le b</span> 的精确解为 <span class="tex-math">y(x)\in C^2[a,b]</span>，且满足 <span class="tex-math">|y''(x)|\le M,\ \forall x\in[a,b]</span>（这里的 <span class="tex-math">M&gt;0</span> 为常数）。对区间 <span class="tex-math">[a,b]</span> 作等距划分，记步长为 <span class="tex-math">h=\frac{b-a}{n}</span>，<span class="tex-math">x_i=a+ih</span>，<span class="tex-math">i=0,1,\cdots,n</span>，<span class="tex-math">n\ge 2</span> 为正整数。考虑用向前 Euler 公式解此初值问题，记 <span class="tex-math">y_i</span> 为 <span class="tex-math">x_i\ (i=1,\cdots,n)</span> 处的数值解。</p>
<p>（1）写出向前 Euler 公式；</p>
<p>（2）若不考虑计算机舍入误差，试证明： <span class="tex-math tex-display">|y(x_n)-y_n|\le\frac{hM}{2L}\bigl(e^{L(b-a)}-1\bigr).</span></p>
<p><strong>【解答】</strong> （1）<span class="tex-math">y_{n+1}=y_n+hf(x_n,y_n)</span></p>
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
