---
title: "2012 年春季学期计算方法（B）期末试卷（第一套）参考解答"
---

# 2012 年春季学期计算方法（B）期末试卷（第一套）参考解答

<div class="exam-links">

阅读：[试题](/math/numerical-methods/2012-spring-final-1) / **答案** / [试题+答案](/math/numerical-methods/2012-spring-final-1-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2012-spring-final-1-answers.pdf) · [⬇️ 下载 PDF（62 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2012-spring-final-1-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2012-spring-final-1/2012-spring-final-1.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-1-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-1-2.jpg) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-1-3.jpg) · [🗂️ 原始文件 4](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-1-4.jpg) · [🗂️ 原始文件 5](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-1-5.jpg) · [🗂️ 原始文件 6](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-1-6.jpg)

</div>

<div class="exam-body" v-pre>
<p>说明：计算结果保留 4 位小数。</p>
</div>

## 一、填空

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（说明：本卷解答转录自原卷照片上考生的手写作答，并非官方答案；部分题目未作答或未写完，按原样转录。）</p>
<p>近似值为 <span class="tex-math">0.7153</span>；相对误差为 <span class="tex-math">6.73497\times10^{-5}</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\|A\|_1=8</span>（空内原字有涂改，上方另写 <span class="tex-math">8</span>），<span class="tex-math">\|A\|_\infty=8</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">2n-1</span>；Gauss-Legendre 积分.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>Newton 迭代法格式（分子处有涂改后重写）： <span class="tex-math tex-display">x_{n+1}=x_n-\frac{x_n^3+x_n-1}{3x_n^2+1};</span> 弦截法格式： <span class="tex-math tex-display">x_{n+1}=x_n-\frac{x_n^3+x_n-1}{x_n^3+x_n-x_{n-1}^3-x_{n-1}}\cdot(x_n-x_{n-1}).</span></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>原卷仅在 <span class="tex-math">U</span> 的第 1 行第 1 列填写了 <span class="tex-math">-2</span>，其余各空未填。</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p><span class="tex-math">a_{ii}^{(k)}\neq 0</span>；<span class="tex-math">O(n^3)</span>.</p>
</dd>
<dt><span>(7)</span></dt>
<dd>
</dd>
</dl>
</div>

## 二、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>二、</span></dt>
<dd>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>原卷仅写出如下式子，未写完： <span class="tex-math tex-display">\begin{pmatrix}1 &amp; 1\\ 1 &amp; 2\\ 1 &amp; 3\\ 1 &amp; 4\end{pmatrix}
\begin{pmatrix}a\\ b\end{pmatrix}
=\left(\begin{array}{c}2.96\\ \phantom{0}\\ \phantom{0}\\ \phantom{0}\end{array}\right.</span> （系数矩阵第 1 行第 2 列原写 <span class="tex-math">4</span>，划去后改为 <span class="tex-math">1</span>；右端只写了左括号和 <span class="tex-math">2.96</span>。）</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>奇偶分别收敛于相反的向量。</p>
<p>按模最大的特征值只有一个，为负实数。</p>
<p>特征向量 <span class="tex-math tex-display">(4.0,\ -1.200,\ 0.8000)</span> <span class="tex-math tex-display">\lambda_1=4.0</span> <span class="tex-math tex-display">\lambda_1\approx\|x^{(k)}\|_\infty</span></p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（原卷只写了 Jacobi 迭代部分，且未写完；Gauss-Seidel 迭代未作答。） <span class="tex-math tex-display">\begin{aligned}
x_1+2x_2-2x_3&amp;=1\\
x_1+x_2+x_3&amp;=2\\
2x_1+x_2+x_3&amp;=3\quad\text{（原文如此）}
\end{aligned}</span> Jacobi： <span class="tex-math tex-display">\begin{aligned}
x_1^{(k+1)}&amp;=-2x_2^{(k)}+2x_3^{(k)}+1\\
x_2^{(k+1)}&amp;=-x_1^{(k)}-x_3^{(k)}+2\\
x_3^{(k+1)}&amp;=-2x_1^{(k)}-x_2^{(k)}+3
\end{aligned}</span> <span class="tex-math">R=I-D^{-1}A</span>， <span class="tex-math tex-display">R=\begin{pmatrix}0 &amp; -2 &amp; 2\\ -1 &amp; 0 &amp; -1\\ -2 &amp; -2 &amp; 0\end{pmatrix},\qquad S=-\ \text{（未写完）}</span> <span class="tex-math tex-display">\begin{aligned}
\begin{vmatrix}\lambda &amp; 2 &amp; -2\\ 1 &amp; \lambda &amp; 1\\ 2 &amp; 2 &amp; \lambda\end{vmatrix}
&amp;=\lambda\begin{vmatrix}\lambda &amp; 1\\ 2 &amp; \lambda\end{vmatrix}
-2\begin{vmatrix}1 &amp; 1\\ 2 &amp; \lambda\end{vmatrix}
-2\begin{vmatrix}1 &amp; \lambda\\ 2 &amp; 2\end{vmatrix}\\
&amp;=\lambda^3-2\lambda-2\lambda+\cancel{4}-\cancel{4}+4\lambda\\
&amp;=\lambda^3,\qquad \lambda=0,\quad \rho\ \text{（未写完）}
\end{aligned}</span></p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（原卷作答未完成，按原样转录。） <span class="tex-math tex-display">y_{n+1}=y_{n-p}+\int_{x_{n-p}}^{x_{n+1}}f(x,y)\,\mathrm{d}x</span> 积分节点 <span class="tex-math">\{x_n,\ x_{n-1},\ x_{n-2}\}</span>， <span class="tex-math tex-display">\int_{x_{n-1}}^{x_{n+1}}f(x,y)\,\mathrm{d}x</span> <span class="tex-math tex-display">l_0(x)=\frac{(x-x_{n-1})(x-x_{n-2})}{(x_n-x_{n-1})(x_n-x_{n-2})}=\frac{(x-x_{n-1})(x-x_{n-2})}{2h^2}</span> （旁注：Simpson 公式；另写 <span class="tex-math">y_{n+1}=y_{n-1}+</span>，有涂改，未写完。） <span class="tex-math tex-display">\begin{aligned}
\int_{x_{n-1}}^{x_{n+1}}l_0(x)\,\mathrm{d}x
&amp;=\int_{x_{n-1}}^{x_{n+1}}\frac{(x-x_{n-1})(x-x_{n-2})}{2h^2}\,\mathrm{d}x
\qquad\left(\frac{x-x_{n-1}}{4h^2}\,\mathrm{d}(x-x_{n-2})^2\right)\\
&amp;=\left.\frac{(x-x_{n-1})(x-x_{n-2})^2}{4h^2}\right|_{x_{n-1}}^{x_{n+1}}
-\int_{x_{n-1}}^{x_{n+1}}\frac{(x-x_{n-2})^2}{4h^2}\,\mathrm{d}x\\
&amp;=\left(\frac{2h\cdot(3h)^2}{4h^2}-0\right)-\frac{1}{12h^2}\left[(3h)^3-h^3\right]\\
&amp;=\frac{9}{2}h-\frac{13}{6}h\\
&amp;=\frac{14}{6}\qquad\boxed{\frac{7}{3}h}\ \text{（原卷圈出）}
\end{aligned}</span> （页边草算：<span class="tex-math">26</span>，<span class="tex-math">\frac{26}{12}</span>，<span class="tex-math">\frac{13}{6}</span>，<span class="tex-math">27-13</span>；下方另写 <span class="tex-math">-\frac{2}{3}h</span>。）</p>
<p><span class="tex-math tex-display">T_n(x)=f'\ \text{（未写完）}</span></p>
</dd>
</dl>
</div>
