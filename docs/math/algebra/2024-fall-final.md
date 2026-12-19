---
title: "2024 年秋季学期代数学期末试卷"
---

# 2024 年秋季学期代数学期末试卷

<div class="exam-links">

[下载 PDF（66 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/algebra/pdf/2024-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/algebra/latex/2024-fall-final/2024-fall-final.tex)

</div>

## 一、（20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>验证：<span class="tex-math">\operatorname{ann}(R)</span> 是 <span class="tex-math">M</span> 的双边理想。<span class="exam-errata">（勘误：原文疑将 <span class="tex-math">R</span> 与 <span class="tex-math">M</span> 写反，应为 <span class="tex-math">\operatorname{ann}(M)</span> 是 <span class="tex-math">R</span> 的双边理想）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">{}_R M</span> 是 Noether 模且环 <span class="tex-math">R</span> 交换，证明：商环 <span class="tex-math">R/\operatorname{ann}(M)</span> 是 Noether 环。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">{}_R M</span> 是 Artin 模且环 <span class="tex-math">R</span> 交换，讨论：商环 <span class="tex-math">R/\operatorname{ann}(M)</span> 是否总为 Artin 环？（提示：<span class="tex-math">\mathbb{Z}[1/p]/\mathbb{Z}</span>。）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>断言 (2) 对于非交换环是否总成立？</p>
</dd>
</dl>
</div>

## 二、（40 分）

<div class="exam-body" v-pre>
<p>考虑 <span class="tex-math">\mathbb{C}</span> 上的有限生成代数 <span class="tex-math">R = \mathbb{C}[x_1, x_2, \cdots, x_n]/I</span>，以及形式幂级数代数 <span class="tex-math">\mathbb{C}[[y]] = \left\{\sum_{i=0}^{\infty} a_i y^i \mid a_i \in \mathbb{C}\right\}</span>，及其分式域 <span class="tex-math">\mathbb{C}((y))</span>。回顾 <span class="tex-math">\operatorname{rad}(R) = \bigcap_{\mathfrak{m} \in \operatorname{Max}(R)} \mathfrak{m}</span> 为 Jacobson 根。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>对于任意多项式 <span class="tex-math">f = f(x_1, x_2, \cdots, x_n)</span>，证明：<span class="tex-math">f + I \in \operatorname{rad}(R)</span> 当且仅当 <span class="tex-math">f \in \sqrt{I}</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>计算并论证：<span class="tex-math">\mathbb{C}[[y]]</span> 的 Jacobson 根和 nil 根。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>证明：<span class="tex-math">\mathbb{C}[[y]]</span> 不同构于任何有限生成复代数。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>描述 <span class="tex-math">\mathbb{C}[[y]]</span> 的所有有限生成不可分解模，并计算这些模的自同态代数。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>考虑自然的 <span class="tex-math">\mathbb{C}[[y]]</span>-模 <span class="tex-math">L = \mathbb{C}((y))/\mathbb{C}[[y]]</span>。计算并论证：<span class="tex-math">L</span> 是否为 Noether 模？是否为 Artin 模？是否为不可分解模？</p>
</dd>
</dl>
</div>

## 三、（20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A</span> 为有限维复代数。考虑有限维左 <span class="tex-math">A</span>-模 <span class="tex-math">V</span> 及其相应的代数同态 <span class="tex-math">\rho \colon A \to \operatorname{End}_\mathbb{C}(V)</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>试证明：模 <span class="tex-math">V</span> 是单的，当且仅当 <span class="tex-math">\rho</span> 是满射。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 为复半单代数。考虑另外的左 <span class="tex-math">A</span>-模 <span class="tex-math">(V', \rho')</span>。证明：模 <span class="tex-math">V</span> 和 <span class="tex-math">V'</span> 同构，当且仅当 <span class="tex-math">\operatorname{Ker}(\rho) = \operatorname{Ker}(\rho')</span>。<span class="exam-errata">（勘误：原文疑漏“单”模条件；对一般有限维模不成立（如 <span class="tex-math">A=\mathbb{C}</span>，<span class="tex-math">V=\mathbb{C}</span>，<span class="tex-math">V'=\mathbb{C}^2</span>），应要求 <span class="tex-math">V, V'</span> 均为单模）</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设基域改为实数域。类似 (1) 中，考虑单的左 <span class="tex-math">A</span>-模 <span class="tex-math">V</span> 以及相应的实代数同态 <span class="tex-math">\rho \colon A \to \operatorname{End}_\mathbb{R}(V)</span>。是否仍有 <span class="tex-math">\rho</span> 总是满射？</p>
</dd>
</dl>
</div>

## 四、（15 分）

<div class="exam-body" v-pre>
<p>考虑集合 <span class="tex-math">X = \{\text{有序对 }(i, j) \mid i, j = 1, 2, 3\}</span>，对称群 <span class="tex-math">S_3</span> 自然作用到 <span class="tex-math">X</span> 上，<span class="tex-math">g(i, j) = (g(i), g(j))</span>。试将 <span class="tex-math">S_3</span> 的置换表示 <span class="tex-math">\mathbb{C}X</span> 分解为不可约表示的直和。提示：同构意义下，描述其不可分解直和项及其相应的重数即可。</p>
</div>

## 五、（5 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">m, n \geqslant 1</span>。设有（保持单位元的）复代数同态 <span class="tex-math">M_n(\mathbb{C}) \to M_m(\mathbb{C})</span>。试证明：<span class="tex-math">n</span> 整除 <span class="tex-math">m</span>。</p>
</div>
