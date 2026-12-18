---
title: "2009 年秋季学期计算方法（B）期末试卷"
---

# 2009 年秋季学期计算方法（B）期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2009-fall-final.pdf) · [⬇️ 下载 PDF（59 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2009-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2009-fall-final/2009-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2009-fall-final-1.jpg) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2009-fall-final-2.jpg) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2009-fall-final-3.jpg) · [🗂️ 原始文件 4](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2009-fall-final-4.jpg)

</div>

<div class="exam-body" v-pre>
<p>说明：计算中保留 4 位小数。</p>
</div>

## 一、填空（30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（6 分）设 <span class="tex-math">A=\begin{pmatrix} 5 &amp; -2 &amp; 1\\ 4 &amp; 0 &amp; 5\\ -1 &amp; 5 &amp; 2\end{pmatrix}</span>，则 <span class="tex-math">\|A\|_1=</span><span class="blank"></span>，<span class="tex-math">\|A\|_\infty=</span><span class="blank"></span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（6 分）<span class="tex-math">n</span> 个积分节点的插值型数值积分公式代数精度至少可以达到<span class="blank"></span>阶，至多可以达到<span class="blank"></span>阶。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（6 分）已知 <span class="tex-math">f(0)=0,\ f'(0)=-3,\ f(1)=1,\ f'(1)=9</span>，则 <span class="tex-math">f</span> 的 3 次 Hermite 插值多项式为<span class="blank"></span>，截断误差为<span class="blank"></span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（6 分）对方阵 <span class="tex-math">A=\begin{pmatrix} 1 &amp; -2 &amp; 3\\ 2 &amp; -3 &amp; 5\\ -1 &amp; 5 &amp; -4\end{pmatrix}</span> 进行 Doolittle 分解（即分解为一单位下三角阵与一上三角阵之积）为：<span class="blank"></span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（6 分）用规范化幂法求矩阵 <span class="tex-math tex-display">A=\begin{pmatrix} 0.2558 &amp; 1.4884 &amp; 3.4142\\ -1.2558 &amp; 3.5116 &amp; -0.4142\\ 0.8449 &amp; -2.6899 &amp; 3.8284\end{pmatrix}</span> 的模最大特征值，取初值 <span class="tex-math">x^{(0)}=(1,-1,0)^T</span> 迭代 20 步后得 <span class="tex-math">x^{(20)}=(2.7979,-2.7979,5.5958)^T</span>，则 <span class="tex-math">A</span> 的按模最大特征值为<span class="blank"></span>，对应的特征向量为<span class="blank"></span>。</p>
</dd>
</dl>
</div>

## 二、解答题（70 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>6.</span></dt>
<dd>
<p>（12 分）设函数由下表给出，分别用复化梯形和复化 simpson 积分公式计算 <span class="tex-math">\displaystyle\int_{0.6}^{1.8} f(x)\,\mathrm{d}x</span>。</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">x</span></th>
<th style="text-align: center;">0.6</th>
<th style="text-align: center;">0.8</th>
<th style="text-align: center;">1.0</th>
<th style="text-align: center;">1.2</th>
<th style="text-align: center;">1.4</th>
<th style="text-align: center;">1.6</th>
<th style="text-align: center;">1.8</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">f(x)</span></td>
<td style="text-align: center;">5.7</td>
<td style="text-align: center;">4.6</td>
<td style="text-align: center;">3.5</td>
<td style="text-align: center;">3.7</td>
<td style="text-align: center;">4.9</td>
<td style="text-align: center;">5.2</td>
<td style="text-align: center;">5.5</td>
</tr>
</tbody>
</table>
</div>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（12 分）用牛顿迭代法计算 <span class="tex-math">\sqrt{1+\sqrt{5}}</span>，初值取 <span class="tex-math">2.0000</span>，迭代 3 步。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>（10 分）用形如 <span class="tex-math">\dfrac{1}{y}=a+\dfrac{b}{x}</span> 的函数拟合下列数据：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">x_i</span></th>
<th style="text-align: center;">1.00</th>
<th style="text-align: center;">2.00</th>
<th style="text-align: center;">4.00</th>
<th style="text-align: center;">5.00</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">y_i</span></td>
<td style="text-align: center;">0.33</td>
<td style="text-align: center;">0.40</td>
<td style="text-align: center;">0.44</td>
<td style="text-align: center;">0.45</td>
</tr>
</tbody>
</table>
</div>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>（12 分）设 <span class="tex-math">A=\begin{pmatrix} 1 &amp; 2 &amp; 0\\ 1 &amp; -1 &amp; t\\ 0 &amp; t &amp; -1\end{pmatrix}</span>，<span class="tex-math">b=\begin{pmatrix} 1\\ 2\\ 3\end{pmatrix}</span>，用 Gauss-seidel 迭代法解线性方程组 <span class="tex-math">Ax=b</span>。写出迭代格式与迭代矩阵，并给出迭代收敛的充要条件。</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>（16 分）给定初值问题 <span class="tex-math">\begin{cases} \dfrac{\,\mathrm{d}y}{\,\mathrm{d}x}=xy\\[4pt] y(2.0)=1.0\end{cases}</span><span class="tex-math">(2.0\le x\le 3.0)</span>，取等距分割且 <span class="tex-math">h=0.2</span>。</p>
<dl class="exam-list">
<dt><span>1）</span></dt>
<dd>
<p>构造 <span class="tex-math">p=0,\ q=2</span> 时的显式 Adam’s 公式。</p>
</dd>
<dt><span>2）</span></dt>
<dd>
<p>应用三阶的 Runge-kutta 公式求上述差分格式的必需初值，并用上述 Adam’s 公式求微分方程的数值解。 <span class="tex-math tex-display">\begin{cases}
y_{n+1}=y_n+\dfrac{h}{6}(k_1+4k_2+k_3)\\[4pt]
k_1=f(x_n,y_n)\\[2pt]
k_2=f\Bigl(x_n+\dfrac{1}{2}h,\ y_n+\dfrac{1}{2}hk_1\Bigr)\\[4pt]
k_3=f(x_n+h,\ y_n-hk_1+2hk_2)
\end{cases}</span></p>
</dd>
</dl>
</dd>
<dt><span>11.</span></dt>
<dd>
<p>（8 分）设 <span class="tex-math">l_0(x),l_1(x),\cdots,l_n(x)</span> 是以 <span class="tex-math">x_0,x_1,\cdots,x_n</span> 为节点的 Lagrange 插值基函数，求 <span class="tex-math">l_0(x)</span> 以 <span class="tex-math">\{x_0,x_1,\cdots,x_n\}</span> 为节点的 Newton 插值表达式。</p>
</dd>
</dl>
</div>
