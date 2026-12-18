---
title: "2019 年秋季学期量子力学（A）期末试卷参考解答"
---

# 2019 年秋季学期量子力学（A）期末试卷参考解答

<div class="exam-links">

阅读：[试题](/physics/quantum-mechanics/2019-fall-final) / **答案** / [试题+答案](/physics/quantum-mechanics/2019-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2019-fall-final-answers.pdf) · [⬇️ 下载 PDF（113 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2019-fall-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2019-fall-final/2019-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2019-fall-final.pdf)

</div>

## 一、简答题（20 分，每题 4 分）

1. 引入动量表象波函数

   $$
   \varphi(p,t)=\frac{1}{\sqrt{2\pi\hbar} }\int\psi(x,t)\exp(-ipx/\hbar)\,dx,
   $$

   薛定谔方程表为：

   $$
   i\hbar\frac{\partial}{\partial t}\varphi(p,t)=\frac{p^2}{2\mu}\varphi(p,t)+i\hbar K\frac{\partial}{\partial p}\varphi(p,t).
   $$

2. 所给代数关系杜绝了 $\hat a=\hat a^\dagger$ 的可能性，所以 $\hat a$ 不是厄米算符、无资格作为量子力学体系的力学量算符.

3. 守恒量有 $\hat H$，$\hat{\vec L}^2$，$\hat{\vec S}^2=\dfrac34\hbar^2$，$\hat{\vec J}^2$ 和 $\hat{\vec J}=\hat{\vec L}+\hat{\vec S}$. 其中 $\hat{\vec S}^2$ 平庸，可以不计入.

4. $\displaystyle\langle E\rangle=-\frac{11}{24}E_0$.

5. $s_{2z}$ 的测量值只能是 $s_{2z}=-\dfrac{\hbar}{2}$.

## 二、单项选择题（20 分，每题 5 分）

1. D

2. C

3. A

   解释（对考生无此要求）：第二次测量前体系所处的初态为：

   $$
   |\psi_0\rangle=\begin{bmatrix}\cos(\pi/8)\\ \sin(\pi/8)\end{bmatrix}
   $$

   而 $\hat S_y$ 属于本征值 $\hbar/2$ 的本征态矢量为 $\left|S_y,\dfrac\hbar2\right\rangle=\dfrac{1}{\sqrt2}\begin{pmatrix}1\\ i\end{pmatrix}$. 所以，在 $|\psi_0\rangle$ 态下测量 $S_y$ 得到测量值 $\hbar/2$ 的概率为：

   $$
   P=\left|\left\langle S_y,\frac\hbar2\middle|\psi_0\right\rangle\right|^2=\frac12\left|\left(\cos\frac\pi8-i\sin\frac\pi8\right)\right|^2=\frac12\left|\exp(-i\pi/8)\right|^2=\frac12
   $$

4. C

## 三、计算题（四道题目中任选三题，共 60 分，每题 20 分. 若四题全做，则仅考虑前三题的分数，第四题的分数不再重复计入）

1.  1 $\psi_E(\vec r)$ 满足的定态薛定谔方程为：

   $$
   \left[-\frac{\hbar^2}{2\mu}\nabla^2+Kr\right]\psi_E=E\psi_E \tag{1}
   $$

   在球坐标系中，倘若设 $\psi_E=R(r)\mathscr{Y}_{lm}(\theta,\phi)$，则因

   $$
   \nabla^2=\frac{1}{r^2}\frac{\partial}{\partial r}\left(r^2\frac{\partial}{\partial r}\right)-\frac{\hat L^2}{\hbar^2r^2}
   $$

   式中 $\hat L^2$ 为轨道角动量平方算符，$\hat L^2\mathscr{Y}_{lm}=\hbar^2l(l+1)\mathscr{Y}_{lm}$，我们看到径向波函数 $R(r)$ 满足的方程是：

   $$
   \left[-\frac{\hbar^2}{2\mu}\frac{d}{dr}\left(r^2\frac{d}{dr}\right)+\frac{\hbar^2l(l+1)}{2\mu r^2}+Kr\right]R=ER \tag{2}
   $$

   再令 $R(r)=u(r)/r$，(2) 式可改写为：

   $$
   \left[-\frac{\hbar^2}{2\mu K}\frac{d^2}{dr^2}+\frac{\hbar^2l(l+1)}{2\mu Kr^2}+r\right]u=\frac EKu \tag{3}
   $$

   现设 $r=\sqrt[3]{\dfrac{\hbar^2}{2\mu K} }\,\rho$，可把 (3) 式写为：

   $$
   \sqrt[3]{\frac{\hbar^2}{2\mu K} }\left[-\frac{d^2}{d\rho^2}+\frac{l(l+1)}{\rho^2}+\rho\right]u=\frac EKu
   $$

   亦即：

   $$
   \left[-\frac{d^2}{d\rho^2}+\frac{l(l+1)}{\rho^2}+\rho\right]u=\varepsilon u \tag{4}
   $$

   这里，$\varepsilon=\sqrt[3]{\dfrac{2\mu}{K^2\hbar^2} }\,E$.

    2 若 $\rho\to0$，方程 (4) 可近似表为：

   $$
   -\frac{d^2u}{d\rho^2}+\frac{l(l+1)}{\rho^2}u\approx0 \tag{5}
   $$

   试取方程 (5) 的特征解 $u\sim\rho^s$，可知 $s(s-1)-l(l+1)=0$. 所以，$s=l+1$ 或者 $s=-l$. 但 $u\sim\rho^{-l}$ 不满足径向波函数在 $\rho\sim0$ 处的自然边界条件，舍去. 因此，$u(\rho)$ 在 $\rho\approx0$ 处的渐近行为是：

   $$
   u(\rho)\sim\rho^{l+1},\qquad l=0,\ 1,\ 2,\ \cdots \tag{6}
   $$

    3 结合 (6) 式与题设的压制因子，我们取变分法需要的试探波函数为：

   $$
   u(\alpha,\rho)=A(\alpha)\rho^{l+1}\exp(-\alpha\rho),\qquad\alpha>0 \tag{7}
   $$

   这里 $A(\alpha)$ 是归一化常数，

   $$
   1=\int_0^\infty u^2d\rho=A^2\int_0^\infty\rho^{2l+2}\exp(-2\alpha\rho)=A^2(2\alpha)^{-2l-3}\Gamma(2l+3)=A^2\frac{(2l+2)!}{(2\alpha)^{2l+3} }
   $$

   所以，

   $$
   A(\alpha)=\sqrt{\frac{(2\alpha)^{2l+3} }{(2l+2)!} }
   $$

   归一化的试探波函数写为：

   $$
   u(\alpha,\rho)=\sqrt{\frac{(2\alpha)^{2l+3} }{(2l+2)!} }\,\rho^{l+1}\exp(-\alpha\rho) \tag{8}
   $$

   现在计算有效哈密顿算符 $\hat H_{\mathrm{eff} }=-\dfrac{d^2}{d\rho^2}+\dfrac{l(l+1)}{\rho^2}+\rho$ 在 $u(\alpha,\rho)$ 下的平均值. 注意到：

   $$
   \begin{aligned}
   \hat H_{\mathrm{eff} }u(\alpha,\rho)&=\sqrt{\frac{(2\alpha)^{2l+3} }{(2l+2)!} }\left[-\frac{d^2}{d\rho^2}+\frac{l(l+1)}{\rho^2}+\rho\right]\left[\rho^{l+1}\exp(-\alpha\rho)\right]\\
   &=\sqrt{\frac{(2\alpha)^{2l+3} }{(2l+2)!} }\left[\rho^{l+2}-\alpha^2\rho^{l+1}+2\alpha(l+1)\rho^l\right]\exp(-\alpha\rho)
   \end{aligned}
   $$

   所以，

   $$
   \begin{aligned}
   \langle H_{\mathrm{eff} }\rangle_\alpha&=\int_0^\infty u^*(\alpha,\rho)\hat H_{\mathrm{eff} }u(\alpha,\rho)\,d\rho\\
   &=\frac{(2\alpha)^{2l+3} }{(2l+2)!}\int_0^\infty\rho^{l+1}\left[\rho^{l+2}-\alpha^2\rho^{l+1}+2\alpha(l+1)\rho^l\right]\exp(-2\alpha\rho)\,d\rho\\
   &=\frac{1}{(2l+2)!}\left[\frac{1}{2\alpha}\Gamma(2l+4)-\alpha^2\Gamma(2l+3)+4\alpha^2(l+1)\Gamma(2l+2)\right]\\
   &=\frac{1}{2\alpha}\left[2\alpha^3+2l+3\right]
   \end{aligned}
   $$

   令 $\dfrac{\partial}{\partial\alpha}\langle H_{\mathrm{eff} }\rangle_\alpha=0$，知变分参数 $\alpha$ 的最佳取值为：$\alpha=\sqrt[3]{\dfrac{2l+3}{4} }$. 所以，无量纲能级 $\varepsilon$ 的近似值是：

   $$
   \varepsilon\approx\langle H_{\mathrm{eff} }\rangle_\alpha\Big|_{\alpha=\sqrt[3]{\frac{2l+3}{4} } }=3\sqrt[3]{\frac{(2l+3)^2}{16} } \tag{9}
   $$

2. 粒子自旋部分的 Hamilton 算符为：

   $$
   H_{\mathrm{spin} }=-\boldsymbol{\mu}\cdot\boldsymbol{B}=-\frac12\hbar\omega\sigma_z
   $$

   其中 $\omega=\gamma B$，$\sigma_z$ 为 Pauli 矩阵. $H_{\mathrm{spin} }$ 的本征值为 $\mp\dfrac12\hbar\omega$，相应的本征态为 $|z\pm\rangle$：

   $$
   |z+\rangle=\begin{pmatrix}1\\0\end{pmatrix},\qquad|z-\rangle=\begin{pmatrix}0\\1\end{pmatrix}
   $$

    1 因为，

   $$
   \begin{aligned}
   |x+\rangle&=\frac{1}{\sqrt2}\begin{pmatrix}1\\1\end{pmatrix}=\frac{1}{\sqrt2}\bigl[|z+\rangle+|z-\rangle\bigr],\\
   |x-\rangle&=\frac{1}{\sqrt2}\begin{pmatrix}1\\-1\end{pmatrix}=\frac{1}{\sqrt2}\bigl[|z+\rangle-|z-\rangle\bigr]
   \end{aligned}
   $$

   我们可以把初始时刻电子的量子态等价地表示为：

   $$
   |\psi(0)\rangle=\frac12\bigl[|\varphi_1\rangle+|\varphi_2\rangle\bigr]\otimes|z+\rangle+\frac12\bigl[|\varphi_1\rangle-|\varphi_2\rangle\bigr]\otimes|z-\rangle
   $$

   倘若体系自然演化到 $t$ 时刻，其量子态态矢量应为：

   $$
   \begin{aligned}
   |\psi(t)\rangle&=\frac12\left[|\varphi_1\rangle e^{-iE_1t/\hbar}+|\varphi_2\rangle e^{-iE_2t/\hbar}\right]\otimes|z+\rangle e^{i\omega t/2}\\
   &\qquad+\frac12\left[|\varphi_1\rangle e^{-iE_1t/\hbar}-|\varphi_2\rangle e^{-iE_2t/\hbar}\right]\otimes|z-\rangle e^{-i\omega t/2}\\
   &=\frac12|\varphi_1\rangle e^{-iE_1t/\hbar}\otimes\left[|z+\rangle e^{i\omega t/2}+|z-\rangle e^{-i\omega t/2}\right]\\
   &\qquad+\frac12|\varphi_2\rangle e^{-iE_2t/\hbar}\otimes\left[|z+\rangle e^{i\omega t/2}-|z-\rangle e^{-i\omega t/2}\right]
   \end{aligned}
   $$

    2 注意到：

   $$
   |z+\rangle=\frac{1}{\sqrt2}\bigl[|x+\rangle+|x-\rangle\bigr],\qquad|z-\rangle=\frac{1}{\sqrt2}\bigl[|x+\rangle-|x-\rangle\bigr]
   $$

   我们还可以把 $|\psi(t)\rangle$ 写为：

   $$
   \begin{aligned}
   |\psi(t)\rangle&=\frac{1}{\sqrt2}|\varphi_1\rangle e^{-iE_1t/\hbar}\otimes\bigl[|x+\rangle\cos(\omega t/2)+i|x-\rangle\sin(\omega t/2)\bigr]\\
   &\qquad+\frac{1}{\sqrt2}|\varphi_2\rangle e^{-iE_2t/\hbar}\otimes\bigl[i|x+\rangle\sin(\omega t/2)+|x-\rangle\cos(\omega t/2)\bigr]
   \end{aligned}
   $$

   因此，

   $$
   \langle x+|\psi(t)\rangle=\frac{1}{\sqrt2}|\varphi_1\rangle e^{-iE_1t/\hbar}\cos(\omega t/2)+\frac{i}{\sqrt2}|\varphi_2\rangle e^{-iE_2t/\hbar}\sin(\omega t/2)
   $$

   其模方就是所要求计算的概率：

   $$
   P=\left|\langle x+|\psi(t)\rangle\right|^2=\frac12\left[\sin^2(\omega t/2)+\cos^2(\omega t/2)\right]=\frac12
   $$

3.  1 CSCO 可以选为 $(H,\vec L^2,L_z,\vec S^2,S_z)$，依次分别为两体质心系中的 Hamilton 量、轨道角动量平方和其第三分量、总自旋平方和其第三分量，其中 Hamilton 量，

   $$
   H=T+V=\frac{\vec p^{\,2} }{2\mu}-kr^2\vec\sigma_1\cdot\vec\sigma_2
   $$

   而折合质量为 $\mu=m/2$.

    2 在 $(H,\vec L^2,L_z,\vec S^2,S_z)$ 的共同本征态下，$\vec\sigma_1\cdot\vec\sigma_2$ 具有确定的值. 势能函数中的因子 $r^2$ 在 $r\to\infty$ 时趋于无穷大，欲存在束缚定态，势场必定等效于三维各向同性简谐振子的无限深球对称势阱，这要求 $k\vec\sigma_1\cdot\vec\sigma_2<0$. 由于

   $$
   \vec\sigma_1\cdot\vec\sigma_2=\frac12\left[(\vec\sigma_1+\vec\sigma_2)^2-\vec\sigma_1^{\,2}-\vec\sigma_2^{\,2}\right]=\frac12(\vec\sigma_1+\vec\sigma_2)^2-3
   $$

   对自旋三重态，$\vec\sigma_1\cdot\vec\sigma_2=1>0$. 对自旋单态，$\vec\sigma_1\cdot\vec\sigma_2=-3<0$. 只有当两粒子体系处于自旋单态才可能形成束缚定态，此时 Hamilton 算符可等效地表为：

   $$
   H=\frac{\vec p^{\,2} }{2\mu}+3kr^2=\frac{\vec p^{\,2} }{2\mu}+\frac12\mu\omega^2r^2
   $$

   式中 $\omega=\sqrt{\dfrac{6k}{\mu} }$. 与三维各向同性谐振子结果比较，得体系能级为：

   $$
   E_N=\left(N+\frac32\right)\hbar\omega,\qquad(N=0,\ 1,\ 2,\ \cdots)
   $$

   其中 $N=2n_r+l$，这里 $l$ 为角量子数，$n_r$ 为径向波函数节点数. 主量子数为 $N$ 的能级，其简并度取决于轨道角动量平方和其第三分量的可能取值. 考虑到束缚态自旋只能是单态且全同 Fermi 子体系的完整波函数必须具有交换反对称性，体系的轨道波函数应具有交换对称性，即角量子数 $l$ 只能取偶数. 从而 $N$ 也只能取偶数. 这样该能级简并度为：

   $$
   f_N=\sum_{l=0,\,2,\,4,\,\cdots\cdots}^{N}(2l+1)=\frac12(N+1)(N+2)
   $$

    3 体系基态相应于 $n_r=l=0$，其完整波函数具有形式：

   $$
   \psi_G(\vec r,\ \sigma_{1z},\ \sigma_{2z})\sim\exp\left(-\frac12\alpha^2r^2\right)\chi_{00}
   $$

   式中 $\alpha=\sqrt{\dfrac{\mu\omega}{\hbar} }=\sqrt{\dfrac{\sqrt{6k\mu} }{\hbar} }$，而 $\chi_{00}$ 为自旋单态波函数.

4. 精确到玻恩一级近似，散射振幅为：

   $$
   f_B(\theta)=-\frac{2\mu}{\hbar^2q}\int_0^\infty rV(r)\sin(qr)\,dr=\frac{2\mu V_0}{\hbar^2q}\int_0^a r\sin(qr)\,dr
   $$

   式中 $\theta$ 是散射角，$q=2k\sin\dfrac\theta2$，$k=\sqrt{2\mu E}/\hbar$. 上述积分可简化为：

   $$
   f_B(\theta)=\frac{2\mu V_0}{\hbar^2q^3}\int_0^{qa}x\sin(x)\,dx=\frac{2\mu V_0}{\hbar^2q^3}\left[\sin(qa)-(qa)\cos(qa)\right]=\frac{2\mu V_0a^2}{\hbar^2q}j_1(qa)
   $$

   微分散射截面求得为：

   $$
   \sigma(\theta)=|f_B(\theta)|^2=\left(\frac{2\mu V_0a^2}{\hbar^2q}\right)^2\left[j_1(qa)\right]^2
   $$

   总散射截面是：

   $$
   \begin{aligned}
   \sigma_T&=2\pi\int_0^\pi\sigma(\theta)\sin\theta\,d\theta=8\pi\int_0^\pi\sigma(\theta)\sin\frac\theta2\,d\left(\sin\frac\theta2\right)=\frac{2\pi}{k^2}\int_0^{2k}\sigma(\theta)q\,dq\\
   &=\frac{2\pi}{k^2}\left(\frac{2\mu V_0a^2}{\hbar^2}\right)^2\int_0^{2k}\frac1q\left[j_1(qa)\right]^2dq=\frac{\pi}{\mu E}\left(\frac{2\mu V_0a^2}{\hbar}\right)^2\int_0^{2ka}\frac1\xi\left[j_1(\xi)\right]^2d\xi\\
   &=\frac{\pi}{8\mu E}\left(\frac{2\mu V_0a^2}{\hbar}\right)^2\frac{1}{(2ka)^4}\left[2(2ka)^4-2(2ka)^2+4ka\sin(4ka)+\cos(4ka)-1\right]
   \end{aligned}
   $$
