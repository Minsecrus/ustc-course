---
title: "2024 年春季学期数学分析 A2 第二次小测试卷及参考解答"
---

# 2024 年春季学期数学分析 A2 第二次小测试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2024-spring-quiz2) / [答案](/math/mathematical-analysis-a2/2024-spring-quiz2-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2024-spring-quiz2-with-answers.pdf) · [⬇️ 下载 PDF（119 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2024-spring-quiz2-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2024-spring-quiz2/2024-spring-quiz2.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2024-spring-quiz2.pdf)

</div>

1. 计算累次积分。

   - (1) $\displaystyle\int_0^{2\pi}\,\mathrm{d} x\int_x^{2\pi}\frac{x\sin^2y}{y^2}\,\mathrm{d} y$；
   - (2) $\displaystyle\int_0^2\,\mathrm{d} x\int_0^{\sqrt{2x-x^2} }\,\mathrm{d} y\int_0^{\sqrt{x^2+y^2} }z\sqrt{x^2+y^2}\,\mathrm{d} z$。

   **【解答】** (1)

   $$
   \begin{aligned}
   \int_0^{2\pi}\,\mathrm{d} x\int_x^{2\pi}\frac{x\sin^2y}{y^2}\,\mathrm{d} y
   &=\int_0^{2\pi}\int_0^y\frac{x\sin^2y}{y^2}\,\mathrm{d} x\,\mathrm{d} y\\
   &=\frac12\int_0^{2\pi}\sin^2y\,\mathrm{d} y=\frac\pi2.
   \end{aligned}
   $$

   (2)

   $$
   \begin{aligned}
   &\int_0^2\,\mathrm{d} x\int_0^{\sqrt{2x-x^2} }\,\mathrm{d} y\int_0^{\sqrt{x^2+y^2} }z\sqrt{x^2+y^2}\,\mathrm{d} z\\
   &=\frac12\int_0^2\int_0^{\sqrt{2x-x^2} }(x^2+y^2)^{3/2}\,\mathrm{d} y\,\mathrm{d} x\\
   &=\frac12\iint_{x^2+y^2-2x\le0,\,y\ge0}(x^2+y^2)^{3/2}\,\mathrm{d} y\,\mathrm{d} x\\
   &=\frac12\int_0^{\pi/2}\int_0^{2\cos\theta}r^4\,\mathrm{d} r\,\mathrm{d}\theta
   =\frac{16}5\int_0^{\pi/2}\cos^5\theta\,\mathrm{d}\theta=\frac{128}{75}.
   \end{aligned}
   $$

2. 设 $B$ 是 $\mathbb{R}^2$ 上的一个零测集，证明集合 $B$ 没有内点。并举例说明此命题的逆命题不成立。

   **【解答】** 若 $B$ 有内点，则含某个开圆盘，从而含一个正面积的闭小正方形。测度的单调性与 $m(B)=0$ 矛盾。

   反例取 $E=([0,1]\setminus\mathbb{Q})\times[0,1]$。任意开圆盘内有横坐标为有理数的点，故 $E$ 无内点。单位正方形与 $E$ 之差是可数条竖线段的并，测度为零，故 $m(E)=1$，$E$ 不是零测集。

   **原评分说明：**

   1. 这个题改的比较严格，证明占 4 分，举例占 3 分，对于例子的证明，无内点占 1 分，不零测占 2 分。
   2. 对于证明部分，如果没有出现覆盖等字眼基本上就是 0 分，有的同学拿积分进行证明，对集合 $B$ 甚至可能没有办法定义其面积，需要注意和零面积集进行区分；不为零面积则不零测这种论断显然是错误的；出现了记号错误等细节问题一律扣 1 分，如 $\sigma(B)$，$\sum_iI_i$；如果用有限个矩形进行覆盖，也基本上是 0 分；使用外测度等实分析内容酌情扣分，尤其是不写明符号意义的。
   3. 对于例子，错误例子 6 分不得分。如 Cantor 集，但是其 Lebesgue 测度为 0，可以使用 fat-cantor 但是没有同学这么做；Peano 曲线也不对。
   4. 对于证明，不可数则一定不零测是经典的错误。

3. 利用二重积分，计算极限 $\displaystyle\lim_{n\to\infty}\frac1n\sum_{i=1}^n\sum_{j=1}^n\frac i{i^2+j^2}$。

   **【解答】** 将式子凑成黎曼和的形式，即

   $$
   \frac1n\sum_{i=1}^n\sum_{j=1}^n\frac i{i^2+j^2}=\frac1{n^2}\sum_{i=1}^n\sum_{j=1}^n\frac{i/n}{(i/n)^2+(j/n)^2}.
   $$

   令 $g(x,y)=x/(x^2+y^2)$（原点以外），原式即 $S_n=\dfrac1{n^2}\sum_{i,j=1}^n g(i/n,j/n)$。由于 $g$ 在原点附近无界，需说明黎曼和仍收敛到反常积分：

   固定 $0<\delta<1$，将 $\max(i,j)\le\lfloor n\delta\rfloor$ 的项分出。对固定 $m=\max(i,j)$，至多有 $2m-1$ 项，且 $i/(i^2+j^2)\le 1/m$，故分出部分在原式中的贡献不超过 $2\lfloor n\delta\rfloor/n\le 2\delta$。其余各项是有界函数 $g\,\mathbf 1_{\{\max(x,y)>\delta\} }$ 的格点和，该函数在切分边界以外连续，故这些项趋于其二重积分。另一方面，在第一象限 $0\le g\le 1/\sqrt{x^2+y^2}$，从而 $[0,\delta]^2$ 内的反常积分不超过 $\pi\sqrt2\,\delta/2$。先令 $n\to\infty$，再令 $\delta\downarrow0$，即得

   $$
   \lim_{n\to\infty}S_n=\iint_{[0,1]\times[0,1]}\frac{x}{x^2+y^2}\,\mathrm{d} x\,\mathrm{d} y.
   $$

   对所求积分做极坐标换元

   $$
   \begin{aligned}
   \iint_{[0,1]\times[0,1]}\frac{x}{x^2+y^2}\,\mathrm{d} x\,\mathrm{d} y
   &=\int_0^{\pi/4}\int_0^{\sec\theta}\cos\theta\,\mathrm{d} r\,\mathrm{d}\theta+\int_{\pi/4}^{\pi/2}\int_0^{\csc\theta}\cos\theta\,\mathrm{d} r\,\mathrm{d}\theta\\
   &=\int_0^{\pi/4}\,\mathrm{d}\theta+\int_{\pi/4}^{\pi/2}\cot\theta\,\mathrm{d}\theta
   =\frac\pi4+\left(\ln\sin\theta\right)\Big|_{\pi/4}^{\pi/2}
   =\frac\pi4+\frac{\ln2}{2}.
   \end{aligned}
   $$

4. 计算三重积分 $\displaystyle\iiint_\Omega\frac{xyz}{x^2+y^2}\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z$，其中 $\Omega$ 是由曲面 $(x^2+y^2+z^2)^2=2xy$ 所围成的闭区域在第一卦限部分。

   **【解答】** 在第一卦限取

   $$
   x=\rho\sin\varphi\cos\theta,\quad
   y=\rho\sin\varphi\sin\theta,\quad
   z=\rho\cos\varphi,\qquad0\le\theta,\varphi\le\pi/2.
   $$

   边界给出 $\rho^4=\rho^2\sin^2\varphi\sin2\theta$，所以
   $0\le\rho\le\sin\varphi\sqrt{\sin2\theta}$。被积式为
   $\rho\cos\varphi\cos\theta\sin\theta$，乘雅可比后积分得

   $$
   \begin{aligned}
   I&=\int_0^{\pi/2}\int_0^{\pi/2}
   \int_0^{\sin\varphi\sqrt{\sin2\theta} }
   \rho^3\sin\varphi\cos\varphi\cos\theta\sin\theta
   \,\,\mathrm{d}\rho\,\mathrm{d}\varphi\,\mathrm{d}\theta\\
   &=\left(\int_0^{\pi/2}\sin^5\varphi\cos\varphi\,\,\mathrm{d}\varphi\right)
   \left(\int_0^{\pi/2}\sin^3\theta\cos^3\theta\,\,\mathrm{d}\theta\right)\\
   &=\frac16\int_0^1u^3(1-u^2)\,\,\mathrm{d} u
   =\frac16\left(\frac14-\frac16\right)=\frac1{72}.
   \end{aligned}
   $$

   区域内分母为零仅可能在原点；由 $0\le xyz/(x^2+y^2)\le z/2$，在原点补值 $0$ 不影响积分。

   **原评分说明：**

   1. 这个题改的相当松，参数 $\theta$ 与 $\phi$ 的范围一个 1 分，$r$ 的范围 3 分，换元公式的正确性 3 分，积分结果 2 分。
   2. 如果没有用到极坐标换元但是算错了的基本上没什么分。
   3. 计算正确即得满分。
   4. 答案 $\dfrac1{72}$。

5. 证明：曲面 $z=4+x^2+y^2$ 上任一点处的切平面与曲面 $z=x^2+y^2$ 所围成立体的体积为定值。

   **【解答】** 令 $F(x,y,z)=x^2+y^2+4-z$，则曲面上任一点 $P(x_0,y_0,z_0)$ 处的切平面的法向量为 $(2x_0,2y_0,-1)$，从而 $P$ 点处的切平面方程为 $2x_0(x-x_0)+2y_0(y-y_0)-(z-z_0)=0$，化简得 $2x_0x+2y_0y-z+4-x_0^2-y_0^2=0$。联立

   $$
   \begin{cases}2x_0x+2y_0y-z+4-x_0^2-y_0^2=0,\\z=x^2+y^2.\end{cases}
   $$

   消去 $z$，得方程 $(x-x_0)^2+(y-y_0)^2=4$。令区域 $D=\{(x,y):(x-x_0)^2+(y-y_0)^2\le4\}$，则所求立体体积为

   $$
   \begin{aligned}
   V&=\iiint\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z
   =\iint_D\,\mathrm{d} x\,\mathrm{d} y\int_{x^2+y^2}^{2x_0x+2y_0y+4-x_0^2-y_0^2}\,\mathrm{d} z\\
   &=\iint_D\bigl(4-(x-x_0)^2-(y-y_0)^2\bigr)\,\mathrm{d} x\,\mathrm{d} y
   =\int_0^{2\pi}\int_0^2(4-r^2)r\,\mathrm{d} r\,\mathrm{d}\theta=8\pi.
   \end{aligned}
   $$

6. 设 $f$ 是单变量函数，证明：

   $$
   \int_0^1\,\mathrm{d} x_1\int_0^{x_1}\,\mathrm{d} x_2\cdots\int_0^{x_{n-1} }f(x_n)\,\mathrm{d} x_n
   =\frac1{(n-1)!}\int_0^1f(t)(1-t)^{n-1}\,\mathrm{d} t.
   $$

   **【解答】** （以下设 $f$ 在 $[0,1]$ 上黎曼可积。）左端是 $0\le x_n\le\cdots\le x_1\le1$ 上 $f(x_n)$ 的积分。可积性保证在这个单纯形上可换序。固定 $x_n=t$，其余 $n-1$ 个坐标在 $[t,1]^{n-1}$ 中按大小排序。各排列给出等体积的 $(n-1)!$ 块，公共边界由对角超平面构成，测度为零。相应截面体积为 $(1-t)^{n-1}/(n-1)!$，再对 $t\in[0,1]$ 积分即得；$n=1$ 时直接成立。

   **原评分说明：**

   1. 这是课本的问题原题。
   2. 如果没有彰显出换序这一步，一般得分很低，这都已经是很简单的题目了，再跳过换序这一步真不知道还有什么得分点。只写了一步换序的同学会有 4 分左右过程分。
   3. 利用 $n$ 维单形但是存在 gap 的同学扣了 2 分过程分。

7. 设函数 $f(x,y)$ 在单位圆盘域上有连续的一阶偏导数，且在圆盘的边界上函数值恒为 $0$，证明

   $$
   \lim_{\varepsilon\to0^+}-\frac1{2\pi}\iint_D\frac{xf_x'+yf_y'}{x^2+y^2}\,\mathrm{d} x\,\mathrm{d} y=f(0,0),
   $$

   其中 $D$ 为圆盘域：$\varepsilon^2\le x^2+y^2\le1$。

   **【解答】** 作极坐标换元，再由链式法则可得

   $$
   \begin{cases}\dfrac{\partial f}{\partial r}=\dfrac{\partial f}{\partial x}\cos\theta+\dfrac{\partial f}{\partial y}\sin\theta,\\[2mm]
   \dfrac{\partial f}{\partial\theta}=\dfrac{\partial f}{\partial x}(-r\sin\theta)+\dfrac{\partial f}{\partial y}r\cos\theta.\end{cases}
   $$

   代入式中化简得

   $$
   \begin{aligned}
   I&=\iint_D\frac{xf_x'+yf_y'}{x^2+y^2}\,\mathrm{d} x\,\mathrm{d} y
   =\iint_D\frac{r\frac{\partial f}{\partial r} }{r^2}r\,\mathrm{d} r\,\mathrm{d}\theta
   =\iint_D\frac{\partial f}{\partial r}\,\mathrm{d} r\,\mathrm{d}\theta\\
   &=\int_0^{2\pi}\,\mathrm{d}\theta\int_\varepsilon^1\frac{\partial f}{\partial r}\,\mathrm{d} r\\
   &=\int_0^{2\pi}f(\cos\theta,\sin\theta)\,\mathrm{d}\theta-\int_0^{2\pi}f(\varepsilon\cos\theta,\varepsilon\sin\theta)\,\mathrm{d}\theta\\
   &=-\int_0^{2\pi}f(\varepsilon\cos\theta,\varepsilon\sin\theta)\,\mathrm{d}\theta\\
   &=-2\pi f(\varepsilon\cos\theta_0,\varepsilon\sin\theta_0),\qquad\theta_0\in[0,2\pi].
   \end{aligned}
   $$

   故

   $$
   \lim_{\varepsilon\to0^+}-\frac1{2\pi}\iint_D\frac{xf_x'+yf_y'}{x^2+y^2}\,\mathrm{d} x\,\mathrm{d} y
   =\lim_{\varepsilon\to0^+}f(\varepsilon\cos\theta_0,\varepsilon\sin\theta_0)=f(0,0).
   $$

8. 证明：

   $$
   \frac{\sqrt\pi}2\bigl(1-\mathrm{e}^{-a^2}\bigr)^{1/2}<\int_0^a\mathrm{e}^{-x^2}\,\mathrm{d} x<\frac{\sqrt\pi}2\bigl(1-\mathrm{e}^{-\frac4\pi a^2}\bigr)^{1/2},
   $$

   其中 $a$ 是任一正数。

   **【解答】** 令 $I=\int_0^a\mathrm{e}^{-x^2}\,\mathrm{d} x>0$，$Q=[0,a]^2$。则 $I^2=\iint_Q\mathrm{e}^{-x^2-y^2}\,\mathrm{d} x\,\mathrm{d} y$。记第一象限内半径 $R$ 的四分之一圆盘为 $D_R$。极坐标积分给出

   $$
   \iint_{D_R}\mathrm{e}^{-x^2-y^2}\,\mathrm{d} x\,\mathrm{d} y=\frac\pi4\bigl(1-\mathrm{e}^{-R^2}\bigr).
   $$

   **左侧不等式。**由于 $D_a\subset Q$ 且 $Q\setminus D_a$ 有正面积、被积函数严格为正，故 $I^2>\frac\pi4(1-\mathrm{e}^{-a^2})$。取正平方根得左式。

   **右侧不等式。**取 $R=2a/\sqrt\pi$，则 $|D_R|=|Q|=a^2$，且 $a<R<\sqrt2a$。两差集 $D_R\setminus Q$ 与 $Q\setminus D_R$ 均有相同的正面积。前者上除了边界外被积函数大于 $\mathrm{e}^{-R^2}$，后者上小于 $\mathrm{e}^{-R^2}$。因此

   $$
   \iint_{D_R\setminus Q}\mathrm{e}^{-x^2-y^2}\,\mathrm{d} x\,\mathrm{d} y >
   \iint_{Q\setminus D_R}\mathrm{e}^{-x^2-y^2}\,\mathrm{d} x\,\mathrm{d} y.
   $$

   加上公共部分即 $I^2<\frac\pi4(1-\mathrm{e}^{-4a^2/\pi})$，取正平方根得右式。两式在题设 $a>0$ 时均无等号。

   **原评分说明：**

   1. 这是经典的概率积分，在 tip 里面也强调过了。本题评分标准与隔壁班几乎相同。
   2. 将该积分转化为二重积分得 2 分，不等式的一边得 4 分，一般半径正确就可以得到这 4 分，对于不等式右边的放缩原因说明不充分，没有指明函数的径向增减关系的扣 1 分。
   3. 有同学利用了求导的办法完成了这个题的一部分，同样是不等式的一边得 4 分。
