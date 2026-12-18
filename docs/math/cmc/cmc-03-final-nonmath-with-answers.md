---
title: "第 3 届全国大学生数学竞赛决赛（非数学类）试卷及参考解答"
---

# 第 3 届全国大学生数学竞赛决赛（非数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-03-final-nonmath) / [答案](/math/cmc/cmc-03-final-nonmath-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-03-final-nonmath-with-answers.pdf) · [⬇️ 下载 PDF（88 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-03-final-nonmath-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-03-final-nonmath/cmc-03-final-nonmath.tex) · [🗂️ 原合集（第 69-70 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 375-379 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、计算题（本题共 5 小题，每题 6 分，共 30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to 0}\frac{\sin^2 x-x^2\cos^2 x}{x^2\sin^2 x}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{aligned}
\lim_{x\to 0}\frac{\sin^2 x-x^2\cos^2 x}{x^2\sin^2 x}
&amp;=\lim_{x\to 0}\frac{\sin^2 x-x^2\cos^2 x}{x^4}
=\lim_{x\to 0}\frac{(\sin x-x\cos x)(\sin x+x\cos x)}{x^4}\\
&amp;=\lim_{x\to 0}\frac{\sin x+x\cos x}{x}\lim_{x\to 0}\frac{\sin x-x\cos x}{x^3}\\
&amp;=2\lim_{x\to 0}\frac{x\sin x}{3x^2}=\frac{2}{3}\lim_{x\to 0}\frac{\sin x}{x}=\frac{2}{3}.
\end{aligned}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to +\infty}\left[\left(x^3+\frac{x}{2}-\tan\frac{1}{x}\right)\mathrm{e}^{\frac{1}{x}}-\sqrt{1+x^6}\right]</span>.</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">t=\dfrac{1}{x}</span>，则 <span class="tex-math tex-display">\begin{aligned}
\text{原式}&amp;=\lim_{t\to 0^+}\frac{1}{t^3}\left[\left(1+\frac{t^2}{2}-t^3\tan t\right)\mathrm{e}^t-\sqrt{1+t^6}\right]\\
&amp;=\lim_{t\to 0^+}\frac{1}{t^3}\left[\left(1+\frac{t^2}{2}\right)\mathrm{e}^t-1\right]
=\lim_{t\to 0^+}\frac{2+2t+t^2}{6t^2}\lim_{t\to 0^+}\mathrm{e}^t=+\infty.
\end{aligned}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设函数 <span class="tex-math">f(x,y)</span> 有二阶连续偏导数，满足 <span class="tex-math">f_y\neq 0</span> 且 <span class="tex-math tex-display">f_x^2f_{yy}-2f_xf_yf_{xy}+f_y^2f_{xx}=0,</span> <span class="tex-math">y=y(x,z)</span> 是由方程 <span class="tex-math">z=f(x,y)</span> 所确定的函数，求 <span class="tex-math">\dfrac{\partial^2 y}{\partial x^2}</span>.</p>
<p><strong>【解答】</strong> 对 <span class="tex-math">z=f(x,y)</span> 两边对 <span class="tex-math">x</span> 求两次偏导，分别得 <span class="tex-math tex-display">0=f_x+f_y\frac{\partial y}{\partial x},\quad
0=f_{xx}+2f_{xy}\frac{\partial y}{\partial x}+f_{yy}\left(\frac{\partial y}{\partial x}\right)^2+f_y\frac{\partial^2 y}{\partial x^2}.</span> 由前面的式子解出 <span class="tex-math">\dfrac{\partial y}{\partial x}=-\dfrac{f_x}{f_y}</span>，代入第二个式子并求解，得 <span class="tex-math tex-display">f_y\frac{\partial^2 y}{\partial x^2}=0,\ \text{即}\ \frac{\partial^2 y}{\partial x^2}=0.</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>求不定积分 <span class="tex-math">\displaystyle I=\int\left(1+x-\frac{1}{x}\right)\mathrm{e}^{x+\frac{1}{x}}\,\mathrm{d}x</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{aligned}
I&amp;=\int \mathrm{e}^{x+\frac{1}{x}}\,\mathrm{d}x+\int x\left(1-\frac{1}{x^2}\right)\mathrm{e}^{x+\frac{1}{x}}\,\mathrm{d}x\\
&amp;=\int \mathrm{e}^{x+\frac{1}{x}}\,\mathrm{d}x+x\mathrm{e}^{x+\frac{1}{x}}-\int \mathrm{e}^{x+\frac{1}{x}}\,\mathrm{d}x=x\mathrm{e}^{x+\frac{1}{x}}+C.
\end{aligned}</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>求曲面 <span class="tex-math">x^2+y^2=az</span> 和 <span class="tex-math">z=2a-\sqrt{x^2+y^2}\ (a&gt;0)</span> 所围立体的表面积.</p>
<p><strong>【解答】</strong> 联立两个曲面方程，解得交线所在平面 <span class="tex-math">z=a</span>（<span class="tex-math">z=4a</span> 舍去），它将表面积分为 <span class="tex-math">S_1,S_2</span> 两部分，它们在 <span class="tex-math">xOy</span> 面上的投影为 <span class="tex-math">x^2+y^2\le a^2</span>. <span class="tex-math tex-display">\begin{aligned}
S&amp;=\iint\limits_{x^2+y^2\le a^2}\left(\sqrt{1+\frac{4x^2}{a^2}+\frac{4y^2}{a^2}}+\sqrt{2}\right)\,\mathrm{d}x\,\mathrm{d}y\\
&amp;=\int_0^{2\pi}\,\mathrm{d}\theta\int_0^a\frac{\sqrt{a^2+4r^2}}{a}\,r\,\mathrm{d}r+\sqrt{2}\pi a^2=\pi a^2\left(\frac{5\sqrt{5}-1}{6}+\sqrt{2}\right).
\end{aligned}</span></p>
</dd>
</dl>
</div>

## 二、（本题 13 分）

<div class="exam-body" v-pre>
<p>讨论 <span class="tex-math">\displaystyle\int_0^{+\infty}\frac{x}{\cos^2 x+x^{\alpha}\sin^2 x}\,\mathrm{d}x</span> 的敛散性，其中 <span class="tex-math">\alpha</span> 是一个实常数.</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">f(x)=\dfrac{x}{\cos^2 x+x^{\alpha}\sin^2 x}</span>.</p>
<p>若 <span class="tex-math">\alpha\le 0</span>，<span class="tex-math">f(x)\ge\dfrac{x}{2}\ (\forall x&gt;1)</span>；</p>
<p>若 <span class="tex-math">0&lt;\alpha\le 2</span>，<span class="tex-math">\alpha-1\le 1</span>，<span class="tex-math">f(x)\ge\dfrac{x^{1-\alpha}}{2}\ (\forall x&gt;1)</span>；</p>
<p>所以积分发散.</p>
<p>若 <span class="tex-math">\alpha&gt;2</span>，<span class="tex-math">a_n=\displaystyle\int_{n\pi}^{(n+1)\pi}f(x)\,\mathrm{d}x</span>，考虑级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}a_n</span> 的收敛性即可.</p>
<p>当 <span class="tex-math">n\pi\le x\le(n+1)\pi</span> 时， <span class="tex-math tex-display">\frac{n\pi}{1+(n+1)^{\alpha}\pi^{\alpha}\sin^2 x}\le f(x)\le\frac{(n+1)\pi}{1+n^{\alpha}\pi^{\alpha}\sin^2 x},</span> 对任何 <span class="tex-math">b&gt;0</span>，有 <span class="tex-math tex-display">\begin{aligned}
\int_{n\pi}^{(n+1)\pi}\frac{\,\mathrm{d}x}{1+b\sin^2 x}&amp;=2\int_0^{\frac{\pi}{2}}\frac{\,\mathrm{d}x}{1+b\sin^2 x}\\
&amp;=2\int_0^{\frac{\pi}{2}}\frac{\,\mathrm{d}\cot x}{b+\csc^2 x}=2\int_0^{+\infty}\frac{\,\mathrm{d}t}{b+1+t^2}=\frac{\pi}{\sqrt{b+1}}
\end{aligned}</span> 这样，存在 <span class="tex-math">0&lt;A_1\le A_2</span>，使得 <span class="tex-math">\dfrac{A_1}{n^{\alpha/2-1}}\le a_n\le\dfrac{A_2}{n^{\alpha/2-1}}</span>，从而可知，当 <span class="tex-math">\alpha&gt;4</span> 时，所讨论的积分收敛；否则发散.</p>
</div>

## 三、（本题 13 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">(-\infty,+\infty)</span> 上无穷次可微，并且满足：存在 <span class="tex-math">M&gt;0</span>，使得 <span class="tex-math tex-display">\left|f^{(k)}(x)\right|\le M,\ \forall x\in(-\infty,+\infty)\ (k=1,2,\cdots)\ \text{且}\ f\left(\frac{1}{2^n}\right)=0,\ (n=1,2,\cdots).</span> 求证：在 <span class="tex-math">(-\infty,+\infty)</span> 上 <span class="tex-math">f(x)\equiv 0</span>.</p>
<p><strong>【解答】</strong> 因为 <span class="tex-math">f(x)</span> 在 <span class="tex-math">(-\infty,+\infty)</span> 上无穷次可微，且满足：<span class="tex-math">\left|f^{(k)}(x)\right|\le M\ (k=1,2,\cdots)</span>，所以 <span class="tex-math tex-display">f(x)=\sum_{n=0}^{\infty}\frac{f^{(n)}(0)}{n!}x^n. \tag{*}</span> 由 <span class="tex-math">f\left(\dfrac{1}{2^n}\right)=0,\ (n=1,2,\cdots)</span> 得 <span class="tex-math">f(0)=\displaystyle\lim_{n\to\infty}f\left(\frac{1}{2^n}\right)=0</span>. 于是 <span class="tex-math tex-display">f'(0)=\lim_{n\to\infty}\frac{f\left(\frac{1}{2^n}\right)-f(0)}{\frac{1}{2^n}}=0.</span> 由洛尔定理，对于任意自然数 <span class="tex-math">n</span>，在 <span class="tex-math">\left[\dfrac{1}{2^{n+1}},\dfrac{1}{2^n}\right]</span> 上，存在 <span class="tex-math">\xi_n^{(1)}\in\left(\dfrac{1}{2^{n+1}},\dfrac{1}{2^n}\right)</span>，使得 <span class="tex-math">f'\left(\xi_n^{(1)}\right)=0</span>，从而 <span class="tex-math">\xi_n^{(1)}\to 0\ (n\to\infty)</span>，这里 <span class="tex-math tex-display">\xi_1^{(1)}&gt;\xi_2^{(1)}&gt;\xi_3^{(1)}&gt;\cdots&gt;\xi_n^{(1)}&gt;\xi_{n+1}^{(1)}\cdots.</span> 在 <span class="tex-math">\left[\xi_{n+1}^{(1)},\xi_n^{(1)}\right]</span> 上，对 <span class="tex-math">f'(x)</span> 由洛尔定理，存在 <span class="tex-math">\xi_n^{(2)}\in\left(\xi_{n+1}^{(1)},\xi_n^{(1)}\right)</span>，使得 <span class="tex-math">f''\left(\xi_n^{(2)}\right)=0</span> 且 <span class="tex-math">\xi_n^{(2)}\to 0\ (n\to\infty)</span>，于是 <span class="tex-math tex-display">f''(0)=\lim_{n\to\infty}\frac{f'\left(\xi_n^{(2)}\right)-f'(0)}{\xi_n^{(2)}}=0.</span> 类似地，对于任意的 <span class="tex-math">n</span>，有 <span class="tex-math">f^{(n)}(0)=0</span>. 由 (*)，有 <span class="tex-math tex-display">f(x)=\sum_{n=0}^{\infty}\frac{f^{(n)}(0)}{n!}x^n\equiv 0.</span></p>
</div>

## 四、（本题共 16 分，第 1 小题 6 分，第 2 小题 10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">D</span> 为椭圆 <span class="tex-math">\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}\le a\ (a&gt;b&gt;0)</span>（原文如此），面密度为 <span class="tex-math">\rho</span> 的均质薄板；<span class="tex-math">l</span> 为通过椭圆焦点 <span class="tex-math">(-c,0)</span>（其中 <span class="tex-math">c^2=a^2-b^2</span>）垂直于薄板的旋转轴.</p>
<p>（1）求薄板 <span class="tex-math">D</span> 绕 <span class="tex-math">l</span> 旋转的转动惯量 <span class="tex-math">J</span>；</p>
<p><strong>【解答】</strong> （1） <span class="tex-math tex-display">\begin{aligned}
J&amp;=\iint\limits_D\left((c+x)^2+y^2\right)\rho\,\mathrm{d}x\,\mathrm{d}y\\
&amp;=2\rho\int_0^{\pi}\,\mathrm{d}\varphi\int_0^1\left(c^2+2act\cos\varphi+a^2t^2\cos^2\varphi+b^2t^2\sin^2\varphi\right)abt\,\mathrm{d}t=\frac{ab\pi}{4}\left(5a^2-3b^2\right)\rho.
\end{aligned}</span> <span class="tex-math tex-display">\begin{aligned}
&amp;\int_0^{\pi}\,\mathrm{d}\varphi\int_0^1 c^2abt\,\mathrm{d}t=abc^2\frac{\pi}{2}=ab\left(a^2-b^2\right)\frac{\pi}{2};\\
&amp;\int_0^{\pi}\,\mathrm{d}\varphi\int_0^1 2act\cos\varphi\, abt\,\mathrm{d}t=0;\\
&amp;\int_0^{\pi}\,\mathrm{d}\varphi\int_0^1 a^2t^2\cos^2\varphi\, abt\,\mathrm{d}t=\frac{a^3b}{8}\int_0^{\pi}\left(1+\cos 2\varphi\right)\,\mathrm{d}\varphi=\frac{\pi a^3b}{8};\\
&amp;\int_0^{\pi}\,\mathrm{d}\varphi\int_0^1 b^2t^2\sin^2\varphi\, abt\,\mathrm{d}t=\frac{ab^3}{8}\int_0^{\pi}\left(1-\cos 2\varphi\right)\,\mathrm{d}\varphi=\frac{\pi ab^3}{8}.
\end{aligned}</span></p>
<p>（2）对于固定的转动惯量，讨论椭圆薄板的面积是否有最大值和最小值.</p>
<p><strong>【解答】</strong> （2）设 <span class="tex-math">J</span> 固定，<span class="tex-math">b(a)</span> 是 <span class="tex-math">J=\dfrac{ab\rho\pi}{4}\left(5a^2-3b^2\right)</span> 确定的隐函数，则 <span class="tex-math">b'(a)=\dfrac{3b^3-15a^2b}{5a^3-9ab^2}</span>. 对 <span class="tex-math">S=\pi ab(a)</span> 求导，则有 <span class="tex-math tex-display">S'(a)=\pi\left[b(a)+ab'(a)\right]=\pi\left[b+\frac{3b^3-15a^2b}{5a^2-9b^2}\right]=-2\pi b\left(\frac{3b^2+5a^2}{5a^2-9b^2}\right)</span> 显然，当 <span class="tex-math">b=\dfrac{\sqrt{5}}{3}a</span> 时，<span class="tex-math">S'(a)</span> 不存在；当 <span class="tex-math">b&lt;\dfrac{\sqrt{5}}{3}a</span> 时，<span class="tex-math">S'(a)&lt;0</span>；当 <span class="tex-math">\dfrac{\sqrt{5}}{3}a&lt;b\le a</span> 时，<span class="tex-math">S'(a)&gt;0</span>.</p>
<p>由 <span class="tex-math">J=\dfrac{ab\rho\pi}{4}\left(5a^2-3b^2\right)</span>，当 <span class="tex-math">b=a</span> 时， <span class="tex-math tex-display">a=\left(\frac{2J}{\rho\pi}\right)^{1/4},\ S=\left(\frac{2\pi J}{\rho}\right)^{1/2};</span> 当 <span class="tex-math">b=\dfrac{\sqrt{5}}{3}a</span> 时，<span class="tex-math">a=\left(\dfrac{18J}{5\sqrt{5}\rho\pi}\right)^{1/4},\ S=\left(\dfrac{2\pi J}{\sqrt{5}\rho}\right)^{1/2}</span>；</p>
<p>由 <span class="tex-math">\dfrac{\pi\rho}{2}a^3b\le J=\dfrac{ab\rho\pi}{4}\left(5a^2-3b^2\right)</span> 可知，当 <span class="tex-math">a\to+\infty</span> 时，<span class="tex-math">b=O\left(a^{-3}\right)</span>，所以 <span class="tex-math">\displaystyle\lim_{a\to+\infty}S=0</span>. 由此可知，椭圆的面积不存在最大值和最小值，且 <span class="tex-math">0&lt;S&lt;\left(\dfrac{2\pi J}{\rho}\right)^{1/2}</span>.</p>
</div>

## 五、（本题 12 分）

<div class="exam-body" v-pre>
<p>设连续可微函数 <span class="tex-math">z=z(x,y)</span> 由方程 <span class="tex-math">F(xz-y,\,x-yz)=0</span>（其中 <span class="tex-math">F(u,v)</span> 有连续偏导数）唯一确定，<span class="tex-math">L</span> 为正向单位圆周，试求： <span class="tex-math tex-display">I=\oint_L\left(xz^2+2yz\right)\,\mathrm{d}y-\left(2xz+yz^2\right)\,\mathrm{d}x.</span></p>
<p><strong>【解答】</strong> 令 <span class="tex-math">Q=xz^2+2yz,\ P=-\left(2xz+yz^2\right)</span>，则 <span class="tex-math tex-display">\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}=2(xz+y)\frac{\partial z}{\partial x}+2(x+yz)\frac{\partial z}{\partial y}+2z^2.</span> 利用格林公式，有 <span class="tex-math tex-display">I=2\iint\limits_{x^2+y^2\le 1}\left[(xz+y)\frac{\partial z}{\partial x}+(x+yz)\frac{\partial z}{\partial y}+2z^2\right]\,\mathrm{d}x\,\mathrm{d}y</span> 方程 <span class="tex-math">F=0</span> 对 <span class="tex-math">x</span> 求导，得到 <span class="tex-math tex-display">\left(z+x\frac{\partial z}{\partial x}\right)F_u+\left(1-y\frac{\partial z}{\partial x}\right)F_v=0\quad\text{即}\quad\frac{\partial z}{\partial x}=-\frac{zF_u+F_v}{xF_u-yF_v}.</span> 同样可得 <span class="tex-math">\dfrac{\partial z}{\partial y}=\dfrac{F_u+zF_v}{xF_u-yF_v}</span>. 于是可得 <span class="tex-math tex-display">x\frac{\partial z}{\partial x}+y\frac{\partial z}{\partial y}=\frac{yF_u-xF_v}{xF_u-yF_v}-z.\qquad
y\frac{\partial z}{\partial x}+x\frac{\partial z}{\partial y}=1-\frac{z\left(yF_u-xF_v\right)}{xF_u-yF_v}.</span> <span class="tex-math tex-display">(xz+y)\frac{\partial z}{\partial x}+(x+yz)\frac{\partial z}{\partial y}=1-z^2.</span> <span class="tex-math tex-display">I=\oint_L\left(xz^2+2yz\right)\,\mathrm{d}y-\left(2xz+yz^2\right)\,\mathrm{d}x=2\iint\limits_{x^2+y^2\le 1}\,\mathrm{d}x\,\mathrm{d}y=2\pi.</span></p>
</div>

## 六、（本题共 16 分，第 1 小题 6 分，第 2 小题 10 分）

<div class="exam-body" v-pre>
<p>（1）求解微分方程 <span class="tex-math">\begin{cases}\dfrac{\,\mathrm{d}y}{\,\mathrm{d}x}-xy=x\mathrm{e}^{x^2},\\[4pt] y(0)=1.\end{cases}</span></p>
<p><strong>【解答】</strong> （1）微分方程为一阶线性微分方程，解方程的通解为 <span class="tex-math tex-display">\begin{aligned}
y&amp;=\mathrm{e}^{\int x\,\mathrm{d}x}\left[\int x\mathrm{e}^{x^2}\mathrm{e}^{-\int x\,\mathrm{d}x}\,\mathrm{d}x+C\right]=\mathrm{e}^{\frac{x^2}{2}}\left[\int x\mathrm{e}^{x^2}\mathrm{e}^{-\frac{x^2}{2}}\,\mathrm{d}x+C\right]\\
&amp;=\mathrm{e}^{\frac{x^2}{2}}\left[\int x\mathrm{e}^{\frac{x^2}{2}}\,\mathrm{d}x+C\right]=\mathrm{e}^{\frac{x^2}{2}}\left[\mathrm{e}^{\frac{x^2}{2}}+C\right]=\mathrm{e}^{x^2}+C\mathrm{e}^{\frac{x^2}{2}}
\end{aligned}</span> 由 <span class="tex-math">y(0)=1</span>，得 <span class="tex-math">C=0</span>，所以 <span class="tex-math">y=\mathrm{e}^{x^2}</span>.</p>
<p>（2）如 <span class="tex-math">y=f(x)</span> 为上述方程的解，证明： <span class="tex-math tex-display">\lim_{n\to\infty}\int_0^1\frac{nf(x)}{n^2x^2+1}\,\mathrm{d}x=\frac{\pi}{2}.</span></p>
<p><strong>【解答】</strong> （2）证明：注意到 <span class="tex-math tex-display">\begin{aligned}
&amp;\lim_{n\to\infty}\int_0^1\frac{n}{n^2x^2+1}\,\mathrm{d}x=\lim_{n\to\infty}\arctan n=\frac{\pi}{2},\\
&amp;\int_0^1\frac{nf(x)}{n^2x^2+1}\,\mathrm{d}x=\int_0^1\frac{n\mathrm{e}^{x^2}}{n^2x^2+1}\,\mathrm{d}x
=\int_0^1\frac{n}{n^2x^2+1}\left(\mathrm{e}^{x^2}-1\right)\,\mathrm{d}x+\int_0^1\frac{n}{n^2x^2+1}\,\mathrm{d}x
\end{aligned}</span> <span class="tex-math">\forall\varepsilon&gt;0</span>，由 <span class="tex-math">\displaystyle\lim_{x\to 0}\left(\mathrm{e}^{x^2}-1\right)=0</span> 知 <span class="tex-math">\exists\delta&gt;0</span>，<span class="tex-math">\forall 0&lt;x&lt;\delta</span> 时，有 <span class="tex-math">\left|\mathrm{e}^{x^2}-1\right|&lt;\varepsilon\dfrac{1}{\pi}</span>，因此有 <span class="tex-math tex-display">\begin{aligned}
\int_0^1\frac{n}{n^2x^2+1}\left(\mathrm{e}^{x^2}-1\right)\,\mathrm{d}x&amp;=\int_0^{\delta}\frac{n}{n^2x^2+1}\left(\mathrm{e}^{x^2}-1\right)\,\mathrm{d}x+\int_{\delta}^1\frac{n}{n^2x^2+1}\left(\mathrm{e}^{x^2}-1\right)\,\mathrm{d}x\\
&amp;\le\frac{\varepsilon}{\pi}\int_0^{\delta}\frac{n}{n^2x^2+1}\,\mathrm{d}x+(\mathrm{e}-1)\int_{\delta}^1\frac{n}{n^2x^2+1}\,\mathrm{d}x\\
&amp;\le\frac{\varepsilon}{2}+(\mathrm{e}-1)\frac{n}{n^2\delta^2+1}(1-\delta)\le\frac{\varepsilon}{2}+(\mathrm{e}-1)\frac{n}{n^2\delta^2+1}
\end{aligned}</span> <span class="tex-math">\exists N</span>，<span class="tex-math">\forall n&gt;N</span> 时，<span class="tex-math">\dfrac{n}{n^2\delta^2+1}\le\dfrac{\varepsilon}{2(\mathrm{e}-1)}</span>，因此 <span class="tex-math tex-display">\int_0^1\frac{n}{n^2x^2+1}\left(\mathrm{e}^{x^2}-1\right)\,\mathrm{d}x&lt;\frac{\varepsilon}{2}+\frac{\varepsilon}{2}=\varepsilon,</span> 即 <span class="tex-math">\displaystyle\lim_{n\to\infty}\int_0^1\frac{n}{n^2x^2+1}\left(\mathrm{e}^{x^2}-1\right)\,\mathrm{d}x=0</span>. 所以 <span class="tex-math tex-display">\lim_{n\to\infty}\int_0^1\frac{n}{n^2x^2+1}f(x)\,\mathrm{d}x=\lim_{n\to\infty}\int_0^1\frac{n}{n^2x^2+1}\left(\mathrm{e}^{x^2}-1\right)\,\mathrm{d}x+\lim_{n\to\infty}\int_0^1\frac{n}{n^2x^2+1}\,\mathrm{d}x=\frac{\pi}{2}.</span></p>
</div>
