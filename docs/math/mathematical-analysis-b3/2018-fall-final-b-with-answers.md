---
title: "2018 年秋季学期数学分析 B3 期末试卷（B 卷）及参考解答"
---

# 2018 年秋季学期数学分析 B3 期末试卷（B 卷）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b3/2018-fall-final-b) / [答案](/math/mathematical-analysis-b3/2018-fall-final-b-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2018-fall-final-b-with-answers.pdf) · [⬇️ 下载 PDF（108 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2018-fall-final-b-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2018-fall-final-b/2018-fall-final-b.tex) · [🗂️ 原合集（第 5-6 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/mathematical-analysis-b3-2018-fall-final-ab.pdf)

</div>

**除第一题之外，所有题目的解答要求具备详细的论理过程。**

1. （12分）用$\epsilon-N$或者$\epsilon-\delta$语言重新叙述如下命题。

   **1a.** 定义在实直线$\mathbb R$的子集$D$上的实值函数$f:D\to\mathbb R$在$x_0\in D$处连续。

   **【解答】** **1a.** 对任意$\varepsilon>0$，存在$\delta>0$，使对一切$x\in D$，有

   $$
   |x-x_0|<\delta\quad\Longrightarrow\quad|f(x)-f(x_0)|<\varepsilon.
   $$

   **1b.** 定义在$[0,1]$上的实值函数列$\{f_n\}$一致收敛。

   **【解答】** **1b.** 存在$f:[0,1]\to\mathbb R$，使

   $$
   \forall\varepsilon>0\ \exists N\in\mathbb N\ \forall n\ge N\ \forall x\in[0,1],\quad|f_n(x)-f(x)|<\varepsilon.
   $$

   等价的一致Cauchy条件为：对任意$\varepsilon>0$，存在$N$，对所有$m,n\ge N$和$x\in[0,1]$，均有$|f_m(x)-f_n(x)|<\varepsilon$。等价性由$\mathbb R$的完备性及令$m\to\infty$得到（先对$\varepsilon/2$使用条件）。

2. （12分）设$K$是$n$维欧氏空间$\mathbb R^n$的紧致集合，并且$K$中每个点都是孤立点，i.e. 对于任意$x\in K$，存在以$x$为心的开球$B$，使得$B\cap K=\{x\}$。证明：$K$是有限集合。

   **【解答】** 若$K=\varnothing$，结论显然。否则对每个$x\in K$取开球$B_x$，使$B_x\cap K=\{x\}$。由紧致性，开覆盖$\{B_x:x\in K\}$有有限子覆盖$B_{x_1},\ldots,B_{x_m}$。于是

   $$
   K=\bigcup_{j=1}^m(K\cap B_{x_j})=\{x_1,\ldots,x_m\},
   $$

   故$K$有限。

3. （10分）设$f$是实直线$\mathbb R$上的$2\pi$周期连续函数。证明：$\sigma_Nf$一致收敛于$f$，其中$\sigma_Nf(x)$是$f(x)$与Fejér核

   $$
   K_N(x)=\frac{1}{2(N+1)}\left(\frac{\sin\frac{N+1}{2}x}{\sin\frac x2}\right)^2
   $$

   的周期卷积。

   **【解答】** 与这一Fejér核的归一化一致，题给的核对应的周期卷积写成

   $$
   \sigma_Nf(x)=\frac1\pi\int_{-\pi}^{\pi}f(x-t)K_N(t)\,\mathrm{d} t.
   $$

   事实上，取$m=N+1$，则

   $$
   2mK_N(t)=\left|\sum_{k=0}^{m-1}e^{ikt}\right|^2,
   $$

   在可去点处按连续值理解。对这个有限和利用三角函数的正交性，可得$\int_{-\pi}^{\pi}K_N(t)\,\mathrm{d} t=\pi$。此外$K_N\ge0$，且对每个固定的$\delta\in(0,\pi)$，

   $$
   \sup_{\delta\le|t|\le\pi}K_N(t)\le\frac{1}{2(N+1)\sin^2(\delta/2)}\longrightarrow0.
   $$

   $f$连续且具有周期$2\pi$，因而在全实轴上一致连续且有界。任给$\varepsilon>0$，取$\delta\in(0,\pi)$，使得对一切$x$，只要$|t|<\delta$，就有$|f(x-t)-f(x)|<\varepsilon/2$。由单位质量及$K_N\ge0$，对所有$x$都有

   $$
   \begin{aligned}
   |\sigma_Nf(x)-f(x)|&\le\frac1\pi\int_{-\pi}^{\pi}|f(x-t)-f(x)|K_N(t)\,\mathrm{d} t\\
   &\le\frac\varepsilon2+4\|f\|_\infty\sup_{\delta\le|t|\le\pi}K_N(t).
   \end{aligned}
   $$

   第二项与$x$无关且趋于零，故$\sigma_Nf$在$\mathbb R$上一致收敛于$f$。

4. （14分）设$\langle\cdot,\cdot\rangle$为$n$维欧氏空间$\mathbb R^n$上的欧氏内积，给定$x',y'\in\mathbb R^n$，$t'\in\mathbb R$。

   **4A** 设$\psi(x,y,t)=\bigl(x-x',y-y',t-t'+\langle x',y\rangle-\langle x,y'\rangle\bigr)$，其中$x,y\in\mathbb R^n$，$t\in\mathbb R$。证明$\psi$为$(2n+1)$维欧氏空间$\mathbb R^{2n+1}$到自身的$C^1$参数变换。

   **【解答】** **4A.** 记$(X,Y,T)=\psi(x,y,t)$。可唯一解得

   $$
   x=X+x',\quad y=Y+y',\quad t=T+t'-\langle x',Y\rangle+\langle X,y'\rangle.
   $$

   该逆映射与$\psi$均为仿射光滑映射。其导数为

   $$
   D\psi=\begin{pmatrix}I_n&0&0\\0&I_n&0\\-(y')^{\mathsf T}&(x')^{\mathsf T}&1\end{pmatrix},\qquad\det D\psi=1.
   $$

   故$\psi$是$\mathbb R^{2n+1}$到自身的$C^1$参数变换。

   **4B** 设$f$是$\mathbb R^{2n+1}$上具有紧致支集的连续函数。证明

   $$
   \int_{\mathbb R^{2n+1} }f\bigl(\psi(x,y,t)\bigr)\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} t=\int_{\mathbb R^{2n+1} }f(x,y,t)\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} t.
   $$

   **【解答】** **4B.** 由上一问，$\psi$为全局$C^1$微分同胚，且$|\det D\psi|=1$。$\operatorname{supp}(f\circ\psi)\subset\psi^{-1}(\operatorname{supp}f)$，右边是紧集在连续逆映射下的像，故紧。因此两个积分均存在。多元积分换元公式给出

   $$
   \int_{\mathbb R^{2n+1} }f(U)\,\mathrm{d} U=\int_{\mathbb R^{2n+1} }f(\psi(V))|\det D\psi(V)|\,\mathrm{d} V=\int_{\mathbb R^{2n+1} }f(\psi(V))\,\mathrm{d} V.
   $$

5. （10分）设$f$与$g$为实直线$\mathbb R$上的$C^1$实值函数，$f(1)=g(1)$，并且$\bigl(f'(1)\bigr)^2\ne\bigl(g'(1)\bigr)^2$。定义映射

   $$
   F:\mathbb R^3\to\mathbb R^2,\quad(x,y,z)\mapsto\bigl(f(xy)-g(yz),f(yz)-g(xy)\bigr).
   $$

   证明：$F(x,y,z)=0$在点$(1,1,1)$附近有解$(y,z)=\bigl(y(x),z(x)\bigr)$。

   **【解答】** 令$a=f'(1)$，$b=g'(1)$。映射$F$为$C^1$，且由$f(1)=g(1)$得$F(1,1,1)=0$。在该点，

   $$
   \frac{\partial(F_1,F_2)}{\partial(y,z)}=\begin{pmatrix}a-b&-b\\a-b&a\end{pmatrix},\qquad\det=(a-b)(a+b)=a^2-b^2\ne0.
   $$

   由隐函数定理，存在$1$的邻域及其上的唯一局部$C^1$函数$y(x),z(x)$，满足$y(1)=z(1)=1$及$F\bigl(x,y(x),z(x)\bigr)=0$。

6. （14分）将有限闭区间$[a,b]$上的实值连续函数全体记作$C[a,b]$。

   - 证明$\|f\|_1:=\int_a^b|f(x)|\,\mathrm{d} x$为$C[a,b]$上的范数。

   **【解答】** （第一问）按题目有限区间的通常约定$a<b$。连续函数在$[a,b]$上有界可积，故$\|f\|_1$有限且非负。齐次性由$\|\lambda f\|_1=|\lambda|\|f\|_1$得到，三角不等式由逐点不等式$|f+g|\le|f|+|g|$积分得到。若$f\not\equiv0$，取$x_0\in[a,b]$使$|f(x_0)|>0$。连续性保证存在正长度的区间$J\subset[a,b]$，其上$|f(x)|\ge|f(x_0)|/2$（若$x_0$为端点取单侧区间），于是$\|f\|_1\ge|J|\,|f(x_0)|/2>0$。所以$\|f\|_1=0$当且仅当$f=0$，所给函数确为范数。

   - 证明赋范空间$\bigl(C[a,b],\|\cdot\|_1\bigr)$不完备。

   **【解答】** （第二问）设$a<b$，令$m=(a+b)/2$，$\delta_n=(b-a)/(4n)$。取连续函数

   $$
   f_n(x)=\begin{cases}0,&x\le m-\delta_n,\\[2pt]\dfrac{x-m+\delta_n}{2\delta_n},&m-\delta_n<x<m+\delta_n,\\[2pt]1,&x\ge m+\delta_n.\end{cases}
   $$

   记$s(x)=\mathbf 1_{(m,b]}(x)$。由于$f_n$与$s$的差只可能出现在长度$2\delta_n$的区间内，且绝对值不超过$1$，

   $$
   \int_a^b|f_n-s|\,\mathrm{d} x\le2\delta_n\longrightarrow0.
   $$

   据三角不等式，$(f_n)$在积分范数下是Cauchy列。若它在$C[a,b]$中收敛于某个$g$，则

   $$
   \int_a^b|g-s|\,\mathrm{d} x\le\|g-f_n\|_1+\int_a^b|f_n-s|\,\mathrm{d} x\longrightarrow0.
   $$

   因$g$连续，在$m$左侧每个闭子区间上$|g|$都是积分为零的连续非负函数，故$g=0$于$[a,m)$。同理$g=1$于$(m,b]$，与$g$在$m$处连续矛盾。因此该空间不完备。

   若$a=b$，则积分恒为零，$\|1\|_1=0$，此时该表达式本身不构成范数。

7. （14分）设$E=\left\{(x,y,z)\in\mathbb R^3\,\middle|\,\varphi(x,y,z):=\frac{x^2}{a^2}+\frac{y^2}{b^2}+\frac{z^2}{b^2}=1\right\}$，其中$a>b>0$为常数。

   **7A** 证明$T$（原文如此，应为$E$）为$\mathbb R^3$中的$C^1$曲面。

   **【解答】** **7A.** 函数$\varphi$为光滑函数，且

   $$
   \nabla\varphi=(2x/a^2,\,2y/b^2,\,2z/b^2).
   $$

   若梯度为零，则$(x,y,z)=(0,0,0)$，与$\varphi=1$矛盾。因此$1$为正则值；或逐点对某一非零偏导应用隐函数定理，可知$E=\varphi^{-1}(1)$是$\mathbb R^3$中的二维$C^1$曲面。

   **7B** 证明定义在$E$上的函数$f(x,y,z)=x^2+y^2+z^2$能取到最大值，并求出该值。

   **【解答】** **7B.** $E=\varphi^{-1}(\{1\})$为闭集。由约束得$|x|\le a$，$|y|,|z|\le b$，所以$E$有界；又$(a,0,0)\in E$，故其非空。欧氏空间中闭有界集紧致，连续函数$f$在$E$上必取得最大值。

   在椭球$E$上，$y^2+z^2=b^2(1-x^2/a^2)$，故

   $$
   f(x,y,z)=b^2+(1-b^2/a^2)x^2\le b^2+(1-b^2/a^2)a^2=a^2.
   $$

   因$a>b>0$，取等当且仅当$x^2=a^2$，这又迫使$y=z=0$，故最大值$a^2$恰在$(\pm a,0,0)$取得。

8. （14分）设$\{f_n\}$是$\mathbb R^2$上的Jordan可测集合$D$上的黎曼可积函数列，且$\{f_n\}$在$D$上一致收敛于$f$。

   **8A** 证明数列$a_n:=\iint_Df_n(x,y)\,\mathrm{d} x\,\mathrm{d} y$收敛，设其极限为$a$。

   **【解答】** **8A.** 记$|D|$为$D$的Jordan面积。对任意$\varepsilon>0$，一致收敛给出$N$，当$m,n\ge N$时，$\sup_D|f_n-f_m|<\varepsilon/(|D|+1)$。于是

   $$
   |a_n-a_m|\le\iint_D|f_n-f_m|\le|D|\sup_D|f_n-f_m|<\varepsilon.
   $$

   故$(a_n)$为实数Cauchy列，存在有限极限$a$。

   **8B** 证明$f$在$D$上黎曼可积并且$\iint_Df(x,y)\,\mathrm{d} x\,\mathrm{d} y=a$。

   **【解答】** **8B.** 取正面积矩形$R\supset D$，将$f_n,f$在$R\setminus D$上延拓为零，分别记为$F_n,F$。按Jordan区域上黎曼积分的定义，每个$F_n$在$R$上可积，且$F_n\to F$一致。取一项$F_N$与$F$的一致距离小于$1$，便知$F$有界。

   给定$\varepsilon>0$，选$N$使$\|F-F_N\|_\infty<\varepsilon/(4|R|)$，再选矩形分割$P$使$U(F_N,P)-L(F_N,P)<\varepsilon/2$。每个小矩形上$F$的振幅至多为$F_N$的振幅加$2\|F-F_N\|_\infty$，故

   $$
   U(F,P)-L(F,P)\le U(F_N,P)-L(F_N,P)+2|R|\,\|F-F_N\|_\infty<\varepsilon.
   $$

   由Darboux判别准则，$F$可积，亦即$f$在$D$上可积。

   又

   $$
   \left|\iint_Df-\iint_Df_n\right|\le|D|\sup_D|f-f_n|\longrightarrow0.
   $$

   结合$a_n\to a$，得到$\iint_Df=a$。
