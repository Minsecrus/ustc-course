---
title: "第 10 届全国大学生数学竞赛决赛（非数学类）试卷及参考解答"
---

# 第 10 届全国大学生数学竞赛决赛（非数学类）试卷及参考解答

<div class="exam-links">

[试题](/math/cmc/cmc-10-final-nonmath) / [答案](/math/cmc/cmc-10-final-nonmath-answers) / **试题+答案** · [下载 PDF（94 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-10-final-nonmath-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-10-final-nonmath/cmc-10-final-nonmath.tex)

</div>

## 一、填空题（本题满分 30 分，每小题 6 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设函数 <span class="tex-math">y=\begin{cases}\dfrac{\sqrt{1-a\sin^2x}-b}{x^2}, &amp; x\neq0\\[2mm] 2, &amp; x=0\end{cases}</span> 在点 <span class="tex-math">x=0</span> 处连续，则 <span class="tex-math">a+b</span> 的值为<span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">a+b=-3</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">a&gt;0</span>，则 <span class="tex-math">\displaystyle\int_0^{+\infty}\frac{\ln x}{x^2+a^2}\,\mathrm{d}x=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">I=\dfrac{\pi\ln a}{2a}</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设曲线 <span class="tex-math">L</span> 是空间区域 <span class="tex-math">0\leq x\leq1,0\leq y\leq1,0\leq z\leq1</span> 的表面与平面 <span class="tex-math">x+y+z=\dfrac{3}{2}</span> 的交线，则 <span class="tex-math">\left|\displaystyle\oint_L\left(z^2-y^2\right)\,\mathrm{d}x+\left(x^2-z^2\right)\,\mathrm{d}y+\left(y^2-x^2\right)\,\mathrm{d}z\right|=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">I=\dfrac{9}{2}</span>.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设函数 <span class="tex-math">z=z(x,y)</span> 由方程 <span class="tex-math">F(x-y,z)=0</span> 确定，其中 <span class="tex-math">F(u,v)</span> 具有连续二阶偏导数，则 <span class="tex-math">\dfrac{\partial^2z}{\partial x\partial y}=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{\partial^2z}{\partial x\partial y}=\dfrac{F_2^2F_{11}-2F_1F_2F_{12}+F_1^2F_{22}}{F_2^3}</span>.</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>已知二次型 <span class="tex-math">f\left(x_1,x_2,\cdots,x_n\right)=\displaystyle\sum_{i=1}^{n}\left(x_i-\frac{x_1+x_2+\cdots+x_n}{n}\right)^2</span>，则 <span class="tex-math">f</span> 的规范形为<span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">y_1^2+y_2^2+\cdots+y_{n-1}^2</span>.</p>
</dd>
</dl>
</div>

## 二、（本题 12 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在区间 <span class="tex-math">(-1,1)</span> 内三阶连续可导，满足 <span class="tex-math tex-display">f(0)=0,\ f'(0)=1,\ f''(0)=0,\ f'''(0)=-1;</span> 又设数列 <span class="tex-math">\left\{a_n\right\}</span> 满足 <span class="tex-math tex-display">a_1\in(0,1),\ a_{n+1}=f\left(a_n\right)\ (n=1,2,3,\cdots),</span> 严格单调减少且 <span class="tex-math">\displaystyle\lim_{n\to\infty}a_n=0</span>. 计算 <span class="tex-math">\displaystyle\lim_{n\to\infty}na_n^2</span>.</p>
<p><strong>【解答】</strong> 由于 <span class="tex-math">f(x)</span> 在区间 <span class="tex-math">(-1,1)</span> 内三阶可导，<span class="tex-math">f(x)</span> 在 <span class="tex-math">x=0</span> 处有 Taylor 公式 <span class="tex-math tex-display">f(x)=f(0)+f'(0)x+\frac{f''(0)}{2!}x^2+\frac{f'''(0)}{3!}x^3+o\left(x^3\right)</span> 又 <span class="tex-math">f(0)=0,f'(0)=1,f''(0)=0,f'''(0)=-1</span>，所以 <span class="tex-math tex-display">f(x)=x-\frac{1}{6}x^3+o\left(x^3\right)</span> 由于 <span class="tex-math">a_1\in(0,1)</span>，数列 <span class="tex-math">\left\{a_n\right\}</span> 严格单调且 <span class="tex-math">\displaystyle\lim_{n\to\infty}a_n=0</span>，则 <span class="tex-math">a_n&gt;0</span>，且 <span class="tex-math">\left\{\dfrac{1}{a_n^2}\right\}</span> 为严格单调增加趋于正无穷的数列，注意到 <span class="tex-math">a_{n+1}=f\left(a_n\right)</span>，故由 Stolz 定理及式，有 <span class="tex-math tex-display">\begin{align*}
\lim_{n\to\infty}na_n^2&amp;=\lim_{n\to\infty}\frac{n}{\dfrac{1}{a_n^2}}=\lim_{n\to\infty}\frac{1}{\dfrac{1}{a_{n+1}^2}-\dfrac{1}{a_n^2}}=\lim_{n\to\infty}\frac{a_n^2a_{n+1}^2}{a_n^2-a_{n+1}^2}=\lim_{n\to\infty}\frac{a_n^2f^2\left(a_n\right)}{a_n^2-f^2\left(a_n\right)}\\
&amp;=\lim_{n\to\infty}\frac{a_n^2\left(a_n-\frac{1}{6}a_n^3+o\left(a_n^3\right)\right)^2}{a_n^2-\left(a_n-\frac{1}{6}a_n^3+o\left(a_n^3\right)\right)^2}=\lim_{n\to\infty}\frac{a_n^4-\frac{1}{3}a_n^6+\frac{1}{36}a_n^8+o\left(a_n^4\right)}{\frac{1}{3}a_n^4-\frac{1}{36}a_n^6+o\left(a_n^4\right)}=3
\end{align*}</span></p>
</div>

## 三、（满分 12 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">(-\infty,+\infty)</span> 上具有连续导数，且 <span class="tex-math tex-display">|f(x)|\leq1,\ f'(x)&gt;0,\ x\in(-\infty,+\infty),</span> 证明：对于 <span class="tex-math">0&lt;\alpha&lt;\beta</span>，成立 <span class="tex-math">\displaystyle\lim_{n\to\infty}\int_\alpha^\beta f'\left(nx-\frac{1}{x}\right)\,\mathrm{d}x=0</span>.</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">y=x-\dfrac{1}{nx}</span>，则 <span class="tex-math">y'=1+\dfrac{1}{nx^2}&gt;0</span> 故函数 <span class="tex-math">y(x)</span> 在 <span class="tex-math">[\alpha,\beta]</span> 上严格单调增加. 记 <span class="tex-math">y(x)</span> 的反函数为 <span class="tex-math">x(y)</span>，则定义在 <span class="tex-math">\left[\alpha-\dfrac{1}{n\alpha},\beta-\dfrac{1}{n\beta}\right]</span> 上，且 <span class="tex-math">x'(y)=\dfrac{1}{y'(x)}=\dfrac{1}{1+\dfrac{1}{nx^2}}&gt;0</span>. 于是 <span class="tex-math tex-display">\int_\alpha^\beta f'\left(nx-\frac{1}{x}\right)\,\mathrm{d}x=\int_{\alpha\frac{1}{n\alpha}}^{\beta\frac{1}{n\beta}}f'(ny)x'(y)\,\mathrm{d}y.</span> <span class="exam-errata">（勘误：积分上下限漏写减号，应为 <span class="tex-math">\alpha-\frac{1}{n\alpha}</span> 与 <span class="tex-math">\beta-\frac{1}{n\beta}</span>）</span> 根据积分中值定理，存在 <span class="tex-math">\xi_n\in\left[\alpha-\dfrac{1}{n\alpha},\beta-\dfrac{1}{n\beta}\right]</span>，使得 <span class="tex-math tex-display">\begin{align*}
\int_{\alpha\frac{1}{n\alpha}}^{\beta-\frac{1}{n\beta}}f'(ny)x'(y)\,\mathrm{d}y&amp;=x'\left(\xi_n\right)\int_{\alpha\frac{1}{n\alpha}}^{\beta-\frac{1}{n\beta}}f'(ny)\,\mathrm{d}y\\
&amp;=\frac{x'\left(\xi_n\right)}{n}\left[f\left(n\beta-\frac{1}{\beta}\right)-f\left(n\alpha-\frac{1}{\alpha}\right)\right]
\end{align*}</span> <span class="exam-errata">（勘误：第一行两处积分下限漏写减号，应为 <span class="tex-math">\alpha-\frac{1}{n\alpha}</span>）</span> 因此 <span class="tex-math tex-display">\left|\int_a^\beta f'\left(nx-\frac{1}{x}\right)\,\mathrm{d}x\right|\leq\frac{\left|x'\left(\xi_n\right)\right|}{n}\left[\left|f\left(n\beta-\frac{1}{\beta}\right)\right|+\left|f\left(n\alpha-\frac{1}{\alpha}\right)\right|\right]\leq\frac{2\left|x'\left(\xi_n\right)\right|}{n}.</span> <span class="exam-errata">（勘误：上式积分下限 <span class="tex-math">a</span> 应为 <span class="tex-math">\alpha</span>）</span></p>
<p>注意到 <span class="tex-math">0&lt;x'\left(\xi_n\right)=\dfrac{1}{1+\dfrac{1}{n\xi_n^2}}&lt;1</span>，则 <span class="tex-math tex-display">\left|\int_\alpha^\beta f'\left(nx-\frac{1}{x}\right)\,\mathrm{d}x\right|\leq\frac{2}{n},\ \text{即}\ \lim_{n\to\infty}\int_\alpha^\beta f'\left(nx-\frac{1}{x}\right)\,\mathrm{d}x=0</span></p>
</div>

## 四、（满分 12 分）

<div class="exam-body" v-pre>
<p>计算三重积分 <span class="tex-math">\displaystyle\iiint\limits_{\Omega}\frac{\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z}{\left(1+x^2+y^2+z^2\right)^2}</span>，其中， <span class="tex-math tex-display">\Omega:0\leq x\leq1,0\leq y\leq1,0\leq z\leq1</span></p>
<p><strong>【解答】</strong> 采用“先二后一”法，并利用对称性，得 <span class="tex-math tex-display">I=2\int_0^1\,\mathrm{d}z\iint\limits_D\frac{\,\mathrm{d}x\,\mathrm{d}y}{\left(1+x^2+y^2+z^2\right)^2},\ \text{其中 }D:0\leq x\leq1,0\leq y\leq x</span> 交换积分次序，得 <span class="tex-math tex-display">\begin{align*}
I&amp;=\int_0^{\frac{\pi}{4}}\,\mathrm{d}\theta\int_0^1\left(\frac{1}{1+z^2}-\frac{1}{1+\sec^2\theta+z^2}\right)\,\mathrm{d}z\\
&amp;=\frac{\pi^2}{16}-\int_0^{\frac{\pi}{4}}\,\mathrm{d}\theta\int_0^1\frac{1}{1+\sec^2\theta+z^2}\,\mathrm{d}z
\end{align*}</span> 作变量代换：<span class="tex-math">z=\tan t</span>，并利用对称性，得 <span class="tex-math tex-display">\begin{align*}
\int_0^{\frac{\pi}{4}}\,\mathrm{d}\theta\int_0^1\frac{1}{1+\sec^2\theta+z^2}\,\mathrm{d}z&amp;=\int_0^{\frac{\pi}{4}}\,\mathrm{d}\theta\int_0^{\frac{\pi}{4}}\frac{\sec^2t}{\sec^2\theta+\sec^2t}\,\mathrm{d}t\\
&amp;=\int_0^{\frac{\pi}{4}}\,\mathrm{d}\theta\int_0^{\frac{\pi}{4}}\frac{\sec^2\theta}{\sec^2\theta+\sec^2t}\,\mathrm{d}t=\frac{1}{2}\int_0^{\frac{\pi}{4}}\,\mathrm{d}\theta\int_0^{\frac{\pi}{4}}\frac{\sec^2\theta+\sec^2t}{\sec^2\theta+\sec^2t}\,\mathrm{d}t\\
&amp;=\frac{1}{2}\times\frac{\pi^2}{16}=\frac{\pi^2}{32}
\end{align*}</span> 所以，<span class="tex-math">I=\dfrac{\pi^2}{16}-\dfrac{1}{2}\,\dfrac{\pi^2}{16}=\dfrac{\pi^2}{32}</span>.</p>
</div>

## 五、（满分 12 分）

<div class="exam-body" v-pre>
<p>求级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{1}{3}\cdot\frac{2}{5}\cdot\frac{3}{7}\cdots\frac{n}{2n+1}\cdot\frac{1}{n+1}</span> 之和.</p>
<p><strong>【解答】</strong> 级数通项 <span class="tex-math">a_n=\dfrac{1}{3}\cdot\dfrac{2}{5}\cdot\dfrac{3}{7}\cdots\cdot\dfrac{n}{2n+1}\cdot\dfrac{1}{n+1}=\dfrac{2(2n)!!}{(2n+1)!(n+1)}\left(\dfrac{1}{\sqrt{2}}\right)^{2n+2}</span><span class="exam-errata">（勘误：分母中 <span class="tex-math">(2n+1)!</span> 应为 <span class="tex-math">(2n+1)!!</span>）</span>，令 <span class="tex-math tex-display">f(x)=\sum_{n=0}^{\infty}\frac{(2n)!!}{(2n+1)!!(n+1)}x^{2n+2},</span> 则收敛区间为 <span class="tex-math">(-1,1)</span>，则 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}a_n=2\left[f\left(\frac{1}{\sqrt{2}}\right)-\frac{1}{2}\right]</span>，由逐项可导性质，得 <span class="tex-math tex-display">f'(x)=2\sum_{n=0}^{\infty}\frac{(2n)!!}{(2n+1)!!}x^{2n+1}=2g(x),</span> 其中 <span class="tex-math">g(x)=\displaystyle\sum_{n=0}^{\infty}\frac{(2n)!!}{(2n+1)!!}x^{2n+1}</span>，因为 <span class="tex-math tex-display">\begin{align*}
g'(x)&amp;=1+\sum_{n=1}^{\infty}\frac{(2n)!!}{(2n-1)!!}x^{2n}=1+x\sum_{n=1}^{\infty}\frac{(2n-2)!!}{(2n-1)!!}2nx^{2n-1}\\
&amp;=1+x\frac{\mathrm{d}}{\mathrm{d}x}\left(\sum_{n=1}^{\infty}\frac{(2n-2)!!}{(2n-1)!!}x^{2n}\right)=1+x\frac{\mathrm{d}}{\mathrm{d}x}[xg(x)]
\end{align*}</span> 所以 <span class="tex-math">g(x)</span> 满足 <span class="tex-math">g(0)=0</span>，<span class="tex-math">g'(x)-\dfrac{x}{1-x^2}g(x)=\dfrac{1}{1-x^2}</span>. 解这个一阶线性方程，得 <span class="tex-math tex-display">g(x)=e^{\int\frac{x}{1-x^2}\,\mathrm{d}x}\left(\int\frac{1}{1-x^2}e^{-\int\frac{x}{1-x^2}\,\mathrm{d}x}\,\mathrm{d}x+C\right)=\frac{\arcsin x}{\sqrt{1-x^2}}+\frac{C}{\sqrt{1-x^2}}</span> 由 <span class="tex-math">g(0)=0</span> 得 <span class="tex-math">C=0</span>，故 <span class="tex-math">g(x)=\dfrac{\arcsin x}{\sqrt{1-x^2}}</span>，所以 <span class="tex-math tex-display">f(x)=(\arcsin x)^2,\quad f\left(\frac{1}{\sqrt{2}}\right)=\frac{\pi^2}{16}</span> 且 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}a_n=2\left(\frac{\pi^2}{16}-\frac{1}{2}\right)=\frac{\pi^2-8}{8}</span>.</p>
</div>

## 六、（满分 11 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A</span> 是 <span class="tex-math">n</span> 阶幂零矩阵，即满足 <span class="tex-math">A^2=O</span>. 证明：若 <span class="tex-math">A</span> 的秩为 <span class="tex-math">r</span>，且 <span class="tex-math">1\leq r&lt;\dfrac{n}{2}</span>，则存在 <span class="tex-math">n</span> 阶可逆矩阵 <span class="tex-math">P</span>，使得 <span class="tex-math">P^{-1}AP=\begin{pmatrix}O &amp; I_r &amp; O\\ O &amp; O &amp; O\end{pmatrix}</span>，其中 <span class="tex-math">I_r</span> 为 <span class="tex-math">r</span> 阶单位矩阵。</p>
<p><strong>【解答】</strong> 存在 <span class="tex-math">n</span> 阶可逆矩阵 <span class="tex-math">H,Q</span>，使得 <span class="tex-math">A=H\begin{pmatrix}I_r &amp; O\\ O &amp; O\end{pmatrix}Q</span>，因为 <span class="tex-math">A^2=O</span>，所以 <span class="tex-math tex-display">A^2=H\begin{pmatrix}I_r &amp; O\\ O &amp; O\end{pmatrix}QH\begin{pmatrix}I_r &amp; O\\ O &amp; O\end{pmatrix}Q=O</span> 对 <span class="tex-math">QH</span> 作相应分块为 <span class="tex-math">QH=\begin{pmatrix}R_{11} &amp; R_{12}\\ R_{21} &amp; R_{22}\end{pmatrix}</span>，则有 <span class="tex-math tex-display">\begin{pmatrix}I_r &amp; O\\ O &amp; O\end{pmatrix}QH\begin{pmatrix}I_r &amp; O\\ O &amp; O\end{pmatrix}=\begin{pmatrix}I_r &amp; O\\ O &amp; O\end{pmatrix}\begin{pmatrix}R_{11} &amp; R_{12}\\ R_{21} &amp; R_{22}\end{pmatrix}\begin{pmatrix}I_r &amp; O\\ O &amp; O\end{pmatrix}=\begin{pmatrix}R_{11} &amp; O\\ O &amp; O\end{pmatrix}=O</span> 因此，<span class="tex-math">R_{11}=O</span>. 而 <span class="tex-math">Q=\begin{pmatrix}O &amp; R_{12}\\ R_{21} &amp; R_{22}\end{pmatrix}H^{-1}</span>，所以 <span class="tex-math tex-display">A=H\begin{pmatrix}I_r &amp; O\\ O &amp; O\end{pmatrix}Q=H\begin{pmatrix}I_r &amp; O\\ O &amp; O\end{pmatrix}\begin{pmatrix}O &amp; R_{12}\\ R_{21} &amp; R_{22}\end{pmatrix}H^{-1}=H\begin{pmatrix}O &amp; R_{12}\\ O &amp; O\end{pmatrix}H^{-1}</span> 显然，<span class="tex-math">r(A)=r\left(R_{12}\right)=r</span>，所以 <span class="tex-math">R_{12}</span> 为行满秩矩阵.</p>
<p>因为 <span class="tex-math">r&lt;\dfrac{n}{2}</span>，所以存在可逆矩阵 <span class="tex-math">S_1,S_2</span>，使得 <span class="tex-math">S_1R_{12}S_2=\left(I_r,O\right)</span>，令 <span class="tex-math">P=H\begin{pmatrix}S_1^{-1} &amp; O\\ O &amp; S_2\end{pmatrix}</span>，则有 <span class="tex-math tex-display">P^{-1}AP=\begin{pmatrix}S_1 &amp; O\\ O &amp; S_2^{-1}\end{pmatrix}H^{-1}AH\begin{pmatrix}S_1^{-1} &amp; O\\ O &amp; S_2\end{pmatrix}=\begin{pmatrix}O &amp; I_r &amp; O\\ O &amp; O &amp; O\end{pmatrix}</span></p>
</div>

## 七、（满分 11 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\left\{u_n\right\}_{n=1}^{\infty}</span> 为单调递减的正实数列，<span class="tex-math">\displaystyle\lim_{n\to\infty}u_n=0</span>，<span class="tex-math">\left\{a_n\right\}_{n=1}^{\infty}</span>，为一实数列，级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}a_nu_n</span> 收敛，证明：<span class="tex-math">\displaystyle\lim_{n\to\infty}\left(a_1+a_2+\ldots+a_n\right)u_n=0</span></p>
<p><strong>【解答】</strong> <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}a_nu_n</span> 收敛，所以对任意给定 <span class="tex-math">\varepsilon&gt;0</span>，存在自然数 <span class="tex-math">N_1</span>，使得当 <span class="tex-math">n&gt;N_1</span> 时，有 <span class="tex-math tex-display">-\frac{\varepsilon}{2}&lt;\sum_{k=N_1}^{n}a_ku_k&lt;\frac{\varepsilon}{2}.</span> 因为 <span class="tex-math">\left\{u_n\right\}_{n=1}^{\infty}</span> 单调递减的正数列，所以 <span class="tex-math">0&lt;\dfrac{1}{u_{N_1}}\leq\dfrac{1}{u_{N_1+1}}\leq\cdots\leq\dfrac{1}{u_n}</span>. 注意到当 <span class="tex-math">m&lt;n</span> 时，有 <span class="tex-math tex-display">\sum_{k=m}^{n}\left(A_k-A_{k-1}\right)b_k=A_nb_n-A_{m-1}b_m+\sum_{k=m}^{n-1}\left(b_k-b_{k+1}\right)A_k</span> 令 <span class="tex-math">A_0=0</span>，<span class="tex-math">A_k=\displaystyle\sum_{i=1}^{k}a_i\quad(k=1,2,\cdots,n)</span>，得到 <span class="tex-math tex-display">\sum_{k=1}^{n}a_kb_k=A_nb_n+\sum_{k=1}^{n-1}\left(b_k-b_{k+1}\right)A_k</span> 下面证明：对于任意自然数 <span class="tex-math">n</span>，如果 <span class="tex-math">\left\{a_n\right\},\left\{b_n\right\}</span> 满足 <span class="tex-math tex-display">b_1\geq b_2\geq\cdots\geq b_n\geq0,\ m\leq a_1+a_2+\cdots+a_n\leq M</span> 则有 <span class="tex-math">b_1m\leq\displaystyle\sum_{k=1}^{n}a_kb_k=b_1M</span><span class="exam-errata">（勘误：此处 <span class="tex-math">=</span> 应为 <span class="tex-math">\leq</span>）</span>.</p>
<p>事实上，<span class="tex-math">m\leq A_k\leq M</span>，<span class="tex-math">b_k-b_{k+1}\geq0</span>，即得到 <span class="tex-math tex-display">mb_1=mb_n+\sum_{k=1}^{n-1}\left(b_k-b_{k+1}\right)m\leq\sum_{k=1}^{n}a_kb_k\leq Mb_n+\sum_{k=1}^{n-1}\left(b_k-b_{k+1}\right)M=Mb_1</span> 令 <span class="tex-math">b_1=\dfrac{1}{u_n},b_2=\dfrac{1}{u_{n-1}},\cdots</span> 可以得到 <span class="tex-math tex-display">-\frac{\varepsilon}{2}u_n^{-1}&lt;\sum_{k=N_1}^{n}a_k&lt;\frac{\varepsilon}{2}u_n^{-1},</span> 即 <span class="tex-math">\left|\displaystyle\sum_{k=N_1}^{n}a_ku_n\right|&lt;\dfrac{\varepsilon}{2}</span>. 又由 <span class="tex-math">\displaystyle\lim_{n\to\infty}u_n=0</span> 知，存在自然数 <span class="tex-math">N_2</span>，使得 <span class="tex-math">n&gt;N_2</span>， <span class="tex-math tex-display">\left|\left(a_1+a_2+\cdots+a_{N_1-1}\right)u_n\right|&lt;\frac{\varepsilon}{2}</span> 取 <span class="tex-math">N=\max\left\{N_1,N_2\right\}</span>，则当 <span class="tex-math">n&gt;N</span> 时，有 <span class="tex-math tex-display">\left|\left(a_1+a_2+\cdots+a_n\right)u_n\right|&lt;\frac{\varepsilon}{2}+\frac{\varepsilon}{2}=\varepsilon</span> 因此 <span class="tex-math">\displaystyle\lim_{n\to\infty}\left(a_1+a_2+\ldots+a_n\right)u_n=0</span>.</p>
</div>
