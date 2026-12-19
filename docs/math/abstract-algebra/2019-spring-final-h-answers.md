---
title: "2019 年春季学期近世代数（H）期末试卷参考解答"
---

# 2019 年春季学期近世代数（H）期末试卷参考解答

<div class="exam-links">

[试题](/math/abstract-algebra/2019-spring-final-h) / **答案** / [试题+答案](/math/abstract-algebra/2019-spring-final-h-with-answers) · [下载 PDF（80 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/abstract-algebra/pdf/2019-spring-final-h-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/abstract-algebra/latex/2019-spring-final-h/2019-spring-final-h.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>(1) 若单群 <span class="tex-math">G</span> 满足 <span class="tex-math">|G|=24</span>，根据 Sylow 定理，<span class="tex-math">G</span> 的 Sylow 2-子群个数为 3 个，记为 <span class="tex-math">\{P_1,P_2,P_3\}</span>，考虑 <span class="tex-math">G</span> 在该集合上的共轭作用，诱导出非平凡群同态 <span class="tex-math">f:G\to S_3</span>，因此 <span class="tex-math">\operatorname{Ker}f</span> 是 <span class="tex-math">G</span> 的真正规子群，矛盾。</p>
<p>(2) 若单群 <span class="tex-math">G</span> 满足 <span class="tex-math">|G|=p^3q</span>.</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>若 <span class="tex-math">p&gt;q</span>，根据 Sylow 定理，<span class="tex-math">G</span> 的 Sylow <span class="tex-math">p</span>-子群个数为 1 个，矛盾。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>若 <span class="tex-math">p=q</span>，则 <span class="tex-math">G</span> 的中心非平凡，故 <span class="tex-math">G</span> 非单群。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>若 <span class="tex-math">p&lt;q</span>，根据 Sylow 定理，<span class="tex-math">G</span> 的 Sylow <span class="tex-math">p</span>-子群个数为 <span class="tex-math">q</span> 个，<span class="tex-math">G</span> 的 Sylow <span class="tex-math">q</span>-子群个数为 <span class="tex-math">p^2</span> 或 <span class="tex-math">p^3</span> 个。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>若 <span class="tex-math">G</span> 的 Sylow <span class="tex-math">q</span>-子群个数为 <span class="tex-math">p^3</span> 个，则 <span class="tex-math">q</span> 阶元有 <span class="tex-math">p^3(q-1)</span> 个，剩下的 <span class="tex-math">p^3</span> 个元素组成唯一的正规 Sylow <span class="tex-math">p</span>-子群。矛盾。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>若 <span class="tex-math">G</span> 的 Sylow <span class="tex-math">q</span>-子群个数为 <span class="tex-math">p^2</span> 个，则 <span class="tex-math">q\mid p^2-1</span>，<span class="tex-math">p\mid q-1</span>，那么 <span class="tex-math">q\mid p+1</span>，<span class="tex-math">p\mid q-1</span>，因此 <span class="tex-math">p=2</span>，<span class="tex-math">q=3</span>，化为第一问。</p>
</dd>
</dl>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>(1) 将生成关系改写为 <span class="tex-math tex-display">\begin{pmatrix}
n_1 &amp; &amp; &amp; \\
-n_2 &amp; n_2 &amp; &amp; \\
 &amp; -n_3 &amp; \ddots &amp; \\
 &amp; &amp; \ddots &amp; n_{r-1}\\
 &amp; &amp; &amp; -n_r
\end{pmatrix}
\begin{pmatrix} x_1\\ x_2\\ \vdots\\ x_{r-1}\\ x_r\end{pmatrix}=O.</span> 然后化为 Smith 标准形求不变因子即可，这里用行列式因子会更方便。矩阵秩为 <span class="tex-math">r-1</span>，所有群的秩为 1.</p>
<p>(2) <span class="tex-math">H_t\cong\mathbb{Z}_{36}^2\cong\mathbb{Z}_4^2\times\mathbb{Z}_9^2</span>. 因此 <span class="tex-math">\operatorname{Aut}(H_t)\cong\mathrm{GL}_2(\mathbb{Z}_{36})\cong\mathrm{GL}_2(\mathbb{Z}_4)\times\mathrm{GL}_2(\mathbb{Z}_9)</span>.</p>
<p>(3) <span class="tex-math">H\cong\mathbb{Z}\times\mathbb{Z}_{36}^2</span>， <span class="tex-math tex-display">\operatorname{Aut}(H)\cong
\begin{pmatrix}
\operatorname{Aut}(\mathbb{Z}) &amp; \\
\operatorname{Hom}_{\mathbb{Z}}(Z,H_t) &amp; \operatorname{Aut}(H_t)
\end{pmatrix}
\cong
\begin{pmatrix}
\mathbb{Z}_2 &amp; \\
\mathbb{Z}_4^2\times\mathbb{Z}_9^2 &amp; \mathrm{GL}_2(\mathbb{Z}_4)\times\mathrm{GL}_2(\mathbb{Z}_9)
\end{pmatrix}.</span></p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>可以用 <span class="tex-math">V</span> 的一组基（必须要求基本身是全序集）来表示 <span class="tex-math">X</span> 中的元素，但表示方式不唯一。这里用 <span class="tex-math">A=(v_1,v_2,\cdots,v_n)</span> 表示 <span class="tex-math">X</span> 中元素 <span class="tex-math">(V_0,V_1,\cdots,V_n)</span> 使得 <span class="tex-math">V_i=\operatorname{span}\{v_1,v_2,\cdots,v_i\}</span>.</p>
<p>(1) 可逆上三角矩阵。</p>
<p>(2) 略</p>
<p>(3) 答案是全体置换矩阵表示的 <span class="tex-math">X</span> 中元素。它们在群 <span class="tex-math">T_n(F)</span> 作用下的不同轨道的证明略去。下面给出一种 <span class="tex-math">X</span> 在哪个轨道中元素的算法：</p>
<p>找出 <span class="tex-math">A</span> 的第一列最后一个非零元，不妨设这个非零元为 1，设它在第 <span class="tex-math">i_1</span> 行，则利用列变换把 <span class="tex-math">A</span> 的第 <span class="tex-math">i\,(i&gt;1)</span> 列的第 <span class="tex-math">i_1</span> 个元素变为 0，记为 <span class="tex-math">A_1</span>（这么做表达的元素仍为 <span class="tex-math">(V_0,V_1,\cdots,V_n)</span>），找出 <span class="tex-math">A_1</span> 的第二列的最后一个非零元，不妨设这个非零元为 1，设它在第 <span class="tex-math">i_2\,(i_2\neq i_1)</span> 行，则利用列变换把 <span class="tex-math">A</span> 的第 <span class="tex-math">i\,(i&gt;2)</span> 列 <span class="tex-math">i_2</span> 个元素变为 0，记为 <span class="tex-math">A_2</span>，依次做下去，直到结束。则 <span class="tex-math">(V_0,V_1,\cdots,V_n)</span> 与 <span class="tex-math">(e_{i_1},e_{i_2},\cdots)</span> 在同一轨道。</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>(1) 略</p>
<p>(2) 取两边可逆元（即行列式值属于 <span class="tex-math">R^{\times}</span>）再说明满射即可。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>(1)(2) 略</p>
<p>(3)(4) <span class="tex-math">\sum_{g\in G}\lambda_g g\in Z(\mathbb{C}[G])\Leftrightarrow</span> 对任意的 <span class="tex-math">h\in G</span>，<span class="tex-math">h\sum_{g\in G}\lambda_g gh^{-1}=\sum_{g\in G}\lambda_g g</span>.</p>
<p>左边 <span class="tex-math">=\sum_{g\in G}\lambda_g(hgh^{-1})=\sum_{g\in G}\lambda_{h^{-1}gh}g</span>，所以 <span class="tex-math">\lambda_{h^{-1}gh}=\lambda_g</span>.</p>
<p>即 <span class="tex-math">\lambda_{g_1}=\lambda_{g_2}\Leftrightarrow g_1</span> 与 <span class="tex-math">g_2</span> 在同一个共轭类。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>(1) <span class="tex-math">f</span> 不可约当且仅当在 <span class="tex-math">\mathbb{Z}</span> 上无根，而它的根只可能为 <span class="tex-math">\pm1,\pm2,\pm4</span>.</p>
<p>(2) 对于 <span class="tex-math">f(x)=x^3+px+q</span> 来说，<span class="tex-math">D(f)=-4p^3-27q^2=-464</span>.</p>
<p><span class="tex-math">D(f)&lt;0\Leftrightarrow\mathrm{Gal}(f)\cong S_3\Leftrightarrow f</span> 有只有一个实根.</p>
<p>(3) <span class="tex-math">\mathbb{Q}(\alpha_i)</span><span class="tex-math">\mathbb{Q}(\sqrt{D(f)})=\mathbb{Q}(\sqrt{-29})</span></p>
<p>(4) 不会，不可约多项式不同时，域扩张不一定不同构。</p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>由于 <span class="tex-math">F_{3^2}</span> 的所有元素均满足 <span class="tex-math">x(x^8-1)=x^{3^2}-x=0</span>，所以 <span class="tex-math">x^{3^2}-x</span> 分解为 <span class="tex-math">F_3</span> 上所有一次、二次不可约多项式的乘积。 <span class="tex-math tex-display">x^8-1=(x+1)(x-1)(x^2+1)(x^2+x-1)(x^2-x-1).</span> 由于 <span class="tex-math">x^{20}-1\mid x^{80}-1\mid x^{3^4}-1</span><span class="exam-errata">（勘误：原文末项作 <span class="tex-math">x^{3^4}-1</span>，应为 <span class="tex-math">x^{3^4}-x</span>）</span>，所以 <span class="tex-math">x^{20}-1</span> 分解为一些 <span class="tex-math">F_3</span> 上一些一次、二次、四次不可约多项式的乘积。而 <span class="tex-math">(x^{20}-1,x^8-1)=x^4-1=(x+1)(x-1)(x^2+1)</span>，所以 <span class="tex-math">x^{20}-1</span> 的其他因子均为 4 次不可约多项式。 <span class="tex-math tex-display">\begin{align*}
x^{20}-1&amp;=(x^{10}-1)(x^{10}+1)=(x^5-1)(x^5+1)(x^2+1)(x^8-x^6+x^4-x^2+1)\\
&amp;=(x-1)(x^4+x^3+x^2+x+1)(x+1)(x^4-x^3+x^2-x+1)(x^2+1)\\
&amp;\qquad\cdot(x^4+x^3-x+1)(x^4-x^3+x+1).
\end{align*}</span> <span class="tex-math">x^8-x^6+x^4-x^2+1=(x^4+x^3-x-1)(x^4-x^3+x-1)</span><span class="exam-errata">（勘误：常数项符号有误，正确分解为 <span class="tex-math">(x^4+x^3-x+1)(x^4-x^3+x+1)</span>）</span>的分解可能有些复杂，需要点计算量。</p>
</dd>
</dl>
</div>
