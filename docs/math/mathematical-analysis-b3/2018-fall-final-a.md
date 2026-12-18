---
title: "2018 年秋季学期数学分析 B3 期末试卷（A 卷）"
---

# 2018 年秋季学期数学分析 B3 期末试卷（A 卷）

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-b3/2018-fall-final-a-answers) / [试题+答案](/math/mathematical-analysis-b3/2018-fall-final-a-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2018-fall-final-a.pdf) · [⬇️ 下载 PDF（66 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2018-fall-final-a.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2018-fall-final-a/2018-fall-final-a.tex) · [🗂️ 原合集（第 1-4 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/mathematical-analysis-b3-2018-fall-final-ab.pdf)

</div>

<div class="exam-body" v-pre>
<p><strong>除第一题之外，所有题目的解答要求具备详细的论理过程。</strong></p>
<dl class="exam-list">
<dt><span>问题一</span></dt>
<dd>
<p>（12分）用<span class="tex-math">\epsilon-N</span>或者<span class="tex-math">\epsilon-\delta</span>语言重新叙述如下命题。</p>
<p><strong>1a.</strong> 实数列<span class="tex-math">\{x_n\}</span>是Cauchy列。</p>
<p><strong>1b.</strong> 定义在<span class="tex-math">[0,1]</span>上的实值函数<span class="tex-math">f</span>一致连续。</p>
</dd>
<dt><span>问题二</span></dt>
<dd>
<p>（12分）设<span class="tex-math">U</span>是<span class="tex-math">n</span>维欧氏空间<span class="tex-math">\mathbb R^n</span>中的有界开子集，<span class="tex-math">\partial U</span>是<span class="tex-math">U</span>的边界集合，并且<span class="tex-math">K\subset U</span>是<span class="tex-math">\mathbb R^n</span>的紧致子集。证明：<span class="tex-math">\partial U</span>不是空集，并且<span class="tex-math">d(K,\partial U):=\inf\{|x-y|:x\in K,\ y\in\partial U\}&gt;0</span>。</p>
</dd>
<dt><span>问题三</span></dt>
<dd>
<p>（10分）设<span class="tex-math">f</span>是实直线<span class="tex-math">\mathbb R</span>上的<span class="tex-math">2\pi</span>周期函数，<span class="tex-math">f</span>在<span class="tex-math">[-\pi,\pi]</span>上黎曼可积，且<span class="tex-math">x_0\in[-\pi,\pi]</span>。证明：如果<span class="tex-math">f</span>在<span class="tex-math">x_0</span>处连续，那么<span class="tex-math">\lim_{N\to\infty}\sigma_Nf(x_0)=f(x_0)</span>，其中<span class="tex-math">\sigma_Nf(x)</span>是<span class="tex-math">f(x)</span>与Fejér核 <span class="tex-math tex-display">K_N(x)=\frac{1}{2(N+1)}\left(\frac{\sin\frac{N+1}{2}x}{\sin\frac x2}\right)^2</span> 的周期卷积。</p>
</dd>
<dt><span>问题四</span></dt>
<dd>
<p>（14分）设<span class="tex-math">\langle\cdot,\cdot\rangle</span>为<span class="tex-math">n</span>维欧氏空间<span class="tex-math">\mathbb R^n</span>上的欧氏内积，给定<span class="tex-math">x',y'\in\mathbb R^n</span>，<span class="tex-math">t'\in\mathbb R</span>。</p>
<p><strong>4A</strong> 设<span class="tex-math">\phi(x,y,t)=\bigl(x+x',y+y',t+t'+\langle x,y'\rangle-\langle x',y\rangle\bigr)</span>，其中<span class="tex-math">x,y\in\mathbb R^n</span>，<span class="tex-math">t\in\mathbb R</span>。证明<span class="tex-math">\phi</span>为<span class="tex-math">(2n+1)</span>维欧氏空间<span class="tex-math">\mathbb R^{2n+1}</span>到自身的<span class="tex-math">C^1</span>参数变换。</p>
<p><strong>4B</strong> 设<span class="tex-math">f</span>是<span class="tex-math">\mathbb R^{2n+1}</span>上具有紧致支集的连续函数。证明 <span class="tex-math tex-display">\int_{\mathbb R^{2n+1}}f\bigl(\phi(x,y,t)\bigr)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}t=\int_{\mathbb R^{2n+1}}f(x,y,t)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}t.</span></p>
</dd>
<dt><span>问题五</span></dt>
<dd>
<p>（10分）设<span class="tex-math">f</span>与<span class="tex-math">g</span>为实直线<span class="tex-math">\mathbb R</span>上的<span class="tex-math">C^1</span>实值函数，<span class="tex-math">f(1)=g(1)=0</span>，并且<span class="tex-math">\bigl(f'(1)\bigr)^2\ne\bigl(g'(1)\bigr)^2</span>。定义映射 <span class="tex-math tex-display">F:\mathbb R^3\to\mathbb R^2,\quad(x,y,z)\mapsto\bigl(f(xy)+g(yz),f(yz)+g(xy)\bigr).</span> 证明：<span class="tex-math">F(x,y,z)=0</span>在点<span class="tex-math">(1,1,1)</span>附近有解<span class="tex-math">(y,z)=\bigl(y(x),z(x)\bigr)</span>。</p>
</dd>
<dt><span>问题六</span></dt>
<dd>
<p>（14分）设<span class="tex-math">D=(0,1)\times(0,1)</span>，称<span class="tex-math">P=(x,y)\in D</span>为有理点，如果它的两个坐标<span class="tex-math">x,y</span>都是有理数。此时我们用既约分数表示有理点<span class="tex-math">P\in D</span>的坐标<span class="tex-math">P=\left(\frac pq,\frac{p'}{q'}\right)</span>，其中<span class="tex-math">(p,q)=(p',q')=1</span>。如下定义黎曼函数<span class="tex-math">f</span>：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>当<span class="tex-math">P=\left(\frac pq,\frac{p'}{q'}\right)</span>为既约分数表示的有理点的时候，定义<span class="tex-math">f(P)=\frac1{qq'}</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>当<span class="tex-math">P</span>不是有理点时，定义<span class="tex-math">f(P)=0</span>。</p>
</dd>
</dl>
<p>证明：<span class="tex-math">f</span>在非有理点处连续，并且<span class="tex-math">\iint_Df(x,y)\,\mathrm{d}x\,\mathrm{d}y=0</span>。</p>
</dd>
<dt><span>问题七</span></dt>
<dd>
<p>（14分）设<span class="tex-math">T=\left\{(x,y,z)\in\mathbb R^3\,\middle|\,\varphi(x,y,z):=(x^2+y^2+z^2+R^2-r^2)^2-4R^2(x^2+y^2)=0\right\}</span>，其中<span class="tex-math">R&gt;r&gt;0</span>为常数。</p>
<p><strong>7A</strong> 证明<span class="tex-math">T</span>为<span class="tex-math">\mathbb R^3</span>中的<span class="tex-math">C^1</span>曲面。</p>
<p><strong>7B</strong> 证明定义在<span class="tex-math">T</span>上的函数<span class="tex-math">f(x,y,z)=x^2+y^2+z^2</span>能取到最大值，并求出该值。</p>
</dd>
<dt><span>问题八</span></dt>
<dd>
<p>（14分）设<span class="tex-math">\{f_n\}</span>是有限闭区间<span class="tex-math">[a,b]</span>上的黎曼可积函数列，且<span class="tex-math">\{f_n\}</span>一致收敛于<span class="tex-math">f</span>。</p>
<p><strong>8A</strong> 证明数列<span class="tex-math">a_n=\int_a^bf_n(x)\,\mathrm{d}x</span>收敛，设其极限为<span class="tex-math">a</span>。</p>
<p><strong>8B</strong> 证明<span class="tex-math">f</span>在<span class="tex-math">[a,b]</span>上黎曼可积并且<span class="tex-math">\int_a^bf(x)\,\mathrm{d}x=a</span>。</p>
</dd>
</dl>
</div>
