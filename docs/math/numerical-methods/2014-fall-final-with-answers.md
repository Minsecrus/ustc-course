---
title: "2014 年秋季学期计算方法（B）期末试卷及参考解答"
---

# 2014 年秋季学期计算方法（B）期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/numerical-methods/2014-fall-final) / [答案](/math/numerical-methods/2014-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2014-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（80 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2014-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2014-fall-final/2014-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2014-fall-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2014-fall-final-2.jpg) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2014-fall-final-3.jpg) · [🗂️ 原始文件 4](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2014-fall-final-4.jpg) · [🗂️ 原始文件 5](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2014-fall-final-5.jpg) · [🗂️ 原始文件 6](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2014-fall-final-6.jpg) · [🗂️ 原始文件 7](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2014-fall-final-7.jpg)

</div>

<div class="exam-body" v-pre>
<p>说明：计算结果保留 4 位小数。</p>
</div>

## 一、填空题（本题有 6 小题，每小题 6 分，共 36 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">\sqrt{20}</span> 的近似值 <span class="tex-math">\bar{x}</span> 相对误差为 <span class="tex-math">0.1\%</span>，则 <span class="tex-math">\bar{x}</span> 的绝对误差限为<span class="blank"></span>，有<span class="blank"></span>位有效数字。</p>
<p><strong>【解答】</strong> （原卷手写）绝对误差限为 <span class="tex-math">4.47\times10^{-3}</span>；有 <span class="tex-math">4</span> 位有效数字。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">A=\begin{pmatrix}1 &amp; 1\\ 3 &amp; 1\end{pmatrix}</span>，则范数 <span class="tex-math">\|A\|_2=</span><span class="blank"></span>，谱半径 <span class="tex-math">\rho(A)=</span><span class="blank"></span>。</p>
<p><strong>【解答】</strong> （原卷手写）<span class="tex-math">\|A\|_2=\sqrt{6+4\sqrt{2}}</span>（上方另写 <span class="tex-math">2+\sqrt{2}</span>）；<span class="tex-math">\rho(A)=1+\sqrt{3}</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">f(x)=8x^8-x^6+3</span>，则差商 <span class="tex-math">f[0,1]=</span><span class="blank"></span>，<span class="tex-math">f[2^0,2^1,\cdots,2^8]=</span><span class="blank"></span>。</p>
<p><strong>【解答】</strong> （原卷手写）<span class="tex-math">f[0,1]=7</span>；<span class="tex-math">f[2^0,2^1,\cdots,2^8]=8</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设三次样条函数 <span class="tex-math tex-display">S(x)=\begin{cases}
x^3, &amp; 0\le x\le 1,\\[2pt]
\frac12(x-1)^3+a(x-1)^2+b(x-1)+c, &amp; 1\le x\le 2,
\end{cases}</span> 则 <span class="tex-math">a=</span><span class="blank"></span>，<span class="tex-math">b=</span><span class="blank"></span>，<span class="tex-math">c=</span><span class="blank"></span>。</p>
<p><strong>【解答】</strong> （原卷手写）<span class="tex-math">a=3</span>，<span class="tex-math">b=3</span>，<span class="tex-math">c=1</span>。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>设对称矩阵 <span class="tex-math">A=\begin{pmatrix}0 &amp; 0 &amp; 1\\ 0 &amp; 1 &amp; 0\\ 1 &amp; 0 &amp; 0\end{pmatrix}</span>，则 Givens 变换 <span class="tex-math tex-display">Q(1,3,\theta)=\underline{\left(\vphantom{\begin{matrix}0\\0\\0\end{matrix}}\hspace{2.5cm}\right)},</span> 使得 <span class="tex-math">Q(1,3,\theta)^TAQ(1,3,\theta)=\begin{pmatrix}1 &amp; 0 &amp; 0\\ 0 &amp; 1 &amp; 0\\ 0 &amp; 0 &amp; 1\end{pmatrix}</span>。</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>设 <span class="tex-math">f(x)\in C^4[0,1]</span>，则满足 <span class="tex-math">h(0)=f(0)=1</span>，<span class="tex-math">h'(0)=f'(0)=3</span>，<span class="tex-math">h''(0)=f''(0)=-4</span>，<span class="tex-math">h(1)=f(1)=3</span> 的最低次插值多项式 <span class="tex-math">h(x)</span> 为<span class="blank"></span>，插值余项为<span class="blank"></span>。</p>
</dd>
</dl>
</div>

## 二、（本题 10 分）

<div class="exam-body" v-pre>
<p>用 Courant 分解法求解线性方程组： <span class="tex-math tex-display">\begin{pmatrix}1 &amp; -3 &amp; 0\\ -3 &amp; 7 &amp; -4\\ 0 &amp; -1 &amp; 2\end{pmatrix}
\begin{pmatrix}x_1\\ x_2\\ x_3\end{pmatrix}
=\begin{pmatrix}-11\\ 29\\ -6\end{pmatrix}</span></p>
<p><strong>【解答】</strong> （原卷手写，照录） <span class="tex-math tex-display">\begin{pmatrix}1 &amp; &amp; \\ -3 &amp; -2 &amp; \\ 0 &amp; 1 &amp; 4\end{pmatrix}
\begin{pmatrix}1 &amp; -3 &amp; 0\\ &amp; 1 &amp; 2\\ &amp; &amp; 1\end{pmatrix}
\begin{pmatrix}x_1\\ x_2\\ x_3\end{pmatrix}
=\begin{pmatrix}-11\\ 29\\ -6\end{pmatrix},</span> <span class="tex-math tex-display">\begin{pmatrix}1 &amp; &amp; \\ -3 &amp; -2 &amp; \\ 0 &amp; 1 &amp; 4\end{pmatrix}
\begin{pmatrix}y_1\\ y_2\\ y_3\end{pmatrix}
=\begin{pmatrix}-11\\ -29\\ -6\end{pmatrix},\qquad
\begin{pmatrix}y_1\\ y_2\\ y_3\end{pmatrix}
=\begin{pmatrix}-11\\ 31\\ -\frac{37}{4}\end{pmatrix},</span> <span class="tex-math tex-display">\begin{pmatrix}1 &amp; -3 &amp; 0\\ &amp; 1 &amp; 2\\ &amp; &amp; 1\end{pmatrix}
\begin{pmatrix}x_1\\ x_2\\ x_3\end{pmatrix}
=\begin{pmatrix}-11\\ 31\\ -\frac{37}{4}\end{pmatrix},\qquad
\begin{pmatrix}x_1\\ x_2\\ x_3\end{pmatrix}
=\begin{pmatrix}\frac{275}{2}\\[2pt] \frac{99}{2}\\[2pt] -\frac{37}{4}\end{pmatrix}.</span></p>
</div>

## 三、（本题 10 分）

<div class="exam-body" v-pre>
<p>下表为 <span class="tex-math">f(x)=e^{2x}</span> 在 <span class="tex-math">[0,1]</span> 区间某些等分点上的函数值，分别用复化梯形积分公式和复化 Simpson 积分公式计算 <span class="tex-math">\displaystyle\int_0^1 e^{2x}\,\mathrm{d}x</span>。</p>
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
<td style="text-align: center;">1</td>
<td style="text-align: center;">1.2840</td>
<td style="text-align: center;">1.6487</td>
<td style="text-align: center;">2.1170</td>
<td style="text-align: center;">2.7183</td>
<td style="text-align: center;">3.4903</td>
<td style="text-align: center;">4.4817</td>
<td style="text-align: center;">5.7546</td>
<td style="text-align: center;">7.3891</td>
</tr>
</tbody>
</table>
</div>
<p>（表中 0.675 原文如此。）</p>
<p><strong>【解答】</strong> （原卷手写，中间求和过程未写完）</p>
<p>复化梯形： <span class="tex-math tex-display">I_n(f)=\frac{h}{2}\Big[f(a)+2\sum_{i=1}^{n-1}f(x_i)+f(b)\Big]
=\frac{0.125}{2}\big[1+2(\cdots\big]=3.2111.</span> 复化 Simpson： <span class="tex-math tex-display">I_n(f)=\frac{0.125}{3}\big[f(a)+\cdots 2(\cdots\big]=3.1946.</span></p>
</div>

## 四、（本题 10 分）

<div class="exam-body" v-pre>
<p>用最小二乘法原理求一个形如 <span class="tex-math">y=a+bx^2</span> 的经验公式，使其与下列数据相拟合：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">x</span></th>
<th style="text-align: center;">3</th>
<th style="text-align: center;">4</th>
<th style="text-align: center;">5</th>
<th style="text-align: center;">6</th>
<th style="text-align: center;">7</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">y</span></td>
<td style="text-align: center;">19.0</td>
<td style="text-align: center;">32.3</td>
<td style="text-align: center;">49.0</td>
<td style="text-align: center;">73.3</td>
<td style="text-align: center;">97.8</td>
</tr>
</tbody>
</table>
</div>
<p><strong>【解答】</strong> （原卷手写）矛盾方程组 <span class="tex-math tex-display">\begin{pmatrix}1 &amp; 9\\ 1 &amp; 16\\ 1 &amp; 25\\ 1 &amp; 36\\ 1 &amp; 49\end{pmatrix}
\begin{pmatrix}a\\ b\end{pmatrix}
=\begin{pmatrix}19.0\\ 32.3\\ 49.0\\ 73.3\\ 97.8\end{pmatrix},</span> 法方程 <span class="tex-math tex-display">\begin{pmatrix}5 &amp; 135\\ 135 &amp; 4659\end{pmatrix}
\begin{pmatrix}a\\ b\end{pmatrix}
=\begin{pmatrix}271.4\\ 8878.68\end{pmatrix},
\qquad
\begin{pmatrix}a\\ b\end{pmatrix}
=\begin{pmatrix}12.98\\ 1.529\end{pmatrix}.</span></p>
</div>

## 五、（本题 12 分）

<div class="exam-body" v-pre>
<p>已知方程 <span class="tex-math">x^3-x^2-1=0</span> 在 <span class="tex-math">x=1.5</span> 附近有实根，</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>用牛顿迭代法求根，取初值 <span class="tex-math">x_0=1.5</span>，计算到 <span class="tex-math">|x_{k+1}-x_k|&lt;0.05</span> 时停止；</p>
<p><strong>【解答】</strong> （原卷手写）迭代格式： <span class="tex-math tex-display">x_{n+1}=x_n-\frac{f(x_n)}{f'(x_n)},\qquad
x_{n+1}=x_n-\frac{x_n^3-x_n^2-1}{3x_n^2-2x_n}.</span> <span class="tex-math">x_1=1.466667</span>，<span class="tex-math">x_2=1.46557</span>，<span class="tex-math">x_3=1.4655</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>判断迭代序列：<span class="tex-math">x_{k+1}=1+\dfrac{1}{x_k^2}</span> 对初值 <span class="tex-math">x_0=1.5</span> 的收敛性，并简述理由。</p>
<p><strong>【解答】</strong> （原卷手写）<span class="tex-math">\varphi(x)=1+\dfrac{1}{x^2}</span>，<span class="tex-math">\varphi'(x)=-\dfrac{2}{x^3}</span>，<span class="tex-math">\varphi(1.5)=0.5925</span>（原文如此）， 在 <span class="tex-math">[1.4,2]</span> 内 <span class="tex-math">|\varphi(x)|&lt;0.73</span>（原文如此）。</p>
</dd>
</dl>
</div>

## 六、（本题 12 分）

<div class="exam-body" v-pre>
<p>用迭代法解线性方程组 <span class="tex-math">\begin{pmatrix}1 &amp; 1\\ a &amp; 1\end{pmatrix}\begin{pmatrix}x_1\\ x_2\end{pmatrix}=\begin{pmatrix}b_1\\ b_2\end{pmatrix}</span>，其中实数 <span class="tex-math">a\neq 1</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>分别写出 Jacobi 迭代公式、Gauss-Seidel 迭代公式及松弛因子为 <span class="tex-math">\omega</span> 的松弛迭代公式；</p>
<p><strong>【解答】</strong> （原卷手写，仅写出 Jacobi 迭代） <span class="tex-math tex-display">X^{(k+1)}=RX^{(k)}+g,\qquad
R=-\begin{pmatrix}0 &amp; 1\\ a &amp; 0\end{pmatrix},\qquad
g=\begin{pmatrix}b_1\\ b_2\end{pmatrix}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>写出 Gauss-Seidel 的迭代矩阵，并求 <span class="tex-math">a</span> 的取值范围使得 Gauss-Seidel 迭代收敛。</p>
<p><strong>【解答】</strong> （原卷手写） <span class="tex-math tex-display">-\begin{pmatrix}0 &amp; 1\\ 0 &amp; -a\end{pmatrix},\qquad \rho(A)=|a|,</span> <span class="tex-math">|a|&lt;1</span> 时收敛。</p>
</dd>
</dl>
</div>

## 七、（本题 10 分）

<div class="exam-body" v-pre>
<p>设有线性多步格式：<span class="tex-math">y_{n+1}=y_n+h[Af(x_n,y_n)+Bf(x_{n-2},y_{n-2})+Cf(x_{n-4},y_{n-4})]</span>，<span class="tex-math">n\geqslant 4</span>，其中 <span class="tex-math">A,B,C\in\mathbb{R}</span> 是常数。当该数值格式应用于常微分方程初值问题 <span class="tex-math tex-display">\begin{cases}
\dfrac{dy}{dx}=a+bx+cx^2,\ x\in[x_0,+\infty)\\[6pt]
y(x_0)=y_0.
\end{cases}</span> 时，对于任意给定的 <span class="tex-math">a,b,c\in\mathbb{R}</span> 可以得到该方程的精确解（假定计算过程中无舍入误差），试确定常数 <span class="tex-math">A,B,C</span>。</p>
<p><strong>【解答】</strong> （原卷手写，未完成） <span class="tex-math tex-display">\boxed{y=ax+\frac{b}{2}x^2+\frac{c}{3}x^3}
\qquad
y_{n+1}=y_n+\int_{x_n}^{x_{n+1}}f(x)\,\mathrm{d}x,</span> <span class="tex-math tex-display">\begin{align*}
y_{n+1}&amp;=y(x_n+h)=a(x_n+h)+\frac{b}{2}(x_n+h)^2+\frac{c}{3}(x_n+h)^3\\
&amp;=\underbrace{ax_n+\frac{b}{2}x_n^2+\frac{c}{3}x_n^3}_{=y_n}+ah+\frac{b}{2}(2x_nh+h^2)+\frac{c}{3}(3x_n^2h+3x_nh^2+h^3),\\
y_{n+1}-y_n&amp;=\Big(ah+\frac{b}{2}h^2+\frac{c}{3}h^3\Big)+bhx_n+cx_nh(x_n+h)\\
&amp;=h\Big[a+\frac{bh}{2}+\frac{ch^2}{3}+bx_n+cx_n(x_n+h)\Big].
\end{align*}</span></p>
</div>
