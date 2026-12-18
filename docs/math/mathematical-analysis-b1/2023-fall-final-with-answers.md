---
title: "2023 年秋季学期数学分析 B1 期末试卷及参考解答"
---

# 2023 年秋季学期数学分析 B1 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2023-fall-final) / [答案](/math/mathematical-analysis-b1/2023-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2023-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（84 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2023-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2023-fall-final/2023-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2023-fall-final.pdf) · [🗂️ 原合集（第 5-8 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-2023-fall-midterm-final-answers.pdf)

</div>

1. 计算下列各题（**每小题 6 分，共 36 分**）

   - (1) 求不定积分 $\displaystyle\int|x|\,\mathrm{d} x$。

     **【解答】** $\text{原式}=\begin{cases}\frac12x^2,&x\geqslant0\\ -\frac12x^2,&x<0\end{cases}+C$。

   - (2) 求不定积分 $\displaystyle\int\frac{x+1}{x^2(x-1)}\,\mathrm{d} x$。

     **【解答】** 由 $\frac{x+1}{x^2(x-1)}=\frac{-2}{x}+\frac{-1}{x^2}+\frac{2}{x-1}$，原式 $=-2\ln|x|+\frac1x+2\ln|x-1|+C$。

   - (3) 求定积分 $\displaystyle\int_{-1}^1\frac{x^2+x^3}{1+\sqrt{1-x^2} }\,\mathrm{d} x$。

     **【解答】** 

     $$
     \text{原式}=\int_{-1}^1\frac{x^2}{1+\sqrt{1-x^2} }\,\mathrm{d} x
     =2\int_0^1\frac{x^2\bigl(1-\sqrt{1-x^2}\bigr)}{1-(1-x^2)}\,\mathrm{d} x
     =2-2\int_0^{\frac\pi2}\cos^2x\,\mathrm{d} x=2-\frac\pi2.
     $$

   - (4) 求极限 $\displaystyle\lim_{n\to\infty}\sum_{k=1}^n\frac{\pi}{4n}\sec^2\left(\frac{k\cdot\pi}{4n}\right)$。

     **【解答】** $\displaystyle\text{原式}=\int_0^{\frac\pi4}\sec^2x\,\mathrm{d} x=\tan x\Big|_0^{\frac\pi4}=1$。

   - (5) $\displaystyle\int_0^{+\infty}x^3\mathrm{e}^{-x^2}\,\mathrm{d} x$。

     **【解答】** $\displaystyle\text{原式}=\frac12\int_0^{+\infty}t\mathrm{e}^{-t}\,\mathrm{d} t=\frac12$。

   - (6) 求 $(1+x^2)\ln(1+x^2)$ 的 Maclaurin 级数，并求其收敛半径。

     **【解答】** $\displaystyle\text{原式}=(1+x^2)\sum_{n=0}^{\infty}\frac{(-1)^n}{n+1}x^{2(n+1)}=x^2+\sum_{n=2}^{\infty}\frac{(-1)^n}{(n-1)n}x^{2n}$。

     收敛半径 $\displaystyle R=\lim_{n\to\infty}\frac{1}{\sqrt[n]{1/(n-1)n} }=1$。

2. （10 分）求常微分方程 $y''-3y'+2y=\mathrm{e}^x$ 的通解。

   **【解答】** 对应齐次方程的特征方程为 $\lambda^2-3\lambda+2=0\Rightarrow\lambda_1=1,\lambda_2=2$。故齐次方程的通解为 $y_h=c_1\mathrm{e}^x+c_2\mathrm{e}^{2x}$。

   根据非齐次项特点，可设原方程有特解 $y^*=x\cdot(c\mathrm{e}^x)$。代入得：

   $$
   c\mathrm{e}^x\bigl(x+2-3(x+1)+2x\bigr)=\mathrm{e}^x\Rightarrow c=-1\Rightarrow y^*=-x\mathrm{e}^x.
   $$

   故所求通解为 $y=y_h+y^*=c_1\mathrm{e}^x+c_2\mathrm{e}^{2x}-x\mathrm{e}^x$，$c_1,c_2$ 为任意常数。

3. （12 分）已知曲线 $y=\dfrac{\mathrm{e}^x+\mathrm{e}^{-x} }{2}$ $(0\le x\le1)$。

   - (1) 求曲线的长度；
   - (2) 求由给定曲线和直线 $x=0$，$x=1$，$y=0$ 围成的平面图形绕 $x$ 轴旋转一周所得立体的体积。

   **【解答】** (1) $\displaystyle s=\int_0^1\sqrt{1+y'^2(x)}\,\mathrm{d} x=\int_0^1\sqrt{1+\left(\frac{\mathrm{e}^x-\mathrm{e}^{-x} }{2}\right)^2}\,\mathrm{d} x=\int_0^1\frac{\mathrm{e}^x+\mathrm{e}^{-x} }{2}\,\mathrm{d} x=\frac{\mathrm{e}^2-1}{2\mathrm{e} }$。

   (2) $\displaystyle V=\int_0^1\pi y^2\,\mathrm{d} x=\pi\int_0^1\left(\frac{2+\mathrm{e}^{2x}+\mathrm{e}^{-2x} }{4}\right)\,\mathrm{d} x=\frac\pi8\left(4+\mathrm{e}^2-\mathrm{e}^{-2}\right)$。

4. （10 分）求幂级数 $\displaystyle\sum_{n=1}^{\infty}\frac{x^n}{2n-1}$ 的收敛域与和函数。

   **【解答】** 收敛半径为 $\dfrac{1}{\lim\limits_{n\to\infty}\sqrt[n]{1/(2n-1)} }=1$，收敛域为 $[-1,1)$。设 $S(x)=\displaystyle\sum_{n=1}^{\infty}\frac{x^n}{2n-1}$。

   $x\in[0,1)$ 时，令 $x=t^2$ $(t\ge0)$，则

   $$
   S(t^2)=t\sum_{n=1}^{\infty}\frac{t^{2n-1} }{2n-1}\Rightarrow\left(\frac{S(t^2)}{t}\right)'=\sum_{n=1}^{\infty}t^{2n-2}=\frac{1}{1-t^2}.
   $$

   由 $S'(t^2)|_{t=0}=0$ 可得：$\displaystyle S(t^2)=t\int_0^t\frac{1}{1-u^2}\,\mathrm{d} u=\frac t2\ln\frac{1+t}{1-t}\Rightarrow S(x)=\frac{\sqrt x}{2}\ln\frac{1+\sqrt x}{1-\sqrt x}$；

   $x\in[-1,0)$ 时，令 $x=-t^2$ $(t>0)$，则

   $$
   S(-t^2)=t\sum_{n=1}^{\infty}\frac{(-1)^n}{2n-1}t^{2n-1}\Rightarrow\left(\frac{S(-t^2)}{t}\right)'=\sum_{n=1}^{\infty}(-1)^nt^{2n-2}=-\frac{1}{1+t^2}.
   $$

   由 $S'(t^2)|_{t=0}=0$ 可得：$S(-t^2)=-t\arctan t\Rightarrow S(x)=-\sqrt{-x}\arctan\sqrt{-x}$。

   综合得，和函数为

   $$
   S(x)=\begin{cases}\dfrac{\sqrt x}{2}\ln\dfrac{1+\sqrt x}{1-\sqrt x},&x\in[0,1),\\[8pt] -\sqrt{-x}\arctan\sqrt{-x},&x\in[-1,0).\end{cases}
   $$

   （注：上面“由 $S'(t^2)|_{t=0}=0$”实际用到的是 $\lim\limits_{t\to0}\frac{S(\pm t^2)}{t}=0$；$x=-1$ 处的值由 Abel 定理（和函数在收敛端点左连续）得到。）

5. （8 分）设 $f(x)$ 在 $[0,1]$ 上二阶导函数连续，$f(0)=f(1)=0$。证明：

   $$
   \int_0^1|f''(x)|\,\mathrm{d} x\ge4\max_{x\in[0,1]}|f(x)|.
   $$

   **【解答】** 证明：设 $|f(x)|$ 的最大值点为 $x_0$，不妨设 $x_0\ne0,1$（否则 $f(x)\equiv0$，结论显然成立）。由 Lagrange 中值定理，$\exists\,\xi_1\in(0,x_0)$，$\xi_2\in(x_0,1)$，s.t.

   $$
   \begin{cases}f(x_0)-f(0)=f'(\xi_1)x_0\\ f(1)-f(x_0)=f'(\xi_2)(1-x_0)\end{cases}
   \Rightarrow\begin{cases}f'(\xi_1)=\dfrac{f(x_0)}{x_0}\\[6pt] f'(\xi_2)=\dfrac{-f(x_0)}{1-x_0}\end{cases}
   $$

   于是

   $$
   \begin{aligned}
   \int_0^1|f''(x)|\,\mathrm{d} x&\geqslant\int_{\xi_1}^{\xi_2}|f''(x)|\,\mathrm{d} x\geqslant\left|\int_{\xi_1}^{\xi_2}f''(x)\,\mathrm{d} x\right|=|f'(\xi_2)-f'(\xi_1)|\\
   &=\left|\frac{f(x_0)}{x_0}+\frac{f(x_0)}{1-x_0}\right|=\frac{|f(x_0)|}{x_0(1-x_0)}\geqslant4|f(x_0)|=4\max_{x\in[0,1]}|f(x)|.
   \end{aligned}
   $$

6. （14 分）设 $\displaystyle u_n=\int_0^1\frac{\,\mathrm{d} t}{(1+t^2)^n}$ $(n\geqslant1)$。

   - (1) 证明数列 $\{u_n\}$ 收敛，并求极限 $\lim\limits_{n\to\infty}u_n$；

     **【解答】** 证明：显然 $u_n$ 单调递减且有下界 $0$，故 $\{u_n\}$ 收敛。（2 分）

     $\forall\varepsilon>0$，$\exists N\in\mathbb{N}$，s.t. 当 $n>N$ 时，$\frac{1}{(1+\varepsilon^2)^n}<\varepsilon$。故当 $n>N$ 时，

     $$
     0<u_n=\int_0^{\varepsilon}\frac{\,\mathrm{d} t}{(1+t^2)^n}+\int_{\varepsilon}^1\frac{\,\mathrm{d} t}{(1+t^2)^n}<\varepsilon+\frac{1-\varepsilon}{(1+\varepsilon^2)^n}<\varepsilon+\frac{1}{(1+\varepsilon^2)^n}<2\varepsilon.
     $$

     即 $\lim\limits_{n\to\infty}u_n=0$。

     注：在成功计算极限的情形下，第一句可以是多余的。

   - (2) 证明级数 $\displaystyle\sum_{n=1}^{\infty}(-1)^nu_n$ 条件收敛；

     **【解答】** $\{u_n\}$ 单调递减趋于 $0$，由 Leibniz 判别法知 $\sum\limits_{n=1}^{\infty}(-1)^nu_n$ 收敛；且当 $n\ge2$ 时，

     $$
     u_n=\int_0^1\frac{\,\mathrm{d} t}{(1+t^2)^n}\geqslant\int_0^1\frac{\,\mathrm{d} t}{(1+t)^n}=\frac{1}{n-1}\left(1-2^{1-n}\right)\sim\frac1n\ (n\to\infty).
     $$

     $\sum\limits_{n=1}^{\infty}\dfrac1n$ 发散，由比较判别法知 $\sum\limits_{n=1}^{\infty}u_n$ 发散。综合得，$\sum\limits_{n=1}^{\infty}(-1)^nu_n$ 条件收敛。

   - (3) 证明当 $p\ge1$ 时级数 $\displaystyle\sum_{n=1}^{\infty}\frac{u_n}{n^p}$ 收敛，并求级数 $\displaystyle\sum_{n=1}^{\infty}\frac{u_n}{n}$ 和。

     **【解答】** 由比较判别法知，只需证明 $\sum\limits_{n=1}^{\infty}\dfrac{u_n}{n}$ 收敛。

     $$
     \begin{aligned}
     u_n&=\int_0^1\frac{1}{(1+t^2)^n}\,\mathrm{d} t=\frac{t}{(1+t^2)^n}\bigg|_0^1-\int_0^1t\cdot(-n)\cdot\frac{2t}{(1+t^2)^{n+1} }\,\mathrm{d} t=\frac{1}{2^n}+2n\int_0^1\frac{t^2+1-1}{(1+t^2)^{n+1} }\,\mathrm{d} t\\
     &=\frac{1}{2^n}+2n(u_n-u_{n+1})\Rightarrow u_{n+1}=\left(1-\frac{1}{2n}\right)u_n+\frac{1}{2n\cdot2^n}\Rightarrow u_{n+1}-u_n=-\frac{u_n}{2n}+\frac{1}{2n\cdot2^n}.\\
     &\Rightarrow u_{n+1}-u_1=-\frac12\sum_{k=1}^n\frac{u_k}{k}+\frac12\cdot\sum_{k=1}^n\frac{1}{k\cdot2^k}.
     \end{aligned}
     $$

     令 $n\to\infty$，并由 $\sum\limits_{k=1}^{\infty}\dfrac{1}{k\cdot2^k}=\ln2$ 得 $\sum\limits_{k=1}^{\infty}\dfrac{u_k}{k}=2u_1+\ln2=\dfrac\pi2+\ln2$。

7. （10 分）证明：

   - (1) 函数项级数 $\displaystyle\sum_{n=1}^{\infty}\frac{(-x\ln x)^n}{n!}$ 在 $(0,1]$ 上一致收敛。

     **【解答】** $\max\limits_{x\in(0,1]}|x\ln x|=\frac1\mathrm{e}$。因为 $\left|\frac{(-x\ln x)^n}{n!}\right|\leqslant\frac{1}{\mathrm{e}^nn!}$ 且 $\sum\limits_{n=1}^{\infty}\frac{1}{\mathrm{e}^nn!}$ 收敛，由 Weierstrass 判别法知 $\sum\limits_{n=1}^{\infty}\frac{(-x\ln x)^n}{n!}$ 在 $(0,1]$ 上一致收敛。

   - (2) $\displaystyle\int_0^1x^{-x}\,\mathrm{d} x=\sum_{n=1}^{\infty}\frac{1}{n^n}$。

     **【解答】** 

     $$
     \int_0^1x^{-x}\,\mathrm{d} x=\int_0^1\mathrm{e}^{-x\ln x}\,\mathrm{d} x=\int_0^1\left(\sum_{n=0}^{\infty}\frac{1}{n!}(-x\ln x)^n\right)\,\mathrm{d} x=\sum_{n=0}^{\infty}\frac{(-1)^n}{n!}\int_0^1x^n\ln^nx\,\mathrm{d} x.
     $$

     积分与无穷求和可交换次序是因为函数项级数在 $[0,1]$ 上的一致收敛性。

     令 $I_{m,n}=\displaystyle\int_0^1x^m\ln^nx\,\mathrm{d} x$，则

     $$
     \begin{aligned}
     I_{m,n}&=\int_0^1\frac{\ln^nx}{m+1}\mathrm{d}\left(x^{m+1}\right)=\frac{1}{m+1}\left(x^{m+1}\ln^nx\Big|_0^1-\int_0^1x^{m+1}\frac{n\ln^{n-1}x}{x}\,\mathrm{d} x\right)=\frac{-n}{m+1}I_{m,n-1}\\
     &=\frac{-n}{m+1}\cdot\frac{-(n-1)}{m+1}I_{m,n-2}=\cdots=\frac{(-1)^nn!}{(m+1)^n}I_{m,0}=\frac{(-1)^nn!}{(m+1)^{n+1} }.
     \end{aligned}
     $$

     故 $\displaystyle\int_0^1x^n\ln^nx\,\mathrm{d} x=I_{n,n}=\frac{(-1)^nn!}{(n+1)^{n+1} }$。代入得

     $$
     \int_0^1x^{-x}\,\mathrm{d} x=\sum_{n=0}^{\infty}\frac{(-1)^n}{n!}\frac{(-1)^nn!}{(n+1)^{n+1} }=\sum_{n=0}^{\infty}\frac{1}{(n+1)^{n+1} }=\sum_{n=1}^{\infty}\frac{1}{n^n}.
     $$
