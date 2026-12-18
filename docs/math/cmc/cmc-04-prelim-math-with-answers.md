---
title: "第 4 届全国大学生数学竞赛初赛（数学类）试卷及参考解答"
---

# 第 4 届全国大学生数学竞赛初赛（数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-04-prelim-math) / [答案](/math/cmc/cmc-04-prelim-math-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-04-prelim-math-with-answers.pdf) · [⬇️ 下载 PDF（78 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-04-prelim-math-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-04-prelim-math/cmc-04-prelim-math.tex) · [🗂️ 原合集（第 4 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 101-104 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\Gamma</span> 为椭圆抛物面 <span class="tex-math">z=3x^2+4y^2+1</span>. 从原点作 <span class="tex-math">\Gamma</span> 的切锥面。求切锥面的方程。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">(x,y,z)</span> 为切锥面上的点（非原点）. 存在唯一 <span class="tex-math">t</span> 使得 <span class="tex-math">t(x,y,z)</span> 落在椭圆抛物面上. 于是有 <span class="tex-math tex-display">tz=\left(3x^2+4y^2\right)t^2+1,</span> 并且这个关于 <span class="tex-math">t</span> 的二次方程只有一个根. 于是，判别式 <span class="tex-math tex-display">\Delta=z^2-4\left(3x^2+4y^2\right)=0.</span> 这就是所求的切锥面的方程.</p>
</div>

## 二、（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\Gamma</span> 为抛物线，<span class="tex-math">P</span> 是与焦点位于抛物线同侧的一点。过 <span class="tex-math">P</span> 的直线 <span class="tex-math">L</span> 与 <span class="tex-math">\Gamma</span> 围成的有界区域的面积记作 <span class="tex-math">A(L)</span>。证明：<span class="tex-math">A(L)</span> 取最小值当且仅当 <span class="tex-math">P</span> 恰为 <span class="tex-math">L</span> 被 <span class="tex-math">\Gamma</span> 所截出的线段的中点。</p>
<p><strong>【解答】</strong> 不妨设抛物线方程为 <span class="tex-math">y=x^2</span>，<span class="tex-math">P(x_0,y_0)</span>. <span class="tex-math">P</span> 与焦点在抛物线的同侧，则 <span class="tex-math">y_0&gt;x_0^2</span>. 设 <span class="tex-math">L</span> 的方程为 <span class="tex-math">y=k(x-x_0)+y_0</span>. <span class="tex-math">L</span> 与 <span class="tex-math">\Gamma</span> 的交点的 <span class="tex-math">x</span> 坐标满足 <span class="tex-math tex-display">x^2=k(x-x_0)+y_0.</span> 有两个解 <span class="tex-math">x_1&lt;x_2</span> 满足 <span class="tex-math">x_1+x_2=k</span>，<span class="tex-math">x_1x_2=kx_0-y_0</span>.</p>
<p><span class="tex-math">L</span> 与 <span class="tex-math">x</span> 轴，<span class="tex-math">x=x_1</span>，<span class="tex-math">x=x_2</span> 构成的梯形面积 <span class="tex-math tex-display">D=\frac12\left(x_1^2+x_2^2\right)\left(x_2-x_1\right),</span> 抛物线与 <span class="tex-math">x</span> 轴，<span class="tex-math">x=x_1</span>，<span class="tex-math">x=x_2</span> 构成区域的面积为 <span class="tex-math tex-display">\int_{x_1}^{x_2}x^2\,\mathrm{d}x=\frac13\left(x_2^3-x_1^3\right).</span> 于是有 <span class="tex-math tex-display">\begin{align*}
A(L)&amp;=\frac12\left(x_1^2+x_2^2\right)\left(x_2-x_1\right)-\frac13\left(x_2^3-x_1^3\right)=\frac16\left(x_2-x_1\right)^3.\\
36A(L)^2&amp;=\left(x_2-x_1\right)^6=\left[\left(x_2+x_1\right)^2-4x_1x_2\right]^3\\
&amp;=\left(k^2-4kx_0+4y_0\right)^3=\left(\left(k-2x_0\right)^2+4\left(y_0-x_0^2\right)\right)^3\\
&amp;\ge 64\left(y_0-x_0^2\right)^3.
\end{align*}</span> 等式成立当且仅当 <span class="tex-math">A(L)</span> 取最小值，当且仅当 <span class="tex-math">k=2x_0</span>，即 <span class="tex-math">x_1+x_2=2x_0</span>.</p>
</div>

## 三、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f\in C^1[0,+\infty)</span>，<span class="tex-math">f(0)&gt;0</span>，<span class="tex-math">f'(x)\ge 0</span>，<span class="tex-math">\forall x\in[0,+\infty)</span>. 已知 <span class="tex-math tex-display">\int_0^{+\infty}\frac{1}{f(x)+f'(x)}\,\mathrm{d}x&lt;+\infty,\quad\text{求证}\ \int_0^{+\infty}\frac{1}{f(x)}\,\mathrm{d}x&lt;+\infty.</span></p>
<p><strong>【解答】</strong> 由于 <span class="tex-math">f'(x)\ge 0</span>，有 <span class="tex-math tex-display">0\le\int_0^N\frac{1}{f(x)}\,\mathrm{d}x-\int_0^N\frac{1}{f(x)+f'(x)}\,\mathrm{d}x\le\int_0^N\frac{f'(x)}{f(x)\bigl(f(x)+f'(x)\bigr)}\,\mathrm{d}x</span> 取极限，有 <span class="tex-math tex-display">\begin{align*}
\lim_{N\to+\infty}\int_0^N\frac{f'(x)}{f(x)\bigl(f(x)+f'(x)\bigr)}\,\mathrm{d}x
&amp;\le\lim_{N\to+\infty}\int_0^N\frac{f'(x)}{f^2(x)}\,\mathrm{d}x\\
&amp;=\lim_{N\to+\infty}\left[-\frac{1}{f(x)}\right]_0^N=\frac{1}{f(0)}.
\end{align*}</span> 所以由已知条件，有 <span class="tex-math tex-display">\int_0^{+\infty}\frac{1}{f(x)}\,\mathrm{d}x\le\int_0^{+\infty}\frac{1}{f(x)+f'(x)}\,\mathrm{d}x+\frac{1}{f(0)}&lt;+\infty.</span></p>
</div>

## 四、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A,B,C</span> 均为 <span class="tex-math">n</span> 阶正定矩阵，<span class="tex-math">P(t)=At^2+Bt+C</span>，<span class="tex-math">f(t)=\det P(t)</span>，其中 <span class="tex-math">t</span> 为未定元，<span class="tex-math">\det P(t)</span> 表示 <span class="tex-math">P(t)</span> 的行列式。若 <span class="tex-math">\lambda</span> 是 <span class="tex-math">f(t)</span> 的根，试证明：<span class="tex-math">\operatorname{Re}(\lambda)&lt;0</span>，这里 <span class="tex-math">\operatorname{Re}(\lambda)</span> 表示 <span class="tex-math">\lambda</span> 的实部。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">\lambda</span> 是 <span class="tex-math">f(t)</span> 的根，则有 <span class="tex-math">\det P(t)=0</span>. 从而 <span class="tex-math">P(t)</span> 的 <span class="tex-math">n</span> 个列线性相关. 于是存在 <span class="tex-math">\alpha\neq 0</span>，使得 <span class="tex-math">P(\lambda)\alpha=0</span>，进而 <span class="tex-math">\alpha^*P(\lambda)\alpha=0</span>.</p>
<p>具体地，<span class="tex-math">\alpha^*A\alpha\lambda^2+\alpha^*B\alpha\lambda+\alpha^*C\alpha=0</span>. 令 <span class="tex-math tex-display">a=\alpha^*A\alpha,\quad b=\alpha^*B\alpha,\quad c=\alpha^*C\alpha,</span> 则 <span class="tex-math">A,B,C</span> 皆为正定矩阵知 <span class="tex-math">a&gt;0</span>，<span class="tex-math">b&gt;0</span>，<span class="tex-math">c&gt;0</span>，且 <span class="tex-math">\lambda=\dfrac{-b\pm\sqrt{b^2-4ac}}{2a}</span>.</p>
<p>注意到，当 <span class="tex-math">b^2-4ac\ge 0</span> 时，<span class="tex-math">\sqrt{b^2-4ac}&lt;b</span>，从而有 <span class="tex-math tex-display">\operatorname{Re}\lambda=\frac{-b\pm\sqrt{b^2-4ac}}{2a}&lt;0.</span> 当 <span class="tex-math">b^2-4ac&lt;0</span> 时，<span class="tex-math">\sqrt{b^2-4ac}=\mathrm{i}\sqrt{4ac-b^2}</span>，从而有 <span class="tex-math">\operatorname{Re}\lambda=\dfrac{-b}{2a}&lt;0</span>.</p>
</div>

## 五、（10 分）

<div class="exam-body" v-pre>
<p>已知 <span class="tex-math">\dfrac{(1+x)^n}{(1-x)^3}=\displaystyle\sum_{i=0}^{\infty}a_ix^i</span>，<span class="tex-math">|x|&lt;1</span>，<span class="tex-math">n</span> 为正整数，求 <span class="tex-math">\displaystyle\sum_{i=0}^{n-1}a_i</span>.</p>
<p><strong>【解答】</strong> 由于 <span class="tex-math">\displaystyle\sum_{i=0}^{n-1}a_i</span> 恰为 <span class="tex-math">\dfrac{(1+x)^n}{(1-x)^3}\cdot\dfrac{1}{1-x}</span> 展开式中 <span class="tex-math">x^{n-1}</span> 的系数， <span class="tex-math tex-display">\frac{(1+x)^n}{(1-x)^4}=\frac{\bigl(2-(1-x)\bigr)^n}{(1-x)^4}=\sum_{i=0}^{n}(-1)^iC_n^i2^{n-i}(1-x)^{i-4},</span> 其 <span class="tex-math">x^{n-1}</span> 项系数等于 <span class="tex-math tex-display">\begin{aligned}
&amp;2^n(1-x)^{-4}-n2^{n-1}(1-x)^{-3}+\frac{n(n-1)}{2}2^{n-2}(1-x)^{-2}\\
&amp;\qquad-\frac{n(n-1)(n-2)}{6}2^{n-3}(1-x)^{-1}
\end{aligned}</span> 的 <span class="tex-math">x^{n-1}</span> 项系数，也就等于 <span class="tex-math tex-display">\begin{aligned}
&amp;\frac{2^n}{3!}\left((1-x)^{-1}\right)'''-\frac{n2^{n-1}}{2!}\left((1-x)^{-1}\right)''+\frac{n(n-1)2^{n-2}}{2}\left((1-x)^{-1}\right)'\\
&amp;\qquad-\frac{n(n-1)(n-2)2^{n-3}}{6}(1-x)^{-1}
\end{aligned}</span> 的 <span class="tex-math">x^{n-1}</span> 项系数，它等于 <span class="tex-math tex-display">\begin{aligned}
&amp;\frac{2^n}{3!}(n+2)(n+1)n-\frac{n2^{n-1}}{2!}(n+1)n+\frac{n(n-1)2^{n-2}}{2}n\\
&amp;\qquad-\frac{n(n-1)(n-2)2^{n-3}}{6}.
\end{aligned}</span> 所以 <span class="tex-math">\displaystyle\sum_{i=0}^{n-1}a_i=\frac{n(n+2)(n+7)}{3}2^{n-4}</span>.</p>
</div>

## 六、（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f:[0,1]\to R</span> 可微， <span class="tex-math tex-display">f(0)=f(10,\ \int_0^1f(x)\,\mathrm{d}x=0\ \text{且}\ f'(x)\neq 1,\ \forall x\in[0,1].</span> （“<span class="tex-math">f(10,</span>”原文如此，应为“<span class="tex-math">f(1)</span>，”.）</p>
<p>求证：对于任意正整数 <span class="tex-math">n</span>，有 <span class="tex-math">\displaystyle\left|\sum_{k=0}^{n-1}f\left(\frac kn\right)\right|&lt;\frac12</span>.</p>
<p><strong>【解答】</strong> 由于 <span class="tex-math">f(0)=f(1)</span>，故存在 <span class="tex-math">c\in(0,1)</span> 使得 <span class="tex-math">f'(c)=0</span>.</p>
<p>又 <span class="tex-math">f'(x)\neq 1</span>，<span class="tex-math">\forall x\in[0,1]</span>，由导函数介值性质恒有 <span class="tex-math">f'(x)&lt;1</span>. 令 <span class="tex-math">g(x)=f(x)-x</span>，则 <span class="tex-math">g(x)</span> 为单调下降函数. 故 <span class="tex-math tex-display">\begin{align*}
-\frac12+\frac1n=\int_0^1g(x)\,\mathrm{d}x+\frac1n&amp;&gt;\frac1n\left(\sum_{k=1}^{n}g\left(\frac kn\right)+1\right)\\
&amp;=\frac1n\sum_{k=0}^{n-1}g\left(\frac kn\right)&gt;\int_0^1g(x)\,\mathrm{d}x=-\frac12.
\end{align*}</span> 于是有 <span class="tex-math tex-display">\left|\sum_{k=0}^{n-1}f\left(\frac kn\right)\right|=\left|\sum_{k=0}^{n-1}g\left(\frac kn\right)+\frac{n-1}{2}\right|&lt;\frac12.</span></p>
</div>

## 七、（25 分）

<div class="exam-body" v-pre>
<p>已知实矩阵 <span class="tex-math">A=\begin{pmatrix}2&amp;2\\2&amp;a\end{pmatrix}</span>，<span class="tex-math">B=\begin{pmatrix}4&amp;b\\3&amp;1\end{pmatrix}</span>. 证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>矩阵方程 <span class="tex-math">AX=B</span> 有解但 <span class="tex-math">BY=A</span> 无解的重要条件（原文如此，应为“充要条件”，下同）是 <span class="tex-math">a\neq 2</span>，<span class="tex-math">b=\dfrac43</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">A</span> 相似于 <span class="tex-math">B</span> 的重要条件是 <span class="tex-math">a=3</span>，<span class="tex-math">b=\dfrac23</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">A</span> 合同于 <span class="tex-math">B</span> 的重要条件是 <span class="tex-math">a&lt;2</span>，<span class="tex-math">b=3</span>.</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 矩阵方程 <span class="tex-math">AX=B</span> 有解等价于 <span class="tex-math">B</span> 的列向量可由 <span class="tex-math">A</span> 的列向量线性表示. <span class="tex-math">BY=A</span> 无解等价于 <span class="tex-math">A</span> 的某个列向量不能由 <span class="tex-math">B</span> 的列向量线性表示. 对 <span class="tex-math">(A,B)</span> 作初等行变换： <span class="tex-math tex-display">\begin{pmatrix}2&amp;2&amp;4&amp;b\\2&amp;a&amp;3&amp;1\end{pmatrix}\to\begin{pmatrix}2&amp;2&amp;4&amp;b\\0&amp;a-2&amp;-1&amp;1-b\end{pmatrix}</span> 可知，<span class="tex-math">B</span> 的列向量组可由 <span class="tex-math">A</span> 的列向量线性表示当且仅当 <span class="tex-math">a\neq 2</span>. 对矩阵 <span class="tex-math">(B,A)</span> 做初等行变换： <span class="tex-math tex-display">(B,A)=\begin{pmatrix}4&amp;b&amp;2&amp;2\\3&amp;1&amp;2&amp;a\end{pmatrix}\to\begin{pmatrix}4&amp;b&amp;2&amp;2\\0&amp;1-3b/4&amp;1/2&amp;a-3/2\end{pmatrix}</span> 由此可知 <span class="tex-math">A</span> 的列向量组不能由 <span class="tex-math">B</span> 的列向量线性表示的重要条件是 <span class="tex-math">b=\dfrac43</span>. 所以矩阵方程 <span class="tex-math">AX=B</span> 有解但 <span class="tex-math">BY=A</span> 无解的重要条件是 <span class="tex-math">a\neq 2</span>，<span class="tex-math">b=\dfrac43</span>.</p>
<p>(2) 若 <span class="tex-math">A,B</span> 相似，则有 <span class="tex-math">\operatorname{tr}A=\operatorname{tr}B</span> 且 <span class="tex-math">|A|=|B|</span>，故有 <span class="tex-math">a=3</span>，<span class="tex-math">b=\dfrac23</span>. 反之，若 <span class="tex-math">a=3</span>，<span class="tex-math">b=\dfrac23</span>，则有 <span class="tex-math tex-display">A=\begin{pmatrix}2&amp;2\\2&amp;3\end{pmatrix},\quad B=\begin{pmatrix}4&amp;2/3\\3&amp;1\end{pmatrix},</span> <span class="tex-math">A</span> 和 <span class="tex-math">B</span> 的特征多项式均为 <span class="tex-math">\lambda^2-5\lambda+2</span>. 由于 <span class="tex-math">\lambda^2-5\lambda+2=0</span> 有两个不同的根，从而 <span class="tex-math">A</span> 和 <span class="tex-math">B</span> 都可以相似于同一对角阵，所以 <span class="tex-math">A</span> 和 <span class="tex-math">B</span> 相似.</p>
<p>(3) 由于 <span class="tex-math">A</span> 为对称阵，若 <span class="tex-math">A</span> 和 <span class="tex-math">B</span> 合同，则 <span class="tex-math">B</span> 也是对称阵，故 <span class="tex-math">b=3</span>. 矩阵 <span class="tex-math">B</span> 对应的二次型为 <span class="tex-math tex-display">g(x_1,x_2)=4x_1^2+6x_1x_2+x_2^2=(3x_1+x_2)^2-5x_1^2.</span> 在可逆线性变换 <span class="tex-math">y_1=3x_1+x_2</span>，<span class="tex-math">y_2=x_1</span> 下，<span class="tex-math">g(x_1,x_2)</span> 变成标准型：<span class="tex-math">y_1^2-5y_2^2</span>. 由此，<span class="tex-math">B</span> 的正、负惯性指数为 1. 类似地，<span class="tex-math">A</span> 的对应二次型为 <span class="tex-math tex-display">f(x_1,x_2)=2x_1^2+4x_1x_2+ax_2^2=2(x_1+x_2)^2+(a-2)x_2^2.</span> 在可逆线性变换 <span class="tex-math">z_1=x_1+x_2</span>，<span class="tex-math">z_2=x_2</span> 下，<span class="tex-math">f(x_1,x_2)</span> 变成标准型：<span class="tex-math">2z_1^2+(a-2)z_2^2</span>. <span class="tex-math">A</span> 和 <span class="tex-math">B</span> 合同的充要条件是它们有相同的正、负惯性指数，故 <span class="tex-math">A</span> 和 <span class="tex-math">B</span> 合同充要条件是 <span class="tex-math">a&lt;2</span>，<span class="tex-math">b=3</span>.</p>
</div>
