---
title: "2023 年秋季学期微分几何期末试卷及参考解答"
---

# 2023 年秋季学期微分几何期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/differential-geometry/2023-fall-final) / [答案](/math/differential-geometry/2023-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/pdf/2023-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（119 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/differential-geometry/pdf/2023-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/latex/2023-fall-final/2023-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/raw/2023-fall-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/raw/2023-fall-final-2.pdf)

</div>

1. 【14分】设曲面 $S:\bm{r}=\bm{r}(u,v)$ 的第一基本形式为 $\mathrm{I}=E\,du\,du+2F\,du\,dv+G\,dv\,dv$，求 Christoffel 符号 $\Gamma_{12}^2$。

   **【解答】** 记 $(u^1, u^2)=(u,v)$，则

   $$
   \begin{aligned}
   \Gamma_{12}^{2}
   &= \frac{1}{2}g^{21}\left(\frac{\partial g_{11} }{\partial u^2} + \frac{\partial g_{12} }{\partial u^1} - \frac{\partial g_{12} }{\partial u^1}\right) \\
   &\quad + \frac{1}{2}g^{22}\left(\frac{\partial g_{21} }{\partial u^2} + \frac{\partial g_{22} }{\partial u^1} - \frac{\partial g_{12} }{\partial u^2}\right) \\
   &= \frac{1}{2}g^{21}\frac{\partial g_{11} }{\partial u^2} + \frac{1}{2}g^{22}\frac{\partial g_{22} }{\partial u^1}.
   \end{aligned}
   $$

   现 $(g_{ij}) = \begin{pmatrix} E & F \\ F & G \end{pmatrix}$，$(g^{ij}) = \begin{pmatrix} E & F \\ F & G \end{pmatrix}^{-1} = \dfrac{1}{EG-F^2}\begin{pmatrix} G & -F \\ -F & E \end{pmatrix}$，

   故

   $$
   \begin{aligned}
   \Gamma_{12}^{2}
   &= \frac{1}{2}\left(\frac{-F}{EG-F^2}\right)\frac{\partial E}{\partial v} + \frac{1}{2}\left(\frac{E}{EG-F^2}\right)\frac{\partial G}{\partial u} \\
   &= \frac{1}{2}\frac{1}{EG-F^2}\left(E\frac{\partial G}{\partial u} - F\frac{\partial E}{\partial v}\right).
   \end{aligned}
   $$

2. 【16分】设 $\{\bm{r};e_1,e_2,e_3\}$ 为曲面 $S:\bm{r}=\bm{r}(u,v)$ 的一个正交标架，其中 $e_3$ 为曲面 $S$ 的单位法向量场。设 $\bar{e}_1=\cos\theta\,e_1+\sin\theta\,e_2$，$\bar{e}_2=-\sin\theta\,e_1+\cos\theta\,e_2$，$\bar{e}_3=e_3$，其中 $\theta=\theta(u,v)$ 为任意可微函数。记 $\omega^i:=\langle d\bm{r},e_i\rangle$，$\bar{\omega}^i:=\langle d\bm{r},\bar{e}_i\rangle$，$\omega_i^j:=\langle de_i,e_j\rangle$，$\bar{\omega}_i^j:=\langle d\bar{e}_i,\bar{e}_j\rangle$。求：$\bar{\omega}_1^2-\omega_1^2$ 与 $(\bar{\omega}^1\bar{\omega}_2^3-\bar{\omega}^2\bar{\omega}_1^3)-(\omega^1\omega_2^3-\omega^2\omega_1^3)$。

   **【解答】** 已有

   $$
   \begin{pmatrix}\bar{e}_1 \\ \bar{e}_2\end{pmatrix}
   = \begin{pmatrix}\cos\theta & \sin\theta \\ -\sin\theta & \cos\theta\end{pmatrix}\begin{pmatrix}e_1 \\ e_2\end{pmatrix}
   \triangleq A\begin{pmatrix}e_1 \\ e_2\end{pmatrix},
   $$

   因

   $$
   \begin{aligned}
   \,\mathrm{d}\vec{r}
   &= \begin{pmatrix}\omega^1 & \omega^2\end{pmatrix}\begin{pmatrix}e_1 \\ e_2\end{pmatrix} \\
   &= \begin{pmatrix}\bar{\omega}^1 & \bar{\omega}^2\end{pmatrix}\begin{pmatrix}\bar{e}_1 \\ \bar{e}_2\end{pmatrix}
    = \begin{pmatrix}\bar{\omega}^1 & \bar{\omega}^2\end{pmatrix}A\begin{pmatrix}e_1 \\ e_2\end{pmatrix},
   \end{aligned}
   $$

   有 $\begin{pmatrix}\omega^1 & \omega^2\end{pmatrix} = \begin{pmatrix}\bar{\omega}^1 & \bar{\omega}^2\end{pmatrix}A$，或者 $\begin{pmatrix}\bar{\omega}^1 & \bar{\omega}^2\end{pmatrix} = \begin{pmatrix}\omega^1 & \omega^2\end{pmatrix}A^{-1}$。

   $$
   \begin{aligned}
   \,\mathrm{d}\bar{e}_1 &= -\sin\theta\,\mathrm{d}\theta\, e_1 + \cos\theta\,\mathrm{d} e_1 + \cos\theta\,\mathrm{d}\theta\, e_2 + \sin\theta\,\mathrm{d} e_2, \\
   \,\mathrm{d}\bar{e}_2 &= -\cos\theta\,\mathrm{d}\theta\, e_1 - \sin\theta\,\mathrm{d} e_1 - \sin\theta\,\mathrm{d}\theta\, e_2 + \cos\theta\,\mathrm{d} e_2.
   \end{aligned}
   $$

   则

   $$
   \begin{aligned}
   \bar{\omega}_1^2 = \langle \,\mathrm{d}\bar{e}_1, \bar{e}_2\rangle
   &= \langle -\sin\theta\,\mathrm{d}\theta\, e_1 + \cos\theta\,\mathrm{d} e_1 + \cos\theta\,\mathrm{d}\theta\, e_2 + \sin\theta\,\mathrm{d} e_2,\; -\sin\theta\, e_1 + \cos\theta\, e_2\rangle \\
   &= (\sin^2\theta\,\mathrm{d}\theta + \cos^2\theta\,\mathrm{d}\theta) + \cos^2\theta\,\omega_1^2 - \sin^2\theta\,\omega_2^1 \\
   &= \,\mathrm{d}\theta + \omega_1^2.
   \end{aligned}
   $$

   故 $\bar{\omega}_1^2 - \omega_1^2 = \,\mathrm{d}\theta$。

   $$
   \begin{aligned}
   \bar{\omega}_1^3 &= \langle \,\mathrm{d}\bar{e}_1, \bar{e}_3\rangle = \langle \,\mathrm{d}\bar{e}_1, e_3\rangle = \cos\theta\,\omega_1^3 + \sin\theta\,\omega_2^3, \\
   \bar{\omega}_2^3 &= \langle \,\mathrm{d}\bar{e}_2, \bar{e}_3\rangle = \langle \,\mathrm{d}\bar{e}_2, e_3\rangle = -\sin\theta\,\omega_1^3 + \cos\theta\,\omega_2^3.
   \end{aligned}
   $$

   从而：

   $$
   \begin{pmatrix}\bar{\omega}_2^3 \\ -\bar{\omega}_1^3\end{pmatrix}
   = \begin{pmatrix}\cos\theta & \sin\theta \\ -\sin\theta & \cos\theta\end{pmatrix}\begin{pmatrix}\omega_2^3 \\ -\omega_1^3\end{pmatrix}
   = A\begin{pmatrix}\omega_2^3 \\ -\omega_1^3\end{pmatrix},
   $$

   故

   $$
   \begin{aligned}
   \bar{\omega}^1\bar{\omega}_2^3 - \bar{\omega}^2\bar{\omega}_1^3
   &= \begin{pmatrix}\bar{\omega}^1 & \bar{\omega}^2\end{pmatrix}\begin{pmatrix}\bar{\omega}_2^3 \\ -\bar{\omega}_1^3\end{pmatrix} \\
   &= \begin{pmatrix}\omega^1 & \omega^2\end{pmatrix}A^{-1}A\begin{pmatrix}\omega_2^3 \\ -\omega_1^3\end{pmatrix} \\
   &= \begin{pmatrix}\omega^1 & \omega^2\end{pmatrix}\begin{pmatrix}\omega_2^3 \\ -\omega_1^3\end{pmatrix}
    = \omega^1\omega_2^3 - \omega^2\omega_1^3.
   \end{aligned}
   $$

   故 $(\bar{\omega}^1\bar{\omega}_2^3 - \bar{\omega}^2\bar{\omega}_1^3) - (\omega^1\omega_2^3 - \omega^2\omega_1^3) = 0$。

   综上：

   $$
   \begin{aligned}
   1^\circ\colon &\ \bar{\omega}_1^2 - \omega_1^2 = \,\mathrm{d}\theta, \\
   2^\circ\colon &\ (\bar{\omega}^1\bar{\omega}_2^3 - \bar{\omega}^2\bar{\omega}_1^3) - (\omega^1\omega_2^3 - \omega^2\omega_1^3) = 0.
   \end{aligned}
   $$

3. 【18分】是否存在曲面分别以如下 $\phi_1,\phi_2$ 为第一、第二基本形式？说明理由。

   - (1) $\phi_1=du\,du+dv\,dv,\qquad \phi_2=du\,du+3\,dv\,dv$；
   - (2) $\phi_1=du\,du+dv\,dv,\qquad \phi_2=-du\,du$；
   - (3) $\phi_1=4\cos^2 v\,du\,du+dv\,dv,\qquad \phi_2=du\,du+4\cos^2 v\,dv\,dv,\qquad(\cos v>0)$。

   **【解答】** 由曲面论基本定理，只须验证 $\phi_1, \phi_2$ 是否满足 Gauss--Codazzi 方程：

   - Gauss 方程：

     $$
     -\frac{1}{\sqrt{EG} }\left(\left(\frac{(\sqrt{E})_v}{\sqrt{G} }\right)_v + \left(\frac{(\sqrt{G})_u}{\sqrt{E} }\right)_u\right) = \frac{LN}{EG}.
     $$

   - Codazzi 方程：

     $$
     \begin{aligned}
     L_v &= H E_v, \\
     N_u &= H G_u,
     \end{aligned}
     \qquad \text{其中}\; H = \frac{1}{2}\left(\frac{L}{E} + \frac{N}{G}\right).
     $$

   这里 $\mathrm{I} = E\,\mathrm{d} u\,\mathrm{d} u + G\,\mathrm{d} v\,\mathrm{d} v$，$\mathrm{II} = L\,\mathrm{d} u\,\mathrm{d} u + N\,\mathrm{d} v\,\mathrm{d} v$。

   - (1) 令 $E=1$，$G=1$，$L=1$，$N=3$，Gauss 方程左边 $=0$，右边 $=3$，不成立，故不存在曲面。

   - (2) 令 $E=1$，$G=1$，$L=-1$，$N=0$，则

     - 1 Gauss 方程：左边 $=0$，右边 $=0$，成立；
     - 2 Codazzi 方程：左边 $=0$，右边 $=0$，成立。

     故存在曲面。

   - (3) 令 $E = 4\cos^2 v$，$G = 1$，$L = 1$，$N = 4\cos^2 v$，$H = \dfrac{1}{2}\left(\dfrac{1}{4\cos^2 v} + 4\cos^2 v\right)$，

     Gauss 方程：

     $$
     \text{左边} = -\frac{1}{2\cos v}\big((2\cos v)_{vv}\big) = -\frac{-2\cos v}{2\cos v} = 1,\qquad \text{右边} = 1,\quad \text{成立}.
     $$

     Codazzi 方程：$L_v = 0$，但

     $$
     H E_v = \frac{1}{2}\left(\frac{1}{4\cos^2 v} + 4\cos^2 v\right)(-8\cos v\sin v) \not\equiv 0,
     $$

     故 Codazzi 方程不成立，不存在曲面。

4. 【12分】设曲面 $S$ 的主曲率 $k_1,k_2$ 为光滑函数，曲面参数 $(u,v)$ 使得 $\bm{r}_u,\bm{r}_v$ 分别为主曲率 $k_1,k_2$ 对应的主方向。设曲面一点 $P_0$ 处 $k_1(P_0)>k_2(P_0)$，且 $P_0$ 为 $k_1$ 的局部极大值点，为 $k_2$ 的局部极小值点。

   - (1) 记曲面 $S$ 的第一，第二基本形式分别为 $\mathrm{I}=E\,du\,du+G\,dv\,dv$，$\mathrm{II}=L\,du\,du+N\,dv\,dv$。求解 $k_1,k_2$ 的表达式以及 $\dfrac{\partial E}{\partial v}(P_0)$，$\dfrac{\partial G}{\partial u}(P_0)$ 的数值。
   - (2) 证明：$P_0$ 处的 Gauss 曲率 $K(P_0)\le 0$。

   **【解答】** **(1)** 一方面 $W\begin{pmatrix}\vec{r}_u \\ \vec{r}_v\end{pmatrix} = \begin{pmatrix} k_1 & 0 \\ 0 & k_2 \end{pmatrix}\begin{pmatrix}\vec{r}_u \\ \vec{r}_v\end{pmatrix}$，另一方面

   $$
   W\begin{pmatrix}\vec{r}_u \\ \vec{r}_v\end{pmatrix}
   = \begin{pmatrix} L & 0 \\ 0 & N \end{pmatrix}\begin{pmatrix} E & 0 \\ 0 & G \end{pmatrix}^{-1}\begin{pmatrix}\vec{r}_u \\ \vec{r}_v\end{pmatrix}
   = \begin{pmatrix} \dfrac{L}{E} & 0 \\ 0 & \dfrac{N}{G} \end{pmatrix}\begin{pmatrix}\vec{r}_u \\ \vec{r}_v\end{pmatrix},
   $$

   故 $k_1 = \dfrac{L}{E}$，$k_2 = \dfrac{N}{G}$。

   因 $P_0$ 是 $k_1$ 局部极大值点，则 $0 = \left(\dfrac{L}{E}\right)_v(P_0) = \dfrac{L_v E - L E_v}{E^2}(P_0) = 0$，故

   $$
   L_v(P_0) = \frac{L}{E}(P_0) E_v(P_0) = k_1(P_0) E_v(P_0). \tag{1}
   $$

   由 Codazzi 方程，

   $$
   L_v(P_0) = \frac{1}{2}\big(k_1(P_0) + k_2(P_0)\big) E_v(P_0). \tag{2}
   $$

   结合 (1), (2) 有：

   $$
   \frac{1}{2}\big(k_1(P_0) - k_2(P_0)\big) E_v(P_0) = 0 \xRightarrow[\,k_1(P_0)>k_2(P_0)\,]{} E_v(P_0) = 0.
   $$

   因 $P_0$ 是 $k_2$ 的局部极小值点，则 $0 = \left(\dfrac{N}{G}\right)_u(P_0) = \dfrac{N_u G - N G_u}{G^2}(P_0) = 0$，故

   $$
   N_u(P_0) = \frac{N}{G}(P_0) G_u(P_0) = k_2(P_0) G_u(P_0). \tag{3}
   $$

   由 Codazzi 方程：

   $$
   N_u(P_0) = \frac{1}{2}\big(k_1(P_0) + k_2(P_0)\big) G_u(P_0). \tag{4}
   $$

   结合 (3), (4) 有：

   $$
   \frac{1}{2}\big(k_2(P_0) - k_1(P_0)\big) G_u(P_0) = 0 \xRightarrow[\,k_1(P_0)>k_2(P_0)\,]{} G_u(P_0) = 0.
   $$

   **(2) 证明：**因 $P_0$ 是 $k_1$ 局部极大值点，有：

   $$
   0 \ge \left(\frac{L}{E}\right)_{vv}(P_0) = \left(\frac{L_v E - L E_v}{E^2}\right)_v(P_0) \xlongequal{E_v(P_0)=0} \frac{L_{vv}E - L E_{vv} }{E^2}(P_0). \tag{5}
   $$

   由 Codazzi 方程 $L_v = H E_v$ 关于 $v$ 求导：

   $$
   L_{vv}(P_0) = H E_{vv}(P_0). \tag{6}
   $$

   结合 (5), (6) 知：$(HE - L)E_{vv}(P_0) \le 0$，

   因：

   $$
   (HE - L)(P_0) = E(P_0)\left(H(P_0) - \frac{L}{E}(P_0)\right) = E(P_0)\cdot\frac{1}{2}\big(k_2(P_0) - k_1(P_0)\big) < 0,
   $$

   有 $E_{vv}(P_0) \ge 0$。

   因 $P_0$ 是 $k_2$ 局部极小值点，有：

   $$
   0 \le \left(\frac{N}{G}\right)_{uu}(P_0) = \left(\frac{N_u G - N G_u}{G^2}\right)_u(P_0) \xlongequal{G_u(P_0)=0} \frac{N_{uu}G - N G_{uu} }{G^2}(P_0). \tag{7}
   $$

   又由 Codazzi 方程：$N_u = H G_u$ 关于 $u$ 求导：

   $$
   N_{uu}(P_0) = H G_{uu}(P_0). \tag{8}
   $$

   由 (7), (8) 可知：$(HG - N)G_{uu}(P_0) \ge 0$。

   因

   $$
   (HG - N)(P_0) = G(P_0)\left(H(P_0) - \frac{N}{G}(P_0)\right) = G(P_0)\cdot\frac{1}{2}\big(k_1(P_0) - k_2(P_0)\big) > 0,
   $$

   有 $G_{uu}(P_0) \ge 0$。

   故

   $$
   \begin{aligned}
   K(P_0)
   &= -\frac{1}{\sqrt{EG} }\left(\left(\frac{(\sqrt{E})_v}{\sqrt{G} }\right)_v + \left(\frac{(\sqrt{G})_u}{\sqrt{E} }\right)_u\right)(P_0) \\
   &= -\frac{1}{\sqrt{EG} }\left(\left(\frac{\frac{1}{2}E_v}{\sqrt{EG} }\right)_v + \left(\frac{\frac{1}{2}G_u}{\sqrt{EG} }\right)_u\right)(P_0) \\
   &\xlongequal[\,G_u(P_0)=0\,]{\,E_v(P_0)=0\,} -\frac{1}{\sqrt{EG} }\left(\frac{1}{2}\frac{E_{vv} }{\sqrt{EG} } + \frac{1}{2}\frac{G_{uu} }{\sqrt{EG} }\right)(P_0) \\
   &= -\frac{1}{2}\frac{1}{EG}(E_{vv} + G_{uu})(P_0)
   \underset{\mathclap{\substack{\uparrow \\[2pt] \text{已证}\; E_{vv}(P_0)\ge 0\;\text{且}\; E(P_0)>0 \\[1pt] G_{uu}(P_0)\ge 0,\; G(P_0)>0} } }{\le} 0.
   \end{aligned}
   $$

5. 【10分】判断曲面 $\bm{r}(u,v)=(u\cos v,\,u\sin v,\,\log u)$ 与 $\tilde{\bm{r} }(x,y)=(x\cos y,\,x\sin y,\,y)$ 是否等距，并证明之。

   **【解答】** 曲面 $\vec{r}(u,v)$：$\vec{r}_u = \left(\cos v, \sin v, \dfrac{1}{u}\right)$，$\vec{r}_v = (-u\sin v, u\cos v, 0)$，

   $$
   E = \vec{r}_u \cdot \vec{r}_u = 1 + \frac{1}{u^2},\qquad F = \vec{r}_u \cdot \vec{r}_v = 0,\qquad G = \vec{r}_v \cdot \vec{r}_v = u^2,
   $$

   $$
   \mathrm{I} = \left(1 + \frac{1}{u^2}\right)\,\mathrm{d} u^2 + u^2\,\mathrm{d} v^2,
   $$

   Gauss 曲率

   $$
   \begin{aligned}
   K &= -\frac{1}{\sqrt{EG} }\left(\left(\frac{(\sqrt{E})_v}{\sqrt{G} }\right)_v + \left(\frac{(\sqrt{G})_u}{\sqrt{E} }\right)_u\right) \\
     &= -\frac{1}{\sqrt{1+u^2} }\left(\frac{u}{\sqrt{1+u^2} }\right)_u = -\frac{1}{(1+u^2)^2}.
   \end{aligned}
   $$

   曲面 $\tilde{r}(x,y)$：$\tilde{r}_x = (\cos y, \sin y, 0)$，$\tilde{r}_y = (-x\sin y, x\cos y, 1)$，

   $$
   \tilde{E} = \tilde{r}_x \cdot \tilde{r}_x = 1,\qquad \tilde{F} = \tilde{r}_x \cdot \tilde{r}_y = 0,\qquad \tilde{G} = \tilde{r}_y \cdot \tilde{r}_y = x^2 + 1,
   $$

   则 $\tilde{\mathrm{I} } = \,\mathrm{d} x^2 + (x^2 + 1)\,\mathrm{d} y^2$，

   Gauss 曲率

   $$
   \begin{aligned}
   \tilde{K} &= -\frac{1}{\sqrt{\tilde{E}\tilde{G} } }\left(\left(\frac{(\sqrt{\tilde{E} })_y}{\sqrt{\tilde{G} } }\right)_y + \left(\frac{(\sqrt{\tilde{G} })_x}{\sqrt{\tilde{E} } }\right)_x\right) \\
             &= -\frac{1}{\sqrt{1+x^2} }\left(\sqrt{x^2+1}\right)_{xx} = -\frac{1}{(1+x^2)^2}.
   \end{aligned}
   $$

   若 $r(u,v)$ 和 $\tilde{r}(x,y)$ 等距，由 Gauss 绝妙定理有 $K \underset{\mathclap{\substack{\uparrow \\ \text{参数对应} } } }{=} \tilde{K}$，故有参数对应：$u = x$（假设 $x > 0$），但

   $$
   \begin{aligned}
   \mathrm{I}(u,v) = \left(1 + \frac{1}{u^2}\right)\,\mathrm{d} u^2 + u^2\,\mathrm{d} v^2
   &\xlongequal[\,v=f(y)\,]{u=x} \left(1 + \frac{1}{x^2}\right)\,\mathrm{d} x^2 + x^2 f'(y)^2 \,\mathrm{d} y^2 \\
   &\neq \,\mathrm{d} x^2 + (1+x^2)\,\mathrm{d} y^2 = \tilde{\mathrm{I} }(x,y),
   \end{aligned}
   $$

   矛盾，故曲面 $\vec{r}(u,v)$ 和 $\tilde{r}(x,y)$ 不等距。

6. 【10分】在单位球面 $S^2$ 上，求在 $P_0=\frac{\sqrt{2} }{2}(1,0,1)$ 处的切向量 $v=\frac{\sqrt{2} }{2}(-1,0,1)$ 沿着曲线 $\gamma(t)=\frac{\sqrt{2} }{2}(\cos t,\sin t,1)$（$t\in[0,2\pi]$）平行移动回到 $P_0$ 处的切向量 $v'$。

   **【解答】** 设球面 $\mathbb{S}^2$ 参数方程：$\vec{r}(u,v) = (\cos u\cos v, \cos u\sin v, \sin u)$，$u \in \left(-\dfrac{\pi}{2}, \dfrac{\pi}{2}\right)$，$v \in (0, 2\pi)$。

   令 $u = \dfrac{\pi}{4}$，$v = t$ 即有 $\mathbb{S}^2$ 上曲线 $\gamma(t) = \dfrac{\sqrt{2} }{2}(\cos t, \sin t, 1)$，$P_0 = \gamma(0)$。

   <div class="tikz-fig"><img src="/assets/math/differential-geometry/2023-fall-final-with-answers-fig-01.svg" alt="图 1" /></div>

   $$
   \begin{aligned}
   \vec{r}_u &= (-\sin u\cos v,\; -\sin u\sin v,\; \cos u), \\
   \vec{r}_v &= (-\cos u\sin v,\; \cos u\cos v,\; 0).
   \end{aligned}
   $$

   取正交标架

   $$
   \begin{aligned}
   e_1 &= (-\sin u\cos v,\; -\sin u\sin v,\; \cos u), \\
   e_2 &= (-\sin v,\; \cos v,\; 0),
   \end{aligned}
   $$

   有 $\omega_1 = \,\mathrm{d} u$，$\omega_2 = \cos u\,\mathrm{d} v$，

   因

   $$
   \begin{cases}
   \,\mathrm{d}\omega_1 = \,\mathrm{d}(\,\mathrm{d} u) = 0, \\
   \,\mathrm{d}\omega_1 = \omega_{12} \wedge \omega_2,
   \end{cases}
   \qquad
   \begin{cases}
   \,\mathrm{d}\omega_2 = \,\mathrm{d}(\cos u\,\mathrm{d} v) = -\sin u\,\mathrm{d} u \wedge \,\mathrm{d} v, \\
   \,\mathrm{d}\omega_2 = \omega_{21} \wedge \omega_1 = \omega_1 \wedge \omega_{12} = \,\mathrm{d} u \wedge \omega_{12},
   \end{cases}
   $$

   故 $\omega_{12} = -\sin u\,\mathrm{d} v$。

   限制在曲线 $\gamma(t)$ 上有：

   $$
   e_1 = \frac{\sqrt{2} }{2}(-\cos t, -\sin t, 1),\qquad e_2 = (-\sin t, \cos t, 0),\qquad \omega_{12} = -\frac{\sqrt{2} }{2}\,\mathrm{d} t.
   $$

   设 $V(t) = f^1(t)e_1 + f^2(t)e_2$ 是沿 $\gamma(t)$ 的 $\mathbb{S}^2$ 上的向量场，沿 $\gamma(t)$ 平行移动，满足 $V(0) = v = \dfrac{\sqrt{2} }{2}(-1,0,1) = e_1$，即 $f^1(0) = 1$，$f^2(0) = 0$。

   故

   $$
   \begin{aligned}
   0 = \frac{D V(t)}{\,\mathrm{d} t}
   &= \frac{\,\mathrm{d} f^1(t)}{\,\mathrm{d} t}e_1 + f^1(t)\frac{D e_1}{\,\mathrm{d} t} + \frac{\,\mathrm{d} f^2(t)}{\,\mathrm{d} t}e_2 + f^2(t)\frac{D e_2}{\,\mathrm{d} t} \\
   &= \frac{\,\mathrm{d} f^1(t)}{\,\mathrm{d} t}e_1 + f^1(t)\frac{\omega_{12} }{\,\mathrm{d} t}e_2 + \frac{\,\mathrm{d} f^2(t)}{\,\mathrm{d} t}e_2 + f^2(t)\frac{\omega_{21} }{\,\mathrm{d} t}e_1 \\
   &= \left(\frac{\,\mathrm{d} f^1(t)}{\,\mathrm{d} t} + \frac{\sqrt{2} }{2}f^2(t)\right)e_1 + \left(\frac{\,\mathrm{d} f^2(t)}{\,\mathrm{d} t} - \frac{\sqrt{2} }{2}f^1(t)\right)e_2
   \end{aligned}
   $$

   $\Longleftrightarrow$ 常微分方程组

   $$
   \begin{cases}
   \dfrac{\,\mathrm{d} f^1(t)}{\,\mathrm{d} t} + \dfrac{\sqrt{2} }{2}f^2(t) = 0, \\[8pt]
   \dfrac{\,\mathrm{d} f^2(t)}{\,\mathrm{d} t} - \dfrac{\sqrt{2} }{2}f^1(t) = 0, \\[6pt]
   f^1(0) = 1,\quad f^2(0) = 0,
   \end{cases}
   \qquad \text{解得}\quad
   \begin{aligned}
   f^1(t) &= \cos\left(\frac{\sqrt{2} }{2}t\right), \\[4pt]
   f^2(t) &= \sin\left(\frac{\sqrt{2} }{2}t\right).
   \end{aligned}
   $$

   故 $V(t) = \cos\left(\dfrac{\sqrt{2} }{2}t\right)e_1 + \sin\left(\dfrac{\sqrt{2} }{2}t\right)e_2$，则

   $$
   \begin{aligned}
   v' = V(2\pi)
   &= \cos(\sqrt{2}\pi)\frac{\sqrt{2} }{2}(-1,0,1) + \sin(\sqrt{2}\pi)(0,1,0) \\
   &= \left(-\frac{\sqrt{2} }{2}\cos(\sqrt{2}\pi),\; \sin(\sqrt{2}\pi),\; \frac{\sqrt{2} }{2}\cos(\sqrt{2}\pi)\right).
   \end{aligned}
   $$

   **另法：**设 $\beta(t)$ 是和 $e_1$ 的夹角，则可设 $V(t) = \cos\beta(t)\, e_1 + \sin\beta(t)\, e_2$（$V(0) = v = e_1$）。

   由 $V(t)$ 沿 $\gamma(t)$ 平行移动有：

   $$
   \begin{aligned}
   0 = \frac{D V(t)}{\,\mathrm{d} t}
   &= -\sin\beta(t)\frac{\,\mathrm{d}\beta}{\,\mathrm{d} t}e_1 + \cos\beta(t)\frac{\omega_{12} }{\,\mathrm{d} t}e_2 \\
   &\quad + \cos\beta(t)\frac{\,\mathrm{d}\beta}{\,\mathrm{d} t}e_2 + \sin\beta(t)\frac{\omega_{21} }{\,\mathrm{d} t}e_1 \\
   &= -\sin\beta(t)\left(\frac{\,\mathrm{d}\beta}{\,\mathrm{d} t} + \frac{\omega_{12} }{\,\mathrm{d} t}\right)e_1 + \cos\beta(t)\left(\frac{\,\mathrm{d}\beta}{\,\mathrm{d} t} + \frac{\omega_{12} }{\,\mathrm{d} t}\right)e_2,
   \end{aligned}
   $$

   则

   $$
   \frac{\,\mathrm{d}\beta}{\,\mathrm{d} t} + \frac{\omega_{12} }{\,\mathrm{d} t} = \left\langle \frac{D V(t)}{\,\mathrm{d} t},\; -\sin\beta(t)\, e_1 + \cos\beta(t)\, e_2\right\rangle = 0,
   $$

   故

   $$
   \,\mathrm{d}\beta = -\omega_{12} = \frac{\sqrt{2} }{2}\,\mathrm{d} t \implies \beta(2\pi) = \int_0^{2\pi} \frac{\sqrt{2} }{2}\,\mathrm{d} t + \underbrace{\beta(0)}_{=\,0} = \sqrt{2}\pi.
   $$

   故

   $$
   \begin{aligned}
   v' &= \cos(\sqrt{2}\pi)e_1(2\pi) + \sin(\sqrt{2}\pi)e_2(2\pi) \\
      &= \left(-\frac{\sqrt{2} }{2}\cos(\sqrt{2}\pi),\; \sin(\sqrt{2}\pi),\; \frac{\sqrt{2} }{2}\cos(\sqrt{2}\pi)\right).
   \end{aligned}
   $$

7. 【10分】求曲面 $\bm{r}(u,v)=(u\cos v,\,u\sin v,\,v)$ 上的测地线。

   **【解答】** 

   $$
   \begin{aligned}
   \vec{r}_u &= (\cos v, \sin v, 0), & E &= \vec{r}_u \cdot \vec{r}_u = 1,\qquad F = \vec{r}_u \cdot \vec{r}_v = 0, \\
   \vec{r}_v &= (-u\sin v, u\cos v, 1), & G &= \vec{r}_v \cdot \vec{r}_v = u^2 + 1.
   \end{aligned}
   $$

   设 $\vec{\gamma}(s) = \vec{r}(u(s), v(s))$ 是 $\vec{r}(u,v)$ 中的测地线，$s$ 是弧长参数，$\theta$ 是切向量 $\dfrac{\,\mathrm{d}\vec{\gamma}(s)}{\,\mathrm{d} s}$ 和 $e_1 = \vec{r}_u$ 的夹角，则由 Liouville 公式：

   $$
   \begin{aligned}
   &\frac{\,\mathrm{d}\theta}{\,\mathrm{d} s} = \frac{1}{2}\frac{1}{\sqrt{G} }\frac{\partial\ln E}{\partial v}\cos\theta - \frac{1}{2\sqrt{E} }\frac{\partial\ln G}{\partial u}\sin\theta = -\frac{1}{2}\frac{2u}{u^2+1}\sin\theta = -\frac{u}{u^2+1}\sin\theta, \quad \cnum{1} \\[4pt]
   &\begin{cases}
   \dfrac{\,\mathrm{d} u}{\,\mathrm{d} s} = \dfrac{1}{\sqrt{E} }\cos\theta = \cos\theta, & \cnum{2} \\[8pt]
   \dfrac{\,\mathrm{d} v}{\,\mathrm{d} s} = \dfrac{1}{\sqrt{G} }\sin\theta = \dfrac{1}{\sqrt{u^2+1} }\sin\theta. & \cnum{3}
   \end{cases}
   \end{aligned}
   $$

   $$
   \begin{aligned}
   \frac{\cnum{1} }{\cnum{2} }
   &\implies \frac{\,\mathrm{d}\theta}{\,\mathrm{d} u} = -\frac{u}{u^2+1}\frac{\sin\theta}{\cos\theta}
    \implies \frac{\cos\theta}{\sin\theta}\,\mathrm{d}\theta = -\frac{u}{u^2+1}\,\mathrm{d} u \\
   &\implies \int \frac{\,\mathrm{d}(\sin\theta)}{\sin\theta} = -\frac{1}{2}\int \frac{\,\mathrm{d}(u^2+1)}{u^2+1}
    \implies \ln|\sin\theta| + \frac{1}{2}\ln(u^2+1) = \tilde{C},
   \end{aligned}
   $$

   从而：$\sin\theta \cdot \sqrt{u^2+1} = C$（常数）。

   则

   $$
   \cos\theta = \sqrt{1 - \sin^2\theta} = \sqrt{1 - \left(\frac{C}{\sqrt{u^2+1} }\right)^2} = \frac{\sqrt{u^2+1-C^2} }{\sqrt{u^2+1} }.
   $$

   故

   $$
   \frac{\cnum{2} }{\cnum{3} } \implies \frac{\,\mathrm{d} u}{\,\mathrm{d} v} = \sqrt{u^2+1}\frac{\cos\theta}{\sin\theta} = \frac{\sqrt{u^2+1}\sqrt{u^2+1-C^2} }{C},
   $$

   即

   $$
   \frac{\,\mathrm{d} u}{\sqrt{u^2+1}\cdot\sqrt{u^2+1-C^2} } = \frac{1}{C}\,\mathrm{d} v,
   $$

   故

   $$
   v = C\int \frac{\,\mathrm{d} u}{\sqrt{u^2+1}\cdot\sqrt{u^2+1-C^2} } + \tilde{\tilde{C} }.
   $$

8. 【10分】已知 $\gamma(s)$ 是 $R^3$ 中以弧长为参数的光滑闭曲线，曲率 $k(s)>0$。若其主法向量在单位球面上轨迹是简单闭曲线，并把球面分成两部分。求：这两部分的面积比。

   **【解答】** 设 $\{\gamma(s); \vec{t}(s), \vec{n}(s), \vec{b}(s)\}$ 是 $\gamma(s)$ 的 Frenet 标架，设 $\rho$ 是主法向量 $\vec{n}(s)$ 的弧长参数，因 $\dfrac{\,\mathrm{d} }{\,\mathrm{d} s}\vec{n}(s) = -k(s)\vec{t}(s) + \tau(s)\vec{b}(s)$，则 $|\dot{\vec{n} }(s)|^2 = k^2(s) + \tau^2(s)$，于是 $\dfrac{\,\mathrm{d}\rho}{\,\mathrm{d} s} = \sqrt{k^2 + \tau^2}$。

   考虑 $\vec{n}(s)$ 在 $\mathbb{S}^2$ 上围成的区域 $D$，注意到 $\mathbb{S}^2$ 的 Gauss 曲率 $K=1$，记 $k_g$ 是 $\vec{n}(s)$ 在 $\mathbb{S}^2$ 上曲线的测地曲率，则由 Gauss--Bonnet 公式：

   $$
   \iint_D 1\,\mathrm{d} A + \int_{\partial D} k_g \,\mathrm{d}\rho = 2\pi.
   $$

   下面计算 $\vec{n}(s)$ 的测地曲率

   $$
   \begin{aligned}
   k_g &= \left\langle -\frac{\,\mathrm{d}^2\vec{n} }{\,\mathrm{d}\rho^2},\; \underbrace{\vec{n}(\rho)}_{\mathclap{\substack{\uparrow \\[1pt] \text{球面}\;\mathbb{S}^2\;\text{在}\;\mathbb{R}^3\;\text{中单位法向量} } } } \wedge \frac{\,\mathrm{d}\vec{n} }{\,\mathrm{d}\rho}\right\rangle \\
       &= \left(\vec{n}(\rho),\; \frac{\,\mathrm{d}\vec{n} }{\,\mathrm{d}\rho},\; \frac{\,\mathrm{d}^2\vec{n} }{\,\mathrm{d}\rho^2}\right).
   \end{aligned}
   $$

   注意到：

   $$
   \frac{\,\mathrm{d}\vec{n} }{\,\mathrm{d}\rho} = \frac{\,\mathrm{d}\vec{n} }{\,\mathrm{d} s}\frac{\,\mathrm{d} s}{\,\mathrm{d}\rho},\qquad
   \frac{\,\mathrm{d}^2\vec{n} }{\,\mathrm{d}\rho^2} = \frac{\,\mathrm{d}^2\vec{n} }{\,\mathrm{d} s^2}\left(\frac{\,\mathrm{d} s}{\,\mathrm{d}\rho}\right)^2 + \frac{\,\mathrm{d}\vec{n} }{\,\mathrm{d} s}\frac{\,\mathrm{d}^2 s}{\,\mathrm{d}\rho^2},
   $$

   则

   $$
   k_g = \left(\vec{n}(\rho),\; \frac{\,\mathrm{d}\vec{n} }{\,\mathrm{d} s},\; \frac{\,\mathrm{d}^2\vec{n} }{\,\mathrm{d} s^2}\right)\left(\frac{\,\mathrm{d} s}{\,\mathrm{d}\rho}\right)^3.
   $$

   由 Frenet 公式 $\dfrac{\,\mathrm{d}\vec{n} }{\,\mathrm{d} s} = -k\vec{t} + \tau\vec{b} \implies \dfrac{\,\mathrm{d}^2\vec{n} }{\,\mathrm{d} s^2} = -\dot{k}\vec{t} - k\tau\vec{n} + \dot{\tau}\vec{b} - \tau^2\vec{n} = -\dot{k} - (k\tau + \tau^2)\vec{n} + \dot{\tau}\vec{b}$，

   故

   $$
   \left(\vec{n},\; \frac{\,\mathrm{d}\vec{n} }{\,\mathrm{d} s},\; \frac{\,\mathrm{d}^2\vec{n} }{\,\mathrm{d} s^2}\right)
   = \begin{vmatrix}
   0 & 1 & 0 \\
   -k & 0 & \tau \\
   -\dot{k} & -(k\tau+\tau^2) & \dot{\tau}
   \end{vmatrix}
   = k\dot{\tau} - \tau\dot{k}.
   $$

   进而：

   $$
   k_g = (k\dot{\tau} - \tau\dot{k})\frac{1}{k^2+\tau^2}\left(\frac{\,\mathrm{d} s}{\,\mathrm{d}\rho}\right) = \frac{\,\mathrm{d} }{\,\mathrm{d} s}\left(\arctan\left(\frac{\tau}{k}\right)\right)\frac{\,\mathrm{d} s}{\,\mathrm{d}\rho}
   $$

   $$
   \implies \int_{\partial D} k_g \,\mathrm{d}\rho = \int_{\partial D} \,\mathrm{d}\left(\arctan\left(\frac{\tau}{k}\right)\right)
   \underset{\mathclap{\substack{\uparrow \\[1pt] \text{Stokes 公式}\;\partial(\partial D)=\varnothing} } }{=} 0.
   $$

   故 $\operatorname{Area}(D) = 2\pi = \dfrac{1}{2}\operatorname{Area}(\mathbb{S}^2)$（$\operatorname{Area}(\mathbb{S}^2) = 4\pi$）。

   故球面二部分面积比为 $1:1$。

**参考公式：**

(1) 正交参数系 Gauss 方程

$$
-\frac{1}{\sqrt{EG} }\left\{\left(\frac{(\sqrt{E})_v}{\sqrt{G} }\right)_v+\left(\frac{(\sqrt{G})_u}{\sqrt{E} }\right)_u\right\}=\frac{LN-M^2}{EG}.
$$

(2) 正交参数系 Codazzi 方程

$$
\begin{cases}
\left(\dfrac{L}{\sqrt{E} }\right)_v-\left(\dfrac{M}{\sqrt{E} }\right)_u-N\dfrac{(\sqrt{E})_v}{G}-M\dfrac{(\sqrt{G})_u}{\sqrt{EG} }=0,\\[2.2ex]
\left(\dfrac{N}{\sqrt{G} }\right)_u-\left(\dfrac{M}{\sqrt{G} }\right)_v-L\dfrac{(\sqrt{G})_u}{E}-M\dfrac{(\sqrt{E})_v}{\sqrt{EG} }=0.
\end{cases}
$$
