---
title: "2021 年秋季学期量子力学（A）期末试卷（杨焕雄班）参考解答"
---

# 2021 年秋季学期量子力学（A）期末试卷（杨焕雄班）参考解答

<div class="exam-links">

阅读：[试题](/physics/quantum-mechanics/2021-fall-final) / **答案** / [试题+答案](/physics/quantum-mechanics/2021-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2021-fall-final-answers.pdf) · [⬇️ 下载 PDF（112 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2021-fall-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2021-fall-final/2021-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2021-fall-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2021-fall-final-2.pdf)

</div>

**若干提示：**

1. 全卷共 5 题，每题 20 分.
2. 利用极角 $\theta$ 和方位角 $\phi$，可以把 $(\theta,\phi)$ 方向的单位矢量 $\bm{n}$ 在笛卡尔直角坐标系中表为：

   $$
   \bm{n}=\bm{e}_3\cos\theta+\bm{e}_1\sin\theta\cos\phi+\bm{e}_2\sin\theta\sin\phi
   $$

   所以在泡利表象中，

   $$
   \bm{\sigma}\cdot\bm{n}=\begin{pmatrix}\cos\theta & \sin\theta\,e^{-i\phi}\\ \sin\theta\,e^{i\phi} & -\cos\theta\end{pmatrix}
   $$

3. 球贝塞尔函数具有近似表达式：

   $$
   j_l(x)\Big|_{x\ll1}\approx\frac{x^l}{(2l+1)!!}
   $$

4. 几个可能有用的积分公式：

   $$
   \begin{aligned}
   \int_0^a\!\!\int_0^a dxdy\;V(x,y)\frac{\sin\left(\frac{\pi x}{a}\right)\sin\left(\frac{\pi y}{a}\right)}{a^2}
   &=V_0\left(\frac{b}{a}-\frac{\pi^2b^3}{6a^3}+O\left(b^4\right)\right)\\
   \int_0^a\!\!\int_0^a dxdy\;V(x,y)\frac{\sin^2\left(\frac{\pi x}{a}\right)\sin^2\left(\frac{\pi y}{a}\right)}{a^2}
   &=V_0\left(\frac{3b}{4a}-\frac{\pi^2b^3}{6a^3}+O\left(b^4\right)\right)\\
   \int_0^a\!\!\int_0^a dxdy\;V(x,y)\frac{\sin\left(\frac{2\pi x}{a}\right)\sin\left(\frac{2\pi y}{a}\right)}{a^2}
   &=V_0\left(\frac{b}{a}-\frac{2\pi^2b^3}{3a^3}+O\left(b^4\right)\right)\\
   \int_0^a\!\!\int_0^a dxdy\;V(x,y)\frac{\sin^2\left(\frac{2\pi x}{a}\right)\sin^2\left(\frac{\pi y}{a}\right)}{a^2}
   &=V_0\left(\frac{b}{2a}+O\left(b^4\right)\right)\\
   \int_0^a\!\!\int_0^a dxdy\;V(x,y)\frac{\sin\left(\frac{\pi x}{a}\right)\sin\left(\frac{2\pi x}{a}\right)\sin\left(\frac{\pi y}{a}\right)\sin\left(\frac{2\pi y}{a}\right)}{a^2}
   &=V_0\left(\frac{b}{2a}-\frac{5\pi^2b^3}{12a^3}+O\left(b^4\right)\right)\\
   \int_0^a\!\!\int_0^a dxdy\;V(x,y)\frac{\sin^2\left(\frac{2\pi x}{a}\right)\sin^2\left(\frac{2\pi y}{a}\right)}{a^2}
   &=V_0\left(\frac{3b}{4a}-\frac{2\pi^2b^3}{3a^3}+O\left(b^4\right)\right)
   \end{aligned}
   $$

1. 按照微扰论的零级近似，散射波 $l$ 分波的相移 $\delta_l$ 满足：

   $$
   \sin\delta_l\approx-\frac{2\mu k}{\hbar^2}\int_0^\infty V(r)\,[j_l(kr)]^2\,r^2dr=-\beta\,ka\,[j_l(ka)]^2\approx-\beta\,\frac{(ka)^{2l+1} }{[(2l+1)!!]^2}
   $$

   因为 $ka\ll1$，只需要考虑 $l=0$ 的 $s$ 分波相移对散射振幅的贡献：

   $$
   \delta_0\approx\sin\delta_0\approx-\beta ka
   $$

   所以，散射振幅为：

   $$
   f(\theta)\approx\frac{1}{k}\exp(i\delta_0)\sin\delta_0=-\beta a\exp(-i\beta ka)
   $$

   微分散射截面与总截面分别为：

   $$
   \sigma(\theta)=\left|f(\theta)\right|^2\approx\beta^2a^2
   $$

   和

   $$
   \sigma_T\approx4\pi\beta^2a^2
   $$

**blue!70!black 相移的计算也可以直接求解薛定谔方程：**
   $l$ 分波的径向波函数 $u_l(r)$ 服从的薛定谔方程为：

   $$
   \frac{\mathrm{d}^2u_l(r)}{\mathrm{d}r^2}-\frac{l(l+1)}{r^2}u_l(r)+\left[k^2-\frac{2\mu}{\hbar^2}V(r)\right]u_l(r)=0,\quad k^2=\frac{2\mu E}{\hbar^2}>0
   $$

   对于题设的球壳势场，$s$ 分波 $u_0(r)$ 满足如下薛定谔方程，

   $$
   \frac{\mathrm{d}^2u_0(r)}{\mathrm{d}r^2}+\left[k^2-\frac{\beta}{a}\delta(r-a)\right]u_0(r)=0
   $$

   倘若 $r\neq a$，上式简化为：

   $$
   \frac{\mathrm{d}^2u_0(r)}{\mathrm{d}r^2}+k^2u_0(r)=0
   $$

   其满足散射问题的解是：

   $$
   u_0(r)=A\sin(kr)\Theta(a-r)+B\sin(kr+\delta_0)\Theta(r-a)
   $$

   $r=a$ 处 $u_0(r)$ 须满足边界条件：

   $$
   u_0(a+\epsilon)=u_0(a+\epsilon)\text{（原文如此）},\quad u_0'(a+\epsilon)-u_0'(a-\epsilon)=\frac{\beta}{a}u_0(a)
   $$

   亦即，

   $$
   A\sin(ka)=B\sin(ka+\delta_0),\quad A\left[k\cos(ka)+\frac{\beta}{a}\sin(ka)\right]=Bk\cos(ka+\delta_0)
   $$

   联立此二式求解，得：

   $$
   \tan(ka+\delta_0)=\frac{\tan(ka)}{1+\frac{\beta}{ka}\tan(ka)},\quad\to\ \tan\delta_0=-\frac{2\beta\sin^2(ka)}{2(ka)+\beta\sin(2ka)}
   $$

   因为 $0<ka\ll1$，$\to\ \sin(ka)\approx ka,\ \sin(2ka)\approx2ka$，上面得出的相移表达式还可以进一步简化为：

   $$
   \delta_0\approx\sin\delta_0\approx\tan\delta_0\approx-\frac{\beta(ka)}{1+\beta}\approx-\beta(ka)
   $$

   最后一步使用了 $0<\beta\ll1$ 的题设条件. 显然，这与直接使用微扰论求出的相移表达式一致，但计算啰嗦了.

2. 1 氢原子的能量本征值方程是

   $$
   H\psi_{nlm}(\bm{r})=E_n\psi_{nlm}(\bm{r}),\quad E_n=\frac{E_1}{n^2},\quad E_1=-\frac{\mu e^4}{2\hbar^2}
   $$

   所以，

   $$
   \begin{aligned}
   \Psi(\bm{r},t)&=\exp\left(-iHt/\hbar\right)\Psi(\bm{r},0)\\
   &=\frac{1}{\sqrt5}\exp\left(-iHt/\hbar\right)\Big[\sqrt3\,\psi_{100}(\bm{r})+\psi_{211}(\bm{r})-i\,\psi_{21,-1}(\bm{r})\Big]\\
   &=\frac{1}{\sqrt5}\Big[\sqrt3\,e^{-iE_1t/\hbar}\psi_{100}(\bm{r})+e^{-iE_1t/4\hbar}\psi_{211}(\bm{r})-i\,e^{-iE_1t/4\hbar}\psi_{21,-1}(\bm{r})\Big]
   \end{aligned}
   $$

   2 $\Psi(\bm{r},t)$ 态下体系能量的系综平均值为：

   $$
   \langle E\rangle=\frac{1}{5}\left[3E_1+2\times\frac{E_1}{4}\right]=\frac{7E_1}{10}=-\frac{7\mu e^4}{20\hbar^2}
   $$

   它不随时间变化。

   3 $t$ 时刻体系轨道角动量量子数取值 $l=m=1$ 的概率为：

   $$
   P_{l=m=1}=\left|\frac{1}{\sqrt5}\exp\left(-iE_1t/4\hbar\right)\right|^2=\frac{1}{5}=0.2
   $$

   4 测量完成后，体系所处的量子态为 $\psi_{21,-1}(\bm{r})$.

3. 1 设 $\ket{n}$ 是哈密顿算符 $\hat H$ 与力学量算符 $\hat A$ 的某个共同本征态，

   $$
   \hat H\ket{n}=\epsilon_n\ket{n},\quad \hat A\ket{n}=a_n\ket{n}
   $$

   按题设，$a_n\neq0$. 因为 $\big[\hat B,\hat H\big]=0$ 与 $\hat A\hat B+\hat B\hat A=0$，我们看到：

   $$
   \hat H\left[\hat B\ket{n}\right]=\hat B\left[\hat H\ket{n}\right]=\hat B\left[\epsilon_n\ket{n}\right]=\epsilon_n\left[\hat B\ket{n}\right]
   $$

   以及，

   $$
   \hat A\left[\hat B\ket{n}\right]=-\hat B\left[\hat A\ket{n}\right]=-\hat B\left[a_n\ket{n}\right]=-a_n\left[\hat B\ket{n}\right]
   $$

   前一个方程表明 $\ket{n}$ 与 $\hat B\ket{n}$ 均是哈密顿算符 $\hat H$ 属于同一本征值 $\epsilon_n$ 的本征矢量，后一方程表明 $\ket{n}$ 与 $\hat B\ket{n}$ 是另一力学量算符 $\hat A$ 属于不同本征值 $a_n$ 与 $-a_n$ 的本征矢量. 所以，

   $$
   \hat B\ket{n}\neq b_n\ket{n},\quad \langle n|\hat B|n\rangle=0
   $$

   亦即能量本征值 $\epsilon_n$ 是简并的. 鉴于 $\epsilon_n$ 选择上的任意性，我们得知体系的所有能量本征值均是简并的.

   2 很明显，

   $$
   \mathrm{tr}\big(\hat B\big)=\sum_n\langle n|\hat B|n\rangle=\sum_n0=0
   $$

   因为 $\ket{n}$ 与 $\hat B\ket{n}$ 成对出现，它们分别是力学量算符 $\hat A$ 属于本征值 $a_n$ 与 $-a_n$ 的归一化本征矢量，

   $$
   \langle n|n\rangle=1,\quad \left[\bra{n}\hat B^\dagger\right]\left[\hat B\ket{n}\right]=\langle n|\hat B^2|n\rangle=1
   $$

   我们有：

   $$
   \begin{aligned}
   \mathrm{tr}\big(\hat A\big)&=\sum_n\langle n|\hat A|n\rangle=\frac12\sum_n\langle n|\hat A|n\rangle+\frac12\sum_n\left[\bra{n}\hat B^\dagger\right]\hat A\left[\hat B\ket{n}\right]\\
   &=\frac12\sum_n\langle n|\big(\hat A+\hat B\hat A\hat B\big)|n\rangle\\
   &=\frac12\sum_n a_n\langle n|\big(\hat I-\hat B^2\big)|n\rangle\\
   &=\frac12\sum_n a_n\,(1-1)\\
   &=0
   \end{aligned}
   $$

**blue!70!black 文昊助教提供了更简洁的证明方法：**
   因为力学量算符 $\hat A$ 与 $\hat B$ 均无零本征值，它们的逆算符必然存在. 因此二者的反对易意味着

   $$
   \hat A=-\hat B^{-1}\hat A\hat B,\quad \hat B=-\hat A^{-1}\hat B\hat A
   $$

   所以，

   $$
   \mathrm{tr}\big(\hat A\big)=-\,\mathrm{tr}\big(\hat B^{-1}\hat A\hat B\big)=\mathrm{tr}\big(\hat A\hat B\hat B^{-1}\big)=-\,\mathrm{tr}\big(\hat A\big),\quad\to\ \mathrm{tr}\big(\hat A\big)=0
   $$

   同理有 $\mathrm{tr}\big(\hat B\big)=0$.

4. 1 因为 $\sigma_i\sigma_j=\delta_{ij}+i\epsilon_{ijk}\sigma_k$，倘若设 $\bm{\sigma}\cdot\bm{n}$ 的本征值方程为 $\bm{\sigma}\cdot\bm{n}\ket{\lambda}=\lambda\ket{\lambda}$，不难看到：

   $$
   \lambda^2\ket{\lambda}=(\bm{\sigma}\cdot\bm{n})^2\ket{\lambda}=\sigma_i\sigma_jn_in_j\ket{\lambda}=(\delta_{ij}+i\epsilon_{ijk}\sigma_k)n_in_j\ket{\lambda}=n_in_i\ket{\lambda}=\ket{\lambda}
   $$

   所以：

   $$
   \lambda^2=1,\qquad \lambda=\pm1
   $$

   在泡利表象中，$\bm{\sigma}\cdot\bm{n}$ 属于本征值 $\lambda_\uparrow=1$ 的归一化本征矢量可取为：

   $$
   \ket{\uparrow}=\begin{bmatrix}\cos(\theta/2)\\ \sin(\theta/2)\,e^{i\phi}\end{bmatrix}=\cos(\theta/2)\Ket{\frac12}+\sin(\theta/2)\,e^{i\phi}\Ket{-\frac12}
   $$

   $\bm{\sigma}\cdot\bm{n}$ 属于本征值 $\lambda_\downarrow=-1$ 的归一化本征矢量可取为：

   $$
   \ket{\downarrow}=\begin{bmatrix}\sin(\theta/2)\\ -\cos(\theta/2)\,e^{i\phi}\end{bmatrix}=\sin(\theta/2)\Ket{\frac12}-\cos(\theta/2)\,e^{i\phi}\Ket{-\frac12}
   $$

   由此知：

   $$
   \Ket{\frac12}=\cos(\theta/2)\ket{\uparrow}+\sin(\theta/2)\ket{\downarrow},\quad \Ket{-\frac12}=\sin(\theta/2)\,e^{-i\phi}\ket{\uparrow}-\cos(\theta/2)\,e^{-i\phi}\ket{\downarrow}
   $$

   二输入自旋态可分别表达为：

   $$
   \ket{\psi_1}=\left[\frac{\sqrt3}{2}\cos(\theta/2)-\frac12\sin(\theta/2)\,e^{-i\phi}\right]\ket{\uparrow}+\left[\frac{\sqrt3}{2}\sin(\theta/2)+\frac12\cos(\theta/2)\,e^{-i\phi}\right]\ket{\downarrow}
   $$

   和

   $$
   \ket{\psi_2}=\left[\frac12\cos(\theta/2)-\frac{\sqrt3}{2}\sin(\theta/2)\,e^{-i\phi}\right]\ket{\uparrow}+\left[\frac12\sin(\theta/2)+\frac{\sqrt3}{2}\cos(\theta/2)\,e^{-i\phi}\right]\ket{\downarrow}
   $$

   在二输入态下测量 $\bm{\sigma}\cdot\bm{n}$ 获得测量值为 $\lambda_\uparrow=1$ 的概率分别为：

   $$
   P_{1\uparrow}=\left|\langle\uparrow|\psi_1\rangle\right|^2=\frac34\cos^2(\theta/2)+\frac14\sin^2(\theta/2)-\frac{\sqrt3}{4}\sin\theta\cos\phi
   $$

   和

   $$
   P_{2\uparrow}=\left|\langle\uparrow|\psi_1\rangle\right|^2\text{（原文如此）}=\frac14\cos^2(\theta/2)+\frac34\sin^2(\theta/2)-\frac{\sqrt3}{4}\sin\theta\cos\phi
   $$

   $P_{1\uparrow}=P_{2\uparrow}$ 的条件是：

   $$
   \cos(\theta/2)=\pm\sin(\theta/2)
   $$

   注意到极角 $\theta$ 的定义域是 $0\leq\theta\leq\pi$，此条件仅在 $\theta=\pi/2$ 情形下才能成立（方位角 $\phi$ 的取值无限制）.

   2 时间演化算符是：

   $$
   \hat U(t)=e^{-it\hat H/\hbar}=\exp\left(-i\omega t\,\bm{\sigma}\cdot\bm{n}\right)=\sum_{n=0}^{\infty}\frac{(-i\omega t)^n}{n!}\,(\bm{\sigma}\cdot\bm{n})^n
   $$

   注意到 $(\bm{\sigma}\cdot\bm{n})^2=I$，上式可简化为：

   $$
   \hat U(t)=\cos(\omega t)-i\sin(\omega t)\,(\bm{\sigma}\cdot\bm{n})
   $$

   任意的自旋态 $\ket{\psi}$ 要演化到其正交态，必然要保证条件：

   $$
   0=\langle\psi|\hat U(t)|\psi\rangle=\cos(\omega t)-i\sin(\omega t)\,\langle\psi|(\bm{\sigma}\cdot\bm{n})|\psi\rangle
   $$

   厄米算符（例如 $\bm{\sigma}\cdot\bm{n}$）在任意量子态下的平均值均为实数. 计及这一要素，上面的条件可重新表为：

   $$
   \cos(\omega t)=0,\qquad\to\ t=\left(\frac{2n+1}{2\omega}\right)\pi,\quad n=0,\,1,\,2,\,\cdots
   $$

   以及

   $$
   \langle\psi|(\bm{\sigma}\cdot\bm{n})|\psi\rangle=0
   $$

   对于给定的两个初始自旋态而言，我们有：

   $$
   (\bm{\sigma}\cdot\bm{n})\ket{\psi_1}=\left[\frac{\sqrt3}{2}\cos(\theta/2)-\frac12\sin(\theta/2)\,e^{-i\phi}\right]\ket{\uparrow}-\left[\frac{\sqrt3}{2}\sin(\theta/2)+\frac12\cos(\theta/2)\,e^{-i\phi}\right]\ket{\downarrow}
   $$

   与

   $$
   (\bm{\sigma}\cdot\bm{n})\ket{\psi_2}=\left[\frac12\cos(\theta/2)-\frac{\sqrt3}{2}\sin(\theta/2)\,e^{-i\phi}\right]\ket{\uparrow}-\left[\frac12\sin(\theta/2)+\frac{\sqrt3}{2}\cos(\theta/2)\,e^{-i\phi}\right]\ket{\downarrow}
   $$

   由此知：

   $$
   \begin{aligned}
   \langle\psi_1|(\bm{\sigma}\cdot\bm{n})|\psi_1\rangle&=\frac12\cos\theta-\frac{\sqrt3}{2}\sin\theta\cos\phi\\
   \langle\psi_2|(\bm{\sigma}\cdot\bm{n})|\psi_2\rangle&=-\frac12\cos\theta-\frac{\sqrt3}{2}\sin\theta\cos\phi
   \end{aligned}
   $$

   所以，$\langle\psi_1|(\bm{\sigma}\cdot\bm{n})|\psi_1\rangle=\langle\psi_2|(\bm{\sigma}\cdot\bm{n})|\psi_2\rangle=0$ 的成立要求极角取值 $\theta=\pi/2$ 与方位角取值 $\phi=\pi/2$ 或者 $\phi=3\pi/2$. 换言之，$\bm{n}=(0,\,\pm1,\,0)$.

5. 1 对于自旋为零的二玻色子构成的体系，其基态波函数为：

   $$
   \phi_B^{(0)}(x_1,x_2)=\frac{2}{a}\sin\left(\frac{\pi x_1}{a}\right)\sin\left(\frac{\pi x_2}{a}\right),\quad 0\leq x_1,\,x_2\leq a
   $$

   体系的基态能量为：

   $$
   E_B^{(0)}=\frac{\pi^2\hbar^2}{\mu a^2}
   $$

   体系第一激发态的波函数为：

   $$
   \phi_B^{(1)}(x_1,x_2)=\frac{\sqrt2}{a}\left[\sin\left(\frac{\pi x_1}{a}\right)\sin\left(\frac{2\pi x_2}{a}\right)+\sin\left(\frac{2\pi x_1}{a}\right)\sin\left(\frac{\pi x_2}{a}\right)\right],\quad 0\leq x_1,\,x_2\leq a
   $$

   体系第一激发态能量为：

   $$
   E_B^{(1)}=\frac{5\pi^2\hbar^2}{2\mu a^2}
   $$

   2 计及粒子之间微弱的相互作用之后，二全同玻色子体系基态能量的修正为：

   $$
   \Delta E_B^{(0)}=\int_0^a\mathrm{d}x_1\int_0^a\mathrm{d}x_2V(x_1,x_2)\left|\psi_B^{(0)}(x_1,x_2)\right|^2\approx3V_0\frac{b}{a}
   $$

   而第一激发态能量的修正为：

   $$
   \Delta E_B^{(1)}=\int_0^a\mathrm{d}x_1\int_0^a\mathrm{d}x_2V(x_1,x_2)\left|\psi_B^{(1)}(x_1,x_2)\right|^2\approx4V_0\frac{b}{a}
   $$

   3 对于由两个旋量粒子构成的全同费米子体系，其基态波函数的空间因子应关于二粒子交换反对称：

   $$
   \phi_F^{(0)}(x_1,x_2)=\frac{\sqrt2}{a}\left[\sin\left(\frac{\pi x_1}{a}\right)\sin\left(\frac{2\pi x_2}{a}\right)-\sin\left(\frac{2\pi x_1}{a}\right)\sin\left(\frac{\pi x_2}{a}\right)\right],\quad 0\leq x_1,\,x_2\leq a
   $$

   体系的基态能量为：

   $$
   E_F^{(0)}=\frac{5\pi^2\hbar^2}{2\mu a^2}
   $$

   4 计及二粒子之间的相互作用后，二全同费米子体系基态能量的修正为：

   $$
   \Delta E_F^{(0)}=\int_0^a\mathrm{d}x_1\int_0^a\mathrm{d}x_2V(x_1,x_2)\left|\psi_F^{(0)}(x_1,x_2)\right|^2\approx V_0\frac{5\pi^2b^3}{3a^3}
   $$

   5 因为 $0<\dfrac{b}{a}\ll1$，我们看到：

   $$
   \Delta E_F^{(0)}\ll\Delta E_B^{(0)}
   $$

   这是因为存在泡利不相容原理，二全同费米子不能占据空间同一位置. 所以，二费米子之间的短程相互作用对能级的修正并不重要.
