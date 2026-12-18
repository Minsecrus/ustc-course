---
title: "第 10 届全国大学生数学竞赛初赛（数学类）试卷及参考解答"
---

# 第 10 届全国大学生数学竞赛初赛（数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-10-prelim-math) / [答案](/math/cmc/cmc-10-prelim-math-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-10-prelim-math-with-answers.pdf) · [⬇️ 下载 PDF（80 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-10-prelim-math-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-10-prelim-math/cmc-10-prelim-math.tex) · [🗂️ 原合集（第 10 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 123-125 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、（本题 15 分）

<div class="exam-body" v-pre>
<p>在空间直角坐标系中，设马鞍面 <span class="tex-math">S</span> 的方程为 <span class="tex-math">x^2-y^2=2z</span>. 设 <span class="tex-math">\sigma</span> 为平面 <span class="tex-math">z=\alpha x+\beta y+\gamma</span>，其中 <span class="tex-math">\alpha,\beta,\gamma</span> 为给定常数. 求马鞍面 <span class="tex-math">S</span> 上点 <span class="tex-math">P</span> 的坐标，使得过 <span class="tex-math">P</span> 且落在马鞍面 <span class="tex-math">S</span> 上的直线均平行于平面 <span class="tex-math">\sigma</span>.</p>
<p><strong>【解答】</strong> 设所求 <span class="tex-math">P</span> 点坐标为 <span class="tex-math">P=(a,b,c)</span>，满足 <span class="tex-math">a^2-b^2=2c</span>，则过点 <span class="tex-math">P</span> 的直线可以表示为 <span class="tex-math tex-display">\ell=\ell(t)=(a,b,c)+t(u,v,w),\ u^2+v^2+w^2\neq0,\ t\in\mathbb{R}</span> 直线 <span class="tex-math">l(t)</span> 落在马鞍面 <span class="tex-math">S</span> 上，得到 <span class="tex-math tex-display">\begin{gather*}
\left(u^2-v^2\right)t^2+2(au-bv-w)t=0,\ t\in\mathbb{R}\\
au-bv=w,\ u^2-v^2=0
\end{gather*}</span> 于是有 <span class="tex-math">v=\varepsilon u</span>，<span class="tex-math">w=(a-\varepsilon b)u</span>，<span class="tex-math">\varepsilon=\pm1</span>. 于是，过点 <span class="tex-math">P</span> 恰有两条直线落在马鞍面 <span class="tex-math">S</span> 上，为 <span class="tex-math tex-display">\begin{gather*}
\ell_1=\ell_1(t)=(a,b,c)+tu(1,1,a-b)\\
\ell_2=\ell_2(t)=(a,b,c)+tu(1,-1,a+b)
\end{gather*}</span> 这两条直线的方向向量 <span class="tex-math">(1,1,a-b)</span>，<span class="tex-math">(1,-1,a+b)</span> 均平行于平面 <span class="tex-math">\sigma</span>，而平面 <span class="tex-math">\sigma</span> 的法向量为 <span class="tex-math">(\alpha,\beta,-1)</span>. 于是得到 <span class="tex-math">\alpha+\beta=a-b</span>，<span class="tex-math">\alpha-\beta=a+b</span>，由此得 <span class="tex-math tex-display">a=\alpha,\ b=-\beta,\ c=\frac{1}{2}\left(\alpha^2-\beta^2\right)</span> 所以所求 <span class="tex-math">P</span> 点的坐标为 <span class="tex-math">P=\left(\alpha,-\beta,\dfrac{1}{2}\left(\alpha^2-\beta^2\right)\right)</span>.</p>
</div>

## 二、（本题 15 分）

<div class="exam-body" v-pre>
<p><span class="tex-math">A=\left(a_{ij}\right)_{n\times n}</span> 为 <span class="tex-math">n</span> 阶实方阵，满足</p>
<p>1) <span class="tex-math">a_{11}=a_{22}=\cdots=a_{nn}=a&gt;0</span>；</p>
<p>2) 对每个 <span class="tex-math">i\ (i=1,2,\cdots,n)</span>，有 <span class="tex-math">\displaystyle\sum_{j=1}^{n}|a_{ij}|+\sum_{j=1}^{n}|a_{ji}|&lt;4a</span>.</p>
<p>求 <span class="tex-math">f\left(x_1,\cdots,x_n\right)=\left(x_1,\cdots,x_n\right)A\begin{pmatrix}x_1\\ \vdots\\ x_n\end{pmatrix}</span> 的规范形.</p>
<p><strong>【解答】</strong> <span class="tex-math">f=\left(x_1,\ldots,x_n\right)\dfrac{A+A^{T}}{2}\begin{pmatrix}x_1\\ \vdots\\ x_n\end{pmatrix}</span>. 令 <span class="tex-math">B=\left(b_{ij}\right)=\dfrac{A+A^{T}}{2}</span>，则 <span class="tex-math">B</span> 为实对称矩阵且 <span class="tex-math tex-display">b_{11}=b_{22}=\cdots=b_{nn}=a,\ \sum_{j=1}^{n}\left|b_{ij}\right|=\sum_{j=1}^{n}\left|\frac{a_{ij}}{2}+\frac{a_{ji}}{2}\right|&lt;2a</span> 结果 <span class="tex-math">b_{ii}&gt;\displaystyle\sum_{j\neq i}\left|b_{ij}\right|</span>.</p>
<p>若 <span class="tex-math">\lambda</span> 为 <span class="tex-math">B</span> 的特征值，<span class="tex-math">\alpha=\begin{pmatrix}x_1\\ \vdots\\ x_n\end{pmatrix}</span> 为关于 <span class="tex-math">\lambda</span> 的非零特征向量，记 <span class="tex-math tex-display">\left|x_i\right|=\max_{1\leq j\leq n}\left|x_j\right|&gt;0</span> 由于 <span class="tex-math">B\alpha=\lambda\alpha</span>，<span class="tex-math">\lambda=\dfrac{\sum\limits_{j=i}^{n}b_{ij}x_j}{x_i}\geq a-\displaystyle\sum_{j\neq i}\left|b_{ij}\right|&gt;0</span>（求和下限原文如此）. 所以 <span class="tex-math">B</span> 为正定矩阵，<span class="tex-math">f</span> 的规范形为 <span class="tex-math">y_1^2+\cdots+y_n^2</span>.</p>
</div>

## 三、（本题 20 分）

<div class="exam-body" v-pre>
<p>元素皆为整数的矩阵称为整矩阵. 设 <span class="tex-math">n</span> 阶方阵 <span class="tex-math">A,B</span> 皆为整矩阵.</p>
<p>1) 证明以下两条等价：i) <span class="tex-math">A</span> 可逆且 <span class="tex-math">A^{-1}</span> 仍为整矩阵；ii) <span class="tex-math">A</span> 的行列式的绝对值为 1；</p>
<p>2) 若又知 <span class="tex-math">A,A-2B,A-4B,\cdots,A-2nB,A-2(n+1)B,A-2(n+n)B</span> 皆可逆，且它们的逆矩阵皆为整矩阵. 证明：<span class="tex-math">A+B</span> 可逆.</p>
<p><strong>【解答】</strong> 1) i) <span class="tex-math">\Rightarrow</span> ii). 由 <span class="tex-math">AA^{-1}=I</span> 知 <span class="tex-math">|A|\cdot\left|A^{-1}\right|=1</span>. 注意到 <span class="tex-math">|A|</span>，<span class="tex-math">\left|A^{-1}\right|</span> 均为整数. 所以 <span class="tex-math">A</span> 的行列式的绝对值为 1.</p>
<p>ii) <span class="tex-math">\Rightarrow</span> i)：由 <span class="tex-math">AA^{*}=|A|I</span> 可知 <span class="tex-math">A^{-1}=A^{*}/|A|</span> 即可知 i) 成立.</p>
<p>2) 考虑多项式 <span class="tex-math">p(x)=|A-xB|^2</span>，则由已知条件得 <span class="tex-math">p(0),p(2),p(4),\ldots,p(4n)</span> 的值皆为 1. 结果多项式 <span class="tex-math">q(x)=p(x)-1</span> 有超过 <span class="tex-math">2n</span> 个零点，从而得出 <span class="tex-math">q(x)\equiv0</span>，即 <span class="tex-math">p(x)\equiv1</span>. 特别地，<span class="tex-math">p(-1)=|A+B|^2=1</span>，所以 <span class="tex-math">A+B</span> 可逆.</p>
</div>

## 四、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 上连续可微，在 <span class="tex-math">x=0</span> 处有任意阶导数， <span class="tex-math tex-display">f^{(n)}(0)=0\ (\forall n\geq0),</span> 且存在常数 <span class="tex-math">C&gt;0</span> 使得 <span class="tex-math tex-display">\left|xf'(x)\right|\leq C|f(x)|,\ \forall x\in[0,1].</span> 证明：(1) <span class="tex-math">\displaystyle\lim_{x\to0^+}\frac{f(x)}{x^n}=0\ (\forall n\geq0)</span>；(2) 在 <span class="tex-math">[0,1]</span> 上成立 <span class="tex-math">f(x)\equiv0</span>.</p>
<p><strong>【解答】</strong> (1) 由假设，对任何 <span class="tex-math">m\geq0</span>，<span class="tex-math">f(x)</span> 的零点附近有 <span class="tex-math">m+1</span> 阶导数，从而 <span class="tex-math">f^{(m)}(x)</span> 在 <span class="tex-math">x=0</span> 连续，因此，<span class="tex-math">\displaystyle\lim_{x\to0^+}\frac{f(x)}{x^0}=f(0)=0</span>.</p>
<p>对于 <span class="tex-math">n\geq1</span>，利用洛必达法则， <span class="tex-math tex-display">\lim_{x\to0^+}\frac{f(x)}{x^n}=\lim_{x\to0^+}\frac{f'(x)}{nx^{n-1}}=\ldots=\lim_{x\to0^+}\frac{f^{(n)}(x)}{n!}=0</span> (2) <span class="tex-math">xf(x)f'(x)\leq x|f(x)|\left|f'(x)\right|\leq C|f(x)|^2,\ \forall x\in[0,1]</span>，从而 <span class="tex-math tex-display">\left(\frac{f^2(x)}{x^{2C}}\right)'=\frac{2\left(xf(x)f'(x)-Cf^2(x)\right)}{x^{2C+1}}\leq0,\quad\forall x\in(0,1]</span> 因此 <span class="tex-math">\dfrac{f^2(x)}{x^{2C}}</span> 在 <span class="tex-math">(0,1]</span> 上单调减少，从而 <span class="tex-math">\dfrac{f^2(x)}{x^{2C}}\leq\left(\dfrac{f(t)}{t^{C}}\right)^2</span>，<span class="tex-math">\forall 0&lt;t&lt;x\leq1</span>. 所以 <span class="tex-math tex-display">\frac{f^2(x)}{x^{2C}}\leq\lim_{t\to0^+}\left(\frac{f(t)}{t^{C}}\right)^2=0,\quad\forall x\in(0,1]</span> 因此 <span class="tex-math">f(x)\equiv0</span>.</p>
</div>

## 五、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\left\{a_n\right\},\left\{b_n\right\}</span> 是两个数列，<span class="tex-math">a_n&gt;0\ (n\geq0)</span>，<span class="tex-math">\displaystyle\sum_{n=1}^{\infty}b_n</span> 绝对收敛，且 <span class="tex-math tex-display">\frac{a_n}{a_{n+1}}\leq1+\frac{1}{n}+\frac{1}{n\ln n}+b_n,\ n\geq2.</span> 求证：(1) <span class="tex-math">\dfrac{a_n}{a_{n+1}}&lt;\dfrac{n+1}{n}\cdot\dfrac{\ln(n+1)}{\ln n}+b_n\ (n\geq2)</span>；(2) <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}a_n</span> 发散.</p>
<p><strong>【解答】</strong> (1) 因为 <span class="tex-math">\ln\left(1+\dfrac{1}{n}\right)&gt;\dfrac{1}{n+1}\ (n\geq2)</span>，所以根据条件，有 <span class="tex-math tex-display">\begin{align*}
\frac{a_n}{a_{n+1}}&amp;\leq1+\frac{1}{n}+\frac{n+1}{n\ln n}\,\frac{1}{n+1}+b_n\\
&amp;&lt;1+\frac{1}{n}+\frac{n+1}{n\ln n}\ln\left(1+\frac{1}{n}\right)+b_n=\frac{n+1}{n}\,\frac{\ln(n+1)}{\ln n}+b_n
\end{align*}</span> (2)【思路一】令 <span class="tex-math">c_n=(n\ln n)a_n</span>，<span class="tex-math">d_n=\dfrac{n\ln n}{(n+1)\ln(n+1)}\left|b_n\right|</span>，则有 <span class="tex-math">\dfrac{c_n}{c_{n+1}}&lt;1+d_n</span>. 取对数得 <span class="tex-math tex-display">\ln c_n-\ln c_{n+1}&lt;\ln\left(1+d_n\right)\leq d_n</span> 于是 <span class="tex-math">\ln c_2-\ln c_n&lt;\displaystyle\sum_{k=2}^{n-1}d_k</span>，<span class="tex-math">(n\geq3)</span>. 由于 <span class="tex-math">0\leq d_n&lt;\left|b_n\right|</span>，从 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}b_n</span> 绝对收敛，可知 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}d_n</span> 收敛，所以，由上式可知存在常数 <span class="tex-math">c</span>，使得 <span class="tex-math tex-display">c\leq\ln c_n,\ n\geq3\text{，即 }a_n\geq\frac{e}{n\ln n},\ n\geq3\ \text{（原文如此）}</span> 所以 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}a_n</span> 发散.</p>
<p>(2)【思路二】由条件可得 <span class="tex-math tex-display">\ln\frac{a_n}{a_{n+1}}\leq\ln\left(1+\frac{1}{n}+\frac{1}{n\ln n}+\left|b_n\right|\right)\leq\frac{1}{n}+\frac{1}{n\ln n}+\left|b_n\right|</span> 从 3 到 <span class="tex-math">n</span> 求和，然后利用积分的性质可知存在常数 <span class="tex-math">C&gt;0</span>，使得 <span class="tex-math tex-display">\ln\frac{a_3}{a_{n+1}}\leq\sum_{k=3}^{n}\left(\frac{1}{k}+\frac{1}{k\ln k}+\left|b_k\right|\right)\leq C+\ln n+\ln\ln n</span> 于是 <span class="tex-math">a_{n+1}\geq\dfrac{a_3e^{C}}{n\ln n}</span>. 所以 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}a_n</span> 发散.</p>
</div>

## 六、（本题 20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f:\mathbb{R}\to(0,+\infty)</span> 是一可微函数，且对所有 <span class="tex-math">x,y\in\mathbb{R}</span>，有 <span class="tex-math tex-display">\left|f'(x)-f'(y)\right|\leq|x-y|^{\alpha},\ \text{其中 }\alpha\in(0,1]\text{ 是常数.}</span> 求证：对所有 <span class="tex-math">x\in\mathbb{R}</span>，有 <span class="tex-math">\left|f'(x)\right|^{\frac{\alpha+1}{\alpha}}&lt;\dfrac{\alpha+1}{\alpha}f(x)</span>.</p>
<p><strong>【解答】</strong> 对固定的 <span class="tex-math">x\in\mathbb{R}</span>，若 <span class="tex-math">f'(x)=0</span>，则成立. 若 <span class="tex-math">f'(x)&lt;0</span>，则 <span class="tex-math tex-display">h=\left(-f'(x)\right)^{\frac{1}{\alpha}}&gt;0</span> 根据牛顿莱布尼兹公式和条件，得 <span class="tex-math tex-display">\begin{align*}
0&lt;f(x+h)&amp;=f(x)+\int_x^{x+h}f'(t)\,\mathrm{d}t\\
&amp;=f(x)+\int_x^{x+h}\left(f'(t)-f'(x)\right)\,\mathrm{d}t+f'(x)h\\
&amp;\leq f(x)+\int_x^{x+h}(t-x)^{\alpha}\,\mathrm{d}t+f'(x)h=f(x)+\frac{1}{\alpha+1}h^{\alpha+1}+f'(x)h
\end{align*}</span> 故 <span class="tex-math">\dfrac{1}{\alpha+1}h^{\alpha+1}+f'(x)h+f(x)&gt;0</span>. 将 <span class="tex-math">h=\left(-f'(x)\right)^{\frac{1}{\alpha}}</span> 代入，得 <span class="tex-math tex-display">\left|f'(x)\right|^{\frac{\alpha+1}{\alpha}}&lt;\frac{\alpha+1}{\alpha}f(x)</span> 若 <span class="tex-math">f'(x)&gt;0</span>，记 <span class="tex-math">h=\left(f'(x)\right)^{\frac{1}{\alpha}}</span>. 根据牛顿莱布尼兹公式和条件，得 <span class="tex-math tex-display">\begin{align*}
0&lt;f(x-h)&amp;=-\int_{x-h}^{x}f'(t)\,\mathrm{d}t+f(x)\\
&amp;=\int_{x-h}^{x}\left(f'(x)-f'(t)\right)\,\mathrm{d}t-f'(x)h+f(x)\\
&amp;\leq\int_{x-h}^{x}(x-t)^{\alpha}\,\mathrm{d}t-f'(x)h+f(x)\\
&amp;=\frac{1}{\alpha+1}h^{\alpha+1}-f'(x)h+f(x)
\end{align*}</span> 将 <span class="tex-math">h=\left(f'(x)\right)^{\frac{1}{\alpha}}</span> 代入上式仍得 <span class="tex-math">\left(f'(x)\right)^{\frac{\alpha+1}{\alpha}}&lt;\dfrac{\alpha+1}{\alpha}f(x)</span>.</p>
<p>总之，始终有 <span class="tex-math">\left|f'(x)\right|^{\frac{\alpha+1}{\alpha}}&lt;\dfrac{\alpha+1}{\alpha}f(x)</span>. 证毕.</p>
</div>
