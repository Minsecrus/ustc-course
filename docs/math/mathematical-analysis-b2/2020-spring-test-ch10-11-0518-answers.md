---
title: "2020 年春季学期数学分析 B2 第 10–11 章测试试卷（5 月 18 日）参考解答"
---

# 2020 年春季学期数学分析 B2 第 10–11 章测试试卷（5 月 18 日）参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2020-spring-test-ch10-11-0518) / **答案** / [试题+答案](/math/mathematical-analysis-b2/2020-spring-test-ch10-11-0518-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2020-spring-test-ch10-11-0518-answers.pdf) · [⬇️ 下载 PDF（43 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2020-spring-test-ch10-11-0518-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2020-spring-test-ch10-11-0518/2020-spring-test-ch10-11-0518.tex) · [🗂️ 原合集（第 16 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

1. 场 $\boldsymbol v\times\boldsymbol r=(bz-cy,cx-az,ay-bx)$，其旋度依次为 $a-(-a), b-(-b), c-(-c)$，所以为 $2\boldsymbol v$。

2. 由 $\nabla\times(f\nabla g)=\nabla f\times\nabla g$ 和 Stokes 公式，积分化为赤道上的 $\oint f\,\,\mathrm{d} g$。赤道上 $z=0,\ x^2+y^2=1$，因此 $f=1/2$，闭曲线上的全微分积分为零。所求为零。

3.

   1. 设 $w=f-g$，则 $\Delta w=0$ 且边界上 $w=0$。对 $w\nabla w$ 使用散度公式，

      $$
      \int_\Omega|\nabla w|^2\,dV
      =\int_{\partial\Omega} w\,\partial_nw\,dS-\int_\Omega w\Delta w\,dV=0 .
      $$

      由连续性，$\nabla w$ 在 $\Omega$ 内恒零。每个连通分支上 $w$ 为常数，每个分支有界且非空，故边界非空。若分支边界点在 $\Omega$ 内，该点的小连通球与分支相交，整个球应落在分支内，矛盾。因此分支的边界属于 $\partial\Omega$，由连续性知各常数均为零，故 $f=g$ 于 $\overline\Omega$。

   2. 令 $\boldsymbol w=\boldsymbol v_1-\boldsymbol v_2$，则 $\nabla\times\boldsymbol w=0$、$\nabla\cdot\boldsymbol w=0$ 且边界为零。由

      $$
      \Delta\boldsymbol w=\nabla(\nabla\cdot\boldsymbol w)
       -\nabla\times(\nabla\times\boldsymbol w)=0,
      $$

      每一分量 $w_i$ 调和且零边界。Green 公式给出

      $$
      \iiint_\Omega|\nabla w_i|^2\,\mathrm dV
       =\iint_{\partial\Omega}w_i\partial_nw_i\,\mathrm dS
       -\iiint_\Omega w_i\Delta w_i\,\mathrm dV=0.
      $$

      所以每个 $w_i$ 在每一连通分支上为常数，由零边界和连续性知常数为零。故 $\boldsymbol v_1=\boldsymbol v_2$。
