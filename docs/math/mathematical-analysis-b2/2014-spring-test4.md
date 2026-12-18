---
title: "2014 年春季学期数学分析 B2 第四次测试试卷"
---

# 2014 年春季学期数学分析 B2 第四次测试试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-b2/2014-spring-test4-answers) / [试题+答案](/math/mathematical-analysis-b2/2014-spring-test4-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2014-spring-test4.pdf) · [⬇️ 下载 PDF（50 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2014-spring-test4.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2014-spring-test4/2014-spring-test4.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（16分，每小题8分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>有限闭区间 <span class="tex-math">[a,b]</span> 上的可积且平方可积的函数一定是绝对可积的。这个命题是否成立？如成立，请证明；否则给出反例。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>把函数 <span class="tex-math">f(x)=x^3</span> 在区间 <span class="tex-math">[1,2]</span> 上按周期为1进行 Fourier 展开，那么得到的 Fourier 级数的收敛域是什么？在这个收敛域上，级数是否一致收敛？这个级数在 <span class="tex-math">x=0</span> 处的值是多少？</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（30分）设 <span class="tex-math">f(x)=|x|,\ x\in[-\pi,\pi]</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（5分）把 <span class="tex-math">f</span> 延拓到整个直线上，称为周期为 <span class="tex-math">2\pi</span> 的函数。写出延拓后函数的定义；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（10分）计算出 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[-\pi,\pi]</span> 上展开得到的 Fourier 级数；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>（5分）上述 Fourier 级数是否收敛？若收敛，极限是什么？请说明理由。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>（10分）求下述两个级数的和：</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{1}{(2n-1)^2}</span>；</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{1}{(2n-1)^4}</span>。</p>
</dd>
</dl>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">f</span> 在 <span class="tex-math">[-\pi,\pi]</span> 上可导，<span class="tex-math">f'</span> 可积且平方可积。如果 <span class="tex-math">f(-\pi)=f(\pi)</span>，证明： <span class="tex-math tex-display">\lim_{n\to+\infty}na_n=\lim_{n\to+\infty}nb_n=0,</span> 其中 <span class="tex-math">a_n</span> 和 <span class="tex-math">b_n</span> 为 <span class="tex-math">f</span> 在 <span class="tex-math">[-\pi,\pi]</span> 上的 Fourier 系数。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（24分）考虑函数族： <span class="tex-math tex-display">N_1(x)=\begin{cases}1,&amp;0\le x&lt;1,\\0,&amp;\text{else},\end{cases}
\qquad N_m(x)=\int_0^1N_{m-1}(x-t)\,\mathrm{d}t,\quad m\ge2.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（10分）证明：<span class="tex-math">\displaystyle N_m(x)=\underbrace{N_1(x)*N_1(x)*\cdots*N_1(x)}_{m\text{项}}</span>，其中 <span class="tex-math">*</span> 表示卷积运算。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（10分）给出 <span class="tex-math">N_m(x)</span> 的 Fourier 变换 <span class="tex-math">F[N_m](\lambda)</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>（4分）当 <span class="tex-math">m=1,2,\ldots</span> 时，<span class="tex-math">F[N_m](\lambda)</span> 经 Fourier 逆变换的结果是什么？请说明理由。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（20分，每小题10分）考虑函数 <span class="tex-math">f(x)=e^{-\beta x}</span>，其中 <span class="tex-math">\beta&gt;0,\ x&gt;0</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>计算 <span class="tex-math">f(x)</span> 的 Fourier 正弦变换的表达式；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>利用上述结果，证明：当 <span class="tex-math">\alpha&gt;0,\ \beta&gt;0</span> 时，有 <span class="tex-math tex-display">\int_0^{+\infty}\frac{x\sin\beta x}{\alpha^2+x^2}\,\mathrm{d}x=\frac\pi2e^{-\alpha\beta}.</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
