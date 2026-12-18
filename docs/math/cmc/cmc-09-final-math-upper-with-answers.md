---
title: "第 9 届全国大学生数学竞赛决赛（数学类高年级组）试卷及参考解答"
---

# 第 9 届全国大学生数学竞赛决赛（数学类高年级组）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-09-final-math-upper) / [答案](/math/cmc/cmc-09-final-math-upper-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-09-final-math-upper-with-answers.pdf) · [⬇️ 下载 PDF（154 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-09-final-math-upper-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-09-final-math-upper/cmc-09-final-math-upper.tex) · [🗂️ 原合集（第 52-53 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 294-304 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

<div class="exam-body" v-pre>
<div class="center">
<p>（前 4 大题为必答题，从 5–10 大题中任选三题）</p>
</div>
</div>

## 一、填空题（本题满分 20 分，每小题 5 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设实方阵 <span class="tex-math">H_1=\begin{pmatrix}0&amp;1\\1&amp;0\end{pmatrix}</span>，<span class="tex-math">H_{n+1}=\begin{pmatrix}H_n&amp;I\\I&amp;H_n\end{pmatrix}</span>，<span class="tex-math">n\ge 1</span>，其中 <span class="tex-math">I</span> 是与 <span class="tex-math">H_n</span> 同阶的单位方阵，则 <span class="tex-math">\operatorname{rank}(H_4)=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">10</span>.</p>
<p><span class="tex-math">H_n</span> 是 <span class="tex-math">m=2^n</span> 阶对称方阵，存在正交方阵 <span class="tex-math">P</span> 使得 <span class="tex-math">P^{-1}H_nP=D</span> 是对角方阵. 从而， <span class="tex-math tex-display">H_{n+1}=\begin{pmatrix}P&amp;O\\O&amp;P\end{pmatrix}\begin{pmatrix}D&amp;I\\I&amp;D\end{pmatrix}\begin{pmatrix}P&amp;O\\O&amp;P\end{pmatrix}^{-1}</span> 与 <span class="tex-math">\begin{pmatrix}D&amp;I\\I&amp;D\end{pmatrix}</span> 相似. 设 <span class="tex-math">H_n</span> 的所有特征值是 <span class="tex-math">\lambda_1,\lambda_2,\cdots,\lambda_m</span>，则 <span class="tex-math">H_{n+1}</span> 的所有特征值是 <span class="tex-math tex-display">\lambda_1+1,\ \lambda_1-1,\ \lambda_2+1,\ \lambda_2-1,\ \cdots,\ \lambda_m+1,\ \lambda_m-1.</span> 利用数学归纳法容易证明：<span class="tex-math">H_n</span> 的所有不同特征值 <span class="tex-math">\{n-2k\mid k=0,1,\cdots,n\}</span>，并且每个特征值 <span class="tex-math">n-2k</span> 的代数重数为 <span class="tex-math">C_n^k=\dfrac{n!}{k!(n-k)!}</span>. 因此，<span class="tex-math">\operatorname{rank}(H_4)=2^4-C_4^2=10</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to0}\frac{\ln(1+\tan x)-\ln(1+\sin x)}{x^3}=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac12</span>. <span class="tex-math tex-display">\text{原式}=\lim_{x\to0}\frac{\tan x-\sin x}{x^3}=\lim_{x\to0}\frac{1-\cos x}{x^2}=\frac12.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">\Gamma</span> 为空间曲线 <span class="tex-math">\begin{cases}x=\pi\sin(t/2)\\ y=t-\sin t\\ z=\sin 2t\end{cases}</span>，<span class="tex-math">t:0\to\pi</span>，则第二型曲线积分 <span class="tex-math tex-display">\int_\Gamma \mathrm{e}^{\sin x}(\cos x\cos y\,\mathrm{d}x-\sin y\,\mathrm{d}y)+\cos z\,\mathrm{d}z</span> 则为<span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">-2</span>.</p>
<p>考虑直接法计算，直接代入参数表达式，得定积分被积函数为 <span class="tex-math tex-display">\begin{aligned}
f(t)=2\cos(2t)\cos(\sin(2t))+\mathrm{e}^{\sin\left(\pi\sin\frac t2\right)}\Bigl[&amp;\frac12\pi\cos\frac t2\cos\Bigl(\pi\sin\frac t2\Bigr)\cos(t-\sin t)\\
&amp;-\sin(t-\sin t)(1-\cos t)\Bigr]
\end{aligned}</span> 可得原函数为 <span class="tex-math tex-display">F(t)=\sin(\sin(2t))+\mathrm{e}^{\sin\left(\pi\sin\frac t2\right)}\cos(t-\sin t),</span> 所以原积分 <span class="tex-math">=\displaystyle\int_0^\pi f(t)\,\mathrm{d}t=\bigl[F(t)\bigr]_0^\pi=-2</span>.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设二次型 <span class="tex-math">f(x_1,\dots,x_n)=(x_1,\dots,x_n)A\begin{pmatrix}x_1\\x_2\\\vdots\\x_n\end{pmatrix}</span> 的矩阵 <span class="tex-math">A</span> 为 <span class="tex-math">\begin{pmatrix}
1&amp;a&amp;a&amp;\cdots&amp;a\\
a&amp;1&amp;a&amp;\cdots&amp;a\\
\vdots&amp;\vdots&amp;\vdots&amp;\vdots&amp;\vdots\\
a&amp;\cdots&amp;a&amp;1&amp;a\\
a&amp;a&amp;\cdots&amp;a&amp;1
\end{pmatrix}</span>，其中 <span class="tex-math">n&gt;1</span>，<span class="tex-math">a\in\mathbb{R}</span>，则 <span class="tex-math">f</span> 在正交变换下的标准形为<span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">((n-1)a+1)y_1^2-(a-1)y_2^2-\cdots-(a-1)y_n^2</span>.</p>
<p>只需求出 <span class="tex-math">A</span> 全部特征值即可. 显然 <span class="tex-math">A+(a-1)I</span> 的秩 <span class="tex-math">\le 1</span>. 故 <span class="tex-math">A+(a-1)I</span> 的零空间的维数为 <span class="tex-math">\ge n-1</span>，从而可设 <span class="tex-math">A</span> 的 <span class="tex-math">n</span> 个特征值为 <span class="tex-math">\lambda_1=1-a,\lambda_2=1-a,\cdots,\lambda_{n-1}=1-a,\lambda_n</span>. 注意到 <span class="tex-math">\operatorname{tr}A=n</span>，故得 <span class="tex-math">\lambda_n=(n-1)a+1</span>. 结果，<span class="tex-math">f</span> 在正交变换下的标准形为 <span class="tex-math tex-display">((n-1)a+1)y_1^2-(a-1)y_2^2-\cdots-(a-1)y_n^2.</span></p>
</dd>
</dl>
</div>

## 二、（本题 15 分）

<div class="exam-body" v-pre>
<p>在空间直角坐标系下，设有椭球面 <span class="tex-math tex-display">S:\ \frac{x^2}{a^2}+\frac{y^2}{b^2}+\frac{z^2}{c^2}=1,\quad a,b,c&gt;0</span> 及 <span class="tex-math">S</span> 外部一点 <span class="tex-math">A(x_0,y_0,z_0)</span>，过 <span class="tex-math">A</span> 点且与 <span class="tex-math">S</span> 相切的所有直线构成锥面 <span class="tex-math">\Sigma</span>. 证明：存在平面 <span class="tex-math">\Pi</span>，使得交线 <span class="tex-math">S\cap\Sigma=S\cap\Pi</span>；同时求出平面 <span class="tex-math">\Pi</span> 的方程.</p>
<p><strong>【解答】</strong> <strong>【思路一】</strong>因为 <span class="tex-math">A</span> 在 <span class="tex-math">S</span> 的外部，故有 <span class="tex-math tex-display">\frac{x_0^2}{a^2}+\frac{y_0^2}{b^2}+\frac{z_0^2}{c^2}-1&gt;0 \tag{1}</span> 对于任意的 <span class="tex-math">M(x,y,z)\in S\cap\Sigma</span>，连接 <span class="tex-math">A,M</span> 的直线记为 <span class="tex-math">l_M</span>，其参数方程可设为 <span class="tex-math tex-display">\begin{cases}
\tilde x=x+t(x-x_0)\\
\tilde y=y+t(y-y_0)\\
\tilde z=z+t(z-z_0)
\end{cases}\ (-\infty&lt;t&lt;+\infty) \tag{2}</span> 代入椭球面的方程得 <span class="tex-math">\dfrac{(x+t(x-x_0))^2}{a^2}+\dfrac{(y+t(y-y_0))^2}{b^2}+\dfrac{(z+t(z-z_0))^2}{c^2}=1</span>，整理得 <span class="tex-math tex-display">\begin{gathered}
\frac{x^2}{a^2}+\frac{y^2}{b^2}+\frac{z^2}{c^2}+t^2\left(\frac{x^2}{a^2}+\frac{y^2}{b^2}+\frac{z^2}{c^2}+\frac{x_0^2}{a^2}+\frac{y_0^2}{b^2}+\frac{z_0^2}{c^2}-2\left(\frac{x_0}{a^2}x+\frac{y_0}{b^2}y+\frac{z_0}{c^2}z\right)\right)\\
+2t\left(\frac{x^2}{a^2}+\frac{y^2}{b^2}+\frac{z^2}{c^2}-\left(\frac{x_0}{a^2}x+\frac{y_0}{b^2}y+\frac{z_0}{c^2}z\right)\right)=1
\end{gathered}</span> 因为点 <span class="tex-math">M</span> 在椭球面 <span class="tex-math">S</span> 上，<span class="tex-math">\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}+\dfrac{z^2}{c^2}=1</span>. 上式化为 <span class="tex-math tex-display">\begin{gathered}
t^2\left(1+\frac{x_0^2}{a^2}+\frac{y_0^2}{b^2}+\frac{z_0^2}{c^2}-2\left(\frac{x_0}{a^2}x+\frac{y_0}{b^2}y+\frac{z_0}{c^2}z\right)\right)\\
+2t\left(1-\left(\frac{x_0}{a^2}x+\frac{y_0}{b^2}y+\frac{z_0}{c^2}z\right)\right)=0
\end{gathered} \tag{3}</span> 由于 <span class="tex-math">l_M</span> 与 <span class="tex-math">S</span> 在 <span class="tex-math">M</span> 点相切，方程（3）有一个二重根 <span class="tex-math">t=0</span>. 故有 <span class="tex-math tex-display">\frac{x_0}{a^2}x+\frac{y_0}{b^2}y+\frac{z_0}{c^2}z-1=0 \tag{4}</span> 此时由（1）知，方程（3）的首项系数化为 <span class="tex-math tex-display">\frac{x_0^2}{a^2}+\frac{y_0^2}{b^2}+\frac{z_0^2}{c^2}-1&gt;0</span> 特别地，(4) 的系数均不为零因而是一个平面方程，确定的平面记为 <span class="tex-math">\Pi</span>. 上述的推导证明了 <span class="tex-math">S\cap\Sigma\subset\Pi</span>，从而证明了 <span class="tex-math">S\cap\Sigma\subset S\cap\Pi</span>.</p>
<p>反之，对于截线 <span class="tex-math">S\cap\Pi</span> 上的任一点 <span class="tex-math">M(x,y,z)</span>，由（3）、（4）两式即知，由 <span class="tex-math">A,M</span> 两点确定的直线 <span class="tex-math">l_M</span> 一定在点 <span class="tex-math">M</span> 与 <span class="tex-math">S</span> 相切. 故由定义，<span class="tex-math">l_M</span> 在锥面 <span class="tex-math">\Sigma</span> 上. 特别地 <span class="tex-math">M\in\Sigma</span>，由 <span class="tex-math">M</span> 的任意性，<span class="tex-math">S\cap\Pi\subset S\cap\Sigma</span>.</p>
<p><strong>【思路二】</strong>因为 <span class="tex-math">A</span> 在 <span class="tex-math">S</span> 的外部，故有 <span class="tex-math tex-display">\frac{x_0^2}{a^2}+\frac{y_0^2}{b^2}+\frac{z_0^2}{c^2}&gt;1&gt;0 \tag{5}</span></p>
<p>对于任意的 <span class="tex-math">M(x_1,y_1,z_1)\in S\cap\Sigma</span>，椭球面 <span class="tex-math">S</span> 在 <span class="tex-math">M</span> 点的切平面方程可以写为 <span class="tex-math tex-display">\frac{x_1}{a^2}x+\frac{y_1}{b^2}y+\frac{z_1}{c^2}z-1=0</span> 因为连接 <span class="tex-math">M</span> 和 <span class="tex-math">A</span> 两点的直线是 <span class="tex-math">S</span> 在点 <span class="tex-math">M</span> 的切线，所以 <span class="tex-math">A</span> 点在上述切平面上. 故 <span class="tex-math tex-display">\frac{x_1}{a^2}x_0+\frac{y_1}{b^2}y_0+\frac{z_1}{c^2}z_0-1=0</span> 于是，点 <span class="tex-math">M(x_1,y_1,z_1)</span> 在平面（注意，由（6）式，<span class="tex-math">x_0,y_0,z_0</span> 不全为 <span class="tex-math">0</span>） <span class="tex-math tex-display">\Pi:\ \frac{x_0}{a^2}x+\frac{y_0}{b^2}y+\frac{z_0}{c^2}z-1=0</span> 上，即 <span class="tex-math">M\in S\cap\Pi</span>. 反之，对于任意 <span class="tex-math">M(x_1,y_1,z_1)\in S\cap\Pi</span>，有 <span class="tex-math tex-display">\frac{x_0}{a^2}x_1+\frac{y_0}{b^2}y_1+\frac{z_0}{c^2}z_1-1=0</span> 则 <span class="tex-math">S</span> 在 <span class="tex-math">M</span> 点的切平面 <span class="tex-math">\dfrac{x_1}{a^2}x+\dfrac{y_1}{b^2}y+\dfrac{z_1}{c^2}z-1=0</span> 通过点 <span class="tex-math">A(x_0,y_0,z_0)</span>，因而 <span class="tex-math">M,A</span> 的连线在点 <span class="tex-math">M</span> 和椭球面 <span class="tex-math">S</span> 相切，它在锥面 <span class="tex-math">\Sigma</span> 上. 故 <span class="tex-math">M\in S\cap\Sigma</span>. 结论得证.</p>
</div>

## 三、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A,B,C</span> 均为 <span class="tex-math">n</span> 阶复方阵，且满足 <span class="tex-math tex-display">AB-BA=C,\quad AC=CA,\quad BC=CB</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">C</span> 是幂零方阵；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：<span class="tex-math">A,B,C</span> 同时相似于上三角阵；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>若 <span class="tex-math">C\neq 0</span>，求 <span class="tex-math">n</span> 的最小值.</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 设 <span class="tex-math">C</span> 的不同特征值为 <span class="tex-math">\lambda_1,\dots,\lambda_k</span>，不妨设 <span class="tex-math">C</span> 具有 Jordan 标准型：<span class="tex-math">C=\operatorname{diag}(J_1,\dots,J_k)</span>，其中 <span class="tex-math">J_i</span> 为特征值 <span class="tex-math">\lambda_i</span> 对应的 Jordan 块. 对矩阵 <span class="tex-math">B</span> 做与 <span class="tex-math">C</span> 相同的分块，<span class="tex-math">B=(B_{ij})_{k\times k}</span>，由 <span class="tex-math">BC=CB</span> 可得 <span class="tex-math">J_iB_{ij}=B_{ij}J_j</span>，<span class="tex-math">i,j=1,2,\dots,k</span>.</p>
<p>这样对任意多项式 <span class="tex-math">p</span> 有 <span class="tex-math">p(J_i)B_{ij}=B_{ij}p(J_j)</span>. 取 <span class="tex-math">p</span> 为 <span class="tex-math">J_i</span> 的最小多项式，则得 <span class="tex-math tex-display">B_{ij}p(J_j)=0.</span> 当 <span class="tex-math">i\neq j</span> 时，<span class="tex-math">p(J_j)</span> 可逆，从而 <span class="tex-math">B_{ij}=0</span>. 因此，<span class="tex-math">B=\operatorname{diag}(B_{11},\dots,B_{kk})</span>.</p>
<p>同理，<span class="tex-math">A=\operatorname{diag}(A_{11},\dots,A_{kk})</span>，由 <span class="tex-math">AB-BA=C</span> 得 <span class="tex-math tex-display">A_{ii}B_{ii}-B_{ii}A_{ii}=J_i,\quad i=1,\dots,k.</span> 故 <span class="tex-math">\operatorname{Tr}(J_i)=\operatorname{Tr}(A_{ii}B_{ii}-B_{ii}A_{ii})=0</span>，<span class="tex-math">i=1,2,\dots,k</span>. 从而 <span class="tex-math">\lambda_i=0</span>，即 <span class="tex-math">C</span> 为幂零方阵.</p>
<p>(2) 令 <span class="tex-math">V_0=\left\{v\in\mathbb{C}^n\mid Cv=0\right\}</span>. 对任意 <span class="tex-math">v\in V_0</span>，由于 <span class="tex-math">C(Av)=A(Cv)=0</span>，因此 <span class="tex-math tex-display">AV_0\subseteq V_0,\ \text{同理，}\ BV_0\subseteq V_0.</span> 于是存在 <span class="tex-math">0\neq v\in V_0</span> 和 <span class="tex-math">\lambda\in\mathbb{C}</span> 使得 <span class="tex-math">Av=\lambda v</span>，记 <span class="tex-math">V_1=\{v\mid Av=\lambda v\}\subseteq V_0</span>，由 <span class="tex-math">AB-BA=C</span> 知，对任意 <span class="tex-math">u\in V_1</span>，<span class="tex-math">A(Bu)=B(Au)+Cu=\lambda Bu</span>. 故 <span class="tex-math">BV_1\subseteq V_1</span>. 从而存在 <span class="tex-math">0\neq v_1\in V_1</span> 及 <span class="tex-math">\mu\in\mathbb{C}</span> 使得 <span class="tex-math">Bv_1=\mu v_1</span>，同时有 <span class="tex-math">Av_1=\lambda_1v_1</span>，<span class="tex-math">Cv_1=0</span>.</p>
<p>将 <span class="tex-math">v_1</span> 扩充为 <span class="tex-math">\mathbb{C}^n</span> 的一组基 <span class="tex-math">\left\{v_1,v_2,\dots,v_n\right\}</span>，令 <span class="tex-math">P=(v_1,\dots,v_n)</span>，则 <span class="tex-math tex-display">AP=P\begin{pmatrix}\lambda&amp;x\\0&amp;A_1\end{pmatrix},\quad
BP=P\begin{pmatrix}\mu&amp;y\\0&amp;B_1\end{pmatrix},\quad
CP=P\begin{pmatrix}0&amp;z\\0&amp;C_1\end{pmatrix}</span> 并且 <span class="tex-math">A_1,B_1,C_1</span> 满足 <span class="tex-math">A_1B_1-B_1A_1=C_1</span>，<span class="tex-math">A_1C_1=C_1A_1</span>，<span class="tex-math">B_1C_1=C_1B_1</span>. 由数学归纳法即可得知，<span class="tex-math">A,B,C</span> 同时相似于上三角阵.</p>
<p>(3) 当 <span class="tex-math">n\ge 3</span> 时，取 <span class="tex-math">A=E_{12}</span>，<span class="tex-math">B=E_{23}</span>，<span class="tex-math">C=E_{13}</span>，则 <span class="tex-math">A,B,C</span> 满足题意. 对 <span class="tex-math">n=2</span>，不妨设 <span class="tex-math">C=\begin{pmatrix}0&amp;1\\0&amp;0\end{pmatrix}</span>，则有 <span class="tex-math">AC=CA</span>，得 <span class="tex-math">A=\begin{pmatrix}a_1&amp;a_2\\0&amp;a_1\end{pmatrix}</span>. 类似由有 <span class="tex-math">BC=CB</span> 得 <span class="tex-math">B=\begin{pmatrix}b_1&amp;b_2\\0&amp;b_1\end{pmatrix}</span>. 于是 <span class="tex-math tex-display">AB-BA=0,</span> 这与 <span class="tex-math">AB-BA=C</span> 矛盾！故满足 <span class="tex-math">C\neq0</span> 的 <span class="tex-math">n</span> 最小为 <span class="tex-math">3</span>.</p>
</div>

## 四、（本题 20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 上有二阶连续导函数，且 <span class="tex-math">f(0)f(1)\ge0</span>. 求证： <span class="tex-math tex-display">\int_0^1\left|f'(x)\right|\,\mathrm{d}x\le 2\int_0^1|f(x)|\,\mathrm{d}x+\int_0^1\left|f''(x)\right|\,\mathrm{d}x</span></p>
<p><strong>【解答】</strong> 设 <span class="tex-math">M=\max\limits_{x\in[0,1]}\left|f'(x)\right|=\left|f'(x_1)\right|</span>，<span class="tex-math">m=\min\limits_{x\in[0,1]}\left|f'(x)\right|=\left|f'(x_0)\right|</span>，则有 <span class="tex-math tex-display">\int_0^1\left|f''(x)\right|\,\mathrm{d}x\ge\left|\int_{x_0}^{x_1}f''(x)\,\mathrm{d}x\right|=\left|f'(x_1)-f'(x_0)\right|\ge M-m</span> 另一方面，有 <span class="tex-math">\displaystyle\int_0^1\left|f'(x)\right|\,\mathrm{d}x\le M\int_0^1\,\mathrm{d}x=M</span>. 故，只需证明 <span class="tex-math">\displaystyle m\le 2\int_0^1|f(x)|\,\mathrm{d}x</span>.</p>
<p>若 <span class="tex-math">f'(x)</span> 在 <span class="tex-math">[0,1]</span> 中有零点，则 <span class="tex-math">m=0</span>. 此时（2）显然成立. 现在假设 <span class="tex-math">f'(x)</span> 在 <span class="tex-math">[0,1]</span> 上无零点，不妨设 <span class="tex-math">f'(x)&gt;0</span>，因而 <span class="tex-math">f(x)</span> 严格递增. 下面分两种情形讨论.</p>
<p><strong>情形 1</strong><span class="tex-math">f(0)\ge0</span>. 此时 <span class="tex-math">f(x)\ge0\ (x\in[0,1])</span>. 由 <span class="tex-math">f'(x)=\left|f'(x)\right|\ge m</span>，得 <span class="tex-math tex-display">\begin{aligned}
\int_0^1|f(x)|\,\mathrm{d}x&amp;=\int_0^1f(x)\,\mathrm{d}x=\int_0^1(f(x)-f(0))\,\mathrm{d}x+f(0)\\
&amp;\ge\int_0^1(f(x)-f(0))\,\mathrm{d}x=\int_0^1f'(\xi)x\,\mathrm{d}x\ge\int_0^1mx\,\mathrm{d}x=\frac12m
\end{aligned}</span> 故，（2）成立.</p>
<p><strong>情形 2</strong><span class="tex-math">f(0)&lt;0</span>. 此时有 <span class="tex-math">f(1)\le0</span>，根据 <span class="tex-math">f</span> 的递增性，有 <span class="tex-math">f(x)\le0\ (x\in[0,1])</span> <span class="tex-math tex-display">\begin{aligned}
\int_0^1|f(x)|\,\mathrm{d}x&amp;=-\int_0^1f(x)\,\mathrm{d}x=\int_0^1(f(1)-f(x))\,\mathrm{d}x-f(1)\\
&amp;\ge\int_0^1|f(1)-f(x)|\,\mathrm{d}x=\int_0^1\left|f'(\xi)\right|(1-x)\,\mathrm{d}x\ge\int_0^1m(1-x)\,\mathrm{d}x=\frac12m
\end{aligned}</span> 此时，（2）也成立. 注：由 <span class="tex-math">f(0)f(1)\ge0</span>，可不妨设 <span class="tex-math">f(x)\ge0</span>，<span class="tex-math">x\in[0,1]</span>. 可只考虑情形 1.</p>
</div>

## 五、（本题 10 分）（抽象代数）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">G</span> 为群，且满足：<span class="tex-math">\forall x,y\in G</span>，<span class="tex-math">(xy)^2=(yx)^2</span>. 证明：<span class="tex-math">\forall x,y\in G</span>，元素 <span class="tex-math">xyx^{-1}y^{-1}</span> 的阶不超过 <span class="tex-math">2</span>.</p>
<p><strong>【解答】</strong> 先证 <span class="tex-math">x^2y=yx^2</span>. 事实上有 <span class="tex-math">x^2y=((xy^{-1})y)^2y=(y(xy^{-1}))^2y=yxy^{-1}yx=yx^2</span>.</p>
<p>再证 <span class="tex-math">x^{-1}y^{-1}x=xy^{-1}x^{-1}</span>，这可由 <span class="tex-math">x^{-1}y^{-1}x=x(x^{-1})^2y^{-1}x=xy^{-1}(x^{-1})^2x=xy^{-1}x^{-1}</span> 看出.</p>
<p>最后验证 <span class="tex-math">(xyx^{-1}y^{-1})^2=e</span>. 这是因为 <span class="tex-math tex-display">\begin{aligned}
&amp;(xyx^{-1}y^{-1})^2=xy(x^{-1}y^{-1}x)yx^{-1}y^{-1}=xy(xy^{-1}x^{-1})yx^{-1}y^{-1}\\
&amp;=(xyx)(y^{-1}x^{-1}y)x^{-1}y^{-1}=xyx(yx^{-1}y^{-1})x^{-1}y^{-1}=(xy)^2(x^{-1}y^{-1})^2=(xy)^2(xy)^{-2}=e
\end{aligned}</span> 证毕.</p>
</div>

## 六、（本题 10 分）（实变函数）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">E\subset\mathbb{R}^n</span> 为可测集满足 <span class="tex-math">m(E)&lt;\infty</span>. 设 <span class="tex-math">f,f_k\in L^2(E)</span>，在 <span class="tex-math">E</span> 上几乎处处有 <span class="tex-math">f_k\to f</span>，且 <span class="tex-math tex-display">\limsup_{k\to\infty}\int_E\left|f_k(t)\right|^2\,\mathrm{d}t\le\int_E|f(t)|^2\,\mathrm{d}t&lt;\infty</span> 求证： <span class="tex-math tex-display">\lim_{k\to\infty}\int_E\left|f_k(t)-f(t)\right|^2\,\mathrm{d}t=0</span></p>
<p><strong>【解答】</strong> 先证任取 <span class="tex-math">F\subset E</span> 有 <span class="tex-math tex-display">\lim_{k\to\infty}\int_F\left|f_k(t)\right|^2\,\mathrm{d}t=\int_F|f(t)|^2\,\mathrm{d}t \tag{$*$}</span> 由 Fatou 引理 <span class="tex-math tex-display">\begin{aligned}
\int_F|f(t)|^2\,\mathrm{d}t&amp;=\int_F\liminf_{k\to\infty}\left|f_k(t)\right|^2\,\mathrm{d}t
\le\liminf_{k\to\infty}\int_F\left|f_k(t)\right|^2\,\mathrm{d}t\le\limsup_{k\to\infty}\int_F\left|f_k(t)\right|^2\,\mathrm{d}t\\
&amp;=\limsup_{k\to\infty}\left[\int_E\left|f_k(t)\right|^2\,\mathrm{d}t-\int_{E\setminus F}\left|f_k(t)\right|^2\,\mathrm{d}t\right]\\
&amp;\le\limsup_{k\to\infty}\int_E\left|f_k(t)\right|^2\,\mathrm{d}t-\liminf_{k\to\infty}\int_{E\setminus F}\left|f_k(t)\right|^2\,\mathrm{d}t\\
&amp;\le\int_E|f(t)|^2\,\mathrm{d}t-\int_{E\setminus F}\liminf_{k\to\infty}\left|f_k(t)\right|^2\,\mathrm{d}t\\
&amp;=\int_E|f(t)|^2\,\mathrm{d}t-\int_{E\setminus F}|f(t)|^2\,\mathrm{d}t=\int_F|f(t)|^2\,\mathrm{d}t
\end{aligned}</span> 因此（<span class="tex-math">*</span>）成立.</p>
<p>由于 <span class="tex-math">|f|^2</span> 可积，任给 <span class="tex-math">\epsilon&gt;0</span>，存在 <span class="tex-math">\delta&gt;0</span> 使得任取可测集 <span class="tex-math">F\subset E</span> 满足 <span class="tex-math">m(F)&lt;\delta</span> 时，有 <span class="tex-math tex-display">\int_F|f(t)|^2\,\mathrm{d}t&lt;\frac{\epsilon}{12} \tag{$**$}</span> 由叶果洛夫定理，存在 <span class="tex-math">E_\delta\subset E</span>，使得 <span class="tex-math">m(E\setminus E_\delta)&lt;\delta</span>，且在 <span class="tex-math">E_\delta</span> 上 <span class="tex-math">f_k</span> 一致地收敛到 <span class="tex-math">f</span>. 因此存在 <span class="tex-math">N_1</span>，任取 <span class="tex-math">k\ge N_1</span>，<span class="tex-math">t\in E_\delta</span>，有 <span class="tex-math tex-display">\left|f_k(t)-f(t)\right|\le\left[\frac{\epsilon}{3(1+m(E))}\right]^{1/2}</span> 由于 <span class="tex-math">m(E\setminus E_\delta)&lt;\delta</span>，利用（<span class="tex-math">**</span>）我们有 <span class="tex-math tex-display">\int_{E\setminus E_\delta}|f(t)|^2\,\mathrm{d}t&lt;\frac{\epsilon}{12}</span> 由（<span class="tex-math">*</span>）我们有 <span class="tex-math tex-display">\lim_{k\to\infty}\int_{E\setminus E_\delta}\left|f_k(t)\right|^2\,\mathrm{d}t=\int_{E\setminus E_\delta}|f(t)|^2\,\mathrm{d}t</span> 故存在 <span class="tex-math">N_2</span>，使得任取 <span class="tex-math">k\ge N_2</span> 有 <span class="tex-math tex-display">\int_{E\setminus E_\delta}\left|f_k(t)\right|^2\,\mathrm{d}t&lt;\frac{\epsilon}{12}</span> 令 <span class="tex-math">N=\max(N_1,N_2)</span>，则 <span class="tex-math">k\ge N</span> 当，有 <span class="tex-math tex-display">\begin{aligned}
&amp;\int_E\left|f_k(t)-f(t)\right|^2\,\mathrm{d}t=\int_{E_\delta}\left|f_k(t)-f(t)\right|^2\,\mathrm{d}t+\int_{E\setminus E_\delta}\left|f_k(t)-f(t)\right|^2\,\mathrm{d}t\\
&amp;\le\frac{\epsilon}{3(1+m(E))}m(E_\delta)+4\int_{E\setminus E_\delta}\left|f_k(t)\right|^2\,\mathrm{d}t+4\int_{E\setminus E_\delta}|f(t)|^2\,\mathrm{d}t\\
&amp;&lt;\frac{\epsilon}{3}+\frac{\epsilon}{3}+\frac{\epsilon}{3}=\epsilon
\end{aligned}</span></p>
</div>

## 七、（本题 10 分）（微分几何）

<div class="exam-body" v-pre>
<p>已知椭圆柱面 <span class="tex-math">S</span>： <span class="tex-math tex-display">r(u,v)=\{a\cos u,b\sin u,v\},\quad -\pi\le u\le\pi,\quad -\infty&lt;v&lt;+\infty</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">S</span> 上任意测地线的方程；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">a=b</span>. 取 <span class="tex-math tex-display">P=(a,0,0),\ Q=(a\cos u_0,a\sin u_0,v_0)\ (-\pi&lt;u_0&lt;\pi,\ -\infty&lt;v_0&lt;+\infty).</span> 写出 <span class="tex-math">S</span> 上连接 <span class="tex-math">P,Q</span> 两点的最短曲线的方程.</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 求 <span class="tex-math">S</span> 上任意测地线的方程</p>
<p><strong>【思路一】</strong><span class="tex-math">\mathbf r_u=\{-a\sin u,b\cos u,0\}</span>，<span class="tex-math">\mathbf r_v=\{0,0,1\}</span>.</p>
<p>所以，<span class="tex-math">S</span> 的单位法向量为 <span class="tex-math tex-display">\begin{aligned}
\mathbf n&amp;=\frac{\mathbf r_u\times\mathbf r_v}{\left|\mathbf r_u\times\mathbf r_v\right|}\\
&amp;=\left(a^2\sin^2u+b^2\cos^2u\right)^{-\frac12}\{b\cos u,a\sin u,0\}
\end{aligned} \tag{1}</span> 设 <span class="tex-math">\gamma</span> 是 <span class="tex-math">S</span> 上的任意测地线，其曲纹坐标参数方程暂设为 <span class="tex-math tex-display">u=u(t),\quad v=v(t),\quad t\in\mathbb{R}\tag{2}</span> 首先，由于任意曲面上的直线（如果存在的话）都是测地线，<span class="tex-math">S</span> 上的直母线（即 <span class="tex-math">u=</span> 常数）均为测地线. 于是只需求满足条件 <span class="tex-math">u'(t)\neq0</span> 的测地线. 此时，可作 <span class="tex-math">\gamma</span> 的参数变换使得它可以用显式函数 <span class="tex-math">v=f(u)\ (u\in[-\pi,\pi])</span> 来表示. 于是，<span class="tex-math">\gamma</span> 的向量式参数方程化为 <span class="tex-math tex-display">\mathbf r(u)=\{a\cos u,b\sin u,f(u)\},\quad u\in[-\pi,\pi] \tag{3}</span> 关于参数 <span class="tex-math">u</span> 求导，得 <span class="tex-math tex-display">\begin{aligned}
\mathbf r'(u)&amp;=\left\{-a\sin u,b\cos u,f'(u)\right\},\\
\mathbf r''(u)&amp;=\left\{-a\cos u,-b\sin u,f''(u)\right\}
\end{aligned} \tag{4}</span> 所以，<span class="tex-math">\gamma</span> 的单位切向量为 <span class="tex-math tex-display">\begin{aligned}
\mathbf T(u)&amp;=\left|\mathbf r'(u)\right|^{-1}\mathbf r'(u)\\
&amp;=\left|\mathbf r'\right|^{-1}\left\{-a\sin u,b\cos u,f'(u)\right\}
\end{aligned} \tag{5}</span> 如果 <span class="tex-math">s</span> 是曲线 <span class="tex-math">\gamma</span> 的弧长，则有 <span class="tex-math">\dfrac{\,\mathrm{d}s}{\,\mathrm{d}u}=\left|\mathbf r'(u)\right|</span>. 于是曲率向量为 <span class="tex-math tex-display">\begin{aligned}
\frac{\mathrm d\mathbf T}{\,\mathrm{d}s}&amp;=\frac{\mathrm d\mathbf T}{\,\mathrm{d}t}\cdot\frac{\,\mathrm{d}t}{\,\mathrm{d}s}=\left(\mathbf r''\left|\mathbf r'(u)\right|^{-1}+\mathbf r'\frac{\mathrm d}{\mathrm dt}\left(\left|\mathbf r'\right|^{-1}\right)\right)\frac{\,\mathrm{d}t}{\,\mathrm{d}s}\\
&amp;=\mathbf r''\left|\mathbf r'\right|^{-2}-\mathbf r'\left|\mathbf r'\right|^{-3}\cdot\left|\mathbf r'\right|'
\end{aligned} \tag{6}</span> 因此，曲线 <span class="tex-math">\gamma</span> 在曲面 <span class="tex-math">S</span> 上的测地曲率为 <span class="tex-math tex-display">\kappa_g=\left(\frac{\mathrm d\mathbf T}{\,\mathrm{d}s},\mathbf n,\mathbf T\right)=\left|\mathbf r'\right|^{-2}\left(\mathbf r'',\mathbf n,\mathbf T\right)</span> 所以，<span class="tex-math">\gamma</span> 是测地线当且仅当 <span class="tex-math">\left(\mathbf r'',\mathbf n,\mathbf T\right)\equiv0</span>. 再由（1），（4）和（5），此式等价于 <span class="tex-math tex-display">\begin{vmatrix}
-a\cos u&amp;-b\sin u&amp;f''(u)\\
b\cos u&amp;a\sin u&amp;0\\
-a\sin u&amp;b\cos u&amp;f'(u)
\end{vmatrix}\equiv0</span> 上式等价于 <span class="tex-math tex-display">f''\left(a^2\sin^2u+b^2\cos^2u\right)=f'\left(a^2-b^2\right)\sin u\cos u \tag{12}</span> 1) <span class="tex-math">f'\equiv0</span>，则 <span class="tex-math">v=f(u)\equiv c</span> 是常数，曲线 <span class="tex-math">\gamma</span> 是 <span class="tex-math">S</span> 上的正截线，即椭圆 <span class="tex-math tex-display">\frac{x^2}{a^2}+\frac{y^2}{b^2}=1,\quad z=c</span> 2) <span class="tex-math">f'\neq0</span>，则（7）等价于微分方程 <span class="tex-math tex-display">\begin{aligned}
\left(\log\left|f'\right|\right)'&amp;=\frac{f''}{f'}=\frac{\left(a^2-b^2\right)\sin u\cos u}{a^2\sin^2u+b^2\cos^2u}=\frac12\cdot\frac{\left(a^2-b^2\right)\left(\sin^2u\right)'}{\left(a^2-b^2\right)\sin^2u+b^2}\\
&amp;=\left(\log\left(a^2\sin^2u+b^2\cos^2u\right)^{\frac12}\right)'
\end{aligned}</span> 两边关于 <span class="tex-math">u</span> 进行积分，得 <span class="tex-math tex-display">f'=c\left(a^2\sin^2u+b^2\cos^2u\right)^{\frac12},\quad 0\neq c\in\mathbb{R}.</span> 再积分即得 <span class="tex-math tex-display">f=c\int\left(a^2\sin^2u+b^2\cos^2u\right)^{\frac12}\,\mathrm{d}u,\quad 0\neq c\in\mathbb{R}\tag{13}</span> 所以，<span class="tex-math">S</span> 上的测地线为如下三类曲线：</p>
<p>(i) <span class="tex-math">S</span> 上的直母线（<span class="tex-math">v=</span> 常数）；</p>
<p>(ii) <span class="tex-math">S</span> 上的横截椭圆（<span class="tex-math">u=</span> 常数）；</p>
<p>(iii) 曲线（3），其中函数 <span class="tex-math">f</span> 由（8）确定.</p>
<p><strong>【思路二】</strong>把椭圆柱面沿一条直母线剪开展为平面上的一个带形区域： <span class="tex-math tex-display">s_1&lt;s&lt;s_2,\quad -\infty&lt;v&lt;+\infty</span> 其中 <span class="tex-math">s=s(u)</span> 是椭圆 <span class="tex-math tex-display">\mathbf r(u)=\{a\cos u,b\sin u,0\},\quad -\pi\le u\le\pi</span> 的弧长函数.</p>
<p>因为把柱面展开为平面对应的变换保持曲面上曲线的弧长不变，而保长变换（即等距）把测地线变为测地线，所以已知椭圆柱面上的测地线对应于上述带形区域中的测地线即直线.</p>
<p>根据平面上直线的方程，带形区域中直线方程为 <span class="tex-math tex-display">As+Bv+C=0</span> 另一方面，由弧长微分公式知： <span class="tex-math tex-display">\,\mathrm{d}s=\left|\mathbf r'(u)\right|\,\mathrm{d}u=\left(a^2\sin^2u+b^2\cos^2u\right)^{\frac12}\,\mathrm{d}u</span> 故得 <span class="tex-math tex-display">s=\int\left(a^2\sin^2u+b^2\cos^2u\right)^{\frac12}\,\mathrm{d}u</span> 所以，已知椭球面上所求的测地线方程为 <span class="tex-math tex-display">A\int\left(a^2\sin^2u+b^2\cos^2u\right)^{\frac12}\,\mathrm{d}u+Bv+C=0,</span> <span class="tex-math">A,B</span> 不全为 <span class="tex-math">0</span>.</p>
<p>i) 如果 <span class="tex-math">A=0</span>，则有 <span class="tex-math">v=</span> 常数，对应椭圆柱面上的横截椭圆；</p>
<p>ii) 如果 <span class="tex-math">B=0</span>，则有 <span class="tex-math">\displaystyle\int\left(a^2\sin^2u+b^2\cos^2u\right)^{\frac12}\,\mathrm{d}u=</span> 常数；</p>
<p>iii) 如果 <span class="tex-math">A\neq0</span>，<span class="tex-math">B\neq0</span>，则有 <span class="tex-math tex-display">v\equiv f(u)=c\int\left(a^2\sin^2u+b^2\cos^2u\right)^{\frac12}\,\mathrm{d}u,\quad c\neq0</span> (2) 由于 <span class="tex-math">b=a</span>，由（8）确定的测地线方程（3）简化为 <span class="tex-math tex-display">\mathbf r(u)=\left\{a\cos u,a\sin u,c_1u+c_2\right\},\quad c_1,c_2\in\mathbb{R},\ c_1\neq0 \tag{9}</span> 因此，对于给定的点 <span class="tex-math">Q\left(a\cos u_0,a\sin u_0,v_0\right)</span></p>
<p>i) 如果 <span class="tex-math">u_0=0</span>，则所求的最短曲线为连接 <span class="tex-math">P,Q</span> 的直母线段：<span class="tex-math">0\le v\le v_0</span>；</p>
<p>ii) 如果 <span class="tex-math">u_0=0</span>（原文如此），则所求的最短曲线为连接 <span class="tex-math">P,Q</span> 的正截椭圆劣弧段： <span class="tex-math">u_0\le u\le0</span>（如果 <span class="tex-math">u_0&lt;0</span>）或 <span class="tex-math">0\le u\le u_0</span>（如果 <span class="tex-math">u_0&gt;0</span>）；</p>
<p>iii) 如果 <span class="tex-math">u_0\neq0</span>，<span class="tex-math">v_0\neq0</span>，则当测地线通过点 <span class="tex-math">P</span> 时，可设 <span class="tex-math">c_2=0</span>. 再令 <span class="tex-math">c_1u_0=v_0</span> 得 <span class="tex-math">c_1=u_0^{-1}v_0</span>. 从而所求的最短曲线方程为 <span class="tex-math">\mathbf r(u)=\left\{a\cos u,a\sin u,\left(u_0^{-1}v_0\right)u\right\}</span>，其中当 <span class="tex-math">u_0&lt;0</span> 时，<span class="tex-math">u\in\left[u_0,0\right]</span>；当 <span class="tex-math">u_0&gt;0</span> 时，<span class="tex-math">u\in\left[0,u_0\right]</span>.</p>
</div>

## 八、（本题 10 分）（数值分析）

<div class="exam-body" v-pre>
<p>推导求解线性方程组的共梯度法（原文如此）的计算格式，并证明该格式经有限步迭代后收敛.</p>
<p><strong>【解答】</strong> 考虑 <span class="tex-math">n</span> 阶线性方程组 <span class="tex-math">Ax=b</span>，这里 <span class="tex-math">A</span> 为 <span class="tex-math">n</span> 阶实对称正定方阵，<span class="tex-math">b</span> 为 <span class="tex-math">n</span> 维列向量. 求解该方程组等价于求二次函数 <span class="tex-math">f(x):=\dfrac12x^TAx-b^Tx</span> 的最小值. 迭代法求解该问题的一般格式为： <span class="tex-math tex-display">x_{i+1}=x_i+\alpha_i\mathbf d_i,\quad i=0,1,2,\dots</span> 其中 <span class="tex-math">x_0</span> 为给定初值，<span class="tex-math">x_i</span> 是 <span class="tex-math">x</span> 的第 <span class="tex-math">i</span> 步迭代值，<span class="tex-math">\mathbf d_i</span> 是第 <span class="tex-math">i</span> 步前进方向，<span class="tex-math">\alpha_i</span> 为步长. 选取 <span class="tex-math">\alpha_i</span> 使得 <span class="tex-math">f\left(x_i+\alpha_i\mathbf d_i\right)</span> 达到最下，易得 <span class="tex-math tex-display">\alpha_i=\frac{\mathbf d_i^T\mathbf r_i}{\mathbf d_i^TA\mathbf d_i}</span> 其中 <span class="tex-math">\mathbf r_i=b-Ax_i</span> 为残差. 显然残差满足递推关系 <span class="tex-math tex-display">\mathbf r_{i+1}=b-A\left(x_i+\alpha_i\mathbf d_i\right)=\mathbf r_i-\alpha_iA\mathbf d_i</span> 在共扼梯度法中，我们要求迭代方向彼此 <span class="tex-math">A</span>-正交，即 <span class="tex-math">\mathbf d_i^TA\mathbf d_j=0</span>，<span class="tex-math">i\neq j</span>，并且 <span class="tex-math">\mathbf r_i</span> 与 <span class="tex-math">\mathbf r_j\,(i\neq j)</span> 彼此正交，因此，可以构造共轭方向 <span class="tex-math">\mathbf d_i</span> 如下： <span class="tex-math tex-display">\mathbf d_0=\mathbf r_0,\quad \mathbf d_{i+1}=\mathbf r_{i+1}+\beta_{i+1}\mathbf d_i,\quad i=0,1,2,\dots</span> 由 <span class="tex-math">\mathbf d_i</span> 与 <span class="tex-math">\mathbf d_{i+1}</span> <span class="tex-math">A</span>-正交得 <span class="tex-math tex-display">\mathbf d_i^TA\mathbf d_{i+1}=\mathbf d_i^TA\left(\mathbf r_{i+1}+\beta_{i+1}\mathbf d_i\right)=0,\quad i=0,1,2,\dots</span> 故 <span class="tex-math">\beta_{i+1}=-\dfrac{\mathbf d_i^TA\mathbf r_{i+1}}{\mathbf d_i^TA\mathbf d_i}</span>. 由于 <span class="tex-math tex-display">\mathbf d_i^TA\mathbf r_{i+1}=\mathbf r_{i+1}^TA\mathbf d_i=\frac{1}{\alpha_i}\mathbf r_{i+1}^T\left(\mathbf r_i-\mathbf r_{i+1}\right)=-\frac{1}{\alpha_i}\mathbf r_{i+1}^T\mathbf r_{i+1}</span> 以及 <span class="tex-math">\mathbf d_i^T\mathbf r_i=\left(\mathbf r_i+\beta_i\mathbf d_{i-1}\right)^T\mathbf r_i=\mathbf r_i^T\mathbf r_i</span>，其中用到了 <span class="tex-math">\mathbf d_{i-1}^T\mathbf r_i=0</span>. 将以上两式代入 <span class="tex-math">\beta_{i+1}</span> 的表达式即可得 <span class="tex-math tex-display">\beta_{i+1}=\frac{\mathbf r_{i+1}^T\mathbf r_{i+1}}{\mathbf r_i^T\mathbf r_i}</span> 于是求解线性方程组 <span class="tex-math">Ax=b</span> 的共扼梯度法如下： <span class="tex-math tex-display">\begin{gathered}
\mathbf d_0=\mathbf r_0=b-Ax_0,\quad \alpha_i=\frac{\mathbf r_i^T\mathbf r_i}{\mathbf d_i^TA\mathbf d_i}\\
x_{i+1}=x_i+\alpha_i\mathbf d_i,\quad \mathbf r_{i+1}=\mathbf r_i-\alpha_iA\mathbf d_i\\
\beta_{i+1}=\frac{\mathbf r_{i+1}^T\mathbf r_{i+1}}{\mathbf r_i^T\mathbf r_i},\quad \mathbf d_{i+1}=\mathbf r_{i+1}+\beta_{i+1}\mathbf d_i
\end{gathered}</span> <span class="tex-math">i=0,1,2,\dots,n</span></p>
<p>下面证明，共梯度法最多在 <span class="tex-math">n</span> 步得到解的精确值.</p>
<p>实际上，由 <span class="tex-math">Ax_{i+1}=Ax_i+\alpha_iA\mathbf d_i</span>；有， <span class="tex-math tex-display">Ax_n=Ax_0+\alpha_1A\mathbf d_1+\dots+\alpha_{n-1}A\mathbf d_{n-1}</span> 这样 <span class="tex-math tex-display">\mathbf d_i^T\left(Ax_n-\mathbf b\right)=\mathbf d_i^T\left(Ax_0-\mathbf b\right)+\alpha_i\mathbf d_i^TA\mathbf d_i,\quad i=0,1,\dots,n-1</span> 下面我们说明上式右边为零. 实际上， <span class="tex-math tex-display">\begin{aligned}
&amp;\alpha_i\mathbf d_i^TA\mathbf d_i=\mathbf d_i^T\left(b-Ax^i\right)=\mathbf d_i^T\left(b-Ax_0\right)+\sum_{k=1}^{i}\mathbf d_i^T\left(Ax_{k-1}-Ax_k\right)\\
&amp;=\mathbf d_i^T\left(b-Ax_0\right)-\sum_{k=1}^{i}\alpha_{k-1}\mathbf d_i^TA\mathbf d_{k-1}=\mathbf d_i^T\left(b-Ax_0\right)
\end{aligned}</span> 也就是说，<span class="tex-math">Ax_n-b</span> 与所有 <span class="tex-math">\mathbf d_i</span> 正交，<span class="tex-math">i=0,1,\dots,n-1</span>. 从而 <span class="tex-math">Ax_n=b</span>.</p>
</div>

## 九、（本题 10 分）（复变函数）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(z)</span> 在单位圆 <span class="tex-math">|z|&lt;1</span> 内解析，在其边界上连续. 若在 <span class="tex-math">|z|=1</span> 上 <span class="tex-math">|f(z)|=1</span>. 证明 <span class="tex-math">f(z)</span> 为有理函数.</p>
<p><strong>【解答】</strong> 因函数 <span class="tex-math">f(z)</span> 在单位圆 <span class="tex-math">|z|&lt;1</span> 内解析，在 <span class="tex-math">|z|=1</span> 上 <span class="tex-math">|f(z)|=1</span>，则 <span class="tex-math">f(z)</span> 在单位圆 <span class="tex-math">|z|&lt;1</span> 内的零点只有有限多个，设为 <span class="tex-math">z_1,z_2,\dots,z_n</span>（<span class="tex-math">k</span> 重零点算 <span class="tex-math">k</span> 个单零点）.</p>
<p>做变换 <span class="tex-math">f_k(z)=\mathrm{e}^{\mathrm{i}\alpha_k}\dfrac{z-z_k}{1-\bar z_kz}\ (1\le k\le n)</span>，<span class="tex-math">\alpha_k</span> 为实数，则 <span class="tex-math">f_k(z)</span> 把 <span class="tex-math">|z|&lt;1</span> 保形映射为 <span class="tex-math">\left|f_k(z)\right|&lt;1</span>，且当 <span class="tex-math">|z|=1</span> 时，<span class="tex-math">|f(z)|=1</span>，<span class="tex-math">f_k\left(z_k\right)=0\ (1\le k\le n)</span>. 作函数 <span class="tex-math tex-display">F(z)=\Pi_{k=1}^nf_k^{-1}(z)f(z)=f(z)\mathrm{e}^{-\mathrm{i}\alpha}\Pi_{k=1}^n\frac{1-\bar z_kz}{z-z_k}</span> 其中 <span class="tex-math">\alpha=\sum\limits_{k=1}^n\alpha_k</span>. 则函数 <span class="tex-math">F(z)</span> 在单位圆 <span class="tex-math">|z|&lt;1</span> 内解析，没有零点，在 <span class="tex-math">|z|=1</span> 上 <span class="tex-math">|F(z)|=1</span>.</p>
<p>由解析函数的最大最小模原理，在在 <span class="tex-math">|z|\le1</span> 上 <span class="tex-math">F(z)=C</span>（常数），且 <span class="tex-math">|C|=1</span>. 于是 <span class="tex-math tex-display">f(z)=C\mathrm{e}^{\mathrm{i}\alpha}\Pi_{k=1}^n\frac{z-z_k}{1-\bar z_kz}=C'\Pi_{k=1}^n\frac{z-z_k}{1-\bar z_kz}</span> 为有理函数.</p>
</div>

## 十、（本题 10 分）（概率统计）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">X_1,X_2,\cdots,X_n</span> 是独立同分布的随机变量，其有共同的分布函数 <span class="tex-math">F(x)</span> 和密度函数 <span class="tex-math">f(x)</span>. 现对随机变量 <span class="tex-math">X_1,X_2,\cdots,X_n</span> 按大小顺序重新排列为 <span class="tex-math">X_{n1}\le X_{n2}\le\cdots\le X_{nn}</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求随机变量 <span class="tex-math">(X_{n1},X_{nn})</span> 的联合概率密度函数 <span class="tex-math">f_{1n}(x,y)</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>如果 <span class="tex-math">X_i\ (i=1,2,\cdots,n)</span> 服从区间 <span class="tex-math">[0,1]</span> 上的均匀分布，求随机变量 <span class="tex-math">U=X_{nn}+X_{n1}</span> 的密度函数 <span class="tex-math">f_U(u)</span>.</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 记 <span class="tex-math">\left(X_{n1},X_{nn}\right)</span> 的联合分布函数为 <span class="tex-math">F_{X_{n1}X_{nn}}(x,y)</span>，若 <span class="tex-math">x&lt;y</span>，则 <span class="tex-math tex-display">\begin{aligned}
F_{X_{n1}X_{nn}}(x,y)&amp;=P\left(X_{n1}\le x,X_{nn}\le y\right)=P\left(X_{nn}\le y\right)-P\left(X_{n1}&gt;x,X_{nn}\le y\right)\\
&amp;=P\left(X_1\le y,X_2\le y,\cdots,X_n\le y\right)-P\left(x&lt;X_1\le y,x&lt;X_2\le y,\cdots,x&lt;X_n\le y\right)\\
&amp;=[F(y)]^n-[F(y)-F(x)]^n
\end{aligned}</span> 若 <span class="tex-math">x\ge y</span>，则 <span class="tex-math tex-display">F_{X_{n1}X_{nn}}(x,y)=P\left(X_{n1}\le x,X_{nn}\le y\right)=P\left(X_{nn}\le y\right)=[F(y)]^n</span> 故 <span class="tex-math">\left(X_{n1},X_{nn}\right)</span> 的联合密度函数为 <span class="tex-math tex-display">f_{1n}(x,y)=\begin{cases}
n(n-1)[F(y)-F(x)]^{n-2}f(x)f(y), &amp; x&lt;y\\
0, &amp; \text{其他}
\end{cases}</span> (2) 由于 <span class="tex-math">X_i</span> 服从区间 <span class="tex-math">[0,1]</span> 上的均匀分布，所以 <span class="tex-math tex-display">f(x)=\begin{cases}1, &amp; 0&lt;x&lt;1\\ 0, &amp; \text{其他}\end{cases},\qquad
F(x)=\begin{cases}0, &amp; x\le0\\ x, &amp; 0&lt;x&lt;1\\ 1, &amp; x\ge1\end{cases}</span> 于是由 (1) 得的联合密度函数为 <span class="tex-math tex-display">f_{1n}(x,y)=\begin{cases}
n(n-1)(y-x)^{n-2}, &amp; 0&lt;x&lt;y&lt;1\\
0, &amp; \text{其他}
\end{cases}</span> <strong>【思路一】</strong>记 <span class="tex-math">v=x_{nn}-x_{n1}</span>，则 <span class="tex-math tex-display">\begin{cases}
u=x_{nn}+x_{n1}\\
v=x_{nn}-x_{n1}
\end{cases}
\Leftrightarrow
\begin{cases}
x_{n1}=\dfrac{u-v}{2}\\[2mm]
x_{nn}=\dfrac{u+v}{2}
\end{cases},</span> 该变换雅可比行列式 <span class="tex-math">J=\dfrac{\partial\left(x_{n1},x_{nn}\right)}{\partial(u,v)}=\dfrac12</span>，则由 <span class="tex-math">\left(X_{n1},X_{nn}\right)</span> 的联合密度得 <span class="tex-math">(U,V)</span> 的联合密度为 <span class="tex-math tex-display">\begin{aligned}
f_{UV}(u,v)&amp;=f_{1n}\left(\frac{u-v}{2},\frac{u+v}{2}\right)|J|\\
&amp;=\begin{cases}
\dfrac{n(n-1)}{2}v^{n-2}, &amp; 0&lt;v&lt;1,\ 0&lt;u-v&lt;2,\ 0&lt;u+v&lt;2\\
0, &amp; \text{其他}
\end{cases}
\end{aligned}</span> 则 <span class="tex-math">U=X_{nn}+X_{n1}</span> 的密度函数 <span class="tex-math tex-display">f_U(u)=\int_{-\infty}^{\infty}f_{UV}(u,v)\,\mathrm{d}v=
\begin{cases}
\dfrac{n(n-1)}{2}\displaystyle\int_0^uv^{n-2}dv=\frac n2u^{n-1}, &amp; 0&lt;u&lt;1\\[3mm]
\dfrac{n(n-1)}{2}\displaystyle\int_0^{2-u}v^{n-2}dv=\frac n2(2-u)^{n-1}, &amp; 1&lt;u&lt;2\\[3mm]
0, &amp; \text{其他}
\end{cases}</span> <strong>【思路二】</strong>求 <span class="tex-math">U</span> 的分布函数 <span class="tex-math">F_U(u)</span>. 显然 <span class="tex-math">U</span> 的取值范围是 <span class="tex-math">[0,2]</span>. 所以，当 <span class="tex-math">u\le0</span> 时， <span class="tex-math tex-display">F_U(u)=P(U\le u)=0;</span> 当 <span class="tex-math">u\ge2</span> 时，<span class="tex-math">F_U(u)=1</span>；当 <span class="tex-math">0&lt;u&lt;1</span> 时， <span class="tex-math tex-display">\begin{aligned}
F_U(u)&amp;=P(U\le u)=\iint_{x+y\le u}f_{1n}(x,y)\,\mathrm{d}x\,\mathrm{d}y\\
&amp;=\int_0^{u/2}\,\mathrm{d}x\int_x^{u-x}n(n-1)(y-x)^{n-2}\,\mathrm{d}y=\frac12u^n
\end{aligned}</span> 当 <span class="tex-math">1&lt;u&lt;2</span> 时， <span class="tex-math tex-display">\begin{aligned}
F_U(u)&amp;=P(U\le u)=\iint_{x+y\le u}f_{1n}(x,y)\,\mathrm{d}x\,\mathrm{d}y\\
&amp;=\int_0^{u-1}\,\mathrm{d}x\int_x^1n(n-1)(y-x)^{n-2}\,\mathrm{d}y+\int_{u-1}^{u/2}\,\mathrm{d}x\int_x^{u-x}n(n-1)(y-x)^{n-2}\,\mathrm{d}y\\
&amp;=1-\frac12(2-u)^n
\end{aligned}</span> 故 <span class="tex-math">U=X_{nn}+X_{n1}</span> 的密度函数 <span class="tex-math tex-display">f_U(u)=\begin{cases}
nu^{n-1}/2, &amp; 0&lt;u&lt;1\\
n(2-u)^{n-1}/2, &amp; 1&lt;u&lt;2\\
0, &amp; \text{其他}
\end{cases}</span></p>
</div>
