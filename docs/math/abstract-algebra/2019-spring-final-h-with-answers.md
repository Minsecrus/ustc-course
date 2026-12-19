---
title: "2019 年春季学期近世代数（H）期末试卷及参考解答"
---

# 2019 年春季学期近世代数（H）期末试卷及参考解答

<div class="exam-links">

[试题](/math/abstract-algebra/2019-spring-final-h) / [答案](/math/abstract-algebra/2019-spring-final-h-answers) / **试题+答案** · [下载 PDF（96 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/abstract-algebra/pdf/2019-spring-final-h-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/abstract-algebra/latex/2019-spring-final-h/2019-spring-final-h.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p><strong>（10分）</strong>证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>24 阶群非单。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">p^3q</span> 阶群非单，其中 <span class="tex-math">p,q</span> 为素数。</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 若单群 <span class="tex-math">G</span> 满足 <span class="tex-math">|G|=24</span>，根据 Sylow 定理，<span class="tex-math">G</span> 的 Sylow 2-子群个数为 3 个，记为 <span class="tex-math">\{P_1,P_2,P_3\}</span>，考虑 <span class="tex-math">G</span> 在该集合上的共轭作用，诱导出非平凡群同态 <span class="tex-math">f:G\to S_3</span>，因此 <span class="tex-math">\operatorname{Ker}f</span> 是 <span class="tex-math">G</span> 的真正规子群，矛盾。</p>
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
<p><strong>（15分）</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求群 <span class="tex-math tex-display">G_{n_1,\cdots,n_r}=\langle x_1,x_2,\cdots,x_r\mid \forall\,1\leqslant i,j\leqslant r,\ x_i+x_j=x_j+x_i,\ n_1x_1=n_2x_2=\cdots=n_rx_r\rangle</span> 的秩，不变因子以及初等因子，其中 <span class="tex-math">n_i</span> 为正整数。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>令 <span class="tex-math">H=G_{36,36,36}</span>，求 <span class="tex-math">\operatorname{Aut}H_t</span>，其中 <span class="tex-math">H_t</span> 为 <span class="tex-math">H</span> 的挠子群。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求 <span class="tex-math">\operatorname{Aut}H</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 将生成关系改写为 <span class="tex-math tex-display">\begin{pmatrix}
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
<p><strong>（15分）</strong>设 <span class="tex-math">V</span> 是域 <span class="tex-math">F</span> 上的 <span class="tex-math">n</span> 维列向量空间。令 <span class="tex-math tex-display">X=\{(V_0,V_1,\cdots,V_n)\mid V_0\subseteq V_1\subseteq\cdots\subseteq V_n=V,\ \dim V_i=i\},</span> 定义 <span class="tex-math">\mathrm{GL}_n(F)</span> 在 <span class="tex-math">X</span> 上的作用为 <span class="tex-math">A\cdot(V_0,V_1,\cdots,V_n)=(AV_0,AV_1,\cdots,AV_n)</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">(W_0,W_1,\cdots,W_n)</span> 的稳定子群，其中 <span class="tex-math">W_i=\operatorname{span}\{e_1,\cdots,e_i\}</span>，<span class="tex-math">e_i</span> 为在 <span class="tex-math">i</span> 处为 1，其余为 0 的列向量。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明 <span class="tex-math">\mathrm{GL}_n(F)</span> 在 <span class="tex-math">X</span> 上作用可迁。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求出 <span class="tex-math">T_n(F)</span> 在 <span class="tex-math">X</span> 上作用的轨道的代表元系，其中 <span class="tex-math">T_n(F)</span> 为对角线元全为 1 的上三角矩阵全体。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 可以用 <span class="tex-math">V</span> 的一组基（必须要求基本身是全序集）来表示 <span class="tex-math">X</span> 中的元素，但表示方式不唯一。这里用 <span class="tex-math">A=(v_1,v_2,\cdots,v_n)</span> 表示 <span class="tex-math">X</span> 中元素 <span class="tex-math">(V_0,V_1,\cdots,V_n)</span> 使得 <span class="tex-math">V_i=\operatorname{span}\{v_1,v_2,\cdots,v_i\}</span>.</p>
<p>(1) 可逆上三角矩阵。</p>
<p>(2) 略</p>
<p>(3) 答案是全体置换矩阵表示的 <span class="tex-math">X</span> 中元素。它们在群 <span class="tex-math">T_n(F)</span> 作用下的不同轨道的证明略去。下面给出一种 <span class="tex-math">X</span> 在哪个轨道中元素的算法：</p>
<p>找出 <span class="tex-math">A</span> 的第一列最后一个非零元，不妨设这个非零元为 1，设它在第 <span class="tex-math">i_1</span> 行，则利用列变换把 <span class="tex-math">A</span> 的第 <span class="tex-math">i\,(i&gt;1)</span> 列的第 <span class="tex-math">i_1</span> 个元素变为 0，记为 <span class="tex-math">A_1</span>（这么做表达的元素仍为 <span class="tex-math">(V_0,V_1,\cdots,V_n)</span>），找出 <span class="tex-math">A_1</span> 的第二列的最后一个非零元，不妨设这个非零元为 1，设它在第 <span class="tex-math">i_2\,(i_2\neq i_1)</span> 行，则利用列变换把 <span class="tex-math">A</span> 的第 <span class="tex-math">i\,(i&gt;2)</span> 列 <span class="tex-math">i_2</span> 个元素变为 0，记为 <span class="tex-math">A_2</span>，依次做下去，直到结束。则 <span class="tex-math">(V_0,V_1,\cdots,V_n)</span> 与 <span class="tex-math">(e_{i_1},e_{i_2},\cdots)</span> 在同一轨道。</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p><strong>（10分）</strong>令 <span class="tex-math">I_1,I_2,\cdots,I_r</span> 为环 <span class="tex-math">R</span> 的理想。定义映射 <span class="tex-math tex-display">\begin{gather*}
\varphi\colon M_n(R/(I_1\cap I_2\cap\cdots\cap I_r))\to M_n(R/I_1)\times\cdots\times M_n(R/I_r),\\
(a_{ij}+I_1\cap I_2\cap\cdots\cap I_r)_{n\times n}\mapsto((a_{ij}+I_1)_{n\times n},\cdots,(a_{ij}+I_r)_{n\times n}).
\end{gather*}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 <span class="tex-math">\varphi</span> 为环的单同态，并且 <span class="tex-math">\varphi</span> 为环同构当且仅当 <span class="tex-math">I_i+I_j=R</span>，<span class="tex-math">\forall\,1\leqslant i\neq j\leqslant r</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">I_1\cap I_2=0</span>，<span class="tex-math">I_1+I_2=R</span>，则 <span class="tex-math">\mathrm{GL}_n(R)\cong\mathrm{GL}_n(R/I_1)\times\mathrm{GL}_n(R/I_2)</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 略</p>
<p>(2) 取两边可逆元（即行列式值属于 <span class="tex-math">R^{\times}</span>）再说明满射即可。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p><strong>（20分）</strong>设 <span class="tex-math">R</span> 是含有单位元 1 的环，<span class="tex-math">G</span> 为群。令 <span class="tex-math tex-display">R[G]=\{\Sigma_{g\in G}\lambda_g g\mid \lambda_g\in R,\ \text{仅有有限个}\ \lambda_g\neq0\}.</span> 在 <span class="tex-math">R[G]</span> 上定义运算如下 <span class="tex-math tex-display">\begin{gather*}
\Sigma_{g\in G}\lambda_g g+\Sigma_{g\in G}\mu_g g=\Sigma_{g\in G}(\lambda_g+\mu_g)g,\\
\Sigma_{g\in G}\lambda_g g\cdot\Sigma_{g\in G}\mu_g g=\Sigma_{g\in G}v_g g\quad\text{其中}\ v_g=\Sigma_{g=g'g''}\lambda_{g'}\mu_{g''}.
\end{gather*}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明在上述运算下 <span class="tex-math">(R[G],+,\cdot)</span> 成为一个含幺环。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明 <span class="tex-math">R[G]</span> 为交换环当且仅当 <span class="tex-math">R</span> 为交换环且 <span class="tex-math">G</span> 为 Abel 群。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathbb{C}[S_3]</span> 的中心 <span class="tex-math">Z(\mathbb{C}[S_3])</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>试阐述对一般的有限群 <span class="tex-math">G</span>，<span class="tex-math">Z(\mathbb{C}[G])</span> 与 <span class="tex-math">G</span> 的共轭类之间的关系。</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1)(2) 略</p>
<p>(3)(4) <span class="tex-math">\sum_{g\in G}\lambda_g g\in Z(\mathbb{C}[G])\Leftrightarrow</span> 对任意的 <span class="tex-math">h\in G</span>，<span class="tex-math">h\sum_{g\in G}\lambda_g gh^{-1}=\sum_{g\in G}\lambda_g g</span>.</p>
<p>左边 <span class="tex-math">=\sum_{g\in G}\lambda_g(hgh^{-1})=\sum_{g\in G}\lambda_{h^{-1}gh}g</span>，所以 <span class="tex-math">\lambda_{h^{-1}gh}=\lambda_g</span>.</p>
<p>即 <span class="tex-math">\lambda_{g_1}=\lambda_{g_2}\Leftrightarrow g_1</span> 与 <span class="tex-math">g_2</span> 在同一个共轭类。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p><strong>（20分）</strong>令 <span class="tex-math">f(x)=x^3+2x+4</span>. 设 <span class="tex-math">E</span> 为 <span class="tex-math">f(x)</span> 在 <span class="tex-math">\mathbb{Q}</span> 上的分裂域。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 <span class="tex-math">f(x)\in\mathbb{Q}[x]</span> 不可约。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">\alpha_1,\alpha_2,\alpha_3</span> 为 <span class="tex-math">f</span> 的三个根，求 <span class="tex-math">D(f)=(\alpha_1-\alpha_2)^2(\alpha_2-\alpha_3)^2(\alpha_3-\alpha_1)^2</span>，并求 <span class="tex-math">\mathrm{Gal}(f)</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求 <span class="tex-math">E/\mathbb{Q}</span> 的中间域。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>证明存在无穷多个互不同构的三次 Galois 扩张 <span class="tex-math">K/\mathbb{Q}</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) <span class="tex-math">f</span> 不可约当且仅当在 <span class="tex-math">\mathbb{Z}</span> 上无根，而它的根只可能为 <span class="tex-math">\pm1,\pm2,\pm4</span>.</p>
<p>(2) 对于 <span class="tex-math">f(x)=x^3+px+q</span> 来说，<span class="tex-math">D(f)=-4p^3-27q^2=-464</span>.</p>
<p><span class="tex-math">D(f)&lt;0\Leftrightarrow\mathrm{Gal}(f)\cong S_3\Leftrightarrow f</span> 有只有一个实根.</p>
<p>(3) <span class="tex-math">\mathbb{Q}(\alpha_i)</span><span class="tex-math">\mathbb{Q}(\sqrt{D(f)})=\mathbb{Q}(\sqrt{-29})</span></p>
<p>(4) 不会，不可约多项式不同时，域扩张不一定不同构。</p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p><strong>（10分）</strong>将 <span class="tex-math">x^8-1,\ x^{20}-1\in F_3[x]</span> 分解为不可约多项式的乘积。</p>
<p><strong>【解答】</strong> 由于 <span class="tex-math">F_{3^2}</span> 的所有元素均满足 <span class="tex-math">x(x^8-1)=x^{3^2}-x=0</span>，所以 <span class="tex-math">x^{3^2}-x</span> 分解为 <span class="tex-math">F_3</span> 上所有一次、二次不可约多项式的乘积。 <span class="tex-math tex-display">x^8-1=(x+1)(x-1)(x^2+1)(x^2+x-1)(x^2-x-1).</span> 由于 <span class="tex-math">x^{20}-1\mid x^{80}-1\mid x^{3^4}-1</span><span class="exam-errata">（勘误：原文末项作 <span class="tex-math">x^{3^4}-1</span>，应为 <span class="tex-math">x^{3^4}-x</span>）</span>，所以 <span class="tex-math">x^{20}-1</span> 分解为一些 <span class="tex-math">F_3</span> 上一些一次、二次、四次不可约多项式的乘积。而 <span class="tex-math">(x^{20}-1,x^8-1)=x^4-1=(x+1)(x-1)(x^2+1)</span>，所以 <span class="tex-math">x^{20}-1</span> 的其他因子均为 4 次不可约多项式。 <span class="tex-math tex-display">\begin{align*}
x^{20}-1&amp;=(x^{10}-1)(x^{10}+1)=(x^5-1)(x^5+1)(x^2+1)(x^8-x^6+x^4-x^2+1)\\
&amp;=(x-1)(x^4+x^3+x^2+x+1)(x+1)(x^4-x^3+x^2-x+1)(x^2+1)\\
&amp;\qquad\cdot(x^4+x^3-x+1)(x^4-x^3+x+1).
\end{align*}</span> <span class="tex-math">x^8-x^6+x^4-x^2+1=(x^4+x^3-x-1)(x^4-x^3+x-1)</span><span class="exam-errata">（勘误：常数项符号有误，正确分解为 <span class="tex-math">(x^4+x^3-x+1)(x^4-x^3+x+1)</span>）</span>的分解可能有些复杂，需要点计算量。</p>
</dd>
</dl>
</div>
