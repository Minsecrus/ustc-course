---
title: "2026 年春季学期复分析期末试卷及参考解答"
---

# 2026 年春季学期复分析期末试卷及参考解答

<div class="exam-links">

[试题](/math/complex-analysis/2026-spring-final) / [答案](/math/complex-analysis/2026-spring-final-answers) / **试题+答案** · [下载 PDF（97 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/complex-analysis/pdf/2026-spring-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/complex-analysis/latex/2026-spring-final/2026-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（原卷题面缺失，仅存参考解答）</p>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math tex-display">\operatorname{Res}\!\left(\frac{1}{(z-1)^4 (z-2)^8},\, 1\right)
    = \frac{1}{3!} \lim_{z \to 1} \frac{\mathrm{d}^3}{\mathrm{d}z^3}\frac{1}{(z-2)^8}
    = \frac{1}{6} \times \frac{(-8)(-9)(-10)}{(-1)^{11}}
    = 120.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math tex-display">\operatorname{Res}\!\left(\frac{\sin z}{(z-1)^2},\, +\infty\right)
    = -\operatorname{Res}\!\left(\frac{\sin z}{(z-1)^2},\, 1\right)
    = -\left.\frac{\mathrm{d}}{\mathrm{d}z}\sin z\right|_{z=1}
    = -\cos 1.</span></p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（原卷题面缺失，仅存参考解答）</p>
<p><strong>【解答】</strong> <span class="tex-math">f(z) = \dfrac{z}{(z-1)^2 (z-3)} = \dfrac{A}{z-1} + \dfrac{B}{(z-1)^2} + \dfrac{C}{z-3}</span></p>
<p><span class="tex-math">\Rightarrow A = -C = \dfrac{3}{4}</span><a href="#fn1" class="footnote-ref" id="fnref1" role="doc-noteref"><sup>1</sup></a>，<span class="tex-math">B = -\dfrac{1}{2}</span>。</p>
<p><span class="tex-math">\because 1 &lt; |z| &lt; 3</span>，<span class="tex-math">\therefore \dfrac{1}{z-1} = \dfrac{1}{z\bigl(1 - \frac{1}{z}\bigr)} = \dfrac{1}{z}\displaystyle\sum_{n=0}^{\infty} \left(\frac{1}{z}\right)^n</span>， <span class="tex-math tex-display">\left(\frac{1}{z-1}\right)^2 = -\frac{\mathrm{d}}{\mathrm{d}z}\left(\frac{1}{z-1}\right) = \sum_{n=0}^{\infty} (n+1) z^{-(n+2)},</span> <span class="tex-math tex-display">\frac{1}{z-3} = -\sum_{n=0}^{\infty} \frac{3^n}{3^{n+1}}</span> <span class="tex-math tex-display">\Rightarrow f(z) = -\frac{3}{4}\left(\sum_{k=1}^{\infty} z^{-k}\right)
  - \frac{1}{2}\left(\sum_{k=2}^{\infty} (k-1) z^{-k}\right)
  + \frac{3}{4}\left(-\sum_{n=0}^{\infty} \frac{z^n}{3^{n+1}}\right).</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（原卷题面缺失，仅存参考解答）</p>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math tex-display">\int_{|z|=1} \mathrm{e}^{z + \frac{1}{z}} \,\mathrm{d}z = 2\pi\mathrm{i}\cdot \operatorname{Res}\!\left(\mathrm{e}^{z + \frac{1}{z}},\, 0\right).</span> <span class="tex-math tex-display">\because \mathrm{e}^{z + \frac{1}{z}} = \left(\sum_{n=0}^{\infty} \frac{z^n}{n!}\right)\left(\sum_{m=0}^{\infty} \frac{1}{m!\, z^m}\right),
    \qquad
    \therefore C^{-1} = \operatorname{Res} = \sum_{n=0}^{\infty} \frac{1}{n!(n+1)!}</span> <span class="tex-math tex-display">\Rightarrow \int_{|z|=1} \mathrm{e}^{z + \frac{1}{z}} \,\mathrm{d}z = 2\pi\mathrm{i}\sum_{n=0}^{\infty} \frac{1}{n!(n+1)!}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math tex-display">\int_{-\infty}^{+\infty} \frac{x^2 - x + 1}{x^4 + 1} \,\mathrm{d}x
    \overset{\text{奇偶性}}{\;=\joinrel=\joinrel=\;}
    \int_{-\infty}^{+\infty} \frac{x^2 + 1}{x^4 + 1} \,\mathrm{d}x.</span></p>
<div class="minipage">
<p>取如右围道：</p>
<p><span class="tex-math">\because \dfrac{z^2 + 1}{z^4 + 1} \cdot \pi R \to 0 \quad (R \to \infty,\; |z| = R)</span>，</p>
<p><span class="tex-math">\therefore \displaystyle\int_{-\infty}^{+\infty} \frac{x^2 + 1}{x^4 + 1}
    = \operatorname{Res}\!\left(f,\, \mathrm{e}^{\frac{\pi}{4}\mathrm{i}}\right)
    + \operatorname{Res}\!\left(f,\, \mathrm{e}^{-\frac{\pi}{4}\mathrm{i}}\right)
    = \sqrt{2}\,\pi</span><a href="#fn2" class="footnote-ref" id="fnref2" role="doc-noteref"><sup>2</sup></a></p>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/complex-analysis/2026-spring-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（原卷题面缺失，仅存参考解答）</p>
<p><strong>【解答】</strong> 注意到 <span class="tex-math">\pi\cot(\pi z) = \displaystyle\sum_{n \in \mathbb{Z}} \frac{1}{z+n}</span>。</p>
<p>求导： <span class="tex-math tex-display">\frac{\mathrm{d}}{\mathrm{d}z}\,\pi\cot(\pi z)
  = -\frac{\pi^2}{\sin^2(\pi z)}
  = -\sum_{n \in \mathbb{Z}} \frac{1}{(z+n)^2}.</span> <span class="tex-math">\therefore \forall a \in (0,1)</span>，<span class="tex-math">\displaystyle\sum_{n \in \mathbb{Z}} \frac{1}{(a+n)^2} = \frac{\pi^2}{\sin^2(\pi z)}</span><a href="#fn3" class="footnote-ref" id="fnref3" role="doc-noteref"><sup>3</sup></a>。</p>
<p>Rmk：可使用 Mittag-Leffler，或用 Taylor 展开，说明。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（原卷题面缺失，仅存参考解答）</p>
<p><strong>【解答】</strong> 解：<span class="tex-math">f(z) = \dfrac{\mathrm{e}^{2\mathrm{i}z} - 1}{z^2}</span>，<span class="tex-math">I = \displaystyle\int_{0}^{+\infty} \frac{\sin^2 x}{x^2} \,\mathrm{d}x = -\frac{1}{2}\int_{0}^{+\infty} \frac{\cos 2x - 1}{x^2} \,\mathrm{d}x</span>。</p>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/complex-analysis/2026-spring-final-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<div class="minipage">
<p>如图所示的围道积分 <span class="tex-math">f(z)</span> 之后 <span class="tex-math">r \to 0</span>，<span class="tex-math">R \to \infty</span>。</p>
<p><span class="tex-math">\gamma_2</span> 与 <span class="tex-math">\gamma_4</span> 上：<span class="tex-math">\displaystyle\int_{-\infty}^{0} f(z) \,\mathrm{d}z + \int_{0}^{+\infty} f(z) \,\mathrm{d}z \overset{\text{换元}}{\;=\joinrel=\joinrel=\;} -4I</span></p>
<p><span class="tex-math">\gamma_1</span> 上：令 <span class="tex-math">g(z) = f(z)\cdot z - 2\mathrm{i}</span>，<span class="tex-math">g(z) \to 0 \text{ as } z \to 0</span></p>
<p>令 <span class="tex-math">z = r\mathrm{e}^{\mathrm{i}\theta}</span>，有 <span class="tex-math">\displaystyle\int_{\gamma_1} \frac{g(z)}{z} \,\mathrm{d}z \to 0 \quad \text{as } r \to 0</span></p>
<p>从而 <span class="tex-math">\gamma_1</span> 上积分贡献 <span class="tex-math">2\pi</span></p>
</div>
<p><span class="tex-math">\gamma_4</span><a href="#fn4" class="footnote-ref" id="fnref4" role="doc-noteref"><sup>4</sup></a> 上： <span class="tex-math tex-display">\begin{align*}
  &amp;\int_{0}^{\pi} \frac{\mathrm{e}^{2\mathrm{i}R\mathrm{e}^{\mathrm{i}\theta}} - 1}{R^2 \mathrm{e}^{2\mathrm{i}\theta}}\, R\mathrm{e}^{\mathrm{i}\theta}\mathrm{i}\,\mathrm{d}\theta \\
  &amp;= \int_{0}^{\pi} \underline{R^{-1}\mathrm{e}^{-\mathrm{i}\theta}\mathrm{i}\cdot \mathrm{e}^{2\mathrm{i}R(\cos\theta + \mathrm{i}\sin\theta)} \,\mathrm{d}\theta} \quad \circled{1} \\
  &amp;\quad - \underline{\int_{0}^{\pi} R^{-1}\mathrm{e}^{-\mathrm{i}\theta}\mathrm{i}\,\mathrm{d}\theta} \quad \circled{2}
\end{align*}</span> <span class="tex-math tex-display">|\circled{2}| \le \int_{0}^{\pi} \frac{1}{R} \,\mathrm{d}\theta \to 0 \quad \text{as } R \to \infty,</span> <span class="tex-math tex-display">|\circled{1}| \le \int_{0}^{\pi} \frac{1}{R}\mathrm{e}^{-2R\sin\theta} \,\mathrm{d}\theta \le \int_{0}^{\pi} \frac{1}{R} \,\mathrm{d}\theta \to 0 \quad \text{as } R \to \infty.</span> 从而有 <span class="tex-math">-4I + 2\pi = 0 \implies I = \dfrac{\pi}{2}</span>。</p>
<p>也可以直接分部积分，利用 <span class="tex-math">\displaystyle\int_{0}^{+\infty} \frac{\sin x}{x} \,\mathrm{d}x = \frac{\pi}{2}</span>： <span class="tex-math tex-display">\int_{0}^{+\infty} \frac{\sin^2 x}{x^2} \,\mathrm{d}x
  = \int_{0}^{+\infty} \sin^2 x \,\mathrm{d}\left(-\frac{1}{x}\right)
  = \left.-\frac{\sin^2 x}{x}\right|_{x=0}^{x=+\infty}
  + \int_{0}^{+\infty} \frac{\sin 2x}{x} \,\mathrm{d}x
  \overset{\text{换元}}{\;=\joinrel=\joinrel=\;} \int_{0}^{+\infty} \frac{\sin u}{u} \,\mathrm{d}u.</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">z_i \in \partial B(0,1)</span>，<span class="tex-math">1 \le i \le n</span>。找一以 <span class="tex-math">B(0,1)</span> 为收敛圆周的幂级数，在只有 <span class="tex-math">z_i</span>，<span class="tex-math">1 \le i \le n</span> 为其奇点，圆周上其他点为正则点。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>找一以 <span class="tex-math">B(0,1)</span> 为收敛圆周的幂级数，圆周上没有正则点，但在 <span class="tex-math">B(0,1)</span> 上绝对一致收敛。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=0}^{\infty} z^n</span> 的收敛半径为 <span class="tex-math">1</span>，奇点 <span class="tex-math">z = 1</span>。<br />
取 <span class="tex-math">f(z) = \displaystyle\sum_{i=1}^{n} \frac{1}{1 - \frac{z}{z_i}} = \sum_{i=1}^{n} \sum_{k=0}^{\infty} \frac{z^k}{z_i^k} = \sum_{k=0}^{\infty} \left(\sum_{i=1}^{n} z_i^{-k}\right) z^k</span><br />
<span class="tex-math">\Rightarrow f(z)</span> 的收敛半径为 <span class="tex-math">1</span>，奇点 <span class="tex-math">z_i\;(1 \le i \le n)</span>。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>取 <span class="tex-math">f(z) = \displaystyle\sum_{n=0}^{\infty} z^{n!}</span>，<span class="tex-math">f(z)</span> 的收敛半径为 <span class="tex-math">1</span>，<span class="tex-math">z = 1</span> 是 <span class="tex-math">f</span> 的奇点。<br />
设 <span class="tex-math">\dfrac{p}{q}</span> 既约分数 <span class="tex-math">(q &gt; 0)</span>，令 <span class="tex-math">g(z) = f\!\left(\mathrm{e}^{\mathrm{i}2\pi \frac{p}{q}} z\right)</span>，则 <span class="tex-math tex-display">g(z) = \sum_{n=0}^{\infty} \mathrm{e}^{\mathrm{i}2\pi \frac{p}{q} n!} z^{n!}
    = \sum_{n=0}^{q-1} \mathrm{e}^{\mathrm{i}2\pi \frac{p}{q} n!} z^{n!} + \sum_{n=q}^{\infty} z^{n!}.</span> <span class="tex-math">\Rightarrow z = 1</span> 是 <span class="tex-math">g</span> 的奇点<br />
<span class="tex-math">\Rightarrow z = \mathrm{e}^{\mathrm{i}2\pi \frac{p}{q}}</span> 是 <span class="tex-math">f</span> 的奇点。<br />
若 <span class="tex-math">\zeta \in \partial B(0,1)</span> 不是 <span class="tex-math">f</span> 的奇点，则 <span class="tex-math">\exists B(\zeta, r)</span>，使 <span class="tex-math">f</span> 能全纯开拓到 <span class="tex-math">B(\zeta, r)</span>，故 <span class="tex-math">\partial B(0,1) \cap B(\zeta, r)</span> 中的每个点都是 <span class="tex-math">f</span> 的正则点。<br />
而 <span class="tex-math">\partial B(0,1) \cap B(\zeta, r)</span> 中必有形如 <span class="tex-math">\mathrm{e}^{2\pi\mathrm{i}\frac{p}{q}}</span> 的点，矛盾。<br />
<span class="tex-math">\Rightarrow</span> 圆周上没有正则点。</p>
</dd>
</dl>
<p>注：此题答案不唯一，言之有理即可。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（原卷题面缺失，仅存参考解答）</p>
<p><strong>【解答】</strong> 用 <span class="tex-math">H</span> 表示上半平面。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>平移不妨设 <span class="tex-math">a = 0</span>，<span class="tex-math">B(0,1) \longrightarrow H \xrightarrow{\;z^3\;} \mathbb{C}\setminus \{0\}</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><span class="tex-math">B(0,1) \longrightarrow H \longrightarrow \{z : \operatorname{Im} z &gt; -1\} \xrightarrow{\;z^2\;} \mathbb{C}</span></p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p><span class="tex-math">D</span> 全纯等价于 <span class="tex-math">\mathbb{C}</span> <span class="tex-math">\checkmark</span><br />
否则 <span class="tex-math">D</span> 全纯等价于 <span class="tex-math">B(0,1)</span>，再由 (b) 即可知。</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p><span class="tex-math">D = \mathbb{C}</span> 时，由 Picard 小定理知错误。</p>
</dd>
</dl>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>设 <span class="tex-math">D \subseteq \mathbb{C}</span> 为域，<span class="tex-math">G \subseteq \mathbb{C}</span> 为单连通域且 <span class="tex-math">G \ne \mathbb{C}</span>，<span class="tex-math">\mathcal{F} = \{ f \in H(D) \mid f(D) \subseteq G \}</span>。说明：<span class="tex-math">\mathcal{F}</span> 为正规族。</p>
<p><strong>【解答】</strong> 由 Riemann 映射定理，<span class="tex-math">\exists \varphi \colon G \to \mathbb{C}</span> 双全纯，s.t. <span class="tex-math">\varphi(G) = B(0,1)</span>。<br />
<span class="tex-math">\forall f \in \mathcal{F}</span>，定义 <span class="tex-math">g = \varphi \circ f \colon D \to B(0,1)</span>，<span class="tex-math">\mathcal{G} = \{ g = \varphi \circ f \mid f \in \mathcal{F} \}</span>。<br />
<span class="tex-math">\Rightarrow \mathcal{G}</span> 在 <span class="tex-math">D</span> 上内闭一致有界，由 Montel 定理，<span class="tex-math">\mathcal{G}</span> 是正规族。<br />
<span class="tex-math">\forall \{f_n\} \subseteq \mathcal{F}</span>，对应的 <span class="tex-math">\{g_n\} \subseteq \mathcal{G}</span> 有子列 <span class="tex-math">\{g_{n_k}\}</span> 内闭一致收敛到 <span class="tex-math">g</span>。<br />
<span class="tex-math">\Rightarrow f_{n_k} = \varphi^{-1} \circ g_{n_k}</span> 内闭一致收敛到 <span class="tex-math">\varphi^{-1} \circ g</span>。<br />
由定义，<span class="tex-math">\mathcal{F}</span> 是正规族。</p>
</dd>
</dl>
<section id="footnotes" class="footnotes footnotes-end-of-document" role="doc-endnotes">
<hr />
<ol>
<li id="fn1"><p>原件此处笔误，由部分分式分解应为 <span class="tex-math">A = -C = -\frac{3}{4}</span>，下文代入展开式时已按正确符号计算。<a href="#fnref1" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn2"><p>原件此处漏写 <span class="tex-math">\,\mathrm{d}x</span> 与因子 <span class="tex-math">2\pi\mathrm{i}</span>，且第二个极点笔误作 <span class="tex-math">\mathrm{e}^{-\frac{\pi}{4}\mathrm{i}}</span>（按右图应为 <span class="tex-math">\mathrm{e}^{\frac{3}{4}\pi\mathrm{i}}</span>），完整式应为 <span class="tex-math">2\pi\mathrm{i}\bigl[\operatorname{Res}(f,\mathrm{e}^{\frac{\pi}{4}\mathrm{i}}) + \operatorname{Res}(f,\mathrm{e}^{\frac{3}{4}\pi\mathrm{i}})\bigr] = \sqrt{2}\,\pi</span>。<a href="#fnref2" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn3"><p>原件此处笔误作 <span class="tex-math">\sin^2(\pi z)</span>，应为 <span class="tex-math">\sin^2(\pi a)</span>。<a href="#fnref3" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn4"><p>原件此处笔误作 <span class="tex-math">\gamma_4</span>，对应左图外侧大半圆围道应为 <span class="tex-math">\gamma_3</span>。<a href="#fnref4" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
</ol>
</section>
</div>
