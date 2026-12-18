---
title: "2014 年秋季学期计算方法（B）期末试卷参考解答"
---

# 2014 年秋季学期计算方法（B）期末试卷参考解答

<div class="exam-links">

阅读：[试题](/math/numerical-methods/2014-fall-final) / **答案** / [试题+答案](/math/numerical-methods/2014-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2014-fall-final-answers.pdf) · [⬇️ 下载 PDF（53 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2014-fall-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2014-fall-final/2014-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2014-fall-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2014-fall-final-2.jpg) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2014-fall-final-3.jpg) · [🗂️ 原始文件 4](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2014-fall-final-4.jpg) · [🗂️ 原始文件 5](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2014-fall-final-5.jpg) · [🗂️ 原始文件 6](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2014-fall-final-6.jpg) · [🗂️ 原始文件 7](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2014-fall-final-7.jpg)

</div>

<div class="exam-body" v-pre>
<p>说明：计算结果保留 4 位小数。</p>
</div>

## 一、填空题（本题有 6 小题，每小题 6 分，共 36 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（原卷手写）绝对误差限为 <span class="tex-math">4.47\times10^{-3}</span>；有 <span class="tex-math">4</span> 位有效数字。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（原卷手写）<span class="tex-math">\|A\|_2=\sqrt{6+4\sqrt{2}}</span>（上方另写 <span class="tex-math">2+\sqrt{2}</span>）；<span class="tex-math">\rho(A)=1+\sqrt{3}</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>（原卷手写）<span class="tex-math">f[0,1]=7</span>；<span class="tex-math">f[2^0,2^1,\cdots,2^8]=8</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>（原卷手写）<span class="tex-math">a=3</span>，<span class="tex-math">b=3</span>，<span class="tex-math">c=1</span>。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
</dd>
<dt><span>(6)</span></dt>
<dd>
</dd>
</dl>
</div>

## 二、（本题 10 分）

<div class="exam-body" v-pre>
<p>（原卷手写，照录） <span class="tex-math tex-display">\begin{pmatrix}1 &amp; &amp; \\ -3 &amp; -2 &amp; \\ 0 &amp; 1 &amp; 4\end{pmatrix}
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
<p>（原卷手写，中间求和过程未写完）</p>
<p>复化梯形： <span class="tex-math tex-display">I_n(f)=\frac{h}{2}\Big[f(a)+2\sum_{i=1}^{n-1}f(x_i)+f(b)\Big]
=\frac{0.125}{2}\big[1+2(\cdots\big]=3.2111.</span> 复化 Simpson： <span class="tex-math tex-display">I_n(f)=\frac{0.125}{3}\big[f(a)+\cdots 2(\cdots\big]=3.1946.</span></p>
</div>

## 四、（本题 10 分）

<div class="exam-body" v-pre>
<p>（原卷手写）矛盾方程组 <span class="tex-math tex-display">\begin{pmatrix}1 &amp; 9\\ 1 &amp; 16\\ 1 &amp; 25\\ 1 &amp; 36\\ 1 &amp; 49\end{pmatrix}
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
<p>（原卷手写）迭代格式： <span class="tex-math tex-display">x_{n+1}=x_n-\frac{f(x_n)}{f'(x_n)},\qquad
x_{n+1}=x_n-\frac{x_n^3-x_n^2-1}{3x_n^2-2x_n}.</span> <span class="tex-math">x_1=1.466667</span>，<span class="tex-math">x_2=1.46557</span>，<span class="tex-math">x_3=1.4655</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（原卷手写）<span class="tex-math">\varphi(x)=1+\dfrac{1}{x^2}</span>，<span class="tex-math">\varphi'(x)=-\dfrac{2}{x^3}</span>，<span class="tex-math">\varphi(1.5)=0.5925</span>（原文如此）， 在 <span class="tex-math">[1.4,2]</span> 内 <span class="tex-math">|\varphi(x)|&lt;0.73</span>（原文如此）。</p>
</dd>
</dl>
</div>

## 六、（本题 12 分）

<div class="exam-body" v-pre>
<p>用迭代法解线性方程组 <span class="tex-math">\begin{pmatrix}1 &amp; 1\\ a &amp; 1\end{pmatrix}\begin{pmatrix}x_1\\ x_2\end{pmatrix}=\begin{pmatrix}b_1\\ b_2\end{pmatrix}</span>，其中实数 <span class="tex-math">a\neq 1</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（原卷手写，仅写出 Jacobi 迭代） <span class="tex-math tex-display">X^{(k+1)}=RX^{(k)}+g,\qquad
R=-\begin{pmatrix}0 &amp; 1\\ a &amp; 0\end{pmatrix},\qquad
g=\begin{pmatrix}b_1\\ b_2\end{pmatrix}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（原卷手写） <span class="tex-math tex-display">-\begin{pmatrix}0 &amp; 1\\ 0 &amp; -a\end{pmatrix},\qquad \rho(A)=|a|,</span> <span class="tex-math">|a|&lt;1</span> 时收敛。</p>
</dd>
</dl>
</div>

## 七、（本题 10 分）

<div class="exam-body" v-pre>
<p>（原卷手写，未完成） <span class="tex-math tex-display">\boxed{y=ax+\frac{b}{2}x^2+\frac{c}{3}x^3}
\qquad
y_{n+1}=y_n+\int_{x_n}^{x_{n+1}}f(x)\,\mathrm{d}x,</span> <span class="tex-math tex-display">\begin{align*}
y_{n+1}&amp;=y(x_n+h)=a(x_n+h)+\frac{b}{2}(x_n+h)^2+\frac{c}{3}(x_n+h)^3\\
&amp;=\underbrace{ax_n+\frac{b}{2}x_n^2+\frac{c}{3}x_n^3}_{=y_n}+ah+\frac{b}{2}(2x_nh+h^2)+\frac{c}{3}(3x_n^2h+3x_nh^2+h^3),\\
y_{n+1}-y_n&amp;=\Big(ah+\frac{b}{2}h^2+\frac{c}{3}h^3\Big)+bhx_n+cx_nh(x_n+h)\\
&amp;=h\Big[a+\frac{bh}{2}+\frac{ch^2}{3}+bx_n+cx_n(x_n+h)\Big].
\end{align*}</span></p>
</div>
