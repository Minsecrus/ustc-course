---
title: "2024 年春季学期实分析（H）期中试卷"
---

# 2024 年春季学期实分析（H）期中试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/real-analysis/pdf/2024-spring-midterm-h.pdf) · [⬇️ 下载 PDF（62 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/real-analysis/pdf/2024-spring-midterm-h.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/real-analysis/latex/2024-spring-midterm-h/2024-spring-midterm-h.tex)

</div>

<div class="exam-body" v-pre>
<p>（共 10 题）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（10分）叙述 <span class="tex-math">[a,b]</span> 中 Lebeguec（原文如此）可测函数的定义. 并解释为何在 Lebesgue 积分论中必须引入可测函数的概念。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（10分）判断下列说法是否正确，证明或举反例：</p>
<p>假设 <span class="tex-math">f:[a,b]\longrightarrow[a,b]</span> 是单调增加的连续函数，而且既是单射又是满射，则 <span class="tex-math">[a,b]</span> 中任意 Lebesgue 可测子集在 <span class="tex-math">f</span> 映照下的原像必是 Lebesgue 可测集。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（10分）假设 <span class="tex-math">k\in\mathbb{N}</span>，<span class="tex-math">a_1^k,\cdots,a_n^k,b_k\in\mathbb{R}</span> 而且 <span class="tex-math tex-display">(a_1^k)^2+\cdots(a_n^k)^2=1.\quad\text{（原文如此）}</span> 我们定义 <span class="tex-math tex-display">E_k=\bigl\{x=(x_1,\cdots,x_n)\in\mathbb{R}^n : a_1^k x_1+\cdots+a_n^k x_n=b_k\bigr\}.</span> 证明 <span class="tex-math tex-display">\bigcup_{k=1}^{\infty}E_k\neq\mathbb{R}^n.</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（10分）假设 <span class="tex-math">f:\mathbb{R}\longrightarrow\overline{\mathbb{R}}</span> 定义为 <span class="tex-math tex-display">f(x)=\begin{cases}
\dfrac{1}{x^2}, &amp; x\in\mathbb{R}\setminus\{0\}\\[3ex]
+\infty, &amp; x=0.
\end{cases}</span> <strong>由 Lebesgue 可积函数的定义出发</strong>，证明该函数在 <span class="tex-math">\mathbb{R}</span> 上不是 Lebesgue 可积函数（利用其它方法，得分为零）。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（10分）假设 <span class="tex-math">f:[a,b]\longrightarrow\overline{\mathbb{R}}</span> 是非负有界可测函数，证明 <span class="tex-math tex-display">\int_{[a,b]}f(x)dx=\inf_{f\leqslant\psi}\int_{[a,b]}\psi(x)dx</span> 其中 <span class="tex-math">\psi:[a,b]\longrightarrow\overline{\mathbb{R}}</span> 是非负简单可测函数。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（10分）考虑函数列 <span class="tex-math tex-display">\Bigl\{f_{1,1},f_{2,1},f_{2,2},\cdots,f_{n,1},f_{n,2},\cdots,f_{n,n},\cdots\Bigr\}.</span> 其中 <span class="tex-math">f_{n,j}:[0,1]\longrightarrow\mathbb{R}</span> 定义如下： <span class="tex-math tex-display">f_{n,j}(x)=\chi_{[\frac{j-1}{n},\frac{j}{n})}(x),\qquad j=1,\cdots,n;\qquad n\in\mathbb{N}.</span> 说明该函数列是否在下列意义下收敛：</p>
<p>以测度收敛，逐点收敛，几乎处处收敛，几乎一致收敛，以 <span class="tex-math">L^1</span> 收敛。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（10分）判断下列说法是否正确，证明或举反例：</p>
<p>假设 <span class="tex-math">E\subset\mathbb{R}</span> 是 Lebesgue 可测集合，而且 <span class="tex-math">E</span> 是闭集，<span class="tex-math">m(E)=1</span>，则 <span class="tex-math">E</span> 必有内点。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>（10分）假设 <span class="tex-math">E\subset\mathbb{R}^n</span> 是一个有限测度的可测集. 函数 <span class="tex-math">f:\mathbb{R}^n\longrightarrow\mathbb{R}</span> 定义为 <span class="tex-math tex-display">f(x)=\int_E\chi_{x+E}(y)dy.</span> 证明：函数 <span class="tex-math">f</span> 在 <span class="tex-math">0\in\mathbb{R}^n</span> 处是连续的。</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>（10分）假设 <span class="tex-math">g\colon[0,1]\to[0,1]</span> 是 Lebesgue 可测函数，<span class="tex-math">f\colon[0,1]\to\mathbb{R}</span> 是连续函数，并且 <span class="tex-math">f(0)\leqslant f(1)</span>。证明下列极限存在并且属于区间 <span class="tex-math">[f(0),f(1)]</span>： <span class="tex-math tex-display">\lim_{n\to\infty}\int_0^1 f\bigl((g(x))^n\bigr)\,dx.</span></p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>（10分）假设 <span class="tex-math">\alpha&gt;0</span>. 函数 <span class="tex-math">G:(0,+\infty)\longrightarrow\mathbb{R}</span> 定义为 <span class="tex-math tex-display">G(x)=\int_0^{+\infty}e^{-x(t+t^{-1})}(t^{1+\alpha}+t^{1-\alpha})dt.</span> 证明：<span class="tex-math">G</span> 是良好定义的，并且 <span class="tex-math">G\in C^{\infty}(0,+\infty)</span>.</p>
</dd>
</dl>
</div>
