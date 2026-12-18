---
title: "理论力学期末试卷（样卷）及参考解答"
---

# 理论力学期末试卷（样卷）及参考解答

<div class="exam-links">

阅读：[试题](/physics/theoretical-mechanics/sample-final) / [答案](/physics/theoretical-mechanics/sample-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/pdf/sample-final-with-answers.pdf) · [⬇️ 下载 PDF（93 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/theoretical-mechanics/pdf/sample-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/latex/sample-final/sample-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/sample-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/sample-final-2.pdf)

</div>

**可能用到的一些公式：**

刚体的欧拉动力学方程与欧拉运动学方程：

$$
\begin{aligned}
I_1\dot\omega_1-(I_2-I_3)\omega_2\omega_3&=M_1\\
I_2\dot\omega_2-(I_3-I_1)\omega_3\omega_1&=M_2\\
I_3\dot\omega_3-(I_1-I_2)\omega_1\omega_2&=M_3
\end{aligned}
\qquad\qquad
\begin{aligned}
\omega_1&=\dot\varphi\sin\theta\sin\psi+\dot\theta\cos\psi\\
\omega_2&=\dot\varphi\sin\theta\cos\psi-\dot\theta\sin\psi\\
\omega_3&=\dot\varphi\cos\theta+\dot\psi
\end{aligned}
$$

球坐标系中的速度分解：$\dot{\vec r}=\dot r\vec e_r+r\dot\theta\vec e_\theta+r\sin\theta\,\dot\varphi\vec e_\varphi$

电磁场中运动的带电粒子的拉格朗日函数：$L=\frac12mv^2-e(\phi-\vec v\cdot\vec A)$

正则变换生成函数的四种常用形式：

$$
\begin{aligned}
&F_1=F_1(q,Q,t), && p_\alpha=\frac{\partial F_1}{\partial q_\alpha}, && P_\alpha=-\frac{\partial F_1}{\partial Q_\alpha}, && H'=H+\frac{\partial F_1}{\partial t}\\
&F_2=F_2(q,P,t), && p_\alpha=\frac{\partial F_2}{\partial q_\alpha}, && Q_\alpha=\frac{\partial F_2}{\partial P_\alpha}, && H'=H+\frac{\partial F_2}{\partial t}\\
&F_3=F_3(p,Q,t), && q_\alpha=-\frac{\partial F_3}{\partial p_\alpha}, && P_\alpha=-\frac{\partial F_3}{\partial Q_\alpha}, && H'=H+\frac{\partial F_3}{\partial t}\\
&F_4=F_4(p,P,t), && q_\alpha=-\frac{\partial F_4}{\partial p_\alpha}, && Q_\alpha=\frac{\partial F_4}{\partial P_\alpha}, && H'=H+\frac{\partial F_4}{\partial t}
\end{aligned}
$$

## 一、（20 分）

位于坐标原点具有磁荷 $b$ 的磁单极子产生磁场，其矢势在球坐标系 $(r,\theta,\varphi)$ 中可以表示为

$$
\vec A=\frac{b(1-\cos\theta)}{r\sin\theta}\vec e_\varphi
$$

其中 $\vec e_\varphi$ 为方位角的单位矢量。考虑一个电荷为 $e$、质量为 $m$ 的粒子在该磁场中的运动。

1. 写出球坐标系中该带电粒子的拉格朗日函数表达式，并找出至少两个独立的运动积分。
2. 在直角坐标系 $(x,y,z)$ 中写下相应的哈密顿函数 $H$ 以及关于第三个自由度 $(z,p_z)$ 的哈密顿正则方程。

**【解答】** （1）拉氏函数

$$
L=\frac12m\left(\dot r^2+r^2\dot\theta^2+r^2\sin^2\theta\,\dot\varphi^2\right)+eb(1-\cos\theta)\dot\varphi
$$

运动积分：

$$
p_\varphi=mr^2\sin^2\theta\,\dot\varphi+eb(1-\cos\theta)=\text{const.},\qquad
H=\frac12m\left(\dot r^2+r^2\dot\theta^2+r^2\sin^2\theta\,\dot\varphi^2\right)=\text{const}
$$

（2）拉格朗日函数

$$
L=\frac12m(\dot x^2+\dot y^2+\dot z^2)+\frac{eb}{r}\,\frac{x\dot y-\dot xy}{r+z}
$$

哈密顿函数

$$
H=\frac{1}{2m}\left\{\left(p_x+\frac{eb}{r(r+z)}y\right)^2+\left(p_y-\frac{eb}{r(r+z)}x\right)^2+p_z^2\right\}
$$

正则方程

$$
\dot z=\frac{p_z}{m},\qquad
\dot p_z=\frac{eb}{m}\frac{1}{r^3}\left\{yp_x-xp_y+\frac{eb(r-z)}{r}\right\}
$$

## 二、（20 分）

质量为 $m$ 的拉格朗日陀螺，即重力场中绕定点转动的对称重陀螺，三个主转动惯量为 $I_1=I_2\neq I_3$，质心到固定点的距离为 $l$。

1. 选取三个欧拉角作为广义坐标，写出哈密顿函数 $H(\phi,\theta,\psi,p_\varphi,p_\theta,p_\psi)$。
2. 利用哈密顿-雅可比方程，求哈密顿主函数 $S(t,\phi,\theta,\psi)$。（可保留积分形式，无需求积）

**【解答】** 1.

$$
H=\frac{1}{2I_1}\left\{\frac{(p_\phi-p_\psi\cos\theta)^2}{\sin^2\theta}+p_\theta^2\right\}+\frac{p_\psi^2}{2I_3}+mgl\cos\theta
$$

2. 令

$$
S=-Et+p_\phi\phi+p_\psi\psi+W_\theta(\theta)
$$

$$
\frac{1}{2I_1}\left\{\frac{(p_\phi-p_\psi\cos\theta)^2}{\sin^2\theta}+\left(\frac{dW_\theta}{d\theta}\right)^2\right\}+\frac{p_\psi^2}{2I_3}+mgl\cos\theta=E
$$

$$
\Longrightarrow\frac{dW_\theta}{d\theta}=\pm\sqrt{2I_1\left(E-\frac{p_\psi^2}{2I_3}-mgl\cos\theta\right)-\frac{(p_\phi-p_\psi\cos\theta)^2}{\sin^2\theta} }
$$

$$
\Longrightarrow S=-Et+p_\phi\phi+p_\psi\psi\pm\int\sqrt{2I_1\left(E-\frac{p_\psi^2}{2I_3}-mgl\cos\theta\right)-\frac{(p_\phi-p_\psi\cos\theta)^2}{\sin^2\theta} }\,d\theta
$$

## 三、（20 分）

以向下为 $x$ 轴的正方向，讨论落体运动。

1. 设初始时刻的位移为 $x(t=0)=x_0$，动量为 $p(t=0)=p_0$，证明

   $$
   x(t),\,p(t)\to x_0,\,p_0
   $$

   是正则变换。
2. 对此变换逐个判断四种常用生成函数是否存在；若存在，则求出各生成函数表达式和哈密顿函数 $K(t,x_0,p_0)$。
3. 分别求出初值 $x_0,p_0$ 这两个守恒量所对应的（准）对称变换。

**【解答】** 1. 变换关系

$$
\begin{cases}
x=x_0+\dfrac{p_0}{m}t+\dfrac12gt^2\\[1ex]
p=p_0+mgt
\end{cases}
\qquad
\begin{cases}
x_0=x-\dfrac{p}{m}t+\dfrac12gt^2\\[1ex]
p_0=p-mgt
\end{cases}
$$

判断可积性

$$
\delta F=p\delta x-p_0\delta x_0=mgt\,\delta x+\left(\frac pmt-gt^2\right)\delta p,\qquad
F=mgxt+\frac{p^2}{2m}t-pgt^2
$$

所以是正则变换。

2.（1）第一类生成函数 $F_1(t,x,x_0)$：
$\dfrac{\partial x_0}{\partial p}=-\dfrac tm\neq0$，存在。生成函数为

$$
\left.\begin{aligned}
F_1(t,x,x_0)&=F=mgxt+\frac{p^2}{2m}t-pgt^2\\
p&=\frac mt(x-x_0)+\frac12mgt
\end{aligned}\right\}\Longrightarrow
F_1(t,x,x_0)=\frac12mgt(x+x_0)+\frac{m}{2t}(x-x_0)^2-\frac38mg^2t^3
$$

哈密顿函数

$$
\left.\begin{aligned}
&\left.\begin{aligned}K&=H+\frac{\partial F_1}{\partial t}\\ H&=\frac{p^2}{2m}-mgx\end{aligned}\right\}\Longrightarrow K=\frac{p^2}{2m}-\frac12mg(x-x_0)-\frac{m}{2t^2}(x-x_0)^2-\frac98mg^2t^2\\
&\qquad\qquad x=x_0+\frac{p_0}{m}t+\frac12gt^2,\qquad p=p_0+mgt
\end{aligned}\right\}\Longrightarrow K=-mg^2t^2
$$

（2）第二类生成函数 $F_2(t,x,p_0)$：
$\dfrac{\partial p_0}{\partial p}=1\neq0$，存在，生成函数为

$$
F_2(t,x,p_0)=F+x_0p_0=mgxt+xp_0-\frac12gt^2p_0-\frac{p_0^2}{2m}t-\frac12mg^2t^3
$$

哈密顿函数

$$
\left.\begin{aligned}K&=H+\frac{\partial F_2}{\partial t}\\ H&=\frac{p^2}{2m}-mgx\end{aligned}\right\}\Longrightarrow K=-mg^2t^2
$$

（或：对应同一个生成函数 $F(t,x,p)$，故 $K$ 与第一类变换时相等。）

（3）第三类生成函数 $F_3(t,p,x_0)$：
$\dfrac{\partial x_0}{\partial x}=1\neq0$，存在，生成函数为

$$
F_3(t,p,x_0)=F-xp=-\frac{p^2}{2m}t+\frac12gt^2p-px_0+mgtx_0-\frac12mg^2t^3
$$

哈密顿函数 $K=-mg^2t^2$。

（4）第四类生成函数 $F_4(t,p,p_0)$：
$\dfrac{\partial p_0}{\partial x}=0$，不存在。

3.（1）$x_0$ 守恒，对应的无穷小对称变换

$$
\delta x=[x,\epsilon x_0]=-\frac tm\epsilon,\qquad \delta p=[p,\epsilon x_0]=-\epsilon
$$

对称变换为

$$
x'=x-\frac tm\lambda,\qquad p'=p-\lambda
$$

（2）$p_0$ 守恒，对应的无穷小对称变换

$$
\delta x=[x,\epsilon p_0]=\epsilon,\qquad \delta p=[p,\epsilon p_0]=0
$$

准对称变换为

$$
x'=x+\lambda,\qquad p'=p
$$

## 四、（10 分）

用弹性势能为

$$
mgl(\theta_1-\theta_2)^2
$$

的轻弹簧连接两个平面单摆。单摆的刚性杆长度分别为 $2l,\ l$；质点质量分别为 $m,\ m$；与垂直方向夹角为 $\theta_1,\theta_2$。

<div class="tikz-fig"><img src="/assets/physics/theoretical-mechanics/sample-final-with-answers-fig-01.svg" alt="图 1" /></div>

1. 写出微振动拉氏量。
2. 求模态矩阵和自然频率。

**【解答】** 1.

$$
L=\frac12\left(4ml^2\dot\theta_1^2+ml^2\dot\theta_2^2\right)-\frac12\left(4mgl\theta_1^2+3mgl\theta_2^2-4mgl\theta_1\theta_2\right)
$$

2.

$$
\omega^2=\left(2\pm\sqrt2\right)\frac gl,\qquad
A=\frac14\begin{pmatrix}1-\sqrt2 & 1+\sqrt2\\ 2 & 2\end{pmatrix}
$$

## 五、（15 分）

取平面直角坐标系，以水平为 $x$ 轴，向下为 $y$ 轴。利用相空间的莫培督原理求抛物问题的相轨道。

**【解答】** 相空间的莫培督原理（以 $x$ 为参数）

$$
\delta\int_{\mathrm A}^{\mathrm B}(p_x+p_yy')\,dx=0
$$

等能约束

$$
H=\frac{1}{2m}\left(p_x^2+p_y^2\right)-mgy=E\Longrightarrow y=\frac{1}{2m^2g}\left(p_x^2+p_y^2\right)-\frac{E}{mg}
$$

消去 $y$，得两个欧拉方程

$$
\left\{\begin{aligned}
\frac{1}{m^2g}\frac{d}{dx}(p_xp_y)&=1+\frac{1}{m^2g}p_yp_x'\\
0&=\frac{1}{m^2g}p_xp_x'
\end{aligned}\right.
$$

$$
\Longrightarrow p_x=p_{x0}=\text{constant}\Longrightarrow p_y=\frac{m^2g}{p_{x0} }x+p_{y0}
$$

于是

$$
y(x)=\frac{m^2g}{2p_{x0}^2}x^2+\frac{p_{y0} }{p_{x0} }x+\frac{1}{mg}\left(\frac{p_{x0}^2+p_{y0}^2}{2m}-E\right),\qquad
p_y(x)=\frac{m^2g}{p_{x0} }x+p_{y0},\qquad
p_x(x)=p_{x0}
$$

## 六、（15 分）

自然长度为 $l$、弹性系数为 $k$ 的轻弹簧，两端连结质量分别为 $m_1$ 和 $m_2$ 的质点，整个系统放置在光滑桌面上运动。

1. 写出系统的拉格朗日函数。
2. 找出足够多的循环坐标，用劳斯变换降阶，求出径向运动的一维等效拉氏量。
3. 求一维等效运动的平衡点和微振动频率。

**【解答】** 1. 质心坐标 $(x,y)$，相对运动采用平面极坐标 $(r,\theta)$，

$$
L=\frac12(m_1+m_2)(\dot x^2+\dot y^2)+\frac12\mu\left(\dot r^2+r^2\dot\theta^2\right)-\frac12k(r-l)^2
$$

其中折合质量

$$
\mu=\frac{m_1m_2}{m_1+m_2}
$$

2. 循环坐标 $\{x,y,\theta\}$

$$
p_x=(m_1+m_2)\dot x,\qquad p_y=(m_1+m_2)\dot y,\qquad p_\theta=\mu r^2\dot\theta
$$

$$
L_{\mathrm{eff} }=L-p_x\dot x-p_y\dot y-p_\theta\dot\theta=\frac12\mu\dot r^2-\frac{p_\theta^2}{2\mu}\frac{1}{r^2}-\frac12k(r-l)^2-\frac{p_x^2+p_y^2}{2(m_1+m_2)}
$$

3. 平衡点

$$
V_{\mathrm{eff} }(r)=\frac{p_\theta^2}{2\mu}\frac{1}{r^2}+\frac12k(r-l)^2
$$

$$
\frac{dV_{\mathrm{eff} } }{dr}=-\frac{p_\theta^2}{\mu}\frac{1}{r^3}+k(r-l)=0\Longrightarrow r=r_0\ \text{（可不解）}
$$

$$
V_{\mathrm{eff} }\approx V_0+\frac12\left(\frac{3p_\theta^2}{\mu}\frac{1}{r_0^4}+k\right)(r-r_0)^2
$$

微振动频率

$$
\omega^2=\frac1\mu\left(\frac{3p_\theta^2}{\mu}\frac{1}{r_0^4}+k\right)
$$
