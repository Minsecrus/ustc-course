---
title: "第 7 届全国大学生数学竞赛决赛（数学类低年级组）试卷及参考解答"
---

# 第 7 届全国大学生数学竞赛决赛（数学类低年级组）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-07-final-math-lower) / [答案](/math/cmc/cmc-07-final-math-lower-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-07-final-math-lower-with-answers.pdf) · [⬇️ 下载 PDF（78 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-07-final-math-lower-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-07-final-math-lower/cmc-07-final-math-lower.tex) · [🗂️ 原合集（第 44 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 267-269 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、填空题（共 4 小题，每小题 5 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">\Gamma</span> 为形如下列形式的 2016 阶矩阵全体：矩阵的每行每列只有一个非零元素，且该非零元素为 1，则 <span class="tex-math">\displaystyle\sum_{A\in\Gamma}|A|=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">0</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>令 <span class="tex-math">a_n=\displaystyle\int_0^{\frac{\pi}{4}}\tan^n x\,\mathrm{d}x</span>. 若 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}a_n^p</span> 收敛，则 <span class="tex-math">p</span> 取值范围<span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">p&gt;1</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">D: x^2+2y^2\leq 2x+4y</span>，则积分 <span class="tex-math">I=\displaystyle\iint_D(x+y)\,\mathrm{d}x\,\mathrm{d}y=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">3\sqrt2\,\pi</span>.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>若实向量 <span class="tex-math">X=(a,b,c)</span> 的三个分量 <span class="tex-math">a,b,c</span> 满足 <span class="tex-math">\begin{pmatrix}a &amp; b\\ 0 &amp; c\end{pmatrix}^{2016}=I_2</span>，则 <span class="tex-math">X=</span><span class="blank"></span>或<span class="blank"></span>或<span class="blank"></span>或<span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">(1,0,1)</span>，<span class="tex-math">(-1,0,-1)</span>，<span class="tex-math">(1,t,-1)</span>，<span class="tex-math">(-1,t,1)</span>，<span class="tex-math">t\in\mathbb{R}</span>.</p>
</dd>
</dl>
</div>

## 二、（本题 15 分）

<div class="exam-body" v-pre>
<p>在空间直角坐标系中，设 <span class="tex-math">S</span> 为椭圆柱面 <span class="tex-math">x^2+2y^2=1</span>，<span class="tex-math">\sigma</span> 是空间中的平面，它与 <span class="tex-math">S</span> 的交集为一个圆. 求所有这样平面 <span class="tex-math">\sigma</span> 的法向量.</p>
<p><strong>【解答】</strong> 由于形如 <span class="tex-math">\alpha x+\beta y+\gamma=0</span> 的平面与 <span class="tex-math">S</span> 只能交于直线或空集，所以可以设平面 <span class="tex-math">\sigma</span> 的方程为 <span class="tex-math">z=\alpha x+\beta y+\gamma</span>，它与 <span class="tex-math">S</span> 交线为圆. 令 <span class="tex-math">x=\cos\theta</span>，<span class="tex-math">y=\dfrac{1}{\sqrt2}\sin\theta</span>，则 <span class="tex-math">\sigma</span> 与 <span class="tex-math">S</span> 的交线可表示为 <span class="tex-math tex-display">\Gamma(\theta)=\left(\cos\theta,\frac{1}{\sqrt2}\sin\theta,\alpha\cos\theta+\frac{\beta}{\sqrt2}\sin\theta+\gamma\right),\quad\theta\in[0,2\pi].</span> 由于 <span class="tex-math">\Gamma(\theta)</span> 是一个圆，所以它到一个定点 <span class="tex-math">P=(a,b,c)</span> 的距离为常数 <span class="tex-math">R</span>. 于是有恒等式 <span class="tex-math tex-display">(\cos\theta-a)^2+\left(\frac{1}{\sqrt2}\sin\theta-b\right)^2+\left(\alpha\cos\theta+\frac{\beta}{\sqrt2}\sin\theta+\gamma-c\right)^2=R^2.</span> 利用 <span class="tex-math">\cos^2\theta=\dfrac{1+\cos2\theta}{2}</span>，<span class="tex-math">\sin^2\theta=\dfrac{1-\cos2\theta}{2}</span>，可以将上式写成 <span class="tex-math tex-display">A\cos2\theta+B\sin2\theta+C\cos\theta+D\sin\theta+E=0,</span> 其中 <span class="tex-math">A,B,C,D,E</span> 为常数. 由于这样的方程对所有的 <span class="tex-math">\theta\in[0,2\pi]</span> 恒成立，所以 <span class="tex-math">A=B=C=D=E=0</span>.</p>
<p>特别地，我们得到 <span class="tex-math tex-display">A=\frac12\left(\alpha^2+1\right)-\frac14\left(\beta^2+1\right)=0,\quad B=\frac{1}{\sqrt2}\alpha\beta=0.</span> 于是得到 <span class="tex-math">\alpha=0</span>，<span class="tex-math">\beta=\pm1</span>，平面 <span class="tex-math">\sigma</span> 的法向量为 <span class="tex-math tex-display">(-\alpha,-\beta,1)=(0,1,1)\text{ 或 }(0,-1,1)\text{ 的非零倍数.}</span></p>
</div>

## 三、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A,B</span> 为 <span class="tex-math">n</span> 阶实对称矩阵. 证明 <span class="tex-math">\operatorname{tr}\left((AB)^2\right)\leq\operatorname{tr}\left(A^2B^2\right)</span>.</p>
<p><strong>【解答】</strong> 存在可逆方阵 <span class="tex-math">T</span> 使得 <span class="tex-math">T^{-1}AT=\tilde A</span> 为对角阵. 令 <span class="tex-math">T^{-1}BT=\tilde B</span>，则 <span class="tex-math tex-display">\operatorname{tr}\left((AB)^2\right)=\operatorname{tr}\left(\bigl(\tilde A\tilde B\bigr)^2\right),\quad\operatorname{tr}\left(A^2B^2\right)=\operatorname{tr}\left(\tilde A^2\tilde B^2\right).</span> 令 <span class="tex-math">\tilde A=\operatorname{diag}(a_{11},\cdots,a_{nn})</span>，<span class="tex-math">\tilde B=(b_{ij})_{n\times n}</span>，则 <span class="tex-math tex-display">\begin{align*}
\operatorname{tr}\left(\bigl(\tilde A\tilde B\bigr)^2\right)&amp;=\sum_{i,j=1}^{n}a_{ii}a_{jj}b_{ij}b_{ji}=\sum_{1\leq i&lt;j\leq n}2a_{ii}a_{jj}b_{ij}^2+\sum_{i=1}^{n}a_{ii}^2b_{ii}^2\\
\operatorname{tr}\left(\tilde A^2\tilde B^2\right)&amp;=\sum_{i,j=1}^{n}a_{ii}^2b_{ij}^2=\sum_{1\leq i&lt;j\leq n}\left(a_{ii}^2+a_{jj}^2\right)b_{ij}^2+\sum_{i=1}^{n}a_{ii}^2b_{ii}^2
\end{align*}</span> 于是 <span class="tex-math tex-display">\operatorname{tr}\left(\bigl(\tilde A\tilde B\bigr)^2\right)-\operatorname{tr}\left(\tilde A^2\tilde B^2\right)=-\sum_{1\leq i&lt;j\leq n}\left(a_{ii}-a_{jj}\right)^2b_{ij}^2\leq0.</span></p>
</div>

## 四、（本题 20 分）

<div class="exam-body" v-pre>
<p>设单位圆 <span class="tex-math">\Gamma</span> 的外切 <span class="tex-math">n</span> 边形 <span class="tex-math">A_1A_2\cdots A_n</span> 各边与 <span class="tex-math">\Gamma</span> 分别切于 <span class="tex-math">B_1,B_2,\cdots,B_n</span>. 令 <span class="tex-math">P_A,P_B</span> 分别表示多边形 <span class="tex-math">A_1A_2\cdots A_n</span> 与 <span class="tex-math">B_1,B_2,\cdots,B_n</span> 的周长. 求证：<span class="tex-math">P_A^{\frac13}P_B^{\frac23}&gt;2\pi</span>.</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">\Gamma</span> 的圆心为 <span class="tex-math">O</span>，<span class="tex-math">\alpha_i=\dfrac12\angle B_iOB_{i+1}</span>，<span class="tex-math">B_{n+1}=B_1</span>，则 <span class="tex-math tex-display">P_A=2\sum_{i=1}^{n}\tan\alpha_i,\quad P_B=2\sum_{i=1}^{n}\sin\alpha_i.</span> 先证：当 <span class="tex-math">0&lt;x&lt;\dfrac{\pi}{2}</span> 时，有 <span class="tex-math tex-display">\tan^{\frac13}x\sin^{\frac23}x&gt;x. \tag{1}</span> 令 <span class="tex-math">g(x)=\dfrac{\sin x}{\cos^{\frac13}x}-x</span>，则 <span class="tex-math">g(0)=0</span>， <span class="tex-math tex-display">g'(x)=\frac{\cos^{\frac43}x+\frac13\cos^{-\frac23}x\sin^2x}{\cos^{\frac23}x}-1=\frac{2\cos^2x+1}{3\cos^{\frac43}x}-1&gt;\frac{3\sqrt[3]{\cos^2x\cos^2x\cdot1}}{3\cos^{\frac43}x}-1=0</span> 故 <span class="tex-math">g(x)</span> 严格单调递增，因而 <span class="tex-math">g(x)&gt;g(0)=0</span>. (1) 得证. <span class="tex-math tex-display">\begin{align*}
P_A^{\frac13}P_B^{\frac23}&amp;=2\left(\sum_{i=1}^{n}\tan\alpha_i\right)^{\frac13}\left(\sum_{i=1}^{n}\sin\alpha_i\right)^{\frac23}=2\left(\sum_{i=1}^{n}\left(\tan^{\frac13}\alpha_i\right)^3\right)^{\frac13}\left(\sum_{i=1}^{n}\left(\sin^{\frac23}\alpha_i\right)^{\frac32}\right)^{\frac23}\\
&amp;\geq2\sum_{i=1}^{n}\tan^{\frac13}\alpha_i\sin^{\frac23}\alpha_i&gt;2\sum_{i=1}^{n}\alpha_i=2\pi.
\end{align*}</span></p>
</div>

## 五、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">a(x),f(x)</span> 为 <span class="tex-math">\mathbb{R}</span> 上的连续函数，且对任意 <span class="tex-math">x\in\mathbb{R}</span> 有 <span class="tex-math">a(x)&gt;0</span>. 已知 <span class="tex-math tex-display">\int_0^{\infty}a(x)\,\mathrm{d}x=+\infty,\quad\lim_{x\to+\infty}\frac{f(x)}{a(x)}=0,\quad y'(x)+a(x)y(x)=f(x),\ x\in\mathbb{R}</span> 求证：<span class="tex-math">\lim\limits_{x\to+\infty}y(x)=0</span>.</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">F(x)=\displaystyle\int_0^xa(t)\,\mathrm{d}t</span>，则 <span class="tex-math tex-display">y(x)=C\mathrm{e}^{-F(x)}+\int_0^xf(t)\mathrm{e}^{F(t)-F(x)}\,\mathrm{d}t.</span> 对于任意 <span class="tex-math">\varepsilon&gt;0</span>，存在 <span class="tex-math">x_0</span>，当 <span class="tex-math">t\geq x_0</span> 时，有 <span class="tex-math">|f(t)|\leq\varepsilon a(t)</span>. <span class="tex-math tex-display">\int_0^xf(t)\mathrm{e}^{F(t)-F(x)}\,\mathrm{d}t=\mathrm{e}^{-F(x)}\int_0^{x_0}f(t)\mathrm{e}^{F(t)}\,\mathrm{d}t+\mathrm{e}^{-F(x)}\int_{x_0}^{x}f(t)\mathrm{e}^{F(t)}\,\mathrm{d}t.</span> 注意到 <span class="tex-math tex-display">\begin{align*}
\left|\mathrm{e}^{-F(x)}\int_{x_0}^{x}f(t)\mathrm{e}^{F(t)}\,\mathrm{d}t\right|&amp;\leq\mathrm{e}^{-F(x)}\int_{x_0}^{x}\varepsilon a(t)\mathrm{e}^{F(t)}\,\mathrm{d}t\\
&amp;=\varepsilon\mathrm{e}^{-F(x)}\mathrm{e}^{F(t)}\Big|_{t=x_0}^{t=x}=\varepsilon\left(1-\mathrm{e}^{F(x_0)-F(x)}\right)&lt;\varepsilon.
\end{align*}</span> 所以 <span class="tex-math">\varlimsup\limits_{x\to+\infty}|y(x)|\leq\lim\limits_{x\to+\infty}C\mathrm{e}^{-F(x)}+\lim\limits_{x\to+\infty}\mathrm{e}^{-F(x)}\displaystyle\int_0^{x_0}|f(t)|\mathrm{e}^{-F(t)}\,\mathrm{d}t+\varepsilon=\varepsilon</span>. 由 <span class="tex-math">\varepsilon</span> 的任意性，知 <span class="tex-math">\lim\limits_{x\to+\infty}|y(x)|=0</span>.</p>
</div>

## 六、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 是定义在 <span class="tex-math">\mathbb{R}</span> 上的连续函数，且满足方程 <span class="tex-math tex-display">xf(x)=2\int_{\frac x2}^{x}f(t)\,\mathrm{d}t+\frac{x^2}{4}.</span> 求 <span class="tex-math">f(x)</span>.</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">g(x)=f(x)-x</span>，则有 <span class="tex-math tex-display">xg(x)=2\int_{\frac x2}^{x}g(t)\,\mathrm{d}t.</span> 对于 <span class="tex-math">x&gt;0</span>，根据积分平均值定理，存在 <span class="tex-math">x_1\in(0,x)</span>，使得 <span class="tex-math">\displaystyle\int_{\frac x2}^{x}g(t)\,\mathrm{d}t=g(x_1)\frac x2</span>. 因而 <span class="tex-math tex-display">g(x)=g(x_1).</span> 设 <span class="tex-math">x_0=\inf\left\{t\in(0,x)\mid f(x)=f(t)\right\}</span>，则有 <span class="tex-math">g(x_0)=g(x)</span>.</p>
<p>若 <span class="tex-math">x_0&gt;0</span>，则重复上面的过程，可知存在 <span class="tex-math">y_0\in(0,x_0)</span>，使得 <span class="tex-math">g(y_0)=g(x_0)=g(x)</span>. 这与 <span class="tex-math">x_0</span> 的取法矛盾. 因此，必有 <span class="tex-math">x_0=0</span>. 这说明 <span class="tex-math">g(x)=g(0)</span>.</p>
<p>同理，对 <span class="tex-math">x&lt;0</span>，也可以证明 <span class="tex-math">g(x)=g(0)</span>.</p>
<p>总之，<span class="tex-math">g(x)</span> 是常数. 于是 <span class="tex-math">f(x)=x+C</span>，<span class="tex-math">C</span> 是常数.</p>
</div>
