---
title: "第 11 届全国大学生数学竞赛初赛（非数学类）试卷及参考解答"
---

# 第 11 届全国大学生数学竞赛初赛（非数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-11-prelim-nonmath) / [答案](/math/cmc/cmc-11-prelim-nonmath-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-11-prelim-nonmath-with-answers.pdf) · [⬇️ 下载 PDF（92 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-11-prelim-nonmath-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-11-prelim-nonmath/cmc-11-prelim-nonmath.tex) · [🗂️ 原合集（第 28 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 210-213 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、填空题（本题满分 30 分，共 5 小题，每小题 6 分）

- (1) $\displaystyle\lim_{x\to0}\frac{\ln\left(\mathrm{e}^{\sin x}+\sqrt[3]{1-\cos x}\right)-\sin x}{\arctan\left(4\sqrt[3]{1-\cos x}\right)}=$ ______ .

  **【解答】** 答案：$\dfrac{1}{4}$.

  解：

  $$
  \begin{aligned}
  &\lim_{x\to0}\frac{\ln\left(\mathrm{e}^{\sin x}+\sqrt[3]{1-\cos x}\right)-\sin x}{\arctan\left(4\sqrt[3]{1-\cos x}\right)}
  =\lim_{x\to0}\frac{\left(\mathrm{e}^{\sin x}-1\right)+\sqrt[3]{1-\cos x} }{4\sqrt[3]{1-\cos x} }-\lim_{x\to0}\frac{\sin x}{4\sqrt[3]{1-\cos x} }\\
  ={}&\lim_{x\to0}\frac{\left(\mathrm{e}^{\sin x}-1\right)}{4\left(\dfrac{x^2}{2}\right)^{1/3} }+\frac{1}{4}-\lim_{x\to0}\frac{\sin x}{4\left(\dfrac{x^2}{2}\right)^{1/3} }=\frac{1}{4}.
  \end{aligned}
  $$

- (2) 设隐函数 $y=y(x)$ 由方程 $y^2(x-y)=x^2$ 所确定，则 $\displaystyle\int\frac{\mathrm{d}x}{y^2}=$ ______ .

  **【解答】** 答案：$\dfrac{3y}{x}-2\ln\left|\dfrac{y}{x}\right|+C$.

  解：令 $y=tx$，则 $x=\dfrac{1}{t^2(1-t)}$，$y=\dfrac{1}{t(1-t)}$，$\mathrm{d}x=\dfrac{-2+3t}{t^3(1-t)^2}\,\mathrm{d} t$，这样，

  $$
  \int\frac{\mathrm{d}x}{y^2}=\int\frac{-2+3t}{t}\,\mathrm{d} t=3t-2\ln|t|+C=\frac{3y}{x}-2\ln\left|\frac{y}{x}\right|+C.
  $$

- (3) 定积分 $\displaystyle\int_0^{\frac{\pi}{2} }\frac{\mathrm{e}^x(1+\sin x)}{1+\cos x}\,\mathrm{d} x=$ ______ .

  **【解答】** 答案：$\mathrm{e}^{\frac{\pi}{2} }$.

  解：

  $$
  \begin{aligned}
  \int_0^{\frac{\pi}{2} }\frac{\mathrm{e}^x(1+\sin x)}{1+\cos x}\,\mathrm{d} x
  &=\int_0^{\frac{\pi}{2} }\frac{\mathrm{e}^x}{1+\cos x}\,\mathrm{d} x+\int_0^{\frac{\pi}{2} }\frac{\sin x}{1+\cos x}\,\mathrm{d}\mathrm{e}^x\\
  &=\int_0^{\frac{\pi}{2} }\frac{\mathrm{e}^x}{1+\cos x}\,\mathrm{d} x+\left.\frac{\sin x\,\mathrm{e}^x}{1+\cos x}\right|_0^{\frac{\pi}{2} }-\int_0^{\frac{\pi}{2} }\mathrm{e}^x\,\frac{\cos x(1+\cos x)+\sin^2x}{(1+\cos x)^2}\,\mathrm{d} x\\
  &=\int_0^{\frac{\pi}{2} }\frac{\mathrm{e}^x}{1+\cos x}\,\mathrm{d} x+\left.\frac{\sin x\,\mathrm{e}^x}{1+\cos x}\right|_0^{\frac{\pi}{2} }-\int_0^{\frac{\pi}{2} }\frac{\mathrm{e}^x}{1+\cos x}\,\mathrm{d} x=\mathrm{e}^{\frac{\pi}{2} }.
  \end{aligned}
  $$

- (4) 已知 $\mathrm{d}u(x,y)=\dfrac{y\,\mathrm{d} x-x\,\mathrm{d} y}{3x^2-2xy+3y^2}$，则 $u(x,y)=$ ______ .

  **【解答】** 答案：$u(x,y)=\dfrac{1}{2\sqrt{2} }\arctan\dfrac{3}{2\sqrt{2} }\left(\dfrac{x}{y}-\dfrac{1}{3}\right)+C$.

  解：

  $$
  \mathrm{d}u(x,y)=\frac{y\,\mathrm{d} x-x\,\mathrm{d} y}{3x^2-2xy+3y^2}=\frac{\mathrm{d}\left(\dfrac{x}{y}\right)}{3\left(\dfrac{x}{y}\right)^2-\dfrac{2x}{y}+3}=\frac{1}{2\sqrt{2} }\,\mathrm{d}\arctan\frac{3}{2\sqrt{2} }\left(\frac{x}{y}-\frac{1}{3}\right).
  $$

  所以，$u(x,y)=\dfrac{1}{2\sqrt{2} }\arctan\dfrac{3}{2\sqrt{2} }\left(\dfrac{x}{y}-\dfrac{1}{3}\right)+C$.

- (5) 设 $a,b,c,\mu>0$，曲面 $xyz=\mu$ 与曲面 $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}+\dfrac{z^2}{c^2}=1$ 相切，则 $\mu=$ ______ .

  **【解答】** 答案：$\mu=\dfrac{abc}{3\sqrt{3} }$.

  解：根据题意有：$yz=\dfrac{2x}{a^2}\lambda$，$xz=\dfrac{2y}{b^2}\lambda$，$xy=\dfrac{2z}{c^2}\lambda$，以及

  $$
  \mu=2\lambda\frac{x^2}{a^2},\quad \mu=2\lambda\frac{y^2}{b^2},\quad \mu=2\lambda\frac{z^2}{c^2},
  $$

  从而得：$\mu=\dfrac{8\lambda^3}{a^2b^2c^2}$，$3\mu=2\lambda$，联立解得：$\mu=\dfrac{abc}{3\sqrt{3} }$.

## 二、（本题满分 14 分）

计算三重积分 $\displaystyle\iiint_{\Omega}\frac{xyz}{x^2+y^2}\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z$，其中 $\Omega$ 是由曲面 $\left(x^2+y^2+z^2\right)^2=2xy$ 围成的区域在第一卦限部分.

**【解答】** 解：采用“球面坐标”计算，并利用对称性，得

$$
\begin{aligned}
I&=2\int_0^{\frac{\pi}{4} }\mathrm{d}\theta\int_0^{\frac{\pi}{2} }\mathrm{d}\varphi\int_0^{\sqrt{2}\sin\varphi\sqrt{\sin\theta\cos\theta} }\frac{\rho^3\sin^2\varphi\cos\theta\sin\theta\cos\varphi}{\rho^2\sin^2\varphi}\,\rho^2\sin\varphi\,\mathrm{d}\rho \ptstag{5}\\
&=2\int_0^{\frac{\pi}{4} }\sin\theta\cos\theta\,\mathrm{d}\theta\int_0^{\frac{\pi}{2} }\sin\varphi\cos\varphi\,\mathrm{d}\varphi\int_0^{\sqrt{2}\sin\varphi\sqrt{\sin\theta\cos\theta} }\rho^3\,\mathrm{d}\rho\\
&=2\int_0^{\frac{\pi}{4} }\sin^3\theta\cos^3\theta\,\mathrm{d}\theta\int_0^{\frac{\pi}{2} }\sin^5\varphi\cos\varphi\,\mathrm{d}\varphi \ptstag{10}\\
&=\frac{1}{4}\int_0^{\frac{\pi}{4} }\sin^32\theta\,\mathrm{d}\theta\int_0^{\frac{\pi}{2} }\sin^5\varphi\,\mathrm{d}(\sin\varphi)\\
&=\frac{1}{48}\int_0^{\frac{\pi}{2} }\sin^3t\,\mathrm{d} t=\frac{1}{48}\cdot\frac{2}{3}=\frac{1}{72}. \ptstag{14}
\end{aligned}
$$

## 三、（本题满分 14 分）

设 $f(x)$ 在 $[0,+\infty)$ 上可微，$f(0)=0$，且存在常数 $A>0$，使得 $|f'(x)|\leq A|f(x)|$ 在 $[0,+\infty)$ 上成立，试证明在 $(0,+\infty)$ 上有 $f(x)\equiv0$.

**【解答】** 证明：设 $x_0\in\left[0,\dfrac{1}{2A}\right]$，使得 $|f(x_0)|=\max\left\{|f(x)|\,\middle|\,x\in\left[0,\dfrac{1}{2A}\right]\right\}$，5

$$
|f(x_0)|=|f(0)+f'(\xi)x_0|\leq A|f(x_0)|\frac{1}{2A}=\frac{1}{2}|f(x_0)|,\quad\text{只有 } |f(x_0)|=0.
$$

故当 $x\in\left[0,\dfrac{1}{2A}\right]$ 时，$f(x)\equiv0$.12

递推可得，对所有的 $x\in\left[\dfrac{k-1}{2A},\dfrac{k}{2A}\right]$，$k=1,2,\cdots\cdots$，均有 $f(x)\equiv0$.14

## 四、（本题满分 14 分）

计算积分 $\displaystyle I=\int_0^{2\pi}\mathrm{d}\phi\int_0^{\pi}\mathrm{e}^{\sin\theta(\cos\phi-\sin\phi)}\sin\theta\,\mathrm{d}\theta$.

**【解答】** 解：设球面 $\Sigma:x^2+y^2+z^2=1$，由球面参数方程

$$
x=\sin\theta\cos\phi,\quad y=\sin\theta\sin\phi,\quad z=\cos\theta
$$

知 $\mathrm{d}S=\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\phi$，所以，所求积分可化为第一型曲面积分

$$
I=\iint_{\Sigma}\mathrm{e}^{x-y}\,\mathrm{d} S. \ptstag{4}
$$

设平面 $P_t$：$\dfrac{x-y}{\sqrt{2} }=t$，$-1\leq t\leq1$，其中 $t$ 为平面 $P_t$ 被球面截下部分中心到原点距离. 用平面 $P_t$ 分割球面 $\Sigma$，球面在平面 $P_t,P_{t+\mathrm{d}t}$ 之间的部分形如圆台外表面状，记为 $\Sigma_{t,\mathrm{d}t}$. 被积函数在其上为 $\mathrm{e}^{x-y}=\mathrm{e}^{\sqrt{2}t}$.8

由于 $\Sigma_{t,\mathrm{d}t}$ 半径为 $r_t=\sqrt{1-t^2}$，半径的增长率为 $\mathrm{d}\sqrt{1-t^2}=\dfrac{-t\,\mathrm{d} t}{\sqrt{1-t^2} }$ 就是 $\Sigma_{t,\mathrm{d}t}$ 上下底半径之差. 记圆台外表面斜高为 $h_t$，则由微元法知 $\mathrm{d}t^2+\left(\mathrm{d}\sqrt{1-t^2}\right)^2=h_t^2$，得到 $h_t=\dfrac{\mathrm{d}t}{\sqrt{1-t^2} }$，所以 $\Sigma_{t,\mathrm{d}t}$ 的面积为 $\mathrm{d}S=2\pi r_th_t=2\pi\,\mathrm{d} t$，12

$$
I=\int_{-1}^{1}\mathrm{e}^{\sqrt{2}t}\,2\pi\,\mathrm{d} t=\left.\frac{2\pi}{\sqrt{2} }\mathrm{e}^{\sqrt{2}t}\right|_{-1}^{1}=\sqrt{2}\pi\left(\mathrm{e}^{\sqrt{2} }-\mathrm{e}^{-\sqrt{2} }\right). \ptstag{14}
$$

## 五、（本题满分 14 分）

设 $f(x)$ 是仅有正实根的多项式函数，满足 $\dfrac{f'(x)}{f(x)}=-\displaystyle\sum_{n=0}^{+\infty}c_nx^n$，证明：$c_n>0\ (n\geq0)$，极限 $\displaystyle\lim_{n\to+\infty}\frac{1}{\sqrt[n]{c_n} }$ 存在，且等于 $f(x)$ 的最小根.

**【解答】** 证明：由 $f(x)$ 为仅有正实根的多项式，不妨设 $f(x)$ 的全部根为 $0<a_1<a_2<\cdots<a_k$，这样，

$$
f(x)=A(x-a_1)^{r_1}\cdots(x-a_k)^{r_k},
$$

其中 $r_i$ 为对应根 $a_i$ 的重数（$i=1,\cdots,k,\ r_k\geq1$）.2

$$
f'(x)=Ar_1(x-a_1)^{r_1-1}\cdots(x-a_k)^{r_k}+\cdots+Ar_k(x-a_1)^{r_1}\cdots(x-a_k)^{r_k-1},
$$

所以，$f'(x)=f(x)\left(\dfrac{r_1}{x-a_1}+\cdots+\dfrac{r_k}{x-a_k}\right)$，从而，

$$
-\frac{f'(x)}{f(x)}=\frac{r_1}{a_1}\cdot\frac{1}{1-\frac{x}{a_1} }+\cdots+\frac{r_k}{a_k}\cdot\frac{1}{1-\frac{x}{a_k} }. \ptstag{6}
$$

若 $|x|<a_1$，则

$$
-\frac{f'(x)}{f(x)}=\frac{r_1}{a_1}\cdot\sum_{n=0}^{\infty}\left(\frac{x}{a_1}\right)^n+\cdots+\frac{r_k}{a_k}\cdot\sum_{n=0}^{\infty}\left(\frac{x}{a_k}\right)^n=\sum_{n=0}^{\infty}\left(\frac{r_1}{a_1^{\,n+1} }+\cdots+\frac{r_k}{a_k^{\,n+1} }\right)x^n.
$$

而 $-\dfrac{f'(x)}{f(x)}=\displaystyle\sum_{n=0}^{\infty}c_nx^n$，由幂级数的唯一性知

$$
\begin{aligned}
c_n&=\frac{r_1}{a_1^{\,n+1} }+\cdots+\frac{r_k}{a_k^{\,n+1} }>0, \ptstag{9}\\
\frac{c_n}{c_{n+1} }&=\frac{\dfrac{r_1}{a_1^{\,n+1} }+\cdots+\dfrac{r_k}{a_k^{\,n+1} } }{\dfrac{r_1}{a_1^{\,n+2} }+\cdots+\dfrac{r_k}{a_k^{\,n+2} } }=a_1\cdot\frac{r_1+\cdots+\left(\dfrac{a_1}{a_k}\right)^{n+1}r_k}{r_1+\cdots+\left(\dfrac{a_1}{a_k}\right)^{n+2}r_k}.
\end{aligned}
$$

$$
\lim_{n\to\infty}\frac{c_n}{c_{n+1} }=a_1\cdot\frac{r_1+0+\cdots+0}{r_1+0+\cdots+0}=a_1>0,\qquad \lim_{n\to\infty}\frac{c_{n+1} }{c_n}=\frac{1}{a_1}, \ptstag{12}
$$

$$
\begin{gathered}
\lim_{n\to\infty}\frac{1}{n}\cdot\left(\ln\frac{c_2}{c_1}+\cdots+\ln\frac{c_{n+1} }{c_n}\right)=\ln\frac{1}{a_1},\\
\sqrt[n]{c_n}=\mathrm{e}^{\frac{\ln c_n}{n} }=\mathrm{e}^{\frac{\ln c_1}{n}+\frac{1}{n}\left(\ln\frac{c_2}{c_1}+\cdots+\ln\frac{c_{n+1} }{c_n}\right)}\to\mathrm{e}^{\ln\frac{1}{a_1} }=\frac{1}{a_1}.
\end{gathered}
$$

从而，$\displaystyle\lim_{n\to\infty}\frac{1}{\sqrt[n]{c_n} }=a_1$，即 $f(x)$ 的最小正根.14

## 六、（本题满分 14 分）

设 $f(x)$ 在 $[0,+\infty)$ 上具有连续导数，满足

$$
3\left[3+f^2(x)\right]f'(x)=2\left[1+f^2(x)\right]^2\mathrm{e}^{-x^2},
$$

且 $f(0)\leq1$. 证明：存在常数 $M>0$，使得 $x\in[0,+\infty)$ 时，恒有 $|f(x)|\leq M$.

**【解答】** 证明：由于 $f'(x)>0$，所以 $f(x)$ 是 $[0,+\infty)$ 上的严格增函数，故 $\displaystyle\lim_{x\to+\infty}f(x)=L$（有限或为 $+\infty$）. 下面证明 $L\neq+\infty$.2

记 $y=f(x)$，将所给等式分离变量并积分得 $\displaystyle\int\frac{3+y^2}{(1+y^2)^2}\,\mathrm{d} y=\frac{2}{3}\int\mathrm{e}^{-x^2}\,\mathrm{d} x$，即

$$
\frac{y}{1+y^2}+2\arctan y=\frac{2}{3}\int_0^x\mathrm{e}^{-t^2}\,\mathrm{d} t+C, \ptstag{6}
$$

其中 $C=\dfrac{f(0)}{1+f^2(0)}+2\arctan f(0)$.8

若 $L=+\infty$，则对上式取极限 $x\to+\infty$，并利用 $\displaystyle\int_0^{+\infty}\mathrm{e}^{-t^2}\,\mathrm{d} t=\frac{\sqrt{\pi} }{2}$，得 $C=\pi-\dfrac{\sqrt{\pi} }{3}$.10

另一方面，令 $g(u)=\dfrac{u}{1+u^2}+2\arctan u$，则 $g'(u)=\dfrac{3+u^2}{(1+u^2)^2}>0$，所以函数 $g(u)$ 在 $(-\infty,+\infty)$ 上严格单调增加. 因此，当 $f(0)\leq1$ 时，$C=g(f(0))\leq g(1)=\dfrac{1+\pi}{2}$，但 $C>\dfrac{2\pi-\sqrt{\pi} }{2}>\dfrac{1+\pi}{2}$，矛盾，这就证明了 $\displaystyle\lim_{x\to+\infty}f(x)=L$ 为有限数.

最后，取 $M=\max\{|f(0)|,|L|\}$，则 $|f(x)|\leq M$，$\forall x\in[0,+\infty)$.14
