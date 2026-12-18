---
title: "2021 年秋季学期计算方法（B）期末试卷（A 卷）及参考解答"
---

# 2021 年秋季学期计算方法（B）期末试卷（A 卷）及参考解答

<div class="exam-links">

阅读：[试题](/math/numerical-methods/2021-fall-final-a) / [答案](/math/numerical-methods/2021-fall-final-a-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2021-fall-final-a-with-answers.pdf) · [⬇️ 下载 PDF（70 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2021-fall-final-a-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2021-fall-final-a/2021-fall-final-a.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2021-fall-final-a-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2021-fall-final-a-2.pdf)

</div>

<div class="exam-body" v-pre>
<p>（除特殊说明，计算过程和结果不进行近似。）</p>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>（9 分）使用 Doolittle 分解算法分解如下矩阵 <span class="tex-math tex-display">A=\begin{pmatrix} 7 &amp; 3 &amp; 1\\ 4 &amp; 5 &amp; 2\\ 4 &amp; 1 &amp; 6\end{pmatrix}</span> 即求解单位下三角矩阵 <span class="tex-math">L</span> 和上三角形矩阵 <span class="tex-math">U</span>，使得 <span class="tex-math">A=LU</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{pmatrix} 7 &amp; 3 &amp; 1\\ 4 &amp; 5 &amp; 2\\ 4 &amp; 1 &amp; 6\end{pmatrix}
=\begin{pmatrix} 1 &amp; 0 &amp; 0\\[2pt] \dfrac{4}{7} &amp; 1 &amp; 0\\[8pt] \dfrac{4}{7} &amp; -\dfrac{5}{23} &amp; 1\end{pmatrix}
\begin{pmatrix} 7 &amp; 3 &amp; 1\\[2pt] 0 &amp; \dfrac{23}{7} &amp; \dfrac{10}{7}\\[8pt] 0 &amp; 0 &amp; \dfrac{132}{23}\end{pmatrix}</span></p>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>（9 分）设 <span class="tex-math">f(x)=cx^n+x\ (c\neq 0)</span>，<span class="tex-math">x_0&lt;x_1&lt;\cdots&lt;x_n\ (n&gt;2)</span> 为一组相异节点，试证明：</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{k=0}^{n}\frac{x_k^n}{(x_k-x_0)\cdots(x_k-x_{k-1})(x_k-x_{k+1})\cdots(x_k-x_n)}=1</span>；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p><span class="tex-math">f[x_0,x_1,\cdots,x_{n-1}]=c\displaystyle\sum_{k=0}^{n-1}x_k</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 略。</p>
</dd>
<dt><span>3、</span></dt>
<dd>
<p>（10 分）按下列数据，用最小二乘法做出形如 <span class="tex-math">f(x)=ae^{b\sqrt{x}}</span> 的拟合函数。（注意：计算过程保留 4 位小数）</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">i</span></th>
<th style="text-align: center;">1</th>
<th style="text-align: center;">2</th>
<th style="text-align: center;">3</th>
<th style="text-align: center;">4</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">x_i</span></td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">4</td>
<td style="text-align: center;">9</td>
<td style="text-align: center;">25</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">y_i</span></td>
<td style="text-align: center;">2.00</td>
<td style="text-align: center;">4.00</td>
<td style="text-align: center;">6.00</td>
<td style="text-align: center;">8.00</td>
</tr>
</tbody>
</table>
</div>
<p><strong>【解答】</strong> <span class="tex-math">y(x)=1.7939e^{0.3285\sqrt{x}}</span>。</p>
</dd>
<dt><span>4、</span></dt>
<dd>
<p>（12 分）考虑如下矩阵 <span class="tex-math tex-display">A=\begin{pmatrix} 2 &amp; 1\\ 1 &amp; 5\end{pmatrix}</span></p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>写出使用规范运算的反幂法计算 <span class="tex-math">A</span> 的特征值时的迭代格式；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>取初始值 <span class="tex-math">X^{(0)}=(1,1)^T</span>，计算矩阵 <span class="tex-math">A</span> 按模最小的特征值及其对应的特征向量。（注意：迭代收敛要求精确到小数点后 2 位，总迭代次数不超过 8 次。）</p>
</dd>
</dl>
<p><strong>【解答】</strong> （1）略；</p>
<p>（2）按模最小的特征值 <span class="tex-math">\lambda=1.70</span>，相应特征向量为 <span class="tex-math">X=(1.00,-0.30)^T</span>。</p>
</dd>
<dt><span>5、</span></dt>
<dd>
<p>（15 分）考虑线性方程组 <span class="tex-math">AX=B</span>，其中， <span class="tex-math tex-display">A=\begin{pmatrix} \frac12 &amp; 0 &amp; a\\[2pt] 0 &amp; \frac12 &amp; 0\\[2pt] a &amp; 0 &amp; \frac12\end{pmatrix},\quad
X=\begin{pmatrix} x_1\\ x_2\\ x_3\end{pmatrix},\quad
B=\begin{pmatrix} b_1\\ b_2\\ b_3\end{pmatrix}.</span></p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>分别写出相应的 Jacobi 迭代和 Gauss-Seidel 迭代的迭代矩阵；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>求 Jacobi 迭代收敛时，实数 <span class="tex-math">a</span> 的所有取值范围；</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>求 Gauss-Seidel 迭代收敛时，实数 <span class="tex-math">a</span> 的所有取值范围。</p>
</dd>
</dl>
<p><strong>【解答】</strong> Jacobi 迭代的迭代矩阵为：<span class="tex-math">\begin{pmatrix} 0 &amp; 0 &amp; -2a\\ 0 &amp; 0 &amp; 0\\ -2a &amp; 0 &amp; 0\end{pmatrix}</span>，收敛要求 <span class="tex-math">-\dfrac12&lt;a&lt;\dfrac12</span>；</p>
<p>Gauss-Seidel 迭代的迭代矩阵为：<span class="tex-math">\begin{pmatrix} 0 &amp; 0 &amp; -2a\\ 0 &amp; 0 &amp; 0\\ 0 &amp; 0 &amp; 4a^2\end{pmatrix}</span>，收敛要求 <span class="tex-math">-\dfrac12&lt;a&lt;\dfrac12</span>。</p>
</dd>
<dt><span>6、</span></dt>
<dd>
<p>（15 分）设有 <span class="tex-math">[-1,2]</span> 上的数值积分公式 <span class="tex-math tex-display">\int_{-1}^{2}f(x)\,dx\approx S\big(f(x)\big)=Af(-1)+Bf(2)+Cf(1)+Df'(1)</span></p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>试确定常数 <span class="tex-math">A,B,C,D</span>，使其达到最高阶代数精度；此时的代数精度是多少？</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>假设 <span class="tex-math">f(x)</span> 充分可微，试求此数值积分公式的积分误差。</p>
</dd>
</dl>
<p><strong>【解答】</strong> （1）<span class="tex-math">A=\dfrac{9}{16}</span>，<span class="tex-math">B=\dfrac34</span>，<span class="tex-math">C=\dfrac{27}{16}</span>，<span class="tex-math">D=-\dfrac98</span>，具有 3 阶精度；</p>
<p>（2）误差为 <span class="tex-math">-\dfrac{21}{160}f^{(4)}(\eta)</span>，<span class="tex-math">-1\le\eta\le 2</span>。</p>
</dd>
<dt><span>7、</span></dt>
<dd>
<p>（15 分）对于常微分方程的初值问题 <span class="tex-math tex-display">\begin{cases}
y'(x)=f(x,y),\quad x\in[a,b],\\
y(a)=y_0,
\end{cases}</span> 其中 <span class="tex-math">f(x,y)</span> 足够光滑。若取 <span class="tex-math">h=\dfrac{b-a}{m}</span>，<span class="tex-math">x_n=a+nh</span>，<span class="tex-math">n=0,1,\dots,m</span>，<span class="tex-math">m</span> 为正整数。试证明对任意参数 <span class="tex-math">t\in(0,1)</span>，如下形式的龙格-库塔格式是二阶的，并求其局部截断误差的表达式。 <span class="tex-math tex-display">\begin{cases}
y_{n+1}=y_n+\dfrac{h}{2}(K_2+K_3)\\
K_1=f(x_n,y_n)\\
K_2=f(x_n+th,\ y_n+thK_1)\\
K_3=f(x_n+(1-t)h,\ y_n+(1-t)hK_1)
\end{cases}</span></p>
<p><strong>【解答】</strong> 略。</p>
</dd>
<dt><span>8、</span></dt>
<dd>
<p>（15 分）记 <span class="tex-math">X=(x_1,x_2,x_3)^T</span>，<span class="tex-math">F(X)=\big(f_1(X),f_2(X),f_3(X)\big)^T</span>，考虑非线性方程组 <span class="tex-math tex-display">\begin{cases}
f_1(X)=x_1^2+e^{x_2}-\cos\Big(\dfrac{\pi}{2}x_3\Big)=0\\[4pt]
f_2(X)=x_1^3+x_2^3-x_3+3=0\\[2pt]
f_3(X)=4x_1+x_2^2-\ln(x_3+2)=0
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>写出求解非线性方程组 <span class="tex-math">F(X)=0</span> 的 Newton 迭代格式；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>取初始向量 <span class="tex-math">X^{(0)}=(1,1,1)^T</span>，求出 <span class="tex-math">F(X)</span> 在 <span class="tex-math">X^{(0)}</span> 处的 Jacobi 矩阵，并计算 <span class="tex-math">X^{(1)}</span>，即经过一次 Newton 迭代后的 <span class="tex-math">X</span>。（注意：计算过程保留 4 位小数）</p>
</dd>
</dl>
<p><strong>【解答】</strong> （1）<span class="tex-math">X^{(k+!)}=X^{(k)}-J^{-1}\big(X^{(k)}\big)F\big(X^{(k)}\big)</span>（原文如此，<span class="tex-math">X^{(k+!)}</span> 应为 <span class="tex-math">X^{(k+1)}</span>）；</p>
<p>（2） <span class="tex-math tex-display">J(X)=\begin{pmatrix}
2x_1 &amp; e^{x_2} &amp; \dfrac{\pi}{2}\sin\Big(\dfrac{\pi}{2}x_3\Big)\\[8pt]
3x_1^2 &amp; 3x_2^2 &amp; -1\\[4pt]
4 &amp; 2x_2 &amp; -\dfrac{1}{x_3+2}
\end{pmatrix},</span> <span class="tex-math tex-display">J\big(X^{(0)}\big)=\begin{pmatrix}
2.0000 &amp; 2.7183 &amp; 1.5708\\
3.0000 &amp; 3.0000 &amp; -1.0000\\
4.0000 &amp; 2.0000 &amp; -0.3333
\end{pmatrix},\qquad
X^{(1)}=\begin{pmatrix} 0.4171\\ 0.1806\\ 0.7931\end{pmatrix}.</span></p>
</dd>
</dl>
</div>
