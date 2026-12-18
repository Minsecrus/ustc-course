---
title: "2021 年秋季学期代数学基础期中模拟试卷（迫真版）"
---

# 2021 年秋季学期代数学基础期中模拟试卷（迫真版）

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/basic-algebra/pdf/2021-fall-mock2.pdf) · [⬇️ 下载 PDF（54 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/basic-algebra/pdf/2021-fall-mock2.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/basic-algebra/latex/2021-fall-mock2/2021-fall-mock2.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/basic-algebra/raw/2021-fall-mock2.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>记 <span class="tex-math">\theta(x) = \sum_{p \le x} \log p</span>，这里 <span class="tex-math">p</span> 为质数。<span class="tex-math">\psi(x) = \sum_{p^m \le x} \log p</span>（<span class="tex-math">p</span> 为质数，<span class="tex-math">m \in \mathbb{N}^*</span>）。证明：</p>
<dl class="exam-list">
<dt><span>①</span></dt>
<dd>
<p><span class="tex-math">\displaystyle \psi(x) = \sum_{m=1}^{\infty} \theta(x^{1/m})</span>。</p>
</dd>
<dt><span>②</span></dt>
<dd>
<p><span class="tex-math">\psi(x) = \theta(x) + O\bigl(x^{1/2}(\log x)^2\bigr)</span>。</p>
</dd>
<dt><span>③</span></dt>
<dd>
<p><span class="tex-math">\exists A_1, A_2, B_1, B_2</span> 使 <span class="tex-math">A_1 x \le \theta(x) \le A_2 x</span>，<span class="tex-math">B_1 x \le \psi(x) \le B_2 x</span>。</p>
</dd>
<dt><span>④</span></dt>
<dd>
<p><span class="tex-math">\exists C</span> 使 <span class="tex-math">\forall x \in \mathbb{N}^*</span>，<span class="tex-math">\exists</span> 质数 <span class="tex-math">p</span> 使 <span class="tex-math">x &lt; p \le Cx</span>。</p>
</dd>
</dl>
<p>附加：④ 中可取 <span class="tex-math">C = 2</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>定义：<span class="tex-math">F_n</span> 是全体分母不超过 <span class="tex-math">n</span> 的最简分数（<span class="tex-math">0</span>–<span class="tex-math">1</span> 之间）按从小至大排列（<span class="tex-math">0 = \frac{0}{1}</span>，<span class="tex-math">1 = \frac{1}{1}</span>）。</p>
<dl class="exam-list">
<dt><span>①</span></dt>
<dd>
<p>写出 <span class="tex-math">F_5</span>；</p>
</dd>
<dt><span>②</span></dt>
<dd>
<p>已知 <span class="tex-math">h/k,\, h'/k'</span> 是相邻两项，证明：<span class="tex-math">h'k - hk' = 1</span>；</p>
</dd>
<dt><span>③</span></dt>
<dd>
<p>已知 <span class="tex-math">h/k,\, h'/k',\, h''/k''</span> 是相邻三项，证明：<span class="tex-math">\dfrac{h'}{k'} = \dfrac{h + h''}{k + k''}</span>。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>请写出一位助教的姓名，与任课教师的姓名，完整写出（至少三个）包含人名的定理或定义。（本门课中出现的）（如 Newton-Leibniz 公式）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">I</span> 是交换环 <span class="tex-math">R</span> 的理想，定义： <span class="tex-math tex-display">\sqrt{I} = \{ r \in R : \exists n \ge 1,\ r^n \in I \}.</span> 证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\sqrt{I} \triangleleft R</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\sqrt{I} = R \Leftrightarrow I = R</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\sqrt{\sqrt{I}} = \sqrt{I}</span>；</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\sqrt{I + J} = \sqrt{\sqrt{I} + \sqrt{J}}</span>，<span class="tex-math">\sqrt{I \cap J} = \sqrt{I} \cap \sqrt{J} = \sqrt{IJ}</span>。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">R</span> 是交换环，<span class="tex-math">f(x) = \sum_{k=0}^{n} a_k x^n \in R[x]</span>（原文如此），证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">f(x)</span> 可逆 <span class="tex-math">\Leftrightarrow a_0</span> 可逆，且 <span class="tex-math">\forall i \in \{1, 2, \cdots, n\}</span>，<span class="tex-math">\exists m_i &gt; 0</span> 使 <span class="tex-math">a_i^{m_i} = 0</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\exists m &gt; 0</span> 使 <span class="tex-math">f^m(x) = 0 \Leftrightarrow \forall i \in \{0, 1, \cdots, n\}</span>，<span class="tex-math">\exists m_i &gt; 0</span> 使 <span class="tex-math">a_i^{m_i} = 0</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\exists y(x) \ne 0</span> 使 <span class="tex-math">f(x)y(x) = 0 \Leftrightarrow \exists\, 0 \ne a \in R</span>，使 <span class="tex-math">af(x) = 0</span>。</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>当 <span class="tex-math">2 \nmid n</span> 时，证明 <span class="tex-math">D_{2n} \simeq D_n \times \{0, 1\} \simeq D_n \times \mathbb{Z}/2\mathbb{Z}</span>。并举例 <span class="tex-math">2 \mid n</span> 不成立。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>记 <span class="tex-math">\operatorname{Inn}(G) = \{ \varphi \in \operatorname{Aut} G : \exists x \in G \,\text{使}\, \forall g,\ \varphi(g) = x g x^{-1} \}</span>，证明 <span class="tex-math">\operatorname{Inn}(G) \triangleleft \operatorname{Aut}(G)</span>。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p><span class="tex-math">A, B, H \le G</span>，且 <span class="tex-math">H \subseteq A \cup B</span>。证明 <span class="tex-math">H \subseteq A</span> 或 <span class="tex-math">H \subseteq B</span>。</p>
</dd>
</dl>
</div>
