---
title: "第 4 届全国大学生数学竞赛决赛（数学类）试卷及参考解答"
---

# 第 4 届全国大学生数学竞赛决赛（数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-04-final-math) / [答案](/math/cmc/cmc-04-final-math-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-04-final-math-with-answers.pdf) · [⬇️ 下载 PDF（91 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-04-final-math-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-04-final-math/cmc-04-final-math.tex) · [🗂️ 原合集（第 35-36 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 238-242 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A</span> 为正常数，直线 <span class="tex-math">l</span> 与双曲线 <span class="tex-math">x^2-y^2=2\ (x&gt;0)</span> 所围的有限部分的面积为 <span class="tex-math">A</span>. 证明：</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>所有上述 <span class="tex-math">l</span> 与双曲线 <span class="tex-math">x^2-y^2=2\ (x&gt;0)</span> 的截线段的中点的轨迹为双曲线.</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p><span class="tex-math">l</span> 总是 (i) 中的轨迹曲线的切线.</p>
</dd>
</dl>
<p><strong>【解答】</strong> 将双曲线图形进行 45 度旋转，可以假定双曲线方程为 <span class="tex-math">y=\dfrac{1}{x}\ (x&gt;0)</span>. 设直线 <span class="tex-math">l</span> 交双曲线于 <span class="tex-math">\left(a,\dfrac{1}{a}\right),\left(ta,\dfrac{1}{ta}\right),(t&gt;1)</span>，与双曲线所围的面积为 <span class="tex-math">A</span>，则有 <span class="tex-math tex-display">A=\frac12\left(1+\frac1t\right)(t-1)-\int_a^{ta}\frac1x\,\mathrm{d}x=\frac12\left(1+\frac1t\right)(t-1)-\ln t=\frac12\left(t-\frac1t\right)-\ln t.</span> 令 <span class="tex-math">f(t)=\dfrac12\left(t-\dfrac1t\right)-\ln t</span>. 由 <span class="tex-math tex-display">f(1)=0,\ f(+\infty)=+\infty,\ f'(t)=\frac12\left(1-\frac1t\right)^2&gt;0\ (t&gt;1)</span> 所以对于常数 <span class="tex-math">A</span>，存在唯一常数 <span class="tex-math">t</span>，使得 <span class="tex-math">A=f(t)</span>. <span class="tex-math">l</span> 与双曲线的截线段中点坐标为 <span class="tex-math tex-display">x=\frac12(1+t)a,\ y=\frac12\left(1+\frac1t\right)\frac1a.</span> 于是，中点的轨迹曲线为 <span class="tex-math">xy=\dfrac14(1+t)\left(1+\dfrac1t\right)</span>. 故终点轨迹为双曲线，也就是函数 <span class="tex-math tex-display">y=\frac14(1+t)\left(1+\frac1t\right)\frac1x</span> 给出的曲线. 该曲线在上述终点处的切线的斜率为 <span class="tex-math tex-display">k=-\frac14(1+t)\left(1+\frac1t\right)\frac1{x^2}=-\frac{1}{ta^2},</span> 它恰好等于过两交点 <span class="tex-math">\left(a,\dfrac1a\right),\left(ta,\dfrac1{ta}\right)</span> 的直线 <span class="tex-math">l</span> 的斜率： <span class="tex-math tex-display">\frac{\dfrac1{ta}-\dfrac1a}{ta-a}=-\frac{1}{ta^2}.</span> 故 <span class="tex-math">l</span> 为轨迹曲线的切线.</p>
</div>

## 二、（本题 15 分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(x)</span>，满足条件：</p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p><span class="tex-math">-\infty&lt;a\le f(x)\le b&lt;+\infty,\ a\le x\le b</span>;</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>对于任意不同的 <span class="tex-math">x,y\in[a,b]</span>，有 <span class="tex-math">|f(x)-f(y)|&lt;L|x-y|</span>，其中 <span class="tex-math">L</span> 是大于 0 小于 1 的常数.</p>
</dd>
</dl>
<p>设 <span class="tex-math">x_1\in[a,b]</span>，令 <span class="tex-math">x_{n+1}=\dfrac12\big(x_n+f(x_n)\big),\ n=1,2,\cdots</span>. 证明 <span class="tex-math">\displaystyle\lim_{n\to\infty}x_n=x</span> 存在，且 <span class="tex-math">f(x)=x</span>.</p>
<p><strong>【解答】</strong> 由题设 <span class="tex-math">x_1\in[a,b],\ f(x)\in[a,b]</span>，<span class="tex-math">x_2=\dfrac12\big(x_1+f(x_1)\big)\in[a,b],\cdots</span> 继续下去，对于任意 <span class="tex-math">n\ge1</span>，有 <span class="tex-math">a\le x_n\le b_n</span>，所以 <span class="tex-math">x_n</span> 对任意 <span class="tex-math">n\ge1</span> 有意义. 由条件(ii)，有 <span class="tex-math tex-display">\begin{aligned}
|x_3-x_2|&amp;=\frac12\big|(x_2-x_1)+\big(f(x_2)-f(x_1)\big)\big|\le\frac12\big(|x_2-x_1|+|f(x_2)-f(x_1)|\big)\\
&amp;\le\frac12\big(|x_2-x_1|+L|x_2-x_1|\big)=\frac12(1+L)|x_2-x_1|.
\end{aligned}</span> 类似可以推出 <span class="tex-math">|x_4-x_3|=\le\left(\dfrac{1+L}{2}\right)^2|x_2-x_1|</span>. 继续下去，有 <span class="tex-math tex-display">|x_{n+1}-x_n|=\le\left(\frac{1+L}{2}\right)^{n-1}|x_2-x_1|,\ \forall n\ge3.</span> 由于 <span class="tex-math">\displaystyle\sum_{k=1}^{\infty}\left(\frac{1+L}{2}\right)^k</span> 收敛，从而 <span class="tex-math">\displaystyle\sum_{k=1}^{\infty}|x_{k+1}-x_k|</span> 收敛，当然 <span class="tex-math">\displaystyle\sum_{k=1}^{\infty}(x_{k+1}-x_k)</span> 也收敛. 故其前 <span class="tex-math">n</span> 项部分和 <span class="tex-math">\displaystyle\sum_{k=1}^{n}(x_{k+1}-x_k)=x_{n+1}-x_1</span>. 当 <span class="tex-math">n\to\infty</span> 时极限尽，即 <span class="tex-math">\displaystyle\lim_{n\to\infty}x_n</span> 存在. 记 <span class="tex-math tex-display">\lim_{n\to\infty}x_n=\lambda,\ a\le\lambda\le b.</span> 由条件(2)可知，<span class="tex-math">f(x)</span> 满足 Lipschitz 条件，从而是连续的. 在 <span class="tex-math">x_{n+1}=\dfrac12\big(x_n+f(x_n)\big)</span> 中令 <span class="tex-math">n\to\infty</span>，得 <span class="tex-math">\lambda=\dfrac12\big(\lambda+f(\lambda)\big)</span>，即 <span class="tex-math">f(\lambda)=\lambda</span>.</p>
</div>

## 三、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">n</span> 阶实方阵 <span class="tex-math">A</span> 的每个元素的绝对值为 2. 证明：当 <span class="tex-math">n\ge3</span> 时， <span class="tex-math tex-display">|A|\le\frac13\cdot2^{n+1}n!.</span></p>
<p><strong>【解答】</strong> 1) 首先，<span class="tex-math">|A|=2^n|A_1|</span>，其中 <span class="tex-math">A_1=\dfrac12A</span>，它的所有元素为 1 或 <span class="tex-math">-1</span>.</p>
<p>2) 当 <span class="tex-math">n=3</span> 时， <span class="tex-math tex-display">\begin{aligned}
|A_1|&amp;=\begin{vmatrix}a_{11}&amp;a_{12}&amp;a_{13}\\a_{21}&amp;a_{22}&amp;a_{23}\\a_{31}&amp;a_{32}&amp;a_{33}\end{vmatrix}\\
&amp;=a_{11}a_{22}a_{33}+a_{12}a_{23}a_{31}+a_{13}a_{21}a_{32}-a_{31}a_{22}a_{13}-a_{32}a_{23}a_{11}-a_{33}a_{21}a_{12}\\
&amp;\triangleq b_1+b_2+b_3+b_4+b_5+b_6.
\end{aligned}</span> 上式 <span class="tex-math">b_i</span> 每项为 <span class="tex-math">\pm1</span>，且六项的乘积为 <span class="tex-math">-1</span>，至少有一个 <span class="tex-math">b_i</span> 为 <span class="tex-math">-1</span>. 从而这六项中至少有两项抵消，故有 <span class="tex-math">|A_1|\le\dfrac13\cdot2\cdot3!</span>. 于是命题对于 <span class="tex-math">n=3</span> 成立.</p>
<p>3) 设此命题对于一切这样的 <span class="tex-math">(n-1)</span> 阶方阵成立，那么对于 <span class="tex-math">n</span> 阶矩阵的情形，将 <span class="tex-math">|A|</span> 按第一行展开，记 1 行 <span class="tex-math">k</span> 列的代数余子式为 <span class="tex-math">M_{1k}</span>，便有 <span class="tex-math tex-display">\begin{aligned}
|A|&amp;=\pm2M_{11}\pm2M_{12}+\cdots\pm2M_{1n}\le2\big(|M_{11}|+|M_{12}|+\cdots+|M_{1n}|\big)\\
&amp;\le2n\cdot\frac13\cdot2^n\cdot(n-1)!=\frac13\cdot2^{n+1}\cdot n!.
\end{aligned}</span></p>
</div>

## 四、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 为区间 <span class="tex-math">(a,b)</span> 上的可导函数. 对于 <span class="tex-math">x_0\in(a,b)</span>，若存在 <span class="tex-math">x_0</span> 的邻域 <span class="tex-math">U</span> 使得任意的 <span class="tex-math">x\in U\setminus\{x_0\}</span>，有 <span class="tex-math tex-display">f(x)&gt;f(x_0)+f'(x_0)(x-x_0),</span> 则称 <span class="tex-math">x_0</span> 为 <span class="tex-math">f(x)</span> 的凹点. 类似地，若存在 <span class="tex-math">x_0</span> 的邻域 <span class="tex-math">U</span> 使得任意的 <span class="tex-math">x\in U\setminus\{x_0\}</span>，有 <span class="tex-math tex-display">f(x)&lt;f(x_0)+f'(x_0)(x-x_0),</span> 则称 <span class="tex-math">x_0</span> 为 <span class="tex-math">f(x)</span> 的凸点. 证明：若 <span class="tex-math">f(x)</span> 为区间 <span class="tex-math">(a,b)</span> 上的可导函数，且不是一次函数，则 <span class="tex-math">f(x)</span> 一定存在凹点或凸点.</p>
<p><strong>【解答】</strong> 因为 <span class="tex-math">f(x)</span> 不是一次函数，故存在 <span class="tex-math">a&lt;x_1&lt;x_2&lt;x_3&lt;b</span>，使得三点 <span class="tex-math tex-display">\big(x_1,f(x_1)\big),\big(x_2,f(x_2)\big),\big(x_3,f(x_3)\big)</span> 不共线. 不妨设 <span class="tex-math">f(x_2)-\left(f(x_1)+\dfrac{f(x_3)-f(x_1)}{x_3-x_1}(x_2-x_1)\right)&gt;0</span>. 令 <span class="tex-math tex-display">g(x)=-\varepsilon(x-x_2)^2+f(x_2)+\frac{f(x_3)-f(x_1)}{x_3-x_1}(x-x_2).</span> 取定 <span class="tex-math">\varepsilon&gt;0</span> 充分小，使得 <span class="tex-math tex-display">g(x_1)&gt;f(x_1),\ g(x_3)&gt;f(x_3).</span> 令 <span class="tex-math">h(x)=g(x)-f(x)</span>，则 <span class="tex-math tex-display">h(x_1)&gt;0,\ h(x_3)&gt;0\ \text{且}\ h(x_2)=0.</span> 令 <span class="tex-math">h(\xi)=\displaystyle\min_{x\in[x_1,x_3]}h(x)</span>，则 <span class="tex-math">h(\xi)\le0,\ \xi\in(x_1,x_3)</span>，且 <span class="tex-math">f'(\xi)=g'(\xi)</span>. 故 <span class="tex-math tex-display">f(x)\le g(x)-h(\xi),\ x\in(x_1,x_3).</span> 注意到 <span class="tex-math">g(x)-h(\xi)</span> 的图像是一个看看向下的抛物线，故对 <span class="tex-math">x\ne\xi</span> 有 <span class="tex-math tex-display">g(x)-h(\xi)&lt;g'(\xi)(x-\xi)+g(\xi)-h(\xi)=f'(\xi)(x-\xi)+f(\xi),</span> 即 <span class="tex-math">f(x)&lt;f'(\xi)(x-\xi)+f(\xi),\ x\in(x_1,x_3)\setminus\{\xi\}</span>.</p>
</div>

## 五、（本题 20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A=\begin{pmatrix}a_{11}&amp;a_{12}&amp;a_{13}\\a_{12}&amp;a_{22}&amp;a_{23}\\a_{13}&amp;a_{23}&amp;a_{33}\end{pmatrix}</span> 为实对称矩阵，<span class="tex-math">A^*</span> 为 <span class="tex-math">A</span> 的伴随矩阵. 记 <span class="tex-math tex-display">f(x_1,x_2,x_3,x_4)=\begin{vmatrix}x_1^2&amp;x_2&amp;x_3&amp;x_4\\-x_2&amp;a_{11}&amp;a_{12}&amp;a_{13}\\-x_3&amp;a_{12}&amp;a_{22}&amp;a_{23}\\-x_4&amp;a_{13}&amp;a_{23}&amp;a_{33}\end{vmatrix}</span> 若 <span class="tex-math">|A|=-12</span>，<span class="tex-math">A</span> 的特征值之和为 1，且 <span class="tex-math">(1,0,-2)^T</span> 为 <span class="tex-math">(A^*-4I)x=0</span> 的一个解. 试给出一正交变换 <span class="tex-math">\begin{pmatrix}x_1\\x_2\\x_3\\x_4\end{pmatrix}=Q\begin{pmatrix}y_1\\y_2\\y_3\\y_4\end{pmatrix}</span> 使得 <span class="tex-math">f(x_1,x_2,x_3,x_4)</span> 化为标准型.</p>
<p><strong>【解答】</strong> 首先 <span class="tex-math tex-display">\begin{aligned}
f(x_1,x_2,x_3,x_4)={}&amp;x_1^2|A|-x_2\begin{vmatrix}-x_2&amp;a_{12}&amp;a_{13}\\-x_3&amp;a_{22}&amp;a_{23}\\-x_4&amp;a_{23}&amp;a_{33}\end{vmatrix}+x_3\begin{vmatrix}-x_2&amp;a_{11}&amp;a_{13}\\-x_3&amp;a_{12}&amp;a_{23}\\-x_4&amp;a_{13}&amp;a_{33}\end{vmatrix}-x_4\begin{vmatrix}-x_2&amp;a_{11}&amp;a_{12}\\-x_3&amp;a_{12}&amp;a_{22}\\-x_4&amp;a_{13}&amp;a_{23}\end{vmatrix}\\
={}&amp;-12x_1^2+(x_1,x_3,x_4)A^*\begin{pmatrix}x_2\\x_3\\x_4\end{pmatrix}.
\end{aligned}</span> 由此 <span class="tex-math">f(x_1,x_2,x_3,x_4)</span> 为关于 <span class="tex-math">x_1,x_2,x_3,x_4</span> 的二次型.</p>
<p>其次，由 <span class="tex-math">(A^*-4I)x=0</span> 得 <span class="tex-math">\big(|A|I-4A\big)x=0</span>，即 <span class="tex-math">(A+3I)x=0</span>.</p>
<p>故由 <span class="tex-math">(1,0,-2)^T</span> 为 <span class="tex-math">(A^*-4I)x=0</span> 的一个解知，<span class="tex-math">A</span> 有特征值 <span class="tex-math">-3</span>. 现在设 <span class="tex-math">A</span> 的特征值为 <span class="tex-math">\lambda_1,\lambda_2,-3</span>，于是由 <span class="tex-math">|A|=-12</span> 及 <span class="tex-math">A</span> 的特征值之和为 1，得方程组 <span class="tex-math tex-display">\lambda_1+\lambda_2-3=1,\ 3\lambda_1\lambda_2=-12,</span> 得 <span class="tex-math">\lambda_1=\lambda_2=2</span>. 所以 <span class="tex-math">A</span> 的特征值为 <span class="tex-math">2,2,-3</span>. 结果，对应特征值 <span class="tex-math">-3.</span> 的特征空间 <span class="tex-math">V_{-3}</span> 的维数为 1，对应特征值 2 的特征空间的维数 <span class="tex-math">V_2</span> 为 2. 注意到 <span class="tex-math">(1,0,-2)^T</span> 是 <span class="tex-math">A</span> 对应于特征值 <span class="tex-math">-3.</span> 的一个特征向量，因此它是 <span class="tex-math">V_{-3}</span> 的基. 求解下列现象方程组的基础解系：<span class="tex-math">t_1-2t_3=0</span>，得到正交基础解： <span class="tex-math tex-display">\alpha=(0,1,0)^T,\ \beta=\left(\frac{2}{\sqrt5},0,\frac{1}{\sqrt5}\right)^T,</span> 且令 <span class="tex-math">\gamma=\left(\dfrac{1}{\sqrt5},0,\dfrac{-2}{\sqrt5}\right)^T</span>，则 <span class="tex-math">\alpha,\beta</span> 为 <span class="tex-math">V_2</span> 的标准正交基，<span class="tex-math">\alpha,\beta,\gamma</span> 为 <span class="tex-math">R^3</span> 的标准正交基.</p>
<p>事实上，因为 <span class="tex-math">A</span> 为实对称矩阵，<span class="tex-math">V_2=V_3^{\perp}</span>，它是唯一的，维数为 2. 现在 <span class="tex-math">A</span> 可写成 <span class="tex-math tex-display">A=P\begin{pmatrix}2&amp;0&amp;0\\0&amp;2&amp;0\\0&amp;0&amp;-3\end{pmatrix}P^{-1},</span> 其中 <span class="tex-math">P=\begin{pmatrix}0&amp;\dfrac{2}{\sqrt5}&amp;\dfrac{1}{\sqrt5}\\[2mm]1&amp;0&amp;0\\[1mm]0&amp;\dfrac{1}{\sqrt5}&amp;-\dfrac{2}{\sqrt5}\end{pmatrix}</span>. 从而得 <span class="tex-math tex-display">A=\begin{pmatrix}1&amp;0&amp;2\\0&amp;2&amp;0\\2&amp;0&amp;-2\end{pmatrix},\ A^{-1}=P\begin{pmatrix}1/2&amp;0&amp;0\\0&amp;1/2&amp;0\\2&amp;0&amp;-1/3\end{pmatrix}P^T,</span> <span class="tex-math tex-display">A^*=|A|A^{-1}=-12P\begin{pmatrix}1/2&amp;0&amp;0\\0&amp;1/2&amp;0\\2&amp;0&amp;-1/3\end{pmatrix}P^T=P\begin{pmatrix}-6&amp;0&amp;0\\0&amp;-6&amp;0\\2&amp;0&amp;4\end{pmatrix}P^T.</span> 令 <span class="tex-math">Q=\begin{pmatrix}1&amp;0\\0&amp;P\end{pmatrix}</span>， <span class="tex-math tex-display">\begin{pmatrix}x_1\\x_2\\x_3\\x_4\end{pmatrix}=Q\begin{pmatrix}y_1\\y_2\\y_3\\y_4\end{pmatrix}\text{，则由 $P$ 为正交矩阵知}\begin{pmatrix}x_1\\x_2\\x_3\\x_4\end{pmatrix}=Q\begin{pmatrix}y_1\\y_2\\y_3\\y_4\end{pmatrix}\text{为正交变换，其中}</span> <span class="tex-math tex-display">Q=\begin{pmatrix}1&amp;0&amp;0&amp;0\\0&amp;0&amp;2/\sqrt5&amp;1/\sqrt5\\0&amp;1&amp;0&amp;0\\0&amp;0&amp;1/\sqrt5&amp;-2/\sqrt5\end{pmatrix}</span> 它使得 <span class="tex-math tex-display">\begin{aligned}
f(x_1,x_2,x_3,x_4)&amp;=-12x_1^2+(x_1,x_3,x_4)P\begin{pmatrix}-6&amp;0&amp;0\\0&amp;-6&amp;0\\2&amp;0&amp;4\end{pmatrix}P^T\begin{pmatrix}x_2\\x_3\\x_4\end{pmatrix}\\
&amp;=-12y_1^2-6y_2^2-6y_3^2+4y_4^2.
\end{aligned}</span> 为 <span class="tex-math">f(x_1,x_2,x_3,x_4)</span> 的标准型.</p>
</div>

## 六、（本题 20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">R</span> 为实数域，<span class="tex-math">n</span> 为给定的自然数，<span class="tex-math">A</span> 表示所有 <span class="tex-math">n</span> 次首一实系数多项式组成的几何. 证明： <span class="tex-math tex-display">\inf_{b\in R,\,a&gt;0,\,P(x)\in A}\frac{\displaystyle\int_b^{b+a}|P(x)|\,\mathrm{d}x}{a^{n+1}}&gt;0.</span></p>
<p><strong>【解答】</strong> 我们证明对任意 <span class="tex-math">n</span> 次首一实系数多项式，都有 <span class="tex-math">\displaystyle\int_b^{b+a}|P(x)|\,\mathrm{d}x\ge c_na^{n+1}</span>，其中 <span class="tex-math">c_n</span> 满足 <span class="tex-math">c_0=1,\ c_n=\dfrac{n}{2^{n+1}}c_{n-1},\ n\ge0</span>. 对 <span class="tex-math">n</span> 用数学归纳法. <span class="tex-math">n=0,\ P(x)=1</span>，则 <span class="tex-math tex-display">\int_b^{b+a}|P(x)|\,\mathrm{d}x=a\ge c_0a,</span> 结论成立. 设结论在 <span class="tex-math">k\le n-1</span> 时成立. 设 <span class="tex-math">P(x)</span> 是 <span class="tex-math">n</span> 次首一实系数多项式，则对任意给定的 <span class="tex-math">a&gt;0</span>， <span class="tex-math tex-display">Q(x)=\frac{2}{na}\left(P\left(x+\frac a2\right)-P(x)\right)</span> 是一个 <span class="tex-math">(n-1)</span> 次首一多项式，由归纳法假设，有 <span class="tex-math">\displaystyle\int_b^{b+a/2}|Q(x)|\,\mathrm{d}x\ge\frac{c_{n-1}}{2^n}a^n</span>. 由此推出 <span class="tex-math tex-display">\begin{aligned}
\int_b^{b+a}|P(x)|\,\mathrm{d}x&amp;=\int_b^{b+a/2}\left(|P(x)|+\left|P\left(x+\frac a2\right)\right|\right)\,\mathrm{d}x\\
&amp;\ge\int_b^{b+a/2}\left|P\left(x+\frac a2\right)-P(x)\right|\,\mathrm{d}x=\frac{na}{2}\int_b^{b+a/2}|Q(x)|\,\mathrm{d}x\ge\frac{na}{2}c_{n-1}\left(\frac a2\right)^n=c_na^{n+1}.
\end{aligned}</span></p>
</div>
