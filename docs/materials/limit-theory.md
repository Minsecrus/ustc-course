---
pageClass: material-page
title: "概率极限理论笔记（2016 年春）"
---

# 概率极限理论笔记（2016 年春）

<div class="exam-links">

[全部资料](/materials/) · [概率极限理论](/math/limit-theory-of-probability/) · [配套习题解答](/materials/limit-exercises) · [下载 PDF（432 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/notes/pdf/limit-theory.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/notes/limit-theory.tex)

</div>

> **课程笔记**　大数定律、中心极限定理、离散鞅、停时与最大不等式。 据 zhangjy9610.me 收录的 USTC 学习资料排印。

<div class="exam-body" v-pre>
<p><strong>极限理论</strong></p>
</div>

## 大数定律

### 弱大数律

<div class="exam-body" v-pre>
<p><strong>定理（弱大数律）</strong> 设 <span class="tex-math">X_1, \dots, X_n</span> <span class="tex-math">\mathrm{i.i.d.}</span>，且 <span class="tex-math">\mathbb{E}|X_1| &lt; \infty</span>，记 <span class="tex-math">S_n = \sum_{k=1}^n X_k</span>，则 <span class="tex-math tex-display">\frac{S_n}{n} \xrightarrow{\mathbb{P}} \mathbb{E}X.</span></p>
<p><strong>证明：</strong> <strong>情形 1：</strong>若二阶矩存在，则由 Chebyshev 不等式， <span class="tex-math tex-display">\mathbb{P}\left(\left|\frac{S_n}{n} - \mathbb{E}X\right| &gt; \varepsilon\right) \le \frac{\operatorname{Var}(S_n/n)}{\varepsilon^2} = \frac{\operatorname{Var} X}{n\varepsilon^2} \to 0.</span></p>
<p><strong>情形 2：</strong>若仅一阶矩存在，须用截断法。对任意 <span class="tex-math">N &gt; 0</span>，作分解 <span class="tex-math tex-display">X = X\mathbf{1}_{\{|X| \le N\}} + X\mathbf{1}_{\{|X| &gt; N\}},</span> 令 <span class="tex-math tex-display">S_n' = \sum_{i=1}^n X_i' = \sum_{i=1}^n X_i\mathbf{1}_{\{|X_i| \le N\}}, \qquad
S_n'' = \sum_{i=1}^n X_i'' = \sum_{i=1}^n X_i\mathbf{1}_{\{|X_i| &gt; N\}}.</span> 于是 <span class="tex-math tex-display">\mathbb{P}\left(\left|\frac{S_n}{n} - \mathbb{E}X\right| &gt; \varepsilon\right)
\le \underbrace{\mathbb{P}\left(\left|\frac{S_n'}{n} - \mathbb{E}X'\right| &gt; \frac{\varepsilon}{2}\right)}_{\text{\textcircled{1}}}
+ \underbrace{\mathbb{P}\left(\left|\frac{S_n''}{n} - \mathbb{E}X''\right| &gt; \frac{\varepsilon}{2}\right)}_{\text{\textcircled{2}}}.</span> 对 ①， <span class="tex-math tex-display">\text{\textcircled{1}} \le \frac{\operatorname{Var}(S_n'/n)}{\varepsilon^2/4}
= \frac{4\mathbb{E}[X^2\mathbf{1}_{\{|X| \le N\}}]}{n\varepsilon^2},
\qquad n \to \infty \text{ 时 } \text{\textcircled{1}} \to 0.</span> 对 ②，由控制收敛定理（<span class="tex-math">\mathrm{DCT}</span>），当 <span class="tex-math">N \to \infty</span> 时 <span class="tex-math">\mathbb{E}|X''| \to 0</span>（从而对充分大的 <span class="tex-math">N</span> 有 <span class="tex-math">|\mathbb{E}X''| \le \frac{\varepsilon}{4}</span>），故 <span class="tex-math tex-display">\text{\textcircled{2}} \le \mathbb{P}\left(\left|\frac{S_n''}{n}\right| &gt; \frac{\varepsilon}{4}\right)
\le 4\,\frac{\mathbb{E}|S_n''/n|}{\varepsilon} = \frac{4\mathbb{E}|S_n''|}{n\varepsilon}.</span> 又 <span class="tex-math">|S_n''| \le \sum_{i=1}^n |X_i''|</span>，故 <span class="tex-math tex-display">\text{\textcircled{2}} \le \frac{4\mathbb{E}[|X|\mathbf{1}_{\{|X| &gt; N\}}]}{\varepsilon}.</span> 先令 <span class="tex-math">n \to \infty</span>，再令 <span class="tex-math">N \to \infty</span>，即有 <span class="tex-math">\mathbb{P}\left(\left|\frac{S_n}{n} - \mathbb{E}X\right| &gt; \varepsilon\right) \to 0</span>。</p>
<p><strong>方法二（逐项截断）：</strong>令 <span class="tex-math">Y_k = X_k\mathbf{1}_{\{|X_k| \le k\}}</span>，<span class="tex-math">T_n = \sum_{k=1}^n Y_k</span>，则 <span class="tex-math tex-display">\sum_{k=1}^\infty \mathbb{P}(X_k \neq Y_k)
= \sum_{k=1}^\infty \mathbb{P}(|X_k| &gt; k)
= \sum_{k=1}^\infty \mathbb{P}(|X| &gt; k) \le \mathbb{E}|X| &lt; \infty.</span> 由 Borel–Cantelli 引理，<span class="tex-math">\mathbb{P}(X_k \neq Y_k\ \mathrm{i.o.}) = 0</span>，从而 <span class="tex-math tex-display">\frac{S_n - T_n}{n} \xrightarrow{\mathrm{a.s.}} 0.</span> （注：若是二阶矩存在，则可用 <span class="tex-math">\tilde{Y}_k = X_k\mathbf{1}_{\{|X_k| \le \sqrt{k}\}}</span> 截断。）</p>
<p>以下只欠证 <span class="tex-math">\frac{T_n}{n} \xrightarrow{\mathbb{P}} \mathbb{E}X</span>。由 Chebyshev 不等式， <span class="tex-math tex-display">\mathbb{P}\left(\left|\frac{T_n}{n} - \frac{\mathbb{E}T_n}{n}\right| &gt; \varepsilon\right)
\le \frac{\operatorname{Var}(T_n/n)}{\varepsilon^2}
= \frac{\sum_{k=1}^n \operatorname{Var}(Y_k)}{n^2\varepsilon^2}
\le \frac{\sum_{k=1}^n \mathbb{E}Y_k^2}{n^2\varepsilon^2}.</span> 因此欠证 <span class="tex-math">\frac{1}{n^2\varepsilon^2}\sum_{k=1}^n \mathbb{E}Y_k^2 \to 0</span>。对任意正整数 <span class="tex-math">N &lt; n</span>，有 <span class="tex-math tex-display">\frac{1}{n^2\varepsilon^2}\sum_{k=1}^n \mathbb{E}[X^2\mathbf{1}_{\{|X| \le k\}}]
\le \frac{1}{\varepsilon^2}\Biggl(
\underbrace{\frac{1}{n^2}\sum_{k=1}^n \mathbb{E}[X^2\mathbf{1}_{\{|X| \le N\}}]}_{\to 0\ \text{as } n \to \infty}
+ \underbrace{\frac{1}{n^2}\sum_{k=N+1}^n \mathbb{E}[X^2\mathbf{1}_{\{N &lt; |X| \le k\}}]}_{\text{\textcircled{2}}}
\Biggr),</span> 其中 <span class="tex-math tex-display">\begin{align*}
\text{\textcircled{2}}
&amp;\le \frac{1}{n^2}\sum_{k=N+1}^n \mathbb{E}\bigl[|X|\cdot k\cdot \mathbf{1}_{\{N &lt; |X| \le k\}}\bigr] \\
&amp;\le \frac{1}{n^2}\sum_{k=N+1}^n \mathbb{E}\bigl[|X|\cdot n\cdot \mathbf{1}_{\{N &lt; |X|\}}\bigr]
\le \mathbb{E}\bigl[|X|\mathbf{1}_{\{N &lt; |X|\}}\bigr].
\end{align*}</span> 先令 <span class="tex-math">n \to \infty</span>，再令 <span class="tex-math">N \to \infty</span>，有 <span class="tex-math">\text{\textcircled{2}} \to 0</span>。因此 <span class="tex-math">\mathbb{E}|X| &lt; \infty \implies \frac{S_n}{n} \xrightarrow{\mathbb{P}} \mathbb{E}X</span>。</p>
<p><strong>定理（弱大数律的充要条件）</strong> 进一步地，设 <span class="tex-math">X, X_1, \dots, X_n</span> <span class="tex-math">\mathrm{i.i.d.}</span>，则 <span class="tex-math tex-display">\exists\, b_n,\ \frac{S_n}{n} - b_n \xrightarrow{\mathbb{P}} 0 \iff n\mathbb{P}(|X| &gt; n) \to 0,</span> 此时可取 <span class="tex-math">b_n = \mathbb{E}\bigl[X\mathbf{1}_{\{|X| \le n\}}\bigr] + o(1)</span>。</p>
<p><strong>证明（充分性 <span class="tex-math">\Leftarrow</span>）：</strong>令 <span class="tex-math">X_{nk} = X_k\mathbf{1}_{\{|X_k| \le n\}}</span>，<span class="tex-math">T_n = \sum_{k=1}^n X_{nk}</span>，<span class="tex-math">\mu_n = \mathbb{E}X_{nk}</span>。因此欠证 <span class="tex-math">\frac{S_n}{n} - \mu_n \xrightarrow{\mathbb{P}} 0</span>。 <span class="tex-math tex-display">\begin{align*}
\mathbb{P}\left(\left|\frac{S_n}{n} - \mu_n\right| &gt; \varepsilon\right)
&amp;\le \mathbb{P}\left(\left|\frac{T_n}{n} - \mu_n\right| &gt; \varepsilon\right) + \mathbb{P}(S_n \neq T_n) \\
&amp;\le \mathbb{P}\left(\bigcup_{k=1}^n \{X_{nk} \neq X_k\}\right) + \mathbb{P}\left(\left|\frac{T_n}{n} - \mu_n\right| &gt; \varepsilon\right) \\
&amp;\le \sum_{k=1}^n \mathbb{P}(|X_k| &gt; n) + \frac{\operatorname{Var}(T_n/n)}{\varepsilon^2} \\
&amp;\overset{\mathrm{i.i.d.}}{\le} n\mathbb{P}(|X| &gt; n) + \frac{\mathbb{E}X_{n1}^2}{n\varepsilon^2} \to 0 \qquad (n \to \infty).
\end{align*}</span></p>
<p><strong>必要性（<span class="tex-math">\Rightarrow</span>）：</strong>须考虑对称化方法。先证以下对称化不等式。</p>
<p><strong>引理（对称化不等式）</strong> 设 <span class="tex-math">X, X'</span> <span class="tex-math">\mathrm{i.i.d.}</span>，<span class="tex-math">mX</span> 为 <span class="tex-math">X</span> 的中位数，则 <span class="tex-math">\forall x, a \in \mathbb{R}</span>，有 <span class="tex-math tex-display">\frac{1}{2}\mathbb{P}(X - mX \ge x) \le \mathbb{P}(X - X' \ge x),</span> <span class="tex-math tex-display">\frac{1}{2}\mathbb{P}(|X - mX| \ge x) \le \mathbb{P}(|X - X'| \ge x) \le 2\mathbb{P}\left(|X - a| \ge \frac{x}{2}\right).</span></p>
<p><strong>证明：</strong> 由独立性与中位数的定义， <span class="tex-math tex-display">\begin{align*}
\mathbb{P}(X - X' \ge x)
&amp;\ge \mathbb{P}(X - mX \ge x,\ X' \le mX) \\
&amp;= \mathbb{P}(X - mX \ge x)\mathbb{P}(X' \le mX) \\
&amp;\ge \frac{1}{2}\mathbb{P}(X - mX \ge x).
\end{align*}</span> 反向地，有 <span class="tex-math tex-display">\frac{1}{2}\mathbb{P}(X - mX \le -x) \le \mathbb{P}(X - X' \le -x),</span> 两式相加即得 <span class="tex-math tex-display">\begin{align*}
\frac{1}{2}\mathbb{P}(|X - mX| \ge x)
&amp;\le \mathbb{P}(|X - X'| \ge x) \\
&amp;\le \mathbb{P}\left(|X - a| \ge \frac{x}{2}\right) + \mathbb{P}\left(|X' - a| \ge \frac{x}{2}\right) \\
&amp;\overset{X,X'\ \mathrm{i.i.d.}}{=} 2\mathbb{P}\left(|X - a| \ge \frac{x}{2}\right).
\end{align*}</span></p>
<p>回到定理：</p>
<p>先对对称的随机变量证明如下引理：</p>
<p><strong>引理</strong> 设 <span class="tex-math">X_1, \dots, X_n</span> 为独立、对称的随机变量，则 <span class="tex-math">S_n</span> 对称，且 <span class="tex-math tex-display">\mathbb{P}(|S_n| &gt; t) \ge \frac{1}{2}\mathbb{P}\left(\max_{1 \le j \le n} |X_j| &gt; t\right).</span> 若 <span class="tex-math">X_i</span> 还同分布，则 <span class="tex-math tex-display">\mathbb{P}(|S_n| &gt; t) \ge \frac{1}{2}\bigl(1 - \exp\{-n\mathbb{P}(|X_1| &gt; t)\}\bigr).</span></p>
<p>先设上述引理正确，继续完成弱大数律必要性的证明。设 <span class="tex-math">X', X_1', \dots, X_n'</span> 为 <span class="tex-math">X, X_1, \dots, X_n</span> 的独立复制，记 <span class="tex-math tex-display">{}^{\circ}S_n := \sum_{i=1}^n (X_i - X_i').</span> 由对称化不等式与上述引理， <span class="tex-math tex-display">\begin{align*}
2\mathbb{P}\left(\left|\frac{S_n}{n} - b_n\right| &gt; \varepsilon\right)
&amp;= 2\mathbb{P}(|S_n - nb_n| &gt; n\varepsilon) \\
&amp;\ge \mathbb{P}(|{}^{\circ}S_n| &gt; 2n\varepsilon) \\
&amp;\ge \frac{1}{2}\bigl(1 - \exp\{-n\mathbb{P}(|X - X'| &gt; 2n\varepsilon)\}\bigr) \\
&amp;\ge \frac{1}{2}\left(1 - \exp\left\{-\frac{1}{2}n\mathbb{P}(|X| &gt; 2n\varepsilon + |mX|)\right\}\right).
\end{align*}</span> 因左边 <span class="tex-math">\mathrm{LHS} \to 0</span>，故 <span class="tex-math tex-display">n\mathbb{P}(|X| &gt; 2n\varepsilon + |mX|) \to 0 \iff n\mathbb{P}(|X| &gt; n) \to 0.</span></p>
<p>余下只用再证上述引理：</p>
<p><strong>引理的证明：</strong> 令 <span class="tex-math tex-display">L = \inf\left\{i : |X_i| = \max_{1 \le j \le n} |X_j|\right\}, \qquad
M = X_L, \qquad T = S_n - X_L.</span> 由独立性与对称性可知 <span class="tex-math">(M, T)</span> 对称（具体地，<span class="tex-math">(M, T) \overset{d}{=} (M, -T)</span> 且 <span class="tex-math">(M, T) \overset{d}{=} (-M, -T)</span>），于是 <span class="tex-math tex-display">\begin{align*}
\mathbb{P}(M &gt; t)
&amp;\le \mathbb{P}(M &gt; t,\ T \ge 0) + \mathbb{P}(M &gt; t,\ T \le 0) \\
&amp;= 2\mathbb{P}(M &gt; t,\ T \ge 0) \\
&amp;\le 2\mathbb{P}(M + T &gt; t) \\
&amp;= 2\mathbb{P}(S_n &gt; t) = \mathbb{P}(|S_n| &gt; t).
\end{align*}</span> （注意到 <span class="tex-math">\mathbb{P}(|M| &gt; t) = 2\mathbb{P}(M &gt; t)</span>，即得 <span class="tex-math">\mathbb{P}(|S_n| &gt; t) \ge \frac{1}{2}\mathbb{P}\bigl(\max_{1 \le j \le n} |X_j| &gt; t\bigr)</span>。）</p>
<p>若还有同分布，则 <span class="tex-math tex-display">\begin{align*}
\mathbb{P}\left(\max_{1 \le j \le n} |X_j| &gt; t\right)
&amp;= 1 - \mathbb{P}\left(\max_{1 \le j \le n} |X_j| \le t\right) \\
&amp;= 1 - \mathbb{P}(|X_j| \le t,\ 1 \le j \le n) \\
&amp;= 1 - \mathbb{P}(|X_1| \le t)^n \\
&amp;= 1 - \bigl(1 - \mathbb{P}(|X_1| &gt; t)\bigr)^n
\ge 1 - \exp\{-n\mathbb{P}(|X_1| &gt; t)\}.
\end{align*}</span></p>
<p><strong>对称化的例题（先对称化，再条件概率！）：</strong></p>
<p><strong>例</strong> 设 <span class="tex-math">e_1, \dots, e_n</span> <span class="tex-math">\mathrm{i.i.d.}</span>，<span class="tex-math">\mathbb{E}e_i = 0</span>，<span class="tex-math">h_1, \dots, h_n \in \mathbb{R}</span>，则 <span class="tex-math tex-display">\mathbb{E}\left|\sum_{i=1}^n h_i e_i\right| \le 2\mathbb{E}\left|\sum_{i=1}^n |h_i| e_i\right|.</span></p>
<p><strong>证明：</strong> 若 <span class="tex-math">e_i</span> 对称，则 <span class="tex-math">e_i h_i \overset{d}{=} e_i |h_i|</span>，从而对对称随机变量 <span class="tex-math">e_i</span> 结论直接成立。</p>
<p>一般情形下，取 <span class="tex-math">e_i'</span> <span class="tex-math">\mathrm{i.i.d.}</span> 且与 <span class="tex-math">e_i</span> 独立，则 <span class="tex-math">e_i' - e_i \overset{d}{=} e_i - e_i'</span>（对称）。利用 <span class="tex-math">\mathbb{E}[e_i' \mid e_1, \dots, e_n] = 0</span> 及条件 Jensen 不等式，有<a href="#fn1" class="footnote-ref" id="fnref1" role="doc-noteref"><sup>1</sup></a> <span class="tex-math tex-display">\begin{align*}
\mathbb{E}\left|\sum_{i=1}^n h_i e_i\right|
&amp;= \mathbb{E}\left|\sum_{i=1}^n h_i\bigl(e_i - \mathbb{E}[e_i' \mid e_1, \dots, e_n]\bigr)\right| \\
&amp;= \mathbb{E}\left|\mathbb{E}\left[\sum_{i=1}^n h_i(e_i - e_i') \,\middle|\, e_1, \dots, e_n\right]\right| \\
&amp;\le \mathbb{E}\left|\sum_{i=1}^n h_i(e_i - e_i')\right| \\
&amp;= \mathbb{E}\left|\sum_{i=1}^n |h_i|(e_i - e_i')\right| \\
&amp;\le 2\mathbb{E}\left|\sum_{i=1}^n |h_i| e_i\right|.
\end{align*}</span></p>
<p>又进一步有：</p>
<p><strong>定理（Feller）</strong> 设 <span class="tex-math">X_n</span> 独立，<span class="tex-math">b_n \uparrow \infty</span>，若</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\sum_{i=1}^n \mathbb{P}(|X_i| &gt; b_n) \to 0</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\frac{1}{b_n^2}\sum_{i=1}^n \mathbb{E}\bigl[X_i^2\mathbf{1}_{\{|X_i| \le b_n\}}\bigr] \to 0</span>，</p>
</dd>
</dl>
<p>记 <span class="tex-math">a_n = \sum_{i=1}^n \mathbb{E}\bigl[X_i\mathbf{1}_{\{|X_i| \le b_n\}}\bigr]</span>，则有 <span class="tex-math tex-display">\frac{S_n - a_n}{b_n} \xrightarrow{\mathbb{P}} 0.</span> （注：必要性也对。）</p>
<p><strong>证明：</strong> 令 <span class="tex-math">X_{ni} = X_i\mathbf{1}_{\{|X_i| \le b_n\}}</span>，<span class="tex-math">T_n = \sum_{i=1}^n X_{ni}</span>，则 <span class="tex-math tex-display">\begin{align*}
\mathbb{P}\left(\left|\frac{S_n - a_n}{b_n}\right| &gt; \varepsilon\right)
&amp;\le \underbrace{\mathbb{P}(S_n \neq T_n)}_{\to 0} + \mathbb{P}\left(\left|\frac{T_n - a_n}{b_n}\right| &gt; \varepsilon\right) \\
&amp;\le \mathbb{P}(S_n \neq T_n) + \frac{\operatorname{Var}(T_n)}{\varepsilon^2 b_n^2} \\
&amp;\le \mathbb{P}(S_n \neq T_n) + \frac{1}{\varepsilon^2}\,\frac{1}{b_n^2}\sum_{i=1}^n \mathbb{E}\bigl[X_i^2\mathbf{1}_{\{|X_i| \le b_n\}}\bigr] \to 0.
\end{align*}</span></p>
<p><strong>推论（三角阵列情形）</strong> 对三角阵列 <span class="tex-math tex-display">\begin{matrix}
X_{11}, &amp; \dots, &amp; X_{1,k_1} \\
\vdots &amp; &amp; \vdots \\
X_{n1}, &amp; \dots, &amp; X_{n,k_n}
\end{matrix}
\qquad \text{（各行独立），}</span> 若</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\sum_{k=1}^{k_n} \mathbb{P}(|X_{nk}| &gt; b_n) \to 0</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\frac{1}{b_n^2}\sum_{k=1}^{k_n} \mathbb{E}\bigl[X_{nk}^2\mathbf{1}_{\{|X_{nk}| \le b_n\}}\bigr] \to 0</span>，</p>
</dd>
</dl>
<p>则 <span class="tex-math tex-display">\frac{\sum_{k=1}^{k_n} X_{nk} - \sum_{k=1}^{k_n} \mathbb{E}\bigl[X_{nk}\mathbf{1}_{\{|X_{nk}| \le b_n\}}\bigr]}{b_n} \xrightarrow{\mathbb{P}} 0.</span></p>
</div>

### 强大数定律

<div class="exam-body" v-pre>
<p><strong>命题</strong> 设 <span class="tex-math">X_1, X_2, \dots</span> <span class="tex-math">\mathrm{i.i.d.}</span>，若 <span class="tex-math">\mathbb{E}|X_1| = \infty</span>，则 <span class="tex-math">\mathbb{P}(|X_n| \ge n\ \mathrm{i.o.}) = 1</span>；记 <span class="tex-math">S_n = X_1 + \dots + X_n</span>，则 <span class="tex-math tex-display">\mathbb{P}\left(\lim_{n\to\infty}\frac{S_n}{n} \text{ 存在且} \in (-\infty, \infty)\right) = 0.</span></p>
<p><strong>证明：</strong> 由于 <span class="tex-math tex-display">\infty = \mathbb{E}|X_1| = \int_0^\infty \mathbb{P}(|X_1| &gt; x)\,\mathrm{d}x \le \sum_{n=0}^\infty \mathbb{P}(|X_1| &gt; n),</span> 由第二 Borel–Cantelli 引理，有 <span class="tex-math">\mathbb{P}(|X_n| \ge n\ \mathrm{i.o.}) = 1</span>。注意到 <span class="tex-math tex-display">\frac{S_n}{n} - \frac{S_{n+1}}{n+1} = \frac{S_n}{(n+1)n} - \frac{X_{n+1}}{n+1}.</span> 令 <span class="tex-math">C = \left\{\omega : \lim_{n\to\infty}\frac{S_n}{n} \text{ 存在且} \in (-\infty, \infty)\right\}</span>。在 <span class="tex-math">C</span> 上，<span class="tex-math">\frac{S_n}{n(n+1)} \to 0</span>，因此在 <span class="tex-math">C \cap \{|X_n| \ge n\ \mathrm{i.o.}\}</span> 上有 <span class="tex-math tex-display">\left|\frac{S_n}{n} - \frac{S_{n+1}}{n+1}\right| &gt; \frac{2}{3} \quad \mathrm{i.o.},</span> 这与 <span class="tex-math">\omega \in C</span> 矛盾。因此该交集为空集，从而 <span class="tex-math">\mathbb{P}(C) = 0</span>。</p>
<p>以上也表明，若 <span class="tex-math">\frac{S_n}{n}</span> <span class="tex-math">\mathrm{a.s.}</span> 收敛（有限极限存在），必须有一阶矩收敛。</p>
<p><strong>引理（推广的 Borel–Cantelli 引理）</strong> 设 <span class="tex-math">A_1, A_2, \dots</span> 两两独立，<span class="tex-math">\sum_{n=1}^\infty \mathbb{P}(A_n) = \infty</span>，则当 <span class="tex-math">n \to \infty</span> 时， <span class="tex-math tex-display">\frac{\sum_{k=1}^n \mathbf{1}_{A_k}}{\sum_{k=1}^n \mathbb{P}(A_k)} \xrightarrow{\mathrm{a.s.}} 1.</span> 从而第二 Borel–Cantelli 引理只须两两独立。</p>
<p><strong>证明：</strong> 记 <span class="tex-math">S_n = \sum_{k=1}^n \mathbf{1}_{A_k}</span>，<span class="tex-math">\mathbb{E}S_n = \sum_{k=1}^n \mathbb{P}(A_k)</span>。尝试子列方法：令 <span class="tex-math">n_k = \inf\{n : \mathbb{E}S_n \ge k^2\}</span>，则 <span class="tex-math">k^2 \le \mathbb{E}S_{n_k} \le k^2 + 1</span>。由两两独立性知 <span class="tex-math">\operatorname{Var}(S_{n_k}) \le \mathbb{E}S_{n_k}</span>，故 <span class="tex-math tex-display">\sum_{k=1}^\infty \mathbb{P}\left(\left|\frac{S_{n_k} - \mathbb{E}S_{n_k}}{\mathbb{E}S_{n_k}}\right| &gt; \varepsilon\right)
\le \sum_{k=1}^\infty \frac{1}{\varepsilon^2\mathbb{E}S_{n_k}}
\le \sum_{k=1}^\infty \frac{1}{\varepsilon^2 k^2} &lt; \infty.</span> 由 Borel–Cantelli 引理，<span class="tex-math">\frac{S_{n_k}}{\mathbb{E}S_{n_k}} \to 1\ \mathrm{a.s.}</span>。对任意 <span class="tex-math">n_k \le n &lt; n_{k+1}</span>，有 <span class="tex-math tex-display">\underbrace{\frac{\mathbb{E}S_{n_k}}{\mathbb{E}S_{n_{k+1}}}}_{\to 1}\cdot\frac{S_{n_k}}{\mathbb{E}S_{n_k}}
\le \frac{S_n}{\mathbb{E}S_n}
\le \frac{S_{n_{k+1}}}{\mathbb{E}S_{n_k}}
= \frac{S_{n_{k+1}}}{\mathbb{E}S_{n_{k+1}}}\cdot\underbrace{\frac{\mathbb{E}S_{n_{k+1}}}{\mathbb{E}S_{n_k}}}_{\to 1}.</span> 因此 <span class="tex-math">\frac{S_n}{\mathbb{E}S_n} \xrightarrow{\mathrm{a.s.}} 1</span>。</p>
<p>一般地，可能须要截断，使二阶矩存在。下面证明强大数律：</p>
<p><strong>定理（强大数律）</strong> 设 <span class="tex-math">X, X_1, \dots, X_n, \dots</span> <span class="tex-math">\mathrm{i.i.d.}</span>，若 <span class="tex-math">\mathbb{E}|X| &lt; \infty</span>，则 <span class="tex-math tex-display">\frac{S_n}{n} \xrightarrow{\mathrm{a.s.}} \mathbb{E}X.</span></p>
<p><strong>证明：</strong> 只用证 <span class="tex-math">X_n</span> 非负的情形（否则拆成正、负部）。令 <span class="tex-math">Y_k = X_k\mathbf{1}_{\{|X_k| \le k\}}</span>，则 <span class="tex-math tex-display">\mathbb{P}(X_k \neq Y_k) = \mathbb{P}(|X_k| &gt; k) = \mathbb{P}(|X| &gt; k)
\implies \sum_{k=1}^\infty \mathbb{P}(X_k \neq Y_k) = \sum_{k=1}^\infty \mathbb{P}(|X| &gt; k) \le \mathbb{E}|X| &lt; \infty.</span> 由第一 Borel–Cantelli 引理知 <span class="tex-math">\mathbb{P}(X_k \neq Y_k\ \mathrm{i.o.}) = 0</span>。令 <span class="tex-math">T_n = \sum_{k=1}^n Y_k</span>，从而 <span class="tex-math">\frac{S_n - T_n}{n} \xrightarrow{\mathrm{a.s.}} 0</span>。余下欠证 <span class="tex-math tex-display">\frac{T_n - \mathbb{E}T_n}{n} \to 0 \quad \mathrm{a.s.}</span></p>
<p>采用子列方法（为了凑出二阶矩）：对固定的 <span class="tex-math">\alpha &gt; 1</span>，令 <span class="tex-math">n_k = [\alpha^k]</span>。对任意 <span class="tex-math">\varepsilon &gt; 0</span>， <span class="tex-math tex-display">\begin{align*}
\sum_{k=1}^\infty \mathbb{P}\left(\left|\frac{T_{n_k} - \mathbb{E}T_{n_k}}{n_k}\right| &gt; \varepsilon\right)
&amp;\le \sum_{k=1}^\infty \frac{\operatorname{Var}(T_{n_k})}{\varepsilon^2 n_k^2}
= \sum_{k=1}^\infty \sum_{i=1}^{n_k} \frac{\operatorname{Var}(X_i\mathbf{1}_{\{|X_i| \le i\}})}{\varepsilon^2 n_k^2} \\
&amp;\le \sum_{k=1}^\infty \sum_{i=1}^{n_k} \frac{\mathbb{E}[X^2\mathbf{1}_{\{|X| \le i\}}]}{n_k^2\varepsilon^2} \\
&amp;\overset{\text{Tonelli 引理}}{=} \frac{1}{\varepsilon^2}\sum_{i=1}^\infty \mathbb{E}[X^2\mathbf{1}_{\{|X| \le i\}}]\sum_{\{k : n_k \ge i\}} \frac{1}{n_k^2}.
\end{align*}</span> 记 <span class="tex-math">k_0 := \inf\{k : n_k \ge i\}</span>，则 <span class="tex-math tex-display">\sum_{\{k : n_k \ge i\}} \frac{1}{[\alpha^k]^2}
= \sum_{k=k_0}^\infty \frac{1}{[\alpha^k]^2}
\le \sum_{k=k_0}^\infty \frac{1}{(\alpha^k/2)^2}
\lesssim \alpha^{-2k_0} \lesssim \frac{1}{i^2}.</span> 因此（原笔记中此处以 <span class="tex-math">\{|X| &lt; i\}</span> 记截断，与 <span class="tex-math">\{|X| \le i\}</span> 仅差至多一项 <span class="tex-math">\mathbb{P}(|X| \in \mathbb{N}_+) \le 1</span>，不影响敛散性）， <span class="tex-math tex-display">\begin{align*}
\text{原式}
&amp;\lesssim \sum_{i=1}^\infty \mathbb{E}\bigl[X^2\mathbf{1}_{\{|X| &lt; i\}}\bigr]\frac{1}{i^2} \\
&amp;= \mathbb{E}\left[X^2\sum_{i=1}^\infty \frac{1}{i^2}\mathbf{1}_{\{|X| &lt; i\}}\right] \\
&amp;= \mathbb{E}\left[X^2\sum_{i=[|X|]+1}^\infty \frac{1}{i^2}\right] \\
&amp;\lesssim \mathbb{E}\left[X^2\cdot\frac{1}{|X|}\right] = \mathbb{E}|X| &lt; \infty.
\end{align*}</span> 由 Borel–Cantelli 引理， <span class="tex-math tex-display">\frac{T_{n_k} - \mathbb{E}T_{n_k}}{n_k} \xrightarrow{\mathrm{a.s.}} 0
\implies \frac{T_{n_k}}{n_k} \xrightarrow{\mathrm{a.s.}} \mathbb{E}X.</span> 对任意 <span class="tex-math">n</span>，<span class="tex-math">\exists!\, k</span> 使得 <span class="tex-math">n_k \le n &lt; n_{k+1}</span>，利用 <span class="tex-math">T_n</span> 的单调性有 <span class="tex-math tex-display">\underbrace{\frac{T_{n_k}}{n_k}\cdot\frac{n_k}{n_{k+1}}}_{\to\ \frac{1}{\alpha}\mathbb{E}X}
\le \frac{T_n}{n}
\le \frac{T_{n_{k+1}}}{n_k}
= \underbrace{\frac{T_{n_{k+1}}}{n_{k+1}}\cdot\frac{n_{k+1}}{n_k}}_{\to\ \alpha\mathbb{E}X}.</span> 令 <span class="tex-math">\alpha \to 1^+</span>，有 <span class="tex-math tex-display">\mathbb{E}X \le \liminf_{n\to\infty}\frac{T_n}{n} \le \limsup_{n\to\infty}\frac{T_n}{n} \le \mathbb{E}X \quad \mathrm{a.s.}</span> 于是 <span class="tex-math">\frac{T_n}{n} \xrightarrow{\mathrm{a.s.}} \mathbb{E}X</span>，进而 <span class="tex-math">\frac{S_n}{n} \xrightarrow{\mathrm{a.s.}} \mathbb{E}X</span>。</p>
<p><strong>注</strong> 一阶矩存在时，一般作如上截尾；若二阶矩存在，则可作 <span class="tex-math">Z_k = X_k\mathbf{1}_{\{|X_k| \le \sqrt{k}\}}</span>；更弱的条件，只能用各种极大值不等式。</p>
<p><strong>推论</strong> 设 <span class="tex-math">X, X_1, \dots, X_n, \dots</span> <span class="tex-math">\mathrm{i.i.d.}</span>，则：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">\underbrace{\mathbb{E}X_1^+ = \infty &gt; \mathbb{E}X_1^-}_{\text{拟可积}}</span>，则 <span class="tex-math">\frac{S_n}{n} \xrightarrow{\mathrm{a.s.}} \infty</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">\mathbb{E}|X| = \infty</span>，则 <span class="tex-math">\limsup_{n\to\infty}\frac{|S_n|}{n} = +\infty\ \mathrm{a.s.}</span></p>
</dd>
</dl>
<p><strong>证明：</strong> (1) 作截断：固定 <span class="tex-math">M &gt; 0</span>，令 <span class="tex-math">X_i^M := X_i \wedge M</span>，则 <span class="tex-math">X_i^M</span> <span class="tex-math">\mathrm{i.i.d.}</span> 且 <span class="tex-math">\mathbb{E}|X_i^M| &lt; \infty</span>。由强大数律， <span class="tex-math tex-display">\frac{S_n^M}{n} \xrightarrow{\mathrm{a.s.}} \mathbb{E}X_1^M.</span> 由 <span class="tex-math">X_i \ge X_i^M</span>，故 <span class="tex-math">\mathbb{E}X_1^M \le \liminf_{n\to\infty}\frac{S_n}{n}</span>。由单调收敛定理，<span class="tex-math">\mathbb{E}X_1^{M+} \nearrow \mathbb{E}X_1^+ = \infty</span>，故 <span class="tex-math tex-display">\mathbb{E}X_1^M = \mathbb{E}X_1^{M+} - \mathbb{E}X_1^{M-} \nearrow \infty.</span> 因此 <span class="tex-math">\liminf_{n\to\infty}\frac{S_n}{n} \ge \infty</span>，证毕。</p>
<p>(2) 先证明：<span class="tex-math">\forall A &gt; 0</span>，<span class="tex-math">\mathbb{P}(|X_n| &gt; An\ \mathrm{i.o.}) = 1</span>。这是因为 <span class="tex-math tex-display">\begin{align*}
\mathbb{E}|X| = \infty
&amp;\implies \mathbb{E}\left|\frac{X}{A}\right| = \infty \\
&amp;\implies \sum_{n=1}^\infty \mathbb{P}\left(\left|\frac{X}{A}\right| &gt; n\right) = \infty \\
&amp;\implies \sum_{n=1}^\infty \mathbb{P}(|X_n| &gt; An) = \infty \\
&amp;\overset{\text{第二 B--C 引理}}{\Longrightarrow} \mathbb{P}(|X_n| &gt; An\ \mathrm{i.o.}) = 1, \qquad \forall A &gt; 0.
\end{align*}</span> 而 <span class="tex-math">|X_n| &gt; An \iff |S_n - S_{n-1}| &gt; An \implies |S_n| &gt; \frac{An}{2} \text{ 或 } |S_{n-1}| &gt; \frac{An}{2} &gt; \frac{A(n-1)}{2}</span>，从而 <span class="tex-math tex-display">\{|X_n| &gt; An\ \mathrm{i.o.}\} \subseteq \left\{|S_n| &gt; \frac{An}{2}\ \mathrm{i.o.}\right\}
\implies \mathbb{P}\left(|S_n| &gt; \frac{An}{2}\ \mathrm{i.o.}\right) = 1.</span> 因此 <span class="tex-math">\forall A &gt; 0</span>，<span class="tex-math">\limsup_{n\to\infty}\frac{|S_n|}{n} \ge \frac{A}{2}\ \mathrm{a.s.}</span>，故 <span class="tex-math">\limsup_{n\to\infty}\frac{|S_n|}{n} = \infty\ \mathrm{a.s.}</span></p>
<p><strong>定理（Glivenko–Cantelli 引理）</strong> 设 <span class="tex-math">X_1, \dots, X_n</span> <span class="tex-math">\mathrm{i.i.d.} \sim F</span>，经验分布函数 <span class="tex-math">F_n(x) = \frac{1}{n}\sum_{k=1}^n \mathbf{1}_{\{X_k \le x\}}</span>，则 <span class="tex-math tex-display">\sup_x |F_n(x) - F(x)| \xrightarrow{\mathrm{a.s.}} 0.</span></p>
<p><strong>证明：</strong> 思路：希望找一列点，先对这列点证明，再由 <span class="tex-math">F</span> 的单调性证出“<span class="tex-math">\sup</span>”（一致性）。</p>
<p>对任意 <span class="tex-math">\varepsilon &gt; 0</span>，取一列分点 <span class="tex-math">x_0, x_1, \dots, x_{m+1}</span>，满足 <span class="tex-math tex-display">-\infty := x_0 &lt; x_1 &lt; \dots &lt; x_m &lt; x_{m+1} := +\infty,
\qquad \text{s.t. } |F(x_{i+1}) - F(x_i)| &lt; \varepsilon</span> （注：若 <span class="tex-math">F</span> 存在跳跃点，则取左极限 <span class="tex-math">F(x_{i+1}-) - F(x_i) &lt; \varepsilon</span> 同理）。由强大数律，<span class="tex-math">\exists\, \Omega_0</span> 满足 <span class="tex-math">\mathbb{P}(\Omega_0) = 1</span>，使得当 <span class="tex-math">\omega \in \Omega_0</span> 时，<span class="tex-math">\forall i</span> 都有 <span class="tex-math">F_n(x_i)(\omega) \to F(x_i)</span>。因此 <span class="tex-math">\exists\, n_0 = n_0(\omega)</span>，使得当 <span class="tex-math">n \ge n_0</span> 时，对所有 <span class="tex-math">i</span> 有 <span class="tex-math">|F_n(x_i)(\omega) - F(x_i)| &lt; \varepsilon</span>。</p>
<p>对任意 <span class="tex-math">x \in \mathbb{R}</span>，<span class="tex-math">\exists!\, i_0</span> 使 <span class="tex-math">x \in [x_{i_0}, x_{i_0+1})</span>，则 <span class="tex-math tex-display">\begin{align*}
F_n(x)(\omega) - F(x)
&amp;\le F_n(x_{i_0+1})(\omega) - F(x_{i_0}) \\
&amp;= F_n(x_{i_0+1})(\omega) - F(x_{i_0+1}) + F(x_{i_0+1}) - F(x_{i_0}) \\
&amp;&lt; \varepsilon + \varepsilon = 2\varepsilon.
\end{align*}</span> 同样地， <span class="tex-math tex-display">F_n(x)(\omega) - F(x) \ge F_n(x_{i_0})(\omega) - F(x_{i_0+1}) &gt; -2\varepsilon.</span> 因此 <span class="tex-math">\sup_x |F_n(x)(\omega) - F(x)| \le 2\varepsilon</span>。令 <span class="tex-math">\varepsilon \to 0^+</span>，即了。</p>
</div>

### 三级数定理

<div class="exam-body" v-pre>
<p><strong>定义</strong> 称级数 <span class="tex-math">\sum_{k=1}^\infty X_k</span> <span class="tex-math">\mathrm{a.s.}</span> 收敛，是指 <span class="tex-math tex-display">\exists\, \Omega_0,\ \mathbb{P}(\Omega_0) = 1,\ \text{s.t. } \forall \omega \in \Omega_0,\ \sum_{k=1}^\infty X_k(\omega)\text{ 收敛}
\iff \exists\, S,\ \text{s.t. } S_n = \sum_{k=1}^n X_k \to S \quad \mathrm{a.s.}</span></p>
<p><strong>定理（Kolmogorov 0–1 律）</strong> 设 <span class="tex-math">X_1, \dots, X_n, \dots</span> 独立，记 <span class="tex-math">\mathcal{G}_n := \sigma\{X_m : m \ge n\}</span>，<span class="tex-math">\mathcal{G} := \bigcap_{n=1}^\infty \mathcal{G}_n</span> 为尾 <span class="tex-math">\sigma</span>-代数，则 <span class="tex-math">\forall A \in \mathcal{G}</span>，有 <span class="tex-math">\mathbb{P}(A) = 0</span> 或 <span class="tex-math">1</span>。</p>
<p><strong>证明：</strong> 对任意 <span class="tex-math">n</span>，<span class="tex-math">X_1, \dots, X_n</span> 与 <span class="tex-math">\mathcal{G}_{n+1}</span> 独立，从而与 <span class="tex-math">\mathcal{G}</span> 独立。于是 <span class="tex-math">\sigma(X_1, X_2, \dots)</span> 与 <span class="tex-math">\mathcal{G}</span> 独立，进而 <span class="tex-math">\mathcal{G}</span> 与 <span class="tex-math">\mathcal{G}</span> 独立，故任意 <span class="tex-math">A \in \mathcal{G}</span> 与 <span class="tex-math">A</span> 自身独立，即 <span class="tex-math">\mathbb{P}(A) = \mathbb{P}(A)^2</span>，从而 <span class="tex-math">\mathbb{P}(A) = 0</span> 或 <span class="tex-math">1</span>。</p>
<p><strong>注</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\left\{\sum_{k=1}^\infty X_k \text{ converges}\right\}</span> 为尾事件，故 <span class="tex-math">\mathbb{P}\left(\sum_{k=1}^\infty X_k \text{ converges}\right) = 0</span> 或 <span class="tex-math">1</span>。因此级数要么 <span class="tex-math">\mathrm{a.s.}</span> 收敛，要么 <span class="tex-math">\mathrm{a.s.}</span> 发散。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\left\{\limsup_{n\to\infty}\frac{S_n}{n} = c\right\}</span> 为尾事件。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\left\{\limsup_{n\to\infty} S_n = c\right\}</span> 不是尾事件。</p>
</dd>
</dl>
<p><strong>定理（Kolmogorov 极大不等式）</strong> 设 <span class="tex-math">X_1, \dots, X_n</span> 独立，<span class="tex-math">\mathbb{E}X_i = 0</span>，<span class="tex-math">\operatorname{Var} X_i &lt; \infty</span>，则 <span class="tex-math tex-display">\mathbb{P}\left(\max_{1 \le k \le n} |S_k| \ge \varepsilon\right)
\le \frac{1}{\varepsilon^2}\operatorname{Var}(S_n)
= \frac{1}{\varepsilon^2}\sum_{k=1}^n \mathbb{E}X_k^2.</span> 进一步地，若 <span class="tex-math">|X_k| \le c &lt; \infty</span>，则有下界 <span class="tex-math tex-display">\mathbb{P}\left(\max_{1 \le k \le n} |S_k| \ge \varepsilon\right)
\ge 1 - \frac{(\varepsilon + c)^2}{\sum_{k=1}^n \mathbb{E}X_k^2}.</span></p>
<p><strong>证明：</strong> 令停时 <span class="tex-math">T = \inf\{m : |S_m| \ge \varepsilon\}</span>，则 <span class="tex-math tex-display">\begin{align*}
\mathbb{P}\left(\max_{1 \le k \le n} |S_k| \ge \varepsilon\right)
&amp;= \mathbb{P}(T \le n) = \sum_{k=1}^n \mathbb{P}(T = k) \\
&amp;\le \sum_{k=1}^n \mathbb{E}\left[\frac{S_k^2\mathbf{1}_{\{T = k\}}}{\varepsilon^2}\right] \\
&amp;\overset{\text{欠证}}{\le} \frac{1}{\varepsilon^2}\sum_{k=1}^n \mathbb{E}\bigl[S_n^2\mathbf{1}_{\{T = k\}}\bigr]
= \frac{\mathbb{E}[S_n^2\mathbf{1}_{\{T \le n\}}]}{\varepsilon^2}
\le \frac{\mathbb{E}S_n^2}{\varepsilon^2}.
\end{align*}</span></p>
<p>检验上述欠证的一步（check）： <span class="tex-math tex-display">\begin{align*}
\mathbb{E}\bigl[S_n^2\mathbf{1}_{\{T = k\}}\bigr]
&amp;= \mathbb{E}\bigl[(S_k + (S_n - S_k))^2\mathbf{1}_{\{T = k\}}\bigr] \\
&amp;= \mathbb{E}\bigl[S_k^2\mathbf{1}_{\{T = k\}}\bigr]
+ \mathbb{E}\bigl[(S_n - S_k)^2\mathbf{1}_{\{T = k\}}\bigr]
+ 2\mathbb{E}\bigl[\underbrace{S_k\mathbf{1}_{\{T = k\}}\cdot(S_n - S_k)}_{\text{二者独立},\ \mathbb{E}(S_n - S_k) = 0}\bigr] \\
&amp;\ge \mathbb{E}\bigl[S_k^2\mathbf{1}_{\{T = k\}}\bigr].
\end{align*}</span> 因此上界得证。</p>
<p>对下界，将上述等式对 <span class="tex-math">k = 1, \dots, n</span> 求和（在 <span class="tex-math">\{T = k\}</span> 上有 <span class="tex-math">|S_k| = |S_{k-1} + X_k| \le \varepsilon + c</span>，且 <span class="tex-math">(S_n - S_k)^2</span> 与 <span class="tex-math">\{T = k\}</span> 独立）： <span class="tex-math tex-display">\begin{align*}
\mathbb{E}\bigl[S_n^2\mathbf{1}_{\{T \le n\}}\bigr]
&amp;= \sum_{k=1}^n \mathbb{E}\bigl[S_k^2\mathbf{1}_{\{T = k\}}\bigr]
+ \sum_{k=1}^n \mathbb{E}\bigl[(S_n - S_k)^2\mathbf{1}_{\{T = k\}}\bigr] \\
&amp;\le (\varepsilon + c)^2\mathbb{P}(T \le n) + \sum_{k=1}^n \mathbb{E}\bigl[(S_n - S_k)^2\bigr]\mathbb{P}(T = k) \\
&amp;\le \bigl((\varepsilon + c)^2 + \mathbb{E}S_n^2\bigr)\mathbb{P}(T \le n).
\end{align*}</span> 另一方面， <span class="tex-math tex-display">\begin{align*}
\mathbb{E}\bigl[S_n^2\mathbf{1}_{\{T \le n\}}\bigr]
&amp;= \mathbb{E}S_n^2 - \mathbb{E}\bigl[S_n^2\mathbf{1}_{\{T &gt; n\}}\bigr] \\
&amp;\ge \mathbb{E}S_n^2 - \varepsilon^2\mathbb{P}(T &gt; n) \\
&amp;= \mathbb{E}S_n^2 - \varepsilon^2 + \varepsilon^2\mathbb{P}(T \le n).
\end{align*}</span> 联立两式即得 <span class="tex-math tex-display">\mathbb{P}(T \le n)
\ge \frac{\mathbb{E}S_n^2 - \varepsilon^2}{(\varepsilon + c)^2 + \mathbb{E}S_n^2 - \varepsilon^2}
= 1 - \frac{(\varepsilon + c)^2}{(\varepsilon + c)^2 + \mathbb{E}S_n^2 - \varepsilon^2}
\ge 1 - \frac{(\varepsilon + c)^2}{\mathbb{E}S_n^2}. </span></p>
<p><strong>注</strong> 用停时做，极大不等式较精细。</p>
<p><strong>定理</strong> 设 <span class="tex-math">X_1, X_2, \dots, X_n, \dots</span> 独立，<span class="tex-math">\mathbb{E}X_k = 0</span>，且 <span class="tex-math">\sum_{k=1}^\infty \mathbb{E}X_k^2 &lt; \infty</span>，则 <span class="tex-math">\sum_{n=1}^\infty X_n(\omega)</span> <span class="tex-math">\mathrm{a.s.}</span> 收敛。</p>
<p><strong>证明：</strong> 只用证 <span class="tex-math">\max_{k \ge n} |S_k - S_n| \xrightarrow{\mathbb{P}} 0</span>（由单调性即得 <span class="tex-math">\mathrm{a.s.}</span> 收敛到 <span class="tex-math">0</span>）。对任意 <span class="tex-math">m \in \mathbb{Z}_+</span>，由 Kolmogorov 极大不等式， <span class="tex-math tex-display">\mathbb{P}\left(\max_{n \le k \le m} |S_k - S_n| \ge \varepsilon\right)
\le \frac{\sum_{k=n+1}^m \mathbb{E}X_k^2}{\varepsilon^2}.</span> 令 <span class="tex-math">m \to \infty</span>，由单调收敛定理， <span class="tex-math tex-display">\mathbb{P}\left(\max_{k \ge n} |S_k - S_n| \ge \varepsilon\right)
\le \frac{1}{\varepsilon^2}\sum_{k=n+1}^\infty \mathbb{E}X_k^2.</span> 令 <span class="tex-math">n \to \infty</span>，右边 <span class="tex-math">\to 0</span>，因此 <span class="tex-math">\max_{k \ge n} |S_k - S_n| \xrightarrow{\mathrm{a.s.}} 0</span>，故 <span class="tex-math">\{S_n\}</span> <span class="tex-math">\mathrm{a.s.}</span> 为柯西列，级数 <span class="tex-math">\mathrm{a.s.}</span> 收敛。</p>
<p><strong>定理（弱化的三级数定理）</strong> 设 <span class="tex-math">\{X_n\}</span> 独立，<span class="tex-math">\exists\, c &gt; 0</span> 使 <span class="tex-math">|X_n| \le c\ \mathrm{a.s.}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">\mathbb{E}X_n = 0</span> 且 <span class="tex-math">\sum_{n=1}^\infty \operatorname{Var}(X_n) = \infty</span>，则 <span class="tex-math">\sum_{n=1}^\infty X_n</span> <span class="tex-math">\mathrm{a.s.}</span> 发散。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">\sum_{n=1}^\infty X_n</span> <span class="tex-math">\mathrm{a.s.}</span> 收敛，则 <span class="tex-math">\sum_{n=1}^\infty \mathbb{E}X_n</span> 与 <span class="tex-math">\sum_{n=1}^\infty \operatorname{Var} X_n</span> 均收敛。</p>
</dd>
</dl>
<p><strong>证明：</strong> (1) 由 Kolmogorov 极大不等式的下界， <span class="tex-math tex-display">\mathbb{P}\left(\sup_{1 \le k \le m} |S_{n+k} - S_n| \ge \varepsilon\right)
\ge 1 - \frac{(\varepsilon + c)^2}{\mathbb{E}(S_{n+m} - S_n)^2} \xrightarrow{m \to \infty} 1.</span> 因此 <span class="tex-math">\{S_n\}</span> 不是柯西列 <span class="tex-math">\mathrm{a.s.}</span>，故 <span class="tex-math">\sum_{n=1}^\infty X_n</span> <span class="tex-math">\mathrm{a.s.}</span> 发散。</p>
<p>(2) 若 <span class="tex-math">\mathbb{E}X_n = 0</span>，则 <span class="tex-math">\sum_{n=1}^\infty \mathbb{E}X_n = 0</span>，且必有 <span class="tex-math">\sum_{n=1}^\infty \operatorname{Var} X_n &lt; \infty</span>（否则由 (1) 知 <span class="tex-math">\sum_{n=1}^\infty X_n</span> <span class="tex-math">\mathrm{a.s.}</span> 发散）。</p>
<p>若 <span class="tex-math">\mathbb{E}X_n \neq 0</span>，取 <span class="tex-math">X_n</span> 的独立复制 <span class="tex-math">X_n'</span>，作对称化 <span class="tex-math">\tilde{X}_n = X_n - X_n'</span>，则 <span class="tex-math">|\tilde{X}_n| \le 2c</span>，<span class="tex-math">\mathbb{E}\tilde{X}_n = 0</span>，且 <span class="tex-math">\sum_{n=1}^\infty \tilde{X}_n</span> <span class="tex-math">\mathrm{a.s.}</span> 收敛。由前述情形可得 <span class="tex-math tex-display">\sum_{n=1}^\infty \operatorname{Var}\tilde{X}_n = 2\sum_{n=1}^\infty \operatorname{Var}(X_n) &lt; \infty.</span> 从而 <span class="tex-math">\sum_{n=1}^\infty (X_n - \mathbb{E}X_n)</span> <span class="tex-math">\mathrm{a.s.}</span> 收敛；又 <span class="tex-math">\sum_{n=1}^\infty X_n</span> <span class="tex-math">\mathrm{a.s.}</span> 收敛，相减即得 <span class="tex-math">\sum_{n=1}^\infty \mathbb{E}X_n</span> 收敛。</p>
<p><strong>定理（Kolmogorov 三级数定理）</strong> 设 <span class="tex-math">\{X_n\}</span> 独立，则 <span class="tex-math">\sum_{n=1}^\infty X_n</span> <span class="tex-math">\mathrm{a.s.}</span> 收敛，当且仅当 <span class="tex-math">\forall c &gt; 0</span>（或 <span class="tex-math">\exists\, c &gt; 0</span>）以下三条件成立：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\sum_{n=1}^\infty \mathbb{P}(|X_n| &gt; c) &lt; \infty</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\sum_{n=1}^\infty \mathbb{E}\bigl[X_n\mathbf{1}_{\{|X_n| \le c\}}\bigr]</span> 收敛；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\sum_{n=1}^\infty \operatorname{Var}\bigl[X_n\mathbf{1}_{\{|X_n| \le c\}}\bigr] &lt; \infty</span>。</p>
</dd>
</dl>
<p><strong>证明：</strong> <span class="tex-math">\Rightarrow</span>：若 <span class="tex-math">\sum_{n=1}^\infty X_n</span> <span class="tex-math">\mathrm{a.s.}</span> 收敛，则 <span class="tex-math">X_n \to 0\ \mathrm{a.s.}</span>，因此 <span class="tex-math">\forall c &gt; 0</span>，由第二 Borel–Cantelli 引理有 <span class="tex-math">\sum_{n=1}^\infty \mathbb{P}(|X_n| &gt; c) &lt; \infty</span>。令 <span class="tex-math">Y_n = X_n\mathbf{1}_{\{|X_n| \le c\}}</span>，则 <span class="tex-math tex-display">\sum_{n=1}^\infty \mathbb{P}(X_n \neq Y_n) = \sum_{n=1}^\infty \mathbb{P}(|X_n| &gt; c) &lt; \infty,</span> 故 <span class="tex-math">\mathbb{P}(X_n \neq Y_n\ \mathrm{i.o.}) = 0</span>，从而 <span class="tex-math">\sum_{n=1}^\infty Y_n</span> <span class="tex-math">\mathrm{a.s.}</span> 收敛。由弱化的三级数定理知 (2)、(3) 收敛。</p>
<p><span class="tex-math">\Leftarrow</span>：若 (1)–(3) 收敛，仍记 <span class="tex-math">Y_n = X_n\mathbf{1}_{\{|X_n| \le c\}}</span>。由 <span class="tex-math">\sum_{n=1}^\infty \operatorname{Var}(Y_n) &lt; \infty</span> 知 <span class="tex-math">\sum_{n=1}^\infty (Y_n - \mathbb{E}Y_n)</span> <span class="tex-math">\mathrm{a.s.}</span> 收敛。又 <span class="tex-math">\sum_{n=1}^\infty \mathbb{E}Y_n</span> 收敛，故 <span class="tex-math">\sum_{n=1}^\infty Y_n</span> <span class="tex-math">\mathrm{a.s.}</span> 收敛。再由 <span class="tex-math tex-display">\sum_{n=1}^\infty \mathbb{P}(|X_n| &gt; c) = \sum_{n=1}^\infty \mathbb{P}(X_n \neq Y_n) &lt; \infty,</span> 可知 <span class="tex-math">\mathbb{P}(X_n \neq Y_n\ \mathrm{i.o.}) = 0</span>，因此 <span class="tex-math">\sum_{n=1}^\infty X_n</span> <span class="tex-math">\mathrm{a.s.}</span> 收敛。</p>
<p><strong>注</strong> 为证 <span class="tex-math">\sum_{n=1}^\infty X_n</span> <span class="tex-math">\mathrm{a.s.}</span> 收敛：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（一级数定理）若 <span class="tex-math">\mathbb{E}X_n = 0</span>，<span class="tex-math">\sum_{n=1}^\infty \operatorname{Var} X_n &lt; \infty \implies \sum_{n=1}^\infty X_n</span> <span class="tex-math">\mathrm{a.s.}</span> 收敛；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（二级数定理）若 <span class="tex-math">\mathbb{E}X_n \neq 0</span>，且 <span class="tex-math">\begin{cases} \sum_{n=1}^\infty \operatorname{Var} X_n &lt; \infty, \\ \sum_{n=1}^\infty \mathbb{E}X_n \text{ 收敛}, \end{cases} \implies \sum_{n=1}^\infty X_n</span> <span class="tex-math">\mathrm{a.s.}</span> 收敛；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>（三级数定理）否则使用三级数定理。</p>
</dd>
</dl>
<p>下面希望用三级数定理导出强大数律，为此我们先证明一个引理：</p>
<p><strong>引理（Kronecker）</strong> 设 <span class="tex-math">b_n \uparrow \infty</span>，<span class="tex-math">\sum_{n=1}^\infty \frac{x_n}{b_n}</span> 收敛，则 <span class="tex-math tex-display">\frac{1}{b_n}\sum_{k=1}^n x_k \to 0 \qquad (n \to \infty).</span></p>
<p><strong>证明：</strong> 令 <span class="tex-math">a_n = \sum_{k=1}^n \frac{x_k}{b_k}</span>（并记 <span class="tex-math">a_0 = 0</span>），则 <span class="tex-math">\exists\, a \in \mathbb{R}</span> 使 <span class="tex-math">a_n \to a</span>。因 <span class="tex-math">\frac{x_k}{b_k} = a_k - a_{k-1}</span>，由 Abel 求和得 <span class="tex-math tex-display">\begin{align*}
\frac{1}{b_n}\sum_{k=1}^n x_k
&amp;= \frac{1}{b_n}\sum_{k=1}^n b_k(a_k - a_{k-1}) \\
&amp;= a_n - \frac{1}{b_n}\sum_{k=2}^n (b_k - b_{k-1})a_{k-1} \\
&amp;\to a - a = 0.
\end{align*}</span></p>
<p><strong>注</strong> 常考虑 <span class="tex-math">\frac{S_n - a_n}{b_n} = \frac{1}{b_n}\sum_{i=1}^n \left(X_i - \frac{a_n}{n}\right) \xrightarrow{\mathrm{a.s.}} 0</span>。由 Kronecker 引理，只欠证 <span class="tex-math">\sum_{i=1}^\infty \frac{X_i}{b_i}</span> <span class="tex-math">\mathrm{a.s.}</span> 收敛（中心化后），这可由三级数定理得出。但即使强大数律成立，<span class="tex-math">\sum \frac{X_i}{b_i}</span> 也可能 <span class="tex-math">\mathrm{a.s.}</span> 发散；此时【原件此处模糊】，可以使用截断。</p>
<p><strong>定理（强大数定律）</strong> 设 <span class="tex-math">X, X_1, X_2, \dots</span> <span class="tex-math">\mathrm{i.i.d.}</span>，则 <span class="tex-math tex-display">\frac{S_n}{n} \xrightarrow{\mathrm{a.s.}} 0 \iff \mathbb{E}X = 0,\quad \mathbb{E}|X| &lt; \infty.</span></p>
<p><strong>证明：</strong><span class="tex-math">\Rightarrow</span>： <span class="tex-math tex-display">\frac{X_n}{n} = \frac{S_n - S_{n-1}}{n} = \frac{S_n}{n} - \frac{S_{n-1}}{n-1}\cdot\frac{n-1}{n} \to 0 \quad \mathrm{a.s.}</span> 因此对任意 <span class="tex-math">\varepsilon &gt; 0</span>，由第二 Borel–Cantelli 引理有 <span class="tex-math">\sum_{n=1}^\infty \mathbb{P}\left(\left|\frac{X_n}{n}\right| &gt; \varepsilon\right) &lt; \infty</span>，从而 <span class="tex-math tex-display">\mathbb{E}|X| \asymp \sum_{n=1}^\infty \mathbb{P}\left(\left|\frac{X_n}{n}\right| &gt; \varepsilon\right) &lt; \infty,</span> 进而由强大数律知 <span class="tex-math">\mathbb{E}X = 0</span>。</p>
<p><span class="tex-math">\Leftarrow</span>：由 Kronecker 引理，只用证 <span class="tex-math">\sum_{n=1}^\infty \frac{X_n}{n}</span> <span class="tex-math">\mathrm{a.s.}</span> 收敛。于是由 Kolmogorov 三级数定理（取 <span class="tex-math">c = 1</span>），只欠证：</p>
<dl class="exam-list">
<dt><span>①</span></dt>
<dd>
<p><span class="tex-math">\sum_{k=1}^\infty \mathbb{P}(|X_k| &gt; k) &lt; \infty</span>；</p>
</dd>
<dt><span>②</span></dt>
<dd>
<p><span class="tex-math">\sum_{k=1}^\infty \mathbb{E}\left[\frac{X_k}{k}\mathbf{1}_{\{|X_k| \le k\}}\right]</span> 收敛；</p>
</dd>
<dt><span>③</span></dt>
<dd>
<p><span class="tex-math">\sum_{k=1}^\infty \operatorname{Var}\left[\frac{X_k}{k}\mathbf{1}_{\{|X_k| \le k\}}\right] &lt; \infty</span>。</p>
</dd>
</dl>
<p>检验（Check）：</p>
<p>对 ①： <span class="tex-math tex-display">\sum_{k=1}^\infty \mathbb{P}(|X_k| &gt; k) = \sum_{k=1}^\infty \mathbb{P}(|X| &gt; k) \le \mathbb{E}|X| &lt; \infty.</span></p>
<p>对 ③： <span class="tex-math tex-display">\begin{align*}
\sum_{k=1}^\infty \operatorname{Var}\left[\frac{X_k}{k}\mathbf{1}_{\{|X_k| \le k\}}\right]
&amp;\le \sum_{k=1}^\infty \mathbb{E}\left[\frac{X^2}{k^2}\mathbf{1}_{\{|X| \le k\}}\right] \\
&amp;\overset{\text{Tonelli}}{=} \mathbb{E}\left[\sum_{k=1}^\infty \frac{X^2}{k^2}\mathbf{1}_{\{|X| \le k\}}\right] \\
&amp;\approx \mathbb{E}\left[\sum_{k=[|X|]+1}^\infty \frac{X^2}{k^2}\right] \lesssim \mathbb{E}|X| &lt; \infty.
\end{align*}</span></p>
<p>对 ②：<span class="tex-math">\sum_{k=1}^\infty \mathbb{E}\left[\frac{X_k}{k}\mathbf{1}_{\{|X_k| \le k\}}\right]</span> 不是绝对收敛，不能直接换顺序。于是考虑截断：令 <span class="tex-math">Y_k = X_k\mathbf{1}_{\{|X_k| \le k\}}</span>，</p>
<p>由③知 <span class="tex-math">\sum_{k=1}^{\infty} \operatorname{Var}\!\left(\frac{Y_k}{k}\right) &lt; \infty</span>，而 <span class="tex-math">\mathbb{E}(Y_k - \mathbb{E}Y_k) = 0</span>。由一级数定理， <span class="tex-math tex-display">\sum_{k=1}^{\infty} \frac{Y_k - \mathbb{E}Y_k}{k} \quad \text{a.s. 收敛。}</span> 由 Kronecker 引理， <span class="tex-math tex-display">\sum_{k=1}^{n} \frac{Y_k - \mathbb{E}Y_k}{n} \to 0 \quad \text{a.s.} \quad (n \to \infty).</span> 又 <span class="tex-math">\sum_{k=1}^{n} \frac{\mathbb{E}Y_k}{n} \to 0 \implies \sum_{k=1}^{n} \frac{Y_k}{n} \to 0\ \text{a.s.}</span>。 而 <span class="tex-math tex-display">\sum_{k=1}^{\infty} \mathbb{P}(X_k \neq Y_k) = \sum_{k=1}^{\infty} \mathbb{P}(|X_k| &gt; k) \le \mathbb{E}|X| &lt; \infty.</span> 由第一 Borel–Cantelli 引理知 <span class="tex-math">\sum_{k=1}^{n} \frac{X_k}{n} \to 0\ \text{a.s.}</span> <span class="tex-math">\square</span></p>
<p><strong>注</strong> 可以计算的往往选②，常用截断法。</p>
<p><strong>定理（Marcinkiewicz–Zygmund 强大数律）</strong> 设 <span class="tex-math">X, X_1, X_2, \dots</span> i.i.d.，则 <span class="tex-math tex-display">\exists a \in \mathbb{R},\quad \frac{S_n - a n}{n^{1/r}} \to 0 \quad \text{a.s.}
  \iff \mathbb{E}|X|^r &lt; \infty,</span> 其中 <span class="tex-math tex-display">a = \begin{cases}
    \mathbb{E}X, &amp; 1 \le r &lt; 2, \\
    \text{任一实数}, &amp; 0 &lt; r &lt; 1.
  \end{cases}</span></p>
<p><strong>证明：</strong> (<span class="tex-math">\Rightarrow</span>) 由条件得 <span class="tex-math tex-display">\frac{X_n}{n^{1/r}} = \frac{S_n - a n}{n^{1/r}} - \frac{S_{n-1} - (n-1)a}{n^{1/r}} + \frac{a}{n^{1/r}} \to 0 \quad \text{a.s.}</span> 因此由 Borel–Cantelli 引理知 <span class="tex-math tex-display">\sum_{n=1}^{\infty} \mathbb{P}\!\left(|X_n|^r &gt; n\right) &lt; \infty \implies \mathbb{E}|X|^r &lt; \infty.</span></p>
<p>(<span class="tex-math">\Leftarrow</span>) 考虑 <span class="tex-math">r \neq 1</span>。当 <span class="tex-math">1 &lt; r &lt; 2</span> 时，不妨设 <span class="tex-math">\mathbb{E}X = 0</span>，只需证 <span class="tex-math">\frac{S_n}{n^{1/r}} \to 0\ \text{a.s.}</span>。由三级数定理（结合 Kronecker 引理），只须证：</p>
<dl class="exam-list">
<dt><span>①</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=1}^{\infty} \mathbb{P}\!\left(|X_n| &gt; n^{1/r}\right) &lt; \infty</span>；</p>
</dd>
<dt><span>②</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=1}^{\infty} \mathbb{E}\!\left[\frac{X_n}{n^{1/r}} \mathbf{1}_{\{|X_n| \le n^{1/r}\}}\right]</span> 收敛；</p>
</dd>
<dt><span>③</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=1}^{\infty} \operatorname{Var}\!\left[\frac{X_n}{n^{1/r}} \mathbf{1}_{\{|X_n| \le n^{1/r}\}}\right] &lt; \infty</span>。</p>
</dd>
</dl>
<p>先证①、③：</p>
<p>对①： <span class="tex-math tex-display">\sum_{n} \mathbb{P}\!\left(|X_n| &gt; n^{1/r}\right) = \sum_{n} \mathbb{P}\!\left(|X|^r &gt; n\right) \le \mathbb{E}|X|^r &lt; \infty.</span></p>
<p>对③： <span class="tex-math tex-display">\begin{align*}
  \text{LHS} &amp;\le \sum_{n=1}^{\infty} \mathbb{E}\!\left[\frac{X_n^2}{n^{2/r}} \mathbf{1}_{\{|X_n| \le n^{1/r}\}}\right]
  = \mathbb{E}\!\left[\sum_{n=1}^{\infty} \frac{X^2}{n^{2/r}} \mathbf{1}_{\{|X| \le n^{1/r}\}}\right] \\
  &amp;= \mathbb{E}\!\left[\sum_{n \ge |X|^r} \frac{X^2}{n^{2/r}}\right]
  \lesssim \mathbb{E}\!\left[X^2 \cdot \frac{1}{|X|^{(2/r - 1)r}}\right]
  = \mathbb{E}\!\left[|X|^r\right] &lt; \infty.
\end{align*}</span></p>
<p>对②：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>当 <span class="tex-math">0 &lt; r &lt; 1</span> 时， <span class="tex-math tex-display">\begin{align*}
    \sum_{n} \left|\mathbb{E}\!\left[\frac{X_n}{n^{1/r}} \mathbf{1}_{\{|X_n| \le n^{1/r}\}}\right]\right|
    &amp;\le \sum_{n} \mathbb{E}\!\left[\frac{|X|}{n^{1/r}} \mathbf{1}_{\{|X| \le n^{1/r}\}}\right] \\
    &amp;= \mathbb{E}\!\left[|X| \sum_{n \ge |X|^r} n^{-\frac{1}{r}}\right] \\
    &amp;\lesssim \mathbb{E}\!\left[|X| \cdot |X|^{r\left(1 - \frac{1}{r}\right)}\right]
    = \mathbb{E}|X|^r &lt; \infty.
\end{align*}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>当 <span class="tex-math">1 &lt; r &lt; 2</span> 时，不妨设 <span class="tex-math">\mathbb{E}X_n = 0</span>。因 <span class="tex-math">\mathbb{E}X_n = 0</span>，有 <span class="tex-math tex-display">\left|\mathbb{E}\!\left[\frac{X_n}{n^{1/r}} \mathbf{1}_{\{|X_n| \le n^{1/r}\}}\right]\right|
    = \left|\mathbb{E}\!\left[\frac{X_n}{n^{1/r}} \mathbf{1}_{\{|X_n| &gt; n^{1/r}\}}\right]\right|,</span> 从而 <span class="tex-math tex-display">\begin{align*}
    \sum_{n=1}^{\infty} \left|\mathbb{E}\!\left[\frac{X_n}{n^{1/r}} \mathbf{1}_{\{|X_n| \le n^{1/r}\}}\right]\right|
    &amp;\le \sum_{n=1}^{\infty} \mathbb{E}\!\left[\frac{|X_n|}{n^{1/r}} \mathbf{1}_{\{|X_n| &gt; n^{1/r}\}}\right] \\
    &amp;= \mathbb{E}\!\left[|X| \sum_{n=1}^{\infty} n^{-\frac{1}{r}} \mathbf{1}_{\{|X| &gt; n^{1/r}\}}\right] \\
    &amp;\lesssim \mathbb{E}\!\left[|X| \cdot |X|^{r\left(1 - \frac{1}{r}\right)}\right]
    = \mathbb{E}|X|^r &lt; \infty.
\end{align*}</span></p>
</dd>
</dl>
<p><span class="blank"></span></p>
<p>进一步，我们考虑收敛速率。设 <span class="tex-math">\mathbb{E}X = 0</span>，<span class="tex-math">X, X_1, \dots, X_n, \dots</span> i.i.d.：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\mathbb{E}|X| &lt; \infty \implies S_n = o(n)\ \text{a.s.}</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\mathbb{E}|X|^r &lt; \infty,\ 1 &lt; r &lt; 2 \implies S_n = o(n^{1/r})\ \text{a.s.}</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\mathbb{E}X^2 &lt; \infty \implies S_n \overset{d}{=} O(\sqrt{n})</span>（CLT）。</p>
</dd>
</dl>
<p>(1) 当 <span class="tex-math">\mathbb{E}X^2 &lt; \infty</span> 时，对任意 <span class="tex-math">\varepsilon &gt; 0</span>，有如下推导链： <span class="tex-math tex-display">\begin{gathered}
  \frac{S_n}{\sqrt{n(\log n)^{1+\varepsilon}}} \xrightarrow{\text{a.s.}} 0 \\
  \Big\Uparrow\ \text{Kronecker 引理} \\
  \sum_{n} \frac{X_n}{\sqrt{n(\log n)^{1+\varepsilon}}} \quad \text{a.s. 收敛} \\
  \Big\Uparrow \\
  \sum_{n} \frac{\mathbb{E}X_n^2}{n(\log n)^{1+\varepsilon}} &lt; \infty.
\end{gathered}</span></p>
<p>(2) <strong>Hartman–Wintner 重对数律</strong>：设 <span class="tex-math">\mathbb{E}X = 0</span>，<span class="tex-math">\mathbb{E}X^2 = \sigma^2 &lt; \infty</span>，则 <span class="tex-math tex-display">\limsup_{n \to \infty} \frac{S_n}{\sqrt{2 n \log\log n}} = \sigma \quad \text{a.s.}</span> （注：原笔记此处漏写根号内系数 <span class="tex-math">2</span>；证明见林正炎的书。）</p>
<p>从而 <span class="tex-math tex-display">\limsup_{n \to \infty} \frac{S_n}{\sqrt{n}} = \infty \quad \text{a.s.}, \qquad
  \liminf_{n \to \infty} \frac{S_n}{\sqrt{n}} = -\infty \quad \text{a.s.}, \qquad
  \liminf_{n \to \infty} \left|\frac{S_n}{\sqrt{n}}\right| = 0 \quad \text{a.s.}</span> （后一式因 <span class="tex-math">\left|\frac{S_{n+1}}{\sqrt{n+1}} - \frac{S_n}{\sqrt{n}}\right| \le \frac{|S_n|}{n^{3/2}} + \frac{|X_{n+1}|}{\sqrt{n+1}} \to 0\ \text{a.s.}</span>，用下极限定义即得。） <span class="tex-math">\square</span></p>
<p><strong>定理</strong> 设 <span class="tex-math">\{X_n\}</span> 独立，<span class="tex-math">\{g_n(x)\}</span> 为正值偶函数序列，在 <span class="tex-math">x &gt; 0</span> 时不减，且满足以下条件之一：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">x &gt; 0</span> 时，<span class="tex-math">\dfrac{g_n(x)}{x}</span> 不增；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">x &gt; 0</span> 时，<span class="tex-math">\dfrac{x}{g_n(x)}</span>，<span class="tex-math">\dfrac{g_n(x)}{x^2}</span> 不增。</p>
</dd>
</dl>
<p>若存在 <span class="tex-math">a_n \uparrow \infty</span>，s.t. <span class="tex-math tex-display">\sum_{n} \frac{\mathbb{E}[g_n(X_n)]}{g_n(a_n)} &lt; \infty,</span> 且在 <span class="tex-math">g_n(x)</span> 满足 (2) 时有 <span class="tex-math">\mathbb{E}X_n = 0</span>，则 <span class="tex-math">\dfrac{S_n}{a_n} \to 0\ \text{a.s.}</span>。</p>
<p><strong>证明：</strong> 只须证 <span class="tex-math">\sum_{n} \frac{X_n}{a_n}</span> a.s. 收敛，由三级数定理这等价于：</p>
<dl class="exam-list">
<dt><span>①</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=1}^{\infty} \mathbb{P}(|X_n| &gt; a_n) &lt; \infty</span>；</p>
</dd>
<dt><span>②</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=1}^{\infty} \mathbb{E}\!\left[\frac{X_n}{a_n} \mathbf{1}_{\{|X_n| \le a_n\}}\right]</span> 收敛；</p>
</dd>
<dt><span>③</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=1}^{\infty} \operatorname{Var}\!\left[\frac{X_n}{a_n} \mathbf{1}_{\{|X_n| \le a_n\}}\right] &lt; \infty</span>。</p>
</dd>
</dl>
<p>对①： <span class="tex-math tex-display">\text{左} \le \sum_{n=1}^{\infty} \mathbb{E}\!\left[\frac{g_n(X_n)}{g_n(a_n)} \mathbf{1}_{\{|X_n| &gt; a_n\}}\right] &lt; \infty.</span></p>
<p>对③：<span class="tex-math">|x| \le a_n</span> 时，有 <span class="tex-math">\dfrac{x^2}{a_n^2} \le \dfrac{g_n(x)}{g_n(a_n)}</span>，故 <span class="tex-math tex-display">\text{LHS} \le \sum_{n=1}^{\infty} \mathbb{E}\!\left[\frac{X_n^2}{a_n^2} \mathbf{1}_{\{|X_n| \le a_n\}}\right]
  \le \sum_{n} \mathbb{E}\!\left[\frac{g_n(X_n)}{g_n(a_n)}\right] &lt; \infty.</span></p>
<p>对②：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>Case (1)： <span class="tex-math tex-display">\sum_{n} \left|\mathbb{E}\!\left[\frac{X_n}{a_n} \mathbf{1}_{\{|X_n| \le a_n\}}\right]\right|
    \le \sum_{n} \mathbb{E}\!\left[\frac{|X_n|}{a_n} \mathbf{1}_{\{|X_n| \le a_n\}}\right]
    \le \sum_{n} \mathbb{E}\!\left[\frac{g_n(X_n)}{g_n(a_n)}\right] &lt; \infty.</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>Case (2)：因 <span class="tex-math">\mathbb{E}X_n = 0</span>，有 <span class="tex-math tex-display">\begin{align*}
    \sum_{n} \left|\mathbb{E}\!\left[\frac{X_n}{a_n} \mathbf{1}_{\{|X_n| \le a_n\}}\right]\right|
    &amp;= \sum_{n} \left|\mathbb{E}\!\left[\frac{X_n}{a_n} \mathbf{1}_{\{|X_n| &gt; a_n\}}\right]\right| \\
    &amp;\le \sum_{n} \mathbb{E}\!\left[\frac{|X_n|}{a_n} \mathbf{1}_{\{|X_n| &gt; a_n\}}\right]
    \le \sum_{n} \mathbb{E}\!\left[\frac{g_n(X_n)}{g_n(a_n)}\right] &lt; \infty.
\end{align*}</span></p>
</dd>
</dl>
</div>

### Lévy 不等式，Hoeffding 不等式

<div class="exam-body" v-pre>
<h5 id="lévy-不等式">1. Lévy 不等式</h5>
<p>设 <span class="tex-math">\{X_k\}</span> 独立，则 <span class="tex-math">\forall x &gt; 0</span>，有 <span class="tex-math tex-display">\mathbb{P}\!\left(\max_{1 \le k \le n} \bigl(S_k + \underbrace{m(S_n - S_k)}_{\text{中位数}}\bigr) &gt; x\right) \le 2 \mathbb{P}(S_n &gt; x),</span> <span class="tex-math tex-display">\mathbb{P}\!\left(\max_{1 \le k \le n} \left|S_k + m(S_n - S_k)\right| &gt; x\right) \le 2 \mathbb{P}(|S_n| &gt; x).</span></p>
<p><strong>证明：</strong> 令 <span class="tex-math">T = \inf\{k : S_k + m(S_n - S_k) &gt; x\}</span>，则 <span class="tex-math tex-display">\begin{align*}
  \text{LHS} = \mathbb{P}(T \le n) &amp;= \sum_{k=1}^{n} \mathbb{P}(T = k) \\
  &amp;\le \sum_{k=1}^{n} \mathbb{P}(T = k) \cdot 2 \mathbb{P}\bigl(S_n - S_k \ge m(S_n - S_k)\bigr) \\
  &amp;= 2 \sum_{k=1}^{n} \mathbb{P}\bigl(T = k,\ S_n - S_k \ge m(S_n - S_k)\bigr) \\
  &amp;\le 2 \sum_{k=1}^{n} \mathbb{P}(T = k,\ S_n &gt; x) \le 2 \mathbb{P}(S_n &gt; x) = \text{RHS}.
\end{align*}</span></p>
<p><strong>推论</strong> 当 <span class="tex-math">\mathbb{E}X_k^2 &lt; \infty</span>，<span class="tex-math">\mathbb{E}X_k = 0</span> 时，有 <span class="tex-math tex-display">\mathbb{P}\!\left(\max_{1 \le k \le n} S_k \ge x\right)
  \le 2 \mathbb{P}\!\left(S_n &gt; x - \sqrt{2 \sum_{k=1}^{n} \mathbb{E}X_k^2}\right).</span></p>
<p><strong>证明：</strong> 只须证 <span class="tex-math">|m(S_n - S_k)| \le \sqrt{2 \sum_{j=1}^{n} \mathbb{E}X_j^2}</span>。这等价于 <span class="tex-math tex-display">\mathbb{P}\!\left(|S_n - S_k| \ge \sqrt{2 \sum_{j=1}^{n} \mathbb{E}X_j^2}\right) \le \frac{1}{2},</span> 而这由 Chebyshev 不等式可得。</p>
<h5 id="应用">应用</h5>
<p>设 <span class="tex-math">\{X_n\}</span> 独立，则 <span class="tex-math">S_n \xrightarrow{\mathbb{P}} S \iff S_n \xrightarrow{\text{a.s.}} S</span>。</p>
<p><strong>证明：</strong> (<span class="tex-math">\Rightarrow</span>) 由 <span class="tex-math">S_n \xrightarrow{\mathbb{P}} S</span>，存在子列 <span class="tex-math">\{n_k\}</span> 使得 <span class="tex-math tex-display">\mathbb{P}\!\left(|S_n - S_{n_k}| &gt; 2^{-k}\right) &lt; 2^{-k}, \qquad \forall n &gt; n_k.</span> 由 Borel–Cantelli 引理，<span class="tex-math">\mathbb{P}\!\left(|S_{n_{k+1}} - S_{n_k}| &gt; 2^{-k}\ \text{i.o.}\right) = 0 \implies S_{n_k} \to S\ \text{a.s.}</span>。又 <span class="tex-math tex-display">\sum_{k} \mathbb{P}\!\left(\max_{n_k \le n &lt; n_{k+1}} \left|S_n - S_{n_k} + m(S_{n_{k+1}} - S_n)\right| &gt; 2^{-k}\right)
  \overset{\text{L\'evy 不等式}}{\le} 2 \sum_{k} \mathbb{P}\!\left(|S_{n_{k+1}} - S_{n_k}| &gt; 2^{-k}\right) &lt; \infty.</span> 由 Borel–Cantelli 引理， <span class="tex-math tex-display">\max_{n_k \le n &lt; n_{k+1}} \left|S_n - S_{n_k} + m(S_{n_{k+1}} - S_n)\right| \to 0 \quad \text{a.s.}</span> 若有 <span class="tex-math">m(S_{n_{k+1}} - S_n) \to 0</span>，即有 <span class="tex-math">S_n \xrightarrow{\text{a.s.}} S</span>。而由 <span class="tex-math">S_n \xrightarrow{\mathbb{P}} S</span>， <span class="tex-math tex-display">\forall \varepsilon &gt; 0,\qquad \max_{n_k \le n &lt; n_{k+1}} \mathbb{P}\!\left(|S_{n_{k+1}} - S_n| &gt; \varepsilon\right) \to 0 \quad (k \to \infty).</span> 因此 <span class="tex-math">\exists k_0</span>，当 <span class="tex-math">k &gt; k_0</span> 时，<span class="tex-math">\mathbb{P}\!\left(|S_{n_{k+1}} - S_n| &gt; \varepsilon\right) &lt; \frac{1}{2} \implies |m(S_{n_{k+1}} - S_n)| &lt; \varepsilon</span>，<span class="tex-math">\forall \varepsilon &gt; 0</span>。故极限只有为 <span class="tex-math">0</span>。</p>
<p><strong>命题</strong> 设 <span class="tex-math">\{X_n\}</span> 独立，则 <span class="tex-math tex-display">\frac{S_n}{n} \xrightarrow{\text{a.s.}} 0 \iff
  \begin{cases}
    \dfrac{S_{2^n}}{2^n} \to 0 \quad \text{a.s.}, \\[8pt]
    \dfrac{S_n}{n} \xrightarrow{\mathbb{P}} 0.
  \end{cases}</span></p>
<p><strong>证明：</strong> 由 Lévy 不等式， <span class="tex-math tex-display">\sum_{k} \mathbb{P}\!\left(\max_{2^k \le n &lt; 2^{k+1}} \left|(S_n - S_{2^k}) + m(S_{2^{k+1}} - S_n)\right| \ge 2^k \varepsilon\right)
  \le 2 \sum_{k} \mathbb{P}\!\left(|S_{2^{k+1}} - S_{2^k}| \ge 2^k \varepsilon\right) &lt; \infty.</span> 由 Borel–Cantelli 引理， <span class="tex-math tex-display">\frac{\max_{2^k \le n &lt; 2^{k+1}} \left|S_n - S_{2^k} + m(S_{2^{k+1}} - S_n)\right|}{2^k} \xrightarrow{\text{a.s.}} 0.</span> 故只需证：<span class="tex-math">\dfrac{m(S_{2^{k+1}} - S_n)}{2^k} \to 0</span>（对 <span class="tex-math">2^k \le n &lt; 2^{k+1}</span> 一致成立）。</p>
<p>而 <span class="tex-math tex-display">\mathbb{P}\!\left(|S_{2^{k+1}} - S_n| &gt; 2^k \varepsilon\right)
  \le \mathbb{P}\!\left(|S_{2^{k+1}}| &gt; 2^k \cdot \frac{\varepsilon}{2}\right)
  + \mathbb{P}\!\left(|S_n| &gt; 2^k \cdot \frac{\varepsilon}{2}\right)
  &lt; \frac{1}{2}</span> （因 <span class="tex-math">\frac{S_k}{k} \xrightarrow{\mathbb{P}} 0</span>，充分大时有 <span class="tex-math">\mathbb{P}\!\left(|S_k| &gt; \frac{k\varepsilon}{4}\right) &lt; \frac{1}{4}</span>），证毕。</p>
<p><strong>定理（Hoeffding 不等式）</strong> 设 <span class="tex-math">\{X_i\}</span> 独立，<span class="tex-math">\mathbb{P}(X_i \in [a_i, b_i]) = 1</span>，<span class="tex-math">\forall x &gt; 0</span>，有 <span class="tex-math tex-display">\mathbb{P}(S_n - \mathbb{E}S_n \ge x n) \le \exp\left\{-\frac{2 n^2 x^2}{\sum_{i=1}^{n} (b_i - a_i)^2}\right\}.</span></p>
<p><strong>证明：</strong> 不妨设 <span class="tex-math">\mathbb{E}S_n = 0</span>（<span class="tex-math">\mathbb{E}X_i = 0</span>）。<span class="tex-math">\forall t &gt; 0</span>， <span class="tex-math tex-display">\mathbb{P}(S_n \ge x n)
  = \mathbb{P}\!\left(\mathrm{e}^{t S_n} \ge \mathrm{e}^{t n x}\right)
  \le \mathrm{e}^{-t n x} \mathbb{E}\!\left[\mathrm{e}^{t S_n}\right]
  = \mathrm{e}^{-t n x} \prod_{i=1}^{n} \mathbb{E}\!\left[\mathrm{e}^{t X_i}\right].</span> 对任意 <span class="tex-math">x \in [a_i, b_i]</span>，记 <span class="tex-math">x = \gamma b_i + (1 - \gamma)a_i</span>（其中 <span class="tex-math">\gamma = \frac{x - a_i}{b_i - a_i}</span>），由指数函数的凸性得 <span class="tex-math tex-display">\begin{align*}
  \mathrm{e}^{t x} &amp;= \mathrm{e}^{t(\gamma b_i + (1-\gamma)a_i)} \\
  &amp;\le \gamma \mathrm{e}^{t b_i} + (1 - \gamma) \mathrm{e}^{t a_i} \\
  &amp;= \frac{x - a_i}{b_i - a_i} \mathrm{e}^{t b_i} + \frac{b_i - x}{b_i - a_i} \mathrm{e}^{t a_i}.
\end{align*}</span> 取期望并利用 <span class="tex-math">\mathbb{E}X_i = 0</span>，记 <span class="tex-math">\theta = -\dfrac{a_i}{b_i - a_i}</span>，得 <span class="tex-math tex-display">\begin{align*}
  \mathbb{E}\mathrm{e}^{t X_i}
  &amp;\le \frac{-a_i}{b_i - a_i} \mathrm{e}^{t b_i} + \frac{b_i}{b_i - a_i} \mathrm{e}^{t a_i} \\
  &amp;= \left(1 - \theta + \theta \mathrm{e}^{t(b_i - a_i)}\right) \mathrm{e}^{-\theta t (b_i - a_i)}.
\end{align*}</span> 令 <span class="tex-math">g(u) = \log\!\left((1 - \theta + \theta \mathrm{e}^u)\mathrm{e}^{-\theta u}\right)</span>，则 <span class="tex-math">g(0) = g'(0) = 0</span>，<span class="tex-math">g''(u) \le \frac{1}{4}</span>，故 <span class="tex-math">g(u) \le \frac{u^2}{8}</span>。因此 <span class="tex-math tex-display">\mathbb{E}\mathrm{e}^{t X_i} \le \exp\left\{\frac{t^2}{8}(b_i - a_i)^2\right\},</span> 从而 <span class="tex-math tex-display">\mathbb{P}(S_n \ge n x) \le \exp\left\{-t n x + \frac{t^2}{8} \sum_{i=1}^{n} (b_i - a_i)^2\right\}.</span> 取 <span class="tex-math">t = \dfrac{4 n x}{\sum_{i=1}^{n} (b_i - a_i)^2}</span>，即得 <span class="tex-math tex-display">\mathbb{P}(S_n \ge n x) \le \exp\left\{-\frac{2 n^2 x^2}{\sum_{i=1}^{n} (b_i - a_i)^2}\right\}. </span></p>
</div>

## 中心极限定理

### 回顾

<div class="exam-body" v-pre>
<h5 id="recall">Recall</h5>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">X_n \xrightarrow{d} X \iff F_n \xrightarrow{d} F \iff \forall x \in C(F),\ F_n(x) \to F(x)</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>Skorohod 嵌入</strong>：<span class="tex-math">F_n \Rightarrow F_\infty</span>，则存在 <span class="tex-math">(\tilde{\Omega}, \tilde{\mathcal{F}}, \tilde{\mathbb{P}})</span> 上的随机变量 <span class="tex-math">Y_n</span>，s.t. <span class="tex-math">Y_n \xrightarrow{\text{a.s.}} Y_\infty</span>，且 <span class="tex-math">Y_n \sim F_n</span>。</p>
<p><strong>注</strong> 不考虑 r.v. 之间的关系时，a.s. 与依分布收敛几乎一样。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">X_n \xrightarrow{d} X_\infty \iff \forall f \in C_b(\mathbb{R}),\ \mathbb{E}[f(X_n)] \to \mathbb{E}[f(X_\infty)] \iff \forall f \in C_b(\mathbb{R}),\ \int f(x) \,\mathrm{d}F_n \to \int f(x) \,\mathrm{d}F_\infty</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">X_n \xrightarrow{\mathbb{P}} X \implies X_n \xrightarrow{d} X</span>；<span class="tex-math">X_n \xrightarrow{d} c \iff X_n \xrightarrow{\mathbb{P}} c</span>。从而可以用 ch.f. 证 WLLN。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>Slutsky 定理</strong>：若 <span class="tex-math">X_n \xrightarrow{d} X</span>，<span class="tex-math">Y_n \xrightarrow{\mathbb{P}} b</span>，<span class="tex-math">Z_n \xrightarrow{\mathbb{P}} c</span>，则 <span class="tex-math">X_n Y_n + Z_n \xrightarrow{d} b X + c</span>。</p>
</dd>
</dl>
<p><strong>例</strong> 设 <span class="tex-math">X, X_1, X_2, \dots</span> i.i.d.，<span class="tex-math">\mathbb{E}X = 0</span>，<span class="tex-math">\operatorname{Var}X &lt; \infty</span>，则 <span class="tex-math tex-display">\frac{X_1 + \cdots + X_n}{\sqrt{X_1^2 + \cdots + X_n^2}} \xrightarrow{d} N(0, 1).</span></p>
<p><strong>证明：</strong> <span class="tex-math tex-display">\frac{X_1 + \cdots + X_n}{\sqrt{X_1^2 + \cdots + X_n^2}}
  = \underset{\substack{\downarrow\, d \\[1pt] N(0,1)}}{\frac{X_1 + \cdots + X_n}{\sqrt{n \operatorname{Var}X}}}
  \cdot \underset{\substack{\downarrow \\[1pt] 1}}{\frac{\sqrt{n \operatorname{Var}X}}{\sqrt{X_1^2 + \cdots + X_n^2}}}
  \xrightarrow[d]{\text{Slutsky}} N(0, 1). </span></p>
<p><strong>定理（Helly Selection Thm）</strong> 设 <span class="tex-math">\{F_n\}</span> 为 d.f.，则存在子列 <span class="tex-math">\{F_{n_k}\}</span> 及单调函数 <span class="tex-math">F</span>，s.t. <span class="tex-math">F_{n_k}(x) \to F(x)</span>，<span class="tex-math">\forall x \in C(F)</span>（又称 <span class="tex-math">F_{n_k}</span> 淡收敛于 <span class="tex-math">F</span>）。</p>
<p><strong>注</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">F</span> 是 d.f. <span class="tex-math">\iff \{F_n\}</span> 一致胎紧 <span class="tex-math">\iff \sup_n \mathbb{P}(|X_n| &gt; u) \to 0</span> as <span class="tex-math">u \to \infty</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">F_n \xrightarrow{d} F \iff \begin{cases} \text{任一收敛子列的极限相同，} \\ \{F_n\}\ \text{一致胎紧。} \end{cases}</span></p>
</dd>
</dl>
<p><strong>定理（矩方法）</strong> 设 <span class="tex-math">F</span> 的任意阶矩都存在，且 <span class="tex-math">F</span> 可由矩唯一确定。设 <span class="tex-math">X_n</span> 为 r.v.，满足 <span class="tex-math">\mathbb{E}X_n^m \to \int x^m \,\mathrm{d}F</span>，<span class="tex-math">\forall m \in \mathbb{N}</span>，则 <span class="tex-math">X_n \xrightarrow{d} F</span>。</p>
<p><strong>证明：</strong> 由 Helly 选择定理，<span class="tex-math">\forall</span> 子列 <span class="tex-math">\{n_k\}</span>，<span class="tex-math">\exists \{n_{k_l}\} \subset \{n_k\}</span> 以及不减函数 <span class="tex-math">G</span>（右连），s.t. <span class="tex-math">X_{n_{k_l}} \xrightarrow{v} G</span>。</p>
<p>① <span class="tex-math">G</span> 为 d.f.。因 <span class="tex-math tex-display">\sup_{n} \mathbb{P}(|X_n| \ge M) \le \frac{1}{M^2} \sup_{n} \mathbb{E}X_n^2 \to 0 \quad (M \to \infty),</span> 故 <span class="tex-math">\{X_n\}</span> 一致胎紧（<span class="tex-math">G</span> 为 d.f.），因此 <span class="tex-math">X_{n_{k_l}} \xrightarrow{d} G</span>。</p>
<p>② <span class="tex-math">G = F</span>。因 <span class="tex-math tex-display">\left.
  \begin{array}{l}
    X_{n_{k_l}} \xrightarrow{d} G, \\
    \{X_{n_{k_l}}^m\}\ \text{一致可积}
  \end{array}
  \right\}
  \implies \mathbb{E}X_{n_{k_l}}^m \to \int x^m \,\mathrm{d}G.</span> 从而 <span class="tex-math">\int x^m \,\mathrm{d}G = \int x^m \,\mathrm{d}F</span>，<span class="tex-math">\forall m</span>，故 <span class="tex-math">F = G</span>。</p>
<p><strong>注</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">N(0, 1)</span> 可由矩唯一确定；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>有些分布不能。</p>
</dd>
</dl>
<p><strong>例</strong> 设 <span class="tex-math">X_p</span> 表示参数为 <span class="tex-math">p</span> 的 Bernoulli 试验中首次成功所需次数，则 <span class="tex-math">p X_p \xrightarrow{d} \mathrm{Exp}(1)</span> as <span class="tex-math">p \to 0</span>。</p>
<p><strong>证明：</strong> 由几何分布，<span class="tex-math">\mathbb{P}(X_p &gt; n) = \mathbb{P}(\text{前 } n \text{ 次都不成功}) = (1 - p)^n</span>。于是对 <span class="tex-math">x &gt; 0</span>， <span class="tex-math tex-display">\mathbb{P}(p X_p \le x) = \mathbb{P}\!\left(X_p \le \left\lfloor \frac{x}{p} \right\rfloor\right)
  = 1 - (1 - p)^{\lfloor x/p \rfloor} \to 1 - \mathrm{e}^{-x} \quad (p \to 0). </span></p>
<p><strong>定理（Scheffé 定理）</strong> 设 <span class="tex-math">X_n</span> 有密度 <span class="tex-math">p_n</span>（<span class="tex-math">1 \le n \le \infty</span>），若 <span class="tex-math">\forall x \in \mathbb{R}</span>，<span class="tex-math">p_n(x) \to p_\infty(x)</span>，则 <span class="tex-math">X_n \xrightarrow{d} X_\infty</span>。</p>
<p><strong>证明：</strong> <span class="tex-math">\forall x \in \mathbb{R}</span>， <span class="tex-math tex-display">\begin{align*}
  |F_n(x) - F_\infty(x)|
  &amp;= \left|\int_{-\infty}^{x} \bigl(p_n(y) - p_\infty(y)\bigr) \,\mathrm{d}y\right| \\
  &amp;\le \int_{-\infty}^{x} |p_n(y) - p_\infty(y)| \,\mathrm{d}y \\
  &amp;\le \int_{-\infty}^{\infty} |p_n(y) - p_\infty(y)| \,\mathrm{d}y \\
  &amp;\overset{|X|=2X^+-X}{=} 2 \int_{-\infty}^{\infty} \bigl(p_\infty(y) - p_n(y)\bigr)^+ \,\mathrm{d}y
  \xrightarrow{\text{DCT}} 0.
\end{align*}</span></p>
<p><strong>例</strong> 设 <span class="tex-math">X_1, X_2, \dots, X_{2n+1}</span> i.i.d. <span class="tex-math">\sim U(0, 1)</span>，<span class="tex-math">V_{n+1}</span> 为第 <span class="tex-math">n+1</span> 个次序统计量，则 <span class="tex-math tex-display">Y_n = (2 V_{n+1} - 1)\sqrt{2n} \xrightarrow{d} N(0, 1).</span></p>
<p><strong>证明：</strong> 由于 <span class="tex-math tex-display">\mathbb{P}\!\left(V_{n+1} \in (x, x + \,\mathrm{d}x)\right) = (2n+1)\binom{2n}{n} x^n (1 - x)^n \,\mathrm{d}x,</span> 故 <span class="tex-math">Y_n</span> 的密度函数为 <span class="tex-math tex-display">\begin{align*}
  p_{Y_n}(x)
  &amp;= p_{V_{n+1}}\!\left(\frac{1}{2} + \frac{x}{2\sqrt{2n}}\right) \cdot \frac{1}{2\sqrt{2n}} \\
  &amp;= (2n+1)\binom{2n}{n} 4^{-n} \left(1 - \frac{x^2}{2n}\right)^n \cdot \frac{1}{2\sqrt{2n}} \\
  &amp;\xrightarrow{\;\binom{2n}{n} \sim \frac{4^n}{\sqrt{n\pi}}\;} \frac{1}{\sqrt{2\pi}} \mathrm{e}^{-\frac{x^2}{2}}.
\end{align*}</span> 由 Scheffé 定理即得结论。</p>
<p><strong>定理（Portmanteau 定理）</strong> 设 <span class="tex-math">X_\infty, X_n</span> 为 r.v.，则以下命题等价：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">X_n \xrightarrow{d} X_\infty</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\forall</span> 开集 <span class="tex-math">G</span>，<span class="tex-math">\liminf_{n \to \infty} \mathbb{P}(X_n \in G) \ge \mathbb{P}(X_\infty \in G)</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\forall</span> 闭集 <span class="tex-math">F</span>，<span class="tex-math">\limsup_{n \to \infty} \mathbb{P}(X_n \in F) \le \mathbb{P}(X_\infty \in F)</span>；</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\forall</span> Borel 集 <span class="tex-math">E</span>，若 <span class="tex-math">\mathbb{P}(X_\infty \in \partial E) = 0</span>，则 <span class="tex-math">\lim_{n \to \infty} \mathbb{P}(X_n \in E)</span> 存在且等于 <span class="tex-math">\mathbb{P}(X_\infty \in E)</span>。</p>
</dd>
</dl>
</div>

### 特征函数与中心极限定理

<div class="exam-body" v-pre>
<p>特征函数一般仅对 r.v. 有用。</p>
<p><strong>命题</strong> 设 <span class="tex-math">\varphi(t) = \mathbb{E}[\mathrm{e}^{\mathrm{i}t X}]</span>，则：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">|\varphi(t)| \le 1 = \varphi(0)</span>，<span class="tex-math">\varphi(-t) = \overline{\varphi(t)}</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\varphi</span> 一致连续；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>非负定：<span class="tex-math">\forall (t_1, \dots, t_n) \in \mathbb{R}^n</span>，<span class="tex-math">\lambda_1, \dots, \lambda_n \in \mathbb{C}</span>，有 <span class="tex-math tex-display">\sum_{k=1}^{n} \sum_{j=1}^{n} \varphi(t_k - t_j) \lambda_k \overline{\lambda_j} \ge 0;</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\varphi_{a X + b}(t) = \mathrm{e}^{\mathrm{i}t b} \varphi_X(a t)</span>；</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>若 <span class="tex-math">X, Y</span> 独立，则 <span class="tex-math">\varphi_{X+Y}(t) = \varphi_X(t) \varphi_Y(t)</span>；</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>若 <span class="tex-math">f, g</span> 为 ch.f.，则 <span class="tex-math">f g</span> 也是 ch.f.；从而 <span class="tex-math">f</span> 为 ch.f. <span class="tex-math">\implies |f|^2</span> 为 ch.f.（若 <span class="tex-math">X, X'</span> i.i.d.，则 <span class="tex-math">X - X'</span> 的 ch.f. 为 <span class="tex-math">|f|^2</span>）；</p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p>若 <span class="tex-math">\{f_i\}_{i=1}^n</span> 为 ch.f.，<span class="tex-math">\{c_i\}_{i=1}^n \subset \mathbb{R}^+</span> 且 <span class="tex-math">\sum_{i=1}^{n} c_i = 1</span>，则 <span class="tex-math">\sum_{i=1}^{n} c_i f_i</span> 为 ch.f.，对应于 <span class="tex-math">\sum_{i=1}^{n} c_i F_i(x)</span>（d.f.），可推广；</p>
</dd>
<dt><span>(8)</span></dt>
<dd>
<p>设 <span class="tex-math">X</span> 的 ch.f. 为 <span class="tex-math">\varphi</span>，则 <span class="tex-math">\varphi</span> 为实函数 <span class="tex-math">\iff X</span> 对称。</p>
</dd>
</dl>
<h5 id="举例">举例</h5>
<p>常见分布的密度函数（pdf）与特征函数（ch.f.）：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: left;">分布</th>
<th style="text-align: left;">pdf</th>
<th style="text-align: left;">ch.f.</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><span class="tex-math">U(-a, a)</span></td>
<td style="text-align: left;"><span class="tex-math">\dfrac{1}{2a}</span></td>
<td style="text-align: left;"><span class="tex-math">\dfrac{\sin(a t)}{a t}</span></td>
</tr>
<tr>
<td style="text-align: left;">三角形分布</td>
<td style="text-align: left;"><span class="tex-math">\dfrac{a - |x|}{a^2}</span></td>
<td style="text-align: left;"><span class="tex-math">a = 1</span> 时，<span class="tex-math">\dfrac{2(1 - \cos t)}{t^2}</span></td>
</tr>
<tr>
<td style="text-align: left;">正态分布</td>
<td style="text-align: left;"><span class="tex-math">\dfrac{1}{\sqrt{2\pi}\sigma} \mathrm{e}^{-\frac{(x-\mu)^2}{2\sigma^2}}</span></td>
<td style="text-align: left;">（原件留空）</td>
</tr>
<tr>
<td style="text-align: left;">Cauchy 分布</td>
<td style="text-align: left;"><span class="tex-math">p(x) = \dfrac{a}{\pi\bigl(a^2 + (x - b)^2\bigr)}</span></td>
<td style="text-align: left;">（原件留空）</td>
</tr>
<tr>
<td style="text-align: left;">Pólya 分布</td>
<td style="text-align: left;"><span class="tex-math">p(x) = \dfrac{1 - \cos x}{\pi x^2}</span></td>
<td style="text-align: left;"><span class="tex-math">(1 - |t|)^+</span></td>
</tr>
</tbody>
</table>
</div>
<p><strong>定理（Parseval 等式）</strong> 设 <span class="tex-math">X \sim F_X</span>（特征函数 <span class="tex-math">f_X</span>），<span class="tex-math">Y \sim F_Y</span>（特征函数 <span class="tex-math">f_Y</span>），则 <span class="tex-math tex-display">\int f_X \,\mathrm{d}F_Y = \int f_Y \,\mathrm{d}F_X.</span></p>
<p><strong>证明：</strong> 不妨设 <span class="tex-math">X, Y</span> 独立，则 <span class="tex-math tex-display">\mathbb{E}[\mathrm{e}^{\mathrm{i}X Y}]
  = \mathbb{E}\!\left[\mathbb{E}\!\left[\mathrm{e}^{\mathrm{i}X Y} \mid X\right]\right]
  = \mathbb{E}[f_Y(X)]
  = \int f_Y(x) \,\mathrm{d}F_X(x)
  = \int f_X(y) \,\mathrm{d}F_Y(y). </span></p>
<p>若 <span class="tex-math">Y \sim N(0, \sigma^2)</span>，由 Parseval 等式即有 <span class="tex-math tex-display">\int f_X(t) \frac{1}{\sqrt{2\pi\sigma^2}} \mathrm{e}^{-\frac{t^2}{2\sigma^2}} \,\mathrm{d}t
  = \int \mathrm{e}^{-\frac{\sigma^2 x^2}{2}} \,\mathrm{d}F_X(x).</span> 若 <span class="tex-math">X \sim F</span>（d.f.），<span class="tex-math">Y \sim p</span>（pdf）且独立，则 <span class="tex-math">X + Y</span> 有密度函数 <span class="tex-math">p * \,\mathrm{d}F</span>。</p>
<p>设 <span class="tex-math">Z \sim N(0, 1)</span> 与 <span class="tex-math">X</span> 独立，则 <span class="tex-math tex-display">p_{X + \frac{Z}{\sigma}}(0)
  = \int \frac{\mathrm{e}^{-\frac{\sigma^2 x^2}{2}}}{\sqrt{2\pi}/\sigma} \,\mathrm{d}F_X(x)
  = \frac{1}{2\pi} \int f_X(t) \mathrm{e}^{-\frac{t^2}{2\sigma^2}} \,\mathrm{d}t.</span></p>
<h5 id="ch.f.-唯一性">ch.f. 唯一性</h5>
<p>由上式即得 <span class="tex-math tex-display">p_{X + \frac{Z}{\sigma}}(x) = p_{X - x + \frac{Z}{\sigma}}(0)
  = \frac{1}{2\pi} \int f_X(t) \mathrm{e}^{-\mathrm{i}t x} \mathrm{e}^{-\frac{t^2}{2\sigma^2}} \,\mathrm{d}t.</span></p>
<dl class="exam-list">
<dt><span>①</span></dt>
<dd>
<p><span class="tex-math">f_X(t) = f_Y(t) \implies X \overset{d}{=} Y</span>。 <span class="tex-math">\square</span></p>
</dd>
<dt><span>②</span></dt>
<dd>
<p><span class="tex-math">\forall g \in C_b(\mathbb{R})</span>，<span class="tex-math">\mathbb{E}g(X) = \lim_{\sigma \to \infty} \mathbb{E}g\!\left(X + \frac{Z}{\sigma}\right)</span>。 <span class="tex-math">\square</span></p>
</dd>
</dl>
<p>设 <span class="tex-math">\int |f_X(t)| \,\mathrm{d}t &lt; \infty</span>，则 <span class="tex-math tex-display">\frac{1}{2\pi} \int f_X(t) \mathrm{e}^{-\mathrm{i}t x} \mathrm{e}^{-\frac{t^2}{2\sigma^2}} \,\mathrm{d}t
  \xrightarrow{\text{DCT}} \frac{1}{2\pi} \int f_X(t) \mathrm{e}^{-\mathrm{i}t x} \,\mathrm{d}t =: p(x).</span> <span class="tex-math">\forall</span> 有界区间 <span class="tex-math">I</span>， <span class="tex-math tex-display">\mathbb{P}(X \in I) = \lim_{\sigma \to \infty} \mathbb{P}\!\left(X + \frac{Z}{\sigma} \in I\right)
  \overset{\text{DCT}}{=} \int_I p(x) \,\mathrm{d}x.</span> 因此，若 <span class="tex-math">\int |f_X(t)| \,\mathrm{d}t &lt; \infty</span>，则 <span class="tex-math">X</span> 有密度函数 <span class="tex-math">p(x) = \dfrac{1}{2\pi} \int f_X(t) \mathrm{e}^{-\mathrm{i}t x} \,\mathrm{d}t</span>。</p>
<p>即 <span class="tex-math">\text{ch.f.} \in L^1 \implies \text{pdf exists}</span>。 <span class="tex-math">\square</span></p>
<h5 id="lévy-反演公式">Lévy 反演公式</h5>
<p><span class="tex-math">\forall x_1 &lt; x_2</span>， <span class="tex-math tex-display">P_X\bigl((x_1, x_2)\bigr) + \frac{1}{2} \mathbb{P}(\{x_1\}) + \frac{1}{2} \mathbb{P}(\{x_2\})
  = \lim_{T \to \infty} \frac{1}{2\pi} \int_{-T}^{T} \frac{\mathrm{e}^{-\mathrm{i}t x_1} - \mathrm{e}^{-\mathrm{i}t x_2}}{\mathrm{i}t} f_X(t) \,\mathrm{d}t. \qquad \square</span></p>
<h5 id="特征函数与矩">特征函数与矩</h5>
<p><span class="tex-math">\varphi(t)</span> 不一定可微。</p>
<p>若 <span class="tex-math">\mathbb{E}|X|^k &lt; \infty</span>，则 <span class="tex-math tex-display">f(t) = \mathbb{E}\mathrm{e}^{\mathrm{i}t X} = \sum_{j=0}^{k} \frac{\mathrm{i}^j}{j!} t^j \mathbb{E}X^j + o(|t|^k).</span></p>
<p><strong>证明：</strong> 利用不等式 <span class="tex-math">\left|\mathrm{e}^{\mathrm{i}x} - \sum_{m=0}^{n} \frac{(\mathrm{i}x)^m}{m!}\right| \le \min\left\{\frac{|x|^{n+1}}{(n+1)!},\ \frac{2 |x|^n}{n!}\right\}</span>，有 <span class="tex-math tex-display">\begin{align*}
  \left|f(t) - \sum_{j=0}^{k} \frac{\mathrm{i}^j}{j!} t^j \mathbb{E}X^j\right|
  &amp;\le \mathbb{E}\left|\mathrm{e}^{\mathrm{i}t X} - \sum_{m=0}^{k} \frac{(\mathrm{i}t X)^m}{m!}\right| \\
  &amp;\le \mathbb{E}\min\left\{\frac{|t X|^{k+1}}{(k+1)!},\ \frac{2 |t X|^k}{k!}\right\} \\
  &amp;= \frac{|t|^k}{(k+1)!} \mathbb{E}\!\left[|X|^k \min\bigl\{|t X|,\ 2(k+1)\bigr\}\right] \\
  &amp;= o(|t|^k) \quad (t \to 0).
\end{align*}</span></p>
<p>特别地（<span class="tex-math">k = 2</span>）， <span class="tex-math tex-display">f(t) = 1 + \mathbb{E}[\mathrm{i}t X] - \frac{t^2}{2} \mathbb{E}[X^2] + o(t^2).</span></p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>若 <span class="tex-math">\mathbb{E}|X|^k &lt; \infty</span>，则 <span class="tex-math">f(t)</span> <span class="tex-math">k</span> 阶可导，且 <span class="tex-math">f^{(k)}(t) = \int (\mathrm{i}x)^k \mathrm{e}^{\mathrm{i}t x} \,\mathrm{d}F(x)</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>但：<span class="tex-math">f(t)</span> <span class="tex-math">2k</span> 阶可导 <span class="tex-math">\implies \mathbb{E}|X|^{2k} &lt; \infty</span>；<span class="tex-math">2k+1</span> 阶可导 <span class="tex-math">\implies \mathbb{E}|X|^{2k} &lt; \infty</span>。</p>
</dd>
</dl>
<p><strong>定理（中心极限定理，i.i.d.）</strong> 设 <span class="tex-math">X_1, \dots, X_n</span> i.i.d. <span class="tex-math">\sim X</span>，<span class="tex-math">\mathbb{E}X = 0</span>，<span class="tex-math">\mathbb{E}X^2 = 1</span>，则 <span class="tex-math tex-display">\frac{S_n}{\sqrt{n}} \xrightarrow{d} N(0, 1).</span></p>
<p><strong>证明：</strong> 计算特征函数： <span class="tex-math tex-display">f_X(t) = 1 + \mathbb{E}[\mathrm{i}t X] + \frac{(\mathrm{i}t)^2}{2} \mathbb{E}X^2 + o(t^2) = 1 - \frac{t^2}{2} + o(t^2).</span> 于是 <span class="tex-math tex-display">\mathbb{E}\mathrm{e}^{\mathrm{i}t \frac{S_n}{\sqrt{n}}}
  = \left(\mathbb{E}\exp\!\left\{\mathrm{i}t \frac{X}{\sqrt{n}}\right\}\right)^n
  = \left(1 - \frac{1}{2} \frac{t^2}{n} + o\!\left(\frac{t^2}{n}\right)\right)^n
  \longrightarrow \mathrm{e}^{-\frac{t^2}{2}} \sim N(0, 1).</span> （因 <span class="tex-math">c_n \to c \in \mathbb{C} \implies \left(1 + \frac{c_n}{n}\right)^n \to \mathrm{e}^c</span>，注：check。）</p>
<h5 id="特征函数法">特征函数法</h5>
<p><strong>定理（连续性定理）</strong> 设 <span class="tex-math">X_n \sim f_n</span>（<span class="tex-math">1 \le n \le \infty</span>）。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">X_n \xrightarrow{d} X_\infty</span>，则 <span class="tex-math">f_n(t) \to f_\infty(t)</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若存在函数 <span class="tex-math">f</span> s.t. <span class="tex-math">f_n(t) \to f(t)</span>，<span class="tex-math">\forall t \in \mathbb{R}</span>，且 <span class="tex-math">f</span> 在 <span class="tex-math">0</span> 连续，则存在 r.v. <span class="tex-math">X</span>，使得 <span class="tex-math">X_n \xrightarrow{d} X</span>，且 <span class="tex-math">X</span> 的 ch.f. 为 <span class="tex-math">f</span>。</p>
</dd>
</dl>
<p><strong>证明：</strong> (1) 显然。</p>
<p>(2) 由 Helly 定理，<span class="tex-math">\forall \{n'\} \subset \{n\}</span>，<span class="tex-math">\exists \{n''\} \subset \{n'\}</span> s.t. <span class="tex-math">X_{n''} \xrightarrow{v} F</span>。</p>
<p>① 先证 <span class="tex-math">\{X_n\}</span> 一致胎紧，从而 <span class="tex-math">F</span> 是 d.f.。由截断不等式 <span class="tex-math tex-display">\mathbb{P}\!\left(|X_n| \ge \frac{2}{u}\right) \le \frac{1}{u} \int_{-u}^{u} \bigl(1 - f_{X_n}(t)\bigr) \,\mathrm{d}t,</span> 取 <span class="tex-math">u = 2/r</span> 得 <span class="tex-math tex-display">\limsup_{n \to \infty} \mathbb{P}(|X_n| &gt; r)
  \le \frac{r}{2} \limsup_{n \to \infty} \int_{-\frac{2}{r}}^{\frac{2}{r}} \bigl(1 - f_n(t)\bigr) \,\mathrm{d}t
  \overset{\text{DCT}}{=} \frac{r}{2} \int_{-\frac{2}{r}}^{\frac{2}{r}} \bigl(1 - f(t)\bigr) \,\mathrm{d}t.</span> 因 <span class="tex-math">f(0) = 1</span> 且 <span class="tex-math">f</span> 在 <span class="tex-math">0</span> 处连续，故当 <span class="tex-math">r \to \infty</span> 时右端 <span class="tex-math">\to 0</span>，从而 <span class="tex-math">\{X_n\}</span> 一致胎紧。</p>
<p>② 再证 <span class="tex-math">F</span> 与子列无关。由 <span class="tex-math">X_{n''} \xrightarrow{d} F</span> 及 (1) 知 <span class="tex-math">f_{n''} \to f_\infty</span>（即 <span class="tex-math">f</span>），故 <span class="tex-math">F \sim f_\infty</span> 与 <span class="tex-math">n''</span> 无关。因此 <span class="tex-math">\{X_n\}</span> 任一子列均有弱收敛子列且极限唯一，从而 <span class="tex-math">X_n \xrightarrow{d} X</span>。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">f(t)</span> <span class="tex-math">2k+1</span> 阶可微 <span class="tex-math">\nRightarrow \mathbb{E}|X|^{2k+1} &lt; \infty</span>。</p>
<p><strong>反例</strong>：<span class="tex-math">\mathbb{P}(X = \pm j) = \dfrac{c}{2 j^2 \log j}</span>（<span class="tex-math">j \ge 2</span>），则 <span class="tex-math">\mathbb{E}|X| = \infty</span>，但 <span class="tex-math">f(t)</span> 有导数，即 <span class="tex-math">f'(t)</span> 存在。 <span class="tex-math">\square</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">f</span> <span class="tex-math">2k</span> 阶（原文写作 <span class="tex-math">2k+1</span> 阶）可微 <span class="tex-math">\implies \mathbb{E}|X|^{2k} &lt; \infty</span>。</p>
</dd>
</dl>
<p><strong>证明：</strong> 先证二阶情形（<span class="tex-math">n = 2</span>，原文记作 <span class="tex-math">k = 2</span>）：<span class="tex-math">f''(0)</span> 存在且有限，二阶差分存在，故 <span class="tex-math tex-display">\begin{align*}
  f''(0)
  &amp;= \lim_{h \to 0} \frac{f(h) - 2 f(0) + f(-h)}{h^2} \\
  &amp;= \lim_{h \to 0} \int_{\mathbb{R}} \frac{\mathrm{e}^{\mathrm{i}t h} - 2 + \mathrm{e}^{-\mathrm{i}t h}}{h^2} \,\mathrm{d}F(t) \\
  &amp;= \lim_{h \to 0} \int_{\mathbb{R}} \frac{2 \cos(t h) - 2}{h^2} \,\mathrm{d}F(t).
\end{align*}</span> 由 Fatou 引理， <span class="tex-math tex-display">-f''(0) = \lim_{h \to 0} 2 \int_{\mathbb{R}} \frac{1 - \cos(t h)}{h^2} \,\mathrm{d}F(t)
  \ge \int_{\mathbb{R}} t^2 \,\mathrm{d}F(t) = \mathbb{E}X^2.</span></p>
<p>一般情形 <span class="tex-math">n = 2k</span>，用归纳法。设对 <span class="tex-math">n = 2k - 2</span> 成立，则对 <span class="tex-math">n = 2k</span> 有 <span class="tex-math">\mathbb{E}X^{2k-2} &lt; \infty</span>。令 <span class="tex-math tex-display">G(x) = \frac{1}{\mathbb{E}X^{2k-2}} \int_{-\infty}^{x} y^{2k-2} \,\mathrm{d}F(y)</span> 为 d.f.，其 ch.f. 为 <span class="tex-math tex-display">\psi(t) = \int \mathrm{e}^{\mathrm{i}t x} \,\mathrm{d}G(x)
  = \frac{\int \mathrm{e}^{\mathrm{i}t x} x^{2k-2} \,\mathrm{d}F(x)}{\mathbb{E}X^{2k-2}}
  = \frac{1}{\mathbb{E}X^{2k-2}} (-1)^{k-1} f^{(2k-2)}(t).</span> 因 <span class="tex-math">\psi''(0)</span> 存在且有限，由二阶情形的结论知 <span class="tex-math">G(x)</span> 的二阶矩存在，即 <span class="tex-math tex-display">\int x^2 \,\mathrm{d}G(x) = \frac{1}{\mathbb{E}X^{2k-2}} \int x^{2k} \,\mathrm{d}F(x) &lt; \infty \implies \mathbb{E}X^{2k} &lt; \infty. </span></p>
<p>一定条件下，若 <span class="tex-math">f(t) = \sum_{m=0}^{\infty} \frac{(\mathrm{i}t)^m}{m!} \mathbb{E}X^m</span> 成立，则说明矩方法可以决定特征函数。</p>
<p><strong>定理</strong> 若 <span class="tex-math">\limsup_{n \to \infty} \dfrac{(\mathbb{E}|X|^n)^{1/n}}{n} = r &lt; \infty</span>，则当 <span class="tex-math">|t| &lt; \dfrac{1}{\mathrm{e}r}</span> 时，<span class="tex-math">\forall \theta \in \mathbb{R}</span>，有 <span class="tex-math tex-display">f(t + \theta) = \sum_{n=0}^{\infty} \frac{t^n}{n!} f^{(n)}(\theta).</span></p>
<p><strong>证明：</strong> <span class="tex-math tex-display">\begin{align*}
  \left|f(t + \theta) - \sum_{n=0}^{k-1} \frac{t^n}{n!} f^{(n)}(\theta)\right|
  &amp;= \left|\mathbb{E}\mathrm{e}^{\mathrm{i}(t+\theta)X} - \sum_{n=0}^{k-1} \frac{t^n}{n!} \mathbb{E}\!\left[\mathrm{e}^{\mathrm{i}\theta X} (\mathrm{i}X)^n\right]\right| \\
  &amp;= \left|\mathbb{E}\!\left[\mathrm{e}^{\mathrm{i}\theta X}\left(\mathrm{e}^{\mathrm{i}t X} - \sum_{n=0}^{k-1} \frac{(\mathrm{i}t X)^n}{n!}\right)\right]\right| \\
  &amp;\le \mathbb{E}\frac{|t X|^k}{k!} = |t|^k \frac{\mathbb{E}|X|^k}{k!}.
\end{align*}</span> 当 <span class="tex-math">k</span> 充分大时，<span class="tex-math">(\mathbb{E}|X|^k)^{1/k} \le k(r + \varepsilon)</span>，故上式 <span class="tex-math tex-display">\le |t|^k \frac{\bigl(k(r + \varepsilon)\bigr)^k}{k!} \le \bigl(\mathrm{e}|t| (r + \varepsilon)\bigr)^k.</span> 当 <span class="tex-math">|t| &lt; \frac{1}{\mathrm{e}r}</span> 时，取 <span class="tex-math">\varepsilon</span> 充分小并令 <span class="tex-math">k \to \infty</span> 即得。</p>
<p><strong>定理</strong> 若 <span class="tex-math">\limsup_{n \to \infty} \dfrac{\bigl(\mathbb{E}(X^{2n})\bigr)^{\frac{1}{2n}}}{2n} = r &lt; \infty</span>，则至多存在一个 d.f. <span class="tex-math">F</span> 满足 <span class="tex-math">\mu_n = \int x^n \,\mathrm{d}F(x)</span>。</p>
<p><strong>证明：</strong> 由 Cauchy–Schwarz 不等式，<span class="tex-math">\bigl(\mathbb{E}|X|^{2k+1}\bigr)^2 \le \mathbb{E}|X|^{2k} \cdot \mathbb{E}|X|^{2k+2}</span>，故 <span class="tex-math tex-display">\limsup_{n \to \infty} \frac{(\mathbb{E}|X|^n)^{\frac{1}{n}}}{n} = r &lt; \infty.</span> 当 <span class="tex-math">|t| &lt; \frac{1}{\mathrm{e}r}</span> 时，<span class="tex-math">f(t) = \sum_{n=0}^{\infty} \frac{(\mathrm{i}t)^n}{n!} \mathbb{E}X^n</span>。因此若 <span class="tex-math">\mathbb{E}X^n = \mathbb{E}Y^n</span>（<span class="tex-math">\forall n</span>），则 <span class="tex-math">f_X(t) = f_Y(t)</span> 在 <span class="tex-math">|t| &lt; \frac{1}{\mathrm{e}r} = \text{const}</span> 时成立。对 <span class="tex-math">t \in \mathbb{R}</span>，利用上一定理一次次展开即得 <span class="tex-math">f_X(t) = f_Y(t)</span> 对全体 <span class="tex-math">t \in \mathbb{R}</span> 成立。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>何种分布由矩决定？</p>
<p>正态分布：<span class="tex-math">\mathbb{E}X^{2k} = (2k - 1)!!</span>，故 <span class="tex-math tex-display">\limsup_{n \to \infty} \frac{(\mathbb{E}X^{2n})^{\frac{1}{2n}}}{2n}
    = \lim_{n \to \infty} \frac{1}{2\sqrt{2}\, n} \left(\frac{(2n)!}{n!}\right)^{\frac{1}{2n}} = 0.</span> 因此，<span class="tex-math">X \sim N(0, 1)</span> 且 <span class="tex-math">\mathbb{E}X^n = \mathbb{E}Y^n</span>（<span class="tex-math">\forall n</span>）<span class="tex-math">\implies Y \sim N(0, 1)</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>由矩方法：<span class="tex-math">\mathbb{E}X_n^k \to \mathbb{E}X^k</span>（<span class="tex-math">\forall k</span>，其中 <span class="tex-math">X \sim N(0, 1)</span>）<span class="tex-math">\implies X_n \xrightarrow{d} N(0, 1)</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>设 <span class="tex-math">X, X_n</span> i.i.d.，<span class="tex-math">\mathbb{E}X = 0</span>，<span class="tex-math">\mathbb{E}X^2 = 1</span>，<span class="tex-math">X</span> 的任何阶矩存在，则 <span class="tex-math">\dfrac{S_n}{\sqrt{n}} \xrightarrow{d} N(0, 1)</span>。 <span class="tex-math">\square</span></p>
</dd>
</dl>
<p><span class="blank"></span></p>
<p>由大数定律与中心极限定理知：设 <span class="tex-math">X_n</span> i.i.d.，<span class="tex-math">\mathbb{E}X_n = 0</span>，<span class="tex-math">\operatorname{Var}X_n = 1</span>，则 <span class="tex-math tex-display">\frac{S_n}{n} \xrightarrow{\text{a.s.}} 0, \qquad \frac{S_n}{\sqrt{n}} \xrightarrow{d} N(0, 1).</span> 问：一般地，<span class="tex-math">\dfrac{S_n - a_n}{b_n} \xrightarrow{d}</span> 能否依分布收敛于别的分布？</p>
<p><strong>定理（Type and Law / 律与型定理）</strong> 设 <span class="tex-math">\{a_n\}</span>，<span class="tex-math">\{b_n\}</span> 为常值序列，<span class="tex-math">a_n &gt; 0</span>，<span class="tex-math">\{F_n\}</span> 弱收敛于非退化分布 <span class="tex-math">F(x)</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">F_n(a_n x + b_n) \xrightarrow{d} G(x)</span>，<span class="tex-math">G</span> 非退化，则 <span class="tex-math">G(x) = F(ax + b)</span> 且 <span class="tex-math">a_n \to a</span>，<span class="tex-math">b_n \to b</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">a_n \to a</span>，<span class="tex-math">b_n \to b</span>，则 <span class="tex-math">F_n(a_n x + b_n) \xrightarrow{d} F(ax + b)</span>。</p>
</dd>
</dl>
<p><strong>定理（Lindeberg–Feller CLT）</strong> 对三角阵列 <span class="tex-math">\{X_{n,j}\}_{\substack{1 \le j \le k_n \\ n \ge 1}}</span> 而言，若满足：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\forall n</span>：<span class="tex-math">X_{n,1}, \dots, X_{n,k_n}</span> 独立；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\mathbb{E} X_{n,k} = 0</span>，<span class="tex-math">\forall n, k \in \mathbb{Z}_+</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\sum_{j=1}^{k_n} \mathbb{E} X_{n,j}^2 = 1</span>；</p>
</dd>
<dt><span>(4)<span class="tex-math">^*</span></span></dt>
<dd>
<p><span class="tex-math">\forall \varepsilon&gt; 0</span>，<span class="tex-math">\sum_{k=1}^{k_n} \mathbb{E}\bigl[X_{n,k}^2 \mathbf{1}_{\{|X_{n,k}| \ge \varepsilon\}}\bigr] \to 0</span>，</p>
</dd>
</dl>
<p>则 <span class="tex-math tex-display">\sum_{k=1}^{k_n} X_{n,k} \xrightarrow{d} N(0,1).</span></p>
<p><strong>定理（Lindeberg–Feller）</strong> 在满足独立性、零均值及方差和为 <span class="tex-math">1</span> 的条件下，以下命题等价：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\sum_{k=1}^{k_n} X_{n,k} \xrightarrow{d} N(0,1)</span>，且 <span class="tex-math">\max_{1 \le k \le k_n} \mathbb{E} X_{n,k}^2 \to 0</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\forall \varepsilon&gt; 0</span>，<span class="tex-math">\sum_{k=1}^{k_n} \mathbb{E}\bigl[X_{n,k}^2 \mathbf{1}_{\{|X_{n,k}| \ge \varepsilon\}}\bigr] \to 0</span>。</p>
</dd>
</dl>
<p><strong>推论（Lyapunov）</strong> 若存在 <span class="tex-math">\delta &gt; 0</span> 使得 <span class="tex-math">\sum_{k=1}^{k_n} \mathbb{E} |X_{n,k}|^{2+\delta} \to 0</span>，则 <span class="tex-math">\sum_{k=1}^{k_n} X_{n,k} \xrightarrow{d} N(0,1)</span>。</p>
<p><strong>定理（无穷小 CLT）</strong> 若三角阵列 <span class="tex-math">\{X_{n,k}\}</span> 满足 <span class="tex-math tex-display">\forall \varepsilon&gt; 0, \qquad \lim_{n \to \infty} \max_{k} \mathbb{P}(|X_{n,k}| &gt; \varepsilon) = 0</span> （由 Feller 条件包含），称作无穷小条件。则 <span class="tex-math">\sum_{k=1}^{k_n} X_{n,k} \xrightarrow{d} N(b, c)</span>（<span class="tex-math">b \in \mathbb{R}</span>，<span class="tex-math">c &gt; 0</span> 为常数）的充要条件为：</p>
<dl class="exam-list">
<dt><span>①</span></dt>
<dd>
<p><span class="tex-math">\forall \varepsilon&gt; 0</span>，<span class="tex-math">\sum_{k} \mathbb{P}(|X_{n,k}| &gt; \varepsilon) \to 0</span>；</p>
</dd>
<dt><span>②</span></dt>
<dd>
<p><span class="tex-math">\sum_{k} \mathbb{E}\bigl[X_{n,k} \mathbf{1}_{\{|X_{n,k}| \le 1\}}\bigr] \to b</span>；</p>
</dd>
<dt><span>③</span></dt>
<dd>
<p><span class="tex-math">\sum_{k} \operatorname{Var}\bigl(X_{n,k} \mathbf{1}_{\{|X_{n,k}| \le 1\}}\bigr) \to c</span>。</p>
</dd>
</dl>
<p><strong>定理（Feller）</strong> 设 <span class="tex-math">X, X_1, X_2, \dots</span> 为 i.i.d. 序列，以 <span class="tex-math">F</span> 分布。以下等价：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>存在常数列 <span class="tex-math">\{a_n\}</span>，<span class="tex-math">\{m_k\}</span> 使 <span class="tex-math tex-display">\frac{\sum_{k=1}^{n} (X_k - m_k)}{a_n} \xrightarrow{d} N(0,1)</span> （原件旁注：<span class="tex-math">a_n^2</span>，<span class="tex-math">m_k = \mathbb{E}\bigl[X \mathbf{1}_{\{|X| &lt; \cdots\}}\bigr]</span>）；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">L(x) = \mathbb{E}\bigl[X^2 \mathbf{1}_{\{|X| \le x\}}\bigr]</span> 在 <span class="tex-math">+\infty</span> 处缓变（即 <span class="tex-math">L</span> 为 <span class="tex-math">(0,\infty)</span> 上可测正函数，且 <span class="tex-math">\forall c &gt; 0</span>，当 <span class="tex-math">x \to \infty</span> 时 <span class="tex-math">\dfrac{L(cx)}{L(x)} \to 1</span>）；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x \to \infty} \frac{x^2 \mathbb{P}(|X| &gt; x)}{\mathbb{E}\bigl[X^2 \mathbf{1}_{\{|X| \le x\}}\bigr]} = 0</span>。</p>
</dd>
</dl>
<p><strong>引理（Karamata 引理）</strong> 设 <span class="tex-math">X</span> 非退化，<span class="tex-math">L(x) = \mathbb{E}\bigl[X^2 \mathbf{1}_{\{|X| \le x\}}\bigr]</span> 缓变，则 <span class="tex-math">\forall m \in \mathbb{R}</span>， <span class="tex-math tex-display">L_m(x) = \mathbb{E}\bigl[(X - m)^2 \mathbf{1}_{\{|X - m| \le x\}}\bigr]</span> 也缓变，且 <span class="tex-math">\forall p \in [0, 2)</span>， <span class="tex-math tex-display">\lim_{x \to \infty} \frac{x^{2-p} \mathbb{E}\bigl[|X|^p \mathbf{1}_{\{|X| &gt; x\}}\bigr]}{L(x)} = 0.</span></p>
<p>下面给出 Lindeberg–Feller CLT 的 <span class="tex-math">2</span> 个证法。</p>
<p><strong>证法一（特征函数法）：</strong> 即证： <span class="tex-math tex-display">\mathbb{E}\,\mathrm{e}^{\mathrm{i}t \sum_{k=1}^{k_n} X_{n,k}} \longrightarrow \mathrm{e}^{-\frac{t^2}{2}}.</span> 希望写成乘积减去乘积，再用新引理拆开。</p>
<p>设 <span class="tex-math">\sigma_{n,k}^2 = \mathbb{E} X_{n,k}^2</span>，<span class="tex-math">X_{n,k}</span> 的特征函数（ch.f.）为 <span class="tex-math">f_{n,k}</span>。设 <span class="tex-math">G_{n,1}, \dots, G_{n,k_n}</span> 为独立随机变量（r.v.），且满足 <span class="tex-math tex-display">G_{n,k} \sim N(0, \sigma_{n,k}^2) \Longrightarrow G_{n,k} \text{ 的 ch.f. 为 } \mathrm{e}^{-\frac{t^2 \sigma_{n,k}^2}{2}}.</span> 于是（对固定的 <span class="tex-math">t \in \mathbb{R}</span>）， <span class="tex-math tex-display">\begin{align*}
  \left|\mathbb{E}\,\mathrm{e}^{\mathrm{i}t \sum_{k=1}^{k_n} X_{n,k}} - \mathrm{e}^{-\frac{t^2}{2}}\right|
  &amp;= \left|\prod_{k=1}^{k_n} \mathbb{E}\,\mathrm{e}^{\mathrm{i}t X_{n,k}} - \prod_{k=1}^{k_n} \mathbb{E}\,\mathrm{e}^{\mathrm{i}t G_{n,k}}\right| \\
  &amp;\le \sum_{k=1}^{k_n} \left|\mathbb{E}\,\mathrm{e}^{\mathrm{i}t X_{n,k}} - \mathbb{E}\,\mathrm{e}^{\mathrm{i}t G_{n,k}}\right| \\
  &amp;= \sum_{k=1}^{k_n} \left|\left(\mathbb{E}\,\mathrm{e}^{\mathrm{i}t X_{n,k}} - 1 + \frac{t^2}{2}\sigma_{n,k}^2\right) - \left(\mathbb{E}\,\mathrm{e}^{\mathrm{i}t G_{n,k}} - 1 + \frac{t^2}{2}\sigma_{n,k}^2\right)\right| \\
  &amp;\le \sum_{k=1}^{k_n} \left|\mathbb{E}\,\mathrm{e}^{\mathrm{i}t X_{n,k}} - 1 + \frac{t^2}{2}\sigma_{n,k}^2\right|
     + \sum_{k=1}^{k_n} \left|\mathbb{E}\,\mathrm{e}^{\mathrm{i}t G_{n,k}} - 1 + \frac{t^2}{2}\sigma_{n,k}^2\right| \\
  &amp;\lesssim \sum_{k=1}^{k_n} \mathbb{E}\bigl[|X_{n,k}|^2 \wedge |X_{n,k}|^3\bigr]
     + \sum_{k=1}^{k_n} \mathbb{E}\bigl[|G_{n,k}|^2 \wedge |G_{n,k}|^3\bigr].
\end{align*}</span> 将第一项按 <span class="tex-math">\mathbf{1}_{\{|X_{n,k}| \le \varepsilon\}}</span> 与 <span class="tex-math">\mathbf{1}_{\{|X_{n,k}| &gt; \varepsilon\}}</span> 拆开，得上式 <span class="tex-math tex-display">\le \varepsilon+ \sum_{k=1}^{k_n} \mathbb{E}\bigl[X_{n,k}^2 \mathbf{1}_{\{|X_{n,k}| &gt; \varepsilon\}}\bigr]
     + \sum_{k=1}^{k_n} \mathbb{E}|G_{n,k}|^3.</span> 对高斯项，<span class="tex-math">\sum_{k=1}^{k_n} \mathbb{E}|G_{n,k}|^3 \lesssim \max_{k} \sigma_{n,k}</span>（原件此处记作 <span class="tex-math">\lesssim \max_k \sigma_{n,k}^2</span>），而 <span class="tex-math tex-display">\begin{align*}
  \max_{k} \sigma_{n,k}^2
  = \max_{k} \mathbb{E} X_{n,k}^2
  &amp;\le \max_{k} \Bigl(\mathbb{E}\bigl[X_{n,k}^2 \mathbf{1}_{\{|X_{n,k}| &lt; \varepsilon\}}\bigr]
     + \mathbb{E}\bigl[X_{n,k}^2 \mathbf{1}_{\{|X_{n,k}| \ge \varepsilon\}}\bigr]\Bigr) \\
  &amp;\le \varepsilon^2 + \sum_{k=1}^{k_n} \mathbb{E}\bigl[X_{n,k}^2 \mathbf{1}_{\{|X_{n,k}| \ge \varepsilon\}}\bigr]
  \longrightarrow \varepsilon^2 \longrightarrow 0.
\end{align*}</span></p>
<p><strong>证法二（Lindeberg 替换法）：</strong> 设 <span class="tex-math">X_{n,k}</span>，<span class="tex-math">G_{n,k}</span> 相互独立，令 <span class="tex-math tex-display">Z_{n,k} = G_{n,1} + \dots + G_{n,k-1} + X_{n,k+1} + \dots + X_{n,k_n}, \qquad 1 \le k \le k_n.</span> 设 <span class="tex-math">f</span> 为具有 <span class="tex-math">2, 3</span> 阶有界导数的函数，<span class="tex-math">G \sim N(0,1)</span>。则 <span class="tex-math tex-display">\mathbb{E} f(X_{n,1} + \dots + X_{n,k_n}) - \mathbb{E} f(G)
  = \sum_{k=1}^{k_n} \Bigl(\mathbb{E} f(Z_{n,k} + X_{n,k}) - \mathbb{E} f(Z_{n,k} + G_{n,k})\Bigr).</span> 由 <span class="tex-math tex-display">\left|f(x+y) - \left(f(x) + f'(x)y + \frac{1}{2}f''(x)y^2\right)\right| \le M (y^2 \wedge |y|^3),
  \qquad M = \left(\frac{1}{6}\sup_{x}|f^{(3)}(x)|\right) \vee \sup_{x}|f''(x)|,</span> 故 <span class="tex-math tex-display">\begin{align*}
  \left|\mathbb{E}\left[f(Z_{n,k} + X_{n,k}) - f(Z_{n,k}) - \frac{\sigma_{n,k}^2}{2} f''(Z_{n,k})\right]\right|
  &amp;\le M\,\mathbb{E}\bigl[X_{n,k}^2 \wedge |X_{n,k}|^3\bigr], \\
  \left|\mathbb{E}\left[f(Z_{n,k} + G_{n,k}) - f(Z_{n,k}) - \frac{\sigma_{n,k}^2}{2} f''(Z_{n,k})\right]\right|
  &amp;\le M\,\mathbb{E}\bigl[G_{n,k}^2 \wedge |G_{n,k}|^3\bigr].
\end{align*}</span> 从而 <span class="tex-math">\mathbb{E}\bigl[f(X_{n,1} + \dots + X_{n,k_n})\bigr] \to \mathbb{E} f(G)</span>。由 Portmanteau 定理知 CLT 成立。</p>
</div>

### §2.3　Stein 方法与正态逼近

<div class="exam-body" v-pre>
<p>记 <span class="tex-math">Nf := \mathbb{E}[f(X)]</span>，其中 <span class="tex-math">X \sim N(0,1)</span>。</p>
<p><strong>定理（Stein Criteria）</strong> <span class="tex-math">X \sim N(0,1) \Longleftrightarrow \forall f \in C_c^\infty</span>，<span class="tex-math">\mathbb{E} f'(X) = \mathbb{E}[X f(X)]</span>。</p>
<p><strong>证明（<span class="tex-math">\Longrightarrow</span> 部分）：</strong> 设 <span class="tex-math">X \sim N(0,1)</span>，<span class="tex-math">N|f'| &lt; \infty</span>，标准正态密度为 <span class="tex-math">\varphi(x)</span>，则 <span class="tex-math tex-display">\begin{align*}
  \mathbb{E} f'(X)
  &amp;= \int_{-\infty}^{\infty} f'(x) \varphi(x) \,\mathrm{d}x \\
  &amp;= \int_{-\infty}^{0} f'(x) \,\mathrm{d}x \int_{-\infty}^{x} \varphi'(z) \,\mathrm{d}z
     - \int_{0}^{\infty} f'(x) \,\mathrm{d}x \int_{x}^{\infty} \varphi'(z) \,\mathrm{d}z \\
  &amp;= \int_{-\infty}^{0} \varphi'(z) \,\mathrm{d}z \int_{z}^{0} f'(x) \,\mathrm{d}x
     - \int_{0}^{\infty} \varphi'(z) \,\mathrm{d}z \int_{0}^{z} f'(x) \,\mathrm{d}x \\
  &amp;= \int_{-\infty}^{0} \varphi'(z) \bigl(f(0) - f(z)\bigr) \,\mathrm{d}z
     - \int_{0}^{\infty} \varphi'(z) \bigl(f(z) - f(0)\bigr) \,\mathrm{d}z \\
  &amp;= \int_{-\infty}^{\infty} \varphi'(z) \bigl(f(0) - f(z)\bigr) \,\mathrm{d}z
   = \int_{-\infty}^{\infty} z \varphi(z) f(z) \,\mathrm{d}z
   = \mathbb{E}[X f(X)].
\end{align*}</span></p>
<p><strong>定理（Berry–Esseen）</strong> 设 <span class="tex-math">X, X_1, \dots, X_n</span> 为 i.i.d. 随机变量，满足 <span class="tex-math">\mathbb{E} X = 0</span>，<span class="tex-math">\mathbb{E} X^2 = \sigma^2 &gt; 0</span>，<span class="tex-math">\mathbb{E}|X|^3 &lt; \infty</span>，则 <span class="tex-math tex-display">\sup_{x \in \mathbb{R}} \left|\mathbb{P}\!\left(\frac{S_n}{\sqrt{n}\sigma} \le x\right) - \Phi(x)\right|
  \lesssim \frac{\mathbb{E}|X|^3}{\sqrt{n}\sigma^3}.</span></p>
</div>

### §2.4　Poisson 收敛

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">X, X_1, \dots, X_n</span> i.i.d. <span class="tex-math">\sim B(1,p)</span>，<span class="tex-math">S_n \sim B(n,p)</span>，<span class="tex-math">\mathbb{E} S_n = np</span>。由 CLT， <span class="tex-math tex-display">\frac{S_n - np}{\sqrt{np(1-p)}} \xrightarrow{d} N(0,1).</span> 若设 <span class="tex-math">X_{n1}, \dots, X_{nn}</span> i.i.d.，<span class="tex-math">X_{ni} \sim B(1, p_n)</span>，<span class="tex-math">p = p_n</span> 满足 <span class="tex-math">n p_n \to \lambda \in (0,\infty)</span>，则 <span class="tex-math">S_n = \sum_{i=1}^{n} X_{ni} \xrightarrow{d} P(\lambda)</span>： <span class="tex-math tex-display">\mathbb{P}(S_n = k) = \binom{n}{k} p_n^k (1 - p_n)^{n-k}
  \sim \frac{n^k}{k!} p_n^k (1 - p_n)^{n-k}
  \longrightarrow \frac{\lambda^k}{k!}\,\mathrm{e}^{-\lambda}.</span></p>
<p><strong>定理</strong> 设 <span class="tex-math">\{X_{n,k}\}</span> 为独立阵列，<span class="tex-math">\mathbb{P}(X_{n,k} = 1) = p_{n,k} = 1 - \mathbb{P}(X_{n,k} = 0)</span>。若有：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\sum_{k=1}^{k_n} p_{n,k} \to \lambda \in (0,\infty)</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\max_{1 \le k \le k_n} p_{n,k} \to 0</span>，</p>
</dd>
</dl>
<p>则 <span class="tex-math">S_n = X_{n,1} + \dots + X_{n,k_n} \xrightarrow{d} P(\lambda)</span>。</p>
<p><strong>证明：</strong> <span class="tex-math">X_{n,k}</span> 的特征函数为 <span class="tex-math">f_{n,k}(t) = (1 - p_{n,k}) + \mathrm{e}^{\mathrm{i}t} p_{n,k}</span>，从而 <span class="tex-math tex-display">\mathbb{E}\,\mathrm{e}^{\mathrm{i}t S_n} = \prod_{k=1}^{k_n} \bigl(1 + p_{n,k}(\mathrm{e}^{\mathrm{i}t} - 1)\bigr).</span> 而 <span class="tex-math">P(\lambda)</span> 的 ch.f. 为 <span class="tex-math">\mathrm{e}^{\lambda(\mathrm{e}^{\mathrm{i}t} - 1)}</span>。考虑： <span class="tex-math tex-display">\begin{align*}
  \left|\prod_{k=1}^{k_n} \bigl(1 + p_{n,k}(\mathrm{e}^{\mathrm{i}t} - 1)\bigr)
      - \prod_{k=1}^{k_n} \mathrm{e}^{p_{n,k}(\mathrm{e}^{\mathrm{i}t} - 1)}\right|
  &amp;\le \sum_{k=1}^{k_n} \left|\exp\bigl(p_{n,k}(\mathrm{e}^{\mathrm{i}t} - 1)\bigr) - \bigl(1 + p_{n,k}(\mathrm{e}^{\mathrm{i}t} - 1)\bigr)\right| \\
  &amp;\le \sum_{k=1}^{k_n} p_{n,k}^2 |\mathrm{e}^{\mathrm{i}t} - 1|^2 \qquad \bigl(\text{利用 } |\mathrm{e}^b - 1 - b| \le |b|^2,\ \operatorname{Re} b \le 0\bigr) \\
  &amp;\le 4 \sum_{k=1}^{k_n} p_{n,k}^2
   \le 4 \sup_{k} p_{n,k} \sum_{k=1}^{k_n} p_{n,k} \longrightarrow 0.
\end{align*}</span></p>
<p><strong>全变差距离</strong>：定义 <span class="tex-math tex-display">\|\mu - \nu\|_{\mathrm{Var}} = \sup_{A \in \mathcal{F}} |\mu(A) - \nu(A)|.</span> 因此 <span class="tex-math">\|P_n - P\| \to 0 \Longrightarrow P_n \xrightarrow{d} P</span>。对离散 r.v.，有 <span class="tex-math tex-display">\|\mu - \nu\| = \frac{1}{2}\sum_{i} |\mu_i - \nu_i|.</span></p>
<p><strong>引理</strong> <span class="tex-math">\|\mu_1 * \mu_2 - \nu_1 * \nu_2\| \le \|\mu_1 - \nu_1\| + \|\mu_2 - \nu_2\|</span>。</p>
<p><strong>证明：</strong> <span class="tex-math tex-display">\begin{align*}
  \mathrm{LHS}
  &amp;= \frac{1}{2}\sum_{x} |\mu_1 * \mu_2(x) - \nu_1 * \nu_2(x)| \\
  &amp;\le \frac{1}{2}\sum_{x}\sum_{y} |\mu_1(x-y)\mu_2(y) - \nu_1(x-y)\nu_2(y)| \\
  &amp;\le \|\mu_1 - \nu_1\| + \|\mu_2 - \nu_2\| \qquad (\text{插项}).
\end{align*}</span></p>
<p><strong>引理</strong> 设 <span class="tex-math">\mu(1) = p = 1 - \mu(0)</span>，<span class="tex-math">\nu \sim \mathrm{Poi}(p)</span>，则 <span class="tex-math">\|\mu - \nu\| \le p^2</span>。</p>
<p><strong>证明：</strong> <span class="tex-math tex-display">\begin{align*}
  2\|\mu - \nu\|
  &amp;= \sum_{i} |\mu_i - \nu_i|
   = |\mu_0 - \nu_0| + |\mu_1 - \nu_1| + \sum_{i \ge 2} |\mu_i - \nu_i| \\
  &amp;= |1 - p - \mathrm{e}^{-p}| + |p - p\mathrm{e}^{-p}| + 1 - \mathrm{e}^{-p}(1 + p) \\
  &amp;= 2p(1 - \mathrm{e}^{-p}) \le 2p^2.
\end{align*}</span></p>
<p>下面用全变差距离证明 Poisson 收敛：<span class="tex-math">S_n = X_{n1} + \dots + X_{n k_n} \xrightarrow{d} P(\lambda)</span>。</p>
<p><strong>证明：</strong> 设 <span class="tex-math">X_{n,k} \sim \mu_{n,k}</span>，<span class="tex-math">S_n \sim \mu_n</span>；设 <span class="tex-math">\nu_{n,k}</span>，<span class="tex-math">\nu_n</span> 分别为参数为 <span class="tex-math">p_{n,k}</span> 与 <span class="tex-math">\lambda_n = \sum_{k=1}^{k_n} p_{n,k}</span> 的 Poisson 分布。则 <span class="tex-math tex-display">\mu_n = \mu_{n1} * \dots * \mu_{n k_n}, \qquad \nu_n = \nu_{n1} * \dots * \nu_{n k_n},</span> 从而 <span class="tex-math tex-display">\|\mu_n - \nu_n\| \le \sum_{k=1}^{k_n} \|\mu_{n,k} - \nu_{n,k}\| \le \sum_{k=1}^{k_n} p_{n,k}^2 \longrightarrow 0.</span> 又由 <span class="tex-math">\nu_n \xrightarrow{d} \nu</span>（其中 <span class="tex-math">\nu \sim P(\lambda)</span>），可得 <span class="tex-math">\mu_n \xrightarrow{d} \nu</span>。</p>
<p><strong>定理（Poisson 收敛定理）</strong> 设非负整数值的 r.v. 阵列 <span class="tex-math">\{X_{n,k}\}_{1 \le k \le k_n}</span> 满足无穷小条件，则 <span class="tex-math tex-display">\sum_{k=1}^{k_n} X_{n,k} \xrightarrow{d} P(\lambda)</span> 当且仅当：</p>
<dl class="exam-list">
<dt><span>①</span></dt>
<dd>
<p><span class="tex-math">\sum_{k} \mathbb{P}(X_{n,k} &gt; 1) \to 0</span>；</p>
</dd>
<dt><span>②</span></dt>
<dd>
<p><span class="tex-math">\sum_{k} \mathbb{P}(X_{n,k} = 1) \to \lambda</span>。</p>
</dd>
</dl>
<p>（注：作 <span class="tex-math">X'_{n,k} = X_{n,k}\mathbf{1}_{\{X_{n,k} = 1\}}</span>，用 BC 引理。）</p>
</div>

### §2.5　Stable Laws

<div class="exam-body" v-pre>
<p><strong>Recall</strong>：设 <span class="tex-math">X_n</span> i.i.d.，则 <span class="tex-math">\mathbb{E}\bigl[X^2 \mathbf{1}_{\{|X| \le x\}}\bigr]</span> 缓变 <span class="tex-math">\Longleftrightarrow \dfrac{S_n - a_n}{b_n} \xrightarrow{d} N(0,1)</span>。若条件不满足，则会收敛于其它分布。</p>
<p><strong>定义</strong> 称分布 <span class="tex-math">F</span> 或其特征函数（ch.f.）<span class="tex-math">f</span> 稳定，若 <span class="tex-math">\forall k \in \mathbb{Z}_+</span>，<span class="tex-math">\exists c_k &gt; 0</span> 以及 <span class="tex-math">\nu_k \in \mathbb{R}</span> 使得 <span class="tex-math tex-display">(f(t))^k = \mathrm{e}^{\mathrm{i}\nu_k t} \cdot f(c_k t).</span> 对 i.i.d. 序列 <span class="tex-math">\{X_n\}</span> 稳定，则 <span class="tex-math">S_k \stackrel{d}{=} c_k X + \nu_k</span>。</p>
<p><strong>例</strong> 设 <span class="tex-math">X_n</span> i.i.d. <span class="tex-math">\sim \mathrm{Cauchy}(a)</span>，密度 <span class="tex-math">p(x) = \dfrac{a}{\pi(x^2 + a^2)}</span>，则 <span class="tex-math">\dfrac{S_n}{n} \stackrel{d}{=} X</span>，从而柯西分布为稳定分布。</p>
<p><strong>证明：</strong> 特征函数为 <span class="tex-math tex-display">\int_{-\infty}^{\infty} \frac{a}{\pi(x^2 + a^2)}\,\mathrm{e}^{\mathrm{i}t x} \,\mathrm{d}x = \mathrm{e}^{-a|t|}.</span> 于是 <span class="tex-math tex-display">f_{\frac{S_n}{n}}(t) = \mathbb{E}\,\mathrm{e}^{\mathrm{i}t \frac{S_n}{n}} = \prod_{i=1}^{n} \mathbb{E}\,\mathrm{e}^{\mathrm{i}t \frac{X_i}{n}} = \mathrm{e}^{-a|t|}. </span></p>
<p><strong>例（幂律分布）</strong> 设 <span class="tex-math">\mathbb{P}(|X| &gt; x) = x^{-\alpha}</span>（<span class="tex-math">x \ge 1</span>），且 <span class="tex-math">X</span> 对称，<span class="tex-math">0 &lt; \alpha &lt; 2</span>（注：<span class="tex-math">x^{-\alpha} L(x)</span> 称作正则变化）。则存在随机变量 <span class="tex-math">Y</span> 使得 <span class="tex-math tex-display">\frac{S_n}{n^{1/\alpha}} \xrightarrow{d} Y.</span></p>
<p><strong>计算：</strong> 特征函数满足（对 <span class="tex-math">t &gt; 0</span>，当 <span class="tex-math">t \to 0^+</span> 时）： <span class="tex-math tex-display">\begin{align*}
  1 - f_X(t)
  &amp;= \int_{|x| \ge 1} (1 - \mathrm{e}^{\mathrm{i}t x}) \frac{\alpha}{2|x|^{\alpha+1}} \,\mathrm{d}x
   = \alpha \int_{x \ge 1} \frac{1 - \cos(tx)}{x^{\alpha+1}} \,\mathrm{d}x \\
  &amp;\xlongequal{u = tx} \alpha t^{\alpha} \int_{t}^{\infty} \frac{1 - \cos u}{u^{\alpha+1}} \,\mathrm{d}u
   \sim \alpha t^{\alpha} \int_{0}^{\infty} \frac{1 - \cos u}{u^{\alpha+1}} \,\mathrm{d}u
   = c t^{\alpha}.
\end{align*}</span> 由此可得 <span class="tex-math">\mathbb{E}\,\mathrm{e}^{\mathrm{i}t \frac{S_n}{n^{1/\alpha}}} \longrightarrow \mathrm{e}^{-c|t|^{\alpha}}</span>。</p>
<p><strong>定理</strong> 存在 i.i.d. 随机变量 <span class="tex-math">X_1, \dots, X_n, \dots</span> 以及常数列 <span class="tex-math">a_n &gt; 0</span>，<span class="tex-math">b_n</span> 使 <span class="tex-math tex-display">\frac{S_n - b_n}{a_n} \xrightarrow{d} F</span> 的充要条件为 <span class="tex-math">F</span> 是稳定分布。</p>
<p>这说明 i.i.d. r.v. 作正规化、中心化后至多能收敛于稳定分布。</p>
<p><strong>证明：</strong> <span class="tex-math">(\Longleftarrow)</span>：若 <span class="tex-math">F</span> 稳定，则特征函数满足 <span class="tex-math">(f(t))^n = \mathrm{e}^{\mathrm{i}\nu_n t} \cdot f(c_n t)</span>（<span class="tex-math">\exists c_n &gt; 0,\ \nu_n</span>），故 <span class="tex-math tex-display">\frac{S_n - \nu_n}{c_n} \stackrel{d}{=} F,</span> 因为其 ch.f. 为 <span class="tex-math">f\!\left(\dfrac{t}{c_n}\right)^n \mathrm{e}^{-\mathrm{i}t \frac{\nu_n}{c_n}} = f(t)</span>。</p>
<p><span class="tex-math">(\Longrightarrow)</span>：设 <span class="tex-math">Z_n = \dfrac{S_n - b_n}{a_n}</span>，则 <span class="tex-math tex-display">Z_{kn} a_{kn} = S_{kn} - b_{kn} = \bigl(S_n + (S_{2n} - S_n) + \dots + (S_{kn} - S_{(k-1)n})\bigr) - b_{kn}.</span> 令 <span class="tex-math">S_n^i = S_{in} - S_{(i-1)n}</span>，<span class="tex-math">S_0 = 0</span>，则 <span class="tex-math">S_n^1, S_n^2, \dots, S_n^k</span> 相互独立。因此 <span class="tex-math tex-display">Z_{kn} a_{kn} = (S_n^1 - b_n) + \dots + (S_n^k - b_n) - b_{kn} + k b_n,</span> 从而 <span class="tex-math tex-display">\frac{a_{kn} Z_{kn} + b_{kn} - k b_n}{a_n} = \sum_{i=1}^{k} \frac{S_n^i - b_n}{a_n} \xrightarrow{d} \underbrace{F * \dots * F}_{k\text{ 次}}.</span> 而 <span class="tex-math">Z_{kn} \xrightarrow{d} F</span>。若 <span class="tex-math">F</span> 非退化，由律与型（Type and Law）定理，存在 <span class="tex-math">\widetilde{a}_k, \widetilde{b}_k</span> 使得 <span class="tex-math tex-display">(F * \dots * F)(x) = F(\widetilde{a}_k x + \widetilde{b}_k),</span> 故 <span class="tex-math">F</span> 稳定（stable）。</p>
<p><strong>注</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>Stable Law 的 ch.f. 为 <span class="tex-math tex-display">f(t) = \exp\Bigl\{\mathrm{i}t c - b |t|^{\alpha}\bigl(1 + \mathrm{i}\kappa \operatorname{sgn}(t)\omega_{\alpha}(t)\bigr)\Bigr\},</span> 其中 <span class="tex-math">-1 \le \kappa \le 1</span>，<span class="tex-math">\alpha \in (0, 2]</span>（原件笔作 <span class="tex-math">\alpha \in [0, 2]</span>）， <span class="tex-math tex-display">\omega_{\alpha}(t) = \begin{cases}
      \tan\!\left(\dfrac{\pi\alpha}{2}\right), &amp; \alpha \ne 1, \\[8pt]
      \dfrac{2}{\pi}\ln |t|, &amp; \alpha = 1.
    \end{cases}</span> 当 <span class="tex-math">\alpha = 2</span> 时为正态分布。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>密度 <span class="tex-math tex-display">p(x) = \frac{1}{\sqrt{2\pi x^3}} \exp\!\left\{-\frac{1}{2x}\right\}, \qquad x &gt; 0</span> 为 stable law（是 B.M. 首中时）。</p>
</dd>
</dl>
<p><strong>定义（吸引场）</strong> 设 <span class="tex-math">X, X_1, \dots, X_n</span> 为 i.i.d. 随机变量，若存在 <span class="tex-math">a_n, b_n</span> 使 <span class="tex-math">\dfrac{S_n - a_n}{b_n} \xrightarrow{d} F</span>，则称 <span class="tex-math">X</span> 属于 <span class="tex-math">F</span> 的吸引场。</p>
<p><strong>定理</strong> <span class="tex-math">X</span> 属于某个具有指数 <span class="tex-math">\alpha \in (0, 2)</span> 的稳定分布的吸引场，当且仅当：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\mathbb{P}(|X| &gt; x) = x^{-\alpha} L(x)</span>，<span class="tex-math">L(x)</span> 缓变；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x \to \infty} \frac{\mathbb{P}(X &gt; x)}{\mathbb{P}(|X| &gt; x)} = \theta \in [0, 1]</span>。</p>
</dd>
</dl>
<p>若 (1)、(2) 成立，取 <span class="tex-math tex-display">a_n = \inf\left\{x : \mathbb{P}(|X| &gt; x) \le \frac{1}{n}\right\},
  \qquad b_n = n\,\mathbb{E}\bigl[X \mathbf{1}_{\{|X| \le a_n\}}\bigr],</span> 则 <span class="tex-math">\dfrac{S_n - b_n}{a_n} \xrightarrow{d} F</span>，且在 <span class="tex-math">F</span> 的 ch.f. 中 <span class="tex-math">\kappa = 2\theta - 1</span>。</p>
</div>

### §2.5　无穷可分分布

<div class="exam-body" v-pre>
<p><strong>定义</strong> 称特征函数 <span class="tex-math">f(t)</span> 为无穷可分分布（i.d.），若 <span class="tex-math">\forall n \in \mathbb{N}_+</span>，<span class="tex-math">\exists f_n(t)</span> 使得 <span class="tex-math">f(t) = (f_n(t))^n</span>。</p>
<p>等价地，分布 <span class="tex-math">F</span> 为 i.d. 当且仅当 <span class="tex-math">\forall n \in \mathbb{N}_+</span>，存在 i.i.d. 随机变量 <span class="tex-math">Y_{n1}, \dots, Y_{nn}</span> 使得 <span class="tex-math">Y_{n1} + \dots + Y_{nn} \stackrel{d}{=} F</span>。</p>
<p><span class="tex-math">\bullet</span> 任一无穷可分分布对应一个 Lévy 过程。</p>
<p><strong>定理</strong> 设 r.v. 阵列 <span class="tex-math">\{X_{n,k} : 1 \le k \le n\}</span> 满足：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\forall n</span>，<span class="tex-math">X_{n,1}, \dots, X_{n,n}</span> i.i.d.；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">X_{n,1} + \dots + X_{n,n} \xrightarrow{d} F</span>，</p>
</dd>
</dl>
<p>则 <span class="tex-math">F</span> 为上述阵列的极限分布 <span class="tex-math">\Longleftrightarrow F</span> 为 i.d.（注：稳定分布一定无穷可分。）</p>
<p><strong>证明：</strong> <span class="tex-math">(\Longleftarrow)</span>：显然。</p>
<p><span class="tex-math">(\Longrightarrow)</span>：先考虑二等分（原件记作 <span class="tex-math">n = 2</span>）。令 <span class="tex-math tex-display">S_{2n} = \sum_{i=1}^{2n} X_{2n,i} = \underbrace{\sum_{i=1}^{n} X_{2n,i}}_{Y_n} + \underbrace{\sum_{i=n+1}^{2n} X_{2n,i}}_{Y'_n},</span> 则 <span class="tex-math">Y_n, Y'_n</span> i.i.d.。下证 <span class="tex-math">\{Y_n\}</span> 一致胎紧：由 <span class="tex-math tex-display">\begin{align*}
  \mathbb{P}(Y_n &gt; x)^2 &amp;= \mathbb{P}(Y_n &gt; x,\ Y'_n &gt; x) \le \mathbb{P}(S_{2n} &gt; 2x), \\
  \mathbb{P}(Y_n &lt; -x)^2 &amp;\le \mathbb{P}(S_{2n} &lt; -2x),
\end{align*}</span> 可得 <span class="tex-math">\{Y_n\}</span> 一致胎紧。</p>
<p>由 Helly 定理，存在子列 <span class="tex-math">\{n_k\}</span> 使得 <span class="tex-math tex-display">\left.\begin{aligned}
    Y_{n_k} &amp;\xrightarrow{d} Y, \\
    Y'_{n_k} &amp;\xrightarrow{d} Y', \\
    Y &amp;\stackrel{d}{=} Y', \quad Y, Y' \text{ 独立}
  \end{aligned}\right\}
  \Longrightarrow S_{2n_k} = Y_{n_k} + Y'_{n_k} \xrightarrow{d} Y + Y'.</span> 因此 <span class="tex-math">F \stackrel{d}{=} Y + Y'</span>，从而 <span class="tex-math">f_F(t) = (f_Y(t))^2</span>。类似地，对任意 <span class="tex-math">k \in \mathbb{N}_+</span> 存在 <span class="tex-math">Z</span> 使 <span class="tex-math">f_F(t) = (f_Z(t))^k</span>，故 <span class="tex-math">F</span> 无穷可分。</p>
<p><strong>定理</strong> 设独立阵列 <span class="tex-math">\{X_{n,k}\}</span> 满足无穷小条件，则其行和的极限分布族与无穷可分分布族重合。</p>
<p><span class="tex-math">\bullet</span> 若 <span class="tex-math">f(t)</span> 为 i.d.，则 <span class="tex-math">\forall t \in \mathbb{R}</span>，<span class="tex-math">f(t) \ne 0</span>。</p>
<p><strong>定理（Lévy–Khinchin 定理）</strong> <span class="tex-math">f(t)</span> 为 i.d. 当且仅当其特征函数具有如下表示： <span class="tex-math tex-display">f(t) = \exp\left\{\mathrm{i}c t - \frac{\sigma^2 t^2}{2} + \int \left(\mathrm{e}^{\mathrm{i}t x} - 1 - \frac{\mathrm{i}t x}{1 + x^2}\right) \nu(\,\mathrm{d}x)\right\},</span> 其中 <span class="tex-math">\nu</span> 为 Lévy 测度，满足 <span class="tex-math">\nu(\{0\}) = 0</span> 及 <span class="tex-math">\displaystyle\int (1 \wedge x^2)\,\nu(\,\mathrm{d}x) &lt; \infty</span>。</p>
</div>

## §3　离散鞅论

### §3.1　停时

<div class="exam-body" v-pre>
<p><strong>定义</strong> 称 <span class="tex-math">T : \Omega \to J_+ \cup \{\infty\}</span> 为<strong>停时</strong>，若 <span class="tex-math">\forall t \in J_+</span>，<span class="tex-math">\{T \le t\} \in \mathcal{F}_t</span>；称为<strong>宽停时</strong>，若 <span class="tex-math">\forall t \in J_+</span>，<span class="tex-math">\{T &lt; t\} \in \mathcal{F}_t</span>。</p>
<p><strong>注</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>停时是宽停时。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">T</span> 为 <span class="tex-math">\{\mathcal{F}_t\}</span> 宽停时，则 <span class="tex-math">T</span> 为 <span class="tex-math">\{\mathcal{F}_{t+}\}</span> 停时，其中 <span class="tex-math">\mathcal{F}_{t+} = \bigcap_{s &gt; t} \mathcal{F}_s</span>（当 <span class="tex-math">s &lt; t</span> 时有 <span class="tex-math">\mathcal{F}_{s+} \subseteq \mathcal{F}_{t+}</span>）。事实上，要证 <span class="tex-math">\{T \le t\} \in \mathcal{F}_{t+}</span>，只需注意 <span class="tex-math tex-display">\{T \le t\} = \bigcap_{n=1}^{\infty} \left\{T &lt; t + \frac{1}{n}\right\} \in \bigcap_{n=1}^{\infty} \mathcal{F}_{t + \frac{1}{n}} = \mathcal{F}_{t+}.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>当 <span class="tex-math">J = \mathbb{Z}</span> 时，<span class="tex-math">T</span> 为 <span class="tex-math">\{\mathcal{F}_n\}</span> 宽停时 <span class="tex-math">\Longleftrightarrow T + 1</span> 为 <span class="tex-math">\{\mathcal{F}_n\}</span> 停时。</p>
</dd>
</dl>
<p><strong>例</strong> 设 <span class="tex-math">X = \{X_t : t \in J_+\}</span> 满足 <span class="tex-math">X_t \in \mathcal{F}_t</span>，<span class="tex-math">A \subset \mathbb{R}</span> 可测，定义 <span class="tex-math tex-display">D_A = \inf\{t \ge 0 : X_t \in A\}, \qquad \tau_A = \inf\{t &gt; 0 : X_t \in A\},</span> 并约定 <span class="tex-math">\inf \varnothing = +\infty</span>（原件笔误作 <span class="tex-math">-\infty</span>）。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>当 <span class="tex-math">J = \mathbb{Z}</span> 时，<span class="tex-math">D_A, \tau_A</span> 均为停时。事实上： <span class="tex-math tex-display">\{D_A \le n\} = \bigcup_{k=0}^{n} \{X_k \in A\} \in \mathcal{F}_n,
    \qquad
    \{\tau_A \le n\} = \bigcup_{k=1}^{n} \{X_k \in A\} \in \mathcal{F}_n.</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>当 <span class="tex-math">J = \mathbb{R}</span> 时，设 <span class="tex-math">\{X_t\}</span> 右连续（即当 <span class="tex-math">t \to s^+</span> 时 <span class="tex-math">X_t \xrightarrow{\text{a.s.}} X_s</span>）。若 <span class="tex-math">A</span> 为开集且 <span class="tex-math">X</span> 右连，则 <span class="tex-math">D_A = \tau_A</span>，且 <span class="tex-math tex-display">\{D_A &lt; t\} = \bigcup_{\substack{s &lt; t \\ s \in \mathbb{Q}_+}} \{X_s \in A\} \in \mathcal{F}_t,</span> 故 <span class="tex-math">D_A, \tau_A</span> 为宽停时，从而是 <span class="tex-math">\{\mathcal{F}_{t+}\}</span> 停时。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>若 <span class="tex-math">A</span> 为闭集且 <span class="tex-math">X</span> 连续，则 <span class="tex-math">D_A</span> 为停时： <span class="tex-math tex-display">\{D_A \le t\} = \left\{\inf_{\substack{s \in \mathbb{Q}_+ \\ s \le t}} d(X_s, A) = 0\right\} \in \mathcal{F}_t.</span></p>
</dd>
</dl>
<p><strong>命题</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>当 <span class="tex-math">J = \mathbb{Z}</span> 时，<span class="tex-math">T</span> 为停时 <span class="tex-math">\Longleftrightarrow \forall n,\ \{T = n\} \in \mathcal{F}_n</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">S, T</span> 为停时，则 <span class="tex-math">S \vee T</span>，<span class="tex-math">S \wedge T</span>，<span class="tex-math">S + T</span> 为停时。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>若 <span class="tex-math">\{T_n\}</span> 为 <span class="tex-math">\{\mathcal{F}_t\}</span> 停时，则 <span class="tex-math">\bigvee_n T_n</span> 为 <span class="tex-math">\{\mathcal{F}_t\}</span> 停时。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>当 <span class="tex-math">J = \mathbb{R}</span> 时，若 <span class="tex-math">T_n</span> 为 <span class="tex-math">\{\mathcal{F}_t\}</span> 停时且 <span class="tex-math">T_n \downarrow</span>，则 <span class="tex-math">\bigwedge_n T_n</span> 为 <span class="tex-math">\{\mathcal{F}_{t+}\}</span> 停时。</p>
</dd>
</dl>
<p><strong>验证 (2) 中 <span class="tex-math">S + T</span> 为停时：</strong> 对任意 <span class="tex-math">t &gt; 0</span>， <span class="tex-math tex-display">\begin{align*}
  \{T + S &gt; t\}
  &amp;= \{T = 0,\ S &gt; t\} \cup \{S = 0,\ T &gt; t\} \cup \{T \ge t,\ S &gt; 0\} \cup \{0 &lt; T &lt; t,\ T + S &gt; t\},
\end{align*}</span> 其中最后一项可表为 <span class="tex-math tex-display">\{0 &lt; T &lt; t,\ T + S &gt; t\} = \bigcup_{\substack{r \in \mathbb{Q}\\ 0 &lt; r &lt; t}} \{r &lt; T &lt; t,\ r + S &gt; t\} \in \mathcal{F}_t,</span> 故 <span class="tex-math">\{T + S &gt; t\} \in \mathcal{F}_t</span>，从而 <span class="tex-math">\{T + S \le t\} \in \mathcal{F}_t</span>。</p>
<p><span class="tex-math">\bullet</span> 定义停时 <span class="tex-math">\sigma</span>-代数： <span class="tex-math tex-display">\mathcal{F}_T = \{A \in \mathcal{F}_{\infty} : A \cap \{T \le t\} \in \mathcal{F}_t,\ \forall t \ge 0\}.</span> 则有以下性质：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">T \in \mathcal{F}_T</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">S \le T \Longrightarrow \mathcal{F}_S \subseteq \mathcal{F}_T</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\mathcal{F}_S \cap \mathcal{F}_T = \mathcal{F}_{S \wedge T}</span>；</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\mathcal{F}_S \vee \mathcal{F}_T = \mathcal{F}_{S \vee T} = \{A \cup B : A \in \mathcal{F}_S,\ B \in \mathcal{F}_T,\ A \cap B = \varnothing\}</span>；</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p><span class="tex-math">\{S \le T\},\ \{S &lt; T\},\ \{S = T\} \in \mathcal{F}_{S \wedge T}</span>。</p>
</dd>
</dl>
<p>此外还有如下迹 <span class="tex-math">\sigma</span>-代数恒等式： <span class="tex-math tex-display">\begin{align*}
  \mathcal{F}_{S \vee T} \cap \{S \le T\} &amp;= \mathcal{F}_T \cap \{S \le T\}, \\
  \mathcal{F}_{S \wedge T} \cap \{S \le T\} &amp;= \mathcal{F}_S \cap \{S \le T\}, \\
  \mathcal{F}_{S \vee T} \cap \{S &lt; T\} &amp;= \mathcal{F}_T \cap \{S &lt; T\}, \\
  \mathcal{F}_{S \wedge T} \cap \{S &lt; T\} &amp;= \mathcal{F}_S \cap \{S &lt; T\}, \\
  \mathcal{F}_{S \vee T} \cap \{S = T\} &amp;= \mathcal{F}_{S \wedge T} \cap \{S = T\} = \mathcal{F}_S \cap \{S = T\}.
\end{align*}</span></p>
<p><strong>(4) 的证明：</strong> 只需证 <span class="tex-math">\mathcal{F}_{S \vee T} \subseteq \{A \cup B : A \in \mathcal{F}_S,\ B \in \mathcal{F}_T,\ A \cap B = \varnothing\}</span>。设 <span class="tex-math">C \in \mathcal{F}_{S \vee T}</span>，将其分解为 <span class="tex-math tex-display">C = \bigl(C \cap \{S \le T\}\bigr) \cup \bigl(C \cap \{S &gt; T\}\bigr),</span> 其中 <span class="tex-math tex-display">C \cap \{S \le T\} \in \mathcal{F}_{S \vee T} \cap \{S \le T\} = \mathcal{F}_T \cap \{S \le T\} \subseteq \mathcal{F}_T,</span> 同理 <span class="tex-math">C \cap \{S &gt; T\} \in \mathcal{F}_S</span>，且两项互不相交。</p>
</div>

### §3.2　条件期望与【原件此处模糊】鞅

<div class="exam-body" v-pre>
<p><strong>命题</strong> 设 <span class="tex-math">X \in L^1</span>，<span class="tex-math">X_n := \mathbb{E}[X \mid \mathcal{F}_n]</span>。则对任意有限（离散）停时 <span class="tex-math">T</span>，有 <span class="tex-math tex-display">X_T = \mathbb{E}[X \mid \mathcal{F}_T].</span></p>
<p><strong>证明：</strong> <strong>Step 1</strong>：证明 <span class="tex-math">X_T \in \mathcal{F}_T</span>，即证 <span class="tex-math">\forall n \in \mathbb{N}</span> 及任意可测集 <span class="tex-math">A</span>，<span class="tex-math">\{X_T \in A\} \cap \{T \le n\} \in \mathcal{F}_n</span>。事实上， <span class="tex-math tex-display">\{X_T \in A\} \cap \{T \le n\}
  = \bigcup_{m=0}^{n} \bigl(\{X_m \in A\} \cap \{T = m\}\bigr)
  \in \bigvee_{m=0}^{n} \mathcal{F}_m \subseteq \mathcal{F}_n.</span></p>
<p><strong>Step 2</strong>：证明 <span class="tex-math">\forall A \in \mathcal{F}_T</span>，有 <span class="tex-math">\displaystyle\int_A X_T = \int_A \mathbb{E}(X \mid \mathcal{F}_T)</span>。对任意 <span class="tex-math">n</span>，因 <span class="tex-math">A \cap \{T = n\} \in \mathcal{F}_n</span>，有 <span class="tex-math tex-display">\int_{A \cap \{T = n\}} X_T = \int_{A \cap \{T = n\}} X_n = \int_{A \cap \{T = n\}} X.</span> 对 <span class="tex-math">n</span> 求和，即得 <span class="tex-math">\displaystyle\int_A X_T = \int_A X</span>，<span class="tex-math">\forall A \in \mathcal{F}_T</span>。</p>
<p><strong>引理</strong> 设 <span class="tex-math">\mathcal{G}, \mathcal{H}</span> 为两个 <span class="tex-math">\sigma</span>-代数，<span class="tex-math">\xi, \eta</span> 可积，<span class="tex-math">A \in \mathcal{G} \cap \mathcal{H}</span>。若 <span class="tex-math">\mathcal{G} \cap A = \mathcal{H} \cap A</span> 且在 <span class="tex-math">A</span> 上 <span class="tex-math">\xi = \eta</span> a.s.，则在 <span class="tex-math">A</span> 上 <span class="tex-math tex-display">\mathbb{E}[\xi \mid \mathcal{G}] = \mathbb{E}[\eta \mid \mathcal{H}] \quad \text{a.s.}</span></p>
<p><strong>证明：</strong> 令 <span class="tex-math">B = A \cap \bigl\{\mathbb{E}[\xi \mid \mathcal{G}] &gt; \mathbb{E}[\eta \mid \mathcal{H}]\bigr\}</span>，只需证 <span class="tex-math">\mathbb{P}(B) = 0</span>。</p>
<p>先证 <span class="tex-math">B \in \mathcal{G} \cap \mathcal{H}</span>。注意 <span class="tex-math tex-display">B = \bigl\{\mathbf{1}_A \mathbb{E}[\xi \mid \mathcal{G}] &gt; \mathbf{1}_A \mathbb{E}[\eta \mid \mathcal{H}]\bigr\}.</span> 显然 <span class="tex-math">\mathbf{1}_A \mathbb{E}[\xi \mid \mathcal{G}] \in \mathcal{G}</span>。为证 <span class="tex-math">\mathbf{1}_A \mathbb{E}[\xi \mid \mathcal{G}] \in \mathcal{H}</span>，只需证 <span class="tex-math">\forall x \in \mathbb{R}</span>，<span class="tex-math">\bigl\{\mathbf{1}_A \mathbb{E}[\xi \mid \mathcal{G}] \le x\bigr\} \in \mathcal{H}</span>： <span class="tex-math tex-display">\begin{cases}
  x &lt; 0: &amp; \mathrm{LHS} = A \cap \bigl\{\mathbb{E}[\xi \mid \mathcal{G}] \le x\bigr\} \in A \cap \mathcal{G} = \mathcal{H} \cap A \subseteq \mathcal{H}, \\
  x \ge 0: &amp; \mathrm{LHS} = A^c \cup \Bigl(A \cap \bigl\{\mathbb{E}[\xi \mid \mathcal{G}] \le x\bigr\}\Bigr) \in \mathcal{H}.
\end{cases}</span> 类似地，<span class="tex-math">\mathbf{1}_A \mathbb{E}[\eta \mid \mathcal{H}] \in \mathcal{G} \cap \mathcal{H}</span>，故 <span class="tex-math">B \in \mathcal{G} \cap \mathcal{H}</span>。</p>
<p>再考虑 <span class="tex-math">\mathbb{E}\Bigl[\mathbf{1}_B \bigl(\mathbb{E}[\xi \mid \mathcal{G}] - \mathbb{E}[\eta \mid \mathcal{H}]\bigr)\Bigr]</span>。由于 <span class="tex-math">B \subseteq A</span> 且在 <span class="tex-math">A</span> 上 <span class="tex-math">\xi = \eta</span> a.s.，有 <span class="tex-math tex-display">\mathbb{E}\bigl[\mathbb{E}[\xi \mid \mathcal{G}]\mathbf{1}_B\bigr]
  = \mathbb{E}[\xi \mathbf{1}_B]
  = \mathbb{E}[\eta \mathbf{1}_B]
  = \mathbb{E}\bigl[\mathbb{E}[\eta \mid \mathcal{H}]\mathbf{1}_B\bigr].</span> 因此 <span class="tex-math tex-display">\mathbb{E}\Bigl[\mathbf{1}_B \bigl(\mathbb{E}[\xi \mid \mathcal{G}] - \mathbb{E}[\eta \mid \mathcal{H}]\bigr)\Bigr] = 0
  \Longrightarrow \mathbb{P}(B) = 0</span> （因若 <span class="tex-math">\mathbb{E}\bigl[X \mathbf{1}_{\{X &gt; 0\} \cap B}\bigr] = 0</span>，则对 <span class="tex-math">\forall \varepsilon&gt; 0</span>，<span class="tex-math">0 = \mathbb{E}\bigl[X \mathbf{1}_{\{X &gt; 0\} \cap B}\bigr] \ge \mathbb{E}\bigl[X \mathbf{1}_{B \cap \{X &gt; \varepsilon\}}\bigr] \ge \varepsilon\,\mathbb{P}(B \cap \{X &gt; \varepsilon\})</span>）。</p>
<p>从而在 <span class="tex-math">A</span> 上 <span class="tex-math">\mathbb{E}[\xi \mid \mathcal{G}] \le \mathbb{E}[\eta \mid \mathcal{H}]</span> a.s.。由对称性即得 <span class="tex-math">\mathbb{E}[\xi \mid \mathcal{G}] = \mathbb{E}[\eta \mid \mathcal{H}]</span> on <span class="tex-math">A</span> a.s.。</p>
<p><strong><span class="tex-math">X_T = \mathbb{E}{[}X \mid \mathcal{F}_T{]}</span> 的另证：</strong> 令 <span class="tex-math">A = \{T = n\} \in \mathcal{F}_T \cap \mathcal{F}_n</span>，则 <span class="tex-math">\mathcal{F}_T \cap \{T = n\} = \mathcal{F}_n \cap \{T = n\}</span>。由上述引理，在 <span class="tex-math">A</span> 上有 <span class="tex-math tex-display">\mathbb{E}[X \mid \mathcal{F}_T] = \mathbb{E}[X \mid \mathcal{F}_n] = X_n = X_T \quad \text{a.s.} </span></p>
<p><strong>命题</strong> 设 <span class="tex-math">S, T</span> 为停时，<span class="tex-math">X \in \mathcal{F}_T</span> 可积，则 <span class="tex-math tex-display">\mathbb{E}[X \mid \mathcal{F}_S] = \mathbb{E}[X \mid \mathcal{F}_{S \wedge T}] \quad \text{a.s.}</span></p>
<p><strong>证明：</strong> 在 <span class="tex-math">\{S \le T\}</span> 上，<span class="tex-math">\mathcal{F}_S \cap \{S \le T\} = \mathcal{F}_{S \wedge T} \cap \{S \le T\}</span>，故由引理得 <span class="tex-math tex-display">\mathbb{E}[X \mid \mathcal{F}_S] = \mathbb{E}[X \mid \mathcal{F}_{S \wedge T}] \quad \text{a.s.}</span> 在 <span class="tex-math">\{S &gt; T\}</span> 上，由 <span class="tex-math">\mathcal{F}_{S \wedge T} \cap \{S &gt; T\} = \mathcal{F}_T \cap \{S &gt; T\}</span> 与 <span class="tex-math">\mathcal{F}_S \cap \{S &gt; T\} = \mathcal{F}_{S \vee T} \cap \{S &gt; T\}</span> 及 <span class="tex-math">X \in \mathcal{F}_T \subseteq \mathcal{F}_{S \vee T}</span>，得 <span class="tex-math tex-display">\begin{align*}
  \mathbb{E}[X \mid \mathcal{F}_{S \wedge T}] &amp;= \mathbb{E}[X \mid \mathcal{F}_T] = X \quad \text{a.s.}, \\
  \mathbb{E}[X \mid \mathcal{F}_S] &amp;= \mathbb{E}[X \mid \mathcal{F}_{S \vee T}] = X \quad \text{a.s.}
\end{align*}</span> 综上结论成立。</p>
<p>特别地，取 <span class="tex-math">X = \mathbb{E}[Y \mid \mathcal{F}_T]</span>，则有 <span class="tex-math tex-display">\mathbb{E}\bigl[\mathbb{E}[Y \mid \mathcal{F}_T] \mid \mathcal{F}_S\bigr]
  = \mathbb{E}\bigl[\mathbb{E}[Y \mid \mathcal{F}_T] \mid \mathcal{F}_{S \wedge T}\bigr]
  = \mathbb{E}[Y \mid \mathcal{F}_{S \wedge T}]
  = \mathbb{E}\bigl[\mathbb{E}[Y \mid \mathcal{F}_S] \mid \mathcal{F}_T\bigr].</span></p>
<p><strong>定义（鞅）</strong> 设 <span class="tex-math">\{X_n\}</span> 为实值随机过程（s.p.），<span class="tex-math">\{\mathcal{F}_n\}</span> 为滤子。若 <span class="tex-math">\forall n \ge 0</span> 有：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\mathbb{E}|X_n| &lt; \infty</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">X_n \in \mathcal{F}_n</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\mathbb{E}(X_{n+1} \mid \mathcal{F}_n) = X_n</span> a.s.，</p>
</dd>
</dl>
<p>则称 <span class="tex-math">\{(X_n, \mathcal{F}_n)\}</span> 为<strong>鞅</strong>；若 (3) 中“<span class="tex-math">=</span>”改为“<span class="tex-math">\ge</span>”则称为<strong>下鞅</strong>，改为“<span class="tex-math">\le</span>”则称为<strong>上鞅</strong>。</p>
<p>一般【原件此处模糊】自然过滤 <span class="tex-math">\mathcal{F}_n^X = \sigma(X_1, \dots, X_n)</span>。若 <span class="tex-math">(X_n, \mathcal{F}_n)</span> 为鞅，则 <span class="tex-math">\{X_n, \mathcal{F}_n^X\}</span> 也为鞅（【原件此处模糊】）。</p>
<p><strong>命题</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">X_n</span> 为 <span class="tex-math">\mathbb{F}</span>-上鞅 <span class="tex-math">\iff -X_n</span> 为 <span class="tex-math">\mathbb{F}</span>-下鞅．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\mathbb{E}(X_{n+1} \mid \mathcal{F}_n) \stackrel{\mathrm{a.s.}}{=} X_n \iff \forall m &gt; n,\ \mathbb{E}(X_m \mid \mathcal{F}_n) = X_n\ \mathrm{a.s.}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>若 <span class="tex-math">X_n</span> 为下鞅，则 <span class="tex-math">\mathbb{E}X_n \uparrow</span>；进一步，下鞅为鞅 <span class="tex-math">\iff \mathbb{E}X_n = \mathrm{const}</span>．</p>
</dd>
</dl>
<p><strong>例</strong> 设 <span class="tex-math">X_1, X_2, \dots</span> 独立，<span class="tex-math">\mathbb{E}X_i = 0</span>，<span class="tex-math">S_n = X_1 + \cdots + X_n</span>．则 <span class="tex-math tex-display">\mathbb{E}(S_{n+1} \mid \mathcal{F}_n)
= S_n + \mathbb{E}(X_{n+1} \mid \mathcal{F}_n)
\stackrel{\text{独立}}{=} S_n + \mathbb{E}X_{n+1}
= S_n.</span> 因此 <span class="tex-math">\{S_n\}</span> 为 <span class="tex-math">\mathbb{F}^X</span>-鞅．</p>
<p><strong>例</strong> 承上例，若 <span class="tex-math">\mathbb{E}X_i^2 = \sigma^2 &lt; \infty</span>，则 <span class="tex-math">(S_n^2 - n\sigma^2, \mathcal{F}_n^X)</span> 为鞅．事实上， <span class="tex-math tex-display">\begin{align*}
\mathbb{E}(S_{n+1}^2 \mid \mathcal{F}_n)
&amp;= \mathbb{E}\bigl((S_n + X_{n+1})^2 \mid \mathcal{F}_n\bigr) \\
&amp;= S_n^2 + \mathbb{E}X_{n+1}^2 + \overset{0}{\cancel{2\mathbb{E}(S_n X_{n+1} \mid \mathcal{F}_n)}},
\end{align*}</span> 从而 <span class="tex-math tex-display">\begin{align*}
\mathbb{E}\bigl(S_{n+1}^2 - (n+1)\sigma^2 \mid \mathcal{F}_n\bigr)
&amp;= S_n^2 - n\sigma^2 + \mathbb{E}X_{n+1}^2 - \sigma^2 \\
&amp;= S_n^2 - n\sigma^2.
\end{align*}</span></p>
<p><strong>例（乘积鞅）</strong> 设 <span class="tex-math">X_1, X_2, \dots</span> 为独立正值随机变量，<span class="tex-math">\mathbb{E}X_i = 1</span>，<span class="tex-math">M_n = \prod_{i=1}^n X_i</span>，则 <span class="tex-math">\{M_n, \mathcal{F}_n^X\}</span> 为鞅． 由独立性及 <span class="tex-math">\mathbb{E}X_i = 1</span>，有 <span class="tex-math tex-display">\begin{align*}
\mathbb{E}(M_{n+1} \mid \mathcal{F}_n)
&amp;= \mathbb{E}(M_n X_{n+1} \mid \mathcal{F}_n) \\
&amp;= M_n\,\mathbb{E}(X_{n+1} \mid \mathcal{F}_n) \\
&amp;= M_n\,\mathbb{E}X_{n+1} = M_n.
\end{align*}</span></p>
<p><strong>例（Wald 鞅）</strong> 设 <span class="tex-math">X_1, X_2, \dots</span> 独立且 <span class="tex-math">0 &lt; \mathbb{E}\mathrm{e}^{\lambda X_i} &lt; \infty</span>，则 <span class="tex-math tex-display">\prod_{i=1}^n \frac{\mathrm{e}^{\lambda X_i}}{\mathbb{E}\mathrm{e}^{\lambda X_i}}
= \frac{\mathrm{e}^{\lambda S_n}}{\prod_{i=1}^n \mathbb{E}\mathrm{e}^{\lambda X_i}}</span> 构成鞅，称为 Wald 鞅．</p>
<p><strong>例（马氏链与调和函数）</strong> 设 <span class="tex-math">Y_0, Y_1, \dots</span> 为马氏链，具有转移概率矩阵 <span class="tex-math">P</span>，<span class="tex-math">P_{ij} = \mathbb{P}(Y_{n+1} = j \mid Y_n = i)</span>． 设 <span class="tex-math">f</span> 满足 <span class="tex-math">f(i) = \sum_j P_{ij} f(j)</span>，则 <span class="tex-math">(f(Y_n), \mathcal{F}_n^Y)</span> 为鞅： <span class="tex-math tex-display">\begin{align*}
\mathbb{E}\bigl[f(Y_{n+1}) \mid \mathcal{F}_n^Y\bigr]
&amp;= \mathbb{E}\bigl[f(Y_{n+1}) \mid Y_0, \dots, Y_n\bigr] \\
&amp;= \mathbb{E}\bigl[f(Y_{n+1}) \mid Y_n\bigr] \\
&amp;= \sum_j f(j)\,\mathbb{P}(Y_{n+1} = j \mid Y_n = i) \\
&amp;= \sum_j P_{ij} f(j) = f(i) = f(Y_n) \qquad (\text{在 } \{Y_n = i\} \text{ 上}).
\end{align*}</span> 更一般地，若 <span class="tex-math">Pv = \lambda v</span>，令 <span class="tex-math">v = \begin{pmatrix} f(1) \\ f(2) \\ \vdots \end{pmatrix}</span>，即 <span class="tex-math">\sum_j P_{ij} f(j) = \lambda f(i)</span>（<span class="tex-math">\forall i</span>），则 <span class="tex-math">(\lambda^{-n} f(Y_n), \mathcal{F}_n^Y)</span> 为鞅．</p>
<p><strong>例（Pólya 罐子模型）</strong> <span class="tex-math">0</span> 时刻罐中有一红一绿两个球，每个时刻抽一个球，记下颜色之后放回，再放入一个同色的球． 设 <span class="tex-math">X_n</span> 为 <span class="tex-math">n</span> 时刻红球所占比例，<span class="tex-math">Y_n</span> 为 <span class="tex-math">n</span> 时刻红球个数，则 <span class="tex-math">Y_n = (n+2)X_n</span>，且 <span class="tex-math">X_n</span> 为鞅．</p>
<p><strong>证明：</strong> 考虑 <span class="tex-math">\mathbb{E}[Y_{n+1} \mid Y_n]</span>．对 <span class="tex-math">1 \le k \le n+1</span>（此时罐中有 <span class="tex-math">k</span> 红、<span class="tex-math">n+2-k</span> 绿）， <span class="tex-math tex-display">\mathbb{E}[Y_{n+1} \mid Y_n = k]
= \frac{k(n+2-k)}{n+2} + \frac{(k+1)k}{n+2}
= k\,\frac{n+3}{n+2}.</span> 因此 <span class="tex-math">\mathbb{E}[Y_{n+1} \mid Y_n] = Y_n \cdot \dfrac{n+3}{n+2}</span>．又因为 <span class="tex-math">X_{n+1} = \dfrac{Y_{n+1}}{n+3}</span>，故 <span class="tex-math tex-display">\mathbb{E}[X_{n+1} \mid Y_n] = X_n \implies \mathbb{E}[X_{n+1} \mid X_n] = X_n.</span> 又因 <span class="tex-math">X_n</span> 为马氏过程，故 <span class="tex-math">\mathbb{E}(X_{n+1} \mid \mathcal{F}_n^X) = X_n</span>．</p>
<p><strong>例（似然比鞅）</strong> 设随机变量 <span class="tex-math">Y_0, Y_1, \dots</span> i.i.d.，<span class="tex-math">f_0, f_1</span> 为概率密度函数（p.d.f.），令 <span class="tex-math tex-display">X_n = \frac{f_1(Y_0)\cdots f_1(Y_n)}{f_0(Y_0)f_0(Y_1)\cdots f_0(Y_n)}.</span> 若 <span class="tex-math">Y_0 \sim f_0</span>，则 <span class="tex-math">(X_n, \mathcal{F}_n^Y)</span> 为鞅： <span class="tex-math tex-display">\begin{align*}
\mathbb{E}[X_{n+1} \mid \mathcal{F}_n^Y]
&amp;= X_n\,\mathbb{E}\!\left[\frac{f_1(Y_{n+1})}{f_0(Y_{n+1})} \,\middle|\, \mathcal{F}_n^Y\right] \\
&amp;= X_n\,\mathbb{E}\!\left[\frac{f_1(Y_{n+1})}{f_0(Y_{n+1})}\right] \\
&amp;= X_n \int \frac{f_1(y)}{f_0(y)}\,f_0(y)\,\mathrm{d}y = X_n.
\end{align*}</span></p>
<p><strong>例（鞅差序列）</strong> 设 <span class="tex-math">Y_n</span> 为 <span class="tex-math">\mathcal{F}_n</span>-适应随机过程（s.p.），令 <span class="tex-math tex-display">X_n = \sum_{i=1}^n \bigl(Y_i - \mathbb{E}[Y_i \mid \mathcal{F}_{i-1}]\bigr),</span> 则 <span class="tex-math">\mathbb{E}[X_{n+1} \mid \mathcal{F}_n] = X_n</span>（为鞅），其鞅差满足 <span class="tex-math">\mathbb{E}[X_{n+1} - X_n \mid \mathcal{F}_n] = 0</span>． 特别地，<span class="tex-math">\mathbb{E}[Y_{n+1} \mid \mathcal{F}_n] = 0 \implies \sum_{i=1}^n Y_i</span> 为鞅． 更一般地， <span class="tex-math tex-display">X_n = \sum_{i=1}^n \bigl(Y_i - \mathbb{E}[Y_i \mid \mathcal{F}_{i-1}]\bigr)\,g_i(Y_1, \dots, Y_{i-1}),</span> 若可积，则为 <span class="tex-math">\mathcal{F}_n</span>-鞅．</p>
<p><strong>例（Doob 鞅与条件期望族的一致可积性）</strong> <span class="tex-math">\forall Y \in L^1</span>，<span class="tex-math">\forall \{\mathcal{F}_n\}</span>，令 <span class="tex-math">X_n = \mathbb{E}[Y \mid \mathcal{F}_n]</span>，则 <span class="tex-math">X_n</span> 为鞅． 当 <span class="tex-math">\mathcal{F}_n \uparrow \mathcal{F}_\infty \ni Y</span> 时，<span class="tex-math">X_\infty = Y</span>；当 <span class="tex-math">\mathcal{F}_0 = \{\varnothing, \Omega\}</span> 时，<span class="tex-math">X_0 = \mathbb{E}[Y \mid \mathcal{F}_0] = \mathbb{E}Y</span>．</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>序列 <span class="tex-math">\{X_n\}</span> 为一致可积鞅，且任一一致可积鞅均可写作如上形式．</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>族 <span class="tex-math">\bigl\{\mathbb{E}[Y \mid \mathcal{G}] \;\big|\; \mathcal{G} \subseteq \mathcal{F}\bigr\}</span> 一致可积．</p>
</dd>
</dl>
<p><strong>证明：</strong> 回忆 <span class="tex-math">\{X_n\}</span> 一致可积是指 <span class="tex-math tex-display">\sup_n \mathbb{E}\bigl[|X_n|\mathbf{1}_{\{|X_n| \ge M\}}\bigr] \to 0 \qquad (M \to \infty).</span> 因此要证：<span class="tex-math">\forall \varepsilon &gt; 0</span>，<span class="tex-math">\exists M</span>，使得 <span class="tex-math">\forall \mathcal{G}</span>， <span class="tex-math tex-display">\mathbb{E}\Bigl[\bigl|\mathbb{E}[Y \mid \mathcal{G}]\bigr|\mathbf{1}_{\{|\mathbb{E}[Y \mid \mathcal{G}]| &gt; M\}}\Bigr] &lt; \varepsilon.</span> 记左端为 <span class="tex-math">\mathrm{LHS}</span>，则由条件 Jensen 不等式与条件期望的定义， <span class="tex-math tex-display">\begin{align*}
\mathrm{LHS}
&amp;\le \mathbb{E}\Bigl[\mathbb{E}[|Y| \mid \mathcal{G}]\,\mathbf{1}_{\{\mathbb{E}[|Y| \mid \mathcal{G}] &gt; M\}}\Bigr] \\
&amp;= \mathbb{E}\Bigl[|Y|\,\mathbf{1}_{\{\mathbb{E}[|Y| \mid \mathcal{G}] &gt; M\}}\Bigr].
\end{align*}</span> 又由 Markov 不等式， <span class="tex-math tex-display">\mathbb{P}\bigl(\mathbb{E}[|Y| \mid \mathcal{G}] &gt; M\bigr)
\le \frac{\mathbb{E}\bigl[\mathbb{E}[|Y| \mid \mathcal{G}]\bigr]}{M}
= \frac{\mathbb{E}|Y|}{M} \to 0 \qquad (M \to \infty),</span> 且该收敛对 <span class="tex-math">\mathcal{G}</span> 一致．由积分的绝对连续性即得结论．</p>
<p><strong>命题</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">X_n</span> 为鞅，<span class="tex-math">\varphi</span> 为凸函数且 <span class="tex-math">\mathbb{E}|\varphi(X_n)| &lt; \infty</span>，则 <span class="tex-math">\{\varphi(X_n)\}</span> 为下鞅．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">X_n</span> 为下鞅，<span class="tex-math">\varphi</span> 为递增凸函数且 <span class="tex-math">\mathbb{E}|\varphi(X_n)| &lt; \infty</span>，则 <span class="tex-math">\{\varphi(X_n)\}</span> 为下鞅．</p>
</dd>
</dl>
<p><strong>注（平方可积鞅）</strong> 若 <span class="tex-math">X_n</span> 为平方可积鞅，则 <span class="tex-math tex-display">\mathbb{E}X_n^2 = \mathbb{E}X_0^2 + \sum_{k=1}^n \mathbb{E}(X_k - X_{k-1})^2.</span> 记 <span class="tex-math">S_n = \sum_{i=0}^n Y_i</span>（其中 <span class="tex-math">Y_i</span> 为鞅差，<span class="tex-math">\mathbb{E}Y_i = 0</span>），对 <span class="tex-math">k &lt; m</span> 有 <span class="tex-math tex-display">\mathbb{E}(Y_k Y_m)
= \mathbb{E}\bigl(\mathbb{E}(Y_k Y_m \mid \mathcal{F}_k)\bigr)
= \mathbb{E}\bigl(Y_k\,\mathbb{E}(Y_m \mid \mathcal{F}_k)\bigr) = 0,</span> 从而 <span class="tex-math">\mathbb{E}S_n^2 = \sum_{i=0}^n \mathrm{Var}\,Y_i = \sum_{i=0}^n \mathbb{E}Y_i^2</span>．</p>
</div>

### §3.2　 鞅收敛定理

<div class="exam-body" v-pre>
<p><strong>定义（鞅变换）</strong> 设 <span class="tex-math">X \in \mathbb{F}</span>，<span class="tex-math">H = (H_n)</span> 为可料过程，定义 <span class="tex-math tex-display">(H \cdot X)_n := \sum_{k=1}^n H_k (X_k - X_{k-1}).</span> 若 <span class="tex-math">X</span> 为鞅，则称 <span class="tex-math">H \cdot X</span> 为鞅变换．</p>
<p>鞅变换具有如下性质（在适当有界或可积条件下）：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">X</span> 为鞅 <span class="tex-math">\implies H \cdot X</span> 为鞅．</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">X</span> 为非负上/下鞅 <span class="tex-math">\implies H \cdot X</span> 为非负上/下鞅（注：标准情形为可料过程 <span class="tex-math">H \ge 0</span>，若 <span class="tex-math">X</span> 为上/下鞅则 <span class="tex-math">H \cdot X</span> 为上/下鞅）．</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">X</span> 为 <span class="tex-math">\mathbb{F}</span>-（下）鞅，<span class="tex-math">N</span> 为停时 <span class="tex-math">\implies X^N = \{X_{n \wedge N}\}</span> 为 <span class="tex-math">\mathbb{F}</span>-（下）鞅．</p>
</dd>
</dl>
<p><strong>停时保持（下）鞅性的证明：</strong> <span class="tex-math tex-display">\begin{align*}
\mathbb{E}[X_{N \wedge (n+1)} \mid \mathcal{F}_n]
&amp;= \mathbb{E}\bigl[X_{N \wedge (n+1)}\mathbf{1}_{\{N \le n\}} \mid \mathcal{F}_n\bigr]
 + \mathbb{E}\bigl[X_{N \wedge (n+1)}\mathbf{1}_{\{N &gt; n\}} \mid \mathcal{F}_n\bigr] \\
&amp;= X_{n \wedge N} + \mathbf{1}_{\{N &gt; n\}}\,\mathbb{E}[X_{n+1} - X_n \mid \mathcal{F}_n] \\
&amp;= X_{n \wedge N} \qquad (\text{下鞅情形为 } \ge X_{n \wedge N}).
\end{align*}</span> 也可由鞅变换得到：取 <span class="tex-math">H_n = \mathbf{1}_{\{N \ge n\}} \in \mathcal{F}_{n-1}</span>，则 <span class="tex-math">(H \cdot X)_n = X_{n \wedge N} - X_0</span>（原稿记作 <span class="tex-math">X_{n \wedge N}</span>，当 <span class="tex-math">X_0 = 0</span> 时一致）．</p>
<p><strong>定理（Doob 分解）</strong> 对任意 <span class="tex-math">\mathcal{F}_n</span>-适应可积随机过程 <span class="tex-math">X_n</span>，存在唯一的分解 <span class="tex-math tex-display">X_n = M_n + A_n,</span> 其中 <span class="tex-math">(M_n, \mathcal{F}_n)</span> 为鞅，<span class="tex-math">A_n</span> 为可料过程（且 <span class="tex-math">A_0 = 0</span>）．特别地，<span class="tex-math">X_n</span> 为下鞅 <span class="tex-math">\iff A_n</span> 不减．</p>
<p><strong>证明：</strong> 先证唯一性： <span class="tex-math tex-display">\mathbb{E}(X_{n+1} \mid \mathcal{F}_n)
= \mathbb{E}(M_{n+1} \mid \mathcal{F}_n) + \mathbb{E}(A_{n+1} \mid \mathcal{F}_n)
= M_n + A_{n+1},</span> 从而 <span class="tex-math tex-display">\mathbb{E}(X_{n+1} - X_n \mid \mathcal{F}_n) = A_{n+1} - A_n.</span> 于是 <span class="tex-math tex-display">A_n = \sum_{k=1}^n \bigl(\mathbb{E}[X_k \mid \mathcal{F}_{k-1}] - X_{k-1}\bigr) + A_0
    = \sum_{k=1}^n \mathbb{E}[X_k - X_{k-1} \mid \mathcal{F}_{k-1}] \qquad (A_0 = 0),</span> 且 <span class="tex-math tex-display">\begin{align*}
M_n = X_n - A_n
&amp;= X_n - \sum_{k=1}^n \bigl(\mathbb{E}[X_k \mid \mathcal{F}_{k-1}] - X_{k-1}\bigr) \\
&amp;= X_n - \mathbb{E}[X_n \mid \mathcal{F}_{n-1}] + X_{n-1} - \mathbb{E}[X_{n-1} \mid \mathcal{F}_{n-2}] + \cdots \\
&amp;= \sum_{k=1}^n \bigl(X_k - \mathbb{E}(X_k \mid \mathcal{F}_{k-1})\bigr) + X_0.
\end{align*}</span> 存在性：按上述显式公式定义 <span class="tex-math">A_n</span> 与 <span class="tex-math">M_n</span> 直接验证即得．</p>
<p><strong>命题</strong> 在以上 Doob 分解中，若 <span class="tex-math">X_n</span> 为一致 <span class="tex-math">L^1</span> 有界（或一致可积）下鞅，则 <span class="tex-math">M_n, A_n</span> 均为一致 <span class="tex-math">L^1</span> 有界（或一致可积）．</p>
<p><strong>证明：</strong> 设 <span class="tex-math">\sup_n \mathbb{E}|X_n| &lt; \infty</span>．由 <span class="tex-math">X_n = M_n + A_n</span> 及 <span class="tex-math">M_n</span> 为鞅，有 <span class="tex-math tex-display">\mathbb{E}A_n = \mathbb{E}[-M_n + X_n] \le \mathbb{E}|X_n| - \mathbb{E}M_1.</span> 因 <span class="tex-math">A_n \ge 0</span>，故 <span class="tex-math">\{A_n\}</span> 一致 <span class="tex-math">L^1</span> 有界，从而 <span class="tex-math">\{M_n\}</span> 亦一致 <span class="tex-math">L^1</span> 有界．</p>
<p><strong>例</strong> 设 <span class="tex-math">X_n = \sum_{i=1}^n \mathbf{1}_{B_i}</span>，其中 <span class="tex-math">B_i \in \mathcal{F}_i</span>．则 <span class="tex-math tex-display">\mathbb{E}(X_{n+1} \mid \mathcal{F}_n) - X_n
= \sum_{i=1}^n \mathbf{1}_{B_i} + \mathbb{E}[\mathbf{1}_{B_{n+1}} \mid \mathcal{F}_n] - \sum_{i=1}^n \mathbf{1}_{B_i}
= A_{n+1} - A_n,</span> 故 <span class="tex-math tex-display">A_{n+1} - A_n = \mathbb{P}(B_{n+1} \mid \mathcal{F}_n), \qquad
A_n = \sum_{i=1}^n \mathbb{P}(B_i \mid \mathcal{F}_{i-1}), \qquad
M_n = X_n - A_n.</span> 由此（后续见广义第二 Borel–Cantelli 引理）有 <span class="tex-math tex-display">\{B_i\ \mathrm{i.o.}\}
= \left\{\sum_{i=1}^\infty \mathbf{1}_{B_i} = \infty\right\}
\stackrel{\mathrm{a.s.}}{=}
\left\{\sum_{i=1}^\infty \mathbb{P}(B_i \mid \mathcal{F}_{i-1}) = \infty\right\},</span> 因此 <span class="tex-math tex-display">\mathbb{P}(B_i\ \mathrm{i.o.})
= \mathbb{P}\!\left(\sum_{i=1}^\infty \mathbb{P}(B_i \mid \mathcal{F}_{i-1}) = \infty\right).</span></p>
<p><strong>定理（Doob 下鞅上穿不等式）</strong> 设 <span class="tex-math">X_n</span> 为下鞅，<span class="tex-math">U_n</span> 为前 <span class="tex-math">n</span> 步对区间 <span class="tex-math">[a, b]</span>（<span class="tex-math">a &lt; b</span>）的上穿次数，则 <span class="tex-math tex-display">(b - a)\,\mathbb{E}U_n \le \mathbb{E}(X_n - a)^+ - \mathbb{E}(X_0 - a)^+.</span></p>
<p><strong>定理（下鞅收敛定理）</strong> 设 <span class="tex-math">X_n</span> 为下鞅，若 <span class="tex-math tex-display">\sup_n \mathbb{E}X_n^+ &lt; \infty \quad \bigl(\iff \sup_n \mathbb{E}|X_n| &lt; \infty\bigr),</span> 则存在随机变量 <span class="tex-math">X</span> 使得 <span class="tex-math">X_n \xrightarrow{\mathrm{a.s.}} X</span>，且 <span class="tex-math">\mathbb{E}|X| &lt; \infty</span>．</p>
<p><strong>证明：</strong> 对任意 <span class="tex-math">a &lt; b</span>，由 Doob 上穿不等式， <span class="tex-math tex-display">(b - a)\,\mathbb{E}U_n
\le \mathbb{E}(X_n - a)^+ - \mathbb{E}(X_0 - a)^+
\le \mathbb{E}X_n^+ + |a|
\le \sup_n \mathbb{E}X_n^+ + |a| =: M.</span> 由单调收敛定理（MCT），令 <span class="tex-math">n \to \infty</span>，得 <span class="tex-math">(b - a)\,\mathbb{E}U &lt; \infty \implies U &lt; \infty\ \mathrm{a.s.}</span> 从而对任意有理数 <span class="tex-math">a &lt; b</span>， <span class="tex-math tex-display">\mathbb{P}\Bigl(\liminf_{n\to\infty} X_n &lt; a &lt; b &lt; \limsup_{n\to\infty} X_n\Bigr) = 0
\implies \mathbb{P}\Bigl(\liminf_{n\to\infty} X_n \neq \limsup_{n\to\infty} X_n\Bigr) = 0,</span> 即 <span class="tex-math">X_n</span> a.s. 收敛于某极限 <span class="tex-math">X</span>．最后由 Fatou 引理， <span class="tex-math tex-display">\mathbb{E}|X|
= \mathbb{E}\lim_{n\to\infty}|X_n|
\le \liminf_{n\to\infty}\mathbb{E}|X_n|
\le \sup_n \mathbb{E}|X_n| &lt; \infty. </span></p>
<p><strong>推论</strong> 非负上鞅必 a.s. 收敛，且 <span class="tex-math">\mathbb{E}X_\infty \le \mathbb{E}X_0</span>．</p>
<p><strong>推论</strong> 设 <span class="tex-math">X_n</span> 独立，<span class="tex-math">\mathbb{E}X_n = 0</span>，<span class="tex-math">\sum_{n=1}^\infty \mathbb{E}X_n^2 &lt; \infty</span>，则 <span class="tex-math">\sum_{n=1}^\infty X_n</span> a.s. 收敛．</p>
<p><strong>证明：</strong> 令 <span class="tex-math">Y_n = \sum_{i=1}^n X_i</span>，则 <span class="tex-math">Y_n</span> 为鞅，且 <span class="tex-math tex-display">\mathbb{E}|Y_n| \le \sqrt{\mathbb{E}Y_n^2} = \sqrt{\sum_{i=1}^n \mathbb{E}X_i^2} \le \sqrt{\sum_{i=1}^\infty \mathbb{E}X_i^2} &lt; \infty,</span> 即 <span class="tex-math">\sup_n \mathbb{E}|Y_n| &lt; \infty</span>，由鞅收敛定理即得 <span class="tex-math">\sum X_n</span> a.s. 收敛．</p>
<p><strong>注</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\sup_n \mathbb{E}X_n^+ &lt; \infty \nRightarrow X_n \xrightarrow{L^1} X</span>．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>Vitali 收敛定理（若 <span class="tex-math">X_n \xrightarrow{\mathbb{P}} X</span> 或 <span class="tex-math">X_n \xrightarrow{\mathrm{a.s.}} X</span>）： <span class="tex-math tex-display">X_n \xrightarrow{L^1} X \iff \{X_n\}\ \mathrm{U.I.} \quad \bigl(\iff \mathbb{E}|X_n| \to \mathbb{E}|X|\bigr).</span></p>
</dd>
</dl>
<p><strong>例</strong> 设 <span class="tex-math">X_1, X_2, \dots</span> i.i.d.，满足 <span class="tex-math">\mathbb{P}(X_i = 0) = \mathbb{P}(X_i = 2) = \frac{1}{2}</span>，令 <span class="tex-math">Y_n = \prod_{i=1}^n X_i</span>．则 <span class="tex-math tex-display">\mathbb{P}(Y_n \neq 0) = \mathbb{P}(X_i \neq 0,\ 1 \le i \le n) = \left(\frac{1}{2}\right)^n \to 0,</span> 故 <span class="tex-math">Y_n \to 0\ \mathrm{a.s.}</span>，但 <span class="tex-math">\mathbb{E}Y_n = 1</span>，因此 <span class="tex-math">Y_n \mathrel{\overset{L^1}{\cancel{\longrightarrow}}} 0</span>．</p>
<p><strong>注</strong></p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>存在鞅 <span class="tex-math">X_n</span>，使得 <span class="tex-math">X_n \xrightarrow{\mathrm{a.s.}} 0</span>（但不 <span class="tex-math">L^1</span> 收敛）．</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>存在鞅 <span class="tex-math">X_n</span>，不能 a.s. 收敛：取简单对称随机游走（常返）．</p>
</dd>
</dl>
<p><strong>例</strong> 设 <span class="tex-math">\{\xi_n\}</span> 独立，满足 <span class="tex-math tex-display">\mathbb{P}(\xi_n = 1) = 1 - \frac{1}{n^2}, \qquad \mathbb{P}(\xi_n = 1 - n^2) = \frac{1}{n^2}.</span> 则 <span class="tex-math">Y_n = \sum_{k=1}^n \xi_k</span> 为鞅．因为 <span class="tex-math">\sum_{n=1}^\infty \mathbb{P}(\xi_n = 1 - n^2) &lt; \infty</span>，故 <span class="tex-math">\mathbb{P}(\xi_n = 1 - n^2\ \mathrm{i.o.}) = 0</span>，从而 a.s. 对充分大的 <span class="tex-math">n</span> 有 <span class="tex-math">\xi_n = 1</span>，进而 <span class="tex-math">Y_n \to \infty\ \mathrm{a.s.}</span></p>
<p><strong>例</strong> 存在鞅 <span class="tex-math">X_n</span>，满足 <span class="tex-math">\mathbb{E}|X_n| \to \infty</span>，但收敛到一个有限极限．</p>
<p>构造如下：设 <span class="tex-math">X_n</span> 为取整数值的马氏链，转移概率为 <span class="tex-math tex-display">\begin{align*}
\mathbb{P}(X_1 = n+1 \mid X_0 = n)
&amp;= 1 - \mathbb{P}\bigl(X_1 = -(n+1) \mid X_0 = n\bigr)
= \frac{2n+1}{2n+2} \qquad (n = 0, 1, 2, \dots), \\
\mathbb{P}(X_1 = -k \mid X_0 = -k) &amp;= 1 \qquad (k = 1, 2, \dots).
\end{align*}</span> 设 <span class="tex-math">X_0 = 0</span>，可以证明 <span class="tex-math">X_n</span> 为鞅．而且 <span class="tex-math tex-display">\mathbb{P}(X_n\ \text{converges})
= 1 - \mathbb{P}(X_n = n,\ \forall n)
= 1 - \prod_{n=0}^\infty \frac{2n+1}{2n+2}
= 1.</span> 对 <span class="tex-math">1 \le k \le n</span>， <span class="tex-math tex-display">\begin{align*}
\mathbb{P}(X_n = -k)
&amp;= \mathbb{P}(X_0 = 0, \dots, X_{k-1} = k-1,\ X_k = -k) \\
&amp;= \frac{1}{2k}\prod_{j=0}^{k-2} \frac{2j+1}{2j+2}
\ge \frac{1}{2k}\cdot\frac{1}{2k+2},
\end{align*}</span> 从而 <span class="tex-math">\mathbb{E}|X_n| \ge \sum_{k=1}^n k\,\mathbb{P}(X_n = -k) \to \infty</span>．</p>
<p><strong>例</strong> 存在鞅 <span class="tex-math">X_n</span>，满足 <span class="tex-math">X_n \xrightarrow{\mathbb{P}} 0</span>，但 <span class="tex-math">X_n \mathrel{\overset{\mathrm{a.s.}}{\cancel{\longrightarrow}}} 0</span>．</p>
<p>构造非齐次马氏链：令 <span class="tex-math">X_0 = 0</span>，转移概率为 <span class="tex-math tex-display">\begin{align*}
\mathbb{P}(X_n = \pm 1 \mid X_{n-1} = 0) &amp;= \frac{1}{2n}, \qquad
\mathbb{P}(X_n = 0 \mid X_{n-1} = 0) = 1 - \frac{1}{n}, \\
\mathbb{P}(X_n = n X_{n-1} \mid X_{n-1} \neq 0) &amp;= \frac{1}{n}
= 1 - \mathbb{P}(X_n = 0 \mid X_{n-1} \neq 0).
\end{align*}</span> 此时 <span class="tex-math">\mathbb{P}(X_n = 0) = 1 - \dfrac{1}{n} \to 1</span>，故 <span class="tex-math">X_n \xrightarrow{\mathbb{P}} 0</span>． 但 <span class="tex-math tex-display">\mathbb{P}(X_n \neq 0\ \mathrm{i.o.})
= \mathbb{P}\!\Biggl(\sum_{n=1}^\infty \underbrace{\mathbb{P}(X_n \neq 0 \mid X_1, \dots, X_{n-1})}_{= \frac{1}{n}} = \infty\Biggr)
= 1,</span> 因此 <span class="tex-math">X_n \mathrel{\overset{\mathrm{a.s.}}{\cancel{\longrightarrow}}} 0</span>．</p>
<h5 id="recall鞅收敛定理">Recall：鞅收敛定理</h5>
<p><span class="tex-math tex-display">\left.\begin{array}{c}
\sup_n \mathbb{E}X_n^+ &lt; \infty \\[2pt]
\text{下鞅}
\end{array}\right\} \implies X_n \xrightarrow{\mathrm{a.s.}} X.</span></p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/materials/limit-theory-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><strong>定理</strong> 设 <span class="tex-math">X_n</span> 为下鞅，则以下条件等价（t.f.a.e.）：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\{X_n\}</span> 一致可积；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">X_n</span> a.s. 且 <span class="tex-math">L^1</span> 收敛；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">X_n</span> <span class="tex-math">L^1</span> 收敛．</p>
</dd>
</dl>
<p>若 <span class="tex-math">X_n</span> 为鞅，则上述条件还等价于：</p>
<dl class="exam-list">
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\exists</span> 可积随机变量 <span class="tex-math">X</span>，使得 <span class="tex-math">X_n = \mathbb{E}[X \mid \mathcal{F}_n]</span>．</p>
</dd>
</dl>
<p>对于一致可积下鞅，则有：</p>
<dl class="exam-list">
<dt><span>(4)<span class="tex-math">^*</span></span></dt>
<dd>
<p>若 <span class="tex-math">X_n</span> 为一致可积下鞅，则 <span class="tex-math">X_n \le \mathbb{E}(X_\infty \mid \mathcal{F}_n)\ \mathrm{a.s.}</span></p>
</dd>
</dl>
<p><strong>证明：</strong></p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">(1) \implies (2)</span>：<span class="tex-math">\{X_n\}</span> 一致可积 <span class="tex-math">\implies \sup_n \mathbb{E}X_n^+ &lt; \infty</span>，由鞅收敛定理，<span class="tex-math">X_n</span> a.s. 收敛；再由 Vitali 收敛定理，<span class="tex-math">X_n \xrightarrow{L^1} X</span>．</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">(2) \implies (3)</span>：Trivial．</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">(3) \implies (1)</span>：注意到 <span class="tex-math tex-display">\sup_A \bigl|\mathbb{E}|X_n|\mathbf{1}_A - \mathbb{E}|X|\mathbf{1}_A\bigr|
    \le \mathbb{E}|X_n - X| \to 0.</span> 因此对任意 <span class="tex-math">\varepsilon &gt; 0</span>，<span class="tex-math">\exists n_0</span>，使 <span class="tex-math">\forall n \ge n_0</span> 有 <span class="tex-math tex-display">\mathbb{E}|X_n|\mathbf{1}_A \le \mathbb{E}|X|\mathbf{1}_A + \frac{\varepsilon}{2}.</span> 选择 <span class="tex-math">\delta &gt; 0</span> 使当 <span class="tex-math">\mathbb{P}(A) &lt; \delta</span> 时 <span class="tex-math">\mathbb{E}|X|\mathbf{1}_A &lt; \dfrac{\varepsilon}{2}</span>，于是 <span class="tex-math tex-display">\sup_{n \ge n_0} \mathbb{E}|X_n|\mathbf{1}_A &lt; \varepsilon.</span> 结合有限项 <span class="tex-math">n &lt; n_0</span> 的可积性与 <span class="tex-math">\sup_n \mathbb{E}|X_n| &lt; \infty</span>，即得 <span class="tex-math">\{X_n\}</span> 一致可积．</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">(4) \implies (1)</span>：直接利用 <span class="tex-math">\{\mathbb{E}[X \mid \mathcal{G}]\}</span> 一致可积．</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">(1) \implies (4)</span>（鞅情形）：由 <span class="tex-math">(1)</span>，<span class="tex-math">\exists X \in L^1</span> 使得 <span class="tex-math">X_n \xrightarrow{L^1} X</span>．要证 <span class="tex-math">X_n = \mathbb{E}(X \mid \mathcal{F}_n)\ \mathrm{a.s.}</span>，即证 <span class="tex-math">\forall A \in \mathcal{F}_n</span>，<span class="tex-math">\mathbb{E}[X_n\mathbf{1}_A] = \mathbb{E}[X\mathbf{1}_A]</span>． 而 <span class="tex-math">\forall m &gt; n</span>，<span class="tex-math">\mathbb{E}[X_m\mathbf{1}_A] = \mathbb{E}[X_n\mathbf{1}_A]</span>，令 <span class="tex-math">m \to \infty</span> 即得．</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>证 <span class="tex-math">(4)^*</span>：欲证 <span class="tex-math">X_n \le \mathbb{E}(X_\infty \mid \mathcal{F}_n)\ \mathrm{a.s.}</span>，先由下鞅性质及 <span class="tex-math">L^1</span> 收敛易得 <span class="tex-math">\forall A \in \mathcal{F}_n</span>，<span class="tex-math">\mathbb{E}[X_n\mathbf{1}_A] \le \mathbb{E}[X_\infty\mathbf{1}_A]</span>，即 <span class="tex-math tex-display">\forall A \in \mathcal{F}_n, \qquad
    \mathbb{E}\Bigl[\bigl(X_n - \mathbb{E}[X_\infty \mid \mathcal{F}_n]\bigr)\mathbf{1}_A\Bigr] \le 0.</span> 对任意 <span class="tex-math">\varepsilon &gt; 0</span>，令 <span class="tex-math tex-display">A_\varepsilon = \bigl\{X_n - \mathbb{E}[X_\infty \mid \mathcal{F}_n] \ge \varepsilon\bigr\} \in \mathcal{F}_n,</span> 则 <span class="tex-math">0 \ge \varepsilon\,\mathbb{P}(A_\varepsilon)</span>，故 <span class="tex-math">\mathbb{P}(A_\varepsilon) = 0</span>．令 <span class="tex-math">\varepsilon \downarrow 0</span> 即得 <span class="tex-math">X_n \le \mathbb{E}(X_\infty \mid \mathcal{F}_n)\ \mathrm{a.s.}</span></p>
</dd>
</dl>
<p><strong>定理</strong> 设 <span class="tex-math">X \in L^1</span>，<span class="tex-math">\{\mathcal{F}_n\}</span> 为单调递增流（<span class="tex-math">\mathcal{F}_n \uparrow \mathcal{F}_\infty := \sigma(\bigcup_n \mathcal{F}_n)</span>），则 <span class="tex-math tex-display">\mathbb{E}[X \mid \mathcal{F}_n] \xrightarrow[L^1]{\mathrm{a.s.}} \mathbb{E}[X \mid \mathcal{F}_\infty].</span></p>
<p><strong>证明：</strong> <span class="tex-math">M_n = \mathbb{E}[X \mid \mathcal{F}_n]</span> 为一致可积鞅，因此 <span class="tex-math">\exists \eta \in L^1</span> 使得 <span class="tex-math">\mathbb{E}[X \mid \mathcal{F}_n] \xrightarrow[L^1]{\mathrm{a.s.}} \eta</span>，且因每项 <span class="tex-math">\mathbb{E}[X \mid \mathcal{F}_n] \in \mathcal{F}_\infty</span>，可取 <span class="tex-math">\eta</span> 为 <span class="tex-math">\mathcal{F}_\infty</span>-可测． 欲证（T.S.）<span class="tex-math">\eta \stackrel{\mathrm{a.s.}}{=} \mathbb{E}[X \mid \mathcal{F}_\infty]</span>，即 <span class="tex-math">\forall A \in \mathcal{F}_\infty</span>，<span class="tex-math">\mathbb{E}[\eta\mathbf{1}_A] = \mathbb{E}[X\mathbf{1}_A]</span>．</p>
<p>对任意固定的 <span class="tex-math">m</span> 及 <span class="tex-math">\forall A \in \mathcal{F}_m</span>，当 <span class="tex-math">n \ge m</span> 时 <span class="tex-math">A \in \mathcal{F}_n</span>，故 <span class="tex-math tex-display">\mathbb{E}[\eta\mathbf{1}_A]
= \lim_{n\to\infty} \mathbb{E}\bigl[\mathbb{E}[X \mid \mathcal{F}_n]\mathbf{1}_A\bigr]
= \mathbb{E}[X\mathbf{1}_A].</span> 此式对 <span class="tex-math">\forall m</span> 均成立，对 <span class="tex-math">\mathcal{F}_m</span> 取并，再利用 <span class="tex-math">\pi</span>-<span class="tex-math">\lambda</span> 定理即得 <span class="tex-math tex-display">\mathbb{E}[\eta\mathbf{1}_A] = \mathbb{E}[X\mathbf{1}_A], \qquad \forall A \in \mathcal{F}_\infty. </span></p>
<p><strong>推论（Lévy 0-1 律）</strong> 若 <span class="tex-math">\mathcal{F}_n \uparrow \mathcal{F}_\infty</span>，则 <span class="tex-math">\forall A \in \mathcal{F}_\infty</span>， <span class="tex-math tex-display">\mathbb{P}(A \mid \mathcal{F}_n) \to \mathbf{1}_A \qquad \mathrm{a.s.}</span></p>
<p>下面用 Lévy 0-1 律证明 Kolmogorov 0-1 律： 设 <span class="tex-math">X_1, X_2, \dots</span> 独立，<span class="tex-math">\mathcal{T} = \bigcap_{n=1}^\infty \sigma(X_n, X_{n+1}, \dots)</span> 为尾 <span class="tex-math">\sigma</span>-代数（尾事件族）．若 <span class="tex-math">A \in \mathcal{T}</span>，则 <span class="tex-math">\mathbb{P}(A) = 0</span> 或 <span class="tex-math">1</span>．</p>
<p><strong>证明：</strong> 令 <span class="tex-math">\mathcal{F}_n = \sigma(X_1, \dots, X_n) \uparrow \mathcal{F}_\infty = \sigma(X_1, X_2, \dots)</span>，则 <span class="tex-math">A \in \mathcal{T} \subseteq \mathcal{F}_\infty</span>．由 Lévy 0-1 律， <span class="tex-math tex-display">\mathbb{P}(A \mid \mathcal{F}_n) \to \mathbf{1}_A \qquad \mathrm{a.s.}</span> 又因 <span class="tex-math">A</span> 与 <span class="tex-math">\mathcal{F}_n</span> 独立，故 <span class="tex-math">\mathbb{P}(A \mid \mathcal{F}_n) = \mathbb{P}(A)</span>（<span class="tex-math">\forall n</span>）．因此 <span class="tex-math">\mathbb{P}(A) = \mathbf{1}_A\ \mathrm{a.s.}</span>，故 <span class="tex-math">\mathbb{P}(A)</span> 仅取 <span class="tex-math">0</span> 或 <span class="tex-math">1</span>．</p>
<p><strong>推论</strong> 设 <span class="tex-math">Y_n</span> 为随机变量，<span class="tex-math">\exists Y, Z \in L^1</span> 使得 <span class="tex-math">Y_n \to Y\ \mathrm{a.s.}</span> 且 <span class="tex-math">|Y_n| \le Z\ \mathrm{a.s.}</span>，则 <span class="tex-math tex-display">\mathbb{E}[Y_n \mid \mathcal{F}_n] \xrightarrow[L^1]{\mathrm{a.s.}} \mathbb{E}[Y \mid \mathcal{F}_\infty].</span></p>
<p><strong>证明：</strong> 已知 <span class="tex-math">\mathbb{E}[Y \mid \mathcal{F}_n] \xrightarrow[L^1]{\mathrm{a.s.}} \mathbb{E}[Y \mid \mathcal{F}_\infty]</span>．先证 <span class="tex-math">L^1</span> 收敛：因为 <span class="tex-math tex-display">\mathbb{E}\bigl|\mathbb{E}[Y_n \mid \mathcal{F}_n] - \mathbb{E}[Y \mid \mathcal{F}_n]\bigr|
\le \mathbb{E}|Y_n - Y|,</span> 所以由三角不等式及控制收敛定理， <span class="tex-math tex-display">\begin{align*}
\mathbb{E}\bigl|\mathbb{E}[Y_n \mid \mathcal{F}_n] - \mathbb{E}[Y \mid \mathcal{F}_\infty]\bigr|
&amp;\le \mathbb{E}\bigl|\mathbb{E}[Y_n \mid \mathcal{F}_n] - \mathbb{E}[Y \mid \mathcal{F}_n]\bigr|
 + \mathbb{E}\bigl|\mathbb{E}[Y \mid \mathcal{F}_n] - \mathbb{E}[Y \mid \mathcal{F}_\infty]\bigr| \\
&amp;\to 0 \qquad (n \to \infty).
\end{align*}</span> 故 <span class="tex-math">L^1</span> 收敛成立（<span class="tex-math">\checkmark</span>）．</p>
<p>再证 a.s. 收敛：对 <span class="tex-math">\forall n \ge m</span>，有 <span class="tex-math tex-display">\mathbb{E}\!\left[\inf_{k \ge m} Y_k \,\middle|\, \mathcal{F}_n\right]
\le \mathbb{E}[Y_n \mid \mathcal{F}_n]
\le \mathbb{E}\!\left[\sup_{k \ge m} Y_k \,\middle|\, \mathcal{F}_n\right].</span> 固定 <span class="tex-math">m</span>，令 <span class="tex-math">n \to \infty</span>，得 <span class="tex-math tex-display">\begin{align*}
\mathbb{E}\!\left[\inf_{k \ge m} Y_k \,\middle|\, \mathcal{F}_\infty\right]
&amp;\le \liminf_{n\to\infty} \mathbb{E}[Y_n \mid \mathcal{F}_n] \\
&amp;\le \limsup_{n\to\infty} \mathbb{E}[Y_n \mid \mathcal{F}_n]
\le \mathbb{E}\!\left[\sup_{k \ge m} Y_k \,\middle|\, \mathcal{F}_\infty\right].
\end{align*}</span> 再令 <span class="tex-math">m \to \infty</span>（由条件控制收敛定理），即得 <span class="tex-math">\mathbb{E}[Y_n \mid \mathcal{F}_n] \to \mathbb{E}[Y \mid \mathcal{F}_\infty]\ \mathrm{a.s.}</span></p>
<h5 id="lp-收敛"><span class="tex-math">L^p</span> 收敛</h5>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/materials/limit-theory-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p><strong>定理</strong> 若 <span class="tex-math">X_n</span> 为鞅或非负下鞅，且 <span class="tex-math">\sup_n \mathbb{E}|X_n|^p &lt; \infty</span>（<span class="tex-math">p &gt; 1</span>），则 <span class="tex-math tex-display">X_n \xrightarrow[L^p]{\mathrm{a.s.}} X.</span></p>
<p><strong>证明：</strong> 首先，<span class="tex-math">\sup_n \mathbb{E}|X_n|^p &lt; \infty \implies \{X_n\}</span> 一致可积： <span class="tex-math tex-display">\begin{align*}
\sup_n \mathbb{E}\bigl[|X_n|\mathbf{1}_{\{|X_n| \ge M\}}\bigr]
&amp;\le \sup_n \mathbb{E}\!\left[|X_n|\,\frac{|X_n|^{p-1}}{M^{p-1}}\,\mathbf{1}_{\{|X_n| \ge M\}}\right] \\
&amp;\le \sup_n \frac{\mathbb{E}|X_n|^p}{M^{p-1}} \to 0 \qquad (M \to \infty).
\end{align*}</span> 因此 <span class="tex-math">X_n \xrightarrow[L^1]{\mathrm{a.s.}} X</span>（且由 Fatou 引理 <span class="tex-math">\mathbb{E}|X|^p \le \liminf_{n\to\infty}\mathbb{E}|X_n|^p &lt; \infty</span>）．</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>若 <span class="tex-math">X_n</span> 为鞅：则 <span class="tex-math">X_n = \mathbb{E}[X \mid \mathcal{F}_n]</span>，由条件 Jensen 不等式， <span class="tex-math tex-display">|X_n|^p \le \mathbb{E}[|X|^p \mid \mathcal{F}_n].</span> 因右侧一致可积，故 <span class="tex-math">\{|X_n|^p\}</span> 一致可积，从而 <span class="tex-math">X_n \xrightarrow{L^p} X</span>．</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>若 <span class="tex-math">X_n</span> 为非负下鞅：则 <span class="tex-math">0 \le X_n \le \mathbb{E}[X \mid \mathcal{F}_n]</span>，故 <span class="tex-math tex-display">|X_n|^p \le \bigl(\mathbb{E}[X \mid \mathcal{F}_n]\bigr)^p \le \mathbb{E}[|X|^p \mid \mathcal{F}_n],</span> 同理可得 <span class="tex-math">\{|X_n|^p\}</span> 一致可积，从而 <span class="tex-math">X_n \xrightarrow{L^p} X</span>．</p>
</dd>
</dl>
</div>

### §3.3　 倒向鞅

<div class="exam-body" v-pre>
<p>若按正指标记，设 <span class="tex-math">\mathcal{F}_n \downarrow</span>，称 <span class="tex-math">\{\dots, X_n, X_{n-1}, \dots, X_1\}</span> 为倒向鞅，若满足 <span class="tex-math">\mathbb{E}[X_n \mid \mathcal{F}_{n+1}] = X_{n+1}</span>． 通常改用非正整数指标记作 <span class="tex-math">\{X_n, \mathcal{F}_n : n \le 0\}</span> 为（倒向）鞅：此时 <span class="tex-math">\mathcal{F}_n</span> 随 <span class="tex-math">n</span> 增大而增（即 <span class="tex-math">\mathcal{F}_n \downarrow</span> as <span class="tex-math">n \to -\infty</span>），且 <span class="tex-math tex-display">\mathbb{E}[X_n \mid \mathcal{F}_{n-1}] = X_{n-1}, \qquad \forall n \in \mathbb{Z}_{\le 0}.</span></p>
<p><strong>定理（倒向鞅收敛定理）</strong> 设 <span class="tex-math">\{X_n, \mathcal{F}_n\}_{n \le 0}</span> 为倒向下鞅，则存在 <span class="tex-math">X_{-\infty}</span> 使得 <span class="tex-math tex-display">X_n \to X_{-\infty} \qquad \mathrm{a.s.}</span> 进一步，若 <span class="tex-math">\inf_n \mathbb{E}X_n &gt; -\infty</span>，则 <span class="tex-math">\{X_n\}</span> 一致可积，<span class="tex-math">X_{-\infty}</span> 可积，且 <span class="tex-math tex-display">X_n \xrightarrow{L^1} X_{-\infty} \qquad (n \downarrow -\infty).</span> 此时，对 <span class="tex-math">\forall n \in \mathbb{Z}_{\le 0}</span>，有 <span class="tex-math">\mathbb{E}[X_n \mid \mathcal{F}_{-\infty}] \ge X_{-\infty}</span> a.s.（其中 <span class="tex-math">\mathcal{F}_{-\infty} = \bigcap_{n \le 0} \mathcal{F}_n</span>）．</p>
<p>特别地，若 <span class="tex-math">X_n</span> 为倒向鞅，则 <span class="tex-math">X_n = \mathbb{E}(X_0 \mid \mathcal{F}_n)</span>（<span class="tex-math">n \le 0</span>）． 设 <span class="tex-math">X \in L^1</span>，则 <span class="tex-math tex-display">\mathbb{E}[X \mid \mathcal{F}_n] \xrightarrow[L^1]{\mathrm{a.s.}} X_{-\infty} := \mathbb{E}[X \mid \mathcal{F}_{-\infty}] \qquad (n \to -\infty).</span> 若按正指标记 <span class="tex-math">\mathcal{F}_n \downarrow \mathcal{F}_{-\infty}</span>（或记为 <span class="tex-math">\mathcal{F}_\infty = \bigcap_n \mathcal{F}_n</span>），同样有 <span class="tex-math">\mathbb{E}(X \mid \mathcal{F}_n) \xrightarrow[L^1]{\mathrm{a.s.}} \mathbb{E}(X \mid \mathcal{F}_{-\infty})</span>．</p>
<p><strong>例（利用倒向鞅证明强大数律）</strong> 设 <span class="tex-math">X_1, X_2, \dots</span> i.i.d.（<span class="tex-math">\in L^1</span>），<span class="tex-math">S_n = X_1 + \cdots + X_n</span>，<span class="tex-math">\mathcal{F}_n = \sigma(S_n, S_{n+1}, \dots) \downarrow \mathcal{F}_\infty</span>．则 <span class="tex-math tex-display">\mathbb{E}[X_1 \mid \mathcal{F}_n] \to \mathbb{E}[X_1 \mid \mathcal{F}_\infty].</span> 另一方面，由于 <span class="tex-math">(X_1, S_n)</span> 与 <span class="tex-math">(X_{n+1}, X_{n+2}, \dots)</span> 独立，有 <span class="tex-math tex-display">\mathbb{E}[X_1 \mid S_n, S_{n+1}, \dots] = \mathbb{E}[X_1 \mid S_n].</span> 由对称性，对 <span class="tex-math">\forall 1 \le i \le n</span>， <span class="tex-math tex-display">\mathbb{E}[X_i \mid S_n] \stackrel{\mathrm{a.s.}}{=} \mathbb{E}[X_1 \mid S_n]
= \sum_{i=1}^n \frac{1}{n}\,\mathbb{E}[X_i \mid \mathcal{F}_n]
= \frac{S_n}{n}.</span> 因此 <span class="tex-math tex-display">\mathbb{E}[X_1 \mid \mathcal{F}_n] = \frac{S_n}{n} \xrightarrow{\mathrm{a.s.}} \mathbb{E}[X_1 \mid \mathcal{F}_\infty].</span> 因为 <span class="tex-math">\mathbb{E}[X_1 \mid \mathcal{F}_\infty] = \lim_{n\to\infty} \dfrac{S_n}{n}</span> 为尾 <span class="tex-math">\sigma</span>-代数 <span class="tex-math">\mathcal{T}</span> 可测，由 Kolmogorov 0-1 律， <span class="tex-math tex-display">\mathbb{E}[X_1 \mid \mathcal{F}_\infty] = \mathrm{const}\ \mathrm{a.s.}
= \mathbb{E}\bigl[\mathbb{E}[X_1 \mid \mathcal{F}_\infty]\bigr] = \mathbb{E}X_1.</span> （亦可直接验证其为倒向鞅：令 <span class="tex-math">Y_{-n} = \dfrac{S_n}{n}</span>（<span class="tex-math">n &gt; 0</span>），<span class="tex-math">\mathcal{F}_{-n} = \sigma(S_n, S_{n+1}, \dots)</span>，则 <span class="tex-math tex-display">\mathbb{E}[Y_{-n} \mid \mathcal{F}_{-n-1}]
= \mathbb{E}\!\left[\frac{S_n}{n} \,\middle|\, S_{n+1}, S_{n+2}, \dots\right]
= \mathbb{E}[X_1 \mid S_{n+1}, S_{n+2}, \dots]
= \frac{S_{n+1}}{n+1} = Y_{-n-1}.</span>）</p>
<p><strong>倒向鞅收敛定理的证明：</strong> 对 <span class="tex-math">\forall N \in \mathbb{Z}_+</span>，<span class="tex-math">\{X_{-N}, X_{-N+1}, \dots, X_0\}</span> 为下鞅．由 Doob 上穿不等式，对 <span class="tex-math">a &lt; b</span> 有 <span class="tex-math tex-display">\mathbb{E}U([a, b]; N)
\le \frac{\mathbb{E}(X_0 - a)^+ - \mathbb{E}(X_{-N} - a)^+}{b - a}
\le \frac{1}{b - a}\,\mathbb{E}(X_0 - a)^+ &lt; \infty.</span> 令 <span class="tex-math">N \to \infty</span>，由 Fatou 引理知 <span class="tex-math">\mathbb{E}U[a, b] &lt; \infty</span>，从而 <span class="tex-math">U[a, b] &lt; \infty\ \mathrm{a.s.}</span> 于是 <span class="tex-math tex-display">\mathbb{P}\Bigl(\liminf_{n\to -\infty} X_n &lt; a &lt; b &lt; \limsup_{n\to -\infty} X_n\Bigr) = 0,</span> 故 <span class="tex-math">\lim_{n\to -\infty} X_n</span> a.s. 存在．</p>
<p>再证后半部分：为证 <span class="tex-math">L^1</span> 收敛，只须证 <span class="tex-math">\{X_n\}</span> 一致可积． 若 <span class="tex-math">X_n</span> 为鞅，则 <span class="tex-math">X_n = \mathbb{E}[X_0 \mid \mathcal{F}_n]</span>（<span class="tex-math">n \le 0</span>）<span class="tex-math">\implies \{X_n\}</span> 一致可积，结论显然． 对一般倒向下鞅，回忆正向情形的 Doob 分解：<span class="tex-math">X_n = M_n + A_n</span>，<span class="tex-math">\mathbb{E}(X_{n+1} \mid \mathcal{F}_n) = M_n + A_{n+1}</span>，<span class="tex-math">A_{n+1} - A_n = \mathbb{E}(X_{n+1} - X_n \mid \mathcal{F}_n)</span>，<span class="tex-math">A_n = \sum_{k=1}^n \mathbb{E}[X_k - X_{k-1} \mid \mathcal{F}_{k-1}]</span>． 在倒向下鞅情形，令 <span class="tex-math">\alpha_n = \mathbb{E}[X_n - X_{n-1} \mid \mathcal{F}_{n-1}] \ge 0</span>（<span class="tex-math">n \le 0</span>），则 <span class="tex-math tex-display">\begin{align*}
\mathbb{E}\sum_{n=-\infty}^0 \alpha_n
&amp;= \sum_{n=-\infty}^0 \mathbb{E}\alpha_n
= \sum_{n=-\infty}^0 (\mathbb{E}X_n - \mathbb{E}X_{n-1}) \\
&amp;= \mathbb{E}X_0 - \lim_{n\to -\infty} \mathbb{E}X_n &lt; \infty,
\end{align*}</span> 从而 <span class="tex-math">\sum_{n=-\infty}^0 \alpha_n &lt; \infty\ \mathrm{a.s.}</span> 令 <span class="tex-math">A_n = \sum_{k=-\infty}^n \alpha_k</span>（可料），<span class="tex-math">M_n = X_n - A_n</span>（为倒向鞅）． 由于 <span class="tex-math">M_n</span> 一致可积，且 <span class="tex-math">0 \le A_n \le \sum_{k=-\infty}^0 \alpha_k \in L^1 \implies \{A_n\}</span> 一致可积，从而 <span class="tex-math">\{X_n\}</span> 一致可积，进而 <span class="tex-math">X_n \xrightarrow{L^1} X_{-\infty}</span>．</p>
<p>再证 <span class="tex-math">X_{-\infty}</span> 可积： <span class="tex-math tex-display">\mathbb{E}|X_{-\infty}| \le \liminf_{n\to -\infty} \mathbb{E}|X_n| &lt; \infty.</span> 最后欲证 <span class="tex-math">(X_{-\infty}, X_n : n \le 0)</span> 为下鞅，即证 <span class="tex-math tex-display">\mathbb{E}[X_n \mid \mathcal{F}_{-\infty}] \ge X_{-\infty}\ \mathrm{a.s.}
\iff \forall A \in \mathcal{F}_{-\infty},\ \mathbb{E}[X_n\mathbf{1}_A] \ge \mathbb{E}[X_{-\infty}\mathbf{1}_A].</span> 其中“<span class="tex-math">\Rightarrow</span>”显然；下证“<span class="tex-math">\Leftarrow</span>”： 条件即 <span class="tex-math">\forall A \in \mathcal{F}_{-\infty}</span>，<span class="tex-math">\mathbb{E}\bigl[(\mathbb{E}[X_n \mid \mathcal{F}_{-\infty}] - X_{-\infty})\mathbf{1}_A\bigr] \ge 0</span>． 对任意 <span class="tex-math">\varepsilon &gt; 0</span>，令 <span class="tex-math tex-display">A = \bigl\{\mathbb{E}[X_n \mid \mathcal{F}_{-\infty}] - X_{-\infty} &lt; -\varepsilon\bigr\} \in \mathcal{F}_{-\infty},</span> 则 <span class="tex-math">-\varepsilon\,\mathbb{P}(A) \ge 0 \implies \mathbb{P}(A) = 0</span>．令 <span class="tex-math">\varepsilon \downarrow 0</span>（原稿注：＋<span class="tex-math">\pi</span>-<span class="tex-math">\lambda</span> 定理），即得 <span class="tex-math">\mathbb{E}[X_n \mid \mathcal{F}_{-\infty}] \ge X_{-\infty}\ \mathrm{a.s.}</span> 而对 <span class="tex-math">\forall m \le n</span> 及 <span class="tex-math">\forall A \in \mathcal{F}_{-\infty} \subseteq \mathcal{F}_m</span>，由下鞅性质与 <span class="tex-math">L^1</span> 收敛有 <span class="tex-math tex-display">\mathbb{E}[X_n\mathbf{1}_A] \ge \mathbb{E}[X_m\mathbf{1}_A] \xrightarrow{m \to -\infty} \mathbb{E}[X_{-\infty}\mathbf{1}_A].</span> 证毕．</p>
<p>综上，若 <span class="tex-math">(X_n, \mathcal{F}_n)</span> 为倒向鞅，则 <span class="tex-math tex-display">X_n \xrightarrow[\mathrm{a.s.}]{L^1} X_{-\infty} \stackrel{\mathrm{a.s.}}{=} \mathbb{E}[X_n \mid \mathcal{F}_{-\infty}].</span> 特别地，<span class="tex-math">X_n = \mathbb{E}[X \mid \mathcal{F}_n] \xrightarrow[L^1]{\mathrm{a.s.}} X_{-\infty} = \mathbb{E}[X \mid \mathcal{F}_{-\infty}]</span>；又若 <span class="tex-math">\mathcal{F}_n \uparrow \mathcal{F}_\infty</span>，则 <span class="tex-math">\mathbb{E}[X \mid \mathcal{F}_n] \to \mathbb{E}[X \mid \mathcal{F}_\infty]</span>． 从而，若 <span class="tex-math">X \in L^1</span>，且 <span class="tex-math">\mathcal{F}_n \downarrow \mathcal{F}_\infty</span> 或 <span class="tex-math">\mathcal{F}_n \uparrow \mathcal{F}_\infty</span>，则均有 <span class="tex-math tex-display">\mathbb{E}[X \mid \mathcal{F}_n] \xrightarrow[L^1]{\mathrm{a.s.}} \mathbb{E}[X \mid \mathcal{F}_\infty].</span></p>
</div>

### §3.4　 例子

<div class="exam-body" v-pre>
<h5 id="鞅差有界">1. 鞅差有界</h5>
<p>设 <span class="tex-math">M_n</span> 为鞅，存在常数 <span class="tex-math">c &lt; \infty</span> 使得 <span class="tex-math">|\Delta M_n| = |M_n - M_{n-1}| \le c\ \mathrm{a.s.}</span> 令 <span class="tex-math tex-display">C = \Bigl\{\lim_{n\to\infty} M_n\ \text{存在有限}\Bigr\}, \qquad
D = \Bigl\{\limsup_{n\to\infty} M_n = +\infty,\ \liminf_{n\to\infty} M_n = -\infty\Bigr\},</span> 则 <span class="tex-math">\mathbb{P}(C \cup D) = 1</span>．</p>
<p><strong>证明：</strong> 即证在 <span class="tex-math">D^c</span> 上 <span class="tex-math">\lim_{n\to\infty} M_n</span> a.s. 存在． 对任意 <span class="tex-math">m \in \mathbb{N}</span>，令停时 <span class="tex-math">\tau_m = \inf\{n : M_n &gt; m\}</span>，则 <span class="tex-math">M_{\tau_m \wedge n}</span> 为鞅，且 <span class="tex-math">M_{\tau_m \wedge n} \le m + c</span>： <span class="tex-math tex-display">\begin{cases}
n \ge \tau_m: &amp; M_{\tau_m \wedge n} = M_{\tau_m} \le M_{\tau_m - 1} + \Delta M_{\tau_m} \le m + c, \\
n &lt; \tau_m:   &amp; M_{\tau_m \wedge n} = M_n \le m.
\end{cases}</span> 从而 <span class="tex-math">\sup_n \mathbb{E}M_{\tau_m \wedge n}^+ &lt; \infty</span>．由鞅收敛定理，<span class="tex-math">M_{\tau_m \wedge n}</span> a.s. 收敛． 在事件 <span class="tex-math">\{\sup_k M_k \le m\}</span>（对应 <span class="tex-math">\tau_m = \infty</span>）上，有 <span class="tex-math">M_n = M_{\tau_m \wedge n}</span>，故 <span class="tex-math">M_n</span> a.s. 收敛． 因此，在 <span class="tex-math">\bigcup_{m=1}^\infty \{\sup_k M_k \le m\} = \{\limsup_{n\to\infty} M_n &lt; +\infty\}</span> 上，<span class="tex-math">M_n</span> a.s. 收敛． 同理对 <span class="tex-math">-M_n</span> 应用上述结论，在 <span class="tex-math">\{\liminf_{n\to\infty} M_n &gt; -\infty\}</span> 上 <span class="tex-math">M_n</span> 亦 a.s. 收敛． 综上，在 <span class="tex-math">D^c = \{\liminf_{n\to\infty} M_n &gt; -\infty\} \cup \{\limsup_{n\to\infty} M_n &lt; +\infty\}</span> 上，<span class="tex-math">M_n</span> a.s. 收敛．</p>
<h5 id="第二-borelcantelli-引理">2. 第二 Borel–Cantelli 引理</h5>
<p>对任意过滤 <span class="tex-math">\{\mathcal{F}_n\}</span> 及事件列 <span class="tex-math">A_n \in \mathcal{F}_n</span>，有 <span class="tex-math tex-display">\{A_n\ \mathrm{i.o.}\}
\stackrel{\mathrm{a.s.}}{=}
\left\{\sum_{n=1}^\infty \mathbb{P}(A_n \mid \mathcal{F}_{n-1}) = +\infty\right\}.</span></p>
<p><strong>证明：</strong> 注意到 <span class="tex-math">\{A_n\ \mathrm{i.o.}\} = \bigl\{\sum_{n=1}^\infty \mathbf{1}_{A_n} = \infty\bigr\}</span>．构造鞅 <span class="tex-math tex-display">M_n = \sum_{k=1}^n \bigl(\mathbf{1}_{A_k} - \mathbb{P}(A_k \mid \mathcal{F}_{k-1})\bigr),</span> 则 <span class="tex-math">M_n</span> 为鞅，且 <span class="tex-math">|\Delta M_n| \le 1</span>．取事件 <span class="tex-math">C, D</span> 如上例：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>在 <span class="tex-math">C</span> 上，<span class="tex-math">\bigl\{\sum_{n=1}^\infty \mathbf{1}_{A_n} = \infty\bigr\} = \bigl\{\sum_{n=1}^\infty \mathbb{P}(A_n \mid \mathcal{F}_{n-1}) = \infty\bigr\}</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>在 <span class="tex-math">D</span> 上，同时有 <span class="tex-math">\sum_{n=1}^\infty \mathbf{1}_{A_n} = \infty</span> 且 <span class="tex-math">\sum_{n=1}^\infty \mathbb{P}(A_n \mid \mathcal{F}_{n-1}) = \infty</span>．</p>
</dd>
</dl>
<p>而 <span class="tex-math">\mathbb{P}(C \cup D) = 1</span>，因此 <span class="tex-math tex-display">\{A_n\ \mathrm{i.o.}\}
\stackrel{\mathrm{a.s.}}{=}
\left\{\sum_{n=1}^\infty \mathbb{P}(A_n \mid \mathcal{F}_{n-1}) = \infty\right\}. </span></p>
<p>从而，若 <span class="tex-math">\{A_n\}</span> 独立且 <span class="tex-math">\sum_{n=1}^\infty \mathbb{P}(A_n) = \infty</span>，令 <span class="tex-math">\mathcal{F}_n = \sigma(A_1, \dots, A_n)</span>，则 <span class="tex-math tex-display">\sum_{n=1}^\infty \mathbb{P}(A_n \mid \mathcal{F}_{n-1}) = \sum_{n=1}^\infty \mathbb{P}(A_n) = \infty
\implies \mathbb{P}(A_n\ \mathrm{i.o.}) = 1.</span></p>
<h5 id="可交换序列条件独立同分布">3. 可交换序列：条件独立同分布</h5>
<p>称有限随机变量序列 <span class="tex-math">\{X_1, \dots, X_N\}</span> 可交换，若对 <span class="tex-math">\{1, 2, \dots, N\}</span> 的任一置换 <span class="tex-math">\pi</span> 均成立 <span class="tex-math tex-display">(X_1, \dots, X_N) \stackrel{d}{=} (X_{\pi(1)}, \dots, X_{\pi(N)}).</span> 称无限序列 <span class="tex-math">(X_1, X_2, \dots)</span> 可交换，若 <span class="tex-math">\forall n</span>，<span class="tex-math">(X_1, \dots, X_n)</span> 可交换．</p>
<p><strong>例</strong> 设 <span class="tex-math">X_1, \dots, X_n</span> i.i.d.，则 <span class="tex-math tex-display">\frac{X_1}{\sqrt{\sum_{i=1}^n X_i^2}}, \dots, \frac{X_n}{\sqrt{\sum_{i=1}^n X_i^2}}</span> 不独立，但可交换．</p>
<p><strong>例</strong> 设 <span class="tex-math">X_1, \dots, X_n</span> 为从集合 <span class="tex-math">A</span> 中不放回地抽取出来的随机变量，则 <span class="tex-math">\{X_1, \dots, X_n\}</span> 可交换．</p>
<p>定义 <span class="tex-math">\mathcal{E}_n \subset \sigma(X_1, X_2, \dots)</span>（原稿记作 <span class="tex-math">\sigma(X_1, \dots, X_n)</span>）由满足以下条件的事件 <span class="tex-math">A</span> 组成：存在 <span class="tex-math">B \in \mathcal{B}(\mathbb{R}^\infty)</span>，使得 <span class="tex-math tex-display">A = \bigl\{(X_1, \dots, X_n, X_{n+1}, \dots) \in B\bigr\},</span> 且对 <span class="tex-math">\{1, 2, \dots, n\}</span> 的任一置换 <span class="tex-math">\pi</span>，均有 <span class="tex-math tex-display">A = \bigl\{(X_{\pi(1)}, \dots, X_{\pi(n)}, X_{n+1}, \dots) \in B\bigr\}.</span> 令 <span class="tex-math">\mathcal{E} = \bigcap_{n=1}^\infty \mathcal{E}_n</span>，称为可交换 <span class="tex-math">\sigma</span>-代数．</p>
<p><strong>定理（De Finetti）</strong> 设 <span class="tex-math">X_1, X_2, \dots</span> 可交换，则在可交换 <span class="tex-math">\sigma</span>-代数 <span class="tex-math">\mathcal{E}</span> 条件下，<span class="tex-math">X_1, X_2, \dots</span> 条件独立同分布（i.i.d.），即对任意 <span class="tex-math">n \ge 1</span> 及有界可测函数 <span class="tex-math">f, f_1, \dots, f_n</span>，有 <span class="tex-math tex-display">\mathbb{E}\!\left(\prod_{i=1}^n f_i(X_i) \,\middle|\, \mathcal{E}\right)
= \prod_{i=1}^n \mathbb{E}\big(f_i(X_i) \mid \mathcal{E}\big),
\qquad
\mathbb{E}\big(f(X_i) \mid \mathcal{E}\big)
= \mathbb{E}\big(f(X_j) \mid \mathcal{E}\big).</span></p>
<p><strong>定理（Hewitt–Savage 0–1 律）</strong> 设 <span class="tex-math">X_1, X_2, \dots</span> i.i.d.，<span class="tex-math">A \in \mathcal{E}</span>，则 <span class="tex-math">\mathbb{P}(A) = 0</span> 或 <span class="tex-math">1</span>。</p>
<p><strong>证明：</strong> 对任意可测函数 <span class="tex-math">\varphi : \mathbb{R}^n \to \mathbb{R}</span>（有界或可积），有 <span class="tex-math tex-display">\begin{aligned}
\mathbb{E}\big[\varphi(X_1, \dots, X_n) \mid \mathcal{E}\big]
&amp;= \mathbb{E}\big[\varphi(X_1, \dots, X_n) \mid \mathcal{T}\big] \\
&amp;= \mathbb{E}\big[\underbrace{\varphi(X_1, \dots, X_n)}_{\text{与 }\mathcal{E}\text{ 独立}}\big]
\end{aligned}</span> （其中 <span class="tex-math">\mathcal{T}</span> 为尾 <span class="tex-math">\sigma</span>-代数；因 <span class="tex-math">\varphi(X_1, \dots, X_n)</span> 与 <span class="tex-math">\mathcal{T}</span> 独立故第二等号成立，由此得 <span class="tex-math">\varphi(X_1, \dots, X_n)</span> 与 <span class="tex-math">\mathcal{E}</span> 独立）。从而 <span class="tex-math tex-display">\begin{align*}
&amp;\implies \sigma(X_1, \dots, X_n) \text{ 与 } \mathcal{E} \text{ 独立} \\
&amp;\implies \sigma(X_1, X_2, \dots) \text{ 与 } \mathcal{E} \text{ 独立}.
\end{align*}</span> 又 <span class="tex-math">\mathcal{E} \subseteq \sigma(X_1, X_2, \dots)</span>（原件笔误作 <span class="tex-math">\sigma(X_1, \dots, X_n)</span>），故 <span class="tex-math tex-display">\mathcal{E} \text{ 与 } \mathcal{E} \text{ 独立},</span> 即对任意 <span class="tex-math">A \in \mathcal{E}</span>，<span class="tex-math">\mathbb{P}(A) = \mathbb{P}(A)^2</span>，从而 <span class="tex-math">\mathbb{P}(A) = 0</span> 或 <span class="tex-math">1</span>。</p>
</div>

## §3.5　Doob（宽）停时定理

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">T</span> 是停时，<span class="tex-math">X</span> 为鞅，问是否有 <span class="tex-math tex-display">\mathbb{E}X_T \overset{?}{=} \mathbb{E}X_0.</span></p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><strong>不成立的情形（反例）</strong>：设 <span class="tex-math">Y_1, \dots, Y_n, \dots</span> i.i.d.，<span class="tex-math">\mathbb{P}(Y_i = \pm 1) = \dfrac{1}{2}</span>，<span class="tex-math">X_n = \sum_{i=1}^n Y_i</span>，取 <span class="tex-math">T = \inf\{n : X_n = 1\} &lt; \infty</span> a.s.，则 <span class="tex-math tex-display">\mathbb{E}X_T = 1 \neq 0 = \mathbb{E}X_0.</span> 但改为有界停时，结论正确。</p>
</dd>
</dl>
<p><strong>鞅的情形</strong>（a.s. 意义下），考虑以下三条性质：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">S \le T</span> 时，<span class="tex-math">\mathbb{E}X_S = \mathbb{E}X_T</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">S \le T</span> 时，<span class="tex-math">\mathbb{E}(X_T \mid \mathcal{F}_S) = X_S</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\mathbb{E}(X_T \mid \mathcal{F}_S) = X_{S \wedge T}</span>。</p>
</dd>
</dl>
<p>它们满足 <span class="tex-math">(3) \Rightarrow (2) \Rightarrow (1) \Rightarrow (3)</span>。更一般地，对（下）鞅有如下等价定理。</p>
<p><strong>定理</strong> 设 <span class="tex-math">X_n</span> 为（下）鞅，则以下等价（括号中不等号对应下鞅情形）：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对任意停时 <span class="tex-math">S \le T</span>，<span class="tex-math">\mathbb{E}X_T \overset{(\ge)}{=} \mathbb{E}X_S</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对任意停时 <span class="tex-math">S \le T</span>，<span class="tex-math">\mathbb{E}(X_T \mid \mathcal{F}_S) \overset{(\ge)}{=} X_S</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>对任意停时 <span class="tex-math">S, T</span>，<span class="tex-math">\mathbb{E}[X_T \mid \mathcal{F}_S] \overset{(\ge)}{=} X_{S \wedge T}</span>。</p>
</dd>
</dl>
<p><strong>证明：</strong> 下以鞅情形为例写出证明（下鞅情形将相应等号改为不等号即可）。</p>
<p><span class="tex-math">(3) \Rightarrow (1)</span>：易见（当 <span class="tex-math">S \le T</span> 时对 (3) 两边取期望即得）。</p>
<p><span class="tex-math">(1) \Rightarrow (2)</span>：对任意 <span class="tex-math">A \in \mathcal{F}_S</span>，要证 <span class="tex-math">\mathbb{E}X_S \mathbf{1}_A = \mathbb{E}X_T \mathbf{1}_A</span>。令 <span class="tex-math tex-display">M = S\mathbf{1}_A + T\mathbf{1}_{A^c}.</span> 由于 <span class="tex-math tex-display">\{M = n\} = (\{S = n\} \cap A) + (\{T = n\} \cap A^c) \in \mathcal{F}_n,</span> 故 <span class="tex-math">M</span> 为停时，且 <span class="tex-math">M \le T</span>。由 (1) 知 <span class="tex-math">\mathbb{E}X_M = \mathbb{E}X_T</span>，而 <span class="tex-math tex-display">\mathbb{E}X_M = \mathbb{E}X_S \mathbf{1}_A + \mathbb{E}X_T \mathbf{1}_{A^c},</span> 比较两式即得 <span class="tex-math">\mathbb{E}X_S \mathbf{1}_A = \mathbb{E}X_T \mathbf{1}_A</span>。</p>
<p><span class="tex-math">(2) \Rightarrow (3)</span>：注意到 <span class="tex-math">\{S \le T\} \in \mathcal{F}_{S \wedge T} \subseteq \mathcal{F}_S</span>，且 <span class="tex-math tex-display">\mathcal{F}_S \cap \{S \le T\} = \mathcal{F}_{S \wedge T} \cap \{S \le T\}.</span></p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>在 <span class="tex-math">\{S \le T\}</span> 上： <span class="tex-math tex-display">\mathbb{E}(X_T \mid \mathcal{F}_S)
= \mathbb{E}(X_T \mid \mathcal{F}_{S \wedge T})
= X_{S \wedge T} = X_S</span> （原件此处笔误作 <span class="tex-math">X_T = X_{S \wedge T}</span>）。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>在 <span class="tex-math">\{S &gt; T\}</span> 上： <span class="tex-math tex-display">\mathbb{E}(X_T \mid \mathcal{F}_S)
= \mathbb{E}(X_T \mid \mathcal{F}_{S \vee T})
= X_T = X_{S \wedge T}.</span></p>
</dd>
</dl>
<p>综上即得 <span class="tex-math">\mathbb{E}[X_T \mid \mathcal{F}_S] = X_{S \wedge T}</span> a.s.。</p>
<p><strong>注</strong> 停时定理一般在以下 <span class="tex-math">2</span> 种情况成立：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>停时有界；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>一致可积。</p>
</dd>
</dl>
<p><strong>定理（有界停时定理）</strong> 设 <span class="tex-math">X</span> 是（下）鞅，若 <span class="tex-math">S, T</span> 为有界停时，则 <span class="tex-math tex-display">\mathbb{E}(X_T \mid \mathcal{F}_S) \overset{(\ge)}{=} X_{S \wedge T} \quad \text{a.s.}</span></p>
<p><strong>证明：</strong> 由前述等价定理，只需证：对任意有界停时 <span class="tex-math">S \le T</span>，有 <span class="tex-math">\mathbb{E}X_T \overset{(\ge)}{=} \mathbb{E}X_S</span>。</p>
<p><strong>鞅的情形</strong>：作鞅 <span class="tex-math">\{X_{T \wedge n}\}</span>。因 <span class="tex-math">T</span> 有界，存在常数 <span class="tex-math">M</span> 使 <span class="tex-math">T \le M</span>，取 <span class="tex-math">n = M</span>。由于 <span class="tex-math tex-display">\mathbb{E}X_{T \wedge n} = \mathbb{E}X_0,</span> 则 <span class="tex-math">\mathbb{E}X_T = \mathbb{E}X_{T \wedge n} = \mathbb{E}X_0</span>。同理 <span class="tex-math">\mathbb{E}X_S = \mathbb{E}X_0</span>，故对任意有界停时 <span class="tex-math">S \le T</span>，有 <span class="tex-math">\mathbb{E}X_T = \mathbb{E}X_S</span>。</p>
<p><strong>下鞅的情形</strong>：令 <span class="tex-math">K_k = \mathbf{1}_{\{S &lt; k \le T\}}</span>。因为 <span class="tex-math tex-display">\{S &lt; k \le T\} = \{S \le k - 1\} \cap \{T \le k - 1\}^c \in \mathcal{F}_{k-1},</span> 所以 <span class="tex-math">K_k</span> 可料。考虑鞅变换 <span class="tex-math">(K \cdot X)_n</span>： <span class="tex-math tex-display">\begin{align*}
(K \cdot X)_n
&amp;= \sum_{k=1}^n K_k (X_k - X_{k-1}) \\
&amp;= \sum_{k=1}^n \mathbf{1}_{\{S &lt; k \le T\}} (X_k - X_{k-1}) \\
&amp;= \sum_{k = S \wedge n + 1}^{T \wedge n} (X_k - X_{k-1}) \\
&amp;= X_{T \wedge n} - X_{S \wedge n}.
\end{align*}</span> 因为 <span class="tex-math">(K \cdot X)_n</span> 为下鞅，故 <span class="tex-math">\mathbb{E}(K \cdot X)_n \ge \mathbb{E}(K \cdot X)_0 = 0</span>，从而 <span class="tex-math tex-display">\mathbb{E}X_{T \wedge n} \ge \mathbb{E}X_{S \wedge n}.</span> 因 <span class="tex-math">S \le T \le M</span>，令 <span class="tex-math">n = M</span>，即有 <span class="tex-math">\mathbb{E}X_T \ge \mathbb{E}X_S</span>。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>对一般的停时 <span class="tex-math">T</span>，一般先用有界停时 <span class="tex-math">T \wedge n</span> 代替，再令 <span class="tex-math">n \to \infty</span>，由单（调）收敛定理等极限工具过渡。</p>
</dd>
</dl>
<p><strong>命题</strong> 设 <span class="tex-math">X</span> 为非负上鞅，<span class="tex-math">S \le T</span> 为停时，则有 <span class="tex-math tex-display">\mathbb{E}(X_T \mid \mathcal{F}_S) \le X_S \quad \text{a.s.}</span></p>
<p><strong>证明：</strong> 由有界停时定理，对任意 <span class="tex-math">n \in \mathbb{Z}_+</span> 有 <span class="tex-math tex-display">\mathbb{E}(X_{T \wedge n} \mid \mathcal{F}_S) \le X_{S \wedge n}.</span> 令 <span class="tex-math">n \to \infty</span>，由于非负上鞅必 a.s. 收敛，故右端 <span class="tex-math">\mathrm{RHS} \to X_S</span>。而由条件 Fatou 引理， <span class="tex-math tex-display">\begin{align*}
\mathbb{E}(X_T \mid \mathcal{F}_S)
&amp;= \mathbb{E}\!\left(\lim_{n \to \infty} X_{T \wedge n} \,\middle|\, \mathcal{F}_S\right) \\
&amp;\le \liminf_{n \to \infty} \mathbb{E}[X_{T \wedge n} \mid \mathcal{F}_S] \\
&amp;\le \liminf_{n \to \infty} X_{S \wedge n} = X_S
\end{align*}</span> （原件末行右端笔误多写一 <span class="tex-math">\mathbb{E}</span>）。</p>
<p><strong>定理</strong> 设 <span class="tex-math">S, T</span> 为两个停时，若 <span class="tex-math">\{X_{T \wedge n}\}</span> 为一致可积（下）鞅，则 <span class="tex-math tex-display">\mathbb{E}(X_T \mid \mathcal{F}_S) \overset{(\ge)}{=} X_{S \wedge T} \quad \text{a.s.}</span></p>
<p><strong>引理</strong> 设 <span class="tex-math">X_n</span> 为一致可积下鞅，则对任意停时 <span class="tex-math">N</span>，<span class="tex-math">\{X_{n \wedge N}\}</span> 一致可积。</p>
<p>以上定理与引理结合：若 <span class="tex-math">X</span> 一致可积，则对任意停时 <span class="tex-math">T</span> 有 <span class="tex-math">\{X_{T \wedge n}\}</span> 一致可积，从而停时定理成立。</p>
<p>特别地，若 <span class="tex-math">X</span> 为鞅且 <span class="tex-math">\{X_n\}</span> 一致可积（U.I.），则 <span class="tex-math">X_n \xrightarrow[L^1]{\text{a.s.}} X_\infty</span>，且 <span class="tex-math tex-display">X_n = \mathbb{E}[X_\infty \mid \mathcal{F}_n]
\implies X_T = \mathbb{E}[X_\infty \mid \mathcal{F}_T]
\implies \{X_T : \forall T\} \text{ U.I.}</span></p>
<p><strong>引理的证明（<span class="tex-math">X</span> 为下鞅情形）：</strong> 对任意 <span class="tex-math">k &gt; 0</span>，有 <span class="tex-math tex-display">\begin{align*}
\mathbb{E}\big[|X_{n \wedge N}| \mathbf{1}_{\{|X_{n \wedge N}| &gt; k\}}\big]
&amp;= \mathbb{E}\big[|X_{n \wedge N}| \mathbf{1}_{\{|X_{n \wedge N}| &gt; k,\, N \ge n\}}\big]
   + \mathbb{E}\big[|X_{n \wedge N}| \mathbf{1}_{\{|X_{n \wedge N}| &gt; k,\, N &lt; n\}}\big] \\
&amp;\le \underbrace{\mathbb{E}\big[|X_n| \mathbf{1}_{\{|X_n| &gt; k\}}\big]}_{\to\, 0 \text{（关于 } n \text{ 一致）}}
   + \underbrace{\mathbb{E}\big[|X_N| \mathbf{1}_{\{|X_N| &gt; k\}}\big]}_{\text{验证 } \{X_N\} \text{ U.I.}} .
\end{align*}</span> 因 <span class="tex-math">X_n^+</span> 为下鞅（原件笔误作 <span class="tex-math">X_N^+</span>），由有界停时定理得 <span class="tex-math">\mathbb{E}X_{n \wedge N}^+ \le \mathbb{E}X_n^+</span>，从而 <span class="tex-math tex-display">\sup_n \mathbb{E}X_{n \wedge N}^+
\le \sup_n \mathbb{E}X_n^+
\le \sup_n \mathbb{E}|X_n| &lt; \infty.</span> 对下鞅 <span class="tex-math">\{X_{n \wedge N}\}</span>，由鞅收敛定理知 <span class="tex-math tex-display">X_N = \lim_{n \to \infty} X_{n \wedge N} \in L^1,</span> 故单个可积随机变量 <span class="tex-math">\{X_N\}</span> 一致可积。结合 <span class="tex-math">\{X_n\}</span> 一致可积即得 <span class="tex-math tex-display">\lim_{k \to \infty} \sup_n \mathbb{E}\big[|X_{n \wedge N}| \mathbf{1}_{\{|X_{n \wedge N}| &gt; k\}}\big] = 0. </span></p>
<p><strong>前述一致可积停时定理的证明：</strong> 由有界停时定理， <span class="tex-math tex-display">\mathbb{E}(X_{T \wedge n} \mid \mathcal{F}_S) \overset{(\ge)}{=} X_{S \wedge T \wedge n} \quad \text{a.s.},</span> 这等价于：对任意 <span class="tex-math">A \in \mathcal{F}_S</span>， <span class="tex-math tex-display">\mathbb{E}X_{T \wedge n} \mathbf{1}_A \overset{(\ge)}{=} \mathbb{E}X_{S \wedge T \wedge n} \mathbf{1}_A.</span> 要证 <span class="tex-math">\mathbb{E}X_{T \wedge n} \mathbf{1}_A \to \mathbb{E}X_T \mathbf{1}_A</span>，只需证 <span class="tex-math">X_{T \wedge n} \xrightarrow{L^1} X_T</span>。事实上，一方面 <span class="tex-math">X_{T \wedge n} \xrightarrow{\text{a.s.}} X_T</span>；另一方面 <span class="tex-math">\{X_{T \wedge n}\}</span> 一致可积，故由鞅收敛定理存在 <span class="tex-math">X \in L^1</span> 使 <span class="tex-math">X_{T \wedge n} \xrightarrow[L^1]{\text{a.s.}} X</span>，从而 <span class="tex-math">X = X_T</span> a.s.，即 <span class="tex-math">X_{T \wedge n} \xrightarrow{L^1} X_T</span>，于是 <span class="tex-math tex-display">\mathbb{E}X_{T \wedge n} \mathbf{1}_A \to \mathbb{E}X_T \mathbf{1}_A.</span> 又因 <span class="tex-math">\{X_{T \wedge n}\}</span> 为一致可积下鞅，由上述引理可知 <span class="tex-math">\{X_{T \wedge S \wedge n}\}</span> 亦为一致可积下鞅，同理可得 <span class="tex-math tex-display">\mathbb{E}X_{T \wedge S \wedge n} \mathbf{1}_A \to \mathbb{E}X_{T \wedge S} \mathbf{1}_A.</span> 令 <span class="tex-math">n \to \infty</span> 即得 <span class="tex-math">\mathbb{E}X_T \mathbf{1}_A \overset{(\ge)}{=} \mathbb{E}X_{S \wedge T} \mathbf{1}_A</span>，从而 <span class="tex-math">\mathbb{E}(X_T \mid \mathcal{F}_S) \overset{(\ge)}{=} X_{S \wedge T}</span> a.s.。</p>
<p><strong>推论</strong> 设 <span class="tex-math">X_n</span> 为（下）鞅，<span class="tex-math">S, T</span> 为停时，若以下条件之一成立：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\{X_n\}</span> U.I.，<span class="tex-math">T</span> 任意；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\mathbb{E}|X_T| &lt; \infty</span>，且 <span class="tex-math">\liminf\limits_{n \to \infty} \mathbb{E}\big[|X_n| \mathbf{1}_{\{T &gt; n\}}\big] = 0</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\mathbb{E}|X_T| &lt; \infty</span>，且 <span class="tex-math">\{X_n \mathbf{1}_{\{T &gt; n\}}\}</span> U.I.；</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\mathbb{E}T &lt; \infty</span>，且 a.s. 有 <span class="tex-math">\mathbb{E}\big[|X_{n+1} - X_n| \mid \mathcal{F}_n\big] \le B</span>；</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p><span class="tex-math">T &lt; \infty</span> a.s.，且 <span class="tex-math">\mathbb{E}\!\left[\sum_{n=1}^T \mathbb{E}\big[|X_n - X_{n-1}| \mid \mathcal{F}_{n-1}\big]\right] &lt; \infty</span>（原件内层条件期望下标笔误作 <span class="tex-math">\mathcal{F}_n</span>）；</p>
</dd>
</dl>
<p>则 <span class="tex-math tex-display">\mathbb{E}[X_T \mid \mathcal{F}_S] \overset{(\ge)}{=} X_{S \wedge T} \quad \text{a.s.}</span></p>
<p><strong>例（Wald 等式）</strong> 设 <span class="tex-math">X, X_1, \dots, X_n, \dots</span> i.i.d. <span class="tex-math">\in L^1</span>，<span class="tex-math">S_n = \sum_{k=1}^n X_k</span>（<span class="tex-math">S_0 = 0</span>），<span class="tex-math">T</span> 为停时。若 <span class="tex-math">\mathbb{E}T &lt; \infty</span>，则 <span class="tex-math tex-display">\mathbb{E}S_T = \mathbb{E}X_1 \cdot \mathbb{E}T.</span></p>
<p><strong>证明：</strong> <span class="tex-math">S_n - n\mathbb{E}X_1</span> 为鞅。由前述推论条件 (4)，有 <span class="tex-math tex-display">\mathbb{E}(S_T - T\mathbb{E}X_1) = \mathbb{E}(S_0 - 0) = 0,</span> 即 <span class="tex-math">\mathbb{E}S_T = \mathbb{E}X_1 \cdot \mathbb{E}T</span>。（注：类似地，可利用 <span class="tex-math">S_n^2 - n</span> 为鞅推导二阶 Wald 等式。）</p>
<p><strong>注（常用的停时定理条件）</strong> 实际应用中常见的停时定理适用条件为：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">T</span> 有界；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\{X_n\}</span> 一致可积，<span class="tex-math">T</span> 任意；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\mathbb{E}T &lt; \infty</span>，且 <span class="tex-math">\mathbb{E}\big[|X_{n+1} - X_n| \mid \mathcal{F}_n\big] \le B</span> a.s.（原件下标笔误作 <span class="tex-math">\mathcal{F}_S</span>）。</p>
</dd>
</dl>
<p><strong>例</strong> 设 <span class="tex-math">Y \in L^1</span>，<span class="tex-math">S, T</span> 为停时，则 <span class="tex-math tex-display">\mathbb{E}\big[\mathbb{E}[Y \mid \mathcal{F}_S] \mid \mathcal{F}_T\big]
= \mathbb{E}[Y \mid \mathcal{F}_{S \wedge T}]
= \mathbb{E}\big[\mathbb{E}[Y \mid \mathcal{F}_T] \mid \mathcal{F}_S\big].</span></p>
<p><strong>证明：</strong> 令 <span class="tex-math">X_n = \mathbb{E}[Y \mid \mathcal{F}_n]</span>（一致可积鞅），由停时定理得 <span class="tex-math tex-display">\mathbb{E}[X_T \mid \mathcal{F}_S] = X_{S \wedge T},</span> 再代入 <span class="tex-math">X_T = \mathbb{E}[Y \mid \mathcal{F}_T]</span> 与 <span class="tex-math">X_{S \wedge T} = \mathbb{E}[Y \mid \mathcal{F}_{S \wedge T}]</span> 及 <span class="tex-math">S, T</span> 的对称性即得结论。</p>
<p><strong>例</strong> 设 <span class="tex-math">X</span> 为非负上鞅，则对任意 <span class="tex-math">n</span>， <span class="tex-math tex-display">\mathbb{P}\!\left(X_n &gt; 0,\, \inf_{0 \le k \le n} X_k = 0\right) = 0.</span> 若有 <span class="tex-math">\mathbb{P}\!\left(\inf_{0 \le k \le n} X_k = 0\right) &gt; 0</span>，则 <span class="tex-math tex-display">\mathbb{P}\!\left(X_n &gt; 0 \,\middle|\, \inf_{0 \le k \le n} X_k = 0\right) = 0
\qquad \text{（$0$ 相当于吸收壁）}.</span></p>
<p><strong>证明：</strong> 令 <span class="tex-math">\sigma = \inf\{n : X_n = 0\}</span>，<span class="tex-math">\tau = \inf\{n &gt; \sigma : X_n &gt; a\}</span>，其中 <span class="tex-math">a &gt; 0</span> 为常数。要证对任意 <span class="tex-math">a &gt; 0</span> 有 <span class="tex-math">\tau = \infty</span> a.s.。</p>
<p>首先验证 <span class="tex-math">\tau</span> 是停时： <span class="tex-math tex-display">\{\tau = n\} = \bigcup_{m=0}^n \{\tau = n,\, \sigma = m\} \in \mathcal{F}_n.</span> 由（有界）停时定理，对任意 <span class="tex-math">n</span> 有 <span class="tex-math">\mathbb{E}X_{\tau \wedge n} \le \mathbb{E}X_{\sigma \wedge n}</span>，于是 <span class="tex-math tex-display">\begin{align*}
0 \ge \mathbb{E}X_{\tau \wedge n} - \mathbb{E}X_{\sigma \wedge n}
&amp;= \underbrace{\mathbb{E}\big[(X_\tau - X_\sigma)\mathbf{1}_{\{\tau \le n\}}\big]}_{\ge\, a\,\mathbb{P}(\tau \le n)}
 + \underbrace{\mathbb{E}\big[(X_n - X_n)\mathbf{1}_{\{\sigma \ge n\}}\big]}_{=\, 0} \\
&amp;\quad + \underbrace{\mathbb{E}\big[(X_n - X_\sigma)\mathbf{1}_{\{\sigma &lt; n &lt; \tau\}}\big]}_{\ge\, 0}.
\end{align*}</span> 由此得 <span class="tex-math">a\,\mathbb{P}(\tau \le n) \le 0</span>，故 <span class="tex-math">\mathbb{P}(\tau \le n) = 0</span>（<span class="tex-math">\forall n</span>），从而 <span class="tex-math">\tau = \infty</span> a.s.。</p>
</div>

## §3.6　最大不等式

<div class="exam-body" v-pre>
<p><strong>定理（Doob 最大不等式）</strong> 设 <span class="tex-math">X_n</span> 为下鞅，则对任意 <span class="tex-math">\lambda &gt; 0</span>，有 <span class="tex-math tex-display">\begin{align*}
\lambda\,\mathbb{P}\!\left(\max_{1 \le k \le n} X_k \ge \lambda\right)
&amp;\le \mathbb{E}\big[X_n \mathbf{1}_{\{\max_{1 \le k \le n} X_k \ge \lambda\}}\big]
 \le \mathbb{E}X_n^+, \\
\lambda\,\mathbb{P}\!\left(\max_{1 \le k \le n} |X_k| &gt; \lambda\right)
&amp;\le 2\mathbb{E}X_n^+ - \mathbb{E}X_0
 \quad \left(\le 3 \max_{0 \le k \le n} \mathbb{E}|X_k|\right).
\end{align*}</span> 特别地：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">X_n</span> 为鞅，则 <span class="tex-math tex-display">\lambda\,\mathbb{P}\!\left(\max_{0 \le k \le n} |X_k| \ge \lambda\right)
\le \mathbb{E}\big[|X_n| \mathbf{1}_{\{\max_{0 \le k \le n} |X_k| \ge \lambda\}}\big]
\le \mathbb{E}|X_n|,</span> 进一步由此可得（或对下鞅 <span class="tex-math">|X_k|^2</span> 应用上式）： <span class="tex-math tex-display">\mathbb{P}\!\left(\max_{0 \le k \le n} |X_k| \ge \lambda\right)
\le \frac{\mathbb{E}|X_n|^2}{\lambda^2}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">X_n</span> 为下鞅，<span class="tex-math">h</span> 非负、单调递增且为凸函数，则对任意 <span class="tex-math">t &gt; 0</span> 及任意 <span class="tex-math">x \in \mathbb{R}</span>（<span class="tex-math">h(tx) &gt; 0</span>），有 <span class="tex-math tex-display">\mathbb{P}\!\left(\max_{1 \le j \le n} X_j \ge x\right)
\le \frac{\mathbb{E}h(t X_n)}{h(t x)}.</span></p>
</dd>
</dl>
<p><strong>定理（<span class="tex-math">L^p</span> 不等式）</strong> 设 <span class="tex-math">X_n</span> 为下鞅，</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>当 <span class="tex-math">p &gt; 1</span> 时， <span class="tex-math tex-display">\mathbb{E}\!\left(\max_k X_k^+\right)^p
\le \left(\frac{p}{p-1}\right)^p \mathbb{E}(X_n^+)^p.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>当 <span class="tex-math">p = 1</span> 时，记 <span class="tex-math">\log^+ x = \log x \vee 0</span>，则 <span class="tex-math tex-display">\mathbb{E}\!\left[\max_k X_k^+\right]
\le \frac{\mathrm{e}}{\mathrm{e} - 1}\Big(1 + \mathbb{E}\big[X_n^+ \log^+ X_n^+\big]\Big).</span></p>
</dd>
</dl>
<p><strong>注</strong> 估计 <span class="tex-math">\mathbb{E}S_n^p</span> 常用恒等式： <span class="tex-math tex-display">\int |f|^p = \int_0^\infty p \alpha^{p-1} \mathbb{P}(|f| &gt; \alpha)\,\mathrm{d}\alpha.</span></p>
<section id="footnotes" class="footnotes footnotes-end-of-document" role="doc-endnotes">
<hr />
<ol>
<li id="fn1"><p>注：原笔记此处笔误将 <span class="tex-math">\mathbb{E}\bigl|\sum_{i=1}^n \cdots\bigr|</span> 写作 <span class="tex-math">\bigl|\mathbb{E}\sum_{i=1}^n \cdots\bigr|</span>，此处按条件 Jensen 不等式修正。<a href="#fnref1" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
</ol>
</section>
</div>
