---
title: "2023 年春季学期数学分析 A2 第二次单元测试试卷"
---

# 2023 年春季学期数学分析 A2 第二次单元测试试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-a2/2023-spring-test2-answers) / [试题+答案](/math/mathematical-analysis-a2/2023-spring-test2-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2023-spring-test2.pdf) · [⬇️ 下载 PDF（48 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2023-spring-test2.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2023-spring-test2/2023-spring-test2.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2023-spring-test2.pdf)

</div>

## 一、计算累次积分（每小题 15 分）

- (1) $\displaystyle\int_0^{2\pi}\,\mathrm{d} x\int_{\frac x2}^{\pi}(x^2-1)e^{y^2}\,\mathrm{d} y$.

- (2) $\displaystyle\int_0^1\,\mathrm{d} x\int_0^{1-x}\,\mathrm{d} y\int_0^{1-x-y}(1-y)e^{-(1-y-z)^2}\,\mathrm{d} z$.

## 二、（10 分）

设 $B$ 是 $\mathbf R^2$ 上的一个零面积集，对任意实常数 $\lambda$，令 $\lambda B=\{(\lambda x,\lambda y):(x,y)\in B\}$，证明 $\lambda B$ 是零面积集。

## 三、（10 分）

计算积分 $\displaystyle\iint\limits_{[-1,1]\times[0,1]}|x^2-y|\,\mathrm{d} x\,\mathrm{d} y$.

## 四、（10 分）

设单变量函数 $f$ 在 $[0,1]$ 上连续，且 $f(1)=1$，令

$$
F(t)=\iint\limits_{\frac{x^2}{a^2}+\frac{y^2}{b^2}\le t^2}f\left(\frac{x^2}{a^2}+\frac{y^2}{b^2}\right)\,\mathrm{d} x\,\mathrm{d} y.
$$

求 $F'(1)$.

## 五、（10 分）

求曲面 $(x^2+y^2+z^2)^2=a^3z^3\ (a>0)$ 所围成立体的体积.

## 六、（10 分）

$\Omega$ 由平面 $z=x,\ z=4x,\ z=y,\ z=4y$ 与曲面 $xyz=1,\ xyz=4$ 所围成的闭区域。设单变量函数 $f(x)$ 在 $(-\infty,+\infty)$ 上有连续的导函数，且 $f(1)=1,\ f\left(\frac14\right)=-1$。计算

$$
\iiint_\Omega\left[\frac xz f'\left(\frac xz\right)+\frac yz f'\left(\frac yz\right)\right]\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z.
$$

## 七、（10 分）

设 $f$ 是单变量连续函数，证明：

$$
\int_0^1\,\mathrm{d} x_1\int_0^{x_1}\,\mathrm{d} x_2\cdots\int_0^{x_{n-1} }f(x_1)f(x_2)\cdots f(x_n)\,\mathrm{d} x_n=\frac1{n!}\left(\int_0^1f(t)\,\mathrm{d} t\right)^n.
$$

## 八、（10 分）

设 $f(x,y)$ 和 $\dfrac{\partial f(x,y)}{\partial y}$ 在 $I=[a,b]\times[c,d]$ 上连续，且满足 $f(x,c)=0$。

证明：

$$
\iint_I f^2(x,y)\,\mathrm{d} x\,\mathrm{d} y\le\frac12(d-c)^2\iint_I\left[\frac{\partial f(x,y)}{\partial y}\right]^2\,\mathrm{d} x\,\mathrm{d} y.
$$
