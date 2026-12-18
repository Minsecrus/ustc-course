---
title: "2018 年秋季学期数学分析 A1 期末试卷"
---

# 2018 年秋季学期数学分析 A1 期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-a1/2018-fall-final-answers) / [试题+答案](/math/mathematical-analysis-a1/2018-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/pdf/2018-fall-final.pdf) · [⬇️ 下载 PDF（54 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a1/pdf/2018-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/latex/2018-fall-final/2018-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/raw/2018-fall-final.pdf)

</div>

### 一、（每小题8分）叙述和计算题（给出必要的计算步骤）。

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>叙述带积分余项的 Taylor 展开公式。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求极限 <span class="tex-math">\displaystyle\lim_{x\to+\infty}\left(x\sin\frac1x\right)^{x^2}</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求极限 <span class="tex-math">\displaystyle\lim_{n\to+\infty}\sum_{k=1}^n\frac{n+\sin n}{n^2+k^2}</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>计算无穷积分 <span class="tex-math">\displaystyle\int_2^{+\infty}\frac{x\ln x}{(x^2-1)^2}\,\mathrm{d}x</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>求方程 <span class="tex-math">\displaystyle\begin{cases}x=\dfrac{c^2}a\cos^3t,\\y=\dfrac{c^2}b\sin^3t\end{cases}</span>（<span class="tex-math">a&gt;b&gt;0,c^2=a^2-b^2,0\le t\le2\pi</span>）所表示曲线的弧长。</p>
</dd>
</dl>
</div>

### 二、（10分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">[0,1]\cap\mathbb Q=\{r_1,r_2,\ldots,r_n,\ldots\}</span>，其中 <span class="tex-math">\mathbb Q</span> 表示有理数集，<span class="tex-math">f_n(x)=\chi_{\{r_1,r_2,\ldots,r_n\}}(x)</span>，其中 <span class="tex-math">\displaystyle\chi_A(x)=\begin{cases}1,&amp;x\in A,\\0,&amp;x\notin A,\end{cases}</span> 问下式是否成立（需说明理由）： <span class="tex-math tex-display">\lim_{n\to+\infty}\int_0^1 f_n(x)\,\mathrm{d}x=\int_0^1\lim_{n\to+\infty}f_n(x)\,\mathrm{d}x\ ?</span> （注：此处的积分是普通的黎曼积分。）</p>
</div>

### 三、（10分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\alpha,\beta\in\mathbb R</span>，其中 <span class="tex-math">\mathbb R</span> 表示实数集，<span class="tex-math">\displaystyle f(x)=\begin{cases}x^\alpha\sin\dfrac1{x^\beta},&amp;x\in(0,1],\\0,&amp;x=0.\end{cases}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>问当且仅当 <span class="tex-math">\alpha,\beta</span> 取何值时，<span class="tex-math">f(x)</span> 在区间 <span class="tex-math">[0,1]</span> 上黎曼可积（需说明理由）？（注：此处的黎曼可积是普通的黎曼可积，不包含广义黎曼可积。）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>问当且仅当 <span class="tex-math">\alpha,\beta</span> 取何值时，<span class="tex-math">f(x)</span> 在区间 <span class="tex-math">[0,1]</span> 上有原函数（需说明理由）？</p>
</dd>
</dl>
</div>

### 四、（10分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">(0,+\infty)</span> 上连续，无穷积分 <span class="tex-math">\displaystyle\int_1^{+\infty}f(x)\,\mathrm{d}x</span> 收敛，且 <span class="tex-math">\displaystyle\lim_{x\to+\infty}f(x)=a</span>，证明：<span class="tex-math">a=0</span>。</p>
</div>

### 五、（10分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">(0,+\infty)</span> 上连续，且满足 <span class="tex-math">\int_0^x f(t)\,\mathrm{d}t=\frac12xf(x)\ (\forall x&gt;0)</span>。证明：<span class="tex-math">f(x)=cx</span>（<span class="tex-math">c</span> 是常数）。</p>
</div>

### 六、（10分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[-1,1]</span> 上连续，证明：<span class="tex-math">\displaystyle\lim_{h\to0^+}\int_{-1}^1\frac h{h^2+x^2}f(x)\,\mathrm{d}x=\pi f(0)</span>。</p>
</div>

### 七、（10分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 上具有连续的导函数，且 <span class="tex-math">f(0)=f(1)=f(\frac12)=0</span>，满足 <span class="tex-math tex-display">\left(\int_0^1f(x)\,\mathrm{d}x\right)^2=\frac1{12}\int_0^1(f'(x))^2\,\mathrm{d}x.</span> 证明：<span class="tex-math">f(x)\equiv0</span>。</p>
</div>
