---
title: "第 1 届全国大学生数学竞赛决赛（数学类）试卷及参考解答"
---

# 第 1 届全国大学生数学竞赛决赛（数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-01-final-math) / [答案](/math/cmc/cmc-01-final-math-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-01-final-math-with-answers.pdf) · [⬇️ 下载 PDF（113 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-01-final-math-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-01-final-math/cmc-01-final-math.tex) · [🗂️ 原合集（第 31-32 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 221-226 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、填空题（共 8 分，每空 2 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">\beta&gt;\alpha&gt;0</span>，则 <span class="tex-math">\displaystyle\int_0^{+\infty}\frac{\mathrm{e}^{-\alpha x^2}-\mathrm{e}^{-\beta x^2}}{x^2}\,\mathrm{d}x=\underline{\hspace{2.5cm}}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\sqrt{\pi}\,(\sqrt{\beta}-\sqrt{\alpha})</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若关于 <span class="tex-math">x</span> 的方程 <span class="tex-math">kx+\dfrac{1}{x^2}=1\ (k&gt;0)</span> 在区间 <span class="tex-math">(0,+\infty)</span> 中有惟一实数解，则常数 <span class="tex-math">k=\underline{\hspace{2cm}}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{2\sqrt{3}}{9}</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设函数 <span class="tex-math">f(x)</span> 在区间 <span class="tex-math">[a,b]</span> 上连续. 由积分中值公式有 <span class="tex-math tex-display">\int_a^x f(t)\,\mathrm{d}t=(x-a)f(\xi)\quad(a\le\xi\le x&lt;b).</span> 若导数 <span class="tex-math">f_+'(a)</span> 存在且非零，则 <span class="tex-math">\displaystyle\lim_{x\to a^+}\frac{\xi-a}{x-a}</span> 的值等于 <span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac12</span>.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设 <span class="tex-math">(\vec{a}\times\vec{b})\cdot\vec{c}=6</span>，则 <span class="tex-math">[(\vec{a}+\vec{b})\times(\vec{b}+\vec{c})]\cdot(\vec{a}+\vec{c})=\underline{\hspace{2cm}}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">12</span>.</p>
</dd>
</dl>
</div>

## 二、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">(-1,1)</span> 内有定义，在 <span class="tex-math">x=0</span> 处可导，且 <span class="tex-math">f(0)=0</span>. 证明： <span class="tex-math tex-display">\lim_{n\to\infty}\sum_{k=1}^{n}f\left(\frac{k}{n^2}\right)=\frac{f'(0)}{2}.</span></p>
<p><strong>【解答】</strong> 根据题目假设和泰勒公式，有 <span class="tex-math tex-display">f(x)=f(0)+f'(0)x+\alpha(x)x,</span> 其中 <span class="tex-math">\alpha(x)</span> 是 <span class="tex-math">x</span> 的函数，<span class="tex-math">\alpha(0)=0</span> 且 <span class="tex-math">\alpha(x)\to0\ (x\to0)</span>. 因此，对于任意给定的 <span class="tex-math">\varepsilon&gt;0</span>，存在 <span class="tex-math">\delta&gt;0</span>，使得 <span class="tex-math">|x|&lt;\delta</span> 时，<span class="tex-math">|\alpha(x)|&lt;\varepsilon</span>.</p>
<p>对于任意自然数 <span class="tex-math">n</span> 和 <span class="tex-math">k\le n</span>，总有 <span class="tex-math tex-display">f\left(\frac{k}{n^2}\right)=f'(0)\frac{k}{n^2}+\alpha\left(\frac{k}{n^2}\right)\frac{k}{n^2}.</span> 取 <span class="tex-math">N&gt;\delta^{-1}</span>，对上述给定的 <span class="tex-math">\varepsilon&gt;0</span>，当 <span class="tex-math">n&gt;N,\ k\le n</span>，<span class="tex-math">\left|\alpha\left(\dfrac{k}{n^2}\right)\right|&lt;\varepsilon</span>. 于是当 <span class="tex-math">n&gt;N</span> 时， <span class="tex-math tex-display">\left|\sum_{k=1}^{n}f\left(\frac{k}{n^2}\right)-f'(0)\sum_{k=1}^{n}\frac{k}{n^2}\right|\le\varepsilon\sum_{k=1}^{n}\frac{k}{n^2}.</span> 改写该式得当 <span class="tex-math">n&gt;N</span> 时， <span class="tex-math tex-display">\left|\sum_{k=1}^{n}f\left(\frac{k}{n^2}\right)-\frac12 f'(0)\left(1+\frac1n\right)\right|\le\frac{\varepsilon}{2}\left(1+\frac1n\right).</span> 令 <span class="tex-math">n\to\infty</span>，对上式取极限即得 <span class="tex-math tex-display">\limsup_{n\to\infty}\sum_{k=1}^{n}f\left(\frac{k}{n^2}\right)\le\frac12 f'(0)+\frac{\varepsilon}{2},\qquad
\liminf_{n\to\infty}\sum_{k=1}^{n}f\left(\frac{k}{n^2}\right)\ge\frac12 f'(0)-\frac{\varepsilon}{2}.</span> 由 <span class="tex-math">\varepsilon</span> 的任意性，即得 <span class="tex-math tex-display">\limsup_{n\to\infty}\sum_{k=1}^{n}f\left(\frac{k}{n^2}\right)=\liminf_{n\to\infty}\sum_{k=1}^{n}f\left(\frac{k}{n^2}\right)=\frac12 f'(0).</span></p>
</div>

## 三、（12 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,+\infty)</span> 上一致连续，且对于固定的 <span class="tex-math">x\in[0,\infty)</span>，当自然数 <span class="tex-math">n\to\infty</span> 时 <span class="tex-math">f(x+n)\to0</span>. 证明函数序列 <span class="tex-math">\{f(x+n):n=1,2,\cdots\}</span> 在 <span class="tex-math">[0,1]</span> 上一致收敛于 0.</p>
<p><strong>【解答】</strong> 由于 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,+\infty)</span> 上一致连续，故对于任意给定的 <span class="tex-math">\varepsilon&gt;0</span>，存在一个 <span class="tex-math">\delta&gt;0</span>，当 <span class="tex-math tex-display">|x_1-x_2|&lt;\delta\quad(x_1\ge0,\ x_2\ge0)</span> 时，使得 <span class="tex-math">|f(x_1)-f(x_2)|&lt;\dfrac{\varepsilon}{2}</span>.</p>
<p>取一个充分大的自然数 <span class="tex-math">m</span>，使得 <span class="tex-math">m&gt;\delta^{-1}</span>，并在 <span class="tex-math">[0,1]</span> 中取 <span class="tex-math">m</span> 个点： <span class="tex-math tex-display">x_1=0&lt;x_2&lt;\dots&lt;x_m=1,</span> 其中 <span class="tex-math">x_j=\dfrac{j}{m}\ (j=1,2,\dots,m)</span>. 这样，对于每一个 <span class="tex-math">j</span>，<span class="tex-math">|x_{j+1}-x_j|=\dfrac1m&lt;\delta</span>.</p>
<p>由于 <span class="tex-math">\displaystyle\lim_{n\to\infty}f(x+n)=0</span>，故对每一个 <span class="tex-math">x_j</span>，存在一个 <span class="tex-math">N_j</span>，当 <span class="tex-math">n&gt;N_j</span> 时，使得 <span class="tex-math tex-display">|f(x_j+n)|&lt;\frac{\varepsilon}{2},</span> 这里的 <span class="tex-math">\varepsilon</span> 是前面给定的. 令 <span class="tex-math">N=\max\{N_1,\dots,N_m\}</span>，那么当 <span class="tex-math">n&gt;N</span> 时， <span class="tex-math tex-display">|f(x_j+n)|&lt;\frac{\varepsilon}{2},\quad\text{其中 } j=1,2,\dots,m.</span> 设 <span class="tex-math">x\in[0,1]</span> 是任意一点，这时总有一个 <span class="tex-math">x_j</span> 使得 <span class="tex-math">x\in[x_j,x_{j+1}]</span>.</p>
<p>由 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,+\infty)</span> 上一致连续性及 <span class="tex-math">|x-x_j|&lt;\delta</span> 可知， <span class="tex-math tex-display">|f(x_j+n)-f(x+n)|&lt;\frac{\varepsilon}{2}\quad(\forall n=1,2,\dots).</span> 另一方面，已经知道当 <span class="tex-math">n&gt;N</span> 时，<span class="tex-math">|f(x_j+n)|&lt;\dfrac{\varepsilon}{2}</span>，这样，由后面证得的两个式子就得，当 <span class="tex-math">n&gt;N,\ x\in[0,1]</span> 时，<span class="tex-math">|f(x+n)|&lt;\varepsilon</span>.</p>
<p>注意到这里的 <span class="tex-math">N</span> 的选取与点 <span class="tex-math">x</span> 无关，这就证实了函数序列 <span class="tex-math">\{f(x+n):n=1,2,\dots\}</span> 在 <span class="tex-math">[0,1]</span> 上一致收敛于 0.</p>
</div>

## 四、（12 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">D=\{(x,y):x^2+y^2&lt;1\}</span>，<span class="tex-math">f(x,y)</span> 在 <span class="tex-math">D</span> 内连续，<span class="tex-math">g(x,y)</span> 在 <span class="tex-math">D</span> 内连续有界，且满足条件：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>当 <span class="tex-math">x^2+y^2\to1</span> 时，<span class="tex-math">f(x,y)\to+\infty</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>在 <span class="tex-math">D</span> 内 <span class="tex-math">f</span> 与 <span class="tex-math">g</span> 有二阶偏导数，<span class="tex-math">\dfrac{\partial^2f}{\partial x^2}+\dfrac{\partial^2f}{\partial y^2}=\mathrm{e}^f</span> 和 <span class="tex-math">\dfrac{\partial^2g}{\partial x^2}+\dfrac{\partial^2g}{\partial y^2}\ge\mathrm{e}^g</span>.</p>
</dd>
</dl>
<p>证明：<span class="tex-math">f(x,y)\ge g(x,y)</span> 在 <span class="tex-math">D</span> 内处处成立.</p>
<p><strong>【解答】</strong> 用反证法. 假定该不等式在某一点不成立. 令 <span class="tex-math">F(x,y)=f(x,y)-g(x,y)</span>. 那么，根据题目假设，当 <span class="tex-math">x^2+y^2\to1</span> 时，<span class="tex-math">F(x,y)\to+\infty</span>. 这样，<span class="tex-math">F(x,y)</span> 在 <span class="tex-math">D</span> 内必然有最小值. 设最小值在 <span class="tex-math">(x_0,y_0)\in D</span> 达到. 根据反证法假设，有 <span class="tex-math tex-display">F(x_0,y_0)=f(x_0,y_0)-g(x_0,y_0)&lt;0. \tag{i}</span> 另一方面，根据题目假设，又有 <span class="tex-math tex-display">\Delta F=\Delta f-\Delta g\le\mathrm{e}^{f(x,y)}-\mathrm{e}^{g(x,y)}, \tag{ii}</span> 其中 <span class="tex-math">\Delta</span> 是拉普拉斯算子：<span class="tex-math">\Delta\equiv\dfrac{\partial^2}{\partial x^2}+\dfrac{\partial^2}{\partial y^2}</span>. 式子 (ii) 在 <span class="tex-math">D</span> 中处处成立，特别地在 <span class="tex-math">(x_0,y_0)</span> 成立： <span class="tex-math tex-display">\begin{aligned}
\Delta F_{(x_0,y_0)}&amp;=\Delta f\big|_{(x_0,y_0)}-\Delta g\big|_{(x_0,y_0)}\\
&amp;\le\mathrm{e}^{f(x_0,y_0)}-\mathrm{e}^{g(x_0,y_0)}
\end{aligned}
\tag{iii}</span> 由 (i) 与 (iii) 可知， <span class="tex-math tex-display">\Delta F_{(x_0,y_0)}&lt;0. \tag{iv}</span> 但是，<span class="tex-math">(x_0,y_0)</span> 是 <span class="tex-math">F(x,y)</span> 的极小值点，应该有 <span class="tex-math tex-display">F_{xx}(x_0,y_0)\ge0;\ F_{yy}\ge0,</span> 并因此 <span class="tex-math">\Delta F\big|_{(x_0,y_0)}\ge0</span>，这与 (iv) 矛盾. 此矛盾证明了题目中的结论成立.</p>
</div>

## 五、（共 10 分）

<div class="exam-body" v-pre>
<p>分别设 <span class="tex-math">R=\{(x,y):0\le x\le1;\ 0\le y\le1\}</span>， <span class="tex-math tex-display">R_\varepsilon=\{(x,y):0\le x\le1-\varepsilon;\ 0\le y\le1-\varepsilon\}.</span> 考虑 <span class="tex-math">I=\displaystyle\iint_R\frac{\,\mathrm{d}x\,\mathrm{d}y}{1-xy}</span> 与 <span class="tex-math">I_\varepsilon=\displaystyle\iint_{R_\varepsilon}\frac{\,\mathrm{d}x\,\mathrm{d}y}{1-xy}</span>，定义 <span class="tex-math">I=\displaystyle\lim_{\varepsilon\to0^+}I_\varepsilon</span>：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 <span class="tex-math">I=\displaystyle\sum_{n=1}^{\infty}\frac{1}{n^2}</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>利用变量替换：<span class="tex-math">\left\{\begin{aligned}u&amp;=\dfrac12(x+y)\\[2pt] v&amp;=\dfrac12(y-x)\end{aligned}\right.</span> 计算积分 <span class="tex-math">I</span> 的值，并由此推出 <span class="tex-math">\dfrac{\pi^2}{6}=\displaystyle\sum_{n=1}^{\infty}\frac{1}{n^2}</span>.</p>
</dd>
</dl>
<p><strong>【解答】</strong> 显然，<span class="tex-math">I_\varepsilon=\displaystyle\iint_{R_\varepsilon}\sum_{n=0}^{\infty}(xy)^n\,\mathrm{d}x\,\mathrm{d}y</span>.</p>
<p>注意到上述级数在 <span class="tex-math">R_\varepsilon</span> 上的一致收敛性，则有 <span class="tex-math tex-display">I_\varepsilon=\sum_{n=0}^{\infty}\int_0^{1-\varepsilon}x^n\,\mathrm{d}x\int_0^{1-\varepsilon}y^n\,\mathrm{d}y=\sum_{n=1}^{\infty}\frac{(1-\varepsilon)^{2n}}{n^2}.</span> 由于 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{x^{2n}}{n^2}</span> 在点 <span class="tex-math">x=1</span> 收敛，故有 <span class="tex-math">I=\displaystyle\lim_{\varepsilon\to0^+}I_\varepsilon=\sum_{n=1}^{\infty}\frac{1}{n^2}</span>.</p>
<p>下面证明 <span class="tex-math">I=\dfrac{\pi^2}{6}</span>. 在给定的变换下， <span class="tex-math tex-display">x=u-v,\quad y=u+v,</span> 那么 <span class="tex-math">\dfrac{1}{1-xy}=\dfrac{1}{1-u^2+v^2}</span>，变换的雅可比行列式， <span class="tex-math tex-display">J=\left|\frac{\partial(x,y)}{\partial(u,v)}\right|=2.</span> 假定正方形 <span class="tex-math">R</span> 在给定变换下的像为 <span class="tex-math">\widetilde{R}</span>，那么根据 <span class="tex-math">\widetilde{R}</span> 的图象以及被积函数的特征，我们有 <span class="tex-math tex-display">\begin{aligned}
I&amp;=2\iint_{\widetilde{R}}\frac{1}{1-u^2+v^2}\,\mathrm{d}u\,\mathrm{d}v\\
&amp;=4\int_0^{\frac12}\left(\int_0^{u}\frac{\,\mathrm{d}v}{1-u^2+v^2}\right)\,\mathrm{d}u+4\int_{\frac12}^{1}\left(\int_0^{1-u}\frac{\,\mathrm{d}v}{1-u^2+v^2}\right)\,\mathrm{d}u
\end{aligned}</span> 利用 <span class="tex-math">\displaystyle\int\frac{\,\mathrm{d}x}{a^2+x^2}=\frac1a\arctan\frac{x}{a}+C\ (a&gt;0)</span>，又得 <span class="tex-math tex-display">I=4\int_0^{\frac12}\frac{\arctan\left(\dfrac{u}{\sqrt{1-u^2}}\right)}{\sqrt{1-u^2}}\,\mathrm{d}u+4\int_{\frac12}^{1}\frac{\arctan\left(\dfrac{1-u}{\sqrt{1-u^2}}\right)}{\sqrt{1-u^2}}\,\mathrm{d}u.</span> 令 <span class="tex-math">g(u)=\arctan\dfrac{u}{\sqrt{1-u^2}}</span>； <span class="tex-math tex-display">h(u)=\arctan\frac{1-u}{\sqrt{1-u^2}}=\arctan\sqrt{\frac{1-u}{1+u}},</span> 那么 <span class="tex-math">g'(u)=\dfrac{1}{\sqrt{1-u^2}}</span>；<span class="tex-math">h'(u)=-\dfrac{2}{\sqrt{1-u^2}}</span>（原文如此）. 最后，得到 <span class="tex-math tex-display">\begin{aligned}
I&amp;=4\int_0^{\frac12}g'(u)g(u)\,\mathrm{d}u-8\int_{\frac12}^{1}h'(u)h(u)\,\mathrm{d}u\\
&amp;=2[g(u)]^2\Big|_0^{\frac12}-4[h(u)]^2\Big|_{\frac12}^{1}\\
&amp;=2\left(\frac{\pi}{6}\right)^2-0-0+4\left(\frac{\pi}{6}\right)^2=\frac{\pi^2}{6}
\end{aligned}</span></p>
</div>

## 六、（13 分）

<div class="exam-body" v-pre>
<p>已知两直线的方程：<span class="tex-math">L:x=y=z</span>，<span class="tex-math">L':\dfrac{x}{1}=\dfrac{y}{a}=\dfrac{z-b}{1}</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>问：参数 <span class="tex-math">a,b</span> 满足什么条件时，<span class="tex-math">L</span> 与 <span class="tex-math">L'</span> 是异面直线？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>当 <span class="tex-math">L</span> 与 <span class="tex-math">L'</span> 不重合时，求 <span class="tex-math">L'</span> 绕 <span class="tex-math">L</span> 旋转所生成的旋转面 <span class="tex-math">\pi</span> 的方程，并指出曲面 <span class="tex-math">\pi</span> 的类型.</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) <span class="tex-math">L,L'</span> 的方向向量分别为 <span class="tex-math tex-display">\vec{n}=(1,1,1),\quad\vec{n'}=(1,a,1).</span> 分别取 <span class="tex-math">L,L'</span> 上的点 <span class="tex-math">O(0,0,0)</span>，<span class="tex-math">P(0,0,b)</span>. <span class="tex-math">L</span> 与 <span class="tex-math">L'</span> 是异面直线当且仅当矢量 <span class="tex-math">\vec{n},\vec{n'},\overrightarrow{OP}</span> 不共面，即它们的混合积不为零： <span class="tex-math tex-display">(\vec{n},\vec{n'},\overrightarrow{OP})=\begin{vmatrix}1&amp;1&amp;1\\1&amp;a&amp;1\\0&amp;0&amp;b\end{vmatrix}=(a-1)b\ne0,</span> 所以，<span class="tex-math">L</span> 与 <span class="tex-math">L'</span> 是异面直线当且仅当 <span class="tex-math">a\ne1</span> 且 <span class="tex-math">b\ne0</span>.</p>
<p>(2) 假设 <span class="tex-math">P(x,y,z)</span> 是 <span class="tex-math">\pi</span> 上任一点，于是 <span class="tex-math">P</span> 必定是 <span class="tex-math">L'</span> 上一点 <span class="tex-math">P'(x',y',z')</span> 绕 <span class="tex-math">L</span> 旋转所生成的. 由于 <span class="tex-math">\overrightarrow{P'P}</span> 与 <span class="tex-math">L</span> 垂直，所以， <span class="tex-math tex-display">(x-x')+(y-y')+(z-z')=0\qquad\text{\textcircled{1}}</span> 又由于 <span class="tex-math">P'</span> 在 <span class="tex-math">L'</span> 上，所以， <span class="tex-math tex-display">\frac{x'}{1}=\frac{y'}{a}=\frac{z'-b}{1},\qquad\text{\textcircled{2}}</span> 因为 <span class="tex-math">L</span> 经过坐标原点，所以，<span class="tex-math">P,P'</span> 到原点的距离相等，故， <span class="tex-math tex-display">x^2+y^2+z^2=x'^2+y'^2+z'^2,\qquad\text{\textcircled{3}}</span> 将 ①，②，③ 联立，消去其中的 <span class="tex-math">x',y',z'</span>： 令 <span class="tex-math">\dfrac{x'}{1}=\dfrac{y'}{a}=\dfrac{z'-b}{1}=t</span>，将 <span class="tex-math">x',y',z'</span> 用 <span class="tex-math">t</span> 表示： <span class="tex-math tex-display">x'=t,\quad y'=at,\quad z'=t+b,\qquad\text{\textcircled{4}}</span> 将 ④ 代入 ①，得 <span class="tex-math tex-display">(a+2)t=x+y+z-b,\qquad\text{\textcircled{5}}</span> 当 <span class="tex-math">a\ne-2</span>，即 <span class="tex-math">L</span> 与 <span class="tex-math">L'</span> 不垂直时，解得 <span class="tex-math tex-display">t=\frac{1}{a+2}(x+y+z-b),</span> 据此，再将 ④ 代入 ③，得到 <span class="tex-math">\pi</span> 的方程： <span class="tex-math tex-display">\begin{gathered}
x^2+y^2+z^2-\frac{a^2+2}{(a+2)^2}(x+y+z-b)^2\\
-\frac{2b}{a+2}(x+y+z-b)-b^2=0
\end{gathered}</span> 当 <span class="tex-math">a=-2</span> 时，由 ⑤ 得，<span class="tex-math">x+y+z=b</span>，这表明，<span class="tex-math">\pi</span> 在这个平面上. 同时，将 ④ 代入 ③，有 <span class="tex-math tex-display">x^2+y^2+z^2=6t^2+2bt+b^2=6\left(t+\frac16 b\right)^2+\frac56 b^2.</span> 由于 <span class="tex-math">t</span> 可以是任意的，所以，这时，<span class="tex-math">\pi</span> 的方程为： <span class="tex-math tex-display">\begin{cases}
x+y+z=b\\
x^2+y^2+z^2\ge\dfrac56 b^2
\end{cases}</span> <span class="tex-math">\pi</span> 的类型：<span class="tex-math">a=1</span> 且 <span class="tex-math">b\ne0</span> 时，<span class="tex-math">L</span> 与 <span class="tex-math">L'</span> 平行，<span class="tex-math">\pi</span> 是一柱面；<span class="tex-math">a\ne1</span> 且 <span class="tex-math">b=0</span> 时，<span class="tex-math">L</span> 与 <span class="tex-math">L'</span> 相交，<span class="tex-math">\pi</span> 是一锥面（<span class="tex-math">a=-2</span> 时 <span class="tex-math">\pi</span> 是平面）；当 <span class="tex-math">a\ne1</span> 且 <span class="tex-math">b\ne0</span> 时，<span class="tex-math">\pi</span> 是单叶双曲面（<span class="tex-math">a=-2</span> 时，<span class="tex-math">\pi</span> 是去掉一个圆盘后的平面）.</p>
</div>

## 七、（20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A,B</span> 均为 <span class="tex-math">n</span> 阶半正定实对称矩阵，且满足 <span class="tex-math">n-1\le\operatorname{rank}A\le n</span>. 证明存在实可逆矩阵 <span class="tex-math">C</span> 使得 <span class="tex-math">C^TAC</span>，<span class="tex-math">C^TBC</span> 均为对角阵.</p>
<p><strong>【解答】</strong> (1) <span class="tex-math">A</span> 的秩为 <span class="tex-math">n</span> 的情形：此时，<span class="tex-math">A</span> 为正定阵. 于是存在可逆矩阵 <span class="tex-math">P</span> 使得 <span class="tex-math">P^TAP=E</span>. 因为 <span class="tex-math">P^TBP</span> 是实对称矩阵，所以存在正交矩阵 <span class="tex-math">Q</span> 使得 <span class="tex-math">Q^T(P^TBP)Q=\Lambda</span> 是对角矩阵. 令 <span class="tex-math">C=PQ</span>，则有 <span class="tex-math">C^TAC=E</span>，<span class="tex-math">C^TBC=\Lambda</span> 都是对角阵.</p>
<p>(2) <span class="tex-math">A</span> 的秩为 <span class="tex-math">n-1</span> 的情形：此时，存在实可逆矩阵 <span class="tex-math">P</span> 使得 <span class="tex-math">P^TAP=\begin{pmatrix}E_{n-1}&amp;0\\0&amp;0\end{pmatrix}</span>. 因为 <span class="tex-math">P^TBP</span> 是实对称矩阵，所以，可以假定 <span class="tex-math">P^TBP=\begin{pmatrix}B_{n-1}&amp;\alpha\\\alpha^T&amp;b\end{pmatrix}</span>，其中 <span class="tex-math">B_{n-1}</span> 是 <span class="tex-math">n-1</span> 阶实对称矩阵.</p>
<p>因为 <span class="tex-math">B_{n-1}</span> 是 <span class="tex-math">n-1</span> 阶实对称矩阵，所以存在 <span class="tex-math">n-1</span> 阶正交矩阵 <span class="tex-math">Q_{n-1}</span>，使得 <span class="tex-math tex-display">Q_{n-1}^TB_{n-1}Q_{n-1}=\begin{pmatrix}\lambda_1&amp;0&amp;0\\0&amp;\ddots&amp;0\\0&amp;0&amp;\lambda_n\end{pmatrix}=\Lambda_{n-1}</span> 为对角阵. 令 <span class="tex-math">Q=\begin{pmatrix}Q_{n-1}&amp;\\&amp;1\end{pmatrix}</span>，<span class="tex-math">C=PQ</span>，则 <span class="tex-math">C^TAC</span>，<span class="tex-math">C^TBC</span> 可以表示为 <span class="tex-math tex-display">C^TAC=\begin{pmatrix}E_{n-1}&amp;\\&amp;0\end{pmatrix},\quad C^TBC=\begin{pmatrix}\Lambda_{n-1}&amp;\eta\\\eta^T&amp;d\end{pmatrix},</span> 其中 <span class="tex-math">\eta=(d_1,d_2,\dots,d_{n-1})^T</span> 是 <span class="tex-math">n-1</span> 维列向量.</p>
<p>为简化记号，不妨假定 <span class="tex-math tex-display">A=\begin{pmatrix}E_{n-1}&amp;\\&amp;0\end{pmatrix},\quad B=\begin{pmatrix}\Lambda_{n-1}&amp;\eta\\\eta^T&amp;d\end{pmatrix}.</span> 如果 <span class="tex-math">d=0</span>，由于 <span class="tex-math">B</span> 是半正定的，<span class="tex-math">B</span> 的各个主子式均 <span class="tex-math">\ge0</span>. 考虑 <span class="tex-math">B</span> 的含 <span class="tex-math">d</span> 的各个 2 阶主子式，容易知道，<span class="tex-math">\eta=0</span>. 此时 <span class="tex-math">B</span> 已经是对角阵了，如所需.</p>
<p>现假设 <span class="tex-math">d\ne0</span>. 显然，对于任意实数 <span class="tex-math">k</span>，<span class="tex-math">A,B</span> 可以通过合同变换同时化成对角阵当且仅当同一合同变换可以将 <span class="tex-math">A,\ kA+B</span> 同时化成对角阵. 由于 <span class="tex-math">k\ge0</span> 时，<span class="tex-math">kA+B</span> 仍然是半正定矩阵，由 (1)，我们只需要证明：存在 <span class="tex-math">k\ge0</span>，<span class="tex-math">kA+B</span> 是可逆矩阵即可.</p>
<p>注意到，当 <span class="tex-math">k+\lambda_i</span> 都不是 0 时，行列式 <span class="tex-math tex-display">\begin{aligned}
|kA+B|&amp;=\begin{vmatrix}
k+\lambda_1 &amp; &amp; &amp; d_1\\
 &amp; \ddots &amp; &amp; \vdots\\
 &amp; &amp; k+\lambda_{n-1} &amp; d_{n-1}\\
d_1 &amp; \cdots &amp; d_{n-1} &amp; d
\end{vmatrix}\\
&amp;=\left(d-\sum_{i=1}^{n-1}\frac{d_i^2}{k+\lambda_i}\right)\prod_{j=1}^{n-1}(k+\lambda_i)
\end{aligned}</span> 故只要 <span class="tex-math">k</span> 足够大就能保证 <span class="tex-math">kA+B</span> 是可逆矩阵. 从而 <span class="tex-math">A,B</span> 可以通过合同变换同时化成对角阵.</p>
</div>

## 八、（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">V</span> 是复数域 <span class="tex-math">\mathbb{C}</span> 上的 <span class="tex-math">n</span> 维线性空间，<span class="tex-math">f_j:V\to\mathbb{C}</span> 是非零的线性函数，<span class="tex-math">j=1,2</span>. 若不存在 <span class="tex-math">0\ne c\in\mathbb{C}</span> 使得 <span class="tex-math">f_1=cf_2</span>，证明：任意的 <span class="tex-math">\alpha\in V</span> 都可表为 <span class="tex-math">\alpha=\alpha_1+\alpha_2</span> 使得 <span class="tex-math tex-display">f_1(\alpha)=f_1(\alpha_2),\quad f_2(\alpha)=f_2(\alpha_1).</span></p>
<p><strong>【解答】</strong> 记 <span class="tex-math">E_j=\operatorname{Ker}f_j</span>，<span class="tex-math">j=1,2</span>. 由 <span class="tex-math">f_j\ne0</span> 知 <span class="tex-math">\dim E_j=n-1</span>，<span class="tex-math">j=1,2</span>. 不失一般性，可令 <span class="tex-math tex-display">\begin{gathered}
V=\mathbb{C}^n=\left\{\alpha=(x_1,\dots,x_n):x_1,x_2,\dots,x_n\in\mathbb{C}\right\}\\
f_j(\alpha)=a_{j1}x_1+a_{j2}x_2+\dots+a_{jn}x_n,\quad j=1,2
\end{gathered}</span> 由 <span class="tex-math">f_1\ne0</span>，<span class="tex-math">f_2\ne0</span>，<span class="tex-math">f_1\ne cf_2</span>，<span class="tex-math">\forall c\in\mathbb{C}</span>，知 <span class="tex-math tex-display">\begin{cases}
a_{11}x_1+a_{12}x_2+\dots+a_{1n}x_n=0\\
a_{21}x_1+a_{22}x_2+\dots+a_{2n}x_n=0
\end{cases}</span> 的系数矩阵之秩为 2. 因此其解空间维数为 <span class="tex-math">n-2</span>，即 <span class="tex-math">\dim(E_1\cap E_2)=n-2</span>. 但 <span class="tex-math tex-display">\dim E_1+\dim E_2=\dim(E_1+E_2)+\dim(E_1\cap E_2),</span> 故有 <span class="tex-math">\dim(E_1+E_2)=n</span>，即 <span class="tex-math">E_1+E_2=V</span>.</p>
<p>现在，任意的 <span class="tex-math">\alpha\in V</span> 都可表为 <span class="tex-math">\alpha=\alpha_1+\alpha_2</span>，其中 <span class="tex-math">\alpha_1\in E_1</span>，<span class="tex-math">\alpha_2\in E_2</span>. 注意到 <span class="tex-math">f_1(\alpha_1)=0</span>，<span class="tex-math">f_2(\alpha_2)=0</span>，因此 <span class="tex-math tex-display">f_1(\alpha)=f_1(\alpha_2),\quad f_2(\alpha)=f_2(\alpha_1).</span></p>
</div>
