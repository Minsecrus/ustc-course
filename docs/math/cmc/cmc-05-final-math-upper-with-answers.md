---
title: "第 5 届全国大学生数学竞赛决赛（数学类高年级组）试卷及参考解答"
---

# 第 5 届全国大学生数学竞赛决赛（数学类高年级组）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-05-final-math-upper) / [答案](/math/cmc/cmc-05-final-math-upper-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-05-final-math-upper-with-answers.pdf) · [⬇️ 下载 PDF（137 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-05-final-math-upper-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-05-final-math-upper/cmc-05-final-math-upper.tex) · [🗂️ 原合集（第 39-40 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 247-254 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">S</span> 为 <span class="tex-math">\mathbb{R}^3</span> 中的抛物面 <span class="tex-math">z=\dfrac12\left(x^2+y^2\right)</span>，<span class="tex-math">P=(a,b,c)</span> 为 <span class="tex-math">S</span> 外一固定点，满足 <span class="tex-math">a^2+b^2&gt;2c</span>. 过 <span class="tex-math">P</span> 作 <span class="tex-math">S</span> 的所有切线. 证明：这些切线的切点落在同一张平面上.</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">l</span> 是过 <span class="tex-math">P</span> 点的抛物面 <span class="tex-math">S</span> 的一条切线，它的方向向量为 <span class="tex-math">V=(u,v,w)</span>，则切点可以表示为 <span class="tex-math tex-display">Q=P+tV=(a+tu,b+tv,c+tw),</span> 其中 <span class="tex-math">t</span> 是二次方程 <span class="tex-math">2(c+tw)=(a+tu)^2+(b+tv)^2</span>，也就是 <span class="tex-math tex-display">\left(u^2+v^2\right)t^2+2(au+bv-w)t+\left(a^2+b^2-2c\right)=0</span> 的唯一重根.</p>
<p>这时，<span class="tex-math">(au+bv-w)^2=\left(u^2+v^2\right)\left(a^2+b^2-2c\right)</span>，得 <span class="tex-math">t=\dfrac{w-au-bv}{u^2+v^2}=\dfrac{a^2+b^2-2c}{w-au-bv}</span>. 于是切点 <span class="tex-math">Q=(X,Y,Z)=(a+tu,b+tv,c+tw)</span> 满足 <span class="tex-math tex-display">aX+bY-Z=\left(a^2+b^2-c\right)+t(au+bv-w)=c.</span> 于是所有切点 <span class="tex-math">Q</span> 落在平面 <span class="tex-math">ax+by-z=c</span> 上.</p>
</div>

## 二、（本题 15 分）

<div class="exam-body" v-pre>
<p>设实二次型 <span class="tex-math">f(x_1,x_2,x_3,x_4)=x^TAx</span>，其中 <span class="tex-math tex-display">x=\begin{pmatrix}x_1\\x_2\\x_3\\x_4\end{pmatrix},\quad
A=\begin{pmatrix}2&amp;a_0&amp;2&amp;-2\\a&amp;0&amp;b&amp;c\\d&amp;e&amp;0&amp;f\\g&amp;h&amp;k&amp;4\end{pmatrix},</span> <span class="tex-math">a_0,a,b,c,d,e,f,g,h,k</span> 皆为实数. 已知 <span class="tex-math">\lambda_1=2</span> 是 <span class="tex-math">A</span> 的一个几何重数为 3 的特征值. 试回答以下问题：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">A</span> 能否相似于对角矩阵；若能，请给出证明；若不能，请给出例子；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>当 <span class="tex-math">a_0=2</span> 时，试求 <span class="tex-math">f(x_1,x_2,x_3,x_4)</span> 在正交变换下的标准型.</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 由于 <span class="tex-math">\operatorname{tr}(A)</span> 是 <span class="tex-math">A</span> 的特征值之和，得 <span class="tex-math">\lambda_1</span> 的代数重数也是 3，而 <span class="tex-math">A</span> 的另一特征值 <span class="tex-math">\lambda_2=0</span>，且 <span class="tex-math">\lambda_2=0</span> 的代数重数为 1. 结果 <span class="tex-math">A</span> 有四个线性无关的特征向量. 故 <span class="tex-math">A</span> 可对角化.</p>
<p>(2) 由于 <span class="tex-math">\lambda_1=2</span> 的重数为 3，故有 <span class="tex-math tex-display">\mathit{rank}(A-2E)=\mathit{rank}\begin{pmatrix}0&amp;2&amp;2&amp;-2\\a&amp;-2&amp;b&amp;c\\d&amp;e&amp;-2&amp;f\\g&amp;h&amp;k&amp;2\end{pmatrix}.</span> 进而 <span class="tex-math">a/0=-2/2=b/2=c/-2</span>，得 <span class="tex-math">a=0,b=-2,c=2</span>;</p>
<p><span class="tex-math">d/0=e/2=-2/2=f/-2</span>，得 <span class="tex-math">d=0,e=-2,f=2</span>;</p>
<p><span class="tex-math">g/0=h/2=k/2=2/-2</span>，得 <span class="tex-math">g=0,h=-2,k=-2</span>，</p>
<p>于是 <span class="tex-math">A=\begin{pmatrix}2&amp;2&amp;2&amp;-2\\0&amp;0&amp;-2&amp;2\\0&amp;-2&amp;0&amp;2\\0&amp;-2&amp;-2&amp;4\end{pmatrix}</span>. 注意到 <span class="tex-math">f(x_1,x_2,x_3,x_4)=x^TAx=x^TBx</span>，其中 <span class="tex-math tex-display">B=\frac{A+A^T}{2},\quad B=\begin{pmatrix}2&amp;1&amp;1&amp;-1\\1&amp;0&amp;-2&amp;0\\1&amp;-2&amp;0&amp;0\\-1&amp;0&amp;0&amp;4\end{pmatrix}.</span> <span class="tex-math">B</span> 的特征值为 <span class="tex-math">\lambda_1=2</span>（二重），<span class="tex-math">\lambda_{1,2}=1\pm2\sqrt3</span>（一重）. 故 <span class="tex-math">f(x_1,x_2,x_3,x_4)</span> 在正交变换下的标准型为 <span class="tex-math">2y_1^2+2y_2^2+\left(1+2\sqrt3\right)y_3^2+\left(1-2\sqrt3\right)y_4^2</span>.</p>
</div>

## 三、（本题 20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 是 <span class="tex-math">[0,+\infty)</span> 上非负可导函数， <span class="tex-math tex-display">f(0)=0,\ f'(x)\le\frac12.</span> 假设 <span class="tex-math">\displaystyle\int_0^{+\infty}f(x)\,\mathrm{d}x</span> 收敛. 求证：对于任意 <span class="tex-math">\alpha&gt;1</span>，<span class="tex-math">\displaystyle\int_0^{+\infty}f^{\alpha}(x)\,\mathrm{d}x</span> 也收敛，并且 <span class="tex-math tex-display">\int_0^{+\infty}f^{\alpha}(x)\,\mathrm{d}x\le\left(\int_0^{+\infty}f(x)\,\mathrm{d}x\right)^{\beta},\quad \beta=\frac{\alpha+1}{2}.</span></p>
<p><strong>【解答】</strong> 令 <span class="tex-math">g(t)=\left(\displaystyle\int_0^t f(x)\,\mathrm{d}x\right)^{\beta}-\displaystyle\int_0^t f^{\alpha}(x)\,\mathrm{d}x</span>，则 <span class="tex-math">g(t)</span> 可导， <span class="tex-math tex-display">g'(t)=f(t)\left[\beta\left(\int_0^t f(x)\,\mathrm{d}x\right)^{\beta-1}-f^{\alpha-1}(t)\right].</span> 令 <span class="tex-math">h(t)=\beta^{\frac{1}{\beta-1}}\displaystyle\int_0^t f(x)\,\mathrm{d}x-f^2(t)</span>，则有 <span class="tex-math">h'(t)=f(t)\left[\beta^{\frac{1}{\beta-1}}-2f'(t)\right]</span>.</p>
<p>由于 <span class="tex-math">\beta&gt;1</span>，<span class="tex-math">f'(x)\le\dfrac12</span>，我们有 <span class="tex-math">h'(t)\ge0</span>. 这说明 <span class="tex-math">h(t)</span> 单调递增，从 <span class="tex-math">h(0)=0</span>，得 <span class="tex-math">h(t)\ge0</span>. 因而 <span class="tex-math">g'(t)\ge0</span>. 从 <span class="tex-math">g(0)=0</span>，得 <span class="tex-math">g(t)\ge0</span>，即 <span class="tex-math tex-display">\int_0^t f^{\alpha}(x)\,\mathrm{d}x\le\left(\int_0^t f(x)\,\mathrm{d}x\right)^{\beta}.</span> 令 <span class="tex-math">t\to+\infty</span>，即得所证.</p>
</div>

## 四、（本题 20 分）

<div class="exam-body" v-pre>
<p>对多项式 <span class="tex-math">f(x)</span>，记 <span class="tex-math">\mathrm{d}(f)</span> 表示其最大和最小实根之间的距离. 设 <span class="tex-math">n\ge2</span> 为自然数. 求最大实数 <span class="tex-math">C</span>，使得对任意所有根都是实数的 <span class="tex-math">n</span> 次多项式 <span class="tex-math">f(x)</span>，都有 <span class="tex-math tex-display">\mathrm{d}(f')\ge C\,\mathrm{d}(f).</span></p>
<p><strong>【解答】</strong> <span class="tex-math">C_{\max}=\sqrt{1-\dfrac2n}</span>. 不妨设 <span class="tex-math">f(x)</span> 的最小实根为 0，最大实根为 <span class="tex-math">a</span>. 设 <span class="tex-math tex-display">\begin{gathered}
f(x)=(x-x_1)(x-x_2)\cdots(x-x_n),\\
0=x_1\le x_2\le\cdots\le x_n=a.
\end{gathered}</span> 先证以下引理：</p>
<p><strong><em>引理</em></strong>：若存在 <span class="tex-math">2\le k,m\le n-1</span> 使得 <span class="tex-math">x_k&lt;x_m</span>，令 <span class="tex-math">x_k&lt;x_k'\le x_m'&lt;x_m</span> 满足 <span class="tex-math">x_k+x_m=x_k'+x_m'</span>，令 <span class="tex-math tex-display">f_1(x)=(x-x_1')(x-x_2')\cdots(x-x_n'),\quad x_i'=x_i,\ i\ne k,m.</span> 则 <span class="tex-math">\mathrm{d}(f_1')\le\mathrm{d}(f')</span>.</p>
<p><strong><em>证明</em></strong>：注意到 <span class="tex-math">f(x)=f_1(x)-\delta F(x)</span>，其中 <span class="tex-math tex-display">F(x)=\frac{f_1(x)}{(x-x_k')(x-x_m')},\quad \delta=x_k'x_m'-x_kx_m&gt;0.</span> 设 <span class="tex-math">\alpha,\beta</span> 分别为 <span class="tex-math">f_1'(x)</span> 的最大最小实根，则有 <span class="tex-math">f_1(\alpha)\le0</span>，<span class="tex-math">f_1(\beta)(-1)^n\le0</span>. 由罗尔定理 <span class="tex-math">\alpha\ge x_m</span>，<span class="tex-math">\beta\le x_k</span>，并且 <span class="tex-math tex-display">f'(\alpha)=\delta\frac{(2\alpha-x_k'-x_m')}{(\alpha-x_k')^2(\alpha-x_m')^2}f_1(\alpha).</span> 则 <span class="tex-math">f'(\alpha)f_1(\alpha)\ge0</span>，故 <span class="tex-math">f'(\alpha)\le0</span>. 这表明 <span class="tex-math">f'(x)=0</span> 的最大实根大于或等于 <span class="tex-math">\alpha</span>. 同理，<span class="tex-math">f'(x)=0</span> 最小实根小于或等于 <span class="tex-math">\beta</span>. 引理证毕. 令 <span class="tex-math tex-display">g(x)=x(x-a)(x-b)^{n-2},\quad b=\frac{x_2+x_3+\cdots+x_{n-1}}{n-2}.</span> 由引理得到 <span class="tex-math">\mathrm{d}(f')\ge\mathrm{d}(g')</span>. 由于 <span class="tex-math tex-display">\begin{gathered}
g'(x)=(x-b)^{n-3}\Big(nx^2-\big((n-1)a+2b\big)x+ab\Big),\\
\mathrm{d}(g')=\sqrt{a^2-\frac{2a^2}{n}+\left(\frac{a-2b}{n}\right)^2}\ge\sqrt{1-\frac2n}\,a.
\end{gathered}</span> 于是 <span class="tex-math">C</span> 的最大值 <span class="tex-math">C_{\max}\ge\sqrt{1-\dfrac2n}</span>，且当 <span class="tex-math">f(x)=x(x-a)\left(x-\dfrac a2\right)^{n-2}</span> 时， <span class="tex-math tex-display">\mathrm{d}(f')=\sqrt{1-\frac2n}\,\mathrm{d}(f).</span></p>
</div>

## 五、（常微分方程 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x,y)</span> 为 <span class="tex-math">[a,b]\times R</span> 上关于 <span class="tex-math">y</span> 单调下降的二元函数. 设 <span class="tex-math">y=y(x)</span>，<span class="tex-math">z=z(x)</span> 是可微函数，且满足： <span class="tex-math tex-display">y'=f(x,y),\ z'\le f(x,z),\ x\in[a,b]</span> 已知 <span class="tex-math">z(a)\le y(a)</span>. 求证：<span class="tex-math">z(x)\le y(x)</span>，<span class="tex-math">x\in[a,b]</span>.</p>
<p><strong>【解答】</strong> 用反证法. 设存在 <span class="tex-math">x_0\in[a,b]</span> 使得 <span class="tex-math">z(x_0)&gt;y(x_0)</span>.</p>
<p>令 <span class="tex-math">M=\{x\in[a,b]\mid z(x)&gt;y(x)\}</span>，则 <span class="tex-math">M</span> 为 <span class="tex-math">[a,b]</span> 的非空开子集. 故存在开区间 <span class="tex-math">(\alpha,\beta)\subset M</span> 满足 <span class="tex-math tex-display">y(\alpha)=z(\alpha),\ z(x)&gt;y(x),\ x\in(\alpha,\beta).</span> 这推出 <span class="tex-math">z(x)-y(x)</span> 单调不增，故 <span class="tex-math">z(x)-y(x)\le z(a)-y(a)=0</span>. 矛盾.</p>
</div>

## 六、（复变函数 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">D=\{z\in C:|z|&lt;1\}</span> 是单位圆盘，非常数函数 <span class="tex-math">f(z)</span> 在 <span class="tex-math">\bar D</span> 上解析，且当 <span class="tex-math">|z|=1</span> 时，<span class="tex-math">|f(z)|=1</span>. 证明：<span class="tex-math">f(D)=D</span>.</p>
<p><strong>【解答】</strong> 因为当 <span class="tex-math">|z|=1</span> 时，<span class="tex-math">|f(z)|=1</span>，所以根据极大模原理，在 <span class="tex-math">D</span> 上 <span class="tex-math">|f(z)|&lt;1</span>，即 <span class="tex-math">f(D)\subset D</span>.</p>
<p>若存在 <span class="tex-math">a\in D</span> 使得 <span class="tex-math">a\notin f(D)</span>，则函数 <span class="tex-math">g(z)=\dfrac{1-\bar af(z)}{f(z)-a}</span> 以及 <span class="tex-math">1/g(z)</span> 在 <span class="tex-math">D</span> 上解析，并容易验证当 <span class="tex-math">|z|=1</span> 时，<span class="tex-math">|g(z)|=1</span>. 因此，根据极大模原理，在 <span class="tex-math">D</span> 上有 <span class="tex-math">|g(z)|\le1</span>，<span class="tex-math">|1/g(z)|\le1</span>，这说明在 <span class="tex-math">D</span> 上有 <span class="tex-math">|g(z)|=1</span>. 因为模为常数的解析函数是常数，所以 <span class="tex-math">g(z)</span> 在 <span class="tex-math">D</span> 上为常数，从而 <span class="tex-math">f(z)</span> 在 <span class="tex-math">D</span> 上为常数，这与题设矛盾. 这就证明了 <span class="tex-math">f(D)=D</span>.</p>
</div>

## 七、（实变函数 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">E_k</span> 是一列可测集，<span class="tex-math">f\in L_{\left(\bigcup_{k=1}^{\infty}E_k\right)}</span>.</p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>令 <span class="tex-math">A=\varlimsup\limits_{k\to\infty}E_k</span>，证明 <span class="tex-math">\displaystyle\int_A f(x)\,\mathrm{d}m=\lim_{n\to\infty}\int_{\bigcup_{k=n}^{\infty}E_k}f(x)\,\mathrm{d}m</span>.</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>令 <span class="tex-math">B=\varliminf\limits_{k\to\infty}E_k</span>，证明 <span class="tex-math">\displaystyle\int_B f(x)\,\mathrm{d}m=\lim_{n\to\infty}\int_{\bigcap_{k=n}^{\infty}E_k}f(x)\,\mathrm{d}m</span>.</p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p>如果 <span class="tex-math">\{E_k\}</span> 是单调的. 求证：<span class="tex-math">\lim\limits_{k\to\infty}E_k=E</span> 存在，且有 <span class="tex-math tex-display">\int_E f(x)\,\mathrm{d}m=\lim_{k\to\infty}\int_{E_k}f(x)\,\mathrm{d}m.</span></p>
</dd>
</dl>
<p><strong>【解答】</strong> 1) <span class="tex-math">A=\varlimsup\limits_{k\to\infty}E_k=\bigcap_{n=1}^{\infty}\bigcup_{k=n}^{\infty}E_k=\bigcap_{n=1}^{\infty}F_n</span>. 其中 <span class="tex-math">F_n=\bigcup_{k=n}^{\infty}E_k</span>，则 <span class="tex-math tex-display">F_1\supset F_2\supset\cdots\supset F_n\supset F_{n+1}\supset\cdots</span> 因为 <span class="tex-math">f\in L_{\left(\bigcup_{k=1}^{\infty}E_k\right)}\Rightarrow f\in L_{F_n},\ \forall n\ge1\Rightarrow f\in L_A</span>. 令 <span class="tex-math tex-display">f_n(x)=\begin{cases}f(x),&amp;x\in F_n,\\0,&amp;x\notin F_n.\end{cases}</span> i) <span class="tex-math">f_n(x)</span> 可测，<span class="tex-math">\forall n\ge1</span>;</p>
<p>ii) <span class="tex-math">\lim\limits_{n\to\infty}f_n(x)=f(x)\chi_A(x)</span>，<span class="tex-math">x\in R</span>;<span class="tex-math">x\in R</span>，若 <span class="tex-math">x\in A</span>，则 <span class="tex-math">f(x)\chi_A(x)=f(x)</span>，又 <span class="tex-math tex-display">x\in A=\bigcap\nolimits_{n=1}^{\infty}F_n,\ \forall n\ge1,\ f_n(x)=f(x).</span> 故 <span class="tex-math">\lim\limits_{n\to\infty}f_n(x)=f(x)\chi_A(x)</span>.</p>
<p>若 <span class="tex-math">x\notin A</span>，<span class="tex-math">f(x)\chi_A(x)=0</span>. 而 <span class="tex-math tex-display">\begin{gathered}
x\notin A=\bigcap\nolimits_{n=1}^{\infty}F_n,\ \exists n_0,\ x\notin F_{n_0},\quad \{F_n\}\downarrow,\ \forall n\ge n_0,\ x\notin F_n,\\
f_n(x)=0,\ \text{即}\ \lim_{n\to\infty}f_n(x)=f(x)\chi_A(x).
\end{gathered}</span> 故 <span class="tex-math">\lim\limits_{n\to\infty}f_n(x)=f(x)\chi_A(x)</span>.</p>
<p>iii) <span class="tex-math">|f_n(x)|\le|f(x)|\chi_{F_1}(x),\ \forall n\ge1</span>，且 <span class="tex-math">|f(x)|\chi_{F_1}(x)\in L_R</span>.</p>
<p>由控制收敛定理，<span class="tex-math">\displaystyle\lim_{n\to\infty}\int_R f_n(x)\,\mathrm{d}m=\int_R\lim_{n\to\infty}f_n(x)\,\mathrm{d}m</span>. 即 <span class="tex-math tex-display">\begin{aligned}
\lim_{n\to\infty}\int_{\bigcup_{k=n}^{\infty}E_k}f(x)\,\mathrm{d}m&amp;=\lim_{n\to\infty}\int_{F_n}f(x)\,\mathrm{d}m\\
&amp;=\int_R f(x)\chi_A(x)\,\mathrm{d}m=\int_A f(x)\,\mathrm{d}m
\end{aligned}</span></p>
<p>2) <span class="tex-math">B=\varliminf\limits_{k\to\infty}E_k=\bigcup_{n=1}^{\infty}\bigcap_{k=n}^{\infty}E_k=\bigcup_{n=1}^{\infty}F_n</span>. 其中 <span class="tex-math">F_n=\bigcap_{k=n}^{\infty}E_k</span>，则 <span class="tex-math tex-display">\begin{aligned}
&amp;F_1\subset F_2\subset\cdots\subset F_n\subset F_{n+1}\subset\cdots f\in L_{\left(\bigcup_{k=1}^{\infty}E_k\right)}\\
&amp;\Rightarrow f\in L_{F_n},\ \forall n\ge1\Rightarrow f\in L_B.
\end{aligned}</span> 令 <span class="tex-math">f_n(x)=\begin{cases}f(x),&amp;x\in F_n,\\0,&amp;x\notin F_n.\end{cases}</span></p>
<p>i) <span class="tex-math">f_n(x)</span> 可测，<span class="tex-math">\forall n\ge1</span>;</p>
<p>ii) <span class="tex-math">\lim\limits_{n\to\infty}f_n(x)=f(x),\ x\in B</span>;</p>
<p>iii) <span class="tex-math">|f_n(x)|\le|f(x)|,\ x\in B</span> 且 <span class="tex-math">|f(x)|\chi_{F_1}(x)\in L_R</span>.</p>
<p>由控制收敛定理，<span class="tex-math">\displaystyle\lim_{n\to\infty}\int_B f_n(x)\,\mathrm{d}m=\int_B f(x)\,\mathrm{d}m</span>. 即 <span class="tex-math tex-display">\begin{aligned}
\lim_{n\to\infty}\int_{\bigcap_{k=n}^{\infty}E_k}f(x)\,\mathrm{d}m&amp;=\lim_{n\to\infty}\int_{F_n}f(x)\,\mathrm{d}m\\
&amp;=\lim_{n\to\infty}\int_B f_n(x)\,\mathrm{d}m=\int_B f(x)\,\mathrm{d}m.
\end{aligned}</span></p>
<p>3) 若 <span class="tex-math">\{E_k\}\uparrow\Rightarrow\lim\limits_{k\to\infty}E_k=\varlimsup\limits_{k\to\infty}E_k=\varliminf\limits_{k\to\infty}E_k=\bigcup_{k=1}^{\infty}E_k=E</span>. 由 2)，<span class="tex-math">F_n=\bigcap_{k=n}^{\infty}E_k=E_n</span>， <span class="tex-math tex-display">\int_E f(x)\,\mathrm{d}m=\lim_{n\to\infty}\int_{F_n}f(x)\,\mathrm{d}m=\lim_{n\to\infty}\int_{E_n}f(x)\,\mathrm{d}m.</span> 若 <span class="tex-math">\{E_k\}\downarrow\Rightarrow\lim\limits_{k\to\infty}E_k=\varlimsup\limits_{k\to\infty}E_k=\varliminf\limits_{k\to\infty}E_k=\bigcap_{k=1}^{\infty}E_k=E</span>. 由 1) <span class="tex-math">F_n=\bigcup_{k=n}^{\infty}E_k=E_n</span>， <span class="tex-math tex-display">\int_E f(x)\,\mathrm{d}m=\lim_{n\to\infty}\int_{F_n}f(x)\,\mathrm{d}m=\lim_{n\to\infty}\int_{E_n}f(x)\,\mathrm{d}m.</span></p>
</div>

## 八、（微分几何 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\Gamma</span> 是三维欧氏空间中一张平面上的一条抛物线，<span class="tex-math">l</span> 是 <span class="tex-math">\Gamma</span> 的准线. 将 <span class="tex-math">\Gamma</span> 绕其准线 <span class="tex-math">l</span> 旋转一周，得到旋转曲面 <span class="tex-math">S</span>. 求 <span class="tex-math">S</span> 的两个主曲率的比值.</p>
<p><strong>【解答】</strong> 在空间选取坐标系，使得准线 <span class="tex-math">l</span> 为 <span class="tex-math">z</span>-轴，抛物线 <span class="tex-math">\Gamma</span> 落在 <span class="tex-math">Oxz</span> 平面上，且抛下顶点为 <span class="tex-math">P=(p,0,0)</span>，焦点为 <span class="tex-math">F=(2p,0,0)</span>. 由于抛物线上的任意点 <span class="tex-math">X=(x,0,z)</span> 满足 <span class="tex-math">|XF|=x</span>，我们得到 <span class="tex-math">(x-2p)^2+z^2=x^2</span>. 故抛物线方程为 <span class="tex-math">x=p+\dfrac{1}{4p}z^2</span>. 记 <span class="tex-math">f(z)=p+\dfrac{1}{4p}z^2</span>，这是旋转面 <span class="tex-math">S</span> 的方程可表示为 <span class="tex-math tex-display">\begin{aligned}
\gamma&amp;=\gamma(z,\theta)=\big(f(z)\cos\theta,f(z)\sin\theta,z\big),\ \theta\in[0,2\pi],\ z\in R\\
\gamma_\theta&amp;=\big(-f(z)\sin\theta,f(z)\cos\theta,0\big),\\
\gamma_z&amp;=\big(f'(z)\cos\theta,f'(z)\sin\theta,1\big),
\end{aligned}</span> 则 <span class="tex-math">S</span> 的单位法向量为 <span class="tex-math tex-display">\begin{aligned}
\vec n&amp;=\frac{1}{\sqrt{f'(z)^2+1}}\big(\cos\theta,\sin\theta,-f'(z)\big),\\
\gamma_{\theta\theta}&amp;=\big(-f(z)\cos\theta,-f(z)\sin\theta,0\big),\\
\gamma_{\theta z}&amp;=\big(-f'(z)\sin\theta,f'(z)\cos\theta,0\big),\\
\gamma_{zz}&amp;=\big(f''(z)\cos\theta,f''(z)\sin\theta,0\big),
\end{aligned}</span> 于是，旋转面的第一基本形式 <span class="tex-math">I=E\,\mathrm{d}\theta^2+2F\,\mathrm{d}\theta\,\mathrm{d}z+G\,\mathrm{d}z^2</span> 和第二基本形式 <span class="tex-math">\mathit{II}=L\,\mathrm{d}\theta^2+2M\,\mathrm{d}\theta\,\mathrm{d}z+N\,\mathrm{d}z^2</span> 为 <span class="tex-math tex-display">\begin{gathered}
E=f(x)^2,\ F=0,\ G=f'(z)^2+1\\
L=-\frac{f(z)}{\sqrt{f'(z)^2+1}},\ M=0,\ N=\frac{f''(z)}{\sqrt{f'(z)^2+1}}
\end{gathered}</span> 因为 <span class="tex-math">k_1=L/E</span>，<span class="tex-math">k_2=N/G</span>，我们得到 <span class="tex-math tex-display">\frac{k_1}{k_2}=LG/EN=-\frac{f'(z)^2+1}{f(z)f''(z)}=-2.</span> <strong>【注】</strong>根据 <span class="tex-math">k_1,k_2</span> 的不同排序，也可以是 <span class="tex-math">\dfrac{k_1}{k_2}=-\dfrac12</span>.</p>
</div>

## 九、（概率统计 15 分）

<div class="exam-body" v-pre>
<p>一只盒子中装有标上 1 到 <span class="tex-math">N</span> 的 <span class="tex-math">N</span> 张票券，有放回地一张一张的抽取，若我们想收集 <span class="tex-math">r</span> 张不同的票券，则要期望抽多少次才能得到它们？当然假设取得每张票券是等可能的，各次抽取是独立的.</p>
<p><strong>【解答】</strong> 这个问题可以看作是一种等待时间问题. 我们等待第 <span class="tex-math">r</span> 张新票券出现. 以 <span class="tex-math">\xi_1,\xi_2,\cdots</span> 依次表示对一张新票券的等待时间. 因为第一次抽到的总是新的，所以 <span class="tex-math">\xi_1=1</span>. 于是 <span class="tex-math">\xi_2</span> 就是抽到任一张不同于第一张抽出的那张票券的等待时间. 由于这次抽时仍有 <span class="tex-math">N</span> 张票券，但新的只有 <span class="tex-math">N-1</span> 张，因此成功的概率为 <span class="tex-math">p=\dfrac{N-1}{N}</span>. 于是 <span class="tex-math">\xi_2</span> 的分布列为 <span class="tex-math tex-display">P(\xi_2=n)=\frac{N-1}{N}\left(\frac1N\right)^{n-1},\ n=1,2,\cdots</span> 从而 <span class="tex-math">E\xi_2=\displaystyle\sum_{n=1}^{\infty}n\frac{N-1}{N}\left(\frac1N\right)^{n-1}=\left(1-\frac1N\right)\cdot\frac{1}{\left(1-\frac1N\right)^2}=\frac{N}{N-1}</span>.</p>
<p>在收集到这两张不同的票券之后，对第三张新票券的等待时间其成功的概率为 <span class="tex-math">p=\dfrac{N-2}{N}</span>. 因此 <span class="tex-math tex-display">E\xi_3=\frac{N}{N-2}.</span></p>
<p>以此类推，对 <span class="tex-math">1\le r\le N</span>，有 <span class="tex-math tex-display">\begin{aligned}
E(\xi_1+\cdots+\xi_r)&amp;=\frac NN+\frac{N}{N-1}+\cdots+\frac{N}{N-r+1}\\
&amp;=N\left(\frac1N+\cdots+\frac{1}{N-r+1}\right).
\end{aligned}</span> 特别，若 <span class="tex-math">r=N</span> 时，则 <span class="tex-math tex-display">E(\xi_1+\cdots+\xi_N)=N\left(1+\frac12+\cdots+\frac1N\right)</span> 当 <span class="tex-math">N</span> 时偶数，<span class="tex-math">r=N/2</span> 时，则 <span class="tex-math tex-display">E\left(\xi_1+\cdots+\xi_{\frac N2}\right)=N\left(\frac{1}{\frac N2+1}+\cdots+\frac1N\right)</span> 由欧拉公式 <span class="tex-math">1+\dfrac12+\cdots+\dfrac1N=\ln N+C+\varepsilon_N</span>，其中 <span class="tex-math">C</span> 是欧拉常数，<span class="tex-math">\varepsilon_N</span> 为 <span class="tex-math">N</span> 趋于无穷时的无穷小量. 由于 <span class="tex-math">\displaystyle\lim_{N\to\infty}\frac{1}{\ln N}\left(1+\frac12+\cdots+\frac1N\right)=1</span>. 于是当 <span class="tex-math">N</span> 充分大时，我们可以近似公式 <span class="tex-math tex-display">1+\frac12+\cdots+\frac1N\approx\ln N.</span> 因而 <span class="tex-math">E(\xi_1+\cdots+\xi_N)=N\left(1+\dfrac12+\cdots+\dfrac1N\right)\approx N\ln N</span>. <span class="tex-math tex-display">\begin{aligned}
E\left(\xi_1+\cdots+\xi_{\frac N2}\right)&amp;=N\left(\frac{1}{\frac N2+1}+\cdots+\frac1N\right)\\
&amp;=2r\left(\frac{1}{r+1}+\cdots+\frac{1}{2r}+1+\frac12+\cdots+\frac1r\right)-2r\left(1+\frac12+\cdots+\frac1r\right)\\
&amp;\approx2r\ln2r-2r\ln r=N\ln2,
\end{aligned}</span> 即 <span class="tex-math">E\left(\xi_1+\cdots+\xi_{\frac N2}\right)\approx N\ln2\approx0.69315N</span>. 这说明如果只要收集一半票券，或只要稍多于票半数的抽取次数即可.</p>
</div>

## 十、（抽象代数 15 分）

<div class="exam-body" v-pre>
<p>设群 <span class="tex-math">G=AB</span>，其中 <span class="tex-math">A,B</span> 均为 <span class="tex-math">G</span> 的 Abel 子群，且 <span class="tex-math">AB=BA</span>. <span class="tex-math">\forall g_1,g_2\in G</span>，用 <span class="tex-math">[g_1,g_2]</span> 表示换位子，即 <span class="tex-math">[g_1,g_2]=g_1g_2g_1^{-1}g_2^{-1}</span>，<span class="tex-math">G'</span> 表示 <span class="tex-math">G</span> 的换位子群（即由 <span class="tex-math">G</span> 的换位子所生成的子群）. 证明：</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">\forall a,x\in A</span>，<span class="tex-math">\forall b,y\in B</span> 有下式成立： <span class="tex-math tex-display">\left[x^{-1},y^{-1}\right][a,b]\left[x^{-1},y^{-1}\right]^{-1}=[a,b].</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><span class="tex-math">G'</span> 为 Abel 群.</p>
</dd>
</dl>
<p><strong>【解答】</strong> (a) 在(a)的条件下，要证明结论，既要证明 <span class="tex-math tex-display">x^{-1}y^{-1}xyaba^{-1}b^{-1}y^{-1}x^{-1}yx=aba^{-1}b^{-1}.</span> 由已知 <span class="tex-math">AB=BA</span> 可得，存在 <span class="tex-math">A</span> 中的元素 <span class="tex-math">a^*,x^*</span>，<span class="tex-math">B</span> 中的元素 <span class="tex-math">b^*,y^*</span> 使得 <span class="tex-math">ya=a^*y^*</span>，<span class="tex-math">xb=b^*x^*</span>. 于是有 <span class="tex-math tex-display">\begin{aligned}
(1)\ yaba^{-1}b^{-1}y^{-1}&amp;=a^*y^*ba^{-1}b^{-1}y^{-1}\quad(\text{由 }ya=a^*y^*)\\
&amp;=a^*by^*a^{-1}b^{-1}y^{-1}=a^*ba^{*-1}yb^{-1}y^{-1}\quad(\text{由 }y^*a^{-1}=a^{*-1}y)\\
&amp;=a^*ba^{*-1}b^{-1}=[a^*,b].
\end{aligned}</span> (2) 类似可证：<span class="tex-math">x[a^*,b]x^{-1}=[a^*,b^*]</span>， <span class="tex-math">y^{-1}[a^*,b^*]y=[a,b^*]</span>，<span class="tex-math">x^{-1}[a,b^*]x=[a,b]</span>. 如所需(a)获证.</p>
<p>(b) 任取 <span class="tex-math">G</span> 的一个换位子 <span class="tex-math">[a_1b_1,b_2a_2]</span>，<span class="tex-math">a_i\in A</span>，<span class="tex-math">b_i\in B</span>，<span class="tex-math">i=1,2</span>，有 <span class="tex-math tex-display">\begin{aligned}
[a_1b_1,b_2a_2]&amp;=a_1b_1b_2a_2b_1^{-1}a_1^{-1}a_2^{-1}b_2^{-1}=a_1b_1\underbrace{a_1^{-1}b_1^{-1}}\,\underbrace{b_1a_1}\,b_2a_2b_1^{-1}a_1^{-1}a_2^{-1}b_2^{-1}\\
&amp;=[a_1,b_1]b_1a_1b_2\underbrace{a_1^{-1}b_2^{-1}b_2a_1}\,a_2b_1^{-1}a_1^{-1}a_2^{-1}b_2^{-1}\\
&amp;=[a_1,b_1]b_1a_1b_2a_1^{-1}b_2^{-1}\underbrace{b_1^{-1}b_1}\,b_2a_1a_2b_1^{-1}a_1^{-1}a_2^{-1}b_2^{-1}\\
&amp;=[a_1,b_1][a_1^*,b_2]\underbrace{b_1b_2a_1a_2b_1^{-1}}\,a_1^{-1}a_2^{-1}b_2^{-1}\\
&amp;=[a_1,b_1][a_1^*,b_2]\underbrace{b_1b_2a_1a_2b_1^{-1}a_2^{-1}a_1^{-1}b_1b_1^{-1}b_2^{-1}}\\
&amp;=[a_1,b_1][a_1^*,b_2]\left[(a_1a_2)^*,b_1^{-1}\right]
\end{aligned}</span> 其中 <span class="tex-math">(a_1a_2)^*</span> 为 <span class="tex-math">A</span> 中的某元. 这样，<span class="tex-math">G'=\big\langle\{[a,b]:a\in A,b\in B\}\big\rangle</span>，从而由(a)可知，<span class="tex-math">G'</span> 为 Abel 群.</p>
</div>

## 十一、（数值分析 15 分）

<div class="exam-body" v-pre>
<p>给定多项式序列 <span class="tex-math tex-display">\begin{aligned}
&amp;T_0(x)=1,\ T_1(x)=x,\\
&amp;T_{n+1}(x)=2xT_n(x)-T_{n-1}(x),\ n=1,2,\cdots
\end{aligned}</span> 求证：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>当 <span class="tex-math">x\in[-1,1]</span> 时，<span class="tex-math">T_n(x)=\cos(n\arccos x)</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">C[-1,1]</span> 是区间 <span class="tex-math">[-1,1]</span> 上连续函数构成的内积空间，其中内积定义为 <span class="tex-math tex-display">\langle f,g\rangle:=\int_{-1}^{1}\frac{f(x)g(x)}{\sqrt{1-x^2}}\,\mathrm{d}x,</span> 则 <span class="tex-math">T_n(x)</span> 是该内积空间的正交多项式，即当 <span class="tex-math">n\ne m</span> 时，<span class="tex-math">\langle T_n(x),T_m(x)\rangle=0</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">P(x)</span> 是次数为 <span class="tex-math">n</span> 的首项系数为 1 的多项式，求证：<span class="tex-math">\|P(x)\|_\infty\ge\dfrac{1}{2^{n-1}}</span> 且等号成立当且仅当 <span class="tex-math">P(x)=\dfrac{1}{2^{n-1}}T_n(x)</span>，这里 <span class="tex-math">\|P(x)\|_\infty=\max\limits_{x\in[-1,1]}|P(x)|</span>.</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 用归纳法. 当 <span class="tex-math">n=0,1</span> 时，结论显然成立.</p>
<p>设 <span class="tex-math">n\le k</span> 时，<span class="tex-math">T_n(x)=\cos(n\arccos x)</span>. 当 <span class="tex-math">n=k+1</span> 时，令 <span class="tex-math">x=\cos\theta</span>，则 <span class="tex-math tex-display">\begin{aligned}
T_{k+1}(x)&amp;=2xT_k(x)-T_{k-1}(x)=2\cos\theta\cos(k\theta)-\cos\big((k-1)\theta\big)\\
&amp;=\cos\big((k+1)\theta\big)=\cos\big((k+1)\arccos x\big)
\end{aligned}</span></p>
<p>(2) <span class="tex-math">\langle T_n(x),T_m(x)\rangle=\displaystyle\int_{-1}^{1}\frac{T_n(x)T_m(x)}{\sqrt{1-x^2}}\,\mathrm{d}x</span>. 令 <span class="tex-math">x=\cos\theta</span>，上述积分化为 <span class="tex-math tex-display">\int_{\pi}^{0}\frac{\cos(n\theta)\cos(m\theta)}{\sin\theta}\,\mathrm{d}(\cos\theta)=\int_0^{\pi}\cos(n\theta)\cos(m\theta)\,\mathrm{d}\theta</span> 当 <span class="tex-math">n\ne m</span> 时，上述积分为 0.</p>
<p>(3) 注意以下事实：<span class="tex-math">T_n(x)</span> 是首项系数为 <span class="tex-math">2^{n-1}</span> 的 <span class="tex-math">n</span> 次多项式，<span class="tex-math">\|T_n(x)\|_\infty=1</span>，且 <span class="tex-math">T_n(x)</span> 在 <span class="tex-math">x_k=\cos\left(\dfrac{k\pi}{n}\right)</span> 处达到极值，即 <span class="tex-math">T_n(x_k)=(-1)^k</span>，<span class="tex-math">k=0,1,\cdots,n</span>.</p>
<p>现假设 <span class="tex-math">\|p(x)\|_\infty&lt;\dfrac{1}{2^{n-1}}</span>，考虑函数 <span class="tex-math">q(x)=p(x)-\dfrac{1}{2^{n-1}}T_n(x)</span>，则 <span class="tex-math">q(x)</span> 在 <span class="tex-math">x_k</span> 处的符号与 <span class="tex-math">T_n(x)</span> 在 <span class="tex-math">x_k</span> 处的符号相反，即为 <span class="tex-math">(-1)^{k+1}</span>，<span class="tex-math">k=0,1,\cdots,n</span>. 于是 <span class="tex-math">q(x)</span> 至少有 <span class="tex-math">n</span> 个零点. 但 <span class="tex-math">q(x)</span> 次数小于 <span class="tex-math">n</span>，这是不可能的！因此， <span class="tex-math tex-display">\|p(x)\|_\infty\ge\frac{1}{2^{n-1}}.</span> 当 <span class="tex-math">\|p(x)\|_\infty=\dfrac{1}{2^{n-1}}</span> 时，可证 <span class="tex-math">q(z)</span> 至少有 <span class="tex-math">n</span> 个零点，从而 <span class="tex-math">q(x)\equiv0</span>，即 <span class="tex-math tex-display">p(x)=\frac{1}{2^{n-1}}T_n(x).</span></p>
</div>
