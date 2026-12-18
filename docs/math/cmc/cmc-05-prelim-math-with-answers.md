---
title: "第 5 届全国大学生数学竞赛初赛（数学类）试卷及参考解答"
---

# 第 5 届全国大学生数学竞赛初赛（数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-05-prelim-math) / [答案](/math/cmc/cmc-05-prelim-math-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-05-prelim-math-with-answers.pdf) · [⬇️ 下载 PDF（88 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-05-prelim-math-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-05-prelim-math/cmc-05-prelim-math.tex) · [🗂️ 原合集（第 5 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 105-107 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、（本题 15 分）

<div class="exam-body" v-pre>
<p>平面 <span class="tex-math">R^2</span> 上两个半径为 <span class="tex-math">r</span> 的圆 <span class="tex-math">C_1,C_2</span> 外切于 <span class="tex-math">P</span> 点，将圆 <span class="tex-math">C_2</span> 沿 <span class="tex-math">C_1</span> 的圆周（无滑动）滚动一周，这时 <span class="tex-math">C_2</span> 上的 <span class="tex-math">P</span> 点也随 <span class="tex-math">C_2</span> 的运动而运动。记 <span class="tex-math">\Gamma</span> 为 <span class="tex-math">P</span> 点的运动轨迹曲线，称为心脏线。现设 <span class="tex-math">C</span> 为以 <span class="tex-math">P</span> 的初始位置（切点）为圆心的圆，其半径为 <span class="tex-math">R</span>。记 <span class="tex-math">\gamma: R^2\cup\{\infty\}\to R^2\cup\{\infty\}</span> 为圆 <span class="tex-math">C</span> 的反演变换，它将 <span class="tex-math">Q\in R^2\setminus\{P\}</span> 映成射线 <span class="tex-math">PQ</span> 上的点 <span class="tex-math">Q'</span>，满足 <span class="tex-math">\overrightarrow{PQ}\cdot\overrightarrow{PQ'}=R^2</span>. 求证：<span class="tex-math">\gamma(\Gamma)</span> 为抛物线。</p>
<p><strong>【解答】</strong> 以 <span class="tex-math">C_1</span> 为圆心，<span class="tex-math">O</span> 为原点建立直角坐标系，使得初始切点 <span class="tex-math">P=(0,r)</span>. 将圆 <span class="tex-math">C_2</span> 沿 <span class="tex-math">C_1</span> 的圆周滚动到 <span class="tex-math">Q</span> 点，记角 <span class="tex-math">\angle POQ=\theta</span>，则 <span class="tex-math">Q=(r\sin\theta,r\cos\theta)</span>. 令 <span class="tex-math">l_Q</span> 为 <span class="tex-math">C_1</span> 在 <span class="tex-math">Q</span> 点的切线，它的单位法向量为 <span class="tex-math">\vec{n}=(\sin\theta,\cos\theta)</span>. 这时，<span class="tex-math">P</span> 点运动到 <span class="tex-math">P</span> 关于直线 <span class="tex-math">l_Q</span> 的对称点 <span class="tex-math">P'=P(\theta)</span> 处.</p>
<p>于是，有 <span class="tex-math">\overrightarrow{OP'}=\overrightarrow{OP}+\overrightarrow{PP'}=\overrightarrow{OP}-2\bigl(\overrightarrow{QP}\cdot\vec{n}\bigr)\vec{n}</span>. 故 <span class="tex-math">P</span> 点的运动轨迹曲线（心脏线）为 <span class="tex-math tex-display">P(\theta)=P'=\bigl(2r(1-\cos\theta)\sin\theta,\ r+2r(1-\cos\theta)\cos\theta\bigr),\quad 0\le\theta\le 2\pi.</span> 容易得到，圆 <span class="tex-math">C</span> 的反演变换的坐标表示为 <span class="tex-math tex-display">(\tilde{x},\tilde{y})=(0,r)+\frac{R^2}{x^2+(y-r)^2}(x,\,y-r).</span> 将 <span class="tex-math">(x,y)=P(\theta)</span> 代入，得到 <span class="tex-math tex-display">(\tilde{x},\tilde{y})=\left(\frac{R^2\sin\theta}{2r(1-\cos\theta)},\ \frac{R^2\cos\theta}{2r(1-\cos\theta)}+r\right).</span> 直接计算，得到抛物线方程为 <span class="tex-math tex-display">\tilde{y}=\frac{r}{R^2}\tilde{x}^2+\left(r-\frac{R^2}{4r}\right).</span></p>
</div>

## 二、（本题 10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">n</span> 阶方阵 <span class="tex-math">B(t)</span> 和 <span class="tex-math">n\times 1</span> 矩阵 <span class="tex-math">b(t)</span> 分别为 <span class="tex-math tex-display">B(t)=\bigl(b_{ij}(t)\bigr),\quad b(t)=\bigl(b_1(t),\cdots,b_n(t)\bigr)^T,</span> 其中 <span class="tex-math">b_{ij}(t),b_i(t)</span> 均为关于 <span class="tex-math">t</span> 的实系数多项式，<span class="tex-math">i,j=1,2,\cdots,n</span>。记 <span class="tex-math">\mathrm{d}(t)</span> 为 <span class="tex-math">B(t)</span> 的行列式，<span class="tex-math">\mathrm{d}_i(t)</span> 为用 <span class="tex-math">b(t)</span> 替代 <span class="tex-math">B(t)</span> 的第 <span class="tex-math">i</span> 列后所得的 <span class="tex-math">n</span> 阶矩阵的行列式。若 <span class="tex-math">\mathrm{d}(t)</span> 有实根 <span class="tex-math">t_0</span>，使得 <span class="tex-math">B(t_0)X=b(t_0)</span> 成为关于 <span class="tex-math">X</span> 的相容线性方程组，试证明：<span class="tex-math">\mathrm{d}(t),\mathrm{d}_1(t),\cdots,\mathrm{d}_n(t)</span> 必有次数大于等于 1 的公因式。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">B(t)</span> 的第 <span class="tex-math">i</span> 列为 <span class="tex-math">B_i(t),\ i=1,2,\cdots,n</span>.</p>
<p>断言：<span class="tex-math">t-t_0</span> 是 <span class="tex-math">d(t),d_1(t),\cdots,d_n(t)</span> 的公因式.</p>
<p>反证. 不失一般性，设 <span class="tex-math">d_1(t_0)\neq 0</span>，于是 <span class="tex-math tex-display">\text{秩}\bigl[B(t_0),b(t_0)\bigr]=n,\quad \text{因为 } d_1(t_0)\neq 0.</span> 注意到秩 <span class="tex-math">B(t_0)\le n-1</span>，结果 <span class="tex-math tex-display">\text{增广阵}\bigl[B(t_0),b(t_0)\bigr]\text{的秩}\neq B(t_0)\text{的秩},</span> 从而 <span class="tex-math">B(t_0)X=b(t_0)</span> 不相容. 矛盾.</p>
</div>

## 三、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在区间 <span class="tex-math">[0,a]</span> 上有二阶连续导数，<span class="tex-math">f'(0)=1,\ f''(0)\neq 0</span> 且 <span class="tex-math">0&lt;f(x)&lt;x,\ x\in(0,a)</span>. 令 <span class="tex-math">x_{n+1}=f(x_n),\ x_1\in(0,a)</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求证 <span class="tex-math">\{x_n\}</span> 收敛并求极限；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>试问 <span class="tex-math">\{nx_n\}</span> 是否收敛？若不收敛，则说明理由；若收敛，则求其极限。</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 由条件 <span class="tex-math">0&lt;x_2=f(x_1)&lt;x_1</span>，归纳可证得 <span class="tex-math">0&lt;x_{n+1}&lt;x_n</span>，于是 <span class="tex-math">\{x_n\}</span> 有极限，设为 <span class="tex-math">x_0</span>. 由 <span class="tex-math">f</span> 的连续性及 <span class="tex-math">x_{n+1}=f(x_n)</span>，得 <span class="tex-math">x_0=f(x_0)</span>. 又因为当 <span class="tex-math">x&gt;0</span> 时，<span class="tex-math">f(x)&gt;x</span>（原文如此），所以只有 <span class="tex-math">x_0=0</span>，即 <span class="tex-math">\lim\limits_{n\to\infty}x_n=0</span>.</p>
<p>(2) 由 Stolz 定理和 L’Hospital 法则， <span class="tex-math tex-display">\begin{align*}
  \lim_{n\to\infty}nx_n
  &amp;=\lim_{n\to\infty}\frac{n}{1/x_n}=\lim_{n\to\infty}\frac{1}{1/x_{n+1}-1/x_n}\\
  &amp;=\lim_{n\to\infty}\frac{x_nx_{n+1}}{x_n-x_{n+1}}=\lim_{n\to\infty}\frac{x_nf(x_n)}{x_n-f(x_n)}=\lim_{x\to 0}\frac{xf(x)}{x-f(x)}\\
  &amp;=\lim_{x\to 0}\frac{f(x)+xf'(x)}{1-f'(x)}=\lim_{x\to 0}\frac{2f'(x)+xf''(x)}{-f''(x)}=-\frac{2}{f''(0)}.
\end{align*}</span></p>
</div>

## 四、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">a&gt;1</span>，函数 <span class="tex-math">f:(0,+\infty)\to(0,+\infty)</span> 可微，求证：存在趋于无穷的正数列 <span class="tex-math">\{x_n\}</span> 使得 <span class="tex-math">f'(x_n)&lt;f(ax_n),\ n=1,2,\cdots</span>.</p>
<p><strong>【解答】</strong> 若结论不对，则存在 <span class="tex-math">x_0&gt;0</span> 使得当 <span class="tex-math">x\ge x_0</span> 时，有 <span class="tex-math tex-display">f'(x)\ge f(ax)&gt;0.</span> 于是当 <span class="tex-math">x&gt;x_0</span> 时，<span class="tex-math">f(x)</span> 严格递增，且由微分中值定理，有 <span class="tex-math tex-display">f(ax)-f(x)=f'(\xi)(a-1)x\ge f(a\xi)(a-1)x&gt;f(ax)(a-1)x.</span> 但这对于 <span class="tex-math">x&gt;\dfrac{1}{a-1}</span> 是不能成立的.</p>
</div>

## 五、（本题 20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f:[-1,1]\to R</span> 为偶函数，<span class="tex-math">f</span> 在 <span class="tex-math">[0,1]</span> 上单调递增，又设 <span class="tex-math">g</span> 是 <span class="tex-math">[-1,1]</span> 上的凸函数，即对任意 <span class="tex-math">x,y\in[-1,1]</span> 及 <span class="tex-math">t\in(0,1)</span> 有 <span class="tex-math tex-display">g\bigl(tx+(1-t)y\bigr)\le tg(x)+(1-t)g(y).</span> 求证：<span class="tex-math">2\displaystyle\int_{-1}^{1}f(x)g(x)\,\mathrm{d}x\ge\int_{-1}^{1}f(x)\,\mathrm{d}x\int_{-1}^{1}g(x)\,\mathrm{d}x</span>.</p>
<p><strong>【解答】</strong> 由于 <span class="tex-math">f</span> 为偶函数，可得 <span class="tex-math">\displaystyle\int_{-1}^{1}f(x)g(x)\,\mathrm{d}x=\int_{-1}^{1}f(x)g(-x)\,\mathrm{d}x</span>. 因而 <span class="tex-math tex-display">\begin{aligned}
    2\int_{-1}^{1}f(x)g(x)\,\mathrm{d}x&amp;=\int_{-1}^{1}f(x)\bigl(g(x)+g(-x)\bigr)\,\mathrm{d}x\\
    &amp;=2\int_{0}^{1}f(x)\bigl(g(x)+g(-x)\bigr)\,\mathrm{d}x.
  \end{aligned}\tag{1}</span> 因为 <span class="tex-math">g</span> 是 <span class="tex-math">[-1,1]</span> 上的凸函数，所以函数 <span class="tex-math">h(x)=g(x)+g(-x)</span> 在 <span class="tex-math">[0,1]</span> 上递增，故对任意 <span class="tex-math">x,y\in[0,1]</span>，有 <span class="tex-math">\bigl(f(x)-f(y)\bigr)\bigl(h(x)-h(y)\bigr)\ge 0</span>. 因而 <span class="tex-math tex-display">\int_0^1\!\!\int_0^1\bigl(f(x)-f(y)\bigr)\bigl(h(x)-h(y)\bigr)\,\mathrm{d}x\,\mathrm{d}y\ge 0.</span> 由此可得 <span class="tex-math tex-display">\begin{align*}
  2\int_0^1 f(x)h(x)\,\mathrm{d}x&amp;\ge 2\int_0^1 f(x)\,\mathrm{d}x\cdot\int_0^1 h(x)\,\mathrm{d}x\\
  &amp;=\frac12\int_{-1}^{1}f(x)\,\mathrm{d}x\cdot\int_{-1}^{1}h(x)\,\mathrm{d}x=\int_{-1}^{1}f(x)\,\mathrm{d}x\cdot\int_{-1}^{1}g(x)\,\mathrm{d}x.
\end{align*}</span> 结合 (1) 即得结论.</p>
</div>

## 六、（本题 25 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">R^{n\times n}</span> 为 <span class="tex-math">n</span> 阶实方阵全体，<span class="tex-math">E_{ij}</span> 为 <span class="tex-math">(i,j)</span> 位置元素为 1，其余位置元素为 0 的 <span class="tex-math">n</span> 阶方阵，<span class="tex-math">i,j=1,2,\cdots,n</span>. 让 <span class="tex-math">\Gamma_r</span> 为秩等于 <span class="tex-math">r</span> 的 <span class="tex-math">n</span> 阶实方阵全体，<span class="tex-math">r=0,1,2,\cdots,n</span>，并让 <span class="tex-math">\phi:R^{n\times n}\to R^{n\times n}</span> 为可乘映照，即满足：<span class="tex-math">\phi(AB)=\phi(A)\phi(B),\ \forall A,B\in R^{n\times n}</span>. 试证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\forall A,B\in\Gamma_r</span>，秩 <span class="tex-math">\phi(A)=</span> 秩 <span class="tex-math">\phi(B)</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">\phi(0)=0</span>，且存在某个秩为 1 的矩阵 <span class="tex-math">W</span>，使得 <span class="tex-math">\phi(W)\neq 0</span>，则必存在可逆方阵 <span class="tex-math">R</span> 使得 <span class="tex-math">\phi(E_{ij})=RE_{ij}R^{-1}</span> 对于一切 <span class="tex-math">E_{ij}</span> 皆成立，<span class="tex-math">i,j=1,2,\cdots,n</span>.</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) <span class="tex-math">\forall A,B\in\Gamma_r</span> 表明 <span class="tex-math">A</span> 可以表示为 <span class="tex-math">A=PBQ</span>，其中 <span class="tex-math">P,Q</span> 可逆. 结果 <span class="tex-math">\phi(A)=\phi(P)\phi(B)\phi(Q)</span>，从而秩 <span class="tex-math">\phi(A)\le</span> 秩 <span class="tex-math">\phi(B)</span>；对称地有，秩 <span class="tex-math">\phi(B)\le</span> 秩 <span class="tex-math">\phi(A)</span>；即有秩 <span class="tex-math">\phi(A)=</span> 秩 <span class="tex-math">\phi(B)</span> 成立.</p>
<p>(2) 考察矩阵集合 <span class="tex-math">\bigl\{\phi(E_{ij})\mid i,j=1,2,\cdots,n\bigr\}</span>. 考察 <span class="tex-math">\phi(E_{11}),\cdots,\phi(E_{nn})</span>. 由 (1) 知 <span class="tex-math">\phi(E_{ij})</span> 为非零阵，特别地，<span class="tex-math">\phi(E_{ii})</span> 为非零幂等阵，故存在单位特征向量 <span class="tex-math">w_i</span> 使得 <span class="tex-math tex-display">\phi(E_{ii})w_i=w_i,\quad i=1,2,\cdots,n.</span> 从而得向量值 <span class="tex-math">w_1,w_2,\cdots,w_n</span>.</p>
<p>此向量组有如下性质：</p>
<p>a) <span class="tex-math">\phi(E_{ii})w_k=\begin{cases}\phi(E_{ii})\phi(E_{kk})w_k=\phi(E_{ii}E_{kk})w_k=0, &amp; k\neq i,\\ w_i, &amp; k=i.\end{cases}</span></p>
<p>b) <span class="tex-math">w_1,w_2,\cdots,w_n</span> 线性无关，从而构成 <span class="tex-math">R^n</span> 的基，矩阵 <span class="tex-math">W=[w_1,w_2,\cdots,w_n]</span> 为可逆矩阵.</p>
<p>事实上，<span class="tex-math">x_1w_1+x_2w_2+\cdots+x_nw_n=0</span>，则在两边用 <span class="tex-math">\phi(E_{ii})</span> 作用之，得 <span class="tex-math tex-display">x_i=0,\quad i=1,2,\cdots,n.</span></p>
<p>c) 当 <span class="tex-math">k\neq j</span> 时，<span class="tex-math">\phi(E_{ij})w_k=\phi(E_{ij})\phi(E_{kk})w_k=\phi(E_{ij}E_{kk})w_k=0</span>；</p>
<p>当 <span class="tex-math">k=j</span> 时，<span class="tex-math">\phi(E_{ij})w_k=b_{1j}w_1+\cdots+b_{ij}w_i+\cdots+b_{nj}w_n</span>.</p>
<p>两边分别用 <span class="tex-math">\phi(E_{11}),\cdots,\phi(E_{i-1,i-1}),\phi(E_{i+1,i+1}),\cdots,\phi(E_{nn})</span> 作用，得 <span class="tex-math tex-display">\begin{align*}
  0&amp;=\phi(E_{11}E_{ij})w_j=\phi(E_{11})\phi(E_{ij})w_k=b_{1j}w_1,\ \cdots,\\
  0&amp;=\phi(E_{nn}E_{ij})w_j=\phi(E_{nn})\bigl(b_{1j}w_1+\cdots+b_{ij}w_i+\cdots+b_{nj}w_n\bigr)=b_{nj}w_n,
\end{align*}</span> 即有 <span class="tex-math">b_{1j}=\cdots=b_{i-1,j}=b_{i+1,j}=\cdots=b_{nj}=0</span>. 从而 <span class="tex-math">\phi(E_{ij})w_j=b_{ij}w_i</span>.</p>
<p>进一步，<span class="tex-math">b_{ij}\neq 0</span>，否则有 <span class="tex-math">\phi(E_{ij})[w_1,w_2,\cdots,w_n]=0</span>，导致 <span class="tex-math">\phi(E_{ij})</span> 为零阵，不可能. 这样通过计算 <span class="tex-math">\phi(E_{ij})w_j,\ i,j=1,2,\cdots,n</span>，我们得到 <span class="tex-math">n^2</span> 个非零的实数： <span class="tex-math tex-display">\begin{matrix}
    b_{11} &amp; \cdots &amp; b_{1n}\\
    \vdots &amp; \vdots &amp; \vdots\\
    b_{n1} &amp; \cdots &amp; b_{nn}
  \end{matrix}</span> 注意到 <span class="tex-math">E_{mr}E_{rs}=E_{ms}</span>，从而有 <span class="tex-math tex-display">b_{ms}w_m=\phi(E_{ms})w_s=\phi(E_{mr})\phi(E_{rs})w_s=\phi(E_{mr})b_{rs}w_r=b_{rs}b_{mr}w_m,</span> 因此有 <span class="tex-math">b_{mr}b_{rs}=b_{ms}</span>.</p>
<p>最后，令 <span class="tex-math">v_i=b_{i1}w_i,\ i=1,2,\cdots,n</span>，则有 <span class="tex-math tex-display">\phi(E_{ij})v_k=\begin{cases}\phi(E_{ij})b_{j1}w_j=b_{j1}b_{ij}w_i=b_{i1}w_i=v_i, &amp; k=j,\\ 0, &amp; k\neq j.\end{cases}</span> 令 <span class="tex-math">R=[v_1,\cdots,v_n]</span>，则 <span class="tex-math">R=[w_1,\cdots,w_n]\begin{pmatrix}b_{11} &amp; &amp; \\ &amp; \ddots &amp; \\ &amp; &amp; b_{n1}\end{pmatrix}</span> 为可逆矩阵，且 <span class="tex-math tex-display">\phi(E_{ij})R=\phi(E_{ij})[v_1,\cdots,v_n]=[0,\cdots,0,v_i,0,\cdots,0]=[v_1,\cdots,v_n]E_{ij},</span> 即 <span class="tex-math">\phi(E_{ij})=RE_{ij}R^{-1}</span>.</p>
</div>
