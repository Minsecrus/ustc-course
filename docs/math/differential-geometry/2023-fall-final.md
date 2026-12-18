---
title: "2023 年秋季学期微分几何期末试卷"
---

# 2023 年秋季学期微分几何期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/differential-geometry/2023-fall-final-answers) / [试题+答案](/math/differential-geometry/2023-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/pdf/2023-fall-final.pdf) · [⬇️ 下载 PDF（55 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/differential-geometry/pdf/2023-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/latex/2023-fall-final/2023-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/raw/2023-fall-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/raw/2023-fall-final-2.pdf)

</div>

1. 【14分】设曲面 $S:\bm{r}=\bm{r}(u,v)$ 的第一基本形式为 $\mathrm{I}=E\,du\,du+2F\,du\,dv+G\,dv\,dv$，求 Christoffel 符号 $\Gamma_{12}^2$。

2. 【16分】设 $\{\bm{r};e_1,e_2,e_3\}$ 为曲面 $S:\bm{r}=\bm{r}(u,v)$ 的一个正交标架，其中 $e_3$ 为曲面 $S$ 的单位法向量场。设 $\bar{e}_1=\cos\theta\,e_1+\sin\theta\,e_2$，$\bar{e}_2=-\sin\theta\,e_1+\cos\theta\,e_2$，$\bar{e}_3=e_3$，其中 $\theta=\theta(u,v)$ 为任意可微函数。记 $\omega^i:=\langle d\bm{r},e_i\rangle$，$\bar{\omega}^i:=\langle d\bm{r},\bar{e}_i\rangle$，$\omega_i^j:=\langle de_i,e_j\rangle$，$\bar{\omega}_i^j:=\langle d\bar{e}_i,\bar{e}_j\rangle$。求：$\bar{\omega}_1^2-\omega_1^2$ 与 $(\bar{\omega}^1\bar{\omega}_2^3-\bar{\omega}^2\bar{\omega}_1^3)-(\omega^1\omega_2^3-\omega^2\omega_1^3)$。

3. 【18分】是否存在曲面分别以如下 $\phi_1,\phi_2$ 为第一、第二基本形式？说明理由。

   - (1) $\phi_1=du\,du+dv\,dv,\qquad \phi_2=du\,du+3\,dv\,dv$；
   - (2) $\phi_1=du\,du+dv\,dv,\qquad \phi_2=-du\,du$；
   - (3) $\phi_1=4\cos^2 v\,du\,du+dv\,dv,\qquad \phi_2=du\,du+4\cos^2 v\,dv\,dv,\qquad(\cos v>0)$。

4. 【12分】设曲面 $S$ 的主曲率 $k_1,k_2$ 为光滑函数，曲面参数 $(u,v)$ 使得 $\bm{r}_u,\bm{r}_v$ 分别为主曲率 $k_1,k_2$ 对应的主方向。设曲面一点 $P_0$ 处 $k_1(P_0)>k_2(P_0)$，且 $P_0$ 为 $k_1$ 的局部极大值点，为 $k_2$ 的局部极小值点。

   - (1) 记曲面 $S$ 的第一，第二基本形式分别为 $\mathrm{I}=E\,du\,du+G\,dv\,dv$，$\mathrm{II}=L\,du\,du+N\,dv\,dv$。求解 $k_1,k_2$ 的表达式以及 $\dfrac{\partial E}{\partial v}(P_0)$，$\dfrac{\partial G}{\partial u}(P_0)$ 的数值。
   - (2) 证明：$P_0$ 处的 Gauss 曲率 $K(P_0)\le 0$。

5. 【10分】判断曲面 $\bm{r}(u,v)=(u\cos v,\,u\sin v,\,\log u)$ 与 $\tilde{\bm{r} }(x,y)=(x\cos y,\,x\sin y,\,y)$ 是否等距，并证明之。

6. 【10分】在单位球面 $S^2$ 上，求在 $P_0=\frac{\sqrt{2} }{2}(1,0,1)$ 处的切向量 $v=\frac{\sqrt{2} }{2}(-1,0,1)$ 沿着曲线 $\gamma(t)=\frac{\sqrt{2} }{2}(\cos t,\sin t,1)$（$t\in[0,2\pi]$）平行移动回到 $P_0$ 处的切向量 $v'$。

7. 【10分】求曲面 $\bm{r}(u,v)=(u\cos v,\,u\sin v,\,v)$ 上的测地线。

8. 【10分】已知 $\gamma(s)$ 是 $R^3$ 中以弧长为参数的光滑闭曲线，曲率 $k(s)>0$。若其主法向量在单位球面上轨迹是简单闭曲线，并把球面分成两部分。求：这两部分的面积比。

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
