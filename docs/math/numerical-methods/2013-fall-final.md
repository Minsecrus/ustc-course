---
title: "2013 年秋季学期计算方法（B）期末试卷"
---

# 2013 年秋季学期计算方法（B）期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2013-fall-final.pdf) · [⬇️ 下载 PDF（60 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2013-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2013-fall-final/2013-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2013-fall-final-1.jpg) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2013-fall-final-2.jpg) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2013-fall-final-3.jpg) · [🗂️ 原始文件 4](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2013-fall-final-4.jpg) · [🗂️ 原始文件 5](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2013-fall-final-5.jpg)

</div>

<div class="exam-body" v-pre>
<p>说明：计算结果保留 4 位小数。</p>
</div>

## 一、（40 分）填空

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（10 分）对下列各数字写出具有 5 位有效数字的近似值，</p>
<p><span class="tex-math">123.467</span><span class="blank"></span>，<span class="tex-math">0.00123722</span><span class="blank"></span>，<span class="tex-math">8.000034</span><span class="blank"></span>，</p>
<p><span class="tex-math">9.000024\times 10^3</span><span class="blank"></span>，<span class="tex-math">4.382000</span><span class="blank"></span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（10 分）指出下列各数是几位有效数字，</p>
<p><span class="tex-math">3.0004</span><span class="blank"></span>，<span class="tex-math">-0.00300</span><span class="blank"></span>，<span class="tex-math">-9000</span><span class="blank"></span>，</p>
<p><span class="tex-math">9\times 10^3</span><span class="blank"></span>，<span class="tex-math">2\times 10^{-3}</span><span class="blank"></span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>（10 分）给出矩阵的 LU 分解， <span class="tex-math tex-display">A=\begin{pmatrix} 3 &amp; -1 &amp; 4\\[2pt] -1 &amp; 2 &amp; -2\\[2pt] 2 &amp; -3 &amp; -2\end{pmatrix}
=\begin{pmatrix} \underline{\hspace{1cm}}&amp; 0 &amp; 0\\[2pt] \underline{\hspace{1cm}}&amp; \underline{\hspace{1cm}}&amp; 0\\[2pt] \underline{\hspace{1cm}}&amp; \underline{\hspace{1cm}}&amp; \underline{\hspace{1cm}}\end{pmatrix}
\begin{pmatrix} 1 &amp; \underline{\hspace{1cm}}&amp; \underline{\hspace{1cm}}\\[2pt] 0 &amp; 1 &amp; \underline{\hspace{1cm}}\\[2pt] 0 &amp; 0 &amp; 1\end{pmatrix},</span> 并计算 <span class="tex-math">\|A\|_1=</span><span class="blank"></span>，<span class="tex-math">\|A\|_\infty=</span><span class="blank"></span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>（6 分）数值积分公式具有 <span class="tex-math">m</span> 阶代数精度是指<span class="blank"></span></p>
<p><span class="blank"></span></p>
<p><span class="tex-math">n+1</span> 个点的 Newton-Cotes 积分公式的代数精度至少是<span class="blank"></span>阶，<span class="tex-math">n+1</span> 个点的 Gauss 积分公式的代数精度为<span class="blank"></span>。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>（4 分）设 <span class="tex-math">\{l_i(x)\}_{i=0}^{n}\ (n\geqslant 2)</span> 是互不相同节点 <span class="tex-math">\{x_i\}_{i=0}^{n}</span> 上的 Lagrange 插值基函数，则 <span class="tex-math">\displaystyle\sum_{i=0}^{n} l_i(x)=</span><span class="blank"></span>，<span class="tex-math">\displaystyle\sum_{i=0}^{n} x_i l_i(x)=</span><span class="blank"></span>。</p>
</dd>
</dl>
</div>

## 二、（12 分）

<div class="exam-body" v-pre>
<p>给出函数表</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">x_i</span></th>
<th style="text-align: center;">0</th>
<th style="text-align: center;">1</th>
<th style="text-align: center;">2</th>
<th style="text-align: center;">4</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">f(x_i)</span></td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">16</td>
<td style="text-align: center;">46</td>
<td style="text-align: center;">88</td>
</tr>
</tbody>
</table>
</div>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>作出差商表，写出 Newton 插值多项式；</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>计算 <span class="tex-math">f(1.5)</span> 的近似值；</p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p>写出该插值多项式的误差表达式。</p>
</dd>
</dl>
</div>

## 三、（8 分）

<div class="exam-body" v-pre>
<p>给出下列数据用最小二乘原理求形如 <span class="tex-math">y=a+bx^2</span> 的经验公式。</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">x_i</span></th>
<th style="text-align: center;"><span class="tex-math">-0.70</span></th>
<th style="text-align: center;"><span class="tex-math">-0.50</span></th>
<th style="text-align: center;"><span class="tex-math">0.25</span></th>
<th style="text-align: center;"><span class="tex-math">0.75</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">f(x_i)</span></td>
<td style="text-align: center;">0.20</td>
<td style="text-align: center;">1.10</td>
<td style="text-align: center;">1.50</td>
<td style="text-align: center;">2.25</td>
</tr>
</tbody>
</table>
</div>
</div>

## 四、（10 分）

<div class="exam-body" v-pre>
<p>应用 Newton 迭代法求 <span class="tex-math">x^k-a=0</span> 的根，导出 <span class="tex-math">a&gt;0</span> 时开 <span class="tex-math">k</span> 次根式的迭代格式，并计算 <span class="tex-math">\sqrt[3]{9}</span>。（取初值为 2，迭代两步）</p>
</div>

## 五、（18 分）

<div class="exam-body" v-pre>
<p>已知 <span class="tex-math">A=\begin{pmatrix} 2 &amp; \alpha\\ 5\alpha &amp; 2\end{pmatrix}</span>，</p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>分别写出解线性方程组 <span class="tex-math">Ax=b</span> 的 Jacobi 和 Gauss-Seidel 迭代格式和迭代矩阵；</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>讨论以上两种迭代格式收敛时，<span class="tex-math">\alpha</span> 的取值范围。</p>
</dd>
</dl>
</div>

## 六、（12 分）

<div class="exam-body" v-pre>
<p>对常微分方程初值问题： <span class="tex-math tex-display">\begin{cases}
\dfrac{\,\mathrm{d}y}{\,\mathrm{d}x}=f(x,y),\quad a\leqslant x\leqslant b\\[6pt]
y(a)=y_0
\end{cases}</span> 其等价形式为： <span class="tex-math tex-display">y(x_{n+1})=y(x_{n-p})+\int_{x_{n-p}}^{x_{n+1}} f(x,y)\,\mathrm{d}x.</span> 推导对于 <span class="tex-math">p=3</span>，<span class="tex-math">q=2</span> 的显式线性多步格式。</p>
</div>
