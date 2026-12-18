---
title: "2024 年秋季学期微分几何（H）期末试卷（回忆版）"
---

# 2024 年秋季学期微分几何（H）期末试卷（回忆版）

<div class="exam-links">

阅读：**试题** / [答案](/math/differential-geometry/2024-fall-final-h-answers) / [试题+答案](/math/differential-geometry/2024-fall-final-h-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/pdf/2024-fall-final-h.pdf) · [⬇️ 下载 PDF（74 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/differential-geometry/pdf/2024-fall-final-h.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/latex/2024-fall-final-h/2024-fall-final-h.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/raw/2024-fall-final-h.pdf)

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

2. **[16分]**
   设 $M$ 为 $\mathbb{E}^3$ 中正则曲面，$\alpha(s) = r(u(s), v(s))$ 为 $M$ 上一条正则曲线，$s$ 为弧长参数。记 $\mathbf{t}(s) = \alpha'(s)$ 为曲线的切向量，$\mathbf{h}(s) \in T_{\alpha(s)}M$ 为曲面在 $\alpha(s)$ 点处与 $\mathbf{t}(s)$ 正交的单位切向量，且 $\{\mathbf{t}(s), \mathbf{h}(s)\}$ 与曲面的定向相同，即 $\mathbf{t}(s) \wedge \mathbf{h}(s) = \mathbf{n}(s)$，其中 $\mathbf{n}(s)$ 为曲面 $M$ 在 $\alpha(s)$ 处的单位法向量。定义曲线 $\alpha(s) \subset M$ 在 $\alpha(s)$ 处的测地挠率为

   $$
   \tau_g(s) = \left\langle \frac{\mathrm{d}\mathbf{n} }{\mathrm{d}s}, \mathbf{h}(s) \right\rangle.
   $$

   1. 证明：曲线 $\alpha(s)$ 为曲面 $M$ 上的曲率线，当且仅当其测地挠率 $\tau_g$ 恒为零。
   2. 证明：直纹面 $\widetilde{r}(s, t) = \alpha(s) + t\vec{n}(s)$ 可展当且仅当 $\alpha(s)$ 为曲率线。

   **注：**本题实为第九次作业题。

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

4. **[15分]**
   设 $r = r(\rho, \theta)$ 为正则曲面 $M$ 在 $p \in M$ 点附近的测地极坐标系，其中 $\rho < \varepsilon_0$，$\varepsilon_0$ 充分小。对 $t \in (0, \varepsilon_0)$，记 $S_t(p)$ 为以 $p$ 点为心、半径为 $t$ 的测地圆；其包围的区域 $B_t(p)$ 称为半径为 $t$ 的测地圆盘。设 $A_t$ 为 $B_t(p)$ 的面积。

   1. 计算 $\sqrt{G}$ 到 $o(\rho^3)$ 的 Taylor 展开。
   2. 证明：当 $t$ 很小时成立

      $$
      A_t = \pi t^2 - \frac{\pi}{12} t^4 K(p) + o(t^4).
      $$

   **注：**本题实为第九次作业题。

5. **[25分]**
   考虑旋转曲面

   $$
   r(u, v) = (f(u)\cos v, f(u)\sin v, u), \quad f > 0, \quad u \in \mathbb{R},\; v \in (0, 2\pi).
   $$

   1. 纬圆 $u = u_0$ 为测地线当且仅当 $f'(u_0) = 0$。
   2. 考虑悬链线，此时 $f(u) = \cosh u$。计算主曲率、高斯曲率和渐进方向。
   3. 证明：悬链线上存在唯一闭测地线。

   **注：**本题背景类似第九题。
