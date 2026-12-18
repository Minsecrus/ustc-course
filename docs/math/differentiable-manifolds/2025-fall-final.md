---
title: "2025 年秋季学期微分流形期末试卷"
---

# 2025 年秋季学期微分流形期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differentiable-manifolds/pdf/2025-fall-final.pdf) · [⬇️ 下载 PDF（55 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/differentiable-manifolds/pdf/2025-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differentiable-manifolds/latex/2025-fall-final/2025-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differentiable-manifolds/raw/2025-fall-final.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">i : \mathbb{T}^2 = S^1 \times S^1 \hookrightarrow \mathbb{R}^4</span> 是如下典范嵌入 <span class="tex-math tex-display">i(\theta^1, \theta^2) = (x^1, x^2, x^3, x^4) := (\cos\theta^1, \sin\theta^1, \cos\theta^2, \sin\theta^2).</span> 设 <span class="tex-math">g : \mathbb{R}^4 \to \mathbb{R}^3</span> 是映射 <span class="tex-math tex-display">g : \mathbb{R}^4 \to \mathbb{R}^3, \quad (x^1, x^2, x^3, x^4) \mapsto (x^1(2 + x^3), x^2(2 + x^3), x^4).</span></p>
<p>(1) 对于任意 <span class="tex-math">p = (x^1, x^2, x^3, x^4) \in \mathbb{T}^2</span>，给出 <span class="tex-math">\operatorname{Im}(di)_p</span> 的一组基.</p>
<p>(2) 给出 <span class="tex-math">dg</span> 的矩阵.</p>
<p>(3) 证明映射 <span class="tex-math">f = g \circ i : \mathbb{T}^2 \to \mathbb{R}^3</span> 是否为单射?</p>
<p>(4) 给出 <span class="tex-math">df</span> 的矩阵.</p>
<p>(5) 证明映射 <span class="tex-math">f = g \circ i</span> 是否为浸入? 是否为嵌入?</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（18 分）将单位球面 <span class="tex-math">S^3</span> 与范数为 <span class="tex-math">1</span> 的四元数的集合等同起来. 即 <span class="tex-math tex-display">\{(a, b, c, d) \in S^3\} \cong \{q = a + bi + cj + dk \in \mathbb{H} : |q| = 1\}.</span> 利用四元数乘法，<span class="tex-math">S^3</span> 是一个 Lie 群.</p>
<p>(1) 分别给出 Lie 群 <span class="tex-math">S^3</span> 的单位元 <span class="tex-math">e</span>；<span class="tex-math">q = (a, b, c, d) \in S^3</span> 的逆元 <span class="tex-math">q^{-1}</span>；乘积 <span class="tex-math">q_1 q_2</span>，其中 <span class="tex-math">q_1 = (0, 0, 1, 0)</span>，<span class="tex-math">q_2 = (0, 0, 0, 1)</span>.</p>
<p>(2) <span class="tex-math">T_e S^3</span> 有一组基 <span class="tex-math">\{e_1 = (0, 1, 0, 0),\, e_2 = (0, 0, 1, 0),\, e_3 = (0, 0, 0, 1)\}</span>. 求对应的左不变向量场在 <span class="tex-math">q = (a, b, c, d) \in S^3</span> 处的取值 <span class="tex-math">\widetilde{e}_i(q),\ i = 1, 2, 3</span>.</p>
<p>(3) 求 Lie 括号 <span class="tex-math">[\widetilde{e}_1, \widetilde{e}_2]</span>，<span class="tex-math">[\widetilde{e}_2, \widetilde{e}_3]</span>，<span class="tex-math">[\widetilde{e}_3, \widetilde{e}_1]</span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（18 分）设 <span class="tex-math tex-display">\omega = \frac{1}{(x^2 + y^2 + z^2)^{\frac{3}{2}}}(x\,dy \wedge dz - y\,dx \wedge dz + z\,dx \wedge dy) \in \Omega^2(\mathbb{R}^3 - \{(0, 0, 0)\}).</span> (1) 计算 <span class="tex-math">d\omega</span>. (2) 计算积分 <span class="tex-math">\int_M \omega</span>. (3) 计算积分 <span class="tex-math">\int_N \omega</span>. 其中 <span class="tex-math tex-display">M = \{(x, y, z) \in \mathbb{R}^3 \mid x^2 + y^2 + z^2 = 2026\}, \quad
  N = \{(x, y, z) \in \mathbb{R}^3 \mid (x - 2026)^2 + y^2 + z^2 = 120\},</span> 并且 <span class="tex-math">M, N</span> 的定向都通过它作为其包含的内部球体的边界给出.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">n</span> 为正整数.</p>
<p>(1) 证明 <span class="tex-math">\rho : \mathbb{R}^{2n} \to \mathbb{R}^{2n},\ \rho(x) = -x</span> 是否保持定向?</p>
<p>(2) 求对径映射 <span class="tex-math">\rho : S^{2n} \to S^{2n},\ \rho(x) = -x</span> 的映射度.</p>
<p>(3) 证明对径映射 <span class="tex-math">\rho : S^{2n} \to S^{2n},\ \rho(x) = -x</span> 是否保持定向?</p>
<p>(4) 证明 <span class="tex-math">\mathbb{RP}^{2n}</span> 是不可定向的.</p>
<p>(5) 设光滑映射 <span class="tex-math">f : S^{2n} \to S^{2n}</span> 的映射度 <span class="tex-math">\deg(f) \neq -1</span>，证明 <span class="tex-math">f</span> 有至少一个不动点.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（24 分）设 <span class="tex-math">M</span> 是 <span class="tex-math">m \ge 2</span> 维连通的定向的紧光滑流形，<span class="tex-math">p \in M</span>.</p>
<p>(1) 设 <span class="tex-math">m = 2</span>. 利用 Mayer-Vietoris 序列比较 <span class="tex-math">H_{dR}^1(M - \{p\})</span> 与 <span class="tex-math">H_{dR}^1(M)</span>.</p>
<p>(2) 设 <span class="tex-math">m \ge 3</span>. 利用 Mayer-Vietoris 序列比较 <span class="tex-math">H_{dR}^{m-1}(M - \{p\})</span> 与 <span class="tex-math">H_{dR}^{m-1}(M)</span>.</p>
<p>(3) 设 <span class="tex-math">n \ge 2</span>. <span class="tex-math">p, q \in \mathbb{R}^n</span> 是不同的两点. 利用 Mayer-Vietoris 序列计算 <span class="tex-math">H_{dR}^{n-1}(\mathbb{R}^n - \{p, q\})</span>.</p>
<p>构造 <span class="tex-math">\mathbb{CP}^2 - \{[0:0:1]\}</span> 与 <span class="tex-math">\mathbb{CP}^1</span> 之间的同伦等价.</p>
</dd>
</dl>
</div>
