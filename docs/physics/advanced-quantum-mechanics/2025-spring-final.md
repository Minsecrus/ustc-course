---
title: "2025 年春季学期高等量子力学期末试卷"
---

# 2025 年春季学期高等量子力学期末试卷

<div class="exam-links">

**试题** / [答案](/physics/advanced-quantum-mechanics/2025-spring-final-answers) / [试题+答案](/physics/advanced-quantum-mechanics/2025-spring-final-with-answers) · [下载 PDF（75 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/advanced-quantum-mechanics/pdf/2025-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/advanced-quantum-mechanics/latex/2025-spring-final/2025-spring-final.tex)

</div>

## 1.（20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>利用 Lippmann-Schwinger（LS）方程，推导散射问题一阶近似的表达式，即 Born 近似下的表达式。（可以直接使用球面波形式的格林函数。）（6分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>如果利用布里渊-维格纳扰动论研究同样的问题，即从一个平面波出发给出球面波式的本征态，讨论所遇到的发散问题的严重程度。（提示：散射问题处于能量连续谱区域。）（7分）</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>如果采用推广的布里渊-维格纳扰动论（即半扰动论）来讨论上述问题，有可能避免发散问题吗？给出你的分析和理由。（7分）</p>
</dd>
</dl>
</div>

## 2.（20 分）

<div class="exam-body" v-pre>
<p>对于一个自旋为 <span class="tex-math">1/2</span> 的粒子，考虑其在二分量旋量空间中的自旋角动量。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>直接利用 Pauli 矩阵写出自旋算子的表示式。（5分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>在 <span class="tex-math">s_z</span> 的本征表象中，求出升算子与降算子的矩阵表示式。（6分）</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>什么是最高权态和最低权态？在上述表象中求出它们的矩阵表示式。（9分）</p>
</dd>
</dl>
</div>

## 3.（20 分）

<div class="exam-body" v-pre>
<p>考虑下述研究退相干的模型：中心系统由一个量子比特构成，环境由 <span class="tex-math">N</span> 个量子比特构成，总哈密顿量只包含两者之间的相互作用，即 <span class="tex-math">H = H_I = H_{IS} \otimes H_{I\mathcal{E}}</span>，其中 <span class="tex-math tex-display">\begin{align*}
H_{IS} &amp;= |\Uparrow\rangle\langle\Uparrow| - |\Downarrow\rangle\langle\Downarrow|, \\
H_{I\mathcal{E}} &amp;= \sum_{k=1}^{N} g_k \bigl(|\uparrow_k\rangle\langle\uparrow_k| - |\downarrow_k\rangle\langle\downarrow_k|\bigr).
\end{align*}</span> 我们考虑环境只有一个量子比特的情况，即 <span class="tex-math">N = 1</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>推导约化密度矩阵随时间演化的表示式。（9分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>将上述相互作用哈密顿量写为泡利矩阵的形式。（5分）</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>加入系统和环境的自身哈密顿量：<span class="tex-math">H_S = \omega_S \sigma_S^z</span>，<span class="tex-math">H_\mathcal{E} = \omega_\mathcal{E} \sigma_\mathcal{E}^z</span>，总哈密顿量为 <span class="tex-math">H = H_S + H_\mathcal{E} + H_I</span>。推导约化密度矩阵随时间演化的表示式。（6分）</p>
</dd>
</dl>
</div>

## 4.（20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明下述（被用于描述正电子的）平面波是 Dirac 方程的解，（10分） <span class="tex-math tex-display">\psi(x) = V(p)e^{ipx}, \qquad V^{(r)}(p) = \frac{-\gamma^\mu p_\mu + m}{\sqrt{2m(m+E)}} V^{(r)}(m,\bm{0}).</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>helicity 的定义是 <span class="tex-math">\hat{h} = \frac{1}{|\bm{p}|}\bm{p}\cdot\bm{S}</span>，其中，<span class="tex-math">\bm{p}</span> 是动量，<span class="tex-math">\bm{S}</span> 是四维旋量空间中的电子自旋算子。证明上述平面波是 helicity 的本征态，并求其本征值。（提示：将 <span class="tex-math">\bm{p}</span> 的方向设为 <span class="tex-math">z</span> 轴方向。）（10分）</p>
</dd>
</dl>
</div>

## 5.（20 分）

<div class="exam-body" v-pre>
<p>考虑外场中 Dirac 方程的定态解。外场是一个谐振子场，体系的哈密顿量为 <span class="tex-math tex-display">H = c\bm{\alpha}\cdot\bm{p} + \beta mc^2 + \frac{1}{2}\omega\bm{r}^2</span> 考虑低激发态，<span class="tex-math">H\psi = E\psi</span>，其中 <span class="tex-math">\psi</span> 是四分量旋量波函数。将 <span class="tex-math">\psi</span> 写为两个二分量旋量的叠加， <span class="tex-math tex-display">\psi = \begin{pmatrix} \varphi \\ \chi \end{pmatrix}.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>利用 <span class="tex-math">\bm{\alpha}</span> 与 <span class="tex-math">\beta</span> 在狄拉克表象中的表示式，推导出二分量旋量 <span class="tex-math">\varphi</span> 与 <span class="tex-math">\chi</span> 所需要满足的关系式，并且论证其中一个是小分量，另一个是大分量。（8分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>利用上述大分量消去小分量，证明 <span class="tex-math">\varphi</span> 满足一个具有“<span class="tex-math">\widetilde{H}\varphi = \widetilde{E}\varphi</span>”形式的定态方程，并且证明该 <span class="tex-math">\widetilde{H}</span> 包含 <span class="tex-math">\frac{1}{2m}\bm{p}^2 + \frac{1}{2}\omega\bm{r}^2</span> 项。（6分）</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>考虑一个简化情况，即 <span class="tex-math">\widetilde{H} = \frac{1}{2m}\bm{p}^2 + \frac{1}{2}\omega\bm{r}^2 + V_1</span>，其中 <span class="tex-math">V_1</span> 是自旋—轨道耦合项。假设非相对论谐振子本征态已知，记 <span class="tex-math">|\Psi_{nlm}\rangle</span>，其中 <span class="tex-math">l</span> 是轨道角动量量子数，<span class="tex-math">m</span> 是磁量子数。求 <span class="tex-math">V_1</span> 在 <span class="tex-math">|\Psi_{nlm}\rangle|s_z\rangle</span> 基矢上矩阵元的表示式，其中 <span class="tex-math">|s_z\rangle</span> 是自旋角动量第三分量的本征态。（提示：<span class="tex-math">\langle j,m+1|J_+|j,m\rangle = \hbar\sqrt{(j-m)(j+m+1)}</span>，<span class="tex-math">\langle j,m-1|J_-|j,m\rangle = \hbar\sqrt{(j+m)(j-m+1)}</span>。）（6分）</p>
</dd>
</dl>
</div>
