---
title: "2024 年秋季学期拓扑学（H）期中试卷及参考解答"
---

# 2024 年秋季学期拓扑学（H）期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/topology/2024-fall-midterm-h) / [答案](/math/topology/2024-fall-midterm-h-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/pdf/2024-fall-midterm-h-with-answers.pdf) · [⬇️ 下载 PDF（138 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/topology/pdf/2024-fall-midterm-h-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/latex/2024-fall-midterm-h/2024-fall-midterm-h.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/raw/2024-fall-midterm-h.pdf)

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
<p><strong>【解答】</strong> <span>（以下解答取自汪灏、张哲琛《拓扑学 (H) 期中试卷简析, 2024 秋》）</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>locally compact: <span class="tex-math">\forall x \in X, \exists</span> 紧邻域 <span class="tex-math">K \in \mathscr{N}(x)</span>, 则称 <span class="tex-math">X</span> 局部紧.<br />
Hausdorff: <span class="tex-math">\forall x \neq y \in X, \exists U, V \in \mathscr{T}_X, x \in U, y \in V, U \cap V = \varnothing</span>, 则称 <span class="tex-math">X</span> Hausdorff.</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>连续映射: <span class="tex-math">\forall V \in \mathscr{T}_Y, f^{-1}(V) \in \mathscr{T}_X</span>, 则称 <span class="tex-math">f</span> 是连续映射.</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>零扩张: <span class="tex-math">f : A \to \mathbb{R}</span> 的零扩张是指函数 <span class="tex-math">g : X \to \mathbb{R}, x \mapsto \begin{cases} f(x), &amp; x \in A, \\ 0, &amp; x \in A^c. \end{cases}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\operatorname{supp}f</span>: 对于函数 <span class="tex-math">f : X \to \mathbb{R}, \operatorname{supp}f = \overline{f^{-1}(\mathbb{R} - \{0\})}</span>.</p>
</dd>
</dl>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>Tietze 扩张定理 (定理 2.9.4.): 拓扑空间 <span class="tex-math">(X, \mathscr{T})</span> 是 (T4) 空间当且仅当对于任意闭集 <span class="tex-math">A \subset X, A</span> 上的任意连续函数 <span class="tex-math">f : A \to [-1, 1]</span> 可以被扩张为 <span class="tex-math">X</span> 上的连续函数 <span class="tex-math">\widetilde{f} : X \to [-1, 1]</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>粘贴引理: 设 <span class="tex-math">X = A \cup B, A, B</span> 闭集, 则函数 <span class="tex-math">f : X \to \mathbb{R}</span> 连续 <span class="tex-math">\Longleftrightarrow f|_A : A \to \mathbb{R}</span> 连续且 <span class="tex-math">f|_B : B \to \mathbb{R}</span> 连续.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>取开集 <span class="tex-math">V</span> 使得 <span class="tex-math">\overline{V}</span> 是紧集, 且 <span class="tex-math">K \subset V \subset \overline{V} \subset X</span>: <span class="tex-math">X</span> 是 LCH 空间.</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p><span class="tex-math">K \cup (\overline{V} - V)</span> 是 <span class="tex-math">\overline{V}</span> 中的闭集: <span class="tex-math">K \subset \overline{V} \subset X</span> 是 Hausdorff 空间的紧子集, 则为闭集, 故 <span class="tex-math">K \cup (\overline{V} - V) = (K \cup V^c) \cap \overline{V}</span> 是 <span class="tex-math">\overline{V}</span> 中的闭集.</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p><span class="tex-math">(\mathrm{P}_{158})</span> 因为 LCH 空间未必 (T4), 但 <span class="tex-math">\overline{V}</span> CH <span class="tex-math">\Longrightarrow</span> (T4).<br />
<span class="tex-math">\operatorname{supp}f \subset \overline{V}</span> 是紧空间的闭子集.</p>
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
<p><strong>【解答】</strong> T</p>
</dd>
<dt><span>2. ()</span></dt>
<dd>
<p>For any subset <span class="tex-math">A \subset (X, d)</span>, define <span class="tex-math">d_A(x) = \inf_{a \in A} d(x, a)</span>. Then <span class="tex-math">d_A(x) = 0</span> if and only if <span class="tex-math">x \in A</span>.</p>
<p><strong>【解答】</strong> F</p>
</dd>
<dt><span>3. ()</span></dt>
<dd>
<p>Let <span class="tex-math">\mathcal{B}</span> be a basis of a topological space <span class="tex-math">(X, \mathscr{T})</span>, then <span class="tex-math">\mathcal{B}(x) = \{B \in \mathcal{B} \mid x \in B\}</span> is a neighborhood basis at <span class="tex-math">x</span>.</p>
<p><strong>【解答】</strong> T</p>
</dd>
<dt><span>4. ()</span></dt>
<dd>
<p>For any subset <span class="tex-math">A</span> in a metric space <span class="tex-math">(X, d)</span>, the derived set <span class="tex-math">A'</span> must be closed.</p>
<p><strong>【解答】</strong> T</p>
</dd>
<dt><span>5. ()</span></dt>
<dd>
<p>If <span class="tex-math">A, B</span> are compact subsets of <span class="tex-math">(X, \mathscr{T})</span>, then <span class="tex-math">A \cap B</span> is compact.</p>
<p><strong>【解答】</strong> F</p>
</dd>
<dt><span>6. ()</span></dt>
<dd>
<p>For the Cantor set <span class="tex-math">C</span>, we have <span class="tex-math">C' = C</span>.</p>
<p><strong>【解答】</strong> T</p>
</dd>
<dt><span>7. ()</span></dt>
<dd>
<p>Any non-compact metric space admits a completion.</p>
<p><strong>【解答】</strong> T</p>
</dd>
<dt><span>8. ()</span></dt>
<dd>
<p>The set <span class="tex-math">\mathbb{Q}</span> (endow with the standard metric topology) is locally compact.</p>
<p><strong>【解答】</strong> F</p>
</dd>
<dt><span>9. ()</span></dt>
<dd>
<p>The product of <span class="tex-math">2024</span> <span class="tex-math">\sigma</span>-compact spaces is still <span class="tex-math">\sigma</span>-compact.</p>
<p><strong>【解答】</strong> T</p>
</dd>
<dt><span>10. ()</span></dt>
<dd>
<p>If <span class="tex-math">f</span> is a continuous function on <span class="tex-math">[0, 1]</span> and <span class="tex-math">\int_0^1 f(x) e^{3kx} \, dx = 0</span> holds for all <span class="tex-math">k \in \mathbb{N}</span>, then <span class="tex-math">f \equiv 0</span>.</p>
<p><strong>【解答】</strong> T</p>
</dd>
<dt><span>11. ()</span></dt>
<dd>
<p>Any subspace of a (T4) space is still a (T4) space.</p>
<p><strong>【解答】</strong> F</p>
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
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\forall \mathbb{R}^2 = \bigcup_\alpha U_\alpha, \varnothing \neq \mathscr{U} = \{U_\alpha\} \subset \mathscr{T}_1</span>, 取 <span class="tex-math">U_0 \in \mathscr{U}</span>, 则 <span class="tex-math">U_0^c = \{x_1, \cdots, x_n\} \subset \displaystyle\bigcup_{\alpha \neq 0} U_\alpha \Longrightarrow \exists U_1, \cdots, U_n \text{ s.t. } x_i \in U_i, 1 \leqslant i \leqslant n \Longrightarrow \mathbb{R}^2 = \displaystyle\bigcup_{i=0}^{n} U_i</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\{B_d((p_1, p_2), q) : p_1, p_2, q \in \mathbb{Q}\}</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>(T3)(T4)(A1) separable <span class="tex-math">\checkmark</span>, (T2) <span class="tex-math">\times</span>.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\mathscr{T}_4 = \mathscr{T}_{\mathrm{discrete}}</span>. 因为 <span class="tex-math">\forall (u, v) \in \mathbb{R}^2, \{(u, v)\} = (\{u\} \times \mathbb{R}) \cap (\mathbb{R} \times \{v\}) \in \mathscr{T}_4 \Longrightarrow \mathscr{T}_4 = 2^{\mathbb{R}^2}</span>.</p>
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
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">(-\infty, 1)</span>: 闭集形如 <span class="tex-math">\varnothing, \mathbb{R}, (-\infty, a]</span> 或 <span class="tex-math">(-\infty, a)</span>, 且 <span class="tex-math">(-\infty, a] \supset (0, 1) \Longleftrightarrow a &gt; 1</span>; <span class="tex-math">(-\infty, a) \supset (0, 1) \Longleftrightarrow a \geqslant 1</span>, 则 <span class="tex-math">\overline{(0, 1)} = \displaystyle\bigcap_{a &gt; 1} (-\infty, a] \cap \bigcap_{a \geqslant 1} (-\infty, a) = (-\infty, 1)</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\forall a \in \mathbb{R}, \forall x \in f^{-1}(a, +\infty), [x, +\infty) \subset f^{-1}(a, +\infty)</span>; <span class="tex-math">\forall b \in \mathbb{R}, \forall y \in f^{-1}[b, +\infty), [y, +\infty) \subset f^{-1}[b, +\infty) \Longrightarrow f^{-1}(a, +\infty), f^{-1}[b, +\infty) \in \mathscr{T}, \forall a, b \in \mathbb{R}</span> 即 <span class="tex-math">f</span> 连续.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>否则设 <span class="tex-math">f(x) &gt; f(y), x &lt; y</span>, 注意到 <span class="tex-math">\forall t, [t, +\infty)</span> 是包含 <span class="tex-math">t</span> 的最小开集, 则 <span class="tex-math">x \in f^{-1}(f(y), +\infty) \Longrightarrow [x, +\infty) \subset f^{-1}(f(y), +\infty)</span>, 但 <span class="tex-math">y \notin f^{-1}(f(y), +\infty)</span>, 矛盾.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">f</span> 连续 <span class="tex-math">\Longleftrightarrow \forall x, f(x) \in (a, b), f([x, +\infty)) \subset (a, b) \Longleftrightarrow f</span> 常值函数.</p>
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
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>由定理 1.83, 我们只需对 <span class="tex-math">Y_1 \times Y_2</span> 的一个拓扑基 <span class="tex-math">\{V_1 \times V_2 : V_1 \in \mathscr{T}_{Y_1}, V_2 \in \mathscr{T}_{Y_2}\}</span> 验证开集的原像开.(1 分)</p>
<p>这是因为 <span class="tex-math">f_1, f_2</span> 连续 <span class="tex-math">\Longrightarrow f_1^{-1}(V_1) \in \mathscr{T}_{X_1}, f_2^{-1}(V_2) \in \mathscr{T}_{X_2} \Longrightarrow (f_1 \times f_2)^{-1}(V_1 \times V_2) = f_1^{-1}(V_1) \times f_2^{-1}(V_2) \in \mathscr{T}_{X_1 \times X_2}</span>.(4 分)</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\forall U \in \mathscr{T}_{X_1 \times X_2}, \forall y \in f(U)</span>, 取 <span class="tex-math">x = (x_1, x_2) \in (f_1 \times f_2)^{-1}(y) \cap U</span>, 则 <span class="tex-math">\exists x_1 \in U_1 \in \mathscr{T}_{X_1}, x_2 \in U_2 \in \mathscr{T}_{X_2} \text{ s.t. } x \in U_1 \times U_2 \subset U \Longrightarrow y = (f_1 \times f_2)(x) = (f_1(x_1), f_2(x_2)) \in f_1(U_1) \times f_2(U_2) \subset f(U)</span>, 且 <span class="tex-math">f_1, f_2</span> 为开映射 <span class="tex-math">\Longrightarrow f_1(U_1) \in \mathscr{T}_{Y_1}, f_2(U_2) \in \mathscr{T}_{Y_2} \Longrightarrow f_1(U_1) \times f_2(U_2) \in \mathscr{T}_{Y_1 \times Y_2}</span>. 故由 <span class="tex-math">y \in f(U)</span> 的任意性, <span class="tex-math">f(U) \in \mathscr{T}_{Y_1 \times Y_2}</span>. 故由 <span class="tex-math">U \in \mathscr{T}_{X_1 \times X_2}</span> 的任意性, <span class="tex-math">f_1 \times f_2</span> 为开映射.(5 分)</p>
<p><strong>注记.</strong> 不加证明地声称只需对 <span class="tex-math">X_1 \times X_2</span> 的一个拓扑基 <span class="tex-math">\{U_1 \times U_2 : U_1 \in \mathscr{T}_{X_1}, U_2 \in \mathscr{T}_{X_2}\}</span> 验证开映射扣 2 分.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>模仿 <span class="tex-math">\mathbb{R}^2 \twoheadrightarrow \mathbb{R}</span> 的投影映射: 考虑 <span class="tex-math">f_1 = \mathrm{id}_{\mathbb{R}} : \mathbb{R} \to \mathbb{R}, f_2 : \mathbb{R} \to \{0\}</span>, 则 <span class="tex-math">f_1 \times f_2 : \mathbb{R}^2 \twoheadrightarrow \mathbb{R} \times \{0\}, (x, y) \mapsto (x, 0)</span> 将闭集 <span class="tex-math">\{(x, y) : xy = 1\}</span> 映至非闭集 <span class="tex-math">(\mathbb{R} - \{0\}) \times \{0\}</span>.(5 分)</p>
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
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">X</span> 局部紧 <span class="tex-math">\Longrightarrow \forall x \in X, \exists x \in U \subset K</span> 紧, <span class="tex-math">U \in \mathscr{T}_X</span>,(2 分)<br />
则因为度量拓扑由开球生成, <span class="tex-math">\exists r &gt; 0 \text{ s.t. } B(x, 2r) \subset U</span>,(2 分)<br />
则 <span class="tex-math">\overline{B(x, r)} \subset K</span> 为紧空间的闭子集, 故紧.(1 分)</p>
<p><strong>注记.</strong></p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>本题中 <span class="tex-math">\overline{B(x, r)}</span> 中指<span style="color: red">闭球</span> <span class="tex-math">\{y \in X : d(y, x) \leqslant r\}</span>. 由于到一点距离 <span class="tex-math">f(y) = d(y, x)</span> 的连续性 <span class="tex-math">\bigl(f(\overline{A}) \subset \overline{f(A)}\bigr)</span>, 对于<span style="color: red">开球的闭包</span> <span class="tex-math">\overline{(B(x, r))}</span>, 我们有 <span class="tex-math">\bigl\{d(y, x) : y \in \overline{(B(x, r))}\bigr\} \subset \overline{\{d(y, x) : y \in B(x, r)\}} \subset [0, r] \Longrightarrow \overline{(B(x, r))} \subset \overline{B(x, r)}</span>. <span style="color: blue">本次考试本题中混淆这两个概念不扣分.</span></p>
<p>但一般情况下这可能是真包含, 例如: 在离散度量空间 <span class="tex-math">\{0, 1\}</span> 中, <span class="tex-math">B(0, 1) = \varnothing \Longrightarrow \overline{(B(0, 1))} = \varnothing \subsetneq \{1\} = \overline{B(0, 1)}</span>.</p>
<p>我们观察到这里 <span class="tex-math">\{d(y, x) : y \in B(x, r)\} \subset [0, r)</span> 也是真包含. 然而即使 <span class="tex-math">\{d(y, x) : y \in B(x, r)\} = [0, r)</span> 也不一定有 <span class="tex-math">\overline{(B(x, r))} = \overline{B(x, r)}</span>, 例如: 在 <span class="tex-math">\{-1\} \cup [0, 1]</span> 中, <span class="tex-math">d(x, 0) = x \, (\forall x \in [0, 1))</span>, 但 <span class="tex-math">\overline{(B(0, 1))} = [0, 1] \subsetneq \{-1\} \cup [0, 1] = \overline{B(0, 1)}</span>.</p>
<p>我个人习惯使用 <span class="tex-math">\overline{B}(x, r)</span> 表示闭球而使用 <span class="tex-math">\overline{B(x, r)}</span> 表示开球的闭包. <span style="color: red">作业与考试中无论任何自用记号都请预先注明!</span></p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>见 PSet 5-1(4) 后的注记, 根据 <span class="tex-math">B(x, r) \subset U \subset K</span> 未使用度量空间的 Hausdorff 性质直接得到 <span class="tex-math">\overline{(B(x, r))} \subset K</span> 扣 1 分.</p>
</dd>
</dl>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>不一定存在 <span class="tex-math">(n, r)</span> 使得 <span class="tex-math">\overline{B(x_n, r)}</span> <span style="color: red">紧且</span> <span class="tex-math">\forall m &gt; n, d(x_n, x_m) &lt; r</span>.(5 分)</p>
<p><strong>注记.</strong> 例如观察 <span class="tex-math">\left\{\frac{1}{n}\right\}_{n &gt; 1} \subset (0, 1)</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">(0, 1)</span>.(3 分)<br />
解释: 局部欧氏故局部紧, 但为 <span class="tex-math">[0, 1]</span> 的非闭子空间.(2 分)</p>
<p><strong>注记.</strong> 言之有理即可. 特别地, 根据 PSet6-2(2)(b)(i), <span class="tex-math">\mathbb{Q}</span> 不局部紧.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\forall \{x_n\}</span> Cauchy 列. 设 <span class="tex-math">r &gt; 0</span> 使 <span class="tex-math">\overline{B(x_1, r)}</span> 紧,(2 分)<br />
且 <span class="tex-math">\forall m, n \geqslant N, d(x_n, x_m) &lt; r</span>,<br />
取等距同构 <span class="tex-math">f : (X, d) \to (X, d) \text{ s.t. } f(x_1) = x_N</span>, 则 <span class="tex-math">\overline{B(x_N, r)} = f\bigl(\overline{B(x_1, r)}\bigr)</span> 紧,(2 分)<br />
故 <span class="tex-math">\overline{B(x_N, r)}</span> 完备 <span class="tex-math">\Longrightarrow \{x_n\}_{n \geqslant N} \subset \overline{B(x_N, r)}</span> 在 <span class="tex-math">\overline{B(x_N, r)}</span> 中收敛 <span class="tex-math">\Longleftrightarrow</span> 在 <span class="tex-math">X</span> 中收敛.<br />
故由 Cauchy 列 <span class="tex-math">\{x_n\}</span> 的任意性, <span class="tex-math">X</span> 完备.(1 分)</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p><span class="tex-math">X</span> 度量空间 <span class="tex-math">\Longrightarrow</span> 由命题 2.4.21, <span class="tex-math">\mathscr{T}_{\mathrm{c.o.}} = \mathscr{T}_{\mathrm{c.c.}}</span>.(1 分)<br />
<span class="tex-math">\forall f \in \operatorname{Isom}(X, d), \forall x_0 \in X</span>, 我们证明 <span class="tex-math">f</span> 的邻域 <span class="tex-math">\mathscr{F} := B(f; \{x_0\}, \varepsilon)</span> 预紧.<br />
<span class="tex-math">\forall g \in \mathscr{F}, x, y \in X, d(g(x), g(y)) = d(x, y)</span>, 即 <span class="tex-math">\mathscr{F}</span> (逐点) 等度连续.(2 分)<br />
<span class="tex-math">d(g(x), f(x_0)) \leqslant d(g(x), g(x_0)) + d(g(x_0), f(x_0)) &lt; d(x, x_0) + \varepsilon \Longrightarrow \mathscr{F}_x \subset B(f(x_0), d(x, x_0) + \varepsilon)</span> 逐点预紧, 故由定理 2.5.8, <span class="tex-math">\mathscr{F}</span> 预紧.(2 分)</p>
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
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>反证法. <span class="tex-math">d_0(f(u), f(c)) + d_0(f(s), f(c)) = d_0(f(u), f(s)) \Longrightarrow f(c)</span> 恰为 <span class="tex-math">f(u), f(s)</span> 中点, 同理 <span class="tex-math">f(c)</span> 也为 <span class="tex-math">f(u), f(t)</span> 中点, 矛盾!(5 分)</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>类似定理 2.7.11 的证明: 考虑 <span class="tex-math">f_j(x_i) = d(x_i, x_j)</span>.(3 分)<br />
则 <span class="tex-math">d_\infty(f(x_i), f(x_j)) = \max\limits_{1 \leqslant k \leqslant n} |f_k(x_i) - f_k(x_j)| = \max\limits_{1 \leqslant k \leqslant n} |d(x_i, x_k) - d(x_j, x_k)|</span>. 由 <span class="tex-math">|\cdot|</span> 的三角不等式, <span class="tex-math">d_\infty(f(x_i), f(x_j)) = d(x_i, x_j)</span>,(1 分)<br />
且 <span class="tex-math">k = i</span> 或 <span class="tex-math">j</span> 时等号成立, 故 <span class="tex-math">d_\infty(f(x_i), f(x_j)) \leqslant d(x_i, x_j)</span>, 即 <span class="tex-math">f</span> 是等距嵌入.(1 分)</p>
</dd>
</dl>
</div>

## Problem 8 (10 points)

<div class="exam-body" v-pre>
<p>Let <span class="tex-math">X</span> be compact Hausdorff topological space, and <span class="tex-math">f : X \to X</span> be a continuous map.<br />
Prove: there exsits a closed subset <span class="tex-math">A \subset X</span> so that <span class="tex-math">f(A) = A</span>.</p>
<p><span>[It seems to me that part of this problem is harder than others.]</span></p>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>证法 1.</span></dt>
<dd>
<p>归纳地定义 <span class="tex-math">A_0 = A, A_{n+1} = f(A_n) \neq \varnothing</span>, 则 <span class="tex-math">A \subset X \Longrightarrow A_{n+1} \subset A_n</span> 均为紧集, 且 <span class="tex-math">X</span> Hausdorff <span class="tex-math">\Longrightarrow A_n</span> 闭集. 考虑 <span class="tex-math">A = \displaystyle\bigcap_{n \in \mathbb{N}} A_n</span>,(5 分)<br />
则由推论 2.1.7, <span class="tex-math">A \neq \varnothing</span>.(1 分)<br />
下证 <span class="tex-math">f(A) = A</span> 为所求.<br />
一方面, <span class="tex-math">f(A) \subset \displaystyle\bigcap_{n \in \mathbb{N}} f(A_n) = \bigcap_{n \in \mathbb{N}} A_{n+1} = A</span>.(2 分)<br />
另一方面, <span class="tex-math">\forall y \in A, \forall n \in \mathbb{N}, y \in f_{n+1}(X) \Longleftrightarrow f^{-1}(y) \cap f_n(X)</span> 为非空闭集. 考虑 <span class="tex-math">f^{-1}(y) \supset f^{-1}(y) \cap A \supset \cdots \supset f^{-1}(y) \cap A_n \supset \cdots</span>. 则由推论 2.1.7, <span class="tex-math">f^{-1}(y) \cap A = \displaystyle\bigcap_{n \in \mathbb{N}} (f^{-1}(x) \cap A_n) \neq \varnothing \Longleftrightarrow \exists x \in A \text{ s.t. } f(x) = y</span>, 即 <span class="tex-math">A \subset f(A)</span>.(2 分)</p>
</dd>
<dt><span>证法 2.</span></dt>
<dd>
<p>考虑偏序集 <span class="tex-math">(\mathscr{J} = \{\varnothing \neq \text{闭子集}\, A \subset X : f(A) \subset A\}, \prec)</span>, 其中 <span class="tex-math">A_1 \prec A_2 \Longleftrightarrow A_1 \supset A_2</span>.(5 分)<br />
则由命题 2.1.6, <span class="tex-math">\forall</span> 全序子集 <span class="tex-math">\{A_\alpha\}_\alpha, \displaystyle\bigcap_\alpha A_\alpha \neq \varnothing</span>,(2 分)<br />
且 <span class="tex-math">f\left(\displaystyle\bigcap_\alpha A_\alpha\right) \subset \displaystyle\bigcap_\alpha f(A_\alpha) \subset \displaystyle\bigcap_\alpha A_\alpha</span>, 即 <span class="tex-math">\displaystyle\bigcap_\alpha A_\alpha</span> 为 <span class="tex-math">\{A_\alpha\}_\alpha</span> 上界.(1 分)<br />
故由 Zorn 引理, <span class="tex-math">\mathscr{J}</span> 有极大元 <span class="tex-math">B</span>. 若 <span class="tex-math">f(B) \subsetneq B</span>, 则 <span class="tex-math">\varnothing \neq f(f(B)) \subset f(B)</span> 为 Hausdorff 空间的紧子集, 故闭 <span class="tex-math">\Longrightarrow f(B) \in \mathscr{J}</span>, 且 <span class="tex-math">B \supset f(B)</span>, 与 <span class="tex-math">B</span> 极大性矛盾!<br />
故 <span class="tex-math">B = f(B)</span> 为所求.(2 分)</p>
</dd>
</dl>
</div>
