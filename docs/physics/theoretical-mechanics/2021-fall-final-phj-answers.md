---
title: "2021 年秋季学期理论力学期末试卷（潘海俊班）参考解答"
---

# 2021 年秋季学期理论力学期末试卷（潘海俊班）参考解答

<div class="exam-links">

阅读：[试题](/physics/theoretical-mechanics/2021-fall-final-phj) / **答案** / [试题+答案](/physics/theoretical-mechanics/2021-fall-final-phj-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/pdf/2021-fall-final-phj-answers.pdf) · [⬇️ 下载 PDF（53 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/theoretical-mechanics/pdf/2021-fall-final-phj-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/latex/2021-fall-final-phj/2021-fall-final-phj.tex) · [🗂️ 原合集（第 4-6 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/theoretical-mechanics-2021-fall-phj-midterm-final.pdf) · [🗂️ 原合集（第 1-2 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/theoretical-mechanics-2021-fall-final-answers.pdf)

</div>

2022 年 1 月 15 日 14:30--16:40（有部分魔改）

## 一

（1）由母函数的微分关系：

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

（1）由泊松定理，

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

（注：参考答案按 $H=\dfrac{p^2}{2}+\dfrac1{q^2}$ 求解．）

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

## 五

## 六
