---
title: "2022 年春季学期信号与系统期末试卷及参考解答"
---

# 2022 年春季学期信号与系统期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/cs/signals-and-systems/2022-spring-final) / [答案](/cs/signals-and-systems/2022-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2022-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（99 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2022-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2022-spring-final/2022-spring-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2022-spring-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2022-spring-final-2.pdf)

</div>

1. 计算下列各小题：（每小题 6 分、共 48 分）

   1. 已知连续时间函数 $x(t)=1$，离散时间序列 $x[n]=1$，试分别求其傅里叶变换的像函数。

      **【解答】** 

      $$
      x(t)=1\longleftrightarrow 2\pi\delta(\omega),\qquad
      x[n]=1\longleftrightarrow 2\pi\sum_{l=-\infty}^{\infty}\delta(\Omega-2\pi l)
      $$

   2. 求 $\dfrac{1}{2}[1+(-1)^n]u[n]$ 的 $Z$ 变换

      **【解答】** 

      $$
      x[n]=\frac12[1+(-1)^n]u[n]=\begin{cases}0, & n=1,3,5,\cdots\\ 1, & n=0,2,4,\cdots\\ 0, & n\leq -1\end{cases}
      $$

      $$
      \therefore\ X(z)=\sum_{n=-\infty}^{+\infty}x[n]z^{-n}=z^0+z^{-2}+z^{-4}+\cdots=\frac{1}{1-z^{-2} },\quad |z|>1
      $$

   3. 已知一个 4 点序列 $x[n]$ 的值分别为 1，0，2，$-2$，试求其 4 点的 DFT 系数 $X[k]$

      **【解答】** $M=4$，$\Omega_0=\dfrac{\pi}{2}$，由 $X[k]=\displaystyle\sum_{n=0}^{3}x[n]e^{-jkn\Omega_0}$

      $$
      \Rightarrow\
      \begin{aligned}
      X[0]&=\sum_{n=0}^{3}x[n]=1\\
      X[1]&=1-2-2j=-1-2j\\
      X[2]&=1+2+2=5\\
      X[3]&=1-2+2j=-1+2j
      \end{aligned}
      $$

   4. 求信号 $x(t)=\sin(\pi t)\sin(2\pi t)\big/(\pi t)^2$ 的频谱密度函数 $X(\omega)$ 表达式并画出图形，再给出对信号 $x(t)$ 进行采样时不发生频谱混叠的最低采样频率 $\omega_s$。

      **【解答】** 

      $$
      \frac{\sin\pi t\sin 2\pi t}{(\pi t)^2}=\frac{\sin\pi t}{\pi t}\cdot\frac{\sin 2\pi t}{\pi t}
      $$

      $$
      \frac{1}{2\pi}\int_{-2\pi}^{2\pi}e^{j\omega t}\,\mathrm{d}\omega=\frac{1}{2\pi}\left.\frac{e^{j\omega t} }{jt}\right|_{-2\pi}^{2\pi}=\frac{2j\sin 2\pi t}{2\pi jt}=\frac{\sin 2\pi t}{\pi t}
      $$

      $$
      \frac{1}{2\pi}\int_{-\pi}^{\pi}e^{j\omega t}\,\mathrm{d}\omega=\frac{1}{2\pi}\left.\frac{e^{j\omega t} }{jt}\right|_{-\pi}^{\pi}=\frac{2j\sin \pi t}{2\pi jt}=\frac{\sin \pi t}{\pi t}
      $$

      $$
      \therefore\ X(\omega)=\frac{1}{2\pi}[u(\omega+2\pi)-u(\omega-2\pi)]*[u(\omega+\pi)-u(\omega-\pi)]
      $$

      <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2022-spring-final-with-answers-fig-01.svg" alt="图 1" /></div>

      $\omega_s=6\pi$

   5. 试求 $F(z)=\dfrac{1}{(1+az^{-1})^2}$， $|z|>|a|$ $Z$ 变换的反变换

      **【解答】** 由 $(-a)^nu[n]\longleftrightarrow\dfrac{1}{1+az^{-1} }$，$|z|>|-a|=|a|$

      法一：

      $$
      f[n]=(-a)^nu[n]*(-a)^nu[n]=(-a)^n(n+1)u[n]
      $$

   6. 因果连续时间信号 $x(t)$ 的拉普拉斯变换的像函数为 $X(s)=(s+6)\big/(s^2+7s+10)$，试求信号 $x(t)$ 的初值 $\lim\limits_{t\to 0^+}x(t)$ 和终值 $\lim\limits_{t\to\infty}x(t)$。

      **【解答】** 

      $$
      \lim_{t\to 0^+}x(t)=\lim_{s\to\infty}sX(s)=1,\qquad \lim_{t\to\infty}x(t)=\lim_{s\to 0}sX(s)=0
      $$

   7. 已知 $x(t)=\begin{cases}1/t, & t\neq 0\\ 0, & t=0\end{cases}$，求 $y(t)=x(t)*x(t)$，其中 $*$ 表示卷积运算。

      **【解答】** 由

      $$
      x(t)=\begin{cases}\dfrac1t, & t\neq 0\\ 0, & t=0\end{cases}\ \xleftrightarrow{\ \mathcal{F}\ }\ -j\pi\operatorname{sgn}\omega
      $$

      $$
      \Rightarrow\ y(t)\xleftrightarrow{\ \mathcal{F}\ }(-j\pi\operatorname{sgn}\omega)^2=-\pi^2
      \qquad\Rightarrow\ y(t)=-\pi^2\delta(t)
      $$

   8. 已知 $y[n]+\dfrac16y[n-1]-\dfrac13y[n-2]=x[n]-\dfrac12x[n-1]-3x[n-2]$ 表示的因果 LTI 系统，请概画出该系统的幅频响应。

      **【解答】** 

      $$
      Y(z)+\frac16z^{-1}Y(z)-\frac13z^{-2}Y(z)=X(z)-\frac12z^{-1}X(z)-3z^{-2}X(z)
      $$

      $$
      \therefore\ H(z)=\frac{1-\frac12z^{-1}-3z^{-2} }{1+\frac16z^{-1}-\frac13z^{-2} }
      =\frac{z^2-\frac12z-3}{z^2+\frac16z-\frac13}
      =\frac{(z-2)(z+\frac32)}{(z-\frac12)(z+\frac23)}
      $$

      零极点图与幅频响应（$z=e^{j\Omega}$）如下，为全通系统：

      <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2022-spring-final-with-answers-fig-02.svg" alt="图 2" /></div>

      <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2022-spring-final-with-answers-fig-03.svg" alt="图 3" /></div>

2. 假设某连续时间周期信号 $\tilde{x}(t)$ 的傅里叶级数表示和一个 LTI 系统的频率响应 $H(\omega)$ 分别为

   $$
   \tilde{x}(t)=\sum_{k=-\infty}^{\infty}\alpha^{|k|}e^{jk(2\pi/T)t},\quad 0<\alpha<1\qquad\text{和}\qquad
   H(\omega)=\begin{cases}1, & |\omega|<W\\ 0, & |\omega|>W\end{cases}
   $$

   如果让 $\tilde{x}(t)$ 通过该连续时间 LTI 系统，试确定 $W$ 值应取多大时，才能确保系统输出 $\tilde{y}(t)$ 的平均功率至少是 $\tilde{x}(t)$ 平均功率的 90%。（12 分）

   **【解答】** 对于 $\tilde{x}(t)$，$\omega_0=\dfrac{2\pi}{T}$。

   $$
   P_x=\frac1T\int_0^T\tilde{x}(t)\tilde{x}^*(t)\,\mathrm{d} t=\sum_{k=-\infty}^{+\infty}\alpha^{2|k|}=\frac{1+\alpha^2}{1-\alpha^2}
   $$

   $$
   \tilde{y}(t)=\sum_{k=-\infty}^{+\infty}\alpha^{|k|}H(k\omega_0)e^{jk\omega_0t}
   $$

   假设 $N\omega_0=W$，则

   $$
   \tilde{y}(t)=\sum_{k=-N}^{N}\alpha^{|k|}e^{jk\omega_0t}
   $$

   $$
   P_y=\frac1T\int_0^T\tilde{y}(t)\tilde{y}^*(t)\,\mathrm{d} t=\sum_{k=-N}^{N}\alpha^{2|k|}=\frac{1+\alpha^2-2\alpha^{2(N+1)} }{1-\alpha^2}
   $$

   $P_y\geq 0.9P_x$，则 $N\geq\dfrac12\log_\alpha\dfrac{1+\alpha^2}{20}-1$，则 $W$ 至少为
   $\dfrac{2\pi}{T}\left\lceil\dfrac12\log_\alpha\dfrac{1+\alpha^2}{20}-1\right\rceil$。
   （原解答照片右侧截断，末尾“$-1\rceil$”按上一式补全。）

3. 由差分方程 $y[n]+0.75y[n-1]+0.125y[n-2]=x[n]+3x[n-1]$ 表示的因果系统。（共 20 分）

   - (1) 对于其描述的 LTI 系统，求系统函数 $H(z)$，画出 $H(z)$ 在 z 平面上零极点分布和收敛域；（4 分）

     **【解答】** 由 $Y(z)\left(1+\frac34z^{-1}+\frac18z^{-2}\right)=X(z)(1+3z^{-1})$

     $$
     \Rightarrow\ H(z)=\frac{1+3z^{-1} }{1+\frac34z^{-1}+\frac18z^{-2} }=\frac{1+3z^{-1} }{(1+\frac12z^{-1})(1+\frac14z^{-1})}
     $$

     零点 $z=-3$；极点 $p_1=-\dfrac12$，$p_2=-\dfrac14$；$\mathrm{ROC}=\left\{|z|>\dfrac12\right\}$（阴影部分）。

     <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2022-spring-final-with-answers-fig-04.svg" alt="图 4" /></div>

   - (2) 对于差分方程描述的系统，用并联型和级联型结构实现结构，要求延时单元不多于 2 个。（6 分）

     **【解答】**  1 并联型：

     $$
     H(z)=\frac{-10}{1+\frac12z^{-1} }+\frac{11}{1+\frac14z^{-1} }
     $$

     <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2022-spring-final-with-answers-fig-05.svg" alt="图 5" /></div>

      2 级联型：

     $$
     H(z)=\frac{1+3z^{-1} }{1+\frac12z^{-1} }\cdot\frac{1}{1+\frac14z^{-1} }
     $$

     <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2022-spring-final-with-answers-fig-06.svg" alt="图 6" /></div>

     （不唯一）

   - (3) 已知其附加条件为 $y[0]=1,\ y[-1]=-6$，当输入 $x[n]=(0.5)^nu[n]$ 时，求系统的零状态响应 $y_{zs}[n]$ 和零输入响应 $y_{zi}[n]$。（10 分）

     **【解答】** 由 $y[0]+0.75y[-1]+0.125y[-2]=x[0]+3x[-1]\ \Rightarrow\ y[-2]=36$。

     又由

     $$
     Y_u(z)+0.75[z^{-1}Y_u(z)+y[-1]]+0.125[z^{-2}Y_u(z)+y[-1]z^{-1}+y[-2]]=X(z)+3z^{-1}X(z)
     $$

     $$
     \Rightarrow\ Y_u(z)=X(z)\cdot\frac{1+3z^{-1} }{1+0.75z^{-1}+0.125z^{-2} }+\frac{\frac34z^{-1} }{1+0.75z^{-1}+0.125z^{-2} }
     $$

     $$
     \Rightarrow\
     \begin{cases}
     \dfrac{\frac34z^{-1} }{1+0.75z^{-1}+0.125z^{-2} }=\dfrac{-3}{1+\frac12z^{-1} }+\dfrac{3}{1+\frac14z^{-1} }\\[3ex]
     \qquad\Rightarrow\ y_{zi}[n]=\left[-3\left(-\frac12\right)^n+3\left(-\frac14\right)^n\right]u[n]\\[4ex]
     \dfrac{1+3z^{-1} }{(1+0.75z^{-1}+0.125z^{-2})(1-0.5z^{-1})}=\dfrac{-5}{1+\frac12z^{-1} }+\dfrac{11/3}{1+\frac14z^{-1} }+\dfrac{7/3}{1-\frac12z^{-1} }\\[3ex]
     \qquad\Rightarrow\ y_{zs}[n]=\left[-5\left(-\frac12\right)^n+\frac{11}{3}\left(-\frac14\right)^n+\frac73\left(\frac12\right)^n\right]u[n]
     \end{cases}
     $$

4. 已知实的离散时间因果 LTI 系统的零、极点如图 1 所示，且它在输入为 $x[n]=\cos(\pi n)$ 时的输出为 $y[n]=(-1)^n$。\{提示：在有限 z 平面上没有零点\} （共 10 分）

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2022-spring-final-with-answers-fig-07.svg" alt="图 7" /></div>

   图 1

   - (1) 写出它的系统函数 $H(z)$ 和收敛域。（5 分）

     **【解答】** 

     $$
     H(z)=\frac{H_0}{(z-\frac12)(z+\frac12)}
     $$

     $$
     x[n]=\cos(\pi n)=\frac12\left(e^{j\pi n}+e^{-j\pi n}\right)=\frac12e^{j\pi n}+\frac12e^{-j\pi n}
     $$

     $$
     \therefore\ y[n]=\frac12e^{j\pi n}H(\Omega)\Big|_{\Omega=\pi}+\frac12e^{-j\pi n}H(\Omega)\Big|_{\Omega=-\pi},\qquad
     H(\Omega)=\frac{H_0}{(e^{j\Omega}-\frac12)(e^{j\Omega}+\frac12)}
     $$

     $$
     \therefore\ H(\pi)=\frac43H_0,\quad H(-\pi)=\frac43H_0
     $$

     $$
     \therefore\ y[n]=\frac23H_0\left(e^{j\pi n}+e^{-j\pi n}\right)=\frac43H_0\cos\pi n=\frac43H_0(-1)^n=(-1)^n
     $$

     $$
     \therefore\ H_0=\frac34,\qquad \therefore\ H(z)=\frac34\cdot\frac{1}{(z-\frac12)(z+\frac12)},\quad |z|>\frac12
     $$

   - (2) 写出系统的差分方程表示。（3 分）

     **【解答】** 

     $$
     H(z)=\frac34\cdot\frac{1}{z^2-\frac14}=\frac{Y(z)}{X(z)}
     $$

     $\therefore\ z^2Y(z)-\frac14Y(z)=\frac34X(z)$，则 $y[n+2]-\frac14y[n]=\frac34x[n]$，

     即 $y[n]-\frac14y[n-2]=\frac34x[n-2]$。

   - (3) 求其单位冲激响应。（2 分）

     **【解答】** 

     $$
     \begin{aligned}
     H(z)&=\frac34\cdot\frac{1}{(z-\frac12)(z+\frac12)}=\frac34\left(\frac{1}{z-\frac12}-\frac{1}{z+\frac12}\right),\quad|z|>\frac12\\
     &=\frac34\left(\frac{z^{-1} }{1-\frac12z^{-1} }-\frac{z^{-1} }{1+\frac12z^{-1} }\right),\quad|z|>\frac12\\
     h[n]&=\frac34\left(\frac12\right)^nu[n]*\delta[n-1]-\frac34\left(-\frac12\right)^nu[n]*\delta[n-1]\\
     &=\frac34\left(\frac12\right)^{n-1}u[n-1]-\frac34\left(-\frac12\right)^{n-1}u[n-1]\\
     &=\frac34\left[\left(\frac12\right)^{n-1}-\left(-\frac12\right)^{n-1}\right]u[n-1]
     \end{aligned}
     $$

5. 对于如图 2 所示的一起始静止的电路，（10 分）

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2022-spring-final-with-answers-fig-08.svg" alt="图 8" /></div>

   图 2

   - (1) 求系统的系统函数（6 分）

     **【解答】** 

     $$
     Z(s)=R_1+\frac{\frac{1}{sC_1}\left(R_2+\frac{1}{sC_2}\right)}{\frac{1}{sC_1}+R_2+\frac{1}{sC_2} }=1+\frac{2+\frac6s}{s+5}=\frac{s^2+7s+6}{s^2+5s}
     $$

     $$
     I_1(s)=\frac{X(s)}{Z(s)},\quad I_2(s)=\frac{2/s}{R_2+\frac2s+\frac3s}I_1(s)=\frac{2}{s+5}I_1(s),\quad Y(s)=\frac{1}{sC_2}I_2(s)
     $$

     $$
     \Rightarrow\ H(s)=\frac{6}{s^2+7s+6}
     $$

     或

     $$
     H(s)=\frac{\dfrac{\frac{1}{sC_1}\left(R_2+\frac{1}{sC_2}\right)}{\frac{1}{sC_1}+R_2+\frac{1}{sC_2} } }{\dfrac{\frac{1}{sC_1}\left(R_2+\frac{1}{sC_2}\right)}{\frac{1}{sC_1}+R_2+\frac{1}{sC_2} }+R_1}\cdot\frac{\frac{1}{sC_2} }{R_2+\frac{1}{sC_2} }
     $$

   - (2) 求在输入是 $x(t)=\sin(2t)u(t)$ 时的输出（4 分）

     **【解答】** 

     $$
     X(s)=\frac{2}{s^2+4}
     $$

     $$
     \begin{aligned}
     \Rightarrow\ Y(s)&=\frac{12}{(s^2+7s+6)(s^2+4)}=\frac{12}{(s^2+4)(s+1)(s+6)}\\
     &=\frac{12}{25}\cdot\frac{1}{s+1}-\frac{3}{50}\cdot\frac{1}{s+6}+\frac{3(-14-j2)}{200}\cdot\frac{1}{s-j2}+\frac{3(-14+j2)}{200}\cdot\frac{1}{s+j2}
     \end{aligned}
     $$

     $$
     \Rightarrow\ y(t)=\left(\frac{12}{25}e^{-t}-\frac{3}{50}e^{-6t}+\frac{3}{50}\sin 2t-\frac{21}{50}\cos 2t\right)u(t)
     $$
