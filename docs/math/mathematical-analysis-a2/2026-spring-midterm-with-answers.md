---
title: "2026 年春季学期数学分析 A2 期中试卷及参考解答"
---

# 2026 年春季学期数学分析 A2 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2026-spring-midterm) / [答案](/math/mathematical-analysis-a2/2026-spring-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2026-spring-midterm-with-answers.pdf) · [⬇️ 下载 PDF（107 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2026-spring-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2026-spring-midterm/2026-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2026-spring-midterm.pdf)

</div>

1. （10$\times$2）（原文如此；实有 3 小题，每题 10 分）计算题。给出必要的计算步骤：

   1. 设 $e^z-xyz=0$ 确定 $z=z(x,y)$，求 $\dfrac{\partial z}{\partial x},\dfrac{\partial^2z}{\partial x^2},\dfrac{\partial^2z}{\partial x\partial y}$。

      **【解答】** 以下在可微的局部隐函数分支（$z\ne1$）上计算。对方程 $e^z-xyz=0$ 关于 $x$ 求导：$e^zz_x-yz-xyz_x=0$。解得

      $$
      z_x=\frac{yz}{e^z-xy}=\frac z{x(z-1)}.\qquad\text{（4分）}
      $$

      对 $z_x$ 关于 $x$ 再次求导：

      $$
      \frac{\partial^2z}{\partial x^2}=\frac\partial{\partial x}\left(\frac{\partial z}{\partial x}\right)=-\frac{z(z^2-2z+2)}{x^2(z-1)^3}.\qquad\text{（3分）}
      $$

      同理求得 $z_y=\dfrac z{y(z-1)}=\dfrac{xz}{e^z-xy}$。由隐函数求导法则 $F_x+F_zz_x=0$ 对 $y$ 求导：

      $$
      \frac{\partial^2z}{\partial x\partial y}=-\frac z{xy(z-1)^3}.\qquad\text{（3分）}
      $$

   2. $f(x,y)=(e^x\cos y,e^x\sin y)$，求 $Jf,J(f^{-1})$。

      **【解答】** 设 $f(x,y)=(u,v)$，则：

      $$
      J=\frac{\partial(u,v)}{\partial(x,y)}=\begin{bmatrix}u_x&u_y\\v_x&v_y\end{bmatrix}
      =\begin{bmatrix}e^x\cos y&-e^x\sin y\\mathrm{e}^x\sin y&e^x\cos y\end{bmatrix}.\qquad\text{（5分）}
      $$

      计算雅可比行列式 $|Jf|=e^{2x}$。在局部可逆分支上，根据反函数求导定理：

      $$
      J(f^{-1})=(Jf)^{-1}=\frac1{e^x}\begin{bmatrix}\cos y&\sin y\\-\sin y&\cos y\end{bmatrix}.\qquad\text{（5分）}
      $$

      注意：若用 $(u,v)$ 表示，则结果为：

      $$
      J(f^{-1})(u,v)=\frac1{u^2+v^2}\begin{bmatrix}u&v\\-v&u\end{bmatrix}.
      $$

      本题按局部逆映射理解，$f$ 不存在全平面上的全局逆。

   3. 求 $\cos^2(x^2+y^2)$ 在 $(0,0)$ 处的 Taylor 展开式（Peano 余项）。

      **【解答】** 利用三角恒等式：$\cos^2t=\dfrac{1+\cos2t}2$。（3分）已知 $\cos t$ 的 Taylor 级数展开为：

      $$
      \cos t=\sum_{n=0}^m\frac{(-1)^n}{(2n)!}t^{2n}+o(t^{2m})\quad(t\to0).\qquad\text{（3分）}
      $$

      令 $t=x^2+y^2$，代入 $\dfrac{1+\cos2t}2$ 可得：

      $$
      z=1+\sum_{n=1}^m\frac{(-1)^n}{(2n)!}2^{2n-1}(x^2+y^2)^{2n}+o((x^2+y^2)^{2m})\quad((x,y)\to(0,0)).\qquad\text{（4分）}
      $$

      **评论：**没什么好说的。

2. （15分）设 $f(x,y)=|x-y|\varphi(x,y)$，$\varphi(x,y)$ 在 $(0,0)$ 的某个邻域内连续。

   1. 当且仅当 $\varphi$ 满足什么条件时，$f_x'(0,0)$ 和 $f_y'(0,0)$ 存在？
   2. 当且仅当 $\varphi$ 满足什么条件时，$f$ 在 $(0,0)$ 处可微。

   **【解答】** (1) 首先 $f(0,0)=|0-0|\varphi(0,0)=0$。按定义计算偏导数：

   $$
   f_x'(0,0)=\lim_{h\to0}\frac{f(h,0)-f(0,0)}h=\lim_{h\to0}\frac{|h|\varphi(h,0)}h.
   $$

   由于 $\varphi$ 在 $(0,0)$ 连续，则 $\lim_{h\to0}\varphi(h,0)=\varphi(0,0)$。考察左、右极限：当 $h\to0^+$ 时，极限为 $\varphi(0,0)$；当 $h\to0^-$ 时，极限为 $-\varphi(0,0)$。故 $f_x'(0,0)$ 存在的充要条件是 $\varphi(0,0)=-\varphi(0,0)\Rightarrow\varphi(0,0)=0$。（4分）

   同理对于 $f_y'(0,0)$：

   $$
   f_y'(0,0)=\lim_{h\to0}\frac{f(0,h)-f(0,0)}h=\lim_{h\to0}\frac{|-h|\varphi(0,h)}h=\lim_{h\to0}\frac{|h|\varphi(0,h)}h.
   $$

   右极限为 $\varphi(0,0)$，左极限为 $-\varphi(0,0)$。故 $f_y'(0,0)$ 存在的充要条件同样是 $\varphi(0,0)=0$。（4分）

   (2) 由(1)知 $f$ 在 $(0,0)$ 可微的必要条件是 $\varphi(0,0)=0$。下证该条件也是充分的：由于 $\varphi(x,y)$ 在 $(0,0)$ 连续且 $\varphi(0,0)=0$，则当 $(x,y)\to(0,0)$ 时，$\varphi(x,y)\to0$。利用不等式 $|x-y|\le|x|+|y|\le\sqrt2\sqrt{x^2+y^2}$，有：

   $$
   |f(x,y)|=|x-y||\varphi(x,y)|\le\sqrt2\sqrt{x^2+y^2}|\varphi(x,y)|.\qquad\text{（3分）}
   $$

   考察可微性定义的极限：

   $$
   \frac{|f(x,y)-f(0,0)-f_x'(0,0)x-f_y'(0,0)y|}{\sqrt{x^2+y^2} }
   =\frac{|f(x,y)|}{\sqrt{x^2+y^2} }\le\sqrt2|\varphi(x,y)|.\qquad\text{（3分）}
   $$

   在 $(x,y)\to(0,0)$ 时，$\sqrt2|\varphi(x,y)|\to0$。由此得 $f(x,y)=o(\sqrt{x^2+y^2})$。（1分）故 $f$ 在 $(0,0)$ 处可微的充要条件是 $\varphi(0,0)=0$。$\square$

   **评论：**习题课讲义原题。甚至也是小测原题。出过不知道多少遍了。

3. （15分）设 $u=f(x,y)$ 有二阶偏导，且 $\dfrac{\partial^2u}{\partial x^2}+\dfrac{\partial^2u}{\partial y^2}=0$，证明 $v=f(x^2-y^2,2xy)$ 满足 $\dfrac{\partial^2v}{\partial x^2}+\dfrac{\partial^2v}{\partial y^2}=0$。

   **【解答】** （题设按 $f$ 有二阶连续偏导数理解。）令 $X=x^2-y^2,Y=2xy$，则 $v=f(X,Y)$。由 $f\in C^2$，可对复合函数使用二阶链式法则，且 $f_{12}=f_{21}$。下文中 $f$ 的各阶偏导均在 $(X,Y)$ 处取值。记 $f_1=\dfrac{\partial f}{\partial X},f_2=\dfrac{\partial f}{\partial Y}$，$f_{11}=\dfrac{\partial^2f}{\partial X^2},f_{22}=\dfrac{\partial^2f}{\partial Y^2},f_{12}=\dfrac{\partial^2f}{\partial X\partial Y}$。由题设知 $f_{11}+f_{22}=0$。（4分）

   计算各部分偏导数：$X_x=2x,Y_x=2y$。依据链式法则求 $v$ 对 $x$ 的二阶偏导：

   $$
   v_{xx}=2f_1+4x^2f_{11}+8xyf_{12}+4y^2f_{22}.\qquad\text{（5分）}
   $$

   依据链式法则求 $v$ 对 $y$ 的二阶偏导：

   $$
   v_{yy}=-2f_1+4y^2f_{11}-8xyf_{12}+4x^2f_{22}.\qquad\text{（5分）}
   $$

   将上述两式相加：$v_{xx}+v_{yy}=4(x^2+y^2)(f_{11}+f_{22})=0$。（1分）证毕。$\square$

   **评论：**PPT原题、课后原题。

4. （10分）设 $F(x,y,z)$、$G(x,y,z)$ 有连续偏导，且 $\dfrac{\partial(F,G)}{\partial(x,z)}\ne0$，曲线 $\Gamma:\begin{cases}F(x,y,z)=0,\\G(x,y,z)=0\end{cases}$ 过点 $(x_0,y_0,z_0)$，记其在 $xy$ 平面上的投影曲线为 $L$，求 $L$ 过点 $(x_0,y_0)$ 的切线方程。

   **【解答】** 由已知条件，雅可比行列式 $\dfrac{\partial(F,G)}{\partial(x,z)}=\begin{vmatrix}F_x&F_z\\G_x&G_z\end{vmatrix}\ne0$。根据隐函数存在定理，方程组可以在点 $(x_0,y_0,z_0)$ 附近确定 $x,z$ 为 $y$ 的函数：$x=x(y),z=z(y)$。代入方程组有：

   $$
   F(x(y),y,z(y))=0,\qquad G(x(y),y,z(y))=0.
   $$

   关于 $y$ 求导得：$\begin{cases}F_xx'+F_zz'=-F_y,\\G_xx'+G_zz'=-G_y.\end{cases}$（3分）解得：

   $$
   x'=\frac{\begin{vmatrix}-F_y&F_z\\-G_y&G_z\end{vmatrix} }{\begin{vmatrix}F_x&F_z\\G_x&G_z\end{vmatrix} }.\qquad\text{（3分）}
   $$

   在点 $P_0(x_0,y_0,z_0)$ 处，投影曲线 $L$ 的切向斜率（以 $x$ 为因变量，$y$ 为自变量）为：

   $$
   \frac{\,\mathrm{d} x}{\,\mathrm{d} y}\bigg|_{P_0}=\frac{F_zG_y-F_yG_z}{F_xG_z-F_zG_x}\bigg|_{P_0}.\qquad\text{（2分）}
   $$

   故 $L$ 过点 $(x_0,y_0)$ 的切线方程为：$x-x_0=\dfrac{\,\mathrm{d} x}{\,\mathrm{d} y}\big|_{P_0}(y-y_0)$。（2分）$\square$

   **评论：**本题也可以如此考虑：曲线 $\Gamma$ 的切向量同时垂直于 $F(x,y,z)=0$ 和 $G(x,y,z)=0$ 的法向量，而投影曲线 $L$ 的切向量即由 $\Gamma$ 的“切向量”抹去 $z$ 分量得到。于是：

   $$
   \gamma'(x_0,y_0,z_0)=\nabla F(x_0,y_0,z_0)\times\nabla G(x_0,y_0,z_0),
   $$

   从而 $l'(x_0,y_0)=(F_2G_3-F_3G_2,F_3G_1-F_1G_3,0)(x_0,y_0,z_0)$。从而切线方程为

   $$
   (F_3G_1-F_1G_3)(x-x_0)-(F_2G_3-F_3G_2)(y-y_0)=0,\qquad(x,y)\in\mathbb R^2.
   $$

   **评论：**若将题目未提示非零的项置于分母，或隐映射定理用错则扣3分。

5. （10分）求 $2x^2+2y^2+z^2=1$ 上一点，使 $F(x,y,z)=x^2+y^2+z^2$ 在方向 $l=\dfrac{\sqrt2}2\boldsymbol i-\dfrac{\sqrt2}2\boldsymbol j$ 上的方向导数最大。

   **【解答】** $F=x^2+y^2+z^2$ 沿单位方向 $\boldsymbol l=(1/\sqrt2,-1/\sqrt2,0)$ 的方向导数为 $\nabla F\cdot\boldsymbol l=\sqrt2(x-y)$。约束等价于

   $$
   (x-y)^2+(x+y)^2+z^2=1.
   $$

   故 $x-y\le1$，且 $x-y=1$ 当且仅当 $x+y=z=0$。唯一最大点是 $(1/2,-1/2,0)$，最大方向导数为 $\sqrt2$。

   **关于求极值的方法。**“验证二阶矩阵是必要的”这一命题为假。上述全局上界及唯一可达的等号条件已经证明全局最大值。二阶矩阵可以作为局部分类的方法之一，本题无须使用。

   **评分标准。**按 Lagrange 乘数法，求方向导数 2 分，列驻点方程 5 分，确定并论证所求极值 3 分。正确的不等式证明也得满分。方向导数有误但乘数法列式正确者得 5 分。

6. （10分）记 $\rho(A,B)=\inf\{|p-q|\mid p\in A,q\in B\}$。若 $A$ 为紧集，$B$ 为闭集，$A\cap B=\varnothing$，证明 $\rho(A,B)>0$。

   **【解答】** （集合距离按非空集合，或按扩展实数 $\inf\varnothing=+\infty$ 的惯例理解。）反证法。据定义，若 $\rho(A,B)=0$，则存在点列 $\{p_i\}_{i\in\mathbb N}\subseteq A,\{q_i\}_{i\in\mathbb N}\subseteq B$，使得 $\lVert p_i-q_i\rVert\le1/i$。据 $A$ 的紧性，存在 $\{p_i\}_{i\in\mathbb N}$ 的子列 $\{p_{k_i}\}_{i\in\mathbb N}$ 收敛于 $p\in A$。从而 $q_{k_i}=(q_{k_i}-p_{k_i})+p_{k_i}$ 也收敛于 $p\in A$。但 $\{q_{k_i}\}_{i\in\mathbb N}$ 是闭集 $B$ 中的收敛点列，据 $B'\subseteq B$ 有 $p\in B$，这就找到了 $p\in A\cap B\ne\varnothing$，与题目矛盾！$\square$

   **评论：**课后习题原题。也有同学用紧性论证，得满分。本题仅设三个得分档：严格的论证得满分，有瑕疵的论述得4分，数学语言错误的不得分。

7. （10分）$D\subset\mathbb R^n$，$D$ 为有界闭集，映射 $f:D\to D$ 满足对于任意 $x\ne y\in D$，有 $|f(x)-f(y)|<|x-y|$，证明存在 $x_0\in D$，$f(x_0)=x_0$。

   **【解答】** 任取 $x_0\in D$，构造迭代数列 $x_{n+1}=f(x_n)$。令 $a_n=\lVert x_{n+1}-x_n\rVert=\lVert f(x_n)-x_n\rVert$。若存在某个 $a_n=0$，则 $x_{n+1}=x_n$，即 $f(x_n)=x_n$，定理证毕。否则，假设所有 $a_n>0$。根据 $f$ 的性质：

   $$
   a_{n+1}=\lVert x_{n+2}-x_{n+1}\rVert=\lVert f(x_{n+1})-f(x_n)\rVert<\lVert x_{n+1}-x_n\rVert=a_n.
   $$

   由此得数列 $\{a_n\}$ 严格单调递减且有下界0，故存在极限 $\lim_{n\to\infty}a_n=L\ge0$。（4分）

   由于 $D$ 为有界闭集（紧集），数列 $\{x_n\}\subset D$ 必有收敛子列。设子列 $\{x_{n_k}\}\to p\in D$。由于 $\lVert f(x)-f(y)\rVert\le\lVert x-y\rVert$，显然 $f$ 在 $D$ 上连续。（3分）

   利用连续性：$x_{n_k+1}=f(x_{n_k})\to f(p)$，$x_{n_k+2}=f(x_{n_k+1})\to f(f(p))$。对应距离的极限：$a_{n_k}=\lVert x_{n_k+1}-x_{n_k}\rVert\to\lVert f(p)-p\rVert$。由于 $a_n\to L$，故 $\lVert f(p)-p\rVert=L$。同理，$a_{n_k+1}=\lVert x_{n_k+2}-x_{n_k+1}\rVert\to\lVert f(f(p))-f(p)\rVert=L$。（3分）

   若 $f(p)\ne p$，由题设条件有 $\lVert f(f(p))-f(p)\rVert<\lVert f(p)-p\rVert$，即 $L<L$，这产生矛盾。故必有 $f(p)=p$。取 $x_0=p$ 即可。$\square$

   **另证。**令 $D_0=D$，$D_{n+1}=f(D_n)$。由 $f(D)\subseteq D$，
   归纳可知 $D_{n+1}\subseteq D_n$。各 $D_n$ 都是非空紧集，因此
   $K=\bigcap_{n=0}^\infty D_n$ 是非空紧集，且 $f(K)\subseteq K$。
   反过来，若 $w\in K$，则 $w\in D_{n+1}=f(D_n)$ 对所有 $n$ 成立。
   于是各 $D_n\cap f^{-1}(\{w\})$ 构成递降的非空紧集列，故存在
   $x\in\bigcap_{n=0}^\infty(D_n\cap f^{-1}(\{w\}))$。此时 $x\in K$ 且
   $f(x)=w$，从而 $f(K)=K$。

   若 $K$ 含有两个不同的点，则可在 $K$ 内取到一对距离等于 $\operatorname{diam}(K)>0$ 的点。
   由 $f(K)=K$，这两个点可写成 $f(x),f(y)$，其中 $x,y\in K$ 且 $x\ne y$。
   但

   $$
   \operatorname{diam}(K)=\lVert f(x)-f(y)\rVert
   <\lVert x-y\rVert\le\operatorname{diam}(K),
   $$

   矛盾。因此 $K$ 是单点集，其唯一元素为 $f$ 的不动点。（以上均默认 $D$ 非空。）
