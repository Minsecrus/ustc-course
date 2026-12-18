---
title: "第 11 届全国大学生数学竞赛决赛（非数学类）试卷及参考解答"
---

# 第 11 届全国大学生数学竞赛决赛（非数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-11-final-nonmath) / [答案](/math/cmc/cmc-11-final-nonmath-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-11-final-nonmath-with-answers.pdf) · [⬇️ 下载 PDF（100 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-11-final-nonmath-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-11-final-nonmath/cmc-11-final-nonmath.tex) · [🗂️ 原合集（第 83-84 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 413-419 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、填空题（本题满分 30 分，每小题 6 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>极限 <span class="tex-math">\displaystyle\lim_{x\to\frac{\pi}{2}}\frac{(1-\sqrt{\sin x})(1-\sqrt[3]{\sin x})\cdots(1-\sqrt[n]{\sin x})}{(1-\sin x)^{n-1}}=\underline{\hspace{2cm}}</span>.</p>
<p><strong>【解答】</strong> 由等价无穷小， <span class="tex-math tex-display">\begin{aligned}
\lim_{x\to\frac{\pi}{2}}\frac{1-\sqrt[k]{\sin x}}{1-\sin x}
&amp;=\lim_{x\to\frac{\pi}{2}}\frac{1-\sqrt[k]{1+(\sin x-1)}}{1-\sin x}\\
&amp;=-\lim_{x\to\frac{\pi}{2}}\frac{\frac{1}{k}(\sin x-1)}{1-\sin x}=\frac{1}{k}
\end{aligned}</span> 故由极限的乘法法则，得 <span class="tex-math tex-display">\begin{aligned}
\text{原式}&amp;=\lim_{x\to\frac{\pi}{2}}\frac{1-\sqrt{\sin x}}{1-\sin x}\,\frac{1-\sqrt[3]{\sin x}}{1-\sin x}\cdot\cdots\cdot\frac{1-\sqrt[n]{\sin x}}{1-\sin x}\\
&amp;=\frac{1}{2}\cdot\frac{1}{3}\cdot\cdots\cdot\frac{1}{n}=\frac{1}{n!}
\end{aligned}</span></p>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>设函数 <span class="tex-math">y=f(x)</span> 由方程 <span class="tex-math">3x-y=2\arctan(y-2x)</span> 所确定，则曲线 <span class="tex-math">y=f(x)</span> 在点 <span class="tex-math">P\left(1+\dfrac{\pi}{2},\,3+\pi\right)</span> 处的切线方程为<span class="blank"></span>.</p>
<p><strong>【解答】</strong> 对方程 <span class="tex-math">3x-y=2\arctan(y-2x)</span> 两边求导，得 <span class="tex-math tex-display">3-y'=2\,\frac{y'-2}{1+(y-2x)^2}</span> 将点 <span class="tex-math">P</span> 的坐标代入，得曲线 <span class="tex-math">y=f(x)</span> 在 <span class="tex-math">P</span> 点的切线斜率为 <span class="tex-math">y'=\dfrac{5}{2}</span>. 因此，切线方程为 <span class="tex-math">y-(3+\pi)=\dfrac{5}{2}\left(x-1-\dfrac{\pi}{2}\right)</span>，即 <span class="tex-math">y=\dfrac{5}{2}x+\dfrac{1}{2}-\dfrac{\pi}{4}</span>.</p>
</dd>
<dt><span>3、</span></dt>
<dd>
<p>设平面曲线 <span class="tex-math">L</span> 的方程为 <span class="tex-math">Ax^2+By^2+Cxy+Dx+Ey+F=0</span>，且通过五个点 <span class="tex-math">P_1(-1,0)</span>，<span class="tex-math">P_2(0,-1)</span>，<span class="tex-math">P_3(0,1)</span>，<span class="tex-math">P_4(2,-1)</span> 和 <span class="tex-math">P_5(2,1)</span>，则 <span class="tex-math">L</span> 上任意两点之间的直线距离最大值为<span class="blank"></span>.</p>
<p><strong>【解答】</strong> 将所给点的坐标代入方程得 <span class="tex-math tex-display">\begin{cases}
A-D+F=0\\
B-E+F=0\\
B+E+F=0\\
4A+B-2C+2D-E+F=0\\
4A+B+2C+2D+E+F=0
\end{cases}</span> 解得曲线 <span class="tex-math">L</span> 的方程为 <span class="tex-math">x^2+3y^2-2x-3=0</span>，其标准型为 <span class="tex-math">\dfrac{(x-1)^2}{4}+\dfrac{y^2}{4/3}=1</span>. 因此曲线 <span class="tex-math">L</span> 上两点间的最长直线距离为 4.</p>
</dd>
<dt><span>4、</span></dt>
<dd>
<p>设 <span class="tex-math">f(x)=\left(x^2+2x-3\right)^n\arctan^2\dfrac{x}{3}</span>，其中 <span class="tex-math">n</span> 为正整数，则 <span class="tex-math">f^{(n)}(-3)=\underline{\hspace{2cm}}</span>.</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">g(x)=(x-1)^n\arctan^2\dfrac{x}{3}</span>，则 <span class="tex-math">f(x)=(x+3)^n g(x)</span>. 利用莱布尼兹法则，可得 <span class="tex-math tex-display">f^{(n)}(x)=n!\,g(x)+\sum_{k=0}^{n-1}C_n^k\left[(x+3)^n\right]^{(k)}g^{(n-k)}(x)</span> 所以 <span class="tex-math">f^{(n)}(-3)=n!\,g(-3)=(-1)^n4^{n-2}n!\,\pi^2</span>.</p>
</dd>
<dt><span>5、</span></dt>
<dd>
<p>设函数 <span class="tex-math">f(x)</span> 的导数 <span class="tex-math">f'(x)</span> 在 <span class="tex-math">[0,1]</span> 上连续，<span class="tex-math">f(0)=f(1)=0</span>，且满足 <span class="tex-math tex-display">\int_0^1\left[f'(x)\right]^2\,\mathrm{d}x-8\int_0^1 f(x)\,\mathrm{d}x+\frac{4}{3}=0</span> 则 <span class="tex-math">f(x)=\underline{\hspace{3cm}}</span>.</p>
<p><strong>【解答】</strong> 因为 <span class="tex-math">\displaystyle\int_0^1 f(x)\,\mathrm{d}x=-\int_0^1 xf'(x)\,\mathrm{d}x</span>，<span class="tex-math">\displaystyle\int_0^1 f'(x)\,\mathrm{d}x=0</span> 且 <span class="tex-math tex-display">\int_0^1\left(4x^2-4x+1\right)\,\mathrm{d}x=\frac{1}{3}</span> 所以 <span class="tex-math tex-display">\begin{aligned}
&amp;\int_0^1 f'^2(x)\,\mathrm{d}x-8\int_0^1 f(x)\,\mathrm{d}x+\frac{4}{3}\\
={}&amp;\int_0^1\left[f'^2(x)+8xf'(x)-4f'(x)+\left(16x^2-16x+4\right)\right]\,\mathrm{d}x\\
={}&amp;\int_0^1\left[f'(x)+4x-2\right]^2\,\mathrm{d}x=0
\end{aligned}</span> 因此 <span class="tex-math">f'(x)=2-4x</span>，<span class="tex-math">f(x)=2x-2x^2+C</span>. 由 <span class="tex-math">f(0)=0</span> 得 <span class="tex-math">C=0</span>. 因此 <span class="tex-math">f(x)=2x-2x^2</span>.</p>
</dd>
</dl>
</div>

## 二、（12 分）

<div class="exam-body" v-pre>
<p>求极限 <span class="tex-math">\displaystyle\lim_{n\to\infty}\sqrt{n}\left(1-\sum_{k=1}^{n}\frac{1}{n+\sqrt{k}}\right)</span>.</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">a_n=\sqrt{n}\left(1-\displaystyle\sum_{k=1}^{n}\frac{1}{n+\sqrt{k}}\right)</span>，则 <span class="tex-math tex-display">a_n=\sqrt{n}\sum_{k=1}^{n}\left(\frac{1}{n}-\frac{1}{n+\sqrt{k}}\right)=\sum_{k=1}^{n}\frac{\sqrt{k}}{\sqrt{n}(n+\sqrt{k})}\le\frac{1}{n\sqrt{n}}\sum_{k=1}^{n}\sqrt{k}</span> 因为 <span class="tex-math">\displaystyle\sum_{k=1}^{n}\sqrt{k}\le\sum_{k=1}^{n}\int_k^{k+1}\sqrt{x}\,\mathrm{d}x=\int_1^{n+1}\sqrt{x}\,\mathrm{d}x=\frac{2}{3}\left((n+1)\sqrt{n+1}-1\right)</span>，所以 <span class="tex-math tex-display">a_n&lt;\frac{2}{3}\cdot\frac{(n+1)\sqrt{n+1}}{n\sqrt{n}}=\frac{2}{3}\left(1+\frac{1}{n}\right)\sqrt{1+\frac{1}{n}}</span> 又 <span class="tex-math">\displaystyle\sum_{k=1}^{n}\sqrt{k}\ge\sum_{k=1}^{n}\int_{k-1}^{k}\sqrt{x}\,\mathrm{d}x=\int_0^n\sqrt{x}\,\mathrm{d}x=\frac{2}{3}n\sqrt{n}</span>，得 <span class="tex-math tex-display">a_n\ge\frac{1}{\sqrt{n}(n+\sqrt{n})}\sum_{k=1}^{n}\sqrt{k}\ge\frac{2}{3}\cdot\frac{n}{n+\sqrt{n}}</span> 于是可得 <span class="tex-math tex-display">\frac{2}{3}\cdot\frac{n}{n+\sqrt{n}}\le a_n&lt;\frac{2}{3}\left(1+\frac{1}{n}\right)\sqrt{1+\frac{1}{n}}</span> 故由夹逼准则，得 <span class="tex-math tex-display">\lim_{n\to\infty}\sqrt{n}\left(1-\sum_{k=1}^{n}\frac{1}{n+\sqrt{k}}\right)=\lim_{n\to\infty}a_n=\frac{2}{3}</span></p>
</div>

## 三、（12 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">F(x_1,x_2,x_3)=\displaystyle\int_0^{2\pi}f\left(x_1+x_3\cos\varphi,\,x_2+x_3\sin\varphi\right)\,\mathrm{d}\varphi</span>，其中 <span class="tex-math">f(u,v)</span> 具有二阶连续偏导数. 已知 <span class="tex-math tex-display">\frac{\partial F}{\partial x_i}=\int_0^{2\pi}\frac{\partial}{\partial x_i}\left[f\left(x_1+x_3\cos\varphi,\,x_2+x_3\sin\varphi\right)\right]\,\mathrm{d}\varphi,</span> <span class="tex-math tex-display">\frac{\partial^2 F}{\partial x_i^2}=\int_0^{2\pi}\frac{\partial^2}{\partial x_i^2}\left[f\left(x_1+x_3\cos\varphi,\,x_2+x_3\sin\varphi\right)\right]\,\mathrm{d}\varphi,\quad i=1,2,3</span> 试求 <span class="tex-math">x_3\left(\dfrac{\partial^2F}{\partial x_1^2}+\dfrac{\partial^2F}{\partial x_2^2}-\dfrac{\partial^2F}{\partial x_3^2}\right)-\dfrac{\partial F}{\partial x_3}</span> 并要求化简.</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">u=x_1+x_3\cos\varphi,\ v=x_2+x_3\sin\varphi</span>，利用复合函数求偏导法则易知 <span class="tex-math tex-display">\begin{aligned}
&amp;\frac{\partial f}{\partial x_1}=\frac{\partial f}{\partial u},\quad \frac{\partial f}{\partial x_2}=\frac{\partial f}{\partial v},\quad \frac{\partial f}{\partial x_3}=\cos\varphi\frac{\partial f}{\partial u}+\sin\varphi\frac{\partial f}{\partial v},\\
&amp;\frac{\partial^2 f}{\partial x_1^2}=\frac{\partial^2 f}{\partial u^2},\quad \frac{\partial^2 f}{\partial x_2^2}=\frac{\partial^2 f}{\partial v^2},\\
&amp;\frac{\partial^2 f}{\partial x_3^2}=\frac{\partial^2 f}{\partial u^2}\cos^2\varphi+\frac{\partial^2 f}{\partial u\partial v}\sin 2\varphi+\frac{\partial^2 f}{\partial v^2}\sin^2\varphi
\end{aligned}</span> 所以 <span class="tex-math tex-display">\begin{aligned}
&amp;x_3\left(\frac{\partial^2F}{\partial x_1^2}+\frac{\partial^2F}{\partial x_2^2}-\frac{\partial^2F}{\partial x_3^2}\right)\\
={}&amp;x_3\biggl[\int_0^{2\pi}\frac{\partial^2 f}{\partial u^2}\,\mathrm{d}\varphi+\int_0^{2\pi}\frac{\partial^2 f}{\partial v^2}\,\mathrm{d}\varphi\\
&amp;\qquad-\int_0^{2\pi}\left(\frac{\partial^2 f}{\partial u^2}\cos^2\varphi+\frac{\partial^2 f}{\partial u\partial v}\sin 2\varphi+\frac{\partial^2 f}{\partial v^2}\sin^2\varphi\right)\,\mathrm{d}\varphi\biggr]\\
={}&amp;x_3\int_0^{2\pi}\left(\frac{\partial^2 f}{\partial u^2}\sin^2\varphi-\frac{\partial^2 f}{\partial u\partial u}\sin 2\varphi+\frac{\partial^2 f}{\partial v^2}\cos^2\varphi\right)\,\mathrm{d}\varphi
\end{aligned}</span> 又由于 <span class="tex-math">\displaystyle\frac{\partial F}{\partial x_3}=\int_0^{2\pi}\left(\cos\varphi\frac{\partial f}{\partial u}+\sin\varphi\frac{\partial f}{\partial v}\right)\,\mathrm{d}\varphi</span>，利用分部积分，得 <span class="tex-math tex-display">\begin{aligned}
\frac{\partial F}{\partial x_3}={}&amp;-\int_0^{2x}\sin\varphi\left(\frac{\partial^2 f}{\partial u^2}\frac{\partial u}{\partial\varphi}+\frac{\partial^2 f}{\partial u\partial v}\frac{\partial v}{\partial\varphi}\right)\,\mathrm{d}\varphi\\
&amp;+\int_0^{2\pi}\cos\varphi\left(\frac{\partial^2 f}{\partial u\partial v}\frac{\partial u}{\partial\varphi}+\frac{\partial^2 f}{\partial v^2}\frac{\partial v}{\partial\varphi}\right)\,\mathrm{d}\varphi\\
={}&amp;x_3\int_0^{2\pi}\left(\frac{\partial^2 f}{\partial u^2}\sin^2\varphi-\frac{1}{2}\sin 2\varphi\frac{\partial^2 f}{\partial u\partial v}\right)\,\mathrm{d}\varphi\\
&amp;-x_3\int_0^{2n}\left(\frac{1}{2}\sin 2\varphi\frac{\partial^2 f}{\partial u\partial v}-\cos^2\varphi\frac{\partial^2 f}{\partial v^2}\right)\,\mathrm{d}\varphi\\
={}&amp;x_3\int_0^{2\pi}\left(\frac{\partial^2 f}{\partial u^2}\sin^2\varphi-\frac{\partial^2 f}{\partial u\partial v}\sin 2\varphi+\frac{\partial^2 f}{\partial v^2}\cos^2\varphi\right)\,\mathrm{d}\varphi
\end{aligned}</span> （以上两式中的 <span class="tex-math">\dfrac{\partial^2 f}{\partial u\partial u}</span> 与积分上限 <span class="tex-math">2x</span>、<span class="tex-math">2n</span> 原文如此。）</p>
<p>所以 <span class="tex-math">x_3\left(\dfrac{\partial^2F}{\partial x_1^2}+\dfrac{\partial^2F}{\partial x_2^2}-\dfrac{\partial^2F}{\partial x_3^2}\right)-\dfrac{\partial F}{\partial x_3}=0</span>.</p>
</div>

## 四、（10 分）

<div class="exam-body" v-pre>
<p>函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 上具有连续导数，且 <span class="tex-math tex-display">\int_0^1 f(x)\,\mathrm{d}x=\frac{5}{2},\quad\int_0^1 xf(x)\,\mathrm{d}x=\frac{3}{2}</span> 证明：存在 <span class="tex-math">\xi\in(0,1)</span>，使得 <span class="tex-math">f'(\xi)=3</span>.</p>
<p><strong>【解答】</strong> <strong>【思路一】</strong>考虑积分 <span class="tex-math">\displaystyle\int_0^1 x(1-x)\left[3-f'(x)\right]\,\mathrm{d}x</span>. 利用分部积分及题设条件，得 <span class="tex-math tex-display">\begin{aligned}
&amp;\int_0^1 x(1-x)\left[3-f'(x)\right]\,\mathrm{d}x\\
={}&amp;x(1-x)\bigl[3x-f(x)\bigr]_0^1-\int_0^1(1-2x)[3x-f(x)]\,\mathrm{d}x\\
={}&amp;\int_0^1 3x(2x-1)\,\mathrm{d}x+\int_0^1(1-2x)f(x)\,\mathrm{d}x\\
={}&amp;\left(2x^3-\frac{3}{2}x^2\right)\bigg|_0^1+\int_0^1 f(x)\,\mathrm{d}x-2\int_0^1 xf(x)\,\mathrm{d}x\\
={}&amp;2-\frac{3}{2}+\frac{5}{2}-3=0
\end{aligned}</span> 根据积分中值定理，存在 <span class="tex-math">\xi\in(0,1)</span>，使得 <span class="tex-math">\xi(1-\xi)\left[3-f'(\xi)\right]=0</span>，即 <span class="tex-math tex-display">f'(\xi)=3.</span></p>
<p><strong>【思路二】</strong>由定积分的分部积分法，有 <span class="tex-math tex-display">\int_0^1 f(x)\,\mathrm{d}x=xf(x)\Big|_0^1-\int_0^1 xf'(x)\,\mathrm{d}x=\frac{5}{2}\qquad(*)</span> <span class="tex-math tex-display">\int_0^1 xf(x)\,\mathrm{d}x=\frac{1}{2}f(x)\cdot x^2\bigg|_0^1-\frac{1}{2}\int_0^1 x^2f'(x)\,\mathrm{d}x=\frac{3}{2}\qquad(**)</span> 用 <span class="tex-math">(*)\times\dfrac{1}{2}-(**)</span>，得 <span class="tex-math tex-display">\begin{aligned}
&amp;\frac{1}{2}\int_0^1 f(x)\,\mathrm{d}x-\int_0^1 xf(x)\,\mathrm{d}x\\
={}&amp;-\frac{1}{2}\int_0^1 xf'(x)\,\mathrm{d}x+\frac{1}{2}\int_0^1 x^2f'(x)\,\mathrm{d}x=-\frac{1}{4}
\end{aligned}</span> 整理得 <span class="tex-math tex-display">\int_0^1 f'(x)x(x-1)\,\mathrm{d}x=-\frac{1}{2}</span> 由于 <span class="tex-math">f'(x)</span> 连续，而 <span class="tex-math">x(x-1)</span> 在 <span class="tex-math">[0,1]</span> 上不改变符号，故由第一积分中值定理知，存在 <span class="tex-math">\xi\in(0,1)</span>，使得 <span class="tex-math tex-display">f'(\xi)\int_0^1\left(x^2-x\right)\,\mathrm{d}x=-\frac{1}{2}</span> 其中 <span class="tex-math">\displaystyle\int_0^1\left(x^2-x\right)\,\mathrm{d}x=-\frac{1}{6}</span>，即 <span class="tex-math">f'(\xi)=3</span> 成立.</p>
</div>

## 五、（12 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">B_1,B_2,\cdots,B_{2021}</span> 为空间 <span class="tex-math">\mathbf{R}^3</span> 中半径不为零的 2021 个球，<span class="tex-math">A=(a_{ij})</span> 为 2021 阶方阵，其 <span class="tex-math">(i,j)</span> 元 <span class="tex-math">a_{ij}</span> 为球 <span class="tex-math">B_i</span> 与 <span class="tex-math">B_j</span> 相交部分的体积. 证明：行列式 <span class="tex-math">|E+A|&gt;1</span>，其中 <span class="tex-math">E</span> 为单位矩阵.</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">\Omega</span> 为以原点 <span class="tex-math">O</span> 为球心且包含 <span class="tex-math">B_1,B_2,\cdots,B_{2021}</span> 在内的球，考察二次型 <span class="tex-math">f=\displaystyle\sum_{i=1}^{2021}\sum_{j=1}^{2011}a_{ij}z_iz_j</span>. 注意到 <span class="tex-math tex-display">a_{ij}=\iiint_\Omega\chi_i(t,u,v)\chi_j(t,u,v)\,\mathrm{d}t\,\mathrm{d}u\,\mathrm{d}v</span> 其中 <span class="tex-math">\chi_i(t,u,v)</span> 的定义为 <span class="tex-math">\chi_i(t,u,v)=\begin{cases}1, &amp; (t,u,v)\in B_i\\ 0, &amp; (t,u,v)\in\Omega\setminus B_i\end{cases}</span> 于是有 <span class="tex-math tex-display">\begin{aligned}
f&amp;=\sum_{i=1}^{2021}\sum_{j=1}^{201}a_{ij}z_iz_j\\
&amp;=\sum_{i=1}^{2011}\sum_{j=1}^{2021}\iiint\left[\chi_i(t,u,v)z_i\right]\left[\chi_j(t,u,v)z_j\right]\,\mathrm{d}t\,\mathrm{d}u\,\mathrm{d}v\\
&amp;=\iiint_\Omega\sum_{i=1}^{2021}\left[\chi_i(t,u,v)z_i\right]^2\,\mathrm{d}t\,\mathrm{d}u\,\mathrm{d}v\ge 0
\end{aligned}</span> （上式及二次型定义中求和上限 2011、201 原文如此。）</p>
<p>另一方面，存在正交变换 <span class="tex-math">Z=PY</span> 使得 <span class="tex-math">f</span> 化为 <span class="tex-math tex-display">f=\lambda_1y_1^2+\lambda_2y_2^2+\cdots+\lambda_{2021}y_{2021}^2</span> 其中 <span class="tex-math">\lambda_1,\lambda_2,\cdots,\lambda_{2021}</span> 为 <span class="tex-math">A</span> 的全部特征值. 因为二次型 <span class="tex-math">f\ge 0</span>，所以 <span class="tex-math">A</span> 的特征值 <span class="tex-math">\lambda_i\ge 0,\ (i=1,2,\cdots,2021)</span>. 于是 <span class="tex-math tex-display">\begin{aligned}
|E+A|&amp;=\left|P^{-1}(E+A)P\right|\\
&amp;=(1+\lambda_1)(1+\lambda_2)\cdots(1+\lambda_{2021})\ge 1.
\end{aligned}</span> 注意到 <span class="tex-math">A</span> 不是零矩阵，所以至少有一个特征值 <span class="tex-math">\lambda_i&gt;0</span>，故 <span class="tex-math">|E+A|&gt;1</span>.</p>
</div>

## 六、（12 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\Omega</span> 是由光滑的简单封闭曲面 <span class="tex-math">\Sigma</span> 围成的有界闭区域，函数 <span class="tex-math">f(x,y,z)</span> 在 <span class="tex-math">\Omega</span> 上具有连续二阶偏导数，且 <span class="tex-math">f(x,y,z)\big|_{(x,y,z)\in\Sigma}=0</span>. 记 <span class="tex-math">\nabla f</span> 为 <span class="tex-math">f(x,y,z)</span> 的梯度，并令 <span class="tex-math tex-display">\Delta f=\frac{\partial^2 f}{\partial x^2}+\frac{\partial^2 f}{\partial y^2}+\frac{\partial^2 f}{\partial z^2}.</span> 证明：对任意常数 <span class="tex-math">C&gt;0</span>，恒有 <span class="tex-math tex-display">C\iiint_\Omega f^2\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z+\frac{1}{C}\iiint_\Omega(\Delta f)^2\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z\ge 2\iiint_\Omega|\nabla f|^2\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z</span></p>
<p><strong>【解答】</strong> 首先利用 Gauss 公式，得 <span class="tex-math tex-display">\iint_\Sigma f\frac{\partial f}{\partial x}\,\mathrm{d}y\,\mathrm{d}z+f\frac{\partial f}{\partial y}\,\mathrm{d}z\,\mathrm{d}x+f\frac{\partial f}{\partial z}\,\mathrm{d}x\,\mathrm{d}y=\iiint_\Omega\left(f\Delta f+|\nabla f|^2\right)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z</span> 其中 <span class="tex-math">\Sigma</span> 取外侧. 因为 <span class="tex-math">f(x,y,z)\big|_{(x,y,z)\in\Sigma}=0</span>，所以上式左端等于零. 利用 Cauchy 不等式，得 <span class="tex-math tex-display">\begin{aligned}
\iiint_\Omega|\nabla f|^2\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z&amp;=-\iiint_\Omega(f\Delta f)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z\\
&amp;\le\left(\iiint_\Omega f^2\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z\right)^{1/2}\left(\iiint_\Omega(\Delta f)^2\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z\right)^{1/2}
\end{aligned}</span> 故对任意常数 <span class="tex-math">C&gt;0</span>，恒有（利用均值不等式） <span class="tex-math tex-display">\begin{aligned}
&amp;C\iiint_\Omega f^2\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z+\frac{1}{C}\iiint_\Omega(\Delta f)^2\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z\\
\ge{}&amp;2\left(\iiint_\Omega f^2\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z\right)^{1/2}\left(\iiint_\Omega(\Delta f)^2\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z\right)^{1/2}\\
\ge{}&amp;2\iiint_\Omega|\nabla f|^2\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z
\end{aligned}</span></p>
</div>

## 七、（12 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\{u_n\}</span> 是正数列，满足 <span class="tex-math">\dfrac{u_{n+1}}{u_n}=1-\dfrac{\alpha}{n}+O\left(\dfrac{1}{n^\beta}\right)</span>，其中常数 <span class="tex-math">\alpha&gt;0,\ \beta&gt;1</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对于 <span class="tex-math">v_n=n^\alpha u_n</span>，判断级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\ln\frac{v_{n+1}}{v_n}</span> 的敛散性；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>讨论级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}u_n</span> 的敛散性.</p>
</dd>
</dl>
<p>[注：设数列 <span class="tex-math">\{a_n\},\{b_n\}</span> 满足 <span class="tex-math">\lim\limits_{n\to\infty}a_n=0,\ \lim\limits_{n\to\infty}b_n=0</span>，则 <span class="tex-math">a_n=O(b_n)\Leftrightarrow</span> 存在常数 <span class="tex-math">M&gt;0</span> 及正整数 <span class="tex-math">N</span>，使得 <span class="tex-math">|a_n|\le M|b_n|</span> 对任意 <span class="tex-math">n&gt;N</span> 成立.]</p>
<p><strong>【解答】</strong> (1) 注意到 <span class="tex-math tex-display">\begin{aligned}
\ln\frac{v_{n+1}}{v_n}&amp;=\alpha\ln\left(1+\frac{1}{n}\right)+\ln\frac{u_{n+1}}{u_n}\\
&amp;=\left(\frac{\alpha}{n}+O\left(\frac{1}{n^2}\right)\right)+\left(-\frac{\alpha}{n}+\frac{\alpha^2}{n^2}+O\left(\frac{1}{n^\beta}\right)\right)=O\left(\frac{1}{n^\gamma}\right)
\end{aligned}</span> 其中 <span class="tex-math">\gamma=\min\{2,\beta\}&gt;1</span>，故存在常数 <span class="tex-math">C&gt;0</span> 及正整数 <span class="tex-math">N</span>，使得 <span class="tex-math tex-display">\left|\ln\frac{v_{n+1}}{v_n}\right|\le C\left|\frac{1}{n^\gamma}\right|</span> 对任意 <span class="tex-math">n&gt;N</span> 成立，所以级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\ln\frac{v_{n+1}}{v_n}</span> 收敛.</p>
<p>(2) 因为 <span class="tex-math">\displaystyle\sum_{k=1}^{n}\ln\frac{v_{k+1}}{v_k}=\ln v_{n+1}-\ln v_1</span>，所以由 (1) 的结论可知，极限 <span class="tex-math">\lim\limits_{n\to\infty}\ln v_n</span> 存在. 令 <span class="tex-math">\lim\limits_{n\to\infty}\ln v_n=a</span>，则 <span class="tex-math">\lim\limits_{n\to\infty}v_n=e^a&gt;0</span>，即 <span class="tex-math">\lim\limits_{n\to\infty}\dfrac{u_n}{1/n^\alpha}=e^a&gt;0</span>. 根据正项级数的比较判别法，级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}u_n</span> 当 <span class="tex-math">\alpha&gt;1</span> 时收敛，当 <span class="tex-math">\alpha\le 1</span> 时发散.</p>
</div>
