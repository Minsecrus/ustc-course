---
title: "2024 年春季学期数学分析 B2 期中试卷（A 卷）参考解答"
---

# 2024 年春季学期数学分析 B2 期中试卷（A 卷）参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2024-spring-midterm) / **答案** / [试题+答案](/math/mathematical-analysis-b2/2024-spring-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2024-spring-midterm-answers.pdf) · [⬇️ 下载 PDF（80 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2024-spring-midterm-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2024-spring-midterm/2024-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/2024-spring-midterm.pdf)

</div>

1.

   - (1) $\operatorname{\mathbf{grad} }u=\left(\dfrac{\partial u}{\partial x},\dfrac{\partial u}{\partial y},\dfrac{\partial u}{\partial z}\right)=(yz,zx,xy)$，$\dfrac{\partial u}{\partial\vec e}=\left.\operatorname{\mathbf{grad} }u\right|_{(1,2,1)}\cdot\dfrac{\vec e}{|\vec e|}=\dfrac{5\sqrt6}6$。

     建议：算出梯度给2分；给出方向导数与梯度的关系公式再给2分；最终算对结果再得1分。

   - (2) 设所求平面方程为 $\lambda(2x+y-z-2)+\mu(3x-2y-2z+1)=0$，其中 $\lambda,\mu$ 是不全为零的实数。即 $(2\lambda+3\mu)x+(\lambda-2\mu)y+(-\lambda-2\mu)z+(-2\lambda+\mu)=0$。由题意知 $(2\lambda+3\mu,\lambda-2\mu,-\lambda-2\mu)\cdot(3,2,3)=0$，从而 $3(2\lambda+3\mu)+2(\lambda-2\mu)+3(-\lambda-2\mu)=0$。推得 $\mu=5\lambda$，进而知本题所求的平面方程是 $17x-9y-11z+3=0$。

     估计这道题，多半的同学不会这么去做，他们会先去求出直线 $l$ 的点向式方程 $\dfrac{x-1}{-4}=\dfrac{y-1}1=\dfrac{z-1}{-7}$（2分），然后求出待求平面的法向量是 $n_1=s\times(3,2,3)=(17,-9,-11)$（2分），给出最终答案（1分）。

   - (3) 答 $\left.\,\mathrm{d} u\right|_{x=1}=(a+ab+b^2)\,\mathrm{d} x$。建议：令 $t=f(x,x)$，则 $\left.\,\mathrm{d} t\right|_{x=1}=f'_1\,\mathrm{d} x+f'_2\,\mathrm{d} x=(a+b)\,\mathrm{d} x$（2分）；

     $$
     \left.\,\mathrm{d} u\right|_{x=1}=\left.f'_1\right|_{x=1}\,\mathrm{d} x+\left.f'_2\right|_{x=1}\,\mathrm{d} t=a\,\mathrm{d} x+b\,\mathrm{d} t=(a+ab+b^2)\,\mathrm{d} x.\quad\text{（3分）}
     $$

   - (4) 令 $D=[0,\pi]\times[0,1]$，

     $$
     I=\iint_Dx\cos xy\,\mathrm{d} x\,\mathrm{d} y=\int_0^\pi\,\mathrm{d} x\int_0^1x\cos xy\,\mathrm{d} y=\int_0^\pi\sin x\,\mathrm{d} x=2.
     $$

     建议：交换积分次序给3分，算对结果再得2分。

   - (5) 令 $F(x,y,z)=f(yz,y-x)$，则 $F'_x=f'_1\cdot0+f'_2\cdot(-1)=-f'_2$；$F'_y=zf'_1+f'_2$；$F'_z=yf'_1$。因此

     $$
     \frac{\partial z}{\partial x}=-\frac{F'_x}{F'_z}=\frac{f'_2}{yf'_1},\qquad\frac{\partial z}{\partial y}=-\frac{F'_y}{F'_z}=-\frac{zf'_1+f'_2}{yf'_1}.
     $$

     建议：这道题的步骤总共5个算式，每式1分。

   - (6) 区域 $D$ 关于 $x$ 轴对称，记 $D_1:0\le\theta\le\frac\pi2$，$0\le r\le1$，由奇偶对称性，可得

     $$
     I=\iint_D\frac1{1+x^2+y^2}\,\mathrm{d} x\,\mathrm{d} y+0=2\iint_{D_1}\frac r{1+r^2}\,\mathrm{d} r\,\mathrm{d}\theta
     =2\int_0^{\pi/2}\,\mathrm{d}\theta\int_0^1\frac r{1+r^2}\,\mathrm{d} r=\frac{\ln2}2\pi.
     $$

     建议：利用了奇偶性化简得1分；后面利用极坐标换元得2分，最终算对结果再得2分。

   - (7) 答 $I=f(2,4)+f(1,3)-f(1,4)-f(2,3)$。建议：

     $$
     I\overset{2\text{分} }=\int_1^2\,\mathrm{d} x\int_3^4\frac\partial{\partial y}(f'_x)\,\mathrm{d} y
     \overset{2\text{分} }=\int_1^2\bigl(f'_x(x,4)-f'_x(x,3)\bigr)\,\mathrm{d} x
     \overset{1\text{分} }=\left.\bigl(f(x,4)-f(x,3)\bigr)\right|_1^2.
     $$

2. $\dfrac{\partial z}{\partial x}=2(x^2+y+x)e^{2x+y}=0$，$\dfrac{\partial z}{\partial y}=(x^2+y+1)e^{2x+y}=0$，得驻点 $(1,-2)$（4分）。进一步有

   $$
   A=\left.\frac{\partial^2z}{\partial x^2}\right|_{(1,-2)}=6,\quad B=\left.\frac{\partial^2z}{\partial x\partial y}\right|_{(1,-2)}=2,\quad C=\left.\frac{\partial^2z}{\partial y^2}\right|_{(1,-2)}=1.\quad\text{（4分）}
   $$

   则 $AC-B^2>0$，且 $A>0$，故极小值为 $z(1,-2)=-1$（2分）。

   整理注：原答案中 $\frac{\partial z}{\partial y}$ 误作 $2(x^2+y+1)e^{2x+y}$，此处已改正，驻点不变。

3. 

   $$
   I=\int_0^1\,\mathrm{d} z\iint_{x^2+y^2\le z^2}(x^2+y^2)\,\mathrm{d} x\,\mathrm{d} y=\int_0^1\,\mathrm{d} z\int_0^{2\pi}\,\mathrm{d}\theta\int_0^zr^2r\,\mathrm{d} r=\frac\pi{10}.
   $$

   建议：给出切薄片的式子得4分，在薄片上用极坐标换元再得4分，最终算对结果再得4分。

4. 

   $$
   \begin{aligned}
   \left.\frac{\partial f}{\partial\vec e}\right|_{(0,0)}&=\lim_{t\to0}\frac{f(0+t\cos\theta,0+t\sin\theta)-f(0,0)}t\\
   &=\lim_{t\to0}\frac1t\frac{(t\cos\theta)^2(t\sin\theta)^2}{((t\cos\theta)^2+(t\sin\theta)^2)^{3/2} }\quad\text{（4分）}\\
   &=\lim_{t\to0}\frac{t^4\cos^2\theta\sin^2\theta}{t|t^3|}.
   \end{aligned}
   $$

   所以 $f$ 只能在 $\theta=0,\frac\pi2,\pi,\frac{3\pi}2$ 方向上存在方向导数，且值全为 $0$（2分）。

   显然 $f'_x(0,0)=f'_y(0,0)=0$，且若 $f(x,y)$ 在 $(0,0)$ 处可微，由公式 $\left.\dfrac{\partial f}{\partial\vec e}\right|_{(0,0)}=f'_x(0,0)\cos\theta+f'_y(0,0)\sin\theta=0$，矛盾！（4分）

5. $\Omega$ 在 $xOy$ 平面上的投影区域 $D$ 是 $(x-1)^2+y^2=1$ 围成的圆盘，其极坐标表示为：$x=r\cos\theta$，$y=r\sin\theta$，其中 $-\frac\pi2\le\theta\le\frac\pi2$，$0\le r\le2\cos\theta$（2分）。所以

   $$
   \begin{aligned}
   V&\overset{3\text{分} }=\iint_D\bigl(2x-(x^2+y^2)\bigr)\,\mathrm{d} x\,\mathrm{d} y
   \overset{2\text{分} }=\iint_{\substack{-\pi/2\le\theta\le\pi/2\\0\le r\le2\cos\theta} }(2r\cos\theta-r^2)r\,\mathrm{d} r\,\mathrm{d}\theta\\
   &\overset{2\text{分} }=\int_{-\pi/2}^{\pi/2}\,\mathrm{d}\theta\int_0^{2\cos\theta}(2r\cos\theta-r^2)r\,\mathrm{d} r
   \overset{2\text{分} }=\frac83\int_0^{\pi/2}\cos^4\theta\,\mathrm{d}\theta\overset{1\text{分} }=\frac\pi2.
   \end{aligned}
   $$

6. 设 $f(x,y,z)=x^2+2y-2z+3$，由于 $f'_y=2\ne0$，$f'_z=-2\ne0$。所以函数 $f$ 在区域 $\Omega$ 的内部无驻点，必在边界上取得最值（2分）。令 $F(x,y,z,\lambda)=x^2+2y-2z+3+\lambda(x^2+y^2+z^2-1)$（1分）。由

   $$
   \begin{cases}F'_x=2x+2\lambda x=0,\\F'_y=2+2\lambda y=0,\\F'_z=-2+2\lambda z=0,\\x^2+y^2+z^2=1\end{cases}\quad\text{（2分）}
   $$

   得出驻点为 $P_1=\left(0,-\frac{\sqrt2}2,\frac{\sqrt2}2\right)$，$P_2=\left(0,\frac{\sqrt2}2,-\frac{\sqrt2}2\right)$（2分）。而 $f(P_1)=3-2\sqrt2$，$f(P_2)=3+2\sqrt2$，所以 $f(x,y,z)$ 在闭区域 $\Omega$ 上的最小值为 $3-2\sqrt2$，最大值为 $3+2\sqrt2$。显然，$f$ 与 $\sqrt f$ 有相同的最值点，所以 $\sqrt f$ 的最小值是 $\sqrt2-1$，最大值为 $\sqrt2+1$（2分）。所以有

   $$
   \begin{split}\frac{(4\sqrt2-4)\pi}3&=\iiint_\Omega(\sqrt2-1)\,\mathrm{d} v
   \le\iiint_\Omega\sqrt{x^2+2y-2z+3}\,\mathrm{d} v\\
   &\le\iiint_\Omega(\sqrt2+1)\,\mathrm{d} v=\frac{(4\sqrt2+4)\pi}3.\end{split}\quad\text{（3分）}
   $$

   整理注：原答案最后一式中被积函数误作 $\sqrt{x^2+2y-2z+5}$，此处已改正。

7. 在点 $(0,0)$ 展开 $f(x,y)$ 得

   $$
   f(x,y)=\left.\frac12\left(x^2\frac{\partial^2f}{\partial x^2}+2xy\frac{\partial^2f}{\partial x\partial y}+y^2\frac{\partial^2f}{\partial y^2}\right)\right|_{(\theta x,\theta y)},
   $$

   其中 $\theta\in(0,1)$（3分）。记

   $$
   (u,v,w)=\left.\left(\frac{\partial^2f}{\partial x^2},\sqrt2\frac{\partial^2f}{\partial x\partial y},\frac{\partial^2f}{\partial y^2}\right)\right|_{(\theta x,\theta y)},
   $$

   则 $f(x,y)=\frac12(ux^2+\sqrt2vxy+wy^2)$。由于 $\|(u,v,w)\|=\sqrt{(f''_{xx})^2+2(f''_{xy})^2+(f''_{yy})^2}\le1$ 及 $\|(x^2,\sqrt2xy,y^2)\|=x^2+y^2$，于是利用 Cauchy-Schwarz 不等式有

   $$
   |(u,v,w)\cdot(x^2,\sqrt2xy,y^2)|\le x^2+y^2,
   $$

   即 $|f(x,y)|\le\frac12(x^2+y^2)$（3分）。从而

   $$
   \begin{aligned}
   \left|\iint_Df(x,y)\,\mathrm{d} x\,\mathrm{d} y\right|&\le\frac12\iint_D(x^2+y^2)\,\mathrm{d} x\,\mathrm{d} y=\frac12\iint_{\substack{0\le r\le1\\0\le\theta\le2\pi} }r^2\cdot r\,\mathrm{d} r\,\mathrm{d}\theta\quad\text{（3分）}\\
   &=\frac12\int_0^{2\pi}\,\mathrm{d}\theta\int_0^1r^3\,\mathrm{d} r=\frac\pi4.
   \end{aligned}
   $$

   整理注：原答案中 $(u,v,w)$ 的第三个分量误作 $\frac{\partial^2f}{\partial x^2}$，$f(x,y)$ 误作 $\frac12(ux^2+2vxy+wy^2)$，积分区域误作 $0\le\theta\le1$，此处均已改正。
