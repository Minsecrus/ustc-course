---
title: "2018 年秋季学期数学分析 B3 期末试卷（A 卷）及参考解答"
---

# 2018 年秋季学期数学分析 B3 期末试卷（A 卷）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b3/2018-fall-final-a) / [答案](/math/mathematical-analysis-b3/2018-fall-final-a-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2018-fall-final-a-with-answers.pdf) · [⬇️ 下载 PDF（108 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2018-fall-final-a-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2018-fall-final-a/2018-fall-final-a.tex) · [🗂️ 原合集（第 1-4 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/mathematical-analysis-b3-2018-fall-final-ab.pdf)

</div>

**除第一题之外，所有题目的解答要求具备详细的论理过程。**

1. （12分）用$\epsilon-N$或者$\epsilon-\delta$语言重新叙述如下命题。

   **1a.** 实数列$\{x_n\}$是Cauchy列。

   **1b.** 定义在$[0,1]$上的实值函数$f$一致连续。

   **【解答】** 每问依照0，3，6分三档给分。

   （以下两问的叙述为补充解答，原参考解答未给出。）

   **1a.**  $\forall\varepsilon>0,\ \exists N\in\mathbb N,\ \forall m,n\ge N:\quad|x_m-x_n|<\varepsilon.$

   **1b.**  $\forall\varepsilon>0,\ \exists\delta>0,\ \forall x,y\in[0,1]:\quad|x-y|<\delta\ \Longrightarrow\ |f(x)-f(y)|<\varepsilon.$ 这里$\delta$不依赖于$x,y$。

2. （12分）设$U$是$n$维欧氏空间$\mathbb R^n$中的有界开子集，$\partial U$是$U$的边界集合，并且$K\subset U$是$\mathbb R^n$的紧致子集。证明：$\partial U$不是空集，并且$d(K,\partial U):=\inf\{|x-y|:x\in K,\ y\in\partial U\}>0$。

   **【解答】** 假设$\partial U$为空集。由于$U$为有界集合，那么$\operatorname{Int}(U^c)$必定不是空集。由于$U$为开集并且$\partial U$空，那么$\mathbb R^n$可以写成两个非空不交开集之并：$\mathbb R^n=U\sqcup\operatorname{Int}(U^c)$。这与$\mathbb R^n$道路连通从而连通相矛盾。（6分）

   由于$U$有界，$\partial U$为有界闭子集，从而紧致。分别取$K$与$\partial U$上的点列$x_n$与$y_n$使得$|x_n-y_n|\to d(K,\partial U)$。由于$K$与$\partial U$都紧致，通过取两次子列的操作，不妨设$x_n\to x_0\in K$，$y_n\to y_0\in\partial U$。由于$x_0\in K\subset U$，从而$x_0\notin\partial U$，$x_0\ne y_0$。由三角不等式知$|x-y|$在$\mathbb R^n\times\mathbb R^n$上连续，从而$d(K,\partial U)=|x_0-y_0|>0$。（6分）

3. （10分）设$f$是实直线$\mathbb R$上的$2\pi$周期函数，$f$在$[-\pi,\pi]$上黎曼可积，且$x_0\in[-\pi,\pi]$。证明：如果$f$在$x_0$处连续，那么$\lim_{N\to\infty}\sigma_Nf(x_0)=f(x_0)$，其中$\sigma_Nf(x)$是$f(x)$与Fejér核

   $$
   K_N(x)=\frac{1}{2(N+1)}\left(\frac{\sin\frac{N+1}{2}x}{\sin\frac x2}\right)^2
   $$

   的周期卷积。

   **【解答】** 这是一道作业题。

   （补充证明）与这一Fejér核的归一化一致，周期卷积写成

   $$
   \sigma_Nf(x)=\frac1\pi\int_{-\pi}^{\pi}f(x-t)K_N(t)\,\mathrm{d} t.
   $$

   事实上，取$m=N+1$，则$2mK_N(t)=\bigl|\sum_{k=0}^{m-1}e^{ikt}\bigr|^2$（在可去点处按连续值理解）。对这个有限和利用三角函数的正交性，可得$\int_{-\pi}^{\pi}K_N(t)\,\mathrm{d} t=\pi$。此外$K_N\ge0$，且对每个固定的$\delta\in(0,\pi)$，

   $$
   \sup_{\delta\le|t|\le\pi}K_N(t)\le\frac{1}{2(N+1)\sin^2(\delta/2)}\longrightarrow0.
   $$

   由单位质量，

   $$
   \sigma_Nf(x_0)-f(x_0)=\frac1\pi\int_{-\pi}^{\pi}[f(x_0-t)-f(x_0)]K_N(t)\,\mathrm{d} t.
   $$

   任给$\varepsilon>0$，由$f$在$x_0$连续，取$\delta>0$使得$|t|<\delta$时差的绝对值小于$\varepsilon/2$，这部分的积分绝对值不超过$\varepsilon/2$。黎曼可积性与周期性保证$f$有界，令$M=\sup_{\mathbb R}|f|$，则余下部分的积分绝对值不超过$4M\sup_{\delta\le|t|\le\pi}K_N(t)\to0$。因此$\sigma_Nf(x_0)\to f(x_0)$。

4. （14分）设$\langle\cdot,\cdot\rangle$为$n$维欧氏空间$\mathbb R^n$上的欧氏内积，给定$x',y'\in\mathbb R^n$，$t'\in\mathbb R$。

   **4A** 设$\phi(x,y,t)=\bigl(x+x',y+y',t+t'+\langle x,y'\rangle-\langle x',y\rangle\bigr)$，其中$x,y\in\mathbb R^n$，$t\in\mathbb R$。证明$\phi$为$(2n+1)$维欧氏空间$\mathbb R^{2n+1}$到自身的$C^1$参数变换。

   **4B** 设$f$是$\mathbb R^{2n+1}$上具有紧致支集的连续函数。证明

   $$
   \int_{\mathbb R^{2n+1} }f\bigl(\phi(x,y,t)\bigr)\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} t=\int_{\mathbb R^{2n+1} }f(x,y,t)\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} t.
   $$

   **【解答】** **4A.** 不难看出

   $$
   \phi^{-1}(x,y,t)=\bigl(x-x',y-y',t-t'+\langle x',y\rangle-\langle x,y'\rangle\bigr),
   $$

   并且通过具体计算$\phi$与$\phi^{-1}$的Jacobian矩阵知它们都属于$C^1$。（6分）

   **4B.** 由于$\phi$的Jacobian因子恒等于一再利用积分换元公式便得证。（8分）

5. （10分）设$f$与$g$为实直线$\mathbb R$上的$C^1$实值函数，$f(1)=g(1)=0$，并且$\bigl(f'(1)\bigr)^2\ne\bigl(g'(1)\bigr)^2$。定义映射

   $$
   F:\mathbb R^3\to\mathbb R^2,\quad(x,y,z)\mapsto\bigl(f(xy)+g(yz),f(yz)+g(xy)\bigr).
   $$

   证明：$F(x,y,z)=0$在点$(1,1,1)$附近有解$(y,z)=\bigl(y(x),z(x)\bigr)$。

   **【解答】** 由条件知$F=(F_1,F_2)\in C^1$，$F(1,1,1)=0$，并且在点$(1,1,1)$处

   $$
   \det\begin{pmatrix}\partial F_1/\partial y&\partial F_1/\partial z\\ \partial F_2/\partial y&\partial F_2/\partial z\end{pmatrix}=\bigl(f'(1)\bigr)^2-\bigl(g'(1)\bigr)^2\ne0,
   $$

   由隐映射定理得证。

6. （14分）设$D=(0,1)\times(0,1)$，称$P=(x,y)\in D$为有理点，如果它的两个坐标$x,y$都是有理数。此时我们用既约分数表示有理点$P\in D$的坐标$P=\left(\frac pq,\frac{p'}{q'}\right)$，其中$(p,q)=(p',q')=1$。如下定义黎曼函数$f$：

   - 当$P=\left(\frac pq,\frac{p'}{q'}\right)$为既约分数表示的有理点的时候，定义$f(P)=\frac1{qq'}$；
   - 当$P$不是有理点时，定义$f(P)=0$。

   证明：$f$在非有理点处连续，并且$\iint_Df(x,y)\,\mathrm{d} x\,\mathrm{d} y=0$。

   **【解答】** 第一问是一道作业题的变形（6分），第二问是一个例题（8分）。

   （补充证明）给定$\varepsilon>0$，满足$f(P)\ge\varepsilon$的点只有有限个：两坐标既约分母的乘积至多为$1/\varepsilon$，每组有界分母在$(0,1)^2$中仅对应有限组分子。任何非有理点$P_0$可取一个避开这些点的邻域，其上$0\le f<\varepsilon$，故$f$在$P_0$连续。将$f$在正方形边界赋零。每个小矩形内都有非有理点，故任一矩形分割的下和为零。使用边长$1/m$的正方网格，若有$N$个上述例外点，最多$4N$个小格碰到例外点，所以上和至多为$\varepsilon+4N/m^2$。令$m\to\infty$，再令$\varepsilon\downarrow0$，即得$f$可积且积分为零。

7. （14分）设$T=\left\{(x,y,z)\in\mathbb R^3\,\middle|\,\varphi(x,y,z):=(x^2+y^2+z^2+R^2-r^2)^2-4R^2(x^2+y^2)=0\right\}$，其中$R>r>0$为常数。

   **7A** 证明$T$为$\mathbb R^3$中的$C^1$曲面。

   **7B** 证明定义在$T$上的函数$f(x,y,z)=x^2+y^2+z^2$能取到最大值，并求出该值。

   **【解答】** **7A.** 首先容易求出$\varphi$关于$x,y,z$的一阶偏导数分别为

   $$
   \varphi_x=4x(x^2+y^2+z^2-R^2-r^2),\quad\varphi_y=4y(x^2+y^2+z^2-R^2-r^2),\quad\varphi_z=4z(x^2+y^2+z^2+R^2-r^2),
   $$

   从而$\varphi\in C^1$。结合方程$\varphi(x,y,z)=0$进行分情况讨论，不难得到梯度向量$\nabla\varphi$在$T$上每点都恒不为零，从而$T$为$\mathbb R^3$中的二维$C^1$曲面。（6分）

   **7B.** 首先由于$T$是$C^1$函数$\varphi$的零点集合，从而为闭集。另一方面，不难看出$T$上每点到原点的距离都不超过$2R$，从而$T$为紧致集合。所以类似于第二题的证明，必定存在点$P=(x,y,z)\in T$使得

   $$
   f(P)=\text{the square of the distance between }P\text{ and }O=(0,0,0)
   $$

   达到最大值。（4分）利用讲义中的一道习题知向量$(x,y,z)$一定与$\nabla\varphi(x,y,z)$成比例，从而得到$z=0$且$(x^2+y^2+R^2-r^2)^2=4R^2(x^2+y^2)$。所以$f$在$T$上的最大值等于$x^2+y^2=(R+r)^2$。（4分）

   注意：$T$是环面。

8. （14分）设$\{f_n\}$是有限闭区间$[a,b]$上的黎曼可积函数列，且$\{f_n\}$一致收敛于$f$。

   **8A** 证明数列$a_n=\int_a^bf_n(x)\,\mathrm{d} x$收敛，设其极限为$a$。

   **8B** 证明$f$在$[a,b]$上黎曼可积并且$\int_a^bf(x)\,\mathrm{d} x=a$。

   **【解答】** **8A.** 利用$f_n$的黎曼和以及$f_n$一致收敛的Cauchy准则，不难证明$a_n$为Cauchy列，从而收敛，设其收敛到$a$（6分）

   **8B.** 利用三角不等式，$f$的黎曼和与$a$之差的绝对值可以被如下三项之和控制：

   - $f$的黎曼和与$f_n$的黎曼和之差的绝对值，
   - $f_n$的黎曼和与$a_n$的黎曼和之差的绝对值，
   - $|a_n-a|$。

   得证。（8分）

   （补充证明）**8A** 若$\ell=b-a>0$，一致收敛蕴含一致Cauchy性质：任给$\varepsilon>0$，存在$N$，使$m,n\ge N$时$\sup|f_m-f_n|<\varepsilon/\ell$，于是

   $$
   |a_m-a_n|\le\int_a^b|f_m-f_n|\,\mathrm{d} x\le\ell\sup|f_m-f_n|<\varepsilon,
   $$

   由实数完备性，积分列收敛。为避免与区间左端点混淆，把积分列的极限暂记为$A$。

   **8B** 取$n_0$使$\|f-f_{n_0}\|_\infty<1$，由$f_{n_0}$有界知$f$有界。任给$\varepsilon>0$，取$n$使$\eta=\|f-f_n\|_\infty<\varepsilon/(4\ell)$，再取分割$P$使$U(f_n,P)-L(f_n,P)<\varepsilon/2$，则

   $$
   U(f,P)-L(f,P)\le U(f_n,P)-L(f_n,P)+2\eta\ell<\varepsilon,
   $$

   故$f$黎曼可积。又$\left|\int_a^bf-\int_a^bf_n\right|\le\ell\|f-f_n\|_\infty\to0$，因此$\int_a^bf=A$，即题中记为$a$的积分列极限。
