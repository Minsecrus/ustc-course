---
title: "2011 年春季学期计算方法期末试卷及参考解答"
---

# 2011 年春季学期计算方法期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/numerical-methods/2011-spring-final) / [答案](/math/numerical-methods/2011-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2011-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（65 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2011-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2011-spring-final/2011-spring-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-spring-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-spring-final-2.jpg) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-spring-final-3.jpg) · [🗂️ 原始文件 4](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-spring-final-4.jpg) · [🗂️ 原始文件 5](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-spring-final-5.jpg) · [🗂️ 原始文件 6](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-spring-final-6.jpg) · [🗂️ 原始文件 7](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-spring-final-7.jpg)

</div>

<div class="exam-body" v-pre>
<p>说明：计算结果保留 4 位小数。</p>
</div>

## 一、填空题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（6 分）设 <span class="tex-math">f(x)=2x^7+x^3+1</span>，则 <span class="tex-math">f[2^0,2^1]=\underline{\hspace{2cm}}</span>，<span class="tex-math">f[2^0,2^1,\cdots,2^7]=\underline{\hspace{2cm}}</span>，<span class="tex-math">f[2^0,2^1,\cdots,2^8]=\underline{\hspace{2cm}}</span>；</p>
<p><strong>【解答】</strong> （第一空原答案空缺），2，0</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（6 分）设 <span class="tex-math">A=\begin{pmatrix} 1 &amp; 2\\ -1 &amp; 2\end{pmatrix}</span>，则 <span class="tex-math">\|A\|_1=\underline{\hspace{2cm}}</span>，<span class="tex-math">\|A\|_\infty=\underline{\hspace{2cm}}</span>，<span class="tex-math">\rho(A)=\underline{\hspace{2cm}}</span>。</p>
<p><strong>【解答】</strong> 4，3，（第三空原答案空缺）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（6 分）做 Dolittle 分解 <span class="tex-math tex-display">\begin{pmatrix} 3 &amp; 0 &amp; 2\\ 0 &amp; 2 &amp; 1\\ -2 &amp; 1 &amp; 2\end{pmatrix}
=\begin{pmatrix} 1 &amp; 0 &amp; 0\\ \underline{\hspace{0.8cm}}&amp; 1 &amp; 0\\ \underline{\hspace{0.8cm}}&amp; \underline{\hspace{0.8cm}}&amp; 1\end{pmatrix}
\begin{pmatrix} \underline{\hspace{0.8cm}}&amp; \underline{\hspace{0.8cm}}&amp; \underline{\hspace{0.8cm}}\\ 0 &amp; \underline{\hspace{0.8cm}}&amp; \underline{\hspace{0.8cm}}\\ 0 &amp; 0 &amp; \underline{\hspace{0.8cm}}\end{pmatrix}</span></p>
</dd>
</dl>
</div>

## 二、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>4.</span></dt>
<dd>
<p>（10 分）试对如下数据作出 <span class="tex-math">y(x)=ax^3+b</span> 形式的拟合函数：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">x_i</span></th>
<th style="text-align: center;">1.0</th>
<th style="text-align: center;">2.0</th>
<th style="text-align: center;">3.0</th>
<th style="text-align: center;">4.0</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">y_i</span></td>
<td style="text-align: center;">2.0</td>
<td style="text-align: center;">4.0</td>
<td style="text-align: center;">3.2</td>
<td style="text-align: center;">5.0</td>
</tr>
</tbody>
</table>
</div>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{pmatrix} 4890 &amp; 100\\ 100 &amp; 4\end{pmatrix}
\begin{pmatrix} a\\ b\end{pmatrix}
=\begin{pmatrix} 440.4\\ 14.2\end{pmatrix}</span> <span class="tex-math tex-display">\begin{pmatrix} 0.0357\\ 2.6567\end{pmatrix}</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">f(x)=x^5+x+1</span>，试构造一个最低阶的插值多项式 <span class="tex-math">q(x)</span> 满足条件 <span class="tex-math tex-display">q(-1)=f(-1),\quad q(0)=f(0),\quad q(1)=f(1),\quad q'(0)=f'(0),</span> 并写出误差表达式。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（12 分）用幂法求矩阵 <span class="tex-math">A=\begin{pmatrix} 9 &amp; -29 &amp; 13\\ -2 &amp; 6 &amp; -2\\ -10 &amp; 34 &amp; -14\end{pmatrix}</span> 的特征值，以某初值开始，若干步后，得到如下结果，试分析矩阵 <span class="tex-math">A</span> 的按模最大特征值和相应的特征向量。</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">k</span></th>
<th style="text-align: left;"><span class="tex-math">X_k</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">\cdot\cdot</span></td>
<td style="text-align: left;"><span class="tex-math">\cdots</span></td>
</tr>
<tr>
<td style="text-align: center;">6</td>
<td style="text-align: left;"><span class="tex-math">(-12.8014,\ 6.9905,\ 19.7919)</span></td>
</tr>
<tr>
<td style="text-align: center;">7</td>
<td style="text-align: left;"><span class="tex-math">(-60.6427,\ 27.962,\ 88.6047)</span></td>
</tr>
<tr>
<td style="text-align: center;">8</td>
<td style="text-align: left;"><span class="tex-math">(-204.8219,\ 111.8481,\ 316.6699)</span></td>
</tr>
<tr>
<td style="text-align: center;">9</td>
<td style="text-align: left;"><span class="tex-math">(-970.2823,\ 447.3923,\ 1417.6747)</span></td>
</tr>
<tr>
<td style="text-align: center;">10</td>
<td style="text-align: left;"><span class="tex-math">(-3277.1495,\ 1789.5697,\ 5066.7192)</span></td>
</tr>
</tbody>
</table>
</div>
<p><strong>【解答】</strong> 4，<span class="tex-math">-4</span>，（原答案仅此，其后空缺）</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（14 分）用牛顿迭代求如下的非线性方程组的根，要求误差 <span class="tex-math">\epsilon&lt;10^{-5}</span>，取初值为 <span class="tex-math">(2.006,-2.003)^T</span>， <span class="tex-math tex-display">\begin{cases}
x^2+y^3+2x=0\\
x^3+y^2+5y=2
\end{cases}</span></p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{pmatrix} 6.012 &amp; 12.036\\ 12.0721 &amp; 0.994\end{pmatrix},\quad
\begin{pmatrix} 0\\ 0.0692\end{pmatrix},\quad (2,-2)</span> <span class="tex-math tex-display">\begin{pmatrix} 6.0 &amp; 12.0\\ 12.0 &amp; 1.\end{pmatrix},\quad
\begin{pmatrix} 0\\ 0.0\end{pmatrix},\quad (2,-2)</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>（18 分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>讨论用 Jacobi 迭代和 Gauss-Seidel 迭代解 <span class="tex-math">Ax=b</span> 时的收敛性，如果收敛，比较那种方法收敛较快，其中 <span class="tex-math">A=\begin{pmatrix} 3 &amp; 0 &amp; 2\\ 0 &amp; 2 &amp; 1\\ -2 &amp; 1 &amp; 2\end{pmatrix}</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>用 Gauss-Seidel 迭代解方程组 <span class="tex-math tex-display">\begin{cases}
2x_1-x_2+x_3=-5\\
x_1+5x_2-x_3=5\\
x_1-x_2+10x_3=10
\end{cases}</span> 取初值为 <span class="tex-math">x^{(0)}=(1,1,1)^T</span>，迭代 2 步。</p>
</dd>
</dl>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>（18 分）对于常微分方程初值问题： <span class="tex-math tex-display">\begin{cases}
\dfrac{dy}{dx}=f(x,y),\ a\leqslant x\leqslant b\\[4pt]
y(a)=y_0
\end{cases}</span> 其等价形式为：<span class="tex-math">y(x_{n+1})=y(x_{n-p})+\int_{x_{n-p}}^{x_{n+1}} f(x,y)\,dx</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对于下列情形，分别推导出该常微分方程的线性多步法格式，</p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p><span class="tex-math">p=0</span>，积分点取 <span class="tex-math">x_n,x_{n-1}</span>；</p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p><span class="tex-math">p=1</span>，积分点取 <span class="tex-math">x_{n+1},x_n,x_{n-1}</span>；</p>
</dd>
</dl>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>分析 (1) 中格式 (A) 的局部截断误差；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>试构造该常微分方程的一种预估－校正格式。</p>
</dd>
</dl>
</dd>
</dl>
</div>
