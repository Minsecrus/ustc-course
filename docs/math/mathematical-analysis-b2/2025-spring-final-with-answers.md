---
title: "2025 年春季学期数学分析 B2 期末试卷及参考解答"
---

# 2025 年春季学期数学分析 B2 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2025-spring-final) / [答案](/math/mathematical-analysis-b2/2025-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2025-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（94 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2025-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2025-spring-final/2025-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/2025-spring-final.pdf)

</div>

1. （10分）判断题，正确的用 $\surd$ 表示，错误的用 $\times$ 表示。

   - (1) 设函数 $f(x,y)$ 在点 $(0,0)$ 处可微，则有

     - (A) $f(x,y)$ 在点 $(0,0)$ 处连续；（ ）
     - (B) $f(x,y)$ 在点 $(0,0)$ 的一个邻域内存在偏导数 $\dfrac{\partial f}{\partial x}$、$\dfrac{\partial f}{\partial y}$；（ ）
     - (C) $\dfrac{\partial f}{\partial x}$、$\dfrac{\partial f}{\partial y}$ 在点 $(0,0)$ 处连续。（ ）

   - (2) 设函数 $f(x,y)$ 在 $\mathbb R^2$ 上有定义，且具有一阶连续偏导数。记 $I=[0,1]\times[0,1]$。

     - (A) 存在 $(x_0,y_0)\in I$ 使得 $\displaystyle\iint_If(x,y)\,\mathrm{d} x\,\mathrm{d} y=f(x_0,y_0)$。（ ）
     - (B) 存在 $(x_0,y_0)\in I$ 满足 $f(1,1)-f(0,0)=\dfrac{\partial f}{\partial x}(x_0,y_0)+\dfrac{\partial f}{\partial y}(x_0,y_0)$。（ ）

   **【解答】** (1) A：$\surd$；B：$\times$；C：$\times$。

   (2) A：$\surd$；B：$\surd$。

2. （10分）$\displaystyle\lim_{n\to\infty}\int_0^1\frac1{\sqrt[n]{1-x^n} }\,\mathrm{d} x$。

   **【解答】** 主要是借助 Beta 函数和余元公式。

   $$
   \begin{aligned}
   \text{原式}&=\lim_{n\to\infty}\int_0^1\frac{t^{\frac1n-1}(1-t)^{-\frac1n} }n\,\mathrm{d} t=\lim_{n\to\infty}\frac1nB\left(\frac1n,1-\frac1n\right)\quad\text{（5分）}\\
   &=\lim_{n\to\infty}\frac1n\Gamma\left(\frac1n\right)\Gamma\left(1-\frac1n\right)=\lim_{n\to\infty}\frac{\pi/n}{\sin(\pi/n)}=1.\quad\text{（5分）}
   \end{aligned}
   $$

3. （16分）将函数 $f(x)=x$ 在 $[0,\pi]$ 上展开成余弦级数，并计算

   $$
   \sum_{n=1}^{\infty}\frac1{(2n-1)^2},\qquad\sum_{n=1}^{\infty}\frac1{(2n-1)^4},\qquad\sum_{n=1}^{\infty}\frac{\sin(2n-1)x}{(2n-1)^3}.
   $$

   **【解答】** 第一步：将 $f(x)=x$ 展开成余弦级数，先对 $f(x)$ 进行偶延拓，从而有

   $$
   f(x)\sim\frac{a_0}2+\sum_{n=1}^{\infty}a_n\cos(nx),\qquad(\text{对应于 }b_n=0)\quad\text{（2分）}
   $$

   其中

   $$
   a_0=\frac2\pi\int_0^\pi x\,\mathrm{d} x=\frac2\pi\left[\frac{x^2}2\right]_0^\pi=\frac2\pi\cdot\frac{\pi^2}2=\pi,\quad\text{（1分）}
   $$

   $$
   a_n=\frac2\pi\int_0^\pi x\cos(nx)\,\mathrm{d} x=\frac2\pi\left(\frac{(-1)^n}{n^2}-\frac1{n^2}\right)=\frac2\pi\cdot\frac{(-1)^n-1}{n^2},\quad\text{（2分）}
   $$

   结合 Dirichlet 定理可知，余弦级数为：

   $$
   x=\frac\pi2-\frac4\pi\sum_{k=1}^{\infty}\frac{\cos((2k-1)x)}{(2k-1)^2},\quad x\in[0,\pi].\quad\text{（2分）}
   $$

   第二步：把 $x=0$ 代入上式可得

   $$
   \sum_{k=1}^{\infty}\frac1{(2k-1)^2}=\frac{\pi^2}8.\quad\text{（2分）}
   $$

   第三步：利用 Parseval 等式可得：

   $$
   \frac1\pi\int_0^\pi x^2\,\mathrm{d} x=\frac{a_0^2}4+\frac12\sum_{n=1}^{\infty}a_n^2.\quad\text{（2分）}
   $$

   从而有：

   $$
   \sum_{k=1}^{\infty}\frac1{(2k-1)^4}=\frac{\pi^4}{96}.\quad\text{（2分）}
   $$

   第四步：在 $[0,x]$ 上积分余弦级数化简可得

   $$
   \sum_{n=1}^{\infty}\frac{\sin((2n-1)x)}{(2n-1)^3}=\frac\pi4\left(\frac\pi2x-\frac{x^2}2\right)=\frac{\pi^2}8x-\frac\pi8x^2.\quad\text{（3分）}
   $$

4. （12分）设曲线 $L$ 是由 $y=x$，$y=4x$，$xy=1$，$xy=4$ 在第一象限所围成区域 $D$ 的正向边界，计算

   $$
   \int_L\boldsymbol v\cdot\,\mathrm{d}\boldsymbol r,\qquad\boldsymbol v=\left(0,\frac{f(xy)}y\right),
   $$

   其中函数 $f(x)$ 在 $[1,4]$ 上连续可微且 $f(1)=f(4)$。

   **【解答】** 利用 Green 公式和 $f(1)=f(4)$ 可得：

   $$
   \int_L\frac{f(xy)}y\,\mathrm{d} y=\iint_Df'(xy)\,\mathrm{d} x\,\mathrm{d} y
   =\int_{1/2}^1\,\mathrm{d} x\int_{1/x}^{4x}f'(xy)\,\mathrm{d} y+\int_1^2\,\mathrm{d} x\int_x^{4/x}f'(xy)\,\mathrm{d} y=0.
   $$

   注记：正确使用 Green 公式得5分，正确计算二重积分得7分。二重积分的计算也可以用换元法，如：$u=xy$，$v=\dfrac yx$ 等。

5. （12分）设 $\Sigma$ 是曲面 $z=x^2+y^2$，$0\le z\le1$，定向与 $z$ 轴的夹角为锐角，计算

   $$
   I=\iint_\Sigma\boldsymbol F\cdot\,\mathrm{d}\boldsymbol S,\qquad\boldsymbol F=(2x+z,0,4z).
   $$

   **【解答】** **方法一、**直接投影到 $xOy$ 平面有

   $$
   I=\iint_{x^2+y^2\le1}\bigl[4(x^2+y^2)-2x(2x+x^2+y^2)\bigr]\,\mathrm{d} x\,\mathrm{d} y=\pi.
   $$

   **方法二、**注意到 $\Sigma$ 不是闭合曲面，需要补上顶面 $\Sigma_1$：$z=1$ 下侧使其闭合。设 $S=\Sigma\cup\Sigma_1$，则 $S$ 是闭合曲面，取内侧。由高斯公式：

   $$
   \iint_S\boldsymbol F\cdot\,\mathrm{d}\boldsymbol S=-\iiint_V6\,\mathrm{d} V=-6\cdot\operatorname{Volume\ of}V=-3\pi,
   $$

   这是因为：体积 $V$ 是 $z=x^2+y^2$ 从 $z=0$ 到 $z=1$ 之间的部分，

   $$
   \operatorname{Volume}=\iint_{x^2+y^2\le1}\bigl(1-(x^2+y^2)\bigr)\,\mathrm{d} x\,\mathrm{d} y=\int_0^{2\pi}\int_0^1[(1-r^2)r]\,\mathrm{d} r\,\mathrm{d}\theta=\frac\pi2.
   $$

   现在计算 $\iint_{\Sigma_1}\boldsymbol F\cdot\,\mathrm{d}\boldsymbol S$。$\Sigma_1$ 是 $z=1$ 下侧，法向量为 $(0,0,-1)$，所以：

   $$
   \iint_{\Sigma_1}\boldsymbol F\cdot\,\mathrm{d}\boldsymbol S=\iint_{\Sigma_1}4z\,\mathrm{d} x\,\mathrm{d} y=-4\iint_{x^2+y^2\le1}1\,\mathrm{d} x\,\mathrm{d} y=-4\pi.
   $$

   因此

   $$
   \iint_\Sigma\boldsymbol F\cdot\,\mathrm{d}\boldsymbol S=\iint_S\boldsymbol F\cdot\,\mathrm{d}\boldsymbol S-\iint_{\Sigma_1}\boldsymbol F\cdot\,\mathrm{d}\boldsymbol S=-3\pi+4\pi=\pi.
   $$

   注记：(1) 投影正确得6分，答案正确再得6分；(2) 会用 Gauss 公式得6分，答案正确6分。如果计算过程中差一符号，扣2分。

   整理注：原答案计算 $\Sigma_1$ 上积分时中间一步系数误作 $-2$，此处已改为 $-4$，结果不变。

6. （12分）设函数 $f(x,y)$ 在 $[0,1]\times[0,1]$ 上连续可微，且 $f(0,0)=0$，计算

   $$
   I=\lim_{x\to0^+}\frac{\displaystyle\int_0^{x^2}\,\mathrm{d} t\int_{\sqrt t}^xf(t,u)\,\mathrm{d} u}{1-e^{-\frac{x^4}4} }.
   $$

   **【解答】** 注意到 $f(x,y)$ 在 $[0,1]\times[0,1]$ 上连续可微，因此存在常数 $M>0$，使得

   $$
   \frac{\left|\int_0^{x^2}\bigl(f(t,x)-f(0,x)\bigr)\,\mathrm{d} t\right|}{x^3}
   \le\frac{\int_0^{x^2}|f'_1(\xi,x)|t\,\mathrm{d} t}{x^3}\le\frac M2x.\quad\text{（3分）}
   $$

   用洛必达法则可得：

   $$
   \begin{aligned}
   I&=\lim_{x\to0^+}\frac{\int_0^{x^2}f(t,x)\,\mathrm{d} t}{x^3e^{-\frac{x^4}4} }
   =\lim_{x\to0^+}\frac{\int_0^{x^2}f(t,x)\,\mathrm{d} t}{x^3}\quad\text{（5分）}\\
   &=\lim_{x\to0^+}\frac{f(0,x)-f(0,0)}x+\lim_{x\to0^+}\frac{\int_0^{x^2}\bigl(f(t,x)-f(0,x)\bigr)\,\mathrm{d} t}{x^3}=f'_y(0,0).\quad\text{（4分）}
   \end{aligned}
   $$

   注：另一版本将分母写作 $1-e^{-x^4}$；与本卷使用相同的分子且 $\lim\limits_{x\to0}\dfrac{1-e^{-x^4/4} }{1-e^{-x^4} }=\dfrac14$，故该版本的答案为 $\dfrac14f'_y(0,0)$。

7. （10分）设定向光滑曲面 $\Sigma$ 的表面积为 $\sigma(\Sigma)$，其边界 $\Gamma$ 是定向封闭光滑曲线。试证：

   $$
   \left|\oint_\Gamma y\,\mathrm{d} x+z\,\mathrm{d} y+x\,\mathrm{d} z\right|\le\sqrt3\,\sigma(\Sigma).
   $$

   **【解答】** 设曲面 $\Sigma$ 的单位法向量为 $\boldsymbol n$，由 Stokes 公式和 Cauchy-Schwarz 不等式得：

   $$
   \begin{aligned}
   \left|\oint_\Gamma y\,\mathrm{d} x+z\,\mathrm{d} y+x\,\mathrm{d} z\right|
   &=\left|\iint_\Sigma\,\mathrm{d} y\,\mathrm{d} z+\,\mathrm{d} z\,\mathrm{d} x+\,\mathrm{d} x\,\mathrm{d} y\right|\quad\text{（4分）}\\
   &=\left|\iint_\Sigma(1,1,1)\cdot\boldsymbol n\,\mathrm{d} S\right|\quad\text{（3分）}\\
   &\le\left|\iint_\Sigma\|(1,1,1)\|\,\|\boldsymbol n\|\,\mathrm{d} S\right|=\sqrt3\,\sigma(\Sigma).\quad\text{（3分）}
   \end{aligned}
   $$

8. （18分）设函数 $f(x,\alpha)=\dfrac{\arctan(\alpha x)}{x^2\sqrt{x^2-1} }$，令 $\psi(\alpha)=\displaystyle\int_1^{+\infty}f(x,\alpha)\,\mathrm{d} x$。

   - (1) 试证：对每一个给定的 $\alpha\ge0$，广义积分 $\displaystyle\int_1^{+\infty}f(x,\alpha)\,\mathrm{d} x$ 收敛；

     **【解答】** 先把积分拆分成两部分：

     $$
     \int_1^{+\infty}f(x,\alpha)\,\mathrm{d} x=\int_1^2f(x,\alpha)\,\mathrm{d} x+\int_2^{+\infty}f(x,\alpha)\,\mathrm{d} x.
     $$

     当 $\alpha=0$ 时，$f(x,0)=0$，积分显然收敛。不妨设 $\alpha>0$，注意到

     - 当 $x\to+\infty$ 时，$f(x,\alpha)\sim\dfrac\pi{2x^3}$，积分 $\displaystyle\int_2^{+\infty}\frac1{x^3}\,\mathrm{d} x$ 收敛。（3分）
     - 当 $x\to1^+$ 时，$f(x,\alpha)\sim\dfrac{\arctan\alpha}{\sqrt{2(x-1)} }$，积分 $\displaystyle\int_1^2\frac1{\sqrt{x-1} }\,\mathrm{d} x$ 是收敛的。（3分）

     从而知广义积分 $\displaystyle\int_1^{+\infty}f(x,\alpha)\,\mathrm{d} x$ 收敛。

   - (2) 试证：含参变量广义积分 $\displaystyle\int_1^{+\infty}\frac{\partial f(x,\alpha)}{\partial\alpha}\,\mathrm{d} x$ 关于 $\alpha$ 在 $\alpha\ge0$ 上一致收敛；

     **【解答】** 注意到 $\displaystyle\int_1^{+\infty}\frac1{x\sqrt{x^2-1} }\,\mathrm{d} x$ 收敛且

     $$
     \left|\frac{\partial f}{\partial\alpha}\right|=\left|\frac1{x\sqrt{x^2-1}(1+\alpha^2x^2)}\right|\le\frac1{x\sqrt{x^2-1} },
     $$

     由 Weierstrass 判别法知，含参变量积分 $\displaystyle\int_1^{+\infty}\frac{\partial f}{\partial\alpha}\,\mathrm{d} x$ 在 $\alpha\ge0$ 上一致收敛。（5分）

   - (3) 计算 $\psi(\alpha)$，其中 $\alpha\ge0$。

     **【解答】** 利用第 (2) 问的结果，可以交换积分和导数的顺序

     $$
     \begin{aligned}
     \psi'(\alpha)&=\int_1^{+\infty}\frac{\partial f}{\partial\alpha}\,\mathrm{d} x=\int_1^{+\infty}\frac1{x\sqrt{x^2-1}(1+\alpha^2x^2)}\,\mathrm{d} x\quad\text{（2分）}\\
     &=\int_0^{\pi/2}\frac1{1+\alpha^2\sec^2\theta}\,\mathrm{d}\theta\qquad\text{令 }x=\sec\theta,\ t=\tan\theta\\
     &=\int_0^{+\infty}\frac1{1+\alpha^2(1+t^2)}\cdot\frac{\,\mathrm{d} t}{1+t^2}=\frac\pi2\left(1-\frac\alpha{\sqrt{1+\alpha^2} }\right).\quad\text{（3分）}
     \end{aligned}
     $$

     结合 $\psi(0)=0$ 有，$\psi(\alpha)=\dfrac\pi2\bigl(1+\alpha-\sqrt{1+\alpha^2}\bigr)$。（2分）
**注：另一版本中，第三题分数为 10 分（本卷为 16 分）；第六题定义域为 $\mathbb R^2$，分母为 $1-e^{-x^4}$（本卷为 $[0,1]\times[0,1]$ 及 $1-e^{-x^4/4}$）。**
