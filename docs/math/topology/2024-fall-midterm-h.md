---
title: "2024 年秋季学期拓扑学（H）期中试卷"
---

# 2024 年秋季学期拓扑学（H）期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/topology/2024-fall-midterm-h-answers) / [试题+答案](/math/topology/2024-fall-midterm-h-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/pdf/2024-fall-midterm-h.pdf) · [⬇️ 下载 PDF（85 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/topology/pdf/2024-fall-midterm-h.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/latex/2024-fall-midterm-h/2024-fall-midterm-h.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/raw/2024-fall-midterm-h.pdf)

</div>

## Problem 1 (3 points each, 30 points in total)

<div class="exam-body" v-pre>
<p>Reading comprehension. Here is a part from our course notes:</p>
<blockquote>
<p><span style="color: white"><strong>定理 2.9.6. 【LCH空间的Tietze扩张定理】</strong></span></p>
<p>设 <span class="tex-math">X</span> 为, <span class="tex-math">K</span> 为 <span class="tex-math">X</span> 的紧子集, 则任意 <span class="tex-math">f : K \to [-1, 1]</span> 都可被扩张为的连续函数 <span class="tex-math">\tilde{f} : X \to [-1, 1]</span>.</p>
<p><span><span style="color: black!65">证明</span></span>证明跟定理 2.8.9 非常类似, 即然后对子空间 <span class="tex-math">\overline{V}</span> 应用<u>Tietze扩张定理</u>：, 函数 <span class="tex-math">f_1(x) = \begin{cases} f(x), &amp; x \in K \\ 0, &amp; x \in \overline{V} \setminus V \end{cases}</span> 是定义在该闭集上的连续函数, 从而可以被扩张为连续函数 <span class="tex-math">\tilde{f}_1 : \overline{V} \to [-1, 1]</span>. 最后将 <span class="tex-math">\tilde{f}_1</span> 做得到函数 <span class="tex-math">\tilde{f} : X \to [-1, 1]</span>. 由<u>粘接引理</u>, <span class="tex-math">\tilde{f}</span> 是连续函数, 而且 <span class="tex-math">\subset \overline{V}</span> 是 , 从而也是紧集. <span class="tex-math">\square</span></p>
</blockquote>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">(5 \times 3')</span> Write down the definitions of , , , .</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">(1 \times 3')</span> Write down the full statement of the usual <u>Tietze扩张定理</u>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">(1 \times 3')</span> Write down the <u>粘接引理</u> that we .</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">(1 \times 3')</span> Under what condition, we may ?</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p><span class="tex-math">(1 \times 3')</span> Explain why: .</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p><span class="tex-math">(2 \times 3')</span> Two sentences were painted black with ink by the DAMN PROFESSOR ROCKET who teach you topology. The first one explains why we can apply Tietze extension theorem in <span class="tex-math">\overline{V}</span>, and the second one explains why <span class="tex-math">\operatorname{supp}(f)</span> is compact. Recover the reason.</p>
</dd>
</dl>
<p><span class="blank"></span></p>
<p>(1) <span class="tex-math">\bullet</span>  means <u>Locally compact</u> and <u>Hausdorff</u>, where</p>
<dl class="exam-list">
<dt><span>–</span></dt>
<dd>
<p><span class="tex-math">X</span> is <u>Locally compact</u> means</p>
</dd>
<dt><span>–</span></dt>
<dd>
<p><span class="tex-math">X</span> is <u>Hausdorff</u> means</p>
</dd>
</dl>
<dl class="exam-list">
<dt><span><span class="tex-math">\bullet</span></span></dt>
<dd>
<p><span class="tex-math">f : X \to Y</span> is a means</p>
</dd>
</dl>
<p><span>(Answers to Problem 1 – continued)</span></p>
<dl class="exam-list">
<dt><span><span class="tex-math">\bullet</span></span></dt>
<dd>
<p>For <span class="tex-math">A \subset X</span>, the of <span class="tex-math">f : A \to \mathbb{R}</span> means</p>
</dd>
<dt><span><span class="tex-math">\bullet</span></span></dt>
<dd>
<p>Given <span class="tex-math">f : X \to \mathbb{R}</span>, <span class="tex-math">=</span></p>
</dd>
</dl>
<p><u>(2) Tietze扩张定理:</u></p>
<p>(3) There are many different <u>粘接引理</u>. What we used is:</p>
<p>(4) The condition under which we can</p>
<p>(5) because:</p>
<p>(6)</p>
<dl class="exam-list">
<dt><span>–</span></dt>
<dd>
<p>We can’t apply Tietze extension theorem in <span class="tex-math">X</span> directly, but we can apply Tietze extension theorem in <span class="tex-math">\overline{V}</span>, because:</p>
</dd>
<dt><span>–</span></dt>
<dd>
<p><span class="tex-math">\operatorname{supp}(f)</span> is compact because:</p>
</dd>
</dl>
</div>

## Problem 2 (2 points each, 20 points in total)

<div class="exam-body" v-pre>
<p>Which of the following statements are correct? Write a “T” before each correct statement, and write an “F” before each wrong statement.</p>
<dl class="exam-list">
<dt><span>1. ()</span></dt>
<dd>
<p>If <span class="tex-math">f : [a, b] \to \mathbb{R}</span> is continuous, and <span class="tex-math">f([a, b]) \supset [a, b]</span>, then there exists <span class="tex-math">p \in [a, b]</span> such that <span class="tex-math">f(p) = p</span>.</p>
</dd>
<dt><span>2. ()</span></dt>
<dd>
<p>For any subset <span class="tex-math">A \subset (X, d)</span>, define <span class="tex-math">d_A(x) = \inf_{a \in A} d(x, a)</span>. Then <span class="tex-math">d_A(x) = 0</span> if and only if <span class="tex-math">x \in A</span>.</p>
</dd>
<dt><span>3. ()</span></dt>
<dd>
<p>Let <span class="tex-math">\mathcal{B}</span> be a basis of a topological space <span class="tex-math">(X, \mathscr{T})</span>, then <span class="tex-math">\mathcal{B}(x) = \{B \in \mathcal{B} \mid x \in B\}</span> is a neighborhood basis at <span class="tex-math">x</span>.</p>
</dd>
<dt><span>4. ()</span></dt>
<dd>
<p>For any subset <span class="tex-math">A</span> in a metric space <span class="tex-math">(X, d)</span>, the derived set <span class="tex-math">A'</span> must be closed.</p>
</dd>
<dt><span>5. ()</span></dt>
<dd>
<p>If <span class="tex-math">A, B</span> are compact subsets of <span class="tex-math">(X, \mathscr{T})</span>, then <span class="tex-math">A \cap B</span> is compact.</p>
</dd>
<dt><span>6. ()</span></dt>
<dd>
<p>For the Cantor set <span class="tex-math">C</span>, we have <span class="tex-math">C' = C</span>.</p>
</dd>
<dt><span>7. ()</span></dt>
<dd>
<p>Any non-compact metric space admits a completion.</p>
</dd>
<dt><span>8. ()</span></dt>
<dd>
<p>The set <span class="tex-math">\mathbb{Q}</span> (endow with the standard metric topology) is locally compact.</p>
</dd>
<dt><span>9. ()</span></dt>
<dd>
<p>The product of <span class="tex-math">2024</span> <span class="tex-math">\sigma</span>-compact spaces is still <span class="tex-math">\sigma</span>-compact.</p>
</dd>
<dt><span>10. ()</span></dt>
<dd>
<p>If <span class="tex-math">f</span> is a continuous function on <span class="tex-math">[0, 1]</span> and <span class="tex-math">\int_0^1 f(x) e^{3kx} \, dx = 0</span> holds for all <span class="tex-math">k \in \mathbb{N}</span>, then <span class="tex-math">f \equiv 0</span>.</p>
</dd>
<dt><span>11. ()</span></dt>
<dd>
<p>Any subspace of a (T4) space is still a (T4) space.</p>
</dd>
</dl>
</div>

## Problem 3 (20 points)

<div class="exam-body" v-pre>
<p>Consider the following topologies on <span class="tex-math">\mathbb{R}^2</span>:</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\mathscr{T}_1 =</span> the cofinite topology</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\mathscr{T}_2 =</span> the topology generated by the metric <span class="tex-math">d((x_1, x_2), (y_1, y_2)) = \min\{1, |x_1 - y_1| + |x_2 - y_2|\}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\mathscr{T}_3 =</span> the topology generated by the basis <span class="tex-math">\{[m, m+1) \times [n, n+1) \mid m, n \in \mathbb{Z}\}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\mathscr{T}_4 =</span> the topology generated by the sub-basis <span class="tex-math">\{l \mid l \text{ is a line in } \mathbb{R}^2\}</span></p>
</dd>
</dl>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>Show that <span class="tex-math">(\mathbb{R}^2, \mathscr{T}_1)</span> is compact.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">(\mathbb{R}^2, \mathscr{T}_2)</span> is second countable. Write down a countable basis <span>(No proof is needed)</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>Is <span class="tex-math">(\mathbb{R}^2, \mathscr{T}_3)</span> (T2)? (T3)? (T4)? (A1)? Separable? <span>(No proof is needed)</span>.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\mathscr{T}_4</span> is a topology that we are familiar with. What is it? Explain why.</p>
</dd>
</dl>
</div>

## Problem 4 (20分)

<div class="exam-body" v-pre>
<p>Consider the topology <span class="tex-math">\mathscr{T}</span> on <span class="tex-math">\mathbb{R}</span> given by <span class="tex-math tex-display">\mathscr{T} = \{\emptyset, \mathbb{R}\} \cup \{(a, +\infty), [a, \infty) \mid a \in \mathbb{R}\}.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>What is the closure of <span class="tex-math">(0, 1)</span>? Prove your conclusion.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>Prove: If <span class="tex-math">f : \mathbb{R}\to \mathbb{R}</span> is increasing 【i.e. <span class="tex-math">a &lt; b \Rightarrow f(a) \le f(b)</span>】, then <span class="tex-math">f : (\mathbb{R}, \mathscr{T}) \to (\mathbb{R}, \mathscr{T})</span> is continuous.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>Prove: If <span class="tex-math">f : (\mathbb{R}, \mathscr{T}) \to (\mathbb{R}, \mathscr{T})</span> is continuous, then <span class="tex-math">f : \mathbb{R}\to \mathbb{R}</span> is increasing.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>Let <span class="tex-math">\mathscr{T}_0</span> the usual topology on <span class="tex-math">\mathbb{R}</span>. Find all continuous maps <span class="tex-math">f : (\mathbb{R}, \mathscr{T}) \to (\mathbb{R}, \mathscr{T}_0)</span> and prove your conclusion.</p>
</dd>
</dl>
</div>

## Problem 5 (15 points)

<div class="exam-body" v-pre>
<p>Let <span class="tex-math">f : X_1 \to Y_1</span> and <span class="tex-math">f_2 : X_2 \to Y_2</span> be maps between topological spaces. Define <span class="tex-math tex-display">f_1 \times f_2 : X_1 \times X_2 \to Y_1 \times Y_2, \quad (f_1 \times f_2)(x_1, x_2) = (f_1(x_1), f_2(x_2)).</span> Endow the product spaces with the product topology. Prove:</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>If <span class="tex-math">f_1, f_2</span> are continuous, so is <span class="tex-math">f_1 \times f_2</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>If <span class="tex-math">f_1, f_2</span> are open maps, so is <span class="tex-math">f_1 \times f_2</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>Find an example (with explanation) so that <span class="tex-math">f_1, f_2</span> are closed, but <span class="tex-math">f_1 \times f_2</span> is not closed.</p>
</dd>
</dl>
</div>

## Problem 6 (25分)

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>Show that if <span class="tex-math">(X, d)</span> is a locally compact metric space, then for any <span class="tex-math">x \in X</span>, there exists <span class="tex-math">r &gt; 0</span> so that the closed ball <span class="tex-math">\overline{B(x, r)}</span> is compact.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>We learned in class that any compact metric space is complete. But convergence is a local property. So it is natural to write and prove the following “generalization”:</p>
<blockquote>
<p><strong>Theorem:</strong> Any locally compact metric space <span class="tex-math">(X, d)</span> is complete.</p>
<p><em>证明.</em> Let <span class="tex-math">(x_n)</span> be any Cauchy sequence in <span class="tex-math">(X, d)</span>. By definition of Cauchy sequence, for <span class="tex-math">n, m</span> large enough, the distance <span class="tex-math">d(x_n, x_m)</span> can be as small as we want. So we take <span class="tex-math">r &gt; 0</span> so that <span class="tex-math">\overline{B(x_n, r)}</span> is compact, and <span class="tex-math">d(x_n, x_m) &lt; r</span> for <span class="tex-math">m &gt; n</span>. Since <span class="tex-math">\overline{B(x_n, r)}</span> is compact, <span class="tex-math">(x_m)_{m &gt; n}</span> has a subsequence that converges to <span class="tex-math">a \in \overline{B(x_n, r)}</span>. So <span class="tex-math">(x_n)</span> has a convergent subsequence, i.e. <span class="tex-math">X</span> is complete. <span class="tex-math">\square</span></p>
</blockquote>
<p>Explain the mistake in the proof.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>Write down <span>(with explaination)</span> a locally compact metric space <span class="tex-math">(X, d)</span> that is not complete.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>Suppose <span class="tex-math">(X, d)</span> is a locally compact metric space, such that for any <span class="tex-math">x, y \in X</span> there is an isometry <span class="tex-math">f : (X, d) \to (X, d)</span> so that <span class="tex-math">f(x) = y</span>. Prove: <span class="tex-math">(X, d)</span> is complete.</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>Let <span class="tex-math">(X, d)</span> be a locally compact metric space, so that any closed ball <span class="tex-math">\overline{B(x, r)}</span> is compact. Prove: The isometry group <span class="tex-math">\operatorname{Isom}(X, d)</span> is locally compact in <span class="tex-math">(\mathcal{C}(X, X), \mathscr{T}_{c.o.})</span>.</p>
</dd>
</dl>
</div>

## Problem 7 (10 points)

<div class="exam-body" v-pre>
<p>On <span class="tex-math">\mathbb{R}^n</span>, consider the Euclidean metric <span class="tex-math">d_0</span> and the <span class="tex-math">l^\infty</span> metric <span class="tex-math">d_\infty</span>.<br />
<span>(i.e. <span class="tex-math">d_\infty((x_i), (y_i)) = \sup\limits_{1 \le i \le n} \{|x_i - y_i|\}</span>)</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>On the set <span class="tex-math">X = \{u, s, t, c\}</span>, consider the metric <span class="tex-math">d</span> given by <span class="tex-math tex-display">d(u, c) = d(s, c) = d(t, c) = 1, \qquad d(u, s) = d(u, t) = d(s, t) = 2.</span> Show that there is no isometric embedding <span class="tex-math">f : (X, d) \to (\mathbb{R}^n, d_0)</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>Let <span class="tex-math">(Y, d)</span> be a metric space that consists of exactly <span class="tex-math">n</span> points. Prove: <span class="tex-math">(Y, d)</span> can be isometrically embedded into <span class="tex-math">(\mathbb{R}^n, d_\infty)</span>.</p>
</dd>
</dl>
</div>

## Problem 8 (10 points)

<div class="exam-body" v-pre>
<p>Let <span class="tex-math">X</span> be compact Hausdorff topological space, and <span class="tex-math">f : X \to X</span> be a continuous map.<br />
Prove: there exsits a closed subset <span class="tex-math">A \subset X</span> so that <span class="tex-math">f(A) = A</span>.</p>
<p><span>[It seems to me that part of this problem is harder than others.]</span></p>
</div>
