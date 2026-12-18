---
title: "2024 年春季学期数学分析 A2 第一次小测试卷"
---

# 2024 年春季学期数学分析 A2 第一次小测试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-a2/2024-spring-quiz1-answers) / [试题+答案](/math/mathematical-analysis-a2/2024-spring-quiz1-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2024-spring-quiz1.pdf) · [⬇️ 下载 PDF（44 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2024-spring-quiz1.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2024-spring-quiz1/2024-spring-quiz1.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2024-spring-quiz1.pdf)

</div>

1. 求函数 $f(x,y)=\ln(1+x+y)$ 在 $(0,0)$ 处的三阶带 Peano 余项的 Taylor 公式，并求极限

   $$
   \lim_{(x,y)\to(0,0)}\frac{\ln(1+x+y)+xy-x-y}{x^2+y^2}.
   $$

2. 设函数 $u(x,y)$ 有连续的二阶偏导数，算子 $\boldsymbol A(u)=x\dfrac{\partial u}{\partial x}+y\dfrac{\partial u}{\partial y}$。

   - (1) 求 $\boldsymbol A(u-\boldsymbol A(u))$；
   - (2) 利用结论 (1)，以 $\xi=\dfrac yx,\ \eta=x-y$ 为新的自变量改变如下方程式

     $$
     x^2\frac{\partial^2u}{\partial x^2}+2xy\frac{\partial^2u}{\partial x\partial y}+y^2\frac{\partial^2u}{\partial y^2}=0.
     $$

3. 已知函数 $z=z(x,y)$ 由方程 $(x^2+y^2)z+\ln z+2(x+y+1)=0$ 确定的隐函数，求 $z=z(x,y)$ 的极值。

4. 已知曲面 $\mathrm{e}^{2x-z}=f(\pi y-\sqrt2z)$，且 $f$ 可微，证明该曲面为柱面。

5. 设函数 $f(x,y)$ 的两个偏导数 $f_x'(x,y),\ f_y'(x,y)$ 在 $(x_0,y_0)$ 的某个邻域内存在且有界，证明 $f(x,y)$ 在点 $(x_0,y_0)$ 处连续。

6. 设二元函数 $f(x,y)=|x-y|\varphi(x,y)$，其中 $\varphi(x,y)$ 在点 $(0,0)$ 的一个邻域内连续，证明：$\varphi(x,y)$ 在点 $(0,0)$ 处可微的充分必要条件是 $\varphi(0,0)=0$。

7. 设 $D=\{(x,y)\in\mathbb{R}^2:x^2+y^2<1\}$，函数 $f(x,y)$ 在 $D$ 内连续，函数 $g(x,y)$ 在 $D$ 内连续有界，且满足条件：

   1. 当 $x^2+y^2\to1$ 时，$f(x,y)\to+\infty$；
   2. 在 $D$ 内 $f(x,y)$ 与 $g(x,y)$ 有二阶偏导数，$\Delta f=\mathrm{e}^f,\ \Delta g\ge \mathrm{e}^g$。

   证明：$f(x,y)\ge g(x,y)$ 在 $D$ 内处处成立。
