---
title: "2017 年秋季学期复变函数（B）期末试卷及参考解答"
---

# 2017 年秋季学期复变函数（B）期末试卷及参考解答

<div class="exam-links">

[试题](/math/complex-functions/2017-fall-final-b) / [答案](/math/complex-functions/2017-fall-final-b-answers) / **试题+答案** · [下载 PDF（77 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/complex-functions/pdf/2017-fall-final-b-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/complex-functions/latex/2017-fall-final-b/2017-fall-final-b.tex)

</div>

## 一、基础知识（共 30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求解以下复方程：</p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p><span class="tex-math">\mathrm{e}^{\mathrm{i}z} = 2017</span>，</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p><span class="tex-math">(z - 3)^4 = 1</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p><span class="tex-math">z = 2k\pi - \mathrm{i}\ln(2017)</span>，<span class="tex-math">k \in \mathbb{Z}</span></p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p><span class="tex-math">z_1 = 2,\ z_2 = 4,\ z_3 = 3 - \mathrm{i},\ z_4 = 3 + \mathrm{i}</span></p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知调和函数 <span class="tex-math">v(x,y) = 4x^2 + ay^2 + x</span>，求常数 <span class="tex-math">a</span> 并求出以 <span class="tex-math">v(x,y)</span> 为虚部且满足 <span class="tex-math">f(0) = 1</span> 的解析函数 <span class="tex-math">f(z)</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">a = -4,\quad f(z) = 4\mathrm{i}z^2 + \mathrm{i}z + 1</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知幂级数 <span class="tex-math">\displaystyle \sum_{n=0}^{+\infty} \frac{n z^{n-1}}{2^n}</span>，求收敛半径 <span class="tex-math">R</span> 并在收敛域内求出此幂级数的和函数。</p>
<p><strong>【解答】</strong> <span class="tex-math">\displaystyle R = 2,\quad \sum_{n=0}^{+\infty} \frac{n z^{n-1}}{2^n} = \frac{2}{(2 - z)^2}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>已知 <span class="tex-math">f(z) = z^3 \exp\!\left\{\dfrac{1}{z}\right\}</span>，把 <span class="tex-math">f(z)</span> 在区域 <span class="tex-math">0 &lt; |z| &lt; +\infty</span> 展成洛朗级数。</p>
<p><strong>【解答】</strong> <span class="tex-math">\displaystyle f(z) = \sum_{n=0}^{+\infty} \frac{1}{n! \cdot z^{n-3}} = \sum_{m=-3}^{+\infty} \frac{1}{(m+3)! \cdot z^m}</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>求 <span class="tex-math">z^5 + 5z^2 + 2z + 1 = 0</span> 在 <span class="tex-math">1 &lt; |z| &lt; 2</span> 的根的个数，并说明理由。</p>
<p><strong>【解答】</strong> <em>Case 1</em>: <span class="tex-math">|z| &lt; 1</span>，<span class="tex-math">N_1 = 2</span></p>
<p><em>Case 2</em>: <span class="tex-math">|z| = 1</span>，<span class="tex-math">N_2 = 0</span></p>
<p><em>Case 3</em>: <span class="tex-math">|z| &lt; 2</span>，<span class="tex-math">N_3 = 5</span></p>
<p>综上所述：<span class="tex-math">N = N_3 - N_1 - N_2 = 3</span></p>
</dd>
</dl>
</div>

## 二、计算以下复积分（共 30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle \int_0^{1+\mathrm{i}} (2z + 3z^2) \,\mathrm{d}z</span></p>
<p><strong>【解答】</strong> <span class="tex-math">-2 + 4\mathrm{i}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle \oint_{|z|=3} \frac{\mathrm{e}^{\mathrm{i}z}}{z - 2\mathrm{i}} \,\mathrm{d}z</span></p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{2\pi\mathrm{i}}{\mathrm{e}^2}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle \oint_{|z|=4} \frac{\sin 5z}{z^2} \,\mathrm{d}z</span></p>
<p><strong>【解答】</strong> <span class="tex-math">10\pi\mathrm{i}</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle \oint_{|z|=\frac{1}{2}} \frac{\sin\!\left(\frac{1}{1-z}\right)}{z^4} \,\mathrm{d}z</span></p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{\pi\mathrm{i}}{3}(5\cos 1 - 6\sin 1)</span></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle \oint_{|z-3|=2} \frac{\mathrm{e}^z}{|z|^2} |\,\mathrm{d}z|</span></p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{4}{5}\pi \mathrm{e}^{\frac{5}{3}}</span></p>
</dd>
</dl>
</div>

## 三、计算以下定积分（共 14 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle \int_0^{2\pi} \frac{\,\mathrm{d}\theta}{(5 - 2\cos\theta)^2}</span></p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{10\pi}{21\sqrt{21}}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle \int_{-\infty}^{+\infty} \frac{\sin 4x}{x(x^4 + 1)} \,\mathrm{d}x</span></p>
<p><strong>【解答】</strong> <span class="tex-math">\pi\bigl(1 - \mathrm{e}^{-2\sqrt{2}}\cos(2\sqrt{2})\bigr)</span></p>
</dd>
</dl>
</div>

## 四、（10 分）

<div class="exam-body" v-pre>
<p>利用拉普拉斯变换解微分方程初值问题： <span class="tex-math tex-display">\begin{cases}
  y'' - 6y' + 9y = t\mathrm{e}^{3t}, \\
  y(0) = 0,\ y'(0) = 2017.
\end{cases}</span></p>
<p><strong>【解答】</strong> <span class="tex-math">\displaystyle y(t) = t\mathrm{e}^{3t}\left(2017 + \frac{t^2}{6}\right)h(t)</span></p>
</div>

## 五、（6 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(z)</span> 和 <span class="tex-math">g(z)</span> 在围道 <span class="tex-math">C</span> 及其内部解析，<span class="tex-math">g(z)</span> 在围道 <span class="tex-math">C</span> 上没有零点，在 <span class="tex-math">C</span> 内 <span class="tex-math">g(z)</span> 有唯一零点 <span class="tex-math">a</span>，已知 <span class="tex-math">f(a) = p_1 \neq 0</span>，<span class="tex-math">f'(a) = p_2</span>，<span class="tex-math">f''(a) = p_3</span>，而 <span class="tex-math">g'(a) = 0</span>，<span class="tex-math">g''(a) = q_1 \neq 0</span>，<span class="tex-math">g'''(a) = q_2</span>，<span class="tex-math">g''''(a) = q_3</span>。</p>
<p>计算积分：<span class="tex-math">\displaystyle \oint_C \frac{f(z)}{g(z)} \,\mathrm{d}z</span></p>
<p><strong>【解答】</strong> 设 <span class="tex-math tex-display">g(z) = (z - a)^m h(z)</span> 其中 <span class="tex-math">h(z)</span> 在 <span class="tex-math">a</span> 点全纯，且 <span class="tex-math">h(a) \neq 0</span>，则有 <span class="tex-math tex-display">g'(z) = m(z - a)^{m-1}h(z) + (z - a)^m h'(z)</span> <span class="tex-math tex-display">g'(a) = 0 \Rightarrow m \neq 1</span> 求二阶导可得， <span class="tex-math tex-display">g''(z) = m(m - 1)(z - a)^{m-2}h(z) + 2m(z - a)^{m-1}h'(z) + (z - a)^m h''(z)</span> <span class="tex-math tex-display">g''(a) = q_1 \neq 0 \Rightarrow m = 2,\ h(a) = \frac{q_1}{2},\ g''(z) = 2h(z) + 4(z - a)h'(z) + (z - a)^2 h''(z)</span> 求三阶导可得， <span class="tex-math tex-display">g'''(z) = 6h'(z) + 6(z - a)h''(z) + (z - a)^2 h'''(z)</span> <span class="tex-math tex-display">g'''(a) = q_2 \Rightarrow h'(a) = \frac{q_2}{6}</span> 所以 <span class="tex-math tex-display">\begin{align*}
\oint_C \frac{f(z)}{g(z)} \,\mathrm{d}z &amp;= 2\pi\mathrm{i}\operatorname{Res}\!\left[\frac{f(z)}{g(z)}, a\right] \\
&amp;= 2\pi\mathrm{i}\left.\frac{\mathrm{d}}{\mathrm{d}z}\!\left[\frac{f(z)}{h(z)}\right]\right|_{z=a} \\
&amp;= 2\pi\mathrm{i}\frac{f'(a)h(a) - f(a)h'(a)}{h^2(a)} \\
&amp;= \frac{4\pi\mathrm{i}}{3q_1^2}(3p_2 q_1 - p_1 q_2) \tag*{$\blacksquare$}
\end{align*}</span></p>
</div>

## 六、（共 10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\displaystyle f(z) = \sum_{n=0}^{+\infty} a_n z^n\ (a_0 \neq 0)</span> 的收敛半径 <span class="tex-math">R &gt; 0</span>，</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>记 <span class="tex-math">M(r) = \displaystyle \max_{|z| \le r}|f(z)|</span>（<span class="tex-math">r &lt; R</span>），利用柯西积分公式证明：<span class="tex-math">|f^{(n)}(0)| \le \dfrac{n! M(r)}{r^n}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：在圆 <span class="tex-math">|z| &lt; \dfrac{|a_0| r}{|a_0| + M(r)}</span> 内 <span class="tex-math">f(z)</span> 无零点。（其中 <span class="tex-math">r &lt; R</span>）</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 因为 <span class="tex-math tex-display">f^{(n)}(z) = \frac{n!}{2\pi\mathrm{i}} \int_{|w|=r} \frac{f(w)}{(w - z)^{n+1}} \,\mathrm{d}w</span> 由长大不等式得 <span class="tex-math tex-display">\begin{align*}
|f^{(n)}(0)| &amp;= \left|\frac{n!}{2\pi\mathrm{i}} \int_{|w|=r} \frac{f(w)}{(w - z)^{n+1}} \,\mathrm{d}w\right| \\
&amp;\le \frac{n!}{2\pi} \max_{|z|\le r}|f(z)| \int_{|w|=r} \frac{|\,\mathrm{d}w|}{|w|^{n+1}} \\
&amp;\le \frac{n! M(r)}{2\pi} \frac{2\pi r}{r^{n+1}} \\
&amp;= \frac{n! M(r)}{r^n}
\end{align*}</span> <span class="exam-errata">（勘误：首行积分分母应为 <span class="tex-math">w^{n+1}</span>，原文作 <span class="tex-math">(w-z)^{n+1}</span>）</span></p>
<p>(2) 假设 <span class="tex-math">f(z)</span> 在 <span class="tex-math">|z| &lt; \dfrac{|a_0| r}{|a_0| + M(r)}</span> 内有零点 <span class="tex-math">z_0</span>，令 <span class="tex-math tex-display">g(z) = \frac{f(z)}{z - z_0} = \frac{f(z) - f(z_0)}{z - z_0}</span> 可得 <span class="tex-math tex-display">\lim_{z \to z_0} g(z) = f'(z_0)</span> 由 Riemann 定理可知，<span class="tex-math">g</span> 可解析开拓到 <span class="tex-math">D(0, r)</span>。</p>
<p>将 <span class="tex-math">z = 0</span> 代入，且由最大模原理可知， <span class="tex-math tex-display">\frac{|f(0)|}{|z_0|} = \frac{|a_0|}{|z_0|} = |g(0)| \le \max_{|z|=r}|g(z)| = \max_{|z|=r}\frac{|f(z)|}{|z - z_0|} \le \frac{M(r)}{r - |z_0|}</span> 整理得 <span class="tex-math tex-display">\frac{|a_0| r}{M(r) + |a_0|} \le |z_0|</span> 与 <span class="tex-math">\dfrac{|a_0| r}{M(r) + |a_0|} &gt; |z_0|</span> 矛盾，故假设不成立。 <span class="tex-math">\blacksquare</span></p>
</div>
