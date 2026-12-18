---
title: "2023 年春季学期数学分析 A2 期末试卷及参考解答"
---

# 2023 年春季学期数学分析 A2 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2023-spring-final) / [答案](/math/mathematical-analysis-a2/2023-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2023-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（92 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2023-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2023-spring-final/2023-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2023-spring-final.pdf)

</div>

1. （15 分）
   设函数 $z=z(x,y)$ 是由 $z=x+y\varphi(z)$ 所确定的隐函数，$u=f(z)$，求 $\partial_x(\varphi^2(z)\partial_xu)$.

   **【解答】** 设 $f,\varphi$ 二阶可微，并在 $D=1-y\varphi'(z)\ne0$ 的局部分支上讨论。隐函数求导得

   $$
   z_x=\frac1D,\qquad z_y=\frac{\varphi(z)}D,
   $$

   故 $u_x=\dfrac{f'(z)}D$，$u_y=\varphi(z)u_x$。

   **解法一（直接计算）**：$\varphi^2(z)\partial_xu=\dfrac{\varphi^2(z)f'(z)}{1-y\varphi'(z)}$ 看作 $z$（及 $y$）的函数，对 $x$ 求导只需对 $z$ 求导再乘 $z_x=1/D$：

   $$
   \boxed{\partial_x\bigl(\varphi^2(z)\partial_xu\bigr)
   =\frac{2\varphi\varphi'f'+\varphi^2f''}{D^2}+\frac{y\varphi^2\varphi''f'}{D^3} },
   $$

   其中 $D=1-y\varphi'(z)$，各函数均在 $z$ 处取值。

   **解法二（化为 $u_{yy}$）**：由 $z_y=\varphi z_x$ 得 $\partial_y\varphi(z)=\varphi'z_y=\varphi\,\varphi'z_x=\varphi\,\partial_x\varphi(z)$。于是

   $$
   u_{yy}=\partial_y(\varphi u_x)=(\partial_y\varphi)u_x+\varphi\,\partial_x(u_y)
   =\varphi(\partial_x\varphi)u_x+\varphi\,\partial_x(\varphi u_x)
   =\partial_x(\varphi^2u_x),
   $$

   即所求量等于 $\dfrac{\partial^2u}{\partial y^2}$，展开即得上式。

2. （15 分）
   求函数 $f(x,y)=x+y+xy$ 在曲线 $x^2+xy+y^2=3$ 上的最大方向导数。

   **【解答】** 在每一点，方向导数的最大值为 $|\nabla f|$，其中 $\nabla f=(1+y,1+x)$。令 $s=x+y,\ p=xy$。由约束 $s^2-p=3$，得 $p=s^2-3$，且

   $$
   (x-y)^2=s^2-4p=12-3s^2\ge0,
   $$

   所以 $s\in[-2,2]$。于是

   $$
   |\nabla f|^2=2+2s+s^2-2p=9-(s-1)^2\le9.
   $$

   当 $s=1,\ p=-2$，即 $(x,y)=(2,-1)$ 或 $(-1,2)$ 时达到上界。故最大方向导数为 $\boxed3$，分别沿 $(0,1)$、$(1,0)$ 方向取得。

3. （15 分）
   令区域 $D=\left\{(x,y)\in\mathbb R^2:r^2\le\frac{x^2}{a^2}+\frac{y^2}{b^2}\le R^2,\ R>r>0\right\}$. 计算极限

   $$
   \lim_{r\to0_+,R\to+\infty}\iint_D\frac{e^{-\left(\frac{x^2}{a^2}+\frac{y^2}{b^2}\right)} }{\sqrt{\frac{x^2}{a^2}+\frac{y^2}{b^2} } }\,\,\mathrm{d} x\,\mathrm{d} y.
   $$

   **【解答】** 令 $x=|a|\rho\cos\theta,\ y=|b|\rho\sin\theta$（题式要求 $ab\ne0$），雅可比行列式为 $|ab|\rho$。在有限环带上

   $$
   \iint_D\frac{e^{-\left(\frac{x^2}{a^2}+\frac{y^2}{b^2}\right)} }{\sqrt{\frac{x^2}{a^2}+\frac{y^2}{b^2} } }\,\,\mathrm{d} x\,\mathrm{d} y
   =\int_0^{2\pi}\,\mathrm{d}\theta\int_r^R\frac{e^{-\rho^2} }{\rho}|ab|\rho\,\,\mathrm{d}\rho
   =2\pi|ab|\int_r^Re^{-\rho^2}\,\mathrm{d}\rho.
   $$

   令 $r\to0_+,\ R\to+\infty$，由 $\displaystyle\int_0^{+\infty}e^{-\rho^2}\,\mathrm{d}\rho=\frac{\sqrt\pi}2$，所求极限为 $\boxed{\pi^{3/2}|ab|}$。

4. （15 分）
   设 $\Sigma_+$ 是椭球面 $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}+\dfrac{z^2}{c^2}=1$ 的上半部分，即 $z\ge0,\ a,b,c>0$，法向朝上，计算第二型曲面积分

   $$
   \iint_{\Sigma_+}\frac{zx}{a^2}\,\mathrm{d} y\,\mathrm{d} z+\frac{yz}{b^2}\,\mathrm{d} z\,\mathrm{d} x+\frac{z^2}{c^2}\,\mathrm{d} x\,\mathrm{d} y.
   $$

   **【解答】** 设 $\mathbf F=\left(\dfrac{zx}{a^2},\dfrac{yz}{b^2},\dfrac{z^2}{c^2}\right)$，$\Omega_+$ 为上半椭球体。补上 $z=0$ 的底面，该面上 $\mathbf F=\mathbf 0$，通量为零；而 $\Sigma_+$ 上指定的向上法向即 $\Omega_+$ 的外法向。由 Gauss 公式，原积分为

   $$
   \left(\frac1{a^2}+\frac1{b^2}+\frac2{c^2}\right)\iiint_{\Omega_+}z\,\,\mathrm{d} V.
   $$

   代换 $(x,y,z)=(au,bv,cw)$，由 $w$ 层截面积 $\pi(1-w^2)$ 得

   $$
   \iiint_{\Omega_+}z\,\,\mathrm{d} V=abc^2\pi\int_0^1w(1-w^2)\,\,\mathrm{d} w
   =\frac{\pi abc^2}{4}.
   $$

   故

   $$
   \boxed{\iint_{\Sigma_+}\cdots=\frac{\pi}{4}\left(\frac{bc^2}{a}+\frac{ac^2}{b}+2ab\right)}.
   $$

5. （10 分）
   圆盘 $D=(x,y)\in\mathbb R^2:(x-1)^2+(y-1)^2\le4$. 设二元函数 $f(x,y)\in C^2(D)$ 满足 $f(1,1)=0$，$f$ 在 $(1,1)$ 处取到极值，以及存在常数 $M>0$ 使得对任意 $(x,y)\in D$ 都有 $|\partial_x^2f(x,y)|\le M$，$|\partial_{xy}^2f(x,y)|\le M$，$|\partial_y^2f(x,y)|\le M$. 证明：

   $$
   \iint_{[0,1]^2}f(x,y)\,\,\mathrm{d} x\,\mathrm{d} y\le\frac{7M}{12}.
   $$

   **【解答】** 由于 $(1,1)$ 是 $D$ 的内部极值点，$\nabla f(1,1)=\mathbf 0$。任取 $(x,y)\in[0,1]^2$，连接它与 $(1,1)$ 的线段长度不超过 $\sqrt2<2$，包含于 $D$。沿线段使用带 Lagrange 余项的 Taylor 公式，存在线段上某点 $\xi$ 使

   $$
   f(x,y)=\frac12\left[f_{xx}(\xi)(x-1)^2
   +2f_{xy}(\xi)(x-1)(y-1)+f_{yy}(\xi)(y-1)^2\right].
   $$

   故

   $$
   f(x,y)\le |f(x,y)|\le\frac M2\bigl(|x-1|+|y-1|\bigr)^2=\frac M2(2-x-y)^2.
   $$

   积分并令 $u=1-x,\ v=1-y$，

   $$
   \iint_{[0,1]^2}f\,\,\mathrm{d} x\,\mathrm{d} y
   \le\frac M2\int_0^1\!\!\int_0^1(u+v)^2\,\,\mathrm{d} u\,\mathrm{d} v
   =\frac M2\left(\frac13+\frac12+\frac13\right)
   =\frac{7M}{12}.
   $$

6. （10 分）
   证明二元函数泰勒公式的唯一性：若有

   $$
   \sum_{i+j=0}^{n}A_{ij}x^iy^j+o\left(\sqrt{x^2+y^2}^{\,n}\right)=0\quad((x,y)\to(0,0)).
   $$

   证明：$A_{ij}=0$，其中 $i,j$ 是非负整数，$i+j=0,1,\cdots,n$.

   **【解答】** 令 $P=\sum_{i+j\le n}A_{ij}x^iy^j$。题设给出 $P=o\bigl((x^2+y^2)^{n/2}\bigr)$。若 $P$ 不恒为零，记其最低次非零齐次部分为 $P_m$，$0\le m\le n$。对任意单位向量 $e$ 及 $t>0$，

   $$
   P(te)=t^mP_m(e)+O(t^{m+1})=o(t^n).
   $$

   除以 $t^m$ 后令 $t\to0^+$，得 $P_m(e)=0$。由齐次性，$P_m$ 在所有非零点为零，从而作为多项式恒为零（$m=0$ 时它是零常数），与选择矛盾。因此 $P$ 恒为零，其所有单项式系数 $A_{ij}=0$。

7. （10 分）
   证明：对任意实数 $x>0,\ y\in\mathbb R$，都有 $xy\le x\log x-x+e^y$.

   **【解答】** 令 $t=y-\log x$。由 $e^t\ge1+t$（当且仅当 $t=0$ 取等号；这可由 $e^t-1-t$ 的导数 $e^t-1$ 在 $t=0$ 左负右正得出），

   $$
   e^y=xe^t\ge x(1+y-\log x).
   $$

   移项得 $xy\le x\log x-x+e^y$，等号当且仅当 $y=\log x$。

8. （10 分）
   设函数 $f(x,y)\in C^2(R)$ 且满足 $f(0,0)=0$，$\Delta f=x^2+y^2$. 设 $\Gamma:\{x^2+y^2=1\}$ 为单位圆周。

   1. 证明：$\displaystyle\int_0^1 f_x(x(u),y(u))x'(u)+f_y(x(u),y(u))y'(u)\,\,\mathrm{d} u=f(x(t),y(t))-f(x(0),y(0))$.

      **【解答】** （原卷积分上限印作 $1$，按右端应为 $t$。）取曲线的分段 $C^1$ 参数表示 $\gamma(u)=(x(u),y(u))$。在每个光滑参数段上由链式法则，

      $$
      \frac{\,\mathrm{d} }{\,\mathrm{d} u}f(\gamma(u))
      =f_x(x(u),y(u))x'(u)+f_y(x(u),y(u))y'(u).
      $$

      由微积分基本定理逐段积分并相加，内部分段端点值抵消，得到

      $$
      \int_0^t\left[f_x(x(u),y(u))x'(u)+f_y(x(u),y(u))y'(u)\right]\,\mathrm{d} u
      =f(x(t),y(t))-f(x(0),y(0)).
      $$

   2. 计算曲线积分 $\displaystyle\int_\Gamma f(x,y)\,\,\mathrm{d}\ell$.

      **【解答】** 令 $g=\dfrac{(x^2+y^2)^2}{16}$，则 $\Delta g=x^2+y^2$，所以 $h=f-g$ 是调和函数，且 $h(0,0)=0$。由调和函数的平均值性质，$h$ 在单位圆周上的平均值为 $h(0,0)=0$；而圆周上恒有 $g=\dfrac1{16}$。故

      $$
      \int_\Gamma f\,\,\mathrm{d}\ell=\int_\Gamma g\,\,\mathrm{d}\ell=\frac{2\pi}{16}=\boxed{\frac{\pi}{8} }.
      $$
