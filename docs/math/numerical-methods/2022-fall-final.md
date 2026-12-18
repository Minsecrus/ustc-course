---
title: "2022 年秋季学期计算方法期末试卷"
---

# 2022 年秋季学期计算方法期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/numerical-methods/2022-fall-final-answers) / [试题+答案](/math/numerical-methods/2022-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2022-fall-final.pdf) · [⬇️ 下载 PDF（75 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2022-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2022-fall-final/2022-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2022-fall-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2022-fall-final-2.pdf)

</div>

## 1（12 分）填空题

<div class="exam-body" v-pre>
<p>（1） 设矩阵 <span class="tex-math">A=\begin{pmatrix}6&amp;\frac12&amp;-2\\0&amp;4&amp;3\\0&amp;-3&amp;-8\end{pmatrix}</span> 则其范数 <span class="tex-math">\|A\|_1=\underline{\hspace{2cm}}</span>，<span class="tex-math">\|A\|_\infty=\underline{\hspace{2cm}}</span>，谱半径 <span class="tex-math">=\underline{\hspace{2cm}}</span>；若利用 Householder 变换求该矩阵的 QR 分解，则 <span class="tex-math">Q=\underline{\hspace{2cm}}</span>，<span class="tex-math">R=\underline{\hspace{2cm}}</span>。</p>
<p>（2） 将线性规划问题 <span class="tex-math tex-display">\begin{align*}
\min_{x_1,x_2,x_3}\ &amp; z=2x_1+x_2-4x_3\\
\text{subject to: } &amp; -x_1+x_2+x_3=4,\\
&amp; -2x_1+x_2-x_3\le 6,\\
&amp; x_1\le 0,\ x_2\ge 0,\ x_3\text{无约束。}
\end{align*}</span> 化为<strong>标准形式</strong>。</p>
</div>

## 2（13 分）

<div class="exam-body" v-pre>
<p>在线性空间 <span class="tex-math">\mathbf{P}_1[x]=span\{1,x\}</span> 中，求 <span class="tex-math">f(x)=\sin x</span> 在区间 <span class="tex-math">[0,\frac{\pi}{2}]</span> 上的：</p>
<p>（1）一次最佳平方逼近多项式（设权函数为 1）；（2）一次最佳一致逼近多项式。</p>
</div>

## 3（10 分）

<div class="exam-body" v-pre>
<p>给定线性方程组 <span class="tex-math">Ax=b</span>，其中 A 可逆，D 为 A 的对角元构成的对角阵，在 Jacobi 迭代法中引入迭代参数 <span class="tex-math">\omega&gt;0</span>，即： <span class="tex-math tex-display">x_{k+1}=x_k-\omega D^{-1}(Ax_k-b)</span> 称之为 Jacobi 松弛法（简称 JOR 方法），证明：若此时 Jacobi 迭代法收敛且 <span class="tex-math">0&lt;\omega&lt;1</span>，则 JOR 方法收敛。</p>
</div>

## 4（15 分）

<div class="exam-body" v-pre>
<p>（1） 构造一个次数不高于三次的多项式 <span class="tex-math">H(x)\in\mathcal{P}_3[x]</span>，使之满足 <span class="tex-math tex-display">H(x_i)=f(x_i),\ H'(x_i)=f'(x_i),\ i=0,1</span> 其中 <span class="tex-math">a\le x_0\le x_1\le b</span>。</p>
<p>（2） 给定节点 <span class="tex-math">a\le x_0&lt;x_1&lt;\cdots&lt;x_n\le b</span> 上的函数 <span class="tex-math">f(x_i)\ (i=0,1,\cdots,n)</span> 及一阶导数值 <span class="tex-math">f'(x_i)\ (i=0,1,\cdots,n)</span>，设 <span class="tex-math">H(x)\in\mathcal{P}_{2n+1}[x]</span> 为相应的 Hermite 插值多项式，即 <span class="tex-math">H(x)</span> 满足 <span class="tex-math">H(x_i)=f(x_i),\ H'(x_i)=f'(x_i),\ i=0,1,\cdots,n</span> 且 <span class="tex-math">f(x)</span> 充分光滑，</p>
<p>证明：此时插值误差 <span class="tex-math">R(x)=f(x)-H(x)</span> 满足 <span class="tex-math tex-display">R(x)=\frac{f^{(2n+2)}(\xi(x))}{(2n+2)!}[w_{n+1}(x)]^2,</span> 其中 <span class="tex-math">w_{n+1}(x)=\prod_{i=0}^{n}(x-x_i)</span>，<span class="tex-math">\xi(x)\in(x_0,x_n)</span>。（注：<u>不可利用差商与导数的关系式</u>）</p>
</div>

## 5（10 分）

<div class="exam-body" v-pre>
<p>考虑用 <span class="tex-math">x_{k+1}=\varphi(x_k)</span> 求非线性函数 f(x) 的单重根 s。其中 <span class="tex-math">\varphi(x)=x-a(x)f(x)+b(x)f^2(x)</span>。试确定一组 <span class="tex-math">a(x)</span> 和 <span class="tex-math">b(x)</span> 使得该迭代公式在根 s 附近至少是三阶收敛的。</p>
</div>

## 6（15 分）

<div class="exam-body" v-pre>
<p>（1） 用 LU 分解求解线性方程组 <span class="tex-math">\left\{\begin{aligned}
x_1+x_2+3x_3&amp;=-1\\
2x_1+4x_2+6x_3&amp;=0\\
3x_1+5x_2-2x_3&amp;=10
\end{aligned}\right.</span>，其中 L 是单位下三角矩阵，U 是上三角矩阵。</p>
<p>（2） 设 <span class="tex-math">A=(a_{ij})\in R^{n\times n}</span> 是<u>严格对角占优矩阵</u>，即 <span class="tex-math">A</span> 满足 <span class="tex-math tex-display">|a_{kk}|&gt;\sum_{j=1,j\ne k}^{n}|a_{jk}|,\quad k=1,2,\cdots,n,</span> 证明：对 <span class="tex-math">Ax=b</span> 用 Gauss 顺序消元法得到的上三角阵方程组与用 Gauss 列主元消元法得到的上三角阵方程组是完全相同的。</p>
</div>

## 7（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 充分可微，设有数值积分公式 <span class="tex-math tex-display">\int_{-2}^{2}\omega(x)f(x)dx=Af(x_0)+Bf(x_1)</span> 其中 <span class="tex-math">\omega(x)=(4-x^2)^{-0.5}</span>。</p>
<p>（1）试确定常数 <span class="tex-math">A,B,x_0,x_1</span> 使其达到<u>最高阶</u>的代数精度；给出此时的代数精度。</p>
<p>（2）试求第一问中数值积分公式的截断误差。</p>
</div>

## 8（10 分）

<div class="exam-body" v-pre>
<p>设二元函数 <span class="tex-math">f(x,y)</span> 在 <span class="tex-math">a\le x\le b,\ -\infty&lt;y&lt;\infty</span> 上连续，且对 <span class="tex-math">y</span> 满足 Lipschitz 条件，即 <span class="tex-math">|f(x,y_1)-f(x,y_2)|\le L|y_1-y_2|</span>，设常微分方程初值问题 <span class="tex-math tex-display">\begin{cases}
\frac{dy}{dx}=f(x,y),\\[0.5ex]
y(a)=y_0.
\end{cases}
\qquad a\le x\le b</span> 的精确解为 <span class="tex-math">y(x)\in C^2[a,b]</span>，且满足 <span class="tex-math">|y''(x)|\le M,\ \forall x\in[a,b]</span>（这里的 <span class="tex-math">M&gt;0</span> 为常数）。对区间 <span class="tex-math">[a,b]</span> 作等距划分，记步长为 <span class="tex-math">h=\frac{b-a}{n}</span>，<span class="tex-math">x_i=a+ih</span>，<span class="tex-math">i=0,1,\cdots,n</span>，<span class="tex-math">n\ge 2</span> 为正整数。考虑用向前 Euler 公式解此初值问题，记 <span class="tex-math">y_i</span> 为 <span class="tex-math">x_i\ (i=1,\cdots,n)</span> 处的数值解。</p>
<p>（1）写出向前 Euler 公式；</p>
<p>（2）若不考虑计算机舍入误差，试证明： <span class="tex-math tex-display">|y(x_n)-y_n|\le\frac{hM}{2L}\bigl(e^{L(b-a)}-1\bigr).</span></p>
</div>
