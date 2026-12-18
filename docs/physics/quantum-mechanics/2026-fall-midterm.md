---
title: "2026 年秋季学期量子力学（A）期中试卷（石名俊班）"
---

# 2026 年秋季学期量子力学（A）期中试卷（石名俊班）

<div class="exam-links">

阅读：**试题** / [答案](/physics/quantum-mechanics/2026-fall-midterm-answers) / [试题+答案](/physics/quantum-mechanics/2026-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2026-fall-midterm.pdf) · [⬇️ 下载 PDF（93 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2026-fall-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2026-fall-midterm/2026-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2026-fall-midterm.pdf)

</div>

共六题，任选五题，每题 20 分

## 问题 1（20 分）

在有限维复空间 $\mathbb{C}^N$ 中，证明下面两个结论：

- (1) 如果三个矩阵 $A,B,C$ 满足

  $$
  [A,C]=0,\qquad [B,C]=0,\qquad [A,B]\neq 0,
  $$

  那么 $C$ 存在简并.
- (2) 任意一个矩阵都可以表示为一个厄密矩阵和一个反厄密矩阵的和. 酉矩阵也是如此，而且酉矩阵的厄密部分和反厄密部分是对易的.

## 问题 2（20 分）

考虑自旋 1/2 粒子的密度矩阵

$$
\rho=\begin{pmatrix}\rho_{00} & \rho_{01}\\ \rho_{10} & \rho_{11}\end{pmatrix},
$$

又可以用 Bloch 向量表示：

$$
\rho=\frac12\left(\mathbf{1}+\mathbf{r}\cdot\bm{\sigma}\right).
$$

我们希望建立 $\rho$ 的矩阵元与 Bloch 向量之间的直接联系：找到一个矩阵 $V$，使得

$$
\begin{pmatrix}1\\ r_1\\ r_2\\ r_3\end{pmatrix}
=V\begin{pmatrix}\rho_{00}\\ \rho_{01}\\ \rho_{10}\\ \rho_{11}\end{pmatrix}.
$$

## 问题 3（20 分）

考虑 $\mathbb{C}^3$ 中的五个归一化的实向量

$$
\ket{\varphi_j}=\begin{pmatrix}
\sin\theta\cos\dfrac{4\pi j}{5}\\[2mm]
\sin\theta\sin\dfrac{4\pi j}{5}\\[2mm]
\cos\theta
\end{pmatrix},\qquad j=0,1,2,3,4,
$$

其中 $\cos^2\theta=\dfrac{1}{\sqrt5}$，$0<\theta<\dfrac{\pi}{2}$. 相应的投影算子记作 $\Pi_j=\ketbra{\varphi_j}{\varphi_j}$.

假设一种确定的、非互文的隐变量赋值 $v(\Pi_j)\in\{0,1\}$，它必须尊重任意一对正交投影算子不能同时取值 1 这一规则.

- (1) 证明 $\braket{\varphi_j}{\varphi_{j+1} }=0$，因而 $\Pi_j\Pi_{j+1}=0$ 且 $[\Pi_j,\Pi_{j+1}]=0$. 这里下标按模 5 理解.
- (2) 证明上述非互文赋值必须满足 $\sum_{j=0}^{4}v(\Pi_j)\le 2$，从而得到相应的统计不等式

  $$
  \sum_{j=0}^{4}\langle\Pi_j\rangle_{NC}\le 2.
  $$

  其中下标 NC 指的是 Non-Contextual.
- (3) 对于量子态 $\ket{\psi}=(0,0,1)^T$，计算 $\sum_{j=0}^{4}\bra{\psi}\Pi_j\ket{\psi}$，判断是否违反上述不等式.

## 问题 4（20 分）

$N$ 能级量子系统在其自身 Hamilton 量的支配下演化，演化算子用酉矩阵 $U(t)$ 表示，并设为已知. 考虑观测量 $A$ 的跃迁概率. $A$ 的本征值和本征向量分别记作 $a_i$ 和 $\ket{\alpha_i}$，且没有简并.

- (1) 写出观测量 $A$ 的跃迁概率 $p_{i\to j}$，即从本征态 $\ket{\alpha_i}$ 跃迁至另一个本征态 $\ket{\alpha_j}$ 的概率. 或者更准确地说，设 $t=0$ 时系统处于 $A$ 的某个本征态 $\ket{\alpha_i}$，在 $t$ 时刻测量 $A$，得到结果 $a_j$ 的概率.
- (2) 把跃迁概率 $p_{i\to j}$ 作为矩阵 $P$ 的矩阵元，证明矩阵 $P$ 是双随机矩阵.

## 问题 5（20 分）

两个自旋 1/2 粒子 A 和 B 组成两体量子子系统，该系统的 Hamilton 量为

$$
H=\frac{\hbar}{2}\left[\Delta\left(\sigma_z^A-\sigma_z^B\right)+J\left(\sigma_x^A\sigma_x^B+\sigma_y^A\sigma_y^B\right)\right],
$$

其中 $\Delta>0$，$J\in\mathbb{R}$. 该形式的 Hamilton 量可以理解为两个跃迁频率不完全相同、具有激发交换耦合的量子比特，在适当旋转参考系中的有效 Hamilton 量.

设在 $t=0$ 的初始时刻，两个粒子处于直积态 $\ket{\Psi(0)}=\ket{01}$.

- (1) 证明系统在任意时刻的量子态都可以表达为

  $$
  \ket{\Psi(t)}=\alpha(t)\ket{01}+\beta(t)\ket{10},
  $$

  并求出 $\alpha(t)$ 和 $\beta(t)$.
- (2) 系统能否演化到最大纠缠态？为了演化到最大纠缠态，参数 $\Delta$ 和 $J$ 应该满足什么条件？

## 问题 6（20 分）

Jarzynski 等式是非平衡统计物理中一个非常深刻的结果. 它说明：即使一个热力学过程进行得很快，系统严重偏离平衡态，我们仍然可以通过对不同实验中所做功的统计平均，准确地得到两个平衡态之间的自由能差.

在量子情形下，通常我们可以测量能量，但对于一般的时间依赖量子过程，功并不能简单地定义为一个通常意义下的对厄密算子进行单次测量得到的结果，一种标准方法是两次能量测量方案.

考虑一个有限维、在驱动期间与环境隔离的量子系统. 初始时刻 Hamilton 量设为 $H_A$，满足

$$
H_A\ket{n^A}=E_n^A\ket{n^A}.
$$

初始态是 Gibbs 态：

$$
\rho_A=\frac{e^{-\beta H_A} }{Z_A},\qquad Z_A=\operatorname{Tr}\left(e^{-\beta H_A}\right),
$$

其中 $\beta=\dfrac{1}{k_BT}$，$k_B$ 为 Boltzmann 常数，$T$ 为温度. 初始测量得到能量 $E_n^A$ 的概率为

$$
p_n^A=\frac{e^{-\beta E_n^A} }{Z_A}.
$$

通过改变 Hamilton 量，让系统在一个时间依赖的 Hamilton 量 $H(t)$ 的支配下演化，演化算子为 $U(t)$. 在 $\tau$ 时刻，系统的 Hamilton 量为 $H_B$，满足

$$
H_B\ket{m^B}=E_m^B\ket{m^B}.
$$

如果初始测量结果为 $n$，最终 $\tau$ 时刻的测量结果为 $m$，那么定义该次实验的功为

$$
W_{mn}=E_m^B-E_n^A.
$$

对应的联合概率为

$$
p(n,m)=\frac{e^{-\beta E_n^A} }{Z_A}\left|\bra{m^B}U(t)\ket{n^A}\right|^2.
$$

证明 Jarzynski 等式

$$
\left\langle e^{-\beta W}\right\rangle=e^{-\beta\Delta F},
$$

其中

$$
\left\langle e^{-\beta W}\right\rangle=\sum_{n,m}p(n,m)e^{-\beta W_{mn} },
$$

$\Delta F=F_B-F_A$，$F_A$ 和 $F_B$ 分别是初始时刻和最终时刻系统的自由能，

$$
F_A=-k_BT\ln\left(\operatorname{Tr}\left[e^{-\beta H_A}\right]\right)=-k_BT\ln Z_A,
$$

$F_B$ 与此类似.
