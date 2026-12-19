---
title: "2020 年秋季学期复变函数（B）期末试卷及参考解答"
---

# 2020 年秋季学期复变函数（B）期末试卷及参考解答

<div class="exam-links">

[试题](/math/complex-functions/2020-fall-final-b) / [答案](/math/complex-functions/2020-fall-final-b-answers) / **试题+答案** · [下载 PDF（72 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/complex-functions/pdf/2020-fall-final-b-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/complex-functions/latex/2020-fall-final-b/2020-fall-final-b.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>将 <span class="tex-math">\displaystyle f(z) = \frac{1}{z - 2} + e^{-z}</span> 在 <span class="tex-math">z = 0</span> 处展开为幂级数，并指出其收敛半径。（10分）</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">f(z) = -\frac{1}{2} \cdot \frac{1}{1 - z/2} + e^{-z}
     = -\frac{1}{2} \sum_{n=0}^{+\infty} \left(\frac{z}{2}\right)^n + \sum_{m=0}^{+\infty} (-1)^m \frac{z^m}{m!}
     = \sum_{n=0}^{+\infty} \left(-2^{-n-1} + \frac{(-1)^n}{n!}\right) z^n,</span> 收敛半径为 <span class="tex-math">2</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>将 <span class="tex-math">\displaystyle f(z) = \frac{1}{z^3 + 2z^2}</span> 在 <span class="tex-math">1 &lt; |z + 1| &lt; +\infty</span> 展开为洛朗级数。（10分）</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">w = 1/(z + 1)</span>，则 <span class="tex-math">0 &lt; |w| &lt; 1</span>， <span class="tex-math tex-display">\begin{align*}
\frac{1}{z^3 + 2z^2}
&amp;= \frac{w^3}{(1 - w)^2(1 + w)}
 = \frac{w^3}{2}\left(\frac{1}{1 - w^2} + \frac{1}{(1 - w)^2}\right) \\
&amp;= \frac{w^3}{2} \sum_{n=0}^{+\infty} \left(\frac{1 + (-1)^n}{2} + n + 1\right) w^n
 = \sum_{n=3}^{+\infty} \frac{2n - 3 - (-1)^n}{4}(z + 1)^{-n}.
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>计算 <span class="tex-math">(2020 + i)(2 - i)</span>.（5分）</p>
<p><strong>【解答】</strong> <span class="tex-math">(2020 + i)(2 - i) = 4040 + 1 + 2i - 2020i = 4041 - 2018i</span>.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>计算 <span class="tex-math">\operatorname{Arc}\cos 2</span>.（5分）</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">\cos z = 2</span>，则 <span class="tex-math">\dfrac{e^{iz} + e^{-iz}}{2} = 2</span>， <span class="tex-math tex-display">e^{2iz} - 4e^{iz} + 1 = 0.</span> 于是 <span class="tex-math">e^{iz} = 2 \pm \sqrt{3}</span>，<span class="tex-math">iz = \ln(2 \pm \sqrt{3}) + 2n\pi i</span>，即 <span class="tex-math">z = 2n\pi \pm \ln(2 + \sqrt{3})i</span>，<span class="tex-math">n \in \mathbb{Z}</span>.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>求 <span class="tex-math">\alpha</span> 使得 <span class="tex-math">v(x,y) = \alpha x^2 y - y^3 + x + y</span> 是调和函数，并求虚部为 <span class="tex-math">v(x,y)</span> 且满足 <span class="tex-math">f(0) = 1</span> 的解析函数 <span class="tex-math">f(z)</span>.（10分）</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">v_{xx} + v_{yy} = 0</span> 可知 <span class="tex-math">2\alpha y - 6y = 0</span>，因此 <span class="tex-math">\alpha = 3</span>。（3 分）设 <span class="tex-math">f = u + iv</span>，则由柯西-黎曼方程， <span class="tex-math tex-display">\frac{\partial u}{\partial x} = \frac{\partial v}{\partial y} = 3x^2 - 3y^2 + 1,</span> 因此 <span class="tex-math">u(x,y) = x^3 - 3xy^2 + x + g(y)</span>。（3 分）由于 <span class="tex-math tex-display">\frac{\partial u}{\partial y} = -\frac{\partial v}{\partial x},</span> 即 <span class="tex-math">-6xy + g'(y) = -(6xy + 1)</span>，<span class="tex-math">g(y) = -y + c</span>，从而 <span class="tex-math tex-display">u(x,y) = x^3 - 3xy^2 + x - y + c,</span> <span class="tex-math tex-display">f(z) = x^3 - 3xy^2 + x - y + c + i(3x^2 y - y^3 + x + y) = z^3 + (1 + i)z + c</span> （3 分）。由于 <span class="tex-math">f(0) = 1</span>，因此 <span class="tex-math">c = 1</span>，<span class="tex-math">f(z) = z^3 + (1 + i)z + 1</span>。（1 分）</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>求积分（所有路径均为逆时针）（30分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_{C} (e^z + 3z^2 + 1)\,\mathrm{d}z,\quad C : |z| = 2,\ \operatorname{Re} z &gt; 0.</span></p>
<p><strong>【解答】</strong> 由于该函数解析，因此 <span class="tex-math tex-display">\int_{C} (e^z + 3z^2 + 1)\,\mathrm{d}z = \bigl.(e^z + z^3 + z)\bigr|_{-2i}^{2i} = e^{2i} - e^{-2i} - 12i = (2\sin 2 - 12)i.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_{C} \frac{\,\mathrm{d}z}{z(z-1)^2(z-5)},\quad C : |z| = 3.</span></p>
<p><strong>【解答】</strong> 该函数 <span class="tex-math">f</span> 在 <span class="tex-math">|z| &lt; 3</span> 中有 <span class="tex-math">1</span> 阶极点 <span class="tex-math">0</span> 和 <span class="tex-math">2</span> 阶极点 <span class="tex-math">1</span>，且 <span class="tex-math tex-display">\operatorname{Res}[f, 0] = -\frac{1}{5}, \qquad
\operatorname{Res}[f, 1] = \left.\left(\frac{1}{z(z-5)}\right)'\right|_{z=1} = \left.\frac{5 - 2z}{z^2(z-5)^2}\right|_{z=1} = \frac{3}{16},</span> 因此该积分为 <span class="tex-math tex-display">2\pi i\left(-\frac{1}{5} + \frac{3}{16}\right) = -\frac{\pi i}{40}.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_{C} \frac{\,\mathrm{d}z}{(\sin z)(z+6)(z-5)},\quad C : |z| = 4.</span></p>
<p><strong>【解答】</strong> 该函数 <span class="tex-math">f</span> 在 <span class="tex-math">|z| &lt; 4</span> 中有 <span class="tex-math">1</span> 阶极点 <span class="tex-math">0, \pi</span><span class="exam-errata">（勘误：漏计极点 <span class="tex-math">-\pi</span>）</span>且 <span class="tex-math tex-display">\operatorname{Res}[f, 0] = -\frac{1}{30}, \qquad
\operatorname{Res}[f, \pi] = \frac{1}{(\pi + 6)(5 - \pi)},</span> 因此该积分为 <span class="tex-math tex-display">2\pi i\left(-\frac{1}{30} + \frac{1}{(\pi + 6)(5 - \pi)}\right) = \frac{\pi^2(\pi + 1)i}{15(\pi + 6)(5 - \pi)}.</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_{-\infty}^{+\infty} \frac{\cos x}{x^2 + 2x + 5}\,\mathrm{d}x.</span></p>
<p><strong>【解答】</strong> 函数 <span class="tex-math">\displaystyle R(z) = \frac{1}{z^2 + 2z + 3}</span><span class="exam-errata">（勘误：分母应为 <span class="tex-math">z^2 + 2z + 5</span>）</span>在上半平面有 <span class="tex-math">1</span> 阶极点 <span class="tex-math">-1 + 2i</span>，因此 <span class="tex-math tex-display">\operatorname{Res}[R(z)e^{iz}, -1 + 2i] = \frac{e^{-2-i}}{4i} = \frac{-\sin 1 - i\cos 1}{4e^2},</span> 原积分等于 <span class="tex-math tex-display">\operatorname{Re}\!\left[\int_{-\infty}^{+\infty} \frac{e^{ix}}{x^2 + 2x + 5}\,\mathrm{d}x\right]
= \operatorname{Re}\!\left[2\pi i\,\frac{-\sin 1 - i\cos 1}{4e^2}\right]
= \frac{\pi \cos 1}{2e^2}.</span></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_{0}^{\pi/2} \frac{\,\mathrm{d}\theta}{(1 + 2\sin^2\theta)^2}.</span></p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\int_{0}^{\pi/2} \frac{\,\mathrm{d}\theta}{(1 + 2\sin^2\theta)^2}
= \int_{0}^{\pi/2} \frac{\,\mathrm{d}\theta}{(2 - \cos 2\theta)^2}
= \int_{0}^{\pi} \frac{\,\mathrm{d}\theta}{2(2 - \cos\theta)^2}
= \int_{0}^{2\pi} \frac{\,\mathrm{d}\theta}{4(2 - \cos\theta)^2}.</span> 令 <span class="tex-math">z = e^{i\theta}</span>，则原积分等于 <span class="tex-math tex-display">\int_{|z|=1} \frac{z\,\mathrm{d}z}{i(z^2 - 4z + 1)^2}.</span> 设被积函数为 <span class="tex-math">f(z)</span>，则 <span class="tex-math">f</span> 在 <span class="tex-math">|z| &lt; 1</span> 上有 <span class="tex-math">2</span> 阶极点 <span class="tex-math">2 - \sqrt{3}</span>，且 <span class="tex-math tex-display">\operatorname{Res}[f, 2 - \sqrt{3}]
= \left.\left[\frac{1}{i(z - 2 - \sqrt{3})^2} - \frac{2z}{i(z - 2 - \sqrt{3})^3}\right]\right|_{z=2-\sqrt{3}}
= \frac{1}{6\sqrt{3}i}.</span> 从而原积分等于 <span class="tex-math tex-display">2\pi i \cdot \frac{1}{6\sqrt{3}i} = \frac{\sqrt{3}\pi}{9}.</span></p>
</dd>
</dl>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>求方程 <span class="tex-math">z^8 + e^z + 6z + 1 = 0</span> 在 <span class="tex-math">1 &lt; |z| &lt; 2</span> 中根的个数，并说明理由。（10分）</p>
<p><strong>【解答】</strong> 由于在 <span class="tex-math">|z| = 1</span> 上 <span class="tex-math tex-display">|z^8 + e^z + 1| \le 1 + e + 1 &lt; 6 = |6z|,</span> 由罗歇定理，该方程在 <span class="tex-math">|z| &lt; 1</span> 中有 <span class="tex-math">1</span> 个根。由于在 <span class="tex-math">|z| = 2</span> 上 <span class="tex-math tex-display">|6z + e^z + 1| \le 12 + e^2 + 1 &lt; 2^8 = |z^8|,</span> 由罗歇定理，该方程在 <span class="tex-math">|z| &lt; 2</span> 中有 <span class="tex-math">8</span> 个根。从而该方程在 <span class="tex-math">1 &lt; |z| &lt; 2</span> 中有 <span class="tex-math">7</span> 个根。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>利用拉氏变换解微分方程（10分） <span class="tex-math tex-display">\begin{cases}
y'' + 2y' + y = te^t \\
y(0) = y'(0) = 0.
\end{cases}</span></p>
<p><strong>【解答】</strong> 设 <span class="tex-math">Y = Ly</span>，则 <span class="tex-math tex-display">p^2 Y + 2pY + Y = \frac{1}{(p - 1)^2},</span> <span class="tex-math tex-display">Y = \frac{1}{(1 + p)^2(1 - p)^2}
  = \frac{1}{4}\left(\frac{1}{(p + 1)^2} + \frac{1}{(p - 1)^2} + \frac{1}{p + 1} - \frac{1}{p - 1}\right),</span> <span class="tex-math tex-display">y = L^{-1}Y = \frac{1}{4}(te^t + te^{-t} + e^{-t} - e^t).</span></p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>设 <span class="tex-math">f</span> 是域 <span class="tex-math">|z| &gt; r &gt; 0</span> 上的解析函数。证明：如果对于 <span class="tex-math">|a| &gt; R &gt; r</span>，<span class="tex-math">\lim_{z\to\infty} f(z) = f(a)</span>，则积分 <span class="tex-math tex-display">\begin{equation*}
\int_{|z|=R} \frac{f(z)}{z - a}\,\mathrm{d}z = 0.\tag*{\text{（10分）}}
\end{equation*}</span></p>
<p><strong>【解答】</strong> <strong>证明.</strong>设 <span class="tex-math">R' &gt; |a|</span>，则函数 <span class="tex-math">\dfrac{f(z)}{z - a}</span> 在 <span class="tex-math">|z| &gt; R'</span> 上解析，因此由多连通区域的柯西积分定理，对任意 <span class="tex-math">R'' &gt; R' + |a|</span>， <span class="tex-math tex-display">\int_{|z|=R'} \frac{f(z)}{z - a}\,\mathrm{d}z = \int_{|z-a|=R''} \frac{f(z)}{z - a}\,\mathrm{d}z.</span> 由长大不等式 <span class="tex-math tex-display">\left|\int_{|z-a|=R''} \frac{f(z)}{z - a}\,\mathrm{d}z - 2\pi i f(a)\right|
= \left|\int_{|z-a|=R''} \frac{f(z) - f(a)}{z - a}\,\mathrm{d}z\right|
\le 2\pi \max_{|z-a|=R''} |f(z) - f(a)|.</span> 令 <span class="tex-math">R' \to +\infty</span><span class="exam-errata">（勘误：应为 <span class="tex-math">R'' \to +\infty</span>）</span>，则 <span class="tex-math tex-display">\int_{|z|=R'} \frac{f(z)}{z - a}\,\mathrm{d}z = \int_{|z-a|=R''} \frac{f(z)}{z - a}\,\mathrm{d}z = 2\pi i f(a).</span> 设 <span class="tex-math">D</span> 为区域 <span class="tex-math">R &lt; |z| &lt; R'</span>，<span class="tex-math">C</span> 为其边界。由多连通区域的柯西积分定理 <span class="tex-math tex-display">\int_{|z|=R'} \frac{f(z)}{z - a}\,\mathrm{d}z - \int_{|z|=R} \frac{f(z)}{z - a}\,\mathrm{d}z
= \int_{C} \frac{f(z)}{z - a}\,\mathrm{d}z = 2\pi i f(a),</span> 因此 <span class="tex-math tex-display">\int_{|z|=R} \frac{f(z)}{z - a}\,\mathrm{d}z = 0.</span></p>
</dd>
</dl>
</div>
