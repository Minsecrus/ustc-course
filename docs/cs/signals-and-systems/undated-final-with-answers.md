---
title: "信号与系统期末试卷（年份不详，部分题目）及参考解答"
---

# 信号与系统期末试卷（年份不详，部分题目）及参考解答

<div class="exam-links">

阅读：[试题](/cs/signals-and-systems/undated-final) / [答案](/cs/signals-and-systems/undated-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/undated-final-with-answers.pdf) · [⬇️ 下载 PDF（87 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/undated-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/undated-final/undated-final.tex) · [🗂️ 原合集（第 17-19,30-31 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-final-review-2020.pdf)

</div>

*说明：本卷来源于 2020.6.4 习题课讲解幻灯片，原卷不完整，仅保留了以下几道题（一、3，一、4，一、6，一、7，四），题号沿用原卷编号。*

## 一、

- **3.** 已知信号 $x(t)$ 的傅里叶频谱 $X(j\omega)$ 如图 1.3 所示，试求 $x(t)$。

  <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/undated-final-with-answers-fig-01.svg" alt="图 1" /></div>

  图 1.3

  **【解答】** 

  $$
  \begin{aligned}
  X'(j\omega)&=u(\omega+1)-2u(\omega)+u(\omega-1)\xrightarrow{\ \mathrm{CFT}^{-1}\ }-jtx(t),\\
  X''(j\omega)&=\delta(\omega+1)-2\delta(\omega)+\delta(\omega-1)\xrightarrow{\ \mathrm{CFT}^{-1}\ }-t^2x(t).
  \end{aligned}
  $$

  由于 $\mathrm e^{j\omega_0t}\xrightarrow{\ \mathrm{CFT}\ }2\pi\delta(\omega-\omega_0)$，

  $$
  \delta(\omega+1)-2\delta(\omega)+\delta(\omega-1)\xrightarrow{\ \mathrm{CFT}^{-1}\ }\frac{1}{2\pi}(\mathrm e^{-jt}-2+\mathrm e^{jt})=\frac{\cos t-1}{\pi},
  $$

  所以

  $$
  x(t)=\frac{1-\cos t}{\pi t^2}.
  $$

- **4.** 差分方程 $y[n]-0.5y[n-1]=x[n]$ 描述一个起始松弛的离散时间系统，试求当输入信号 $x[n]=1+(-1)^n$，$-\infty<n<\infty$ 时系统的输出 $y[n]$。

  **【解答】** 频率响应 $H(\mathrm e^{j\Omega})=1/(1-0.5\mathrm e^{-j\Omega})$，且
  $\mathrm e^{j\Omega_0n}\xrightarrow{\ H(\mathrm e^{j\Omega})\ }H(\mathrm e^{j\Omega_0})\mathrm e^{j\Omega_0n}$。

  $x[n]=1+(-1)^n=\mathrm e^{j0n}+\mathrm e^{j\pi n}$，故

  $$
  y[n]=H(\mathrm e^{j0})\mathrm e^{j0n}+H(\mathrm e^{j\pi})\mathrm e^{j\pi n}
  =\frac{1}{1-0.5}\cdot1+\frac{1}{1-0.5\mathrm e^{-j\pi} }\cdot(-1)^n=2+\frac23(-1)^n.
  $$

- **6.** 某一个实的连续时间因果稳定系统具有最小相移，其频率响应 $H(\omega)$ 满足关系

  $$
  |H(\omega)|^2=\frac{\omega^2+9}{\omega^4+5\omega^2+4},
  $$

  试求系统函数 $H(s)$，并概画出零极点图和收敛域。

  **【解答】** 由于实系统的频谱响应满足共轭对称性，即 $H^*(\omega)=H(-\omega)$，则
  $|H(\omega)|^2=H(\omega)H^*(\omega)=H(\omega)H(-\omega)$。

  由于系统稳定，$H(\omega)=H(s)\big|_{s=j\omega}$，得到 $|H(s)|^2=H(s)H(-s)$。所以

  $$
  |H(s)|^2=\frac{9-s^2}{4-5s^2+s^4}=\frac{(3-s)(3+s)}{(s+2)(s-2)(s+1)(s-1)}
  =\frac{3+s}{(s+2)(s+1)}\cdot\frac{3-s}{(-s+2)(-s+1)}.
  $$

  取左半平面的零极点（最小相移），得到

  $$
  H(s)=\frac{s+3}{(s+2)(s+1)}.
  $$

  系统因果，所以收敛域为 $\operatorname{Re}\{s\}>-1$。零点 $s=-3$，极点 $s=-1,-2$：

  <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/undated-final-with-answers-fig-02.svg" alt="图 2" /></div>

- **7.** 已知 $x(t)=\dfrac{\sin(\pi t)}{\pi t}$，$y(t)=\Bigl[\dfrac{\sin(\pi t/2)}{\pi t}\Bigr]^2$，求 $x(t)$ 和 $y(t)$ 的互相关函数 $R_{xy}(t)$。

  **【解答】** 由于 $y(t)$ 是实偶函数，所以 $R_{xy}(t)=x(t)*y^*(-t)=x(t)*y(t)$，$\mathcal F\{R_{xy}(t)\}=X(j\omega)Y(j\omega)$。

  $$
  x(t)=\frac{\sin\pi t}{\pi t}\xrightarrow{\ \mathrm{CFT}\ }X(j\omega)=\begin{cases}1,&-\pi<\omega<\pi,\\0,&\text{else},\end{cases}
  $$

  $$
  y_0(t)=\frac{\sin(\pi t/2)}{\pi t}\xrightarrow{\ \mathrm{CFT}\ }Y_0(j\omega)=\begin{cases}1,&-\pi/2<\omega<\pi/2,\\0,&\text{else},\end{cases}
  $$

  $$
  y(t)=y_0(t)\times y_0(t)\xrightarrow{\ \mathrm{CFT}\ }Y(j\omega)=Y_0(j\omega)*Y_0(j\omega)/2\pi
  =\begin{cases}(\omega+\pi)/2\pi,&-\pi<\omega<0,\\-(\omega-\pi)/2\pi,&0<\omega<\pi,\\0,&\text{else}.\end{cases}
  $$

  因此 $X(j\omega)Y(j\omega)=Y(j\omega)$，

  $$
  R_{xy}(t)=\mathcal F^{-1}\{Y(j\omega)\}=y(t)=\Bigl[\frac{\sin(\pi t/2)}{\pi t}\Bigr]^2.
  $$

## 四、（20 分）

某一个稳定的 LTI 系统，已知其系统函数 $H(z)$ 的零点为 $z_1=-4$，$z_2=2$，极点为 $p_1=-0.25$，$p_2=0.5$。而且该系统对于常数序列的放大系数为 $-1$。试求：

1. 该系统所对应的差分方程，给出它由一阶系统级联实现的方框图；（4 分）

   **【解答】** 系统函数 $H(z)=A\dfrac{1+4z^{-1} }{1+\frac14z^{-1} }\cdot\dfrac{1-2z^{-1} }{1-\frac12z^{-1} }$。系统稳定，所以收敛域为 $|z|>\frac12$。

   系统对常数序列的放大系数为 $-1$，将 $z=1$ 代入 $H(z)$，得到 $A=\frac18$，

   $$
   H(z)=\frac{1+2z^{-1}-8z^{-2} }{8-2z^{-1}-z^{-2} }.
   $$

   所以差分方程为 $8y[n]-2y[n-1]-y[n-2]=x[n]+2x[n-1]-8x[n-2]$，即

   $$
   y[n]-\tfrac14y[n-1]-\tfrac18y[n-2]=\tfrac18x[n]+\tfrac14x[n-1]-x[n-2].
   $$

   一阶系统级联实现：

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/undated-final-with-answers-fig-03.svg" alt="图 3" /></div>

2. 概画该系统的幅频响应特性曲线和相频响应特性曲线；（6 分）

   **【解答】** 系统的两对零极点 $\{z_1=-4,\ p_1=-\frac14\}$，$\{z_2=2,\ p_2=\frac12\}$ 都是关于原点（单位圆）成反比例对称，所以系统是一个全通系统，$|H(\mathrm e^{j\Omega})|=1$。利用几何求值法，$\Omega=0$ 时 $\varphi(\Omega)=\pi$，$\Omega=\pi$ 时 $\varphi(\Omega)=-\pi$。

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/undated-final-with-answers-fig-04.svg" alt="图 4" /></div>

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/undated-final-with-answers-fig-05.svg" alt="图 5" /></div>

3. 当输入 $x[n]=(0.5)^{n-3}u[n]$ 时，已知 $y[0]=-4$，$y[-1]=8$，求该系统的零输入响应 $y_{zi}[n]$ 和零状态响应 $y_{zs}[n]$。（10 分）

   **【解答】** 对差分方程两边取单边 $z$ 变换，输入信号是因果信号，则

   $$
   \begin{aligned}
   &Y_u(z)-\tfrac14\bigl(Y_u(z)z^{-1}+y[-1]\bigr)-\tfrac18\bigl(Y_u(z)z^{-2}+y[-1]z^{-1}+y[-2]\bigr)\\
   &\qquad=\tfrac18X_u(z)+\tfrac14X_u(z)z^{-1}-X_u(z)z^{-2},\\
   &Y_u(z)=\frac{\frac18+\frac14z^{-1}-z^{-2} }{1-\frac14z^{-1}-\frac18z^{-2} }X_u(z)
   +\frac{\frac14y[-1]+\frac18y[-2]+\frac18y[-1]z^{-1} }{1-\frac14z^{-1}-\frac18z^{-2} }.
   \end{aligned}
   $$

   利用前推求得

   $$
   y[-2]=8y[0]-2y[-1]-x[0]+2x[-1]+8x[-2]=8\times(-4)-2\times8-8=-56.
   $$

   所以

   $$
   \begin{aligned}
   Y_{uzi}(z)&=\frac{-5+z^{-1} }{1-\frac14z^{-1}-\frac18z^{-2} }=\frac{-5+z^{-1} }{(1-\frac12z^{-1})(1+\frac14z^{-1})}
   =\frac{-2}{1-\frac12z^{-1} }+\frac{-3}{1+\frac14z^{-1} },\\
   Y_{uzs}(z)&=\frac{\frac18(1+2z^{-1}-8z^{-2})}{1-\frac14z^{-1}-\frac18z^{-2} }\cdot\frac{8}{1-\frac12z^{-1} }
   =\frac{34}{1-\frac12z^{-1} }+\frac{-18}{(1-\frac12z^{-1})^2}+\frac{-15}{1+\frac14z^{-1} }.
   \end{aligned}
   $$

   因此

   $$
   \begin{aligned}
   y_{zi}[n]&=-2\bigl(\tfrac12\bigr)^nu[n]-3\bigl(-\tfrac14\bigr)^nu[n],\\
   y_{zs}[n]&=34\bigl(\tfrac12\bigr)^nu[n]-18(n+1)\bigl(\tfrac12\bigr)^nu[n]-15\bigl(-\tfrac14\bigr)^nu[n].
   \end{aligned}
   $$
