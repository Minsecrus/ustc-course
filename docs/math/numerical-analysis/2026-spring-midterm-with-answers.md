---
title: "2026 年春季学期数值分析期中试卷及参考解答"
---

# 2026 年春季学期数值分析期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/numerical-analysis/2026-spring-midterm) / [答案](/math/numerical-analysis/2026-spring-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-analysis/pdf/2026-spring-midterm-with-answers.pdf) · [⬇️ 下载 PDF（59 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-analysis/pdf/2026-spring-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-analysis/latex/2026-spring-midterm/2026-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-analysis/raw/2026-spring-midterm.pdf)

</div>

## 第一题

<div class="exam-body" v-pre>
<p>(1) 定义 <span class="tex-math">x_0=-1,\ x_1=0,\ x_2=1</span>。对 <span class="tex-math">f(x_0)=1,\ f'(x_0)=2,\ f(x_1)=3,\ f(x_2)=4</span>，构造差商表。</p>
<p>(2) 对上述条件，求 Newton 插值多项式。</p>
</div>

## 第二题

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f\in C^{2n+2}[a,b]</span>，对结点 <span class="tex-math">a\le x_0&lt;x_1&lt;\ldots&lt;x_n\le b</span> 做 Hermite 插值，得到唯一的次数不超过 <span class="tex-math">2n+1</span> 的多项式 <span class="tex-math">p(x)</span>。证明：对 <span class="tex-math">\forall x\in[a,b]</span>，存在 <span class="tex-math">\varepsilon_x\in(a,b)</span> 让 <span class="tex-math tex-display">f(x)-p(x)=\frac{f^{(2n+2)}(\varepsilon_x)}{(2n+2)!}\Pi_{i=0}^{n}(x-x_i)^2.</span></p>
</div>

## 第三题

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">u\in H^r_{per}[0,2\pi]</span>，定义 <span class="tex-math tex-display">P_{2N}u=\sum_{|n|\le N}\hat{u}_n e^{inx}.</span> 这里，<span class="tex-math">\hat{u}_n</span> 是第 <span class="tex-math">n</span> 个傅里叶系数。请估计 <span class="tex-math tex-display">\|u-P_{2N}u\|_{L^\infty[0,2\pi]}.</span></p>
</div>

## 第四题

<div class="exam-body" v-pre>
<p>对 <span class="tex-math">p(x)=x^3+ax^2+bx+c</span>，求最优的系数 <span class="tex-math">a,b,c</span>，让它与下表数据实现最佳的平方逼近。</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">x</span></th>
<th style="text-align: center;">1</th>
<th style="text-align: center;">2</th>
<th style="text-align: center;">3</th>
<th style="text-align: center;">4</th>
<th style="text-align: center;">5</th>
<th style="text-align: center;">6</th>
<th style="text-align: center;">7</th>
<th style="text-align: center;">8</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">y</span></td>
<td style="text-align: center;">6</td>
<td style="text-align: center;">2</td>
<td style="text-align: center;">3</td>
<td style="text-align: center;">9</td>
<td style="text-align: center;">14</td>
<td style="text-align: center;">10</td>
<td style="text-align: center;">8</td>
<td style="text-align: center;">5</td>
</tr>
</tbody>
</table>
</div>
<p><strong>【解答】</strong> 提示（试卷上没有这个提示，它是我整理试题时加的）： <span class="tex-math tex-display">\begin{gathered}
\left(
\begin{pmatrix}
1^2 &amp; 2^2 &amp; 3^2 &amp; 4^2 &amp; 5^2 &amp; 6^2 &amp; 7^2 &amp; 8^2\\
1 &amp; 2 &amp; 3 &amp; 4 &amp; 5 &amp; 6 &amp; 7 &amp; 8\\
1 &amp; 1 &amp; 1 &amp; 1 &amp; 1 &amp; 1 &amp; 1 &amp; 1
\end{pmatrix}
\begin{pmatrix}
1^2 &amp; 1 &amp; 1\\
2^2 &amp; 2 &amp; 1\\
3^2 &amp; 3 &amp; 1\\
4^2 &amp; 4 &amp; 1\\
5^2 &amp; 5 &amp; 1\\
6^2 &amp; 6 &amp; 1\\
7^2 &amp; 7 &amp; 1\\
8^2 &amp; 8 &amp; 1
\end{pmatrix}
\right)^{-1}\\
\cdot
\begin{pmatrix}
1^2 &amp; 2^2 &amp; 3^2 &amp; 4^2 &amp; 5^2 &amp; 6^2 &amp; 7^2 &amp; 8^2\\
1 &amp; 2 &amp; 3 &amp; 4 &amp; 5 &amp; 6 &amp; 7 &amp; 8\\
1 &amp; 1 &amp; 1 &amp; 1 &amp; 1 &amp; 1 &amp; 1 &amp; 1
\end{pmatrix}
\begin{pmatrix}
6-1^3\\
2-2^3\\
3-3^3\\
9-4^3\\
14-5^3\\
10-6^3\\
8-7^3\\
5-8^3
\end{pmatrix}
=
\begin{pmatrix}
-\frac{2335}{168}\\[4pt]
\frac{9353}{168}\\[4pt]
-\frac{2855}{56}
\end{pmatrix}.
\end{gathered}</span> 即 <span class="tex-math">a=-\dfrac{2335}{168}</span>，<span class="tex-math">b=\dfrac{9353}{168}</span>，<span class="tex-math">c=-\dfrac{2855}{56}</span>。</p>
</div>

## 第五题

<div class="exam-body" v-pre>
<p>对 <span class="tex-math">p(x)=x^2+ax+b</span>，分别对范数 <span class="tex-math tex-display">\|p\|_\infty=\max_{x\in[-1,1]}|p(x)|,\qquad \|p\|_{L^2}=\sqrt{\int_{-1}^{1}p^2(x)dx},</span> 求使之最小的 <span class="tex-math">(a,b)</span>。</p>
</div>

## 第六题

<div class="exam-body" v-pre>
<p>(1) 用 <span class="tex-math">w_0f(-\alpha)+w_1f(\alpha)</span> 来逼近 <span class="tex-math">\int_{-1}^{1}f(x)dx</span>，其中 <span class="tex-math">\alpha\in(0,1]</span>。证明：此逼近对所有线性函数是精确的，等价于 <span class="tex-math">w_0=w_1=1</span>，且之与 <span class="tex-math">\alpha</span> 无关。</p>
<p>(2) 若要求 (1) 中的逼近对任何二次函数是精确的，求 <span class="tex-math">\alpha</span>。</p>
</div>

## 第七题

<div class="exam-body" v-pre>
<p>(1) 定义权函数 <span class="tex-math">w(x)=x^2,\ x\in[-1,1]</span>。构造加权 <span class="tex-math">w</span> 的 <span class="tex-math">L^2[-1,1]</span> 内积下的 0，1，2 次正交多项式。</p>
<p>(2) 给出 (1) 中加权内积下，对应的二结点和三结点的 Gauss 插值。</p>
</div>
