---
title: "2019 年秋季学期复变函数（B）期末试卷及参考解答"
---

# 2019 年秋季学期复变函数（B）期末试卷及参考解答

<div class="exam-links">

[试题](/math/complex-functions/2019-fall-final-b) / [答案](/math/complex-functions/2019-fall-final-b-answers) / **试题+答案** · [下载 PDF（94 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/complex-functions/pdf/2019-fall-final-b-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/complex-functions/latex/2019-fall-final-b/2019-fall-final-b.tex)

</div>

## 一、求解以下复方程（共 10 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">z^3 = -3\bar{z}</span>（其中 <span class="tex-math">z \neq 0</span>）.</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">z^3 = -3\bar{z}</span>，令 <span class="tex-math">z = r e^{i\phi}</span>，代入得 <span class="tex-math tex-display">r^3 e^{3i\phi} = -3r e^{-i\phi} \Rightarrow r^2 e^{4i\phi} = -3 \Rightarrow r = \sqrt{3},\quad 4\phi = \pi + 2k\pi \quad (k \in \mathbb{Z}),</span> 即 <span class="tex-math tex-display">\begin{align*}
r &amp;= \sqrt{3},\quad \phi = \frac{\pi + 2k\pi}{4} \quad (k \in \mathbb{Z}) \\
&amp;\Rightarrow z = \sqrt{3}\, e^{i\left(\frac{\pi}{4} + \frac{k}{2}\pi\right)} \quad (k \in \mathbb{Z}).
\end{align*}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\sin z = 3</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\sin z = 3 &amp;\Rightarrow \frac{e^{iz} - e^{-iz}}{2i} = 3 \\
&amp;\Rightarrow e^{2iz} - 6i e^{iz} - 1 = 0 \\
&amp;\Rightarrow e^{iz} = (3 \pm 2\sqrt{2})i \\
&amp;\Rightarrow iz = \operatorname{Ln}\bigl((3 \pm 2\sqrt{2})i\bigr) \\
&amp;\Rightarrow z = -i\left(\ln(3 \pm 2\sqrt{2}) + \frac{\pi}{2}i + 2k\pi i\right)
= \frac{\pi}{2} + 2k\pi - i\ln(3 \pm 2\sqrt{2}) \quad (k \in \mathbb{Z}).
\end{align*}</span></p>
</dd>
</dl>
</div>

## 二、（7 分）

<div class="exam-body" v-pre>
<p>已知解析函数 <span class="tex-math">f(z)</span> 的实部 <span class="tex-math">u(x,y) = e^{\alpha y}\cos 3x + 3x</span>，其中 <span class="tex-math">\alpha &gt; 0</span> 且 <span class="tex-math">f(0) = 1</span>，求常数 <span class="tex-math">\alpha</span>，并求出解析函数 <span class="tex-math">f(z)</span>.（请用 <span class="tex-math">z</span> 表示函数 <span class="tex-math">f(z)</span>）</p>
<p><strong>【解答】</strong> 已知 <span class="tex-math">u(x,y) = e^{\alpha y}\cos(3x) + 3x</span>，代入 C.R. 方程： <span class="tex-math tex-display">\begin{align*}
&amp;\begin{cases}
\dfrac{\partial u}{\partial x} = \dfrac{\partial v}{\partial y} = -3e^{\alpha y}\sin 3x + 3 \\[8pt]
\dfrac{\partial u}{\partial y} = -\dfrac{\partial v}{\partial x} = \alpha e^{\alpha y}\cos 3x
\end{cases} \\
\Rightarrow\ &amp;
\begin{cases}
v = -\dfrac{3}{\alpha} e^{\alpha y}\sin 3x + 3y + \phi(x) \\[8pt]
v = -\dfrac{\alpha}{3} e^{\alpha y}\sin 3x + \psi(y)
\end{cases} \\
\Rightarrow\ &amp;\alpha = 3,\quad \phi(x) = 0,\quad \psi(y) = 3y \\
\Rightarrow\ &amp;v = -e^{3y}\sin 3x + 3y \\
\Rightarrow\ &amp;f(z) = u + vi = e^{-3iz} + 3z.
\end{align*}</span></p>
</div>

## 三、（10 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>把 <span class="tex-math">f(z) = z^5 e^{2z}</span> 在 <span class="tex-math">z = 0</span> 展开成幂级数，并指出收敛区域。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">f(z) = z^5 e^{2z} = z^5 \sum_{n=0}^{\infty}\frac{(2z)^n}{n!} = \sum_{n=0}^{\infty}\frac{2^n}{n!}z^{n+5} = \sum_{n=5}^{\infty}\frac{2^{n-5}}{(n-5)!}z^n \quad (|z| &lt; \infty).</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>把 <span class="tex-math">g(z) = \dfrac{1}{(z-2)(z-4)^2}</span> 在区域 <span class="tex-math">0 &lt; |z-2| &lt; 2</span> 展开成洛朗级数。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
g(z) &amp;= \frac{1}{(z-2)(z-4)^2}
= \frac{1}{4}\frac{1}{z-2}\frac{1}{\left(1 - \frac{z-2}{2}\right)^2} \\
&amp;= \frac{1}{4}\frac{1}{z-2}\sum_{n=0}^{\infty}\frac{n+1}{2^n}(z-2)^n
= \sum_{n=-1}^{\infty}\frac{n+2}{2^{n+3}}(z-2)^n.
\end{align*}</span></p>
</dd>
</dl>
</div>

## 四、计算复积分（共 36 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle \int_0^{\pi i} (2019z^2 - \cos z)\,\mathrm{d}z</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\int_0^{\pi i} (2019z^2 - \cos z)\,\mathrm{d}z
&amp;= \left.\left(\frac{2019}{3}z^3 - \sin z\right)\right|_0^{\pi i}
= \frac{2019}{3}(\pi i)^3 - \sin(\pi i) \\
&amp;= -i\frac{2019}{3}\pi^3 - i\operatorname{sh}\pi
= \left(-\frac{2019}{3}\pi^3 - \operatorname{sh}\pi\right)i
= -(673\pi^3 + \operatorname{sh}\pi)i.
\end{align*}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle \int_{|z|=6} \frac{e^{2z}}{(z-1)(z-3)}\,\mathrm{d}z</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\int_{|z|=6} \frac{e^{2z}}{(z-1)(z-3)}\,\mathrm{d}z
&amp;= 2\pi i\left(\operatorname{Res}\!\left[\frac{e^{2z}}{(z-1)(z-3)}, 1\right] + \operatorname{Res}\!\left[\frac{e^{2z}}{(z-1)(z-3)}, 3\right]\right) \\
&amp;= 2\pi i\left(\frac{e^6 - e^2}{2}\right) = \pi(e^6 - e^2)i.
\end{align*}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle \int_{|z|=\frac{5}{2}} \frac{z^2 - 8z + 5}{z^3(z+2)(z-3)^2}\,\mathrm{d}z</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
&amp;\int_{|z|=\frac{5}{2}} \frac{z^2 - 8z + 5}{z^3(z+2)(z-3)^2}\,\mathrm{d}z \\
=\ &amp; 2\pi i\left(\operatorname{Res}\!\left[\frac{z^2 - 8z + 5}{z^3(z+2)(z-3)^2}, 0\right] + \operatorname{Res}\!\left[\frac{z^2 - 8z + 5}{z^3(z+2)(z-3)^2}, -2\right]\right) \\
=\ &amp; 2\pi i\left(\left.\frac{1}{2!}\frac{\mathrm{d}^2}{\mathrm{d}z^2}\frac{z^2 - 8z + 5}{(z+2)(z-3)^2}\right|_{z=0}\right) + 2\pi i\left(\left.\frac{z^2 - 8z + 5}{z^3(z-3)^2}\right|_{z=-2}\right)
= -\frac{4}{27}\pi i.
\end{align*}</span></p>
<p>附注： <span class="tex-math tex-display">\begin{align*}
\frac{z^2 - 8z + 5}{(z+2)(z-3)^2} &amp;= \frac{1}{z+2} - \frac{2}{(z-3)^2}, \\
\frac{\mathrm{d}^2}{\mathrm{d}z^2}\frac{z^2 - 8z + 5}{(z+2)(z-3)^2} &amp;= \frac{2}{(z+2)^2} - \frac{12}{(z-3)^4}.
\end{align*}</span> <span class="exam-errata">（勘误：第二行第一项分母应为 <span class="tex-math">(z+2)^3</span>）</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle \int_{|z|=3} \frac{\cos\!\left(\frac{1}{z-2}\right)}{4-z}\,\mathrm{d}z</span>.</p>
<p><strong>【解答】</strong> <strong>法一：</strong>令 <span class="tex-math">w = \dfrac{1}{z}</span>，则 <span class="tex-math tex-display">\begin{align*}
\int_{|z|=3}\frac{\cos\frac{1}{z-2}}{4-z}\,\mathrm{d}z
&amp;= \int_{|w|=1/3,\text{顺时针}}\frac{\cos\frac{1}{1/w-2}}{4-1/w} - \frac{1}{w^2}\,\mathrm{d}w \\
&amp;= \int_{|w|=1/3}\frac{\cos\frac{1}{1/w-2}}{4-1/w}\frac{1}{w^2}\,\mathrm{d}w
= \frac{1}{4}\int_{|w|=1/3}\frac{\cos\frac{w}{1-2w}}{w\left(w-\frac{1}{4}\right)}\,\mathrm{d}w \\
&amp;= \frac{1}{4}\cdot 2\pi i\left(\operatorname{Res}\!\left[\frac{\cos\frac{w}{1-2w}}{w\left(w-\frac{1}{4}\right)}, 0\right] + \operatorname{Res}\!\left[\frac{\cos\frac{w}{1-2w}}{w\left(w-\frac{1}{4}\right)}, \frac{1}{4}\right]\right) \\
&amp;= \frac{\pi i}{2}\left(-4 + 4\cos\frac{1}{2}\right) = \left(2\cos\frac{1}{2} - 2\right)\pi i.
\end{align*}</span> <span class="exam-errata">（勘误：第一行右端应为乘以 <span class="tex-math">\left(-\frac{1}{w^2}\right)</span>，而非相减）</span></p>
<p><strong>法二：</strong> <span class="tex-math tex-display">\begin{align*}
\int_{|z|=3}\frac{\cos\frac{1}{z-2}}{4-z}\,\mathrm{d}z &amp;= 2\pi i\operatorname{Res}\!\left(\frac{\cos\frac{1}{z-2}}{4-z}, 2\right), \\
\frac{\cos\frac{1}{z-2}}{4-z} &amp;= \cos\frac{1}{z-2}\cdot\frac{1}{2}\cdot\frac{1}{1 - \frac{z-2}{4}} \\
&amp;= \frac{1}{2}\sum_{n=0}^{\infty}(-1)^n\frac{1}{(2n)!}(z-2)^{-2n}\sum_{m=0}^{\infty}\left(\frac{z-2}{2}\right)^m, \\
\operatorname{Res}\!\left(\frac{\cos\frac{1}{z-2}}{4-z}, 2\right) &amp;= a_{-1}
= \frac{1}{2}\sum_{n=1}^{\infty}(-1)^n\frac{1}{(2n)!}\frac{1}{2^{2n-1}}
= \sum_{n=1}^{\infty}(-1)^n\frac{1}{(2n)!}\frac{1}{2^{2n}}
= \cos\frac{1}{2} - 1.
\end{align*}</span> <span class="exam-errata">（勘误：第二行分母中应为 <span class="tex-math">1 - \frac{z-2}{2}</span>）</span></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle \int_{|z|=3} \frac{z+5}{1-\cos(z-2)}\,\mathrm{d}z</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\int_{|z|=3}\frac{z+5}{1-\cos(z-2)}\,\mathrm{d}z = 2\pi i\operatorname{Res}\!\left[\frac{z+5}{1-\cos(z-2)}, 2\right].</span> 由于 <span class="tex-math tex-display">\frac{z+5}{1-\cos(z-2)} = \frac{z-2+7}{\sum_{n=1}^{\infty}(-1)^{n+1}\frac{(z-2)^{2n}}{(2n)!}}, \qquad a_{-1} = \frac{1}{\frac{1}{2!}} = 2,</span> 则 <span class="tex-math tex-display">\int_{|z|=3}\frac{z+5}{1-\cos(z-2)}\,\mathrm{d}z = 2\pi i\operatorname{Res}\!\left[\frac{z+5}{1-\cos(z-2)}, 2\right] = 4\pi i.</span></p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle \int_{|z|=2} \frac{|\,\mathrm{d}z|}{|z-i|^4}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\int_{|z|=2}\frac{|\,\mathrm{d}z|}{|z-i|^4}\,\mathrm{d}z
&amp;= \int_0^{2\pi}\frac{2\,\mathrm{d}\phi}{|2e^{i\phi}-i|^4}\,\mathrm{d}\phi
= \int_0^{2\pi}\frac{2\,\mathrm{d}\phi}{(5-4\sin\phi)}\,\mathrm{d}\phi \\
&amp;= 2\int_{|z|=1}\frac{1}{\left(5 - 4\frac{z-\frac{1}{z}}{2i}\right)^2}\frac{\,\mathrm{d}z}{iz}
= \frac{i}{2}\int_{|z|=1}\frac{z}{\left(z^2 + \frac{5}{2i}z - 1\right)^2}\,\mathrm{d}z \\
&amp;= \frac{i}{2}\cdot 2\pi i\operatorname{Res}\!\left[\frac{z}{\left(z^2 + \frac{5}{2i}z - 1\right)^2}, \frac{i}{2}\right] \\
&amp;= -\pi \left.\frac{\mathrm{d}}{\mathrm{d}z}\frac{z}{(z-2i)^2}\right|_{z=\frac{i}{2}} = \frac{20}{27}\pi.
\end{align*}</span> <span class="exam-errata">（勘误：第一行最右积分分母应为 <span class="tex-math">(5-4\sin\phi)^2</span>，且多写一个 <span class="tex-math">\mathrm{d}\phi</span>）</span></p>
</dd>
</dl>
</div>

## 五、求以下定积分（共 14 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle \int_0^{2\pi} \frac{\cos 2\theta}{3 - 2\cos\theta}\,\mathrm{d}\theta</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\int_0^{2\pi}\frac{\cos 2\theta}{3 - 2\cos 2\theta}\,\mathrm{d}\theta = \operatorname{Re}\!\left(\int_0^{2\pi}\frac{e^{i2\theta}}{3 - 2\cos 2\theta}\,\mathrm{d}\theta\right),</span> <span class="exam-errata">（勘误：题干分母为 <span class="tex-math">3-2\cos\theta</span>，解答误写为 <span class="tex-math">3-2\cos 2\theta</span>）</span> <span class="tex-math tex-display">\begin{align*}
\int_0^{2\pi}\frac{e^{i2\theta}}{3 - 2\cos 2\theta}\,\mathrm{d}\theta
&amp;= \int_{|z|=1}\frac{z^2}{3 - z - \frac{1}{z}}\frac{\,\mathrm{d}z}{iz} \\
&amp;= i\int_{|z|=1}\frac{z^2}{z^2 - 3z + 1}\,\mathrm{d}z
= i\cdot 2\pi i\operatorname{Res}\!\left[\frac{z^2}{z^2 - 3z + 1}, \frac{3-\sqrt{5}}{2}\right] \\
&amp;= -2\pi\left.\frac{z^2}{z - \frac{3+\sqrt{5}}{2}}\right|_{z=\frac{3-\sqrt{5}}{2}} = \frac{7\sqrt{5} - 15}{5}\pi.
\end{align*}</span> <span class="exam-errata">（勘误：第一行分母 <span class="tex-math">3 - z - \frac{1}{z}</span> 对应 <span class="tex-math">3-2\cos\theta</span>（与题干一致），与左端 <span class="tex-math">3-2\cos 2\theta</span> 不符）</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle \int_0^{+\infty} \frac{x^3\sin 4x}{(x^2+4)^2}\,\mathrm{d}x</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\int_0^{\infty}\frac{x^3\sin 4x}{(x^2+4)^2}\,\mathrm{d}x = \operatorname{Im}\!\left(\int_0^{\infty}\frac{x^3 e^{i4x}}{(x^2+4)^2}\,\mathrm{d}x\right).</span> <span class="tex-math tex-display">\begin{align*}
\int_0^{\infty}\frac{x^3 e^{i4x}}{(x^2+4)^2}\,\mathrm{d}x
&amp;= \frac{1}{2}\int_{-\infty}^{\infty}\frac{x^3 e^{i4x}}{(x^2+4)^2}\,\mathrm{d}x \\
&amp;= \frac{1}{2}\int_{C_R+C_1}\frac{z^3 e^{i4z}}{(z^2+4)^2}\,\mathrm{d}z
= \frac{1}{2}\cdot 2\pi i\left.\frac{\mathrm{d}}{\mathrm{d}z}\frac{z^3 e^{i4z}}{(z+2i)^2}\right|_{z=2i} \\
&amp;= \pi i\left.\left(\frac{3z^2 e^{i4z} + z^3\cdot 4i e^{i4z}}{(z+2i)^2} - 2z^3 e^{i4z}\frac{1}{(z+2i)^3}\right)\right|_{z=2i} \\
&amp;= \pi i\left(\frac{20e^{-8}}{-16} - \frac{1}{4}e^{-8}\right) = -\frac{3}{2}e^{-8}\pi i,
\end{align*}</span> <span class="exam-errata">（勘误：第一行被积函数非偶函数，仅在取虚部后等式成立）</span> 故 <span class="tex-math tex-display">\int_0^{\infty}\frac{x^3\sin 4x}{(x^2+4)^2}\,\mathrm{d}x = \operatorname{Im}\!\left(\int_0^{\infty}\frac{x^3 e^{i4x}}{(x^2+4)^2}\,\mathrm{d}x\right) = -\frac{3}{2}e^{-8}\pi.</span></p>
</dd>
</dl>
</div>

## 六、（5 分）

<div class="exam-body" v-pre>
<p>判断方程 <span class="tex-math">z^9 = 8z^3 + 2z^2 + z + 2</span> 在 <span class="tex-math">1 &lt; |z| &lt; 5</span> 的根的个数，并说明理由。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">f(z) = z^9 - 8z^3 - 2z^2 - z - 2 = 0</span>.</p>
<p>(i) 考虑 <span class="tex-math">|z| &lt; 5</span> 内，令 <span class="tex-math tex-display">f_1(z) = z^9,\qquad \phi_1(z) = -8z^3 - 2z^2 - z - 2.</span> 在 <span class="tex-math">|z| = 5</span> 上， <span class="tex-math tex-display">|f_1(z)| = 5^9 &gt; 8 \times 5^3 + 2 \times 5^2 + 5 + 2 \ge |\phi_1(z)|,</span> 则由儒歇定理，<span class="tex-math">f(z)</span> 在 <span class="tex-math">|z| &lt; 5</span> 内的零点与 <span class="tex-math">f_1(z)</span> 相同，为 <span class="tex-math">9</span> 个。</p>
<p>(ii) 考虑 <span class="tex-math">|z| &lt; 1</span> 内，令 <span class="tex-math tex-display">f_2(z) = -8z^3,\qquad \phi_2(z) = z^9 - 2z^2 - z - 2.</span> 在 <span class="tex-math">|z| = 1</span> 上， <span class="tex-math tex-display">|f_2(z)| = 8 &gt; 1 + 2 + 1 + 2 \ge |\phi_2(z)|,</span> 则由儒歇定理，<span class="tex-math">f(z)</span> 在 <span class="tex-math">|z| &lt; 5</span><span class="exam-errata">（勘误：应为 <span class="tex-math">|z| &lt; 1</span>）</span> 内的零点与 <span class="tex-math">f_2(z)</span> 相同，为 <span class="tex-math">3</span> 个。</p>
<p>综上：在 <span class="tex-math">1 &lt; |z| &lt; 5</span> 内有 <span class="tex-math">6</span> 个零点。</p>
</div>

## 七、（10 分）

<div class="exam-body" v-pre>
<p>利用拉普拉斯变换解微分方程： <span class="tex-math tex-display">\begin{cases}
y'' + y = e^t \cos 2t \\
y(0) = 4,\ y'(0) = 0.
\end{cases}</span></p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
&amp;p^2 Y - p y(0) - y'(0) + Y = \mathcal{L}(e^t \cos 2t) = \frac{p-1}{(p-1)^2 + 4} \\
\Rightarrow\ &amp; Y = \frac{1}{p^2+1}\left[\frac{p-1}{(p-1)^2+4} + 4p\right] \\
&amp;\quad = \frac{41}{10}\frac{p}{p^2+1} - \frac{3}{10}\frac{1}{p^2+1} - \frac{1}{10}\frac{p-1}{(p-1)^2+4} + \frac{1}{5}\frac{2}{(p-1)^2+4} \\
\Rightarrow\ &amp; y = \frac{41}{10}\cos t - \frac{3}{10}\sin t - \frac{1}{10}e^t\cos 2t + \frac{1}{5}e^t\sin 2t \quad (t &gt; 0).
\end{align*}</span></p>
</div>

## 八、（8 分）

<div class="exam-body" v-pre>
<p>已知函数 <span class="tex-math">f(z)</span> 在 <span class="tex-math">|z| \le 1</span> 解析，函数 <span class="tex-math">g(z)</span> 在 <span class="tex-math">|z| \ge 1</span> 解析，且存在常数 <span class="tex-math">M</span>，使得在 <span class="tex-math">|z| \ge 1</span> 时，<span class="tex-math">|g(z)| &lt; M</span>. 证明以下算式成立： <span class="tex-math tex-display">\frac{1}{2\pi i}\int_{|\xi|=1}\left(\frac{f(\xi)}{\xi - a} - \frac{a g(\xi)}{\xi(\xi - a)}\right)\,\mathrm{d}\xi =
\begin{cases}
f(a), &amp; \text{当}\, |a| &lt; 1 \\
g(a), &amp; \text{当}\, |a| &gt; 1.
\end{cases}</span></p>
<p><strong>【解答】</strong> 令 <span class="tex-math">\phi(\xi) = g\!\left(\frac{1}{\xi}\right)</span>，由已知可得 <span class="tex-math">\phi(\xi)</span> 在 <span class="tex-math">|z| \le 1</span><span class="exam-errata">（勘误：应为 <span class="tex-math">|\xi| \le 1</span>）</span> 上解析。则 <span class="tex-math tex-display">\begin{align*}
&amp;\frac{1}{2\pi i}\int_{|\xi|=1}\left(\frac{f(\xi)}{\xi - a} - \frac{a g(\xi)}{\xi(\xi - a)}\right)\,\mathrm{d}\xi \\
=\ &amp; \frac{1}{2\pi i}\int_{|\xi|=1}\frac{f(\xi)}{\xi - a}\,\mathrm{d}\xi - \frac{1}{2\pi i}\int_{|\xi|=1,\text{顺时针}}\frac{a g\!\left(\frac{1}{\xi}\right)}{\frac{1}{\xi}\left(\frac{1}{\xi} - a\right)} - \frac{1}{\xi^2}\,\mathrm{d}\xi \\
=\ &amp; \frac{1}{2\pi i}\int_{|\xi|=1}\frac{f(\xi)}{\xi - a}\,\mathrm{d}\xi - \frac{1}{2\pi i}\int_{|\xi|=1}\frac{a g\!\left(\frac{1}{\xi}\right)}{\frac{1}{\xi}\left(\frac{1}{\xi} - a\right)}\frac{1}{\xi^2}\,\mathrm{d}\xi \\
=\ &amp; \frac{1}{2\pi i}\int_{|\xi|=1}\frac{f(\xi)}{\xi - a}\,\mathrm{d}\xi + \frac{1}{2\pi i}\int_{|\xi|=1}\frac{\phi(\xi)}{\xi - \frac{1}{a}}\,\mathrm{d}\xi.
\end{align*}</span> <span class="exam-errata">（勘误：第二行末项应为乘以 <span class="tex-math">\left(-\frac{1}{\xi^2}\right)</span>，而非相减）</span></p>
<p>(i) <span class="tex-math">|a| &lt; 1</span>： <span class="tex-math tex-display">\frac{1}{2\pi i}\int_{|\xi|=1}\frac{f(\xi)}{\xi - a}\,\mathrm{d}\xi + \frac{1}{2\pi i}\int_{|\xi|=1}\frac{\phi(\xi)}{\xi - \frac{1}{a}}\,\mathrm{d}\xi = f(a) + 0 = f(a).</span></p>
<p>(ii) <span class="tex-math">|a| &gt; 1</span>： <span class="tex-math tex-display">\frac{1}{2\pi i}\int_{|\xi|=1}\frac{f(\xi)}{\xi - a}\,\mathrm{d}\xi + \frac{1}{2\pi i}\int_{|\xi|=1}\frac{\phi(\xi)}{\xi - \frac{1}{a}}\,\mathrm{d}\xi = 0 + \phi\!\left(\frac{1}{a}\right) = g(a).</span></p>
</div>
