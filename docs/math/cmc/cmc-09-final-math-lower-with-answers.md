---
title: "第 9 届全国大学生数学竞赛决赛（数学类低年级组）试卷及参考解答"
---

# 第 9 届全国大学生数学竞赛决赛（数学类低年级组）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-09-final-math-lower) / [答案](/math/cmc/cmc-09-final-math-lower-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-09-final-math-lower-with-answers.pdf) · [⬇️ 下载 PDF（107 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-09-final-math-lower-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-09-final-math-lower/cmc-09-final-math-lower.tex) · [🗂️ 原合集（第 50-51 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 289-293 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、填空题（满分 20 分，每小题 5 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设实方阵 <span class="tex-math">H_1=\begin{pmatrix}0&amp;1\\1&amp;0\end{pmatrix}</span>，<span class="tex-math">H_{n+1}=\begin{pmatrix}H_n&amp;I\\I&amp;H_n\end{pmatrix}</span>，<span class="tex-math">n\geq 1</span>，其中 <span class="tex-math">I</span> 是与 <span class="tex-math">H_n</span> 同阶的单位方阵，则 <span class="tex-math">\operatorname{rank}\left(H_4\right)=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> 答案：<span class="tex-math">10</span>.</p>
<p><span class="tex-math">H_n</span> 是 <span class="tex-math">m=2^n</span> 阶对称方阵，存在正交方阵 <span class="tex-math">P</span> 使得 <span class="tex-math">P^{-1}H_nP=D</span> 是对角方阵. 从而， <span class="tex-math tex-display">H_{n+1}=\begin{pmatrix}P&amp;O\\O&amp;P\end{pmatrix}\begin{pmatrix}D&amp;I\\I&amp;D\end{pmatrix}\begin{pmatrix}P&amp;O\\O&amp;P\end{pmatrix}^{-1}</span> 与 <span class="tex-math">\begin{pmatrix}D&amp;I\\I&amp;D\end{pmatrix}</span> 相似. 设 <span class="tex-math">H_n</span> 的所有特征值是 <span class="tex-math">\lambda_1,\lambda_2,\cdots,\lambda_m</span>，则 <span class="tex-math">H_{n+1}</span> 的所有特征值是 <span class="tex-math tex-display">\lambda_1+1,\ \lambda_1-1,\ \lambda_2+1,\ \lambda_2-1,\ \cdots,\ \lambda_m+1,\ \lambda_m-1</span> 利用数学归纳法容易证明：<span class="tex-math">H_n</span> 的所有不同特征值 <span class="tex-math">\{n-2k\mid k=0,1,\cdots,n\}</span>，并且每个特征值 <span class="tex-math">n-2k</span> 的代数重数为 <span class="tex-math">C_n^k=\dfrac{n!}{k!(n-k)!}</span>. 因此，<span class="tex-math">\operatorname{rank}\left(H_4\right)=2^4-C_4^2=10</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to 0}\frac{\ln(1+\tan x)-\ln(1+\sin x)}{x^3}=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> 答案：<span class="tex-math">\dfrac{1}{2}</span>. <span class="tex-math tex-display">\text{原式}=\lim_{x\to 0}\frac{\tan x-\sin x}{x^3}=\lim_{x\to 0}\frac{1-\cos x}{x^2}=\frac{1}{2}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">\Gamma</span> 为空间曲线 <span class="tex-math">\begin{cases}x=\pi\sin\left(t/2\right)\\ y=t-\sin t\\ z=\sin 2t\end{cases}</span> 从 <span class="tex-math">t=0</span> 到 <span class="tex-math">t=\pi</span> 的一段，则第二型曲线积分 <span class="tex-math tex-display">\int_\Gamma \mathrm{e}^{\sin x}(\cos x\cos y\,\mathrm{d}x-\sin y\,\mathrm{d}y)+\cos z\,\mathrm{d}z=\underline{\hspace{2.5cm}}.</span></p>
<p><strong>【解答】</strong> 答案：<span class="tex-math">-2</span>.</p>
<p>考虑直接法计算，直接代入参数表达式，得定积分被积函数为 <span class="tex-math tex-display">\begin{gathered}
f\left(t\right)=2\cos(2t)\cos(\sin(2t))+\mathrm{e}^{\sin\left(\pi\sin\frac{t}{2}\right)}\left[\frac{1}{2}\pi\cos\frac{t}{2}\cos\left(\pi\sin\frac{t}{2}\right)\cos(t-\sin t)\right.\\
\left.{}-\sin(t-\sin t)(1-\cos t)\right]
\end{gathered}</span> 可得原函数为 <span class="tex-math tex-display">F\left(t\right)=\sin(\sin(2t))+\mathrm{e}^{\sin\left(\pi\sin\frac{t}{2}\right)}\cos(t-\sin t),</span> 所以原积分 <span class="tex-math">\displaystyle=\int_0^\pi f\left(t\right)\,\mathrm{d}t=\Bigl[F\left(t\right)\Bigr]_0^\pi=-2</span>.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设二次型 <span class="tex-math">f\left(x_1,\ldots,x_n\right)=\left(x_1,\ldots,x_n\right)A\begin{pmatrix}x_1\\x_2\\\vdots\\x_n\end{pmatrix}</span> 的矩阵 <span class="tex-math">A</span> 为 <span class="tex-math tex-display">\begin{pmatrix}
1&amp;a&amp;a&amp;\cdots&amp;a\\
a&amp;1&amp;a&amp;\cdots&amp;a\\
\vdots&amp;\vdots&amp;\vdots&amp;\vdots&amp;\vdots\\
a&amp;\cdots&amp;a&amp;1&amp;a\\
a&amp;a&amp;\cdots&amp;a&amp;1
\end{pmatrix}</span> 其中 <span class="tex-math">n&gt;1</span>，<span class="tex-math">a\in\mathbb{R}</span>，则 <span class="tex-math">f</span> 在正交变换下的标准形为<span class="blank"></span>.</p>
<p><strong>【解答】</strong> 答案：<span class="tex-math">((n-1)a+1)y_1^2-(a-1)y_2^2-\cdots-(a-1)y_n^2</span>.</p>
<p>只需要求出 <span class="tex-math">A</span> 的全部特征值即可. 显然 <span class="tex-math">A+(a-1)I</span> 的秩 <span class="tex-math">\leq 1</span>，所以 <span class="tex-math">A+(a-1)I</span> 的零空间的维数为 <span class="tex-math">\geq n-1</span>，从而可设 <span class="tex-math">A</span> 的 <span class="tex-math">n</span> 个特征值为 <span class="tex-math">\lambda_1=1-a,\lambda_2=1-a,\cdots,\lambda_{n-1}=1-a,\lambda_n</span>. 注意到 <span class="tex-math">\operatorname{tr}A=n</span>，所以得 <span class="tex-math">\lambda_n=(n-1)a+1</span>. 结果就是 <span class="tex-math">f</span> 在正交变换下的标准形为 <span class="tex-math tex-display">((n-1)a+1)y_1^2-(a-1)y_2^2-\cdots-(a-1)y_n^2</span></p>
</dd>
</dl>
</div>

## 二、（本题 15 分）

<div class="exam-body" v-pre>
<p>在空间直角坐标系下，设有椭球面 <span class="tex-math tex-display">S:\ \frac{x^2}{a^2}+\frac{y^2}{b^2}+\frac{z^2}{c^2}=1,\quad a,b,c&gt;0</span> 及 <span class="tex-math">S</span> 外部一点 <span class="tex-math">A(x_0,y_0,z_0)</span>，过 <span class="tex-math">A</span> 点且与 <span class="tex-math">S</span> 相切的所有直线构成锥面 <span class="tex-math">\Sigma</span>. 证明：存在平面 <span class="tex-math">\Pi</span>，使得交线 <span class="tex-math">S\cap\Sigma=S\cap\Pi</span>；同时求出平面 <span class="tex-math">\Pi</span> 的方程.</p>
<p><strong>【解答】</strong> <strong>【思路一】</strong>因为 <span class="tex-math">A</span> 在 <span class="tex-math">S</span> 的外部，故有 <span class="tex-math tex-display">\begin{equation*}
\frac{x_0^2}{a^2}+\frac{y_0^2}{b^2}+\frac{z_0^2}{c^2}-1&gt;0 \tag{1}
\end{equation*}</span> 对于任意的 <span class="tex-math">M(x,y,z)\in S\cap\Sigma</span>，连接 <span class="tex-math">A,M</span> 的直线记为 <span class="tex-math">l_M</span>，其参数方程可设为 <span class="tex-math tex-display">\begin{equation*}
\begin{cases}
\tilde x=x+t(x-x_0)\\
\tilde y=y+t(y-y_0)\\
\tilde z=z+t(z-z_0)
\end{cases}
\quad\left(-\infty&lt;t&lt;+\infty\right) \tag{2}
\end{equation*}</span> 代入椭球面的方程得 <span class="tex-math tex-display">\frac{(x+t(x-x_0))^2}{a^2}+\frac{(y+t(y-y_0))^2}{b^2}+\frac{(z+t(z-z_0))^2}{c^2}=1</span> 整理得 <span class="tex-math tex-display">\begin{gathered}
\frac{x^2}{a^2}+\frac{y^2}{b^2}+\frac{z^2}{c^2}+t^2\left(\frac{x^2}{a^2}+\frac{y^2}{b^2}+\frac{z^2}{c^2}+\frac{x_0^2}{a^2}+\frac{y_0^2}{b^2}+\frac{z_0^2}{c^2}-2\left(\frac{x_0}{a^2}x+\frac{y_0}{b^2}y+\frac{z_0}{c^2}z\right)\right)\\
+2t\left(\frac{x^2}{a^2}+\frac{y^2}{b^2}+\frac{z^2}{c^2}-\left(\frac{x_0}{a^2}x+\frac{y_0}{b^2}y+\frac{z_0}{c^2}z\right)\right)=1
\end{gathered}</span> 因点 <span class="tex-math">M</span> 在椭球面 <span class="tex-math">S</span> 上，<span class="tex-math">\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}+\dfrac{z^2}{c^2}=1</span>. 所以上式化为 <span class="tex-math tex-display">\begin{equation*}
\begin{gathered}
t^2\left(1+\frac{x_0^2}{a^2}+\frac{y_0^2}{b^2}+\frac{z_0^2}{c^2}-2\left(\frac{x_0}{a^2}x+\frac{y_0}{b^2}y+\frac{z_0}{c^2}z\right)\right)\\
+2t\left(1-\left(\frac{x_0}{a^2}x+\frac{y_0}{b^2}y+\frac{z_0}{c^2}z\right)\right)=0
\end{gathered}
\tag{3}
\end{equation*}</span> 由于 <span class="tex-math">l_M</span> 与 <span class="tex-math">S</span> 在 <span class="tex-math">M</span> 点相切，方程（3）有一个二重根 <span class="tex-math">t=0</span>. 故有 <span class="tex-math tex-display">\begin{equation*}
\frac{x_0}{a^2}x+\frac{y_0}{b^2}y+\frac{z_0}{c^2}z-1=0 \tag{4}
\end{equation*}</span> 此时由（1）知，方程（3）的首项系数化为 <span class="tex-math tex-display">\frac{x_0^2}{a^2}+\frac{y_0^2}{b^2}+\frac{z_0^2}{c^2}-1&gt;0</span> 特别地，(4) 的系数均不为零因而是一个平面方程，确定的平面记为 <span class="tex-math">\Pi</span>. 上述的推导证明了 <span class="tex-math">S\cap\Sigma\subset\Pi</span>，从而证明了 <span class="tex-math">S\cap\Sigma\subset S\cap\Pi</span>.</p>
<p>反之，对于截线 <span class="tex-math">S\cap\Pi</span> 上的任一点 <span class="tex-math">M(x,y,z)</span>，由 (3)、(4) 两式即知，由 <span class="tex-math">A,M</span> 两点确定的直线 <span class="tex-math">l_M</span> 一定在点 <span class="tex-math">M</span> 与 <span class="tex-math">S</span> 相切. 故由定义，<span class="tex-math">l_M</span> 在锥面 <span class="tex-math">\Sigma</span> 上. 特别地 <span class="tex-math">M\in\Sigma</span>，由 <span class="tex-math">M</span> 的任意性，<span class="tex-math">S\cap\Pi\subset S\cap\Sigma</span>.</p>
<p><strong>【思路二】</strong>因为 <span class="tex-math">A</span> 在 <span class="tex-math">S</span> 的外部，故有 <span class="tex-math tex-display">\begin{equation*}
\frac{x_0^2}{a^2}+\frac{y_0^2}{b^2}+\frac{z_0^2}{c^2}&gt;1&gt;0 \tag{5}
\end{equation*}</span> 对于任意的 <span class="tex-math">M(x_1,y_1,z_1)\in S\cap\Sigma</span>，椭球面 <span class="tex-math">S</span> 在 <span class="tex-math">M</span> 点的切平面方程可以写为 <span class="tex-math tex-display">\frac{x_1}{a^2}x+\frac{y_1}{b^2}y+\frac{z_1}{c^2}z-1=0</span> 因为连接 <span class="tex-math">M</span> 和 <span class="tex-math">A</span> 两点的直线是 <span class="tex-math">S</span> 在点 <span class="tex-math">M</span> 的切线，所以 <span class="tex-math">A</span> 点在上述切平面上. 故 <span class="tex-math tex-display">\frac{x_1}{a^2}x_0+\frac{y_1}{b^2}y_0+\frac{z_1}{c^2}z_0-1=0</span> 于是，点 <span class="tex-math">M(x_1,y_1,z_1)</span> 在平面（注意，由（6）式（原文如此），<span class="tex-math">x_0,y_0,z_0</span> 不全为 <span class="tex-math">0</span>） <span class="tex-math tex-display">\Pi:\ \frac{x_0}{a^2}x+\frac{y_0}{b^2}y+\frac{z_0}{c^2}z-1=0</span> 上，即 <span class="tex-math">M\in S\cap\Pi</span>. 反之，对于任意的 <span class="tex-math">M(x_1,y_1,z_1)\in S\cap\Pi</span>，有 <span class="tex-math">\dfrac{x_0}{a^2}x_1+\dfrac{y_0}{b^2}y_1+\dfrac{z_0}{c^2}z_1-1=0</span>，则 <span class="tex-math">S</span> 在 <span class="tex-math">M</span> 点的切平面 <span class="tex-math">\dfrac{x_1}{a^2}x+\dfrac{y_1}{b^2}y+\dfrac{z_1}{c^2}z-1=0</span> 通过点 <span class="tex-math">A(x_0,y_0,z_0)</span>，因而 <span class="tex-math">M,A</span> 的连线在点 <span class="tex-math">M</span> 和椭球面 <span class="tex-math">S</span> 相切，它在锥面 <span class="tex-math">\Sigma</span> 上. 故 <span class="tex-math">M\in S\cap\Sigma</span>. 结论得证.</p>
</div>

## 三、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A,B,C</span> 均为 <span class="tex-math">n</span> 阶复方阵，且满足 <span class="tex-math tex-display">AB-BA=C,\quad AC=CA,\quad BC=CB</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">C</span> 是幂零方阵；</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">C</span> 的不同特征值为 <span class="tex-math">\lambda_1,\ldots,\lambda_k</span>，不妨设 <span class="tex-math">C</span> 具有 Jordan 标准型：<span class="tex-math">C=\operatorname{diag}\left(J_1,\ldots,J_k\right)</span>，其中 <span class="tex-math">J_i</span> 为特征值 <span class="tex-math">\lambda_i</span> 对应的 Jordan 块. 对矩阵 <span class="tex-math">B</span> 做与 <span class="tex-math">C</span> 相同的分块，<span class="tex-math">B=\left(B_{ij}\right)_{k\times k}</span>，由 <span class="tex-math">BC=CB</span> 可得 <span class="tex-math">J_iB_{ij}=B_{ij}J_j</span>，<span class="tex-math">i,j=1,2,\ldots,k</span>.</p>
<p>这样对任意多项式 <span class="tex-math">p</span> 有 <span class="tex-math">p\left(J_i\right)B_{ij}=B_{ij}p\left(J_j\right)</span>. 取 <span class="tex-math">p</span> 为 <span class="tex-math">J_i</span> 的最小多项式，则得 <span class="tex-math">B_{ij}p\left(J_j\right)=0</span>.</p>
<p>当 <span class="tex-math">i\neq j</span> 时，<span class="tex-math">p\left(J_j\right)</span> 可逆，从而 <span class="tex-math">B_{ij}=0</span>. 因此，<span class="tex-math">B=\operatorname{diag}\left(B_{11},\ldots,B_{kk}\right)</span>.</p>
<p>同理，<span class="tex-math">A=\operatorname{diag}\left(A_{11},\ldots,A_{kk}\right)</span>，由 <span class="tex-math">AB-BA=C</span> 得 <span class="tex-math tex-display">A_{ii}B_{ii}-B_{ii}A_{ii}=J_i,\quad i=1,\ldots,k.</span> 故 <span class="tex-math">\operatorname{Tr}\left(J_i\right)=\operatorname{Tr}(A_{ii}B_{ii}-B_{ii}A_{ii})=0</span>，<span class="tex-math">i=1,2,\ldots,k</span>. 从而 <span class="tex-math">\lambda_i=0</span>，即 <span class="tex-math">C</span> 为幂零方阵.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：<span class="tex-math">A,B,C</span> 同时相似于上三角阵；</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">V_0=\left\{v\in\mathbb{C}^n\mid Cv=0\right\}</span>. 对任意 <span class="tex-math">v\in V_0</span>，由于 <span class="tex-math">C(Av)=A(Cv)=0</span>，因此 <span class="tex-math">AV_0\subseteq V_0</span>，同理，<span class="tex-math">BV_0\subseteq V_0</span>.</p>
<p>于是存在 <span class="tex-math">0\neq v\in V_0</span> 和 <span class="tex-math">\lambda\in\mathbb{C}</span> 使得 <span class="tex-math">Av=\lambda v</span>，记 <span class="tex-math">V_1=\{v\mid Av=\lambda v\}\subseteq V_0</span>，由 <span class="tex-math">AB-BA=C</span> 知，对任意 <span class="tex-math">u\in V_1</span>，<span class="tex-math">A(Bu)=B(Au)+Cu=\lambda Bu</span>. 故 <span class="tex-math">BV_1\subseteq V_1</span>. 从而存在 <span class="tex-math">0\neq v_1\in V_1</span> 及 <span class="tex-math">\mu\in\mathbb{C}</span> 使得 <span class="tex-math">Bv_1=\mu v_1</span>，同时有 <span class="tex-math">Av_1=\lambda_1v_1</span>，<span class="tex-math">Cv_1=0</span>. 将 <span class="tex-math">v_1</span> 扩充为 <span class="tex-math">\mathbb{C}^n</span> 的一组基 <span class="tex-math">\left\{v_1,v_2,\ldots,v_n\right\}</span>，令 <span class="tex-math">P=\left(v_1,\ldots,v_n\right)</span>，则 <span class="tex-math tex-display">AP=P\begin{pmatrix}\lambda&amp;x\\0&amp;A_1\end{pmatrix},\quad
BP=P\begin{pmatrix}\mu&amp;y\\0&amp;B_1\end{pmatrix},\quad
CP=P\begin{pmatrix}0&amp;z\\0&amp;C_1\end{pmatrix}</span> 并且 <span class="tex-math">A_1,B_1,C_1</span> 满足 <span class="tex-math">A_1B_1-B_1A_1=C_1</span>，<span class="tex-math">A_1C_1=C_1A_1</span>，<span class="tex-math">B_1C_1=C_1B_1</span>. 由数学归纳法即可得知，<span class="tex-math">A,B,C</span> 同时相似于上三角阵.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>若 <span class="tex-math">C\neq 0</span>，求 <span class="tex-math">n</span> 的最小值.</p>
<p><strong>【解答】</strong> 当 <span class="tex-math">n\geq 3</span> 时，取 <span class="tex-math">A=E_{12}</span>，<span class="tex-math">B=E_{23}</span>，<span class="tex-math">C=E_{13}</span>，则 <span class="tex-math">A,B,C</span> 满足题意.</p>
<p>对 <span class="tex-math">n=2</span>，不妨设 <span class="tex-math">C=\begin{pmatrix}0&amp;1\\0&amp;0\end{pmatrix}</span>，则有 <span class="tex-math">AC=CA</span>，得 <span class="tex-math">A=\begin{pmatrix}a_1&amp;a_2\\0&amp;a_1\end{pmatrix}</span>. 类似有 <span class="tex-math">BC=CB</span> 得 <span class="tex-math">B=\begin{pmatrix}b_1&amp;b_2\\0&amp;b_1\end{pmatrix}</span>. 于是 <span class="tex-math">AB-BA=0</span>，这与 <span class="tex-math">AB-BA=C</span> 矛盾！故满足 <span class="tex-math">C\neq 0</span> 的 <span class="tex-math">n</span> 最小为 <span class="tex-math">3</span>.</p>
</dd>
</dl>
</div>

## 四、（本题 20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 上有二阶连续导函数，且 <span class="tex-math">f(0)f(1)\geq 0</span>. 求证： <span class="tex-math tex-display">\int_0^1\left|f'(x)\right|\,\mathrm{d}x\leq 2\int_0^1|f(x)|\,\mathrm{d}x+\int_0^1\left|f''(x)\right|\,\mathrm{d}x</span></p>
<p><strong>【解答】</strong> 设 <span class="tex-math">M=\max\limits_{x\in[0,1]}\left|f'(x)\right|=\left|f'(x_1)\right|</span>，<span class="tex-math">m=\min\limits_{x\in[0,1]}\left|f'(x)\right|=\left|f'(x_0)\right|</span>，则有 <span class="tex-math tex-display">\int_0^1\left|f''(x)\right|\,\mathrm{d}x\geq\left|\int_{x_0}^{x_1}f''(x)\,\mathrm{d}x\right|=\left|f'\left(x_1\right)-f'\left(x_0\right)\right|\geq M-m</span> 另一方面，有 <span class="tex-math">\displaystyle\int_0^1\left|f'(x)\right|\,\mathrm{d}x\leq M\int_0^1\,\mathrm{d}x=M</span> 故，只需证明 <span class="tex-math">\displaystyle m\leq 2\int_0^1|f(x)|\,\mathrm{d}x</span>.</p>
<p>若 <span class="tex-math">f'(x)</span> 在 <span class="tex-math">[0,1]</span> 中有零点，则 <span class="tex-math">m=0</span>. 此时（2）显然成立. 现在假设 <span class="tex-math">f'(x)</span> 在 <span class="tex-math">[0,1]</span> 上无零点，不妨设 <span class="tex-math">f'(x)&gt;0</span>，因而 <span class="tex-math">f(x)</span> 严格递增. 下面分两种情形讨论.</p>
<p><strong>情形 1</strong><span class="tex-math">f(0)\geq 0</span> 此时 <span class="tex-math">f(x)\geq 0\ (x\in[0,1])</span>. 由 <span class="tex-math">f'(x)=\left|f'(x)\right|\geq m</span>，得 <span class="tex-math tex-display">\begin{align*}
&amp;\int_0^1|f(x)|\,\mathrm{d}x=\int_0^1f(x)\,\mathrm{d}x=\int_0^1(f(x)-f(0))\,\mathrm{d}x+f(0)\\
\geq{}&amp;\int_0^1(f(x)-f(0))\,\mathrm{d}x=\int_0^1f'(\xi)x\,\mathrm{d}x\geq\int_0^1mx\,\mathrm{d}x=\frac{1}{2}m
\end{align*}</span> 故，（2）成立.</p>
<p><strong>情形 2</strong><span class="tex-math">f(0)&lt;0</span>. 此时有 <span class="tex-math">f(1)\leq 0</span>，根据 <span class="tex-math">f</span> 的递增性，有 <span class="tex-math">f(x)\leq 0\ (x\in[0,1])</span> <span class="tex-math tex-display">\begin{align*}
&amp;\int_0^1|f(x)|\,\mathrm{d}x=-\int_0^1f(x)\,\mathrm{d}x=\int_0^1(f(1)-f(x))\,\mathrm{d}x-f(1)\\
\geq{}&amp;\int_0^1|f(1)-f(x)|\,\mathrm{d}x=\int_0^1\left|f'(\xi)\right|(1-x)\,\mathrm{d}x\geq\int_0^1m(1-x)\,\mathrm{d}x=\frac{1}{2}m
\end{align*}</span></p>
</div>

## 五、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\alpha\in(1,2)</span>，<span class="tex-math">(1-x)^\alpha</span> 的麦克劳林级数为 <span class="tex-math">\displaystyle\sum_{k=0}^\infty a_kx^k</span>，<span class="tex-math">n\times n</span> 实常数矩阵 <span class="tex-math">A</span> 为幂零矩阵，<span class="tex-math">I</span> 为单位阵. 设矩阵值函数 <span class="tex-math">G\left(x\right)</span> 定义为 <span class="tex-math tex-display">G(x)\equiv\left(g_{ij}(x)\right):=\sum_{k=0}^\infty a_k(xI+A)^k,\quad 0\leq x&lt;1</span> 试证对于 <span class="tex-math">1\leq i,j\leq n</span>，积分 <span class="tex-math">\displaystyle\int_0^1g_{ij}(x)\,\mathrm{d}x</span> 均存在的充分必要条件是 <span class="tex-math">A^3=0</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">A</span> 为幂零矩阵，所以 <span class="tex-math">A^n=0</span>. 记 <span class="tex-math">f(x)=(1-x)^\alpha</span>，当 <span class="tex-math">j&gt;k</span> 时，记 <span class="tex-math">C_k^j=0</span>，则 <span class="tex-math tex-display">G(x)=\sum_{k=0}^\infty a_k(xI+A)^k=\sum_{j=0}^{n-1}\sum_{k=0}^\infty a_kC_k^jx^{k-j}A^j=\sum_{j=0}^{n-1}\frac{f^{(j)}(x)}{j!}A^j,\quad x\in(-1,1)</span> 若有 <span class="tex-math">2&lt;m&lt;n</span> 使得 <span class="tex-math">A^m\neq 0</span>，<span class="tex-math">A^{m+1}=0</span>，则 <span class="tex-math tex-display">\lim_{x\to 1^-}(1-x)^{m-\alpha}G(x)=\frac{\alpha(\alpha-1)\ldots(\alpha-m+1)}{m!}A^m</span> 若 <span class="tex-math">m\geq 3</span>，则 <span class="tex-math">m-\alpha&gt;1</span>，此时 <span class="tex-math">\displaystyle\int_0^1G(x)\,\mathrm{d}x</span> 发散. 另一方面，若 <span class="tex-math">m\leq 2</span>，则 <span class="tex-math">m-\alpha&lt;1</span>，此时 <span class="tex-math">\displaystyle\int_0^1G(x)\,\mathrm{d}x</span> 收敛. 总之，使得对于 <span class="tex-math">1\leq i,j\leq n</span>，积分 <span class="tex-math">\displaystyle\int_0^1g_{ij}(x)\,\mathrm{d}x</span> 均存在的充分必要条件是 <span class="tex-math">A^3=0</span>.</p>
</div>

## 六、（本题 15 分）

<div class="exam-body" v-pre>
<p>有界连续函数 <span class="tex-math">g(t):\mathbf{R}\to\mathbf{R}</span> 满足 <span class="tex-math">1&lt;g(t)&lt;2</span>. <span class="tex-math">x(t)</span>，<span class="tex-math">t\in\mathbf{R}</span> 是方程 <span class="tex-math">\ddot x(t)=g(t)x</span> 的单调正解. 求证：存在常数 <span class="tex-math">C_2&gt;C_1&gt;0</span> 满足 <span class="tex-math tex-display">C_1x(t)&lt;|\dot x(t)|&lt;C_2x(t),\quad t\in\mathbb{R}.</span></p>
<p><strong>【解答】</strong> <strong>【思路一】</strong>令 <span class="tex-math">y=\dfrac{x'(t)}{x(t)}</span>，则 <span class="tex-math">y</span> 定号. 不妨设 <span class="tex-math">y\left(t\right)\geq 0</span>（否则考虑 <span class="tex-math">t\to -t</span>）.</p>
<p>下证结论对于 <span class="tex-math">C_1=1</span>，<span class="tex-math">C_2=\sqrt{3}</span> 成立. 若存在 <span class="tex-math">t_0</span>，<span class="tex-math">y\left(t_0\right)&gt;\sqrt{3}</span>，则 <span class="tex-math tex-display">y'(t)=\frac{x''(t)x(t)-x'(t)^2}{x^2(t)}=g(t)-y^2&lt;2-y^2&lt;-1,\quad t&lt;t_0</span> 则 <span class="tex-math">\displaystyle y'(t)\Big|_{t&lt;t_0}&lt;0\Rightarrow\frac{y'}{y^2-2}&lt;-1,\ t&lt;t_0\Rightarrow\int_t^{t_0}\frac{y'\,\mathrm{d}s}{y^2-2}&lt;t-t_0,\ t&lt;t_0</span>，即 <span class="tex-math tex-display">t&gt;t_0+\frac{1}{2\sqrt{2}}\ln\frac{y(s)-2}{y(s)+2}\bigg|_t^{t_0}&gt;-L&gt;-\infty,</span> 其中 <span class="tex-math">L&gt;0</span> 为一个常数. 这与 <span class="tex-math">y\left(t\right)</span> 在 <span class="tex-math">\mathbf{R}</span> 上有定义矛盾.</p>
<p>若存在 <span class="tex-math">t_0</span>，<span class="tex-math">y\left(t_0\right)&lt;1</span>，则 <span class="tex-math">y'=g(t)-y^2&gt;\delta&gt;0</span>，<span class="tex-math">t&lt;t_0</span>，也就 <span class="tex-math">\exists\,t_1&lt;t_0</span>，<span class="tex-math">y\left(t_1\right)&lt;0</span>. 矛盾.</p>
<p><strong>【思路二】</strong>不妨设 <span class="tex-math">x\left(t\right)</span> 递增（否则考虑方程 <span class="tex-math">\ddot x=g(-t)x</span>）. 注意到 <span class="tex-math">\ddot x=g(t)x&gt;0</span>，则 <span class="tex-math">x(-\infty)=\dot x(-\infty)=0</span>. 于是 <span class="tex-math">\dot x\ddot x=g(t)x\dot x</span>，则 <span class="tex-math tex-display">\begin{align*}
&amp;\Rightarrow\frac{1}{2}\dot x(t)^2=\int_{-\infty}^t\dot x\ddot x\,\mathrm{d}s=\int_{-\infty}^tg(s)x\dot x\,\mathrm{d}s\\
&amp;\Rightarrow\int_{-\infty}^tx\dot x\,\mathrm{d}s&lt;\frac{1}{2}\dot x(t)^2&lt;2\int_{-\infty}^tx\dot x\,\mathrm{d}s\\
&amp;\Rightarrow\frac{1}{2}x(t)^2&lt;\frac{1}{2}\dot x(t)^2&lt;x(t)^2\Rightarrow x(t)&lt;\dot x(t)&lt;\sqrt{2}x(t)
\end{align*}</span></p>
</div>
