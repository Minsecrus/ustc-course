---
title: "2026 年春季学期复分析（H）期中试卷（英文班）及参考解答"
---

# 2026 年春季学期复分析（H）期中试卷（英文班）及参考解答

<div class="exam-links">

[试题](/math/complex-analysis/2026-spring-midterm-h) / [答案](/math/complex-analysis/2026-spring-midterm-h-answers) / **试题+答案** · [下载 PDF（75 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/complex-analysis/pdf/2026-spring-midterm-h-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/complex-analysis/latex/2026-spring-midterm-h/2026-spring-midterm-h.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>Let <span class="tex-math">f</span> be a holomorphic function in the open unit disk <span class="tex-math">D = \{z \in \mathbb{C} \mid |z| &lt; 1\}</span>. If <span class="tex-math">|f(z)| \equiv 1</span> for all <span class="tex-math">z \in D</span>, show that <span class="tex-math">f</span> is a constant function.</p>
<p><strong>【解答】</strong> By hypothesis, <span class="tex-math">|f(z)| = 1</span> everywhere in <span class="tex-math">D</span>. Since <span class="tex-math">f</span> is holomorphic on <span class="tex-math">D</span>, its modulus <span class="tex-math">|f(z)|</span> attains its local maximum (which is <span class="tex-math">1</span>) at any interior point in <span class="tex-math">D</span>. According to the Maximum Modulus Principle, if the modulus of a non-constant holomorphic function attains a maximum in the interior of a domain, the function must be constant.<span class="exam-errata">（勘误：此处应删去 non-constant，或改为 cannot attain a maximum）</span> Therefore, <span class="tex-math">f(z)</span> must be a constant function.</p>
<p><em>(Alternative proof: Since <span class="tex-math">|f|^2 = u^2 + v^2 = 1</span>, taking partial derivatives yields <span class="tex-math">uu_x + vv_x = 0</span> and <span class="tex-math">uu_y + vv_y = 0</span>. Applying the Cauchy-Riemann equations <span class="tex-math">u_x = v_y</span> and <span class="tex-math">u_y = -v_x</span>, we get <span class="tex-math">uu_x - vu_y = 0</span> and <span class="tex-math">vu_x + uu_y = 0</span>. Since <span class="tex-math">u^2 + v^2 = 1 \neq 0</span>, the only solution is <span class="tex-math">u_x = u_y = v_x = v_y = 0</span>, implying <span class="tex-math">f</span> is constant.)</em></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>Consider the polynomial <span class="tex-math">p(z) = z^7 - 5z^2 + 1</span>. Prove the following statements:</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">p(z)</span> has no roots on the circles <span class="tex-math">|z| = 1</span> and <span class="tex-math">|z| = 2</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">p(z)</span> has exactly <span class="tex-math">2</span> roots in the open region <span class="tex-math">|z| &lt; 1</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">p(z)</span> has no roots outside the closed region <span class="tex-math">|z| \le 2</span> (i.e., in the region <span class="tex-math">|z| &gt; 2</span>).</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><em>Prove <span class="tex-math">p</span> has no roots on <span class="tex-math">|z| = 1</span> and <span class="tex-math">|z| = 2</span>:</em></p>
<p>For <span class="tex-math">|z| = 1</span>: <span class="tex-math">|z^7 + 1| \le |z|^7 + 1 = 2</span>. However, <span class="tex-math">|-5z^2| = 5|z|^2 = 5</span>. Thus, <span class="tex-math">|p(z)| \ge |-5z^2| - |z^7 + 1| \ge 5 - 2 = 3 &gt; 0</span>. Hence, <span class="tex-math">p(z) \neq 0</span> on <span class="tex-math">|z| = 1</span>.</p>
<p>For <span class="tex-math">|z| = 2</span>: <span class="tex-math">|z^7| = 128</span>. And <span class="tex-math">|-5z^2 + 1| \le 5|z|^2 + 1 = 21</span>. Thus, <span class="tex-math">|p(z)| \ge |z^7| - |-5z^2 + 1| \ge 128 - 21 = 107 &gt; 0</span>. Hence, <span class="tex-math">p(z) \neq 0</span> on <span class="tex-math">|z| = 2</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><em>Prove <span class="tex-math">p</span> has exactly <span class="tex-math">2</span> roots in <span class="tex-math">|z| &lt; 1</span>:</em></p>
<p>Let <span class="tex-math">f(z) = -5z^2</span> and <span class="tex-math">g(z) = z^7 + 1</span>. On the boundary <span class="tex-math">|z| = 1</span>, we have <span class="tex-math">|f(z)| = 5</span> and <span class="tex-math">|g(z)| \le 2</span>. Since <span class="tex-math">|f(z)| &gt; |g(z)|</span> strictly on <span class="tex-math">|z| = 1</span>, by Rouché’s Theorem, <span class="tex-math">p(z) = f(z) + g(z)</span> and <span class="tex-math">f(z)</span> have the same number of zeros inside <span class="tex-math">|z| &lt; 1</span>. Since <span class="tex-math">f(z) = -5z^2</span> has exactly <span class="tex-math">2</span> zeros (counting multiplicity at <span class="tex-math">z = 0</span>) in <span class="tex-math">|z| &lt; 1</span>, <span class="tex-math">p(z)</span> also has exactly <span class="tex-math">2</span> roots in <span class="tex-math">|z| &lt; 1</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><em>Prove <span class="tex-math">p</span> has no roots outside <span class="tex-math">|z| \le 2</span>:</em></p>
<p>Let <span class="tex-math">F(z) = z^7</span> and <span class="tex-math">G(z) = -5z^2 + 1</span>. On <span class="tex-math">|z| = 2</span>, <span class="tex-math">|F(z)| = 128</span> and <span class="tex-math">|G(z)| \le 21</span>. Since <span class="tex-math">|F(z)| &gt; |G(z)|</span> on <span class="tex-math">|z| = 2</span>, Rouché’s Theorem implies <span class="tex-math">p(z) = F(z) + G(z)</span> has the same number of roots as <span class="tex-math">F(z)</span> in <span class="tex-math">|z| &lt; 2</span>. <span class="tex-math">F(z) = z^7</span> has <span class="tex-math">7</span> roots in <span class="tex-math">|z| &lt; 2</span>. Since <span class="tex-math">p(z)</span> is a degree <span class="tex-math">7</span> polynomial, all of its <span class="tex-math">7</span> roots must lie in <span class="tex-math">|z| &lt; 2</span>. Consequently, there are no roots in <span class="tex-math">|z| \ge 2</span>.</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>Calculate the following integral: <span class="tex-math tex-display">\int_{-\infty}^{+\infty} \frac{e^{-2\pi i x \xi}}{x^2 + a^2} \,\mathrm{d}x, \quad \xi \in \mathbb{R}.</span></p>
<p><strong>【解答】</strong> Without loss of generality, assume <span class="tex-math">a &gt; 0</span>. Consider the complex function <span class="tex-math">f(z) = \dfrac{e^{-2\pi i z \xi}}{z^2 + a^2}</span>, which has simple poles at <span class="tex-math">z = ai</span> and <span class="tex-math">z = -ai</span>.</p>
<p><strong>Case 1:</strong> <span class="tex-math">\xi &lt; 0</span>. We close the contour in the upper half-plane. Let <span class="tex-math">\Gamma_R</span> be the semi-circle of radius <span class="tex-math">R</span> in the upper half-plane. For <span class="tex-math">z = x + iy</span> with <span class="tex-math">y &gt; 0</span>, <span class="tex-math">|e^{-2\pi i z \xi}| = e^{2\pi y \xi} \le 1</span> since <span class="tex-math">\xi &lt; 0, y &gt; 0</span>. By Jordan’s Lemma, the integral over <span class="tex-math">\Gamma_R</span> vanishes as <span class="tex-math">R \to \infty</span>. The enclosed pole is <span class="tex-math">z = ai</span>. <span class="tex-math tex-display">\operatorname{Res}(f, ai) = \lim_{z \to ai} (z - ai)\frac{e^{-2\pi i z \xi}}{(z - ai)(z + ai)} = \frac{e^{2\pi a \xi}}{2ai}</span> Thus, <span class="tex-math">\int_{-\infty}^{\infty} f(x) \,\mathrm{d}x = 2\pi i \operatorname{Res}(f, ai) = \frac{\pi}{a} e^{2\pi a \xi} = \frac{\pi}{a} e^{-2\pi a |\xi|}</span>.</p>
<p><strong>Case 2:</strong> <span class="tex-math">\xi &gt; 0</span>. We close the contour in the lower half-plane (clockwise orientation). The enclosed pole is <span class="tex-math">z = -ai</span>. <span class="tex-math tex-display">\operatorname{Res}(f, -ai) = \frac{e^{-2\pi a \xi}}{-2ai}</span> Thus, <span class="tex-math">\int_{-\infty}^{\infty} f(x) \,\mathrm{d}x = -2\pi i \operatorname{Res}(f, -ai) = \frac{\pi}{a} e^{-2\pi a \xi} = \frac{\pi}{a} e^{-2\pi a |\xi|}</span>.</p>
<p><strong>Case 3:</strong> <span class="tex-math">\xi = 0</span>. The integral is elementary: <span class="tex-math">\int_{-\infty}^{\infty} \frac{1}{x^2 + a^2} \,\mathrm{d}x = \frac{\pi}{a}</span>.</p>
<p>In conclusion, for any <span class="tex-math">a \neq 0</span> and <span class="tex-math">\xi \in \mathbb{R}</span>, the integral is <span class="tex-math">\frac{\pi}{|a|} e^{-2\pi |a| |\xi|}</span>.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>Find all entire functions <span class="tex-math">f(z)</span> such that for all <span class="tex-math">z \in \mathbb{C}</span>, the following inequality holds: <span class="tex-math tex-display">|f(z)| \le |z|^3 \left(1 + |\operatorname{Re} z|^2\right).</span></p>
<p><strong>【解答】</strong> Since <span class="tex-math">|\operatorname{Re} z| \le |z|</span>, we have <span class="tex-math">|f(z)| \le |z|^3(1 + |z|^2) = |z|^3 + |z|^5</span>. By the Generalized Liouville’s Theorem, if an entire function grows at most like a polynomial of degree <span class="tex-math">5</span>, it must be a polynomial of degree at most <span class="tex-math">5</span>. Let <span class="tex-math">f(z) = c_0 + c_1 z + c_2 z^2 + c_3 z^3 + c_4 z^4 + c_5 z^5</span>.</p>
<p>As <span class="tex-math">z \to 0</span>, the bound <span class="tex-math">|f(z)| \le O(|z|^3)</span> implies <span class="tex-math">f(0) = f'(0) = f''(0) = 0</span>, hence <span class="tex-math">c_0 = c_1 = c_2 = 0</span>. So <span class="tex-math">f(z) = c_3 z^3 + c_4 z^4 + c_5 z^5</span>.</p>
<p>Now consider points on the imaginary axis, <span class="tex-math">z = iy</span> where <span class="tex-math">y \in \mathbb{R}</span>. For these points, <span class="tex-math">\operatorname{Re} z = 0</span>. The given inequality becomes: <span class="tex-math tex-display">|f(iy)| \le |iy|^3(1 + 0) = |y|^3 \implies |-ic_3 y^3 + c_4 y^4 + ic_5 y^5| \le |y|^3</span> Dividing by <span class="tex-math">|y|^3</span> for <span class="tex-math">y \neq 0</span>, we get <span class="tex-math">|-ic_3 + c_4 y + ic_5 y^2| \le 1</span> for all <span class="tex-math">y \in \mathbb{R}</span>. Taking <span class="tex-math">y \to \infty</span>, the left side will blow up unless <span class="tex-math">c_4 = 0</span> and <span class="tex-math">c_5 = 0</span>.</p>
<p>Therefore, <span class="tex-math">f(z) = c_3 z^3</span>. Substituting this back into the original condition: <span class="tex-math tex-display">|c_3 z^3| \le |z|^3(1 + |\operatorname{Re} z|^2) \implies |c_3| \le 1 + |\operatorname{Re} z|^2 \quad (\forall z \neq 0)</span> Setting <span class="tex-math">\operatorname{Re} z = 0</span> yields <span class="tex-math">|c_3| \le 1</span>. Hence, every such entire function is of the form <span class="tex-math">f(z) = cz^3</span>, where <span class="tex-math">c \in \mathbb{C}</span> and <span class="tex-math">|c| \le 1</span>.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>Consider the function <span class="tex-math">f(z)</span> defined by the following power series: <span class="tex-math tex-display">f(z) = \sum_{n=1}^{+\infty} \frac{z^n}{n^2 + n}.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>Give an explicit formula for <span class="tex-math">f(z)</span> in the domain <span class="tex-math">\{z \in \mathbb{C} \mid |z| &lt; 1\}</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>Find a point on the unit circle <span class="tex-math">\{z \in \mathbb{C} \mid |z| = 1\}</span> which is not a singularity of <span class="tex-math">f</span>.</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><em>Explicit formula:</em></p>
<p>Using partial fractions, <span class="tex-math">\frac{1}{n(n+1)} = \frac{1}{n} - \frac{1}{n+1}</span>. For <span class="tex-math">|z| &lt; 1</span>: <span class="tex-math tex-display">\begin{align*}
f(z) &amp;= \sum_{n=1}^{\infty} \frac{z^n}{n} - \sum_{n=1}^{\infty} \frac{z^n}{n+1} \\
     &amp;= -\log(1 - z) - \frac{1}{z}\sum_{n=1}^{\infty} \frac{z^{n+1}}{n+1} \\
     &amp;= -\log(1 - z) - \frac{1}{z}\bigl(-\log(1 - z) - z\bigr) \\
     &amp;= 1 + \left(1 - \frac{1}{z}\right)\log(1 - z)
\end{align*}</span> <span class="exam-errata">（勘误：上式末行系数符号有误，应为 <span class="tex-math">1+\left(\frac{1}{z}-1\right)\log(1-z)</span>）</span> where <span class="tex-math">\log</span> denotes the principal branch of the complex logarithm.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><em>Find a point on <span class="tex-math">|z| = 1</span> which is not singular:</em></p>
<p>The principal branch <span class="tex-math">\log(1 - z)</span> is singular (branch point) at <span class="tex-math">z = 1</span>. For any other point <span class="tex-math">z_0</span> on the unit circle <span class="tex-math">|z_0| = 1</span>, <span class="tex-math">z_0 \neq 1</span>, <span class="tex-math">1 - z_0</span> does not lie on the branch cut <span class="tex-math">(-\infty, 0]</span> of the principal logarithm. Thus, <span class="tex-math">f(z)</span> can be analytically continued to a neighborhood of <span class="tex-math">z_0</span>. For example, <span class="tex-math">z = -1</span> is not a singularity.</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>Prove that there does not exist a holomorphic function <span class="tex-math">f</span> on the open unit disk <span class="tex-math">\{z \in \mathbb{C} \mid |z| &lt; 1\}</span> that can be extended continuously to the unit circle, such that on the arc <span class="tex-math">\Gamma = \{e^{i\theta} \mid 0 \le \theta \le \varphi\}</span> (where <span class="tex-math">0 &lt; \varphi &lt; 2\pi</span>), it satisfies <span class="tex-math tex-display">f(z) = \frac{1}{z}.</span></p>
<p><strong>【解答】</strong> <em>(Using Analytic Continuation)</em></p>
<p>Assume for the sake of contradiction that such a function <span class="tex-math">f(z)</span> exists. Define an auxiliary function: <span class="tex-math tex-display">h(z) = zf(z) - 1</span> Since <span class="tex-math">f(z)</span> is holomorphic in <span class="tex-math">D</span> and continuous on <span class="tex-math">\overline{D}</span>, <span class="tex-math">h(z)</span> is also holomorphic in <span class="tex-math">D</span> and continuous on <span class="tex-math">\overline{D}</span>.</p>
<p>On the boundary arc <span class="tex-math">\Gamma = \{e^{i\theta} \mid 0 \le \theta \le \varphi\}</span>, we are given that <span class="tex-math">f(z) = \frac{1}{z}</span>. This means for all <span class="tex-math">z \in \Gamma</span>, <span class="tex-math">h(z) = z \cdot \frac{1}{z} - 1 = 0</span>.</p>
<p>Notice that <span class="tex-math">h(z) = 0</span> is purely real on <span class="tex-math">\Gamma</span>. By the <strong>Schwarz Reflection Principle</strong> (a method of analytic continuation across circular arcs), we can analytically continue <span class="tex-math">h</span> across <span class="tex-math">\Gamma</span> to the exterior of the disk by defining: <span class="tex-math tex-display">H(z) = \begin{cases}
h(z), &amp; |z| \le 1 \text{ (near } \Gamma\text{)} \\
\overline{h(1/\bar{z})}, &amp; |z| &gt; 1 \text{ (near } \Gamma\text{)}
\end{cases}</span> The extended function <span class="tex-math">H(z)</span> is holomorphic in an open domain <span class="tex-math">\Omega</span> containing <span class="tex-math">D \cup \Gamma^{\circ} \cup D^*</span>, where <span class="tex-math">\Gamma^{\circ}</span> is the open arc and <span class="tex-math">D^*</span> is the exterior region reflected across <span class="tex-math">\Gamma^{\circ}</span>.</p>
<p>Since <span class="tex-math">H(z) = 0</span> for all <span class="tex-math">z \in \Gamma^{\circ}</span>, and <span class="tex-math">\Gamma^{\circ}</span> contains an accumulation point inside the domain of holomorphy <span class="tex-math">\Omega</span>, we invoke the <strong>Identity Theorem</strong> for analytic functions. The theorem forces <span class="tex-math">H(z) \equiv 0</span> everywhere in <span class="tex-math">\Omega</span>.</p>
<p>Consequently, <span class="tex-math">h(z) \equiv 0</span> for all <span class="tex-math">z \in D</span>. This implies: <span class="tex-math tex-display">zf(z) - 1 = 0 \implies f(z) = \frac{1}{z} \quad \text{for all } z \in D \setminus \{0\}</span> However, the function <span class="tex-math">1/z</span> has a simple pole at <span class="tex-math">z = 0</span>, which directly contradicts our initial assumption that <span class="tex-math">f(z)</span> is holomorphic in the entire disk <span class="tex-math">D</span> (which includes the origin).</p>
<p>Therefore, no such holomorphic function <span class="tex-math">f</span> can exist.</p>
</dd>
</dl>
</div>
