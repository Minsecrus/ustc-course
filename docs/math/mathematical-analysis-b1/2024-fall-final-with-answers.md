---
title: "2024 年秋季学期数学分析 B1 期末试卷（A 卷）及参考解答"
---

# 2024 年秋季学期数学分析 B1 期末试卷（A 卷）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2024-fall-final) / [答案](/math/mathematical-analysis-b1/2024-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2024-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（103 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2024-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2024-fall-final/2024-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2024-fall-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2024-fall-final-2.pdf)

</div>

1. （16 分，每小题 8 分）求极限：

   - (1) $\displaystyle\lim_{x\to0^+}\frac{1}{\sqrt x\sin^2x}\int_0^{\sqrt x}\tan t^4\,\mathrm{d} t$；

     **【解答】** 

     $$
     \begin{aligned}
     \lim_{x\to0^+}\frac{1}{\sqrt x\sin^2x}\int_0^{\sqrt x}\tan t^4\,\mathrm{d} t
     &=\lim_{x\to0^+}\frac{1}{x^{5/2} }\int_0^{\sqrt x}\tan t^4\,\mathrm{d} t\\
     &=\lim_{x\to0^+}\frac{\frac{1}{2\sqrt x}\tan x^2}{\frac52x^{3/2} }=\frac15.
     \end{aligned}
     $$

     （计算中方法正确，只是一个笔误导致答案错误可得 6 分。）

     **点评：**本题没有什么技巧，就是用 L'Hospital 法则求函数极限，只不过分子是变上限积分与 $\sqrt x$ 的复合函数。过程中若能采用无穷小替换，则可简化求极限过程。

   - (2) $\displaystyle\lim_{n\to\infty}\sum_{k=1}^n\frac{k}{n^2}\ln\left(1+\frac{k^2}{n^2}\right)$。

     **【解答】** 

     $$
     \begin{aligned}
     \lim_{n\to\infty}\sum_{k=1}^n\frac{k}{n^2}\ln\left(1+\frac{k^2}{n^2}\right)
     &=\lim_{n\to\infty}\frac1n\sum_{k=1}^n\frac kn\ln\left(1+\frac{k^2}{n^2}\right)\\
     &=\int_0^1x\ln(1+x^2)\,\mathrm{d} x&&\text{（5 分）}\\
     &=\ln2-\frac12.&&\text{（3 分）}
     \end{aligned}
     $$

     **点评：**本题核心是看出求和是 $x\ln(1+x^2)$ 的 Riemann 和，因此极限就是该函数的积分。

2. （24 分，每小题 6 分）计算积分

   - (1) $\displaystyle\int_0^{+\infty}\mathrm{e}^{-x}\sin x\,\mathrm{d} x$；

     **【解答】** 分部积分

     $$
     \begin{aligned}
     \int_0^{+\infty}\mathrm{e}^{-x}\sin x\,\mathrm{d} x&=-\mathrm{e}^{-x}\sin x\Big|_0^{+\infty}+\int_0^{+\infty}\mathrm{e}^{-x}\cos x\,\mathrm{d} x\\
     &=-\mathrm{e}^{-x}\cos x\Big|_0^{+\infty}-\int_0^{+\infty}\mathrm{e}^{-x}\sin x\,\mathrm{d} x,
     \end{aligned}
     $$

     $$
     \int_0^{+\infty}\mathrm{e}^{-x}\sin x\,\mathrm{d} x=\frac12.
     $$

   - (2) $\displaystyle\int_{-\infty}^{+\infty}\frac{\,\mathrm{d} x}{(1+x^2)^2}$；

     **【解答】** 考虑对称性并作变换 $x=\tan t$：

     $$
     \begin{aligned}
     \int_{-\infty}^{+\infty}\frac{\,\mathrm{d} x}{(1+x^2)^2}&=2\int_0^{+\infty}\frac{\,\mathrm{d} x}{(1+x^2)^2}=2\int_0^{\frac\pi2}\cos^2t\,\mathrm{d} t\\
     &=\int_0^{\frac\pi2}(1+\cos2t)\,\mathrm{d} t=\frac\pi2.
     \end{aligned}
     $$

     **点评：**本题首先利用对称性，再作积分变换。大凡积分时首先观察对称性、奇偶性以简化积分。

   - (3) $\displaystyle\int_{-\frac\pi2}^{\frac\pi2}\frac{\mathrm{e}^x\cos x}{\mathrm{e}^x+1}\,\mathrm{d} x$；

     **【解答】** 利用对称性

     $$
     \int_{-\frac\pi2}^{\frac\pi2}\frac{\mathrm{e}^x\cos x}{\mathrm{e}^x+1}\,\mathrm{d} x=\int_0^{\frac\pi2}\frac{\mathrm{e}^x\cos x}{\mathrm{e}^x+1}\,\mathrm{d} x+\int_0^{\frac\pi2}\frac{\mathrm{e}^{-x}\cos x}{\mathrm{e}^{-x}+1}\,\mathrm{d} x=\int_0^{\frac\pi2}\cos x\,\mathrm{d} x=1.
     $$

   - (4) $\displaystyle\int_0^{+\infty}\frac{\,\mathrm{d} x}{(1+x^2)(1+x^{2025})}$。

     **【解答】** 将 $[0,+\infty)$ 分解为 $[0,1]$ 和 $[1,+\infty)$ 并对在 $[1,+\infty)$ 上积分换元 $x=\dfrac1t$：

     $$
     \begin{aligned}
     \int_0^{+\infty}\frac{\,\mathrm{d} x}{(1+x^2)(1+x^{2025})}
     &=\int_0^1\frac{\,\mathrm{d} x}{(1+x^2)(1+x^{2025})}+\int_1^{+\infty}\frac{\,\mathrm{d} x}{(1+x^2)(1+x^{2025})}\\
     &=\int_0^1\frac{\,\mathrm{d} x}{(1+x^2)(1+x^{2025})}+\int_0^1\frac{t^{2025} }{(1+t^2)(1+t^{2025})}\,\mathrm{d} t\\
     &=\int_0^1\frac{\,\mathrm{d} x}{1+x^2}=\arctan x\Big|_0^1=\frac\pi4.
     \end{aligned}
     $$

     **点评：**本题首先将积分区间分开，对其中一个做变换，使得两个积分区间一致，虽然是广义积分，但是积分的性质与常义积分是一样的，只要广义积分收敛。利用分拆区间，分别作变换或分别作积分是一种常规方法。

3. （10 分）求解方程 $y''-2y'-3y=-10\cos x$ 满足初值条件 $y(0)=0$，$y'(0)=1$ 的特解。

   **【解答】** 齐次方程 $y''-2y'-3y=0$ 的特征方程为 $\lambda^2-2\lambda-3=0$，因此齐次方程基本解组为 $\mathrm{e}^{3x}$，$\mathrm{e}^{-x}$。（3分）

   为求方程特解，令 $y_0(x)=a\sin x+b\cos x$，其中 $a,b$ 待定。代入方程并比较 $\sin x,\cos x$ 前系数得 $a=1$，$b=2$。（4分）

   因此方程的通解为

   $$
   y(x)=\sin x+2\cos x+C_1\mathrm{e}^{3x}+C_2\mathrm{e}^{-x},
   $$

   由

   $$
   y(0)=2+C_1+C_2=0,\quad y'(0)=1+3C_1-C_2=1
   $$

   解得 $C_1=-\dfrac12$，$C_2=-\dfrac32$，所以满足初始条件的解为

   $$
   y(x)=\sin x+2\cos x-\frac12\mathrm{e}^{3x}-\frac32\mathrm{e}^{-x}.
   $$

   （3分）

   **点评：**本题的关键是求非齐次的特解，求该特解的方法是待定系数法。最后写出非齐次通解，代入初始条件，确定通解中的常数。

4. （10 分）设 $f(x)=\ln^2(1+x)$，求 $f^{(n)}(0)$ $(n\ge0)$。

   **【解答】** $f'(x)=2\dfrac{\ln(1+x)}{1+x}$，分别将 $\ln(1+x)$，$\dfrac{1}{1+x}$ 在 $x=0$ 展开并相乘得

   $$
   f'(x)=2\sum_{n=1}^{\infty}\frac{(-1)^{n-1} }{n}x^n\sum_{n=0}^{\infty}(-1)^nx^n=\sum_{n=1}^{\infty}c_nx^n,\qquad
   f(x)=\sum_{n=1}^{\infty}\frac{c_n}{n+1}x^{n+1},
   $$

   其中

   $$
   c_n=2\sum_{k=1}^n\frac{(-1)^{k-1} }{k}(-1)^{n-k}=2(-1)^{n-1}\sum_{k=1}^n\frac1k.
   $$

   因此 $f(0)=0$，$f'(0)=0$，（2分）

   $$
   f^{(n)}(0)=(n-1)!\,c_{n-1}=2(n-1)!(-1)^n\sum_{k=1}^{n-1}\frac1k,\quad(n>1).
   $$

   （8分）

   **点评：**也可以对 $(1+x)f'(x)=2\ln(1+x)$ 继续求导，令 $x=0$，给出 $f^{(n)}(0)$ 的递推关系式。

5. （10 分）求 $\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1} }{n(2n-1)}x^{2n}$ 的收敛区域以及和函数。

   **【解答】** 

   $$
   \left|\frac{(-1)^n}{(n+1)(2n+1)}x^{2n+2}\right|\bigg/\left|\frac{(-1)^{n-1} }{n(2n-1)}x^{2n}\right|=\frac{n(2n-1)}{(n+1)(2n+1)}x^2\to x^2,
   $$

   因此收敛半径 $R=1$，当 $x=\pm1$ 时，显然绝对收敛，因此收敛区域为 $[-1,1]$。（4分）

   记 $S(x)=\displaystyle\sum_{n=1}^{+\infty}\frac{(-1)^{n-1} }{n(2n-1)}x^{2n}$，则 $S'(x)=2\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1} }{2n-1}x^{2n-1}=2\arctan x$，如果看不出来，也可继续求导

   $$
   S''(x)=2\sum_{n=1}^{+\infty}(-1)^{n-1}x^{2n-2}=2\sum_{n=1}^{+\infty}(-x^2)^{n-1}=\frac{2}{1+x^2},
   $$

   在 $[0,x]$ $(|x|\le1)$ 上积分并注意到 $S(0)=0$，$S'(0)=0$，因此

   $$
   S'(x)=2\int_0^x\frac{\,\mathrm{d} t}{1+t^2}=2\arctan x,
   $$

   $$
   S(x)=\int_0^x2\arctan t\,\mathrm{d} t=2x\arctan x-2\int_0^x\frac{t}{1+t^2}\,\mathrm{d} t=2x\arctan x-\ln(1+x^2).
   $$

   因和函数在 $[-1,1]$ 上连续，所以

   $$
   \sum_{n=1}^{+\infty}\frac{(-1)^{n-1} }{n(2n-1)}x^{2n}=2x\arctan x-\ln(1+x^2),\quad x\in[-1,1].
   $$

   （6分）

6. （10 分）讨论级数 $\displaystyle\sum_{n=1}^{\infty}\ln\left(1+\frac{1}{1+n^2x}\right)$ 在 $(0,1)$ 上的收敛性、一致收敛性及和函数的连续性。

   **【解答】** （注：评分版参考解答中本题标为 8 分，下列评分标记按 8 分计。）

   这是正项级数。因为 $\ln\left(1+\frac{1}{1+n^2x}\right)<\frac{1}{1+n^2x}<\frac{1}{n^2x}$ $(x>0)$，故，由 $\sum\limits_{n=1}^{\infty}\dfrac{1}{n^2}$ 收敛，可知原级数在 $(0,1)$ 收敛。（3分）

   因为

   $$
   \sup_{0<x<1}\ln\left(1+\frac{1}{1+n^2x}\right)=\ln2\not\to0\ (n\to\infty),
   $$

   所以原级数在 $(0,1)$ 上不一致收敛。（3分）

   对任意 $\delta\in(0,1)$，

   $$
   \ln\left(1+\frac{1}{1+n^2x}\right)<\frac{1}{1+n^2\delta}<\frac{1}{n^2\delta}\quad(x\in[\delta,1)).
   $$

   由 Weierstrass 判别法可知，原级数在 $[\delta,1)$ 上一致收敛。级数的通项在该区间上连续，故，原级数的和函数在该区间上也连续。于是，原级数的和函数在 $(0,1)$ 上连续。（2分）

   **点评版解答：**对 $x\in(0,1)$，$\ln\left(1+\dfrac{1}{1+n^2x}\right)\sim\dfrac{1}{1+n^2x}\sim\dfrac{1}{n^2x}$，因此收敛。对任意的 $\delta>0$，当 $x\in[\delta,1)$ 时，$0<\ln\left(1+\dfrac{1}{1+n^2x}\right)<\dfrac{1}{1+n^2x}<\dfrac{1}{n^2\delta}$，因此内闭一致收敛，因此在 $(0,1)$ 上连续。

   **点评：**本题关键是证明内闭一致收敛性。证明内闭一致收敛时，采用 Weierstrass 方法。

7. （12 分，每小题 6 分）设 $\displaystyle u_n=\int_0^1\frac{\,\mathrm{d} x}{(1+\sin x)^n}$ $(n\ge1)$，

   - (1) 证明数列 $\{u_n\}$ 收敛，并求极限 $\lim\limits_{n\to\infty}u_n$。

     **【解答】** （注：评分版参考解答中本题标为“10 分，每小题 5 分”，小题编号为 (i)(ii)。）

     由 $\frac2\pi x\leqslant\sin x$ $\left(0\leqslant x\leqslant\frac\pi2\right)$，可知 $n\geqslant2$ 时，

     $$
     0\leqslant u_n=\int_0^1\frac{1}{(1+\sin x)^n}\,\mathrm{d} x\leqslant\int_0^1\frac{1}{(1+\frac2\pi x)^n}\,\mathrm{d} x=\frac{1}{n-1}\cdot\frac\pi2.
     $$

     故，$\lim\limits_{n\to\infty}u_n=0$。

     **点评版解答：**对任意的 $1>\varepsilon>0$，取 $a=\dfrac\varepsilon2$，则

     $$
     u_n=\int_0^a\frac{\,\mathrm{d} x}{(1+\sin x)^n}+\int_a^1\frac{\,\mathrm{d} x}{(1+\sin x)^n},
     $$

     其中

     $$
     \int_0^a\frac{\,\mathrm{d} x}{(1+\sin x)^n}<a=\frac\varepsilon2\ (n\ge1),
     $$

     当 $x\in[a,1]$ 时 $1+\sin x\ge1+\sin a$，所以

     $$
     0<\int_a^1\frac{\,\mathrm{d} x}{(1+\sin x)^n}\le\int_a^1\frac{\,\mathrm{d} x}{(1+\sin a)^n}=\frac{1-a}{(1+\sin a)^n}\to0\ (n\to\infty),
     $$

     所以存在 $N>0$，当 $n>N$ 时

     $$
     0<\int_a^1\frac{\,\mathrm{d} x}{(1+\sin x)^n}\le\frac\varepsilon2,
     $$

     即当 $n>N$ 时 $0<u_n<\varepsilon$，$\lim\limits_{n\to\infty}u_n=0$。也可直接利用不等式 $\sin x\ge\dfrac2\pi x$，因此

     $$
     0<u_n=\int_0^1\frac{\,\mathrm{d} x}{(1+\sin x)^n}\le\int_0^1\frac{\,\mathrm{d} x}{(1+\frac2\pi x)^n}=\frac{1}{n-1}\frac\pi2\to0.
     $$

   - (2) 证明级数 $\displaystyle\sum_{n=1}^{\infty}(-1)^nu_n$ 条件收敛。

     **【解答】** 显然 $\{u_n\}$ 是单调递减的，因此由 Lebniz（原文如此）定理知 $\sum\limits_{n=1}^{\infty}(-1)^{n-1}u_n$ 收敛。再根据 $\sin x\leqslant x$ $\left(0\leqslant x\leqslant\frac\pi2\right)$，得

     $$
     u_n=\int_0^1\frac{1}{(1+\sin x)^n}\,\mathrm{d} x\geqslant\int_0^1\frac{1}{(1+x)^n}\,\mathrm{d} x=\frac{1}{n-1}\left(1-\frac{1}{2^{n-1} }\right).
     $$

     由 $\sum\limits_{n=1}^{\infty}\dfrac{1}{(n-1)2^{n-1} }$ 收敛，$\sum\limits_{n=1}^{\infty}\dfrac{1}{n-1}$ 发散，可得 $\sum\limits_{n=1}^{\infty}u_n$ 发散。故，级数 $\sum\limits_{n=1}^{\infty}(-1)^{n-1}u_n$ 条件收敛。

     **点评版解答：**对 $x\in[0,1]$，$(1+\sin x)^n<(1+\sin x)^{n+1}$，因此 $u_n$ 递减，级数 $\sum\limits_{n=1}^{\infty}(-1)^nu_n$ 收敛。再由 $1+\sin x\le1+x$ $(x\in[0,1])$，所以

     $$
     u_n\ge\int_0^1\frac{\,\mathrm{d} x}{(1+x)^n}=\frac{1}{n-1}\left(1-\frac{1}{2^{n-1} }\right),
     $$

     其中 $\sum\limits_{n=2}^{\infty}\dfrac{1}{n-1}$ 发散，$\sum\limits_{n=2}^{\infty}\dfrac{1}{(n-1)2^{n-1} }$ 收敛，所以 $\sum\limits_{n=2}^{\infty}\dfrac{1}{n-1}\left(1-\dfrac{1}{2^{n-1} }\right)$ 发散，推出 $\sum\limits_{n=1}^{\infty}u_n$ 发散，因此 $\sum\limits_{n=1}^{\infty}(-1)^nu_n$ 条件收敛。

     **点评：**要证明级数条件收敛，就是要证明技术（原文如此，应为“级数”）本身收敛，但通项取绝对值后发散。所以难点在证明 $\sum\limits_{n=1}^{\infty}|(-1)^nu_n|=\sum\limits_{n=1}^{\infty}u_n$ 发散。

8. （8 分，每小题 4 分）

   - (1) 设 $0<\alpha<1$，$f(x)$ 在 $[1,+\infty)$ 上非负、连续，且

     $$
     f(x)\le\alpha+\int_1^x\left(\frac{f(t)}{t}\right)^2\,\mathrm{d} t\quad(x\ge1),
     $$

     求证：$f(x)\le\dfrac{\alpha}{1-\alpha}$ $(x\ge1)$。

     **【解答】** （注：评分版参考解答中本题标为“12 分，每小题 6 分”，下列评分标记按每小题 6 分计。）

     设 $F(x)=\alpha+\displaystyle\int_1^x\left(\frac{f(t)}{t}\right)^2\,\mathrm{d} t$，则 $F(x)$ 可导，$F(1)=\alpha$，$f(x)\le F(x)$ $(x\ge1)$，

     $$
     F'(x)=\left(\frac{f(x)}{x}\right)^2\le\left(\frac{F(x)}{x}\right)^2.
     $$

     （2分）

     $$
     \frac{F'(x)}{F^2(x)}\le\frac{1}{x^2}\Longrightarrow\frac1\alpha-\frac{1}{F(x)}\le1-\frac1x,
     $$

     $$
     \Longrightarrow f(x)\le F(x)<\frac{1}{\frac1\alpha-1+\frac1x}<\frac{\alpha}{1-\alpha}\quad(x\ge1).
     $$

     （4分）

     **点评：**虽然 $f(x)$ 并不一定可导，但是连续，所以右边记为 $F(x)$ 是可导的（连续函数的变上限积分），因此重点放在 $F(x)$ 上，通过解方程给出

     $$
     f(x)\le F(x)<\frac{\alpha}{1-\alpha}\quad(x\ge1).
     $$

   - (2) 设 $\alpha>0$，$f(x)$ 在 $[0,1]$ 上单调增。求证

     $$
     \int_0^1(1-x)^\alpha f(x)\,\mathrm{d} x\le\alpha\int_0^1(1-x)^{\alpha-1}xf(x)\,\mathrm{d} x.
     $$

     **【解答】** **证法 1**

     $$
     \begin{aligned}
     &\int_0^1(1-x)^\alpha f(x)\,\mathrm{d} x-\alpha\int_0^1(1-x)^{\alpha-1}xf(x)\,\mathrm{d} x\\
     ={}&\int_0^1(1-x)^{\alpha-1}[1-(\alpha+1)x]f(x)\,\mathrm{d} x\\
     ={}&\int_0^{\frac{1}{1+\alpha} }(1-x)^{\alpha-1}[1-(\alpha+1)x]f(x)\,\mathrm{d} x+\int_{\frac{1}{1+\alpha} }^1(1-x)^{\alpha-1}[1-(\alpha+1)x]f(x)\,\mathrm{d} x\\
     \le{}&\int_0^{\frac{1}{1+\alpha} }(1-x)^{\alpha-1}[1-(\alpha+1)x]f\left(\frac{1}{1+\alpha}\right)\,\mathrm{d} x+\int_{\frac{1}{1+\alpha} }^1(1-x)^{\alpha-1}[1-(\alpha+1)x]f\left(\frac{1}{1+\alpha}\right)\,\mathrm{d} x\\
     ={}&f\left(\frac{1}{1+\alpha}\right)\int_0^1(1-x)^{\alpha-1}[1-(\alpha+1)x]\,\mathrm{d} x\\
     ={}&f\left(\frac{1}{1+\alpha}\right)\int_0^1\bigl(x(1-x)^\alpha\bigr)'\,\mathrm{d} x=0.
     \end{aligned}
     $$

     **点评：**本题左边减右边，出现一个因子 $1-(\alpha+1)x$，因此将积分分为两个区间 $\left[0,\frac{1}{1+\alpha}\right]$ 和 $\left[\frac{1}{1+\alpha},1\right]$。在 $\left[0,\frac{1}{1+\alpha}\right]$ 上，$1-(\alpha+1)x>0$，$f(x)<f\left(\frac{1}{1+\alpha}\right)$，在 $\left[\frac{1}{1+\alpha},1\right]$ 上，$1-(\alpha+1)x<0$，$f(x)>f\left(\frac{1}{1+\alpha}\right)$。因此就可推出结果。

     **证法 2**  结论推广为：

     设 $\varphi(x)$ 在 $[a,b]$ 上连续可导，$\varphi'(x)\leqslant0$，$\varphi(b)=0$。又设 $f(x)$ 在 $[a,b]$ 单调递增。求证：

     $$
     \int_a^b\varphi(x)f(x)\,\mathrm{d} x\leqslant\int_a^b(a-x)\varphi'(x)f(x)\,\mathrm{d} x.\tag{1}
     $$

     **证明**  (i) 先证当 $f$ 是单调递增的连续函数时，(1) 式成立。此时 $\int_a^xf(t)\,\mathrm{d} t$ 是 $f$ 的原函数，且 $\int_a^xf(t)\,\mathrm{d} t\leqslant(x-a)f(x)$。由分部积分法

     $$
     \begin{aligned}
     \int_a^b\varphi(x)f(x)\,\mathrm{d} x&=\varphi(x)\int_a^xf(t)\,\mathrm{d} t\bigg|_a^b-\int_a^b\varphi'(x)\left(\int_a^xf(t)\,\mathrm{d} t\right)\,\mathrm{d} x\\
     &=-\int_a^b\varphi'(x)\left(\int_a^xf(t)\,\mathrm{d} t\right)\,\mathrm{d} x\leqslant-\int_a^b(x-a)\varphi'(x)f(x)\,\mathrm{d} x.
     \end{aligned}
     $$

     （3分）

     (ii) 再证当 $f$ 是一般的单调递增函数时，(1) 也成立。若 (1) 不成立，则

     $$
     \varepsilon:=\int_a^b\varphi(x)f(x)\,\mathrm{d} x+\int_a^b(x-a)\varphi'(x)f(x)\,\mathrm{d} x=\int_a^b[(x-a)\varphi(x)]'f(x)\,\mathrm{d} x>0.
     $$

     取 $M>0$ 使得 $\bigl|[(x-a)\varphi(x)]'\bigr|\leqslant M$。因为 $f$ 在 $[a,b]$ 上可积且递增，所以存在 $[a,b]$ 上单调递增的连续函数 $g(x)$ 使得

     $$
     \int_a^b|f(x)-g(x)|\,\mathrm{d} x<\frac{\varepsilon}{M}.
     $$

     由 (i) 中所证 (1) 式对单调递增的连续函数 $f$ 成立。故，有

     $$
     \int_a^b[(x-a)\varphi(x)]'g(x)\,\mathrm{d} x\leqslant0.
     $$

     因而

     $$
     \begin{aligned}
     \varepsilon&\leqslant\int_a^b[(x-a)\varphi(x)]'f(x)\,\mathrm{d} x-\int_a^b[(x-a)\varphi(x)]'g(x)\,\mathrm{d} x\\
     &=\int_a^b[(x-a)\varphi(x)]'(f(x)-g(x))\,\mathrm{d} x\\
     &\leqslant M\int_a^b|f(x)-g(x)|\,\mathrm{d} x\\
     &<M\cdot\frac{\varepsilon}{M}=\varepsilon.
     \end{aligned}
     $$

     这是矛盾！于是，结论得证。（3分）

     （注：取 $a=0$，$b=1$，$\varphi(x)=(1-x)^\alpha$ 即得原题；当 $0<\alpha<1$ 时 $\varphi$ 在 $x=1$ 处不可导，可先对 $\varphi_\eta(x)=(1-x+\eta)^\alpha-\eta^\alpha$ $(\eta>0)$ 应用上述结论，再令 $\eta\to0^+$ 取极限。）
