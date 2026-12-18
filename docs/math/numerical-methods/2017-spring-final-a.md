---
title: "2017 年春季学期计算方法（B）期末试卷（A 卷）"
---

# 2017 年春季学期计算方法（B）期末试卷（A 卷）

<div class="exam-links">

阅读：**试题** / [答案](/math/numerical-methods/2017-spring-final-a-answers) / [试题+答案](/math/numerical-methods/2017-spring-final-a-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2017-spring-final-a.pdf) · [⬇️ 下载 PDF（58 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2017-spring-final-a.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2017-spring-final-a/2017-spring-final-a.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2017-spring-final-a.doc)

</div>

<div class="exam-body" v-pre>
<p>（所有计算保留 4 位小数）</p>
</div>

## 一．填空题（36 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>写出 <span class="tex-math">x=0.000714247</span> 的五位有效数字的近似值 <span class="blank"></span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知 <span class="tex-math">A=\begin{pmatrix} 1 &amp; 7 &amp; -9\\ 0 &amp; -13 &amp; -10\\ 0 &amp; 21 &amp; 16\end{pmatrix}</span>，则 <span class="tex-math">\|A\|_1=\underline{\hspace{2cm}}</span>，<span class="tex-math">\|A\|_\infty=\underline{\hspace{2cm}}</span>，<span class="tex-math">\rho(A)=\underline{\hspace{2cm}}</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>计算矩阵按模最大特征值的方法是<span class="blank"></span>，计算矩阵按模最小特征值的方法是<span class="blank"></span>，计算实对称矩阵全部特征值的方法是<span class="blank"></span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">l_0(x),l_1(x),l_2(x),l_3(x)</span> 是以互异的 <span class="tex-math">x_0,x_1,x_2,x_3</span> 为节点的 Lagrange 插值基函数则 <span class="tex-math tex-display">\sum_{i=0}^{3} l_i(x)(x_i+2)^3=\underline{\hspace{3cm}}</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">f(x)</span> 为 n 次多项式，<span class="tex-math">n&gt;5</span>，由数据 <span class="tex-math">f(0),\ f'(0),\ f(1),\ f'(1),\ f''(1)</span>，构造插值多项式的插值余项为<span class="blank"></span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>n 个节点的数值积分公式至多可以达到<span class="blank"></span>阶代数精度。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>完成下列差商表</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">i</span></th>
<th style="text-align: center;"><span class="tex-math">x_i</span></th>
<th style="text-align: center;"><span class="tex-math">f(x_i)</span></th>
<th style="text-align: center;"><span class="tex-math">f[x_{i-1},x_i]</span></th>
<th style="text-align: center;"><span class="tex-math">f[x_{i-2},x_{i-1},x_i]</span></th>
<th style="text-align: center;"><span class="tex-math">f[x_{i-3},x_{i-2},x_{i-1},x_i]</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;"><span class="tex-math">-1</span></td>
<td style="text-align: center;"><span class="tex-math">-5</span></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"><span class="tex-math">-7</span></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;">2</td>
<td style="text-align: center;"><span class="tex-math">1</span></td>
<td style="text-align: center;"><span class="tex-math">-3</span></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;">3</td>
<td style="text-align: center;"><span class="tex-math">2</span></td>
<td style="text-align: center;"><span class="tex-math">13</span></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
</tr>
</tbody>
</table>
</div>
</dd>
</dl>
</div>

## 二．（12 分）

<div class="exam-body" v-pre>
<p>给出下列数据</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">x_i</span></th>
<th style="text-align: center;">1.10</th>
<th style="text-align: center;">1.20</th>
<th style="text-align: center;">1.30</th>
<th style="text-align: center;">1.50</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">y_i</span></td>
<td style="text-align: center;">1.21</td>
<td style="text-align: center;">2.37</td>
<td style="text-align: center;">3.52</td>
<td style="text-align: center;">4.29</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\ln(y_i)</span></td>
<td style="text-align: center;">0.19</td>
<td style="text-align: center;">0.86</td>
<td style="text-align: center;">1.26</td>
<td style="text-align: center;">1.46</td>
</tr>
</tbody>
</table>
</div>
<p>用最小二乘法求形如 <span class="tex-math">y(x)=ae^{bx}</span> 的经验公式。</p>
</div>

## 三．（12 分）

<div class="exam-body" v-pre>
<p>设函数由下表给出</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">x</span></th>
<th style="text-align: center;">1.20</th>
<th style="text-align: center;">1.25</th>
<th style="text-align: center;">1.30</th>
<th style="text-align: center;">1.50</th>
<th style="text-align: center;">1.70</th>
<th style="text-align: center;">1.75</th>
<th style="text-align: center;">1.80</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">f(x)</span></td>
<td style="text-align: center;">3.90</td>
<td style="text-align: center;">4.20</td>
<td style="text-align: center;">3.70</td>
<td style="text-align: center;">4.30</td>
<td style="text-align: center;">5.10</td>
<td style="text-align: center;">5.60</td>
<td style="text-align: center;">4.90</td>
</tr>
</tbody>
</table>
</div>
<p>写出复化 Simpson（辛普森）公式，并用复化辛普森公式计算 <span class="tex-math">\displaystyle\int_{1.2}^{1.8} f(x)\,dx</span>。</p>
</div>

## 四．（15 分）

<div class="exam-body" v-pre>
<p>已知方程组 <span class="tex-math tex-display">\begin{pmatrix} 1 &amp; -1 &amp; \alpha\\ 1 &amp; 1 &amp; 0\\ \alpha &amp; 0 &amp; 1\end{pmatrix}
\begin{pmatrix} x_1\\ x_2\\ x_3\end{pmatrix}
=\begin{pmatrix} b_1\\ b_2\\ b_3\end{pmatrix}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>写出解方程组 Jacobi 迭代格式；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>写出解方程组 Gauss-Seidel 迭代格式；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求出 Gauss-Seidel 迭代矩阵；</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>讨论 Gauss-Seidel 迭代收敛的充要条件.</p>
</dd>
</dl>
</div>

## 五．（15 分）

<div class="exam-body" v-pre>
<p>常微分方程初值问题 <span class="tex-math tex-display">\left\{\begin{aligned}
&amp;\frac{dy}{dx}=f(x,y),\quad (a\le x\le b)\\
&amp;y(a)=y_0
\end{aligned}\right.</span> 用线性多步法构造 <span class="tex-math">p=3,\ q=2</span> 的显式格式的求解公式。</p>
</div>

## 六．（5 分）

<div class="exam-body" v-pre>
<p>推导用 Doolittle 分解求解线性方程组 <span class="tex-math">Ax=b</span> 的公式，其中 <span class="tex-math">A</span> 是 <span class="tex-math">n</span> 阶方阵，<span class="tex-math">A=LU</span>，<span class="tex-math">L</span> 是单位下三角阵，<span class="tex-math">U</span> 是上三角阵。</p>
</div>

## 七．（5 分）

<div class="exam-body" v-pre>
<p>证明：求非线性方程 <span class="tex-math">f(x)=0</span> 的根的牛顿迭代法是二阶方法。</p>
</div>
