---
title: "第 8 届全国大学生数学竞赛决赛（数学类高年级组）试卷及参考解答"
---

# 第 8 届全国大学生数学竞赛决赛（数学类高年级组）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-08-final-math-upper) / [答案](/math/cmc/cmc-08-final-math-upper-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-08-final-math-upper-with-answers.pdf) · [⬇️ 下载 PDF（134 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-08-final-math-upper-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-08-final-math-upper/cmc-08-final-math-upper.tex) · [🗂️ 原合集（第 48-49 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 281-288 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

<div class="exam-body" v-pre>
<div class="center">
<p>（前 4 大题为必答题，从 5–10 大题中任选三题）</p>
</div>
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
<p><strong>【解答】</strong> <span class="tex-math">-\dfrac{\pi}{2}a^3</span>.</p>
<p>令曲面 <span class="tex-math">S_1:\begin{cases}x^2+y^2\leq a^2\\ z=0\end{cases}</span> 取下侧，则 <span class="tex-math">S_1\cup S</span> 为闭下半球面的内侧. 设其内部区域为 <span class="tex-math">\Omega</span>，令 <span class="tex-math">D</span> 为 <span class="tex-math">xOy</span> 平面上的圆域 <span class="tex-math">x^2+y^2\leq a^2</span>，则利用高斯公式，得 <span class="tex-math tex-display">\begin{align*}
I&amp;=\frac1a\left\{\iint\limits_{S\cup S_1}-\iint\limits_{S_1}\left[ax\,\mathrm{d}y\,\mathrm{d}z+(z+a)^2\,\mathrm{d}x\,\mathrm{d}y\right]\right\}\\
&amp;=\frac1a\left\{-\iiint\limits_{\Omega}(3a+2z)\,\mathrm{d}V+\iint\limits_{D}a^2\,\mathrm{d}x\,\mathrm{d}y\right\}\\
&amp;=\frac1a\left\{-2\pi a^4-2\iiint\limits_{\Omega}z\,\mathrm{d}V+\pi a^4\right\}\\
&amp;=-\pi a^3-\frac2a\int_0^{2\pi}\mathrm{d}\theta\int_0^a r\,\mathrm{d}r\int_{-\sqrt{a^2-r^2}}^{0}z\,\mathrm{d}z\\
&amp;=-\frac{\pi}{2}a^3.
\end{align*}</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>记两个特征值为 1，2 的 2 阶实对称矩阵的全体为 <span class="tex-math">\Gamma</span>. <span class="tex-math">\forall A\in\Gamma</span>，<span class="tex-math">a_{12}</span>（原文如此）表示 <span class="tex-math">A</span> 的 <span class="tex-math">(2,1)</span> 位置元素，则集合 <span class="tex-math">\bigcup\limits_{A\in\Gamma}\{a_{21}\}</span> 的最小元等于<span class="blank"></span>.</p>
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
<p>(2) 如果平面 <span class="tex-math">P</span> 不平行于 <span class="tex-math">z</span>-轴，设 <span class="tex-math">P</span> 的方程为 <span class="tex-math">z=ax+by+c</span>. 代入 <span class="tex-math">\Gamma</span> 的方程 <span class="tex-math">z=\dfrac12\left(c^2+y^2\right)</span>（原文如此），得 <span class="tex-math tex-display">(x-a)^2+(y-b)^2=a^2+b^2+2c:=R^2</span> 将 <span class="tex-math">C=\Gamma\cap P</span> 垂直投影到 <span class="tex-math">xy</span>-平面，得到圆周 <span class="tex-math tex-display">(x-a)^2+(y-b)^2=R^2</span> 令 <span class="tex-math">Q</span> 是以这个圆为底的圆柱，则 <span class="tex-math">C</span> 也是圆柱 <span class="tex-math">Q</span> 与平面 <span class="tex-math">P</span> 的交线. 在圆柱 <span class="tex-math">Q</span> 中从上或从下放置半径为 <span class="tex-math">R</span> 的球体，它与平面 <span class="tex-math">P</span> 相切于 <span class="tex-math">F_1,F_2</span>，与圆柱 <span class="tex-math">Q</span> 相交于圆 <span class="tex-math">D_1,D_2</span>. 对 <span class="tex-math">C=Q\cap P</span> 上的任意一点 <span class="tex-math">A</span>，过 <span class="tex-math">A</span> 点的圆柱母线交圆 <span class="tex-math">D_1</span> 于 <span class="tex-math">B_1</span>，交圆 <span class="tex-math">D_2</span> 于 <span class="tex-math">B_2</span>，则线段 <span class="tex-math">B_1B_2</span> 为定长. 这时，由于球的切线长相等，得到 <span class="tex-math">|AF_1|+|AF_2|=|AB_1|+|AB_2|=|B_1B_2|</span> 为常数，故曲线 <span class="tex-math">C</span> 为椭圆.</p>
</div>

## 第三题

<div class="exam-body" v-pre>
<p>证明题：设 <span class="tex-math">n</span> 阶方阵 <span class="tex-math">A,B</span> 满足：秩 <span class="tex-math">(ABA)=</span> 秩 <span class="tex-math">(B)</span>. 证明：<span class="tex-math">AB</span> 与 <span class="tex-math">BA</span> 相似.</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">A=P\begin{pmatrix}I_r&amp;O\\O&amp;O\end{pmatrix}Q</span>，<span class="tex-math">B=Q^{-1}\begin{pmatrix}B_1&amp;B_2\\B_3&amp;B_4\end{pmatrix}P^{-1}</span>，其中 <span class="tex-math">P</span>，<span class="tex-math">Q</span> 为可逆方阵，<span class="tex-math">B_1</span> 为 <span class="tex-math">r</span> 阶方阵，则有 <span class="tex-math tex-display">\begin{gather*}
AB=P\begin{pmatrix}B_1&amp;B_2\\O&amp;O\end{pmatrix}P^{-1},\quad BA=Q^{-1}\begin{pmatrix}B_1&amp;O\\B_3&amp;O\end{pmatrix}Q\\
ABA=P\begin{pmatrix}B_1&amp;O\\O&amp;O\end{pmatrix}Q
\end{gather*}</span> 由 <span class="tex-math">\operatorname{rank}ABA=\operatorname{rank}B_1=\operatorname{rank}B</span> 可得，存在矩阵 <span class="tex-math">X,Y</span> 使得 <span class="tex-math">B_2=B_1X</span>，<span class="tex-math">B_3=YB_1</span>，从而有 <span class="tex-math tex-display">\begin{gather*}
AB=P\begin{pmatrix}I&amp;-X\\O&amp;I\end{pmatrix}\begin{pmatrix}B_1&amp;O\\O&amp;O\end{pmatrix}\begin{pmatrix}I&amp;X\\O&amp;I\end{pmatrix}P^{-1}\\
BA=Q^{-1}\begin{pmatrix}I&amp;O\\Y&amp;I\end{pmatrix}\begin{pmatrix}B_1&amp;O\\O&amp;O\end{pmatrix}\begin{pmatrix}I&amp;O\\-Y&amp;I\end{pmatrix}Q
\end{gather*}</span> 因此，<span class="tex-math">AB</span> 与 <span class="tex-math">BA</span> 相似.</p>
</div>

## 第四题

<div class="exam-body" v-pre>
<p>对 <span class="tex-math">R</span> 上无穷次可微的（复值）函数 <span class="tex-math">\varphi(x)</span>，称 <span class="tex-math">\varphi\in\mathscr{S}</span>，如果 <span class="tex-math">\forall m,k\geq0</span> 成立 <span class="tex-math tex-display">\sup_{x\in R}\left|x^m\varphi^{(k)}(x)\right|&lt;+\infty.</span> 若 <span class="tex-math">f\in\mathscr{S}</span>，可定义 <span class="tex-math">\hat f(x)=\displaystyle\int_Rf(y)\mathrm{e}^{-2\pi ixy}\,\mathrm{d}y\ (\forall x\in R)</span>. 证明：<span class="tex-math">\hat f\in\mathscr{S}</span>，且 <span class="tex-math">f(x)=\displaystyle\int_R\hat f(y)\mathrm{e}^{2\pi ixy}\,\mathrm{d}y\ (\forall x\in R)</span>.</p>
<p><strong>【解答】</strong> 由于 <span class="tex-math">f\in\mathscr{S}</span>，因此存在 <span class="tex-math">M_1&gt;0</span> 使得 <span class="tex-math tex-display">\left|2\pi ixf(x)\right|\leq\frac{M_1}{x^2+1},\ \forall x\in R\tag{1}</span> 这样 <span class="tex-math">\displaystyle\int_R(-2\pi iy)f(y)\mathrm{e}^{-2\pi ixy}\,\mathrm{d}y</span> 关于 <span class="tex-math">x\in R</span> 一致收敛，从而可得 <span class="tex-math tex-display">\frac{\mathrm{d}\hat f(x)}{\mathrm{d}x}=\int_R-2\pi iyf(y)\mathrm{e}^{-2\pi ixy}\,\mathrm{d}y.\tag{2}</span> 同理可得 <span class="tex-math tex-display">\frac{\mathrm{d}^n\hat f(x)}{\mathrm{d}x^n}=\int_R(-2\pi iy)^nf(y)\mathrm{e}^{-2\pi ixy}\,\mathrm{d}y.\tag{3}</span> 利用分部积分法可得 <span class="tex-math tex-display">\left(f^{(n)}\right)^{\wedge}(x)=(2\pi ix)^n\hat f(x),\ \forall n\geq0\tag{4}</span> 结合 (3)(4) 并利用 <span class="tex-math">f\in\mathscr{S}</span>，可得对任何 <span class="tex-math">m,k\geq0</span>，有 <span class="tex-math tex-display">x^m\frac{\mathrm{d}^k\hat f(x)}{\mathrm{d}x^k}=\frac{1}{(2\pi i)^m}\int_R\frac{\mathrm{d}^m\left((-2\pi iy)^kf(y)\right)}{\mathrm{d}y^m}\mathrm{e}^{-2\pi ixy}\,\mathrm{d}y</span> 在 <span class="tex-math">R</span> 上有界. 从而 <span class="tex-math">\hat f\in\mathscr{S}</span>. 于是 <span class="tex-math">\displaystyle\int_{-\infty}^{+\infty}\hat f(y)\mathrm{e}^{2\pi ixy}\,\mathrm{d}y</span> 收敛， <span class="tex-math tex-display">\begin{align*}
\int_{-A}^{A}\hat f(y)\mathrm{e}^{2\pi ixy}\,\mathrm{d}y&amp;=\int_{-A}^{A}\mathrm{d}y\int_{-\infty}^{+\infty}f(t)\mathrm{e}^{2\pi i(x-t)y}\,\mathrm{d}t\\
&amp;=\int_{-A}^{A}\mathrm{d}y\int_{-\infty}^{+\infty}f(x-t)\mathrm{e}^{2\pi ity}\,\mathrm{d}t=\int_{-\infty}^{+\infty}\mathrm{d}t\int_{-A}^{A}f(x-t)\mathrm{e}^{2\pi ity}\,\mathrm{d}t\\
&amp;=\int_{-\infty}^{+\infty}f(x-t)\frac{\sin(2\pi At)}{\pi t}\,\mathrm{d}t=\int_{-\infty}^{+\infty}\frac{f(x-t)-f(x)}{\pi t}\sin(2\pi At)\,\mathrm{d}t+f(x)\tag{5}
\end{align*}</span> 由于 <span class="tex-math">f\in\mathscr{S}</span> 易得积分 <span class="tex-math">\displaystyle\int_{-\infty}^{+\infty}\left|\frac{f(x-t)-f(x)}{\pi t}\right|\,\mathrm{d}t</span> 收敛，从而由黎曼引理可得 <span class="tex-math tex-display">\lim_{A\to+\infty}\int_{-\infty}^{+\infty}\frac{f(x-t)-f(x)}{\pi t}\sin(2\pi At)\,\mathrm{d}t=0.\tag{6}</span> 组合 (5)(6) 即得结论成立.</p>
</div>

## 第五题（抽象代数）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">(F,+,\cdot)</span> 是特征为 <span class="tex-math">p\ (p\neq0)</span> 的域，1 和 0 分别为 <span class="tex-math">F</span> 的单位元和零元. 若 <span class="tex-math">\varphi</span> 为其加群 <span class="tex-math">(F,+)</span> 到其乘法半群 <span class="tex-math">(F,\cdot)</span> 的同态，即 <span class="tex-math">\forall x,y\in F</span> 有 <span class="tex-math">\varphi(x+y)=\varphi(x)\varphi(y)</span>. 证明：<span class="tex-math">\varphi</span> 要么将 <span class="tex-math">F</span> 的所有元映照为 0，要么将 <span class="tex-math">F</span> 的所有元映照为 1.</p>
<p><strong>【解答】</strong> 假设 <span class="tex-math">\varphi</span> 不恒为 0，则 <span class="tex-math">\exists a\in F</span> 使得 <span class="tex-math">\varphi(a)\neq0</span>. 于是由 <span class="tex-math">\varphi(0+a)=\varphi(a)</span> 可知 <span class="tex-math tex-display">\varphi(a)=\varphi(0)\varphi(a)</span> 导致 <span class="tex-math">\varphi(0)=1</span>. 进而 <span class="tex-math">\forall x\in F</span> 有 <span class="tex-math tex-display">1=\varphi(0)=\varphi(\underbrace{x+\cdots+x}_{p})=\left(\varphi(x)\right)^p,\quad \left(\varphi(x)\right)^p-1=0</span> 注意到 <span class="tex-math">\mathrm{Ch}F=p</span>，<span class="tex-math">p</span> 为素数，故有 <span class="tex-math">\forall a,b\in F</span>， <span class="tex-math tex-display">(a+b)^p=a^p+b^p,\quad\text{进而}\quad (a-b)^p=a^p-b^p.</span> 结果由 <span class="tex-math">\left(\varphi(x)\right)^p-1=0</span> 可得 <span class="tex-math">\left(\varphi(x)-1\right)^p=0</span>，即 <span class="tex-math">\varphi(x)=1</span>.</p>
</div>

## 第六题（实变函数）

<div class="exam-body" v-pre>
<p>(1) 设 <span class="tex-math">E</span> 是三分 Cantor 集，证明 <span class="tex-math">\chi_E(x)</span> 不是 <span class="tex-math">[0,1]</span> 上的有界变差函数.</p>
<p>(2) 设 <span class="tex-math">E\subset[0,1]</span>，证明 <span class="tex-math">\chi_E(x)</span> 在 <span class="tex-math">[0,1]</span> 上有界变差的充要条件是 <span class="tex-math">E</span> 的边界点集是有限集.</p>
<p><strong>【解答】</strong> (1) 做 <span class="tex-math">[0,1]</span> 的划分 <span class="tex-math">\Delta: 0=x_0&lt;x_1&lt;\cdots&lt;x_n=1</span>，其中 <span class="tex-math tex-display">x_0\in E,\ x_2\in E,\ \cdots,\ x_n\in E;\quad x_1\notin E,\ x_3\notin E,\ \cdots,\ x_{n-1}\notin E.</span> 构造如下：<span class="tex-math">\forall n\geq1</span>，先取 <span class="tex-math">x_0=0</span>，<span class="tex-math">x_2,x_4,x_{n-2}\in E</span>，<span class="tex-math">x_n=1</span>. 由 <span class="tex-math">E</span> 的构造知： <span class="tex-math tex-display">[x_0,x_2],\ [x_2,x_4],\ \cdots,\ [x_{n-2},x_n]</span> 中有无穷多不属于 <span class="tex-math">E</span> 的点，取 <span class="tex-math">x_1\in(x_0,x_2)\setminus E</span>，<span class="tex-math">x_3\in(x_2,x_4)\setminus E</span>，<span class="tex-math">\cdots</span>，<span class="tex-math">x_{n-1}\in(x_{n-2},x_n)\setminus E</span>，于是 <span class="tex-math tex-display">\sum_{i=1}^n\left|\chi_E(x_i)-\chi_E(x_{i-1})\right|=n.</span> 当 <span class="tex-math">n\to\infty</span> 时，<span class="tex-math">\displaystyle\sum_{i=1}^n\left|\chi_E(x_i)-\chi_E(x_{i-1})\right|\to\infty</span>，即 <span class="tex-math">\bigvee\limits_0^1\left(\chi_E(x)\right)=+\infty</span>.</p>
<p>(2) 证明：(<span class="tex-math">\Rightarrow</span>) 反证法. 假设 <span class="tex-math">E</span> 有无穷多边界点 <span class="tex-math">\{c_j\}_{j=1}^\infty</span>. <span class="tex-math">\forall n&gt;1</span>，造 <span class="tex-math">[0,1]</span> 的分划 <span class="tex-math">\Delta</span> 如下：取 <span class="tex-math">x_0=0</span>，在 <span class="tex-math">\{c_j\}_{j=1}^\infty</span> 中任取 <span class="tex-math">n</span> 个点按大小排列记作 <span class="tex-math">\{c_1,\cdots,c_n\}</span>.</p>
<p>由边界点的定义：<span class="tex-math">\forall\varepsilon&gt;0</span>，<span class="tex-math">U(c_i,\varepsilon)\cap E\neq\varnothing</span> 且 <span class="tex-math">U(c_i,\varepsilon)\cap\mathscr{C}E\neq\varnothing\ (1\leq i\leq n)</span>. 对 <span class="tex-math tex-display">0&lt;\varepsilon&lt;\frac12\min\left\{c_{i+1}-c_i,\ i=1,2,\cdots,n-1\right\},</span> 若取 <span class="tex-math">x_0\in E</span>，取 <span class="tex-math">x_1\in(x_0,c_1+\varepsilon)\cap\mathscr{C}E</span>，<span class="tex-math">x_2\in(x_1,c_2+\varepsilon)\cap E</span>， <span class="tex-math tex-display">x_3\in(x_2,c_3+\varepsilon)\cap\mathscr{C}E,\quad x_4\in(x_3,c_4+\varepsilon)\cap E,\ \cdots;</span> 若 <span class="tex-math">x_{n-2}\in\mathscr{C}E</span>，取 <span class="tex-math tex-display">x_{n-1}\in(x_{n-2},c_{n-1}+\varepsilon)\cap E,\quad x_n=1.</span> 于是 <span class="tex-math">\displaystyle\sum_{i=1}^n\left|\chi_E(x_i)-\chi_E(x_{i-1})\right|\geq n-1</span>，当 <span class="tex-math">n\to\infty</span> 时， <span class="tex-math tex-display">\sum_{i=1}^n\left|\chi_E(x_i)-\chi_E(x_{i-1})\right|\to\infty,</span> 即 <span class="tex-math">\bigvee\limits_0^1\left(\chi_E(x)\right)=+\infty</span>. 与 <span class="tex-math">\chi_E(x)</span> 在 <span class="tex-math">[0,1]</span> 上有界变差矛盾，故假设不真.</p>
<p>(<span class="tex-math">\Leftarrow</span>) 设 <span class="tex-math">c_1,c_2,\cdots,c_m</span> 是 <span class="tex-math">E</span> 的边界点，<span class="tex-math">m</span> 有限. 对任意 <span class="tex-math">[0,1]</span> 分划 <span class="tex-math">\Delta: 0=x_0&lt;x_1&lt;\cdots&lt;x_n=1</span>，<span class="tex-math">n</span> 各小区间 <span class="tex-math tex-display">[x_i,x_{i+1}]\ (0\leq i\leq n-1)</span> 中至多 <span class="tex-math">m</span> 个含有 <span class="tex-math">\{c_i\}_{i=1}^m</span> 的点，也即 <span class="tex-math tex-display">[x_i,x_{i+1}]\ (0\leq i\leq n-1)</span> 中至多 <span class="tex-math">m</span> 个小区间中既有 <span class="tex-math">E</span> 的点同时也有 <span class="tex-math">\mathscr{C}E</span> 的点. 由 <span class="tex-math">\chi_E(x)</span> 的定义，有 <span class="tex-math tex-display">\left|\chi_E(x_i)-\chi_E(x_{i-1})\right|=\begin{cases}1, &amp; x_i\in E,\ x_{i-1}\in\mathscr{C}E,\ \text{or}\ x_{i-1}\in E,\ x_i\in\mathscr{C}E\\[2pt] 0, &amp; x_i,x_{i-1}\in E,\ \text{or}\ x_i,x_{i-1}\in\mathscr{C}E.\end{cases}</span> 于是 <span class="tex-math tex-display">\sum_{i=1}^n\left|\chi_E(x_i)-\chi_E(x_{i-1})\right|\leq m\Rightarrow\bigvee\limits_0^1\left(\chi_E(x)\right)\leq m&lt;\infty.</span></p>
</div>

## 第七题（微分几何）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">S</span> 为三维欧式空间中的一张连通光滑的正则曲面，过 <span class="tex-math">S</span> 上每一点都存在不同的三条直线落在曲面 <span class="tex-math">S</span> 上. 证明：<span class="tex-math">S</span> 是平面的一部分.</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">k_1,k_2</span> 为曲面 <span class="tex-math">S</span> 的两个主曲率，它对应的单位主方向为 <span class="tex-math">e_1,e_2</span>. 设 <span class="tex-math">v</span> 是 <span class="tex-math">p\in S</span> 点处单位切向量，它与 <span class="tex-math">e_1</span> 的交角为 <span class="tex-math">\theta</span>，则沿 <span class="tex-math">v</span> 的方向法曲率为 <span class="tex-math tex-display">k_n(v)=k_1\cos^2\theta+k_2\sin^2\theta.</span> 在 <span class="tex-math">p\in S</span> 点记 <span class="tex-math">\sigma</span> 为曲面法向量 <span class="tex-math">N</span> 和 <span class="tex-math">v</span> 张成的平面，它截曲面 <span class="tex-math">S</span> 为曲线 <span class="tex-math">C</span>，<span class="tex-math">C</span> 称为 <span class="tex-math">S</span> 沿 <span class="tex-math">v</span> 方向的法截线，则法曲率 <span class="tex-math">k_n(v)</span> 等于法截线 <span class="tex-math">C</span> 在平面 <span class="tex-math">\sigma</span> 上 <span class="tex-math">p</span> 点处的相对曲率.</p>
<p>因为 <span class="tex-math">p</span> 点处沿三个不同方向 <span class="tex-math">v_1,v_2,v_3</span> 的法截线 <span class="tex-math">C</span> 为直线，故存在不同的 <span class="tex-math">\theta_1,\theta_2,\theta_3\ (0\leq\theta_1,\theta_2,\theta_3&lt;\pi)</span> 使得 <span class="tex-math tex-display">\begin{align*}
k_n(v_1)&amp;=k_1\cos^2\theta_1+k_2\sin^2\theta_1=0;\\
k_n(v_2)&amp;=k_1\cos^2\theta_2+k_2\sin^2\theta_2=0;\\
k_n(v_3)&amp;=k_1\cos^2\theta_3+k_2\sin^2\theta_3=0.
\end{align*}</span> 如果 <span class="tex-math">(k_1,k_2)\neq(0,0)</span>，则存在 <span class="tex-math">\varepsilon_1=\pm1</span>，<span class="tex-math">\varepsilon_2=\pm1</span>，有 <span class="tex-math tex-display">\begin{align*}
\sin\theta_1\cos\theta_2+\varepsilon_1\cos\theta_1\sin\theta_2&amp;=\sin(\theta_1+\varepsilon_1\theta_2)=0;\\
\sin\theta_1\cos\theta_3+\varepsilon_2\cos\theta_1\sin\theta_3&amp;=\sin(\theta_1+\varepsilon_2\theta_3)=0;\\
\sin\theta_2\cos\theta_3-\varepsilon_1\varepsilon_2\cos\theta_2\sin\theta_3&amp;=\sin(\theta_2-\varepsilon_1\varepsilon_2\theta_3)=0.
\end{align*}</span> 由于 <span class="tex-math">0\leq\theta_1,\theta_2,\theta_3&lt;\pi</span>，所以有 <span class="tex-math tex-display">\theta_1+\varepsilon_1\theta_2=0,\quad\theta_1+\varepsilon_2\theta_3=0,\quad\theta_2-\varepsilon_1\varepsilon_2\theta_3=0.</span> 于是推出 <span class="tex-math">\theta_1,\theta_2,\theta_3</span> 必有两个相同，矛盾. 故在曲面 <span class="tex-math">S</span> 的任何点 <span class="tex-math">p</span> 有 <span class="tex-math">k_1=k_2=0</span>.</p>
<p>由此推出 Weingarten 变换 <span class="tex-math">W\equiv0</span>. 将曲面 <span class="tex-math">S</span> 参数化为 <span class="tex-math">x(u,v)</span>，它的法向量为 <span class="tex-math">N(u,v)</span>，则有 <span class="tex-math tex-display">W(x_u)=-N_u=0,\quad W(x_v)=-N_v=0.</span> 故法向量 <span class="tex-math">N</span> 为常向量. 再由 <span class="tex-math">x_u\cdot N=x_v\cdot N=0</span>，得到 <span class="tex-math">x\cdot N=c</span> 为常数，故 <span class="tex-math">S</span> 落在一张平面上.</p>
</div>

## 第八题（数值分析）

<div class="exam-body" v-pre>
<p>考虑求解一阶常微分方程的初值问题 <span class="tex-math">\begin{cases}y'=f(x,y)\\ y(x_0)=y_0\end{cases}</span> 的 Runge-Kutta 法.</p>
<p>(1) 确定下列三级三阶 Runge-Kutta 法中的所有特定参数化： <span class="tex-math tex-display">y_{n+1}=y_n+h\left(c_1K_1+c_2K_2+c_3K_3\right),</span> 其中 <span class="tex-math">K_1=f(x_n,y_n)</span>，<span class="tex-math">K_2=f(x_n+ah,y_n+b_{21}hK_1)</span>， <span class="tex-math tex-display">K_3=f(x_n+a_3h,y_n+b_{31}hK_1+b_{32}hK_2)</span></p>
<p>(2) 讨论上述 Runge-Kutta 法格式的稳定性.</p>
<p><strong>【解答】</strong> (1) 对 <span class="tex-math">y'=f(x,y)</span> 两边取积分得 <span class="tex-math tex-display">y(x_{n+1})=y(x_n)+\int_{x_n}^{x_{n+1}}f\left(x,y(x)\right)\,\mathrm{d}x</span> 由 Simpson 公式，有 <span class="tex-math tex-display">\begin{align*}
y(x_{n+1})=y(x_n)&amp;+\frac h6\Big[f\left(x_n,y(x_n)\right)+4f\left(x_n+h/2,y(x_n+h/2)\right)\\
&amp;+f\left(x_{n+1},y(x_{n+1})\right)\Big]+o\left(h^5\right)
\end{align*}</span> 由此可令 <span class="tex-math">c_1=\dfrac16</span>，<span class="tex-math">c_2=\dfrac46</span>，<span class="tex-math">c_3=\dfrac16</span>.</p>
<p>令 <span class="tex-math">y_n=y(x_n)</span>，可得 <span class="tex-math tex-display">\begin{align*}
y(x_{n+1})-y_{n+1}={}&amp;\frac{2h}{3}\Big[f\left(x_n+h/2,y(x_n+h/2)\right)-f\left(x_n+a_2h,y_n+b_{21}hK_1\right)\Big]\\
&amp;+\frac h6\Big[f\left(x_{n+1},y(x_{n+1})\right)-f\left(x_n+a_3h,y_n+b_{32}hK_1+b_{32}hK_2\right)\Big]
\end{align*}</span> （其中第二个方括号内的 <span class="tex-math">b_{32}hK_1</span> 原文如此）. 我们只需要选取参数化 <span class="tex-math">a_2,a_3,b_{21},b_{31},b_{32}</span> 使得上式右端为 <span class="tex-math">O\left(h^4\right)</span>.</p>
<p>注意到 <span class="tex-math">y'(x_n)=f\left(x_n,y(x_n)\right)</span>，记 <span class="tex-math">f_n=f\left(x_n,y(x_n)\right)</span>，将 <span class="tex-math">y(x_n+h/2)</span> 做 Taylor 展开得 <span class="tex-math tex-display">\begin{align*}
&amp;f\left(x_n+h/2,y(x_n+h/2)\right)-f\left(x_n+a_2h,y_n+b_{21}hK_1\right)\\
={}&amp;f\left(x_n+h/2,y(x_n)+hf_n/2+h^2y''(x_n)/8+O\left(h^3\right)\right)\\
&amp;-f\left(x_n+a_2h,y_n+b_{21}hK_1\right)
\end{align*}</span> 为了使得上式达到精度的要求，应取 <span class="tex-math">a_2=\dfrac12</span>，<span class="tex-math">b_{21}=\dfrac12</span>. 于是利用 Taylor 展开有 <span class="tex-math tex-display">\begin{align*}
&amp;f\left(x_n+h/2,y(x_n+h/2)\right)-f\left(x_n+h/2,y_n+hK_1/2\right)\\
={}&amp;\frac{h^2}{8}y''(x_n)f_y(x_n,y_n)+O\left(h^3\right)
\end{align*}</span> 另一方面 <span class="tex-math tex-display">\begin{align*}
&amp;f\left(x_n+h,y(x_n+h)\right)-f\left(x_n+a_3h,\ y_n+b_{31}hf_n+b_{32}hf\left(x_n+h/2,y_n+h/2\,f_n\right)\right)\\
={}&amp;f\left(x_n+h,y(x_n)+hf_n+h^2y''(x_n)/2+O\left(h^3\right)\right)\\
&amp;-f\left(x_n+a_3h,y_n+(b_{31}+b_{32})hf_n+b_{32}h^2/2\left(f_x(x_n,y_n)+f_y(x_n,y_n)f_n\right)+O\left(h^3\right)\right)
\end{align*}</span> 为了使得上式达到给定的精度，令 <span class="tex-math">a_3=1</span>，<span class="tex-math">b_{31}+b_{32}=1</span>. 注意到 <span class="tex-math tex-display">y''(x_n)=f_x(x_n,y_n)+f_y(x_n,y_n)f_n,</span> 再次利用泰勒展开得 <span class="tex-math tex-display">\begin{align*}
&amp;f\left(x_n+h,y(x_n+h)\right)-f\left(x_n+a_3h,\ b_{31}hf_n+b_{32}hf\left(x_n+h/2,y_n+h/2\,f_n\right)\right)\\
={}&amp;\frac{h^2}{3}\left(1-b_{32}\right)y''(x_n)f_y(x_n,y_n)+O\left(h^3\right)
\end{align*}</span> 综合上面的结果得 <span class="tex-math tex-display">y(x_{n+1})-y_{n+1}=\frac{h^3}{12}\left(2-b_{32}\right)y''(x_n)f_y(x_n,y_n)+O\left(h^4\right)</span> 令 <span class="tex-math">h_{32}=2</span>（原文如此），得到三级三阶 Runge-Kutta 格式的所有参数.</p>
<p>(2) 下面讨论格式的稳定性. 对微分方程 <span class="tex-math">y'=\lambda y</span> 应用上述 Runge-Kutta 格式，得 <span class="tex-math tex-display">K_1=\lambda y_n,\quad K_2=\lambda\left(1+\frac12\lambda h\right)y_n,\quad K_3=\lambda\left(1+\lambda h+(\lambda h)^2\right)y_n</span> 从而有 <span class="tex-math">y_{n+1}=\left(1+\lambda h+\dfrac12(\lambda h)^2+\dfrac16(\lambda h)^3\right)y_n</span>，故格式稳定的条件是 <span class="tex-math tex-display">\left|1+\lambda h+\frac12(\lambda h)^2+\frac16(\lambda h)^3\right|&lt;1.</span></p>
</div>

## 第九题（复变函数）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(z)</span> 在单位圆 <span class="tex-math">|z|&lt;1</span> 内解析，并且 <span class="tex-math">|f(z)|\leq M\ (M&gt;0)</span>，<span class="tex-math">M</span> 为常数. 证明： <span class="tex-math tex-display">|f'(0)|\leq M-\frac{|f(0)|^2}{M}.</span></p>
<p><strong>【解答】</strong> 令 <span class="tex-math">w=w(z)=\dfrac{f(z)}{M}</span>，做变换 <span class="tex-math">F(z)=\dfrac{w(z)-w(0)}{1-\overline{w(0)}w(z)}</span>，这里 <span class="tex-math">w(0)=\dfrac{f(0)}{M}</span>. 则该变换把单位圆 <span class="tex-math">|w|&lt;1</span> 映射为 <span class="tex-math">|F(z)|&lt;1</span>. 由施瓦兹引理 <span class="tex-math">|F'(0)|\leq1</span>. 由于 <span class="tex-math tex-display">F'(z)\big|_{z=0}=\left(\frac{w(z)-w(0)}{1-\overline{w(0)}w(z)}\right)'\Bigg|_{z=0}=\frac{w'(0)}{1-|w(0)|^2}=\frac{f'(0)M}{M^2-|f(0)|^2}</span> 则 <span class="tex-math">\left|\dfrac{f'(0)M}{M^2-|f(0)|^2}\right|\leq1</span>，<span class="tex-math">|f'(0)|M\leq\left|M^2-|f(0)|^2\right|</span>. 由于在单位圆 <span class="tex-math">|z|&lt;1</span> 内 <span class="tex-math tex-display">|f(z)|\leq M\ (M&gt;0),</span> 特别地有 <span class="tex-math">|f(0)|\leq M</span>.</p>
<p>于是 <span class="tex-math">\left|M^2-|f(0)|^2\right|=M^2-|f(0)|^2</span>，即 <span class="tex-math">|f'(0)|M\leq M^2-|f(0)|^2</span>.</p>
</div>

## 第十题（概率统计）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\{X_n\}</span> 是独立同分布的随机变量序列，且 <span class="tex-math tex-display">P(X_n=0)=P(X_n=a)=\frac12</span> 其中常数 <span class="tex-math">a&gt;0</span>. 记 <span class="tex-math">Y_n=\displaystyle\sum_{k=1}^n\frac{X_k}{2^k}</span>，求 <span class="tex-math">Y_n</span> 的特征函数，并证明其分布收敛于区间 <span class="tex-math">[0,a]</span> 上的均匀分布.</p>
<p><strong>【解答】</strong> <span class="tex-math">X_k</span> 的特征函数为 <span class="tex-math tex-display">f_{X_k}(t)=E\mathrm{e}^{itX_k}=\frac12\left(\mathrm{e}^{iat}+1\right)=\exp\left\{\frac{iat}{2}\right\}\cos\frac{at}{2}\quad(k=1,2,\cdots)</span> 所以 <span class="tex-math">X_k/2^k</span> 的特征函数为 <span class="tex-math tex-display">f_{X_k/2^k}(t)=f_{X_k}\left(t/2^k\right)=\exp\left\{\frac{iat}{2^{k+1}}\right\}\cos\frac{at}{2^{k+1}}</span> 于是应用 <span class="tex-math">\cos\dfrac{at}{2^2}\cos\dfrac{at}{2^3}\cdots\cos\dfrac{at}{2^{n+1}}=\dfrac{1}{2^n}\dfrac{\sin\dfrac{at}{2}}{\sin\dfrac{at}{2^{n+1}}}</span> 得 <span class="tex-math">Y_n</span> 的特征函数为 <span class="tex-math tex-display">\begin{align*}
f_{Y_n}(t)&amp;=\prod_{k=1}^nf_{X_k/2^k}(t)=f_{X_k}\left(t/2^k\right)=\cos\frac{at}{2^2}\cos\frac{at}{2^3}\cdots\cos\frac{at}{2^{n+1}}\exp\left\{iat\left[\frac{1}{2^2}+\cdots+\frac{1}{2^{k+1}}\right]\right\}\\
&amp;=\frac{1}{2^n}\frac{\sin\dfrac{at}{2}}{\sin\dfrac{at}{2^{n+1}}}\exp\left\{\frac{iat}{2}\left(1-\frac{1}{2^n}\right)\right\}
\end{align*}</span> 应用 <span class="tex-math">\displaystyle\lim_{n\to\infty}\frac{\sin\dfrac{at}{2^{n+1}}}{\dfrac{at}{2^{n+1}}}=1</span>，<span class="tex-math">\displaystyle\lim_{n\to\infty}\frac{1}{2^n}=0</span>，以及 <span class="tex-math tex-display">\exp\left(\frac{iat}{2}\right)-\exp\left(-\frac{iat}{2}\right)=2i\sin\frac{at}{2}</span> 得 <span class="tex-math">\displaystyle\lim_{n\to\infty}f_{Y_n}(t)=\frac{2}{at}\exp\left(\frac{iat}{2}\right)\sin\frac{at}{2}=\frac{1}{iat}\left[\exp(iat)-1\right]</span>.</p>
<p>由于在区间 <span class="tex-math">[0,a]</span> 上均匀分布随机变量的特征函数 <span class="tex-math tex-display">\varphi(t)=\frac{1}{iat}\left[\exp(iat)-1\right]</span> 所以 <span class="tex-math">Y_n</span> 的分布收敛于区间 <span class="tex-math">[0,a]</span> 上均匀分布.</p>
</div>
