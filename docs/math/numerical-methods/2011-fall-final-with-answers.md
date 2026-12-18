---
title: "2011 年秋季学期计算方法期末试卷及参考解答"
---

# 2011 年秋季学期计算方法期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/numerical-methods/2011-fall-final) / [答案](/math/numerical-methods/2011-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2011-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（92 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2011-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2011-fall-final/2011-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-fall-final-1.jpg) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-fall-final-2.jpg) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-fall-final-3.jpg) · [🗂️ 原始文件 4](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-fall-final-4.jpg) · [🗂️ 原始文件 5](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-fall-final-5.jpg) · [🗂️ 原始文件 6](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-fall-final-6.jpg) · [🗂️ 原始文件 7](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-fall-final-7.jpg) · [🗂️ 原始文件 8](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-fall-final-8.jpg)

</div>

<div class="exam-body" v-pre>
<p>计算结果保留 4 位小数。</p>
</div>

## 一、填空题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（3分）设 <span class="tex-math">e^*=2.71828</span> 是 <span class="tex-math">e</span> 的具有 6 位有效数字的近似值，则它的相对误差限是</p>
<p><span class="blank"></span>；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（6分）求解方程 <span class="tex-math">f(x)=0</span> 的 Newton 迭代公式为<span class="blank"></span>，弦截法公式为<span class="blank"></span></p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">x_{k+1}=x_k-\frac{f(x_k)}{f'(x_k)}\ \text{（2分）},\qquad
x_{k+1}=x_k-f(x_k)\frac{x_k-x_{k-1}}{f(x_k)-f(x_{k-1})}\ \text{（2分）}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（3分）设 <span class="tex-math">f(x)\in C^3[a,b]</span>，则求 <span class="tex-math">f'\big(\frac{a+b}{2}\big)</span> 的数值微分公式 <span class="tex-math">\dfrac{f(b)-f(a)}{b-a}</span> 的误差为</p>
<p><span class="blank"></span></p>
<p><strong>【解答】</strong> <span class="tex-math">-\dfrac{1}{6}h^2f''(\xi),\ h=\dfrac{b-a}{2},\ \xi\in(a,b)</span>（3分）</p>
<p><em>【注】原答案如此（导数阶数印作 <span class="tex-math">f''</span>）。</em></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（9分）设 <span class="tex-math">A=\begin{pmatrix}12&amp;13&amp;-9\\14&amp;-15&amp;3\\3&amp;5&amp;20\end{pmatrix}</span>，则 <span class="tex-math">\|A\|_1=</span><span class="blank"></span>，<span class="tex-math">\|A\|_\infty=</span><span class="blank"></span>；<span class="blank"></span>方法可以求 <span class="tex-math">A</span> 的所有特征值。</p>
<p><strong>【解答】</strong> 18（3分），14（3分）</p>
<p><em>【注】原答案如此，与本卷所给矩阵 <span class="tex-math">A</span> 的数据不符（疑为另一版本试卷的答案）；第三空原答案未给出。</em></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（6分）设 <span class="tex-math">X=(x_1,x_2,x_3)^T</span>，则如下的公式能否成为向量范数， <span class="tex-math tex-display">|x_1|+|4x_2|+|x_1-3x_3|\ \underline{\hspace{1.8cm}}\text{，}\qquad |x_1|+\sqrt{x_2^2+x_3^2}\ \underline{\hspace{1.8cm}}\text{。}</span></p>
<p><strong>【解答】</strong> 否（3分），否（3分）</p>
<p><em>【注】原答案如此，与本题所给两式不符（疑为另一版本试卷的答案）。</em></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（3分）<span class="tex-math">n</span> 个节点的数值积分公式至多可以达到<span class="blank"></span>阶代数精度。</p>
<p><strong>【解答】</strong> 3（3分）</p>
<p><em>【注】原答案如此（疑为另一版本试卷的答案）。</em></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（6分）设 <span class="tex-math">\{x_i,i=0,\cdots,n\}\ (n&gt;1)</span> 是 <span class="tex-math">n+1</span> 个互不相同的点，<span class="tex-math">\{l_i(x),i=0,\cdots,n\}</span> 是相应的 Lagrange 插值基函数，则 <span class="tex-math">\displaystyle\sum_{i=0}^{n}x_il_i(x)=</span><span class="blank"></span>；若用三次样条函数来插值，除了给出每个点上的函数值外，还需要附加<span class="blank"></span>个条件。</p>
<p><strong>【解答】</strong> 1（6分）</p>
<p><em>【注】原答案如此，仅给出一个值（疑为另一版本试卷的答案）。</em></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>（4分）在用幂法的规范运算求一个矩阵的按模最大特征值和相应特征向量的时候，若产生的序列 <span class="tex-math">\{X^{(i)}\}</span> 收敛到某个向量 <span class="tex-math">\tilde{X}</span>，试分析此时的特征值分布情况。</p>
<p><span class="blank"></span></p>
<p><strong>【解答】</strong> 按模最大特征值只有一个，且大于 0（6分）</p>
<p><em>【注】原答案标 6 分，与题目所标 4 分不符，照录。</em></p>
</dd>
</dl>
</div>

## 二、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>9.</span></dt>
<dd>
<p>（12分）试对如下数据：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">x_i</span></th>
<th style="text-align: center;"><span class="tex-math">-1.0</span></th>
<th style="text-align: center;"><span class="tex-math">2.0</span></th>
<th style="text-align: center;"><span class="tex-math">3.0</span></th>
<th style="text-align: center;"><span class="tex-math">4.0</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">y_i</span></td>
<td style="text-align: center;"><span class="tex-math">3.0</span></td>
<td style="text-align: center;"><span class="tex-math">4.0</span></td>
<td style="text-align: center;"><span class="tex-math">6.0</span></td>
<td style="text-align: center;"><span class="tex-math">5.0</span></td>
</tr>
</tbody>
</table>
</div>
<p>(1) 作出差商表；</p>
<p>(2) 构造 3 次牛顿型插值多项式，并计算 <span class="tex-math">f(1.2)</span>；</p>
<p>(3) 写出 <span class="tex-math">f(1.2)</span> 的插值误差表达式。</p>
<p><strong>【解答】</strong> 1）（6分）</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">(1.0,\ 2.0)</span></th>
<th style="text-align: center;"></th>
<th style="text-align: center;"></th>
<th style="text-align: center;"></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">(2.0,\ 4.0)</span></td>
<td style="text-align: center;"><span class="tex-math">2.0</span></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">(3.0,\ 3.2)</span></td>
<td style="text-align: center;"><span class="tex-math">-0.8</span></td>
<td style="text-align: center;"><span class="tex-math">-1.4</span></td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">(4.0,\ 5.0)</span></td>
<td style="text-align: center;"><span class="tex-math">1.8</span></td>
<td style="text-align: center;"><span class="tex-math">1.3</span></td>
<td style="text-align: center;"><span class="tex-math">0.9</span></td>
</tr>
</tbody>
</table>
</div>
<p>2）（4分）</p>
<p>3）（2分）</p>
<p><em>【注】原答案差商表所用数据与本题数据不符（疑为另一版本试卷的答案）；2）、3）原答案仅列分值，未给出解答。</em></p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>（15分）写出用 Gauss-Seidel 方法求解下列方程组 <span class="tex-math tex-display">\begin{cases}
5x_1-2x_2-x_3=10\\
x_1+5x_2-1x_3=20\\
x_1+2x_2+10x_3=30
\end{cases}</span> 1）迭代格式；）迭代矩阵；）讨论迭代矩阵是否收敛？</p>
<p>4）以初值 <span class="tex-math">X^{(0)}=(1,1,1)^T</span>，迭代 1 步。</p>
<p><strong>【解答】</strong> 1）（3分）</p>
<p>2）（6分） <span class="tex-math tex-display">\begin{pmatrix}
0 &amp; -1/6 &amp; 1/3\\
0 &amp; -1/24 &amp; -1/6\\
0 &amp; -7/96 &amp; 5/24
\end{pmatrix}</span></p>
<p>3）（3分）收敛，因为对角占优</p>
<p>4）（3分）</p>
<p><em>【注】1）、4）原答案仅列分值，未给出解答；2）原答案所给迭代矩阵与本题方程组不符（疑为另一版本试卷的答案）。</em></p>
</dd>
<dt><span>11.</span></dt>
<dd>
<p>（6分）考虑常微分方程初值问题 <span class="tex-math tex-display">\begin{cases}
y'=y^3x\ ,\quad 0\leqslant x\leqslant 1\\
y(0)=1
\end{cases}</span> 用如下改进 Euler 格式求 <span class="tex-math">y(0.1)</span> 的近似，取步长 <span class="tex-math">h=0.1</span> <span class="tex-math tex-display">\begin{cases}
y_{n+1}=y_n+\dfrac{h}{2}(K_1+K_2)\\
K_1=f(x_n,y_n)\\
K_2=f(x_n+h,y_n+hK_1)
\end{cases}</span></p>
<p><strong>【解答】</strong> <span class="tex-math">K_1=0</span>（2分）</p>
<p><span class="tex-math">K_2=0.05</span>（2分）</p>
<p><span class="tex-math">y(0.1)=1.00503</span>（2分）</p>
<p><em>【注】原答案如此（按题给格式计算 <span class="tex-math">K_2</span>、<span class="tex-math">y(0.1)</span> 与原答案数值不一致）。</em></p>
</dd>
<dt><span>12.</span></dt>
<dd>
<p>（8分）给出下列数据：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">x_i</span></th>
<th style="text-align: center;"><span class="tex-math">-3</span></th>
<th style="text-align: center;"><span class="tex-math">-2</span></th>
<th style="text-align: center;"><span class="tex-math">-1</span></th>
<th style="text-align: center;"><span class="tex-math">4</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">y_i</span></td>
<td style="text-align: center;"><span class="tex-math">1.0</span></td>
<td style="text-align: center;"><span class="tex-math">1.2</span></td>
<td style="text-align: center;"><span class="tex-math">1.5</span></td>
<td style="text-align: center;"><span class="tex-math">2.1</span></td>
</tr>
</tbody>
</table>
</div>
<p>试对数据作出 <span class="tex-math">y(x)=a+bx^2</span> 形式的拟合函数。</p>
<p><strong>【解答】</strong> （6分） <span class="tex-math tex-display">\begin{pmatrix}4 &amp; 0.3\\ 0.3 &amp; 0.0354\end{pmatrix}
\begin{pmatrix}a\\ b\end{pmatrix}
=\begin{pmatrix}4.8\\ 0.489\end{pmatrix}</span> （2分） <span class="tex-math tex-display">\begin{pmatrix}a\\ b\end{pmatrix}=\begin{pmatrix}0.45\\ 10\end{pmatrix}</span></p>
<p><em>【注】原答案如此，与本题数据不符（疑为另一版本试卷的答案）。</em></p>
</dd>
<dt><span>13.</span></dt>
<dd>
<p>（12分）构造常微分方程初值问题 <span class="tex-math tex-display">\begin{cases}
y'=f(x,y),\ x\in[a,b]\\
y(a)=y_0
\end{cases}</span> 的 <span class="tex-math">p=3,q=2</span> 的线性多步隐格式。</p>
<p><strong>【解答】</strong> <span class="tex-math">p=1\Rightarrow</span> 积分区间为 <span class="tex-math">[x_{n-1},x_{n+1}]</span>，</p>
<p><span class="tex-math">q=2</span> 隐格式 <span class="tex-math">\Rightarrow</span> 积分点为 <span class="tex-math">\{x_{n+1},x_n,x_{-1}\}</span>（2分） <span class="tex-math tex-display">\begin{align*}
\int_{x_{n-3}}^{x_{n+1}}\frac{(x-x_n)(x-x_{n-1})}{(x_{n+1}-x_n)(x_{n+1}-x_{n-1})}\,dx&amp;=\frac{1}{3}h\ \text{（3分）}\\
\int_{x_{n-3}}^{x_{n+1}}\frac{(x-x_{n+1})(x-x_{n-1})}{(x_n-x_{n+1})(x_n-x_{n-1})}\,dx&amp;=\frac{4}{3}h\ \text{（3分）}\\
\int_{x_{n-3}}^{x_{n+1}}\frac{(x-x_{n+1})(x-x_n)}{(x_{n-1}-x_{n+1})(x_{n-1}-x_n)}\,dx&amp;=\frac{1}{3}h\ \text{（3分）}
\end{align*}</span> 格式为（1分） <span class="tex-math tex-display">y_{n+1}=y_{n-1}+\frac{1h}{3}f(x_{n+1},y_{n+1})+\frac{4h}{3}f(x_n,y_n)+\frac{1h}{3}f(x_{n-1},y_{n-1})</span></p>
<p><em>【注】原答案如此：原答案按 <span class="tex-math">p=1</span> 作答，与题目的 <span class="tex-math">p=3</span> 不符；积分点中的 <span class="tex-math">x_{-1}</span> 及积分下限 <span class="tex-math">x_{n-3}</span> 亦照原答案转录。</em></p>
</dd>
<dt><span>14.</span></dt>
<dd>
<p>（7分）推导矩阵 <span class="tex-math">A=LU</span> 的三角分解算法，其中 <span class="tex-math">L</span> 是单位下三角阵，<span class="tex-math">U</span> 是上三角阵；并给出可行性条件。</p>
</dd>
</dl>
</div>
