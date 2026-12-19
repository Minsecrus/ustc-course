---
title: "2015 年秋季学期泛函分析（H）期中试卷及参考解答"
---

# 2015 年秋季学期泛函分析（H）期中试卷及参考解答

<div class="exam-links">

[试题](/math/functional-analysis/2015-fall-midterm-h) / [答案](/math/functional-analysis/2015-fall-midterm-h-answers) / **试题+答案** · [下载 PDF（75 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/functional-analysis/pdf/2015-fall-midterm-h-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/functional-analysis/latex/2015-fall-midterm-h/2015-fall-midterm-h.tex)

</div>

## 1. (20’)

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><u><strong>You only need to answer 4 out of the 5 parts for this problem.</strong></u></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>Check the four problems you want to be graded.</p>
</dd>
</dl>
<dl class="exam-list">
<dt><span><span class="tex-math">\square</span></span></dt>
<dd>
<p>We call a function <span class="tex-math">p : X \to \mathbb{R}</span> on a topological vector space <span class="tex-math">X</span> a <u>seminorm</u> if …</p>
<p><strong>【解答】</strong> for any <span class="tex-math">x, y \in X</span> and all scalars <span class="tex-math">\alpha</span>, one has <span class="tex-math tex-display">p(x + y) \le p(x) + p(y) \quad\text{and}\quad p(\alpha x) = |\alpha| p(x).</span></p>
</dd>
<dt><span><span class="tex-math">\square</span></span></dt>
<dd>
<p>We say a subset <span class="tex-math">E</span> in a topological vector space <span class="tex-math">X</span> is <u>bounded</u> if …</p>
<p><strong>【解答】</strong> for any neighborhood <span class="tex-math">U</span> of <span class="tex-math">0</span> in <span class="tex-math">X</span>, there exists <span class="tex-math">s &gt; 0</span> such that <span class="tex-math">E \subset tU</span> for all <span class="tex-math">t &gt; s</span>.</p>
</dd>
<dt><span><span class="tex-math">\square</span></span></dt>
<dd>
<p>A family <span class="tex-math">\Lambda = \{L_\alpha\}</span> of continuous linear operators from a topological vector space <span class="tex-math">X</span> to a topological vector space <span class="tex-math">Y</span> is said to be <u>equicontinuous</u> if …</p>
<p><strong>【解答】</strong> for any neighborhood <span class="tex-math">V</span> of <span class="tex-math">0</span> in <span class="tex-math">Y</span>, one can find a neighborhood <span class="tex-math">U</span> of <span class="tex-math">0</span> in <span class="tex-math">X</span> so that <span class="tex-math">L_\alpha(U) \subset V</span> for any <span class="tex-math">L_\alpha \in \Lambda</span>.</p>
</dd>
<dt><span><span class="tex-math">\square</span></span></dt>
<dd>
<p>The <u>weak <span class="tex-math">\ast</span> topology</u> on the dual space <span class="tex-math">X^*</span> of a topological vector space <span class="tex-math">X</span> is defined to be …</p>
<p><strong>【解答】</strong> the weakest topology on <span class="tex-math">X^*</span> so that for any <span class="tex-math">x \in X</span>, the map <span class="tex-math">ev_x : X^* \to \mathbb{F},\ L \mapsto L(x)</span> is continuous.</p>
</dd>
<dt><span><span class="tex-math">\square</span></span></dt>
<dd>
<p>The <u>annihilator</u> of a vector subspace <span class="tex-math">M</span> in a Banach space <span class="tex-math">X</span> is defined to be the set …</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">M^\perp = \{x^* \in X^* \mid \langle x, x^* \rangle = 0,\ \forall x \in M\}.</span></p>
</dd>
</dl>
</div>

## 2. (20’)

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><u><strong>You only need to answer 4 out of the 5 parts for this problem.</strong></u></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>Check the four problems you want to be graded.</p>
</dd>
</dl>
<p>［Write down the statement of the following theorems］</p>
<dl class="exam-list">
<dt><span><span class="tex-math">\square</span></span></dt>
<dd>
<p>The Hahn-Banach theorem:</p>
<p><strong>【解答】</strong> Let <span class="tex-math">X</span> be a real vector space, <span class="tex-math">p : X \to \mathbb{R}</span> a quasi-seminorm. Suppose <span class="tex-math">Y \subset X</span> is a subspace, and <span class="tex-math">l : Y \to \mathbb{R}</span> is a linear functional on <span class="tex-math">Y</span> that is dominated by <span class="tex-math">p</span>. Then there exists a linear functional <span class="tex-math">L : X \to \mathbb{R}</span> on <span class="tex-math">X</span> that extends <span class="tex-math">l</span> and is dominated by <span class="tex-math">p</span>.</p>
</dd>
<dt><span><span class="tex-math">\square</span></span></dt>
<dd>
<p>The closed graph theorem:</p>
<p><strong>【解答】</strong> Let <span class="tex-math">X, Y</span> be <span class="tex-math">F</span>-spaces, and <span class="tex-math">L : X \to Y</span> be a linear operator whose graph <span class="tex-math">\Gamma_L</span> is closed in <span class="tex-math">X \times Y</span>. Then <span class="tex-math">L</span> is continuous.</p>
</dd>
<dt><span><span class="tex-math">\square</span></span></dt>
<dd>
<p>The uniform boundedness principle:</p>
<p><strong>【解答】</strong> Let <span class="tex-math">X</span> be a Banach space, <span class="tex-math">Y</span> a normed vector space, and <span class="tex-math">\Lambda</span> a family of continuous linear operators from <span class="tex-math">X</span> to <span class="tex-math">Y</span>. Suppose the family <span class="tex-math">\Lambda</span> is pointwise bounded, i.e. for any <span class="tex-math">x \in X</span>, <span class="tex-math">\sup_{L \in \Lambda} \|Lx\| &lt; \infty</span>. Then there exists a constant <span class="tex-math">C</span> so that <span class="tex-math">\|L\| &lt; C</span> for any <span class="tex-math">L \in \Lambda</span>.</p>
</dd>
<dt><span><span class="tex-math">\square</span></span></dt>
<dd>
<p>The Banach-Alaoglu theorem:</p>
<p><strong>【解答】</strong> Let <span class="tex-math">X</span> be a topological vector space, and <span class="tex-math">V \subset X</span> a neighborhood of <span class="tex-math">0</span> in <span class="tex-math">X</span>. Then the polar set <span class="tex-math">K = \{L \in X^* \mid |Lx| \le 1,\ \forall x \in V\}</span> is compact in the weak-* topology.</p>
</dd>
<dt><span><span class="tex-math">\square</span></span></dt>
<dd>
<p>The Riesz representation theorem (for Hilbert space):</p>
<p><strong>【解答】</strong> Let <span class="tex-math">H</span> be a Hilbert space. Then for any <span class="tex-math">L \in H^*</span>, there exists a unique <span class="tex-math">y \in H</span> so that <span class="tex-math">Lx = (x, y)</span> for any <span class="tex-math">x \in H</span>.</p>
</dd>
</dl>
</div>

## 3. (20’)

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><u><strong>You only need to answer 4 out of the 5 parts for this problem.</strong></u></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>Check the four problems you want to be graded.</p>
</dd>
</dl>
<p>［For each of the following statements, write down an example］ <strong>(No detail is needed!)</strong></p>
<dl class="exam-list">
<dt><span><span class="tex-math">\square</span></span></dt>
<dd>
<p>A normed vector space which is not a Banach space.</p>
<p><strong>【解答】</strong> The set of all polynomials with the supremum norm or <span class="tex-math">C([0,1])</span> with the <span class="tex-math">L^1</span>-norm etc</p>
</dd>
<dt><span><span class="tex-math">\square</span></span></dt>
<dd>
<p>A linear functional that is not continuous.</p>
<p><strong>【解答】</strong> Let <span class="tex-math">X = C([0,1])</span> equipped with the <span class="tex-math">L^1</span>-norm, and let <span class="tex-math">L(f) = f(\frac{1}{2})</span>.</p>
</dd>
<dt><span><span class="tex-math">\square</span></span></dt>
<dd>
<p>A topological vector space that is not locally convex.</p>
<p><strong>【解答】</strong> <span class="tex-math">L^p([0,1])</span> (<span class="tex-math">0 &lt; p &lt; 1</span>), with metric <span class="tex-math">d(f, g) = \int_0^1 |f(x) - g(x)|^p \,\mathrm{d}x</span>.</p>
</dd>
<dt><span><span class="tex-math">\square</span></span></dt>
<dd>
<p>A Banach space whose closed unit ball contains no extreme points.</p>
<p><strong>【解答】</strong> <span class="tex-math">c_0 = \{x = (a_1, a_2, a_3, \ldots) \in l^\infty \mid \lim_{n \to \infty} a_n = 0\} \subset l^\infty</span>, equipped with the <span class="tex-math">l^\infty</span> norm.</p>
</dd>
<dt><span><span class="tex-math">\square</span></span></dt>
<dd>
<p>A separable Banach space whose dual space is not separable.</p>
<p><strong>【解答】</strong> <span class="tex-math">l^1 = \{x = (a_1, a_2, a_3, \ldots) \mid \sum_n a_n &lt; \infty\}</span><span class="exam-errata">（勘误：missing absolute value: <span class="tex-math">\sum_n |a_n| &lt; \infty</span>）</span>, equipped with the standard <span class="tex-math">l^1</span> norm.</p>
</dd>
</dl>
</div>

## Answer the following problems

<div class="exam-body" v-pre>
<p>[• <u><strong>You only need to answer 3 out of the following 4 problems!</strong></u>]<br />
<span>[</span>• 20 points each. Check the three problems you want to be graded!<span>]</span></p>
<dl class="exam-list">
<dt><span><span class="tex-math">\square</span> 4.</span></dt>
<dd>
<p>For any <span class="tex-math">f \in L^2(\mathbb{R})</span> we define <span class="tex-math">Lf</span> to be the function <span class="tex-math tex-display">(Lf)(x) = f(|x|).</span></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>Prove: <span class="tex-math">L \in \mathcal{L}(L^2(\mathbb{R}), L^2(\mathbb{R}))</span>.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>Find the operator norm <span class="tex-math">\|L\|</span>.</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>Find the kernel and the range of <span class="tex-math">L</span>.</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p>Find the adjoint <span class="tex-math">L^*</span>.</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">L</span> is well-defined because if <span class="tex-math">f \in L^2(\mathbb{R})</span>, i.e. <span class="tex-math">f</span> is a measurable function defined on <span class="tex-math">\mathbb{R}</span> so that <span class="tex-math">\int_{\mathbb{R}} |f(x)|^2 \,\mathrm{d}x &lt; \infty</span>, then <span class="tex-math">Lf</span> is again a measurable function on <span class="tex-math">\mathbb{R}</span>, and <span class="tex-math tex-display">\int_{\mathbb{R}} |(Lf)(x)|^2 \,\mathrm{d}x = \int_0^\infty |f(x)|^2 \,\mathrm{d}x + \int_{-\infty}^0 |f(-x)|^2 \,\mathrm{d}x = 2 \int_0^\infty |f(x)|^2 \,\mathrm{d}x &lt; \infty.</span> <span class="tex-math">L</span> is linear because for any <span class="tex-math">f, g \in L^2(\mathbb{R})</span> and any scalars <span class="tex-math">\alpha</span> and <span class="tex-math">\beta</span>, <span class="tex-math tex-display">L(\alpha f + \beta g)(x) = (\alpha f + \beta g)(|x|) = \alpha (Lf)(x) + \beta (Lg)(x).</span> <span class="tex-math">L</span> is continuous because it is bounded: for any <span class="tex-math">f \in L^2(\mathbb{R})</span>, <span class="tex-math tex-display">\|Lf\|_2 = \left(\int_{\mathbb{R}} |Lf(x)|^2 \,\mathrm{d}x\right)^{1/2} = \left(2 \int_0^\infty |f(x)|^2 \,\mathrm{d}x\right)^{1/2} \le \sqrt{2}\|f\|_2.</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>The last line above shows <span class="tex-math">\|L\| \le \sqrt{2}</span>. On the other hand, if we take <span class="tex-math">f_0</span> to be a square integrable function on <span class="tex-math">\mathbb{R}</span> that equals <span class="tex-math">0</span> for all <span class="tex-math">x &lt; 0</span>, then <span class="tex-math tex-display">\|Lf_0\|_2 = \left(\int_{\mathbb{R}} |Lf_0(x)|^2 \,\mathrm{d}x\right)^{1/2} = \left(2 \int_0^\infty |f_0(x)|^2 \,\mathrm{d}x\right)^{1/2} = \sqrt{2}\|f_0\|_2.</span> So <span class="tex-math">\|L\| \ge \sqrt{2}</span>. So <span class="tex-math">\|L\| = \sqrt{2}</span>.</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>The kernel of <span class="tex-math">L</span> consists of all the measurable and square integrable functions on <span class="tex-math">\mathbb{R}</span> which equals <span class="tex-math">0</span> for almost every <span class="tex-math">x &gt; 0</span>.</p>
<p>The range of <span class="tex-math">L</span> consists of all the even functions on <span class="tex-math">\mathbb{R}</span> that are measurable and square integrable.</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p>For any <span class="tex-math">f, g \in L^2(\mathbb{R})</span>, <span class="tex-math tex-display">\begin{align*}
  (Lf, g) &amp;= \int_{\mathbb{R}} Lf(x)\overline{g(x)}\,\mathrm{d}x = \int_0^\infty f(x)\overline{g(x)}\,\mathrm{d}x + \int_{-\infty}^0 f(-x)\overline{g(x)}\,\mathrm{d}x \\
  &amp;= \int_0^\infty f(x)\left(\overline{g(x) + g(-x)}\right)\,\mathrm{d}x = (f, L^* g).
\end{align*}</span> So the adjoint of <span class="tex-math">L</span> is <span class="tex-math tex-display">L^* g(x) = \begin{cases}
    g(x) + g(-x), &amp; x \ge 0, \\
    0, &amp; x &lt; 0.
  \end{cases}</span></p>
</dd>
</dl>
</dd>
<dt><span><span class="tex-math">\square</span> 5.</span></dt>
<dd>
<p>Prove the following statements:</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>Let <span class="tex-math">X</span> be a topological vector space and let <span class="tex-math">L : X \to \mathbb{R}</span> be a linear functional on <span class="tex-math">X</span>. Then <span class="tex-math">L</span> is continuous if and only if <span class="tex-math">\ker(L)</span> is closed.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>Any infinitely dimensional Fréchet space contains a subspace that is not closed.</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>If <span class="tex-math">L</span> is continuous, then <span class="tex-math">\ker(L) = L^{-1}(0)</span> is closed since <span class="tex-math">\{0\}</span> is closed in <span class="tex-math">\mathbb{R}</span>.</p>
<p>Conversely suppose <span class="tex-math">\ker(L)</span> is closed, then <span class="tex-math">X/\ker(L)</span> is a topological vector space. More over, the map <span class="tex-math tex-display">\tilde{L} : X/\ker(L) \to \mathbb{R}, \qquad [x] = x + \ker(L) \mapsto \tilde{L}([x]) = L(x)</span> is well-defined since <span class="tex-math tex-display">[x_1] = [x_2] \implies x_1 - x_2 \in \ker(L) \implies L(x_1) = L(x_2) \implies \tilde{L}([x_1]) = \tilde{L}([x_2]).</span> Obviously <span class="tex-math">\tilde{L}</span> is linear and surjective. It is also injective since <span class="tex-math tex-display">\tilde{L}([x]) = 0 \implies L(x) = 0 \implies x \in \ker(L) \implies [x] = 0 \in X/\ker(L).</span> So <span class="tex-math">\tilde{L}</span> is a linear isomorphism from <span class="tex-math">X/\ker(L)</span> to <span class="tex-math">\mathbb{R}</span>. So <span class="tex-math">\tilde{L}</span> is a homeomorphism, and in particular <span class="tex-math">\tilde{L}</span> is continuous. So <span class="tex-math">L</span> is continuous since it is the combination of continuous maps <span class="tex-math">L = \tilde{L} \circ \pi</span>, where <span class="tex-math">\pi</span> is the canonical projection: <span class="tex-math tex-display">L : X \xrightarrow{\pi} X/\mathbb{R}\xrightarrow{\tilde{L}} \mathbb{R}.</span> <span class="exam-errata">（勘误：<span class="tex-math">X/\mathbb{R}</span> should be <span class="tex-math">X/\ker(L)</span>）</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>Let <span class="tex-math">\{x_1, x_2, x_3, \cdots\}</span> be a countable sequence of linearly independent vectors in the given Fréchet space. Let <span class="tex-math">X_n = \operatorname{span}\{x_1, \cdots, x_n\}</span> and let <span class="tex-math">X = \bigcup_{n=1}^\infty X_n</span>. Then <span class="tex-math">X</span> is a vector subspace of the given Fréchet space. We claim that <span class="tex-math">X</span> is not closed. Suppose <span class="tex-math">X</span> is closed, then it is complete, and thus a complete metric space. But each <span class="tex-math">X_n</span> is a finite dimensional vector subspace of <span class="tex-math">X</span>, which has to be closed.</p>
<p>Claim: Each <span class="tex-math">X_n</span> contains no interior points, since if <span class="tex-math">X_n</span> contains an interior point <span class="tex-math">x_0</span>, then <span class="tex-math">0</span> is also an interior point of <span class="tex-math">X_n = X_n - x_0</span>. In other words, <span class="tex-math">X_n</span> contains a neighborhood of <span class="tex-math">0</span> in <span class="tex-math">X</span>. As a consequence, <span class="tex-math">X_n</span> contains the whole of <span class="tex-math">X</span> since any neighborhood of <span class="tex-math">0</span> is absorbing. This conflicts with the fact that <span class="tex-math">X_n</span> is finite dimensional while <span class="tex-math">X</span> is infinite dimensional.</p>
<p>Back to the proof. We see that <span class="tex-math">X = \cup_n X_n</span> is a countable union of nowhere dense subsets. So <span class="tex-math">X</span> is of first category. This conflicts with Baire’s category theorem since (if <span class="tex-math">X</span> is closed, then) <span class="tex-math">X</span> is a complete metric space.</p>
</dd>
</dl>
</dd>
<dt><span><span class="tex-math">\square</span> 6.</span></dt>
<dd>
<p>Prove the following statements:</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>Let <span class="tex-math">X, Y</span> be Banach spaces, and <span class="tex-math">L : X \to Y</span> is a continuous linear operator. Prove: If <span class="tex-math">x_n \xrightarrow{w} x</span>, then <span class="tex-math">Lx_n \xrightarrow{w} Lx</span>.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>In a Hilbert space <span class="tex-math">H</span>, a sequence <span class="tex-math">x_n</span> converges to <span class="tex-math">x</span> (in norm topology) if and only if <span class="tex-math">x_n \xrightarrow{w} x</span> and <span class="tex-math">\|x_n\| \to \|x\|</span>.</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>Since <span class="tex-math">L</span> is a continuous linear operator defined on the whole of <span class="tex-math">X</span>, <span class="tex-math">L^*</span> is well-defined on the whole of <span class="tex-math">Y^*</span>. In other words, for any <span class="tex-math">y^* \in Y^*</span>, we have <span class="tex-math">L^* y^* \in X^*</span>. So <span class="tex-math tex-display">\langle Lx_n, y^* \rangle = \langle x_n, L^* y^* \rangle \xrightarrow{n \to \infty} \langle x, L^* y^* \rangle = \langle Lx, y^* \rangle.</span> So <span class="tex-math">Lx_n \xrightarrow{w} Lx</span>.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>If <span class="tex-math">x_n \to x</span> in the norm topology, then <span class="tex-math">x_n \xrightarrow{w} x</span> since the norm topology is stronger than the weak topology, and <span class="tex-math">\|x_n\| \to \|x\|</span> since the norm function is continuous with respect to the norm topology.</p>
<p>Conversely, suppose <span class="tex-math">x_n \xrightarrow{w} x</span> and <span class="tex-math">\|x_n\| \to \|x\|</span>. Then <span class="tex-math">(x_n, x) \to (x, x) = \|x\|^2</span> since the function <span class="tex-math">L_x : H \to \mathbb{F},\ y \mapsto (y, x)</span> is a linear functional, and <span class="tex-math">(x, x_n) \to \|x\|^2</span> since <span class="tex-math">(x, x_n) = \overline{(x_n, x)}</span>. So we get <span class="tex-math tex-display">\|x_n - x\|^2 = (x_n - x, x_n - x) = \|x_n\|^2 - (x, x_n) - (x_n, x) + \|x\|^2 \xrightarrow{n \to \infty} 0.</span> So <span class="tex-math">x_n \to x</span> in norm topology.</p>
</dd>
</dl>
</dd>
<dt><span><span class="tex-math">\square</span> 7.</span></dt>
<dd>
<p>Let <span class="tex-math">X = l^\infty</span> be the Banach space of all bounded sequences <span class="tex-math">x = (a_1, a_2, a_3, \cdots)</span> of real numbers, with norm <span class="tex-math">\|x\| = \sup_n |a_n|</span>. Prove:</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>There exists <span class="tex-math">L \in X^*</span> with <span class="tex-math">\|L\| = 1</span> such that if <span class="tex-math">x = (a_1, a_2, a_3, \cdots) \in X</span> and <span class="tex-math">\lim a_n = a</span> exists, then <span class="tex-math">L(x) = a</span>.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>There is no sequence <span class="tex-math">y = (b_1, b_2, b_3, \cdots) \in l^1</span> such that <span class="tex-math">Lx = \sum_{n=1}^\infty a_n b_n</span> for all <span class="tex-math">x \in X</span>.</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>Let <span class="tex-math">Y \subset X</span> be the subset <span class="tex-math tex-display">Y = \left\{x = (a_1, a_2, a_3, \cdots) \in l^\infty \;\middle|\; \lim_{n \to \infty} a_n = a \text{ exists}\right\}.</span> Then <span class="tex-math">Y</span> is obviously a subspace of <span class="tex-math">X</span>. Define a linear functional <span class="tex-math">l</span> on <span class="tex-math">Y</span> by <span class="tex-math tex-display">l : Y \to \mathbb{F}, \qquad l((a_1, a_2, \cdots)) = \lim_{n \to \infty} a_n.</span> The linearity of <span class="tex-math">l</span> is also trivial to check. It is continuous since <span class="tex-math tex-display">|l(x)| = \left|\lim_{n \to \infty} a_n\right| \le \sup_n |a_n| = \|x\|.</span> Note that if we choose <span class="tex-math">x = (a, a, \cdots)</span> be the constant sequence, then <span class="tex-math">x \in Y</span>, <span class="tex-math">\|x\| = |a|</span> and <span class="tex-math">|l(x)| = |a|</span>. So as a continuous linear functional on <span class="tex-math">Y</span>, we have <span class="tex-math">\|l\| = 1</span>. By the Hahn-Banach theorem, there exists <span class="tex-math">L \in X^*</span> with <span class="tex-math">\|L\| = \|l\| = 1</span> that extends <span class="tex-math">l</span>, i.e. if <span class="tex-math">x = (a_1, a_2, a_3, \cdots) \in l^\infty</span> and <span class="tex-math">\lim a_n = a</span> exists, then <span class="tex-math">L(x) = a</span>.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>Suppose such a <span class="tex-math">y = (b_1, b_2, \cdots) \in l^1</span> exists. For each <span class="tex-math">k</span> we let <span class="tex-math">x_k = (0, \cdots, 0, 1, 0, \cdots)</span>, where <span class="tex-math">1</span> is at the <span class="tex-math">k</span>th entry and <span class="tex-math">0</span> is everywhere else. Then <span class="tex-math">x_k \in Y</span> and <span class="tex-math">l(x_k) = 0</span> for each <span class="tex-math">k</span>. So <span class="tex-math">Lx_k = 0</span>. But <span class="tex-math">Lx_k = \sum_n a_n b_n = b_k</span>. So <span class="tex-math">b_k = 0</span> for each <span class="tex-math">k</span>. So <span class="tex-math">y = (0, 0, \cdots)</span> and thus <span class="tex-math">Lx = 0</span> for each <span class="tex-math">x</span>. This contradicts with the fact that <span class="tex-math">\|L\| = 1</span>.</p>
</dd>
</dl>
</dd>
</dl>
</div>
