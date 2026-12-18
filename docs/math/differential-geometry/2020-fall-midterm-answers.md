---
title: "2020 年秋季学期微分几何期中试卷参考解答"
---

# 2020 年秋季学期微分几何期中试卷参考解答

<div class="exam-links">

阅读：[试题](/math/differential-geometry/2020-fall-midterm) / **答案** / [试题+答案](/math/differential-geometry/2020-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/pdf/2020-fall-midterm-answers.pdf) · [⬇️ 下载 PDF（72 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/differential-geometry/pdf/2020-fall-midterm-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/latex/2020-fall-midterm/2020-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/raw/2020-fall-midterm.pdf)

</div>

## 第一部分：基本概念和性质（25 分）

1. 

   $$
   \frac{d}{ds}\begin{pmatrix}\mathbf{t}(s)\\ \mathbf{n}(s)\\ \mathbf{b}(s)\end{pmatrix}
   =\begin{pmatrix}0 & \kappa(s) & 0\\ -\kappa(s) & 0 & \tau(s)\\ 0 & -\tau(s) & 0\end{pmatrix}
   \begin{pmatrix}\mathbf{t}(s)\\ \mathbf{n}(s)\\ \mathbf{b}(s)\end{pmatrix}
   $$

2. 圆柱螺线。

3. (a) $Area(S)=\displaystyle\int_D\sqrt{EG-F^2}\,du\,dv$；
   (b) $K=\dfrac{LN-M^2}{EG-F^2}$；
   (c) $K(p)<0$.

4. $II(\vec v,\vec w)=\langle\mathcal{W}(\vec v),\vec w\rangle$.

5. $\kappa_n(\vec v)=\kappa_1\cos^2\theta+\kappa_2\sin^2\theta$.

## 第二部分：计算和证明题（75 分）

1.

   - (a) 由于 $\{\alpha(s);\mathbf{t}(s),\mathbf{n}(s),\mathbf{b}(s)\}$ 为 $\alpha(s)$ 处的正交标架，可设

     $$
     \omega(s)=\lambda_1(s)\mathbf{t}(s)+\lambda_2(s)\mathbf{n}(s)+\lambda_3(s)\mathbf{b}(s).
     $$

     代入上述方程可得

     $$
     \begin{aligned}
     \kappa(s)\mathbf{n}(s)&=-\lambda_2(s)\mathbf{b}(s)+\lambda_3(s)\mathbf{n}(s)\\
         -\kappa(s)\mathbf{t}(s)+\tau(s)\mathbf{b}(s)&=\lambda_1(s)\mathbf{b}(s)-\lambda_3(s)\mathbf{t}(s)\\
         -\tau(s)\mathbf{n}(s)&=-\lambda_1(s)\mathbf{n}(s)+\lambda_2(s)\mathbf{t}(s)
     \end{aligned}
     $$

     比较两边系数得到 $\lambda_1(s)=\tau(s)$，$\lambda_2(s)=0$，$\lambda_3(s)=\kappa(s)$. 即 $\omega(s)=\tau(s)\mathbf{t}(s)+\kappa(s)\mathbf{b}(s)$.
   - (b) 为证明直纹面

     $$
     \mathbf{r}(s,t)=\alpha(s)+t\omega(s)
     $$

     是可展曲面，只需计算其 Gauss 曲率为零。直接计算可得

     $$
     \begin{aligned}
     r_s&=\dot\alpha+t\dot\omega, \quad r_t=\omega\\
         r_{ss}&=\ddot\alpha+t\ddot\omega, \quad r_{st}=\dot\omega, \quad r_{tt}=0.
     \end{aligned}
     $$

     因此第二基本形式的系数 $N=0$，

     $$
     \begin{aligned}
     M&=\frac{1}{|r_s\wedge r_t|}\langle r_{st},r_s\wedge r_t\rangle\\
         &=\frac{1}{|r_s\wedge r_t|}\left(\dot\omega,\dot\alpha+t\dot\omega,\omega\right)\\
         &=\frac{1}{|r_s\wedge r_t|}\left(\dot\omega,\mathbf{t},\tau\mathbf{t}+\kappa\mathbf{b}\right)
     \end{aligned}
     $$

     而 $\dot\omega$ 满足

     $$
     \begin{aligned}
     \frac{d}{ds}\omega(s)&=\tau(s)\dot{\mathbf{t} }(s)+\dot\tau(s)\mathbf{t}(s)+\kappa(s)\dot{\mathbf{b} }(s)+\dot\kappa(s)\mathbf{b}(s)\\
         &=\dot\tau(s)\mathbf{t}(s)+\dot\kappa(s)\mathbf{b}(s)
     \end{aligned}
     $$

     代入 $M$ 的表达式得到 $M=0$. 从而 Gauss 曲率 $K=0$，曲面为可展曲面。
   - (c) 当 $\omega(s)\equiv\omega_0$ 时，

     $$
     0=\frac{d}{dt}\omega(s)=\dot\tau(s)\mathbf{t}(s)+\dot\kappa(s)\mathbf{b}(s)
     $$

     由于 $\mathbf{t}(s),\mathbf{b}(s)$ 正交，因此 $\tau(s),\kappa(s)$ 均为常数，从而由曲线论基本定理知曲线为圆柱螺线。反过来，如果已知曲线为圆柱螺线，则 $\tau(s),\kappa(s)$ 均为常数，从上述推导过程可知 $\omega(s)$ 为常数。

2.

   - (a) 直接计算可得第一，第二基本形式的系数分别为

     $$
     \begin{aligned}
     E&=G=(1+u^2+v^2)^2, \quad F=0\\
         L&=2, \quad M=0, \quad N=-2
     \end{aligned}
     $$

     从而主曲率为

     $$
     \kappa_1=\frac{2}{(1+u^2+v^2)^2},\quad \kappa_2=-\frac{2}{(1+u^2+v^2)^2}.
     $$

     因此平均曲率 $H=0$，Enneper 曲面是极小曲面.
   - (b) 由 $F=M=0$，可知 Weingarten 变换在基底 $r_u,r_v$ 下的矩阵表示为

     $$
     \begin{pmatrix}E&0\\0&G\end{pmatrix}^{-1}\begin{pmatrix}L&0\\0&N\end{pmatrix}
         =\begin{pmatrix}\frac{L}{E}&0\\0&\frac{N}{G}\end{pmatrix}
     $$

     因此 $r_u,r_v$ 均为主方向，从而参数曲线 $u$-线和 $v$-线均为曲率线。直接计算可得

     $$
     \begin{aligned}
     (r_u,r_{uu},r_{uuu})&=\big((1+v^2-u^2,2uv,2u),(-2u,2v,2),(-2,0,0)\big)\\
         &=\langle(1+v^2-u^2,2uv,2u),(0,-4,4v)\rangle\\
         &=0
     \end{aligned}
     $$

     即参数曲线 $u$-线是平面曲线。同样地，$v$-线也是平面曲线。
   - (c) 设 $\alpha(s)=r(u(s),v(s))$ 为 Enneper 曲面上的渐近曲线，则其切向量

     $$
     \alpha'(s)=u'(s)r_u+v'(s)r_v
     $$

     为渐近方向。因此其法曲率 $\kappa_n(\alpha'(s))\equiv0$，即

     $$
     0=L(u'(s))^2+2Mu'(s)v'(s)+N(v'(s))^2=2\big((u'(s))^2-(v'(s))^2\big).
     $$

     从而 $u'(s)\pm v'(s)=0$. 对参数 $s$ 积分，可得 $u\pm v=const.$ 即 $u\pm v=const.$ 在映射 $r$ 下的象为曲面上的渐近曲线。

3.

   - (a) 由 $\tilde r_u=r_u+\lambda\mathbf{n}_u$，$\tilde r_v=r_v+\lambda\mathbf{n}_v$ 知，曲面 $S$ 和 $\tilde S$ 在对应点的切平面平行，且具有相同的单位法向量 $\tilde{\mathbf{n} }(u,v)=\mathbf{n}(u,v)$.
   - (b) 设主方向 $e_1=ar_u+br_v$，则

     $$
     \kappa_1e_1=\mathcal{W}(e_1)=a\mathcal{W}(r_u)+b\mathcal{W}(r_v)=-(a\mathbf{n}_u+b\mathbf{n}_v).
     $$

     从而

     $$
     a\tilde r_u+b\tilde r_v=e_1+\lambda(a\mathbf{n}_u+b\mathbf{n}_v)=(1-\kappa_1\lambda)e_1. \tag{1}
     $$

     因曲面 $\tilde S$ 的单位法向量 $\tilde{\mathbf{n} }(u,v)=\mathbf{n}(u,v)$，其 Weingarten 变换满足

     $$
     \tilde{\mathcal{W} }(\tilde r_u)=-\mathbf{n}_u,\qquad \tilde{\mathcal{W} }(\tilde r_v)=-\mathbf{n}_v
     $$

     由 (1) 知 $e_1$ 也为 $\tilde p\in\tilde S$ 处的切向量，

     $$
     \begin{aligned}
     \tilde{\mathcal{W} }(e_1)&=\frac{1}{1-\lambda\kappa_1}\tilde{\mathcal{W} }(a\tilde r_u+b\tilde r_v)\\
         &=-\frac{1}{1-\lambda\kappa_1}(a\mathbf{n}_u+b\mathbf{n}_v)\\
         &=\frac{\kappa_1}{1-\lambda\kappa_1}e_1.
     \end{aligned}
     $$

     类似的，也可得到 $e_2$ 为 $\tilde p\in\tilde S$ 处的主方向，其主曲率为 $\kappa_2/(1-\lambda\kappa_2)$.
   - (c) 由 (b) 得

     $$
     \begin{aligned}
     \tilde K&=\tilde\kappa_1\tilde\kappa_2=\frac{\kappa_1\kappa_2}{1-(\kappa_1+\kappa_2)\lambda+\kappa_1\kappa_2\lambda^2}\\
         &=\frac{K}{1-2H\lambda+K\lambda^2}
     \end{aligned}
     $$

     类似的，平均曲率也满足

     $$
     \tilde H=\frac{H-\lambda K}{1-2H\lambda+K\lambda^2}
     $$

     当 $H\equiv\frac{1}{2\lambda}$ 时且 $K\neq0$ 时，$\tilde K=\frac{1}{\lambda^2}$ 为常数。

     注：事实上，在考虑 (c) 时，此题最初的假设条件“Gauss 曲率处处非零”并不是必需的，因为若 $H\equiv\frac{1}{2\lambda}$ 且在某个点 $p\in S$ 处 $K=0$，则 $\tilde H(\tilde p)=\infty$，与 $\tilde S$ 为正则曲面矛盾。因此 $K\neq0$ 在 $S$ 上处处成立。

4.

   - (a) 由 Weingarten 变换的定义 $\mathcal{W}(r_u)=-\mathbf{n}_u$，$\mathcal{W}(r_v)=-\mathbf{n}_v$ 知

     $$
     \begin{aligned}
     \mathcal{W}(\frac{d\alpha}{ds})&=\mathcal{W}(u'(s)r_u+v'(s)r_v)\\
         &=-(u'(s)\mathbf{n}_u+v'(s)\mathbf{n}_v)=-\frac{d\mathbf{n} }{ds}.
     \end{aligned}
     $$

   - (b) 因 $e_1$ 与 $\mathbf{t}$ 的夹角为 $\varphi$，且 $\{e_1,e_2\}$ 与 $\{\mathbf{t},\mathbf{h}\}$ 定向相同，可将 $\mathbf{t},\mathbf{h}$ 表示为

     $$
     \mathbf{t}=e_1\cos\varphi+e_2\sin\varphi,\qquad \mathbf{h}=e_2\cos\varphi-e_1\sin\varphi.
     $$

     由 (a) 可知，

     $$
     \frac{d\mathbf{n} }{ds}(0)=-\mathcal{W}(\frac{d\alpha}{ds}(0))=-\mathcal{W}(\mathbf{t})
     $$

     因此

     $$
     \begin{aligned}
     \tau_g&=-\langle\mathcal{W}(\mathbf{t}),\mathbf{h}\rangle\\
         &=-\langle\mathcal{W}(e_1\cos\varphi+e_2\sin\varphi),e_2\cos\varphi-e_1\sin\varphi\rangle\\
         &=-\langle\kappa_1e_1\cos\varphi+\kappa_2e_2\sin\varphi,e_2\cos\varphi-e_1\sin\varphi\rangle\\
         &=(\kappa_2-\kappa_1)\cos\varphi\sin\varphi
     \end{aligned}
     $$

   - (c) 曲线 $\alpha(s)$ 为曲率线，其切向量 $\mathbf{t}$ 为主方向，因此 $\mathbf{t}=e_1$ 或 $\mathbf{t}=e_2$. 从而夹角 $\varphi=0,\pi/2$. 由 (b) 得 $\tau_g\equiv0$.
