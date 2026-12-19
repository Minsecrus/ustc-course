---
title: "2022 年秋季学期线性代数 B2 期末试卷"
---

# 2022 年秋季学期线性代数 B2 期末试卷

<div class="exam-links">

**试题** / [答案](/math/linear-algebra-b2/2022-fall-final-answers) / [试题+答案](/math/linear-algebra-b2/2022-fall-final-with-answers) · [下载 PDF（52 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b2/pdf/2022-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b2/latex/2022-fall-final/2022-fall-final.tex)

</div>

## 一、填空题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">A = \begin{pmatrix} 1 &amp; 0 &amp; 1 &amp; 0 \\ 0 &amp; 1 &amp; 0 &amp; -1 \\ 0 &amp; 0 &amp; 1 &amp; 0 \\ 0 &amp; 0 &amp; 0 &amp; 1 \end{pmatrix}</span> 的 Jordan 标准型为 <span class="blank"></span>，最小多项式为 <span class="blank"></span>，奇异值为 <span class="blank"></span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">A = \begin{pmatrix} 2 &amp; 2 &amp; -1 \\ 2 &amp; -1 &amp; 2 \\ 1 &amp; -2 &amp; -2 \end{pmatrix}</span> 的正交相似标准型为 <span class="blank"></span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>酉空间 <span class="tex-math">\mathbb{C}^3</span> 中内积为标准内积，即 <span class="tex-math">(x, y) = x^* y</span>，对向量组 <span class="tex-math">\begin{pmatrix} 1 \\ i \\ 1 \end{pmatrix}, \begin{pmatrix} 0 \\ 1 \\ i \end{pmatrix}, \begin{pmatrix} -1 \\ 0 \\ 1 \end{pmatrix}</span> 做正交化得到的一组标准正交基为 <span class="blank"></span>。</p>
</dd>
</dl>
</div>

## 二、证明题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>、</span></dt>
<dd>
<p>设 <span class="tex-math">\alpha</span> 是欧氏空间 <span class="tex-math">\mathbb{R}^n</span> 中的一个单位向量，记矩阵 <span class="tex-math">H = I_n - 2\alpha\alpha^T</span>，定义映射 <span class="tex-math">\mathcal{H} : x \in \mathbb{R}^n \to Hx \in \mathbb{R}^n</span>。求证：<span class="tex-math">\mathcal{H}</span> 是（关于某个 <span class="tex-math">n - 1</span> 维超平面的）反射变换。</p>
</dd>
<dt><span>、</span></dt>
<dd>
<p>给定矩阵 <span class="tex-math">A \in F^{m\times n},\ B \in F^{n\times p}</span>。定义线性映射 <span class="tex-math">\mathcal{A} : x \in F^n \to Ax \in F^m</span> 与 <span class="tex-math">\mathcal{B} : y \in F^p \to By \in F^n</span>。记 <span class="tex-math">U = \ker(\mathcal{AB})</span>，求证：<span class="tex-math">\operatorname{Im}(\mathcal{B}\mid u) \subset \ker(\mathcal{A})</span><span class="exam-errata">（勘误：原文作 <span class="tex-math">\mathcal{B}\mid u</span>，应为限制 <span class="tex-math">\mathcal{B}|_U</span>）</span>，并由此证明 <span class="tex-math">r(AB) \ge r(A) + r(B) - n</span>。</p>
</dd>
<dt><span>、</span></dt>
<dd>
<p>设 <span class="tex-math">\mathcal{A}</span> 是欧氏空间 <span class="tex-math">V</span> 上的规范变换，<span class="tex-math">W \subset V</span> 是 <span class="tex-math">\mathcal{A}</span> 的不变子空间，求证 <span class="tex-math">W^\perp</span> 也是 <span class="tex-math">\mathcal{A}</span> 的不变子空间。</p>
</dd>
<dt><span>、</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 为 <span class="tex-math">n</span> 阶实对称半正定方阵，且 <span class="tex-math">A</span> 的对角元全为 <span class="tex-math">0</span>，求证：<span class="tex-math">A = 0</span>。</p>
</dd>
<dt><span>、</span></dt>
<dd>
<p><span class="tex-math">A</span> 为 <span class="tex-math">n</span> 阶复方阵，记 <span class="tex-math">Z(A) = \{B \mid AB = BA\}</span>，求证：<span class="tex-math">Z(A)</span> 是复线性空间，且下列条件等价：</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p><span class="tex-math">\dim Z(A) = n</span>；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p><span class="tex-math">A</span> 的最小多项式 <span class="tex-math">d_A(x)</span> 等于其特征多项式 <span class="tex-math">\varphi_A(x)</span>；</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p><span class="tex-math">Z(A)</span> 中任意矩阵 <span class="tex-math">B</span> 都可以写成 <span class="tex-math">A</span> 的多项式的形式。</p>
</dd>
</dl>
</dd>
</dl>
</div>
