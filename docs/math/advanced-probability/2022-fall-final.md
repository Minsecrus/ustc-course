---
title: "2022 年秋季学期高等概率论期末试卷"
---

# 2022 年秋季学期高等概率论期末试卷

<div class="exam-links">

[下载 PDF（64 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/advanced-probability/pdf/2022-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/advanced-probability/latex/2022-fall-final/2022-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="exam-note">（注：作业一第 5 题）</span></p>
<p>设 <span class="tex-math">\mathcal{C}</span> 为 <span class="tex-math">\Omega</span> 上的某些集类，则对任意 <span class="tex-math">A \subset \Omega</span> 定义： <span class="tex-math tex-display">A \cap \mathcal{C} = \{A \cap B;\, B \in \mathcal{C}\}</span> 记 <span class="tex-math">\sigma_A(A \cap \mathcal{C})</span> 为 <span class="tex-math">A \cap \mathcal{C}</span> 在 <span class="tex-math">A</span> 上生成的 <span class="tex-math">\sigma</span> 代数，证明： <span class="tex-math tex-display">\sigma_A(A \cap \mathcal{C}) = A \cap \sigma(\mathcal{C})</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="exam-note">（注：作业二第 13 题）</span></p>
<p>设 <span class="tex-math">X</span> 为只取正整数值的可积随机变量。证明： <span class="tex-math tex-display">\mathbb{E}[x] = \sum_{n=1}^{\infty} \mathbb{P}(X \ge n)</span> 如果 <span class="tex-math">X</span> 仅是非负可积的随机变量，则有 <span class="tex-math tex-display">\mathbb{E}[x] = \int_0^{\infty} (1 - F(x))\,\mathrm{d}x</span> 其中 <span class="tex-math">F(x)</span>，<span class="tex-math">x &gt; 0</span>，是 <span class="tex-math">X</span> 的分布函数。<span class="exam-errata">（勘误：以上两式左端的 <span class="tex-math">x</span> 均应为随机变量 <span class="tex-math">X</span>）</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="exam-note">（注：作业四第 9 题）</span></p>
<p>设 <span class="tex-math">X \in L_2(\Omega, \mathcal{F}, \mathbb{P})</span>，定义条件方差 <span class="tex-math">\operatorname{Var}(X \mid \mathcal{G}) := \mathbb{E}[(X - \mathbb{E}[X \mid \mathcal{G}])^2]</span><span class="exam-errata">（勘误：定义右端漏写条件 <span class="tex-math">\mid \mathcal{G}</span>，标准定义为 <span class="tex-math">\operatorname{Var}(X \mid \mathcal{G}) := \mathbb{E}[(X - \mathbb{E}[X \mid \mathcal{G}])^2 \mid \mathcal{G}]</span>）</span>，其中 <span class="tex-math">\mathcal{G} \subset \mathcal{F}</span> 是任意 <span class="tex-math">\sigma</span> 代数。证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\operatorname{Var}(X) = \mathbb{E}[\operatorname{Var}(x \mid \mathcal{G})] + \operatorname{Var}(\mathbb{E}[X \mid \mathcal{G}])</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>如果 <span class="tex-math">\sigma</span> 代数 <span class="tex-math">\mathcal{G}_1 \subset \mathcal{G}_2 \subset \mathcal{F}</span>，则 <span class="tex-math">\mathbb{E}[\operatorname{Var}(x \mid \mathcal{G}_2)] \le \mathbb{E}[\operatorname{Var}(x \mid \mathcal{G}_1)]</span><span class="exam-errata">（勘误：(1)(2) 中 <span class="tex-math">\operatorname{Var}(x \mid \cdot)</span> 内的 <span class="tex-math">x</span> 均应为随机变量 <span class="tex-math">X</span>）</span></p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="exam-note">（注：就这道不是作业题）</span></p>
<p><span class="tex-math">X, X_n</span> 为 <span class="tex-math">(\Omega, \mathcal{F}, \mathbb{P})</span> 上的随机变量。证明 <span class="tex-math">X_n \xrightarrow{L_1} X</span> 等价于： <span class="tex-math tex-display">\limsup_{A \in \mathcal{F}} \left|\int X_n \,\mathrm{d}\mathbb{P} - \int X \,\mathrm{d}\mathbb{P}\right| \to 0</span> <span class="exam-errata">（勘误：原式积分域漏写 <span class="tex-math">A</span>，且 <span class="tex-math">\limsup_{A \in \mathcal{F}} \cdots \to 0</span> 混用了极限与上确界记号；应为 <span class="tex-math">\lim_{n \to \infty} \sup_{A \in \mathcal{F}} \left|\int_A X_n \,\mathrm{d}\mathbb{P} - \int_A X \,\mathrm{d}\mathbb{P}\right| = 0</span>，且隐含 <span class="tex-math">X, X_n \in L_1</span>）</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="exam-note">（注：作业四第 3 题 + 作业五第 17 题）</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">X_1, \dots, X_n</span> 是一列 i.i.d. 的随机变量，令 <span class="tex-math">S_n = \sum_{i=1}^n X_i</span>，求 <span class="tex-math">\mathbb{E}[X_j \mid S_n]</span>，<span class="tex-math">j = 1, 2, \dots, n</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>同（1），证明若 <span class="tex-math">\mathbb{E}[X_1]</span> 存在，则 <span class="tex-math">\{S_n\}_{n \in \mathbb{N}}</span> 一致可积。<span class="exam-errata">（勘误：此处疑漏除数 <span class="tex-math">n</span>，经典结论为 <span class="tex-math">\{S_n / n\}_{n \in \mathbb{N}}</span> 一致可积；且（1）（2）均需 <span class="tex-math">\mathbb{E}[|X_1|] &lt; \infty</span>）</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
