---
title: "2016 年秋季学期理论力学期末试卷及参考解答"
---

# 2016 年秋季学期理论力学期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/physics/theoretical-mechanics/2016-fall-final) / [答案](/physics/theoretical-mechanics/2016-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/pdf/2016-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（89 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/theoretical-mechanics/pdf/2016-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/latex/2016-fall-final/2016-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/2016-fall-final.pdf)

</div>

1. （20 分）在有心力场中由于对称性，质点的轨道位于一个平面内，不妨假设该平面为 $xy$ 平面。试求质点在有心力场 $V=\frac{1}{2}kr^2=\frac{1}{2}k(x^2+y^2)$ 中的运动轨道，其中 $k$ 为常数。

   **【解答】** 该系统为空间振子，其拉格朗日量为：

   $$
   L=\frac{1}{2}m(\dot{x}^2+\dot{y}^2)+\frac{1}{2}k\,(x^2+y^2)\qquad\text{（原文如此）}
   $$

   代入欧拉-拉格朗日方程得：

   $$
   m\ddot{x}+kx=0,\quad m\ddot{y}+ky=0
   $$

   动力学方程的解为：

   $$
   x=x_0\cos(\omega t+\varphi_{10}),\qquad y=y_0\cos(\omega t+\varphi_{20})
   $$

   其中 $\omega^2=\frac{k}{m}$，不妨令：

   $$
   \omega t+\varphi_{10}\equiv\varphi,\ \omega t+\varphi_{20}\equiv\varphi+\delta
   $$

   则：

   $$
   x=x_0\cos\varphi,\quad y=y_0\cos(\varphi+\delta)=y_0(\cos\varphi\cos\delta-\sin\varphi\sin\delta)
   $$

   解得：

   $$
   \cos\varphi=\frac{x}{x_0},\qquad \sin\varphi=-\frac{y}{y_0\sin\delta}+\operatorname{ctg}\delta\,\frac{x}{x_0}
   $$

   利用：$\cos^2\varphi+\sin^2\varphi=1$，最终得到系统的轨迹为：

   $$
   \frac{x^2}{x_0^2}+\frac{y^2}{y_0^2}-2\cos\delta\,\frac{xy}{x_0y_0}=\sin^2\delta
   $$

   这是一个以原点为中心的椭圆。当 $\delta=0,\pi$ 时，椭圆方程退化为直线方程：

   $$
   \left(\frac{x}{x_0}\mp\frac{y}{y_0}\right)^2=0
   $$

2. （20 分）已知一维系统的拉格朗日函数为（其中 $m,g,\gamma$ 均是大于 0 的常数）：

   $$
   L(q,\dot{q},t)=e^{\gamma t}\left(\frac{1}{2}m\dot{q}^2-mgq\right)
   $$

   这个拉格朗日函数可用于描述一个质量为 $m$ 的质点，在势场 $V(q)=mgq$ 中做一维运动、且受到正比于其速度的阻力 $-m\gamma\dot{q}$ 的情况。

   - (1) 求系统的哈密顿函数；
   - (2) 证明变换 $Q=q,\ P=p+\frac{mg}{\gamma}e^{\gamma t}$ 为正则变换，并得到母函数 $F(q,P,t)$；
   - (3) 求正则变换之后的哈密顿函数 $K(Q,P,t)$，并由 $K$ 给出正则方程，进一步求解 $q(t)$，其中初始条件为：$q(t=0)=q_0,\ \dot{q}(t=0)=0$。

   **【解答】** 由拉格朗日函数得到的方程为

   $$
   \frac{d}{dt}\left(e^{\gamma t}m\dot{q}\right)+mgqe^{\gamma t}=0
   $$

   (1) $p=\frac{\partial L}{\partial\dot{q} }=e^{\gamma t}m\dot{q}$，

   $$
   H(q,p,t)=p\dot{q}-L=e^{\gamma t}\Bigl(\frac{1}{2}m\dot{q}^2+mgq\Bigr)=e^{-\gamma t}\frac{1}{2m}p^2+mgqe^{\gamma t}
   $$

   (2) 易知：$p=P-\frac{mg}{\gamma}e^{\gamma t}$，$Q=q$，

   因为：$\frac{\partial p}{\partial P}=1=\frac{\partial Q}{\partial q}$，  所以：该变换为正则变换。

   由

   $$
   p\delta q+Q\delta P=\left(P-\frac{mg}{\gamma}e^{\gamma t}\right)\delta q+q\delta P=\delta\left(-\frac{mg}{\gamma}e^{\gamma t}q+qP\right)=\delta F(q,P,t)
   $$

   即：$F(q,P,t)=q\left(-\dfrac{mg}{\gamma}e^{\gamma t}+P\right)$

   $$
   \begin{aligned}
   K(Q,P,t)=H+\frac{\partial F}{\partial t}&=e^{-\gamma t}\frac{1}{2m}p^2+mgqe^{\gamma t}-mgqe^{\gamma t}\\
   &=e^{-\gamma t}\frac{1}{2m}\left(P-\frac{mg}{\gamma}e^{\gamma t}\right)^2
   \end{aligned}
   $$

   因不显含 $Q$，故 $P$ 是守恒量。

   (3) 正则方程为

   $$
   \begin{gathered}
   \dot{Q}=\frac{\partial K}{\partial P}=e^{-\gamma t}\left(\frac{P}{m}-\frac{g}{\gamma}e^{\gamma t}\right)\\
   \dot{P}=0
   \end{gathered}
   $$

   解得

   $$
   q=Q=-e^{-\gamma t}\frac{P}{m\gamma}-\frac{gt}{\gamma}+c
   $$

   其中 $c$ 和 $P$ 是常数。由初始条件得：

   $$
   c=q_0+\frac{g}{\gamma^2},\qquad P=\frac{mg}{\gamma}
   $$

3. （20 分）$xy$-平面中质量为 $m$ 的带电谐振子在磁场中运动时拉氏量可以写成

   $$
   L\bigl(t,\vec{r},\dot{\vec{r} }\bigr)=\frac{1}{2}m\dot{\vec{r} }^{\,T}A(t)\dot{\vec{r} }-\frac{1}{2}m\omega_0^2\vec{r}^{\,T}A(t)\vec{r}=\sum_{i,j=1}^{2}\frac{1}{2}m\bigl(A_{ij}\dot{r}_i\dot{r}_j-\omega_0^2A_{ij}r_ir_j\bigr)
   $$

   其中 $\vec{r}=(x,y)^T\equiv(r_1,r_2)^T$ 是振子的直角坐标，转动矩阵 $A$（$A^{-1}=A^T=A,\ A^2=1$）为实对称矩阵，定义为：

   $$
   A(t)=\begin{pmatrix}\sin\omega_Lt & \cos\omega_Lt\\ \cos\omega_Lt & -\sin\omega_Lt\end{pmatrix}
   $$

   - (1) 写出广义动量 $\vec{p}$ 的表达式；
   - (2) 作勒让德变换，写出系统的哈密顿量 $H(t,\vec{r},\vec{p})$；
   - (3) 利用泊松括号，检验物理量

     $$
     J_z=\vec{r}^{\,T}AJ\vec{p}+\frac{1}{2}m\omega_L\vec{r}^{\,2}=\sum_{i,j=1}^{2}(AJ)_{ij}r_ip_j+\frac{1}{2}m\omega_L\sum_{i=1}^{2}r_i^2
     $$

     是不是守恒量，其中反对称矩阵 $J$（$J_{ij}=-J_{ji}$）定义为 $J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$，并且：$AJA=-J$。

   **【解答】** （1）广义动量

   $$
   \vec{p}=mA(t)\dot{\vec{r} }
   $$

   （2）解出广义速度

   $$
   \begin{gathered}
   A(t)^2=1,\qquad A^{-1}=A\\
   m\dot{\vec{r} }=A(t)\vec{p}
   \end{gathered}
   $$

   作勒让德变换，得哈密顿量

   $$
   \begin{aligned}
   H&=\vec{p}\cdot\dot{\vec{r} }-L=\vec{p}\cdot\dot{\vec{r} }-\frac{1}{2}m\dot{\vec{r} }^{\,T}A(t)\dot{\vec{r} }+\frac{1}{2}m\omega_0^2\vec{r}^{\,T}A(t)\vec{r}\\
   &=\frac{1}{2m}\vec{p}^{\,T}A(t)\vec{p}+\frac{1}{2}m\omega_0^2\vec{r}^{\,T}A(t)\vec{r}
   \end{aligned}
   $$

   （3）先计算泊松括号，

   方法 1：利用基本对易关系

   $$
   \begin{aligned}
   [J_z,H]&=\Bigl[\vec{r}^{\,T}AJ\vec{p}+\frac{1}{2}m\omega_L\vec{r}^{\,2},\ \frac{1}{2m}\vec{p}^{\,T}A\vec{p}+\frac{1}{2}m\omega_0^2\vec{r}^{\,T}A\vec{r}\Bigr]\\
   &=\Bigl[\vec{r}^{\,T}AJ\vec{p},\frac{1}{2m}\vec{p}^{\,T}A\vec{p}\Bigr]+\Bigl[\vec{r}^{\,T}AJ\vec{p},\frac{1}{2}m\omega_0^2\vec{r}^{\,T}A\vec{r}\Bigr]+\Bigl[\frac{1}{2}m\omega_L\vec{r}^{\,2},\frac{1}{2m}\vec{p}^{\,T}A\vec{p}\Bigr]\\
   &\qquad\qquad+\Bigl[\frac{1}{2}m\omega_L\vec{r}^{\,2},\frac{1}{2}m\omega_0^2\vec{r}^{\,T}A\vec{r}\Bigr]\\
   &=\Bigl[\vec{r}^{\,T},\frac{1}{2m}\vec{p}^{\,T}A\vec{p}\Bigr]AJ\vec{p}+\vec{r}^{\,T}AJ\Bigl[\vec{p},\frac{1}{2}m\omega_0^2\vec{r}^{\,T}A\vec{r}\Bigr]+\Bigl[\frac{1}{2}m\omega_L\vec{r}^{\,2},\frac{1}{2m}\vec{p}^{\,T}A\vec{p}\Bigr]+0\\
   &=\frac{1}{m}\vec{p}^{\,T}AAJ\vec{p}-\vec{r}^{\,T}AJ(m\omega_0^2A\vec{r})+\frac{1}{4}\omega_L\bigl[\vec{r}^{\,2},\vec{p}^{\,T}A(t)\vec{p}\bigr]\\
   &=\frac{1}{m}\vec{p}^{\,T}J\vec{p}-m\omega_0^2\vec{r}^{\,T}(-J)\vec{r}+\frac{1}{2}\omega_Lr_j\bigl[r_j,\vec{p}^{\,T}A(t)\vec{p}\bigr]\\
   &=0-0+\omega_L\vec{r}^{\,T}A(t)\vec{p}=\omega_L\vec{r}^{\,T}A\vec{p}
   \end{aligned}
   $$

   又由

   $$
   \dot{A}J=\omega_L\begin{pmatrix}\cos\omega_Lt & -\sin\omega_Lt\\ -\sin\omega_Lt & -\cos\omega_Lt\end{pmatrix}\begin{pmatrix}0&-1\\1&0\end{pmatrix}=\omega_L\begin{pmatrix}-\sin\omega_Lt & -\cos\omega_Lt\\ -\cos\omega_Lt & \sin\omega_Lt\end{pmatrix}=-\omega_LA
   $$

   得

   $$
   \frac{\partial J_z}{\partial t}=\vec{r}^{\,T}\dot{A}J\vec{p}=-\omega_L\vec{r}^{\,T}A\vec{p}
   $$

   第二种计算泊松括号的方法（利用定义直接计算）：

   $$
   [J_z,H]=\sum_{\alpha=1}^{2}\frac{\partial(J_z,H)}{\partial(r_\alpha,p_\alpha)}=\sum_{\alpha=1}^{2}\begin{vmatrix}\displaystyle\sum_i(AJ)_{\alpha i}p_i+m\omega_Lr_\alpha & \displaystyle\sum_i(AJ)_{i\alpha}r_i\\[3ex] \displaystyle -m\omega_0^2\sum_jA_{\alpha j}r_j & \displaystyle\frac{1}{m}\sum_jA_{\alpha j}p_j\end{vmatrix}
   $$

   $$
   \begin{aligned}
   &=\frac{1}{m}\sum_{\alpha,i,j}(AJ)_{\alpha i}A_{\alpha j}p_ip_j+\omega_L\sum_{\alpha,j}A_{\alpha j}r_\alpha p_j+m\omega_0^2\sum_{\alpha,i,j}(AJ)_{i\alpha}A_{\alpha j}r_ir_j\\
   &=\frac{1}{m}\sum_{\alpha,i,j}A_{j\alpha}(AJ)_{\alpha i}p_ip_j+\omega_L\sum_{\alpha,j}A_{\alpha j}r_\alpha p_j+m\omega_0^2\sum_{\alpha,i,j}(AJ)_{i\alpha}A_{\alpha j}r_ir_j\\
   &=\frac{1}{m}\sum_{i,j}(AAJ)_{ij}p_ip_j+\omega_L\sum_{ij}A_{ij}r_ip_j+m\omega_0^2\sum_{ij}(AJA)_{ij}r_ir_j\\
   &=\frac{1}{m}\sum_{ij}J_{ij}p_ip_j-m\omega_0^2\sum_{ij}J_{ij}r_ir_j+\omega_L\sum_{ij}A_{ij}r_ip_j\\
   &=0-0+\omega_L\sum_{ij}A_{ij}r_ip_j
   \end{aligned}
   $$

4. （25 分）质量为 $m$ 的质点在地球表面附近运动的哈密度函数为：

   $$
   H=\frac{1}{2m}\bigl(p_x^2+p_y^2\bigr)+mgy
   $$

   其中 $x$ 为水平坐标，$y$ 为垂直坐标。

   - (1) 求哈密顿主函数 $W(x,y)$；
   - (2) 通过哈密顿-雅克比（Hamilton-Jacobi）方法求解 $x(t),y(t)$，其中初始条件为：

     $$
     x(t=0)=0,\ y(t=0)=h,\ \dot{x}(t=0)=v_0,\ \dot{y}(t=0)=0\text{。}
     $$

   **【解答】** （1）

   $$
   \frac{1}{2m}\left[\left(\frac{\partial W}{\partial x}\right)^2+\left(\frac{\partial W}{\partial y}\right)^2\right]+mgy=E
   $$

   分离变量：$W(x,y)\equiv W_x(x)+W_y(y)$

   $$
   \frac{1}{2m}\left[\left(\frac{dW_x}{dx}\right)^2+\left(\frac{dW_y}{dy}\right)^2\right]+mgy=E
   $$

   得到：

   $$
   \begin{gathered}
   \frac{1}{2m}\left(\frac{dW_x}{dx}\right)^2=\frac{\alpha^2}{2m}\\
   \frac{1}{2m}\left(\frac{dW_y}{dy}\right)^2+mgy=E-\frac{\alpha^2}{2m}
   \end{gathered}
   $$

   解得：

   $$
   \begin{gathered}
   W_x(x)=\alpha x\\
   W_y(y)=\int\sqrt{2m\Bigl(E-\frac{\alpha^2}{2m}-mgy\Bigr)}\,dy=-\frac{2\sqrt{2m} }{3mg}\left(E-\frac{\alpha^2}{2m}-mgy\right)^{3/2}
   \end{gathered}
   $$

   最终：

   $$
   W(x,y)=\alpha x-\frac{2\sqrt{2m} }{3mg}\left(E-\frac{\alpha^2}{2m}-mgy\right)^{3/2}
   $$

   （2）

   $$
   Q_1=\frac{\partial W}{\partial\alpha}=x+\frac{\alpha}{mg}\sqrt{E-\frac{\alpha^2}{2m}-mgy}
   $$

   $$
   Q_2=-t+\frac{\partial W}{\partial E}=-t-\frac{1}{mg}\sqrt{E-\frac{\alpha^2}{2m}-mgy}
   $$

   解得：

   $$
   \begin{gathered}
   x(t)=Q_1+\frac{\alpha}{m}(t+Q_2)\\
   y(t)=\frac{E-\alpha^2/2m}{mg}-\frac{1}{2}g(t+Q_1)^2\quad\text{（原文如此）}
   \end{gathered}
   $$

   由初始条件得：

   $$
   Q_1=Q_2=0,\ \alpha=mv_0,\ E=mgh+\frac{1}{2}mv_0^2
   $$

   即：

   $$
   \begin{gathered}
   x(t)=v_0t\\
   y(t)=h-\frac{1}{2}gt^2
   \end{gathered}
   $$

5. （15 分）质量为 $m$，半长轴 $a$、半短轴为 $b$ 的椭圆形匀质盘绕通过其中心且在盘平面内的固定轴 $e_{AO}$ 作匀速转动，角速度为 $\omega_0$。转轴与椭圆半长轴的夹角为 $\alpha$，转轴质量可以忽略。

   - (1) 求主转动惯量；
   - (2) 写出角速度在主轴系中的分量；
   - (3) 求该椭圆盘所受到力矩。

   <div class="tikz-fig"><img src="/assets/physics/theoretical-mechanics/2016-fall-final-with-answers-fig-01.svg" alt="图 1" /></div>

   **【解答】** 以椭圆盘中心 O 为原点，建立如图所示的主轴坐标系，$e_1$ 沿短轴方向，$e_3$ 沿长轴方向，$e_2$ 垂直纸面向里。转动角速度在此主轴系的分量为

   $$
   \omega_1=-\omega_0\sin\alpha,\ \omega_2=0,\ \omega_3=\omega_0\cos\alpha.
   $$

   因为匀速转动，所以 $\dot{\omega}_1=\dot{\omega}_2=\dot{\omega}_3=0$

   （1）主转动惯量

   $$
   \begin{aligned}
   I_1&=\iint\rho(y^2+z^2)ds=\frac{m}{\pi ab}\iint z^2dxdz=\frac{m}{\pi ab}\int_{-a}^{a}z^2dz\int_{-b\sqrt{1-z^2/a^2} }^{b\sqrt{1-z^2/a^2} }dx\\
   &=\frac{2m}{\pi a}\int_{-a}^{a}z^2\sqrt{1-\frac{z^2}{a^2} }\,dz
   \end{aligned}
   $$

   令

   $$
   z=a\cos\frac{\theta}{2}
   $$

   $$
   I_1=\frac{ma^2}{4\pi}\int_0^{2\pi}\frac{1-\cos2\theta}{2}d\theta=\frac{ma^2}{4}
   $$

   类似地，$I_3=\dfrac{mb^2}{4}$

   （2）转动角速度在此主轴系的分量为

   $$
   \omega_1=-\omega_0\sin\alpha,\ \omega_2=0,\ \omega_3=\omega_0\cos\alpha.
   $$

   因为匀速转动，所以 $\dot{\omega}_1=\dot{\omega}_2=\dot{\omega}_3=0$

   （3）由欧拉动力学方程

   $$
   \begin{cases}
   I_1\dot{\omega}_1-(I_2-I_3)\omega_2\omega_3=N_1\\
   I_2\dot{\omega}_2-(I_3-I_1)\omega_3\omega_1=N_2\\
   I_3\dot{\omega}_3-(I_1-I_2)\omega_1\omega_2=N_3
   \end{cases}
   $$

   可得 $N_1=N_3=0,\ N_2=(I_1-I_3)\omega_3\omega_1=-\dfrac{m(a^2-b^2)}{4}\omega_0^2\sin\alpha\cos\alpha$

   圆盘所受到的力矩大小为 $\dfrac{m(a^2-b^2)}{4}\omega_0^2\sin\alpha\cos\alpha$，方向为沿 $-e_2$
