---
title: "2016 年秋季学期计算方法（B）期末试卷（A 卷）参考解答"
---

# 2016 年秋季学期计算方法（B）期末试卷（A 卷）参考解答

<div class="exam-links">

[试题](/math/numerical-methods/2016-fall-final-a) / **答案** / [试题+答案](/math/numerical-methods/2016-fall-final-a-with-answers) · [下载 PDF（57 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2016-fall-final-a-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2016-fall-final-a/2016-fall-final-a.tex)

</div>

<div class="exam-body" v-pre>
<p>注：计算结果保留 4 位小数。</p>
</div>

## 一、（30 分）填空

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>序列会收敛到一个向量（当特征值 <span class="tex-math">&gt;0</span>），或奇、偶序列收敛到互为反号的两个向量（特征值 <span class="tex-math">&lt;0</span>）（6 分）；</p>
<p>奇、偶序列会收敛到两个向量，这两个向量不是互为反号的（3 分）。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">x_{k+1}=x_k-\dfrac{f(x_k)}{f'(x_k)}</span>（3 分）；</p>
<p><span class="tex-math">x_{k+1}=x_k-3\dfrac{f(x_k)}{f'(x_k)}</span>（3 分）。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>11（3 分）。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>16（3 分），14（3 分）。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>0.22<span class="exam-errata">（勘误：计算值应为 <span class="tex-math">0.44</span>）</span>（3 分），<span class="tex-math">-0.09</span>（3 分）。</p>
</dd>
</dl>
</div>

## 二、（10 分）

<div class="exam-body" v-pre>
<p><span class="tex-math tex-display">\begin{pmatrix}1&amp;5&amp;-2\\3&amp;2&amp;-1\\3&amp;-4&amp;5\end{pmatrix}
=\begin{pmatrix}1&amp;0&amp;0\\3&amp;-13&amp;0\\3&amp;-19&amp;\frac{48}{13}\end{pmatrix}
\begin{pmatrix}1&amp;5&amp;-2\\0&amp;1&amp;\frac{-5}{13}\\0&amp;0&amp;1\end{pmatrix}</span> <span class="tex-math">Ly=b</span>, <span class="tex-math tex-display">y=\begin{pmatrix}13\\[2pt]\frac{51}{13}\\[2pt]\frac{97}{4}\end{pmatrix}</span> <span class="exam-errata">（勘误：<span class="tex-math">y_3</span> 应为 <span class="tex-math">-5</span>）</span> <span class="tex-math">Ux=y</span> <span class="tex-math tex-display">x=\begin{pmatrix}-7\\2\\-5\end{pmatrix}</span></p>
</div>

## 三、（12 分）

<div class="exam-body" v-pre>
<p><span class="tex-math tex-display">\begin{pmatrix}5.0&amp;11.5\\11.5&amp;56.125\end{pmatrix}\begin{pmatrix}a\\b\end{pmatrix}=\begin{pmatrix}3.86\\10.2375\end{pmatrix}</span> <span class="tex-math tex-display">\begin{pmatrix}a\\b\end{pmatrix}=\begin{pmatrix}0.6666\\0.045813\end{pmatrix}</span></p>
</div>

## 四、（12 分）

<div class="exam-body" v-pre>
<p><span class="tex-math tex-display">\begin{align*}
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
<p>1)．迭代矩阵 <span class="tex-math tex-display">I-\alpha A=\begin{pmatrix}1-3\alpha&amp;-2\alpha\\-\alpha&amp;1-2\alpha\end{pmatrix}</span> （6 分）</p>
<p>2)．谱半径 <span class="tex-math tex-display">\det\begin{pmatrix}\lambda-1+3\alpha&amp;2\alpha\\\alpha&amp;\lambda-1+2\alpha\end{pmatrix}=(\lambda-1+4\alpha)(\lambda-1+\alpha)</span> 谱半径为 <span class="tex-math">\min(|4\alpha-1|,|\alpha-1|)</span><span class="exam-errata">（勘误：谱半径应为 <span class="tex-math">\max(|4\alpha-1|,|\alpha-1|)</span>）</span>（2 分）</p>
<p>分析可得 <span class="tex-math">0&lt;\alpha&lt;\frac12</span>（2 分）</p>
<p><span class="tex-math">\alpha=\frac25</span> 收敛最快（2 分）。</p>
</div>

## 六、（12 分）

<div class="exam-body" v-pre>
<p>1)． <span class="tex-math tex-display">\frac{f(7.0)-l_1(7.0)}{f(7.0)-l_2(7.0)}\approx\frac{7.0-2.0}{7.0-10.0}</span> <span class="tex-math tex-display">f(7.0)\approx\frac{5l_2(7.0)+3.0l_1(7.0)}{8.0}=0.31875</span> <span class="tex-math tex-display">f(7.0)-l_1(7.0)\approx0.31875-0.325=-0.00625</span></p>
<p>2)．<span class="exam-note">（注：原答案此小题仅有一个等号“<span class="tex-math">=</span>”，无具体内容）</span></p>
</div>

## 七、（12 分）

<div class="exam-body" v-pre>
<p>1)．<span class="exam-note">（注：原答案此小题空白）</span></p>
<p>2)．2 阶 Runge-Kutta 格式<span class="exam-errata">（勘误：该格式为两步三阶隐式线性多步格式，非 2 阶 Runge-Kutta 格式）</span>（2 分）</p>
</div>
