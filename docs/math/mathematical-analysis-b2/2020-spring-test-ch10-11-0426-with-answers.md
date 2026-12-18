---
title: "2020 年春季学期数学分析 B2 第 10–11 章测试试卷（4 月 26 日）及参考解答"
---

# 2020 年春季学期数学分析 B2 第 10–11 章测试试卷（4 月 26 日）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2020-spring-test-ch10-11-0426) / [答案](/math/mathematical-analysis-b2/2020-spring-test-ch10-11-0426-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2020-spring-test-ch10-11-0426-with-answers.pdf) · [⬇️ 下载 PDF（55 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2020-spring-test-ch10-11-0426-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2020-spring-test-ch10-11-0426/2020-spring-test-ch10-11-0426.tex) · [🗂️ 原合集（第 16 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

1. 求积分：$\displaystyle\int_0^{\pi/6}\,\mathrm{d} y\int_y^{\pi/6}\frac{\cos x}{x}\,\mathrm{d} x$。

   **【解答】** 被积函数在 $0<x\le\pi/6$ 非负。区域为 $0\le y\le x\le\pi/6$。用 Tonelli 定理或先截断后单调取极限，

   $$
   I=\int_0^{\pi/6}\frac{\cos x}{x}
    \left(\int_0^x\mathrm dy\right)\mathrm dx
    =\int_0^{\pi/6}\cos x\,\mathrm dx=\frac12.
   $$

   原累次积分内层在 $y=0$ 发散，但外层按端点广义积分理解，以上有限结果证明其收敛。

2. 求曲面 $(x^2+y^2+z^2)^2=2xy$（$x,y\ge0$）的面积。

   **【解答】** 用球坐标 $x=r\sin\theta\cos\phi,y=r\sin\theta\sin\phi,z=r\cos\theta$。除原点外，

   $$
   r=\sin\theta\sqrt{\sin2\phi},\qquad0<\theta<\pi,\quad0<\phi<\pi/2.
   $$

   该开矩形一一覆盖曲面除原点。令 $q=\sin2\phi$，则
   $r_\theta=\cos\theta\sqrt q$，$r_\phi=\sin\theta\cos2\phi/\sqrt q$。
   径向曲面的面积元为

   $$
   r\sin\theta\sqrt{r^2+r_\theta^2+r_\phi^2/\sin^2\theta}\,
    \mathrm d\theta\,\mathrm d\phi.
   $$

   根号内 $=q+\cos^22\phi/q=1/q$，故面积元为 $\sin^2\theta\,\mathrm d\theta\,\mathrm d\phi$。取开矩形的递增紧子域积分并取极限，得

   $$
   |S|=\int_0^{\pi/2}\int_0^\pi\sin^2\theta\,\mathrm d\theta\,\mathrm d\phi
    =\frac{\pi^2}{4}.
   $$

   遗漏的原点面积为零。

3. 设 $D$ 是平面有界区域，$L=\partial D$ 是光滑曲线。$\boldsymbol n$ 是 $\partial D$ 的单位外法向量，$\boldsymbol v\in C^1(D)$，$\boldsymbol v=P\boldsymbol i+Q\boldsymbol j$。用 Green 公式证明：

   $$
   \int_L(\boldsymbol v\cdot\boldsymbol n)\,\mathrm{d} s=\iint_D\left(\frac{\partial P}{\partial x}+\frac{\partial Q}{\partial y}\right)\,\mathrm{d} x\,\mathrm{d} y.
   $$

   **【解答】** 将 $L$ 取正向，则沿弧长参数单位切向量 $(\mathrm dx/\mathrm ds,\mathrm dy/\mathrm ds)$ 右转四分之一周为单位外法向量。因此 $(\boldsymbol v\cdot\boldsymbol n)\,\mathrm ds=P\,\mathrm dy-Q\,\mathrm dx$。对 $(-Q,P)$ 应用 Green 公式，得

   $$
   \int_L (P\,\mathrm dy-Q\,\mathrm dx)=\iint_D(P_x+Q_y)\,\mathrm dx\,\mathrm dy.
   $$

   注：原题的 $C^1(D)$ 若仅指开域内部，未保证边界值存在；这里按使用 Green 公式所需的正则性理解，即 $\boldsymbol v$ 在含 $\overline D$ 的开邻域上为 $C^1$。
