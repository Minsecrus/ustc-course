---
title: "2021 年秋季学期计算物理（B）期末试卷（回忆版）参考解答"
---

# 2021 年秋季学期计算物理（B）期末试卷（回忆版）参考解答

<div class="exam-links">

阅读：[试题](/physics/computational-physics/2021-fall-final) / **答案** / [试题+答案](/physics/computational-physics/2021-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/pdf/2021-fall-final-answers.pdf) · [⬇️ 下载 PDF（108 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/computational-physics/pdf/2021-fall-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/latex/2021-fall-final/2021-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/2021-fall-final.pdf) · [🗂️ 原合集（第 3-7 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/computational-physics-b-final-collection-2021-2025.pdf)

</div>

1. **蒙特卡洛方法**

   - (1) 当形状参数 $n$ 为正整数时，Gamma 分布可看作 $n$ 个独立同分布指数随机变量之和。设 $\xi_1,\dots,\xi_n\sim U(0,1)$ 相互独立，并令

     $$
     X_i=-\frac{1}{\lambda}\ln\xi_i,\qquad X=\sum_{i=1}^{n}X_i=-\frac{1}{\lambda}\ln\Bigl(\prod_{i=1}^{n}\xi_i\Bigr).
     $$

     由反函数抽样可知每个 $X_i$ 服从指数分布 $f_1(x)=\lambda e^{-\lambda x}\ (x\ge 0)$。$X$ 的矩母函数为

     $$
     M_X(t)=\prod_{i=1}^{n}\mathbb{E}\bigl(e^{tX_i}\bigr)=\Bigl(\frac{\lambda}{\lambda-t}\Bigr)^{n},\qquad t<\lambda,
     $$

     这正是 Gamma 分布 $f(x)=\dfrac{\lambda^n}{\Gamma(n)}x^{n-1}e^{-\lambda x}$ 的矩母函数，因此上述变换得到目标分布。

   - (2) 对二维密度 $f(x,y)$，先求边缘密度 $f_X(x)=\int f(x,y)\,dy$ 及边缘分布函数 $F_X(x)=\int_{-\infty}^{x}f_X(t)\,dt$。产生 $\xi_1\sim U(0,1)$，令 $x=F_X^{-1}(\xi_1)$。再由条件密度

     $$
     f_{Y|X}(y\mid x)=\frac{f(x,y)}{f_X(x)}
     $$

     求条件分布函数 $F_{Y|X}(y\mid x)=\int_{-\infty}^{y}f_{Y|X}(s\mid x)\,ds$。产生 $\xi_2\sim U(0,1)$，令 $y=F_{Y|X}^{-1}(\xi_2\mid x)$，则 $(x,y)$ 服从给定二维联合密度。若反函数不易显式写出，可在边缘抽样或条件抽样步骤中使用舍选法或数值反演。

2. **蒙特卡洛方法**

   - (1) 对 $k=1,2$，把积分写成

     $$
     I=\int_D\frac{g(x)}{p_k(x)}p_k(x)\,dx=\mathbb{E}_{p_k}\Bigl[\frac{g(X)}{p_k(X)}\Bigr].
     $$

     从 $p_k$ 抽取独立样本 $X_1^{(k)},\dots,X_N^{(k)}$，重要抽样估计量为

     $$
     \hat{I}_k=\frac{1}{N}\sum_{i=1}^{N}\frac{g\bigl(X_i^{(k)}\bigr)}{p_k\bigl(X_i^{(k)}\bigr)}.
     $$

     它是无偏估计，因为 $\mathbb{E}(\hat{I}_k)=I$。方差为

     $$
     \operatorname{Var}(\hat{I}_k)=\frac{1}{N}\Bigl[\int_D\frac{g(x)^2}{p_k(x)}\,dx-I^2\Bigr].
     $$

     哪个积分 $\int g^2/p_k$ 更小，哪个重要抽样方案的方差就更小。

   - (2) 方差不同的原因是权重 $w_k(x)=g(x)/p_k(x)$ 的波动不同。若 $p_k$ 在 $|g|$ 大的区域取值太小，则少数样本会产生很大的权重，导致方差增大；若 $p_k$ 与 $|g|$ 的形状接近，权重更平稳，方差较小。若 $g(x)\ge 0$，理论最优选择为

     $$
     p^{*}(x)=\frac{g(x)}{\int_D g(x)\,dx},
     $$

     此时 $g(x)/p^{*}(x)$ 为常数，方差为 0。

3. **有限差分法**

   三个内点记为 $u_1=u(2,2),\ u_2=u(4,2),\ u_3=u(6,2)$。因为 $\Delta x=\Delta y=2$，五点差分格式为

   $$
   u_{i+1,j}+u_{i-1,j}+u_{i,j+1}+u_{i,j-1}-4u_{i,j}=0.
   $$

   边界上有 $u(0,y)=u(x,0)=u(x,4)=0$，$u(8,2)=\sin\frac{\pi}{2}=1$。于是

   $$
   -4u_1+u_2=0,\qquad u_1-4u_2+u_3=0,\qquad u_2-4u_3+1=0,
   $$

   即

   $$
   4u_1-u_2=0,\qquad -u_1+4u_2-u_3=0,\qquad -u_2+4u_3=1.
   $$

   解得

   $$
   u(2,2)=\frac{1}{56},\qquad u(4,2)=\frac{1}{14},\qquad u(6,2)=\frac{15}{56}.
   $$

4. **蒙特卡洛方法**

   减除法可看成用 $g(x)$ 对 $g(x)-h(x)$ 作舍选抽样。步骤如下：

   - (1) 从容易抽样的密度 $q(x)=\dfrac{g(x)}{G},\ G=\int g(x)\,dx$ 产生候选样本 $X$。
   - (2) 产生 $u\sim U(0,1)$。
   - (3) 以概率

     $$
     A(X)=\frac{g(X)-h(X)}{g(X)}=1-\frac{h(X)}{g(X)}
     $$

     接受 $X$，否则拒绝并重新抽样。
   - (4) 重复上述步骤，直到得到足够多的样本。

   接受样本的密度正比于

   $$
   q(x)A(x)=\frac{g(x)}{G}\cdot\frac{g(x)-h(x)}{g(x)}=\frac{g(x)-h(x)}{G},
   $$

   归一化后就是 $p(x)=\dfrac{g(x)-h(x)}{C}$。因此减除法得到目标密度。

5. **分子动力学**

   - (1) 正方形边长 $L=10$，划分为 $10\times 10$ 个小格，格距为 1。截断半径 $r_c=0.35L=3.5$。在周期性边界和最小像力约定下，其他粒子相对右下角目标粒子的最小像位移可写成整数对 $(p,q)$，并满足

     $$
     p^2+q^2<3.5^2=12.25,\qquad (p,q)\neq(0,0).
     $$

     逐项计数：

     $$
     \begin{aligned}
     p=0&:\ q=\pm1,\pm2,\pm3,\quad 6\text{ 个};\\
     p=\pm1&:\ q=0,\pm1,\pm2,\pm3,\quad 14\text{ 个};\\
     p=\pm2&:\ q=0,\pm1,\pm2,\quad 10\text{ 个};\\
     p=\pm3&:\ q=0,\pm1,\quad 6\text{ 个}.
     \end{aligned}
     $$

     因此目标粒子受到 $6+14+10+6=36$ 个其他粒子的作用。

   - (2) Lennard--Jones 势为

     $$
     U(r)=4\epsilon\Bigl[\Bigl(\frac{\sigma}{r}\Bigr)^{12}-\Bigl(\frac{\sigma}{r}\Bigr)^{6}\Bigr].
     $$

     其中 $\epsilon$ 表示势阱深度，$\sigma$ 是势能过零点对应的长度尺度。$r<\sigma$ 时排斥项占主导，势能迅速升高；$r>\sigma$ 后吸引项起主要作用并逐渐趋于 $0^-$。由 $\dfrac{dU}{dr}=0$ 得

     $$
     r_{\min}=2^{1/6}\sigma,\qquad U_{\min}=-\epsilon.
     $$

     粒子 $j$ 对粒子 $i$ 的力可写为

     $$
     \mathbf{F}_{ij}=24\epsilon\Bigl[\frac{2\sigma^{12} }{r_{ij}^{14} }-\frac{\sigma^{6} }{r_{ij}^{8} }\Bigr]\mathbf{r}_{ij},\qquad \mathbf{r}_{ij}=\mathbf{r}_i-\mathbf{r}_j.
     $$

   - (3) 速度 Verlet 格式为：先由当前坐标计算力和加速度 $\mathbf{a}_n=\mathbf{F}(\mathbf{r}_n)/m$。位置更新为

     $$
     \mathbf{r}_{n+1}=\mathbf{r}_n+\mathbf{v}_n\Delta t+\tfrac{1}{2}\mathbf{a}_n\Delta t^2.
     $$

     再由新位置计算 $\mathbf{a}_{n+1}=\mathbf{F}(\mathbf{r}_{n+1})/m$。最后更新速度

     $$
     \mathbf{v}_{n+1}=\mathbf{v}_n+\tfrac{1}{2}(\mathbf{a}_n+\mathbf{a}_{n+1})\Delta t.
     $$

     若使用位置 Verlet，则位置递推也可写为 $\mathbf{r}_{n+1}=2\mathbf{r}_n-\mathbf{r}_{n-1}+\mathbf{a}_n\Delta t^2$。

6. **变分法与 Mathematica**

   - (1) 采用自然单位 $\hbar=1$。指数 $\lambda r$ 必须无量纲，因此

     $$
     [r]=E^{-1},\qquad [\lambda]=E.
     $$

     动能项 $-\nabla^2/(2\mu)$ 具有能量量纲，而 $\nabla^2\sim E^2$，所以 $[\mu]=E$。势能项 $ar^3$ 也具有能量量纲，因此 $[a]E^{-3}=E$，即 $[a]=E^4$。

   - (2) Mathematica 中可按如下方式定义波函数、内积和哈密顿量：
     verbatim
     Clear[r, lambda, mu, a]
     $Assumptions = lambda > 0 && mu > 0 && a > 0 && r >= 0;
     psi0[r_] := lambda^(3/2)/Sqrt[Pi] Exp[-lambda r];
     psi1[r_] := lambda^(3/2)/Sqrt[3 Pi] (3 - 2 lambda r) Exp[-lambda r];
     ip[f_, g_] := FullSimplify[Integrate[4 Pi r^2 f[r] g[r], {r, 0, Infinity}]]
     lap[f_] := 1/r^2 D[r^2 D[f, r], r];
     ham[f_] := -lap[f]/(2 mu) + a r^3 f;
     \end{verbatim}

     \item

     正交归一性由球对称内积

     $$
     \langle f|g\rangle=4\pi\int_0^{\infty}r^2f(r)g(r)\,dr
     $$

     给出。计算得

     $$
     \langle\psi_0|\psi_0\rangle=1,\qquad \langle\psi_1|\psi_1\rangle=1,\qquad \langle\psi_0|\psi_1\rangle=0.
     $$

     Mathematica 代码为 \texttt{ip[psi0,psi0]}，\texttt{ip[psi1,psi1]}，\texttt{ip[psi0,psi1]}。

     \item

     哈密顿量矩阵元为

     $$
     H_{ij}=4\pi\int_0^{\infty}r^2\psi_i(r)\hat{H}\psi_j(r)\,dr.
     $$

     对$\{_0,_1\}$得

     $$
     H=\begin{pmatrix}
     \dfrac{\lambda^2}{2\mu}+\dfrac{15a}{2\lambda^3} & \sqrt{3}\Bigl(\dfrac{\lambda^2}{3\mu}-\dfrac{15a}{2\lambda^3}\Bigr)\\[3ex]
     \sqrt{3}\Bigl(\dfrac{\lambda^2}{3\mu}-\dfrac{15a}{2\lambda^3}\Bigr) & \dfrac{7\lambda^2}{6\mu}+\dfrac{75a}{2\lambda^3}
     \end{pmatrix}.
     $$

     基态能量的二维变分上界为

     $$
     E_0^{\mathrm{var} }=\min_{\lambda>0}\lambda_{\min}\bigl(H(\lambda)\bigr),
     $$

     其中$_(H())$ 表示矩阵的较低本征值。Mathematica 中可用 `Eigenvalues[H]` 与 `NMinimize` 实现。

7. **机器学习（随机森林）**
