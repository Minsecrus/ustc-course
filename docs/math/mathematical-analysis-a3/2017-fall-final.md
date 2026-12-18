---
title: "2017 年秋季学期数学分析 A3 期末试卷"
---

# 2017 年秋季学期数学分析 A3 期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-a3/2017-fall-final-answers) / [试题+答案](/math/mathematical-analysis-a3/2017-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/pdf/2017-fall-final.pdf) · [⬇️ 下载 PDF（48 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a3/pdf/2017-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/latex/2017-fall-final/2017-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/raw/2017-fall-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/raw/2017-fall-final-2.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>判断题（简述原因）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}a_n</span> 收敛是否蕴含 <span class="tex-math">\lim_{n\to\infty}a_n=0</span>？</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>积分 <span class="tex-math">\displaystyle\int_1^{+\infty}f(x)\,\mathrm{d}x</span> 收敛是否蕴含 <span class="tex-math">\lim_{x\to+\infty}f(x)=0</span>？</p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>请叙述含参反常积分 <span class="tex-math">\displaystyle\int_a^{+\infty}f(x,u)\,\mathrm{d}x</span> 关于 <span class="tex-math">u\in I</span>（<span class="tex-math">I</span> 是区间）上一致收敛的定义与柯西收敛原理。</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>计算题</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{a\to0}\int_0^1x^2\cos(ax)\,\mathrm{d}x</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>计算极限 <span class="tex-math">\displaystyle\lim_{n\to\infty}\int_0^{+\infty}e^{-x^n}\,\mathrm{d}x</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>令含参积分 <span class="tex-math">\displaystyle\phi(u):=\int_0^u\frac{\ln(1+ux)}x\,\mathrm{d}x</span>，<span class="tex-math">(u\in\mathbb R)</span>，求 <span class="tex-math">\phi'(u)</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>计算 <span class="tex-math">e^{-\beta x}</span> 的正弦傅立叶变换，其中 <span class="tex-math">\beta,x&gt;0</span>。</p>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：反常积分 <span class="tex-math">\displaystyle\int_0^{+\infty}\frac{\sin x}{x^u}\,\mathrm{d}x</span> 在 <span class="tex-math">u\in(0,1]</span> 上条件收敛。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：<span class="tex-math">\displaystyle\phi(a):=\int_0^{+\infty}e^{-ax}\frac{\sin x}{x}\,\mathrm{d}x</span> 关于 <span class="tex-math">a\in[0,+\infty)</span> 一致收敛。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>计算(2)中的 <span class="tex-math">\phi(a)</span> 的导数，并借此求出 <span class="tex-math">\phi(a)</span> 的表达式，其中 <span class="tex-math">a\ge0</span>。</p>
</dd>
</dl>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>求 <span class="tex-math">f(x)=\operatorname{sgn}(x)</span>，<span class="tex-math">|x|\le\pi</span> 的傅立叶级数，并借此计算 <span class="tex-math">\displaystyle\sum_{n=0}^{\infty}\frac1{(2n+1)^2}</span> 和 <span class="tex-math">\displaystyle\sum_{n=0}^{\infty}\frac1{(2n+1)^4}</span>。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>令积分核 <span class="tex-math tex-display">K_n(x,t):=\begin{cases}n,&amp;t\in[x-\frac1{2n},x+\frac1{2n}],\\0,&amp;t\in(-\infty,x-\frac1{2n})\cup(x+\frac1{2n},+\infty).\end{cases}</span> 设 <span class="tex-math">f\in C(\mathbb R)</span> 且 <span class="tex-math">|x|\ge1</span> 时 <span class="tex-math">f(x)=0</span>。令 <span class="tex-math">\displaystyle f_n(x):=\int_{\mathbb R}f(t)K_n(x,t)\,\mathrm{d}t</span>。证明：<span class="tex-math">f_n(x)</span> 在 <span class="tex-math">\mathbb R</span> 一致收敛于 <span class="tex-math">f(x)</span>。</p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>令 <span class="tex-math">\displaystyle\phi(u):=\int_1^{+\infty}\frac{\cos ux}{1+x^2}\,\mathrm{d}x</span>，其中 <span class="tex-math">u</span> 是非负实数。（原卷勘误：<span class="tex-math">\phi(u)</span> 的积分式应该是从 <span class="tex-math">x=1</span> 开始积分，而不是 <span class="tex-math">x=0</span> 开始。）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">\phi(u)</span> 关于 <span class="tex-math">u\in[0,+\infty)</span> 是一致收敛的。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：<span class="tex-math">\phi(u)</span> 在 <span class="tex-math">[0,\pi]</span> 上至少有一个零点。</p>
</dd>
</dl>
</dd>
</dl>
</div>
