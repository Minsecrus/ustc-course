---
title: "2024 年秋季学期数学分析 B3 期中试卷"
---

# 2024 年秋季学期数学分析 B3 期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-b3/2024-fall-midterm-answers) / [试题+答案](/math/mathematical-analysis-b3/2024-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2024-fall-midterm.pdf) · [⬇️ 下载 PDF（55 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2024-fall-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2024-fall-midterm/2024-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/2024-fall-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>【30 分】如下三小问每问 10 分。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>叙述实数列的极限点与 <span class="tex-math">\mathbb{R}</span> 的子集的聚点的定义。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">a</span> 是实数列 <span class="tex-math">\{x_n\}</span> 的极限点，设 <span class="tex-math">\{x_n\}</span> 有子列 <span class="tex-math">\{y_n\}</span> 收敛于 <span class="tex-math">a</span>，并且对于任意 <span class="tex-math">n\ne m</span> 成立 <span class="tex-math">y_n\ne y_m</span>。证明：<span class="tex-math">a</span> 是数集 <span class="tex-math">\{x_1,x_2,\cdots\}</span> 的聚点。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">\{x_n\}</span> 是一个各项两两不同的有界实数列，且 <span class="tex-math">\displaystyle\lim_{n\to\infty}\bigl(x_{n+1}-x_n\bigr)=0</span>。证明：<span class="tex-math">\{x_n\}</span> 的极限点集合是一个闭区间，规定独点集合为退化闭区间。</p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>【30 分】设 <span class="tex-math">f</span> 是有界闭区间 <span class="tex-math">[a,b]</span> 上不恒为零的实值连续函数，设 <span class="tex-math">f(a)=f(b)=0</span>，且 <span class="tex-math">f^{-1}(0)=\{x\in[a,b]:f(x)=0\}</span> 为可数无限集合。如下四小问独立评分，且可用前面小问的结论。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>【5 分】证明：集合 <span class="tex-math">B=\{x\in[a,b]:f(x)\ne0\}</span> 是开集。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>【10 分】证明：<span class="tex-math">B</span> 可以表为一列两两不交的非空开区间之并 <span class="tex-math">\displaystyle B=\bigcup_{n=1}^{\infty}(a_n,b_n)</span>，且<br />
<span class="tex-math">{\displaystyle\lim_{n\to\infty}(b_n-a_n)=0}</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>【5 分】证明：正数列 <span class="tex-math">\{(b_n-a_n)\}</span> 里有最大项，将其记作 <span class="tex-math">c</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>【10 分】证明：对于任意 <span class="tex-math">\lambda\in(0,c)</span>，方程 <span class="tex-math">f(x)=f(x+\lambda)</span> 在 <span class="tex-math">[a,b]</span> 里有解。</p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>【40 分】设 <span class="tex-math">\gamma\in\mathbb{R}</span> 是无理数，设 <span class="tex-math">0&lt;a&lt;b&lt;1</span>。设 <span class="tex-math">\chi_{(a,b)}(x)</span> 为开区间 <span class="tex-math">(a,b)</span> 的特征函数，即，它在 <span class="tex-math">(a,b)</span> 上取值 <span class="tex-math">1</span>，在 <span class="tex-math">[0,1)\setminus(a,b)</span> 上取值 <span class="tex-math">0</span>；将之延拓为周期为 <span class="tex-math">1</span> 的函数，且仍记作 <span class="tex-math">\chi_{(a,b)}(x)</span>。如下四小问独立评分，每小问 10 分，解答时可用前面小问结论。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>回忆欧拉公式：对于任意 <span class="tex-math">x\in\mathbb{R}</span>，成立 <span class="tex-math">e^{\mathrm{i}x}=\cos x+\mathrm{i}\sin x</span>，其中 <span class="tex-math">\mathrm{i}=\sqrt{-1}</span>。证明：对于任意非零整数 <span class="tex-math">k</span>，成立 <span class="tex-math tex-display">\lim_{N\to\infty}\frac1N\sum_{n=1}^{N}e^{2\pi\mathrm{i}k\cdot n\gamma}=0.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：对于任意 <span class="tex-math">\epsilon&gt;0</span>，存在两个连续非负周期为 <span class="tex-math">1</span> 的函数 <span class="tex-math">f_\epsilon^+,f_\epsilon^-</span>，使得 <span class="tex-math">f_\epsilon^-\le\chi_{(a,b)}\le f_\epsilon^+</span> 以及 <span class="tex-math tex-display">b-a-2\epsilon\le\int_0^1f_\epsilon^-(x)\,\mathrm{d}x,\qquad\int_0^1f_\epsilon^+(x)\,\mathrm{d}x\le b-a+2\epsilon.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>证明：对于任意周期为 <span class="tex-math">1</span> 的连续函数 <span class="tex-math">f</span>，成立 <span class="tex-math tex-display">\lim_{N\to\infty}\frac1N\sum_{n=1}^{N}f(n\gamma)=\int_0^1f(x)\,\mathrm{d}x.</span> <strong>提示</strong>利用 Fejér 定理。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>证明 <span class="tex-math tex-display">\lim_{N\to\infty}\frac{\sharp\{1\le n\le N:\langle n\gamma\rangle\in(a,b)\}}{N}=b-a.</span> 这里 <span class="tex-math">\langle\gamma\rangle=\gamma-[\gamma]</span> 是 <span class="tex-math">\gamma</span> 的小数部分，<span class="tex-math">\sharp A</span> 表示有限集合 <span class="tex-math">A</span> 的元素个数。</p>
<p><strong>提示</strong>等价于证明 <span class="tex-math tex-display">\lim_{N\to\infty}\frac1N\sum_{n=1}^{N}\chi_{(a,b)}(n\gamma)=\int_0^1\chi_{(a,b)}(x)\,\mathrm{d}x.</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
