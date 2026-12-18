---
title: "2021 年春季学期数学分析 B2 期中试卷及参考解答"
---

# 2021 年春季学期数学分析 B2 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2021-spring-midterm) / [答案](/math/mathematical-analysis-b2/2021-spring-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2021-spring-midterm-with-answers.pdf) · [⬇️ 下载 PDF（107 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2021-spring-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2021-spring-midterm/2021-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/2021-spring-midterm.pdf) · [🗂️ 原合集（第 10-12 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

1.

   1. 求极限 $\displaystyle\lim_{x^2+y^2\to\infty}\frac{x^2+y^2}{x^4+y^4}$。

      **【解答】** 因为 $(x^2+y^2)^2\le2(x^4+y^4)$，所以 $\displaystyle0\le\frac{x^2+y^2}{x^4+y^4}\le\frac2{x^2+y^2}\to0$。

   2. 求 $f(x,y)=(x+y)^3$ 在区域 $D=[-1,1]\times[-1,1]$ 上的积分。

      **【解答】** 直接用二元函数 $(x+y)^3$ 在积分区域上的对称性得积分为零。或者

      $$
      \text{积分}=\int_{-1}^1\,\mathrm{d} x\int_{-1}^1(x+y)^3\,\mathrm{d} y=\frac14\int_{-1}^1\,\mathrm{d} x((x+1)^4-(x-1)^4)=0.
      $$

      这里，被积函数是 $x$ 的奇函数，积分区间关于原点对称，因此直接得到积分为零。

   3. 求向量 $\vec a=\vec i+\vec j+\vec k$ 与 $\vec b=\vec i+2\vec j+3\vec k$ 的叉乘 $\vec a\times\vec b$。

      **【解答】** 直接计算 $\vec a\times\vec b=\vec i-2\vec j+\vec k$。

   4. 求 $f(x,y)=\mathrm{e}^{x+y}$ 在原点的 4 阶 Taylor 展开式。

      **【解答】** 因为 $\dfrac{\partial^{i+j}f(x,y)}{\partial x^i\partial y^j}=\mathrm{e}^{x+y}$，所以

      $$
      f(x,y)=1+(x+y)+\frac1{2!}(x+y)^2+\frac1{3!}(x+y)^3+\frac1{4!}(x+y)^4+o((x^2+y^2)^2).
      $$

2. 设 $f(x,y)$ 有 2 阶连续偏导数，$\dfrac{\partial f}{\partial y}\ne0$，求 $f(x,y)=0$ 确定的隐函数 $y=\varphi(x)$ 的二阶导数（用 $f$ 的各阶导数表示）。

   **【解答】** 在恒等式 $f(x,\varphi(x))=0$ 两边对 $x$ 分别求一阶和二阶导数：

   $$
   \text{一阶导：}\ f'_x(x,\varphi(x))+f'_y(x,\varphi(x))\varphi'(x)=0,
   $$

   $$
   \text{二阶导：}\ f''_{xx}+f''_{xy}\varphi'+(f''_{yx}+f''_{yy}\varphi')\varphi'+f'_y\varphi''=0.
   $$

   由第一个方程解出 $\varphi'(x)=-\dfrac{f_x(x,\varphi(x))}{f'_y(x,\varphi(x))}$。代入第二个方程并解出 $\varphi''$ 得

   $$
   \varphi''(x)=-\frac{f''_{xx}(f'_y)^2-2f''_{xy}f'_xf'_y+f''_{yy}(f'_x)^2}{(f'_y)^3}.
   $$

   也可以直接对 $\varphi'(x)=-\dfrac{f_x(x,\varphi(x))}{f'_y(x,\varphi(x))}$ 继续求导，本质上是一样的。

3. 计算积分 $\displaystyle I=\int_V(x^2+y^2+z^2)\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z$，其中 $V=\left\{(x,y,z)\;\middle|\;\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}+\dfrac{z^2}{c^2}\le1,\ x,y,z\ge0\right\}$。

   **【解答】** 令 $x=au,y=bv,z=cw$，$\dfrac{\partial(x,y,z)}{\partial(u,v,w)}=abc$。

   $$
   I=abc\int_{V'}(a^2u^2+b^2v^2+c^2w^2)\,\mathrm{d} u\,\mathrm{d} v\,\mathrm{d} w.
   $$

   其中 $V'=\{(u,v,w)\mid u^2+v^2+w^2\le1,\ u,v,w\ge0\}$。注意到积分

   $$
   \begin{aligned}
   \int_{V'}u^2\,\mathrm{d} u\,\mathrm{d} v\,\mathrm{d} w&=\frac13\int_{V'}(u^2+v^2+w^2)\,\mathrm{d} u\,\mathrm{d} v\,\mathrm{d} w\\
   &=\frac13\int_0^{\pi/2}\,\mathrm{d}\theta\int_0^{\pi/2}\,\mathrm{d}\varphi\int_0^1r^4\sin\theta\,\mathrm{d} r=\frac1{30}\pi.
   \end{aligned}
   $$

   所以 $I=\dfrac1{30}abc(a^2+b^2+c^2)\pi$。

   本题在第一次变换后，虽然积分区域变得简单了，但是被积函数较原来复杂。仔细观察发现被积函数在球上的积分具有某种对称性。因此积分时要充分利用被积函数或积分区域的对称性。本题如果对 $\int_{V'}(a^2u^2+b^2v^2+c^2w^2)\,\mathrm{d} u\,\mathrm{d} v\,\mathrm{d} w$ 直接用球坐标变换，会大大增加计算难度。

4. 设 $x,y,z\ge0$，$x+y+z=1$，试用 Lagrange 乘数法求 $f(x,y,z)=x^ay^bz^c$（$a,b,c>0$）的最大值。

   **【解答】** 令 $F(x,y,z)=x^ay^bz^c+\lambda(x+y+z-1)$，驻点：

   $$
   \frac{\partial F}{\partial x}=ax^{a-1}y^bz^c+\lambda=0,\quad\frac{\partial F}{\partial y}=bx^ay^{b-1}z^c+\lambda=0,
   $$

   $$
   \frac{\partial F}{\partial z}=cx^ay^bz^{c-1}+\lambda=0,\qquad x+y+z-1=0.
   $$

   上面前三个方程分别乘以 $x,y,z$ 相加后再利用第四个方程得 $\lambda=-(a+b+c)x^ay^bz^c$，代入前三个方程分别得

   $$
   x_0=\frac a{a+b+c},\quad y_0=\frac b{a+b+c},\quad z_0=\frac c{a+b+c}.
   $$

   由于 $D=\{(x,y,z)\mid x+y+z=1,x,y,z\ge0\}$ 是空间中有界闭集，连续函数 $f(x,y,z)=x^ay^bz^c$ 在 $D$ 上一定取到最大值，又因为 $f$ 在 $D$ 的内部取值为正，在边 $x=0$，或 $y=0$，或 $z=0$ 上函数取值为零，因此只能在唯一的驻点取到最大值，最大值为

   $$
   f(x_0,y_0,z_0)=\frac{a^ab^bc^c}{(a+b+c)^{a+b+c} }.
   $$

   求条件极值时，要根据题意，分析驻点是否是极值点或最值点。

5. 设参数变换 $u=u(x,y)$，$v=v(x,y)$ 有二阶连续的导数，并满足

   $$
   \frac{\partial u}{\partial x}=\frac{\partial v}{\partial y},\qquad\frac{\partial u}{\partial y}=-\frac{\partial v}{\partial x},
   $$

   证明对任意二阶连续可微函数 $z=f(x,y)$，有

   $$
   \frac{\partial^2z}{\partial x^2}+\frac{\partial^2z}{\partial y^2}=\left(\left(\frac{\partial u}{\partial x}\right)^2+\left(\frac{\partial u}{\partial y}\right)^2\right)\left(\frac{\partial^2z}{\partial u^2}+\frac{\partial^2z}{\partial v^2}\right).
   $$

   **【解答】** 根据条件不难验证

   $$
   \frac{\partial^2u}{\partial x^2}+\frac{\partial^2u}{\partial y^2}=0,\qquad\frac{\partial^2v}{\partial x^2}+\frac{\partial^2v}{\partial y^2}=0,
   $$

   将 $z$ 在局部坐标中记作 $Z(u,v)$，由二阶链式法则，

   $$
   \Delta z=|\nabla u|^2 Z_{uu}+2(\nabla u\cdot\nabla v)Z_{uv}
    +|\nabla v|^2Z_{vv}+Z_u\Delta u+Z_v\Delta v .
   $$

   题给关系推出 $\nabla v=(-u_y,u_x)$，故混合项为零、两平方系数相等，再用上面的调和关系即得正确的带括号公式。若将 $z$ 从一开始写成 $Z(u(x,y),v(x,y))$，链式恒等式也直接成立。

   本题与第二题集中反映了不少同学对多变量的复合函数求导存在理解上和计算上的双重问题。复合函数求导是导数运算最基本的问题，希望认真对待。

6.

   1. 求椭球 $\dfrac{x^2}9+\dfrac{y^2}{16}+\dfrac{z^2}{25}=1$ 在点 $M_0\left(\sqrt3,\dfrac{4\sqrt3}3,\dfrac{5\sqrt3}3\right)$ 的切平面 $\Pi$；

      **【解答】** 记 $F(x,y,z)=\dfrac{x^2}9+\dfrac{y^2}{16}+\dfrac{z^2}{25}-1$，$\Rightarrow\nabla F=2\dfrac x9\vec i+2\dfrac y{16}\vec j+2\dfrac z{25}\vec k$，因此在 $M_0$ 有

      $$
      \nabla F(M_0)=\frac{2\sqrt3}3\left(\frac13\vec i+\frac14\vec j+\frac15\vec k\right).
      $$

      取与 $\nabla F(M_0)$ 平行的向量 $\vec n=\frac13\vec i+\frac14\vec j+\frac15\vec k$ 作为切平面的法向量得切平面方程为

      $$
      \frac13(x-\sqrt3)+\frac14\left(y-\frac{4\sqrt3}3\right)+\frac15\left(z-\frac{5\sqrt3}3\right)=0\quad\Rightarrow\quad\frac x3+\frac y4+\frac z5-\sqrt3=0.
      $$

   2. 设 $V$ 是切平面 $\Pi$ 与三个坐标平面围成的区域，求积分 $\displaystyle I=\iiint_Vx\left(\sqrt3-\frac y4-\frac z5\right)\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z$。

      **【解答】** 

      $$
      \begin{aligned}
      I&=\iiint_Vx\left(\sqrt3-\frac y4-\frac z5\right)\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z\\
      &=\iint_{\substack{y/4+z/5\le\sqrt3\\y,z\ge0} }\left(\sqrt3-\frac y4-\frac z5\right)\,\mathrm{d} y\,\mathrm{d} z\int_0^{3(\sqrt3-y/4-z/5)}x\,\mathrm{d} x\\
      &=\frac92\iint_{\substack{y/4+z/5\le\sqrt3\\y,z\ge0} }\left(\sqrt3-\frac y4-\frac z5\right)^3\,\mathrm{d} y\,\mathrm{d} z=\frac{81}2\sqrt3.
      \end{aligned}
      $$

      本题首先要计算 $\nabla F(M_0)$，因此只要选取与 $\nabla F(M_0)$ 平行的向量作为切平面的法向量即可，尽可能简化。简化的目的是为了进一步计算创造条件。否则增加计算难度和出错率。

7. 设 $A,B,C$ 是平面上不共线的三点，且三角形 $\triangle ABC$ 有一个内角 $\ge120^\circ$。考虑平面上如下函数

   $$
   f(P)=|\overrightarrow{PA}|+|\overrightarrow{PB}|+|\overrightarrow{PC}|.
   $$

   1. 证明函数 $f(P)$ 可以在平面上取到最小值。

      **【解答】** 因为函数 $f(P)$ 连续，且 $\lim\limits_{P\to+\infty}f(P)=+\infty$。因此只要取任意常数 $M>f(A)$，则存在 $R>0$，使得当 $|\overrightarrow{OP}|\ge R$ 时，就有 $f(P)>M$。由此判断 $f(P)$ 在圆 $D=\{P(x,y)\mid|\overrightarrow{OP}|\le R\}$ 外取值大于 $M$。

      因为 $D$ 是空间中有界闭集，因此 $f(P)$ 在 $D$ 上取到最小值，该最小值也是 $f(P)$ 在平面上的最小值。

   2. 求函数 $f(P)$ 在可微点的梯度。

      **【解答】** 

      $$
      \nabla f(P)=-\left(\frac{\overrightarrow{PA} }{|\overrightarrow{PA}|}+\frac{\overrightarrow{PB} }{|\overrightarrow{PB}|}+\frac{\overrightarrow{PC} }{|\overrightarrow{PC}|}\right).
      $$

      除 $A,B,C$ 三点外连续（两个偏导数连续），因此可微。只在 $A,B,C$ 处不可微。

   3. 证明函数 $f(P)$ 没有驻点，求函数的最小值并说明理由。

      **【解答】** 采取反证法。如果 $f$ 有驻点 $P_0$ 则

      $$
      \nabla f(P_0)=0\Rightarrow\frac{\overrightarrow{P_0A} }{|\overrightarrow{P_0A}|}+\frac{\overrightarrow{P_0B} }{|\overrightarrow{P_0B}|}+\frac{\overrightarrow{P_0C} }{|\overrightarrow{P_0C}|}=0,
      $$

      因此三个单位向量 $\dfrac{\overrightarrow{P_0A} }{|\overrightarrow{P_0A}|}$、$\dfrac{\overrightarrow{P_0B} }{|\overrightarrow{P_0B}|}$、$\dfrac{\overrightarrow{P_0C} }{|\overrightarrow{P_0C}|}$ 之间夹角为 $120^\circ$，也就是 $\overrightarrow{P_0A},\overrightarrow{P_0B},\overrightarrow{P_0C}$ 的夹角也是 $120^\circ$。并且 $P_0$ 与 $A,B,C$ 两两不共线。

      根据题意，不妨设三角形 $\triangle ABC$ 中 $\angle BAC\ge120^\circ$。记 $\angle P_0AB=\alpha$，因此 $\angle P_0AC\ge120^\circ-\alpha$，由此推出

      $$
      \text{在 $\triangle P_0AB$ 中：}\ \angle P_0BA=60^\circ-\alpha,\qquad
      \text{在 $\triangle P_0AC$ 中：}\ \angle P_0CA\le\alpha-60^\circ.
      $$

      矛盾。因此函数 $f$ 没有驻点。由于函数在可微处没有驻点，因此最小值只能在不可微的三点 $A,B,C$ 处取到，即

      $$
      \min f(P)=\min\{f(A),f(B),f(C)\}.
      $$

      进一步可知，若三角形 $\triangle ABC$ 中 $\angle BAC\ge120^\circ$，则

      $$
      \min f(P)=f(A)=|\overrightarrow{AB}|+|\overrightarrow{AC}|.
      $$

      本题首先分析在平面上取到最小值。因为平面不是有界闭集，不能直接使用“连续函数取到最小”的结果，即使函数是正的，有下确界，也不能保证取到最小值，例如 $\mathrm{e}^{-x^2}$ 在直线上下确界是 0，但是取不到最小值。应将平面划分为两部分，得出最小值一定在一个有界闭集之中，从而保证能取到最小值。

8. 设 $f$ 是定义在 $D=\{(x,y)\mid x^2+y^2<1\}$ 上的三阶连续可微函数，且 $f(0,0)=0$。

   1. 证明存在 $D$ 上 2 阶连续可微函数 $g_1,g_2$ 满足 $f(x,y)=xg_1(x,y)+yg_2(x,y)$。

      **【解答】** 因为

      $$
      f(x,y)=\int_0^1\frac{\,\mathrm{d} f(tx,ty)}{\,\mathrm{d} t}\,\mathrm{d} t=\int_0^1[xf'_x(tx,ty)+yf'_y(tx,ty)]\,\mathrm{d} t.
      $$

      令 $g_1(x,y)=\int_0^1f'_x(tx,ty)\,\mathrm{d} t$，$g_2(x,y)=\int_0^1f'_y(tx,ty)\,\mathrm{d} t$，就有 $f(x,y)=xg_1(x,y)+yg_2(x,y)$。

      为了证明 $g_1,g_2$ 的可微性，有

      $$
      \begin{split}g_1(x+h,y)-g_1(x,y)&=\int_0^1(f'_x(tx+th,ty)-f'_x(tx,ty))\,\mathrm{d} t\\&=h\int_0^1tf''_{xx}(tx+t\theta h,ty)\,\mathrm{d} t\quad(0<\theta<1).\end{split}
      $$

      因此

      $$
      \lim_{h\to0}\frac{g_1(x+h,y)-g_1(x,y)}h=\lim_{h\to0}\int_0^1tf''_{xx}(tx+t\theta h,ty)\,\mathrm{d} t=\int_0^1tf''_{xx}(tx,ty)\,\mathrm{d} t.
      $$

      这里因为 $f''_{xx}$ 连续，所以

      $$
      \begin{split}\left|\int_0^1tf''_{xx}(tx+t\theta h,ty)\,\mathrm{d} t-\int_0^1tf''_{xx}(tx,ty)\,\mathrm{d} t\right|\\\le\int_0^1t|f''_{xx}(tx+t\theta h,ty)-f''_{xx}(tx,ty)|\,\mathrm{d} t\to0.\end{split}
      $$

      这里实际上用到了参变量积分的求导问题，后面将要讲到，但实际证明并不困难。类似方法可证明 $g_1,g_2$ 2 阶连续可微。

   2. 又设 $\nabla f(0,0)=0$，且

      $$
      \det\begin{pmatrix}\dfrac{\partial^2f}{\partial x^2}&\dfrac{\partial^2f}{\partial x\partial y}\\[2ex]\dfrac{\partial^2f}{\partial x\partial y}&\dfrac{\partial^2f}{\partial y^2}\end{pmatrix}(0,0)<0,
      $$

      证明在原点的一个邻域内存在变换 $x=x(u,v)$，$y=y(u,v)$ 使得 $f(x(u,v),y(u,v))=u^2-v^2$。

      **【解答】** 取适当正交坐标使原点 Hessian 对角化，一正一负，并将正特征方向作为第一轴。用新坐标仍记 $x,y$。因为 $f(0)=0$、$\nabla f(0)=0$，Taylor 积分余项给出

      $$
      f(x,y)=A(x,y)x^2+2B(x,y)xy+C(x,y)y^2,\qquad
       \begin{pmatrix}A&B\\ B&C\end{pmatrix}
       =\int_0^1(1-t)\,D^2 f(tx,ty)\,\mathrm dt .
      $$

      三系数为 $C^1$，在原点 $A>0,\ B=0,\ C<0$。缩小邻域使 $A>0$、$B^2/A-C>0$，置

      $$
      u=x\sqrt A+yB/\sqrt A,\qquad v=y\sqrt{B^2/A-C}.
      $$

      直接配方即 $f=u^2-v^2$。在原点变换的 Jacobian 为 $\sqrt{B(0)^2-A(0)C(0)}>0$，由逆函数定理得到题求的局部 $C^1$ 逆变换，再与起初的正交变换复合即可。
