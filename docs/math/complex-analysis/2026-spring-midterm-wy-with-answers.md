---
title: "2026 年春季学期复分析期中试卷（韦勇班）及参考解答"
---

# 2026 年春季学期复分析期中试卷（韦勇班）及参考解答

<div class="exam-links">

[试题](/math/complex-analysis/2026-spring-midterm-wy) / [答案](/math/complex-analysis/2026-spring-midterm-wy-answers) / **试题+答案** · [下载 PDF（91 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/complex-analysis/pdf/2026-spring-midterm-wy-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/complex-analysis/latex/2026-spring-midterm-wy/2026-spring-midterm-wy.tex)

</div>

<div class="exam-body" v-pre>
<p>注：<span class="tex-math">B(z_0,r)=\{z\in\mathbb{C},\,|z-z_0|&lt;r\}</span> 指的是圆心在 <span class="tex-math">z_0</span>，半径为 <span class="tex-math">r</span> 的圆盘。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">f(z)</span> 是一个整函数，假设存在正实数 <span class="tex-math">A</span>、<span class="tex-math">B</span> 和 <span class="tex-math">a</span>，使得对 <span class="tex-math">|z|</span> 足够大时，有 <span class="tex-math">|f(z)|\le A+B|z|^a</span>。证明 <span class="tex-math">f(z)</span> 是一个次数不超过 <span class="tex-math">[a]</span> 的多项式。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">f</span> 在 <span class="tex-math">\mathbb{C}</span> 上的幂级数展开为 <span class="tex-math">\displaystyle f(z)=\sum_{n=0}^{\infty} a_n z^n</span>。由 Cauchy 不等式，对足够大的 <span class="tex-math">r&gt;0</span>， <span class="tex-math tex-display">|a_n| = \frac{1}{n!}|f^{(n)}(0)| \le \frac{\max_{|z|=r}|f(z)|}{r^n} \le \frac{A+Br^a}{r^n}.</span> 若 <span class="tex-math">n&gt;a</span>，让 <span class="tex-math">r\to\infty</span>，可得 <span class="tex-math">a_n=0</span>。故 <span class="tex-math">f</span> 是次数不超过 <span class="tex-math">[a]</span> 的多项式。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（15 分）已知 <span class="tex-math">\int_{-\infty}^{\infty}\mathrm{e}^{-\pi x^2}\,\mathrm{d}x=1</span>。用复分析方法证明 <span class="tex-math">\mathrm{e}^{-\pi x^2}</span> 是其自身的傅里叶变换，即对 <span class="tex-math">\forall\,\xi\in\mathbb{R}</span>， <span class="tex-math tex-display">\mathrm{e}^{-\pi\xi^2} = \int_{-\infty}^{\infty} \mathrm{e}^{-\pi x^2}\mathrm{e}^{-2\pi\mathrm{i}x\xi}\,\mathrm{d}x.</span> （提示：考虑顶点为 <span class="tex-math">-R, R, R+\mathrm{i}\xi, -R+\mathrm{i}\xi</span> 的矩形围道，对函数 <span class="tex-math">\mathrm{e}^{-\pi z^2}</span> 应用 Cauchy 积分定理）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/complex-analysis/2026-spring-midterm-wy-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> 当 <span class="tex-math">\xi=0</span> 时，结论即为已知公式。设 <span class="tex-math">\xi&gt;0</span>，考虑整函数 <span class="tex-math">F(z)=\mathrm{e}^{-\pi z^2}</span>。取顶点为 <span class="tex-math">-R, R, R+\mathrm{i}\xi, -R+\mathrm{i}\xi</span> 的矩形围道 <span class="tex-math">Q_R</span>。由 Cauchy 积分定理， <span class="tex-math tex-display">\int_{\partial Q_R} \mathrm{e}^{-\pi z^2}\,\mathrm{d}z = 0.</span> 让 <span class="tex-math">R\to\infty</span>，底边积分趋于 <span class="tex-math">1</span>。右边竖边的积分满足 <span class="tex-math tex-display">\left|\int_0^\xi \mathrm{e}^{-\pi(R+\mathrm{i}y)^2}\mathrm{i}\,\mathrm{d}y\right| \le \xi\mathrm{e}^{-\pi R^2+\pi\xi^2} \to 0,\quad \text{as } R\to\infty</span> 左边竖边同理趋于 <span class="tex-math">0</span>。顶边积分为 <span class="tex-math tex-display">\int_R^{-R} \mathrm{e}^{-\pi(x+\mathrm{i}\xi)^2}\,\mathrm{d}x = -\mathrm{e}^{\pi\xi^2}\int_{-R}^R \mathrm{e}^{-\pi x^2}\mathrm{e}^{-2\pi\mathrm{i}x\xi}\,\mathrm{d}x.</span> 令 <span class="tex-math">R\to\infty</span>，得到 <span class="tex-math tex-display">0 = 1 - \mathrm{e}^{\pi\xi^2}\int_{-\infty}^{\infty}\mathrm{e}^{-\pi x^2}\mathrm{e}^{-2\pi\mathrm{i}x\xi}\,\mathrm{d}x.</span> 因此 <span class="tex-math tex-display">\int_{-\infty}^{\infty}\mathrm{e}^{-\pi x^2}\mathrm{e}^{-2\pi\mathrm{i}x\xi}\,\mathrm{d}x = \mathrm{e}^{-\pi\xi^2}.</span> 当 <span class="tex-math">\xi&lt;0</span> 时，取下半平面的矩形，证明相同。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">f\in H(B(0,1))\cap C(\overline{B(0,1)})</span>，且对任意 <span class="tex-math">|z|=1</span>，有 <span class="tex-math">|f(z)|=1</span>。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>证明若 <span class="tex-math">f</span> 在 <span class="tex-math">B(0,1)</span> 中没有零点，则 <span class="tex-math">f</span> 为常数。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>证明 <span class="tex-math">f</span> 在 <span class="tex-math">B(0,1)</span> 中的零点个数有限。记所有零点为 <span class="tex-math">a_1,\dots,a_m</span>，按重数计数（即零点总个数为 <span class="tex-math">m</span>，一个 <span class="tex-math">k</span> 阶零点按 <span class="tex-math">k</span> 个重合的零点计数），并证明存在 <span class="tex-math">\theta\in\mathbb{R}</span>，使得 <span class="tex-math tex-display">f(z) = \mathrm{e}^{\mathrm{i}\theta}\prod_{j=1}^{m}\frac{a_j-z}{1-\overline{a_j}z}.</span></p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>由最大模原理，<span class="tex-math">|f(z)|\le 1,\ \forall\, z\in B(0,1)</span>。又因为 <span class="tex-math">f</span> 在 <span class="tex-math">B(0,1)</span> 中无零点，故 <span class="tex-math">1/f\in H(B(0,1))</span>，并且 <span class="tex-math">1/f\in C(\overline{B(0,1)})</span>。再次由最大模原理，<span class="tex-math">|1/f(z)|\le 1,\ \forall\, z\in B(0,1)</span>。于是 <span class="tex-math">|f(z)|=1</span> 对所有 <span class="tex-math">z\in B(0,1)</span> 成立。因此最大模在内部取到，<span class="tex-math">f</span> 必为常数。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>首先由零点的孤立性以及 <span class="tex-math">f</span> 在 <span class="tex-math">B(0,1)</span> 边界上非零，知 <span class="tex-math">f</span> 在 <span class="tex-math">B(0,1)</span> 中的零点个数有限。记为 <span class="tex-math">a_1,\dots,a_m</span>，此处我们约定 <span class="tex-math">k</span> 重零点为 <span class="tex-math">k</span> 个重合的一阶零点。令 <span class="tex-math tex-display">\varphi(z) = \prod_{j=1}^{m}\frac{a_j-z}{1-\overline{a_j}z}.</span> 则 <span class="tex-math">\varphi</span> 在 <span class="tex-math">B(0,1)</span> 中的零点与 <span class="tex-math">f</span> 的零点完全相同，且重数相同，并且 <span class="tex-math">|\varphi(z)|=1</span> 对 <span class="tex-math">|z|=1</span> 成立。于是 <span class="tex-math">h(z)=f(z)/\varphi(z)\in H(B(0,1))\cap C(\overline{B(0,1)})</span> 且在 <span class="tex-math">B(0,1)</span> 中无零点。在边界 <span class="tex-math">|z|=1</span> 上，也有 <span class="tex-math">|h(z)|=1</span>。由 (a)，<span class="tex-math">h</span> 必为常数。因此存在 <span class="tex-math">\theta\in\mathbb{R}</span>，<span class="tex-math">f(z)=\mathrm{e}^{\mathrm{i}\theta}\varphi(z)</span>。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">\varphi:[0,1]\to\mathbb{C}</span> 连续。对 <span class="tex-math">z\in B(0,1)</span>，定义 <span class="tex-math">\displaystyle F(z)=\int_0^1 \frac{\varphi(t)}{1-tz}\,\mathrm{d}t</span>。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>证明 <span class="tex-math">F</span> 在 <span class="tex-math">B(0,1)</span> 上连续。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>设 <span class="tex-math">\gamma\subset B(0,1)</span> 是任意可求长闭曲线。证明 <span class="tex-math">\displaystyle\int_\gamma F(z)\,\mathrm{d}z=0</span>，并由此说明 <span class="tex-math">F</span> 在 <span class="tex-math">B(0,1)</span> 全纯。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>证明 <span class="tex-math">F</span> 在 <span class="tex-math">0</span> 处有幂级数展开 <span class="tex-math">\displaystyle F(z)=\sum_{n=0}^{\infty} a_n z^n,\ |z|&lt;1</span>，并写出 <span class="tex-math">a_n</span> 的表达式。</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p>当 <span class="tex-math">\varphi(t)\equiv 1</span> 时，证明 <span class="tex-math">\displaystyle F(z)=\sum_{n=0}^{\infty}\frac{z^n}{n+1},\ |z|&lt;1</span>，并说明该幂级数的收敛半径为 <span class="tex-math">1</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>对任意 <span class="tex-math">z_0\in B(0,1)</span>，取 <span class="tex-math">0&lt;r&lt;1</span> 使得 <span class="tex-math">|z_0|&lt;r</span>。对任意 <span class="tex-math">|z|\le r</span>， <span class="tex-math tex-display">|F(z)-F(z_0)| \le \int_0^1 \varphi(t)\frac{t|z-z_0|}{|1-tz||1-tz_0|}\,\mathrm{d}t \le \frac{\max_{t\in[0,1]}\varphi(t)}{(1-r)^2}|z-z_0|</span> <span class="exam-errata">（勘误：此处 <span class="tex-math">\varphi(t)</span> 漏写绝对值）</span>。因此 <span class="tex-math">F</span> 在 <span class="tex-math">z_0</span> 处连续，由 <span class="tex-math">z_0</span> 任意性，<span class="tex-math">F</span> 在 <span class="tex-math">B(0,1)</span> 上连续。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>设 <span class="tex-math">\gamma\subset B(0,1)</span> 为任一可求长闭曲线。由紧性，可取 <span class="tex-math">r&lt;1</span> 使得 <span class="tex-math">\gamma\subset B(0,r)</span>。对 <span class="tex-math">\forall\, z\in\gamma</span>，<span class="tex-math">t\in[0,1]</span>， <span class="tex-math tex-display">\left|\frac{\varphi(t)}{1-tz}\right| \le \frac{1}{1-r}\max_{t\in[0,1]}\varphi(t)</span> 一致有界<span class="exam-errata">（勘误：此处 <span class="tex-math">\varphi(t)</span> 漏写绝对值）</span>，所以可交换积分次序： <span class="tex-math tex-display">\int_\gamma F(z)\,\mathrm{d}z = \int_\gamma \int_0^1 \frac{\varphi(t)}{1-tz}\,\mathrm{d}t\,\mathrm{d}z = \int_0^1 \varphi(t)\left(\int_\gamma \frac{1}{1-tz}\,\mathrm{d}z\right)\,\mathrm{d}t.</span> 对每个 <span class="tex-math">t\in[0,1]</span>，函数 <span class="tex-math">z\mapsto (1-tz)^{-1}</span> 在 <span class="tex-math">B(0,1)</span> 中全纯，由 Cauchy 积分定理可得 <span class="tex-math">\displaystyle\int_\gamma \frac{1}{1-tz}\,\mathrm{d}z=0</span>。因此 <span class="tex-math">\displaystyle\int_\gamma F(z)\,\mathrm{d}z=0</span>。再由 Morera 定理，<span class="tex-math">F\in H(B(0,1))</span>。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>当 <span class="tex-math">|z|&lt;1</span> 时，<span class="tex-math">\displaystyle\frac{1}{1-tz}=\sum_{n=0}^{\infty} t^n z^n</span>。若 <span class="tex-math">|z|\le r&lt;1</span>，则 <span class="tex-math">\displaystyle\sum_{n=0}^{\infty}|t^n z^n|\le \sum_{n=0}^{\infty} r^n&lt;\infty</span>，级数一致收敛，所以可逐项积分： <span class="tex-math tex-display">F(z) = \int_0^1 \varphi(t)\sum_{n=0}^{\infty} t^n z^n\,\mathrm{d}t = \sum_{n=0}^{\infty}\underbrace{\left(\int_0^1 \varphi(t)t^n\,\mathrm{d}t\right)}_{a_n} z^n.</span></p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p>当 <span class="tex-math">\varphi\equiv 1</span> 时，<span class="tex-math">\displaystyle a_n=\int_0^1 t^n\,\mathrm{d}t=\frac{1}{n+1}</span>。因此 <span class="tex-math">\displaystyle F(z)=\sum_{n=0}^{\infty}\frac{z^n}{n+1},\ |z|&lt;1</span>。由于 <span class="tex-math">\displaystyle\lim_{n\to\infty}\left(\frac{1}{n+1}\right)^{1/n}=1</span>，故收敛半径为 <span class="tex-math">1</span>。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">P(z)=z^7-5z^3+z-1</span>。求 <span class="tex-math">P</span> 在环域 <span class="tex-math">D_1=\left\{z\in\mathbb{C},\,\frac{1}{4}&lt;|z|&lt;1\right\}</span> 和 <span class="tex-math">D_2=\{z\in\mathbb{C},\,1&lt;|z|&lt;2\}</span> 中的零点个数分别为多少。</p>
<p><strong>【解答】</strong> 在 <span class="tex-math">|z|=1/4</span> 上，取主项 <span class="tex-math">-1</span>。有 <span class="tex-math tex-display">|z^7-5z^3+z| \le \left(\frac{1}{4}\right)^7 + 5\left(\frac{1}{4}\right)^3 + \frac{1}{4} &lt; 1.</span> 由 Rouché 定理，<span class="tex-math">P</span> 与常数 <span class="tex-math">-1</span> 在 <span class="tex-math">|z|&lt;1/4</span> 中零点个数相同，为 <span class="tex-math">0</span>。</p>
<p>在 <span class="tex-math">|z|=1</span> 上，取主项 <span class="tex-math">-5z^3</span>。有 <span class="tex-math tex-display">|z^7+z-1| \le 1+1+1 = 3 &lt; 5 = |-5z^3|.</span> 由 Rouché 定理，<span class="tex-math">P</span> 与 <span class="tex-math">-5z^3</span> 在 <span class="tex-math">|z|&lt;1</span> 中零点个数相同，为 <span class="tex-math">3</span>。</p>
<p>在 <span class="tex-math">|z|=2</span> 上，取主项 <span class="tex-math">z^7</span>。有 <span class="tex-math tex-display">|-5z^3+z-1| \le 5\cdot 2^3 + 2 + 1 = 43 &lt; 128 = |z^7|.</span> 由 Rouché 定理，<span class="tex-math">P</span> 与 <span class="tex-math">z^7</span> 在 <span class="tex-math">|z|&lt;2</span> 中零点个数相同，为 <span class="tex-math">7</span>。<span class="tex-math">P</span> 在三条圆周上均无零点。因此 <span class="tex-math">P</span> 在 <span class="tex-math">D_1</span> 中有 <span class="tex-math">3-0=3</span> 个零点，在 <span class="tex-math">D_2</span> 中有 <span class="tex-math">7-3=4</span> 个零点。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（20 分）对 <span class="tex-math">|a|&lt;1</span>，已知 <span class="tex-math">\varphi_a(z)=\dfrac{a-z}{1-\overline{a}z}</span> 是 <span class="tex-math">B(0,1)</span> 的全纯自同构。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>证明对任意 <span class="tex-math">z\in B(0,1)</span>，有 <span class="tex-math">\varphi_a\circ\varphi_a(z)=z</span>。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>设 <span class="tex-math">f:B(0,1)\to B(0,1)</span> 全纯。应用 Schwarz 引理证明 Schwarz–Pick 不等式： <span class="tex-math tex-display">\left|\frac{f(a)-f(z)}{1-\overline{f(a)}f(z)}\right| \le \left|\frac{a-z}{1-\overline{a}z}\right|,\qquad z,a\in B(0,1).</span></p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>设 <span class="tex-math">f:B(0,1)\to B(0,1)</span> 全纯，并且 <span class="tex-math">f</span> 有两个不同的不动点。证明 <span class="tex-math">f(z)\equiv z</span>。</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p>设 <span class="tex-math">f:B(0,1)\to B(0,1)</span> 全纯，且 <span class="tex-math">f(0)=0,\,f'(0)=0</span>。证明对任意 <span class="tex-math">z\in B(0,1)</span>，均有 <span class="tex-math">|f(z)|\le |z|^2</span>。如果存在 <span class="tex-math">z_0\in B(0,1)\setminus\{0\}</span>，使得 <span class="tex-math">|f(z_0)|=|z_0|^2</span>，证明存在实数 <span class="tex-math">\theta</span>，使得 <span class="tex-math">f(z)=\mathrm{e}^{\mathrm{i}\theta}z^2</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>直接计算得 <span class="tex-math tex-display">\varphi_a\circ\varphi_a(z) = \frac{a-\frac{a-z}{1-\bar{a}z}}{1-\bar{a}\frac{a-z}{1-\bar{a}z}} = z</span> 且满足 <span class="tex-math">\varphi_a(0)=a,\,\varphi_a(a)=0</span>。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>令 <span class="tex-math">g(\omega)=\varphi_{f(a)}\circ f\circ\varphi_a(\omega)</span>。则 <span class="tex-math">g:B(0,1)\to B(0,1)</span> 全纯，且 <span class="tex-math">g(0)=\varphi_{f(a)}(f(a))=0</span>。由 Schwarz 引理，<span class="tex-math">|g(w)|\le |w|,\,w\in B(0,1)</span>。取 <span class="tex-math">w=\varphi_a(z)</span>，利用 <span class="tex-math">\varphi_a\circ\varphi_a(z)=z</span>，得 <span class="tex-math tex-display">|\varphi_{f(a)}(f(z))| \le |\varphi_a(z)|,</span> 即为所求不等式。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>设两个不同不动点为 <span class="tex-math">a,b\in B(0,1)</span>，<span class="tex-math">a\neq b</span>。令 <span class="tex-math">g=\varphi_a\circ f\circ\varphi_a</span>。则 <span class="tex-math">g:B(0,1)\to B(0,1)</span> 全纯，且 <span class="tex-math">g(0)=0</span>。令 <span class="tex-math">c=\varphi_a(b)\neq 0</span>。因为 <span class="tex-math">f(b)=b</span>，所以 <span class="tex-math">g(c)=c</span>。由 Schwarz 引理的等号情形， <span class="tex-math tex-display">g(\omega) = \mathrm{e}^{\mathrm{i}\theta}\omega,\qquad \forall\,\omega\in B(0,1).</span> 再由 <span class="tex-math">g(c)=c</span> 且 <span class="tex-math">c\neq 0</span>，得 <span class="tex-math">\mathrm{e}^{\mathrm{i}\theta}=1</span>，故 <span class="tex-math">g(\omega)=\omega</span>。因此 <span class="tex-math">f(z)\equiv z</span>。</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p>仿照 Schwarz 引理的证明，由 <span class="tex-math">f(0)=0,\,f'(0)=0</span>，<span class="tex-math">f</span> 在 <span class="tex-math">B(0,1)</span> 内幂级数展开为 <span class="tex-math tex-display">f(z) = f(0) + f'(0)z + \frac{1}{2}f''(0)z^2 + \cdots = z^2 g(z),\qquad z\in B(0,1)</span> 其中 <span class="tex-math">g(z)</span> 在 <span class="tex-math">B(0,1)</span> 上全纯，取 <span class="tex-math">0&lt;r&lt;1</span>，当 <span class="tex-math">|z|=r</span> 时， <span class="tex-math tex-display">|g(z)| = \frac{|f(z)|}{|z|^2} \le \frac{1}{r^2}.</span> 由最大模原理，在 <span class="tex-math">B(0,r)</span> 内也有 <span class="tex-math">|g(z)|\le 1/r^2</span>。让 <span class="tex-math">r\to 1</span>，即得 <span class="tex-math">|g(z)|\le 1,\,z\in B(0,1)</span>。因此对任意 <span class="tex-math">z\in B(0,1)</span>，均有 <span class="tex-math">|f(z)|\le |z|^2</span>。若存在 <span class="tex-math">z_0\neq 0</span> 使得 <span class="tex-math">|f(z_0)|=|z_0|^2</span>，则全纯函数 <span class="tex-math">g(z)</span> 在内部取到最大模，从而存在实数 <span class="tex-math">\theta</span>，使得 <span class="tex-math">g(z)=\mathrm{e}^{\mathrm{i}\theta}</span>。因此 <span class="tex-math">f(z)=z^2g(z)=\mathrm{e}^{\mathrm{i}\theta}z^2</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>
