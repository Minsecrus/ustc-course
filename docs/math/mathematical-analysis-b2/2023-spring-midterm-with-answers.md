---
title: "2023 年春季学期数学分析 B2 期中试卷及参考解答"
---

# 2023 年春季学期数学分析 B2 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2023-spring-midterm) / [答案](/math/mathematical-analysis-b2/2023-spring-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2023-spring-midterm-with-answers.pdf) · [⬇️ 下载 PDF（91 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2023-spring-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2023-spring-midterm/2023-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/2023-spring-midterm.pdf)

</div>

1. （15分）讨论函数

   $$
   z=f(x,y)=\begin{cases}\dfrac{x^3-y^3}{x^2+y^2},&x^2+y^2\ne0,\\[1ex]0,&x^2+y^2=0\end{cases}
   $$

   在 $(0,0)$ 处的 (1) 连续；(2) 可偏导；(3) 可微性。

   **【解答】** (1) 连续性：$0\le\left|\dfrac{x^3-y^3}{x^2+y^2}\right|=|x-y|\left|\dfrac{x^2+y^2+xy}{x^2+y^2}\right|\le\dfrac32|x-y|\to0$。

   (2) 偏导数：$f'_x(0,0)=\lim\limits_{x\to0}\dfrac{f(x,0)-f(0,0)}x=1$。同理：$f'_y(0,0)=\lim\limits_{y\to0}\dfrac{f(0,y)-f(0,0)}y=-1$。

   (3) 全微分：

   $$
   \begin{aligned}
   &\lim_{x\to0,y\to0}\frac{f(x,y)-f(0,0)-x+y}{\sqrt{x^2+y^2} }
   =\lim_{x\to0,y\to0}\frac{\frac{x^3-y^3}{x^2+y^2}-x+y}{\sqrt{x^2+y^2} }\\
   &=\lim_{x\to0,y\to0}\frac{x^3-y^3-(x-y)(x^2+y^2)}{(x^2+y^2)^{3/2} }
   =\lim_{x\to0,y\to0}\frac{x^3-y^3-x^3-xy^2+x^2y+y^3}{(x^2+y^2)^{3/2} }\\
   &=\lim_{x\to0,y\to0}\frac{x^2y-xy^2}{(x^2+y^2)^{3/2} }\ne0\quad(\text{该极限不存在}).\quad\text{故不可微。}
   \end{aligned}
   $$

2. （12分，每小题6分）

   1. 设二元函数 $z=f(s,t)$ 有二阶连续偏导数，求 $z=f(xy,x)$ 的偏导数 $\dfrac{\partial^2z}{\partial y\partial x}$。

      **【解答】** $\dfrac{\partial z}{\partial x}=yf'_1+f'_2$。进一步：$\dfrac{\partial^2z}{\partial y\partial x}=f'_1+yxf''_{11}+xf''_{21}$。

   2. 求由方程 $z^3-3xyz=a^3$ 在点 $(0,0,1)$ 附近所确定函数 $z(x,y)$ 的偏导数 $\dfrac{\partial^2z}{\partial y\partial x}$，其中 $a$ 为给定的正常数。

      **【解答】** 设 $F(x,y,z)=z^3-3xyz-a^3$，则 $\dfrac{\partial z}{\partial x}=-\dfrac{F'_x}{F'_z}=\dfrac{yz}{z^2-xy}$，$\dfrac{\partial z}{\partial y}=-\dfrac{F'_y}{F'_z}=\dfrac{xz}{z^2-xy}$。得

      $$
      \begin{aligned}
      \frac{\partial^2z}{\partial y\partial x}&=\frac\partial{\partial y}\left(\frac{\partial z}{\partial x}\right)=\frac\partial{\partial y}\left(\frac{yz}{z^2-xy}\right)\\
      &=\frac{(z+yz'_y)(z^2-xy)-yz(2zz'_y-x)}{(z^2-xy)^2}\\
      &=\frac{\left(z+\frac{xyz}{z^2-xy}\right)(z^2-xy)-yz\left(2z\frac{xz}{z^2-xy}-x\right)}{(z^2-xy)^2}\\
      &=\frac{z(z^4-2xyz^2-x^2y^2)}{(z^2-xy)^3}.
      \end{aligned}
      $$

      所以 $\left.\dfrac{\partial^2z}{\partial y\partial x}\right|_{(0,0,1)}=1$。

      整理注：基点 $(0,0,1)$ 属于原方程当且仅当 $a=1$。此时 $F_z=3\ne0$，上式在该点的值为 $1$。当 $a\ne1$ 时没有通过该点的解支。若讨论一般参数的轴上基点 $(0,0,a)$，则 $F_z=3a^2\ne0$，同一公式在该点给出 $z_{xy}=1/a$。

3. （12分，每小题6分）

   1. 计算二重积分 $\displaystyle\iint_D\frac{1-x^2-y^2}{1+x^2+y^2}\,\mathrm{d} x\,\mathrm{d} y$，其中 $D=\{(x,y)\mid x^2+y^2\le1,\ y\ge0\}$。

      **【解答】** 

      $$
      \begin{aligned}
      \iint_D\frac{1-x^2-y^2}{1+x^2+y^2}\,\mathrm{d} x\,\mathrm{d} y
      &=2\iint_{D_1}\frac{1-x^2-y^2}{1+x^2+y^2}\,\mathrm{d} x\,\mathrm{d} y
      =2\int_0^{\pi/2}\,\mathrm{d}\theta\int_0^1\frac{1-r^2}{1+r^2}r\,\mathrm{d} r\\
      &=\pi\int_0^1\left(\frac2{1+r^2}-1\right)r\,\mathrm{d} r
      =\left.\pi\left(\ln(1+r^2)-\frac12r^2\right)\right|_0^1
      =\pi\left(\ln2-\frac12\right).
      \end{aligned}
      $$

   2. 计算三重积分 $\displaystyle\iiint_V(x+y+z)\,\mathrm{d} v$，其中积分区域 $V$ 由曲面 $z=\sqrt{x^2+y^2}$ 和曲面 $z=\sqrt{1-x^2-y^2}$ 所围成。

      **【解答】** 分析：用三重积分的对称性，第一二项的积分为零。

      解析：$I=\iiint_Vz\,\mathrm{d} v$。由对称性：$\iiint_Vx\,\mathrm{d} v=0$ 和 $\iiint_Vy\,\mathrm{d} v=0$。故有：

      $$
      \begin{split}\iiint_Vz\,\mathrm{d} v&=\int_0^{2\pi}\,\mathrm{d}\theta\int_0^{\pi/4}\,\mathrm{d}\varphi\int_0^1\rho^3\sin\varphi\cos\varphi\,\mathrm{d}\rho\\
      &=\frac\pi2\int_0^{\pi/4}\sin\varphi\cos\varphi\,\mathrm{d}\varphi
      =\left.\frac\pi2\cdot\frac12\sin^2\varphi\right|_0^{\pi/4}=\frac\pi8.\end{split}
      $$

4. （15分）已知 $f(x,y)$ 满足：$f''_{xy}(x,y)=2(y+1)e^x$，$f'_x(x,0)=(1+x)e^x$，$f(0,y)=y^2+2y$。
   (1) 求 $f(x,y)$ 的极值；(2) 用拉格朗日乘数法求 $f(x,y)$ 在条件下 $ye^x=1$ 的极值。

   **【解答】** (1) 由 $f''_{xy}(x,y)=2(y+1)e^x$ 得 $f'_x(x,y)=(1+y)^2e^x+g(x)$。由 $f'_x(x,0)=(1+x)e^x\Rightarrow g(x)=xe^x\Rightarrow f'_x(x,y)=(1+y)^2e^x+xe^x$。再对 $x$ 积分：$f(x,y)=(1+y)^2e^x+(x-1)e^x+h(y)$。由 $f(0,y)=y^2+2y\Rightarrow h(y)=0$。所以 $f(x,y)=(1+y)^2e^x+(x-1)e^x$。下面求 $f(x,y)$ 的极值：

   $$
   \begin{cases}f'_x(x,y)=(1+y)^2e^x+xe^x=0,\\f'_y(x,y)=2(y+1)e^x=0\end{cases}\Rightarrow(x,y)=(0,-1).
   $$

   再：

   $$
   \begin{cases}f''_{xx}(x,y)=(1+y)^2e^x+(x+1)e^x,\\f''_{xy}(x,y)=2(y+1)e^x,\\f''_{yy}(x,y)=2e^x.\end{cases}
   $$

   有 $A=f''_{xx}(0,-1)=1$，$B=f''_{xy}(0,-1)=0$，$C=f''_{yy}(0,-1)=2$。由 $B^2-AC=-2<0$，$A=1>0$，极小值 $f(0,-1)=-1$。

   (2) 从条件中解出 $y=e^{-x}$，代入 $f(x,y)$ 中，可看出有极小值。由拉格朗日乘数法，构造：

   $$
   L(x,y,\lambda)=(1+y)^2e^x+(x-1)e^x+\lambda(ye^x-1).
   $$

   有

   $$
   \begin{cases}(1+y)^2e^x+xe^x+\lambda ye^x=0,\\2(y+1)e^x+\lambda e^x=0,\\ye^x-1=0,\end{cases}\quad\text{即}\quad\begin{cases}(1+y)^2+x+\lambda y=0,\\2(y+1)+\lambda=0,\\ye^x=1\end{cases}\Rightarrow\begin{cases}x=0,\\y=1,\\\lambda=-4.\end{cases}
   $$

   故条件极值点为 $(0,1)$，条件极小值为 $3$。

5. （16分，每小题8分）

   1. 设 $a,b$ 是正数，$\Gamma$ 是椭圆 $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1$，计算第一型曲线积分 $\displaystyle\int_\Gamma|xy|\,\mathrm{d} s$。

      **【解答】** 设 $\Gamma$ 的参数方程为：$x=a\cos\varphi$，$y=b\sin\varphi$，$0\le\varphi\le2\pi$。所以

      $$
      \begin{aligned}
      \int_\Gamma|xy|\,\mathrm{d} s&=ab\int_0^{2\pi}|\cos\varphi\sin\varphi|\sqrt{a^2\sin^2\varphi+b^2\cos^2\varphi}\,\mathrm{d}\varphi\\
      &=4ab\int_0^{\pi/2}\sin\varphi\cos\varphi\sqrt{(a^2-b^2)\sin^2\varphi+b^2}\,\mathrm{d}\varphi\\
      &=2ab\int_0^1\sqrt{(a^2-b^2)t+b^2}\,\mathrm{d} t
      =\left.2ab\frac2{3(a^2-b^2)}\bigl((a^2-b^2)t+b^2\bigr)^{3/2}\right|_0^1\\
      &=\frac{4ab}{3(a^2-b^2)}(a^3-b^3)=\frac{4ab}{3(a+b)}(a^2+b^2+ab).
      \end{aligned}
      $$

      注：以上在 $a>b$ 的情况下推出结论；当 $a<b$ 和 $a=b$ 情况时，所得结论一样。

   2. 设 $a,b,c$ 是常数，$S$ 是圆球面 $x^2+y^2+z^2=R^2$（$R>0$），计算第一型曲面积分 $\displaystyle\oiint_S(ax+by+cz)^2\,\mathrm{d} S$。

      **【解答】** 由对称性可知有：$\oiint_Sxy\,\mathrm{d} S=\oiint_Syz\,\mathrm{d} S=\oiint_Szx\,\mathrm{d} S=0$，且 $\oiint_Sx^2\,\mathrm{d} S=\oiint_Sy^2\,\mathrm{d} S=\oiint_Sz^2\,\mathrm{d} S$。因此

      $$
      \begin{aligned}
      \oiint_S(ax+by+cz)^2\,\mathrm{d} S&=\oiint_S(a^2+b^2+c^2)x^2\,\mathrm{d} S
      =\frac{a^2+b^2+c^2}3\oiint_S(x^2+y^2+z^2)\,\mathrm{d} S\\
      &=\frac{a^2+b^2+c^2}3\oiint_SR^2\,\mathrm{d} S=\frac{a^2+b^2+c^2}3\cdot4\pi R^4.
      \end{aligned}
      $$

6. （10分）证明曲面 $z+\sqrt{x^2+y^2+z^2}=x^3f\left(\dfrac yx\right)$ 上任意点处的切平面在 $Oz$ 轴上的截距与切点到原点的距离之比为常数，并求此常数。

   **【解答】** 令 $r=\sqrt{x^2+y^2+z^2}$，则 $r$ 表示点 $(x,y,z)$ 到原点的距离。设 $u=\dfrac yx$，且 $F(x,y,z)=z+r-x^3f(u)$。则

   $$
   F'_x(x,y,z)=\frac xr-3x^2f(u)+xyf'(u),\quad F'_y(x,y,z)=\frac yr-x^2f'(u),\quad F'_z(x,y,z)=\frac zr+1.
   $$

   则曲面在任意点 $(x,y,z)$ 的切平面方程为：

   $$
   F'_x(x,y,z)(X-x)+F'_y(x,y,z)(Y-y)+F'_z(x,y,z)(Z-z)=0,
   $$

   即 $F'_xX+F'_yY+F'_zZ=F'_xx+F'_yy+F'_zz=-2(r+z)$。当 $F'_xF'_y\ne0$ 时，可写成截距式方程：

   $$
   \frac X{-\frac{2(r+z)}{F'_x} }+\frac Y{-\frac{2(r+z)}{F'_y} }+\frac Z{-\frac{2(r+z)}{F'_z} }=1.
   $$

   切平面在 $Oz$ 轴上的截距为：$c=-\dfrac{2(r+z)}{F'_z}=-\dfrac{2(r+z)}{z/r+1}=-2r$。故截距与切点到原点的距离为：$-2$。

7. （10分）设 $f(x,y)$ 为开区域 $D\subseteq\mathbb R^2$ 上的连续可偏导函数，$u,v$ 为 $\mathbb R^2$ 上夹角为 $a$ 的单位向量。证明：

   $$
   \left(\left(\frac{\partial f}{\partial x}\right)^2+\left(\frac{\partial f}{\partial y}\right)^2\right)\sin^2a\le2\left(\left(\frac{\partial f}{\partial u}\right)^2+\left(\frac{\partial f}{\partial v}\right)^2\right).
   $$

   **【解答】** 设方向 $u$ 的方向角为 $\theta$，则 $u$ 的方向余弦为 $\{\cos\theta,\sin\theta\}$，$v$ 的方向余弦为 $\{\cos(\theta+a),\sin(\theta+a)\}$。于是：

   $$
   \frac{\partial f}{\partial u}=\frac{\partial f}{\partial x}\cos\theta+\frac{\partial f}{\partial y}\sin\theta,\quad
   \frac{\partial f}{\partial v}=\frac{\partial f}{\partial x}\cos(\theta+a)+\frac{\partial f}{\partial y}\sin(\theta+a).
   $$

   有

   $$
   \frac{\partial f}{\partial u}\sin(\theta+a)=\frac{\partial f}{\partial x}\cos\theta\sin(\theta+a)+\frac{\partial f}{\partial y}\sin\theta\sin(\theta+a),
   $$

   和

   $$
   \frac{\partial f}{\partial v}\sin\theta=\frac{\partial f}{\partial x}\cos(\theta+a)\sin\theta+\frac{\partial f}{\partial y}\sin(\theta+a)\sin\theta.
   $$

   得

   $$
   \begin{aligned}
   \frac{\partial f}{\partial u}\sin(\theta+a)-\frac{\partial f}{\partial v}\sin\theta
   &=\frac{\partial f}{\partial x}\cos\theta\sin(\theta+a)-\frac{\partial f}{\partial x}\cos(\theta+a)\sin\theta\\
   &=\frac{\partial f}{\partial x}\bigl(\cos\theta\sin(\theta+a)-\cos(\theta+a)\sin\theta\bigr)=\frac{\partial f}{\partial x}\sin a.
   \end{aligned}
   $$

   设 $\sin a\ne0$ 时（当 $\sin a=0$ 时不等式成立），于是：

   $$
   \frac{\partial f}{\partial x}=\frac1{\sin a}\left(\frac{\partial f}{\partial u}\sin(\theta+a)-\frac{\partial f}{\partial v}\sin\theta\right).
   $$

   同理：由 $\dfrac{\partial f}{\partial u}=\dfrac{\partial f}{\partial x}\cos\theta+\dfrac{\partial f}{\partial y}\sin\theta$，$\dfrac{\partial f}{\partial v}=\dfrac{\partial f}{\partial x}\cos(\theta+a)+\dfrac{\partial f}{\partial y}\sin(\theta+a)$，有

   $$
   \frac{\partial f}{\partial u}\cos(\theta+a)=\frac{\partial f}{\partial x}\cos\theta\cos(\theta+a)+\frac{\partial f}{\partial y}\sin\theta\cos(\theta+a),
   $$

   和

   $$
   \frac{\partial f}{\partial v}\cos\theta=\frac{\partial f}{\partial x}\cos(\theta+a)\cos\theta+\frac{\partial f}{\partial y}\sin(\theta+a)\cos\theta.
   $$

   得

   $$
   \begin{aligned}
   \frac{\partial f}{\partial u}\cos(\theta+a)-\frac{\partial f}{\partial v}\cos\theta
   &=\frac{\partial f}{\partial y}\sin\theta\cos(\theta+a)-\frac{\partial f}{\partial y}\sin(\theta+a)\cos\theta\\
   &=\frac{\partial f}{\partial y}\bigl(\sin\theta\cos(\theta+a)-\sin(\theta+a)\cos\theta\bigr)=-\frac{\partial f}{\partial y}\sin a.
   \end{aligned}
   $$

   于是：

   $$
   \frac{\partial f}{\partial x}=\frac1{\sin a}\left(\frac{\partial f}{\partial u}\sin(\theta+a)-\frac{\partial f}{\partial v}\sin\theta\right),\quad
   \frac{\partial f}{\partial y}=-\frac1{\sin a}\left(\frac{\partial f}{\partial u}\cos(\theta+a)-\frac{\partial f}{\partial v}\cos\theta\right).
   $$

   故：

   $$
   \begin{aligned}
   \left(\frac{\partial f}{\partial x}\right)^2+\left(\frac{\partial f}{\partial y}\right)^2
   &=\frac1{\sin^2a}\left(\left(\frac{\partial f}{\partial u}\right)^2+\left(\frac{\partial f}{\partial v}\right)^2-2\frac{\partial f}{\partial u}\frac{\partial f}{\partial v}\cos a\right)\\
   &\le\frac1{\sin^2a}\left(\left(\frac{\partial f}{\partial u}\right)^2+\left(\frac{\partial f}{\partial v}\right)^2+2\left|\frac{\partial f}{\partial u}\right|\left|\frac{\partial f}{\partial v}\right|\right)\\
   &\le\frac2{\sin^2a}\left(\left(\frac{\partial f}{\partial u}\right)^2+\left(\frac{\partial f}{\partial v}\right)^2\right).
   \end{aligned}
   $$

   于是：$\left(\left(\dfrac{\partial f}{\partial x}\right)^2+\left(\dfrac{\partial f}{\partial y}\right)^2\right)\sin^2a\le2\left(\left(\dfrac{\partial f}{\partial u}\right)^2+\left(\dfrac{\partial f}{\partial v}\right)^2\right)$。

8. （10分）二元函数 $f(x,y)$ 被称为凸函数是指：对任意 $(x_1,y_1),(x_2,y_2)\in\mathbb R^2$，$t\in[0,1]$，都有如下不等式：

   $$
   f(tx_1+(1-t)x_2,ty_1+(1-t)y_2)\le tf(x_1,y_1)+(1-t)f(x_2,y_2).
   $$

   假设函数 $f$ 是可微的，求证：$f$ 是凸函数等当且仅当对任意 $(x_1,y_1),(x_2,y_2)\in\mathbb R^2$，有

   $$
   (x_1-x_2)f'_x(x_1,y_1)+(y_1-y_2)f'_y(x_1,y_1)\ge f(x_1,y_1)-f(x_2,y_2).
   $$

   **【解答】** 必要性：$f(x_1+t(x_2-x_1),y_1+t(y_2-y_1))\le f(x_1,y_1)+t\bigl(f(x_2,y_2)-f(x_1,y_1)\bigr)$。有：

   $$
   f(x_1+t(x_2-x_1),y_1+t(y_2-y_1))-f(x_1,y_1)\le t\bigl(f(x_2,y_2)-f(x_1,y_1)\bigr),\quad t\in(0,1).
   $$

   上式乘 $\dfrac1t$，令 $t\to0^+$，即得必要性。

   充分性：$t\in(0,1)$，记 $P_t=((1-t)x_1+tx_2,(1-t)y_1+ty_2)$。有：

   $$
   \begin{split}&[(1-t)x_1+tx_2-x_2]\frac{\partial f}{\partial x}(P_t)+[(1-t)y_1+ty_2-y_2]\frac{\partial f}{\partial y}(P_t)\\
   &=(1-t)(x_1-x_2)\frac{\partial f}{\partial x}(P_t)+(1-t)(y_1-y_2)\frac{\partial f}{\partial y}(P_t)\ge f(P_t)-f(x_2,y_2),\end{split}\tag{1}
   $$

   $$
   \begin{split}&[(1-t)x_1+tx_2-x_1]\frac{\partial f}{\partial x}(P_t)+[(1-t)y_1+ty_2-y_1]\frac{\partial f}{\partial y}(P_t)\\
   &=t(x_2-x_1)\frac{\partial f}{\partial x}(P_t)+t(y_2-y_1)\frac{\partial f}{\partial y}(P_t)\ge f(P_t)-f(x_1,y_1).\end{split}\tag{2}
   $$

   又：$(1)\times t+(2)\times(1-t)\Rightarrow0\ge f(P_t)-tf(x_2,y_2)-(1-t)f(x_1,y_1)$。

   整理注：解析原文中必要性第二式右端误作 $t\bigl(f(x_2,y_2)+f(x_1,y_1)\bigr)$；(1) 式第二行误作 $(1-t)(x_1,x_2)\frac{\partial f}{\partial x}(P_t)+(1-t)(y_1,y_2)\frac{\partial f}{\partial x}(P_t)$；(2) 式第一行漏写 $\frac{\partial f}{\partial x}(P_t)$。以上已按上下文改正。
