---
pageClass: material-page
title: "概率极限理论补充习题与解答（2016 年春）"
---

# 概率极限理论补充习题与解答（2016 年春）

<div class="exam-links">

[全部资料](/materials/) · [概率极限理论](/math/limit-theory-of-probability/) · [配套课程笔记](/materials/limit-theory) · [下载 PDF（144 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/notes/pdf/limit-exercises.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/notes/limit-exercises.tex)

</div>

> **习题解答**　按大数定律、中心极限定理和离散鞅论三节整理补充习题。 据 zhangjy9610.me 收录的 USTC 学习资料排印。有一处注明“欠证”，可先独立推导，再对照笔记。

## 第 1 节补充习题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>对任意 <span class="tex-math">\mathrm{r.v.}</span> 序列 <span class="tex-math">X_n</span>，证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\dfrac{S_n}{n} \xrightarrow{\mathbb{P}} 0 \Rightarrow \dfrac{X_n}{n} \xrightarrow{\mathbb{P}} 0</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">X_n \xrightarrow{\mathrm{a.s.}} 0 \Rightarrow \dfrac{S_n}{n} \xrightarrow{\mathrm{a.s.}} 0</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">X_n \xrightarrow{L^p} 0 \Rightarrow \dfrac{S_n}{n} \xrightarrow{L^p} 0</span>，<span class="tex-math">p \ge 1</span>；</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>举反例，独立 <span class="tex-math">X_n \xrightarrow{\mathbb{P}} 0 \not\Rightarrow \dfrac{S_n}{n} \xrightarrow{\mathbb{P}} 0</span>。</p>
</dd>
</dl>
<p><strong><strong>证明：</strong></strong> (2) 由 Stolz 定理可得。</p>
<p>(1) <span class="tex-math">\forall \varepsilon&gt; 0</span>，<span class="tex-math">\dfrac{X_n}{n} = \dfrac{S_n - S_{n-1}}{n}</span>， <span class="tex-math tex-display">\begin{align*}
\mathbb{P}\left(\left|\frac{X_n}{n}\right| &gt; \varepsilon\right)
&amp;= \mathbb{P}\left(\left|\frac{S_n - S_{n-1}}{n}\right| &gt; \varepsilon\right) \\
&amp;\le \mathbb{P}\left(\left|\frac{S_n}{n}\right| &gt; \frac{\varepsilon}{2}\right)
  + \mathbb{P}\left(\left|\frac{S_{n-1}}{n-1}\right| &gt; \frac{\varepsilon}{2}\cdot\frac{n}{n-1}\right)
  \to 0 \quad \text{as } n \to \infty.
\end{align*}</span></p>
<p>(3) <span class="tex-math tex-display">\mathbb{E}\left|\frac{S_n}{n}\right|^p
\le \frac{\sum_{i=1}^n \mathbb{E}|X_i|^p}{n}
\xlongequal{\text{Stolz}} \frac{\mathbb{E}|X_n|^p}{1} \to 0.</span></p>
<p>(4) 反例： <span class="tex-math tex-display">X_n = \begin{cases}
  2^n, &amp; \text{with Prob. } \dfrac{1}{n}, \\[6pt]
  0, &amp; \text{with Prob. } 1 - \dfrac{1}{n}.
\end{cases}</span> <span class="tex-math">n\mathbb{P}(|X_n| &gt; n) = 1 \not\to 0</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>若 <span class="tex-math">\mathbb{E}|X| &lt; \infty</span>，证明：<span class="tex-math">\forall \varepsilon&gt; 0</span>，<span class="tex-math">\displaystyle\sum_{n=1}^\infty 2^n \mathbb{P}(|X| \ge 2^n\varepsilon) &lt; \infty</span>。</p>
<p><strong><strong>证：</strong></strong> <span class="tex-math">\forall \varepsilon&gt; 0</span>， <span class="tex-math tex-display">\begin{align*}
\sum_{n=1}^\infty 2^n \mathbb{P}(|X| \ge 2^n \varepsilon)
&amp;= \sum_{n=1}^\infty 2^n \sum_{k=n}^\infty \mathbb{P}(2^k \varepsilon\le |X| &lt; 2^{k+1}\varepsilon) \\
&amp;= \sum_{n=1}^\infty 2^n \sum_{k=n}^\infty \mathbb{E} 1_{\{2^k\varepsilon\le |X| &lt; 2^{k+1}\varepsilon\}} \\
&amp;\le \sum_{n=1}^\infty 2^n \cdot \sum_{k=n}^\infty \mathbb{E}\left[\frac{|X|}{2^k\varepsilon} 1_{\{2^k\varepsilon\le |X| &lt; 2^{k+1}\varepsilon\}}\right] \\
&amp;= \sum_{n=1}^\infty \sum_{k=n}^\infty \mathbb{E}\left[\frac{|X|}{2^{k-n}\varepsilon} 1_{\{2^k\varepsilon\le |X| &lt; 2^{k+1}\varepsilon\}}\right] \\
&amp;= \sum_{k=1}^\infty \sum_{n=1}^k \mathbb{E}\left[\frac{|X|}{2^{k-n}\varepsilon} 1_{\{2^k\varepsilon\le |X| &lt; 2^{k+1}\varepsilon\}}\right] \\
&amp;\le \sum_{k=1}^\infty 2\mathbb{E}\left[\frac{|X|}{\varepsilon} 1_{\{2^k\varepsilon\le |X| &lt; 2^{k+1}\varepsilon\}}\right] \\
&amp;= 2\frac{\mathbb{E}|X|}{\varepsilon} &lt; \infty.
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">X, X'</span> <span class="tex-math">\mathrm{i.i.d.}</span>，证明：<span class="tex-math">\forall p &gt; 0</span>，<span class="tex-math">\mathbb{E}|X|^p &lt; \infty \Leftrightarrow \mathbb{E}|X - X'|^p &lt; \infty</span>。</p>
<p><strong><strong>证：</strong></strong> <span class="tex-math">\Rightarrow</span>： <span class="tex-math tex-display">\mathbb{E}|X - X'|^p \le 2^{p+1}\mathbb{E}|X|^p &lt; \infty.</span></p>
<p><span class="tex-math">\Leftarrow</span>：由对称化不等式，<span class="tex-math">\forall x &gt; 0</span>， <span class="tex-math tex-display">\mathbb{P}(|X - X'| &gt; x) \ge \frac{1}{2}\mathbb{P}(|X - mX| \ge x).</span> <span class="tex-math tex-display">\begin{align*}
\Rightarrow \int_0^\infty p x^{p-1} \mathbb{P}(|X - X'| \ge x)\,\mathrm{d}x
&amp;\ge \frac{1}{2}\int_0^\infty p x^{p-1} \mathbb{P}(|X - X'| \ge x)\,\mathrm{d}x \\
\Rightarrow \infty &gt; \mathbb{E}|X - X'|^p &amp;\ge \frac{1}{2}\mathbb{E}|X - mX|^p \\
\Rightarrow \frac{1}{2^p}\|X - mX\|_p &amp;\le \|X - X'\|_p &lt; \infty.
\end{align*}</span> <span class="tex-math">X - mX \in L^p \Rightarrow X \in L^p</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>举例说明：<span class="tex-math">X_n</span> <span class="tex-math">\mathrm{i.i.d.}</span>，<span class="tex-math">\dfrac{S_n}{n} \xrightarrow{\mathbb{P}} 0 \not\Rightarrow \dfrac{S_n}{n} \xrightarrow{\mathrm{a.s.}} 0</span>。</p>
<p><strong><strong>证明：</strong></strong> 设 <span class="tex-math">X_n</span> <span class="tex-math">\mathrm{i.i.d.}</span>， <span class="tex-math tex-display">\mathbb{P}(X_1 = \pm n) = \frac{c}{n^2 \log n}, \quad n \ge 3, \qquad
c = \frac{1}{2\sum_{n=3}^\infty \frac{1}{n^2\log n}}.</span> 先证 <span class="tex-math">X_n \xrightarrow{\mathbb{P}} 0</span>（应为 <span class="tex-math">\dfrac{S_n}{n} \xrightarrow{\mathbb{P}} 0</span>）： <span class="tex-math tex-display">\begin{align*}
n\mathbb{E}\bigl[X_1 1_{\{|X_1| &gt; n\}}\bigr]
&amp;= n\sum_{k &gt; n} \frac{ck}{k^2 \log k}
\lesssim n \cdot \frac{1}{n\log n} \to 0, \\
\frac{1}{n^2}\cdot n\mathbb{E}\bigl[X_1^2 1_{\{|X_1| \le n\}}\bigr]
&amp;= \frac{1}{n}\sum_{k=3}^n \frac{ck^2}{k^2 \log k}
\lesssim \frac{1}{\log n} \to 0.
\end{align*}</span> <span class="tex-math">\therefore</span> 由 Feller’s Thm <span class="tex-math">\Rightarrow \dfrac{S_n}{n} \xrightarrow{\mathbb{P}} 0</span>。</p>
<p>下证并不 <span class="tex-math">\mathrm{a.s.}</span> 趋于 <span class="tex-math">0</span>： <span class="tex-math tex-display">\mathbb{P}(|X_1| &gt; n) = O\left(\frac{1}{n\log n}\right)
\Rightarrow \sum_{n=1}^\infty \mathbb{P}(|X_n| &gt; n) = \infty.</span> 由第二 Borel–Cantelli 引理，<span class="tex-math">\mathbb{P}(|X_n| &gt; n \text{ i.o.}) = 1</span>。又 <span class="tex-math">|X_n| = |S_n - S_{n-1}|</span>， <span class="tex-math tex-display">\Rightarrow \mathbb{P}\left(|S_n| &gt; \frac{n}{2} \text{ i.o.}\right) = 1
\Rightarrow \frac{S_n}{n} \mathrel{\cancel{\xrightarrow{\mathrm{a.s.}}}} 0. </span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">\forall T &gt; 0, t &gt; 0</span>， <span class="tex-math tex-display">\lim_{n\to\infty} \mathrm{e}^{-nt}\sum_{k \le nT} \frac{(nt)^k}{k!}
  = \begin{cases}
    1, &amp; T &gt; t, \\
    0, &amp; T &lt; t.
  \end{cases}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">F</span> 是一非负 <span class="tex-math">\mathrm{r.v.}</span> 的 <span class="tex-math">\mathrm{d.f.}</span>，<span class="tex-math">\phi(\lambda) = \displaystyle\int_0^\infty \mathrm{e}^{-\lambda t}\,\mathrm{d}F(t)</span>，<span class="tex-math">\lambda &gt; 0</span>。证明：<span class="tex-math">\forall T &gt; 0</span>， <span class="tex-math tex-display">\sum_{k \le nT} \frac{(-n)^k}{k!}\phi^{(k)}(n) \to F(T).</span></p>
</dd>
</dl>
<p><strong><strong>证明：</strong></strong> (1) <span class="tex-math">X_n \sim \mathrm{Poi}(1)</span>，<span class="tex-math">\mathbb{E}X_n = 1</span>，<span class="tex-math">S_n = X_1 + \cdots + X_n \sim \mathrm{Poi}(n)</span>。由弱大数律 <span class="tex-math">\dfrac{S_n - n}{n} \xrightarrow{\mathbb{P}} 0 \Rightarrow \dfrac{S_n}{n} \xrightarrow{\mathbb{P}} 1</span>。</p>
<p><span class="tex-math">T &lt; t</span> 时，<span class="tex-math">\exists \varepsilon&gt; 0</span>，<span class="tex-math">\dfrac{T}{t} &lt; 1 - \varepsilon</span>， <span class="tex-math tex-display">\mathrm{e}^{-nt}\sum_{k \le nT} \frac{(nt)^k}{k!}
= \mathbb{P}(t S_n \le Tn)
\le \mathbb{P}\left(\frac{S_n}{n} \le 1 - \varepsilon\right) \to 0 \quad \text{as } n \to \infty.</span></p>
<p><span class="tex-math">T &gt; t</span> 时，<span class="tex-math">\exists \varepsilon&gt; 0</span>，<span class="tex-math">1 + \dfrac{\varepsilon}{2} &lt; \dfrac{T}{t} &lt; \varepsilon+ 1</span>， <span class="tex-math tex-display">\therefore \mathbb{P}\left(\frac{S_n}{n} \le 1 + \frac{\varepsilon}{2}\right)
&lt; \mathbb{P}\left(\frac{S_n}{n} \le \frac{T}{t}\right)
\le \mathbb{P}\left(\frac{S_n}{n} \le 1 + \varepsilon\right).</span> <span class="tex-math">n \to \infty</span>，有 <span class="tex-math">\mathbb{P}\left(\dfrac{S_n}{n} \le \dfrac{T}{t}\right) \to 1</span>。</p>
<p>(2) <span class="tex-math tex-display">\begin{align*}
T_n &amp;= \sum_{k \le nT} \frac{(-n)^k}{k!}\phi^{(k)}(n)
= \int_0^\infty \sum_{k \le nT} \mathrm{e}^{-nt}\frac{(nt)^k}{k!}\,\mathrm{d}F(t) \\
&amp;= \int_0^T \sum_{k \le nT} \mathrm{e}^{-nt}\frac{(nt)^k}{k!}\,\mathrm{d}F(t)
  + \int_T^\infty \sum_{k \le nT} \mathrm{e}^{-nt}\frac{(nt)^k}{k!}\,\mathrm{d}F(t), \\
T_n - F(T) &amp;= \int_0^T \left(\sum_{k \le nT} \mathrm{e}^{-nt}\frac{(nt)^k}{k!} - 1\right)\,\mathrm{d}F(t)
  + \int_T^\infty \sum_{k \le nT} \mathrm{e}^{-nt}\frac{(nt)^k}{k!}\,\mathrm{d}F(t) \\
&amp;\Rightarrow 1 - 1 + 0 = 0 \quad \text{as } n \to \infty.
\end{align*}</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><span class="tex-math">X, X_1, X_2, \dots</span> <span class="tex-math">\mathrm{i.i.d.}</span> 非负。若极限 <span class="tex-math tex-display">\lim_{s\to\infty} \frac{\mathbb{E}\bigl[X 1_{\{X \le s\}}\bigr]}{s\mathbb{P}(X &gt; s)} = \infty,</span> 证明：存在常数列 <span class="tex-math">\{a_n\}</span> <span class="tex-math">\mathrm{s.t.}</span> <span class="tex-math">\dfrac{S_n}{a_n} \xrightarrow{\mathbb{P}} 1</span>。</p>
<p><strong><strong>证明：</strong></strong> 令 <span class="tex-math">\mu(s) = \mathbb{E}\bigl[X 1_{\{X \le s\}}\bigr]</span>， <span class="tex-math tex-display">\nu(s) = \frac{\mu(s)}{s\mathbb{P}(X &gt; s)} \to \infty.</span> 则 <span class="tex-math">\dfrac{\mu(s)}{s} = \displaystyle\int_0^\infty \frac{x}{s}\,\mathrm{d}F(x) \xrightarrow{\mathrm{DCT}} 0</span>。</p>
<p><span class="tex-math">\therefore \forall n</span>，<span class="tex-math">\exists s_n</span>，<span class="tex-math">s_n \to \infty</span>，<span class="tex-math">\dfrac{\mu(s_n)}{s_n} = \dfrac{1}{n}</span>。于是 <span class="tex-math tex-display">\begin{align*}
n\mathbb{P}(|X_n| &gt; s_n)
&amp;= \frac{s_n(1 - F(s_n))}{\mu(s_n)}
= \frac{1}{\nu(s_n)} \to 0, \\
\frac{1}{s_n^2} n \mathbb{E}\bigl[X_n^2 1_{\{X_n \le s_n\}}\bigr]
&amp;= \frac{\int_0^{s_n} 2x \mathbb{P}(X &gt; x)\,\mathrm{d}x}{\int_0^{s_n} \mu(x)\,\mathrm{d}x} \to 0.
\end{align*}</span> <span class="tex-math">\therefore \dfrac{S_n}{s_n} \xrightarrow{\mathbb{P}} 1</span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p><span class="tex-math">\{X, X_n\}</span> <span class="tex-math">\mathrm{i.i.d.}</span>，<span class="tex-math">\forall x &gt; 0</span>，<span class="tex-math">\mathbb{P}(|X| &gt; x) &gt; 0</span>。证明：<span class="tex-math">\forall n \in \mathbb{N}</span>， <span class="tex-math tex-display">\lim_{x\to\infty} \frac{\mathbb{P}\bigl(\max_{1 \le k \le n}|X_k| &gt; x\bigr)}{n\mathbb{P}(|X| &gt; x)} = 1.</span></p>
<p><strong><strong>证：</strong></strong> <span class="tex-math tex-display">\begin{align*}
\mathbb{P}\left(\max_{1 \le k \le n}|X_k| &gt; x\right)
&amp;= 1 - \mathbb{P}(|X_1| \le x, \dots, |X_n| \le x) \\
&amp;= 1 - \mathbb{P}(|X| \le x)^n \\
&amp;= \mathbb{P}(|X| &gt; x)\bigl(1 + \mathbb{P}(|X| \le x) + \cdots + \mathbb{P}^{n-1}(|X| \le x)\bigr),
\end{align*}</span> <span class="tex-math">\Rightarrow \text{原式} \to \dfrac{n}{n} = 1</span>。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p><span class="tex-math">X_n \xrightarrow{\mathbb{P}} 0</span>。证明：<span class="tex-math">\liminf_{n\to\infty} |X_n| = 0</span> <span class="tex-math">\mathrm{a.s.}</span></p>
<p><strong><strong>证明：</strong></strong> <span class="tex-math">X_n \xrightarrow{\mathbb{P}} 0</span>，<span class="tex-math">\exists</span> 子列 <span class="tex-math">X_{n_k} \xrightarrow{\mathrm{a.s.}} 0</span>。不妨 <span class="tex-math">n_1 = 1</span>，则 <span class="tex-math">\forall n</span>，<span class="tex-math">\exists k</span>，<span class="tex-math">n_k \le n &lt; n_{k+1}</span>。 <span class="tex-math tex-display">0 \le \liminf_{n\to\infty} |X_n|
= \lim_{n\to\infty} \inf_{k \ge n} |X_k|
\le \lim_{n\to\infty} \inf_{j \ge n} |X_{n_j}|
= \liminf_{j\to\infty} |X_{n_j}|
= 0 \quad \mathrm{a.s.} </span></p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>考虑 <span class="tex-math">\mathbb{Z}^d</span> 上随机游走，<span class="tex-math">\{X_n\}</span> <span class="tex-math">\mathrm{i.i.d.}</span> 且服从 <span class="tex-math">\{(a_1, \dots, a_d) : a_i = \pm 1\}</span> 上均匀分布，<span class="tex-math">S_n = \sum_{i=1}^n X_i</span>。证明：<span class="tex-math">d \ge 3</span> 时，<span class="tex-math">\mathbb{P}(S_n = 0 \text{ i.o.}) = 0</span>。</p>
<p><strong><strong>证：</strong></strong> <span class="tex-math">S_n = 0 \Leftrightarrow</span> 每个分量为 <span class="tex-math">0 \Rightarrow n = 2m</span>，<span class="tex-math">m \in \mathbb{Z}_+</span>。 <span class="tex-math tex-display">\sum_{m=1}^\infty \mathbb{P}(S_{2m} = 0)
= \sum_{m=1}^\infty \left(\binom{2m}{m}\cdot 2 \cdot \frac{1}{2^{2m}}\right)^d
= \sum_{m=1}^\infty \left(\frac{(2m)!}{m!\,m!}\cdot\frac{1}{2^{2m-1}}\right)^d.</span> 由 Stirling 公式 <span class="tex-math">n! \sim \sqrt{2\pi n}\cdot\left(\dfrac{n}{\mathrm{e}}\right)^n</span>，<span class="tex-math">\therefore</span> 上式同敛散于 <span class="tex-math tex-display">\sum_{m=1}^\infty \left(\frac{\sqrt{4\pi m}\cdot\dfrac{(2m)^{2m}}{\mathrm{e}^{2m}}}{\dfrac{m^m}{\mathrm{e}^m}\cdot\dfrac{m^m}{\mathrm{e}^m}\cdot 2\pi m}\cdot\frac{1}{2^{2m-1}}\right)^d
\lesssim \sum_{m=1}^\infty \frac{1}{m^{d/2}} &lt; \infty \quad (d \ge 3).</span> <span class="tex-math">\therefore \displaystyle\sum_{m=1}^\infty \mathbb{P}(S_{2m} = 0) &lt; \infty \Rightarrow \mathbb{P}(S_{2m} = 0 \text{ i.o.}) = 0</span>。又 <span class="tex-math">\mathbb{P}(S_{2m-1} = 0) = 0</span>， <span class="tex-math tex-display">\therefore \mathbb{P}(S_n = 0 \text{ i.o.}) = 0. </span></p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p><span class="tex-math">X, X_1, \dots, X_n</span> <span class="tex-math">\mathrm{i.i.d.}</span> 非负。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明： <span class="tex-math tex-display">\limsup_{n\to\infty} \frac{X_n}{n}
  = \begin{cases}
    0 \ \mathrm{a.s.}, &amp; \mathbb{E}X &lt; \infty, \\
    \infty, &amp; \mathbb{E}X = \infty.
  \end{cases}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：当 <span class="tex-math">\mathbb{E}X &lt; \infty</span> 时，对任意 <span class="tex-math">0 &lt; c &lt; 1</span>，都有 <span class="tex-math">\displaystyle\sum_n \mathrm{e}^{X_n} c^n &lt; \infty</span> <span class="tex-math">\mathrm{a.s.}</span>；当 <span class="tex-math">\mathbb{E}X = \infty</span> 时，对任意 <span class="tex-math">0 &lt; c &lt; 1</span>，都有 <span class="tex-math">\displaystyle\sum_n \mathrm{e}^{X_n} c^n = \infty</span> <span class="tex-math">\mathrm{a.s.}</span></p>
</dd>
</dl>
<p><strong><strong>证：</strong></strong> (1) <span class="tex-math">\mathbb{E}X = \infty</span>，则 <span class="tex-math">\forall A &gt; 0</span>， <span class="tex-math tex-display">\begin{align*}
\mathbb{E}\left(\frac{X}{A}\right) = \infty
&amp;\Rightarrow \sum_{n=1}^\infty \mathbb{P}(X_n &gt; An) = \infty \\
&amp;\Rightarrow \mathbb{P}(X_n &gt; An \text{ i.o.}) = 1 \\
&amp;\Rightarrow \limsup_{n\to\infty} \frac{X_n}{n} = \infty.
\end{align*}</span> <span class="tex-math">\mathbb{E}X &lt; \infty</span>，则 <span class="tex-math">\forall A &gt; 0</span>， <span class="tex-math tex-display">\mathbb{E}\left[\frac{X}{A}\right] &lt; \infty
\Rightarrow \mathbb{P}(X_n &gt; An \text{ i.o.}) = 0
\Rightarrow \limsup_{n\to\infty} \frac{X_n}{n} = 0.</span></p>
<p>(2) <span class="tex-math">\mathrm{e}^{X_n} c^n = \left(c\,\mathrm{e}^{\frac{X_n}{n}}\right)^n</span>。</p>
<p>若 <span class="tex-math">\mathbb{E}X &lt; \infty</span>，则 <span class="tex-math">\limsup_{n\to\infty} \dfrac{X_n}{n} = 0 \le \liminf_{n\to\infty} \dfrac{X_n}{n} \Rightarrow \dfrac{X_n}{n} \to 0</span> <span class="tex-math">\mathrm{a.s.}</span> <span class="tex-math">\therefore \forall \varepsilon\in \left(0, \log\dfrac{c+1}{2c}\right)</span>，<span class="tex-math">\exists N</span> <span class="tex-math">\mathrm{s.t.}</span> <span class="tex-math">\forall n \ge N</span>，<span class="tex-math">\dfrac{X_n}{n} &lt; \varepsilon</span>， <span class="tex-math tex-display">\Rightarrow \sum_n \left(\mathrm{e}^{\frac{X_n}{n}} c\right)^n
\le \sum_{n=1}^N \left(\mathrm{e}^{\frac{X_n}{n}} c\right)^n + \sum_{n=N+1}^\infty \left(\mathrm{e}^{\frac{X_n}{n}} c\right)^n
\le M + \frac{2}{1 - c} &lt; \infty.</span></p>
<p><span class="tex-math">\mathbb{E}X = \infty</span> 时，<span class="tex-math">\limsup_{n\to\infty} \dfrac{X_n}{n} = \infty</span>。<span class="tex-math">\exists \Omega</span>，<span class="tex-math">\mathbb{P}(\Omega) = 1</span>，<span class="tex-math">\mathrm{s.t.}</span> <span class="tex-math">\forall \omega \in \Omega</span>，<span class="tex-math">\exists n_k(\omega)</span>，<span class="tex-math">\dfrac{X_{n_k}(\omega)}{n_k(\omega)} &gt; A</span>， <span class="tex-math tex-display">\Rightarrow \sum_{k=1}^\infty \mathrm{e}^{X_{n_k}(\omega)} c^{n_k}
\ge \sum_{k=1}^\infty (\mathrm{e}^A c)^{n_k} = \infty \quad \mathrm{a.s.} </span></p>
</dd>
<dt><span>11.</span></dt>
<dd>
<p><span class="tex-math">X_n</span> 独立 <span class="tex-math">\sim \mathrm{Poi}(\lambda_n)</span>。证明：若 <span class="tex-math">\sum \lambda_n = \infty</span>，则 <span class="tex-math">\dfrac{S_n}{\mathbb{E}S_n} \to 1</span> <span class="tex-math">\mathrm{a.s.}</span></p>
<p><strong><strong>证：</strong></strong> 不妨设 <span class="tex-math">\lambda_n &lt; 1</span>。由 Chebyshev 不等式， <span class="tex-math tex-display">\mathbb{P}(|S_n - \mathbb{E}S_n| &gt; \delta \mathbb{E}S_n)
\le \frac{\operatorname{Var}(S_n - \mathbb{E}S_n)}{\delta^2 \mathbb{E}^2 S_n}
\le \frac{1}{\delta^2 \mathbb{E}S_n} \to 0 \quad \text{as } n \to \infty.</span> <span class="tex-math">\therefore \dfrac{S_n}{\mathbb{E}S_n} \xrightarrow{\mathbb{P}} 1</span>。</p>
<p>取子列 <span class="tex-math">n_k = \inf\{n : \mathbb{E}S_n \ge k^2\}</span>，因 <span class="tex-math">\mathbb{E}X_m \le 1</span>，有 <span class="tex-math">k^2 \le \mathbb{E}T_k \le k^2 + 1</span>（其中 <span class="tex-math">T_k = S_{n_k}</span>）。 <span class="tex-math tex-display">\therefore \mathbb{P}(|T_k - \mathbb{E}T_k| &gt; \delta \mathbb{E}T_k) \le \frac{1}{\delta^2 k^2},</span> 求和 <span class="tex-math">&lt; \infty</span>，由第一 Borel–Cantelli 引理，<span class="tex-math">\dfrac{T_k}{\mathbb{E}T_k} \xrightarrow{\mathrm{a.s.}} 1</span>。</p>
<p>当 <span class="tex-math">n_k \le n &lt; n_{k+1}</span> 时， <span class="tex-math tex-display">\frac{\mathbb{E}T_k}{\mathbb{E}T_{k+1}} \cdot \frac{T_k}{\mathbb{E}T_k}
= \frac{T_k}{\mathbb{E}T_{k+1}}
\le \frac{S_n}{\mathbb{E}S_n}
\le \frac{T_{k+1}}{\mathbb{E}T_k}
= \frac{T_{k+1}}{\mathbb{E}T_{k+1}} \cdot \frac{\mathbb{E}T_{k+1}}{\mathbb{E}T_k}.</span> 令 <span class="tex-math">k \to \infty</span>，即得 <span class="tex-math">\dfrac{S_n}{\mathbb{E}S_n} \to 1</span> <span class="tex-math">\mathrm{a.s.}</span></p>
</dd>
<dt><span>12.</span></dt>
<dd>
<p><span class="tex-math">f, g : \mathbb{R}\to \mathbb{R}</span> 单调增，则 <span class="tex-math">\forall \mathrm{r.v.}</span> <span class="tex-math">X</span>， <span class="tex-math tex-display">\mathbb{E}f(X)g(X) \ge \mathbb{E}f(X)\mathbb{E}g(X)
\;\Longleftrightarrow\;
\operatorname{Cov}(f, g) \ge 0.</span></p>
<p><strong><strong>证：</strong></strong> 由 <span class="tex-math">f \nearrow</span>（及 <span class="tex-math">g \nearrow</span>），<span class="tex-math">\therefore (f(X) - f(X'))(g(X) - g(X')) \ge 0</span>。取期望即有（在乘积空间上） <span class="tex-math tex-display">2\operatorname{Cov}(f(X), g(X)) \ge 0. </span></p>
</dd>
<dt><span>13.</span></dt>
<dd>
<p>独立抛同一枚硬币，正面出现的概率为 <span class="tex-math">p</span>。 <span class="tex-math tex-display">A_k = \{\text{第 } 2^k \to 2^{k+1} \text{ 次中间存在连续 } k \text{ 次正面}\},</span> 证明： <span class="tex-math tex-display">\mathbb{P}(A_k \text{ i.o.}) = \begin{cases}
  0, &amp; p &lt; \dfrac{1}{2}, \\[6pt]
  1, &amp; p &gt; \dfrac{1}{2}.
\end{cases}</span></p>
<p><strong><strong>证：</strong></strong> <span class="tex-math">(1^\circ)</span> <span class="tex-math">p &lt; \dfrac{1}{2}</span>：令 <span class="tex-math">E_i = \{\text{从 } 2^k + i - 1 \text{ 次开始连续 } k \text{ 次正面}\}</span>，则 <span class="tex-math">A_k = \bigcup_{i=1}^{2^k - k} E_i</span>。 <span class="tex-math tex-display">\mathbb{P}(A_k) \le \sum_{i=1}^{2^k - k} \mathbb{P}(E_i) = p^k(2^k - k), \qquad
\sum_{k=1}^\infty (2^k - k) p^k \le \sum_k (2p)^k &lt; \infty.</span></p>
<p><span class="tex-math">(2^\circ)</span> <span class="tex-math">p &gt; \dfrac{1}{2}</span>：令 <span class="tex-math">l = \left[\dfrac{2^{k+1} - k}{k}\right]</span>， <span class="tex-math tex-display">\begin{align*}
\mathbb{P}(A_k)
&amp;= \mathbb{P}\bigl(\underbrace{E_1 \cup E_{k+1} \cup \cdots \cup E_{lk+1}}_{\text{这些独立}}\bigr) \\
&amp;= 1 - \mathbb{P}(E_1^c \cap \cdots \cap E_{lk+1}^c) \\
&amp;= 1 - \mathbb{P}(E_1^c)^{l+1}
= 1 - (1 - p^k)^{l+1}
\ge 1 - \left(1 - \left(\frac{1}{2}\right)^k\right)^{l+1} \\
&amp;\ge 1 - \exp\left(-\frac{1}{k}\right) \sim \frac{1}{k}.
\end{align*}</span> 求和 <span class="tex-math">= \infty</span>。</p>
</dd>
<dt><span>14.</span></dt>
<dd>
<p>考虑 <span class="tex-math">\mathbb{Z}^2</span>，每条边以概率 <span class="tex-math">p</span> 开，<span class="tex-math">1 - p</span> 关，独立。把关的边去掉，证：存在一个通往 <span class="tex-math">\infty</span> 的通路的概率为 <span class="tex-math">0</span> or <span class="tex-math">1</span>。</p>
<p><strong><strong>证：</strong></strong> 因为这是尾事件。</p>
</dd>
<dt><span>15.</span></dt>
<dd>
<p><span class="tex-math">\{X_n\}</span> <span class="tex-math">\mathrm{i.i.d.}</span>，分布函数 <span class="tex-math">F(x)</span> 连续，<span class="tex-math">Y_n = F^{\frac{1}{n}}(X_n)</span>。证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">Y_n \to 1</span> <span class="tex-math">\mathrm{a.s.}</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=1}^\infty (1 - Y_n)</span> <span class="tex-math">\mathrm{a.s.}</span> 发散。</p>
</dd>
</dl>
<p><strong><strong>证明：</strong></strong> (1) <span class="tex-math">Y_n = \mathbb{P}^{\frac{1}{n}}(X \le X_n)</span>，<span class="tex-math">0 \le Y_n \le 1</span>。<span class="tex-math">\forall \varepsilon&gt; 0</span>， <span class="tex-math tex-display">\begin{align*}
\mathbb{P}(|Y_n - 1| \ge \varepsilon)
&amp;= \mathbb{P}(Y_n \le 1 - \varepsilon)
= \mathbb{P}\bigl(F(X_n) \le (1 - \varepsilon)^n\bigr) \\
&amp;= \mathbb{P}\bigl(X_n \le F^{-1}((1 - \varepsilon)^n)\bigr)
= (1 - \varepsilon)^n.
\end{align*}</span> <span class="tex-math">\therefore \displaystyle\sum_{n=1}^\infty \mathbb{P}(|Y_n - 1| \ge \varepsilon) = \sum_{n=1}^\infty (1 - \varepsilon)^n &lt; \infty</span>。<span class="tex-math">\therefore</span> 由第一 Borel–Cantelli 引理， <span class="tex-math tex-display">\mathbb{P}(|1 - Y_n| \ge \varepsilon\text{ i.o.}) = 0, \quad \forall \varepsilon&gt; 0
\quad \therefore Y_n \xrightarrow{\mathrm{a.s.}} 1.</span></p>
<p>(2) <span class="tex-math">1 - Y_n = 1 - \mathbb{E}Y_n + \mathbb{E}Y_n - Y_n</span>。 <span class="tex-math tex-display">\mathbb{E}Y_n = \mathbb{E}\bigl[F^{\frac{1}{n}}(X_n)\bigr]
= \int F^{\frac{1}{n}}(x_n)\,\mathrm{d}F(x_n) = \frac{n}{n + 1},</span> <span class="tex-math">\therefore \displaystyle\sum_{n=1}^\infty (1 - \mathbb{E}Y_n) \ge \sum_{n=2}^\infty \frac{1}{n} = \infty</span>。</p>
<p>对 <span class="tex-math">\mathbb{E}Y_n - Y_n</span>，<span class="tex-math">\mathbb{E}[\mathbb{E}Y_n - Y_n] = 0</span>。又 <span class="tex-math tex-display">\mathbb{E}Y_n^2 = \int_{-\infty}^\infty F^{\frac{2}{n}}(x_n)\,\mathrm{d}F(x_n)
= \left.\frac{n}{n + 2} F^{\frac{2}{n}+1}(x)\right|_{-\infty}^{+\infty} = \frac{n}{n + 2},</span> <span class="tex-math tex-display">\therefore \operatorname{Var}(\mathbb{E}Y_n - Y_n)
= \mathbb{E}Y_n^2 - \mathbb{E}^2 Y_n
= \frac{n}{n + 2} - \frac{n^2}{(n + 1)^2}
= \frac{n}{(n + 2)(n + 1)^2} &lt; \frac{1}{n^2}.</span> 求和 <span class="tex-math">&lt; \infty</span>，由一级数定理，<span class="tex-math">\displaystyle\sum_{n=1}^\infty (\mathbb{E}Y_n - Y_n)</span> 收敛。<span class="tex-math">\therefore</span> 原级数发散。</p>
</dd>
<dt><span>16.</span></dt>
<dd>
<p>设 <span class="tex-math">\{X_n\}</span> 独立，证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">\displaystyle\sum_{n=1}^\infty X_n^2 &lt; \infty</span> <span class="tex-math">\mathrm{a.s.}</span>，则 <span class="tex-math">\displaystyle\sum_{n=1}^\infty X_n</span> 收敛 <span class="tex-math">\mathrm{a.s.}</span> <span class="tex-math">\Leftrightarrow</span> <span class="tex-math">\displaystyle\sum_{n=1}^\infty \mathbb{E}\bigl[X_n 1_{\{|X_n| \le 1\}}\bigr]</span> 收敛；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">\displaystyle\sum_{n=1}^\infty X_n</span> <span class="tex-math">\mathrm{a.s.}</span> 收敛，则 <span class="tex-math">\displaystyle\sum_{n=1}^\infty X_n^2 &lt; \infty</span> <span class="tex-math">\mathrm{a.s.}</span> <span class="tex-math">\Leftrightarrow</span> <span class="tex-math">\displaystyle\sum_{n=1}^\infty \bigl(\mathbb{E}\bigl[X_n 1_{\{|X_n| \le 1\}}\bigr]\bigr)^2 &lt; \infty</span>。</p>
</dd>
</dl>
<p><strong><strong>证：</strong></strong> (1) <span class="tex-math">\Rightarrow</span>：若 <span class="tex-math">\sum_{n=1}^\infty X_n^2 &lt; \infty</span> <span class="tex-math">\mathrm{a.s.}</span>，<span class="tex-math">\sum_{n=1}^\infty X_n</span> <span class="tex-math">\mathrm{a.s.}</span> 收敛，则由三级数定理，<span class="tex-math">\sum_{n=1}^\infty \mathbb{E}\bigl[X_n 1_{\{|X_n| \le 1\}}\bigr]</span> 收敛。</p>
<p><span class="tex-math">\Leftarrow</span>：<span class="tex-math">\sum_{n=1}^\infty \mathbb{E}\bigl[X_n 1_{\{|X_n| \le 1\}}\bigr]</span> 收敛，<span class="tex-math">\sum_{n=1}^\infty X_n^2 &lt; \infty</span> <span class="tex-math">\mathrm{a.s.}</span>。由三级数定理， <span class="tex-math tex-display">\sum_{n=1}^\infty \mathbb{P}(|X_n|^2 &gt; 1) &lt; \infty.</span> 而 <span class="tex-math">|X_n|^2 &gt; 1 \Leftrightarrow |X_n| &gt; 1</span>，<span class="tex-math">\therefore \sum_{n=1}^\infty \mathbb{P}(|X_n| &gt; 1) &lt; \infty</span>。再者， <span class="tex-math tex-display">\begin{align*}
&amp;\sum_{n=1}^\infty \mathbb{E}\bigl[|X_n|^2 1_{\{|X_n|^2 \le 1\}}\bigr] \text{ 收敛} \\
\Longrightarrow\;&amp; \sum_{n=1}^\infty \mathbb{E}\bigl[|X_n|^2 1_{\{|X_n| \le 1\}}\bigr] \text{ 收敛} \\
\Longrightarrow\;&amp; \sum_{n=1}^\infty \operatorname{Var}\bigl(X_n 1_{\{|X_n| \le 1\}}\bigr) \text{ 收敛}.
\end{align*}</span> 由三级数定理即有结论。</p>
<p>(2) <span class="tex-math">\Leftarrow</span>：<span class="tex-math">\sum_{n=1}^\infty X_n</span> <span class="tex-math">\mathrm{a.s.}</span> 收敛，由三级数定理：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=1}^\infty \mathbb{P}(|X_n| &gt; 1) &lt; \infty</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=1}^\infty \mathbb{E}\bigl[X_n 1_{\{|X_n| \le 1\}}\bigr]</span> 收敛；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=1}^\infty \operatorname{Var}\bigl(X_n 1_{\{|X_n| \le 1\}}\bigr) &lt; \infty</span>。</p>
</dd>
</dl>
<p>因 <span class="tex-math">\forall \omega \in \Omega</span>，<span class="tex-math">|X_n(\omega)| &gt; 1 \Leftrightarrow |X_n(\omega)|^2 &gt; 1</span>，<span class="tex-math">\therefore \sum_{n=1}^\infty \mathbb{P}(|X_n|^2 &gt; 1) &lt; \infty</span>。又 <span class="tex-math tex-display">\mathbb{E}\bigl[X_n^2 1_{\{|X_n| \le 1\}}\bigr]
= \mathbb{E}\bigl[\bigl(X_n 1_{\{|X_n| \le 1\}}\bigr)^2\bigr]
= \operatorname{Var}\bigl(X_n 1_{\{|X_n| \le 1\}}\bigr) + \bigl(\mathbb{E}\bigl[X_n 1_{\{|X_n| \le 1\}}\bigr]\bigr)^2,</span> 求和 <span class="tex-math">&lt; \infty</span>。又 <span class="tex-math tex-display">\operatorname{Var}\bigl(X_n^2 1_{\{|X_n|^2 \le 1\}}\bigr)
\le \mathbb{E}\bigl[X_n^4 1_{\{|X_n| \le 1\}}\bigr]
\le \mathbb{E}\bigl[X_n^2 1_{\{|X_n| \le 1\}}\bigr],</span> 求和 <span class="tex-math">&lt; \infty</span>。由 Kolmogorov 三级数定理知，结论成立。</p>
<p><span class="tex-math">\Rightarrow</span>：<span class="tex-math">\displaystyle\sum_{n=1}^\infty \mathbb{E}\bigl[X_n^2 1_{\{|X_n| \le 1\}}\bigr] &lt; \infty \Rightarrow \sum \mathbb{E}^2\bigl[X_n 1_{\{|X_n| \le 1\}}\bigr] = \sum \mathbb{E}\bigl[X_n^2 1_{\{|X_n| \le 1\}}\bigr] - \sum \operatorname{Var} &lt; \infty</span>。</p>
</dd>
<dt><span>17.</span></dt>
<dd>
<p><span class="tex-math">\{X_n;\, n \ge 1\}</span> 同分布，对某个 <span class="tex-math">p &gt; 0</span>，<span class="tex-math">\mathbb{E}|X_1|^p &lt; \infty</span>，<span class="tex-math">\{a_n\} \subset \mathbb{Z}_+</span>，证：<span class="tex-math">\dfrac{X_{a_n}}{n^{1/p}} \xrightarrow{\mathrm{a.s.}} 0</span>。</p>
<p><strong><strong>证明：</strong></strong> <span class="tex-math">\forall \varepsilon&gt; 0</span>，有 <span class="tex-math tex-display">\mathbb{P}\left(\left|\frac{X_{a_n}}{n^{1/p}}\right| \ge \varepsilon\right)
= \mathbb{P}\bigl(|X_1| \ge \varepsilon n^{1/p}\bigr)
= \mathbb{P}\bigl(|X|^p \ge \varepsilon^p n\bigr).</span> 求和，上式 <span class="tex-math">&lt; \infty</span>，因 <span class="tex-math">\mathbb{E}|X|^p &lt; \infty</span>。再由第一 B–C 引理即得。</p>
</dd>
<dt><span>18.</span></dt>
<dd>
<p><span class="tex-math">\{X, X_n;\, n \in \mathbb{Z}_+\}</span> <span class="tex-math">\mathrm{i.i.d.}</span>，<span class="tex-math">\mathbb{P}(X = \pm 1) = \dfrac{1}{2}</span>，<span class="tex-math">U_n = \displaystyle\sum_{k=1}^n \frac{X_k}{2^k}</span>，<span class="tex-math">n \ge 1</span>。证明：<span class="tex-math">U_n \to U</span> <span class="tex-math">\mathrm{a.s.}</span>，其中 <span class="tex-math">U \sim U[-1, 1]</span>。</p>
<p><strong><strong>证明：</strong></strong> <span class="tex-math">U_n</span> 绝对收敛，<span class="tex-math">\forall \omega \in \Omega</span>，<span class="tex-math">U_n \xrightarrow{\mathrm{a.s.}} U</span>。下证 <span class="tex-math">U \sim U[-1, 1]</span>： <span class="tex-math tex-display">\begin{align*}
\varphi_U(t) &amp;= \mathbb{E}[\mathrm{e}^{\mathrm{i}t U}]
\xlongequal{\mathrm{DCT}} \lim_{n\to\infty} \mathbb{E}[\mathrm{e}^{\mathrm{i}t U_n}]
= \lim_{n\to\infty} \mathbb{E}\left[\mathrm{e}^{\mathrm{i}\sum_{k=1}^n \frac{X_k}{2^k} t}\right] \\
&amp;= \lim_{n\to\infty} \prod_{k=1}^n \mathbb{E}\left[\mathrm{e}^{\mathrm{i}\frac{X_k}{2^k} t}\right]
= \lim_{n\to\infty} \prod_{k=1}^n \frac{\mathrm{e}^{\mathrm{i}\frac{t}{2^k}} + \mathrm{e}^{-\mathrm{i}\frac{t}{2^k}}}{2} \\
&amp;= \lim_{n\to\infty} \prod_{k=1}^n \cos\frac{t}{2^k}
= \frac{\sin t}{t}.
\end{align*}</span></p>
</dd>
<dt><span>19.</span></dt>
<dd>
<p><span class="tex-math">\{X, X_n;\, n \ge 1\}</span> <span class="tex-math">\mathrm{i.i.d.}</span>。证明： <span class="tex-math tex-display">\frac{\log n}{n}\sum_{k=1}^n \frac{X_k}{\log k} \xrightarrow{\mathrm{a.s.}} 0
\;\Longleftrightarrow\;
\mathbb{E}|X| &lt; \infty, \ \mathbb{E}X = 0.</span></p>
<p><strong><strong>证明：</strong></strong> <span class="tex-math">\Leftarrow</span>：令 <span class="tex-math">Y_k = \dfrac{X_k}{\log k}</span>，<span class="tex-math">a_n = \dfrac{n}{\log n}</span>，需证：</p>
<dl class="exam-list">
<dt><span>①</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=1}^\infty \mathbb{P}(|Y_n| &gt; a_n) &lt; \infty</span>；</p>
</dd>
<dt><span>②</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=1}^\infty \mathbb{E}\left[\frac{Y_n}{a_n} 1_{\{|Y_n| \le a_n\}}\right]</span> 收敛；</p>
</dd>
<dt><span>③</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=1}^\infty \operatorname{Var}\left[\frac{Y_n}{a_n} 1_{\{|Y_n| \le a_n\}}\right] &lt; \infty</span>。</p>
</dd>
</dl>
<p>（接）①： <span class="tex-math tex-display">\mathbb{P}(|Y_n| &gt; a_n)
= \mathbb{P}\left(\left|\frac{X_n}{\log n}\right| &gt; \frac{n}{\log n}\right)
= \mathbb{P}(|X_n| &gt; n),</span> <span class="tex-math tex-display">\sum_{n=1}^\infty \mathbb{P}(|Y_n| &gt; a_n)
= \sum_{n=1}^\infty \mathbb{P}(|X_n| &gt; n)
\le \mathbb{E}|X| &lt; \infty.</span></p>
<p>③： <span class="tex-math tex-display">\operatorname{Var}\left[\frac{Y_n}{a_n} 1_{\{|Y_n| \le a_n\}}\right]
\le \mathbb{E}\left(\frac{Y_n^2}{a_n^2} 1_{\{|Y_n| \le a_n\}}\right)
= \mathbb{E}\left[\frac{X_n^2}{n^2} 1_{\{|X_n| \le n\}}\right]
= \mathbb{E}\left[\frac{X^2}{n^2} 1_{\{|X| \le n\}}\right],</span> <span class="tex-math">\therefore</span> 求和 <span class="tex-math">= \mathbb{E}\left[\displaystyle\sum_{n \ge |X|}^\infty \frac{X^2}{n^2}\right] \lesssim \mathbb{E}|X| &lt; \infty</span>。</p>
<p>余下不用 ②，即 <span class="tex-math">\mathbb{E}\left[\dfrac{Y_n}{a_n} 1_{\{|Y_n| \le a_n\}}\right]</span> 收敛。令 <span class="tex-math">Z_n = Y_n 1_{\{|Y_n| \le a_n\}}</span>，由 ③ 有 <span class="tex-math">\displaystyle\sum_{n=1}^\infty \operatorname{Var}\left(\frac{Z_n}{a_n}\right) &lt; \infty</span>（原稿记作 <span class="tex-math">\sum_{n=1}^\infty \operatorname{Var} Z_n^2 &lt; \infty</span>），又因 <span class="tex-math">\mathbb{E}[Z_n - \mathbb{E}Z_n] = 0</span>，<span class="tex-math">\therefore</span> 由一级数定理，<span class="tex-math">\displaystyle\sum_n \frac{Z_n - \mathbb{E}Z_n}{a_n}</span> <span class="tex-math">\mathrm{a.s.}</span> 收敛（原稿分母记作 <span class="tex-math">n</span>）。由 Kronecker 引理， <span class="tex-math tex-display">\sum_{k=1}^n \frac{Z_k - \mathbb{E}Z_k}{a_n} \xrightarrow{\mathrm{a.s.}} 0,
\qquad
\Rightarrow \sum_{k=1}^n \frac{\mathbb{E}Z_k}{a_n} \to 0 \quad \mathrm{a.s.}</span> 而 <span class="tex-math">\displaystyle\sum_{n=1}^\infty \mathbb{P}(Y_n \ne Z_n) = \sum_{n=1}^\infty \mathbb{P}(|Y_n| &gt; a_n) \overset{\text{\textcircled{\tiny 1}}}{&lt;} \infty</span>，<span class="tex-math">\therefore \dfrac{\sum_{k=1}^n Y_k}{a_n} \xrightarrow{\mathrm{a.s.}} 0</span>。</p>
<p><span class="tex-math">\Rightarrow</span>：若 <span class="tex-math">\dfrac{\log n}{n}\displaystyle\sum_{k=1}^n \frac{X_k}{\log k} \to 0</span> <span class="tex-math">\mathrm{a.s.}</span>（记 <span class="tex-math">Y_k = \dfrac{X_k}{\log k}</span>）， <span class="tex-math tex-display">\begin{align*}
&amp;\Rightarrow \mathbb{P}\left(\left|\frac{Y_n}{n/\log n}\right| &gt; \varepsilon\text{ i.o.}\right) = 0, \quad \forall \varepsilon&gt; 0 \\
&amp;\therefore \sum_{n=1}^\infty \mathbb{P}\left(\left|\frac{Y_n}{n/\log n}\right| &gt; \varepsilon\right) &lt; \infty
\;\Longleftrightarrow\; \infty &gt; \mathbb{E}|Y_n \log n| = \mathbb{E}|X_n|.
\end{align*}</span> 欲证 <span class="tex-math">\mathbb{E}X = 0</span>，由 <span class="tex-math">\Leftarrow</span>，因 <span class="tex-math">\mathbb{E}[X_k - \mathbb{E}X_k] = 0</span>，<span class="tex-math">\mathbb{E}|X_k - \mathbb{E}X_k| &lt; \infty</span>， <span class="tex-math tex-display">\Rightarrow \frac{\log n}{n}\sum_{k=1}^n \frac{X_k - \mathbb{E}X_k}{\log k} \xrightarrow{\mathrm{a.s.}} 0
\;\therefore\; \frac{\log n}{n}\sum_{k=1}^n \frac{X_k}{\log k} \overset{\mathrm{a.s.}}{\sim} \frac{\log n}{n}\sum_{k=1}^n \frac{\mathbb{E}X_k}{\log k}.</span> 若 <span class="tex-math">\mathbb{E}X \ne 0</span>，则 <span class="tex-math">\mathrm{RHS} \not\to 0</span>，矛盾！</p>
</dd>
<dt><span>20.</span></dt>
<dd>
<p><span class="tex-math">\{X, X_n;\, n \in \mathbb{N}\}</span> <span class="tex-math">\mathrm{i.i.d.}</span>，<span class="tex-math">\mathbb{E}X = 0</span>，<span class="tex-math">\mathbb{E}\bigl[|X|\log^r|X|\bigr] &lt; \infty</span>，其中 <span class="tex-math">\log t = \ln\{t \vee \mathrm{e}\}</span>。证明： <span class="tex-math tex-display">\frac{\log^r n}{n}\sum_{k=1}^n X_k \xrightarrow{\mathrm{a.s.}} 0.</span></p>
<p><strong><strong>证：</strong></strong> 令 <span class="tex-math">\varphi(x) = |x|\log^r|x|</span>，<span class="tex-math">\varphi(x)</span> 为 <span class="tex-math">\mathbb{R}</span> 上偶函数，非负，且关于 <span class="tex-math">|x|</span> 递增。设 <span class="tex-math">Y_n = X_n 1_{\{|X_n| \le a_n\}}</span>，<span class="tex-math">a_n = \dfrac{n}{\log^r n}</span>。 <span class="tex-math tex-display">\begin{align*}
\sum_{n=1}^\infty \mathbb{P}(Y_n \ne X_n)
&amp;= \sum_{n=1}^\infty \mathbb{P}(|X_n| &gt; a_n)
= \sum_{n=1}^\infty \mathbb{P}\left(|X_n| &gt; \frac{n}{\log^r n}\right) \\
&amp;= \sum_{n=1}^\infty \mathbb{P}\left(\varphi(|X_n|) &gt; \varphi\left(\frac{n}{\log^r n}\right)\right) \\
&amp;= \sum_{n=1}^\infty \mathbb{P}\Biggl(|X|\log^r|X| &gt; \underbrace{n - n\frac{\log^r\log^r n}{\log^r n}}_{n - o(n)}\Biggr) \\
&amp;\lesssim \sum_{n=1}^\infty \mathbb{P}\left(|X|\log^r|X| &gt; \frac{n}{2}\right) \\
&amp;\le 2\mathbb{E}|X|\log^r|X| &lt; \infty.
\end{align*}</span> <span class="tex-math">\therefore</span> 只需证 <span class="tex-math">\dfrac{1}{a_n}\displaystyle\sum_{k=1}^n Y_k \xrightarrow{\mathrm{a.s.}} 0</span>。由 Kronecker 引理，只需证 <span class="tex-math">\displaystyle\sum_{n=1}^\infty \frac{Y_n}{a_n}</span> 收敛（原稿记作 <span class="tex-math">&lt; \infty</span>）。为此证：</p>
<p>① <span class="tex-math">\displaystyle\sum_{n=1}^\infty \mathbb{P}(|Y_n| &gt; a_n) = 0</span>；</p>
<p>② <span class="tex-math">\displaystyle\sum_{n=1}^\infty \operatorname{Var}\left(\frac{Y_n}{a_n}\right) \le \sum_{n=1}^\infty \mathbb{E}\frac{Y_n^2}{a_n^2} \xlongequal{|Y_n| \le a_n} \sum_{n=1}^\infty \mathbb{E}\frac{Y_n}{a_n} &lt; \infty</span>（原稿此处注：欠证）；</p>
<p>③ <span class="tex-math tex-display">\begin{align*}
\sum_{n=1}^\infty \left|\mathbb{E}\left[\frac{Y_n}{a_n}\right]\right|
&amp;= \sum_{n=1}^\infty \left|\frac{1}{a_n}\mathbb{E}\bigl[X 1_{\{|X| \le a_n\}}\bigr]\right|
\xlongequal{\mathbb{E}X = 0} \sum_{n=1}^\infty \left|\frac{1}{a_n}\mathbb{E}\bigl[X 1_{\{|X| &gt; a_n\}}\bigr]\right| \\
&amp;\le \sum_{n=1}^\infty \frac{1}{a_n}\mathbb{E}\bigl[|X| 1_{\{|X| &gt; a_n\}}\bigr]
\le \mathbb{E}\left[\sum_{n &lt; \varphi(|X|)} \frac{|X|}{a_n}\right] \\
&amp;\lesssim \mathbb{E}\frac{|X|}{|X|\log^r|X|}
= \mathbb{E}\bigl[|X|\log^r(|X|\log^r|X|)\bigr] \\
&amp;\lesssim \mathbb{E}\bigl[\log(|X|\log^r|X|)\bigr] &lt; \infty.
\end{align*}</span> 由三级数定理即得。</p>
</dd>
</dl>
</div>

## 第 2 节补充习题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>证明 Lindeberg–Feller 定理。<span class="tex-math">\mathrm{t.f.a.e.}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{k=1}^{k_n} X_{n,k} \xrightarrow{d} N(0, 1)</span>，且 <span class="tex-math">\displaystyle\max_{1 \le k \le k_n} \mathbb{E}[X_{n,k}^2] \to 0</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\forall \varepsilon&gt; 0</span>，<span class="tex-math">\displaystyle\sum_{k=1}^{k_n} \mathbb{E}\bigl[X_{n,k}^2 1_{\{|X_{n,k}| \ge \varepsilon\}}\bigr] \to 0</span>。</p>
</dd>
</dl>
<p><strong>注：引用引理：</strong> <span class="tex-math">\{X_{n,k}\}</span> 为独立阵列，<span class="tex-math">Z \sim N(b, c)</span>，且 <span class="tex-math">\sup_k \mathbb{P}(|X_{n,k}| &gt; \varepsilon) \to 0</span>，<span class="tex-math">\forall \varepsilon&gt; 0</span>，则 <span class="tex-math">\displaystyle\sum_{k=1}^{k_n} X_{n,k} \xrightarrow{d} Z</span> 当且仅当（<span class="tex-math">\Leftrightarrow</span>）：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{k=1}^{k_n} \mathbb{P}(|X_{n,k}| &gt; \varepsilon) \to 0</span>，<span class="tex-math">\forall \varepsilon&gt; 0</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{k=1}^{k_n} \mathbb{E}\bigl[X_{n,k} 1_{\{|X_{n,k}| \le 1\}}\bigr] \to b</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{k=1}^{k_n} \operatorname{Var}\bigl[X_{n,k} 1_{\{|X_{n,k}| \le 1\}}\bigr] \to c</span>。 <span class="tex-math">\square</span></p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">X, X_1, \dots, X_n</span> <span class="tex-math">\mathrm{i.i.d.}</span>，<span class="tex-math">X</span> 对称，<span class="tex-math">\mathbb{P}(|X| &gt; x) = \dfrac{1}{x^2}</span>，<span class="tex-math">x \ge 1</span>。证明：<span class="tex-math">\dfrac{S_n}{\sqrt{n\log n}} \xrightarrow{d} N(0, 1)</span>。</p>
<p><strong><strong>证：</strong></strong> 令 <span class="tex-math">X_{n,k} = \dfrac{X_k}{a_n} = \dfrac{X_k}{\sqrt{n\log n}}</span>，要证 <span class="tex-math">\displaystyle\sum_{k=1}^{k_n} X_{n,k} \xrightarrow{d} N(0, 1)</span>（<span class="tex-math">k_n = n</span>）。</p>
<p>(0) 无穷小条件： <span class="tex-math tex-display">\mathbb{P}(|X_{n,k}| &gt; \varepsilon) = \mathbb{P}\bigl(|X_k| &gt; \varepsilon\sqrt{n\log n}\bigr) = \frac{1}{\varepsilon^2 n\log n} \to 0,</span> as <span class="tex-math">n \to \infty</span> 对 <span class="tex-math">k</span> 一致成立。</p>
<p>① <span class="tex-math">\forall \varepsilon&gt; 0</span>， <span class="tex-math tex-display">\sum_{k=1}^{k_n} \mathbb{P}(|X_{n,k}| &gt; \varepsilon)
= n\cdot\mathbb{P}\bigl(|X_n| &gt; \varepsilon\sqrt{n\log n}\bigr)
= \frac{1}{\varepsilon^2 \log n} \to 0.</span></p>
<p>② <span class="tex-math tex-display">\sum_{k=1}^n \mathbb{E}\bigl[X_{n,k} 1_{\{|X_{n,k}| \le 1\}}\bigr]
= \frac{n\mathbb{E}\bigl[X 1_{\{|X| \le \sqrt{n\log n}\}}\bigr]}{\sqrt{n\log n}} = 0, \quad \text{因 } \, X \, \text{ 对称}.</span></p>
<p>③ <span class="tex-math tex-display">\begin{align*}
\sum_{k=1}^n \mathbb{E}\bigl[X_{n,k}^2 1_{\{|X_{n,k}| \le 1\}}\bigr]
&amp;= \frac{n}{n\log n}\mathbb{E}\bigl[X^2 1_{\{|X| \le \sqrt{n\log n}\}}\bigr] \\
&amp;= \frac{1}{\log n}\int_1^{\sqrt{n\log n}} x^2 \frac{\,\mathrm{d}}{\,\mathrm{d}x}\left(1 - \frac{1}{x^2}\right)\,\mathrm{d}x
= \frac{\log(n\log n)}{\log n} \to 1.
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>证明 Karamata 定理。<span class="tex-math">X, X_1, \dots, X_n</span> <span class="tex-math">\mathrm{i.i.d.}</span>，</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\dfrac{\sum_{k \le n} (X_k - m_k)}{a_n} \xrightarrow{d} N(0, 1)</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">L(x) = \mathbb{E}\bigl[X^2 1_{\{|X| \le x\}}\bigr]</span> 在 <span class="tex-math">\infty</span> 处缓变；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to\infty} \frac{x^2 \mathbb{P}(|X| &gt; x)}{\mathbb{E}\bigl[|X|^2 1_{\{|X| &lt; x\}}\bigr]} = 0</span>。</p>
</dd>
</dl>
<p>（<span class="tex-math">(2) + (3) \Rightarrow (1)</span>？）</p>
<p><strong><strong>证：</strong></strong> <span class="tex-math">(2) \Rightarrow (3)</span>：<span class="tex-math">\forall r &gt; 1</span>（但 <span class="tex-math">r</span> 很接近 <span class="tex-math">1</span>），选取 <span class="tex-math">x_0 &gt; 0</span> 充分大，使 <span class="tex-math">L(2x) \le r L(x)</span>，<span class="tex-math">\forall x \ge x_0</span>。对此 <span class="tex-math">x</span>， <span class="tex-math tex-display">\begin{align*}
x^2 \mathbb{P}(|X| &gt; x)
&amp;= x^2 \sum_{n \ge 0} \mathbb{P}\left(\frac{|X|}{x} \in (2^n, 2^{n+1}]\right) \\
&amp;= x^2 \cdot \sum_{n \ge 0} \mathbb{E}\bigl[1_{\{2^n x &lt; |X| \le 2^{n+1} x\}}\bigr] \\
&amp;\le \sum_{n \ge 0} \frac{1}{4^n} \mathbb{E}\bigl[|X|^2 1_{\{2^n x &lt; |X| \le 2^{n+1} x\}}\bigr] \\
&amp;\quad \Bigl(\text{由 } x^2 \le \frac{|X|^2}{4^n},\; 1_{\{2^n x &lt; |X| \le 2^{n+1} x\}} = 1_{\{|X| \le 2^{n+1} x\}} - 1_{\{|X| \le 2^n x\}}\Bigr) \\
&amp;\le \sum_{n \ge 0} \frac{1}{4^n} (r - 1) r^n L(x)
= \frac{r - 1}{1 - \frac{r}{4}} L(x).
\end{align*}</span> <span class="tex-math">\therefore \dfrac{x^2 \mathbb{P}(|X| &gt; x)}{L(x)} \le \dfrac{r - 1}{1 - \frac{r}{4}} \to 0</span> as <span class="tex-math">r \to 1^+</span>。</p>
<p><span class="tex-math">(2) \Rightarrow (1)</span>：设 <span class="tex-math">L</span> 在 <span class="tex-math">\infty</span> 缓变， <span class="tex-math tex-display">\begin{align*}
L_m(x) &amp;:= \mathbb{E}\bigl[(X - m)^2 1_{\{|X - m| \le x\}}\bigr] \\
&amp;= \mathbb{E}\bigl[X^2 1_{\{|X - m| \le x\}}\bigr] + m\mathbb{E}\bigl[(m - 2X) 1_{\{|X - m| \le x\}}\bigr]
\simeq L(x).
\end{align*}</span> <span class="tex-math">\therefore L_m(x)</span> 在 <span class="tex-math">\infty</span> 缓变。不妨 <span class="tex-math">\mathbb{E}X = 0</span>。令 <span class="tex-math">a_n = 1 \vee \sup\{x &gt; 0 : n L(x) \ge x^2\}</span>，<span class="tex-math">n \in \mathbb{N}</span>，则 <span class="tex-math">a_n \nearrow \infty</span>，<span class="tex-math">n L(a_n) \sim a_n^2</span>。下面验证四条：</p>
<p>(0) 无穷小条件： <span class="tex-math tex-display">\mathbb{P}\left(\left|\frac{X}{a_n}\right| &gt; \varepsilon\right)
\sim \frac{a_n^2 \mathbb{P}(|X| &gt; a_n \varepsilon)}{n L(a_n)}
\;\overset{L\text{ 缓变}}{\sim}\; \frac{a_n^2 \mathbb{P}(|X| &gt; a_n \varepsilon)}{n \cdot L(a_n \varepsilon)} \to 0.</span></p>
<p>同样，① <span class="tex-math">n\mathbb{P}\left(\left|\dfrac{X}{a_n}\right| &gt; \varepsilon\right) \to 0</span>。</p>
<p>② <span class="tex-math">\mathbb{E}X = 0</span>，<span class="tex-math">\therefore</span> <span class="tex-math tex-display">n\left|\mathbb{E}\left[\frac{X}{a_n} 1_{\{|\frac{X}{a_n}| \le 1\}}\right]\right|
\le \frac{n}{a_n}\mathbb{E}\bigl[|X| 1_{\{|X| \ge a_n\}}\bigr]
\sim \frac{C_n}{a_n}\mathbb{E}\bigl[|X| 1_{\{|X| &gt; a_n\}}\bigr] \to 0.</span></p>
<p>③ <span class="tex-math tex-display">n\operatorname{Var}\left[\frac{X}{a_n} 1_{\{|\frac{X}{a_n}| \le 1\}}\right]
= \frac{n}{a_n^2} L(a_n) - n\mathbb{E}^2\left[\frac{X}{a_n} 1_{\{|X| \le a_n\}}\right] \to 1.</span> <span class="tex-math">\therefore</span> 由 L–F 条件即得结论。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">\{X_n;\, n \in \mathbb{N}\}</span> 独立，且 <span class="tex-math">\mathbb{P}(X_n = \pm 2^n) = \dfrac{1}{2^{n+1}}</span>，<span class="tex-math">\mathbb{P}(X_n = \pm 1) = \dfrac{1}{2}\left(1 - \dfrac{1}{2^n}\right)</span>，<span class="tex-math">n \ge 1</span>。证明：<span class="tex-math">X_n</span> 不符合 Lindeberg 条件，但服从中心极限定理。</p>
<p><strong><strong>证：</strong></strong> ① 不合 Lindeberg 条件： <span class="tex-math tex-display">\sum_{k=1}^n \mathbb{E}\bigl[X_k^2 1_{\{|X_k| &gt; 1\}}\bigr]
= \sum_{k=1}^n \mathbb{E}\left[2^{2k} \cdot \frac{1}{2^k}\right] \to \infty \quad \text{as } n \to \infty.</span></p>
<p>② 服从 CLT：令 <span class="tex-math tex-display">Y_n = \operatorname{sgn}(X_n) = \begin{cases}
  1, \\
  -1,
\end{cases}
\quad \text{with prob. } \frac{1}{2} \text{ each, }\mathrm{i.i.d.}</span> <span class="tex-math">\mathbb{P}(Y_n \ne X_n) = \dfrac{1}{2^n}</span>，<span class="tex-math">\therefore \displaystyle\sum_{n=1}^\infty \mathbb{P}(Y_n \ne X_n) &lt; \infty \xRightarrow{\text{B--C 引理}} \mathbb{P}(Y_n \ne X_n \text{ i.o.}) = 0</span>。</p>
<p><span class="tex-math">\mathbb{E}Y_n = 0</span>，<span class="tex-math">\mathbb{E}Y_n^2 = \operatorname{Var} Y_n = 1</span>（原稿误写为 <span class="tex-math">\operatorname{Var} Y_n^2 = 1</span>）。由 CLT 及 Slutsky 定理， <span class="tex-math tex-display">\frac{\sum_{k=1}^n X_k}{\sqrt{n}} \xrightarrow{d} N(0, 1) \quad \text{as } n \to \infty. </span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">X_n</span> 独立，<span class="tex-math">B_n^2 = \displaystyle\sum_{k=1}^n \operatorname{Var}(X_k) \to \infty</span>，<span class="tex-math">|X_n| \le c_n = o(B_n)</span>。证明：<span class="tex-math">\dfrac{S_n - \mathbb{E}S_n}{B_n} \xrightarrow{d} N(0, 1)</span>。</p>
<p><strong><strong>证明：</strong></strong> 令 <span class="tex-math">Y_k = \dfrac{X_k - \mathbb{E}X_k}{B_n}</span>，则 <span class="tex-math">\mathbb{E}Y_k = 0</span>，<span class="tex-math">\displaystyle\sum_{k=1}^n \operatorname{Var} Y_k = \frac{\sum_{k=1}^n \operatorname{Var} X_k}{B_n^2} = 1</span>。</p>
<p><span class="tex-math">\forall \varepsilon&gt; 0</span>， <span class="tex-math tex-display">\sum_{k=1}^n \mathbb{E}\bigl[Y_k^2 1_{\{|Y_k| \ge \varepsilon\}}\bigr]
= \underbrace{\sum_{k=1}^n \left[\frac{1}{B_n^2}\mathbb{E}\bigl[|X_k - \mathbb{E}X_k|^2 1_{\{|X_k - \mathbb{E}X_k| \ge \varepsilon B_n\}}\bigr]\right]}_{\text{\textcircled{1}}}.</span> <span class="tex-math">n</span> 充分大时，<span class="tex-math">|X_k - \mathbb{E}X_k| \le 2c_k = o(B_n)</span> as <span class="tex-math">n \to \infty</span>，<span class="tex-math">\therefore n</span> 充分大时（<span class="tex-math">\exists N, \forall n \ge N</span>），<span class="tex-math">|X_k - \mathbb{E}X_k| &lt; B_n \varepsilon</span>。 <span class="tex-math tex-display">\therefore \text{\textcircled{1}}
= \sum_{k=1}^N \mathbb{E}\left[\frac{1}{B_n^2}(X_k - \mathbb{E}X_k)^2\right] \to 0 \quad \text{as } n \to \infty.</span> <span class="tex-math">\therefore Y_n</span> 满足 L–F 条件，由 CLT 即得。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><span class="tex-math">X, X_1, \dots, X_n</span> <span class="tex-math">\mathrm{i.i.d.}</span>，<span class="tex-math">\mathbb{E}X = 0</span>，<span class="tex-math">\mathbb{E}X^2 = 1</span>，<span class="tex-math">\{b_n\} \ge 0</span>，<span class="tex-math">b_n = o(B_n)</span> as <span class="tex-math">n \to \infty</span>，<span class="tex-math">B_n^2 = \displaystyle\sum_{k=1}^n b_k^2</span>。证明：<span class="tex-math">\dfrac{1}{B_n}\displaystyle\sum_{k=1}^n b_k X_k \xrightarrow{d} N(0, 1)</span>。</p>
<p><strong><strong>证：</strong></strong> 令 <span class="tex-math">Y_k = \dfrac{b_k X_k}{B_n}</span>，<span class="tex-math">1 \le k \le n</span>，<span class="tex-math">\mathbb{E}Y_k = 0</span>， <span class="tex-math tex-display">\sum_{k=1}^n \mathbb{E}Y_k^2
= \frac{1}{B_n^2}\sum_{k=1}^n b_k^2 \mathbb{E}X_k^2
= \frac{\sum_{k=1}^n b_k^2}{B_n^2} = 1,</span> <span class="tex-math tex-display">\sum_{k=1}^n \mathbb{E}\bigl[Y_k^2 1_{\{|Y_k| \ge \varepsilon\}}\bigr]
= \frac{1}{B_n^2}\sum_{k=1}^n \mathbb{E}\left[b_k^2 X^2 1_{\{|X| \ge \frac{B_n}{b_k}\varepsilon\}}\right].</span> 对固定 <span class="tex-math">n</span>，<span class="tex-math">\forall \varepsilon&gt; 0</span>，<span class="tex-math">\exists N</span> <span class="tex-math">\mathrm{s.t.}</span> <span class="tex-math">\forall k &gt; N</span>，<span class="tex-math">|X_k| &lt; \dfrac{B_n}{b_k}\varepsilon</span>。<span class="tex-math">\therefore \displaystyle\sum_{k=1}^n \mathbb{E}\left[b_k^2 X_k^2 1_{\{|X_k| \ge \frac{B_n}{b_k}\varepsilon\}}\right]</span> 只有有限项，从而 <span class="tex-math">\cdots \to 0</span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p><span class="tex-math">\{X, X_n\}</span> <span class="tex-math">\mathrm{i.i.d.}</span>，<span class="tex-math">\mathbb{E}X = 0</span>，<span class="tex-math">\mathbb{E}X^2 = 1</span>，<span class="tex-math">\nu_n</span> 是独立 <span class="tex-math">\mathrm{r.v.}</span>，<span class="tex-math">\nu_n \in \mathbb{Z}_+</span>，<span class="tex-math">\nu_n \xrightarrow{\mathrm{a.s.}} \infty</span>。证明： <span class="tex-math tex-display">\frac{\sum_{k=1}^{\nu_n} X_k}{\sqrt{\nu_n}} \xrightarrow{d} N(0, 1).</span></p>
<p><strong><strong>证明：</strong></strong> <span class="tex-math tex-display">\begin{align*}
\left|\mathbb{P}\left(\frac{\sum_{k=1}^{\nu_n} X_k}{\sqrt{\nu_n}} \le x\right) - \Phi(x)\right|
&amp;= \left|\sum_{m=1}^\infty \mathbb{P}\left(\frac{\sum_{k=1}^{\nu_n} X_k}{\sqrt{\nu_n}} \le x \,\middle|\, \nu_n = m\right)\mathbb{P}(\nu_n = m) - \Phi(x)\right| \\
&amp;= \left|\sum_{m=1}^\infty \left(\mathbb{P}\left(\frac{\sum_{k=1}^m X_k}{\sqrt{m}} \le x \,\middle|\, \nu_n = m\right) - \Phi(x)\right)\mathbb{P}(\nu_n = m)\right|.
\end{align*}</span> 由 <span class="tex-math">\forall \varepsilon&gt; 0</span>，<span class="tex-math">\exists N</span>，<span class="tex-math">\forall n &gt; N</span>，<span class="tex-math">\left|\mathbb{P}\left(\dfrac{\sum_{k=1}^n X_k}{\sqrt{n}} \le x\right) - \Phi(x)\right| &lt; \varepsilon</span>，上式 <span class="tex-math tex-display">\le \underbrace{\sum_{m=N+1}^\infty}_{&lt; \varepsilon} + \underbrace{\sum_{m=1}^N}_{\le \mathbb{P}(\nu_n \le N)}.</span> 令 <span class="tex-math">n \to \infty</span>，有 <span class="tex-math tex-display">\limsup_{n\to\infty} \left|\mathbb{P}\left(\frac{\sum_{k=1}^{\nu_n} X_k}{\sqrt{\nu_n}} \le x\right) - \Phi(x)\right| \le \varepsilon.</span> 令 <span class="tex-math">\varepsilon\to 0^+</span> 即得。</p>
</dd>
</dl>
</div>

## 第 3 节补充习题

<div class="exam-body" v-pre>
<p><span class="tex-math">T</span> 为 <span class="tex-math">\Omega</span> 上非负函数，<span class="tex-math">A \subset \Omega</span>。令 <span class="tex-math">T_A = T 1_A + (+\infty) 1_{A^c}</span>。若 <span class="tex-math">T</span> 为停时，<span class="tex-math">A \in \mathcal{F}_\infty</span>，则 <span class="tex-math">T_A</span> 为停时 <span class="tex-math">\Leftrightarrow A \in \mathcal{F}_T</span>。</p>
<p><strong><strong>证明：</strong></strong> <span class="tex-math">\Leftarrow</span>：<span class="tex-math">\{T_A \le t\} = \{T \le t\} \cap A \in \mathcal{F}_t</span>。</p>
<p><span class="tex-math">\Rightarrow</span>： <span class="tex-math tex-display">\begin{align*}
A \cap \{T &lt; \infty\}
&amp;= \{T_A &lt; \infty\} \in \mathcal{F}_{T_A}, \\
A \cap \{T &lt; \infty\} &amp;= A \cap \{T &lt; \infty\} \cap \{T_A = T\} \\
&amp;\in \mathcal{F}_{T_A} \cap \{T_A = T\} = \mathcal{F}_T \cap \{T_A = T\} \\
&amp;\in \mathcal{F}_T,
\end{align*}</span> <span class="tex-math">\Rightarrow A \cap \{T = \infty\} \in \mathcal{F}_T</span>。</p>
</div>
