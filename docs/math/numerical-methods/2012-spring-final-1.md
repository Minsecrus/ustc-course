---
title: "2012 年春季学期计算方法（B）期末试卷（第一套）"
---

# 2012 年春季学期计算方法（B）期末试卷（第一套）

<div class="exam-links">

阅读：**试题** / [答案](/math/numerical-methods/2012-spring-final-1-answers) / [试题+答案](/math/numerical-methods/2012-spring-final-1-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2012-spring-final-1.pdf) · [⬇️ 下载 PDF（67 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2012-spring-final-1.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2012-spring-final-1/2012-spring-final-1.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-1-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-1-2.jpg) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-1-3.jpg) · [🗂️ 原始文件 4](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-1-4.jpg) · [🗂️ 原始文件 5](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-1-5.jpg) · [🗂️ 原始文件 6](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-1-6.jpg)

</div>

<div class="exam-body" v-pre>
<p>说明：计算结果保留 4 位小数。</p>
</div>

## 一、填空

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（6 分）准确值 <span class="tex-math">x^*=0.715251828\cdots\cdots</span>，保留四位有效数字所得的近似值为<span class="blank"></span>，相对误差为<span class="blank"></span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（6 分）设 <span class="tex-math">A=\begin{pmatrix}-3 &amp; 2 &amp; -1\\ 4 &amp; -1 &amp; 1\\ 0 &amp; 5 &amp; -3\end{pmatrix}</span>，则 <span class="tex-math">\|A\|_1=\underline{\hspace{1.2cm}}</span>，<span class="tex-math">\|A\|_\infty=\underline{\hspace{1.2cm}}</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>（6 分）<span class="tex-math">n</span> 个积分节点的数值积分公式，最高能达到<span class="blank"></span>阶代数精度，达到时称<span class="blank"></span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>（6 分）解方程 <span class="tex-math">x^3+x-1=0</span>，用 Newton 迭代法格式为<span class="blank"></span>；用弦截法格式为<span class="blank"></span>.</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>（6 分）给出矩阵的 LU 分解。 <span class="tex-math tex-display">A=\begin{pmatrix}-2 &amp; 2 &amp; -4\\ 2 &amp; -1 &amp; 1\\ -1 &amp; 2 &amp; -3\end{pmatrix}
=\begin{pmatrix}1 &amp; 0 &amp; 0\\ \underline{\hspace{0.8cm}} &amp; 1 &amp; 0\\ \underline{\hspace{0.8cm}} &amp; \underline{\hspace{0.8cm}} &amp; 1\end{pmatrix}
\begin{pmatrix}\underline{\hspace{0.8cm}} &amp; \underline{\hspace{0.8cm}} &amp; \underline{\hspace{0.8cm}}\\ 0 &amp; \underline{\hspace{0.8cm}} &amp; \underline{\hspace{0.8cm}}\\ 0 &amp; 0 &amp; \underline{\hspace{0.8cm}}\end{pmatrix}.</span></p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>（6 分）Gauss 顺序消元法能进行的条件为<span class="blank"></span>，解 <span class="tex-math">n</span> 阶线性方程组的计算量大约为<span class="blank"></span>.</p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p>（6 分）<span class="tex-math">f(x)=x^4+2x-1</span>，满足 <span class="tex-math">h(-1)=f(-1)</span>，<span class="tex-math">h(0)=f(0)</span>，<span class="tex-math">h'(0)=f'(0)</span>，<span class="tex-math">h(1)=f(1)</span> 最低次的插值多项式为<span class="blank"></span>，插值误差为<span class="blank"></span>.</p>
</dd>
</dl>
</div>

## 二、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>二、</span></dt>
<dd>
<p>（12 分）下表为 <span class="tex-math">f(x)=\frac{4}{1+x^2}</span> 在 <span class="tex-math">[0,1]</span> 区间等分点上的函数值，分别用复化梯形和复化 Simpson 积分公式计算 <span class="tex-math">\int_0^1\frac{4}{1+x^2}\,\mathrm{d}x</span>.</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">x</span></th>
<th style="text-align: center;">0</th>
<th style="text-align: center;">0.125</th>
<th style="text-align: center;">0.25</th>
<th style="text-align: center;">0.375</th>
<th style="text-align: center;">0.5</th>
<th style="text-align: center;">0.675</th>
<th style="text-align: center;">0.75</th>
<th style="text-align: center;">0.875</th>
<th style="text-align: center;">1</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">f(x)</span></td>
<td style="text-align: center;">4</td>
<td style="text-align: center;">3.9385</td>
<td style="text-align: center;">3.7647</td>
<td style="text-align: center;">3.5068</td>
<td style="text-align: center;">3.200</td>
<td style="text-align: center;">2.8764</td>
<td style="text-align: center;">2.5600</td>
<td style="text-align: center;">2.2655</td>
<td style="text-align: center;">2</td>
</tr>
</tbody>
</table>
</div>
<p>（表中“0.675”原文如此。）</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（10 分）设有数据</p>
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">x_i</span></th>
<th style="text-align: center;">1</th>
<th style="text-align: center;">4</th>
<th style="text-align: center;">9</th>
<th style="text-align: center;">16</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">f(x_i)</span></td>
<td style="text-align: center;">2.96</td>
<td style="text-align: center;">5.04</td>
<td style="text-align: center;">6.88</td>
<td style="text-align: center;">9.24</td>
</tr>
</tbody>
</table>
<p>， 求 <span class="tex-math">y=a+b\sqrt{x}</span> 形式的拟合函数。</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（10 分）对某 3 阶矩阵 <span class="tex-math">A</span> 采用规范化幂法计算其模最大特征值，取初始向量 <span class="tex-math">x^{(0)}=(1,0,0)^T</span> 按照 <span class="tex-math">x^{(k+1)}=A\frac{x^{(k)}}{\|x^{(k)}\|_\infty}</span> 算得向量序列 <span class="tex-math">\{x^{(i)}\}</span> 如下表所示，请根据表格计算矩阵 <span class="tex-math">A</span> 的按模最大特征值和相应的特征向量，并简单说明理由.</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">i</span></th>
<th style="text-align: center;"><span class="tex-math">x^{(i)T}</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;"><span class="tex-math">(1,0,0)</span></td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;"><span class="tex-math">(-4.625,1.688,-1.125)</span></td>
</tr>
<tr>
<td style="text-align: center;">2</td>
<td style="text-align: center;"><span class="tex-math">(3.865,-1.095,0.7297)</span></td>
</tr>
<tr>
<td style="text-align: center;">3</td>
<td style="text-align: center;"><span class="tex-math">(-4.035,1.227,-0.8182)</span></td>
</tr>
<tr>
<td style="text-align: center;">4</td>
<td style="text-align: center;"><span class="tex-math">(3.991,-1.193,0.7955)</span></td>
</tr>
<tr>
<td style="text-align: center;">5</td>
<td style="text-align: center;"><span class="tex-math">(-4.002,1.202,-0.8011)</span></td>
</tr>
<tr>
<td style="text-align: center;">6</td>
<td style="text-align: center;"><span class="tex-math">(3.999,-1.200,0.7997)</span></td>
</tr>
<tr>
<td style="text-align: center;">7</td>
<td style="text-align: center;"><span class="tex-math">(-4.0,1.200,-0.8001)</span></td>
</tr>
<tr>
<td style="text-align: center;">8</td>
<td style="text-align: center;"><span class="tex-math">(4.0,-1.200,0.8000)</span></td>
</tr>
<tr>
<td style="text-align: center;">9</td>
<td style="text-align: center;"><span class="tex-math">(-4.0,1.200,-0.8000)</span></td>
</tr>
<tr>
<td style="text-align: center;">10</td>
<td style="text-align: center;"><span class="tex-math">(4.0,-1.200,0.8000)</span></td>
</tr>
</tbody>
</table>
</div>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（14 分）<span class="tex-math">A=\begin{bmatrix}1 &amp; 2 &amp; -2\\ 1 &amp; 1 &amp; 1\\ 2 &amp; 2 &amp; 1\end{bmatrix}</span>，<span class="tex-math">b=(1,2,3)^T</span>，用迭代法解方程组 <span class="tex-math">Ax=b</span>.</p>
<dl class="exam-list">
<dt><span>(1).</span></dt>
<dd>
<p>写出 Jacobi 迭代和 Gauss-Seidel 迭代的分量形式.</p>
</dd>
<dt><span>(2).</span></dt>
<dd>
<p>判断 (1) 中两种方法的收敛性，如果均收敛，说明哪一种方法收敛更快.</p>
</dd>
</dl>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（12 分）用线性多步法求初值问题 <span class="tex-math">\left\{\begin{array}{l}y'=f(x,y)\\ y(a)=y_0\end{array}\right.\ (a\le x\le b)</span> 的数值解（取等距分割），请构造 <span class="tex-math">p=1</span>，<span class="tex-math">q=2</span> 时的显式差分格式，并求出局部截断误差.</p>
</dd>
</dl>
</div>
