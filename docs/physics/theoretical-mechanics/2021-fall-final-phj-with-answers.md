---
title: "2021 年秋季学期理论力学期末试卷（潘海俊班）及参考解答"
---

# 2021 年秋季学期理论力学期末试卷（潘海俊班）及参考解答

<div class="exam-links">

阅读：[试题](/physics/theoretical-mechanics/2021-fall-final-phj) / [答案](/physics/theoretical-mechanics/2021-fall-final-phj-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/pdf/2021-fall-final-phj-with-answers.pdf) · [⬇️ 下载 PDF（77 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/theoretical-mechanics/pdf/2021-fall-final-phj-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/latex/2021-fall-final-phj/2021-fall-final-phj.tex) · [🗂️ 原合集（第 4-6 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/theoretical-mechanics-2021-fall-phj-midterm-final.pdf) · [🗂️ 原合集（第 1-2 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/theoretical-mechanics-2021-fall-final-answers.pdf)

</div>

2022 年 1 月 15 日 14:30--16:40（有部分魔改）

## 一

一维谐振子的哈密顿量为

$$
H(q,p)=\frac12(p^2+\omega^2q^2)
$$

如果选第一类生成函数（母函数）

$$
F_1(q,Q)=\frac12\omega q^2\cot(2\pi Q)
$$

（1）写出与母函数 $F_1$ 对应的正则变换；

（2）写出新的哈密顿量 $K(Q,P)$；

（3）根据新哈密顿量求解 $q(t)$ 和 $p(t)$．

**【解答】** （1）由母函数的微分关系：

$$
dF_1(q,Q,t)=p\,dq-P\,dQ+(\tilde H-H)\,dt
$$

易得：

$$
p=\frac{\partial F_1}{\partial q}=\omega q\cot(2\pi Q),\qquad P=-\frac{\partial F_1}{\partial Q}=\pi\omega q^2\csc^2(2\pi Q)
$$

整理后可得相应的正则变换为：

$$
q=\Big(\frac{P}{\pi\omega}\Big)^{1/2}\sin(2\pi Q),\qquad p=\Big(\frac{P\omega}{\pi}\Big)^{1/2}\cos(2\pi Q)
$$

（2）新的哈密顿函数为：

$$
\tilde H(Q,P)=\frac{\partial F_1}{\partial t}+H=H\big(q(Q,P),p(Q,P)\big)=\frac{\omega}{2\pi}P\equiv\nu P
$$

其中 $\nu\equiv\dfrac{\omega}{2\pi}$ 为谐振子的频率．

（3）根据哈密顿正则方程有：

$$
\dot Q=\frac{\partial\tilde H}{\partial P}=\nu,\qquad \dot P=-\frac{\partial\tilde H}{\partial Q}=0
$$

积分上两式：

$$
Q(t)=\nu(t-t_0),\qquad P(t)=\text{const.}=\frac{E}{\nu}
$$

代入正则变换，得：

$$
q(t)=a\sin\omega(t-t_0),\qquad p(t)=a\,\omega\cos\omega(t-t_0)
$$

其中 $a$ 为谐振子的振幅，定义为：

$$
a\equiv\frac{\sqrt{2E} }{\omega}
$$

## 二

已知对某三维体系的粒子

$$
H=\frac{\vec p^{\,2} }{2m}+\frac12k\vec r^{\,2}
$$

力学量

$$
G=\sum_{i,j\in\{1,2,3\} }\frac12A_{ij}p_ip_j+\frac12B_{ij}x_ix_j+C_{ij}x_ip_j
$$

是运动常数，并且 $A,B$ 均为对称矩阵．

（1）求 $A,B,C$ 矩阵满足的条件；

（2）$G$ 可以看作多个独立的二次型守恒量的线性组合，求出独立守恒量的个数．

**【解答】** （1）由泊松定理，

$$
\frac{dG}{dt}=[G,H]=-\frac k2A_{ij}p_ir_j+\frac1{2m}B_{ij}r_ip_j-\frac1mC_{ij}p_ip_j+kC_{ij}r_ir_j=0
\ \Longrightarrow\ \begin{cases}A=\dfrac1mD\\[4pt] B=kD\\[2pt] C^T=-C\end{cases}
$$

即 $A,B$ 必须是成正比的对称矩阵，

$$
B=mkA
$$

并且 $C$ 是反对称矩阵．

（2）$G$ 可以写成

$$
G=D_{ij}\Big(\frac1{2m}p_ip_j+\frac12kr_ir_j\Big)+\frac12C_{ij}(r_ip_j-r_jp_i)
$$

是 9 个守恒量的线性组合，分别为对称张量

$$
\frac1{2m}p_ip_j+\frac12kr_ir_j
$$

有 6 个独立分量；以及反对称张量

$$
r_ip_j-r_jp_i
$$

有 3 个独立分量（是角动量）．

## 三

某单自由度体系的哈密顿量为

$$
H=\frac{p^2}{2}+\frac1q
$$

设

$$
q|_{t=0}=1,\qquad p|_{t=0}=0
$$

（1）写出该系统的哈密顿方程；

（2）试利用哈密顿雅可比方法求解 $q(t)$．

**【解答】** （注：参考答案按 $H=\dfrac{p^2}{2}+\dfrac1{q^2}$ 求解．）

（1）

$$
\dot q=\frac{\partial H}{\partial p}=p,\qquad \dot p=-\frac{\partial H}{\partial q}=\frac2{q^3}
$$

（2）哈密顿-雅可比方程为

$$
\frac12\Big(\frac{\partial W}{\partial q}\Big)^2+\frac1{q^2}=P
$$

所以

$$
S=W-Pt=\int\sqrt{2\Big(P-\frac1{q^2}\Big)}\,dq-Pt
$$

因而

$$
Q=\frac{\partial S}{\partial P}=\int\frac{dq}{\sqrt{2\big(P-\frac1{q^2}\big)} }-t=\frac{\sqrt{Pq^2-1} }{\sqrt2\,P}-t
$$

利用初始条件得到 $P=H=1$，$Q=0$．由此给出

$$
t=\sqrt{\frac{q^2-1}{2} }
$$

由此得到

$$
q(t)=\sqrt{1+2t^2}
$$

## 四

对某在 $x$ 轴上一维运动的质量为 $m$ 的粒子，求出其哈密顿函数，哈密顿矢量场，和画出其典型相轨道：

（1）受力为 $F_x=-kx^3\quad(k>0)$；

（2）受力为 $F_x=kx\quad(k>0)$．

## 五

对某体系

$$
\dot q=p\qquad \dot p=-2(q+p)
$$

（1）判断 $(q,p)$ 是否为哈密顿体系；

（2）如果在变换

$$
Q=qe^t\qquad P=(q+p)e^t
$$

下，是否 $(Q,P)$ 为哈密顿体系；

（3）假设在初始 $t=0$ 时，$(Q,P)$ 的相平面上布满了足够多的相点，在时间 $t=\tau>0$ 的演化下，求位于相曲线内部的相点构成的面积 $S$；

（4）将 $(Q,P)$ 对应到 $(q,p)$ 的相平面上，求 $t=0$ 和 $t=\tau>0$ 演化下位于相曲线内部的相点构成的面积 $S_0$ 和 $S_\tau$．

## 六

对某质量分布均匀为 $m$，长宽为 $a$，$\sqrt2a$ 的薄板，可以沿着几何中心光滑转动，初始时刻在 $x_1,x_3$ 平面内与 $x_1$ 轴成 $30^\circ$ 的部位有初始角速度 $\Omega$（见图 4）．

（1）求薄板沿各个方向的主转动惯量；

（2）求初始角动量同初始角速度的夹角；

（3）求沿 $x_2$ 轴方向的角速度 $\omega_2(t)$；

（4）当时间趋于无限时，薄板的角速度会趋于恒定值，求出此角速度．

<div class="tikz-fig"><img src="/assets/physics/theoretical-mechanics/2021-fall-final-phj-with-answers-fig-01.svg" alt="图 1" /></div>
