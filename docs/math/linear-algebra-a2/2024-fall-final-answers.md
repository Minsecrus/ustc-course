---
title: "2024 年秋季学期线性代数 A2 期末试卷参考解答"
---

# 2024 年秋季学期线性代数 A2 期末试卷参考解答

<div class="exam-links">

[试题](/math/linear-algebra-a2/2024-fall-final) / **答案** / [试题+答案](/math/linear-algebra-a2/2024-fall-final-with-answers) · [下载 PDF（64 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a2/pdf/2024-fall-final-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a2/latex/2024-fall-final/2024-fall-final.tex)

</div>

## 一、填空题（本题 20 分，以下试题任选 4 题，每题 5 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\operatorname{diag}(1, 1, 0)</span>。（5分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">|\lambda| &lt; \sqrt{\dfrac{5}{3}}</span>。（5分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">\sqrt{15}</span><span class="exam-errata">（勘误：由 Cauchy-Schwarz 不等式，最大值应为 <span class="tex-math">3\sqrt{3}</span>）</span>。（5分）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">\sqrt{6}, \sqrt{6}</span>。（5分）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">(-2, 1, 1)</span>。（5分）</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><span class="tex-math">f(\beta) g \otimes h \otimes \alpha</span>。（5分）</p>
</dd>
</dl>
<p>以下五题任选四题，多做不加分。其中第二题是 Math1005.01 课堂未参加期中考试的同学必选试题。</p>
</div>

## 二、（本题 20 分）

<div class="exam-body" v-pre>
<p>对 <span class="tex-math">n</span> 归纳。当 <span class="tex-math">n = 1</span> 时，结论显然成立。当 <span class="tex-math">n \geqslant 2</span> 时，<span class="tex-math">\dim(\operatorname{Im}\mathscr{A}) \leqslant n - 1</span>，根据归纳假设，存在 <span class="tex-math">\alpha_1, \cdots, \alpha_k \in \operatorname{Im}\mathscr{A}</span>，使得 <span class="tex-math">\operatorname{Im}\mathscr{A} = \displaystyle\bigoplus_{1 \leqslant i \leqslant k} \mathbb{F}[\mathscr{A}]\alpha_i</span>。（5分）</p>
<p>设 <span class="tex-math">\alpha_i = \mathscr{A}\beta_i</span>。对于任意 <span class="tex-math">v \in V</span>，由 <span class="tex-math">\mathscr{A}v = \sum_{1 \leqslant i \leqslant k} f_i(\mathscr{A})\alpha_i</span> 得 <span class="tex-math">v - \sum_{1 \leqslant i \leqslant k} f_i(\mathscr{A})\beta_i \in \operatorname{Ker}\mathscr{A}</span>。故 <span class="tex-math tex-display">V = \left(\sum_{1 \leqslant i \leqslant k} \mathbb{F}[\mathscr{A}]\beta_i\right) + \operatorname{Ker}\mathscr{A}.\tag*{（5分）}</span> 从而，存在 <span class="tex-math">\beta_{k+1}, \cdots, \beta_{k+l} \in \operatorname{Ker}\mathscr{A}</span> 线性无关，使得 <span class="tex-math tex-display">V = \left(\sum_{1 \leqslant i \leqslant k} \mathbb{F}[\mathscr{A}]\beta_i\right) \oplus \operatorname{span}(\beta_{k+1}, \cdots, \beta_{k+l}).\tag*{（5分）}</span> 由 <span class="tex-math">\sum_{1 \leqslant i \leqslant k} \mathbb{F}[\mathscr{A}]\alpha_i</span> 是直和，得 <span class="tex-math">\sum_{1 \leqslant i \leqslant k} \mathbb{F}[\mathscr{A}]\beta_i</span> 也是直和，故 <span class="tex-math">V = \displaystyle\bigoplus_{1 \leqslant i \leqslant k+l} \mathbb{F}[\mathscr{A}]\beta_i</span>。（5分）</p>
</div>

## 三、（本题 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">(f, g) = \int_{0}^{\pi} f(\cos\theta)g(\cos\theta)\,\mathrm{d}\theta</span>。<span class="tex-math">\{1, \cos\theta, \cdots, \cos(n\theta)\}</span> 为 <span class="tex-math">\mathbb{R}_n[\cos\theta]</span> 的正交基。</p>
<p>得 <span class="tex-math">\left\{\dfrac{1}{\sqrt{\pi}}, \sqrt{\dfrac{2}{\pi}}x, \sqrt{\dfrac{2}{\pi}}(2x^2 - 1), \sqrt{\dfrac{2}{\pi}}(4x^3 - 3x)\right\}</span> 为 <span class="tex-math">\mathbb{R}_3[x]</span> 的标准正交基。（10分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\cos^4\theta = \dfrac{1}{8}(3 + 4\cos(2\theta) + \cos(4\theta))</span> 在 <span class="tex-math">\mathbb{R}_3[\cos\theta]</span> 上的正交投影为 <span class="tex-math">\dfrac{1}{8}(3 + 4\cos(2\theta))</span>。</p>
<p>得 <span class="tex-math">x^4</span> 在 <span class="tex-math">\mathbb{R}_3[x]</span> 上的正交投影为 <span class="tex-math">\dfrac{1}{8}(3 + 4(2x^2 - 1)) = x^2 - \dfrac{1}{8}</span>。（10分）</p>
</dd>
</dl>
</div>

## 四、（本题 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\mathscr{A}</span> 是正交变换 <span class="tex-math">\Leftrightarrow (XA, YA) = (X, Y) \Leftrightarrow \operatorname{Tr}(A^T X^T S Y A) = \operatorname{Tr}(X^T S Y)</span></p>
<p><span class="tex-math">\Leftrightarrow \operatorname{Tr}(AA^T X^T S Y) = \operatorname{Tr}(X^T S Y)</span>。由 <span class="tex-math">X^T S Y</span> 可取遍 <span class="tex-math">V</span>，得 <span class="tex-math">AA^T = I</span>。（10分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">(\mathscr{A}(X), Y) = (X, \mathscr{A}^*(Y)) \Leftrightarrow \operatorname{Tr}(A^T X^T S Y) = \operatorname{Tr}(X^T S \mathscr{A}^*(Y))</span></p>
<p><span class="tex-math">\Leftrightarrow \operatorname{Tr}(X^T S Y A^T) = \operatorname{Tr}(X^T S \mathscr{A}^*(Y))</span>。由 <span class="tex-math">X^T S</span> 可取遍 <span class="tex-math">V</span>，得 <span class="tex-math">\mathscr{A}^*(Y) = Y A^T</span>。（10分）</p>
</dd>
</dl>
</div>

## 五、（本题 20 分）

<div class="exam-body" v-pre>
<p>由 <span class="tex-math">(A + B)^3 = A^3 + A^2 B + ABA + BA^2 + AB^2 + BAB + B^2 A + B^3</span>，（6分）</p>
<p>得 <span class="tex-math">\operatorname{Tr}(A + B)^3 - \operatorname{Tr}(A^3) - \operatorname{Tr}(B^3) = 3\operatorname{Tr}(ABA + BAB)</span>，（8分）</p>
<p>其中 <span class="tex-math">ABA</span> 和 <span class="tex-math">BAB</span> 都是实对称半正定方阵，<span class="tex-math">\operatorname{Tr}(ABA + BAB) \geqslant 0</span>。（6分）</p>
</div>

## 六、（本题 20 分）

<div class="exam-body" v-pre>
<p>不妨设 <span class="tex-math">\mathscr{A} \neq \mathscr{O}</span>，则存在非零向量 <span class="tex-math">u \in V</span> 使得 <span class="tex-math">\lambda = \dfrac{|\mathscr{A}u|}{|u|} &gt; 0</span>。（2分）</p>
<p>对于任意 <span class="tex-math">v \in V</span>，设 <span class="tex-math">\alpha = v + \dfrac{|v|}{|u|}u</span>，<span class="tex-math">\beta = v - \dfrac{|v|}{|u|}u</span>，（6分）</p>
<p>则 <span class="tex-math">(\alpha, \beta) = 0 \Rightarrow (\mathscr{A}\alpha, \mathscr{A}\beta) = 0 \Rightarrow |\mathscr{A}v| = \lambda|v|</span>。（6分）</p>
<p>从而，<span class="tex-math">\mathscr{P} = \dfrac{1}{\lambda}\mathscr{A}</span> 是正交变换。（6分）</p>
</div>
