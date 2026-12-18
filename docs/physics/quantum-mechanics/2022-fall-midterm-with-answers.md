---
title: "2022 年秋季学期量子力学（A）期中试卷（杨焕雄班）及参考解答"
---

# 2022 年秋季学期量子力学（A）期中试卷（杨焕雄班）及参考解答

<div class="exam-links">

阅读：[试题](/physics/quantum-mechanics/2022-fall-midterm) / [答案](/physics/quantum-mechanics/2022-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2022-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（108 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2022-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2022-fall-midterm/2022-fall-midterm.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2022-fall-midterm-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2022-fall-midterm-2.pdf) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2022-fall-midterm-3.pdf)

</div>

**说明与提示：**

1. 共 4 题，每题 25 分，总分 100.
2. Levi-Civita 全反对称张量满足的恒等式是：$\epsilon_{ijk}\epsilon_{imn}=\delta_{jm}\delta_{kn}-\delta_{jn}\delta_{km}$.
3. 海维赛德阶梯函数 $\theta(s)$ 的定义是：

   $$
   \theta(s)=\begin{cases}1, & s>0\\ 0, & s<0\end{cases}
   $$

   它具有重要性质：$\dfrac{d\theta(s)}{ds}=\delta(s)$.

1. 某一维量子力学粒子在 $t=0$ 时刻的状态由波函数

   $$
   \Psi(x,\,0)=Ax^2(a-x)^2\theta(x)\theta(a-x)
   $$

   此处 $\theta(s)$ 为海维赛德阶梯函数.

   1（5 分）计算归一化常数 $A$.

   2（10 分）分别求出此量子态下粒子位置坐标与动量的平均值.

   3（10 分）计算位置坐标与动量的不确定度，检验海森堡测不准关系.

   **【解答】** 1 波函数的归一化条件给出：

   $$
   \begin{gathered}
   1=\int_{-\infty}^{\infty}dx\,|\Psi(x,0)|^2=|A|^2\int_0^a dx\,x^4(a-x)^4=|A|^2\frac{a^9}{630}\\
   A=\frac{3\sqrt{70} }{a^4\sqrt{a} }
   \end{gathered}
   $$

   2 位置与动量的系综平均值分别为：

   $$
   \begin{aligned}
   \langle x\rangle&=\int dx\;x|\Psi(x,0)|^2=|A|^2\int_0^a dx\;x^5(a-x)^4=\frac{a}{2}\\
   \langle p\rangle&=\int dx\;\Psi^*(x,0)\frac{\hbar}{i}\Psi'(x,0)=-i\hbar\int_0^a x^2(a-x)^2\frac{d\bigl[x^2(a-x)^2\bigr]}{dx}=0
   \end{aligned}
   $$

   3 因为：

   $$
   \begin{aligned}
   \langle x^2\rangle&=\int dx\;x^2|\Psi(x,0)|^2=|A|^2\int_0^a dx\;x^6(a-x)^4=\frac{3a^2}{11}\\
   \langle p^2\rangle&=-\hbar^2\int dx\;\Psi^*(x,0)\Psi''(x,0)=-\hbar^2|A|^2\int_0^a x^2(a-x)^2\frac{d^2\bigl[x^2(a-x)^2\bigr]}{dx^2}=\frac{12\hbar^2}{a^2}
   \end{aligned}
   $$

   所以，

   $$
   \Delta x=\frac{a}{2\sqrt{11} },\qquad \Delta p=\frac{2\sqrt{3}\,\hbar}{a}
   $$

   二者的乘积确实符合测不准原理的制约：

   $$
   \Delta x\,\Delta p=\sqrt{\frac{3}{11} }\,\hbar\approx 0.52\hbar\geq\frac{\hbar}{2}
   $$

2. 质量为 $m$ 的一维量子力学粒子在 $\delta$-势阱中运动：

   $$
   V(x)=-\frac{\hbar^2g^2}{2m}\delta(x),\qquad g>0
   $$

   1（10 分）证明此体系可以处于束缚定态，相应的能量本征值与波函数分别是：

   $$
   E_0=-\frac{\hbar^2g^4}{8m},\qquad \psi_0(x)=\frac{g}{\sqrt{2} }\exp\bigl[-g^2|x|/2\bigr]
   $$

   2（5 分）倘若粒子的能量本征值 $E>0$，体系也可以处于如下散射定态：

   $$
   \psi(x)=\frac{1}{\sqrt{2\pi} }\theta(-x)\left[e^{ikx}-\frac{g^2}{g^2+2ik}e^{-ikx}\right]+\frac{1}{\sqrt{2\pi} }\theta(x)\frac{2ik}{g^2+2ik}e^{ikx}
   $$

   3（5 分）假设初始时刻粒子处于束缚定态，$\psi(x,t)\big|_{t=0}=\psi_0(x)$. 倘若此时势阱强度参数发生突变 $g\to g'=ng$，但波函数保持不变（约定 $n>1$）. 此时测量粒子能量获得测量值大于零的概率是多少？

   4（5 分）同3题设，计算势阱强度突变前后体系能量系综平均值的差值.

   **【解答】** 1 定态薛定谔方程表为：

   $$
   -\frac{\hbar^2}{2m}\psi''(x)-\frac{\hbar^2g^2}{2m}\delta(x)\psi(x)=E\psi(x)
   $$

   亦即：

   $$
   \psi''(x)+\frac{2mE}{\hbar^2}\psi(x)+g^2\delta(x)\psi(x)=0
   $$

   $x\to\pm\infty$ 处上式表为 $\psi''+(2mE/\hbar^2)\psi=0$. 所以，仅当 $E<0$ 时才存在束缚态：

   $$
   \psi_0(x)=A\bigl[\theta(x)\exp(-\kappa x)+\theta(-x)\exp(\kappa x)\bigr],\qquad \kappa=\sqrt{-\frac{2mE_0}{\hbar^2} }>0
   $$

   上式中已经考虑了波函数在 $x=0$ 处的连续性. 再计入波函数一阶导数在 $x=0$ 处的跃变，

   $$
   \psi_0'(0^+)-\psi_0'(0^-)=-g^2\psi_0(0)\quad\to\kappa=\frac{g^2}{2}\quad{\color{blue}\to E_0=-\frac{\hbar^2g^4}{8m} }
   $$

   束缚态可以正常归一化，

   $$
   1=\int_{-\infty}^{\infty}|\psi_0(x)|^2dx=2|A|^2\int_0^{\infty}\exp(-2\kappa x)dx=\frac{|A|^2}{\kappa}\quad\to\ A=\sqrt{\kappa}=\frac{g}{\sqrt{2} }
   $$

   所以：

   $$
   \psi_0(x)=\frac{g}{\sqrt{2} }\bigl[\theta(x)\exp(-g^2x/2)+\theta(-x)\exp(g^2x/2)\bigr]=\frac{g}{\sqrt{2} }\exp\left(-\frac{g^2}{2}|x|\right)
   $$

   2 倘若 $E>0$，则定态薛定谔方程允许存在如下散射态解（假设粒子从 $x<0$ 区域向势阱入射）：

   $$
   \psi(x)=\theta(-x)\bigl[Ae^{ikx}+Be^{-ikx}\bigr]+\theta(x)Ce^{ikx},\qquad k=\sqrt{\frac{2mE}{\hbar^2} }>0
   $$

   $x=0$ 处波函数及其一阶导数满足的衔接条件给出：

   $$
   A+B=C,\qquad ik(C-A+B)=-g^2C
   $$

   所以，

   $$
   B=-\frac{g^2}{g^2+2ik}A,\qquad C=\frac{2ik}{g^2+2ik}A
   $$

   散射态波函数不能正常归一化，故不妨取 $A=1/\sqrt{2\pi}$. 如此，

   $$
   \psi(x)=\frac{1}{\sqrt{2\pi} }\theta(-x)\left[e^{ikx}-\frac{g^2}{g^2+2ik}e^{-ikx}\right]+\frac{1}{\sqrt{2\pi} }\theta(x)\frac{2ik}{g^2+2ik}e^{ikx}
   $$

   3 势阱强度参数发生突变 $g\to g'=ng$ 后，归一化束缚定态变为：

   $$
   \begin{gathered}
   {\psi'}_0(x)=\frac{ng}{\sqrt{2} }\bigl[\theta(x)\exp(-n^2g^2x/2)+\theta(-x)\exp(n^2g^2x/2)\bigr]\\
   {E'}_0=-\frac{\hbar^2n^4g^4}{8m}=n^4E_0<0
   \end{gathered}
   $$

   此时的初始量子态 $\psi_0(x)$ 虽然是束缚态，但却不是束缚定态. $\psi_0(x)$ 与 ${\psi'}_0(x)$ 的内积为：

   $$
   \langle{\psi'}_0|\psi_0\rangle=ng^2\int_0^{\infty}\exp\bigl[-(n^2+1)g^2x/2\bigr]dx=\frac{2n}{(n^2+1)}
   $$

   此时，测量粒子能量得到测量值大于零的概率为：

   $$
   P=1-|\langle{\psi'}_0|\psi_0\rangle|^2=1-\frac{4n^2}{(n^2+1)^2}=\left(\frac{n^2-1}{n^2+1}\right)^2
   $$

   4 势阱强度参数突变前，体系所处的量子态 $\psi_0(x)$ 是束缚定态，故能量的系综平均值就是本征值 $E_0$：

   $$
   \langle E\rangle_g=E_0=-\frac{\hbar^2g^4}{8m}
   $$

   强度参数发生突变后，体系的哈密顿算符表为：

   $$
   \hat{H}'=-\frac{\hbar^2}{2m}\frac{d^2}{dx^2}-\frac{\hbar^2g^2}{2m}n^2\delta(x)
   $$

   此时能量的系综平均值为：

   $$
   \begin{aligned}
   \langle E\rangle_{ng}&=\int_{-\infty}^{\infty}\psi_0(x)^*\hat{H}'\psi_0(x)dx\\
   &=\frac{\hbar^2}{m}\int_0^{\infty}\bigl[\psi_0'(x)\bigr]^2dx-\frac{\hbar^2g^2}{2m}n^2\bigl[\psi_0(0)\bigr]^2\\
   &=-\frac{\hbar^2g^4}{8m}(2n^2-1)
   \end{aligned}
   $$

   二者的差值为：

   $$
   \langle E\rangle_{ng}-\langle E\rangle_g=-\frac{\hbar^2g^4}{4m}(n^2-1)
   $$

3. 一维量子力学简谐振子由哈密顿算符：

   $$
   \hat{H}=\frac{\hat{p}^2}{2m}+\frac{1}{2}m\omega^2\hat{x}^2
   $$

   描写.

   1（15 分）计算对易子 $\bigl[\hat{H},\,\hat{p}\hat{x}\bigr]$. 利用计算结果证明在任一束缚定态 $\ket{n}$ 下简谐振子动能项与势能项的系综平均值相等.

   2（10 分）倘若简谐振子处在量子态 $\ket{\psi}=\sqrt{\dfrac{1}{3} }\ket{0}+\sqrt{\dfrac{2}{3} }\ket{2}$，请分别计算简谐振子动能与势能的系综平均值.

   **【解答】** 1 根据量子力学基本对易关系 $[\hat{x},\,\hat{p}]=i\hbar$，

   $$
   \begin{aligned}
   \bigl[\hat{H},\,\hat{p}\hat{x}\bigr]&=\hat{p}\bigl[\hat{H},\,\hat{x}\bigr]+\bigl[\hat{H},\,\hat{p}\bigr]\hat{x}\\
   &=\frac{\hat{p} }{2m}[\hat{p}^2,\,\hat{x}]+\frac{1}{2}m\omega^2[\hat{x}^2,\,\hat{p}]\hat{x}\\
   &=-i\hbar\frac{\hat{p}^2}{m}+i\hbar m\omega^2\hat{x}^2
   \end{aligned}
   $$

   亦即：

   $$
   \bigl[\hat{H},\,\hat{p}\hat{x}\bigr]=-2i\hbar\hat{T}+2i\hbar\hat{V}
   $$

   求上式在束缚定态 $\ket{n}$ 下的平均值，结论为 $\langle T\rangle_n=\langle V\rangle_n$. 所以，

   $$
   \langle T\rangle_n=\langle V\rangle_n=\frac{1}{2}E_n=\frac{1}{2}\left(n+\frac{1}{2}\right)\hbar\omega,\qquad n=0,\,1,\,2,\,\cdots
   $$

   2 把谐振子的哈密顿算符改写为：

   $$
   \hat{H}=\hbar\omega\left(\hat{a}\ad\hat{a}+\frac{1}{2}\right)
   $$

   式中，

   $$
   \hat{a}=\frac{\hat{p} }{\sqrt{2m\hbar\omega} }-i\sqrt{\frac{m\omega}{2\hbar} }\,\hat{x},\qquad[\hat{a},\,\hat{a}\ad]=1
   $$

   $\hat{a}\ad$ 与 $\hat{a}$ 是占有数算符 $\hat{N}=\hat{a}\ad\hat{a}$ 本征值升降算符，$\hat{a}\ket{n}=\sqrt{n}\,\ket{n-1}$，$\hat{a}\ad\ket{n}=\sqrt{n+1}\,\ket{n+1}$. 所以对于量子态

   $$
   \ket{\psi}=\sqrt{\frac{1}{3} }\ket{0}+\sqrt{\frac{2}{3} }\ket{2}
   $$

   我们有：

   $$
   \hat{H}\ket{\psi}=\hbar\omega\left[\frac{1}{2}\sqrt{\frac{1}{3} }\ket{0}+\left(2+\frac{1}{2}\right)\sqrt{\frac{2}{3} }\ket{2}\right]
   $$

   所以，

   $$
   \langle E\rangle_\psi=\langle\psi|\hat{H}|\psi\rangle=\hbar\omega\left[\frac{1}{2}\cdot\frac{1}{3}+\left(2+\frac{1}{2}\right)\cdot\frac{2}{3}\right]=\frac{11}{6}\hbar\omega
   $$

   **答案修正**（第三题 2 的补充解答）：

   $$
   \begin{aligned}
   \bra{\psi}\bigl[\hat{H},\hat{p}\hat{x}\bigr]\ket{\psi}
   &=\left(\sqrt{\frac{1}{3} }\bra{0}+\sqrt{\frac{2}{3} }\bra{2}\right)\bigl[\hat{H},\hat{p}\hat{x}\bigr]\left(\sqrt{\frac{1}{3} }\ket{0}+\sqrt{\frac{2}{3} }\ket{2}\right)\qquad\text{(1)}\\
   &=\left(\sqrt{\frac{1}{3} }\frac{1}{2}\bra{0}+\sqrt{\frac{2}{3} }\Bigl(2+\frac{1}{2}\Bigr)\bra{2}\right)\hat{p}\hat{x}\left(\sqrt{\frac{1}{3} }\ket{0}+\sqrt{\frac{2}{3} }\ket{2}\right)\qquad\text{(2)}\\
   &\quad-\left(\sqrt{\frac{1}{3} }\bra{0}+\sqrt{\frac{2}{3} }\bra{2}\right)\hat{p}\hat{x}\left(\sqrt{\frac{1}{3} }\frac{1}{2}\ket{0}+\sqrt{\frac{2}{3} }\Bigl(2+\frac{1}{2}\Bigr)\ket{2}\right)\qquad\text{(3)}\\
   &=\frac{2\sqrt{2} }{3}\bigl[\bra{2}\hat{p}\hat{x}\ket{0}-\bra{0}\hat{p}\hat{x}\ket{2}\bigr]\qquad\text{(4)}\\
   &=-\frac{4}{3}i\hbar^2\omega\qquad\text{(5)}
   \end{aligned}
   $$

   将第一个问的结果代入：

   $$
   \bra{\psi}\bigl[\hat{H},\hat{p}\hat{x}\bigr]\ket{\psi}=-2i\hbar\left(\langle\hat{T}\rangle-\langle V\rangle\right)=-\frac{4}{3}i\hbar^2\omega
   $$

   得到：

   $$
   \begin{gathered}
   \langle\hat{T}\rangle-\langle V\rangle=\frac{2}{3}\hbar\omega\\
   \langle\hat{H}\rangle=\langle\hat{T}\rangle+\langle\hat{V}\rangle=\frac{11}{6}\hbar\omega
   \end{gathered}
   $$

   解得粒子的动能和势能分别为：

   $$
   \langle\hat{T}\rangle=\frac{5}{4}\hbar\omega,\qquad\langle\hat{V}\rangle=\frac{7}{12}\hbar\omega
   $$

   **评注：**注意，$\ket{\psi}$ 不是粒子哈密顿算符的本征右矢，因此我们在（1）中得到的结论不能直接应用。

4. 考虑两个彼此独立的简谐振子哈密顿算符 $\hat{H}_\pm$，

   $$
   \hat{H}_\pm=\hbar\left(\hat{N}_\pm+\frac{1}{2}\right),\qquad\hat{N}_\pm=\hat{a}\ad_\pm\hat{a}_\pm,\qquad[\hat{a}_\pm,\,\hat{a}\ad_\pm]=1
   $$

   1（15 分）利用 $\hat{a}_\pm$ 与 $\hat{a}\ad_\pm$ 构造如下线性厄米算符：

   $$
   \begin{gathered}
   \hat{J}_1=\frac{\hbar}{2}\bigl(\hat{a}\ad_+\hat{a}_-+\hat{a}\ad_-\hat{a}_+\bigr),\quad\hat{J}_2=\frac{\hbar}{2i}\bigl(\hat{a}\ad_+\hat{a}_--\hat{a}\ad_-\hat{a}_+\bigr),\\
   \hat{J}_3=\frac{\hbar}{2}\bigl(\hat{a}\ad_+\hat{a}_+-\hat{a}\ad_-\hat{a}_-\bigr)
   \end{gathered}
   $$

   请证明它们可以诠释为某量子力学体系的角动量算符，且角动量平方算符可表为：

   $$
   \hat{J}^2=\frac{\hbar^2}{4}\hat{N}\bigl(\hat{N}+2\bigr)
   $$

   式中 $\hat{N}=\hat{N}_++\hat{N}_-$.

   2（10 分）占有数算符 $\hat{N}_\pm$ 的归一化共同本征态是：

   $$
   \ket{n_+,n_-}=\frac{(\hat{a}\ad_+)^{n_+}(\hat{a}\ad_-)^{n_-} }{\sqrt{n_+!\;n_-!} }\ket{0}
   $$

   式中 $\ket{0}$ 是具有性质 $\hat{a}_\pm\ket{0}=0$ 的真空态，$n_\pm$ 是两个非负整数. 请证明 $\ket{n_+,n_-}$ 也可以诠释为 $\bigl(\hat{\bm J}^2,\,\hat{J}_3\bigr)$ 的共同本征态，求出相应的本征值并确定相应的角量子数和磁量子数.

   **【解答】** 1 候选角动量算符中涉及 $a\ad_+a_+$，$a\ad_+a_-$，$a\ad_-a_+$ 和 $a\ad_-a_-$ 这四个由谐振子占有数升降算符构成的二次型：

   $$
   \begin{aligned}
   &[a\ad_+a_+,\,a\ad_+a_-]=a\ad_+[a_+,\,a\ad_+]a_-=a\ad_+a_-,\\
   &[a\ad_+a_+,\,a\ad_-a_+]=a\ad_-[a\ad_+,\,a_+]a_+=-a\ad_-a_+,\\
   &[a\ad_+a_+,\,a\ad_-a_-]=0,\\
   &[a\ad_+a_-,\,a\ad_-a_+]=a\ad_+[a_-,\,a\ad_-]a_++a\ad_-[a\ad_+,\,a_+]a_-=a\ad_+a_+-a\ad_-a_-,\\
   &[a\ad_+a_-,\,a\ad_-a_-]=a\ad_+[a_-,\,a\ad_-]a_-=a\ad_+a_-,\\
   &[a\ad_-a_+,\,a\ad_-a_-]=a\ad_-[a\ad_-,\,a_-]a_+=-a\ad_-a_+
   \end{aligned}
   $$

   所以，

   $$
   \begin{aligned}
   [J_1,\,J_2]&=\frac{\hbar^2}{4i}\bigl[a\ad_+a_-+a\ad_-a_+,\ a\ad_+a_--a\ad_-a_+\bigr]=\frac{i\hbar^2}{2}\bigl[a\ad_+a_-,\,a\ad_-a_+\bigr]\\
   &=i\hbar\frac{\hbar}{2}\bigl(a\ad_+a_+-a\ad_-a_-\bigr)=i\hbar J_3,\\[4pt]
   [J_2,\,J_3]&=\frac{\hbar^2}{4i}\bigl[a\ad_+a_--a\ad_-a_+,\ a\ad_+a_+-a\ad_-a_-\bigr]\\
   &=\frac{i\hbar^2}{2}\bigl(a\ad_+a_-+a\ad_-a_+\bigr)=i\hbar J_1,\\[4pt]
   [J_3,\,J_1]&=\frac{\hbar^2}{4}\bigl[a\ad_+a_+-a\ad_-a_-,\ a\ad_+a_-+a\ad_-a_+\bigr]=\frac{\hbar^2}{2}\bigl(a\ad_+a_--a\ad_-a_+\bigr)\\
   &=i\hbar\frac{\hbar}{2i}\bigl(a\ad_+a_--a\ad_-a_+\bigr)=i\hbar J_2.
   \end{aligned}
   $$

   所以，这些线性厄米算符服从对易关系 $[J_i,\,J_j]=i\hbar\epsilon_{ijk}J_k$，表明它们可以诠释为角动量算符的笛卡尔分量算符. 注意到：

   $$
   \hat{N}^2=\bigl(\hat{N}_++\hat{N}_-\bigr)^2=\hat{N}_+^2+\hat{N}_-^2+2\hat{N}_+\hat{N}_-
   $$

   我们有：

   $$
   \hat{J}_3^{\,2}=\frac{\hbar^2}{4}\bigl(\hat{N}_+-\hat{N}_-\bigr)^2=\frac{\hbar^2}{4}\bigl(\hat{N}_+^2+\hat{N}_-^2-2\hat{N}_+\hat{N}_-\bigr)=\frac{\hbar^2}{4}\bigl(\hat{N}^2-4\hat{N}_+\hat{N}_-\bigr)
   $$

   $$
   \begin{aligned}
   \hat{J}_1^{\,2}&=\frac{\hbar^2}{4}\bigl(\hat{a}\ad_+\hat{a}_-+\hat{a}\ad_-\hat{a}_+\bigr)\bigl(\hat{a}\ad_+\hat{a}_-+\hat{a}\ad_-\hat{a}_+\bigr)\\
   &=\frac{\hbar^2}{4}\Bigl[(\hat{a}\ad_+)^2(\hat{a}_-)^2+(\hat{a}\ad_-)^2(\hat{a}_+)^2+\hat{a}\ad_+\hat{a}_+\hat{a}_-\hat{a}\ad_-+\hat{a}\ad_-\hat{a}_-\hat{a}_+\hat{a}\ad_+\Bigr]
   \end{aligned}
   $$

   亦即，

   $$
   \begin{aligned}
   \hat{J}_1^{\,2}&=\frac{\hbar^2}{4}\Bigl[(\hat{a}\ad_+)^2(\hat{a}_-)^2+(\hat{a}\ad_-)^2(\hat{a}_+)^2+\hat{a}\ad_+\hat{a}_++\hat{a}\ad_+\hat{a}_+\hat{a}\ad_-\hat{a}_-\\
   &\qquad\quad+\hat{a}\ad_-\hat{a}_-+\hat{a}\ad_-\hat{a}_-\hat{a}\ad_+\hat{a}_+\Bigr]\\
   &=\frac{\hbar^2}{4}\Bigl[(\hat{a}\ad_+)^2(\hat{a}_-)^2+(\hat{a}\ad_-)^2(\hat{a}_+)^2+\hat{N}+2\hat{N}_+\hat{N}_-\Bigr]
   \end{aligned}
   $$

   同理，

   $$
   \hat{J}_2^{\,2}=-\frac{\hbar^2}{4}\Bigl[(\hat{a}\ad_+)^2(\hat{a}_-)^2+(\hat{a}\ad_-)^2(\hat{a}_+)^2-\hat{N}-2\hat{N}_+\hat{N}_-\Bigr]
   $$

   综合以上结果，我们有：

   $$
   \begin{aligned}
   \hat{J}^2=\hat{J}_1^{\,2}+\hat{J}_2^{\,2}+\hat{J}_3^{\,2}&=\frac{\hbar^2}{2}\bigl(\hat{N}+2\hat{N}_+\hat{N}_-\bigr)+\frac{\hbar^2}{4}\bigl(\hat{N}^2-4\hat{N}_+\hat{N}_-\bigr)\\
   &=\frac{\hbar^2}{4}\hat{N}\bigl(\hat{N}+2\bigr)
   \end{aligned}
   $$

   2 因为 $\ket{n_+,n_-}$ 是占有数算符 $\hat{N}_+$ 和 $\hat{N}_-$ 的共同本征态，

   $$
   \hat{N}_+\ket{n_+,n_-}=n_+\ket{n_+,\,n_-},\qquad\hat{N}_-\ket{n_+,\,n_-}=n_-\ket{n_+,\,n_-}
   $$

   而

   $$
   \hat{J}_3=\frac{\hbar}{2}\bigl(\hat{N}_+-\hat{N}_-\bigr),\qquad\hat{\bm J}^2=\frac{\hbar^2}{4}\bigl(\hat{N}_++\hat{N}_-\bigr)\bigl(\hat{N}_++\hat{N}_-+2\bigr)
   $$

   所以，

   $$
   \begin{aligned}
   \hat{J}_3\ket{n_+,\,n_-}&=\frac{\hbar}{2}(n_+-n_-)\ket{n_+,\,n_-},\\
   \hat{\bm J}^2\ket{n_+,\,n_-}&=\frac{\hbar^2}{4}(n_++n_-)(n_++n_-+2)\ket{n_+,\,n_-}
   \end{aligned}
   $$

   故角量子数与磁量子数分别为 $j=(n_++n_-)/2$ 与 $m_j=(n_+-n_-)/2$.
