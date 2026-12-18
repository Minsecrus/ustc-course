---
title: "2023 年秋季学期微分流形期中试卷"
---

# 2023 年秋季学期微分流形期中试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differentiable-manifolds/pdf/2023-fall-midterm.pdf) · [⬇️ 下载 PDF（105 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/differentiable-manifolds/pdf/2023-fall-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differentiable-manifolds/latex/2023-fall-midterm/2023-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differentiable-manifolds/raw/2023-fall-midterm.pdf)

</div>

## 问题 1（每问 3 分，满分 30 分）

<div class="exam-body" v-pre>
<p>下面是讲义中一个定理及其证明的一部分：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/differentiable-manifolds/2023-fall-midterm-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><strong>证明</strong> ［将 <span class="tex-math">M</span> 嵌入欧氏空间］（或者任意赋予 <span class="tex-math">M</span> 一个黎曼度量 <span class="tex-math">\langle \cdot, \cdot \rangle</span>），从而在每个切空间 <span class="tex-math">T_p M</span> 上都给出一个内积。按照以下方式定义 <span class="tex-math">M</span> 上的<u>向量场</u> <span class="tex-math">\nabla f</span>（称为 <span class="tex-math">f</span> 关于该度量的梯度向量场）， <span class="tex-math tex-display">\langle \nabla f, X_p \rangle = df_p(X_p) = X_p(f), \qquad \forall X_p \in T_p M.</span> 因为 <span class="tex-math">f</span> 的<u>临界点</u>集合是闭集，可以找到一个不含临界点的开集 <span class="tex-math">U</span> 使得 <span class="tex-math">f^{-1}([a,b]) \subset U</span>。</p>
<p>因为 <span class="tex-math">f^{-1}([a,b])</span> 是紧集，</p>
<p>因为在 <span class="tex-math">U</span> 中有 <span class="tex-math">df \ne 0</span>，所以在 <span class="tex-math">U</span> 中有 <span class="tex-math">\nabla f \ne 0</span>，从而 <span class="tex-math tex-display">X := \frac{h}{\langle \nabla f, \nabla f \rangle} \nabla f</span> 是流形 <span class="tex-math">M</span> 上良好定义的紧支光滑向量场。 那么 <span class="tex-math">f</span> 的<u>拉回函数</u> <span class="tex-math">\varphi_t^* f</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>这段文字中标记了 7 个划线的词，即“正则值”，“微分同胚”，“向量场”，“临界点”，“紧支光滑鼓包函数”，“流”以及“拉回函数”。分别写出它们的定义。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明过程中标记了 3 个方框，分别是“将 <span class="tex-math">M</span> 嵌入欧氏空间”、“可取紧支光滑鼓包函数 <span class="tex-math">h</span> 使得 <span class="tex-math">\operatorname{supp}(h) \subset U</span> 且在 <span class="tex-math">f^{-1}([a,b])</span> 上有 <span class="tex-math">h=1</span>”以及“令 <span class="tex-math">\varphi_t</span> 为 <span class="tex-math">X</span> 生成的流”，它们为什么成立？分别写出它们背后所用的定理或命题的完整陈述。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>该证明过程中漏证了什么事情？<span>（写出即可得分，无需证明）</span></p>
</dd>
</dl>
</div>

## 问题 2（每问 2 分，满分 20 分）

<div class="exam-body" v-pre>
<p>判断题。请在以下正确的陈述前打勾，错误的陈述前打叉。</p>
<dl class="exam-list">
<dt><span>()</span></dt>
<dd>
<p>任意连通拓扑流形都是道路连通的。</p>
</dd>
<dt><span>()</span></dt>
<dd>
<p><span class="tex-math">\mathbb{RP}^2 \times \mathbb{RP}^2</span> 是可定向流形。</p>
</dd>
<dt><span>()</span></dt>
<dd>
<p>切丛 <span class="tex-math">TS^3</span> 微分同胚于 <span class="tex-math">S^3 \times \mathbb{R}^3</span>。</p>
</dd>
<dt><span>()</span></dt>
<dd>
<p>逆紧（proper）单射浸入是嵌入。</p>
</dd>
<dt><span>()</span></dt>
<dd>
<p>若 <span class="tex-math">S \subset N</span> 是浸入子流形，<span class="tex-math">f : M \to N</span> 是光滑映射，且 <span class="tex-math">f(M) \subset S</span>，则 <span class="tex-math">f : M \to S</span> 是光滑映射。</p>
</dd>
<dt><span>()</span></dt>
<dd>
<p>设 <span class="tex-math">f : M \to M</span> 是光滑映射，则它的图 <span class="tex-math">\Gamma_f = \{(x, f(x)) \mid x \in M\}</span> 与对角线 <span class="tex-math">\Delta = \{(x, x) \mid x \in M\}</span> 横截相交当且仅当对于 <span class="tex-math">f</span> 的任意不动点 <span class="tex-math">p</span>，映射 <span class="tex-math">df_p</span> 的特征值都不是 <span class="tex-math">1</span>。</p>
</dd>
<dt><span>()</span></dt>
<dd>
<p>对于 <span class="tex-math">M</span> 的余维数为 <span class="tex-math">r</span> 的光滑子流形 <span class="tex-math">S</span>，一定存在光滑函数 <span class="tex-math">f \in M \to \mathbb{R}^r</span>（原文如此）使得 <span class="tex-math">0</span> 是 <span class="tex-math">f</span> 的正则值，且 <span class="tex-math">f^{-1}(0) = S</span>。</p>
</dd>
<dt><span>()</span></dt>
<dd>
<p>若 <span class="tex-math">m</span> 维光滑流形 <span class="tex-math">M</span> 上存在一个只有两个临界点的 Morse 函数，则 <span class="tex-math">M</span> 微分同胚于球面 <span class="tex-math">S^m</span>。</p>
</dd>
<dt><span>()</span></dt>
<dd>
<p>Lie 群 <span class="tex-math">G</span> 上的任意光滑向量场都是完备的。</p>
</dd>
<dt><span>()</span></dt>
<dd>
<p><span class="tex-math">m</span> 维紧致连通可交换 Lie 群一定同构于环群 <span class="tex-math">\mathbb{T}^m</span>。</p>
</dd>
<dt><span>()</span></dt>
<dd>
<p>流形 <span class="tex-math">M</span> 上完备向量场的积分曲线映射 <span class="tex-math">\gamma : \mathbb{R}\to M</span> 一定是浸入。</p>
</dd>
</dl>
</div>

## 问题 3（15 分）

<div class="exam-body" v-pre>
<p>记 <span class="tex-math">\mathcal{H}</span> 为所有 <span class="tex-math">2 \times 2</span> 复 Hermitian 矩阵（即满足 <span class="tex-math">\overline{A}^T = A</span>）组成的线性空间。对于任意实数 <span class="tex-math">\lambda_1, \lambda_2</span>，令 <span class="tex-math tex-display">\mathcal{M}_{\lambda_1, \lambda_2} = \{A \in \mathcal{H} \mid A \text{ 的特征值是 } \lambda_1, \lambda_2\}.</span> 下设 <span class="tex-math">\lambda_1 &lt; \lambda_2</span>。记 <span class="tex-math">F : \mathcal{H} \to \mathbb{R}^2</span> 为 <span class="tex-math">F(A) = (\operatorname{tr}(A), \det A)</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 <span class="tex-math">\mathcal{H}</span> 是一个光滑流形，并求其维数。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>利用映射 <span class="tex-math">F</span>，证明 <span class="tex-math">\mathcal{M}_{\lambda_1, \lambda_2}</span> 是一个光滑流形，并求其维数。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathcal{M}_{\lambda_1, \lambda_2}</span> 在对角阵 <span class="tex-math">D_{\lambda_1, \lambda_2} = \begin{pmatrix} \lambda_1 &amp; 0 \\ 0 &amp; \lambda_2 \end{pmatrix}</span> 处的切空间（并写成 <span class="tex-math">\mathcal{H}</span> 的子空间的形式）。</p>
</dd>
</dl>
</div>

## 问题 4（10 分）

<div class="exam-body" v-pre>
<p>考虑 <span class="tex-math">\mathbb{R}^3</span> 的两个向量场 <span class="tex-math tex-display">X = y \frac{\partial}{\partial y}, \qquad Y = \frac{\partial}{\partial x} + 2y \frac{\partial}{\partial z}.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>计算 <span class="tex-math">[X, Y]</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">f</span> 是 <span class="tex-math">\mathbb{R}^3</span> 上的光滑函数，且 <span class="tex-math">Xf = Yf = 0</span>。求证：<span class="tex-math">f</span> 是常数。</p>
</dd>
</dl>
</div>

## 问题 5（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">M</span> 是嵌入 <span class="tex-math">\mathbb{R}^N</span> 的 <span class="tex-math">k</span> 维光滑流形。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>写出 Sard 定理的完整表述。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求证：对于 <span class="tex-math">d &lt; N - k</span>，<span class="tex-math">\mathbb{R}^N</span> 中存在跟 <span class="tex-math">M</span> 不相交的 <span class="tex-math">d</span> 维仿射子空间。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>当 <span class="tex-math">d = N - k</span> 时结论成立吗？证明或者举出反例。</p>
</dd>
</dl>
</div>

## 问题 6（15 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>写出光滑流形上单位分解的定义。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：任意紧流形 <span class="tex-math">M</span> 上都存在光滑向量场 <span class="tex-math">X</span>，它在任意开集上都不恒为 <span class="tex-math">0</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>去掉上述结论中的紧性条件，即证明任意流形 <span class="tex-math">M</span> 上都存在光滑向量场 <span class="tex-math">X</span>，它在任意开集上都不恒为 <span class="tex-math">0</span>。</p>
</dd>
</dl>
</div>

## 问题 7（20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">G, H</span> 是连通李群，其 Lie 代数分别是 <span class="tex-math">\mathfrak{g}</span> 和 <span class="tex-math">\mathfrak{h}</span>，<span class="tex-math">\varphi : G \to H</span> 是 Lie 群同态。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：若 <span class="tex-math">d\varphi : \mathfrak{g} \to \mathfrak{h}</span> 是满射，则 <span class="tex-math">\varphi</span> 是满射。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>举出例子：<span class="tex-math">d\varphi : \mathfrak{g} \to \mathfrak{h}</span> 是双射，而 <span class="tex-math">\varphi</span> 不必是双射。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>证明：若 <span class="tex-math">d\varphi : \mathfrak{g} \to \mathfrak{h}</span> 是双射，则 <span class="tex-math">\varphi</span> 是复叠映射（即：任意 <span class="tex-math">h \in H</span>，存在 <span class="tex-math">h</span> 的开邻域 <span class="tex-math">V_h</span> 以及每个 <span class="tex-math">g \in \varphi^{-1}(h)</span> 的开邻域 <span class="tex-math">U_g</span>，使得所有这些 <span class="tex-math">U_g</span> 两两不交，且每个 <span class="tex-math">\varphi|_{U_g} : U_g \to V_h</span> 是同胚）。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>在证明 (1) 的过程中，哪个条件是多余的？</p>
</dd>
</dl>
</div>

## 问题 8（10 分）

<div class="exam-body" v-pre>
<p>证明：对于任意 <span class="tex-math">m</span> 维光滑紧流形 <span class="tex-math">M</span>，存在光滑映射 <span class="tex-math">\phi : M \to \mathbb{R}^{2m-1}</span>，它在有限个点之外是浸入。</p>
</div>
