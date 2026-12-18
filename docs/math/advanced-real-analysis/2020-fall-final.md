---
title: "2020 年秋季学期高等实分析期末试卷"
---

# 2020 年秋季学期高等实分析期末试卷

<div class="exam-links">

[下载 PDF（54 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/advanced-real-analysis/pdf/2020-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/advanced-real-analysis/latex/2020-fall-final/2020-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<p><span> 授课教师：夏波<br />
教材：Folland实分析<br />
考试时间：2021年3月14日</span></p>
<div class="center">
<p><span><strong>中 国 科 学 技 术 大 学</strong></span><br />
<span><strong>2020-2021 秋季学期 <u>高等实分析</u> 期末试卷</strong></span></p>
</div>
<p><strong>注意：</strong>所有题目的解答要有<u>详细过程</u>，其中使用的定理或者命题需要注明。</p>
<p><strong>I.</strong> Assume <span class="tex-math">n</span> is a positive integer. Let <span class="tex-math">1 \le q_0 &lt; q_1 &lt; \infty</span> and <span class="tex-math">1 \le p &lt; \infty</span>. For each <span class="tex-math">t \in (0, 1)</span>, define the index <span class="tex-math">q_t</span> by <span class="tex-math tex-display">\frac{1}{q_t} = \frac{1-t}{q_0} + \frac{t}{q_1}.</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>Show that if <span class="tex-math">f \in L^{q_0}(\mathbb{R}^n) \cap L^{q_1}(\mathbb{R}^n)</span> then <span class="tex-math">f \in L^{q_t}(\mathbb{R}^n)</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>Show that if <span class="tex-math">f \in \mathrm{weak}\text{-}L^{q_0}(\mathbb{R}^n) \cap \mathrm{weak}\text{-}L^{q_1}(\mathbb{R}^n)</span> then <span class="tex-math">f \in L^{q_t}(\mathbb{R}^n)</span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>Using the result in the second item, show the following simple case of the Marcinkiewicz interpolation inequality. If <span class="tex-math">T</span> is a sublinear map from <span class="tex-math">L^p(\mathbb{R})</span> to the space of measurable functions on <span class="tex-math">\mathbb{R}^n</span> that is weak types <span class="tex-math">(p, q_0)</span> and <span class="tex-math">p, q_1</span>, then <span class="tex-math">T</span> is strong type <span class="tex-math">(p, q_t)</span>.</p>
</dd>
</dl>
<p><strong>II.</strong> Assume <span class="tex-math">1 \le p, q, r \le \infty</span> satisfy the relation <span class="tex-math">1 + \frac{1}{r} = \frac{1}{p} + \frac{1}{q}</span>.</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>In the non-endpoint case <span class="tex-math">p &gt; 1, q &gt; 1</span> and <span class="tex-math">r &lt; \infty</span>, prove the following assertion. If <span class="tex-math">f \in L^p(\mathbb{R}^n)</span> and <span class="tex-math">g \in \mathrm{weak}\text{-}L^q</span>, then <span class="tex-math">f * g \in L^r</span> and <span class="tex-math">\|f * g\|_{L^r(\mathbb{R}^n)} \le C_{pq} \|f\|_{L^p(\mathbb{R}^n)} [g]_q</span>. Here <span class="tex-math">C_{pq}</span> is independent of <span class="tex-math">f</span> and <span class="tex-math">g</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>In the endpoint case <span class="tex-math">p = 1</span> and <span class="tex-math">r = q &gt; 1</span>, prove the following assertion. If <span class="tex-math">f \in L^1(\mathbb{R}^n)</span> and <span class="tex-math">g \in \mathrm{weak}\text{-}L^q</span>, then <span class="tex-math">f * g \in \mathrm{weak}\text{-}L^q(\mathbb{R}^n)</span> and <span class="tex-math">[f * g]_q \le C_q \|f\|_{L^1(\mathbb{R}^n)} [g]_q</span>. Here <span class="tex-math">C_q</span> is independent of <span class="tex-math">f</span> and <span class="tex-math">g</span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>If <span class="tex-math">0 &lt; \alpha &lt; n</span>, define an operator <span class="tex-math">T_\alpha</span> on functions on <span class="tex-math">\mathbb{R}^n</span> by <span class="tex-math tex-display">T_\alpha f(x) := \int_{\mathbb{R}^n} \frac{1}{|x-y|^\alpha} f(y)\,dy.</span> Use the second item to show that <span class="tex-math">T_\alpha</span> is weak type <span class="tex-math">(1, n/\alpha)</span>.</p>
</dd>
</dl>
<p><strong>III.</strong> Complete the following computations or proofs.</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>Show that <span class="tex-math">\widehat{\chi}_{[-1,1]}(x) = \dfrac{\sin 2\pi x}{\pi x}</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>For each <span class="tex-math">k &gt; 0</span>, let <span class="tex-math">f_k(x) = \chi_{[-1,1]} * \chi_{[-k,k]}</span>.</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>Show that <span class="tex-math">f_k \in C_0(\mathbb{R})</span> by definition.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>Show that <span class="tex-math">\widehat{f_k}(x) = \dfrac{\sin 2\pi k x \sin 2\pi x}{(\pi x)^2}</span>. Prove that <span class="tex-math">\|\widehat{f_k}\|_{L^1(\mathbb{R})} \to \infty</span> as <span class="tex-math">k \to \infty</span>.</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>Let <span class="tex-math">f_k</span> be as in the second item, show <span class="tex-math tex-display">4k = \sum_{n \in \mathbb{Z}} f_k(n)</span> for any positive integer <span class="tex-math">k</span>.</p>
</dd>
</dl>
<p><strong>IV.</strong> We know that the Fourier transform maps Schwartz functions to be Schwartz functions. In this paragraph, we consider the analogous properties of Fourier transform on the circle <span class="tex-math">\mathbb{T} := \mathbb{R}/\mathbb{Z}</span>.</p>
<p>For <span class="tex-math">f \in L^1(\mathbb{T})</span>, we define its Fourier transform <span class="tex-math">\hat{f}</span> on <span class="tex-math">\mathbb{Z}</span>, by <span class="tex-math tex-display">\hat{f}(k) = \int_{\mathbb{T}} f(x) e^{-2\pi i k x}\,dx.</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>If <span class="tex-math">f \in C^1(\mathbb{T})</span>, show then <span class="tex-math tex-display">\hat{f}(k) = \mathcal{O}\left(\frac{1}{|k|}\right), \quad \text{as } |k| \to \infty.</span> Conclude from this that if <span class="tex-math">f \in L^1(\mathbb{T})</span>, then <span class="tex-math">\hat{f}(k) \to 0</span> as <span class="tex-math">|k| \to \infty</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>If <span class="tex-math">f \in C^\infty(\mathbb{T})</span>, show <span class="tex-math tex-display">\hat{f}(k) = \mathcal{O}\left(\frac{1}{|k|^n}\right) \quad \text{as } |k| \to \infty,</span> for any positive integer <span class="tex-math">n</span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>Let <span class="tex-math">f(z) := \frac{1}{1 - z/2}</span> be a function in the complex plane. If viewing <span class="tex-math">f</span> as a function on the circle, show that <span class="tex-math">\hat{f}(k)</span> decays exponentially as <span class="tex-math">|k| \to \infty</span>.</p>
</dd>
</dl>
<p><strong>V.</strong> Let <span class="tex-math">X = [0, 1]</span> be equipped with the Lebesgue measure.</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>For <span class="tex-math">n \in \mathbf{N}</span>, let <span class="tex-math">f_n(x) = \cos(2\pi n x)</span>. Then as <span class="tex-math">n</span> tends to infinity, <span class="tex-math">f_n \to 0</span> weakly in <span class="tex-math">L^2</span>, but it does not converge to <span class="tex-math">0</span> in measure.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>For <span class="tex-math">n \in \mathbf{N}</span>, let <span class="tex-math">g_n(x) = n \chi_{(0, 1/n]}(x)</span>. Then as <span class="tex-math">n</span> tends to infinity, <span class="tex-math">g_n</span> converges to <span class="tex-math">0</span> in measure, but it does not converges to <span class="tex-math">0</span> weakly in <span class="tex-math">L^p</span> for any <span class="tex-math">p &gt; 0</span>.</p>
</dd>
</dl>
</div>
