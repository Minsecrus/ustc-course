---
title: "2022 年春季学期理论力学期末试卷及参考解答"
---

# 2022 年春季学期理论力学期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/physics/theoretical-mechanics/2022-spring-final) / [答案](/physics/theoretical-mechanics/2022-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/pdf/2022-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（87 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/theoretical-mechanics/pdf/2022-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/latex/2022-spring-final/2022-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/2022-spring-final.pdf)

</div>

**说明：本卷仅存参考答案，原题题干缺失；各题分值据参考答案标注。**
1. （20%）
   （原题题干缺失，仅存参考解答）据参考解答，本题为带电双摆的微振动问题。

   **【解答】**

   <div class="tikz-fig"><img src="/assets/physics/theoretical-mechanics/2022-spring-final-with-answers-fig-01.svg" alt="图 1" /></div>

   解：仅考虑垂直平面内的振动，可取两根绳子与垂直方向的夹角 $\theta_1,\theta_2$ 作为广义坐标。由于电场很小，两个夹角均为小量。

   动能

   $$
   T\approx\frac12 ml^2\left(\dot\theta_1^2+\dot\theta_2^2\right)
   $$

   惯性矩阵

   $$
   M=ml^2\begin{pmatrix}1&0\\0&1\end{pmatrix}
   $$

   （4分）

   势能

   $$
   V=2mgl-mgl(\cos\theta_1+\cos\theta_2)+\frac{\alpha}{\sqrt{(a+l\sin\theta_2-l\sin\theta_1)^2+(l\cos\theta_2-l\cos\theta_1)^2} }-\frac{\alpha}{a}
   $$

   （4分）

   把势能函数展开到二阶，

   $$
   \alpha\overset{\text{def} }{=}\frac{e^2}{4\pi\varepsilon_0}
   $$

   $$
   V\approx\frac12 mgl(\theta_1^2+\theta_2^2)+\frac{\alpha}{a}\left\{\frac{l^2}{a^2}(\theta_2-\theta_1)^2-\frac{l}{a}(\theta_2-\theta_1)\right\}
   $$

   （2分）

   势能中的一次项不改变弹性矩阵，

   $$
   \frac{\partial^2V}{\partial\theta_1\partial\theta_1}=mgl+2\frac{l^2\alpha}{a^3},\quad
   \frac{\partial^2V}{\partial\theta_1\partial\theta_2}=-\frac{2l^2\alpha}{a^3},\quad
   \frac{\partial^2V}{\partial\theta_2\partial\theta_2}=mgl+2\frac{l^2\alpha}{a^3}
   $$

   $$
   K=\begin{pmatrix} mgl+2\dfrac{l^2\alpha}{a^3} & -2\dfrac{l^2\alpha}{a^3}\\[2ex] -2\dfrac{l^2\alpha}{a^3} & mgl+2\dfrac{l^2\alpha}{a^3}\end{pmatrix}
   $$

   （6分）

   自然频率

   $$
   \det(K-\omega^2M)=0\Longrightarrow\omega^2=\frac{g}{l},\ \frac{g}{l}+\frac{4\alpha}{ma^3}
   $$

   （4分）

2. （14%）
   （原题题干缺失，仅存参考解答）据参考解答，本题为由给定拉格朗日量求正则动量、哈密顿量与哈密顿方程，并反求拉氏量的问题，共两小问。

   **【解答】** （1）

   $$
   \begin{aligned}
   &L\,dt=\frac12\ln y\,d\ln x-\frac12\ln x\,d\ln y-(a\ln x+b\ln y-x-y)\,dt\\
   \Longleftrightarrow\ &L\,dt=\ln y\,d\ln x-(a\ln x+b\ln y-x-y)\,dt=p\,dq-H\,dt
   \end{aligned}
   $$

   （3分）

   $$
   \Longrightarrow p=\ln y,\qquad H=aq+bp-\mathrm{e}^q-\mathrm{e}^p
   $$

   （3分）

   哈密顿方程

   $$
   \dot q=b-\mathrm{e}^p,\qquad \dot p=-a+\mathrm{e}^q
   $$

   （2分）

   （2）

   $$
   \dot q=\frac{\partial H}{\partial p}=b-\mathrm{e}^p\Longrightarrow p=\ln(b-\dot q)
   $$

   （3分）

   $$
   \tilde L=\dot q p-H=(b-\dot q)[1-\ln(b-\dot q)]+\mathrm{e}^q-aq
   $$

   （3分）

3. （20%）
   （原题题干缺失，仅存参考解答）据参考解答，本题为验证变换 $Q=\arctan(p,q)$，$P=\frac12(q^2+p^2)$ 是正则变换并求四类生成函数的问题，共两小问。

   **【解答】** （1）

   $$
   Q=\arctan(p,q),\qquad P=\frac12(q^2+p^2)
   $$

   $$
   dP\wedge dQ=d\left\{\frac12(q^2+p^2)\right\}\wedge d\arctan(p,q)=(q\,dq+p\,dp)\wedge\left(-\frac{q}{p^2+q^2}dp+\frac{p}{p^2+q^2}dq\right)=dp\wedge dq
   $$

   即 $p\,dq-P\,dQ$ 可积，因此是正则变换。
   （5分）

   （2）

   $$
   dF=p\,dq-P\,dQ=\frac12(q\,dp+p\,dq),\qquad F=\frac12 pq
   $$

   （3分）

    1 由于

   $$
   \left(\frac{\partial Q}{\partial p}\right)_q=-\frac{q}{p^2+q^2}\neq0
   $$

   存在第一类生成函数，

   $$
   F_1(t,q,Q)=F=\frac12 pq=\frac12 q^2\cot Q
   $$

   （3分）

    2 由于

   $$
   \left(\frac{\partial P}{\partial p}\right)_q=p\neq0
   $$

   存在第二类生成函数，

   $$
   F_2(t,q,P)=F+PQ=\pm\left\{\frac12 q\sqrt{2P-q^2}+\frac12 P\arctan\left(\sqrt{2P-q^2},q\right)\right\}
   $$

   （3分）

    3 由于

   $$
   \left(\frac{\partial Q}{\partial q}\right)_p=\frac{p}{p^2+q^2}\neq0
   $$

   存在第三类生成函数，

   $$
   F_3(t,p,Q)=F-pq=-\frac12 pq=-\frac12 p^2\tan Q
   $$

   （3分）

    4 由于

   $$
   \left(\frac{\partial P}{\partial q}\right)_p=2q\neq0
   $$

   存在第四类生成函数，

   $$
   F_4(t,p,P)=F+PQ-pq=PQ-\frac12 pq=\pm\left(P\arctan\left(p,\sqrt{2P-p^2}\right)-\frac12 p\sqrt{2P-p^2}\right)
   $$

   （3分）

4. （16%）
   （原题题干缺失，仅存参考解答）据参考解答，本题为哈密顿量 $H=\dfrac{p^n}{2}-\dfrac{c}{2x^n}$ 系统的尺度变换对称性及其诺特守恒量问题，共两小问。

   **【解答】** （1）记

   $$
   \lambda=1+\epsilon
   $$

   在尺度变换下，

   $$
   p\,dq-H\,dt=p\,dq-\left(\frac{p^n}{2}-\frac{c}{2x^n}\right)dt\to\lambda^{a+1}p\,dq-\left(\frac{p^n}{2}\lambda^{na}-\frac{c}{2x^n}\lambda^{-n}\right)\lambda^b\,dt
   $$

   （4分）

   仅当

   $$
   a=-1,\qquad b=n
   $$

   时为对称变换。
   （4分）

   （2）上述对称变换的诺特守恒量是

   $$
   G=-nHt+px=px-\frac{nt}{2}p^n+\frac{cnt}{2}x^{-n}
   $$

   （4分）

   以此为生成元，得

   $$
   A=[x,G]=x-\frac{n^2t}{2}p^{n-1},\qquad
   B=[p,G]=-p+\frac{cn^2t}{2}x^{-n-1}
   $$

   （4分）

5. （10%）
   （原题题干缺失，仅存参考解答）据参考解答，本题为斜坡上单摆在斜坡仰角缓慢变化时的绝热不变量与振幅变化问题。

   **【解答】** 记斜坡仰角为 $\alpha$，小球质量为 $m$，绳长为 $l$，单摆与沿斜坡向下方向的夹角为 $\theta$。

   拉氏函数

   $$
   L\approx\frac12 ml^2\dot\theta^2-\frac12 mgl\sin\alpha\,\theta^2
   $$

   （4分）

   绝热不变量

   $$
   \begin{aligned}
   \oint p\,d\theta&=\oint ml^2\dot\theta\,d\theta=4\int_0^{\theta_0}\sqrt{2ml^2\frac12 mgl\sin\alpha\,(\theta_0^2-\theta^2)}\,d\theta\\
   &=4mg^{\frac12}l^{\frac32}\sqrt{\sin\alpha}\,\theta_0^2\int_0^1\sqrt{1-\mu^2}\,d\mu\propto\theta_0^2\sqrt{\sin\alpha}
   \end{aligned}
   $$

   $$
   \theta_0\propto\frac{1}{\sqrt[4]{\sin\alpha} }
   $$

   （4分）

   当仰角变化时，$\alpha=30^\circ\to90^\circ$，振幅变为

   $$
   \theta_0\to\frac{1}{\sqrt[4]{2} }\theta_0
   $$

   （2分）

6. （20%）
   （原题题干缺失，仅存参考解答）据参考解答，本题为圆盘在水平地面上纯滚动的约束、拉格朗日量及（用拉氏乘子的）运动方程问题，共三小问。

   **【解答】** （1）

   <div class="tikz-fig"><img src="/assets/physics/theoretical-mechanics/2022-spring-final-with-answers-fig-02.svg" alt="图 2" /></div>

   如图，记圆盘的质心为 $C$ 点，与地面接触点为 A。以向上为 $z$ 轴。

   矢量 $\overrightarrow{\mathrm{CA} }$ 的方位角是

   $$
   \left(\theta+\frac{\pi}{2},\ \phi-\frac{\pi}{2}\right)
   $$

   所以 A 点的坐标为

   $$
   \vec r_A=\vec r_C+\vec r_{CA}
   $$

   其中

   $$
   \vec r_C=\begin{pmatrix}x\\y\\z\end{pmatrix},\qquad
   \vec r_{CA}=\begin{pmatrix}x_{CA}\\y_{CA}\\z_{CA}\end{pmatrix}=\begin{pmatrix}a\cos\theta\sin\phi\\-a\cos\theta\cos\phi\\-a\sin\theta\end{pmatrix}
   $$

   圆盘与地面保持接触，有几何约束：$z_A=z-a\sin\theta=0$

   接触点 A 的瞬时速度为

   $$
   \dot{\vec r}_A=\dot{\vec r}_C+\vec\omega\times\vec r_{CA}
   $$

   $$
   \vec\omega\times\vec r_{CA}=\begin{vmatrix}\vec e_x&\vec e_y&\vec e_z\\ \omega_x&\omega_y&\omega_z\\ x_{CA}&y_{CA}&z_{CA}\end{vmatrix}
   =a\begin{pmatrix}\cos\theta\cos\phi\,\dot\phi-\sin\theta\sin\phi\,\dot\theta+\cos\phi\,\dot\psi\\
   \cos\theta\sin\phi\,\dot\phi+\sin\theta\cos\phi\,\dot\theta+\sin\phi\,\dot\psi\\
   -\cos\theta\,\dot\theta\end{pmatrix}
   $$

   纯滚动约束是

   $$
   \begin{cases}
   \dot x+a\left(\cos\theta\cos\phi\,\dot\phi-\sin\theta\sin\phi\,\dot\theta+\cos\phi\,\dot\psi\right)=0\\
   \dot y+a\left(\cos\theta\sin\phi\,\dot\phi+\sin\theta\cos\phi\,\dot\theta+\sin\phi\,\dot\psi\right)=0\\
   \dot z-a\cos\theta\,\dot\theta=0
   \end{cases}
   $$

   第三个微分约束方程可由几何约束推得，不独立。（6，几何约束 2 分，两个微分约束 4分）

   （2）

   $$
   I_3=\frac12 ma^2,\qquad I_1=I_2=\frac14 ma^2
   $$

   $$
   \begin{aligned}
   L&=\frac12 m(\dot x^2+\dot y^2+\dot z^2)+\frac12(I_1\omega_1^2+I_2\omega_2^2+I_3\omega_3^2)-mgz\\
   &=\frac12 m(\dot x^2+\dot y^2)+\frac18 ma^2\left[(4\cos^2\theta+1)\dot\theta^2+\dot\phi^2\sin^2\theta+2\left(\cos\theta\,\dot\phi+\dot\psi\right)^2\right]-mga\sin\theta
   \end{aligned}
   $$

   （7分）

   （3）由 Holder 规则，纯滚动约束给出 2 个变分约束方程，

   $$
   \begin{aligned}
   &\delta x+a\cos\theta\cos\phi\,\delta\phi-a\sin\theta\sin\phi\,\delta\theta+a\cos\phi\,\delta\psi=0\\
   &\delta y+a\cos\theta\sin\phi\,\delta\phi+a\sin\theta\cos\phi\,\delta\theta+a\sin\phi\,\delta\psi=0
   \end{aligned}
   $$

   （2分）

   引进拉氏乘子 $\lambda_1(t),\lambda_2(t)$，得运动方程：

   $$
   \begin{aligned}
   m\ddot x&=\lambda_1\\
   m\ddot y&=\lambda_2\\
   \frac14 ma^2\frac{d}{dt}\left\{\sin^2\theta\,\dot\phi+2\cos\theta\left(\cos\theta\,\dot\phi+\dot\psi\right)\right\}&=a\cos\theta\left(\lambda_1\cos\phi+\lambda_2\sin\phi\right)\\
   \frac14 ma^2\frac{d}{dt}\left\{(4\cos^2\theta+1)\dot\theta\right\}&=\frac18 ma^2\left\{-4\sin2\theta\,\dot\theta^2+\sin2\theta\,\dot\phi^2\right.\\
   &\qquad\left.-4\sin\theta\left(\cos\theta\,\dot\phi+\dot\psi\right)\right\}\\
   &\quad-mga\cos\theta+a\sin\theta\left(-\lambda_1\sin\phi+\lambda_2\cos\phi\right)\\
   \frac12 ma^2\frac{d}{dt}\left\{\cos\theta\,\dot\phi+\dot\psi\right\}&=a\left(\lambda_1\cos\phi+\lambda_2\sin\phi\right)
   \end{aligned}
   $$

   （5分）
