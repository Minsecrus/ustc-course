---
title: "2024 年秋季学期微分几何（H）期末试卷（回忆版）及参考解答"
---

# 2024 年秋季学期微分几何（H）期末试卷（回忆版）及参考解答

<div class="exam-links">

阅读：[试题](/math/differential-geometry/2024-fall-final-h) / [答案](/math/differential-geometry/2024-fall-final-h-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/pdf/2024-fall-final-h-with-answers.pdf) · [⬇️ 下载 PDF（117 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/differential-geometry/pdf/2024-fall-final-h-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/latex/2024-fall-final-h/2024-fall-final-h.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/raw/2024-fall-final-h.pdf)

</div>

说明：这个没有原卷拍照，只有回忆版。大部分题目背景是作业题/往年试题，经整理者从答案和记忆中恢复而来，可能有所偏差。由于时间久远，分数分布已经忘却。

1. **[24分]**
   按下列要求作答。

   1. 设曲线 $\vec{r}(t)$ 的曲率为 $\kappa(t)$，挠率为 $\tau(t)$。问：曲线 $\vec{r}(-t)$ 的曲率和挠率为多少？
   2. 判断对错。

      - (a) 是否存在球 $\mathbb{S}^2$ 与平面的（局部）等距变换？
      - (b) $\mathbb{S}^2$ 上一向量沿大圆方向平行移动一周后与原向量重合。
      - (c) （忘记了。）

   3. 从下面四个定理中选取一个叙述。

      - (a) Liebmann 定理；
      - (b) Hadamard 定理；
      - (c) Cohn-Vossen 定理；
      - (d) Hilbert 定理。

   **【解答】**

   - (a) 曲率 $\bar{\kappa}(t) = \kappa(-t)$，挠率 $\bar{\tau}(t) = \tau(-t)$。
   - (b)

     - (i) 错。若存在，则高斯曲率为 $0$。而由定义，高斯曲率为 $1$。
     - (ii) 对。$\mathbb{S}^2$ 上沿大圆弧的平行移动与沿该大圆弧与球面相切的圆柱面上的平行移动相同。
     - (iii) 错。若存在，则有整体定义的正交活动标架，由 Gauss-Bonnet 公式，

       $$
       \int_{\mathbb{S}^2} K \,\mathrm{d} V = \int_{\mathbb{S}^2} K \omega^1 \wedge \omega^2 = -\int_{\mathbb{S}^2} \mathrm{d}\omega_1^2 = 0,
       $$

       与 $K \equiv +1$ 矛盾。

   - (c)

     - **Liebmann 定理**：设 $M$ 为 $\mathbb{E}^3$ 中一个紧致、连通、具有常高斯曲率的曲面，则 $M$ 是一个球面。
     - **Hadamard 定理**：设 $M$ 为 $\mathbb{E}^3$ 中的紧致、连通曲面。若 $M$ 的高斯曲率处处为正，则 $M$ 是凸曲面。
     - **Cohn-Vossen 定理**：$\mathbb{E}^3$ 中两个等距的卵形面是合同的。
     - **Hilbert 定理**：$\mathbb{E}^3$ 中不存在常负高斯曲率的完备曲面。

2. **[16分]**
   设 $M$ 为 $\mathbb{E}^3$ 中正则曲面，$\alpha(s) = r(u(s), v(s))$ 为 $M$ 上一条正则曲线，$s$ 为弧长参数。记 $\mathbf{t}(s) = \alpha'(s)$ 为曲线的切向量，$\mathbf{h}(s) \in T_{\alpha(s)}M$ 为曲面在 $\alpha(s)$ 点处与 $\mathbf{t}(s)$ 正交的单位切向量，且 $\{\mathbf{t}(s), \mathbf{h}(s)\}$ 与曲面的定向相同，即 $\mathbf{t}(s) \wedge \mathbf{h}(s) = \mathbf{n}(s)$，其中 $\mathbf{n}(s)$ 为曲面 $M$ 在 $\alpha(s)$ 处的单位法向量。定义曲线 $\alpha(s) \subset M$ 在 $\alpha(s)$ 处的测地挠率为

   $$
   \tau_g(s) = \left\langle \frac{\mathrm{d}\mathbf{n} }{\mathrm{d}s}, \mathbf{h}(s) \right\rangle.
   $$

   1. 证明：曲线 $\alpha(s)$ 为曲面 $M$ 上的曲率线，当且仅当其测地挠率 $\tau_g$ 恒为零。
   2. 证明：直纹面 $\widetilde{r}(s, t) = \alpha(s) + t\vec{n}(s)$ 可展当且仅当 $\alpha(s)$ 为曲率线。

   **注：**本题实为第九次作业题。

   **【解答】**

   - (a) 记 $W$ 为 Weingarten 变换，则有

     $$
     W(\alpha'(s)) = W(u'(s) r_u + v'(s) r_v) = -u'(s) n_u - v'(s) n_v = -\frac{\mathrm{d}n}{\mathrm{d}s}.
     $$

     若 $\alpha(s)$ 为曲率线，则 $\alpha'(s)$ 为主方向，即 $\exists\,\lambda \in \mathbb{R}$ 使得 $W(\alpha'(s)) = \lambda \alpha'(s)$，即 $-\frac{\mathrm{d}n}{\mathrm{d}s} = \lambda \alpha'(s)$。从而

     $$
     \left\langle \frac{\mathrm{d}n}{\mathrm{d}s}, h(s) \right\rangle = \langle -\lambda \alpha'(s), h(s) \rangle = 0.
     $$

     若 $\left\langle \frac{\mathrm{d}n}{\mathrm{d}s}, h(s) \right\rangle = 0$，又由 $\left\langle \frac{\mathrm{d}n}{\mathrm{d}s}, h(s) \right\rangle = 0$（原文如此，应为 $n(s)$）知 $\frac{\mathrm{d}n}{\mathrm{d}s} = \lambda \alpha'(s)$ 对某个 $\lambda$ 成立。故 $\alpha'(s)$ 为主方向，从而 $\alpha(s)$ 是曲率线。

   - (b) 回忆 $\bar{r}(s, t) = \alpha(s) + t n(s)$ 的高斯曲率恒为 $0$ 当且仅当

     $$
     (\alpha'(s), n(s), n'(s)) = 0. \tag{$*$}
     $$

     若 $\alpha(s)$ 为曲率线，由 (a)，$n'(s) \parallel \alpha'(s)$，故 $(*)$ 成立，高斯曲率为 $0$。

     若 $(*)$ 成立，注意到

     - $\langle n(s), \alpha'(s) \rangle = 0$，
     - $\langle n(s), n'(s) \rangle = 0$，

     则有 $n(s) \parallel \alpha'(s) \wedge n'(s)$。不妨设 $\lambda n(s) = \alpha'(s) \wedge n'(s)$。故由 $(*)$ 可得

     $$
     0 = -(\alpha'(s), n'(s), n(s)) = -\langle \alpha'(s) \wedge n'(s), n(s) \rangle = -\lambda.
     $$

     故 $\lambda = 0$，即 $\alpha'(s) \wedge n'(s) = 0 \implies \alpha'(s) \parallel n'(s)$。由 (a) 知，$\alpha(s)$ 为曲率线。

3. **[20分]**
   设 $D \subseteq \mathbb{R}^2$ 为一欧氏区域，$\phi \colon D \to \left(0, \frac{\pi}{2}\right)$ 为一光滑函数。定义：

   $$
   \begin{aligned}
   I &= \cos^2 \phi \,\mathrm{d}u \otimes \mathrm{d}u + \sin^2 \phi \,\mathrm{d}v \otimes \mathrm{d}v, \\
       II &= \sin \phi \cos \phi (\mathrm{d}u \otimes \mathrm{d}u - \mathrm{d}v \otimes \mathrm{d}v),
   \end{aligned}
   $$

   1. 设存在正则曲面片 $r \colon D \to \mathbb{R}^3$ 以 $I, II$ 为其第一、第二基本形式。求其在正交活动标架

      $$
      \vec{e}_1 = \frac{\vec{r}_u}{\cos \phi}, \qquad \vec{e}_2 = \frac{\vec{r}_v}{\sin \phi}
      $$

      下的五个微分 $1$-形式：

      $$
      \omega^1, \omega^2, \omega_1^3, \omega_1^2, \omega_2^3.
      $$

   2. 给出存在正则曲面片 $r \colon D \to \mathbb{R}^3$ 以以上 $I, II$ 为其第一、第二基本形式的充要条件。
   3. 若存在这样的曲面片，求其高斯曲率。

   **注：**本题实为 23 年期末最后一题。

   **【解答】**

   - (a) 计算外微分：

     $$
     \begin{aligned}
     \mathrm{d}\omega^1 &= \mathrm{d}(\cos\phi \,\mathrm{d}u) = -\sin\phi \cdot \phi_v \,\mathrm{d}v \wedge \mathrm{d}u \\
             &= \sin\phi \cdot \phi_v \,\mathrm{d}u \wedge \mathrm{d}v \\
             &= \frac{\sin\phi \cdot \phi_v}{\sin\phi \cos\phi}\,\omega^1 \wedge \omega^2 = \frac{\phi_v}{\cos\phi}\,\omega^1 \wedge \omega^2, \\
             \mathrm{d}\omega^2 &= \mathrm{d}(\sin\phi \,\mathrm{d}v) = \cos\phi \cdot \phi_u \,\mathrm{d}u \wedge \mathrm{d}v \\
             &= \frac{\cos\phi \cdot \phi_u}{\sin\phi \cos\phi}\,\omega^1 \wedge \omega^2 = \frac{\phi_u}{\sin\phi}\,\omega^1 \wedge \omega^2.
     \end{aligned}
     $$

     故而

     $$
     \omega_1^2 = \frac{\phi_v}{\cos\phi}\,\omega^1 + \frac{\phi_u}{\sin\phi}\,\omega^2 = \phi_v \,\mathrm{d}u + \phi_u \,\mathrm{d}v.
     $$

   - (b) 为验证存在性，由曲面论基本定理，需验证 Codazzi 方程和 Gauss 方程。
     回忆：

     $$
     \begin{aligned}
     \text{Gauss 方程：}\quad &\mathrm{d}\omega_1^2 = \omega_1^3 \wedge \omega_3^2, &&\qquad \cnum{1} \\[4pt]
             \text{Codazzi 方程：}\quad &\begin{cases}
                 \mathrm{d}\omega_1^3 = \omega_1^2 \wedge \omega_2^3, \\[2pt]
                 \mathrm{d}\omega_2^3 = \omega_2^1 \wedge \omega_1^3.
             \end{cases} &&\qquad
             \begin{matrix} \cnum{2} \\[4pt] \cnum{3} \end{matrix}
     \end{aligned}
     $$

     对 2，有

     $$
     \mathrm{d}\omega_1^3 = \mathrm{d}(\sin\phi \,\mathrm{d}u) = \cos\phi \cdot \phi_v \,\mathrm{d}v \wedge \mathrm{d}u = -\cos\phi \cdot \phi_v \,\mathrm{d}u \wedge \mathrm{d}v,
     $$

     而

     $$
     \omega_1^2 \wedge \omega_2^3 = (\phi_v \,\mathrm{d}u + \phi_u \,\mathrm{d}v) \wedge (-\cos\phi \,\mathrm{d}v) = -\cos\phi \cdot \phi_v \,\mathrm{d}u \wedge \mathrm{d}v,
     $$

     即 $\mathrm{d}\omega_1^3 = \omega_1^2 \wedge \omega_2^3$。

     同样地，对 3 有

     $$
     \mathrm{d}\omega_2^3 = \mathrm{d}(-\cos\phi \,\mathrm{d}v) = \sin\phi \cdot \phi_u \,\mathrm{d}u \wedge \mathrm{d}v,
     $$

     而

     $$
     \omega_2^1 \wedge \omega_1^3 = (-\phi_v \,\mathrm{d}u - \phi_u \,\mathrm{d}v) \wedge \sin\phi \,\mathrm{d}u = -\sin\phi \cdot \phi_u \,\mathrm{d}v \wedge \mathrm{d}u = \sin\phi \cdot \phi_u \,\mathrm{d}u \wedge \mathrm{d}v,
     $$

     即 $\mathrm{d}\omega_2^3 = \omega_2^1 \wedge \omega_1^3$。即 Codazzi 方程总是满足的。

     而对 1，有

     $$
     \begin{aligned}
     \mathrm{d}\omega_1^2 &= \mathrm{d}(\phi_v \,\mathrm{d}u + \phi_u \,\mathrm{d}v) = \phi_{vv} \,\mathrm{d}v \wedge \mathrm{d}u + \phi_{uu} \,\mathrm{d}u \wedge \mathrm{d}v \\
             &= (\phi_{uu} - \phi_{vv}) \,\mathrm{d}u \wedge \mathrm{d}v,
     \end{aligned}
     $$

     而

     $$
     \omega_1^3 \wedge \omega_3^2 = \sin\phi \,\mathrm{d}u \wedge \cos\phi \,\mathrm{d}v = \sin\phi \cos\phi \,\mathrm{d}u \wedge \mathrm{d}v.
     $$

     故 Gauss 方程满足当且仅当 $\phi_{uu} - \phi_{vv} = \sin\phi \cos\phi$。

     又注意到 $I = \omega^1 \otimes \omega^1 + \omega^2 \otimes \omega^2 = \cos^2\phi \,\mathrm{d}u \otimes \mathrm{d}u + \sin^2\phi \,\mathrm{d}v \otimes \mathrm{d}v$，$\begin{pmatrix} \cos^2\phi & 0 \\ 0 & \sin^2\phi \end{pmatrix}$ 处处正定。由曲面论基本定理知，存在性的充要条件是

     $$
     \phi_{uu} - \phi_{vv} = \sin\phi \cos\phi.
     $$

   - (c) 若存在，则 $\phi_{uu} - \phi_{vv} = \sin\phi \cos\phi$ 成立。知

     $$
     K = \frac{-\mathrm{d}\omega_1^2}{\omega^1 \wedge \omega^2} = \frac{-(\phi_{uu} - \phi_{vv})\,\mathrm{d}u \wedge \mathrm{d}v}{\sin\phi \cos\phi \,\mathrm{d}u \wedge \mathrm{d}v} = -1.
     $$

4. **[15分]**
   设 $r = r(\rho, \theta)$ 为正则曲面 $M$ 在 $p \in M$ 点附近的测地极坐标系，其中 $\rho < \varepsilon_0$，$\varepsilon_0$ 充分小。对 $t \in (0, \varepsilon_0)$，记 $S_t(p)$ 为以 $p$ 点为心、半径为 $t$ 的测地圆；其包围的区域 $B_t(p)$ 称为半径为 $t$ 的测地圆盘。设 $A_t$ 为 $B_t(p)$ 的面积。

   1. 计算 $\sqrt{G}$ 到 $o(\rho^3)$ 的 Taylor 展开。
   2. 证明：当 $t$ 很小时成立

      $$
      A_t = \pi t^2 - \frac{\pi}{12} t^4 K(p) + o(t^4).
      $$

   **注：**本题实为第九次作业题。

   **【解答】**

   - (a) 由 $\sqrt{G}(\rho, \theta)$ 的泰勒展开式

     $$
     \begin{aligned}
     \sqrt{G}(\rho, \theta) &= \lim_{\rho \to 0} (\sqrt{G})(\rho, \theta) + \lim_{\rho \to 0} (\sqrt{G})_\rho(\rho, \theta) \cdot \rho \\
             &\quad + \lim_{\rho \to 0} (\sqrt{G})_{\rho\rho}(\rho, \theta) \cdot \frac{\rho^2}{2} + \lim_{\rho \to 0} (\sqrt{G})_{\rho\rho\rho}(\rho, \theta) \cdot \frac{\rho^3}{3!} + o(\rho^4).
     \end{aligned}
     $$

     由 $\lim_{\rho \to 0} (\sqrt{G})(\rho, \theta) = 0$，$\lim_{\rho \to 0} (\sqrt{G})_\rho(\rho, \theta) = 1$。由于 $(\sqrt{G})_{\rho\rho} + K\sqrt{G} = 0$ 知

     $$
     \lim_{\rho \to 0} (\sqrt{G})_{\rho\rho}(\rho, \theta) = -\lim_{\rho \to 0} K(\rho, \theta)\sqrt{G}(\rho, \theta) = 0
     $$

     $$
     \begin{aligned}
     \implies \lim_{\rho \to 0} (\sqrt{G})_{\rho\rho\rho}(\rho, \theta) &= \lim_{\rho \to 0} (-K\sqrt{G})_\rho \\
             &= \lim_{\rho \to 0} \bigl(-K_\rho \sqrt{G}(\rho, \theta) - K (\sqrt{G})_\rho(\rho, \theta)\bigr) \\
             &= -K(p).
     \end{aligned}
     $$

     从而有

     $$
     \sqrt{G}(\rho, \theta) = \rho - \frac{\rho^3}{3!} K(p) + o(\rho^3).
     $$

   - (b) 计算

     $$
     \begin{aligned}
     A_t &= \int_0^{2\pi} \int_0^t \sqrt{G}(\rho, \theta) \,\mathrm{d}\rho \,\mathrm{d}\theta \\
             &= \int_0^{2\pi} \int_0^t \left(\rho - \frac{\rho^3}{3!} K(p) + o(\rho^3)\right) \,\mathrm{d}\rho \,\mathrm{d}\theta \\
             &= 2\pi \left(\int_0^t \rho \,\mathrm{d}\rho - \frac{K(p)}{6} \int_0^t \rho^3 \,\mathrm{d}\rho + \int_0^t o(\rho^3) \,\mathrm{d}\rho\right) \\
             &= 2\pi \left(\frac{t^2}{2} - \frac{K(p)}{6} \cdot \frac{t^4}{4} + \int_0^t o(\rho^3) \,\mathrm{d}\rho\right) \\
             &= \pi t^2 - \frac{\pi}{12} K(p) t^4 + \int_0^t o(\rho^3) \,\mathrm{d}\rho.
     \end{aligned}
     $$

     由此

     $$
     \frac{\pi}{12} K(p) = \frac{\pi t^2 - A_t}{t^4} + \frac{\int_0^t o(\rho^3) \,\mathrm{d}\rho}{t^4} \implies K(p) = \frac{12}{\pi} \lim_{t \to 0} \frac{\pi t^2 - A_t}{t^4}.
     $$

5. **[25分]**
   考虑旋转曲面

   $$
   r(u, v) = (f(u)\cos v, f(u)\sin v, u), \quad f > 0, \quad u \in \mathbb{R},\; v \in (0, 2\pi).
   $$

   1. 纬圆 $u = u_0$ 为测地线当且仅当 $f'(u_0) = 0$。
   2. 考虑悬链线，此时 $f(u) = \cosh u$。计算主曲率、高斯曲率和渐进方向。
   3. 证明：悬链线上存在唯一闭测地线。

   **注：**本题背景类似第九题。

   **【解答】**

   - (a) 纬圆 $u = u_0$ 为曲线

     $$
     c(v) = (f(u_0)\cos v, f(u_0)\sin v, u_0).
     $$

     因为 $c'(v) = (-f(u_0)\sin v, f(u_0)\cos v, 0)$，知 $\langle c'(v), c'(v) \rangle = f(u_0)^2 \implies |c'(v)| = f(u_0)$。取弧长参数 $s = \int_0^v f(u_0) \,\mathrm{d} v = f(u_0) v$，可弧长参数化为

     $$
     c(s) = \left(f(u_0)\cos\frac{s}{f(u_0)},\; f(u_0)\sin\frac{s}{f(u_0)},\; u_0\right).
     $$

     其测地曲率为

     $$
     k_g(s) = \left\langle \frac{\mathrm{d}^2 c}{\mathrm{d}s^2},\; n(s) \wedge c'(s) \right\rangle,
     $$

     其中

     $$
     \begin{aligned}
     \frac{\mathrm{d}c}{\mathrm{d}s} &= \left(-\sin\frac{s}{f(u_0)},\; \cos\frac{s}{f(u_0)},\; 0\right), \\
             \frac{\mathrm{d}^2 c}{\mathrm{d}s^2} &= \left(-\frac{1}{f(u_0)}\cos\frac{s}{f(u_0)},\; -\frac{1}{f(u_0)}\sin\frac{s}{f(u_0)},\; 0\right).
     \end{aligned}
     $$

     另一方面，

     $$
     \begin{aligned}
     n(u, v) &= \frac{r_u \wedge r_v}{|r_u \wedge r_v|} = \frac{(f'(u)\cos v, f'(u)\sin v, 1) \wedge (-f\sin v, f\cos v, 0)}{|r_u \wedge r_v|} \\
             &= \frac{(-f\cos v, -f\sin v, f f')}{\sqrt{f^2 + f^2 (f')^2} } = \frac{(-\cos v, -\sin v, f'(u))}{\sqrt{1 + (f')^2} }.
     \end{aligned}
     $$

     从而

     $$
     n(s) = \frac{\left(-\cos\dfrac{s}{f(u_0)},\; -\sin\dfrac{s}{f(u_0)},\; f'(u_0)\right)}{\sqrt{1 + (f'(u_0))^2} },
     $$

     $$
     \begin{aligned}
     n(s) \wedge c'(s) &= \frac{1}{\sqrt{1 + f'(u_0)^2} }
             \begin{vmatrix}
                 i & j & k \\
                 -\cos\dfrac{s}{f(u_0)} & -\sin\dfrac{s}{f(u_0)} & f'(u_0) \\[8pt]
                 -\sin\dfrac{s}{f(u_0)} & \cos\dfrac{s}{f(u_0)} & 0
             \end{vmatrix} \\
             &= \frac{1}{\sqrt{1 + f'(u_0)^2} } \left(-f'(u_0)\cos\frac{s}{f(u_0)},\; -f'(u_0)\sin\frac{s}{f(u_0)},\; -1\right).
     \end{aligned}
     $$

     这意味着

     $$
     k_g(s) = \frac{1}{\sqrt{1 + f'(u_0)^2} } \cdot \left(\frac{f'(u_0)}{f(u_0)}\right).
     $$

     故而纬圆 $u = u_0$ 为测地线 $\iff k_g(s) = 0 \iff f'(u_0) = 0$。

   - (b) 我们首先计算 $E, F, G, L, M, N$ 如下：

     $$
     \begin{aligned}
     r_u &= (f'(u)\cos v,\; f'(u)\sin v,\; 1), \\
             r_{uu} &= (f''(u)\cos v,\; f''(u)\sin v,\; 0), \\
             r_{uv} &= (-f'(u)\sin v,\; f'(u)\cos v,\; 0), \\
             r_v &= (-f(u)\sin v,\; f(u)\cos v,\; 0), \\
             r_{vv} &= (-f(u)\cos v,\; -f(u)\sin v,\; 0).
     \end{aligned}
     $$

     回忆上面 $n = \dfrac{1}{\sqrt{1 + f'(u)^2} }(-\cos v, -\sin v, f'(u))$。注意 $f(u) = \cosh u$，$f'(u) = \sinh u$，$1 + f'(u)^2 = \cosh^2(u)$。从而

     $$
     \begin{aligned}
     E &= \langle r_u, r_u \rangle = 1 + f'(u)^2 = \cosh^2 u, \\
             F &= \langle r_u, r_v \rangle = 0, \\
             G &= \langle r_v, r_v \rangle = f(u)^2 = \cosh^2(u), \\
             L &= \langle r_{uu}, n \rangle = \frac{1}{\sqrt{\cosh^2 u} }(-f''(u)) = -1, \\
             M &= \langle r_{uv}, n \rangle = 0, \\
             N &= \langle r_{vv}, n \rangle = \frac{1}{\cosh u}(f(u)) = 1.
     \end{aligned}
     $$

     Weingarten 变换在 $\{r_u, r_v\}$ 下的矩阵表示为

     $$
     \begin{pmatrix} L & M \\ M & N \end{pmatrix}
             \begin{pmatrix} E & F \\ F & G \end{pmatrix}^{-1}
             =
             \begin{pmatrix} -1 & 0 \\ 0 & 1 \end{pmatrix}
             \begin{pmatrix} \dfrac{1}{\cosh^2 u} & 0 \\[8pt] 0 & \dfrac{1}{\cosh^2 u} \end{pmatrix}
             =
             \begin{pmatrix} -\dfrac{1}{\cosh^2 u} & 0 \\[8pt] 0 & \dfrac{1}{\cosh^2 u} \end{pmatrix}.
     $$

     因此，主曲率为 $k_1 = -\dfrac{1}{\cosh^2 u}$，$k_2 = \dfrac{1}{\cosh^2 u}$，高斯曲率 $K = k_1 k_2 = -\dfrac{1}{\cosh^4 u}$，
     渐近方向为 $\pm\left(\dfrac{r_u}{|r_u|} \pm \dfrac{r_v}{|r_v|}\right)$。

   - (c) 注意到 $f'(u) = \sinh u = 0 \iff u = 0$。由 (a) 知纬圆中只有 $u = 0$ 为测地线，这证明了存在性。

     下证唯一性。设有另一条闭测地线 $\widetilde{c}$。

     - (i) 若 $u = 0$ 与 $\widetilde{c}$ 不相交，则对 $u = 0$ 和 $\widetilde{c}$ 所围区域应用 Gauss-Bonnet 公式有

       <div class="tikz-fig"><img src="/assets/math/differential-geometry/2024-fall-final-h-with-answers-fig-01.svg" alt="图 1" /></div>

       $$
       \int K \,\mathrm{d} V + \int_\ell k_g \,\mathrm{d} s + \int_{-\ell} k_g \,\mathrm{d} s + 2\pi = 2\pi
                   \implies \int K \,\mathrm{d} V = 0,
       $$

       与 $K = -\dfrac{1}{\cosh^4 u} < 0$ 矛盾。

     - (ii) 若 $u = 0$ 与 $\widetilde{c}$ 相交，由高斯-博内公式得

       <div class="tikz-fig"><img src="/assets/math/differential-geometry/2024-fall-final-h-with-answers-fig-02.svg" alt="图 2" /></div>

       $$
       \int K \,\mathrm{d} V + \theta_1 + \theta_2 = 2\pi.
       $$

       显然 $\theta_1 + \theta_2 < 2\pi$，知 $\int K \,\mathrm{d} V = 2\pi - \theta_1 - \theta_2 > 0$，与 $K = -\dfrac{1}{\cosh^4 u} < 0$ 矛盾。

     **注：**也有同学用极值原理证出来了。
