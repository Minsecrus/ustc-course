---
title: "2019 年春季学期数学分析 B2 期中试卷及参考解答"
---

# 2019 年春季学期数学分析 B2 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2019-spring-midterm) / [答案](/math/mathematical-analysis-b2/2019-spring-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2019-spring-midterm-with-answers.pdf) · [⬇️ 下载 PDF（86 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2019-spring-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2019-spring-midterm/2019-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/2019-spring-midterm.pdf) · [🗂️ 原合集（第 9-10 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

1. （10分）设有空间直线 $L_1$ 与 $L_2$ 分别由如下的方程组定义：

   $$
   L_1:\begin{cases}x=y\\x+y+z=1\end{cases}\qquad
   L_2:\begin{cases}2x+y=1\\x+z=0.\end{cases}
   $$

   求一个平面与它们平行而且到它们的距离相等。

   **【解答】** $L_1$ 的切方向

   $$
   v_1=(1,-1,0)\times(1,1,1)=(-1,-1,2).
   $$

   $L_2$ 的切方向

   $$
   v_2=(2,1,0)\times(1,0,1)=(1,-2,-1).
   $$

   所求平面的法方向

   $$
   n=v_1\times v_2=(-1,-1,2)\times(1,-2,-1)=(5,1,3).
   $$

   所求平面方程一定是形如 $5x+y+3z=\ ?$ 的形式。

   在 $L_1$ 上取一点 $(1,1,-1)$，代入得 $?=3$；在 $L_2$ 上取一点 $(1,-1,-1)$，代入得 $?=1$。

   则所求平面为 $5x+y+3z=2$。

2. （10分）设有一条曲线由如下方程组定义：

   $$
   \begin{cases}x=yz\\x^2+y^2+z^2=2.\end{cases}
   $$

   请判断这条曲线在不在一个平面上，并给出理由。

   **【解答】** 不在一个平面上。直接在曲线上找到 4 个点，证明这 4 个点不在一个平面上即可。

   考虑一个旋转 $y=\frac1{\sqrt2}(u+v)$ 和 $z=\frac1{\sqrt2}(u-v)$。则 $y^2+z^2=u^2+v^2$。原方程变为

   $$
   \begin{cases}x=\frac12(u^2-v^2)\\x^2+u^2+v^2=2.\end{cases}
   $$

   将 $v=0$ 代入，得 $2x=u^2$ 和 $x^2+u^2=2$，解 $x^2+2x+1=3$ 得

   $$
   x=-1\pm\sqrt3.
   $$

   舍去负值。得两个点

   $$
   (x,u,v)=\big(1+\sqrt3,\pm\sqrt{2\sqrt3-2},0\big).
   $$

   （原文如此，$x$ 坐标应为 $-1+\sqrt3$。）

   类似的，将 $u=0$ 代入。找到另外两个点，

   $$
   (x,u,v)=\big(1-\sqrt3,0,\pm\sqrt{2\sqrt3-2}\big).
   $$

   可以直接验证它们是不共面的。

3. （10分）设方程 $y=2x\arctan\frac yx$ 决定了光滑的隐式函数 $y(x)$。求：$\frac{\,\mathrm{d}^2y}{\,\mathrm{d} x^2}$。

   **【解答】** 令 $u=y/x$，得

   $$
   u=2\arctan u.
   $$

   分析函数的单调性不难得到，满足条件的 $u$ 只有三种可能的取值 $0,c,-c$。（其中 $c$ 是某正数。）

   由光滑性的假设，$y/x$ 必然是常值。所以 $\frac{\,\mathrm{d}^2y}{\,\mathrm{d} x^2}=0$。

4. （15分）求函数 $f(x,y)=x^2+xy^2-x$ 在区域

   $$
   D=\left\{(x,y)\,\middle|\,x^2+y^2\le2\right\}
   $$

   上的最大最小值。

   **【解答】** 计算得

   $$
   \begin{cases}\dfrac{\partial f}{\partial x}=2x+y^2+1\\[2mm]\dfrac{\partial f}{\partial y}=2xy.\end{cases}
   $$

   （原文如此，应为 $\frac{\partial f}{\partial x}=2x+y^2-1$。）求解得到区域中的驻点三个：

   点 $(0,\pm1)$，对应函数值 $f(0,\pm1)=0$；

   点 $(1/2,0)$，对应函数值 $f(1/2,0)=-1/4$。

   研究边界。将 $y^2=2-x^2$ 代入，可得一元函数（定义在 $[-2,2]$）

   $$
   \varphi(x)=-x^3+x^2+x.
   $$

   解 $\varphi'(x)=-3x^2+2x+1=0$ 得 $x=1$ 或 $x=-1/3$。

   对应 $\varphi(1)=-1+1+1=1$ 和 $\varphi(-1/3)=\frac1{27}+\frac19-\frac13=-\frac5{27}$。

   再加上区间端点对应的 $\varphi(2)=-8+4+2=-2$，和 $\varphi(-2)=8+4-2=10$。

   综上所述，最大值为 $10$，最小值为 $-2$。

   **更正**  原解答此处有误：边界上 $x$ 的取值范围应为 $[-\sqrt2,\sqrt2]$，区间端点值为 $\varphi(-\sqrt2)=2+\sqrt2$，$\varphi(\sqrt2)=2-\sqrt2$。与驻点值 $0,-\frac14$ 及 $\varphi(1)=1$，$\varphi(-\frac13)=-\frac5{27}$ 比较，最大值为 $2+\sqrt2$（在 $(-\sqrt2,0)$ 取得），最小值为 $-\frac14$（在 $(\frac12,0)$ 取得）。

5. （15分）设 $C>0$ 是一个常数，又设函数 $f(x,y)$ 满足：对于任何平面上的点 $(x,y)$，存在 $a(x,y),b(x,y)$ 使得对于任何实数 $h,k$ 满足 $|h|+|k|\le1$，有

   $$
   |f(x+h,y+k)-f(x,y)-a(x,y)h-b(x,y)k|\le C(|h|+|k|)^{3/2}.
   $$

   求证：$f$ 有一致连续的偏导数。

   **【解答】** 有条件易见 $a(x,y)$ 和 $b(x,y)$ 就是两个偏导数，只需要证明他们是一致连续的。事实上，我们证明它们是 H\"older 连续的。以 $a(x,y)$ 为例，由条件

   $$
   \begin{aligned}
   f(x+2h,y)&=f(x,y)+a(x,y)2h+O(h^{3/2})\\
   f(x+2h,y)&=f(x+h,y)+a(x+h,y)h+O(h^{3/2})\\
   f(x+h,y)&=f(x,y)+a(x,y)h+O(h^{3/2}).
   \end{aligned}
   $$

   由此，

   $$
   a(x+h,y)=a(x,y)+O(h^{1/2}).\tag{1}
   $$

   注意上面写 $O(h^\alpha)$ 时，涉及到定义中的常数都是一致的。为简洁，采用 $O$ 记号。

   类似的，

   $$
   \begin{aligned}
   f(x+h,y+h)&=f(x,y+h)+a(x,y+h)h+O(h^{3/2})\\
   f(x+h,y+h)&=f(x,y)+a(x,y)h+b(x,y)h+O(h^{3/2})\\
   f(x,y+h)&=f(x,y)+b(x,y)h+O(h^{3/2}).
   \end{aligned}
   $$

   可得

   $$
   a(x,y+h)=a(x,y)+O(h^{1/2}).\tag{2}
   $$

   由 (1) 和 (2)，可知 $a$ 是 H\"older 连续的。

   **补充说明**  上面的 $h$ 可取 $0<|h|\le\frac12$（保证 $|2h|\le1$），$O(h^{\alpha})$ 理解为 $O(|h|^{\alpha})$。由 (1)(2)，对 $|h|,|k|\le\frac12$ 有 $|a(x+h,y+k)-a(x,y)|\le C_0\big(\sqrt{|h|}+\sqrt{|k|}\big)$，其中 $C_0$ 与基点无关，故 $a$ 一致连续；$b$ 同理。

6. （15分）求椭球

   $$
   \frac{x^2}2+\frac{y^2}3+\frac{z^2}4=1
   $$

   被平面 $x+y+z=1$ 分割得到的两块中，体积较小的那一块的体积。

   **【解答】** 考虑线性变换 $x=\sqrt2u$，$y=\sqrt3v$，$z=2w$。问题变成求单位球，被平面

   $$
   \sqrt2u+\sqrt3v+2w=1
   $$

   分割得到的两块中体积较小的一块的体积。然后乘以倍数 $2\sqrt6$。

   求原点到上述平面的距离，由公式得

   $$
   d=\frac1{\sqrt{2+3+4} }=\frac13.
   $$

   较小的一块是半径为 1，高为 $2/3$ 的球缺。直接用体积公式

   $$
   \widetilde V=\pi H^2(R-H/3)=\pi\frac49\left(1-\frac29\right)=\frac{28}{81}\pi.
   $$

   最终答案

   $$
   V=\frac{56}{81}\sqrt6.
   $$

   （原文如此，漏写因子 $\pi$，应为 $V=\frac{56}{81}\sqrt6\,\pi$。）

7. （10分）设 $m$ 是自然数。求积分

   $$
   \iint_{|x|+|y|\le1}(x^2-y^2)^m\,\mathrm{d} x\,\mathrm{d} y.
   $$

   **【解答】** 做变量代换 $u=x+y$ 和 $v=x-y$。积分区域变成 $[-1,1]^2$，而且

   $$
   \,\mathrm{d} u\,\mathrm{d} v=2\,\mathrm{d} x\,\mathrm{d} y.
   $$

   直接计算

   $$
   \begin{aligned}
   \text{原式}&=\int_{-1}^1\int_{-1}^1u^mv^m\frac12\,\mathrm{d} u\,\mathrm{d} v\\
   &=\frac12\left(\int_{-1}^1u^m\,\mathrm{d} u\right)\left(\int_{-1}^1v^m\,\mathrm{d} v\right).
   \end{aligned}
   $$

   若 $m$ 是奇数，则原式为 $0$；若 $m$ 是偶数，则

   $$
   \text{原式}=\frac12\left(\frac2{m+1}\right)^2.
   $$

8. （15分）设 $D=\{(x,y,z)\mid x,y,z\in[0,1]\}$ 和 $E=\left\{(x,y,z)\,\middle|\,x^2+y^2+z^2\le a\right\}$。若 $a\in(1,2)$，求 $D\cap E$ 的体积。

   **【解答】** 由对称性，

   $$
   \text{所求体积}=\frac18\left|E\cap[-1,1]^3\right|.
   $$

   而 $E\cap[-1,1]^3$ 为球体减去 6 个球缺。每个球缺的半径为 $\sqrt a$，高为 $\sqrt a-1$。

   由球缺的体积公式

   $$
   \begin{aligned}
   \text{球缺体积}&=\pi H^2(R-H/3)\\
   &=\pi(\sqrt a-1)^2\left(\sqrt a-\frac{\sqrt a-1}3\right)\\
   &=\frac\pi3(\sqrt a-1)^2(2\sqrt a+1).
   \end{aligned}
   $$

   所以，

   $$
   \begin{aligned}
   \text{原式}&=\frac18\left(\frac43\pi a^{3/2}-2\pi(\sqrt a-1)^2(2\sqrt a+1)\right)\\
   &=\pi\left(-\frac13a^{3/2}+\frac34a-\frac14\right).
   \end{aligned}
   $$

   **补充说明**  因 $a<2$，若某点有两个坐标的绝对值都大于 1，则 $x^2+y^2+z^2>2>a$，故六个球缺互不相交，可直接相减。
