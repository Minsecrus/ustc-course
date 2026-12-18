---
title: "2012 年春季学期计算方法（B）期末试卷（第二套）"
---

# 2012 年春季学期计算方法（B）期末试卷（第二套）

<div class="exam-links">

阅读：**试题** / [答案](/math/numerical-methods/2012-spring-final-2-answers) / [试题+答案](/math/numerical-methods/2012-spring-final-2-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2012-spring-final-2.pdf) · [⬇️ 下载 PDF（64 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2012-spring-final-2.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2012-spring-final-2/2012-spring-final-2.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-2-1.jpg) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-2-2.jpg) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-2-3.jpg) · [🗂️ 原始文件 4](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-2-4.jpg) · [🗂️ 原始文件 5](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-2-5.jpg) · [🗂️ 原始文件 6](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-2-6.jpg) · [🗂️ 原始文件 7](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-2-7.jpg) · [🗂️ 原始文件 8](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-2-8.jpg)

</div>

<div class="exam-body" v-pre>
<p>说明：计算结果保留 4 位小数。</p>
</div>

## 一、填空

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（6 分）<span class="tex-math">3.1415</span> 作为 <span class="tex-math">\pi</span> 的近似值有<span class="blank"></span>位有效数字，相对误差限为<span class="blank"></span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（6 分）设 <span class="tex-math">A=\begin{pmatrix}1 &amp; -1 &amp; 2\\ 6 &amp; -5 &amp; 6\\ -8 &amp; 7 &amp; 9\end{pmatrix}</span>，则 <span class="tex-math">\|A\|_1=\underline{\hspace{1.2cm}}</span>，<span class="tex-math">\|A\|_\infty=\underline{\hspace{1.2cm}}</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>（3 分）<span class="tex-math">f[x_0,x_1,\cdots,x_n]</span> 为 <span class="tex-math">f</span> 关于节点 <span class="tex-math">x_0,x_1,\cdots,x_n</span> 的 <span class="tex-math">n</span> 阶差商，将 <span class="tex-math">f[x_0,x_1,\cdots,x_n]</span> 表示为 <span class="tex-math">f(x_i)\ (0\le i\le n)</span> 的组合为<span class="blank"></span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>（3 分）设 <span class="tex-math">f(x)</span> 足够光滑，则求 <span class="tex-math">\int_a^b f(x)\,dx</span> 的数值积分公式 <span class="tex-math">(b-a)f(b)</span> 的误差为<span class="blank"></span>。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>（3 分）用复化梯形公式计算某积分，区间等分为 <span class="tex-math">n</span> 份时，得到的值为 <span class="tex-math">0.3214</span>；区间等分为 <span class="tex-math">2n</span> 时，得到的值为 <span class="tex-math">0.3228</span>，则区间等分为 <span class="tex-math">2n</span> 份时，用复化 Simpson 积分得到的值为<span class="blank"></span>。</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>（6 分）给出矩阵的 LU 分解。 <span class="tex-math tex-display">A=\begin{pmatrix}3 &amp; -1 &amp; 1\\ 6 &amp; 0 &amp; 6\\ -3 &amp; 7 &amp; 13\end{pmatrix}
=\begin{pmatrix}1 &amp; 0 &amp; 0\\ \underline{\hspace{0.8cm}} &amp; 1 &amp; 0\\ \underline{\hspace{0.8cm}} &amp; \underline{\hspace{0.8cm}} &amp; 1\end{pmatrix}
\begin{pmatrix}\underline{\hspace{0.8cm}} &amp; \underline{\hspace{0.8cm}} &amp; \underline{\hspace{0.8cm}}\\ 0 &amp; \underline{\hspace{0.8cm}} &amp; \underline{\hspace{0.8cm}}\\ 0 &amp; 0 &amp; \underline{\hspace{0.8cm}}\end{pmatrix}.</span></p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p>（6 分）用规范化的幂法求 <span class="tex-math">n</span> 阶矩阵 <span class="tex-math">A</span> 模最大特征值时，若迭代序列体现的规律为奇偶项分别收敛到 <span class="tex-math">a=(a_1,a_2,\cdots,a_n)^T</span> 和 <span class="tex-math">(-a_1,-a_2,\cdots,-a_n)^T</span>，则 <span class="tex-math">A</span> 的模最大特征值为<span class="blank"></span>，相应的特征向量为<span class="blank"></span>。</p>
</dd>
</dl>
</div>

## 二、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>二、</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">f(x)=x^5+x-1</span>，试构造满足 <span class="tex-math">h(0)=f(0)</span>，<span class="tex-math">h'(0)=f'(0)</span>，<span class="tex-math">h(1)=f(1)</span>，<span class="tex-math">h'(1)=f'(1)</span> 的二重密切 Hermite 插值多项式 <span class="tex-math">h(x)</span>，并给出插值误差。</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（12 分）下表为函数 <span class="tex-math">f</span> 在一些节点上的值。分别用复化梯形和复化 simpson 积分计算 <span class="tex-math">\int_{1.0}^{2.2}f(x)\,dx</span>.</p>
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
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（10 分）设有数据</p>
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">x_i</span></th>
<th style="text-align: center;">0</th>
<th style="text-align: center;">4</th>
<th style="text-align: center;">9</th>
<th style="text-align: center;">25</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">f(x_i)</span></td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">3</td>
<td style="text-align: center;">4</td>
<td style="text-align: center;">6</td>
</tr>
</tbody>
</table>
<p>， 求其 <span class="tex-math">a+b\sqrt{x}</span> 形式的拟合函数。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（12 分）</p>
<dl class="exam-list">
<dt><span>(1).</span></dt>
<dd>
<p>简要叙述用迭代法求解非线性方程的基本思想与步骤.</p>
</dd>
<dt><span>(2).</span></dt>
<dd>
<p>用最常用的一种迭代法——Newton 迭代法，取初值 <span class="tex-math">x_0=1.2</span>，求方程 <span class="tex-math">x^4-x-1=0</span> 在 <span class="tex-math">1.2</span> 附近的解，计算 <span class="tex-math">x_1,x_2</span>.</p>
</dd>
</dl>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（13 分）已知方程 <span class="tex-math tex-display">\begin{cases}
5x_1-x_2-3x_3=10\\
-x_1+6x_2-2x_3=20\\
x_1+2x_2+4x_3=30
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>(1).</span></dt>
<dd>
<p>用 Gauss-Seidel 迭代法求解，写出迭代格式的分量形式.</p>
</dd>
<dt><span>(2).</span></dt>
<dd>
<p>写出迭代矩阵并分析收敛性.</p>
</dd>
<dt><span>(3).</span></dt>
<dd>
<p>试构造一种不同于 Jacobi 迭代，Gauss-seidel 迭代和松弛迭代的迭代方法求解上述线性方程组，并写出迭代矩阵。</p>
</dd>
</dl>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>（10 分）</p>
<dl class="exam-list">
<dt><span>(1).</span></dt>
<dd>
<p>简要叙述何为常微分方程的数值解，求数值解的步骤，并试给出三种数值方法.</p>
</dd>
<dt><span>(2).</span></dt>
<dd>
<p>用如下的 4 阶 Runge-Kutta 公式求解初值问题 <span class="tex-math">\begin{cases}\dfrac{dy}{dx}=x^2y\\ y(1)=1.0\end{cases}\ (1\le x\le 2)</span> 的数值解. <span class="tex-math tex-display">\begin{cases}
y_{n+1}=y_n+\dfrac{h}{6}(k_1+2k_2+2k_3+k_4)\\[1mm]
k_1=f(x_n,y_n)\\
k_2=f\bigl(x_n+\tfrac{1}{2}h,\ y_n+\tfrac{1}{2}hk_1\bigr)\\
k_3=f\bigl(x_n+\tfrac{1}{2}h,\ y_n+\tfrac{1}{2}hk_2\bigr)\\
k_4=f(x_n+h,\ y_n+hk_3)
\end{cases}</span> 取 <span class="tex-math">h=0.1</span>，计算 <span class="tex-math">y(1.1)</span> 的近似值。</p>
</dd>
</dl>
</dd>
</dl>
</div>
