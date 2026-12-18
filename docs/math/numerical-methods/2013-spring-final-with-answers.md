---
title: "2013 年春季学期计算方法（B）期末试卷及参考解答"
---

# 2013 年春季学期计算方法（B）期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/numerical-methods/2013-spring-final) / [答案](/math/numerical-methods/2013-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2013-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（77 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2013-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2013-spring-final/2013-spring-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2013-spring-final-1.jpg) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2013-spring-final-2.jpg) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2013-spring-final-3.jpg) · [🗂️ 原始文件 4](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2013-spring-final-4.jpg) · [🗂️ 原始文件 5](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2013-spring-final-5.jpg)

</div>

<div class="exam-body" v-pre>
<p>说明：计算结果保留 4 位小数。</p>
</div>

## 一、（本题 45 分）填空

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（6 分）真解 <span class="tex-math">x^*=0.0038590</span>，则近似解 <span class="tex-math">x=0.0038500</span> 具有<span class="blank"></span>位有效数字，相对误差为<span class="blank"></span>。</p>
<p><strong>【解答】</strong> （原卷手写）2 位有效数字；相对误差为 <span class="tex-math">0.233\%</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（12 分）给出矩阵的 LU 分解， <span class="tex-math tex-display">A=\begin{pmatrix} 4 &amp; 0 &amp; -3\\[2pt] 2 &amp; 2 &amp; 0\\[2pt] -8 &amp; 0 &amp; 7\end{pmatrix}
=\begin{pmatrix} 1 &amp; 0 &amp; 0\\[2pt] \underline{\hspace{1cm}}&amp; 1 &amp; 0\\[2pt] \underline{\hspace{1cm}}&amp; \underline{\hspace{1cm}}&amp; 1\end{pmatrix}
\begin{pmatrix} \underline{\hspace{1cm}}&amp; \underline{\hspace{1cm}}&amp; \underline{\hspace{1cm}}\\[2pt] 0 &amp; \underline{\hspace{1cm}}&amp; \underline{\hspace{1cm}}\\[2pt] 0 &amp; 0 &amp; \underline{\hspace{1cm}}\end{pmatrix},</span> 并计算 <span class="tex-math">\|A\|_1=</span><span class="blank"></span>，<span class="tex-math">\|A\|_\infty=</span><span class="blank"></span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>（3 分）节点 <span class="tex-math">\{x_i\}_{i=0}^{4}</span> 互不相同，差商 <span class="tex-math tex-display">f[x_0,x_1,x_2,x_3,x_4]=\frac{f[x_0,x_2,x_3,x_4]-f[x_0,x_1,x_2,x_3]}{a},</span> 则 <span class="tex-math">a=</span><span class="blank"></span>。</p>
<p><strong>【解答】</strong> （原卷手写）<span class="tex-math">a=x_4-x_1</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>（3 分）写出解 <span class="tex-math">2x^5-x+1=0</span> 的 Newton 迭代格式<span class="blank"></span>。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>（3 分）设 <span class="tex-math">f(x)</span> 足够光滑，则求 <span class="tex-math">\int_a^b f(x)\,\mathrm{d}x</span> 的数值积分公式 <span class="tex-math">(b-a)f\!\left(\dfrac{a+b}{2}\right)</span> 的误差为</p>
<p><span class="blank"></span>。</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>（6 分）<span class="tex-math">A</span> 为实矩阵，则反幂法可以用来求它的哪些特征值？<span class="blank"></span>。<span class="blank"></span>方法可以求解它的全部特征值。</p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p>（3 分）<span class="tex-math">n</span> 个点的数值积分公式至多可以到<span class="blank"></span>阶代数精度。</p>
<p><strong>【解答】</strong> （原卷手写）<span class="tex-math">2n-1</span>。</p>
</dd>
<dt><span>(8)</span></dt>
<dd>
<p>（9 分）下列说法正确吗？（正确的写上是，错误的写上否）</p>
<dl class="exam-list">
<dt><span>A.</span></dt>
<dd>
<p>用高次多项式插值时，在左右端点附近一定会产生抖动现象。<span class="blank"></span></p>
</dd>
<dt><span>B.</span></dt>
<dd>
<p>用 Jacobi 迭代解线性方程组时，若迭代矩阵谱半径大于 1，则对任意初值，序列一定是发散的。<span class="blank"></span></p>
</dd>
<dt><span>C.</span></dt>
<dd>
<p>若矩阵 <span class="tex-math">A</span> 的行列式不为 0，则一定可以经过有限次行交换后，使得新矩阵的所有顺序主子式均不为 0。<span class="blank"></span></p>
</dd>
</dl>
<p><strong>【解答】</strong> （原卷手写）A. <span class="tex-math">\times</span>（否）；B. <span class="tex-math">\times</span>（否）；C. <span class="tex-math">\checkmark</span>（是）。</p>
</dd>
</dl>
</div>

## 二、（本题 12 分）

<div class="exam-body" v-pre>
<p>下表为函数 <span class="tex-math">f</span> 在一些节点上的值。分别用复化梯形和复化 Simpson 积分计算 <span class="tex-math">\displaystyle\int_{1.0}^{2.2} f(x)\,\mathrm{d}x</span>。</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">x</span></th>
<th style="text-align: center;">1.0</th>
<th style="text-align: center;">1.2</th>
<th style="text-align: center;">1.4</th>
<th style="text-align: center;">1.6</th>
<th style="text-align: center;">1.8</th>
<th style="text-align: center;">2.0</th>
<th style="text-align: center;">2.2</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">f(x)</span></td>
<td style="text-align: center;">2.00</td>
<td style="text-align: center;">2.44</td>
<td style="text-align: center;">2.96</td>
<td style="text-align: center;">3.56</td>
<td style="text-align: center;">4.24</td>
<td style="text-align: center;">5.00</td>
<td style="text-align: center;">5.84</td>
</tr>
</tbody>
</table>
</div>
</div>

## 三、（本题 6 分）

<div class="exam-body" v-pre>
<p>求如下数据的 <span class="tex-math">ax^2+b</span> 形式的拟合函数。（只需列出法方程）</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">x_i</span></th>
<th style="text-align: center;">0</th>
<th style="text-align: center;">1</th>
<th style="text-align: center;">3</th>
<th style="text-align: center;">4</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">f(x_i)</span></td>
<td style="text-align: center;">2.0</td>
<td style="text-align: center;">4.0</td>
<td style="text-align: center;">4.0</td>
<td style="text-align: center;">3.0</td>
</tr>
</tbody>
</table>
</div>
<p><strong>【解答】</strong> （原卷手写）矛盾方程组： <span class="tex-math tex-display">\begin{pmatrix} 0 &amp; 1\\ 1 &amp; 1\\ 9 &amp; 1\\ 16 &amp; 1\end{pmatrix}
\begin{pmatrix} a\\ b\end{pmatrix}
=\begin{pmatrix} 2\\ 4\\ 4\\ 3\end{pmatrix}.</span> 法方程： <span class="tex-math tex-display">\begin{pmatrix} 338 &amp; 26\\ 26 &amp; 4\end{pmatrix}
\begin{pmatrix} a\\ b\end{pmatrix}
=\begin{pmatrix} 88\\ 13\end{pmatrix}.</span></p>
</div>

## 四、（本题 10 分）

<div class="exam-body" v-pre>
<p>用如下的 Runge-Kutta 公式求解初值问题 <span class="tex-math">\begin{cases} \dfrac{\,\mathrm{d}y}{\,\mathrm{d}x}=x^3 y\\[4pt] y(1)=2.0\end{cases}</span> 的数值解。 <span class="tex-math tex-display">\begin{cases}
y_{n+1}=y_n+\dfrac{h}{6}\left(K_1+2K_2+2K_3+K_4\right)\\[4pt]
K_1=f(x_n,y_n)\\[2pt]
K_2=f\!\left(x_n+\dfrac12 h,\ y_n+\dfrac12 hK_1\right)\\[4pt]
K_3=f\!\left(x_n+\dfrac12 h,\ y_n+\dfrac12 hK_2\right)\\[4pt]
K_4=f\!\left(x_n+h,\ y_n+hK_3\right)
\end{cases}</span> 取 <span class="tex-math">h=0.1</span>，计算 <span class="tex-math">y(1.1)</span> 近似值。</p>
</div>

## 五、（本题 12 分）

<div class="exam-body" v-pre>
<p>已知方程 <span class="tex-math tex-display">\begin{cases}
4x_1-x_2-2x_3=7\\
-x_1+5x_2-2x_3=20\\
2x_1+2x_2+7x_3=21
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>写出 Gauss-Seidel 迭代格式。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>写出 Gauss-Seidel 迭代矩阵并分析收敛性。</p>
</dd>
</dl>
</div>

## 六、（本题 15 分）

<div class="exam-body" v-pre>
<p>二次样条函数是指每个小区间上为次数最多 2 次的多项式，整体具有 1 阶连续导函数的函数。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>节点 <span class="tex-math">\{x_0,x_1,x_2\}</span> 满足 <span class="tex-math">x_2-x_1=x_1-x_0=h</span>，试给出 <span class="tex-math">f'(x_0)</span> 和 <span class="tex-math">f'(x_2)</span> 的数值微分公式，它们的误差为 <span class="tex-math">O(h^2)</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>有点列 <span class="tex-math">\{(x_i,f(x_i)),\ i=0,1,\cdots,m\}</span>，则二次样条插值函数存在吗？唯一吗？若不存在唯一，还需要增加或减少几个条件，才可能使得这样的插值函数存在唯一？</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>若 2 中的节点等距，间距为 <span class="tex-math">h</span>。为了计算每个小区间上的 2 次多项式，现设每个区间的中点的函数值为 <span class="tex-math">\{M_i,\ i=1,2,\cdots,m\}</span>。试给出 <span class="tex-math">M_i</span> 应该满足的方程。（可以先忽略问题 2 中可能需要附加的条件）</p>
</dd>
</dl>
<p><strong>【解答】</strong> （原卷手写批注，写于第 3 小问末尾）附加边界条件 <span class="tex-math">\times 1</span>。</p>
</div>
