---
title: "2012 年春季学期计算方法（B）期末试卷（第一套）及参考解答"
---

# 2012 年春季学期计算方法（B）期末试卷（第一套）及参考解答

<div class="exam-links">

阅读：[试题](/math/numerical-methods/2012-spring-final-1) / [答案](/math/numerical-methods/2012-spring-final-1-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2012-spring-final-1-with-answers.pdf) · [⬇️ 下载 PDF（85 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2012-spring-final-1-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2012-spring-final-1/2012-spring-final-1.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-1-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-1-2.jpg) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-1-3.jpg) · [🗂️ 原始文件 4](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-1-4.jpg) · [🗂️ 原始文件 5](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-1-5.jpg) · [🗂️ 原始文件 6](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-1-6.jpg)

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
<p><strong>【解答】</strong> （说明：本卷解答转录自原卷照片上考生的手写作答，并非官方答案；部分题目未作答或未写完，按原样转录。）</p>
<p>近似值为 <span class="tex-math">0.7153</span>；相对误差为 <span class="tex-math">6.73497\times10^{-5}</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（6 分）设 <span class="tex-math">A=\begin{pmatrix}-3 &amp; 2 &amp; -1\\ 4 &amp; -1 &amp; 1\\ 0 &amp; 5 &amp; -3\end{pmatrix}</span>，则 <span class="tex-math">\|A\|_1=\underline{\hspace{1.2cm}}</span>，<span class="tex-math">\|A\|_\infty=\underline{\hspace{1.2cm}}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\|A\|_1=8</span>（空内原字有涂改，上方另写 <span class="tex-math">8</span>），<span class="tex-math">\|A\|_\infty=8</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>（6 分）<span class="tex-math">n</span> 个积分节点的数值积分公式，最高能达到<span class="blank"></span>阶代数精度，达到时称<span class="blank"></span></p>
<p><strong>【解答】</strong> <span class="tex-math">2n-1</span>；Gauss-Legendre 积分.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>（6 分）解方程 <span class="tex-math">x^3+x-1=0</span>，用 Newton 迭代法格式为<span class="blank"></span>；用弦截法格式为<span class="blank"></span>.</p>
<p><strong>【解答】</strong> Newton 迭代法格式（分子处有涂改后重写）： <span class="tex-math tex-display">x_{n+1}=x_n-\frac{x_n^3+x_n-1}{3x_n^2+1};</span> 弦截法格式： <span class="tex-math tex-display">x_{n+1}=x_n-\frac{x_n^3+x_n-1}{x_n^3+x_n-x_{n-1}^3-x_{n-1}}\cdot(x_n-x_{n-1}).</span></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>（6 分）给出矩阵的 LU 分解。 <span class="tex-math tex-display">A=\begin{pmatrix}-2 &amp; 2 &amp; -4\\ 2 &amp; -1 &amp; 1\\ -1 &amp; 2 &amp; -3\end{pmatrix}
=\begin{pmatrix}1 &amp; 0 &amp; 0\\ \underline{\hspace{0.8cm}} &amp; 1 &amp; 0\\ \underline{\hspace{0.8cm}} &amp; \underline{\hspace{0.8cm}} &amp; 1\end{pmatrix}
\begin{pmatrix}\underline{\hspace{0.8cm}} &amp; \underline{\hspace{0.8cm}} &amp; \underline{\hspace{0.8cm}}\\ 0 &amp; \underline{\hspace{0.8cm}} &amp; \underline{\hspace{0.8cm}}\\ 0 &amp; 0 &amp; \underline{\hspace{0.8cm}}\end{pmatrix}.</span></p>
<p><strong>【解答】</strong> 原卷仅在 <span class="tex-math">U</span> 的第 1 行第 1 列填写了 <span class="tex-math">-2</span>，其余各空未填。</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>（6 分）Gauss 顺序消元法能进行的条件为<span class="blank"></span>，解 <span class="tex-math">n</span> 阶线性方程组的计算量大约为<span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">a_{ii}^{(k)}\neq 0</span>；<span class="tex-math">O(n^3)</span>.</p>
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
<p><strong>【解答】</strong> 原卷仅写出如下式子，未写完： <span class="tex-math tex-display">\begin{pmatrix}1 &amp; 1\\ 1 &amp; 2\\ 1 &amp; 3\\ 1 &amp; 4\end{pmatrix}
\begin{pmatrix}a\\ b\end{pmatrix}
=\left(\begin{array}{c}2.96\\ \phantom{0}\\ \phantom{0}\\ \phantom{0}\end{array}\right.</span> （系数矩阵第 1 行第 2 列原写 <span class="tex-math">4</span>，划去后改为 <span class="tex-math">1</span>；右端只写了左括号和 <span class="tex-math">2.96</span>。）</p>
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
<p><strong>【解答】</strong> 奇偶分别收敛于相反的向量。</p>
<p>按模最大的特征值只有一个，为负实数。</p>
<p>特征向量 <span class="tex-math tex-display">(4.0,\ -1.200,\ 0.8000)</span> <span class="tex-math tex-display">\lambda_1=4.0</span> <span class="tex-math tex-display">\lambda_1\approx\|x^{(k)}\|_\infty</span></p>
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
<p><strong>【解答】</strong> （原卷只写了 Jacobi 迭代部分，且未写完；Gauss-Seidel 迭代未作答。） <span class="tex-math tex-display">\begin{aligned}
x_1+2x_2-2x_3&amp;=1\\
x_1+x_2+x_3&amp;=2\\
2x_1+x_2+x_3&amp;=3\quad\text{（原文如此）}
\end{aligned}</span> Jacobi： <span class="tex-math tex-display">\begin{aligned}
x_1^{(k+1)}&amp;=-2x_2^{(k)}+2x_3^{(k)}+1\\
x_2^{(k+1)}&amp;=-x_1^{(k)}-x_3^{(k)}+2\\
x_3^{(k+1)}&amp;=-2x_1^{(k)}-x_2^{(k)}+3
\end{aligned}</span> <span class="tex-math">R=I-D^{-1}A</span>， <span class="tex-math tex-display">R=\begin{pmatrix}0 &amp; -2 &amp; 2\\ -1 &amp; 0 &amp; -1\\ -2 &amp; -2 &amp; 0\end{pmatrix},\qquad S=-\ \text{（未写完）}</span> <span class="tex-math tex-display">\begin{aligned}
\begin{vmatrix}\lambda &amp; 2 &amp; -2\\ 1 &amp; \lambda &amp; 1\\ 2 &amp; 2 &amp; \lambda\end{vmatrix}
&amp;=\lambda\begin{vmatrix}\lambda &amp; 1\\ 2 &amp; \lambda\end{vmatrix}
-2\begin{vmatrix}1 &amp; 1\\ 2 &amp; \lambda\end{vmatrix}
-2\begin{vmatrix}1 &amp; \lambda\\ 2 &amp; 2\end{vmatrix}\\
&amp;=\lambda^3-2\lambda-2\lambda+\cancel{4}-\cancel{4}+4\lambda\\
&amp;=\lambda^3,\qquad \lambda=0,\quad \rho\ \text{（未写完）}
\end{aligned}</span></p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（12 分）用线性多步法求初值问题 <span class="tex-math">\left\{\begin{array}{l}y'=f(x,y)\\ y(a)=y_0\end{array}\right.\ (a\le x\le b)</span> 的数值解（取等距分割），请构造 <span class="tex-math">p=1</span>，<span class="tex-math">q=2</span> 时的显式差分格式，并求出局部截断误差.</p>
<p><strong>【解答】</strong> （原卷作答未完成，按原样转录。） <span class="tex-math tex-display">y_{n+1}=y_{n-p}+\int_{x_{n-p}}^{x_{n+1}}f(x,y)\,\mathrm{d}x</span> 积分节点 <span class="tex-math">\{x_n,\ x_{n-1},\ x_{n-2}\}</span>， <span class="tex-math tex-display">\int_{x_{n-1}}^{x_{n+1}}f(x,y)\,\mathrm{d}x</span> <span class="tex-math tex-display">l_0(x)=\frac{(x-x_{n-1})(x-x_{n-2})}{(x_n-x_{n-1})(x_n-x_{n-2})}=\frac{(x-x_{n-1})(x-x_{n-2})}{2h^2}</span> （旁注：Simpson 公式；另写 <span class="tex-math">y_{n+1}=y_{n-1}+</span>，有涂改，未写完。） <span class="tex-math tex-display">\begin{aligned}
\int_{x_{n-1}}^{x_{n+1}}l_0(x)\,\mathrm{d}x
&amp;=\int_{x_{n-1}}^{x_{n+1}}\frac{(x-x_{n-1})(x-x_{n-2})}{2h^2}\,\mathrm{d}x
\qquad\left(\frac{x-x_{n-1}}{4h^2}\,\mathrm{d}(x-x_{n-2})^2\right)\\
&amp;=\left.\frac{(x-x_{n-1})(x-x_{n-2})^2}{4h^2}\right|_{x_{n-1}}^{x_{n+1}}
-\int_{x_{n-1}}^{x_{n+1}}\frac{(x-x_{n-2})^2}{4h^2}\,\mathrm{d}x\\
&amp;=\left(\frac{2h\cdot(3h)^2}{4h^2}-0\right)-\frac{1}{12h^2}\left[(3h)^3-h^3\right]\\
&amp;=\frac{9}{2}h-\frac{13}{6}h\\
&amp;=\frac{14}{6}\qquad\boxed{\frac{7}{3}h}\ \text{（原卷圈出）}
\end{aligned}</span> （页边草算：<span class="tex-math">26</span>，<span class="tex-math">\frac{26}{12}</span>，<span class="tex-math">\frac{13}{6}</span>，<span class="tex-math">27-13</span>；下方另写 <span class="tex-math">-\frac{2}{3}h</span>。）</p>
<p><span class="tex-math tex-display">T_n(x)=f'\ \text{（未写完）}</span></p>
</dd>
</dl>
</div>
