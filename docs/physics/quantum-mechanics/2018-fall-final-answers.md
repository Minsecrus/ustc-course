---
title: "2018 年秋季学期量子力学（A）期末试卷参考解答"
---

# 2018 年秋季学期量子力学（A）期末试卷参考解答

<div class="exam-links">

阅读：[试题](/physics/quantum-mechanics/2018-fall-final) / **答案** / [试题+答案](/physics/quantum-mechanics/2018-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2018-fall-final-answers.pdf) · [⬇️ 下载 PDF（103 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2018-fall-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2018-fall-final/2018-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2018-fall-final.pdf)

</div>

## 一、简答题（20 分，每题 2 分）

1. 对该力学量进行测量时某次具体测量可能得到的测量值.

2. 否.

3. $\bigl[\hat A,\ \hat B^n\bigr]=n\mathrm{i}\hat B^{n-1}$

4. $l$ 只能取偶数值，形如 $l=0,\ 2,\ 4,\ \cdots$.

5. $\langle E\rangle=-\dfrac{31}{72}E_0$

6. $s_{2z}$ 的测量值只能是 $s_{2z}=-\dfrac{\hbar}{2}$

7. 按照 Virial 定理，$\langle T\rangle=\dfrac23 E$

8. $\vec\sigma^{\,2}=3$

9. $H'=-\vec\mu\cdot\vec B=-\dfrac{qB}{2mc}\begin{pmatrix} c_\theta & s_\theta e^{-\mathrm{i}\phi}\\ s_\theta e^{\mathrm{i}\phi} & -c_\theta\end{pmatrix}$

10. $|R|^2+|T|^2=1$

## 二、单项选择题（20 分，每题 4 分）

1. A

2. D

3. B

4. B

5. C

## 三、计算题（60 分，每题 20 分）

1. (1) 体系的 CSCO 可以选择为 $\bigl\{\hat H,\ \hat L^2,\ \hat L_3,\ \hat S^2,\ \hat S_3\bigr\}$，其中

   $$
   \hat S=\frac\hbar2(\vec\sigma_1+\vec\sigma_2)\tag{1}
   $$

   是体系的总自旋角动量算符.

   (2) 注意到：

   $$
   \hat S^2=\frac{\hbar^2}{2}(3+\vec\sigma_1\cdot\vec\sigma_2)\tag{2}
   $$

   $\bigl\{\hat S^2,\hat S_3\bigr\}$ 的共同本征态也是算符 $\vec\sigma_1\cdot\vec\sigma_2$ 的本征态. 在自旋单态 $|00\rangle$ 与三重态 $|1m\rangle$ 下，$\vec\sigma_1\cdot\vec\sigma_2$ 的本征值分别为 $-3$ 与 $1$，体系的 Hamilton 算符分别表示为：

   $$
   \hat H=-\frac{\hbar^2}{2\mu}\nabla_{\vec r}^{\,2}-\frac{3g}{r},\qquad|00\rangle\tag{3}
   $$

   和

   $$
   \hat H=-\frac{\hbar^2}{2\mu}\nabla_{\vec r}^{\,2}+\frac{g}{r},\qquad|1m\rangle\tag{4}
   $$

   显然，在 $g>0$ 情形下只有自旋单态才能形成束缚态. 把(3)式与氢原子的哈密顿算符比较，知体系的能级为：

   $$
   E_n=-\frac{\mu(3g)^2}{2\hbar^2}\frac1{n^2}=-\frac{9mg^2}{4\hbar^2}\frac1{n^2},\qquad n=1,\ 2,\ 3,\ \cdots\tag{5}
   $$

   由于束缚态自旋只能是单态，能级 $E_n$ 的简并度完全取决于轨道角动量角量子数 $l$ 及轨道角动量磁量子数的可能取值. 按照全同性原理，体系的空间波函数必须具有交换对称性，即 $l$ 必须取偶数. 如此，$E_n$ 的简并度计算如下. 注意到 $l_{max}\le n-1$，若 $n=2N$，

   $$
   f_n=\sum_{l=0,\,2,\,\cdots}^{2N-2}(2l+1)=N(2N-1)=\frac12n(n-1)\tag{6}
   $$

   若 $n=2N+1$，

   $$
   f_n=\sum_{l=0,\,2,\,\cdots}^{2N}(2l+1)=(N+1)(2N+1)=\frac12n(n+1)\tag{7}
   $$

   (3) $g>0$ 情形下体系的基态能量为：

   $$
   E_1=-\frac{9mg^2}{4\hbar^2}\tag{8}
   $$

   按照(7)式，$f_1=1$，即基态是不简并的. 位置表象中体系归一化的基态波函数可表为：

   $$
   \psi_1=\frac{1}{\sqrt\pi\,a^{3/2} }\exp(-r/a)\,\chi_{00}\tag{9}
   $$

   式中，$a$ 为“玻尔”半径，

   $$
   a=\frac{\hbar^2}{\mu(3g)^2}=\frac{2\hbar^2}{9mg^2}\tag{10}
   $$

   而 $\chi_{00}$ 为体系的自旋态波函数，

   $$
   \chi_{00}=\frac{1}{\sqrt2}\left[\begin{pmatrix}1\\0\end{pmatrix}\otimes\begin{pmatrix}0\\1\end{pmatrix}-\begin{pmatrix}0\\1\end{pmatrix}\otimes\begin{pmatrix}1\\0\end{pmatrix}\right]\tag{11}
   $$

   (4) 若 $g<0$ 则只有自旋三重态才能形成束缚态. 把(4)式与氢原子的哈密顿算符比较，知体系的能级为：

   $$
   E_n=-\frac{\mu(-g)^2}{2\hbar^2}\frac1{n^2}=-\frac{mg^2}{4\hbar^2}\frac1{n^2},\qquad n=1,\ 2,\ 3,\ \cdots\tag{12}
   $$

   $E_n$ 的简并度仍取决于轨道角量子数 $l$ 与轨道磁量子数的可能取值. 因为自旋处于具有交换对称的三重态，全同性原理要求空间波函数必须具有交换反对称性，即 $l$ 必须取奇数. 如此，$E_n$ 的简并度计算如下. 若 $n=2N$，

   $$
   f_n=3\sum_{l=1,\,3,\,\cdots}^{2N-1}(2l+1)=3N(1+2N)=\frac32n(n+1)\tag{13}
   $$

   若 $n=2N+1$，

   $$
   f_n=3\sum_{l=1,\,3,\,\cdots}^{2N-1}(2l+1)=3N(1+2N)=\frac32n(n-1)\tag{14}
   $$

   基态对应于 $l=1$，从而 $n=2$. 所以，$g<0$ 情形下的基态能量为：

   $$
   E_2=-\frac{mg^2}{64\hbar^2}\tag{15}
   $$

   按照(13)式知，$f_2=9$，归一化的基态波函数可表为：

   $$
   \psi_2=\frac{1}{2\sqrt6\,a^{3/2} }\frac ra\exp(-r/2a)\,\mathscr{Y}_{1m}(\theta,\ \phi)\,\chi_{1m}\tag{16}
   $$

   式中 $m=0,\ \pm1$，

   $$
   a=\frac{\hbar^2}{\mu(-g)^2}=\frac{2\hbar^2}{mg^2}\tag{17}
   $$

2. (1) 粒子的 Hamilton 算符可写为：

   $$
   \hat H=\frac{1}{2\mu}\left(-\mathrm{i}\hbar\nabla-\frac qc\vec A\right)^2\tag{18}
   $$

   外磁场 $\vec B=B\hat k$ 的矢势可取作 $\vec A=-\dfrac12\vec r\times\vec B=-\dfrac12yB\hat\imath+\dfrac12xB\hat\jmath$. 因此，(18)式又可等价地表为：

   $$
   \hat H=\frac{1}{2\mu}\hat{\vec p}^{\,2}-\frac{qB}{2\mu c}\hat L_z+\frac{q^2B^2}{8\mu c^2}(x^2+y^2)\tag{19}
   $$

   式中 $\hat p=-\mathrm{i}\hbar\nabla$，$\hat L=-\mathrm{i}\hbar\vec r\times\nabla$. 注意到在求坐标系里，$\hat L_z=-\mathrm{i}\hbar\dfrac{\partial}{\partial\phi}$，$\hat p^2$ 是标量算符，$x^2+y^2=r^2(1-\cos^2\theta)$，我们有：

   $$
   \bigl[\hat L_z,\ \hat p^2\bigr]=0,\quad\bigl[\hat L_z,\ x^2+y^2\bigr]=0\qquad\rightsquigarrow\ \bigl[\hat H,\ \hat L_z\bigr]=0
   $$

   另外，我们还有 $\bigl[\hat L_z,\ \hat p_z\bigr]=0$ 和 $\bigl[\hat p_z,\ x^2+y^2\bigr]=0$，所以，$\bigl[\hat H,\ \hat p_z\bigr]=0$. 综合起来，对易力学量算符的完全集合可取为 $\bigl\{\hat H,\ \hat L_z,\ \hat p_z\bigr\}$.

   (2) 设 $\psi$ 是对易力学量算符完全集合 $\bigl\{\hat H,\ \hat L_z,\ \hat p_z\bigr\}$ 的共同本征态，且属于 $\hat L_z$ 的零本征值，$\hat L_z\psi=0$，则能量本征值方程可表为：

   $$
   \frac{1}{2\mu}\hat{\vec p}^{\,2}\psi+\frac{q^2B^2}{8\mu c^2}(x^2+y^2)\psi=E\psi\tag{20}
   $$

   通过分离变量，$\psi=\psi_1(x)\psi_2(y)\psi_3(z)$，可以把(20)变为三个常微分方程：

   $$
   \begin{gathered}
   \frac{1}{2\mu}\hat{\vec p}_1^{\,2}\psi_1+\frac{q^2B^2}{8\mu c^2}x^2\psi_1=E_1\psi_1,\quad
   \frac{1}{2\mu}\hat{\vec p}_2^{\,2}\psi_2+\frac{q^2B^2}{8\mu c^2}y^2\psi_2=E_2\psi_2,\\
   \frac{1}{2\mu}\hat{\vec p}_3^{\,2}\psi_3=E_3\psi_3
   \end{gathered}\tag{21}
   $$

   而 $E=E_1+E_2+E_3$. 根据(21)式中的第三个方程知，粒子在 $z$ 轴方向是自由运动，$E_3\ge0$. 所以，能量最低的量子态必有 $E_3=0$. 另外，(21)式表明粒子在 $x$ 轴与 $y$ 轴方向的运动相当于角频率为 $\omega=\dfrac{qB}{2\mu c}$ 的两个相互独立的简谐振子，所以，

   $$
   E_1=\left(n_1+\frac12\right)\hbar\omega,\quad E_2=\left(n_2+\frac12\right)\hbar\omega,\quad(n_1,n_2=0,\ 1,\ 2,\ 3,\ \cdots)\tag{22}
   $$

   所以，在 $\hat L_z$ 属于零本征值的所有本征态中，最低的能量本征值为：

   $$
   E_{min}=\hbar\omega=\frac{\hbar qB}{2\mu c}\tag{23}
   $$

   它对应于 $n_1=n_2=E_3=0$，相应的归一化波函数是两个高斯波包的乘积：

   $$
   \psi_0(x,\ y)=\sqrt{\frac{\mu\omega}{\pi\hbar} }\exp\left[-\frac{\mu\omega}{2\hbar}(x^2+y^2)\right]=\sqrt{\frac{qB}{2\pi\hbar c} }\exp\left[-\frac{qB}{4\hbar c}(x^2+y^2)\right]\tag{24}
   $$

   (3) 因为 $\psi_0(x,\ y)$ 无简并，可按非简并态微扰论处理. 带电粒子与外电场之间的静电势能是：

   $$
   \hat H'=q\mathscr{E}_0\rho\cos^2\phi\tag{25}
   $$

   现求其在 $\psi_0(x,\ y)$ 态中的平均值. 首先把(24)式在极坐标系中写为：

   $$
   \psi_0(\rho)=\sqrt{\frac{qB}{2\pi\hbar c} }\exp\left[-\frac{qB}{4\hbar c}\rho^2\right]
   $$

   因此，

   $$
   \begin{aligned}
   \langle H'\rangle&=\int_0^{2\pi}d\phi\int_0^\infty d\rho\ \rho\,[\psi_0(\rho)]^*\hat H'\psi_0(\rho)\\
   &=\frac{q^2\mathscr{E}_0B}{2\pi\hbar c}\int_0^{2\pi}\cos^2\phi\ d\phi\int_0^\infty d\rho\ \rho^2\exp\left[-\frac{qB}{2\hbar c}\rho^2\right]\\
   &=\frac{q^2\mathscr{E}_0B}{4\hbar c}\left(\frac{2\hbar c}{qB}\right)^{3/2}\int_0^\infty t^{1/2}\exp(-t)\,dt\\
   &=\frac12q\mathscr{E}_0\sqrt{\frac{2\hbar c}{qB} }\,\Gamma\left(\frac32\right)\\
   &=\frac14q\mathscr{E}_0\sqrt{\frac{2\pi\hbar c}{qB} }
   \end{aligned}
   $$

   即最低能级的一级近似为：

   $$
   E_{min}\approx\frac{\hbar qB}{2\mu c}+\frac14q\mathscr{E}_0\sqrt{\frac{2\pi\hbar c}{qB} }\tag{26}
   $$

3. 体系的基态是束缚态，试探波函数 $\psi(\alpha,x)$ 中的变分参数必须满足条件 $\alpha>0$. 如此，由归一化条件

   $$
   1=\int_{-\infty}^{+\infty}|\psi(\alpha,x)|^2dx=A^2\int_0^\infty x^2e^{-2\alpha x}dx=\frac{A^2}{(2\alpha)^3}\Gamma(3)=\frac{A^2}{4\alpha^3}\tag{27}
   $$

   可把归一化常数 $A$ 取为：

   $$
   A=2\alpha^{3/2}\tag{28}
   $$

   从而，

   $$
   \psi(\alpha,\ x)=2\alpha^{3/2}\Theta(x)\,x\exp(-\alpha x)\tag{29}
   $$

   按照(29)式，

   $$
   \begin{aligned}
   \frac{d\psi(\alpha,\ x)}{dx}&=2\alpha^{3/2}\Theta(x)(1-\alpha x)\exp(-\alpha x)\\
   \frac{d^2\psi(\alpha,\ x)}{dx^2}&=2\alpha^{3/2}\delta(x)-2\alpha^{5/2}\Theta(x)(2-\alpha x)\exp(-\alpha x)
   \end{aligned}
   $$

   这里使用了数学恒等式 $\dfrac{d\Theta(x)}{dx}=\delta(x)$ 与 $x\delta(x)=0$. 因此，体系哈密顿算符在 $\psi(\alpha,x)$ 态下的平均值为：

   $$
   \begin{aligned}
   \langle H(\alpha)\rangle&=-\frac{\hbar^2}{2\mu}\int_{-\infty}^{+\infty}\psi^*(\alpha,\ x)\frac{d^2\psi(\alpha,\ x)}{dx^2}dx-e^2\int_0^\infty\frac{|\psi(\alpha,\ x)|^2}{x}dx\\
   &=\frac{2\hbar^2}{\mu}\alpha^4\int_0^\infty x(2-\alpha x)\exp(-2\alpha x)\,dx-4\alpha^3e^2\int_0^\infty x\exp(-2\alpha x)\,dx\\
   &=\frac{\hbar^2}{2\mu}\alpha^2\left[2\Gamma(2)-\frac12\Gamma(3)\right]-\alpha e^2\Gamma(2)\\
   &=\frac{\hbar^2\alpha^2}{2\mu}-\alpha e^2
   \end{aligned}\tag{30}
   $$

   极值条件为：

   $$
   0=\frac{d\langle H(\alpha)\rangle}{d\alpha}=\frac{\hbar^2\alpha}{\mu}-e^2,\qquad\rightsquigarrow\ \alpha=\frac{\mu e^2}{\hbar^2}\tag{31}
   $$

   把(31)式确定的 $\alpha$ 值代回到(30)，就得到了变分法意义下一维氢原子体系的基态能量的近似值：

   $$
   E_G\approx\langle H(\alpha)\rangle\big|_{\alpha=\frac{\mu e^2}{\hbar^2} }=-\frac{\mu e^4}{2\hbar^2}\tag{32}
   $$

   这个结果实际上与精确值完全相同.
