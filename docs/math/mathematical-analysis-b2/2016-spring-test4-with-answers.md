---
title: "2016 年春季学期数学分析 B2 第四次测试试卷及参考解答"
---

# 2016 年春季学期数学分析 B2 第四次测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2016-spring-test4) / [答案](/math/mathematical-analysis-b2/2016-spring-test4-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2016-spring-test4-with-answers.pdf) · [⬇️ 下载 PDF（82 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2016-spring-test4-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2016-spring-test4/2016-spring-test4.tex) · [🗂️ 原合集（第 14-15 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

1. （16分，每小题8分）判断下列积分是否收敛：

   - (1) $\displaystyle\int_0^{+\infty}\frac{\sin\sqrt x}{\sqrt x(1+x)}\,\mathrm{d} x$。

     **【解答】** 令 $t=\sqrt x$，原积分成为 $2\int_0^\infty \sin t/(1+t^2)\,\mathrm{d} t$。其绝对值被 $2/(1+t^2)$ 控制，后者在 $[0,\infty)$ 可积，故绝对收敛。

   - (2) $\displaystyle\int_1^{+\infty}(\ln x)^2\frac{\sin x}{x}\,\mathrm{d} x$。

     **【解答】** 令 $g(x)=(\ln x)^2/x$，则

     $$
     g'(x)=\frac{\ln x(2-\ln x)}{x^2}\le0\quad(x\ge e^2),\qquad g(x)\to0.
     $$

     $\sin x$ 的原函数有界，故Dirichlet判别法给出收敛。
     在 $I_k=[2k\pi+\pi/4,2k\pi+3\pi/4]$ 上，$|\sin x|\ge1/\sqrt2$，$x\le3k\pi$，故对 $k\ge2$，

     $$
     \int_{I_k}g(x)|\sin x|\,\mathrm dx
      \ge\frac{(\ln(2k\pi))^2}{6\sqrt2\,k}.
     $$

     这些区间互不相交，右侧级数发散，故绝对值积分发散。原积分条件收敛。

2. （12分）证明：

   $$
   \sum_{k=0}^{+\infty}\left(\frac{\cos((6k+1)x)}{6k+1}-\frac{\cos((6k+5)x)}{6k+5}\right)
   =\begin{cases}
   \dfrac{\pi}{2\sqrt3},&x\in[0,\pi/3),\\[3pt]
   \dfrac{\pi}{4\sqrt3},&x=\pi/3,\\[3pt]
   0,&x\in(\pi/3,2\pi/3),\\[3pt]
   -\dfrac{\pi}{4\sqrt3},&x=2\pi/3,\\[3pt]
   -\dfrac{\pi}{2\sqrt3},&x\in(2\pi/3,\pi].
   \end{cases}
   $$

   **【解答】** 令 $A=\pi/(2\sqrt3)$，在 $[0,\pi]$ 上取阶梯函数：在 $[0,\pi/3)$ 为 $A$，在 $(\pi/3,2\pi/3)$ 为 $0$，在 $(2\pi/3,\pi]$ 为 $-A$，跳点取中值；作偶延拓及 $2\pi$ 周期延拓得到 $F$。于是 $b_n=0,\ a_0=0$，且

   $$
   a_n=\frac{2A}{\pi n}\left(\sin\frac{n\pi}3+\sin\frac{2n\pi}3\right).
   $$

   故 $a_{6k+1}=1/(6k+1)$，$a_{6k+5}=-1/(6k+5)$，其余为零。函数分段光滑，Dirichlet定理说明对应级数在连续点取 $F(x)$，跳点取两侧平均值。因此题中级数的和依次为 $A,A/2,0,-A/2,-A$，对应题设五个区段和点，含端点 $0,\pi$。

3. （12分）判断积分 $\displaystyle\int_0^{+\infty}\frac{\sin(ux)}{x}\,\mathrm{d} x$ 是否关于 $u>0$ 一致收敛。

   **【解答】** 对固定 $u>0$，换元 $t=ux$ 得积分为 $\int_0^\infty\sin t/t\,\mathrm dt=\pi/2$。任取 $A>0$，有

   $$
   \left|\int_0^A\frac{\sin(ux)}x\,\mathrm dx\right|\le uA\to0\quad(u\to0+).
   $$

   因此尾积分 $\int_A^\infty\sin(ux)/x\,\mathrm dx\to\pi/2$。无论 $A$ 多大，尾积分都不能对全部 $u>0$ 一致趋零，故在该参数集合上不一致收敛。

4. （20分）计算下列积分：

   - (1) $\displaystyle\int_0^{+\infty}\frac{1-e^{-x} }{x}\cos x\,\mathrm{d} x$。

     **【解答】** 记 $g(x)=(1-e^{-x})/x=\int_0^1e^{-ux}\,\mathrm{d} u$。对 $\delta>0$，绝对可积允许交换积分，得

     $$
     \int_0^\infty e^{-\delta x}g(x)\cos x\,\mathrm{d} x
     =\int_0^1\frac{\delta+u}{1+(\delta+u)^2}\,\mathrm{d} u
     =\frac12\log\frac{1+(1+\delta)^2}{1+\delta^2}.
     $$

     $e^{-\delta x}g(x)$ 非负递减且不超过 $1/x$，积分分部给尾段绝对值的统一上界 $2/T$，因此 $\delta\downarrow0$ 时可先在 $[0,T]$ 取极限再令 $T\to\infty$。所求为 $\frac12\log2$。

   - (2) $\displaystyle\int_0^{+\infty}\frac{\ln(1+a^2x^2)-\ln(1+b^2x^2)}{x^2}\,\mathrm{d} x$。

     **【解答】** 对 $A\ge0$，令

     $$
     J(A)=\int_0^\infty\frac{\ln(1+A^2x^2)}{x^2}\,\mathrm dx.
     $$

     零点附近被积函数有界，无穷远为 $O(\log x/x^2)$，故绝对可积。分部积分的边界项 $\ln(1+A^2x^2)/x$ 在两端均趋零，因此

     $$
     J(A)=2A^2\int_0^\infty\frac{\mathrm dx}{1+A^2x^2}.
     $$

     $A=0$ 时为零；$A>0$ 时换元 $t=Ax$ 得 $J(A)=\pi A$。所求积分为
     $J(|a|)-J(|b|)=\pi(|a|-|b|)$，适用于全部实数 $a,b$。

5. （20分）

   - (1) 证明：$\displaystyle\frac2\pi\int_0^{+\infty}\frac{\sin^2u}{u^2}\cos(2ux)\,\mathrm{d} u=\begin{cases}1-x,&x\in[0,1],\\0,&x>1.\end{cases}$

     **【解答】** 用约定 $\widehat h(\xi)=\int_{\mathbb R}h(t)e^{-it\xi}\,dt$，取 $h=\mathbf1_{[-1/2,1/2]}$。其自卷积是连续三角函数 $(h*h)(x)=(1-|x|)_+$，因为卷积积分就是两个单位区间的交长。由卷积定理，$\widehat{h*h}(\xi)=(\sin(\xi/2)/(\xi/2))^2$，在零点按连续延拓，且在全轴可积。Fourier 反演对连续的 $h*h$ 处处成立。代入 $\xi=2u$，利用偶性消去正弦项，得

     $$
     (h*h)(x)=\frac2\pi\int_0^\infty\left(\frac{\sin u}{u}\right)^2\cos(2ux)\,du.
     $$

     所以 $0\le x\le1$ 时为 $1-x$，$x>1$ 时为零，尤其 $x=1$ 处为零。

   - (2) 计算：$\displaystyle\int_{-\infty}^{+\infty}\frac{\sin^3x}{x^3}\,\mathrm{d} x$。

     **【解答】** 被积函数在零点连续延拓为 $1$，无穷远绝对可积，且是偶函数。令 $g(x)=3\sin x-\sin3x=4\sin^3x$。则 $g(x)=O(x^3)$、$g'(x)=O(x^2)$ 于零点，且两者在无穷远有界。两次分部积分得到

     $$
     \begin{aligned}
     \int_0^\infty\frac{g(x)}{x^3}\,\mathrm dx
     &=\frac12\int_0^\infty\frac{g'(x)}{x^2}\,\mathrm dx\\
     &=\frac12\int_0^\infty\frac{-3\sin x+9\sin3x}{x}\,\mathrm dx
     =\frac{3\pi}{2}.
     \end{aligned}
     $$

     各边界项由上述估计为零，最后两项均由Dirichlet积分收敛。故全实轴原积分为 $2\cdot\frac14\cdot3\pi/2=3\pi/4$。

6. （10分）计算极坐标下曲线 $r^4=\sin^5\theta\cos^3\theta$ 所围成的区域面积。

   **【解答】** 右端非负要求 $\sin\theta\cos\theta\ge0$，所以曲线有第一、三象限两个中心对称叶片。总面积为

   $$
   S=2\cdot\frac12\int_0^{\pi/2}
    \sin^{5/2}\theta\cos^{3/2}\theta\,\mathrm d\theta
    =\frac12B(7/4,5/4).
   $$

   由 $\Gamma(7/4)=\frac34\Gamma(3/4)$、$\Gamma(5/4)=\frac14\Gamma(1/4)$、$\Gamma(3)=2$，

   $$
   S=\frac3{64}\Gamma(1/4)\Gamma(3/4)
    =\frac{3\pi}{64\sin(\pi/4)}=\frac{3\sqrt2\pi}{64}.
   $$

7. （10分）计算 $e^{-x^2}$ 的 Fourier 变换。

   **【解答】** 取 $\widehat f(u)=\int_{\mathbb R}e^{-x^2}e^{-iux}\,\mathrm dx$。因 $|x|e^{-x^2}$ 可积，可以在积分号下求导。分部积分的边界项为零，故

   $$
   \widehat f'(u)=\frac i2\int_{\mathbb R}(e^{-x^2})'e^{-iux}\,\mathrm dx=-\frac u2\widehat f(u).
   $$

   由 $\widehat f(0)=\sqrt\pi$ 得 $\widehat f(u)=\sqrt\pi\,e^{-u^2/4}$。若定义正变换为上述积分的 $1/(2\pi)$ 倍，则结果为 $e^{-u^2/4}/(2\sqrt\pi)$。
