---
title: "第 9 届全国大学生数学竞赛决赛（非数学类）试卷及参考解答"
---

# 第 9 届全国大学生数学竞赛决赛（非数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-09-final-nonmath) / [答案](/math/cmc/cmc-09-final-nonmath-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-09-final-nonmath-with-answers.pdf) · [⬇️ 下载 PDF（86 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-09-final-nonmath-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-09-final-nonmath/cmc-09-final-nonmath.tex) · [🗂️ 原合集（第 79-80 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 404-407 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、填空题（满分 30 分，每小题 6 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>极限 <span class="tex-math">\displaystyle\lim_{x\to 0}\frac{\tan x-\sin x}{x\ln\left(1+\sin^2 x\right)}=\underline{\hspace{2.5cm}}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{1}{2}</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设一平面过原点和点 <span class="tex-math">(6,-3,2)</span>，且与平面 <span class="tex-math">4x-y+2z=8</span> 垂直，则此平面方程为 <span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">2x+2y-3z=0</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设函数 <span class="tex-math">f(x,y)</span> 具有一阶连续偏导数，满足 <span class="tex-math">\mathrm{d}f(x,y)=ye^y\,\mathrm{d}x+x(1+y)e^y\,\mathrm{d}y</span> 及 <span class="tex-math">f(0,0)=0</span>，则 <span class="tex-math">f(x,y)=\underline{\hspace{2.5cm}}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">xye^y</span>.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>满足 <span class="tex-math">\dfrac{\mathrm{d}u(t)}{\mathrm{d}t}=u(t)+\displaystyle\int_0^1 u(t)\,\mathrm{d}t</span> 及 <span class="tex-math">u(0)=1</span> 的可微函数 <span class="tex-math">u(t)=\underline{\hspace{2.5cm}}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{2e^t-e+1}{3-e}</span>.</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>设 <span class="tex-math">a,b,c,d</span> 是互不相同的正实数，<span class="tex-math">x,y,z,w</span> 是实数，满足 <span class="tex-math tex-display">a^x=bcd,\quad b^y=cda,\quad e^z\text{（原文如此）}=dab,\quad d^w=abc,</span> 则行列式 <span class="tex-math">\begin{vmatrix}
-x &amp; 1 &amp; 1 &amp; 1\\
1 &amp; -y &amp; 1 &amp; 1\\
1 &amp; 1 &amp; -z &amp; 1\\
1 &amp; 1 &amp; 1 &amp; -w
\end{vmatrix}=\underline{\hspace{2.5cm}}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">0</span>.</p>
</dd>
</dl>
</div>

## 二、（本题满分 11 分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(x)</span> 在区间 <span class="tex-math">(0,1)</span> 内连续，且存在两两互异的点 <span class="tex-math tex-display">x_1,x_2,x_3,x_4\in(0,1)\text{，使得 } a=\frac{f(x_1)-f(x_2)}{x_1-x_2}&lt;\frac{f(x_3)-f(x_4)}{x_3-x_4}=\beta.\ \text{（式中 $a$ 原文如此）}</span> 证明：对任意 <span class="tex-math">\lambda\in(\alpha,\beta)</span>，存在互异的点 <span class="tex-math">x_5,x_6\in(0,1)</span>，使得 <span class="tex-math">\lambda=\dfrac{f(x_5)-f(x_6)}{x_5-x_6}</span>.</p>
<p><strong>【解答】</strong> 【参考证明】不妨设 <span class="tex-math">x_1&lt;x_2&lt;x_3&lt;x_4</span>，考虑辅助函数 <span class="tex-math tex-display">F(t)=\frac{f\big[(1-t)x_2+tx_4\big]-f\big[(1-t)x_1+tx_3\big]}{(1-t)(x_2-x_1)+t(x_4-x_3)}</span> 则 <span class="tex-math">F(t)</span> 在闭区间 <span class="tex-math">[0,1]</span> 上连续，且 <span class="tex-math tex-display">F(0)=\alpha&lt;\lambda&lt;\beta=F(1).</span> 根据连续函数介值定理，存在 <span class="tex-math">t_0\in(0,1)</span>，使得 <span class="tex-math">F(t_0)=\lambda</span>. 令 <span class="tex-math tex-display">x_5=(1-t_0)x_1+t_0x_3,\quad x_6=(1-t_0)x_2+t_0x_4,</span> 则 <span class="tex-math">x_5,x_6\in(0,1)</span>，<span class="tex-math">x_5&lt;x_6</span>，且 <span class="tex-math">\lambda=F(t_0)=\dfrac{f(x_5)-f(x_6)}{x_5-x_6}</span>.</p>
</div>

## 三、（本题满分 11 分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(x)</span> 在区间 <span class="tex-math">[0,1]</span> 上连续且 <span class="tex-math">\displaystyle\int_0^1 f(x)\,\mathrm{d}x\neq 0</span>，证明：在区间 <span class="tex-math">[0,1]</span> 上存在三个不同的点 <span class="tex-math">x_1,x_2,x_3</span>，使得 <span class="tex-math tex-display">\begin{align*}
\frac{\pi}{8}\int_0^1 f(x)\,\mathrm{d}x
&amp;=\left[\frac{1}{1+x_1^2}\int_0^{x_1}f(t)\,\mathrm{d}t+f(x_1)\arctan x_1\right]x_3\\
&amp;=\left[\frac{1}{1+x_2^2}\int_0^{x_2}f(t)\,\mathrm{d}t+f(x_2)\arctan x_2\right](1-x_3).
\end{align*}</span></p>
<p><strong>【解答】</strong> 【参考证明】令 <span class="tex-math">F(x)=\dfrac{4}{\pi}\,\dfrac{\arctan x\displaystyle\int_0^x f(t)\,\mathrm{d}t}{\displaystyle\int_0^1 f(t)\,\mathrm{d}t}</span>，则 <span class="tex-math">F(0)=0</span>，<span class="tex-math">F(1)=1</span> 且函数 <span class="tex-math">F(x)</span> 在闭区间 <span class="tex-math">[0,1]</span> 上可导，根据介值定理，存在点 <span class="tex-math">x_3\in(0,1)</span>，使得 <span class="tex-math">F(x_3)=\dfrac{1}{2}</span>. 再分别在区间 <span class="tex-math">[0,x_3]</span>，<span class="tex-math">[x_3,1]</span> 上利用拉格朗日中值定理，存在点 <span class="tex-math">x_1\in(0,x_3)</span>，使得 <span class="tex-math">F(x_3)-F(0)=F'(x_1)(x_3-0)</span>，即 <span class="tex-math tex-display">\frac{\pi}{8}\int_0^1 f(x)\,\mathrm{d}x=\left[\frac{1}{1+x_1^2}\int_0^{x_1}f(t)\,\mathrm{d}t+f(x_1)\arctan x_1\right]x_3</span> 且存在 <span class="tex-math">x_2\in(x_3,1)</span>，使得 <span class="tex-math">F(1)-F(x_3)=F'(x_2)(1-x_3)</span>，即 <span class="tex-math tex-display">\frac{\pi}{8}\int_0^1 f(x)\,\mathrm{d}x=\left[\frac{1}{1+x_2^2}\int_0^{x_2}f(t)\,\mathrm{d}t+f(x_2)\arctan x_2\right](1-x_3).</span></p>
</div>

## 四、（本题满分 12 分）

<div class="exam-body" v-pre>
<p>求极限：<span class="tex-math">\displaystyle\lim_{n\to\infty}\left[\sqrt[n+1]{(n+1)!}-\sqrt[n]{n!}\right]</span>.</p>
<p><strong>【解答】</strong> 【参考解析】注意到 <span class="tex-math tex-display">\sqrt[n+1]{(n+1)!}-\sqrt[n]{n!}=n\left[\frac{\sqrt[n+1]{(n+1)!}}{\sqrt[n]{n!}}-1\right]\cdot\frac{\sqrt[n]{n!}}{n}.</span> 而 <span class="tex-math tex-display">\lim_{n\to\infty}\frac{\sqrt[n]{n!}}{n}=e^{\lim\limits_{n\to\infty}\frac{1}{n}\sum\limits_{k=1}^{n}\ln\frac{k}{n}}=e^{\int_0^1\ln x\,\mathrm{d}x}=\frac{1}{e}.</span> <span class="tex-math tex-display">\frac{\sqrt[n+1]{(n+1)!}}{\sqrt[n]{n!}}
=\sqrt[(n+1)n]{\frac{\big[(n+1)!\big]^n}{(n!)^{n+1}}}
=\sqrt[(n+1)n]{\frac{(n+1)^{n+1}}{(n+1)!}}
=e^{\frac{1}{n}\frac{1}{n+1}\sum\limits_{k=1}^{n+1}\ln\frac{k}{n+1}}</span> 利用等价无穷小替换 <span class="tex-math">e^x-1\sim x\ (x\to 0)</span>，得 <span class="tex-math tex-display">\lim_{n\to\infty}n\left[\frac{\sqrt[n+1]{(n+1)!}}{\sqrt[n]{n!}}-1\right]
=-\lim_{n\to\infty}\frac{1}{n+1}\sum_{k=1}^{n+1}\ln\frac{k}{n+1}
=-\int_0^1\ln x\,\mathrm{d}x=1.</span> 所以，所求极限为 <span class="tex-math tex-display">\lim_{x\to\infty}\left[\sqrt[n+1]{(n+1)!}-\sqrt[n]{n!}\right]
=\lim_{x\to\infty}n\left[\frac{\sqrt[n+1]{(n+1)!}}{\sqrt[n]{n!}}-1\right]\cdot\lim_{x\to\infty}\frac{\sqrt[n]{n!}}{n}=\frac{1}{e}.</span></p>
</div>

## 五、（本题满分 12 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">x=(x_1,x_2,\cdots,x_n)^T\in R^n</span>，定义 <span class="tex-math tex-display">H(x)=\sum_{i=1}^{n}x_i^2-\sum_{i=1}^{n-1}x_ix_{j+1},\quad n\geq 2.\ \text{（原文如此）}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：对任一非零 <span class="tex-math">x\in R^n</span>，<span class="tex-math">H(x)&gt;0</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">H(x)</span> 满足条件 <span class="tex-math">x_n=1</span> 的最小值.</p>
</dd>
</dl>
<p><strong>【解答】</strong> 【参考解析】(1) 二次型 <span class="tex-math">H(x)=\displaystyle\sum_{i=1}^{n}x_i^2-\sum_{i=1}^{n-1}x_ix_{j+1}</span> 的矩阵为 <span class="tex-math tex-display">A=\begin{pmatrix}
1 &amp; -\frac{1}{2} &amp; &amp; &amp; \\[2pt]
-\frac{1}{2} &amp; 1 &amp; -\frac{1}{2} &amp; &amp; \\[2pt]
 &amp; -\frac{1}{2} &amp; \ddots &amp; \ddots &amp; \\[2pt]
 &amp; &amp; \ddots &amp; 1 &amp; -\frac{1}{2}\\[2pt]
 &amp; &amp; &amp; -\frac{1}{2} &amp; 1
\end{pmatrix}.</span> 因为 <span class="tex-math">A</span> 实对称，其任意 <span class="tex-math">k</span> 阶顺序主子式 <span class="tex-math">\Delta_k&gt;0</span>，所以 <span class="tex-math">A</span> 正定，结论成立.</p>
<p>(2) 对 <span class="tex-math">A</span> 作分块如下 <span class="tex-math">A=\begin{pmatrix} A_{n-1} &amp; \alpha\\ \alpha^T &amp; 1\end{pmatrix}</span>，其中 <span class="tex-math">\alpha=\left(0,\cdots,0,-\dfrac{1}{2}\right)^T\in R^{n-1}</span>，取可逆矩阵 <span class="tex-math tex-display">P=\begin{pmatrix} I_{n-1} &amp; -A_{n-1}^{-1}\alpha\\ 0 &amp; 1\end{pmatrix},</span> 则 <span class="tex-math">P^TAP=\begin{pmatrix} A_{n-1} &amp; 0\\ 0 &amp; 1-\alpha^TA_{n-1}^{-1}\alpha\end{pmatrix}=\begin{pmatrix} A_{n-1} &amp; 0\\ 0 &amp; a\end{pmatrix}</span>，其中 <span class="tex-math">a=1-\alpha^TA_{n-1}^{-1}\alpha</span>.</p>
<p>记 <span class="tex-math">x=P(x_0,1)^T</span>，其中 <span class="tex-math">x_0=(x_1,x_2,\cdots,x_{n-1})^T\in R^{n-1}</span>，因为 <span class="tex-math tex-display">\begin{align*}
H(x)&amp;=x^TAx=(x_0^T,1)P^T\left(P^T\right)^{-1}\begin{pmatrix} A_{n-1} &amp; 0\\ 0 &amp; a\end{pmatrix}P^{-1}P\begin{pmatrix} x_0\\ 1\end{pmatrix}\\
&amp;=x_0^TA_{n-1}x_0+a
\end{align*}</span> 且 <span class="tex-math">A_{n-1}</span> 正定，所以 <span class="tex-math">H(x)=x_0^TA_{n-1}x_0+a\geq a</span>，当 <span class="tex-math">x=P(x_0,1)^T=P(0,1)^T</span> 时，<span class="tex-math">H(x)=a</span>. 因此，<span class="tex-math">H(x)</span> 满足条件 <span class="tex-math">x_n=1</span> 的最小值为 <span class="tex-math">a</span>.</p>
</div>

## 六、（本题满分 12 分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(x,y)</span> 在区域 <span class="tex-math">D=\left\{(x,y)\mid x^2+y^2\leq a^2\right\}</span> 上具有一阶连续偏导数，且满足 <span class="tex-math tex-display">f(x,y)\big|_{x^2+y^2=a^2}=a^2\ \text{以及}\ \max_{(x,y)\in D}\left[\left(\frac{\partial f}{\partial x}\right)^2+\left(\frac{\partial f}{\partial y}\right)^2\right]=a^2,</span> 其中 <span class="tex-math">a&gt;0</span>. 证明：<span class="tex-math">\left|\displaystyle\iint\limits_D f(x,y)\,\mathrm{d}x\,\mathrm{d}y\right|\leq\dfrac{4}{3}\pi a^4</span>.</p>
<p><strong>【解答】</strong> 【参考证明】在格林公式 <span class="tex-math">\displaystyle\oint\limits_C P(x,y)\,\mathrm{d}x+Q(x,y)\,\mathrm{d}y=\iint\limits_D\left(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right)\,\mathrm{d}x\,\mathrm{d}y</span> 中，取 <span class="tex-math">P=yf(x,y)</span>，<span class="tex-math">Q=0</span> 和取 <span class="tex-math">P=0</span>，<span class="tex-math">Q=xf(x,y)</span>，分别可得 <span class="tex-math tex-display">\begin{align*}
\iint\limits_D f(x,y)\,\mathrm{d}x\,\mathrm{d}y&amp;=-\oint\limits_C yf(x,y)\,\mathrm{d}x-\iint\limits_D y\frac{\partial f}{\partial y}\,\mathrm{d}x\,\mathrm{d}y\\
\iint\limits_D f(x,y)\,\mathrm{d}x\,\mathrm{d}y&amp;=\oint\limits_C xf(x,y)\,\mathrm{d}x-\iint\limits_D x\frac{\partial f}{\partial x}\,\mathrm{d}x\,\mathrm{d}y
\end{align*}</span> 两式相加，得 <span class="tex-math tex-display">\iint\limits_D f(x,y)\,\mathrm{d}x\,\mathrm{d}y=\frac{a^2}{2}\oint\limits_C -y\,\mathrm{d}x+x\,\mathrm{d}y-\frac{1}{2}\iint\limits_D\left(x\frac{\partial f}{\partial x}+y\frac{\partial f}{\partial y}\right)\,\mathrm{d}x\,\mathrm{d}y=I_1+I_2</span> 对 <span class="tex-math">I_1</span> 再次利用格林公式，得 <span class="tex-math tex-display">I_1=\frac{a^2}{2}\oint\limits_C -y\,\mathrm{d}x+x\,\mathrm{d}y=a^2\iint\limits_D\,\mathrm{d}x\,\mathrm{d}y=\pi a^4.</span> 对 <span class="tex-math">I_2</span> 的被积函数利用柯西不等式，得 <span class="tex-math tex-display">\begin{align*}
|I_2|&amp;\leq\frac{1}{2}\iint\limits_D\left|x\frac{\partial f}{\partial x}+y\frac{\partial f}{\partial y}\right|\,\mathrm{d}x\,\mathrm{d}y\leq\frac{1}{2}\iint\limits_D\sqrt{x^2+y^2}\,\sqrt{\left(\frac{\partial f}{\partial x}\right)^2+\left(\frac{\partial f}{\partial y}\right)^2}\,\mathrm{d}x\,\mathrm{d}y\\
&amp;\leq\frac{a}{2}\iint\limits_D\sqrt{x^2+y^2}\,\mathrm{d}x\,\mathrm{d}y=\frac{1}{3}\pi a^4
\end{align*}</span> 因此，有 <span class="tex-math">\left|\displaystyle\iint\limits_D f(x,y)\,\mathrm{d}x\,\mathrm{d}y\right|\leq\pi a^4+\dfrac{1}{3}\pi a^4=\dfrac{4}{3}\pi a^4</span>.</p>
</div>

## 七、（本题满分 12 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">0&lt;a_n&lt;1</span>，<span class="tex-math">n=1,2,\cdots</span> 且 <span class="tex-math">\displaystyle\lim_{n\to\infty}\frac{\ln\frac{1}{a_n}}{\ln n}=q</span>（有限或 <span class="tex-math">+\infty</span>）.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：当 <span class="tex-math">q&gt;1</span> 时，级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}a_n</span> 收敛；当 <span class="tex-math">q&lt;1</span> 时，级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}a_n</span> 发散；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>讨论 <span class="tex-math">q=1</span> 时级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}a_n</span> 的敛散性并阐明理由.</p>
</dd>
</dl>
<p><strong>【解答】</strong> 【参考解析】(1) 若 <span class="tex-math">q&gt;1</span>，则存在 <span class="tex-math">p\in R</span>，使得 <span class="tex-math">q&gt;p&gt;1</span>. 根据极限性质，<span class="tex-math">\exists N\in Z^+</span>，使得对于任意 <span class="tex-math">n&gt;N</span>，有 <span class="tex-math">\dfrac{\ln\frac{1}{a_n}}{\ln n}&gt;p</span>，即 <span class="tex-math">a_n&lt;\dfrac{1}{n^p}</span>，而 <span class="tex-math">p&gt;1</span> 时，级数 <span class="tex-math">\displaystyle\sum_{n=1}^{+\infty}\frac{1}{n^p}</span> 收敛，所以 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}a_n</span> 收敛.</p>
<p>若 <span class="tex-math">q&lt;1</span>，则存在 <span class="tex-math">p\in R</span>，使得 <span class="tex-math">q&lt;p&lt;1</span>. 根据极限性质，<span class="tex-math">\exists N\in Z^+</span>，使得对于任意 <span class="tex-math">n&gt;N</span>，有 <span class="tex-math">\dfrac{\ln\frac{1}{a_n}}{\ln n}&lt;p</span>，即 <span class="tex-math">a_n&gt;\dfrac{1}{n^p}</span>，而 <span class="tex-math">p&lt;1</span> 时，级数 <span class="tex-math">\displaystyle\sum_{n=1}^{+\infty}\frac{1}{n^p}</span> 发散，所以 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}a_n</span> 发散.</p>
<p>(2) 当 <span class="tex-math">q=1</span> 时，级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}a_n</span> 可能收敛，也可能发散.</p>
<p>例如：<span class="tex-math">a_n=\dfrac{1}{n}</span> 满足条件，但级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}a_n</span> 发散. 又如：<span class="tex-math">a_n=\dfrac{1}{n\ln^2 n}</span> 满足条件，但级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}a_n</span> 收敛.</p>
</div>
