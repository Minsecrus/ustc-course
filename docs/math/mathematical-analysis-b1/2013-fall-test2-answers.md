---
title: "2013 年秋季学期数学分析 B1 第二次测试试卷参考解答"
---

# 2013 年秋季学期数学分析 B1 第二次测试试卷参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2013-fall-test2) / **答案** / [试题+答案](/math/mathematical-analysis-b1/2013-fall-test2-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2013-fall-test2-answers.pdf) · [⬇️ 下载 PDF（57 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2013-fall-test2-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2013-fall-test2/2013-fall-test2.tex) · [🗂️ 原合集（第 6 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf)

</div>

1. $|x|>1$ 时，$f(x)=\dfrac1x$。

   $$
   f(1)=\frac{1+a+b}2=\lim_{x\to1^+}f(x)=1\Longrightarrow a+b=1,
   $$

   $$
   f(-1)=\frac{-1+a-b}2=\lim_{x\to-1^-}f(x)=-1\Longrightarrow a-b=-1.
   $$

   故 $a=0$，$b=1$。验证：$|x|<1$ 时，$f(x)=x$，成立。故 $a=0,b=1$。

2. 因 $f$ 在 $0$ 连续，由 $f(x)=x[f(x)/x]\to0$ 得 $f(0)=0$，由导数定义得 $f'(0)=0$。对非零小 $x$，在端点 $0,x$ 之间对 $f(t)$ 与 $t^2$ 用 Cauchy 中值定理，得

   $$
   \frac{f(x)}{x^2}=\frac{f'(\xi_x)}{2\xi_x},\qquad 0<|\xi_x|<|x|.
   $$

   由 $f''(0)$ 的定义，右边趋于 $\tfrac12 f''(0)$。这一论证只要求题设给出的点处二阶可导，无须 $f''$ 在邻域连续。

3. 原式

   $$
   \begin{aligned}
   &=\lim_{x\to x_0}\frac{(x-x_0)f'(x_0)-[f(x)-f(x_0)]}{[f(x)-f(x_0)](x-x_0)f'(x_0)}\\
   &=\lim_{x\to x_0}\frac{-\frac12(x-x_0)^2f''(x_0)}{[f(x)-f(x_0)](x-x_0)f'(x_0)}\\
   &=\lim_{x\to x_0}\frac{-\frac12f''(x_0)}{f'(x_0)f'(\xi)}
   =-\frac{f''(x_0)}{2[f'(x_0)]^2}.
   \end{aligned}
   $$

4. 

   $$
   \frac{dy}{dx}=\frac{y'}{x'}=\frac{e^t(\cos t-\sin t)}{e^t(\sin t+\cos t)}=\frac{1-\tan t}{\tan t+1}.
   $$

   $$
   \begin{aligned}
   \frac{d^2y}{dx^2}
   &=\frac{-\sec^2t(\tan t+1)-(1-\tan t)\sec^2t}{(\tan t+1)^2e^t(\sin t+\cos t)}\\
   &=-\frac{2\sec^2t}{(\tan t+1)^2e^t(\sin t+\cos t)}.
   \end{aligned}
   $$

   注：导数在 $\sin t+\cos t\ne0$ 的正则图像分支成立，完整二阶表达式为 $-2e^{-t}/(\sin t+\cos t)^3$。零分母参数处不存在有限一阶导数。

5. 充要条件是 $f(0)\ne0$ 或 $f'(0)=0$。若 $f(0)\ne0$，连续性保证附近符号不变，故 $|f|$ 可导。若 $f(0)=0$，则右、左差商依次趋于 $|f'(0)|$ 与 $-|f'(0)|$，二者相等当且仅当 $f'(0)=0$，此时导数为零。

6. 令 $x=y=1$，$f(1)=2f(1)\Longrightarrow f(1)=0$。

   $$
   \lim_{y\to1}f(x_0y)=f(x_0)+\lim_{y\to1}f(y)=f(x_0).
   $$

   而左边等于 $\displaystyle\lim_{x\to x_0}f(x)$，故连续。

7. 逆推：

   $$
   \Leftarrow\sqrt{n+1}\ln\sqrt n>\sqrt n\ln\sqrt{n+1}
   $$

   $$
   \Leftarrow\frac{2\ln n}{\sqrt n}>\frac{2\ln(n+1)}{\sqrt{n+1} }\Leftarrow\frac{\ln n}{\sqrt n}>\frac{\ln(n+1)}{\sqrt{n+1} }.
   $$

   $\displaystyle f(x)\overset{\triangle}=\frac{\ln x}{\sqrt x}$，

   $$
   f'(x)=\frac{\frac{\sqrt x}x-\frac{\ln x}{2\sqrt x} }x=\frac{2-\ln x}{2x\sqrt x}<0\quad\text{（$x\ge10$ 时）}.
   $$

   故 $f(x)$ 在 $[10,+\infty)$ 上递减，所以 $f(n)>f(n+1)$。

8. 设 $X(t)$ 表示第 $t\sim t+1$ 秒跑过的路程。

   若 $\forall t\in[0,9]$，$X(t)>10$，则 $\displaystyle\sum_{t=0}^9X(t)>100$，矛盾。

   若 $\forall t\in[0,9]$，$X(t)<10$，则 $\displaystyle\sum_{t=0}^9X(t)<100$，矛盾。

   若 $\exists t_0\in[0,9]$，$X(t_0)=10$，则已成立。

   若 $\exists t_1,t_2\in[0,9]$，$X(t_1)<10$，$X(t_2)>10$，则由介值定理，$\exists t_0\in(t_1,t_2)$ 或 $t_0\in(t_2,t_1)$，使 $X(t_0)=10$。

9. 若 $\exists f(t)\ne0$，则存在极大值 $f(x_0)>0$（极小值同理）。

   $$
   f'(x_0)=0,\qquad f''(x_0)\le0,
   $$

   与 $f''(x_0)=e^{x_0}f(x_0)>0$ 矛盾。
