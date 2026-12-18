---
title: "2012 年春季学期计算方法（B）期末试卷（第二套）及参考解答"
---

# 2012 年春季学期计算方法（B）期末试卷（第二套）及参考解答

<div class="exam-links">

阅读：[试题](/math/numerical-methods/2012-spring-final-2) / [答案](/math/numerical-methods/2012-spring-final-2-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2012-spring-final-2-with-answers.pdf) · [⬇️ 下载 PDF（80 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2012-spring-final-2-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2012-spring-final-2/2012-spring-final-2.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-2-1.jpg) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-2-2.jpg) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-2-3.jpg) · [🗂️ 原始文件 4](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-2-4.jpg) · [🗂️ 原始文件 5](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-2-5.jpg) · [🗂️ 原始文件 6](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-2-6.jpg) · [🗂️ 原始文件 7](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-2-7.jpg) · [🗂️ 原始文件 8](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-2-8.jpg)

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
<p><strong>【解答】</strong> <span class="tex-math">4</span> 位（3 分），<span class="tex-math">&gt;2.9494\cdot10^{-5}</span>（3 分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（6 分）设 <span class="tex-math">A=\begin{pmatrix}1 &amp; -1 &amp; 2\\ 6 &amp; -5 &amp; 6\\ -8 &amp; 7 &amp; 9\end{pmatrix}</span>，则 <span class="tex-math">\|A\|_1=\underline{\hspace{1.2cm}}</span>，<span class="tex-math">\|A\|_\infty=\underline{\hspace{1.2cm}}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">17</span>（3 分），<span class="tex-math">24</span>（3 分）</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>（3 分）<span class="tex-math">f[x_0,x_1,\cdots,x_n]</span> 为 <span class="tex-math">f</span> 关于节点 <span class="tex-math">x_0,x_1,\cdots,x_n</span> 的 <span class="tex-math">n</span> 阶差商，将 <span class="tex-math">f[x_0,x_1,\cdots,x_n]</span> 表示为 <span class="tex-math">f(x_i)\ (0\le i\le n)</span> 的组合为<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\sum_{0\le i\le n}\frac{f(x_i)}{\prod\limits_{j\neq i}(x_i-x_j)}</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>（3 分）设 <span class="tex-math">f(x)</span> 足够光滑，则求 <span class="tex-math">\int_a^b f(x)\,dx</span> 的数值积分公式 <span class="tex-math">(b-a)f(b)</span> 的误差为<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">-\dfrac{1}{2}(b-a)^2f'(\xi),\ \xi\in[a,b]</span>（3 分）</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>（3 分）用复化梯形公式计算某积分，区间等分为 <span class="tex-math">n</span> 份时，得到的值为 <span class="tex-math">0.3214</span>；区间等分为 <span class="tex-math">2n</span> 时，得到的值为 <span class="tex-math">0.3228</span>，则区间等分为 <span class="tex-math">2n</span> 份时，用复化 Simpson 积分得到的值为<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">0.3233</span>（3 分）</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>（6 分）给出矩阵的 LU 分解。 <span class="tex-math tex-display">A=\begin{pmatrix}3 &amp; -1 &amp; 1\\ 6 &amp; 0 &amp; 6\\ -3 &amp; 7 &amp; 13\end{pmatrix}
=\begin{pmatrix}1 &amp; 0 &amp; 0\\ \underline{\hspace{0.8cm}} &amp; 1 &amp; 0\\ \underline{\hspace{0.8cm}} &amp; \underline{\hspace{0.8cm}} &amp; 1\end{pmatrix}
\begin{pmatrix}\underline{\hspace{0.8cm}} &amp; \underline{\hspace{0.8cm}} &amp; \underline{\hspace{0.8cm}}\\ 0 &amp; \underline{\hspace{0.8cm}} &amp; \underline{\hspace{0.8cm}}\\ 0 &amp; 0 &amp; \underline{\hspace{0.8cm}}\end{pmatrix}.</span></p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">A=\begin{pmatrix}1 &amp; 0 &amp; 0\\ 2 &amp; 1 &amp; 0\\ -1 &amp; 3 &amp; 1\end{pmatrix}
\begin{pmatrix}3 &amp; -1 &amp; 1\\ 0 &amp; 2 &amp; 4\\ 0 &amp; 0 &amp; 2\end{pmatrix}</span></p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p>（6 分）用规范化的幂法求 <span class="tex-math">n</span> 阶矩阵 <span class="tex-math">A</span> 模最大特征值时，若迭代序列体现的规律为奇偶项分别收敛到 <span class="tex-math">a=(a_1,a_2,\cdots,a_n)^T</span> 和 <span class="tex-math">(-a_1,-a_2,\cdots,-a_n)^T</span>，则 <span class="tex-math">A</span> 的模最大特征值为<span class="blank"></span>，相应的特征向量为<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\|A\cdot a\|_\infty</span>（3 分），<span class="tex-math">a</span>（3 分）</p>
</dd>
</dl>
</div>

## 二、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>二、</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">f(x)=x^5+x-1</span>，试构造满足 <span class="tex-math">h(0)=f(0)</span>，<span class="tex-math">h'(0)=f'(0)</span>，<span class="tex-math">h(1)=f(1)</span>，<span class="tex-math">h'(1)=f'(1)</span> 的二重密切 Hermite 插值多项式 <span class="tex-math">h(x)</span>，并给出插值误差。</p>
<p><strong>【解答】</strong> 解：法一：差商表为：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">x_i</span></th>
<th style="text-align: center;"><span class="tex-math">f(x_i)</span></th>
<th style="text-align: center;">一阶差商</th>
<th style="text-align: center;">二阶差商</th>
<th style="text-align: center;">三阶差商</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"><span class="tex-math">-1</span></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"><span class="tex-math">-1</span></td>
<td style="text-align: center;"><span class="tex-math">1</span></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">1</span></td>
<td style="text-align: center;"><span class="tex-math">1</span></td>
<td style="text-align: center;"><span class="tex-math">2</span></td>
<td style="text-align: center;"><span class="tex-math">1</span></td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">1</span></td>
<td style="text-align: center;"><span class="tex-math">1</span></td>
<td style="text-align: center;"><span class="tex-math">6</span></td>
<td style="text-align: center;"><span class="tex-math">4</span></td>
<td style="text-align: center;"><span class="tex-math">3</span></td>
</tr>
</tbody>
</table>
<p>（8 分）</p>
</div>
<p>故所求插值多项式为 <span class="tex-math tex-display">h(x)=-1+x+x^2+3\cdot x^2\cdot(x-1)=3x^3-2x^2+x-1.</span> 法二：基函数法 <span class="tex-math tex-display">\begin{cases}p_0(0)=1\\ p_0'(0)=0\\ p_0(1)=0\\ p_0'(1)=0\end{cases},\quad
\begin{cases}p_1(0)=0\\ p_1'(0)=1\\ p_1(1)=0\\ p_1'(1)=0\end{cases},\quad
\begin{cases}q_0(0)=0\\ q_0'(0)=0\\ q_0(1)=1\\ q_0'(1)=0\end{cases},\quad
\begin{cases}q_1(0)=0\\ q_1'(0)=0\\ q_1(1)=0\\ q_1'(1)=1\end{cases}</span> 可解得： <span class="tex-math tex-display">p_0(x)=(x-1)^2(2x+1),\quad p_1(x)=x(x-1)^2,\quad q_0(x)=-x^2(2x-3),\quad q_1(x)=x^2(x-1).</span> 故所求为： <span class="tex-math tex-display">h(x)=h(0)p_0(x)+h'(0)p_1(x)+h(1)q_0(x)+h'(1)q_1(x)=3x^3-2x^2+x-1.</span> 误差为：<span class="tex-math">5\xi(x)\cdot x^2(x-1)^2,\ \xi\in[0,1]</span>.（2 分）</p>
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
<p><strong>【解答】</strong> 解： <span class="tex-math tex-display">T_6=\frac{0.2}{2}\cdot\bigl(2.00+5.84+2(2.44+2.96+3.56+4.24+5.00)\bigr)=4.4240</span> <span class="tex-math tex-display">S_3=\frac{0.2}{3}\cdot\bigl(2.00+5.84+4(2.44+3.56+5.00)+2(2.96+4.24)\bigr)=4.416</span></p>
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
<p><strong>【解答】</strong> 解：矛盾方程组为： <span class="tex-math tex-display">\begin{cases}
a+b\cdot 0=1\\
a+b\cdot 2=3\\
a+b\cdot 3=4\\
a+b\cdot 5=6
\end{cases}</span> 故得法方程为 <span class="tex-math tex-display">\begin{pmatrix}4 &amp; 10\\ 10 &amp; 38\end{pmatrix}\begin{pmatrix}a\\ b\end{pmatrix}=\begin{pmatrix}14\\ 48\end{pmatrix}
\quad\text{（8 分）}</span> 故得：<span class="tex-math">a=1</span>，<span class="tex-math">b=1</span>。（1 分）故所求拟合函数为 <span class="tex-math">1+\sqrt{(x)}</span>.（1 分）</p>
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
<p><strong>【解答】</strong> 解：(1)：设待解非线性方程为 <span class="tex-math">f(x)=0</span>，构造与之等价的方程 <span class="tex-math">x=\phi(x)</span>，取初值 <span class="tex-math">x_0</span> 构造迭代序列 <span class="tex-math">x_{k+1}=\phi(x_k)</span>，若迭代序列收敛，则收敛到的数即为方程的解.（5 分）</p>
<p>(2) Newton 迭代格式为 <span class="tex-math tex-display">x_{k+1}=x_k-\frac{f(x_k)}{f'(x_k)}</span> （5 分）迭代两次得：<span class="tex-math">x_1=1.2214</span>，<span class="tex-math">x_2=1.2207</span>.（2 分）</p>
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
<p><strong>【解答】</strong> 解：(1)：迭代分量形式为： <span class="tex-math tex-display">\begin{cases}
x_1^{(k+1)}=\dfrac{1}{5}x_2^{(k)}+\dfrac{3}{5}x_3^{(k)}+2\\[2mm]
x_2^{(k+1)}=\dfrac{1}{6}x_1^{(k+1)}+\dfrac{1}{3}x_3^{(k)}+\dfrac{10}{3}\\[2mm]
x_3^{(k+1)}=-\dfrac{1}{4}x_1^{(k+1)}-\dfrac{1}{2}x_2^{(k+1)}+\dfrac{15}{2}
\end{cases}
\qquad\text{（3 分）}</span> (2) <span class="tex-math tex-display">D=\begin{bmatrix}5 &amp; 0 &amp; 0\\ 0 &amp; 6 &amp; 0\\ 0 &amp; 0 &amp; 4\end{bmatrix},\quad
L=\begin{bmatrix}0 &amp; 0 &amp; 0\\ -1 &amp; 0 &amp; 0\\ 1 &amp; 2 &amp; 0\end{bmatrix},\quad
U=\begin{bmatrix}0 &amp; -1 &amp; -3\\ 0 &amp; 0 &amp; -2\\ 0 &amp; 0 &amp; 0\end{bmatrix}</span> 迭代矩阵 <span class="tex-math tex-display">G=-(D+L)^{-1}U=\begin{bmatrix}0 &amp; 1/5 &amp; 3/5\\ 0 &amp; 1/30 &amp; \frac{13}{30}\\ 0 &amp; -1/15 &amp; -\frac{11}{30}\end{bmatrix}</span> ，由 <span class="tex-math">\rho(G)\le\|G\|_1&lt;1</span> 知 Gauss-Seidel 迭代收敛（原文如此）.（5 分）</p>
<p>(3) 将 <span class="tex-math">A=\begin{pmatrix}5 &amp; -1 &amp; -3\\ -1 &amp; 6 &amp; -2\\ 1 &amp; 2 &amp; 4\end{pmatrix}</span> 拆成 <span class="tex-math">A=N-P</span>，则 <span class="tex-math">Ax=b\iff x=N^{-1}Px+N^{-1}b</span>. 取定 <span class="tex-math">N</span> 后迭代矩阵为 <span class="tex-math">N^{-1}P</span>.（5 分）</p>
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
<p><strong>【解答】</strong> 解：常微分方程的数值解为解函数 <span class="tex-math">y(x)</span> 在一些节点上 <span class="tex-math">\{x_i\}</span> 的近似值构成的集合 <span class="tex-math">\{y_i\}</span>. 步骤为：先对解函数定义区间进行剖分构造节点 <span class="tex-math">\{x_i\}</span>，根据微分方程构造 <span class="tex-math">y_i</span> 的差分方程，再求解出差分方程的解 <span class="tex-math">y_i</span>。（3 分）方法：Euler 法，预估校正法，Runge-kutta 法，线性多步法等.（3 分）</p>
<p>(2) <span class="tex-math">k_1=1.0000</span>，<span class="tex-math">k_2=1.1576</span>，<span class="tex-math">k_3=1.1663</span>，<span class="tex-math">k_4=1.3511</span>，<span class="tex-math">y(1.1)=1.1167</span>.（4 分）</p>
</dd>
</dl>
</div>
