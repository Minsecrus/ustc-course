---
title: "2016 年春季学期实分析（H）期中试卷及参考解答"
---

# 2016 年春季学期实分析（H）期中试卷及参考解答

<div class="exam-links">

[试题](/math/real-analysis/2016-spring-midterm-h) / [答案](/math/real-analysis/2016-spring-midterm-h-answers) / **试题+答案** · [下载 PDF（87 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/real-analysis/pdf/2016-spring-midterm-h-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/real-analysis/latex/2016-spring-midterm-h/2016-spring-midterm-h.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">f_n</span> 是一列 <span class="tex-math">\mathbb{R}</span> 上的可测函数，对任意 <span class="tex-math">x \in \mathbb{R}</span>，若数列 <span class="tex-math">\{f_n(x)\}</span> 发散，则称 <span class="tex-math">x</span> 为 <span class="tex-math">f_n</span> 的发散点。证明：<span class="tex-math">f_n</span> 的发散点集可测。</p>
<p><strong>【解答】</strong> <strong>证法一</strong>：注意到，对任意固定的 <span class="tex-math">x</span>，数列 <span class="tex-math">\{f_n(x)\}</span> 收敛 <span class="tex-math">\Leftrightarrow \forall \epsilon &gt; 0,\ \exists N,\ \forall m, n &gt; N,\ |f_n(x) - f_m(x)| &lt; \epsilon</span>。所以 <span class="tex-math">\{f_n(x)\}</span> 发散 <span class="tex-math">\Leftrightarrow \exists \epsilon &gt; 0,\ \forall N,\ \exists m, n &gt; N,\ |f_n(x) - f_m(x)| \ge \epsilon</span>。这也等价于 <span class="tex-math">\exists k \in \mathbb{N},\ \forall N,\ \exists m, n &gt; N,\ |f_n(x) - f_m(x)| \ge \frac{1}{k}</span>。</p>
<p>所以发散点集是 <span class="tex-math tex-display">\bigcup_{k=1}^\infty \bigcap_{N=1}^\infty \bigcup_{m,n=N+1}^\infty \left\{x : |f_n(x) - f_m(x)| \ge \frac{1}{k}\right\}.</span> 而全体 <span class="tex-math">f_n</span> 可测，那么集合 <span class="tex-math">\left\{x : |f_n(x) - f_m(x)| \ge \frac{1}{k}\right\}</span> 可测。而可测集的可列交、并仍可测，所以 <span class="tex-math">f_n</span> 的发散点集可测。</p>
<p><strong>证法二</strong>：注意到 <span class="tex-math">f_n</span> 可测，则 <span class="tex-math">\limsup_n f_n(x),\ \liminf_n f_n(x)</span> 可测，于是 <span class="tex-math">g(x) := \limsup_n f_n(x) - \liminf_n f_n(x)</span> 可测。而对固定的 <span class="tex-math">x</span>，<span class="tex-math">\{f_n(x)\}</span> 发散 <span class="tex-math">\Leftrightarrow \limsup_n f_n(x) \ne \liminf_n f_n(x)</span>。那么所求的发散点集即为 <span class="tex-math tex-display">\left\{x : \limsup_n f_n(x) \ne \liminf_n f_n(x)\right\} = \{x : g(x) \ne 0\}.</span> 据 <span class="tex-math">g</span> 可测知，发散点集是可测的。证毕。 <span class="tex-math">\square</span></p>
<p><strong>注</strong>若将“发散”理解为“发散到无穷”，则扣 10 分。若“发散到无穷”的点集也有地方写错了，那么扣分在 15 分左右。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">E_1 \subseteq E_2 \subseteq \cdots \subseteq \mathbb{R}</span>，<span class="tex-math">E := \bigcup_{k=1}^\infty E_k</span> 是有界集合，证明： <span class="tex-math tex-display">m^*(E) = \lim_{k\to\infty} m^*(E_k).</span></p>
<p><strong>【解答】</strong> <strong>证明</strong>：先证明一个引理（等测包的存在性）</p>
<p><strong>引理</strong>设 <span class="tex-math">E \subseteq \mathbb{R}^d</span> 测度有限，那么存在 <span class="tex-math">G_\delta</span>-集 <span class="tex-math">G</span>，使得 <span class="tex-math">m^*(E) = m(G)</span>。</p>
<p>注意到对任意 <span class="tex-math">k</span>，存在包含 <span class="tex-math">E</span> 的开集 <span class="tex-math">G_k</span>，使得 <span class="tex-math">m(G_k) \le m^*(E) + \frac{1}{k}</span>。令 <span class="tex-math">G = \bigcap_{k=1}^\infty G_k</span>，则 <span class="tex-math">E \subseteq G</span> 且 <span class="tex-math">m^*(E) = m(G)</span>。引理证毕。</p>
<p>回到原题，对任一 <span class="tex-math">E_k</span>，作其等测包 <span class="tex-math">B_k</span>，<span class="tex-math">m^*(E_k) = m(B_k)</span>。于是 <span class="tex-math tex-display">\begin{align*}
\lim_k m^*(E_k) &amp;\le m^*(E) = m^*\!\left(\liminf_k E_k\right) \le m\!\left(\liminf_k B_k\right) \\
&amp;\le \liminf_k m(B_k) = \liminf_k m^*(E_k) \le \limsup_k m^*(E_k).
\end{align*}</span> 而 <span class="tex-math">\bigcup_k E_k</span> 有界，<span class="tex-math">m^*(E_k)</span> 单调，所以 <span class="tex-math">\lim_k m^*(E_k)</span> 存在且有限。从而上面的不等式中，不等号都要变成等号，这样也就证明了结论。 <span class="tex-math">\square</span></p>
<p><strong>注</strong>只用一列开集 <span class="tex-math">O_k</span> 覆盖 <span class="tex-math">E_k</span> 是不能同时做到 <span class="tex-math">m^*(O_k) \le m(E_k) + \frac{\epsilon}{2^k}</span> 与 <span class="tex-math">\{O_k\}</span> 单调上升的。如果出现了类似这样的错误，那么扣分较严重，例如，扣 14 分。只做到“<span class="tex-math">\ge</span>”，得 3–4 分。只做了可测的情形，得 1–3 分。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">\{f_n\}</span> 在 <span class="tex-math">[0, 1]</span> 上 a.e. 收敛于 <span class="tex-math">f</span>，且对某个 <span class="tex-math">r &gt; 0</span> 和任意 <span class="tex-math">n</span>，均有 <span class="tex-math">\int_0^1 |f_n|^r\,\mathrm{d}x \le M &lt; \infty</span>。证明：<span class="tex-math">\forall p \in (0, r),\ \|f_n - f\|_p \to 0</span>。</p>
<p><strong>【解答】</strong> <strong>证明</strong>：据 Egorov 定理，<span class="tex-math">\forall \epsilon &gt; 0,\ \exists A_\epsilon \subseteq [0, 1]</span>。在 <span class="tex-math">A_\epsilon</span> 上 <span class="tex-math">f_n</span> 一致收敛于 <span class="tex-math">f</span>，并且 <span class="tex-math">m([0, 1] - A_\epsilon) &lt; \epsilon</span>。</p>
<p>一方面，<span class="tex-math">A_\epsilon</span> 上，据一致收敛定义，<span class="tex-math">\forall \delta &gt; 0,\ \exists N,\ n &gt; N,\ |f_n(x) - f(x)| &lt; \delta</span>。于是就有 <span class="tex-math tex-display">\int_{A_\epsilon} |f_n - f|^p\,\mathrm{d}x \le m(A_\epsilon)\delta^p \le \delta^p.</span> 另一方面，据 Hölder 不等式， <span class="tex-math tex-display">\int_{[0,1]-A_\epsilon} |f_n - f|^p\,\mathrm{d}x \le \left(\int_{[0,1]-A_\epsilon} |f_n - f|^r\,\mathrm{d}x\right)^{\frac{p}{r}} \cdot \left(\int_{[0,1]-A_\epsilon} 1\,\mathrm{d}x\right)^{\frac{r-p}{r}} \le \epsilon^{\frac{r-p}{p}} \left(\int_0^1 2^r(|f_n|^r + |f|^r)\,\mathrm{d}x\right)</span> <span class="exam-errata">（勘误：上式右端 <span class="tex-math">\epsilon</span> 的指数应为 <span class="tex-math">\frac{r-p}{r}</span>，且积分项整体漏写幂次 <span class="tex-math">\frac{p}{r}</span>）</span></p>
<p>据 Fatou 引理， <span class="tex-math tex-display">\int_0^1 |f|^r\,\mathrm{d}x \le \liminf_n \int_0^1 |f_n|^r\,\mathrm{d}x \le M.</span> 所以 <span class="tex-math tex-display">\int_{[0,1]-A_\epsilon} |f_n - f|^p\,\mathrm{d}x \le \epsilon^{\frac{r-p}{r}} 2^p (2M)^{\frac{p}{r}}.</span> 分别让 <span class="tex-math">\delta, \epsilon</span> 趋于 <span class="tex-math">0</span>，就得到 <span class="tex-math">\|f_n - f\|_p \to 0</span>。 <span class="tex-math">\square</span></p>
<p><strong>注</strong>此题不能只用收敛定理，只用收敛定理的，扣分在 12 分以上，因为根本做不出来。如果用推广控制收敛定理，但仅是欠证 <span class="tex-math">\|f_n\|_p \to \|f\|_p</span> 的，扣 8 分。此题不能证到 <span class="tex-math">\|f_n - f\|_r \to 0</span>，凡是以此命题为目标的，扣分在 12 分或 15 分以上。此题第二部分在 <span class="tex-math">A_\epsilon</span> 补集上的积分估计不允许用积分的绝对连续性，因为绝对连续性里面的小量不是“一致的”，犯了这个错误的，扣 5 分左右。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">\{f_n\}, f</span> 可测，且 <span class="tex-math tex-display">\forall \epsilon &gt; 0,\ \lim_n m\{x : |f_n(x) - f(x)| \ge \epsilon\} = 0.</span> 证明：<span class="tex-math">\{f_n\}</span> 存在子列 a.e. 收敛到 <span class="tex-math">f</span>。</p>
<p><strong>【解答】</strong> <strong>证明</strong>：据题设知，<span class="tex-math">\forall n</span> 存在子列 <span class="tex-math">\{k_n\}</span>，使得 <span class="tex-math tex-display">m\left\{x : |f_{k_n}(x) - f(x)| \ge \frac{1}{n}\right\} \le \frac{1}{2^n}.</span> 记上述集合为 <span class="tex-math">E_n</span>，那么就有 <span class="tex-math">\sum_n m(E_n) &lt; \infty</span>，据 Borel-Cantelli 引理，<span class="tex-math">m(\limsup_n E_n) = 0</span>。由第一题可知该集合就是 <span class="tex-math">f_{k_n}</span> 不收敛到 <span class="tex-math">f</span> 的点集，从而 <span class="tex-math">f_{k_n} \to f,\ \text{a.e.}</span> 证毕。 <span class="tex-math">\square</span></p>
<p><strong>注</strong>此题还有一种做法，与证明 Vitali 收敛定理类似，对 <span class="tex-math">M &gt; 0</span>，令 <span class="tex-math">\Psi_M(x) = \operatorname{sgn}(x)\min\{|x|, M\}</span>，去证明 <span class="tex-math">\|\Psi_M(f_n) - \Psi_M(f)\|_1 \to 0</span>，这样就存在子列 a.e. 收敛，再让 <span class="tex-math">M</span> 跑遍全体正整数，用对角线法则取个子列即可。这样类似的做法只有一位同学做到了，值得表扬。另外，此题没取子列的，扣分在 17 分以上。此题取子列角标混乱、不统一的（注意证明过程里面子列的所有下标始终是跟着 <span class="tex-math">n</span> 变的），扣 6–8 分。子列取错的，扣 12–15 分。此题不收敛点上限集角标写错的，扣 3–5 分。直接证明 <span class="tex-math">L^1</span> 收敛的，扣 16 分以上，因为根本做不到。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>叙述 Egorov 定理，并说明为什么 <span class="tex-math">m(E) = \infty</span> 时不对。</p>
<p><strong>【解答】</strong> <strong>证明</strong>：设 <span class="tex-math">m(E) &lt; \infty</span>，<span class="tex-math">f_n, f</span> 可测，且 <span class="tex-math">f_n \to f,\ \text{a.e.}</span> 那么 <span class="tex-math">\forall \delta</span>，存在集合 <span class="tex-math">A_\delta \subset E</span>，使得 <span class="tex-math">f_n</span> 在该集合上一致收敛到 <span class="tex-math">f</span>，而且 <span class="tex-math">m(E - A_\delta) &lt; \delta</span>。叙述正确，得 10 分，把挖去的集合写成零测集，扣掉一半。</p>
<p><strong>反例</strong>：例如 <span class="tex-math">f_n = \chi_{[n, +\infty)},\ f_n = \chi_{[n, n+1]},\ f_n = \chi_{[0, n]}</span> 等等，必须加以说明，否则扣分。</p>
</dd>
</dl>
</div>
