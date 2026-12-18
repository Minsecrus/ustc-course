---
title: "2018 年秋季学期数学分析 B3 期末试卷（B 卷）"
---

# 2018 年秋季学期数学分析 B3 期末试卷（B 卷）

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-b3/2018-fall-final-b-answers) / [试题+答案](/math/mathematical-analysis-b3/2018-fall-final-b-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2018-fall-final-b.pdf) · [⬇️ 下载 PDF（63 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2018-fall-final-b.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2018-fall-final-b/2018-fall-final-b.tex) · [🗂️ 原合集（第 5-6 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/mathematical-analysis-b3-2018-fall-final-ab.pdf)

</div>

<div class="exam-body" v-pre>
<p><strong>除第一题之外，所有题目的解答要求具备详细的论理过程。</strong></p>
<dl class="exam-list">
<dt><span>问题一</span></dt>
<dd>
<p>（12分）用<span class="tex-math">\epsilon-N</span>或者<span class="tex-math">\epsilon-\delta</span>语言重新叙述如下命题。</p>
<p><strong>1a.</strong> 定义在实直线<span class="tex-math">\mathbb R</span>的子集<span class="tex-math">D</span>上的实值函数<span class="tex-math">f:D\to\mathbb R</span>在<span class="tex-math">x_0\in D</span>处连续。</p>
<p><strong>1b.</strong> 定义在<span class="tex-math">[0,1]</span>上的实值函数列<span class="tex-math">\{f_n\}</span>一致收敛。</p>
</dd>
<dt><span>问题二</span></dt>
<dd>
<p>（12分）设<span class="tex-math">K</span>是<span class="tex-math">n</span>维欧氏空间<span class="tex-math">\mathbb R^n</span>的紧致集合，并且<span class="tex-math">K</span>中每个点都是孤立点，i.e. 对于任意<span class="tex-math">x\in K</span>，存在以<span class="tex-math">x</span>为心的开球<span class="tex-math">B</span>，使得<span class="tex-math">B\cap K=\{x\}</span>。证明：<span class="tex-math">K</span>是有限集合。</p>
</dd>
<dt><span>问题三</span></dt>
<dd>
<p>（10分）设<span class="tex-math">f</span>是实直线<span class="tex-math">\mathbb R</span>上的<span class="tex-math">2\pi</span>周期连续函数。证明：<span class="tex-math">\sigma_Nf</span>一致收敛于<span class="tex-math">f</span>，其中<span class="tex-math">\sigma_Nf(x)</span>是<span class="tex-math">f(x)</span>与Fejér核 <span class="tex-math tex-display">K_N(x)=\frac{1}{2(N+1)}\left(\frac{\sin\frac{N+1}{2}x}{\sin\frac x2}\right)^2</span> 的周期卷积。</p>
</dd>
<dt><span>问题四</span></dt>
<dd>
<p>（14分）设<span class="tex-math">\langle\cdot,\cdot\rangle</span>为<span class="tex-math">n</span>维欧氏空间<span class="tex-math">\mathbb R^n</span>上的欧氏内积，给定<span class="tex-math">x',y'\in\mathbb R^n</span>，<span class="tex-math">t'\in\mathbb R</span>。</p>
<p><strong>4A</strong> 设<span class="tex-math">\psi(x,y,t)=\bigl(x-x',y-y',t-t'+\langle x',y\rangle-\langle x,y'\rangle\bigr)</span>，其中<span class="tex-math">x,y\in\mathbb R^n</span>，<span class="tex-math">t\in\mathbb R</span>。证明<span class="tex-math">\psi</span>为<span class="tex-math">(2n+1)</span>维欧氏空间<span class="tex-math">\mathbb R^{2n+1}</span>到自身的<span class="tex-math">C^1</span>参数变换。</p>
<p><strong>4B</strong> 设<span class="tex-math">f</span>是<span class="tex-math">\mathbb R^{2n+1}</span>上具有紧致支集的连续函数。证明 <span class="tex-math tex-display">\int_{\mathbb R^{2n+1}}f\bigl(\psi(x,y,t)\bigr)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}t=\int_{\mathbb R^{2n+1}}f(x,y,t)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}t.</span></p>
</dd>
<dt><span>问题五</span></dt>
<dd>
<p>（10分）设<span class="tex-math">f</span>与<span class="tex-math">g</span>为实直线<span class="tex-math">\mathbb R</span>上的<span class="tex-math">C^1</span>实值函数，<span class="tex-math">f(1)=g(1)</span>，并且<span class="tex-math">\bigl(f'(1)\bigr)^2\ne\bigl(g'(1)\bigr)^2</span>。定义映射 <span class="tex-math tex-display">F:\mathbb R^3\to\mathbb R^2,\quad(x,y,z)\mapsto\bigl(f(xy)-g(yz),f(yz)-g(xy)\bigr).</span> 证明：<span class="tex-math">F(x,y,z)=0</span>在点<span class="tex-math">(1,1,1)</span>附近有解<span class="tex-math">(y,z)=\bigl(y(x),z(x)\bigr)</span>。</p>
</dd>
<dt><span>问题六</span></dt>
<dd>
<p>（14分）将有限闭区间<span class="tex-math">[a,b]</span>上的实值连续函数全体记作<span class="tex-math">C[a,b]</span>。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>证明<span class="tex-math">\|f\|_1:=\int_a^b|f(x)|\,\mathrm{d}x</span>为<span class="tex-math">C[a,b]</span>上的范数。</p>
</dd>
</dl>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>证明赋范空间<span class="tex-math">\bigl(C[a,b],\|\cdot\|_1\bigr)</span>不完备。</p>
</dd>
</dl>
</dd>
<dt><span>问题七</span></dt>
<dd>
<p>（14分）设<span class="tex-math">E=\left\{(x,y,z)\in\mathbb R^3\,\middle|\,\varphi(x,y,z):=\frac{x^2}{a^2}+\frac{y^2}{b^2}+\frac{z^2}{b^2}=1\right\}</span>，其中<span class="tex-math">a&gt;b&gt;0</span>为常数。</p>
<p><strong>7A</strong> 证明<span class="tex-math">T</span>（原文如此，应为<span class="tex-math">E</span>）为<span class="tex-math">\mathbb R^3</span>中的<span class="tex-math">C^1</span>曲面。</p>
<p><strong>7B</strong> 证明定义在<span class="tex-math">E</span>上的函数<span class="tex-math">f(x,y,z)=x^2+y^2+z^2</span>能取到最大值，并求出该值。</p>
</dd>
<dt><span>问题八</span></dt>
<dd>
<p>（14分）设<span class="tex-math">\{f_n\}</span>是<span class="tex-math">\mathbb R^2</span>上的Jordan可测集合<span class="tex-math">D</span>上的黎曼可积函数列，且<span class="tex-math">\{f_n\}</span>在<span class="tex-math">D</span>上一致收敛于<span class="tex-math">f</span>。</p>
<p><strong>8A</strong> 证明数列<span class="tex-math">a_n:=\iint_Df_n(x,y)\,\mathrm{d}x\,\mathrm{d}y</span>收敛，设其极限为<span class="tex-math">a</span>。</p>
<p><strong>8B</strong> 证明<span class="tex-math">f</span>在<span class="tex-math">D</span>上黎曼可积并且<span class="tex-math">\iint_Df(x,y)\,\mathrm{d}x\,\mathrm{d}y=a</span>。</p>
</dd>
</dl>
</div>
