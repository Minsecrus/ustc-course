---
title: "2017 年春季学期数学分析 B2 期末试卷"
---

# 2017 年春季学期数学分析 B2 期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-b2/2017-spring-final-answers) / [试题+答案](/math/mathematical-analysis-b2/2017-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2017-spring-final.pdf) · [⬇️ 下载 PDF（53 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2017-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2017-spring-final/2017-spring-final.tex) · [🗂️ 原合集（第 19 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

1. （12分，每小题6分）

   - (1) 设 $z=f(x,y),\ x=u^2+2v^2,\ y=ue^v$。求 $\displaystyle\frac{\partial z}{\partial u},\ \frac{\partial z}{\partial v}$。

   - (2) 求方程组 $\begin{cases}x=\cos v+u\sin v,\\y=\sin v-u\cos v\end{cases}$ 所确定的反函数组的偏导数
     $\displaystyle\frac{\partial u}{\partial x},\ \frac{\partial u}{\partial y},\ \frac{\partial v}{\partial x},\ \frac{\partial v}{\partial y}$。

2. （12分）设 $a_j>0,\ b_j>0$（$j=1,2,\ldots,n$）。

   - (1) 用 Lagrange 乘数法求函数 $\displaystyle f(x_1,\ldots,x_n)=\sum_{k=1}^n b_kx_k^2$ 在条件 $\displaystyle\sum_{k=1}^n a_kx_k=1$ 下的极值。

   - (2) 由（1）的结论证明不等式
     $\displaystyle\sum_{i=1}^n b_ix_i^2\sum_{i=1}^n\frac{a_i^2}{b_i}\ge\left(\sum_{i=1}^n a_ix_i\right)^2$。

3. （12分）设 $f(x)$ 有连续的导函数，$f(0)=0$，且曲线积分
   $\displaystyle\int_C(e^x+f(x))y\,\mathrm{d} x+f(x)\,\mathrm{d} y$ 与路径无关。求
   $\displaystyle\int_{(0,0)}^{(1,1)}(e^x+f(x))y\,\mathrm{d} x+f(x)\,\mathrm{d} y$。

4. （14分）设 $a,b,c$ 是正数，求第二型曲面积分

   $$
   \iint_S(by^2+cz^2)\,\mathrm{d} y\,\mathrm{d} z+(cz^2+ax^2)\,\mathrm{d} z\,\mathrm{d} x+(ax^2+by^2)\,\mathrm{d} x\,\mathrm{d} y,
   $$

   其中 $S$ 是上半球面 $x^2+y^2+z^2=1$（$z\ge0$）的上侧。

5. （12分）设 $a,b,c$ 不全为零，$L$ 是球面 $S:x^2+y^2+z^2=R^2$（$R>0$）与平面 $\Sigma:ax+by+cz=0$ 的交线，其方向约定为：质点在 $L$ 上运动的正方向与平面 $\Sigma$ 的法向 $(a,b,c)$ 成右手系。计算第二型曲线积分

   $$
   \oint_L(bz+c)\,\mathrm{d} x+(cx+a)\,\mathrm{d} y+(ay+b)\,\mathrm{d} z.
   $$

6. （18分，每小题6分）

   - (1) 求周期为 $2\pi$ 的函数 $\displaystyle f(x)=\begin{cases}-1,&-\pi<x<0,\\1,&0\le x\le\pi\end{cases}$ 的 Fourier 级数；

   - (2) 求级数 $\displaystyle\sum_{n=1}^{\infty}\frac1{(2n-1)^2}$；

   - (3) 由（1）的结论求级数 $\displaystyle\sum_{n=1}^{\infty}\frac{\cos(2n-1)x}{(2n-1)^2}$（$0\le x\le\pi$）。

7. （12分）证明：由含参变量的广义积分
   $\displaystyle F(t)=\int_0^{+\infty}\frac{\sin x}{x^2}\ln(1+tx)\,\mathrm{d} x$ 定义的函数 $F(t)$ 是 $[0,+\infty)$ 上的可导函数。

8. （8分）设 $D$ 是由光滑封闭曲线 $L$ 所围的区域，函数 $f(x,y)$ 在 $\overline D$ 上有二阶连续偏导数，且满足
   $\displaystyle e^y\frac{\partial^2 f}{\partial x^2}+e^x\frac{\partial^2 f}{\partial y^2}=0$，并且 $f$ 在 $L$ 上恒为零。

   - (1) 求证：存在有连续一阶导数的函数 $P(x,y),Q(x,y)$，使得

     $$
     \frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}=e^y\left(\frac{\partial f}{\partial x}\right)^2+e^x\left(\frac{\partial f}{\partial y}\right)^2,\qquad(x,y)\in D;
     $$

   - (2) 证明：$f$ 在 $D$ 上恒为零。
