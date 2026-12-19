---
title: "2009 年秋季学期复变函数（B）期末试卷及参考解答"
---

# 2009 年秋季学期复变函数（B）期末试卷及参考解答

<div class="exam-links">

[试题](/math/complex-functions/2009-fall-final-b) / [答案](/math/complex-functions/2009-fall-final-b-answers) / **试题+答案** · [下载 PDF（112 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/complex-functions/pdf/2009-fall-final-b-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/complex-functions/latex/2009-fall-final-b/2009-fall-final-b.tex)

</div>

## 一、填空题（每题 3 分，共 18 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>若 <span class="tex-math">\mathrm{e}^{\mathrm{i}(z-2)} = 2</span>，则 <span class="tex-math">z = \underline{\hspace{3cm}}</span></p>
<p><strong>【解答】</strong> <span class="tex-math">z = (2k\pi + 2) - (\ln 2)\mathrm{i}</span>，<span class="tex-math">k</span> 为整数.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_{|z|=1} \frac{\mathrm{e}^z}{z^{n+1}}\,\mathrm{d}z = \underline{\hspace{3cm}}</span>（<span class="tex-math">n</span> 为正整数）.</p>
<p><strong>【解答】</strong> <span class="tex-math">z = \dfrac{2\pi\mathrm{i}}{n!}</span><span class="exam-errata">（勘误：左端多写了 <span class="tex-math">z =</span>）</span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">f(z) = \dfrac{z\sin z}{(1 - \mathrm{e}^{2z})^3}</span>，则 <span class="tex-math">\operatorname{Res}[f(z), 0] = \underline{\hspace{3cm}}</span></p>
<p><strong>【解答】</strong> <span class="tex-math">z = -\dfrac{1}{8}</span><span class="exam-errata">（勘误：左端多写了 <span class="tex-math">z =</span>）</span>.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>已知解析函数 <span class="tex-math">f(z)</span> 的实部为 <span class="tex-math">x^2 - y^2 + 2x + 1</span> 且 <span class="tex-math">f(0) = 1</span>，则 <span class="tex-math">f(z) = \underline{\hspace{3cm}}</span></p>
<p><strong>【解答】</strong> <span class="tex-math">f(z) = z^2 + 2z + 1</span>.</p>
<p>注：第 4 小题答成 <span class="tex-math">f(z) = x^2 - y^2 + 2x + 1 + \mathrm{i}(2xy + 2y)</span> 也算对.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">\mathrm{e}^z - \pi z^n</span>（<span class="tex-math">n \ge 1</span> 为自然数）在区域 <span class="tex-math">|z| &lt; 1</span> 内的零点的个数为 <span class="blank"></span></p>
<p><strong>【解答】</strong> <span class="tex-math">n</span>.</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">f(x) = \begin{cases} 1 &amp; x \ge 0 \\ 0 &amp; x &lt; 0, \end{cases}</span> 而 <span class="tex-math">g(x) = \mathrm{e}^x</span>，<span class="tex-math">x \in (-\infty, +\infty)</span>，</p>
<p>则 <span class="tex-math">f(x) * g(x) = \underline{\hspace{3cm}}</span></p>
<p><strong>【解答】</strong> <span class="tex-math">\mathrm{e}^x</span>.</p>
</dd>
</dl>
</div>

## 二、级数展开题（每题 7 分，共 14 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设函数 <span class="tex-math">f(z) = \dfrac{1}{z^2(1 - z)}</span>，在去心圆域 <span class="tex-math">0 &lt; |z| &lt; 1</span> 内把 <span class="tex-math">f(z)</span> 展成罗朗级数.</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">f(z) = \frac{1}{z^2}\sum_{n=0}^{+\infty} z^n = \sum_{n=-2}^{+\infty} z^n \quad (0 &lt; |z| &lt; 1)</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">f(z) = \dfrac{1}{(z - 2)(z - 4)}</span>，在区域 <span class="tex-math">2 &lt; |z - 4| &lt; +\infty</span> 内把 <span class="tex-math">f(z)</span> 展为罗朗级数.</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
f(z) &amp;= \frac{1}{z - 4}\frac{1}{2 + (z - 4)} = \frac{1}{z - 4}\frac{\frac{1}{z - 4}}{1 + \frac{2}{z - 4}} \\
     &amp;= \frac{1}{(z - 4)^2}\sum_{n=0}^{+\infty}\left(\frac{-2}{z - 4}\right)^n = \sum_{n=0}^{+\infty}\frac{(-2)^n}{(z - 4)^{n+2}} \quad (2 &lt; |z - 4| &lt; +\infty)
\end{align*}</span></p>
</dd>
</dl>
</div>

## 三、积分计算题（每题 8 分，共 40 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_{|z|=2} \frac{\mathrm{e}^z \sin z}{\cos z}\,\mathrm{d}z</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math">f(z) = \dfrac{\mathrm{e}^z \sin z}{\cos z}</span> 在围道内的奇点为：<span class="tex-math">z_1 = \dfrac{\pi}{2}</span>，<span class="tex-math">z_2 = -\dfrac{\pi}{2}</span>，则 <span class="tex-math tex-display">\begin{align*}
\int_{|z|=2} \frac{\mathrm{e}^z \sin z}{\cos z}\,\mathrm{d}z
&amp;= 2\pi\mathrm{i}\bigl(\operatorname{Res}(f(z), z_1) + \operatorname{Res}(f(z), z_2)\bigr) \\
&amp;= 2\pi\mathrm{i}\left(\left.\frac{\mathrm{e}^z \sin z}{(\cos z)'}\right|_{z=z_1} + \left.\frac{\mathrm{e}^z \sin z}{(\cos z)'}\right|_{z=z_2}\right)
= \bm{-2\pi\mathrm{i}\bigl(\mathrm{e}^{\frac{\pi}{2}} + \mathrm{e}^{-\frac{\pi}{2}}\bigr)}
\end{align*}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_{|z|=2} z^3\left(1 - \cos\frac{1}{z}\right)\,\mathrm{d}z</span>；</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">f(z) = z^3\left(1 - \cos\dfrac{1}{z}\right)</span>，则 <span class="tex-math">f(z) = z^3\left(1 - \left(1 - \dfrac{1}{2!z^2} + \dfrac{1}{4!z^4} + \cdots\right)\right)</span>，这样 <span class="tex-math">f(z)</span> 的 <span class="tex-math">z^{-1}</span> 系数 <span class="tex-math">a_{-1} = -\dfrac{1}{4!}</span>，由于闭路中只有唯一奇点 <span class="tex-math">0</span>，则原积分 <span class="tex-math">= 2\pi\mathrm{i}a_{-1} = \bm{-\dfrac{\pi\mathrm{i}}{12}}</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_{|z|=1} \frac{\,\mathrm{d}z}{z^3(13 - z^2)}</span>；</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">f(z) = \dfrac{1}{z^3(13 - z^2)}</span>，闭路中只有唯一奇点 <span class="tex-math">0</span>，<span class="tex-math">\operatorname{Res}[f(z), 0] = \dfrac{1}{2!}\lim\limits_{z \to 0}(z^3 f(z))'' = \dfrac{1}{169}</span>，这样： <span class="tex-math tex-display">\int_{|z|=1} \frac{\,\mathrm{d}z}{z^3(13 - z^2)} = 2\pi\mathrm{i}\operatorname{Res}[f(z), 0] = \bm{\frac{2}{169}\pi\mathrm{i}}</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^{2\pi} \frac{\,\mathrm{d}\theta}{5 - 3\cos\theta}</span>；</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">z = \mathrm{e}^{\mathrm{i}\theta}</span>，则 <span class="tex-math">\displaystyle\int_0^{2\pi} \frac{\,\mathrm{d}\theta}{5 - 3\cos\theta} = \int_{|z|=1} f(z)\,\mathrm{d}z</span>，其中 <span class="tex-math">f(z) = \dfrac{2\mathrm{i}}{3z^2 - 10z + 3}</span>，<span class="tex-math">f(z)</span> 在 <span class="tex-math">|z| = 1</span> 内有唯一奇点 <span class="tex-math">z_1 = \dfrac{1}{3}</span>，而 <span class="tex-math">\operatorname{Res}\!\left[f(z), \dfrac{1}{3}\right] = \lim\limits_{z \to \frac{1}{3}}\!\left(\left(z - \dfrac{1}{3}\right)f(z)\right) = -\dfrac{\mathrm{i}}{4}</span>，所以由留数定理， <span class="tex-math tex-display">\int_0^{2\pi} \frac{\,\mathrm{d}\theta}{5 - 3\cos\theta} = \int_{|z|=1} f(z)\,\mathrm{d}z = 2\pi\mathrm{i}\operatorname{Res}\!\left[f(z), \frac{1}{3}\right] = 2\pi\mathrm{i}\times \left(-\frac{\mathrm{i}}{4}\right) = \frac{\pi}{2}</span></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_{-\infty}^{+\infty} \frac{\sin x}{x(x^2 - 2x + 2)}\,\mathrm{d}x</span>.</p>
<p><strong>【解答】</strong> 取 <span class="tex-math">f(z) = \dfrac{\mathrm{e}^{\mathrm{i}z}}{z(z^2 - 2z + 2)}</span>，并取围道 <span class="tex-math">C = [-R, -r] + C_r + [r, R] + C_R</span>，其中 <span class="tex-math">R &gt; r &gt; 0</span>，<span class="tex-math">C_r</span> 指以原点为中心 <span class="tex-math">r</span> 为半径的上半圆，即 <span class="tex-math">C_r = \{z \mid |z| = r,\; \operatorname{Im} z \ge 0\}</span>. <span class="tex-math">C_R</span> 类似定义. <span class="tex-math">f(z)</span> 在围道 <span class="tex-math">C</span> 内奇点为：<span class="tex-math">z_1 = 1 + \mathrm{i}</span>. 这样由留数定理： <span class="tex-math tex-display">\int_C f(z)\,\mathrm{d}z = \int_{-R}^{-r} f(x)\,\mathrm{d}x + \int_{C_r} f(z)\,\mathrm{d}z + \int_r^R f(x)\,\mathrm{d}x + + \int_{C_R} f(z)\,\mathrm{d}z = 2\pi\mathrm{i}\operatorname{Res}[f(z), z_1] \qquad (1)\text{，}</span> <span class="exam-errata">（勘误：上式多写了一个 <span class="tex-math">+</span> 号）</span>由大圆弧原理（引理 1）或由约当引理（引理 3）：<span class="tex-math">\lim\limits_{R \to +\infty}\int_{C_R} f(z)\,\mathrm{d}z = 0</span>，再由小圆弧引理（引理 2）：<span class="tex-math">\lim\limits_{r \to 0}\int_{C_r} f(z)\,\mathrm{d}z = -\pi\mathrm{i}\operatorname{Res}[f(z), 0] = -\dfrac{\pi\mathrm{i}}{2}</span>，而 <span class="tex-math tex-display">2\pi\mathrm{i}\operatorname{Res}[f(z), z_1] = 2\pi\mathrm{i}\lim_{z \to z_1}(z - z_1)f(z) = \frac{\pi}{2}\mathrm{e}^{-1}\bigl((\cos 1 + \sin 1) + \mathrm{i}(\sin 1 - \cos 1)\bigr)\text{，}</span> 这样结合 (1) 有 <span class="tex-math tex-display">\int_{-\infty}^{\infty} \frac{\mathrm{e}^{\mathrm{i}x}}{x(x^2 + 2x + 5)} - \frac{\pi\mathrm{i}}{5} = \frac{\pi}{10}\mathrm{e}^{-2}\bigl((-\cos 1 - 2\sin 1) + \mathrm{i}(-2\cos 1 + \sin 1)\bigr).</span> 最后比较虚部，原积分 <span class="tex-math">= \dfrac{\pi}{10}\mathrm{e}^{-2}(-2\cos 1 + \sin 1) + \dfrac{\pi}{5}</span>.<span class="exam-errata">（勘误：原参考答案以上两处分母与前文 <span class="tex-math">x(x^2 - 2x + 2)</span> 不一致，且积分式漏写 <span class="tex-math">\,\mathrm{d}x</span>）</span></p>
</dd>
</dl>
</div>

## 四、利用拉氏变换解微分方程（每题 8 分，共 16 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\begin{cases}
y''(t) + y'(t) = 1 \\
y(0) = y'(0) = 0.
\end{cases}</span></p>
<p><strong>【解答】</strong> <span class="exam-note">（注：原参考答案将本大题题号误标为“五”。）</span></p>
<p>记 <span class="tex-math">L(y(t)) = Y(p)</span>，对方程作 Laplace 变换：得到： <span class="tex-math tex-display">p^2 Y(p) + p Y(p) = \frac{1}{p} \Rightarrow Y(p) = \frac{1}{p^2(p + 1)}\text{，最后利用 Laplace 反变换}</span> <span class="tex-math tex-display">y(t) = \operatorname{Res}[Y(p)\mathrm{e}^{pt}, 0] + \operatorname{Res}[Y(p)\mathrm{e}^{pt}, -1]</span> <span class="tex-math tex-display">\operatorname{Res}[Y(p)\mathrm{e}^{pt}, 0] = \lim_{p \to 0}\left(\frac{\mathrm{e}^{pt}}{p + 1}\right)' = t - 1,\quad
\operatorname{Res}[Y(p)\mathrm{e}^{pt}, -1] = \lim_{p \to -1}\left(\frac{\mathrm{e}^{pt}}{p^2}\right) = \mathrm{e}^{-t}</span> 所以原方程解为 <span class="tex-math tex-display">\bm{y(t) = \mathrm{e}^{-t} + t - 1}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\begin{cases}
y'' + 2y' + 2y = 2t \\
y(0) = 1,\; y'(0) = -2.
\end{cases}</span></p>
<p><strong>【解答】</strong> 记 <span class="tex-math">L(y(t)) = Y(p)</span>，对方程作 Laplace 变换：得到： <span class="tex-math tex-display">p^2 Y(p) - p - 2 + 2\bigl(p Y(p) - 1\bigr) + 2 Y(p) = \frac{2}{p^2} \Rightarrow Y(p) = \frac{2}{(p^2 + 2p + 2)p^2} + \frac{p}{p^2 + 2p + 2}\text{，}</span> <span class="exam-errata">（勘误：上式左端 <span class="tex-math">-p - 2</span> 应为 <span class="tex-math">-p + 2</span>）</span>利用化部分分式的方法，<span class="tex-math">Y(p) = -\dfrac{1}{2}\dfrac{1}{p} + \dfrac{1}{2}\dfrac{1}{p^2} + \dfrac{\frac{3}{2}(p + 1) - 1}{(p + 1)^2 + 1}</span><span class="exam-errata">（勘误：部分分式应为 <span class="tex-math">-\frac{1}{p} + \frac{1}{p^2} + \frac{2(p+1)-1}{(p+1)^2+1}</span>）</span>，最后利用 Laplace 反变换并结合位移定理得到： <span class="tex-math tex-display">\bm{y(t) = -\frac{1}{2} + \frac{1}{2}t + \frac{3}{2}\mathrm{e}^{-t}\cos t - \mathrm{e}^{-t}\sin t}</span> <span class="exam-errata">（勘误：正确解应为 <span class="tex-math">y(t) = -1 + t + 2\mathrm{e}^{-t}\cos t - \mathrm{e}^{-t}\sin t</span>）</span></p>
</dd>
</dl>
</div>

## 五、综合证明题（12 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">D</span> 是一个有界区域，<span class="tex-math">f(z)</span> 是 <span class="tex-math">D</span> 上的解析函数.</p>
<dl class="exam-list">
<dt><span>1).</span></dt>
<dd>
<p>如果 <span class="tex-math">|f(z)| \equiv R</span>，证明 <span class="tex-math">f(z)</span> 一定恒为常数，这里 <span class="tex-math">R</span> 是正的实常数.</p>
<p><strong>【解答】</strong> <span class="exam-note">（注：原参考答案将本大题题号误标为“七”。）</span></p>
<p>证明：如果 <span class="tex-math">|f(z)| \equiv R</span>，证明 <span class="tex-math">f(z)</span> 一定恒为常数，这里 <span class="tex-math">R</span> 是正的实常数. 证明：设 <span class="tex-math">f(z) = u(x, y) + \mathrm{i}v(x, y)</span>，依条件：<span class="tex-math">u^2 + v^2 = R^2</span>，两边分别对 <span class="tex-math">x</span> 和 <span class="tex-math">y</span> 求导得到： <span class="tex-math tex-display">\begin{cases}
u u_x + v v_x = 0 \\
u u_y + v v_y = 0
\end{cases}
\qquad (1)</span> 利用 C-R 方程 <span class="tex-math">u_x = v_y</span>，<span class="tex-math">u_y = -v_x</span>，上式变为： <span class="tex-math tex-display">\begin{cases}
u u_x + v v_x = 0 \\
v u_x - u v_x = 0
\end{cases}
\qquad (2)</span> 把 (2) 看成 <span class="tex-math">u_x, v_x</span> 的方程组，再因为 <span class="tex-math">u^2 + v^2 \ne 0</span>，即方程组系数行列式不为 <span class="tex-math">0</span>，这样解得：<span class="tex-math">u_x = v_x = 0</span>，再次利用 C-R 方程，得到：<span class="tex-math">u_y = v_y = 0</span>，这样 <span class="tex-math">u, v</span> 都为常数，即 <span class="tex-math">f(z)</span> 一定恒为常数，证闭.</p>
</dd>
<dt><span>2).</span></dt>
<dd>
<p>换这样一种观点看上述 1)：如果 <span class="tex-math">f</span> 的值域包含于 <span class="tex-math">w-</span>复平面上半径为 <span class="tex-math">R</span> 的圆周上，则 <span class="tex-math">f(z)</span> 恒为常数. 在这种观点下，我们试图推广这一结论如下：如果 <span class="tex-math">f(z)</span> 的值域包含于一条简单曲线 <span class="tex-math">w = w(t)</span> 上，<span class="tex-math">t \in [0, 1]</span>，则 <span class="tex-math">f(z)</span> 恒为常数. 请判断这个猜测的正确性，如果正确请给予证明，如果错误请举反例予以说明.</p>
<p><strong>【解答】</strong> <span class="exam-note">（注：原参考答案此处并未针对本题关于值域包含于简单曲线的猜测作答，而是给出了以下唯一性定理的证明，现照录如下。）</span></p>
<p>1）令 <span class="tex-math">H(z) = f(z) - g(z)</span>，这样只要证明在 <span class="tex-math">D</span> 内 <span class="tex-math">H(z)</span> 恒等于 <span class="tex-math">0</span>，首先，依条件，<span class="tex-math">H(a_n) = f(a_n) - g(a_n) = 0</span>，<span class="tex-math">n = 0, 1, 2, \cdots</span>，由于 <span class="tex-math">\lim\limits_{n \to +\infty} a_n = a</span>，且 <span class="tex-math">H(z)</span> 在 <span class="tex-math">a</span> 点连续，所以 <span class="tex-math">H(a) = \lim\limits_{n \to +\infty} H(a_n) = 0</span>，这样 <span class="tex-math">a</span> 是 <span class="tex-math">H(z)</span> 的一个零点，并且不是孤立的.</p>
<p>2）我们以下证明存在 <span class="tex-math">a</span> 的一个邻域 <span class="tex-math">S</span> 使得在 <span class="tex-math">S</span> 内 <span class="tex-math">H(z)</span> 恒等于 <span class="tex-math">0</span>. 用反证法，假定不然，则 <span class="tex-math">H(z) = (z - a)^m \varphi(z)</span>，其中 <span class="tex-math">m</span> 为某一正整数，而 <span class="tex-math">\varphi(z)</span> 解析，<span class="tex-math">\varphi(a) \ne 0</span>，由连续性，存在 <span class="tex-math">a</span> 的一个邻域 <span class="tex-math">v</span>，在 <span class="tex-math">v</span> 中 <span class="tex-math">\varphi(z) \ne 0</span>，这样在 <span class="tex-math">v</span> 内除 <span class="tex-math">a</span> 点外都有 <span class="tex-math">H(z) \ne 0</span>，这说明 <span class="tex-math">a</span> 是孤立零点. 这与 <span class="tex-math">a</span> 不是孤立零点矛盾. 这样我们就证明了存在 <span class="tex-math">a</span> 的一个邻域 <span class="tex-math">S</span> 使得 <span class="tex-math">H(z)</span> 恒等于 <span class="tex-math">0</span>.</p>
<p>3）最后，对 <span class="tex-math">D</span> 内任意一点 <span class="tex-math">z_0</span>，我们总可找折线 <span class="tex-math">L</span> 连接 <span class="tex-math">a</span> 和 <span class="tex-math">z_0</span>，利用滚圆法（利用 <span class="tex-math">a</span> 为中心可作圆 <span class="tex-math">S_1</span>，使 <span class="tex-math">S_1</span> 内 <span class="tex-math">H(z)</span> 恒为 <span class="tex-math">0</span>，然后再利用 <span class="tex-math">S_1</span> 与折线 <span class="tex-math">L</span> 的交点再作圆 <span class="tex-math">S_2</span>，使 <span class="tex-math">S_2</span> 内 <span class="tex-math">H(z)</span> 恒为 <span class="tex-math">0</span>，一直作下去直到最后一个圆包含了 <span class="tex-math">z_0</span>）可证明 <span class="tex-math">H(z_0) = H(a) = 0</span>，这样就证明了结论.</p>
<p>注：以上前两步已正确论述，而在第三步未详细论述滚圆法的不扣分.</p>
</dd>
</dl>
</div>
