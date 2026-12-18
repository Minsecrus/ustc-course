---
title: "第 6 届全国大学生数学竞赛决赛（非数学类）试卷及参考解答"
---

# 第 6 届全国大学生数学竞赛决赛（非数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-06-final-nonmath) / [答案](/math/cmc/cmc-06-final-nonmath-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-06-final-nonmath-with-answers.pdf) · [⬇️ 下载 PDF（86 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-06-final-nonmath-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-06-final-nonmath/cmc-06-final-nonmath.tex) · [🗂️ 原合集（第 74-75 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 389-392 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、填空题（共 6 小题，每小题 5 分，共 30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>极限 <span class="tex-math">\displaystyle\lim_{x\to\infty}\frac{\left(\displaystyle\int_0^x\mathrm{e}^{u^2}\,\mathrm{d}u\right)^2}{\displaystyle\int_0^x\mathrm{e}^{2u^2}\,\mathrm{d}u}=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\text{原式}=\lim_{x\to\infty}\frac{2\mathrm{e}^{x^2}\left(\displaystyle\int_0^x\mathrm{e}^{u^2}\,\mathrm{d}u\right)}{\mathrm{e}^{2x^2}}
=\lim_{x\to\infty}\frac{2\left(\displaystyle\int_0^x\mathrm{e}^{u^2}\,\mathrm{d}u\right)}{\mathrm{e}^{x^2}}
=\lim_{x\to\infty}\frac{2\mathrm{e}^{x^2}}{2x\mathrm{e}^{x^2}}=0.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设实数 <span class="tex-math">a\ne0</span>，微分方程 <span class="tex-math">\begin{cases}y''-ay'^2=0,\\y(0)=0,\ y'(0)=-1\end{cases}</span> 的解为<span class="blank"></span>.</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">p=y'</span>，则微分方程转换为 <span class="tex-math">p'-ap^2=0</span>，分离变量后有 <span class="tex-math tex-display">\frac{\,\mathrm{d}p}{p^2}=a\,\mathrm{d}x\Rightarrow-\frac1p=ax+C_1.</span> 由 <span class="tex-math">p(0)=-1\Rightarrow C_1=0</span>. 所以有 <span class="tex-math">y'=-\dfrac{1}{ax}\Rightarrow y=-\dfrac1a\ln(ax+C_2)</span>.</p>
<p>由 <span class="tex-math">y(0)=0\Rightarrow C_2=1</span>，所以解为 <span class="tex-math">y=-\dfrac1a\ln(ax+1)</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">A=\begin{pmatrix}\lambda&amp;0&amp;0\\0&amp;\lambda&amp;0\\-1&amp;1&amp;\lambda\end{pmatrix}</span>，则 <span class="tex-math">A^{50}=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">B=\begin{pmatrix}0&amp;0&amp;0\\0&amp;0&amp;0\\-1&amp;1&amp;0\end{pmatrix}</span>，则 <span class="tex-math">B^2</span> 为零矩阵，故有 <span class="tex-math tex-display">A^{50}=(\lambda E+B)^{50}=\lambda^{50}E+50\lambda^{49}B=\begin{pmatrix}\lambda^{50}&amp;0&amp;0\\0&amp;\lambda^{50}&amp;0\\-50\lambda^{49}&amp;50\lambda^{49}&amp;\lambda^{50}\end{pmatrix}.</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>不定积分 <span class="tex-math">I=\displaystyle\int\frac{x^2+1}{x^4+1}\,\mathrm{d}x=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">I=\int\frac{1+\dfrac{1}{x^2}}{x^2+\dfrac{1}{x^2}}\,\mathrm{d}x=\int\frac{1}{2+\left(x-\dfrac1x\right)^2}\,\mathrm{d}\left(x-\frac1x\right)=\frac{1}{\sqrt2}\arctan\frac{1}{\sqrt2}\left(x-\frac1x\right)+C.</span> 或者 <span class="tex-math">I=\dfrac{1}{\sqrt2}\left[\arctan\left(\sqrt2x-1\right)+\arctan\left(\sqrt2x+1\right)\right]+C</span>.</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>设曲线积分 <span class="tex-math">I=\displaystyle\oint_L\frac{x\,\mathrm{d}y-y\,\mathrm{d}x}{|x|+|y|}</span>，其中 <span class="tex-math">L</span> 是以 <span class="tex-math">(1,0),(0,1),(-1,0),(0,-1)</span> 为顶点的正方形的边界曲线，方向为逆时针方向，则 <span class="tex-math">I=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> 曲线 <span class="tex-math">L</span> 的方程为 <span class="tex-math">|x|+|y|=1</span>，记该曲线所围区域为 <span class="tex-math">D</span>. 由格林公式，有 <span class="tex-math tex-display">I=\oint_Lx\,\mathrm{d}y-y\,\mathrm{d}x=\iint_D(1+1)\,\mathrm{d}\sigma=2\sigma(D)=4.</span></p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>设 <span class="tex-math">D</span> 是平面上由光滑闭曲线围成的有界区域，其面积为 <span class="tex-math">A&gt;0</span>，函数 <span class="tex-math">f(x,y)</span> 在该区域及其边界上连续，函数 <span class="tex-math">f(x,y)</span> 在 <span class="tex-math">D</span> 上连续且 <span class="tex-math">f(x,y)&gt;0</span>. 记 <span class="tex-math tex-display">J_n=\left(\frac1A\iint_Df^{1/n}(x,y)\,\mathrm{d}\sigma\right)^n,</span> 则 <span class="tex-math">\displaystyle\lim_{n\to+\infty}J_n=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">F(t)=\dfrac1A\displaystyle\iint_Df^t(x,y)\,\mathrm{d}\sigma</span>，则 <span class="tex-math tex-display">\begin{aligned}
\lim_{n\to+\infty}J_n&amp;=\lim_{t\to0+}\big(F(t)\big)^{1/t}=\lim_{t\to0+}\exp\left[\frac{\ln F(t)}{t}\right]\\
&amp;=\lim_{t\to0+}\frac{\ln F(t)-\ln F(0)}{t-0}=\big(\ln F(t)\big)'\Big|_{t=0}=\frac{F'(0)}{F(0)}=F'(0).
\end{aligned}</span> 故有 <span class="tex-math">\displaystyle\lim_{n\to+\infty}J_n=\exp\big(F'(0)\big)=\exp\left(\frac1A\iint_D\ln f(x,y)\,\mathrm{d}\sigma\right)</span>.</p>
</dd>
</dl>
</div>

## 二、（本题 12 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\vec l_j,\ j=1,2,\cdots,n</span> 是平面上点 <span class="tex-math">P_0</span> 处的 <span class="tex-math">n\ge2</span> 各方向向量，相邻两个向量之间的夹角为 <span class="tex-math">\dfrac{2\pi}{n}</span>. 若函数 <span class="tex-math">f(x,y)</span> 在点 <span class="tex-math">P_0</span> 有连续偏导，证明：<span class="tex-math">\displaystyle\sum_{j=1}^n\frac{\partial f(P_0)}{\partial\vec l_i}=0</span>.</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">\vec l_j,\ j=1,2,\cdots,n</span> 都为单位向量，且设 <span class="tex-math tex-display">\begin{aligned}
\vec l_j&amp;=\left(\cos\left(\theta+\frac{j2\pi}{n}\right),\sin\left(\theta+\frac{j2\pi}{n}\right)\right),\\
\nabla f(P_0)&amp;=\left(\frac{\partial f(P_0)}{\partial x},\frac{\partial f(P_0)}{\partial y}\right),
\end{aligned}</span> 则有 <span class="tex-math">\dfrac{\partial f(P_0)}{\partial\vec l_i}=\nabla f(P_0)\cdot\vec l_j</span>. 因此 <span class="tex-math tex-display">\sum_{j=1}^n\frac{\partial f(P_0)}{\partial\vec l_i}=\sum_{j=1}^n\nabla f(P_0)\cdot\vec l_j=\nabla f(P_0)\cdot\sum_{j=1}^n\vec l_j=\nabla f(P_0)\cdot\vec 0=0.</span></p>
</div>

## 三、（本题 14 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A_1,A_2,B_1,B_1</span>（原文如此）均为 <span class="tex-math">n</span> 阶方阵，其中 <span class="tex-math">A_2,B_2</span> 可逆. 证明：存在可逆矩阵 <span class="tex-math">P,Q</span> 使得 <span class="tex-math">PA_iQ=B_i\ (i=1,2)</span> 成立的充要条件是 <span class="tex-math">A_1A_2^{-1}</span> 和 <span class="tex-math">B_1B_2^{-1}</span> 相似.</p>
<p><strong>【解答】</strong> 若存在可逆矩阵 <span class="tex-math">P,Q</span> 使得 <span class="tex-math">PA_iQ=B_i\ (i=1,2)</span>，则 <span class="tex-math">B_2^{-1}=Q^{-1}A_2^{-1}P^{-1}</span>，所以 <span class="tex-math">B_1B_2^{-1}=PA_1A_2^{-1}P^{-1}</span>，故 <span class="tex-math">A_1A_2^{-1}</span> 和 <span class="tex-math">B_1B_2^{-1}</span> 相似. 反之，若 <span class="tex-math">A_1A_2^{-1}</span> 和 <span class="tex-math">B_1B_2^{-1}</span> 相似，则存在可逆矩阵 <span class="tex-math">C</span>，使得 <span class="tex-math">C^{-1}A_1A_2^{-1}C=B_1B_2^{-1}</span>. 于是 <span class="tex-math">C^{-1}A_1A_2^{-1}CB_2=B_1</span>. 令 <span class="tex-math">P=C^{-1}</span>，<span class="tex-math">Q=A_2^{-1}CB_2</span>，则 <span class="tex-math">P,Q</span> 可逆，且满足 <span class="tex-math">PA_iQ=B_i\ (i=1,2)</span>.</p>
</div>

## 四、（本题 14 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">p&gt;0</span>，<span class="tex-math">x_1=\dfrac14</span>，<span class="tex-math">x_{n+1}^p=x_n^p+x_n^{2p}\ (n=1,2,\cdots)</span>. 证明：<span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{1}{1+x_n^p}</span> 收敛并求其和.</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">y_n=x_n^p</span>，则由题设，有 <span class="tex-math">y_{n+1}=y_n+y_n^2</span>，<span class="tex-math">y_{n+1}-y_n=y_n^2\ge0</span>，所以 <span class="tex-math">y_{n+1}\ge y_n</span>. 设 <span class="tex-math">y_n</span> 收敛，即有上界，记 <span class="tex-math tex-display">A=\lim_{n\to\infty}y_n\le\left(\frac14\right)^p&gt;0,</span> 从而 <span class="tex-math">A=A+A^2</span>，所以 <span class="tex-math">A=0</span>. 矛盾. 故 <span class="tex-math">y_n\to+\infty</span>. 由 <span class="tex-math">y_{n+1}=y_n(1+y_n)</span>，即 <span class="tex-math tex-display">\frac{1}{y_{n+1}}=\frac{1}{y_n+y_n^2}=\frac{1}{y_n}-\frac{1}{1+y_n},</span> 于是可得 <span class="tex-math">\displaystyle\sum_{k=1}^n\frac{1}{1+y_k}=\sum_{k=1}^n\left(\frac{1}{y_k}-\frac{1}{y_{k+1}}\right)=\frac{1}{y_1}-\frac{1}{y_{n+1}}\to\frac{1}{y_1}=4^p</span>.</p>
</div>

## 五、（本题 15 分）

<div class="exam-body" v-pre>
<p>(1) 展 <span class="tex-math">[-\pi,\pi)</span> 上的函数 <span class="tex-math">f(x)=|x|</span> 成傅里叶级数，并证明 <span class="tex-math">\displaystyle\sum_{k=1}^{\infty}\frac{1}{k^2}=\frac{\pi^2}{6}</span>.</p>
<p><strong>【解答】</strong> (1) <span class="tex-math">f(x)</span> 为偶函数，其傅里叶级数是余弦级数. <span class="tex-math">a_0=\dfrac2\pi\displaystyle\int_0^{\pi}x\,\mathrm{d}x=\pi</span>. <span class="tex-math tex-display">a_n=\frac2\pi\int_0^{\pi}x\cos nx\,\mathrm{d}x=\frac{2}{\pi n^2}(\cos n\pi-1)=\begin{cases}-\dfrac{4}{\pi n^2},&amp;n=1,3,\cdots\\[1ex]0,&amp;n=2,4,\cdots\end{cases}</span> 由于 <span class="tex-math">f(x)</span> 连续，所以当 <span class="tex-math">x\in[-\pi,\pi)</span> 时，有 <span class="tex-math tex-display">f(x)=\frac\pi2-\frac4\pi\left(\cos x+\frac{1}{3^2}\cos3x+\frac{1}{5^2}\cos5x+\cdots\right)</span> 令 <span class="tex-math">x=0</span> 得到 <span class="tex-math">\displaystyle\sum_{k=0}^{\infty}\frac{1}{(2k+1)^2}=\frac{\pi^2}{8}</span>. 记 <span class="tex-math tex-display">s_1=\sum_{k=1}^{\infty}\frac{1}{k^2},\quad s_2=\sum_{k=0}^{\infty}\frac{1}{(2k+1)^2}.</span> 则 <span class="tex-math">s_1-s_2=\dfrac14s_1</span>. 故 <span class="tex-math">s_1=\dfrac{4s_2}{3}=\dfrac{\pi^2}{6}</span>.</p>
<p>(2) 求积分 <span class="tex-math">I=\displaystyle\int_0^{+\infty}\frac{u}{1+\mathrm{e}^u}\,\mathrm{d}u</span> 的值.</p>
<p><strong>【解答】</strong> (2) 令 <span class="tex-math">g(u)=\dfrac{u}{1+\mathrm{e}^u}</span>，则在 <span class="tex-math">[0,+\infty)</span> 上成立 <span class="tex-math tex-display">g(u)=\frac{u\mathrm{e}^{-u}}{1+\mathrm{e}^{-u}}=u\mathrm{e}^{-u}-u\mathrm{e}^{-2u}+u\mathrm{e}^{-3u}-\cdots</span> 记该级数的前 <span class="tex-math">n</span> 项和为 <span class="tex-math">S_n(u)</span>，余项为 <span class="tex-math">r_n(u)=g(u)-S_n(u)</span>，则由交错（单调）级数的性质 <span class="tex-math">|r_n(u)|\le u\mathrm{e}^{-(n+1)u}</span>. 因为 <span class="tex-math">\displaystyle\int_0^{+\infty}u\mathrm{e}^{-nu}\,\mathrm{d}u=\frac{1}{n^2}</span>，就有 <span class="tex-math tex-display">\int_0^{+\infty}|r_n(u)|\,\mathrm{d}u\le\frac{1}{(n+1)^2},</span> 于是有 <span class="tex-math tex-display">\int_0^{+\infty}g(u)\,\mathrm{d}u=\int_0^{+\infty}S_n(u)\,\mathrm{d}u+\int_0^{+\infty}r_n(u)\,\mathrm{d}u=\sum_{k=1}^n\frac{(-1)^{k-1}}{k^2}+\int_0^{+\infty}r_n(u)\,\mathrm{d}u</span> 由于 <span class="tex-math">\displaystyle\lim_{n\to\infty}\int_0^{+\infty}r_n(u)\,\mathrm{d}u=0</span>，故 <span class="tex-math">I=1-\dfrac{1}{2^2}+\dfrac{1}{3^2}-\dfrac{1}{4^2}+\cdots</span>，所以 <span class="tex-math">I+\dfrac12s_1=s_1</span>. 再由 (1) 所证明的结果，得 <span class="tex-math">I=\dfrac{s_1}{2}=\dfrac{\pi^2}{12}</span>.</p>
</div>

## 六、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x,y)</span> 为 <span class="tex-math">\mathbb{R}^2</span> 上的非负的连续函数，若 <span class="tex-math tex-display">I=\lim_{t\to+\infty}\iint\limits_{x^2+y^2\le t^2}f(x,y)\,\mathrm{d}\sigma</span> 存在极限，则称广义积分 <span class="tex-math">\displaystyle\iint\limits_{\mathbb{R}^2}f(x,y)\,\mathrm{d}\sigma</span> 收敛于 <span class="tex-math">I</span>.</p>
<p>(1) 设 <span class="tex-math">f(x,y)</span> 为 <span class="tex-math">\mathbb{R}^2</span> 上的非负的连续函数，若 <span class="tex-math">\displaystyle\iint\limits_{\mathbb{R}^2}f(x,y)\,\mathrm{d}\sigma</span> 收敛于 <span class="tex-math">I</span>，证明极限 <span class="tex-math">\displaystyle\lim_{t\to+\infty}\iint\limits_{-t\le x,y\le t}f(x,y)\,\mathrm{d}\sigma</span> 存在且收敛于 <span class="tex-math">I</span>.</p>
<p><strong>【解答】</strong> (1) 由于 <span class="tex-math">f(x,y)</span> 非负，所以 <span class="tex-math tex-display">\iint\limits_{x^2+y^2\le t^2}f(x,y)\,\mathrm{d}\sigma\le\iint\limits_{-t\le x,y\le t}f(x,y)\,\mathrm{d}\sigma\le\iint\limits_{x^2+y^2\le2t^2}f(x,y)\,\mathrm{d}\sigma</span> 当 <span class="tex-math">t\to+\infty</span>，上式中左右两端极限都收敛于 <span class="tex-math">I</span>，故结论成立.</p>
<p>(2) 设 <span class="tex-math">\displaystyle\iint\limits_{\mathbb{R}^2}\mathrm{e}^{ax^2+2bxy+cy^2}\,\mathrm{d}\sigma</span> 收敛于 <span class="tex-math">I</span>，实二次型 <span class="tex-math">ax^2+2bxy+cy^2</span> 在正交变换下的标准二次型为 <span class="tex-math">\lambda_1u^2+\lambda_2v^2</span>. 证明 <span class="tex-math">\lambda_1,\lambda_2</span> 都小于零.</p>
<p><strong>【解答】</strong> (2) 记 <span class="tex-math">I(t)=\displaystyle\iint\limits_{x^2+y^2\le t^2}\mathrm{e}^{ax^2+2bxy+cy^2}\,\mathrm{d}\sigma</span>，则 <span class="tex-math">\displaystyle\lim_{t\to+\infty}I(t)=I</span>. 记 <span class="tex-math">A=\begin{pmatrix}a&amp;b\\b&amp;c\end{pmatrix}</span>，则 <span class="tex-math tex-display">ax^2+2bxy+cy^2=(x,y)A\begin{pmatrix}x\\y\end{pmatrix}.</span> 因 <span class="tex-math">A</span> 实对称，存在正交矩阵 <span class="tex-math">P</span> 使得 <span class="tex-math">P^TAP=\begin{pmatrix}\lambda_1&amp;0\\0&amp;\lambda_2\end{pmatrix}</span>，其中 <span class="tex-math">\lambda_1,\lambda_2</span> 是 <span class="tex-math">A</span> 的特征值，也就是标准型的系数.</p>
<p>在变换 <span class="tex-math">\begin{pmatrix}x\\y\end{pmatrix}=P\begin{pmatrix}u\\v\end{pmatrix}</span> 下 <span class="tex-math">ax^2+2bxy+cy^2=\lambda_1u^2+\lambda_2v^2</span>. 又由于 <span class="tex-math tex-display">u^2+v^2=(u,v)\begin{pmatrix}u\\v\end{pmatrix}=P(x,y)\begin{pmatrix}x\\y\end{pmatrix}P^T=(x^2+y^2)PP^T=x^2+y^2,</span> 故变换把圆盘 <span class="tex-math">x^2+y^2\le t^2</span> 变为 <span class="tex-math">u^2+v^2\le t^2</span>，且 <span class="tex-math tex-display">\left|\frac{\partial(x,y)}{\partial(u,v)}\right|=|P|=1,</span> <span class="tex-math tex-display">I(t)=\iint\limits_{u^2+v^2\le t^2}\mathrm{e}^{\lambda_1u^2+\lambda_2v^2}\left|\frac{\partial(x,y)}{\partial(u,v)}\right|\,\mathrm{d}u\,\mathrm{d}v=\iint\limits_{u^2+v^2\le t^2}\mathrm{e}^{\lambda_1u^2+\lambda_2v^2}\,\mathrm{d}u\,\mathrm{d}v.</span> 由 <span class="tex-math">\displaystyle\lim_{t\to+\infty}I(t)=I</span> 和 (1) 所证的结果，得 <span class="tex-math tex-display">\lim_{t\to+\infty}\iint\limits_{-t\le u,v\le t}\mathrm{e}^{\lambda_1u^2+\lambda_2v^2}\,\mathrm{d}u\,\mathrm{d}v=I.</span> 在矩形上分离积分变量得 <span class="tex-math tex-display">\iint\limits_{-t\le u,v\le t}\mathrm{e}^{\lambda_1u^2+\lambda_2v^2}\,\mathrm{d}u\,\mathrm{d}v=\int_{-t}^t\mathrm{e}^{\lambda_1u^2}\,\mathrm{d}u\int_{-t}^t\mathrm{e}^{\lambda_1v^2}\,\mathrm{d}v=I_1(t)I_2(t).</span> 因为 <span class="tex-math">I_1(t),I_2(t)</span> 都严格单增，故 <span class="tex-math">\displaystyle\lim_{t\to+\infty}\int_{-t}^t\mathrm{e}^{\lambda_1u^2}\,\mathrm{d}u</span> 收敛，所以有 <span class="tex-math">\lambda_1&lt;0</span>；同理有 <span class="tex-math">\lambda_2&lt;0</span>.</p>
</div>
