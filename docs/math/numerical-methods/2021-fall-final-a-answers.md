---
title: "2021 年秋季学期计算方法（B）期末试卷（A 卷）参考解答"
---

# 2021 年秋季学期计算方法（B）期末试卷（A 卷）参考解答

<div class="exam-links">

阅读：[试题](/math/numerical-methods/2021-fall-final-a) / **答案** / [试题+答案](/math/numerical-methods/2021-fall-final-a-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2021-fall-final-a-answers.pdf) · [⬇️ 下载 PDF（42 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2021-fall-final-a-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2021-fall-final-a/2021-fall-final-a.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2021-fall-final-a-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2021-fall-final-a-2.pdf)

</div>

<div class="exam-body" v-pre>
<p>（除特殊说明，计算过程和结果不进行近似。）</p>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{pmatrix} 7 &amp; 3 &amp; 1\\ 4 &amp; 5 &amp; 2\\ 4 &amp; 1 &amp; 6\end{pmatrix}
=\begin{pmatrix} 1 &amp; 0 &amp; 0\\[2pt] \dfrac{4}{7} &amp; 1 &amp; 0\\[8pt] \dfrac{4}{7} &amp; -\dfrac{5}{23} &amp; 1\end{pmatrix}
\begin{pmatrix} 7 &amp; 3 &amp; 1\\[2pt] 0 &amp; \dfrac{23}{7} &amp; \dfrac{10}{7}\\[8pt] 0 &amp; 0 &amp; \dfrac{132}{23}\end{pmatrix}</span></p>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>略。</p>
</dd>
<dt><span>3、</span></dt>
<dd>
<p><span class="tex-math">y(x)=1.7939e^{0.3285\sqrt{x}}</span>。</p>
</dd>
<dt><span>4、</span></dt>
<dd>
<p>（1）略；</p>
<p>（2）按模最小的特征值 <span class="tex-math">\lambda=1.70</span>，相应特征向量为 <span class="tex-math">X=(1.00,-0.30)^T</span>。</p>
</dd>
<dt><span>5、</span></dt>
<dd>
<p>Jacobi 迭代的迭代矩阵为：<span class="tex-math">\begin{pmatrix} 0 &amp; 0 &amp; -2a\\ 0 &amp; 0 &amp; 0\\ -2a &amp; 0 &amp; 0\end{pmatrix}</span>，收敛要求 <span class="tex-math">-\dfrac12&lt;a&lt;\dfrac12</span>；</p>
<p>Gauss-Seidel 迭代的迭代矩阵为：<span class="tex-math">\begin{pmatrix} 0 &amp; 0 &amp; -2a\\ 0 &amp; 0 &amp; 0\\ 0 &amp; 0 &amp; 4a^2\end{pmatrix}</span>，收敛要求 <span class="tex-math">-\dfrac12&lt;a&lt;\dfrac12</span>。</p>
</dd>
<dt><span>6、</span></dt>
<dd>
<p>（1）<span class="tex-math">A=\dfrac{9}{16}</span>，<span class="tex-math">B=\dfrac34</span>，<span class="tex-math">C=\dfrac{27}{16}</span>，<span class="tex-math">D=-\dfrac98</span>，具有 3 阶精度；</p>
<p>（2）误差为 <span class="tex-math">-\dfrac{21}{160}f^{(4)}(\eta)</span>，<span class="tex-math">-1\le\eta\le 2</span>。</p>
</dd>
<dt><span>7、</span></dt>
<dd>
<p>略。</p>
</dd>
<dt><span>8、</span></dt>
<dd>
<p>（1）<span class="tex-math">X^{(k+!)}=X^{(k)}-J^{-1}\big(X^{(k)}\big)F\big(X^{(k)}\big)</span>（原文如此，<span class="tex-math">X^{(k+!)}</span> 应为 <span class="tex-math">X^{(k+1)}</span>）；</p>
<p>（2） <span class="tex-math tex-display">J(X)=\begin{pmatrix}
2x_1 &amp; e^{x_2} &amp; \dfrac{\pi}{2}\sin\Big(\dfrac{\pi}{2}x_3\Big)\\[8pt]
3x_1^2 &amp; 3x_2^2 &amp; -1\\[4pt]
4 &amp; 2x_2 &amp; -\dfrac{1}{x_3+2}
\end{pmatrix},</span> <span class="tex-math tex-display">J\big(X^{(0)}\big)=\begin{pmatrix}
2.0000 &amp; 2.7183 &amp; 1.5708\\
3.0000 &amp; 3.0000 &amp; -1.0000\\
4.0000 &amp; 2.0000 &amp; -0.3333
\end{pmatrix},\qquad
X^{(1)}=\begin{pmatrix} 0.4171\\ 0.1806\\ 0.7931\end{pmatrix}.</span></p>
</dd>
</dl>
</div>
