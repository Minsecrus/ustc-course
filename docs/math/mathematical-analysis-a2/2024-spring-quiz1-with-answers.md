---
title: "2024 年春季学期数学分析 A2 第一次小测试卷及参考解答"
---

# 2024 年春季学期数学分析 A2 第一次小测试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2024-spring-quiz1) / [答案](/math/mathematical-analysis-a2/2024-spring-quiz1-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2024-spring-quiz1-with-answers.pdf) · [⬇️ 下载 PDF（79 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2024-spring-quiz1-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2024-spring-quiz1/2024-spring-quiz1.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2024-spring-quiz1.pdf)

</div>

1. 求函数 $f(x,y)=\ln(1+x+y)$ 在 $(0,0)$ 处的三阶带 Peano 余项的 Taylor 公式，并求极限

   $$
   \lim_{(x,y)\to(0,0)}\frac{\ln(1+x+y)+xy-x-y}{x^2+y^2}.
   $$

   **【解答】** 

   $$
   \ln(1+x+y)=(x+y)-\frac12(x+y)^2+\frac13(x+y)^3+o\bigl((x^2+y^2)^{3/2}\bigr).
   $$

   当 $(x,y)\to(0,0)$ 时，我们有：

   $$
   \begin{aligned}
   \lim_{(x,y)\to(0,0)}\frac{\ln(1+x+y)+xy-x-y}{x^2+y^2}
   &=\lim_{(x,y)\to(0,0)}\frac{-\frac12(x+y)^2+xy+o(x^2+y^2)}{x^2+y^2}\\
   &=\lim_{(x,y)\to(0,0)}\frac{-\frac12x^2-\frac12y^2+o(x^2+y^2)}{x^2+y^2}=-\frac12.
   \end{aligned}
   $$

   **注：**

   1. Taylor 展开 10 分。
   2. 写对一元函数展开 5 分，写错本题完全酌情给分。
   3. Peano 余项没写，展开阶数不对，第三次方有错，扣 3 分。
   4. 用多元函数办法计算正确得满分，错误酌情给分。

2. 设函数 $u(x,y)$ 有连续的二阶偏导数，算子 $\boldsymbol A(u)=x\dfrac{\partial u}{\partial x}+y\dfrac{\partial u}{\partial y}$。

   - (1) 求 $\boldsymbol A(u-\boldsymbol A(u))$；
   - (2) 利用结论 (1)，以 $\xi=\dfrac yx,\ \eta=x-y$ 为新的自变量改变如下方程式

     $$
     x^2\frac{\partial^2u}{\partial x^2}+2xy\frac{\partial^2u}{\partial x\partial y}+y^2\frac{\partial^2u}{\partial y^2}=0.
     $$

   **【解答】** (1)

   $$
   \begin{aligned}
   \boldsymbol A(u-\boldsymbol A(u))
   &=x\frac\partial{\partial x}\left(u-\left(x\frac{\partial u}{\partial x}+y\frac{\partial u}{\partial y}\right)\right)
   +y\frac\partial{\partial y}\left(u-\left(x\frac{\partial u}{\partial x}+y\frac{\partial u}{\partial y}\right)\right)\\
   &=-\left(x^2\frac{\partial^2u}{\partial x^2}+2xy\frac{\partial^2u}{\partial x\partial y}+y^2\frac{\partial^2u}{\partial y^2}\right).
   \end{aligned}
   $$

   (2) 以下在 $x\ne0$ 且 $x\ne y$ 的局部可逆坐标区域内使用该换元。

   $$
   \frac{\partial u}{\partial x}=\frac{\partial u}{\partial\xi}\left(-\frac y{x^2}\right)+\frac{\partial u}{\partial\eta},\tag{1}
   $$

   $$
   \frac{\partial u}{\partial y}=\frac{\partial u}{\partial\xi}\cdot\frac1x-\frac{\partial u}{\partial\eta}.\tag{2}
   $$

   (1)$\times x+$(2)$\times y$ 可得

   $$
   x\frac{\partial u}{\partial x}+y\frac{\partial u}{\partial y}=(x-y)\frac{\partial u}{\partial\eta}=\eta\frac{\partial u}{\partial\eta},
   $$

   即 $\boldsymbol A(u)=\eta\dfrac{\partial u}{\partial\eta}$。于是

   $$
   \begin{aligned}
   x^2\frac{\partial^2u}{\partial x^2}+2xy\frac{\partial^2u}{\partial x\partial y}+y^2\frac{\partial^2u}{\partial y^2}
   &=-\boldsymbol A(u-\boldsymbol A(u))\\
   &=-\eta\frac\partial{\partial\eta}\left(u-\eta\frac{\partial u}{\partial\eta}\right)
   =\eta^2\frac{\partial^2u}{\partial\eta^2}.
   \end{aligned}
   $$

   故方程改写为 $\eta^2\dfrac{\partial^2u}{\partial\eta^2}=0$。

3. 已知函数 $z=z(x,y)$ 由方程 $(x^2+y^2)z+\ln z+2(x+y+1)=0$ 确定的隐函数，求 $z=z(x,y)$ 的极值。

   **【解答】** 

   $$
   (x^2+y^2)z+\ln z+2(x+y+1)=0.
   $$

   方程两边同时对 $x,y$ 求偏导可以得到（3 分 $\times2$）

   $$
   2xz+(x^2+y^2)\frac{\partial z}{\partial x}+\frac1z\frac{\partial z}{\partial x}+2=0,\tag{3}
   $$

   $$
   2yz+(x^2+y^2)\frac{\partial z}{\partial y}+\frac1z\frac{\partial z}{\partial y}+2=0.\tag{4}
   $$

   令 $\dfrac{\partial z}{\partial x}=\dfrac{\partial z}{\partial y}=0$，则得到驻点方程（2 分）

   $$
   xz+1=0,\qquad yz+1=0.
   $$

   可解得 $y=x=-\dfrac1z$。将该表达式代入原方程可以解得 $x=-1,\ y=-1,\ z=1$。（2 分）

   下面考虑 Hesse 矩阵的计算，对 (3) 两边对 $x,y$ 求导（2 分 $\times2$）：

   $$
   2z+2x z_x+2x z_x+(x^2+y^2)z_{xx}-\frac1{z^2}(z_x)^2+\frac1z z_{xx}=0,\tag{5}
   $$

   $$
   2xz_y+2yz_x+(x^2+y^2)z_{xy}-\frac1{z^2}z_xz_y+\frac1z z_{xy}=0.\tag{6}
   $$

   对 (4) 两边对 $y$ 求导（2 分）：

   $$
   2z+2yz_y+2yz_y+(x^2+y^2)z_{yy}-\frac1{z^2}(z_y)^2+\frac1z z_{yy}=0.\tag{7}
   $$

   将 $x=-1,y=-1,z=1$ 代入可得（2 分）

   $$
   H=\begin{pmatrix}-\frac23&0\\0&-\frac23\end{pmatrix}.
   $$

   因此 $z=1$ 为极大值（在 $(-1,-1)$ 处取得）。（2 分）

   **注：**基本上算对 $(-1,-1,1)$ 这个题得分都在 12 分前后，剩下的二阶导数算对得 2 分，全部完整得满分。

4. 已知曲面 $\mathrm{e}^{2x-z}=f(\pi y-\sqrt2z)$，且 $f$ 可微，证明该曲面为柱面。

   **【解答】** 令 $F(x,y,z)=\mathrm{e}^{2x-z}-f(\pi y-\sqrt2z)$，则

   $$
   F_x=2\mathrm{e}^{2x-z},\quad F_y=-\pi f'(\pi y-\sqrt2z),\quad F_z=-\mathrm{e}^{2x-z}+\sqrt2f'(\pi y-\sqrt2z).
   $$

   故曲面法向量为

   $$
   \boldsymbol n=\bigl(2\mathrm{e}^{2x-z},\,-\pi f'(\pi y-\sqrt2z),\,-\mathrm{e}^{2x-z}+\sqrt2f'(\pi y-\sqrt2z)\bigr).
   $$

   下证明该法向量与一常向量 $(a,b,c)$ 垂直。故有 $2a=c,\ \pi b=\sqrt2c$。不妨令 $c=2$，则该常向量为 $\bigl(1,\frac{2\sqrt2}\pi,2\bigr)$，这样该曲面的每一点的法向量 $\boldsymbol n$ 都与一定向量垂直，即为柱面。

5. 设函数 $f(x,y)$ 的两个偏导数 $f_x'(x,y),\ f_y'(x,y)$ 在 $(x_0,y_0)$ 的某个邻域内存在且有界，证明 $f(x,y)$ 在点 $(x_0,y_0)$ 处连续。

   **【解答】** 取 $|f_x'(x,y)|,\ |f_y'(x,y)|$ 的共同上界为 $M$。考虑以下的估计

   $$
   \begin{aligned}
   &|f(x_0+\delta x,y_0+\delta y)-f(x_0,y_0)|\\
   &=|f(x_0+\delta x,y_0+\delta y)-f(x_0,y_0+\delta y)+f(x_0,y_0+\delta y)-f(x_0,y_0)|\\
   &\le|f(x_0+\delta x,y_0+\delta y)-f(x_0,y_0+\delta y)|+|f(x_0,y_0+\delta y)-f(x_0,y_0)|\\
   &=|f_x'(x_0+\theta_1\delta x,y_0+\delta y)||\delta x|+|f_y'(x_0,y_0+\theta_2\delta y)||\delta y|\\
   &\le M(|\delta x|+|\delta y|).
   \end{aligned}
   $$

   令 $\delta x\to0,\ \delta y\to0$ 即知连续性的成立。

   **注：**这个题直接利用连续性和可微性一般得分不高，直接使用拟微分中值定理也不行，由于需要可微的条件。

6. 设二元函数 $f(x,y)=|x-y|\varphi(x,y)$，其中 $\varphi(x,y)$ 在点 $(0,0)$ 的一个邻域内连续，证明：$\varphi(x,y)$ 在点 $(0,0)$ 处可微的充分必要条件是 $\varphi(0,0)=0$。

   **【解答】** **说明：**按字面，原命题的两个方向都不成立：取 $\varphi\equiv1$，它在原点可微而值不为零；取 $\varphi(x,y)=|x|$，它在原点取零值而不可微。原参考解答所证的是：$f$ 在原点可微当且仅当 $\varphi(0,0)=0$。其证明如下。

   必要性：设函数 $f(x,y)$ 可微，则 $f_x,f_y$ 存在。

   $$
   f_x(0,0)=\lim_{x\to0}\frac{f(x,0)-f(0,0)}x=\lim_{x\to0}\frac{|x|\varphi(x,0)}x.
   $$

   该极限存在并且 $\varphi(x,y)$ 在点 $(0,0)$ 的一个邻域内连续，则只能要求 $\varphi(0,0)=0$。

   充分性：$\varphi(0,0)=0$，则 $f_x(0,0)=0,\ f_y(0,0)=0$。

   $$
   \left|\frac{f(x,y)-f(0,0)-xf_x(0,0)-yf_y(0,0)}{\sqrt{x^2+y^2} }\right|
   =\frac{|x-y||\varphi(x,y)|}{\sqrt{x^2+y^2} }\le2|\varphi(x,y)|.
   $$

   故 $\displaystyle\lim_{x\to0,y\to0}\frac{f(x,y)-f(0,0)-xf_x(0,0)-yf_y(0,0)}{\sqrt{x^2+y^2} }=0$，即可微。

7. 设 $D=\{(x,y)\in\mathbb{R}^2:x^2+y^2<1\}$，函数 $f(x,y)$ 在 $D$ 内连续，函数 $g(x,y)$ 在 $D$ 内连续有界，且满足条件：

   1. 当 $x^2+y^2\to1$ 时，$f(x,y)\to+\infty$；
   2. 在 $D$ 内 $f(x,y)$ 与 $g(x,y)$ 有二阶偏导数，$\Delta f=\mathrm{e}^f,\ \Delta g\ge \mathrm{e}^g$。

   证明：$f(x,y)\ge g(x,y)$ 在 $D$ 内处处成立。

   **【解答】** 定义 $F(x,y)=f(x,y)-g(x,y)$。当 $x^2+y^2\to1$ 时，$f(x,y)\to+\infty$，则 $F(x,y)$ 在 $D$ 内必然存在极小值，设该点为 $(x_0,y_0)$。若待证明不成立，则 $F(x_0,y_0)<0$。此时

   $$
   \Delta F|_{(x_0,y_0)}=\Delta f-\Delta g\le \bigl(\mathrm{e}^f-\mathrm{e}^g\bigr)\big|_{(x_0,y_0)}<0.
   $$

   与极小值点矛盾。

   **注：**这是一个简略的过程，得分在 6 分以上一般是因为个别问题没有说明白，1--4 分为根据思路的同情分。
