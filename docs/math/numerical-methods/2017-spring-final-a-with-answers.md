---
title: "2017 年春季学期计算方法（B）期末试卷（A 卷）及参考解答"
---

# 2017 年春季学期计算方法（B）期末试卷（A 卷）及参考解答

<div class="exam-links">

阅读：[试题](/math/numerical-methods/2017-spring-final-a) / [答案](/math/numerical-methods/2017-spring-final-a-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2017-spring-final-a-with-answers.pdf) · [⬇️ 下载 PDF（80 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2017-spring-final-a-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2017-spring-final-a/2017-spring-final-a.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2017-spring-final-a.doc)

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
<p><strong>【解答】</strong> <span class="tex-math">x=0.00071425</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知 <span class="tex-math">A=\begin{pmatrix} 1 &amp; 7 &amp; -9\\ 0 &amp; -13 &amp; -10\\ 0 &amp; 21 &amp; 16\end{pmatrix}</span>，则 <span class="tex-math">\|A\|_1=\underline{\hspace{2cm}}</span>，<span class="tex-math">\|A\|_\infty=\underline{\hspace{2cm}}</span>，<span class="tex-math">\rho(A)=\underline{\hspace{2cm}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\|A\|_1=41</span>，<span class="tex-math">\|A\|_\infty=37</span>，<span class="tex-math">\rho(A)=2</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>计算矩阵按模最大特征值的方法是<span class="blank"></span>，计算矩阵按模最小特征值的方法是<span class="blank"></span>，计算实对称矩阵全部特征值的方法是<span class="blank"></span>。</p>
<p><strong>【解答】</strong> 幂法；反幂法；Jacobi。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">l_0(x),l_1(x),l_2(x),l_3(x)</span> 是以互异的 <span class="tex-math">x_0,x_1,x_2,x_3</span> 为节点的 Lagrange 插值基函数则 <span class="tex-math tex-display">\sum_{i=0}^{3} l_i(x)(x_i+2)^3=\underline{\hspace{3cm}}</span></p>
<p><strong>【解答】</strong> <span class="tex-math">(x+2)^3</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">f(x)</span> 为 n 次多项式，<span class="tex-math">n&gt;5</span>，由数据 <span class="tex-math">f(0),\ f'(0),\ f(1),\ f'(1),\ f''(1)</span>，构造插值多项式的插值余项为<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{f^{(5)}(\xi)}{5!}x^2(x-1)^3</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>n 个节点的数值积分公式至多可以达到<span class="blank"></span>阶代数精度。</p>
<p><strong>【解答】</strong> <span class="tex-math">2n-1</span></p>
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
<p><strong>【解答】</strong> </p>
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
<td style="text-align: center;"><span class="tex-math">-2</span></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;">2</td>
<td style="text-align: center;"><span class="tex-math">1</span></td>
<td style="text-align: center;"><span class="tex-math">-3</span></td>
<td style="text-align: center;"><span class="tex-math">4</span></td>
<td style="text-align: center;"><span class="tex-math">3</span></td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;">3</td>
<td style="text-align: center;"><span class="tex-math">2</span></td>
<td style="text-align: center;"><span class="tex-math">13</span></td>
<td style="text-align: center;"><span class="tex-math">16</span></td>
<td style="text-align: center;"><span class="tex-math">6</span></td>
<td style="text-align: center;"><span class="tex-math">1</span></td>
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
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{pmatrix} 4 &amp; 5.1\\ 5.1 &amp; 6.59\end{pmatrix}
\begin{pmatrix} \ln a\\ b\end{pmatrix}
=\begin{pmatrix} 3.77\\ 5.069\end{pmatrix}</span> <span class="tex-math tex-display">\ln a=-2.8788,\quad b=2.9971,\quad a=e^{-2.8788}=0.0562</span> <span class="tex-math tex-display">y(x)=0.0562e^{2.9971}\ \text{（原文如此，指数中缺 $x$）}</span></p>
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
<p><strong>【解答】</strong> <span class="tex-math tex-display">S_n(f)=\frac{h}{3}\left[f(a)+4\sum_{i=0}^{m-1}f(x_{2i+1})+2\sum_{i=1}^{m-1}f(x_{2i})+f(b)\right]</span> <span class="tex-math tex-display">\begin{aligned}
\int_{1.2}^{1.8} f(x)\,dx&amp;=\int_{1.2}^{1.3} f(x)\,dx+\int_{1.3}^{1.7} f(x)\,dx+\int_{1.7}^{1.8} f(x)\,dx\\
&amp;=\frac{0.05}{3}[3.90+4\cdot 4.20+3.70]+\frac{0.2}{3}[3.90+4\cdot 4.20+3.70]\\
&amp;\phantom{={}}\ \frac{0.05}{3}[3.90+4\cdot 4.20+3.70]=2.68
\end{aligned}</span> （原文如此：后两项方括号内的数值照抄了第一项；按表中数据应分别为 <span class="tex-math">[3.70+4\cdot 4.30+5.10]</span> 与 <span class="tex-math">[5.10+4\cdot 5.60+4.90]</span>，各项相加结果为 <span class="tex-math">2.68</span>。）</p>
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
<p><strong>【解答】</strong> (1) <span class="tex-math tex-display">\left\{\begin{aligned}
x_1^{(k+1)}&amp;=x_2^{(k)}-\alpha x_3^{(k)}+b_1\\
x_2^{(k+1)}&amp;=-x_1^{(k)}+b_2\\
x_3^{(k+1)}&amp;=-\alpha x_1^{(k)}+b_3
\end{aligned}\right.\qquad\text{（3 分）}</span> (2) <span class="tex-math tex-display">\left\{\begin{aligned}
x_1^{(k+1)}&amp;=x_2^{(k)}-\alpha x_3^{(k)}+b_1\\
x_2^{(k+1)}&amp;=-x_1^{(k+1)}+b_2\\
x_3^{(k+1)}&amp;=-\alpha x_1^{(k+1)}+b_3
\end{aligned}\right.\qquad\text{（3 分）}</span> (3) <span class="tex-math tex-display">S=\begin{pmatrix} 0 &amp; 1 &amp; -\alpha\\ 0 &amp; -1 &amp; \alpha\\ 0 &amp; -\alpha &amp; \alpha^2\end{pmatrix}\qquad\text{（4 分）}</span> (4) <span class="tex-math">\rho(S)=|1-\alpha^2|</span>，<span class="tex-math">|1-\alpha^2|&lt;1</span>，（5 分） <span class="tex-math tex-display">|\alpha|&lt;\sqrt{2},\quad \alpha\neq 0</span></p>
</div>

## 五．（15 分）

<div class="exam-body" v-pre>
<p>常微分方程初值问题 <span class="tex-math tex-display">\left\{\begin{aligned}
&amp;\frac{dy}{dx}=f(x,y),\quad (a\le x\le b)\\
&amp;y(a)=y_0
\end{aligned}\right.</span> 用线性多步法构造 <span class="tex-math">p=3,\ q=2</span> 的显式格式的求解公式。</p>
<p><strong>【解答】</strong> 按题意，积分区间为 <span class="tex-math">[x_{n-3},x_{n+1}]</span>；积分节点为 <span class="tex-math">\{x_n,x_{n-1},x_{n-2}\}</span>。 <span class="tex-math tex-display">\begin{aligned}
y_{n+1}=y_{n-3}+\int_{x_{n-3}}^{x_{n+1}}\big[&amp;l_0(x)f(x_n,y(x_n))+l_1(x)f(x_{n-1},y(x_{n-1}))\\
&amp;+l_1(x)f(x_{n-1},y(x_{n-1}))\big]dx
\end{aligned}</span> （原文如此：第三项应为 <span class="tex-math">l_2(x)f(x_{n-2},y(x_{n-2}))</span>。） <span class="tex-math tex-display">y_{n+1}=y_{n-3}+h[a_0f(x_n,y_n)+a_1f(x_{n-1},y_{n-1})+a_2f(x_{n-2},y_{n-2})]\qquad\text{（5 分）}</span> 积分系数： <span class="tex-math tex-display">\begin{aligned}
a_0h&amp;=\int_{x_{n-3}}^{x_{n+1}}\frac{(x-x_{n-1})(x-x_{n-2})}{(x_n-x_{n-1})(x_n-x_{n-2})}\,dx=\frac{8}{3}h\\[4pt]
a_1h&amp;=\int_{x_{n-1}}^{x_{n+1}}\frac{(x-x_n)(x-x_{n-2})}{(x_{n-1}-x_n)(x_{n-1}-x_{n-2})}\,dx=-\frac{4}{3}h\\[4pt]
a_2h&amp;=\int_{x_{n-1}}^{x_{n+1}}\frac{(x-x_n)(x-x_{n-1})}{(x_{n-2}-x_n)(x_{n-2}-x_{n-1})}\,dx=\frac{8}{3}h
\end{aligned}\qquad\text{（9 分）}</span> （原文如此：<span class="tex-math">a_1h</span>、<span class="tex-math">a_2h</span> 的积分下限应为 <span class="tex-math">x_{n-3}</span>。）</p>
<p>计算格式： <span class="tex-math tex-display">\begin{aligned}
y_{n+1}&amp;=y_{n-3}+\frac{h}{3}[8f(x_n,y_n)-4f(x_{n-1},y_{n-1})+8f(x_{n-2},y_{n-2})]\\
y_{n+1}&amp;=y_{n-3}+\frac{4h}{3}[2f(x_n,y_n)-f(x_{n-1},y_{n-1})+2f(x_{n-2},y_{n-2})]
\end{aligned}\qquad\text{（1 分）}</span></p>
</div>

## 六．（5 分）

<div class="exam-body" v-pre>
<p>推导用 Doolittle 分解求解线性方程组 <span class="tex-math">Ax=b</span> 的公式，其中 <span class="tex-math">A</span> 是 <span class="tex-math">n</span> 阶方阵，<span class="tex-math">A=LU</span>，<span class="tex-math">L</span> 是单位下三角阵，<span class="tex-math">U</span> 是上三角阵。</p>
<p><strong>【解答】</strong> 推导：计算 U 的第 k 行元素 <span class="tex-math">u_{kk},u_{k,k+1},\cdots,u_{k,n}</span> <span class="tex-math tex-display">a_{kj}=\sum_{r=1}^{n}l_{kr}u_{rj}
=\begin{pmatrix} l_{k1} &amp; l_{k2} &amp; \cdots &amp; l_{k,k-1} &amp; 1 &amp; 0\cdots 0\end{pmatrix}
\begin{pmatrix} u_{1j}\\ \vdots\\ u_{jj}\\ 0\\ \vdots\\ 0\end{pmatrix}
=\sum_{r=1}^{k}l_{kr}u_{rj}=\sum_{r=1}^{k-1}l_{kr}u_{rj}+u_{kj}</span> <span class="tex-math tex-display">u_{kj}=a_{kj}-\sum_{r=1}^{k-1}l_{kr}u_{rj},\quad j=k,k+1,\cdots,n</span> 计算 L 的第 k 列元素 <span class="tex-math">l_{k+1,k},l_{k+2,k},\cdots,l_{n,k}</span> <span class="tex-math tex-display">a_{ik}=\sum_{r=1}^{n}l_{ir}u_{rk}
=(l_{i1},\cdots,l_{i,i-1},1,0,\cdots,0)
\begin{pmatrix} u_{1k}\\ \vdots\\ u_{kk}\\ 0\\ \vdots\\ 0\end{pmatrix}
=\sum_{r=1}^{k-1}l_{ir}u_{rk}+l_{ik}u_{kk}</span> <span class="tex-math tex-display">l_{ik}=\Big(a_{ik}-\sum_{r=1}^{k-1}l_{ir}u_{rk}\Big)\Big/u_{kk},\quad i=k+1,k+2,\cdots,n</span> <span class="tex-math tex-display">Ax=LUx=b,\qquad Ly=b,\ Ux=y</span> 解方程组 <span class="tex-math">LY=b</span>： <span class="tex-math tex-display">y_i=b_i-\sum_{j=1}^{i-1}l_{ij}y_j,\quad i=1,2,\cdots,n</span> 解方程组 <span class="tex-math">UX=Y</span>： <span class="tex-math tex-display">x_i=\Big(y_i-\sum_{j=i+1}^{n}u_{ij}x_j\Big)\Big/u_{ii},\quad i=n,n-1,\cdots,1</span></p>
</div>

## 七．（5 分）

<div class="exam-body" v-pre>
<p>证明：求非线性方程 <span class="tex-math">f(x)=0</span> 的根的牛顿迭代法是二阶方法。</p>
<p><strong>【解答】</strong> 证明： <span class="tex-math tex-display">x_{k+1}=x_k-\frac{f(x_k)}{f'(x_k)},\quad k=1,2,\cdots</span> 迭代方程是 <span class="tex-math">\varphi(x)=x-\dfrac{f(x)}{f'(x)}</span>， <span class="tex-math tex-display">\varphi'(x)=\frac{f(x)f''(x)}{(f'(x))^2}\qquad\text{（1 分）}</span> <span class="tex-math tex-display">\begin{aligned}
x_{k+1}-\alpha&amp;=\phi(x_k)-\phi(\alpha)\\
&amp;=\phi(\alpha)+(x_k-\alpha)\phi'(\alpha)+\frac{(x_k-\alpha)^2}{2!}\phi''(\xi)-\phi(\alpha)\\
&amp;=\frac{(x_k-\alpha)^2}{2!}\varphi''(\xi)
\end{aligned}\qquad\text{（3 分）}</span> <span class="tex-math tex-display">\Big(\ \lim_{k\to\infty}\frac{|e_{k+1}|}{|e_k|^n}=\lim_{k\to\infty}\frac{|x_{k+1}-\alpha|}{|x_k-\alpha|^n}=M\ \Big)</span> <span class="tex-math tex-display">\lim_{k\to\infty}\frac{|x_{k+1}-\alpha|}{|x_k-\alpha|^2}=\lim_{k\to\infty}\frac{|e_{k+1}|}{|e_k|^2}=\varphi''(\alpha)\qquad\text{（1 分）}</span> 求单根牛顿迭代是二阶迭代方法.</p>
</div>
