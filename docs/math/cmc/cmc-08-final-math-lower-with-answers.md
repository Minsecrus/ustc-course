---
title: "第 8 届全国大学生数学竞赛决赛（数学类低年级组）试卷及参考解答"
---

# 第 8 届全国大学生数学竞赛决赛（数学类低年级组）试卷及参考解答

<div class="exam-links">

[试题](/math/cmc/cmc-08-final-math-lower) / [答案](/math/cmc/cmc-08-final-math-lower-answers) / **试题+答案** · [下载 PDF（103 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-08-final-math-lower-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-08-final-math-lower/cmc-08-final-math-lower.tex)

</div>

## 一、填空题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">x^4+3x^2+2x+1=0</span> 的 4 个根为 <span class="tex-math">\alpha_1,\alpha_2,\alpha_3,\alpha_4</span>，则 <span class="tex-math tex-display">\begin{vmatrix}
\alpha_1 &amp; \alpha_2 &amp; \alpha_3 &amp; \alpha_4\\
\alpha_2 &amp; \alpha_3 &amp; \alpha_4 &amp; \alpha_1\\
\alpha_3 &amp; \alpha_4 &amp; \alpha_1 &amp; \alpha_2\\
\alpha_4 &amp; \alpha_1 &amp; \alpha_2 &amp; \alpha_3
\end{vmatrix}=\underline{\hspace{2cm}}.</span></p>
<p><strong>【解答】</strong> <span class="tex-math">0</span>.</p>
<p>因为该多项式无 3 次项，故 4 个根之和为 0. 行列式的每一列加到第一列即可得到行列式的值为 0.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">a</span> 为实数，关于 <span class="tex-math">x</span> 的方程 <span class="tex-math">3x^4-8x^3-30x^2+72x+a=0</span> 有虚根的充分必要条件是 <span class="tex-math">a</span> 满足<span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">a&gt;27</span> 或 <span class="tex-math">a&lt;-37</span>.</p>
<p>记 <span class="tex-math">f(x)=3x^4-8x^3-30x^2+72x+a</span>，则 <span class="tex-math tex-display">\begin{align*}
f'(x)&amp;=12x^3-24x^2-60x+72=12\left(x^3-2x^2-5x+6\right)\\
&amp;=12(x-1)(x-3)(x+2)
\end{align*}</span> <span class="tex-math">f(x)</span> 在 <span class="tex-math">-2</span> 和 <span class="tex-math">3</span> 取得极小值 <span class="tex-math">-152+a</span> 和 <span class="tex-math">-27+a</span>. <span class="tex-math">f(x)</span> 在 <span class="tex-math">1</span> 取得极大值 <span class="tex-math">37+a</span>. 因此，当且仅当 <span class="tex-math">a&gt;27</span> 或 <span class="tex-math">a&lt;-37</span> 时方程有虚根.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>计算曲面积分 <span class="tex-math">I=\displaystyle\iint\limits_S\frac{ax\,\mathrm{d}y\,\mathrm{d}z+(z+a)^2\,\mathrm{d}x\,\mathrm{d}y}{\sqrt{x^2+y^2+z^2}}</span>（<span class="tex-math">a&gt;0</span> 为常数），其中 <span class="tex-math">S: z=-\sqrt{a^2-x^2-y^2}</span>，取上侧，则 <span class="tex-math">I=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">-\dfrac\pi2a^3</span>.</p>
<p>令曲面 <span class="tex-math">S_1:\begin{cases}x^2+y^2\leq a^2\\ z=0\end{cases}</span> 取下侧，则 <span class="tex-math">S_1\cup S</span> 为闭下半球面的内侧. 设其内部区域为 <span class="tex-math">\Omega</span>，令 <span class="tex-math">D</span> 为 <span class="tex-math">xOy</span> 平面上的圆域 <span class="tex-math">x^2+y^2\leq a^2</span>，则利用高斯公式，得 <span class="tex-math tex-display">\begin{align*}
I&amp;=\frac1a\left\{\iint\limits_{S\cup S_1}-\iint\limits_{S_1}\left[ax\,\mathrm{d}y\,\mathrm{d}z+(z+a)^2\,\mathrm{d}x\,\mathrm{d}y\right]\right\}\\
&amp;=\frac1a\left\{-\iiint\limits_{\Omega}(3a+2z)\,\mathrm{d}V+\iint\limits_{D}a^2\,\mathrm{d}x\,\mathrm{d}y\right\}\\
&amp;=\frac1a\left\{-2\pi a^4-2\iiint\limits_{\Omega}z\,\mathrm{d}V+\pi a^4\right\}\\
&amp;=-\pi a^3-\frac2a\int_0^{2\pi}\mathrm{d}\theta\int_0^ar\,\mathrm{d}r\int_{-\sqrt{a^2-r^2}}^{0}z\,\mathrm{d}z=-\frac\pi2a^3.
\end{align*}</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>记两个特征值为 1，2 的 2 阶实对称矩阵的全体为 <span class="tex-math">\Gamma</span>. <span class="tex-math">\forall A\in\Gamma</span>，<span class="tex-math">a_{12}</span><span class="exam-errata">（勘误：原文作 <span class="tex-math">a_{12}</span>，应为 <span class="tex-math">a_{21}</span>）</span>表示 <span class="tex-math">A</span> 的 <span class="tex-math">(2,1)</span> 位置元素，则集合 <span class="tex-math">\bigcup\limits_{A\in\Gamma}\{a_{21}\}</span> 的最小元等于<span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">-\dfrac12</span>.</p>
<p><span class="tex-math">A=Q\begin{pmatrix}1&amp;0\\0&amp;2\end{pmatrix}Q^T</span>，<span class="tex-math">Q</span> 可以表示为 <span class="tex-math">\begin{pmatrix}\cos t&amp;-\sin t\\ \sin t&amp;\cos t\end{pmatrix}</span> 或 <span class="tex-math">\begin{pmatrix}\cos t&amp;\sin t\\ \sin t&amp;-\cos t\end{pmatrix}</span>，所以 <span class="tex-math">a_{21}=-\sin t\cos t</span>，立即得到结果.</p>
</dd>
</dl>
</div>

## 第二题

<div class="exam-body" v-pre>
<p>在空间直角坐标系中设旋转抛物面 <span class="tex-math">\Gamma</span> 的方程为 <span class="tex-math">z=\dfrac12\left(x^2+y^2\right)</span>. 设 <span class="tex-math">P</span> 为空间中的平面，它交抛物面 <span class="tex-math">\Gamma</span> 于交线 <span class="tex-math">C</span>. 问：<span class="tex-math">C</span> 是何种类型的曲线？证明你的结论.</p>
<p><strong>【解答】</strong> 交线为抛物线或椭圆.</p>
<p>(1) 如果平面 <span class="tex-math">P</span> 平行于 <span class="tex-math">z</span>-轴，则相交曲线 <span class="tex-math">C=\Gamma\cap P</span> 可以经过以 <span class="tex-math">z</span>-为旋转轴的旋转，使得 <span class="tex-math">P</span> 平行于 <span class="tex-math">yz</span>-平面，<span class="tex-math">C</span> 的形式不变. 所以可不妨设 <span class="tex-math">P</span> 的方程为 <span class="tex-math">x=c</span>，交线 <span class="tex-math">C</span> 的方程为 <span class="tex-math tex-display">z=\frac12\left(c^2+y^2\right).</span> 将 <span class="tex-math">C</span> 投影到 <span class="tex-math">yz</span>-平面上，得到抛物线 <span class="tex-math">z-\dfrac{c^2}{2}=\dfrac12y^2</span>. 由于平面 <span class="tex-math">P</span> 平行于 <span class="tex-math">yz</span>-平面，故交线为抛物线.</p>
<p>(2) 如果平面 <span class="tex-math">P</span> 不平行于 <span class="tex-math">z</span>-轴，设 <span class="tex-math">P</span> 的方程为 <span class="tex-math">z=ax+by+c</span>. 代入 <span class="tex-math">\Gamma</span> 的方程 <span class="tex-math">z=\dfrac12\left(c^2+y^2\right)</span><span class="exam-errata">（勘误：原文作 <span class="tex-math">c^2</span>，应为 <span class="tex-math">x^2</span>）</span>，得 <span class="tex-math tex-display">(x-a)^2+(y-b)^2=a^2+b^2+2c:=R^2</span> 将 <span class="tex-math">C=\Gamma\cap P</span> 垂直投影到 <span class="tex-math">xy</span>-平面，得到圆周 <span class="tex-math tex-display">(x-a)^2+(y-b)^2=R^2</span> 令 <span class="tex-math">Q</span> 是以这个圆为底的圆柱，则 <span class="tex-math">C</span> 也是圆柱 <span class="tex-math">Q</span> 与平面 <span class="tex-math">P</span> 的交线. 在圆柱 <span class="tex-math">Q</span> 中从上或从下放置半径为 <span class="tex-math">R</span> 的球体，它与平面 <span class="tex-math">P</span> 相切于 <span class="tex-math">F_1,F_2</span>，与圆柱 <span class="tex-math">Q</span> 相交于圆 <span class="tex-math">D_1,D_2</span>. 对 <span class="tex-math">C=Q\cap P</span> 上的任意一点 <span class="tex-math">A</span>，过 <span class="tex-math">A</span> 点的圆柱母线交圆 <span class="tex-math">D_1</span> 于 <span class="tex-math">B_1</span>，交圆 <span class="tex-math">D_2</span> 于 <span class="tex-math">B_2</span>，则线段 <span class="tex-math">B_1B_2</span> 为定长. 这时，由于球的切线长相等，得到 <span class="tex-math">|AF_1|+|AF_2|=|AB_1|+|AB_2|=|B_1B_2|</span> 为常数，故曲线 <span class="tex-math">C</span> 为椭圆.</p>
</div>

## 第三题

<div class="exam-body" v-pre>
<p>证明题：设 <span class="tex-math">n</span> 阶方阵 <span class="tex-math">A,B</span> 满足：秩 <span class="tex-math">(ABA)=</span> 秩 <span class="tex-math">(B)</span>. 证明：<span class="tex-math">AB</span> 与 <span class="tex-math">BA</span> 相似.</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">A=P\begin{pmatrix}I_r&amp;O\\O&amp;O\end{pmatrix}Q</span>，<span class="tex-math">B=Q^{-1}\begin{pmatrix}B_1&amp;B_2\\B_3&amp;B_4\end{pmatrix}P^{-1}</span>. 其中 <span class="tex-math">P</span>，<span class="tex-math">Q</span> 为可逆方阵，<span class="tex-math">B_1</span> 为 <span class="tex-math">r</span> 阶方阵，则有 <span class="tex-math tex-display">AB=P\begin{pmatrix}B_1&amp;B_2\\O&amp;O\end{pmatrix}P^{-1},\quad BA=Q^{-1}\begin{pmatrix}B_1&amp;O\\B_3&amp;O\end{pmatrix}Q,\quad ABA=P\begin{pmatrix}B_1&amp;O\\O&amp;O\end{pmatrix}Q</span> 由 <span class="tex-math">\operatorname{rank}ABA=\operatorname{rank}B_1=\operatorname{rank}B</span> 可得，存在矩阵 <span class="tex-math">X,Y</span> 使得 <span class="tex-math">B_2=B_1X</span>，<span class="tex-math">B_3=YB_1</span>，从而有 <span class="tex-math tex-display">\begin{gather*}
AB=P\begin{pmatrix}I&amp;-X\\O&amp;I\end{pmatrix}\begin{pmatrix}B_1&amp;O\\O&amp;O\end{pmatrix}\begin{pmatrix}I&amp;X\\O&amp;I\end{pmatrix}P^{-1}\\
BA=Q^{-1}\begin{pmatrix}I&amp;O\\Y&amp;I\end{pmatrix}\begin{pmatrix}B_1&amp;O\\O&amp;O\end{pmatrix}\begin{pmatrix}I&amp;O\\-Y&amp;I\end{pmatrix}Q
\end{gather*}</span> 因此，<span class="tex-math">AB</span> 与 <span class="tex-math">BA</span> 相似.</p>
</div>

## 第四题

<div class="exam-body" v-pre>
<p>对 <span class="tex-math">R</span> 上无穷次可微的（复值）函数 <span class="tex-math">\varphi(x)</span>，称 <span class="tex-math">\varphi\in\mathscr{S}</span>，如果 <span class="tex-math">\forall m,k\geq0</span> 成立 <span class="tex-math tex-display">\sup_{x\in R}\left|x^m\varphi^{(k)}(x)\right|&lt;+\infty.</span> 若 <span class="tex-math">f\in\mathscr{S}</span>，可定义 <span class="tex-math">\hat f(x)=\displaystyle\int_Rf(y)\mathrm{e}^{-2\pi ixy}\,\mathrm{d}y\ (\forall x\in R)</span>. 证明：<span class="tex-math">\hat f\in\mathscr{S}</span>，且 <span class="tex-math">f(x)=\displaystyle\int_R\hat f(y)\mathrm{e}^{2\pi ixy}\,\mathrm{d}y\ (\forall x\in R)</span>.</p>
<p><strong>【解答】</strong> 由于 <span class="tex-math">f\in\mathscr{S}</span>，因此存在 <span class="tex-math">M_1&gt;0</span> 使得 <span class="tex-math tex-display">\left|2\pi ixf(x)\right|\leq\frac{M_1}{x^2+1},\ \forall x\in R\tag{1}</span> 这样 <span class="tex-math">\displaystyle\int_R(-2\pi iy)f(y)\mathrm{e}^{-2\pi ixy}\,\mathrm{d}y</span> 关于 <span class="tex-math">x\in R</span> 一致收敛，从而可得 <span class="tex-math tex-display">\frac{\mathrm{d}\hat f(x)}{\mathrm{d}x}=\int_R-2\pi iyf(y)\mathrm{e}^{-2\pi ixy}\,\mathrm{d}y.\tag{2}</span> 同理可得 <span class="tex-math tex-display">\frac{\mathrm{d}^n\hat f(x)}{\mathrm{d}x^n}=\int_R(-2\pi iy)^nf(y)\mathrm{e}^{-2\pi ixy}\,\mathrm{d}y.\tag{3}</span> 利用分部积分法可得 <span class="tex-math tex-display">\left(f^{(n)}\right)^{\wedge}(x)=(2\pi ix)^n\hat f(x),\ \forall n\geq0\tag{4}</span> 结合 (3)(4) 并利用 <span class="tex-math">f\in\mathscr{S}</span>，可得对任何 <span class="tex-math">m,k\geq0</span>，有 <span class="tex-math tex-display">x^m\frac{\mathrm{d}^k\hat f(x)}{\mathrm{d}x^k}=\frac{1}{(2\pi i)^m}\int_R\frac{\mathrm{d}^m\left((-2\pi iy)^kf(y)\right)}{\mathrm{d}y^m}\mathrm{e}^{-2\pi ixy}\,\mathrm{d}y</span> 在 <span class="tex-math">R</span> 上有界. 从而 <span class="tex-math">\hat f\in\mathscr{S}</span>. 于是 <span class="tex-math">\displaystyle\int_{-\infty}^{+\infty}\hat f(y)\mathrm{e}^{2\pi ixy}\,\mathrm{d}y</span> 收敛， <span class="tex-math tex-display">\begin{align*}
\int_{-A}^{A}\hat f(y)\mathrm{e}^{2\pi ixy}\,\mathrm{d}y&amp;=\int_{-A}^{A}\mathrm{d}y\int_{-\infty}^{+\infty}f(t)\mathrm{e}^{2\pi i(x-t)y}\,\mathrm{d}t\\
&amp;=\int_{-A}^{A}\mathrm{d}y\int_{-\infty}^{+\infty}f(x-t)\mathrm{e}^{2\pi ity}\,\mathrm{d}t\\
&amp;=\int_{-\infty}^{+\infty}\mathrm{d}t\int_{-A}^{A}f(x-t)\mathrm{e}^{2\pi ity}\,\mathrm{d}t=\int_{-\infty}^{+\infty}f(x-t)\frac{\sin(2\pi At)}{\pi t}\,\mathrm{d}t\\
&amp;=\int_{-\infty}^{+\infty}\frac{f(x-t)-f(x)}{\pi t}\sin(2\pi At)\,\mathrm{d}t+f(x)\tag{5}
\end{align*}</span> 由于 <span class="tex-math">f\in\mathscr{S}</span> 易得积分 <span class="tex-math">\displaystyle\int_{-\infty}^{+\infty}\left|\frac{f(x-t)-f(x)}{\pi t}\right|\,\mathrm{d}t</span> 收敛，从而由黎曼引理可得 <span class="tex-math tex-display">\lim_{A\to+\infty}\int_{-\infty}^{+\infty}\frac{f(x-t)-f(x)}{\pi t}\sin(2\pi At)\,\mathrm{d}t=0.\tag{6}</span> 组合 (5)(6) 即得结论成立.</p>
</div>

## 第五题

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">n&gt;1</span> 为正整数，令 <span class="tex-math">S_n=\left(\dfrac1n\right)^n+\left(\dfrac2n\right)^n+\cdots+\left(\dfrac{n-1}{n}\right)^n</span>.</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>证明：数列 <span class="tex-math">S_n</span> 单调增加且有界，从而极限 <span class="tex-math">\lim\limits_{n\to\infty}S_n</span> 存在；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求极限 <span class="tex-math">\lim\limits_{n\to\infty}S_n</span>.</p>
</dd>
</dl>
<p><strong>【解答】</strong> 1. 先证 <span class="tex-math tex-display">\left(\frac kn\right)^n&lt;\left(\frac{k+1}{n+1}\right)^{n+1},\ k=1,2,\cdots,n-1.</span> 由均值不等式，有 <span class="tex-math">k+1&lt;\dfrac kn+\cdots+\dfrac kn+1&gt;(n+1)\sqrt[n+1]{\left(\dfrac kn\right)^n}</span><span class="exam-errata">（勘误：首处 <span class="tex-math">&lt;</span> 应为 <span class="tex-math">=</span>）</span>，因此，有 <span class="tex-math tex-display">\left(\frac kn\right)^n&lt;\left(\frac{k+1}{n+1}\right)^{n+1},\ k=1,2,\cdots,n-1.</span> 于是 <span class="tex-math tex-display">\begin{align*}
S_{n+1}&amp;=\left(\frac{1}{n+1}\right)^{n+1}+\left(\frac{2}{n+1}\right)^{n+1}+\cdots+\left(\frac{n}{n+1}\right)^{n+1}\\
&amp;&gt;\left(\frac{1}{n+1}\right)^{n+1}+\left(\frac1n\right)^n+\cdots+\left(\frac{n-1}{n}\right)^n&gt;S_n
\end{align*}</span> 即 <span class="tex-math">S_n</span> 单调递增. 另一方面，<span class="tex-math">\dfrac{S_n}{n}&lt;\displaystyle\int_0^1x^n\,\mathrm{d}x=\frac{1}{n+1}</span>，故有 <span class="tex-math">S_n&lt;\dfrac{n}{n+1}&lt;1</span>，即 <span class="tex-math">S_n</span> 有界. 所以 <span class="tex-math">S_n</span> 单调递增有上界，所以 <span class="tex-math">\lim\limits_{n\to\infty}S_n</span> 存在.</p>
<p>2. 当 <span class="tex-math">x\neq0</span> 时，<span class="tex-math">\mathrm{e}^x&gt;1+x</span>，则 <span class="tex-math">\left(1-\dfrac kn\right)^n&lt;\mathrm{e}^{n\cdot(-k/n)}=\mathrm{e}^{-k}</span>，从而有 <span class="tex-math tex-display">S_n=\sum_{k=1}^{n-1}\left(\frac{n-k}{n}\right)^n&lt;\sum_{k=1}^{n-1}\mathrm{e}^{-k}&lt;\sum_{k=1}^{\infty}\mathrm{e}^{-k}=\frac{1}{\mathrm{e}-1}</span> 因此，<span class="tex-math">\lim\limits_{n\to\infty}S_n=S\leq\dfrac{1}{\mathrm{e}-1}</span>.</p>
<p>另外，对任意正整数 <span class="tex-math">n&gt;m</span>，则 <span class="tex-math">S_n\geq\displaystyle\sum_{k=1}^{m}\left(1-\frac kn\right)^n</span>，令 <span class="tex-math">n\to\infty</span>，则有 <span class="tex-math tex-display">S\geq\lim_{m\to\infty}\sum_{k=1}^{m}\mathrm{e}^{-k}\geq\frac{1}{\mathrm{e}-1}.</span> 所以可得 <span class="tex-math">\lim\limits_{n\to\infty}S_n=S=\dfrac{1}{\mathrm{e}-1}</span>.</p>
</div>

## 第六题

<div class="exam-body" v-pre>
<p>求证：常微分方程 <span class="tex-math">\dfrac{\mathrm{d}y}{\mathrm{d}x}=-y^3+\sin x</span>，<span class="tex-math">x\in[0,2\pi]</span> 有唯一的满足 <span class="tex-math">y(0)=y(2\pi)</span> 的解.</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">y(x,y_0)</span> 为方程满足初值条件 <span class="tex-math">y(0,y_0)=y_0</span> 的解. 由常微分方程解的存在唯一性定理，这样的解局部存在并且唯一. 首先证明：</p>
<p>引理：对任意 <span class="tex-math">r\in R</span> 函数 <span class="tex-math">y(x,r)</span> 在 <span class="tex-math">x\in[0,2\pi]</span> 上有定义，且对任意 <span class="tex-math">r\geq2</span> 有 <span class="tex-math tex-display">y(x,r)\leq r\ \text{和}\ y(x,-r)\geq-r.</span> 引理的证明：反证法. 设存在 <span class="tex-math">x_0\in[0,2\pi]</span>，<span class="tex-math">r\geq2</span> 使得 <span class="tex-math">y(x_0,r)&gt;r</span>，则 <span class="tex-math">x_0&gt;0</span>. 记 <span class="tex-math tex-display">t=\inf\left\{s\in[0,x_0]\mid y(x,r)\geq r,\ \forall x\in[s,x_0]\right\}</span> 则 <span class="tex-math">y(t,r)=r</span>，<span class="tex-math">y_x'(t,r)\geq0</span>.</p>
<p>但 <span class="tex-math">y_x'(t,r)=-y(t,r)^3+\sin t&lt;0</span>，矛盾. 同理可证，对于任意的 <span class="tex-math">x\in[0,2\pi]</span>，<span class="tex-math">r\geq2</span> 有 <span class="tex-math tex-display">y(x,-r)\geq-r.</span> 所以引理成立.</p>
<p>考虑函数 <span class="tex-math">f(r)=y(2\pi,r)</span>，<span class="tex-math">r\in R</span>，则连续函数 <span class="tex-math">f</span> 满足 <span class="tex-math">f([-2,2])\subset[-2,2]</span>，故存在 <span class="tex-math">y_0\in[-2,2]</span>，使得 <span class="tex-math tex-display">f(y_0)=y_0.</span> 对恒等式 <span class="tex-math tex-display">\frac{\mathrm{d}y(x,r)}{\mathrm{d}x}=-y(x,r)^3+\sin x.</span> 两边对 <span class="tex-math">r</span> 求导，得到 <span class="tex-math tex-display">\frac{\mathrm{d}}{\mathrm{d}x}\left(\frac{\partial y(x,r)}{\partial r}\right)=-3y(x,r)^2\frac{\partial y(x,r)}{\partial r},</span> 故有 <span class="tex-math">\dfrac{\partial y(x,r)}{\partial r}=\mathrm{e}^{-3\int_0^xy(s,r)^2\,\mathrm{d}s}</span> 于是有 <span class="tex-math tex-display">f'(r)=\mathrm{e}^{-3\int_0^{2\pi}y(s,r)^2\,\mathrm{d}s}&lt;1.</span> 所以 <span class="tex-math">f</span> 至多只有一个不动点.</p>
<p>唯一性的另一种证明方法：设 <span class="tex-math">y_1(x),y_2(x)</span> 是方程的两个满足边值条件的解. 由存在唯一性定理， <span class="tex-math tex-display">y_1(x)\neq y_2(x),\ \forall x\in[0,2\pi]</span> 不妨设 <span class="tex-math">y_1(x)&gt;y_2(x)</span>，<span class="tex-math">\forall x\in[0,2\pi]</span>.</p>
<p>令 <span class="tex-math">y=y_1-y_2&gt;0</span>，则 <span class="tex-math">y(0)=y(2\pi)</span>， <span class="tex-math tex-display">\dot y=-\left(y_1^2+y_1y_2+y_2^2\right)y&lt;0\Rightarrow y(0)&lt;y(2\pi).</span> <span class="exam-errata">（勘误：由 <span class="tex-math">\dot{y}&lt;0</span> 应得 <span class="tex-math">y(0)&gt;y(2\pi)</span>）</span> 矛盾.</p>
</div>
