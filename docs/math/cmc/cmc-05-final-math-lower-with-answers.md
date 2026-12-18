---
title: "第 5 届全国大学生数学竞赛决赛（数学类低年级组）试卷及参考解答"
---

# 第 5 届全国大学生数学竞赛决赛（数学类低年级组）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-05-final-math-lower) / [答案](/math/cmc/cmc-05-final-math-lower-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-05-final-math-lower-with-answers.pdf) · [⬇️ 下载 PDF（90 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-05-final-math-lower-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-05-final-math-lower/cmc-05-final-math-lower.tex) · [🗂️ 原合集（第 37-38 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 243-246 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">S</span> 为 <span class="tex-math">\mathbb{R}^3</span> 中的抛物面 <span class="tex-math">z=\dfrac{1}{2}\left(x^2+y^2\right)</span>，<span class="tex-math">P=(a,b,c)</span> 为 <span class="tex-math">S</span> 外一固定点，满足 <span class="tex-math">a^2+b^2&gt;2c</span>. 过 <span class="tex-math">P</span> 作 <span class="tex-math">S</span> 的所有切线. 证明：这些切线的切点落在同一张平面上.</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">l</span> 是过 <span class="tex-math">P</span> 点的抛物面 <span class="tex-math">S</span> 的一条切线，它的方向向量为 <span class="tex-math">V=(u,v,w)</span>，则切点可以表示为 <span class="tex-math tex-display">Q=P+tV=(a+tu,\,b+tv,\,c+tw),</span> 其中 <span class="tex-math">t</span> 是二次方程 <span class="tex-math">2(c+tw)=(a+tu)^2+(b+tv)^2</span>，也就是 <span class="tex-math tex-display">\left(u^2+v^2\right)t^2+2(au+bv-w)t+\left(a^2+b^2-2c\right)=0</span> 的唯一重根.</p>
<p>这时，<span class="tex-math">(au+bv-w)^2=\left(u^2+v^2\right)\left(a^2+b^2-2c\right)</span>，得 <span class="tex-math">t=\dfrac{w-au-bv}{u^2+v^2}=\dfrac{a^2+b^2-2c}{w-au-bv}</span>. 于是切点 <span class="tex-math tex-display">Q=(X,Y,Z)=(a+tu,\,b+tv,\,c+tw)</span> 满足 <span class="tex-math tex-display">aX+bY-Z=\left(a^2+b^2-c\right)+t(au+bv-w)=c.</span> 于是所有切点 <span class="tex-math">Q</span> 落在平面 <span class="tex-math">ax+by-z=c</span> 上.</p>
</div>

## 二、（本题 15 分）

<div class="exam-body" v-pre>
<p>设实二次型 <span class="tex-math">f(x_1,x_2,x_3,x_4)=x^TAx</span>，其中 <span class="tex-math tex-display">x=\begin{pmatrix}x_1\\ x_2\\ x_3\\ x_4\end{pmatrix},\quad
  A=\begin{pmatrix}2 &amp; a_0 &amp; 2 &amp; -2\\ a &amp; 0 &amp; b &amp; c\\ d &amp; e &amp; 0 &amp; f\\ g &amp; h &amp; k &amp; 4\end{pmatrix},</span> <span class="tex-math">a_0,a,b,c,d,e,f,g,h,k</span> 皆为实数. 已知 <span class="tex-math">\lambda_1=2</span> 是 <span class="tex-math">A</span> 的一个几何重数为 3 的特征值. 试回答以下问题：</p>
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
<p>(2) 由于 <span class="tex-math">\lambda_1=2</span> 的重数为 3，故有 <span class="tex-math tex-display">\operatorname{rank}(A-2E)=\operatorname{rank}\begin{pmatrix}0 &amp; 2 &amp; 2 &amp; -2\\ a &amp; -2 &amp; b &amp; c\\ d &amp; e &amp; -2 &amp; f\\ g &amp; h &amp; k &amp; 2\end{pmatrix}.</span> 进而 <span class="tex-math">a/0=-2/2=b/2=c/{-2}</span>，得 <span class="tex-math">a=0,\ b=-2,\ c=2</span>；</p>
<p><span class="tex-math">d/0=e/2=-2/2=f/{-2}</span>，得 <span class="tex-math">d=0,\ e=-2,\ f=2</span>；</p>
<p><span class="tex-math">g/0=h/2=k/2=2/{-2}</span>，得 <span class="tex-math">g=0,\ h=-2,\ k=-2</span>，</p>
<p>于是 <span class="tex-math">A=\begin{pmatrix}2 &amp; 2 &amp; 2 &amp; -2\\ 0 &amp; 0 &amp; -2 &amp; 2\\ 0 &amp; -2 &amp; 0 &amp; 2\\ 0 &amp; -2 &amp; -2 &amp; 4\end{pmatrix}</span>. 注意到 <span class="tex-math">f(x_1,x_2,x_3,x_4)=x^TAx=x^TBx</span>，其中 <span class="tex-math tex-display">B=\frac{A+A^T}{2},\quad
  B=\begin{pmatrix}2 &amp; 1 &amp; 1 &amp; -1\\ 1 &amp; 0 &amp; -2 &amp; 0\\ 1 &amp; -2 &amp; 0 &amp; 0\\ -1 &amp; 0 &amp; 0 &amp; 4\end{pmatrix}.</span> <span class="tex-math">B</span> 的特征值为 <span class="tex-math">\lambda_1=2</span>（二重），<span class="tex-math">\lambda_{1,2}=1\pm2\sqrt{3}</span>（一重）. 故 <span class="tex-math">f(x_1,x_2,x_3,x_4)</span> 在正交变换下的标准型为 <span class="tex-math tex-display">2y_1^2+2y_2^2+\left(1+2\sqrt{3}\right)y_3^2+\left(1-2\sqrt{3}\right)y_4^2.</span></p>
</div>

## 三、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">n</span> 阶实方阵 <span class="tex-math tex-display">A=\begin{pmatrix}
    a_1 &amp; b_1 &amp; 0 &amp; \cdots &amp; 0\\
    * &amp; \ddots &amp; \ddots &amp; \ddots &amp; 0\\
    * &amp; \ddots &amp; \ddots &amp; \ddots &amp; 0\\
    * &amp; \ddots &amp; \ddots &amp; \ddots &amp; b_{n-1}\\
    * &amp; \cdots &amp; \cdots &amp; \cdots &amp; a_n
  \end{pmatrix}</span> 有 <span class="tex-math">n</span> 各线性无关的特征向量，<span class="tex-math">b_1,\cdots,b_{n-1}</span> 均不为 0. 记 <span class="tex-math">W=\left\{X\in\mathbb{R}^{n\times n}\mid XA=AX\right\}</span>. 证明：<span class="tex-math">W</span> 是实数域 <span class="tex-math">\mathbb{R}</span> 上的向量空间，且 <span class="tex-math">I,A,\cdots,A^{n-1}</span> 为其一组基，其中 <span class="tex-math">I</span> 为 <span class="tex-math">n</span> 阶单位阵.</p>
<p><strong>【解答】</strong> (1) <span class="tex-math">A</span> 有 <span class="tex-math">n</span> 各线性无关的特征向量，故 <span class="tex-math">A</span> 可对角化. 设 <span class="tex-math">\lambda_0</span> 是 <span class="tex-math">A</span> 的一个特征值，考察 <span class="tex-math">A-\lambda_0I</span>，它有一个 <span class="tex-math">n-1</span> 阶子式不为 0，结果 <span class="tex-math">\mathit{rand}(A-\lambda_0I)=n-1</span>（原文如此）. 故 <span class="tex-math">\lambda_0</span> 的重数为 1，从而 <span class="tex-math">A</span> 有 <span class="tex-math">n</span> 个各不相同的特征值：<span class="tex-math">\lambda_1,\lambda_2,\cdots,\lambda_n</span>.</p>
<p>(2) <span class="tex-math">\forall X_1,X_2\in W,\ \forall\mu\in\mathbb{R}</span>，显然 <span class="tex-math">X_1+\mu X_2\in W</span>，故 <span class="tex-math">W</span> 为 <span class="tex-math">\mathbb{R}</span> 上的向量空间. 让 <span class="tex-math tex-display">A=P\begin{pmatrix}\lambda_1 &amp; 0 &amp; 0\newline  0 &amp; \ddots &amp; 0\newline  0 &amp; 0 &amp; \lambda_n\end{pmatrix}P^{-1},</span> 于是 <span class="tex-math tex-display">\begin{align*}
  XA=AX &amp;\Leftrightarrow XP\begin{pmatrix}\lambda_1 &amp; 0 &amp; 0\newline  0 &amp; \ddots &amp; 0\newline  0 &amp; 0 &amp; \lambda_n\end{pmatrix}P^{-1}=P\begin{pmatrix}\lambda_1 &amp; 0 &amp; 0\newline  0 &amp; \ddots &amp; 0\newline  0 &amp; 0 &amp; \lambda_n\end{pmatrix}P^{-1}X\\
  &amp;\Leftrightarrow P^{-1}XP\begin{pmatrix}\lambda_1 &amp; 0 &amp; 0\newline  0 &amp; \ddots &amp; 0\newline  0 &amp; 0 &amp; \lambda_n\end{pmatrix}=\begin{pmatrix}\lambda_1 &amp; 0 &amp; 0\newline  0 &amp; \ddots &amp; 0\newline  0 &amp; 0 &amp; \lambda_n\end{pmatrix}P^{-1}XP.
\end{align*}</span> 故若记 <span class="tex-math tex-display">V=\left\{Y\in\mathbb{R}^{n\times n}\;\middle|\; Y\begin{pmatrix}\lambda_1 &amp; 0 &amp; 0\newline  0 &amp; \ddots &amp; 0\newline  0 &amp; 0 &amp; \lambda_n\end{pmatrix}=\begin{pmatrix}\lambda_1 &amp; 0 &amp; 0\newline  0 &amp; \ddots &amp; 0\newline  0 &amp; 0 &amp; \lambda_n\end{pmatrix}Y\right\},</span> 则 <span class="tex-math">W</span> 与 <span class="tex-math">V</span> 有线性同构 <span class="tex-math">\sigma: X\to P^{-1}XP</span>. 从而 <span class="tex-math tex-display">\dim V=\dim W.</span> 注意到 <span class="tex-math">V=\left\{\begin{pmatrix}d_1 &amp; 0 &amp; 0\\ 0 &amp; \ddots &amp; 0\\ 0 &amp; 0 &amp; d_n\end{pmatrix}\;\middle|\; d_1,\cdots,d_n\in\mathbb{R}\right\}</span>，故 <span class="tex-math tex-display">\dim V=\dim W=n.</span></p>
<p>(3) 显然，<span class="tex-math">I,A,\cdots,A^{n-1}\in W</span>. 下面证 <span class="tex-math">I,A,\cdots,A^{n-1}</span> 线性无关. 事实上，若 <span class="tex-math tex-display">x_0I+x_1A+\cdots+x_{n-1}A^{n-1}=0,</span> 则得 <span class="tex-math tex-display">\begin{aligned}
    &amp;x_0+x_1\lambda_1+\cdots+x_{n-1}\lambda_1 = 0\\
    &amp;\cdots\cdots\\
    &amp;x_0+x_1\lambda_n+\cdots+x_{n-1}\lambda_n^{n-1} = 0
  \end{aligned}</span> 其系数行列式为范德蒙行列式，由 <span class="tex-math">\lambda_1,\lambda_2,\cdots,\lambda_n</span> 各不相同，故 <span class="tex-math">I,A,\cdots,A^{n-1}</span> 线性无关，即 <span class="tex-math">I,A,\cdots,A^{n-1}</span> 为其一组基.</p>
</div>

## 四、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x,y)</span> 为 <span class="tex-math">[a,b]\times\mathbb{R}</span> 上关于 <span class="tex-math">y</span> 单调下降的二元函数. 设 <span class="tex-math">y=y(x)</span>，<span class="tex-math">z=z(x)</span> 是可微函数，且满足： <span class="tex-math tex-display">y'=f(x,y),\quad z'\le f(x,z),\quad x\in[a,b].</span> 已知 <span class="tex-math">z(a)\le y(a)</span>. 求证：<span class="tex-math">z(x)\le y(x)</span>，<span class="tex-math">x\in[a,b]</span>.</p>
<p><strong>【解答】</strong> 用反证法. 设存在 <span class="tex-math">x_0\in[a,b]</span> 使得 <span class="tex-math">z(x_0)&gt;y(x_0)</span>. 令 <span class="tex-math tex-display">M=\left\{x\in[a,b]\mid z(x)&gt;y(x)\right\},</span> 则 <span class="tex-math">M</span> 为 <span class="tex-math">[a,b]</span> 的非空开子集. 故存在开区间 <span class="tex-math">(\alpha,\beta)\subset M</span> 满足 <span class="tex-math tex-display">y(\alpha)=z(\alpha),\quad z(x)&gt;y(x),\quad x\in(\alpha,\beta).</span> 这推出 <span class="tex-math">z(x)-y(x)</span> 单调不增，故 <span class="tex-math">z(x)-y(x)\le z(a)-y(a)=0</span>. 矛盾.</p>
</div>

## 五、（本题 20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 是 <span class="tex-math">[0,+\infty)</span> 上非负可导函数， <span class="tex-math tex-display">f(0)=0,\quad f'(x)\le\frac{1}{2}.</span> 假设 <span class="tex-math">\displaystyle\int_0^{+\infty}f(x)\,\mathrm{d}x</span> 收敛. 求证：对于任意 <span class="tex-math">\alpha&gt;1</span>，<span class="tex-math">\displaystyle\int_0^{+\infty}f^{\alpha}(x)\,\mathrm{d}x</span> 也收敛，并且 <span class="tex-math tex-display">\int_0^{+\infty}f^{\alpha}(x)\,\mathrm{d}x\le\left(\int_0^{+\infty}f(x)\,\mathrm{d}x\right)^{\beta},\quad \beta=\frac{\alpha+1}{2}.</span></p>
<p><strong>【解答】</strong> 令 <span class="tex-math">g(t)=\left(\displaystyle\int_0^t f(x)\,\mathrm{d}x\right)^{\beta}-\displaystyle\int_0^t f^{\alpha}(x)\,\mathrm{d}x</span>，则 <span class="tex-math">g(t)</span> 可导， <span class="tex-math tex-display">g'(t)=f(t)\left[\beta\left(\int_0^t f(x)\,\mathrm{d}x\right)^{\beta-1}-f^{\alpha-1}(t)\right].</span> 令 <span class="tex-math">h(t)=\beta^{\frac{1}{\beta-1}}\displaystyle\int_0^t f(x)\,\mathrm{d}x-f^2(t)</span>，则有 <span class="tex-math">h'(t)=f(t)\left[\beta^{\frac{1}{\beta-1}}-2f'(t)\right]</span>. 由于 <span class="tex-math">\beta&gt;1</span>，<span class="tex-math">f'(x)\le\dfrac{1}{2}</span>，我们有 <span class="tex-math">h'(t)\ge0</span>. 这说明 <span class="tex-math">h(t)</span> 单调递增，从 <span class="tex-math">h(0)=0</span>，得 <span class="tex-math">h(t)\ge0</span>. 因而 <span class="tex-math">g'(t)\ge0</span>. 从 <span class="tex-math">g(0)=0</span>，得 <span class="tex-math">g(t)\ge0</span>，即 <span class="tex-math tex-display">\int_0^t f^{\alpha}(x)\,\mathrm{d}x\le\left(\int_0^t f(x)\,\mathrm{d}x\right)^{\beta}.</span> 令 <span class="tex-math">t\to+\infty</span>，即得所证.</p>
</div>

## 六、（本题 20 分）

<div class="exam-body" v-pre>
<p>对多项式 <span class="tex-math">f(x)</span>，记 <span class="tex-math">\mathrm{d}(f)</span> 表示其最大和最小实根之间的距离. 设 <span class="tex-math">n\ge2</span> 为自然数. 求最大实数 <span class="tex-math">C</span>，使得对任意所有根都是实数的 <span class="tex-math">n</span> 次多项式 <span class="tex-math">f(x)</span>，都有 <span class="tex-math tex-display">\mathrm{d}(f')\ge C\,\mathrm{d}(f).</span></p>
<p><strong>【解答】</strong> <span class="tex-math">C_{\max}=\sqrt{1-\dfrac{2}{n}}</span>. 不妨设 <span class="tex-math">f(x)</span> 的最小实根为 0，最大实根为 <span class="tex-math">a</span>. 设 <span class="tex-math tex-display">\begin{gathered}
    f(x)=(x-x_1)(x-x_2)\cdots(x-x_n),\\
    0=x_1\le x_2\le\cdots\le x_n=a.
  \end{gathered}</span> 先证以下引理：</p>
<p><strong>引理：</strong>若存在 <span class="tex-math">2\le k,m\le n-1</span> 使得 <span class="tex-math">x_k&lt;x_m</span>，令 <span class="tex-math tex-display">x_k&lt;x_k'\le x_m'&lt;x_m \text{ 满足 } x_k+x_m=x_k'+x_m',</span> 令 <span class="tex-math">f_1(x)=(x-x_1')(x-x_2')\cdots(x-x_n')</span>，<span class="tex-math">x_i'=x_i</span>，<span class="tex-math">i\ne k,m</span>. 则 <span class="tex-math">\mathrm{d}(f_1')\le\mathrm{d}(f')</span>.</p>
<p><strong>证明：</strong>注意到 <span class="tex-math">f(x)=f_1(x)-\delta F(x)</span>，其中 <span class="tex-math tex-display">F(x)=\frac{f_1(x)}{(x-x_k')(x-x_m')},\quad \delta=x_k'x_m'-x_kx_m&gt;0.</span> 设 <span class="tex-math">\alpha,\beta</span> 分别为 <span class="tex-math">f_1'(x)</span> 的最大最小实根，则有 <span class="tex-math tex-display">f_1(\alpha)\le0,\quad f_1(\beta)(-1)^n\le0.</span> 由罗尔定理 <span class="tex-math">\alpha\ge x_m</span>，<span class="tex-math">\beta\le x_k</span>，并且 <span class="tex-math tex-display">f'(\alpha)=\delta\frac{(2\alpha-x_k'-x_m')}{(\alpha-x_k')^2(\alpha-x_m')^2}f_1(\alpha).</span> 则 <span class="tex-math">f'(\alpha)f_1(\alpha)\ge0</span>，故 <span class="tex-math">f'(\alpha)\le0</span>. 这表明 <span class="tex-math">f'(x)=0</span> 的最大实根大于或等于 <span class="tex-math">\alpha</span>. 同理，<span class="tex-math">f'(x)=0</span> 最小实根小于或等于 <span class="tex-math">\beta</span>. 引理证毕. 令 <span class="tex-math tex-display">g(x)=x(x-a)(x-b)^{n-2},\quad b=\frac{x_2+x_3+\cdots+x_{n-1}}{n-2}.</span> 由引理得到 <span class="tex-math">\mathrm{d}(f')\ge\mathrm{d}(g')</span>. 由于 <span class="tex-math tex-display">\begin{gather*}
  g'(x)=(x-b)^{n-3}\left(nx^2-\big((n-1)a+2b\big)x+ab\right),\\
  \mathrm{d}(g')=\sqrt{a^2-\frac{2a^2}{n}+\left(\frac{a-2b}{n}\right)^2}\ge\sqrt{1-\frac{2}{n}}\,a.
\end{gather*}</span> 于是 <span class="tex-math">C</span> 的最大值 <span class="tex-math">C_{\max}\ge\sqrt{1-\dfrac{2}{n}}</span>，且当 <span class="tex-math">f(x)=x(x-a)\left(x-\dfrac{a}{2}\right)^{n-2}</span> 时，<span class="tex-math">\mathrm{d}(f')=\sqrt{1-\dfrac{2}{n}}\,\mathrm{d}(f)</span>.</p>
</div>
