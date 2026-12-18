---
title: "2023 年秋季学期量子力学（A）期中试卷（杨焕雄班）及参考解答"
---

# 2023 年秋季学期量子力学（A）期中试卷（杨焕雄班）及参考解答

<div class="exam-links">

阅读：[试题](/physics/quantum-mechanics/2023-fall-midterm) / [答案](/physics/quantum-mechanics/2023-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2023-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（98 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2023-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2023-fall-midterm/2023-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2023-fall-midterm.html)

</div>

1. 考虑一个二能级体系，其哈密顿算符在某力学量表象中表达为

   $$
   H=\begin{bmatrix} E_0 & \eta\\ \eta & E_0\end{bmatrix}
   $$

   式中约定 $E_0>0$. (a) 请问矩阵元 $\eta$ 可否取值纯虚数（5 分）？(b) 请确定体系的能量本征值谱（5 分）. (c) 假设体系在 $t=0$ 时刻处在量子态

   $$
   |\psi(0)\rangle=\frac{1}{\sqrt{2} }\begin{pmatrix}1\\ i\end{pmatrix}
   $$

   并自然演化到 $t$ 时刻（$t>0$），请确定量子态 $|\psi(t)\rangle$（5 分）以及体系分别坍塌到 $|1\rangle=\begin{pmatrix}1\\0\end{pmatrix}$ 与 $|2\rangle=\begin{pmatrix}0\\1\end{pmatrix}$ 的概率（10 分）.

   **【解答】**

   - 哈密顿算符必须是厄米算符，$H=H^\dagger$. 因此必须有：

     $$
     \eta=H_{12}=(H_{21})^*=(\eta)^*=\eta^*
     $$

     显然矩阵元 $\eta$ 必须取实数.
   - 设 $H$ 的本征值为 $\lambda$，本征矢量为 $|\lambda\rangle=\begin{pmatrix}a\\b\end{pmatrix}$，则 $H$ 的本征值方程可表为：

     $$
     \begin{pmatrix}E_0-\lambda & \eta\\ \eta & E_0-\lambda\end{pmatrix}\begin{pmatrix}a\\b\end{pmatrix}=0
     \qquad\rightsquigarrow\qquad
     \begin{vmatrix}E_0-\lambda & \eta\\ \eta & E_0-\lambda\end{vmatrix}=0
     $$

     亦即 $\lambda^2-2E_0\lambda+E_0^2-\eta^2=0$. 因此 $\lambda=E_0\pm|\eta|$. 不妨设 $\eta>0$. 故体系的基态能量是 $\lambda_1=E_0-\eta$，而激发态能量是 $\lambda_2=E_0+\eta$. 属于这两个能量本征值的归一化能量本征矢量分别是：

     $$
     \begin{aligned}
     |\lambda_1\rangle&=\frac{1}{\sqrt{2} }\begin{pmatrix}1\\-1\end{pmatrix}=\frac{1}{\sqrt{2} }\Big[\,|1\rangle-|2\rangle\Big]\\
     |\lambda_2\rangle&=\frac{1}{\sqrt{2} }\begin{pmatrix}1\\1\end{pmatrix}=\frac{1}{\sqrt{2} }\Big[\,|1\rangle+|2\rangle\Big]
     \end{aligned}
     $$

   - 反解上式可知：

     $$
     |1\rangle=\frac{1}{\sqrt{2} }\Big[\,|\lambda_1\rangle+|\lambda_2\rangle\Big],\qquad
     |2\rangle=\frac{1}{\sqrt{2} }\Big[-|\lambda_1\rangle+|\lambda_2\rangle\Big]
     $$

     所以题设体系初态可重新表为：

     $$
     \begin{aligned}
     |\psi(0)\rangle&=\frac{1}{\sqrt{2} }\Big[\,|1\rangle+i\,|2\rangle\Big]\\
     &=\frac{1}{2}(1-i)\,|\lambda_1\rangle+\frac{1}{2}(1+i)\,|\lambda_2\rangle
     \end{aligned}
     $$

     体系自然演化到 $t$ 时刻，其态矢量是：

     $$
     \begin{aligned}
     |\psi(t)\rangle&=\mathscr{U}(t,0)\,|\psi(0)\rangle\\
     &=\frac{1}{2}(1-i)e^{-i\lambda_1t/\hbar}\,|\lambda_1\rangle+\frac{1}{2}(1+i)e^{-i\lambda_2t/\hbar}\,|\lambda_2\rangle\\
     &=\frac{1}{2\sqrt{2} }\Big[(1-i)e^{-i\lambda_1t/\hbar}+(1+i)e^{-i\lambda_2t/\hbar}\Big]\,|1\rangle\\
     &\qquad+\frac{1}{2\sqrt{2} }\Big[-(1-i)e^{-i\lambda_1t/\hbar}+(1+i)e^{-i\lambda_2t/\hbar}\Big]\,|2\rangle\\
     &=\frac{e^{-iE_0t/\hbar} }{\sqrt{2} }\big[\cos(\eta t/\hbar)+\sin(\eta t/\hbar)\big]\,|1\rangle\\
     &\qquad+i\frac{e^{-iE_0t/\hbar} }{\sqrt{2} }\big[\cos(\eta t/\hbar)-\sin(\eta t/\hbar)\big]\,|2\rangle
     \end{aligned}
     $$

     所以，$|\psi(t)\rangle$ 坍塌到 $|1\rangle$ 与 $|2\rangle$ 的概率分别为：

     $$
     \begin{aligned}
     P_1(t)&=\left|\frac{e^{-iE_0t/\hbar} }{\sqrt{2} }\big[\cos(\eta t/\hbar)+\sin(\eta t/\hbar)\big]\right|^2=\frac{1}{2}\Big[1+\sin(2\eta t/\hbar)\Big]\\
     P_2(t)&=\left|i\frac{e^{-iE_0t/\hbar} }{\sqrt{2} }\big[\cos(\eta t/\hbar)-\sin(\eta t/\hbar)\big]\right|^2=\frac{1}{2}\Big[1-\sin(2\eta t/\hbar)\Big]
     \end{aligned}
     $$

     恰如预期的，我们有 $P_1(t)+P_2(t)=1$.

2. 某量子力学体系具有两个力学量 $A$ 与 $B$，它们分别用厄米算符 $\hat{A}$ 和 $\hat{B}$ 描写. 假设 $\hat{A}$ 与 $\hat{B}$ 的本征值均非简并. $\hat{A}$ 的本征值谱是 $\{a_1,a_2\}$，相应的归一化本征矢量分别是 $|\psi_1\rangle$ 与 $|\psi_2\rangle$. $\hat{B}$ 的本征值谱是 $\{b_1,b_2\}$，相应的归一化本征矢量分别是 $|\phi_1\rangle$ 与 $|\phi_2\rangle$. 倘若两组本征态矢量之间存在关系：

   $$
   |\psi_1\rangle=\frac{1}{5}\Big[3\,|\phi_1\rangle+4\,|\phi_2\rangle\Big],\qquad
   |\psi_2\rangle=\frac{1}{5}\Big[4\,|\phi_1\rangle-3\,|\phi_2\rangle\Big]
   $$

   (a) 倘若对体系的力学量 $A$ 做了一次测量且获得了测量值 $a_1$. 请问此次测量刚完成后体系处在什么态（5 分）？(b) 倘若接下来准备测量力学量 $B$. 请问有哪些可能的测量值（5 分）、各个测量值出现的概率分别是多少（5 分）？(c) 等待力学量 $B$ 的测量完成后，假设重新测量力学量 $A$. 请问获得测量值为 $a_1$ 的概率是多少（10 分）？

   **【解答】**

   - 体系处在 $|\psi_1\rangle$ 态.
   - 测量力学量 $B$，可能的测量值是 $\{b_1,\ b_2\}$. $b_1$ 出现的概率是 $P_1=|3/5|^2=0.36$，$b_2$ 出现的概率是 $P_2=|4/5|^2=0.64$.
   - 注意到：

     $$
     |\phi_1\rangle=\frac{1}{5}\Big[3\,|\psi_1\rangle+4\,|\psi_2\rangle\Big],\qquad
     |\phi_2\rangle=\frac{1}{5}\Big[4\,|\psi_1\rangle-3\,|\psi_2\rangle\Big]
     $$

     倘若第二步测量 $B$ 完成后体系坍塌在 $|\phi_1\rangle$，重新测量 $A$ 获得测量值 $a_1$ 的概率是：

     $$
     P_1=\left|\frac{3}{5}\right|^2=0.36
     $$

     倘若第二步测量 $B$ 完成后体系坍塌在 $|\phi_2\rangle$，重新测量 $A$ 获得测量值 $a_1$ 的概率是：

     $$
     P_1'=\left|\frac{4}{5}\right|^2=0.64
     $$

3. 质量为 $m$ 的玻色型简谐振子在 $t=0$ 时刻所处的量子态是

   $$
   \Psi(x,0)=A\Big(1-2\sqrt{\frac{m\omega}{\hbar} }\,x\Big)^2\exp\Big[-\frac{m\omega}{2\hbar}x^2\Big]
   $$

   (a) 请确定归一化常数 $A$（5 分）并计算 $\Psi(x,0)$ 态下简谐振子的能量平均值（10 分）. (b) 倘若谐振子自然演化一段时间后其波函数变为

   $$
   \Psi(x,t)=B\Big(1+2\sqrt{\frac{m\omega}{\hbar} }\,x\Big)^2\exp\Big[-\frac{m\omega}{2\hbar}x^2\Big]
   $$

   式中 $B$ 是波函数新的归一化常数. 请计算时间参数 $t$ 的最小可能值（10 分）. Hint：已知位置表象中简谐振子的归一化基态能量本征函数是

   $$
   \Psi_0(x)=\Big(\frac{m\omega}{\pi\hbar}\Big)^{\frac14}\exp\Big[-\frac{m\omega}{2\hbar}x^2\Big]
   $$

   且占有数算符本征值的升降算符在位置表象中可表为：

   $$
   \hat{a}=\sqrt{\frac{m\omega}{2\hbar} }\,x+\sqrt{\frac{\hbar}{2m\omega} }\,\frac{\mathrm{d} }{\mathrm{d}x},\qquad
   \hat{a}^\dagger=\sqrt{\frac{m\omega}{2\hbar} }\,x-\sqrt{\frac{\hbar}{2m\omega} }\,\frac{\mathrm{d} }{\mathrm{d}x}
   $$

   **【解答】**

   - 根据 Hint，简谐振子归一化的第一激发态和第二激发态的能量本征函数分别为：

     $$
     \begin{aligned}
     \psi_1(x)&=\hat{a}^\dagger\psi_0(x)\\
     &=\Big(\frac{m\omega}{\pi\hbar}\Big)^{\frac14}\left[\sqrt{\frac{m\omega}{2\hbar} }\,x-\sqrt{\frac{\hbar}{2m\omega} }\,\frac{\mathrm{d} }{\mathrm{d}x}\right]\exp\Big[-\frac{m\omega}{2\hbar}x^2\Big]\\
     &=\Big(\frac{m\omega}{\pi\hbar}\Big)^{\frac14}\sqrt{\frac{2m\omega}{\hbar} }\,x\exp\Big[-\frac{m\omega}{2\hbar}x^2\Big]
     \end{aligned}
     $$

     $$
     \begin{aligned}
     \psi_2(x)&=\frac{1}{\sqrt{2} }\hat{a}^\dagger\psi_1(x)\\
     &=\Big(\frac{m\omega}{\pi\hbar}\Big)^{\frac14}\sqrt{\frac{m\omega}{\hbar} }\left[\sqrt{\frac{m\omega}{2\hbar} }\,x-\sqrt{\frac{\hbar}{2m\omega} }\,\frac{\mathrm{d} }{\mathrm{d}x}\right]x\exp\Big[-\frac{m\omega}{2\hbar}x^2\Big]\\
     &=\Big(\frac{m\omega}{\pi\hbar}\Big)^{\frac14}\frac{1}{\sqrt{2} }\Big(\frac{2m\omega}{\hbar}x^2-1\Big)\exp\Big[-\frac{m\omega}{2\hbar}x^2\Big]
     \end{aligned}
     $$

     如此，谐振子在 $t=0$ 时刻的初始波函数可表为：

     $$
     \begin{aligned}
     \Psi(x,0)&=A\left(1-4\sqrt{\frac{m\omega}{\hbar} }\,x+\frac{4m\omega}{\hbar}x^2\right)\exp\Big[-\frac{m\omega}{2\hbar}x^2\Big]\\
     &=A\Big(\frac{\pi\hbar}{m\omega}\Big)^{\frac14}\Big[2\sqrt{2}\,\psi_2(x)-2\sqrt{2}\,\psi_1(x)+3\psi_0(x)\Big]
     \end{aligned}
     $$

     根据能量本征函数系的正交归一条件

     $$
     \int_{-\infty}^{\infty}\mathrm{d}x\ \psi_m^*(x)\psi_n(x)=\delta_{mn}
     $$

     可知：

     $$
     \int_{-\infty}^{\infty}\mathrm{d}x\ \big|\Psi(x,0)\big|^2=|A|^2\sqrt{\frac{\pi\hbar}{m\omega} }\Big[2\big(2\sqrt{2}\,\big)^2+9\Big]=25|A|^2\sqrt{\frac{\pi\hbar}{m\omega} }
     $$

     所以，$\Psi(x,0)$ 的归一化意味着可以把系数 $A$ 选取为：

     $$
     \begin{aligned}
     A&=\frac{1}{5}\Big(\frac{m\omega}{\pi\hbar}\Big)^{\frac14}\\
     \Psi(x,0)&=\frac{1}{5}\Big[2\sqrt{2}\,\psi_2(x)-2\sqrt{2}\,\psi_1(x)+3\psi_0(x)\Big]
     \end{aligned}
     $$

     谐振子在 $\Psi(x,0)$ 态下的能量平均值是：

     $$
     \begin{aligned}
     \langle E\rangle_\Psi&=\int_{-\infty}^{\infty}\mathrm{d}x\ \Psi^*(x,0)\hat{H}\Psi(x,0)\\
     &=\frac{1}{5}\int_{-\infty}^{\infty}\mathrm{d}x\ \Psi^*(x,0)\Big[2\sqrt{2}E_2\psi_2(x)-2\sqrt{2}E_1\psi_1(x)+3E_0\psi_0(x)\Big]\\
     &=\frac{1}{25}\Big[\big(2\sqrt{2}\big)^2E_2+\big(2\sqrt{2}\big)^2E_1+9E_0\Big]\\
     &=\frac{1}{25}\Big[8\Big(\frac{5}{2}+\frac{3}{2}\Big)+9\cdot\frac{1}{2}\Big]\hbar\omega\\
     &=\frac{73}{50}\hbar\omega
     \end{aligned}
     $$

   - 当谐振子自然演化到 $t$ 时刻，体系的量子态变为：

     $$
     \begin{aligned}
     \Psi(x,t)&=\hat{\mathscr{U} }(t,0)\Psi(x,0)\\
     &=\frac{1}{5}\Big[2\sqrt{2}\,\psi_2(x)e^{-iE_2t/\hbar}-2\sqrt{2}\,\psi_1(x)e^{-iE_1t/\hbar}+3\psi_0(x)e^{-iE_0t/\hbar}\Big]\\
     &=\frac{1}{5}e^{-i\omega t/2}\Big[2\sqrt{2}\,\psi_2(x)e^{-i2\omega t}-2\sqrt{2}\,\psi_1(x)e^{-i\omega t}+3\psi_0(x)\Big]
     \end{aligned}
     $$

     题设的状态波函数 $\Psi(x,t)$ 意味着 $e^{-i\omega t}=-1$. 所以，$t$ 的最小值是：

     $$
     t_{min}=\frac{\pi}{\omega}
     $$

4. 质量为 $m$，能量为 $E$（$E>0$）的微观粒子进入到阶梯型势场

   $$
   V(x)=V_0\theta(x)=\begin{cases}0 & x<0;\\ V_0 & x>0\end{cases}
   $$

   假设粒子从左侧（即 $x<0$ 的区间）入射且 $E<V_0$. 请给出 $x$ 轴上个区间的定态波函数分布（10 分）并计算反射系数（10 分）与透射系数（5 分）.

   **【解答】** 定态薛定谔方程是：

   $$
   -\frac{\hbar^2}{2m}\frac{\mathrm{d}^2\psi(x)}{\mathrm{d}x^2}+V_0\theta(x)\psi(x)=E\psi(x)
   $$

   换言之，

   $$
   \begin{aligned}
   &\psi_I''(x)+k^2\psi_I(x)=0,\qquad k=\sqrt{\frac{2mE}{\hbar^2} }>0,\qquad(-\infty<x<0)\\
   &\psi_{II}''(x)-\kappa^2\psi_{II}(x)=0,\quad \kappa=\sqrt{\frac{2m(V_0-E)}{\hbar^2} }>0,\qquad(0<x<+\infty)
   \end{aligned}
   $$

   其满足题设条件的通解是：

   $$
   \psi_I(x)=e^{ikx}+Re^{-ikx},\qquad \psi_{II}(x)=Te^{-\kappa x}
   $$

   显然，在 $x>0$ 的 $II$ 区粒子处于束缚态（暗示透射系数为零）. 根据 $x=0$ 处波函数及其一阶空间导数的连续性，

   $$
   1+R=T,\quad ik(1-R)=-\kappa T\qquad\rightsquigarrow\quad R=-\frac{\kappa+ik}{\kappa-ik},\quad T=-\frac{2ik}{\kappa-ik}
   $$

   所以，左右两区间中的定态波函数的分布是：

   $$
   \psi(x)=\theta(-x)\left[e^{ikx}-\Big(\frac{\kappa+ik}{\kappa-ik}\Big)e^{-ikx}\right]-\theta(x)\frac{2ik}{\kappa-ik}e^{-\kappa x}
   $$

   势垒对粒子的反射系数和透射系数分别为：

   $$
   \mathscr{R}=\big|R\big|^2=1,\qquad \mathscr{T}=0
   $$

   切记 $\mathscr{T}\neq\big|T\big|^2$. 这是因为波函数 $\psi_{II}(x)$ 描写的不是行波. 反射系数和透射系数本质上描写的是概率的迁移. 注意到左右两区间中概率流分别为：

   $$
   \begin{aligned}
   j_I(x)&=-\frac{i\hbar}{2m}\left[\psi_I^*\frac{\mathrm{d}\psi_I}{\mathrm{d}x}-\frac{\mathrm{d}\psi_I^*}{\mathrm{d}x}\psi_I\right]\\
   &=\frac{k\hbar}{2m}\Big[(e^{-ikx}+R^*e^{ikx})(e^{ikx}-Re^{-ikx})+(e^{ikx}+Re^{-ikx})(e^{-ikx}-R^*e^{ikx})\Big]\\
   &=\frac{k\hbar}{m}\Big[1-\big|R\big|^2\Big]\\
   j_{II}(x)&=-\frac{i\hbar}{2m}\left[\psi_{II}^*\frac{\mathrm{d}\psi_{II} }{\mathrm{d}x}-\frac{\mathrm{d}\psi_{II}^*}{\mathrm{d}x}\psi_{II}\right]=0
   \end{aligned}
   $$

   我们看到 $x>0$ 区间中并不存在概率迁移，$j_{II}(x)=0\ \rightsquigarrow\ \mathscr{T}=0$. 根据概率守恒定律，$j_I(x)=j_{II}(x)$. 我们又一次看到反射系数 $\mathscr{R}=|R|^2=1$.
