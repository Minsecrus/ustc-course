---
title: "2024 年新生入学考试（数学）试卷参考解答"
---

# 2024 年新生入学考试（数学）试卷参考解答

<div class="exam-links">

[试题](/entrance/math-entrance/2024-entrance) / **答案** / [试题+答案](/entrance/math-entrance/2024-entrance-with-answers) · [下载 PDF（48 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/entrance/math-entrance/pdf/2024-entrance-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/entrance/math-entrance/latex/2024-entrance/2024-entrance.tex)

</div>

## 一、填空题（每空 5 分，共 40 分．结果须化简，写在答题纸上．）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">[50,70]</span>（原卷更正：<span class="tex-math">\{50,51,\dots,60\}</span>）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">6</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">\left(\dfrac{1}{2},\,\mathrm{e}-2\right)</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">-4-5\mathrm{i}</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">\dfrac{\sqrt{6}-\sqrt{2}}{2}</span>（原卷更正：<span class="tex-math">(\sqrt{6}-\sqrt{2})/4</span>）</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><span class="tex-math">\dfrac{1}{2}</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p><span class="tex-math">81</span>（原卷更正：<span class="tex-math">80\text{或}81</span>）</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p><span class="tex-math">\dfrac{\pi-1}{2\pi}</span></p>
</dd>
</dl>
</div>

## 二、解答题（每题 20 分，共 60 分．须写出必要的计算和证明过程．）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>9.</span></dt>
<dd>
<p><strong>解法一：</strong>不妨设 <span class="tex-math">L_1:y=\dfrac{b}{a}x</span>，<span class="tex-math">L_2:y=-\dfrac{b}{a}x</span>，<span class="tex-math">A(x,y)</span>，<span class="tex-math">B(at,bt)</span>．(5)</p>
<p>由 <span class="tex-math">AB\mathbin{//} L_2</span>，得 <span class="tex-math">bt-y=-\dfrac{b}{a}(at-x)</span>，故 <span class="tex-math">2t=\dfrac{x}{a}+\dfrac{y}{b}</span>．(5)</p>
<p><span class="tex-math">\triangle OAB</span> 的面积 <span class="tex-math">=\dfrac{1}{2}\overrightarrow{OA}\times\overrightarrow{OB}=\dfrac{t}{2}(bx-ay)=\dfrac{ab}{4}</span>．(10)</p>
<p><strong>解法二：</strong>作坐标变换，化双曲线方程为 <span class="tex-math">xy=1</span>，结论显然成立．</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p><span class="tex-math">A_n=\dfrac{n}{2}\sin\dfrac{2\pi}{n}</span>，<span class="tex-math">A_{2n}-A_n=2n\sin\dfrac{\pi}{n}\sin^2\dfrac{\pi}{2n}</span>，<span class="tex-math">Q_n=2\dfrac{\sin\frac{\pi}{2n}}{\sin\frac{\pi}{n}}\dfrac{\sin^2\frac{\pi}{4n}}{\sin^2\frac{\pi}{2n}}</span>．(5)</p>
<p>注意到 <span class="tex-math">f(\theta)=\dfrac{\sin\frac{\theta}{2}}{\sin\theta}=\dfrac{1}{2\cos\frac{\theta}{2}}</span> 在 <span class="tex-math">(0,\pi)</span> 单调增并且 <span class="tex-math">f(\theta)&gt;\dfrac{1}{2}</span>．(5)</p>
<p>由此可得 <span class="tex-math">Q_n&gt;\dfrac{1}{4}</span>，<span class="tex-math">Q_{2n}&lt;Q_n</span>，<span class="tex-math">Q_n\leqslant Q_3=\dfrac{4}{\sqrt{3}}-2&lt;\dfrac{1}{3}</span>．(5)</p>
<p><span class="tex-math tex-display">\begin{align*}
  &amp;\text{故}\;\pi = A_n+(A_{2n}-A_n)+(A_{4n}-A_{2n})+(A_{8n}-A_{4n})+\cdots &amp;&amp; \\
  &amp;\phantom{\text{故}\;\pi} &lt; A_n+(A_{2n}-A_n)(1+Q_n+Q_n^2+\cdots)=\frac{A_{2n}-Q_n A_n}{1-Q_n}. &amp;&amp; \text{(5 分)}
\end{align*}</span></p>
</dd>
<dt><span>11.</span></dt>
<dd>
<p>首先证明引理：<span class="tex-math">\forall x,y\in(0,1)</span>，<span class="tex-math">\dfrac{x^{2025}}{y^{2024}}+\dfrac{(1-x)^{2025}}{(1-y)^{2024}}\geqslant 1</span>．(5)</p>
<p>设 <span class="tex-math">f(x)=\dfrac{x^{2025}}{y^{2024}}+\dfrac{(1-x)^{2025}}{(1-y)^{2024}}</span>，则 <span class="tex-math">f'(x)=2025\left[\left(\dfrac{x}{y}\right)^{2024}-\left(\dfrac{1-x}{1-y}\right)^{2024}\right]</span>．</p>
<p>当 <span class="tex-math">0&lt;x&lt;y</span> 时，<span class="tex-math">\dfrac{x}{y}&lt;1</span>，<span class="tex-math">\dfrac{1-x}{1-y}&gt;1</span>，<span class="tex-math">f'(x)&lt;0</span>．</p>
<p>当 <span class="tex-math">y&lt;x&lt;1</span> 时，<span class="tex-math">\dfrac{x}{y}&gt;1</span>，<span class="tex-math">\dfrac{1-x}{1-y}&lt;1</span>，<span class="tex-math">f'(x)&gt;0</span>．故 <span class="tex-math">f(x)</span> 的最小值 <span class="tex-math">f(y)=1</span>．(5)</p>
<p>由引理可得 <span class="tex-math">\dfrac{a_1^{2025}}{b_1^{2024}}+\dfrac{a_2^{2025}}{b_2^{2024}}+\dfrac{a_3^{2025}}{b_3^{2024}}\geqslant \dfrac{(a_1+a_2)^{2025}}{(b_1+b_2)^{2024}}+\dfrac{a_3^{2025}}{b_3^{2024}}\geqslant \dfrac{(a_1+a_2+a_3)^{2025}}{(b_1+b_2+b_3)^{2024}}</span>．(5)</p>
<p>上式等号成立 <span class="tex-math">\Leftrightarrow \dfrac{a_1}{b_1}=\dfrac{a_2}{b_2}=\dfrac{a_3}{b_3} \Leftrightarrow a_i=b_i,\ \forall i</span>．(5)</p>
</dd>
</dl>
</div>
