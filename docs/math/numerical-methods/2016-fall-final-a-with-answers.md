---
title: "2016 年秋季学期计算方法（B）期末试卷（A 卷）及参考解答"
---

# 2016 年秋季学期计算方法（B）期末试卷（A 卷）及参考解答

<div class="exam-links">

[试题](/math/numerical-methods/2016-fall-final-a) / [答案](/math/numerical-methods/2016-fall-final-a-answers) / **试题+答案** · [下载 PDF（82 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2016-fall-final-a-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2016-fall-final-a/2016-fall-final-a.tex)

</div>

<div class="exam-body" v-pre>
<p>注：计算结果保留 4 位小数。</p>
</div>

## 一、（30 分）填空

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（9 分）用规范的幂法求矩阵 <span class="tex-math">A</span> 的特征值。若 <span class="tex-math">A</span> 的按模最大特征值只有一个，则序列表现为</p>
<p><span class="blank"></span></p>
<p><span class="blank"></span></p>
<p>若 <span class="tex-math">A</span> 的按模最大特征值是互为反号的两个实数，则序列表现为</p>
<p><span class="blank"></span></p>
<p><strong>【解答】</strong> 序列会收敛到一个向量（当特征值 <span class="tex-math">&gt;0</span>），或奇、偶序列收敛到互为反号的两个向量（特征值 <span class="tex-math">&lt;0</span>）（6 分）；</p>
<p>奇、偶序列会收敛到两个向量，这两个向量不是互为反号的（3 分）。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（6 分）解非线性方程 <span class="tex-math">f(x)=0</span> 的 Newton 迭代格式为<span class="blank"></span></p>
<p>若已知方程的根是 3 重根，则格式应该改为<span class="blank"></span>，</p>
<p>才能保证格式具有 2 阶收敛速度。</p>
<p><strong>【解答】</strong> <span class="tex-math">x_{k+1}=x_k-\dfrac{f(x_k)}{f'(x_k)}</span>（3 分）；</p>
<p><span class="tex-math">x_{k+1}=x_k-3\dfrac{f(x_k)}{f'(x_k)}</span>（3 分）。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>（3 分）6 个点的数值积分公式至多可以到<span class="blank"></span>阶代数精度。</p>
<p><strong>【解答】</strong> 11（3 分）。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>（6 分）矩阵 <span class="tex-math">A=\begin{pmatrix}1&amp;-5&amp;2\\-1&amp;3&amp;2\\4&amp;8&amp;-2\end{pmatrix}</span>，则 <span class="tex-math">\|A\|_1=\underline{\hspace{1.5cm}}</span>，<span class="tex-math">\|A\|_\infty=\underline{\hspace{1.5cm}}</span></p>
<p><strong>【解答】</strong> 16（3 分），14（3 分）。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>（6 分）已知 <span class="tex-math">f(1)=0.12,\ f(2)=0.25,\ f(3)=0.20</span>，则用 Simpson 公式得到的函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[1,3]</span> 上的数值积分为<span class="blank"></span>，差商 <span class="tex-math">f[1,2,3]=\underline{\hspace{1.5cm}}</span></p>
<p><strong>【解答】</strong> 0.22<span class="exam-errata">（勘误：计算值应为 <span class="tex-math">0.44</span>）</span>（3 分），<span class="tex-math">-0.09</span>（3 分）。</p>
</dd>
</dl>
</div>

## 二、（10 分）

<div class="exam-body" v-pre>
<p>用 Courant 分解求解线性方程组 <span class="tex-math tex-display">\begin{cases}
x_1+5x_2-2x_3=13\\
3x_1+2x_2-x_3=-12\\
3x_1-4x_2+5x_3=-54
\end{cases}</span> 提示：<span class="tex-math">A=LU</span>，其中 <span class="tex-math">U</span> 为单位上三角阵，<span class="tex-math">L</span> 为下三角阵，称为 <span class="tex-math">A</span> 的 Courant 分解。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{pmatrix}1&amp;5&amp;-2\\3&amp;2&amp;-1\\3&amp;-4&amp;5\end{pmatrix}
=\begin{pmatrix}1&amp;0&amp;0\\3&amp;-13&amp;0\\3&amp;-19&amp;\frac{48}{13}\end{pmatrix}
\begin{pmatrix}1&amp;5&amp;-2\\0&amp;1&amp;\frac{-5}{13}\\0&amp;0&amp;1\end{pmatrix}</span> <span class="tex-math">Ly=b</span>, <span class="tex-math tex-display">y=\begin{pmatrix}13\\[2pt]\frac{51}{13}\\[2pt]\frac{97}{4}\end{pmatrix}</span> <span class="exam-errata">（勘误：<span class="tex-math">y_3</span> 应为 <span class="tex-math">-5</span>）</span> <span class="tex-math">Ux=y</span> <span class="tex-math tex-display">x=\begin{pmatrix}-7\\2\\-5\end{pmatrix}</span></p>
</div>

## 三、（12 分）

<div class="exam-body" v-pre>
<p>按下列数据，用最小二乘法做出 <span class="tex-math">f(x)=a+bx^2</span> 形式的拟合函数。</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">x_i</span></th>
<th style="text-align: center;"><span class="tex-math">-1</span></th>
<th style="text-align: center;">0</th>
<th style="text-align: center;">0.5</th>
<th style="text-align: center;">2</th>
<th style="text-align: center;">2.5</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">y_i</span></td>
<td style="text-align: center;">0.60</td>
<td style="text-align: center;">0.71</td>
<td style="text-align: center;">0.75</td>
<td style="text-align: center;">0.8</td>
<td style="text-align: center;">1.0</td>
</tr>
</tbody>
</table>
</div>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{pmatrix}5.0&amp;11.5\\11.5&amp;56.125\end{pmatrix}\begin{pmatrix}a\\b\end{pmatrix}=\begin{pmatrix}3.86\\10.2375\end{pmatrix}</span> <span class="tex-math tex-display">\begin{pmatrix}a\\b\end{pmatrix}=\begin{pmatrix}0.6666\\0.045813\end{pmatrix}</span></p>
</div>

## 四、（12 分）

<div class="exam-body" v-pre>
<p>确定下面求积分公式中的待定参数 <span class="tex-math">A</span>，使其代数精度尽可能高，写出公式并指出该求积公式所具有的代数精度： <span class="tex-math tex-display">\int_0^h f(x)\,dx\approx\frac{h}{2}\bigl(f(0)+f(h)\bigr)+Ah^2\bigl(f'(0)-f'(h)\bigr)</span></p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\textstyle\int_0^h 1\,dx&amp;=h=\frac{h}{2}(1+1)+Ah^2(0-0)\\
\textstyle\int_0^h x\,dx&amp;=\frac{h^2}{2}=\frac{h}{2}(0+h)+Ah^2(1-1)\\
\textstyle\int_0^h x^2\,dx&amp;=\frac{h^3}{3}=\frac{h}{2}(0+h^2)+Ah^2(0-2h)
\end{align*}</span> 则 <span class="tex-math">A=\dfrac{h}{12}</span>（8 分）</p>
<p>又 <span class="tex-math tex-display">\begin{align*}
\textstyle\int_0^h x^3\,dx&amp;=\frac{h^4}{4}=\frac{h}{2}(0+h^3)+\frac{h}{12}h^2(0-3h^2)\\
\textstyle\int_0^h x^4\,dx&amp;=\frac{h^5}{5}\neq\frac{h}{2}(0+h^4)+\frac{h}{12}h^2(0-4h^3)=\frac{h^5}{6}
\end{align*}</span> 所以代数精度为 3（4 分）。</p>
</div>

## 五、（12 分）

<div class="exam-body" v-pre>
<p>给定线性方程组 <span class="tex-math">Ax=b</span>，其中 <span class="tex-math">A=\begin{pmatrix}3&amp;2\\1&amp;2\end{pmatrix}</span>，<span class="tex-math">b=\begin{pmatrix}3\\-1\end{pmatrix}</span>。若使用迭代公式 <span class="tex-math tex-display">x^{(k+1)}=x^{(k)}+\alpha\bigl(b-Ax^{(k)}\bigr),\quad\alpha\in\mathbb{R}</span> 求解方程。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>写出迭代公式的迭代矩阵；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求出 <span class="tex-math">\alpha</span> 的取值范围，使得迭代收敛，并指出 <span class="tex-math">\alpha</span> 取何值时迭代收敛速度最快。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 1)．迭代矩阵 <span class="tex-math tex-display">I-\alpha A=\begin{pmatrix}1-3\alpha&amp;-2\alpha\\-\alpha&amp;1-2\alpha\end{pmatrix}</span> （6 分）</p>
<p>2)．谱半径 <span class="tex-math tex-display">\det\begin{pmatrix}\lambda-1+3\alpha&amp;2\alpha\\\alpha&amp;\lambda-1+2\alpha\end{pmatrix}=(\lambda-1+4\alpha)(\lambda-1+\alpha)</span> 谱半径为 <span class="tex-math">\min(|4\alpha-1|,|\alpha-1|)</span><span class="exam-errata">（勘误：谱半径应为 <span class="tex-math">\max(|4\alpha-1|,|\alpha-1|)</span>）</span>（2 分）</p>
<p>分析可得 <span class="tex-math">0&lt;\alpha&lt;\frac12</span>（2 分）</p>
<p><span class="tex-math">\alpha=\frac25</span> 收敛最快（2 分）。</p>
</div>

## 六、（12 分）

<div class="exam-body" v-pre>
<p>函数 <span class="tex-math">f(x)</span> 足够光滑，以点 <span class="tex-math">2.0,4.0,6.0,8.0</span> 为节点构造的 Lagrange 插值多项式为 <span class="tex-math">l_1(x)</span>；以 <span class="tex-math">4.0,6.0,8.0,10.0</span> 为插值节点的插值多项式为 <span class="tex-math">l_2(x)</span>，若 <span class="tex-math">l_1(7.0)=0.325</span>，<span class="tex-math">l_2(7.0)=0.315</span>，</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>用事后估计方法，估计 <span class="tex-math">l_1(7.0)</span> 处的误差；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">l(x)</span> 是以 <span class="tex-math">2.0,4.0,6.0,8.0,10.0</span> 为节点的插值多项式，试计算 <span class="tex-math">l(7.0)</span> 的值。给出计算公式，并证明。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 1)． <span class="tex-math tex-display">\frac{f(7.0)-l_1(7.0)}{f(7.0)-l_2(7.0)}\approx\frac{7.0-2.0}{7.0-10.0}</span> <span class="tex-math tex-display">f(7.0)\approx\frac{5l_2(7.0)+3.0l_1(7.0)}{8.0}=0.31875</span> <span class="tex-math tex-display">f(7.0)-l_1(7.0)\approx0.31875-0.325=-0.00625</span></p>
<p>2)．<span class="exam-note">（注：原答案此小题仅有一个等号“<span class="tex-math">=</span>”，无具体内容）</span></p>
</div>

## 七、（12 分）

<div class="exam-body" v-pre>
<p>对常微分方程 <span class="tex-math">\begin{cases}y'=f(x,y)\\y(a)=b\end{cases}</span>，在等距节点下构造如下的线性多步格式 <span class="tex-math tex-display">y_{n+1}+(\alpha-1)y_n-\alpha y_{n-1}=\frac{h}{4}\bigl[(\alpha+3)f_{n+1}+(3\alpha+1)f_{n-1}\bigr]</span> 假定节点间距为 <span class="tex-math">h</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>证明 <span class="tex-math">\alpha\neq-1</span> 时格式是二阶精度的（即格式的局部截断误差为 <span class="tex-math">O(h^3)</span>），当 <span class="tex-math">\alpha=-1</span> 时格式是三阶精度的。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>当 <span class="tex-math">\alpha=-1</span> 时，说明格式是几步几阶显式还是隐式格式。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 1)．<span class="exam-note">（注：原答案此小题空白）</span></p>
<p>2)．2 阶 Runge-Kutta 格式<span class="exam-errata">（勘误：该格式为两步三阶隐式线性多步格式，非 2 阶 Runge-Kutta 格式）</span>（2 分）</p>
</div>
