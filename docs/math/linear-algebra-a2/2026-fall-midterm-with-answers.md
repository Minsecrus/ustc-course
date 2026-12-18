---
title: "2026 年秋季学期线性代数 A2 期中试卷及参考解答"
---

# 2026 年秋季学期线性代数 A2 期中试卷及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-a2/2026-fall-midterm) / [答案](/math/linear-algebra-a2/2026-fall-midterm-answers) / **试题+答案** · [下载 PDF（66 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a2/pdf/2026-fall-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a2/latex/2026-fall-midterm/2026-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>说明：涉及到的运算都是通常的运算．禁止直接使用课本习题或其他参考书中的结论．</strong></p>
</div>

## 一、填空题．每空 5 分，共 25 分．结果需化简，写在答题区域．

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>实线性空间 <span class="tex-math">\mathscr{C}[0, 2\pi]</span> 中的向量组 <span class="tex-math">\{\sin(kx),\, (\sin x)^k \mid k = 1, 2, 3\}</span> 的秩 <span class="tex-math">= \underline{\hspace{2cm}}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">4</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设实线性空间 <span class="tex-math">V = \mathbb{C}^{2\times 2}</span> 的子空间 <span class="tex-math">V_1 = \{X \in V \mid AX = O\}</span>，其中 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 1 \\ 1 &amp; 1 \end{pmatrix}</span>，<span class="tex-math">V_2 = \{X \in V \mid X^H = X\}</span>，则 <span class="tex-math">\dim(V_1 + V_2) = \underline{\hspace{2cm}}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">7</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>从实线性空间 <span class="tex-math">\mathbb{R}_3[x]</span> 的基 <span class="tex-math">(x+2)^2, (x+1)^2, x^2</span> 到基 <span class="tex-math">x^2, (x-1)^2, (x-2)^2</span> 的过渡矩阵 <span class="tex-math">= \underline{\hspace{2.5cm}}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">\begin{pmatrix} 0 &amp; 1 &amp; 3 \\ 0 &amp; -3 &amp; -8 \\ 1 &amp; 3 &amp; 6 \end{pmatrix}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>实线性空间 <span class="tex-math">\mathbb{R}^3</span> 上绕向量 <span class="tex-math">(1, 2, 3)</span> 旋转 <span class="tex-math">180^\circ</span> 的旋转变换在标准基 <span class="tex-math">\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3</span> 下的矩阵 <span class="tex-math">= \underline{\hspace{2.5cm}}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{1}{7}\begin{pmatrix} -6 &amp; 2 &amp; 3 \\ 2 &amp; -3 &amp; 6 \\ 3 &amp; 6 &amp; 2 \end{pmatrix}</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>实线性空间 <span class="tex-math">\mathbb{R}_3[x]</span> 上的线性变换 <span class="tex-math">\mathcal{A} : f(x) \mapsto f(x + 2\pi)</span> 的最小多项式 <span class="tex-math">d_{\mathcal{A}}(x) = \underline{\hspace{2.5cm}}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">(x - 1)^3</span></p>
</dd>
</dl>
</div>

## 二、简答题．每题 6 分，共 30 分．判断下列叙述是否正确，并简要说明理由．（每小题判断 1 分，理由 5 分．）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">V_1, V_2</span> 是线性空间 <span class="tex-math">V</span> 的子空间，<span class="tex-math">V_1 \cap V_2 = \{\mathbf{0}\}</span>，则直积 <span class="tex-math">V_1 \times V_2</span> 与 <span class="tex-math">V_1 + V_2</span> 同构．</p>
<p><strong>【解答】</strong> 正确．<span class="tex-math">\dim(V_1 \oplus V_2) = \dim(V_1) + \dim(V_2) = \dim(V_1 \times V_2)</span>．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">U</span> 是线性空间 <span class="tex-math">V</span> 的子空间，则它们的对偶空间 <span class="tex-math">U^*</span> 是 <span class="tex-math">V^*</span> 的子空间．</p>
<p><strong>【解答】</strong> 错误．<span class="tex-math">U^* = L(U, \mathbb{F}) \not\subset L(V, \mathbb{F}) = V^*</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathcal{A}</span> 是线性空间 <span class="tex-math">V</span> 上的线性变换，则 <span class="tex-math">\mathcal{A}</span> 有左逆当且仅当 <span class="tex-math">\mathcal{A}</span> 有右逆．</p>
<p><strong>【解答】</strong> 错误．例如，<span class="tex-math">V = \mathbb{R}[x]</span>，<span class="tex-math">\mathcal{A} : f(x) \mapsto x f(x)</span> 有左逆、无右逆．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathcal{A}</span> 是线性空间 <span class="tex-math">V</span> 上的线性变换，<span class="tex-math">\operatorname{Im}\mathcal{A} \cap \operatorname{Ker}\mathcal{A} = \{\mathbf{0}\}</span>，则 <span class="tex-math">V = \operatorname{Im}\mathcal{A} \oplus \operatorname{Ker}\mathcal{A}</span>．</p>
<p><strong>【解答】</strong> 错误．例如，<span class="tex-math">V, \mathcal{A}</span> 同上，<span class="tex-math">\operatorname{Ker}\mathcal{A} = \{\mathbf{0}\}</span>，<span class="tex-math">V \neq \operatorname{Im}\mathcal{A}</span>．</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathcal{A}</span> 是线性空间 <span class="tex-math">V</span> 上的线性变换，则 <span class="tex-math">\operatorname{Im}(\mathcal{I} + \mathcal{A}) + \operatorname{Ker}(\mathcal{A}^{2026})</span> 是 <span class="tex-math">\mathcal{A}</span>-不变子空间．</p>
<p><strong>【解答】</strong> 正确．<span class="tex-math">\operatorname{Im}(\mathcal{I} + \mathcal{A})</span> 和 <span class="tex-math">\operatorname{Ker}(\mathcal{A}^{2026})</span> 都是 <span class="tex-math">\mathcal{A}</span>-不变的，其和空间也是 <span class="tex-math">\mathcal{A}</span>-不变的．</p>
</dd>
</dl>
</div>

## 三、解答题．每题 15 分，共 45 分．需给出详细解答和证明过程．

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">V_1, V_2</span> 是线性空间 <span class="tex-math">V</span> 的子空间，<span class="tex-math">W = V_1 \cap V_2</span>．<br />
求证：<span class="tex-math">(V_1 + V_2)/W = (V_1/W) \oplus (V_2/W)</span>．</p>
<p><strong>【解答】</strong> 验证下列结论，每个 5 分．</p>
<p>① <span class="tex-math">(V_1 + V_2)/W \subset (V_1/W) + (V_2/W)</span>．</p>
<p>② <span class="tex-math">(V_1 + V_2)/W \supset (V_1/W) + (V_2/W)</span>．</p>
<p>③ <span class="tex-math">(V_1/W) \cap (V_2/W) = \{\mathbf{0}\}</span>．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathcal{A}</span> 是实线性空间 <span class="tex-math">V</span> 上的线性变换，<span class="tex-math">f, g \in \mathbb{R}[x]</span> 互素，<span class="tex-math">f(\mathcal{A})g(\mathcal{A}) = \mathcal{O}</span>．<br />
求证：<span class="tex-math">\operatorname{Ker} f(\mathcal{A}) = \operatorname{Im} g(\mathcal{A})</span>．</p>
<p><strong>【解答】</strong> 根据 Bezout 定理，存在 <span class="tex-math">u, v \in \mathbb{R}[x]</span> 使得 <span class="tex-math">f(\mathcal{A})u(\mathcal{A}) + g(\mathcal{A})v(\mathcal{A}) = \mathcal{I}</span>．（5分）</p>
<p><span class="tex-math">\alpha \in \operatorname{Ker} f(\mathcal{A}) \Rightarrow \alpha = g(\mathcal{A})v(\mathcal{A})\alpha \in \operatorname{Im} g(\mathcal{A})</span>．故 <span class="tex-math">\operatorname{Ker} f(\mathcal{A}) \subset \operatorname{Im} g(\mathcal{A})</span>．（5分）</p>
<p><span class="tex-math">f(\mathcal{A})g(\mathcal{A}) = \mathcal{O} \Rightarrow \operatorname{Im} g(\mathcal{A}) \subset \operatorname{Ker} f(\mathcal{A})</span>．综上，<span class="tex-math">\operatorname{Ker} f(\mathcal{A}) = \operatorname{Im} g(\mathcal{A})</span>．（5分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathcal{A}</span> 是线性空间 <span class="tex-math">V</span> 上的线性变换，<span class="tex-math">U_1</span> 是 <span class="tex-math">\mathcal{A}</span>-不变子空间，<span class="tex-math">U_2</span> 是 <span class="tex-math">\mathcal{A}</span>-循环子空间．<br />
求证：<span class="tex-math">U_1 \cap U_2</span> 是 <span class="tex-math">\mathcal{A}</span>-循环子空间．</p>
<p><strong>【解答】</strong> ① 设 <span class="tex-math">U_2 = \mathbb{F}[\mathcal{A}]\alpha</span>，<span class="tex-math">f \in \mathbb{F}[x]</span> 使 <span class="tex-math">\beta = f(\mathcal{A})\alpha \in U_1</span> 且 <span class="tex-math">\deg f</span> 最小，则 <span class="tex-math">\mathbb{F}[\mathcal{A}]\beta \subset U_1 \cap U_2</span>．</p>
<p>② <span class="tex-math">v \in U_1 \cap U_2 \Rightarrow \exists g \in \mathbb{F}[x]</span> 使 <span class="tex-math">v = g(\mathcal{A})\alpha \Rightarrow h(\mathcal{A})\alpha \in U_1 \cap U_2</span>，其中 <span class="tex-math">h = \gcd(f, g)</span>．</p>
<p>③ 由 <span class="tex-math">\deg f</span> 最小，得 <span class="tex-math">f \mid g</span>，从而 <span class="tex-math">v \in \mathbb{F}[\mathcal{A}]\beta</span>．综上，<span class="tex-math">U_1 \cap U_2 = \mathbb{F}[\mathcal{A}]\beta</span>．（每个 5 分）</p>
</dd>
</dl>
</div>
