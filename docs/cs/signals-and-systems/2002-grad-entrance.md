---
title: "2002 年硕士研究生入学考试信号与系统试卷"
---

# 2002 年硕士研究生入学考试信号与系统试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2002-grad-entrance.pdf) · [⬇️ 下载 PDF（64 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2002-grad-entrance.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2002-grad-entrance/2002-grad-entrance.tex) · [🗂️ 原合集（第 15-18 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-grad-entrance-collection-1997-2006.pdf)

</div>

- **一、** 线性时不变系统输入 $x(t)$ 与零状态响应 $y(t)$ 之间关系为：

  $$
  y(t)=\int_{-\infty}^{t}\mathrm{e}^{-(t-\tau)}x(\tau-2)\,\mathrm{d}\tau
  $$

  - (1) 求系统的单位冲击响应 $h(t)$；
  - (2) 求当 $x(t)=u(t+1)-u(t-2)$ 时的零状态响应，$u(t)$ 为单位阶跃信号；
  - (3) 用简便方法求图（1）所示之系统的响应。图中 $h(t)$ 为（1）中结果，$x(t)$ 与（2）中相同。

  （16 分）

  <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2002-grad-entrance-fig-01.svg" alt="图 1" /></div>

[4pt]
  $h_1(t)=\delta(t-1)$  
[2pt]
  图（1）

- **二、** 设 $f(t)$ 为升余弦脉冲信号，即：

  $$
  f(t)=\begin{cases}
  \dfrac{1}{2}(1+\cos\pi t), & |t|\le 1\\[6pt]
  0, & |t|>1
  \end{cases}
  $$

  试用以下方法求其频谱函数 $F(\mathrm{j}\omega)$：

  - (1) 利用付立叶变换定义；
  - (2) 利用微分特性；
  - (3) 将它看作是窗口函数 $g_2(t)$ 与周期升余弦函数 $(1+\cos\pi t)/2$ 的乘积。

  （16 分）

- **三、** 系统如图（3）所示，当信号 $f(t)$ 和 $s(t)$ 输入到乘法器后再经过带通滤波器，其输出为 $y(t)$。带通滤波器的幅频特性 $H(\mathrm{j}\omega)$ 亦示于图（3）中，相频特性 $\phi(\omega)=0$。设：

  $$
  f(t)=\frac{\sin 2t}{2\pi t},\quad s(t)=\cos 1000t,\qquad -\infty<t<\infty
  $$

  试求输出 $y(t)$。（16 分）

  <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2002-grad-entrance-fig-02.svg" alt="图 2" /></div>

  <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2002-grad-entrance-fig-03.svg" alt="图 3" /></div>

[4pt]
  图（3）

- **四、** 设：

  $$
  Z(z)=\frac{z^2-6z-18.5}{z^3+1.5z^2-8.5z-15}
  $$

  它的三个极点分别为，

  $$
  z_1=\rho_1\mathrm{e}^{\mathrm{j}\theta_1},\quad z_2=\rho_2\mathrm{e}^{\mathrm{j}\theta_2},\quad z_3=\rho_3\mathrm{e}^{\mathrm{j}\theta_3}
  $$

  且：$\rho_1>\rho_2>\rho_3$。就收敛域的下面四种可能情况，

  | （1）$|z|>\rho_1$； | （2）$\rho_1>|z|>\rho_2$； |
  | --- | --- |
  | （3）$\rho_2>|z|>\rho_3$； | （4）$\rho_3>|z|$ |

  分别求 $x(n)$，并指出哪些是因果序列，哪些不是因果序列。（16 分）

- **五、** 试用 Laplace 变换计算图（5）中电容的电压。电压源提供的是单位阶跃电压信号。（18 分）

  <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2002-grad-entrance-fig-04.svg" alt="图 4" /></div>

[2pt]
  图（5）

- **六、** 用经典法或 z 变换法求解下面差分方程。（18 分）

  $$
  y(n)-\frac{3}{4}y(n-1)+\frac{1}{8}y(n-2)=2\sin\frac{n\pi}{2}
  $$

  $$
  y(-1)=2,\qquad y(-2)=4
  $$
