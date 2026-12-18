---
title: "2024 年秋季学期微分几何（H）期中试卷参考解答"
---

# 2024 年秋季学期微分几何（H）期中试卷参考解答

<div class="exam-links">

阅读：[试题](/math/differential-geometry/2024-fall-midterm-h) / **答案** / [试题+答案](/math/differential-geometry/2024-fall-midterm-h-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/pdf/2024-fall-midterm-h-answers.pdf) · [⬇️ 下载 PDF（81 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/differential-geometry/pdf/2024-fall-midterm-h-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/latex/2024-fall-midterm-h/2024-fall-midterm-h.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/raw/2024-fall-midterm-h.pdf)

</div>

{8pt
{

**提示：**

1. 试题中 $\mathbb{R}^3$ 等同于欧氏空间 $\mathbb{E}^3$。
2. 曲面 $M : r = r(u, v)$ 若满足 $F \equiv M \equiv 0$，则其 Gauss 方程和 Codazzi 方程可写为：

   $$
   -\sqrt{EG}\left(\left(\frac{(\sqrt{E})_v}{\sqrt{G} }\right)_v + \left(\frac{(\sqrt{G})_u}{\sqrt{E} }\right)_u\right) = LN
           \quad \text{和} \quad
           L_v = HE_v,\; N_u = HG_u.
   $$

} }

1. （8 分）

   - (1) $\displaystyle\begin{aligned}[t]
     \mathrm{d}f(v_p)
     &= \left.\frac{\mathrm{d} }{\mathrm{d}t}\right|_{t=0} f\bigl((2, 0, -1) + t(2, -1, 3)\bigr) \\
     &= \left.\frac{\mathrm{d} }{\mathrm{d}t}\right|_{t=0} f(2 + 2t,\, -t,\, -1 + 3t) \\
     &= \left.\frac{\mathrm{d} }{\mathrm{d}t}\right|_{t=0} \mathrm{e}^{2+2t}\cos(-t) \\
     &= \left.\bigl(\mathrm{e}^{2+2t}\cdot 2\cos(-t) + \mathrm{e}^{2+2t}\sin t\bigr)\right|_{t=0} \\
     &= 2\mathrm{e}^2.
   \end{aligned}$

     （倒数第二行中 $+\mathrm{e}^{2+2t}\sin t$ 原文如此，按求导应为 $-\mathrm{e}^{2+2t}\sin t$，在 $t=0$ 处均取 $0$。）

     （也可以用 $\mathrm{d}f(v_p) = \left(\dfrac{\partial f}{\partial x}\,\mathrm{d} x + \dfrac{\partial f}{\partial y}\,\mathrm{d} y + \dfrac{\partial f}{\partial z}\,\mathrm{d} z\right)(v_p)$。）

   - (2) $\displaystyle\begin{aligned}[t]
     \mathrm{d}x &= \cos\theta\,\mathrm{d} r + (-r\sin\theta)\,\mathrm{d}\theta, \\
     \mathrm{d}y &= \sin\theta\,\mathrm{d} r + r\cos\theta\,\mathrm{d}\theta, \\
     \mathrm{d}z &= \mathrm{d}z.
   \end{aligned}$

     因此

     $$
     \begin{aligned}
     \mathrm{d}x \wedge \mathrm{d}y \wedge \mathrm{d}z
       &= (\cos\theta\,\mathrm{d} r - r\sin\theta\,\mathrm{d}\theta) \wedge (\sin\theta\,\mathrm{d} r + r\cos\theta\,\mathrm{d}\theta) \wedge \mathrm{d}z \\
       &= r\,\mathrm{d} r \wedge \mathrm{d}\theta \wedge \mathrm{d}z.
     \end{aligned}
     $$

2. （13 分）

   - (1) $r'(s) = \left(-\dfrac{4}{5}\sin s,\, -\cos s,\, \dfrac{3}{5}\sin s\right)$，因此有 $|r'(s)| = 1$，故而 $s$ 为弧长参数。

   - (2) $r''(s) = \left(-\dfrac{4}{5}\cos s,\, \sin s,\, \dfrac{3}{5}\cos s\right)$。因为 $|r''(s)| = 1$，知主法向量

     $$
     n(s) = \left(-\frac{4}{5}\cos s,\, \sin s,\, \frac{3}{5}\cos s\right),
     $$

     从而副法向量

     $$
     b(s) = r'(s) \wedge n(s) = \left(-\frac{3}{5},\, 0,\, -\frac{4}{5}\right).
     $$

   - (3) 曲率 $\kappa(s) = |r''(s)| = 1$。因为 $\dfrac{\mathrm{d} }{\mathrm{d}s}b(s) = -\tau(s)n(s)$，而 $\dfrac{\mathrm{d} }{\mathrm{d}s}b(s) \equiv 0$，知 $\tau(s) \equiv 0$。

     由空间曲线基本定理，知该曲线为单位圆曲线。

3. （23 分）

   - (1) 由题意，$M_1$ 可表为

     $$
     \begin{aligned}
     r(s, v)
       &= \beta(s) + v\bigl(\beta'(s) + (0, 0, 1)\bigr) \\
       &= (\cos s, \sin s, 0) + v(-\sin s, \cos s, 1) \\
       &= (\cos s - v\sin s,\, \sin s + v\cos s,\, v).
     \end{aligned}
     $$

     此曲面作为点集为 $\{(x, y, z) \in \mathbb{R}^3 \mid x^2 + y^2 - z^2 = 1\}$。

     同样地，$M_2$ 可表为

     $$
     \begin{aligned}
     \bar{r}(s, v)
       &= \beta(s) + v\bigl(-\beta'(s) + (0, 0, 1)\bigr) \\
       &= (\cos s + v\sin s,\, \sin s - v\cos s,\, v).
     \end{aligned}
     $$

     其点集仍为 $\{(x, y, z) \in \mathbb{R}^3 \mid x^2 + y^2 - z^2 = 1\}$。

     因此，$M_1$ 和 $M_2$ 作为 $\mathbb{R}^3$ 的点集相等。

   - (2) 由题意，旋转面 $M$ 可参数化为

     $$
     r(t, \theta) = \bigl(g(t),\, h(t)\cos\theta,\, h(t)\sin\theta\bigr).
     $$

     作参数变换

     $$
     \begin{cases}
         u = h(t), \\
         v = \theta.
       \end{cases}
     $$

     因为

     $$
     \begin{vmatrix}
         \dfrac{\partial u}{\partial t} & \dfrac{\partial u}{\partial \theta} \\[10pt]
         \dfrac{\partial v}{\partial t} & \dfrac{\partial v}{\partial \theta}
       \end{vmatrix}
       =
       \begin{vmatrix}
         h'(t) & 0 \\
         0 & 1
       \end{vmatrix}
       \ne 0,
     $$

     故为可容许参数变换。

     又因 $h'(t)$ 恒不为 $0$，可设 $h'(t) > 0$，$\forall t$，即 $h$ 单调，因此反函数 $h^{-1}$ 存在，即 $t = h^{-1}(u)$。

     定义函数 $f(u) := g(h^{-1}(u))$，则曲面被重新参数化为

     $$
     r(u, v) = (f(u),\, u\cos v,\, u\sin v).
     $$

   - (3) 计算其切向量如下

     $$
     \begin{aligned}
     r_u &= (f_u,\, \cos v,\, \sin v), \\
       r_v &= (0,\, -u\sin v,\, u\cos v).
     \end{aligned}
     $$

     故而 $r_u \wedge r_v = (u,\, -u f_u\cos v,\, -u f_u\sin v)$。则其单位法向量

     $$
     n = \frac{r_u \wedge r_v}{|r_u \wedge r_v|}
         = \frac{u(1,\, -f_u\cos v,\, -f_u\sin v)}{\sqrt{u^2 f_u^2 + u^2} }
         = \frac{(1,\, -f_u\cos v,\, -f_u\sin v)}{\sqrt{f_u^2 + 1} }.
     $$

     由此可计算第一、第二基本形式如下

     $$
     \begin{aligned}
     E &= 1 + f_u^2, \quad F = 0, \quad G = u^2, \\
       L &= \langle r_{uu}, n \rangle = \langle (f_{uu}, 0, 0), n \rangle = \frac{f_{uu} }{\sqrt{f_u^2 + 1} }, \\
       M &= \langle r_{uv}, n \rangle = \langle (0, -\sin v, \cos v), n \rangle = 0, \\
       N &= \langle r_{vv}, n \rangle = \langle (0, -u\cos v, -u\sin v), n \rangle = \frac{u f_u}{\sqrt{f_u^2 + 1} }.
     \end{aligned}
     $$

     则 Weingarten 变换 $\mathcal{W}$ 满足

     $$
     \mathcal{W}\begin{pmatrix} r_u \\ r_v \end{pmatrix}
       = \begin{pmatrix} L & M \\ M & N \end{pmatrix}
         \begin{pmatrix} E & F \\ F & G \end{pmatrix}^{-1}
         \begin{pmatrix} r_u \\ r_v \end{pmatrix}
       = \begin{pmatrix} \dfrac{L}{E} & 0 \\[8pt] 0 & \dfrac{N}{G} \end{pmatrix}
         \begin{pmatrix} r_u \\ r_v \end{pmatrix}.
     $$

     故主曲率

     $$
     k_1 = \frac{L}{E} = \frac{f_{uu} }{(1 + f_u^2)^{3/2} }, \qquad
       k_2 = \frac{N}{G} = \frac{f_u}{u\sqrt{f_u^2 + 1} }.
     $$

     高斯曲率

     $$
     K = \frac{f_u f_{uu} }{u(1 + f_u^2)^2}, \qquad
       H = \frac{1}{2}\left[\frac{f_{uu} }{(1 + f_u^2)^{3/2} } + \frac{f_u}{u\sqrt{f_u^2 + 1} }\right].
     $$

4. （15 分）

   - (1) 证明：$r - c$ 为 $\mathbb{R}^3$ 中向量，必存在函数 $x(s), y(s), z(s)$ 使

     $$
     r(s) - c = x(s)t(s) + y(s)n(s) + z(s)b(s),
     $$

     其中 $\{r;\, t, n, b\}$ 为曲线的 Frenet 标架。

     首先 $r(s) - c$ 为球面的径向，与 $t(s)$ 垂直（即 $\langle r(s) - c, r(s) - c \rangle \equiv \text{Const} \Rightarrow \langle r(s) - c, t(s) \rangle = 0$），故 $x(s) \equiv 0$，即

     $$
     r(s) - c = y(s)n(s) + z(s)b(s). \tag*{$\langle 1\rangle$}
     $$

     $\langle 1\rangle$ 式两边求导得

     $$
     t(s) = y'(s)n(s) + y(s)n'(s) + z'(s)b(s) + z(s)b'(s).
     $$

     由 Frenet 标架运动方程知

     $$
     t(s) = y'(s)n(s) + y(s)\bigl(-\kappa(s)t(s) + \tau(s)b(s)\bigr) + z'(s)b(s) + z(s)\bigl(-\tau(s)n(s)\bigr).
     $$

     故有

     $$
     -y(s)\kappa(s) \equiv 1, \qquad y'(s) - \tau(s)z(s) \equiv 0, \qquad y(s)\tau(s) + z'(s) \equiv 0.
     $$

     这意味着

     $$
     \begin{aligned}
     y(s) &= -\frac{1}{\kappa(s)} = -\rho(s), \\
       z(s) &= \frac{y'(s)}{\tau(s)} = -\rho'(s)\sigma(s).
     \end{aligned}
     $$

     即 $r - c = -\rho n - \rho'\sigma b$。

   - (2) 由 (a) 提示，我们只需证 $r + \rho n + \rho'\sigma b$ 为常向量。

     $$
     \begin{aligned}
     \frac{\mathrm{d} }{\mathrm{d}s}(r + \rho n + \rho'\sigma b)
       &= t(s) + \rho' n + \rho n' + (\rho'\sigma)' b + \rho'\sigma b' \\
       &= t(s) + \rho' n + \rho(-\kappa t + \tau b) + (\rho'\sigma)' b + \rho'\sigma(-\tau n) \\
       &= (1 - \rho\kappa)t + (\rho' - \rho'\sigma\tau)n + \bigl(\rho\tau + (\rho'\sigma)'\bigr)b. \qquad\text{$\langle 2\rangle$}
     \end{aligned}
     $$

     易见 $1 - \rho\kappa \equiv 0$，$1 - \sigma\tau \equiv 0$。

     注意到 $\rho^2 + (\rho'\sigma)^2 \equiv \text{常数}$，求导得 $2\rho\rho' + 2(\rho'\sigma)(\rho'\sigma)' \equiv 0$。回忆 $\rho' \ne 0$，则

     $$
     (\rho'\sigma)' = -\frac{2\rho\rho'}{2\rho'\sigma} = -\frac{\rho}{\sigma} = -\rho\tau.
     $$

     故而 $\rho\tau + (\rho'\sigma)' \equiv 0$。

     代入 $\langle 2\rangle$ 式得 $\dfrac{\mathrm{d} }{\mathrm{d}s}(r + \rho n + \rho'\sigma b) \equiv 0$，即 $r + \rho n + \rho'\sigma b \equiv c$ 为常向量。故而 $r - c = -\rho n - \rho'\sigma b$ 模长 $\rho^2 + (\rho'\sigma)^2$ 为常数（原文如此，严格而言为模长的平方）。即 $r$ 落在一个球面上。 $\square$

5. （16 分）

   - (1) 因 Weingarten 变换的特征值为两个主曲率 $k_1, k_2$，故其特征多项式为

     $$
     \begin{aligned}
     (x - k_1)(x - k_2)
       &= x^2 - (k_1 + k_2)x + k_1 k_2 \\
       &= x^2 - 2Hx + K.
     \end{aligned}
     $$

     因此有 $\mathcal{W}^2 - 2H\mathcal{W} + K\,\mathrm{Id} = 0$。

     对 $v, w \in T_pM$，则有 $\langle \mathcal{W}^2(v) - 2H\mathcal{W}(v) + Kv,\, w \rangle = 0$，此即

     $$
     \langle \mathcal{W}^2(v), w \rangle - 2H\mathrm{II}(v, w) + K\mathrm{I}(v, w) = 0.
     $$

     （亦可通过表 $v, w$ 为主方向组合直接验证。）

   - (2) $v = v_1 r_u + v_2 r_v$ 为主方向，当且仅当 $\mathcal{W}(v) \parallel v$。而

     $$
     \begin{aligned}
     \mathcal{W}(v)
       &= (v_1\;\; v_2)\,\mathcal{W}\begin{pmatrix} r_u \\ r_v \end{pmatrix} \\
       &= (v_1\;\; v_2)\begin{pmatrix} L & M \\ M & N \end{pmatrix}\begin{pmatrix} E & F \\ F & G \end{pmatrix}^{-1}\begin{pmatrix} r_u \\ r_v \end{pmatrix} \\
       &= (v_1\;\; v_2)\frac{1}{EG - F^2}\begin{pmatrix} LG - MF & -LF + ME \\ MG - NF & -MF + NE \end{pmatrix}\begin{pmatrix} r_u \\ r_v \end{pmatrix} \\
       &= \frac{1}{EG - F^2}\Bigl(v_1(LG - MF) + v_2(MG - NF), \\
       &\qquad\qquad\qquad v_1(-LF + ME) + v_2(-MF + NE)\Bigr)\begin{pmatrix} r_u \\ r_v \end{pmatrix}.
     \end{aligned}
     $$

     $$
     \mathcal{W}(v) \parallel v \;\Rightarrow\; \bigl[v_1(LG - MF) + v_2(MG - NF)\bigr]v_2 = v_1\bigl[v_1(-LF + ME) + v_2(-MF + NE)\bigr],
     $$

     即：

     $$
     v_1^2(ME - LF) + v_1 v_2(EN - LG) + v_2^2(NF - MG) = 0,
     $$

     即

     $$
     \begin{vmatrix}
         v_2^2 & -v_1 v_2 & v_1^2 \\
         E & F & G \\
         L & M & N
       \end{vmatrix} = 0.
     $$

6. （25 分）

   - (1) 作业题。

   - (2) 因参数化为正交曲率线网，则 $F = M = 0$。由定义

     $$
     \begin{aligned}
     \Gamma_{22}^1
       &= \frac{1}{2}g^{1\alpha}(g_{\alpha 2, 2} + g_{2\alpha, 2} - g_{22, \alpha}) \\
       &= \frac{1}{2}g^{11}(2g_{12, 2} - g_{22, 1}) + \frac{1}{2}g^{12}(g_{22, 2}).
     \end{aligned}
     $$

     因 $\begin{pmatrix} E & 0 \\ 0 & G \end{pmatrix}^{-1} = \begin{pmatrix} \frac{1}{E} & 0 \\ 0 & \frac{1}{G} \end{pmatrix}$，知 $g^{11} = \dfrac{1}{E}$，$g^{12} = 0$，故

     $$
     \Gamma_{22}^1 = \frac{1}{2}\frac{1}{E}(0 - G_u) = -\frac{G_u}{2E}.
     $$

   - (3) 由自然标架运动方程知

     $$
     r_{vv} = \Gamma_{22}^\alpha r_\alpha + b_{22} n = \Gamma_{22}^1 r_1 + \Gamma_{22}^2 r_2 + b_{22} n,
     $$

     故 $r_{vv} \wedge r_v = \Gamma_{22}^1 r_u \wedge r_v$。

   - (4) 我们证明 $\Gamma_{22}^1 = 0$，只需 $G_u = 0$。

     由 Codazzi 方程

     $$
     N_u = H G_u. \tag*{$\langle 3\rangle$}
     $$

     由于 $F = M = 0$，知 $r_u, r_v$ 均为主方向，其相应主曲率为 $k_1 = \dfrac{L}{E}$，$k_2 = \dfrac{N}{G}$。由题设 $\dfrac{N}{G} \equiv 0$，因 $G \ne 0$ 知 $N \equiv 0$。

     代入 Codazzi 方程 $\langle 3\rangle$ 有 $H G_u \equiv 0$。

     又因 $H = \dfrac{1}{2}\left(\dfrac{L}{E} + \dfrac{N}{G}\right) = \dfrac{1}{2}\dfrac{L}{E}$，及曲面无脐点之假设有 $H \ne 0$。这说明 $G_u \equiv 0$。故而 $\Gamma_{22}^1 = 0$，即 $r_{vv} \wedge r_v = 0$。

     由 (a) 知 $r_v$ 方向不变，故 $v$-线为直线，$M$ 为直纹面。
