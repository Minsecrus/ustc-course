---
title: "2012 年春季学期计算方法（B）期末试卷（第二套）参考解答"
---

# 2012 年春季学期计算方法（B）期末试卷（第二套）参考解答

<div class="exam-links">

阅读：[试题](/math/numerical-methods/2012-spring-final-2) / **答案** / [试题+答案](/math/numerical-methods/2012-spring-final-2-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2012-spring-final-2-answers.pdf) · [⬇️ 下载 PDF（60 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2012-spring-final-2-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2012-spring-final-2/2012-spring-final-2.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-2-1.jpg) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-2-2.jpg) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-2-3.jpg) · [🗂️ 原始文件 4](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-2-4.jpg) · [🗂️ 原始文件 5](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-2-5.jpg) · [🗂️ 原始文件 6](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-2-6.jpg) · [🗂️ 原始文件 7](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-2-7.jpg) · [🗂️ 原始文件 8](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-2-8.jpg)

</div>

<div class="exam-body" v-pre>
<p>说明：计算结果保留 4 位小数。</p>
</div>

## 一、填空

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">4</span> 位（3 分），<span class="tex-math">&gt;2.9494\cdot10^{-5}</span>（3 分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">17</span>（3 分），<span class="tex-math">24</span>（3 分）</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math tex-display">\sum_{0\le i\le n}\frac{f(x_i)}{\prod\limits_{j\neq i}(x_i-x_j)}</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">-\dfrac{1}{2}(b-a)^2f'(\xi),\ \xi\in[a,b]</span>（3 分）</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p><span class="tex-math">0.3233</span>（3 分）</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p><span class="tex-math tex-display">A=\begin{pmatrix}1 &amp; 0 &amp; 0\\ 2 &amp; 1 &amp; 0\\ -1 &amp; 3 &amp; 1\end{pmatrix}
\begin{pmatrix}3 &amp; -1 &amp; 1\\ 0 &amp; 2 &amp; 4\\ 0 &amp; 0 &amp; 2\end{pmatrix}</span></p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p><span class="tex-math">\|A\cdot a\|_\infty</span>（3 分），<span class="tex-math">a</span>（3 分）</p>
</dd>
</dl>
</div>

## 二、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>二、</span></dt>
<dd>
<p>解：法一：差商表为：</p>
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
<p>解： <span class="tex-math tex-display">T_6=\frac{0.2}{2}\cdot\bigl(2.00+5.84+2(2.44+2.96+3.56+4.24+5.00)\bigr)=4.4240</span> <span class="tex-math tex-display">S_3=\frac{0.2}{3}\cdot\bigl(2.00+5.84+4(2.44+3.56+5.00)+2(2.96+4.24)\bigr)=4.416</span></p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>解：矛盾方程组为： <span class="tex-math tex-display">\begin{cases}
a+b\cdot 0=1\\
a+b\cdot 2=3\\
a+b\cdot 3=4\\
a+b\cdot 5=6
\end{cases}</span> 故得法方程为 <span class="tex-math tex-display">\begin{pmatrix}4 &amp; 10\\ 10 &amp; 38\end{pmatrix}\begin{pmatrix}a\\ b\end{pmatrix}=\begin{pmatrix}14\\ 48\end{pmatrix}
\quad\text{（8 分）}</span> 故得：<span class="tex-math">a=1</span>，<span class="tex-math">b=1</span>。（1 分）故所求拟合函数为 <span class="tex-math">1+\sqrt{(x)}</span>.（1 分）</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>解：(1)：设待解非线性方程为 <span class="tex-math">f(x)=0</span>，构造与之等价的方程 <span class="tex-math">x=\phi(x)</span>，取初值 <span class="tex-math">x_0</span> 构造迭代序列 <span class="tex-math">x_{k+1}=\phi(x_k)</span>，若迭代序列收敛，则收敛到的数即为方程的解.（5 分）</p>
<p>(2) Newton 迭代格式为 <span class="tex-math tex-display">x_{k+1}=x_k-\frac{f(x_k)}{f'(x_k)}</span> （5 分）迭代两次得：<span class="tex-math">x_1=1.2214</span>，<span class="tex-math">x_2=1.2207</span>.（2 分）</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>解：(1)：迭代分量形式为： <span class="tex-math tex-display">\begin{cases}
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
<p>解：常微分方程的数值解为解函数 <span class="tex-math">y(x)</span> 在一些节点上 <span class="tex-math">\{x_i\}</span> 的近似值构成的集合 <span class="tex-math">\{y_i\}</span>. 步骤为：先对解函数定义区间进行剖分构造节点 <span class="tex-math">\{x_i\}</span>，根据微分方程构造 <span class="tex-math">y_i</span> 的差分方程，再求解出差分方程的解 <span class="tex-math">y_i</span>。（3 分）方法：Euler 法，预估校正法，Runge-kutta 法，线性多步法等.（3 分）</p>
<p>(2) <span class="tex-math">k_1=1.0000</span>，<span class="tex-math">k_2=1.1576</span>，<span class="tex-math">k_3=1.1663</span>，<span class="tex-math">k_4=1.3511</span>，<span class="tex-math">y(1.1)=1.1167</span>.（4 分）</p>
</dd>
</dl>
</div>
