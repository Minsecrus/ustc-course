---
title: "第 7 届全国大学生数学竞赛决赛（非数学类）试卷及参考解答"
---

# 第 7 届全国大学生数学竞赛决赛（非数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-07-final-nonmath) / [答案](/math/cmc/cmc-07-final-nonmath-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-07-final-nonmath-with-answers.pdf) · [⬇️ 下载 PDF（84 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-07-final-nonmath-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-07-final-nonmath/cmc-07-final-nonmath.tex) · [🗂️ 原合集（第 76 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 393-396 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、填空题（共 5 小题，每小题 6 分，共 30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>微分方程 <span class="tex-math">y''-(y')^3=0</span> 的通解是<span class="blank"></span>.</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">y'=p</span>，则 <span class="tex-math">y''=p'=p^3</span>，这是可分离变量的微分方程，有 <span class="tex-math">\dfrac{\mathrm{d}p}{p^3}=\mathrm{d}x</span>，积分得到 <span class="tex-math">-\dfrac12p^{-2}=x-C_1</span>，即 <span class="tex-math">p=y'=\dfrac{\pm1}{\sqrt{2(C_1-x)}}</span>，积分得 <span class="tex-math">y=C_2\pm\sqrt{2(C_1-x)}</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">D: 1\le x^2+y^2\le 4</span>，则 <span class="tex-math">I=\displaystyle\iint_D\bigl(x+y^2\bigr)e^{-(x^2+y^2-4)}\,\mathrm{d}x\,\mathrm{d}y</span> 的值是<span class="blank"></span>.</p>
<p><strong>【解答】</strong> 利用对称性和极坐标，有 <span class="tex-math tex-display">I=4e^4\int_0^{\frac{\pi}{2}}\,\mathrm{d}\theta\int_1^2 r^2\sin^2\theta\, e^{-r^2}r\,\mathrm{d}r=\frac{\pi}{2}e^4\int_1^4 ue^{-u}\,\mathrm{d}u=\frac{\pi}{2}\bigl(2e^3-5\bigr).</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">f(t)</span> 二阶连续可导，且 <span class="tex-math">f(t)\ne 0</span>，若 <span class="tex-math">\begin{cases}x=\displaystyle\int_0^t f(s)\,\mathrm{d}s,\\ y=f(t),\end{cases}</span> 则 <span class="tex-math">\dfrac{\mathrm{d}^2y}{\mathrm{d}x^2}=\underline{\hspace{2cm}}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\mathrm{d}x=f(t)\,\mathrm{d}t</span>，<span class="tex-math">\mathrm{d}y=f'(t)\,\mathrm{d}t</span>，所以 <span class="tex-math tex-display">\frac{\mathrm{d}y}{\mathrm{d}x}=\frac{f'(t)}{f(t)},\quad \frac{\mathrm{d}^2y}{\mathrm{d}x^2}=\frac{\mathrm{d}}{\mathrm{d}t}\left(\frac{f'(t)}{f(t)}\right)\frac{\mathrm{d}t}{\mathrm{d}x}=\frac{f(t)f''(t)-f'(t)^2}{f^3(t)}.</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设 <span class="tex-math">\lambda_1,\lambda_2,\cdots,\lambda_n</span> 是 <span class="tex-math">n</span> 阶方阵 <span class="tex-math">A</span> 的特征值，<span class="tex-math">f(x)</span> 为多项式，则矩阵 <span class="tex-math">f(A)</span> 的行列式的值为<span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">|f(A)|=f(\lambda_1)f(\lambda_2)\cdots f(\lambda_n)</span>.</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>极限 <span class="tex-math">\displaystyle\lim_{n\to\infty}\bigl[n\sin(\pi n!\,e)\bigr]</span> 的值为<span class="blank"></span></p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\pi n!\,e&amp;=\pi n!\left[2+\frac{1}{2!}+\cdots\frac{1}{n!}+\frac{1}{(n+1)!}+o\left(\frac{1}{(n+1)!}\right)\right]\\
&amp;=\pi a_n+\frac{\pi}{n+1}+o\left(\frac{1}{n+1}\right)
\end{align*}</span> 其中 <span class="tex-math">a_n</span> 为整数，并且当 <span class="tex-math">n=2k</span> 时 <span class="tex-math tex-display">\begin{align*}
f(2k)&amp;=2\cdot(2k)!+\frac{(2k)!}{2!}+\frac{(2k)!}{3!}+\cdots+\frac{(2k)!}{(2k)!}\\
&amp;=2\cdot(2k)!+(2k)(2k-1)\cdot 3+\cdots+(2k)+1
\end{align*}</span> 为奇数 <span class="tex-math tex-display">\begin{align*}
f(2k+1)&amp;=2\cdot(2k+1)!+\frac{(2k+1)!}{2!}+\frac{(2k+1)!}{3!}+\cdots+\frac{(2k+1)!}{(2k+1)!}\\
&amp;=2\cdot(2k+1)!+(2k+1)(2k)\cdot 3+\cdots+(2k+1)+1
\end{align*}</span> 为偶数. 所以 <span class="tex-math tex-display">\lim_{n\to\infty}n\sin(\pi n!\,e)=\pm\lim_{n\to\infty}\left[n\sin\left(\frac{\pi}{n+1}+o\Bigl(\frac{1}{n+1}\Bigr)\right)\right]=\pm\pi.</span> 即极限不存在，如果加上绝对值则极限存在等于 <span class="tex-math">\pi</span>.</p>
</dd>
</dl>
</div>

## 二、（本题满分 14 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(u,v)</span> 在全平面上有连续的偏导数，证明：曲面 <span class="tex-math">f\left(\dfrac{x-a}{z-c},\dfrac{y-b}{z-c}\right)=0</span> 的所有切平面都交于点 <span class="tex-math">(a,b,c)</span>.</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">F(x,y,z)=f\left(\dfrac{x-a}{z-c},\dfrac{y-b}{z-c}\right)</span>，则 <span class="tex-math tex-display">(F_x,F_y,F_z)=\left(\frac{f_1}{z-c},\frac{f_2}{z-c},\frac{-(x-a)f_1-(y-b)f_2}{(z-c)^2}\right)</span> 取曲面的法向量 <span class="tex-math tex-display">\vec{n}=\bigl((z-c)f_1,\ (z-c)f_2,\ -(x-a)f_1-(y-b)f_2\bigr).</span> 记 <span class="tex-math">(x,y,z)</span> 为曲面上的点，<span class="tex-math">(X,Y,Z)</span> 为切面上的点，则曲面上过点 <span class="tex-math">(x,y,z)</span> 的切平面方程为 <span class="tex-math tex-display">\begin{gathered}
\bigl[(z-c)f_1\bigr](X-c)\text{（原文如此）}+\bigl[(z-c)f_2\bigr](Y-y)\\
-\bigl[(x-a)f_1+(y-b)f_2\bigr](Z-z)=0
\end{gathered}</span> 容易验证，对任意 <span class="tex-math">(x,y,z)\ (z\ne c)</span>，<span class="tex-math">(X,Y,Z)=(a,b,c)</span> 都满足上述切平面方程.</p>
</div>

## 三、（本题满分 14 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,b]</span> 上连续，证明： <span class="tex-math tex-display">2\int_a^b f(x)\left(\int_x^b f(t)\,\mathrm{d}t\right)\,\mathrm{d}x=\left(\int_a^b f(x)\,\mathrm{d}x\right)^2.</span></p>
<p><strong>【解答】</strong> 由 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,b]</span> 上连续，知 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,b]</span> 上可积.</p>
<p>令 <span class="tex-math">F(x)=\displaystyle\int_x^b f(t)\,\mathrm{d}t</span>，则 <span class="tex-math">F'(x)=-f(x)</span>. 由此， <span class="tex-math tex-display">\begin{align*}
2\int_a^b f(x)\left(\int_x^b f(t)\,\mathrm{d}t\right)\,\mathrm{d}x&amp;=2\int_a^b f(x)F(x)\,\mathrm{d}x=-2\int_a^b F(x)F'(x)\,\mathrm{d}x=-2\int_a^b F(x)\,\mathrm{d}F(x)\\
&amp;=-F^2(x)\Big|_a^b=F^2(b)-F^2(a)=F^2(a)=\left(\int_a^b f(x)\right)^2
\end{align*}</span></p>
</div>

## 四、（本题满分 14 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A</span> 是 <span class="tex-math">m\times n</span> 矩阵，<span class="tex-math">B</span> 是 <span class="tex-math">n\times p</span> 矩阵，<span class="tex-math">C</span> 是 <span class="tex-math">p\times q</span> 矩阵.</p>
<p>证明：<span class="tex-math">R(AB)+R(BC)-R(B)\le R(ABC)</span>，其中 <span class="tex-math">R(X)</span> 表示矩阵 <span class="tex-math">X</span> 的秩.</p>
<p><strong>【解答】</strong> 要证明不等式成立，即要证明 <span class="tex-math tex-display">R(AB)+R(BC)\le R(B)+R(ABC)=R\begin{pmatrix}ABC &amp; O\\ O &amp; B\end{pmatrix}</span> 由于 <span class="tex-math tex-display">\begin{pmatrix}E_m &amp; A\\ O &amp; E_n\end{pmatrix}\begin{pmatrix}ABC &amp; O\\ O &amp; B\end{pmatrix}\begin{pmatrix}E_q &amp; O\\ -C &amp; E_p\end{pmatrix}=\begin{pmatrix}O &amp; AB\\ -BC &amp; B\end{pmatrix}</span> <span class="tex-math tex-display">\begin{pmatrix}O &amp; AB\\ -BC &amp; B\end{pmatrix}\begin{pmatrix}O &amp; -E_q\\ E_p &amp; O\end{pmatrix}=\begin{pmatrix}AB &amp; O\\ B &amp; BC\end{pmatrix}</span> 且 <span class="tex-math">\begin{pmatrix}E_m &amp; A\\ O &amp; E_n\end{pmatrix}</span>，<span class="tex-math">\begin{pmatrix}E_q &amp; O\\ -C &amp; E_p\end{pmatrix}</span>，<span class="tex-math">\begin{pmatrix}O &amp; -E_q\\ E_p &amp; O\end{pmatrix}</span> 可逆，所以 <span class="tex-math tex-display">R\begin{pmatrix}ABC &amp; O\\ O &amp; B\end{pmatrix}=R\begin{pmatrix}AB &amp; O\\ B &amp; BC\end{pmatrix}\ge R(AB)+R(BC).</span></p>
</div>

## 五、（本题满分 14 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">I_n=\displaystyle\int_0^{\pi/4}\tan^n x\,\mathrm{d}x</span>，其中 <span class="tex-math">n</span> 为正整数.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">n\ge 2</span>，计算 <span class="tex-math">I_n+I_{n-2}</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
I_n+I_{n-2}&amp;=\int_0^{\pi/4}\tan^n x\,\mathrm{d}x+\int_0^{\pi/4}\tan^{n-2}x\,\mathrm{d}x\\
&amp;=\int_0^{\pi/4}\tan^{n-2}x\,\mathrm{d}(\tan x)=\frac{1}{n-1}\tan^{n-1}x\Big|_0^{\pi/4}=\frac{1}{n-1}
\end{align*}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">p</span> 为实数，讨论级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}(-1)^nI_n^p</span> 的绝对收敛性和条件收敛性.</p>
<p><strong>【解答】</strong> 由于 <span class="tex-math">0&lt;x&lt;\dfrac{\pi}{4}</span>，所以 <span class="tex-math">0&lt;\tan x&lt;1</span>，<span class="tex-math">\tan^{n+2}x&lt;\tan^n x&lt;\tan^{n-2}x</span>. 从而 <span class="tex-math tex-display">I_{n+2}&lt;I_n&lt;I_{n-2},</span> 于是 <span class="tex-math">I_{n+2}+I_n&lt;2I_n&lt;I_{n-2}+I_n</span>， <span class="tex-math tex-display">\frac{1}{2(n+1)}&lt;I_n&lt;\frac{1}{2(n-1)},\quad \left(\frac{1}{2(n+1)}\right)^p&lt;I_n^p&lt;\left(\frac{1}{2(n-1)}\right)^p.</span> 当 <span class="tex-math">p&gt;1</span> 时，<span class="tex-math">\bigl|(-1)^pI_n^p\bigr|\le I_n^p&lt;\dfrac{1}{2^p(n-1)^p}</span>，<span class="tex-math">(n\ge 2)</span>. 由 <span class="tex-math">\displaystyle\sum_{n=2}^{\infty}\frac{1}{(n-1)^p}</span> 收敛，所以 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}(-1)^nI_n^p</span> 绝对收敛.</p>
<p>当 <span class="tex-math">0&lt;p\le 1</span> 时，由于 <span class="tex-math">\{I_n^p\}</span> 单调减少，并趋近于 0，由莱布尼兹判别法，知 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}(-1)^nI_n^p</span> 收敛.</p>
<p>而 <span class="tex-math">I_n^p&gt;\dfrac{1}{2^p(n+1)^p}\ge\dfrac{1}{2^p}\cdot\dfrac{1}{n+1}</span>，<span class="tex-math">\dfrac{1}{2^p}\displaystyle\sum_{n=1}^{\infty}\frac{1}{(n+1)}</span> 发散，所以 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}(-1)^nI_n^p</span> 是条件收敛的.</p>
<p>当 <span class="tex-math">p\le 0</span> 时，则 <span class="tex-math">|I_n^p|\ge 1</span>，由级数收敛的必要条件，知 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}(-1)^nI_n^p</span> 发散.</p>
</dd>
</dl>
</div>

## 六、（本题 14 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">P(x,y,z)</span> 和 <span class="tex-math">R(x,y,z)</span> 在空间上有连续偏导数，设上半球面 <span class="tex-math tex-display">S: z=z_0+\sqrt{r^2-(x-x_0)^2-(y-y_0)^2},\quad\text{方向向上，}</span> 若对任何点 <span class="tex-math">(x_0,y_0,z_0)</span> 和 <span class="tex-math">r&gt;0</span>，第二型曲面积分 <span class="tex-math">\displaystyle\iint_S P\,\mathrm{d}y\,\mathrm{d}z+R\,\mathrm{d}x\,\mathrm{d}y=0</span>. 证明： <span class="tex-math tex-display">\frac{\partial P}{\partial x}\equiv 0.</span></p>
<p><strong>【解答】</strong> 记上半球面 <span class="tex-math">S</span> 的底平面为 <span class="tex-math">D</span>，方向向下，<span class="tex-math">S</span> 和 <span class="tex-math">D</span> 围成的区域记为 <span class="tex-math">\Omega</span>，由高斯公式得 <span class="tex-math tex-display">\left(\iint_S+\iint_D\right)P\,\mathrm{d}y\,\mathrm{d}z+R\,\mathrm{d}x\,\mathrm{d}y=\iiint_\Omega\left(\frac{\partial P}{\partial x}+\frac{\partial R}{\partial z}\right)\,\mathrm{d}V</span> 由于 <span class="tex-math">\displaystyle\iint_D P\,\mathrm{d}y\,\mathrm{d}z+R\,\mathrm{d}x\,\mathrm{d}y=-\iint_D R\,\mathrm{d}\sigma</span> 和题设条件，其中 <span class="tex-math">\mathrm{d}\sigma</span> 是 <span class="tex-math">xOy</span> 平面上的面积微元，则有 <span class="tex-math tex-display">-\iint_D R\,\mathrm{d}\sigma=\iiint_\Omega\left(\frac{\partial P}{\partial x}+\frac{\partial R}{\partial z}\right)\,\mathrm{d}V \tag{$*$}</span> 注意到上式对任何 <span class="tex-math">r&gt;0</span> 成立，由此证明 <span class="tex-math">R(x_0,y_0,z_0)=0</span>.</p>
<p>若不然，设 <span class="tex-math">R(x_0,y_0,z_0)\ne 0</span>，注意到 <span class="tex-math tex-display">\iint_D R\,\mathrm{d}\sigma=R(\xi,\zeta,z_0)\pi r^2,\ \text{其中}\ (\xi,\zeta,z_0)\in D,</span> 而当 <span class="tex-math">r\to 0^+</span>，<span class="tex-math">R(\xi,\zeta,z_0)\to R(x_0,y_0,z_0)</span>，故 <span class="tex-math">(*)</span> 左端为一个二阶的无穷小. 类似地，当 <span class="tex-math tex-display">\frac{\partial P(x_0,y_0,z_0)}{\partial x}+\frac{\partial R(x_0,y_0,z_0)}{\partial z}\ne 0,</span> <span class="tex-math">\displaystyle\iiint_\Omega\left(\frac{\partial P}{\partial x}+\frac{\partial R}{\partial z}\right)\,\mathrm{d}V</span> 是一个 3 阶的无穷小；而当 <span class="tex-math tex-display">\frac{\partial P(x_0,y_0,z_0)}{\partial x}+\frac{\partial R(x_0,y_0,z_0)}{\partial z}=0,</span> 该积分趋于 0 的阶高于 3. 因此 <span class="tex-math">(*)</span> 式右端阶高于左端，从而当 <span class="tex-math">r</span> 很小时，有 <span class="tex-math tex-display">\left|\iint_D R\,\mathrm{d}\sigma\right|\ge\left|\iiint_\Omega\left(\frac{\partial P}{\partial x}+\frac{\partial R}{\partial z}\right)\,\mathrm{d}V\right|,</span> 这与 <span class="tex-math">(*)</span> 矛盾.</p>
<p>由于在任何点 <span class="tex-math">R(x_0,y_0,z_0)=0</span>，故 <span class="tex-math">R(x,y,z)\equiv 0</span>. 代入入 <span class="tex-math">(*)</span> 式得到 <span class="tex-math tex-display">\iiint_\Omega\frac{\partial P(x,y,z)}{\partial x}\,\mathrm{d}V=0</span> 重复前面的证明可知 <span class="tex-math">\dfrac{\partial P(x_0,y_0,z_0)}{\partial x}=0</span>. 由 <span class="tex-math">(x_0,y_0,z_0)</span> 的任意性得 <span class="tex-math">\dfrac{\partial P}{\partial x}\equiv 0</span>.</p>
</div>
