---
title: "2019 年秋季学期复变函数（A）期末试卷及参考解答"
---

# 2019 年秋季学期复变函数（A）期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/complex-functions/2019-fall-final-a) / [答案](/math/complex-functions/2019-fall-final-a-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/complex-functions/pdf/2019-fall-final-a-with-answers.pdf) · [⬇️ 下载 PDF（86 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/complex-functions/pdf/2019-fall-final-a-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/complex-functions/latex/2019-fall-final-a/2019-fall-final-a.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/complex-functions/raw/2019-fall-final-a.pdf)

</div>

## 1. 填空题（39分）（本题涉及的闭曲线方向都是取曲线正向）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">z = \dfrac{1+i}{1-i}</span>，那么 <span class="tex-math">z^{2019} + z^{2020} = \underline{\hspace{2cm}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">1 - i</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">1^{\sqrt{3}} = \underline{\hspace{2cm}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">e^{2\sqrt{3}k\pi i}</span>，<span class="tex-math">k\in\mathbb{Z}</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>若函数 <span class="tex-math">f(z) = x^2 + 2xy - y^2 + i(y^2 + axy - x^2)</span> 是复平面上的解析函数，那么实常数 <span class="tex-math">a = \underline{\hspace{2cm}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">2</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设 <span class="tex-math">f(z) = \dfrac{\sin(z-5)}{z^3(z-5)^2} + e^{\frac{1}{z-i}}</span>，给出 <span class="tex-math">f(z)</span> 的全体奇点（不包括 <span class="tex-math">\infty</span>），并且指出每个奇点的类型（极点指出阶数）：<span class="tex-math">\underline{\hspace{2cm}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">z = i</span>：本性，<span class="tex-math">z = 0</span>：三级极点，<span class="tex-math">z = 5</span>：1 级极点。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\operatorname{Res}\!\left(\frac{1-\cos z}{z^5},\, 0\right) = \underline{\hspace{2cm}}</span>；<span class="tex-math">\displaystyle\operatorname{Res}\!\left(z^2 e^{\frac{1}{z-i}},\, i\right) = \underline{\hspace{2cm}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">-\dfrac{1}{24}</span>；<span class="tex-math">-\dfrac{5}{6} + i</span>。</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>设函数 <span class="tex-math">f(z)</span> 在 <span class="tex-math">|z| &lt; 2</span> 内解析，并且 <span class="tex-math">f(0) = 1</span>，<span class="tex-math">f'(0) = 2</span>，那么 <span class="tex-math">\displaystyle\int_{|z|=1} (z+1)^2 \frac{f(z)}{z^2}\,\mathrm{d}z = \underline{\hspace{2cm}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">8\pi i</span>。</p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p>设函数 <span class="tex-math">f(z) = \dfrac{e^z}{\cos z}</span> 在 <span class="tex-math">0</span> 处的泰勒（Taylor）展开式为 <span class="tex-math">\displaystyle\sum_{n=0}^{\infty} c_n z^n</span>，那么幂级数 <span class="tex-math">\displaystyle\sum_{n=0}^{\infty} c_n z^n</span> 的收敛半径 <span class="tex-math">R = \underline{\hspace{2cm}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{\pi}{2}</span>。</p>
</dd>
<dt><span>(8)</span></dt>
<dd>
<p>设函数 <span class="tex-math">f(z) = \dfrac{e^z}{1-z}</span>，那么 <span class="tex-math">f(z)</span> 在区域 <span class="tex-math">0 &lt; |z-1| &lt; +\infty</span> 内的罗朗（Laurent）展开式为 <span class="tex-math">\underline{\hspace{2cm}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\displaystyle f(z) = -\sum_{n=-1}^{+\infty} \frac{e}{(n+1)!}(z-1)^n</span>。</p>
</dd>
<dt><span>(9)</span></dt>
<dd>
<p>设 <span class="tex-math">z_0 \in \mathbb{C}</span>，函数 <span class="tex-math">|e^z|</span> 在闭圆盘 <span class="tex-math">\{z \in \mathbb{C}: |z - z_0| \le 1\}</span> 上的最大值为 <span class="tex-math">\underline{\hspace{2cm}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">e^{\operatorname{Re} z_0 + 1}</span>。</p>
</dd>
<dt><span>(10)</span></dt>
<dd>
<p>设 <span class="tex-math">u(x,y) = \dfrac{1}{2}\ln(x^2+y^2)</span>，那么在右半平面 <span class="tex-math">\{z \in \mathbb{C}: \operatorname{Re}(z) &gt; 0\}</span> 解析并以 <span class="tex-math">u(x,y)</span> 为它的实部的函数为 <span class="tex-math">f(z) = \underline{\hspace{2cm}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\displaystyle f(z) = \frac{1}{2}\ln(x^2+y^2) + i\left(\arctan\frac{y}{x} + C\right) = \operatorname{Ln}(z) + iC</span>。</p>
</dd>
<dt><span>(11)</span></dt>
<dd>
<p>对函数 <span class="tex-math">f(t)</span>，记 <span class="tex-math">F(p) = L[f(t)]</span> 为它的 Laplace 变换，并且记 <span class="tex-math">f(t) = L^{-1}[F(p)]</span>。</p>
<dl class="exam-list">
<dt><span>a)</span></dt>
<dd>
<p>设 <span class="tex-math">f(t)</span> 满足 <span class="tex-math">\left\{\begin{aligned}
f''(t) - 2f'(t) + f(t) &amp;= t - \sin t, \\
f(0) = f'(0) &amp;= 0,
\end{aligned}\right.</span> 那么 <span class="tex-math">F(p) = \underline{\hspace{2cm}}</span>。</p>
</dd>
<dt><span>b)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle L^{-1}\!\left[\frac{1}{(p^2-p)(p-2)}\right] = \underline{\hspace{2cm}}</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle F(p) = \frac{1}{(p-1)^2 p^2 (p^2+1)}</span>；</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle \frac{1}{2}e^{2t} + \frac{1}{2} - e^t</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>

## 2. 计算题（30分）（本题涉及的闭曲线方向都是取曲线正向）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求幂级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty} n^2 z^n</span> 的和函数，并且计算 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty} \frac{n^2}{2^n}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{aligned}
\sum_{n=1}^{\infty} n^2 z^n
&amp;= \sum_{n=1}^{\infty} \bigl[(n+1)(n+2) - 3(n+1) + 1\bigr] z^n \\
&amp;= \sum_{n=1}^{\infty} [z^{n+2}]'' - 3\sum_{n=1}^{\infty} [z^{n+1}]'' + \sum_{n=1}^{\infty} z^n \qquad\text{（原文如此）} \\
&amp;= \frac{z^2 + z}{(1-z)^3}.
\end{aligned}</span> 取 <span class="tex-math">z = \dfrac{1}{2} \implies 6</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>计算积分 <span class="tex-math">\displaystyle\int_{|z|=3} \frac{z+\bar{z}}{|z|}\,\mathrm{d}z</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">6\pi i</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>计算积分 <span class="tex-math">\displaystyle\int_C \frac{z\cos^2\frac{1}{z}}{1-z}\,\mathrm{d}z</span>，其中 <span class="tex-math">C : \left|z - \frac{1}{2}\right| + \left|z + \frac{1}{2}\right| = 3</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">-2\pi i</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>计算积分 <span class="tex-math">\displaystyle\int_0^{2\pi} \left|\frac{1}{(2-e^{i\theta})^4}\right|\,\mathrm{d}\theta</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{10}{27}\pi</span>。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>计算积分 <span class="tex-math">\displaystyle\int_{-\infty}^{+\infty} \frac{\sin(x-1)}{(x^2+4)(x-1)}\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{1}{5}\pi + \dfrac{\pi}{10} e^{-2}(\sin 1 - 2\cos 1)</span>。</p>
</dd>
</dl>
</div>

## 3. 综合题（31分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（5分）设 <span class="tex-math">f(z)</span> 为定义在上半平面内的解析函数，则 <span class="tex-math">g(z) = \overline{f(\bar{z})}</span> 为定义在下半平面上的复变函数，请问：<span class="tex-math">g(z)</span> 在下半平面上是否为解析函数？给出你的答案，如果“是”，给出证明；“否”，举个反例。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（5分）设 <span class="tex-math">f(z)</span> 为在区域 <span class="tex-math">D</span> 内解析的非常数值复变函数，<span class="tex-math">C</span> 为 <span class="tex-math">D</span> 内的一条简单闭曲线，它的内部包含在 <span class="tex-math">D</span> 内。证明：对于任何复数 <span class="tex-math">A</span>，<span class="tex-math">f(z) = A</span> 在 <span class="tex-math">C</span> 的内部只有有限个解。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>（6分）设 <span class="tex-math">f(z) = \dfrac{z(\sin z - z)}{(z^3+1)(z+1)^3}</span>，设 <span class="tex-math">C : |z| = R &gt; 0</span> 为圆周，方向取正向，其中 <span class="tex-math">R \ne 1</span>，试计算 <span class="tex-math">\Delta_C \arg f(z)</span>。</p>
<p>（注：2026 版真题汇编中本题被标记为错题（2024，于许雷叶老师班）。）</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>（8分）求保形变换 <span class="tex-math">\omega = f(z)</span>，将区域 <span class="tex-math">D = \{z \in \mathbb{C}: |z| &gt; 1,\ |z - \sqrt{3}i| &lt; 2\}</span> 映为区域 <span class="tex-math">\Omega = \{\omega \in \mathbb{C}: |\omega| &lt; 1\}</span>，并且满足条件 <span class="tex-math">f(\sqrt{3}i) = 0</span>，<span class="tex-math">f'(\sqrt{3}i) &gt; 0</span>。（请画出必要的示意图）</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>（7分）设 <span class="tex-math">P_n(z) = 1 + z + \dfrac{z^2}{2!} + \cdots + \dfrac{z^n}{n!}</span>，<span class="tex-math">A_n</span> 表示 <span class="tex-math">P_n(z)</span> 的 <span class="tex-math">n</span> 个零点模的最小值，证明： <span class="tex-math tex-display">\lim_{n\to+\infty} A_n = +\infty.</span></p>
<p><strong>【解答】</strong> 假设 <span class="tex-math">\displaystyle\lim_{n\to+\infty} A_n = +\infty</span> 不成立，则 <span class="tex-math">\exists R &gt; 0</span>，对 <span class="tex-math">\forall N &gt; 0</span>，<span class="tex-math">\exists n_k &gt; N</span>，使 <span class="tex-math">A_{n_k} &lt; R</span>，即 <span class="tex-math">P_{n_k}(z)</span> 有零点在 <span class="tex-math">|z| &lt; R</span> 内。故 <span class="tex-math">|z| &lt; R</span> 内有零点列 <span class="tex-math">\{z_{n_k}\}_{k=0}^{\infty}</span>，区域有界，数列必有收敛子列 <span class="tex-math">\{z'_{n_s}\}_{s=0}^{\infty} \to z_0</span>。</p>
<p>记 <span class="tex-math">Q_n(z) = e^z - P_n(z)</span>，全平面解析，故数列 <span class="tex-math">w_s = Q_{n_s}(z'_{n_s}) = e^{z'_{n_s}}</span>，易见 <span class="tex-math">\{w_s\} \mapsto e^{z_0}</span>（原卷红笔批注：用到了 <span class="tex-math">z'_{n_s}</span> 是 <span class="tex-math">P_{n_s}(z)</span> 的零点）。</p>
<p>而 <span class="tex-math tex-display">\begin{aligned}
w_s = Q_{n_s}(z'_{n_s})
&amp;= \sum_{j=n_s+1}^{\infty} \frac{{z'_{n_s}}^j}{j!}
\le \sum_{j=n_s+1}^{\infty} \frac{R^j}{j!} \qquad\text{（原文如此）} \\
&amp;= \frac{R^{n_s+1}}{(n_s+1)!} \cdot e^{\theta R} \quad (\theta \in (0,1)) \\
&amp;\le \frac{R^{n_s+1}}{(n_s+1)!} e^R.
\end{aligned}</span> 故 <span class="tex-math">s \to \infty</span> 时，<span class="tex-math">n_s \to \infty</span>，<span class="tex-math">w_s \to 0</span>，矛盾，得证。</p>
<p>原卷蓝笔批注：利用 Taylor 展式余项 <span class="tex-math tex-display">e^x = 1 + x + \frac{x^2}{2!} + \cdots + \frac{x^n}{n!} + \frac{x^{n+1}}{(n+1)!}\cdot e^{\theta x}.</span></p>
</dd>
</dl>
</div>
