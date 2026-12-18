---
title: "第 8 届全国大学生数学竞赛决赛（非数学类）试卷及参考解答"
---

# 第 8 届全国大学生数学竞赛决赛（非数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-08-final-nonmath) / [答案](/math/cmc/cmc-08-final-nonmath-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-08-final-nonmath-with-answers.pdf) · [⬇️ 下载 PDF（107 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-08-final-nonmath-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-08-final-nonmath/cmc-08-final-nonmath.tex) · [🗂️ 原合集（第 77-78 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 397-403 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、填空题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>过单叶双曲面 <span class="tex-math">\dfrac{x^2}{4}+\dfrac{y^2}{2}-2z^2=1</span> 和球面 <span class="tex-math">x^2+y^2+z^2=4</span> 的交线且与直线 <span class="tex-math">\begin{cases}x=0,\\ 3y+z=0\end{cases}</span> 垂直的平面方程为<span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">y-3z=0</span>.</p>
<p>【思路一】：取 <span class="tex-math">x=0</span>，则有 <span class="tex-math">\begin{cases}y^2-4z^2=2\\ y^2+z^2=4\end{cases}</span>，解该方程组，得 <span class="tex-math">5z^2=2\Rightarrow z=\pm\sqrt{\dfrac25}</span>，代入第二个方程，得 <span class="tex-math">y^2+\dfrac25=4\Rightarrow y=\pm\sqrt{\dfrac{18}{5}}=\pm3\sqrt{\dfrac25}</span>，于是取点为 <span class="tex-math">\left(0,\sqrt{\dfrac25},3\sqrt{\dfrac{18}{5}}\right)</span>（原文如此）为交线上的点，且与直线垂直，直线的参数方程可以记成 <span class="tex-math">\begin{cases}x=0,\\ y=t,\\ z=-3t\end{cases}</span> 所以直线的方向向量可以取为 <span class="tex-math">\vec{s}=(0,1,-3)</span>，从而由直线的点法式方程，可得平面方程为 <span class="tex-math tex-display">y-3\sqrt{\frac25}-3\left(z-\sqrt{\frac25}\right)=0\Rightarrow y-3z-3\sqrt{\frac25}+3\sqrt{\frac25}=0\Rightarrow y-3z=0.</span></p>
<p>【思路二】：在 <span class="tex-math">\begin{cases}\dfrac{x^2}{4}+\dfrac{y^2}{2}-2z^2=1\\ x^2+y^2+z^2=4\end{cases}</span> 中消去 <span class="tex-math">z</span>，得 <span class="tex-math tex-display">\frac{x^2}{4}+\frac{y^2}{2}-2\left(4-x^2-y^2\right)=1,\ \text{即}\ 9x^2+10y^2=36</span> 直线 <span class="tex-math">\begin{cases}x=0\\ 3y+z=0\end{cases}</span> 的方向向量为 <span class="tex-math">\vec{s}=(1,0,0)\times(0,3,1)=(0,-1,3)</span>，并且所求平面方程与直线垂直，所以所求平面的一个法向量为 <span class="tex-math">\vec{n}=(0,-1,3)</span>，交线上其中一点为 <span class="tex-math">(2,0,0)</span>，因此所求平面方程为 <span class="tex-math">y-3z=0</span>.</p>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>设可微函数 <span class="tex-math">f(x,y)</span> 满足 <span class="tex-math">\dfrac{\partial f}{\partial x}=-f(x,y)</span>，<span class="tex-math">f\left(0,\dfrac{\pi}{2}\right)=1</span>，且 <span class="tex-math tex-display">\lim_{n\to\infty}\left(\frac{f(0,y+1/n)}{f(0,y)}\right)^n=e^{\cot y},</span> 则 <span class="tex-math">f(x,y)=\underline{\hspace{2.5cm}}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">f(x,y)=e^{-x}\sin y</span>.</p>
<p>【思路一】因为 <span class="tex-math">\dfrac{\partial f}{\partial x}=-f(x,y)</span>，所以两边积分，其中 <span class="tex-math">y</span> 为常数，并且根据结论 <span class="tex-math tex-display">\frac{\partial f(x)}{\partial x}=-f(x)\Rightarrow f(x)=Ce^{-x},</span> 所以函数 <span class="tex-math">f(x,y)</span> 的结构为 <span class="tex-math">f(x,y)=C(y)e^{-x}+g(y)</span>. 由于不需要取到所有的原函数和 <span class="tex-math">C(y)</span> 的任意性，尝试取 <span class="tex-math">g(y)=0</span>，即取 <span class="tex-math">f(x,y)=C(y)e^{-x}</span>. 这样只要 <span class="tex-math">C(y)</span> 取值得当，同样可以满足 <span class="tex-math tex-display">f\left(0,\frac{\pi}{2}\right)=1,\ \text{即}\ f\left(0,\frac{\pi}{2}\right)=C\left(\frac{\pi}{2}\right)=1.</span> 于是由第二个条件 <span class="tex-math tex-display">\begin{align*}
\lim_{n\to\infty}\left(\frac{f(0,y+1/n)}{f(0,y)}\right)^n&amp;=\lim_{n\to\infty}\left(\frac{C(y+1/n)}{C(y)}\right)^n\\
&amp;=\lim_{n\to\infty}\left(1+\frac{C(y+1/n)-C(y)}{C(y)}\right)^n\\
&amp;=e^{\lim\limits_{n\to\infty}n\cdot\ln\left(1+\frac{C(y+1/n)-C(y)}{C(y)}\right)}=e^{\lim\limits_{n\to\infty}n\cdot\frac{C(y+1/n)-C(y)}{C(y)}}\\
&amp;=e^{\frac{1}{C(y)}\cdot\lim\limits_{n\to\infty}\frac{C(y+1/n)-C(y)}{\frac{1}{n}}}\\
&amp;=e^{\frac{1}{C(y)}\cdot C'(y)}=e^{\cot y}\Rightarrow\frac{C'(y)}{C(y)}=\frac{\cos y}{\sin y}\Rightarrow C(y)=C_1\sin y.
\end{align*}</span> 所以有 <span class="tex-math">f(x,y)=C_1\sin y\,e^{-x}</span>，从而由 <span class="tex-math">f\left(0,\dfrac{\pi}{2}\right)=1</span>，即 <span class="tex-math">f\left(0,\dfrac{\pi}{2}\right)=C_1=1</span>，即函数 <span class="tex-math tex-display">f(x,y)=\sin y\,e^{-x}</span> 即为满足条件的函数.</p>
<p>【思路二】利用偏导数的定义，得 <span class="tex-math tex-display">\begin{align*}
\lim_{n\to\infty}\left(\frac{f(0,y+1/n)}{f(0,y)}\right)^n&amp;=\lim_{n\to\infty}\left(1+\frac{f(0,y+1/n)-f(0,y)}{f(0,y)}\right)^n\\
&amp;=e^{\lim\limits_{n\to\infty}\frac{f(0,y+1/n)-f(0,y)}{\frac{1}{n}f(0,y)}}=\mathrm{e}^{\frac{f_y(0,y)}{f(0,y)}}
\end{align*}</span> 所给等式化为 <span class="tex-math">\mathrm{e}^{\frac{f_y(0,y)}{f(0,y)}}=\mathrm{e}^{\cot y}</span>，即 <span class="tex-math">\dfrac{f_y(0,y)}{f(0,y)}=\cot y</span>. 对 <span class="tex-math">y</span> 积分得 <span class="tex-math">\ln f(0,y)=\ln\sin y+\ln C</span>，即 <span class="tex-math">f(0,y)=C\sin y</span>.</p>
<p>又 <span class="tex-math">\dfrac{\partial f}{\partial x}=-f(x,y)</span>，解得 <span class="tex-math">f(x,y)=\varphi\mathrm{e}^{-x}</span>（<span class="tex-math">\varphi(y)</span> 为待定函数），又 <span class="tex-math">f\left(0,\dfrac{\pi}{2}\right)=1</span>，得 <span class="tex-math">\varphi(y)=\sin y</span>，所以 <span class="tex-math">f(x,y)=\mathrm{e}^{-x}\sin y</span>.</p>
</dd>
<dt><span>3、</span></dt>
<dd>
<p>已知 <span class="tex-math">A</span> 为 <span class="tex-math">n</span> 阶可逆反对称矩阵，<span class="tex-math">b</span> 为 <span class="tex-math">n</span> 元列向量，设 <span class="tex-math">B=\begin{pmatrix}A &amp; b\\ b^T &amp; 0\end{pmatrix}</span>，则 <span class="tex-math">\operatorname{rank}(B)=\underline{\hspace{1.5cm}}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">n</span>. 由于进行初等变换矩阵的秩不变，所以 <span class="tex-math tex-display">\begin{pmatrix}A &amp; b\\ b^T &amp; 0\end{pmatrix}\to\begin{pmatrix}A &amp; 0\\ 0 &amp; -b^TA^{-1}b\end{pmatrix}</span> 由于 <span class="tex-math">A</span> 为 <span class="tex-math">n</span> 阶可逆反对称矩阵，所以 <span class="tex-math">A^{-1}</span> 也是反对称矩阵，于是有 <span class="tex-math">b^TA^{-1}b=0</span>. 因此 <span class="tex-math tex-display">\begin{pmatrix}A &amp; 0\\ 0 &amp; -b^TA^{-1}b\end{pmatrix}\to\begin{pmatrix}A &amp; 0\\ 0 &amp; 0\end{pmatrix}</span> <span class="tex-math">\operatorname{rank}(A)=n</span>，所以 <span class="tex-math">\operatorname{rank}(B)=n</span>.</p>
</dd>
<dt><span>4、</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=1}^{100}n^{-\frac12}</span> 的整数部分为<span class="blank"></span>.</p>
<p><strong>【解答】</strong> 18.</p>
<p>对求和式进行放大处理，得 <span class="tex-math tex-display">\begin{align*}
\sum_{n=1}^{100}n^{-\frac12}&amp;=1+\sum_{n=2}^{100}n^{-\frac12}=1+\sum_{n=2}^{100}\int_{n-1}^{n}n^{-\frac12}\,\mathrm{d}x\\
&amp;&lt;1+\sum_{n=2}^{100}\int_{n-1}^{n}x^{-\frac12}\,\mathrm{d}x=1+\int_1^{100}x^{-\frac12}\,\mathrm{d}x=19
\end{align*}</span> 又对其进行缩小处理，可得 <span class="tex-math tex-display">\begin{align*}
\sum_{n=1}^{100}n^{-\frac12}&amp;=\sum_{n=1}^{100}\int_n^{n+1}n^{-\frac12}\,\mathrm{d}x&gt;\sum_{n=1}^{100}\int_n^{n+1}x^{-\frac12}\,\mathrm{d}x\\
&amp;=\int_1^{101}x^{-\frac12}\,\mathrm{d}x=2\left(\sqrt{101}-1\right)\approx 18.1
\end{align*}</span> 所以 <span class="tex-math">\displaystyle\sum_{n=1}^{100}n^{-\frac12}</span> 的整数部分为 18.</p>
</dd>
<dt><span>5、</span></dt>
<dd>
<p>曲线 <span class="tex-math">L_1: y=\dfrac13x^3+2x\ (0\le x\le 1)</span> 绕直线 <span class="tex-math">L_2: y=\dfrac43x</span> 旋转所生成的旋转曲面的面积为<span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{\sqrt5\left(2\sqrt2-1\right)}{3}\pi</span>.</p>
<p>在曲线 <span class="tex-math">L_1</span> 上取点 <span class="tex-math">P(x,y)</span>，则该点为旋转轴 <span class="tex-math">L_2</span> 的距离为 <span class="tex-math">d=\dfrac15\left(x^3+2x\right)</span>，从而可得旋转曲面的面积微元可取为 <span class="tex-math">\mathrm{d}A=2\pi d\,\mathrm{d}s</span>，其中弧微分为 <span class="tex-math tex-display">\mathrm{d}s=\sqrt{1+\left[y'(x)\right]^2}\,\mathrm{d}x=\sqrt{1+\left(x^2+2\right)^2}\,\mathrm{d}x</span> 所以 <span class="tex-math">\mathrm{d}A=\dfrac25\pi\sqrt{1+\left(x^2+2\right)^2}\left(x^3+2x\right)\,\mathrm{d}x</span>，于是旋转曲面的面积为 <span class="tex-math tex-display">A=\int_0^1\mathrm{d}A=\frac25\pi\int_0^1\sqrt{1+\left(x^2+2\right)^2}\left(x^3+2x\right)\,\mathrm{d}x</span> 令 <span class="tex-math">x^2+2=t</span>，得 <span class="tex-math tex-display">A=\frac{\pi}{5}\int_2^3t\sqrt{1+t^2}\,\mathrm{d}t=\frac{\pi}{15}\left(1+t^2\right)^{\frac32}\Big|_2^3=\frac{\sqrt5\left(2\sqrt2-1\right)}{3}\pi</span></p>
</dd>
</dl>
</div>

## 第二题

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">0&lt;x&lt;\dfrac{\pi}{2}</span>，证明：<span class="tex-math">\dfrac{4}{\pi^2}&lt;\dfrac{1}{x^2}-\dfrac{1}{\tan^2x}&lt;\dfrac23</span>.</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">f(x)=\dfrac{1}{x^2}-\dfrac{1}{\tan^2x}\ \left(0&lt;x&lt;\dfrac{\pi}{2}\right)</span>，则 <span class="tex-math tex-display">f'(x)=-\frac{2}{x^3}+\frac{2\cos x}{\sin^3x}=\frac{2\left(x^3\cos x-\sin^3x\right)}{x^3\sin^3x}\tag{1}</span> 令 <span class="tex-math">\varphi(x)=\dfrac{\sin x}{\sqrt[3]{\cos x}}-x\ \left(0&lt;x&lt;\dfrac{\pi}{2}\right)</span>，则 <span class="tex-math tex-display">\begin{align*}
\varphi'(x)&amp;=\frac{\cos^{4/3}x+\frac13\cos^{-2/3}x\sin^2x}{\cos^{2/3}x}-1\\
&amp;=\frac23\cos^{2/3}x+\frac13\cos^{-4/3}x-1
\end{align*}</span> 由均值不等式，得 <span class="tex-math tex-display">\begin{align*}
\frac23\cos^{2/3}x+\frac13\cos^{-4/3}x&amp;=\frac13\left(\cos^{2/3}x+\cos^{2/3}x+\cos^{-4/3}x\right)\\
&amp;&gt;\sqrt[3]{\cos^{2/3}x\cdot\cos^{2/3}x\cdot\cos^{-4/3}x}=1
\end{align*}</span> 所以当 <span class="tex-math">0&lt;x&lt;\dfrac{\pi}{2}</span> 时，<span class="tex-math">\varphi'(x)&gt;0</span>，从而 <span class="tex-math">\varphi(x)</span> 单调增加. 又 <span class="tex-math">\varphi(0)=0</span>，因此 <span class="tex-math">\varphi(x)&gt;0</span>，即 <span class="tex-math tex-display">x^3\cos x-\sin^3x&lt;0.</span> 因此由 (1) 可得 <span class="tex-math">f'(x)&lt;0</span>，从而 <span class="tex-math">f(x)</span> 在区间 <span class="tex-math">\left(0,\dfrac{\pi}{2}\right)</span> 上单调递减. 由于 <span class="tex-math tex-display">\begin{gather*}
\lim_{x\to\frac{\pi}{2}^-}f(x)=\lim_{x\to\frac{\pi}{2}^-}\left(\frac{1}{x^2}-\frac{1}{\tan^2x}\right)=\frac{4}{\pi^2},\\
\begin{aligned}
\lim_{x\to0^+}f(x)&amp;=\lim_{x\to0^+}\left(\frac{1}{x^2}-\frac{1}{\tan^2x}\right)=\lim_{x\to0^+}\left(\frac{\tan x+x}{x}\cdot\frac{\tan x-x}{x\tan^2x}\right)\\
&amp;=2\lim_{x\to0^+}\left(\frac{\tan x-x}{x^3}\right)=\frac23.
\end{aligned}
\end{gather*}</span> 所以当 <span class="tex-math">0&lt;x&lt;\dfrac{\pi}{2}</span> 时，有 <span class="tex-math">\dfrac{4}{\pi^2}&lt;\dfrac{1}{x^2}-\dfrac{1}{\tan^2x}&lt;\dfrac23</span>.</p>
</div>

## 第三题

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 为 <span class="tex-math">(-\infty,+\infty)</span> 上连续的周期为 1 的周期函数，且满足 <span class="tex-math">0\le f(x)\le 1</span> 与 <span class="tex-math">\displaystyle\int_0^1f(x)\,\mathrm{d}x=1</span>. 证明：当 <span class="tex-math">0\le x\le 13</span> 时，有 <span class="tex-math tex-display">\int_0^{\sqrt{x}}f(t)\,\mathrm{d}t+\int_0^{\sqrt{x+27}}f(t)\,\mathrm{d}t+\int_0^{\sqrt{13-x}}f(t)\,\mathrm{d}t\le 11,</span> 并给出取等号的条件.</p>
<p><strong>【解答】</strong> 由条件 <span class="tex-math">0\le f(x)\le 1</span>，有 <span class="tex-math tex-display">\begin{align*}
&amp;\int_0^{\sqrt{x}}f(t)\,\mathrm{d}t+\int_0^{\sqrt{x+27}}f(t)\,\mathrm{d}t+\int_0^{\sqrt{13-x}}f(t)\,\mathrm{d}t\\
\le{}&amp;\sqrt{x}+\sqrt{x+27}+\sqrt{13-x}
\end{align*}</span> 由柯西不等式：<span class="tex-math">\left(\displaystyle\sum_{i=1}^n a_ib_i\right)^2\le\displaystyle\sum_{i=1}^n a_i^2\sum_{i=1}^n b_i^2</span>，等号当 <span class="tex-math">a_i</span> 与 <span class="tex-math">b_i</span> 成比例时成立. 于是有 <span class="tex-math tex-display">\begin{align*}
\sqrt{x}+\sqrt{x+27}+\sqrt{13-x}&amp;=1\cdot\sqrt{x}+\sqrt2\cdot\sqrt{\frac12(x+27)}+\sqrt{\frac23}\cdot\sqrt{\frac32(13-x)}\\
&amp;\le\sqrt{1+2+\frac23}\sqrt{x+\frac12(x+27)+\frac32(13-x)}=11.
\end{align*}</span> 且等号成立的充分必要条件是 <span class="tex-math tex-display">\sqrt{x}=\frac12\sqrt{x+27}=\frac32\sqrt{13-x},\ \text{即}\ x=9.</span> 所以 <span class="tex-math tex-display">\int_0^{\sqrt{x}}f(t)\,\mathrm{d}t+\int_0^{\sqrt{x+27}}f(t)\,\mathrm{d}t+\int_0^{\sqrt{13-x}}f(t)\,\mathrm{d}t\le 11</span> 特别当 <span class="tex-math">x=9</span> 时，有 <span class="tex-math tex-display">\begin{align*}
&amp;\int_0^{\sqrt{x}}f(t)\,\mathrm{d}t+\int_0^{\sqrt{x+27}}f(t)\,\mathrm{d}t+\int_0^{\sqrt{13-x}}f(t)\,\mathrm{d}t\\
={}&amp;\int_0^3f(t)\,\mathrm{d}t+\int_0^6f(t)\,\mathrm{d}t+\int_0^2f(t)\,\mathrm{d}t
\end{align*}</span> 根据周期性以及 <span class="tex-math">\displaystyle\int_0^1f(x)\,\mathrm{d}x=1</span>，有 <span class="tex-math tex-display">\int_0^3f(t)\,\mathrm{d}t+\int_0^6f(t)\,\mathrm{d}t+\int_0^2f(t)\,\mathrm{d}t=11\int_0^1f(t)\,\mathrm{d}t=11.</span> 所以取等号的充分必要条件是 <span class="tex-math">x=9</span>.</p>
</div>

## 第四题

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(x,y,z)</span> 在区域 <span class="tex-math">\Omega=\left\{(x,y,z)\mid x^2+y^2+z^2\le 1\right\}</span> 上具有连续的二阶偏导数，且满足 <span class="tex-math">\dfrac{\partial^2f}{\partial x^2}+\dfrac{\partial^2f}{\partial y^2}+\dfrac{\partial^2f}{\partial z^2}=\sqrt{x^2+y^2+z^2}</span>，计算 <span class="tex-math tex-display">I=\iiint\limits_{W}\left(x\frac{\partial f}{\partial x}+y\frac{\partial f}{\partial y}+z\frac{\partial f}{\partial z}\right)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z.\quad\text{（原文如此）}</span></p>
<p><strong>【解答】</strong> 记球面为 <span class="tex-math">\Sigma: x^2+y^2+z^2=1</span> 外侧的单位法向量为 <span class="tex-math">\vec{n}=(\cos\alpha,\cos\beta,\cos\gamma)</span>，则 <span class="tex-math">\dfrac{\partial f}{\partial\vec{n}}=\dfrac{\partial f}{\partial x}\cos\alpha+\dfrac{\partial f}{\partial y}\cos\beta+\dfrac{\partial f}{\partial z}\cos\gamma</span>，考虑区间积分等式： <span class="tex-math tex-display">\oiint_{\Sigma}\frac{\partial f}{\partial\vec{n}}\,\mathrm{d}S=\oiint_{\Sigma}\left(x^2+y^2+z^2\right)\frac{\partial f}{\partial\vec{n}}\,\mathrm{d}S\tag{1}</span> 对两边都利用高斯公式，得 <span class="tex-math tex-display">\begin{align*}
\oiint_{\Sigma}\frac{\partial f}{\partial\vec{n}}\,\mathrm{d}S&amp;=\oiint_{\Sigma}\left(\frac{\partial f}{\partial x}\cos\alpha+\frac{\partial f}{\partial y}\cos\beta+\frac{\partial f}{\partial z}\cos\gamma\right)\,\mathrm{d}S\\
&amp;=\iiint\limits_{\Omega}\left(\frac{\partial^2f}{\partial x^2}+\frac{\partial^2f}{\partial y^2}+\frac{\partial^2f}{\partial z^2}\right)\,\mathrm{d}V\tag{2}
\end{align*}</span> <span class="tex-math tex-display">\begin{align*}
&amp;\oiint_{\Sigma}\left(x^2+y^2+z^2\right)\frac{\partial f}{\partial\vec{n}}\,\mathrm{d}S\\
={}&amp;\oiint_{\Sigma}\left(x^2+y^2+z^2\right)\left(\frac{\partial f}{\partial x}\cos\alpha+\frac{\partial f}{\partial y}\cos\beta+\frac{\partial f}{\partial z}\cos\gamma\right)\,\mathrm{d}S\\
={}&amp;2\iiint\limits_{\Omega}\left(x\frac{\partial f}{\partial x}+y\frac{\partial f}{\partial y}+z\frac{\partial f}{\partial z}\right)\,\mathrm{d}V\\
&amp;+\iiint\limits_{\Omega}\left(x^2+y^2+z^2\right)\left(\frac{\partial^2f}{\partial x^2}+\frac{\partial^2f}{\partial y^2}+\frac{\partial^2f}{\partial z^2}\right)\,\mathrm{d}V\tag{3}
\end{align*}</span> 将 (2)(3) 代入 (1) 并整理得 <span class="tex-math tex-display">\begin{align*}
I&amp;=\frac12\iiint\limits_{\Omega}\left[1-\left(x^2+y^2+z^2\right)\right]\sqrt{x^2+y^2+z^2}\,\mathrm{d}V\\
&amp;=\frac12\int_0^{2\pi}\,\mathrm{d}\theta\int_0^{\pi}\sin\varphi\,\mathrm{d}\varphi\int_0^1\left(1-r^2\right)r^3\,\mathrm{d}r=\frac{\pi}{6}.
\end{align*}</span></p>
</div>

## 第五题

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">n</span> 阶方阵 <span class="tex-math">A,B</span> 满足 <span class="tex-math">AB=A+B</span>，证明：若存在正整数 <span class="tex-math">k</span>，使得 <span class="tex-math">A^k=O</span>（<span class="tex-math">O</span> 为零矩阵），则行列式 <span class="tex-math">|B+2017A|=|B|</span>.</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">AB=A+B\Rightarrow(A-E)(B-E)=E</span>，则 <span class="tex-math tex-display">(A-E)(B-E)=(B-E)(A-E);</span> 化简后可得 <span class="tex-math">AB=BA</span>.</p>
<p>(1) 若 <span class="tex-math">B</span> 可逆，则由 <span class="tex-math">AB=BA</span> 可得 <span class="tex-math">B^{-1}A=AB^{-1}</span>，从而 <span class="tex-math">\left(B^{-1}A\right)^k=\left(B^{-1}\right)^kA^k=O</span>，所以 <span class="tex-math">B^{-1}A</span> 的特征值全部为 0，则 <span class="tex-math">E+2017B^{-1}A</span> 的特征值全为 1，因此 <span class="tex-math">\left|E+2017B^{-1}A\right|=1</span>，所以 <span class="tex-math tex-display">|B+2017A|=|B|\left|E+2017B^{-1}A\right|=|B|.</span></p>
<p>(2) 若 <span class="tex-math">B</span> 不可逆，则存在无穷多个数 <span class="tex-math">t</span>，使得 <span class="tex-math">B_t=tE+B</span> 可逆，且有 <span class="tex-math">AB_t=B_tA</span>. 利用 (I) 的结论，有恒等式 <span class="tex-math tex-display">|B_t+2017A|=|B_t|,</span> 取 <span class="tex-math">t=0</span>，则有 <span class="tex-math">|B+2017A|=|B|</span>.</p>
</div>

## 第六题

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">a_n=\displaystyle\sum_{k=1}^n\frac1k-\ln n</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：极限 <span class="tex-math">\displaystyle\lim_{n\to\infty}a_n</span> 存在；</p>
<p><strong>【解答】</strong> 利用不等式：当 <span class="tex-math">x&gt;0</span> 时，<span class="tex-math">\dfrac{x}{1+x}&lt;\ln(1+x)&lt;x</span>，有 <span class="tex-math tex-display">\begin{align*}
a_n-a_{n-1}&amp;=\frac1n-\ln\frac{n}{n-1}\\
&amp;=\frac1n-\ln\left(1+\frac{1}{n-1}\right)\le\frac1n-\frac{\frac{1}{n-1}}{1+\frac{1}{n-1}}=0
\end{align*}</span> <span class="tex-math tex-display">\begin{align*}
a_n&amp;=\sum_{k=1}^n\frac1k-\sum_{k=2}^n\ln\frac{k}{k-1}=1+\sum_{k=2}^n\left(\frac1k-\ln\frac{k}{k-1}\right)\\
&amp;=1+\sum_{k=2}^n\left(\frac1k-\ln\left(1+\frac{1}{k-1}\right)\right)\ge 1+\sum_{k=2}^n\left(\frac1k-\frac{1}{k-1}\right)=\frac1n&gt;0
\end{align*}</span> 所以 <span class="tex-math">\{a_n\}</span> 单调减少有下界，故 <span class="tex-math">\displaystyle\lim_{n\to\infty}a_n</span> 存在.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>记 <span class="tex-math">\displaystyle\lim_{n\to\infty}a_n=C</span>，讨论级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\left(a_n-C\right)</span> 的敛散性.</p>
<p><strong>【解答】</strong> 显然，以 <span class="tex-math">a_n</span> 为部分和的级数为 <span class="tex-math">1+\displaystyle\sum_{n=2}^{\infty}\left(\frac1n-\ln n+\ln(n-1)\right)</span>，则该级数收敛于 <span class="tex-math">C</span>，且 <span class="tex-math">a_n-C&gt;0</span>，记余项为 <span class="tex-math">r_n</span>，则有 <span class="tex-math tex-display">\begin{align*}
a_n-C=-r_n&amp;=-\sum_{k=n+1}^{\infty}\left(\frac1k-\ln k+\ln(k-1)\right)\\
&amp;=\sum_{k=n+1}^{\infty}\left(\ln\left(1+\frac{1}{k-1}\right)-\frac1k\right)
\end{align*}</span> 根据泰勒公式，当 <span class="tex-math">x&gt;0</span> 时，<span class="tex-math">\ln(1+x)&gt;x-\dfrac{x^2}{2}</span>，所以 <span class="tex-math tex-display">a_n-C&gt;\sum_{k=n+1}^{\infty}\left(\frac{1}{k-1}-\frac{1}{2(k-1)^2}-\frac1k\right)</span> 记 <span class="tex-math">b_n=\displaystyle\sum_{k=n+1}^{\infty}\left(\frac{1}{k-1}-\frac{1}{2(k-1)^2}-\frac1k\right)</span>，下面证明正项级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}b_n</span> 发散. 因为 <span class="tex-math tex-display">\begin{align*}
c_n&amp;\triangleq n\sum_{k=n+1}^{\infty}\left(\frac{1}{k-1}-\frac1k-\frac{1}{2(k-1)(k-2)}\right)&lt;nb_n\\
&amp;&lt;n\sum_{k=n+1}^{\infty}\left(\frac{1}{k-1}-\frac1k-\frac{1}{2k(k-1)}\right)=\frac12
\end{align*}</span> 而当 <span class="tex-math">n\to\infty</span> 时，<span class="tex-math">c_n=\dfrac{n-2}{2(n-1)}\to\dfrac12</span>，所以 <span class="tex-math">\displaystyle\lim_{n\to\infty}nb_n=\dfrac12</span>. 根据比较判别法可知，级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}b_n</span> 发散. 因此级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\left(a_n-C\right)</span> 发散.</p>
</dd>
</dl>
</div>
