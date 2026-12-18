---
title: "2026 年秋季学期量子力学（A）期中试卷（石名俊班）及参考解答"
---

# 2026 年秋季学期量子力学（A）期中试卷（石名俊班）及参考解答

<div class="exam-links">

阅读：[试题](/physics/quantum-mechanics/2026-fall-midterm) / [答案](/physics/quantum-mechanics/2026-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2026-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（126 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2026-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2026-fall-midterm/2026-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2026-fall-midterm.pdf)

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

**【解答】** **（1）**反证. 设 $C$ 无简并. 设 $\ket{\lambda}$ 是 $C$ 的任一本征向量，本征值为 $\lambda$. 由 $[A,C]=0$，

$$
C\left(A\ket{\lambda}\right)=AC\ket{\lambda}=\lambda\left(A\ket{\lambda}\right),
$$

故 $A\ket{\lambda}$ 仍在 $\lambda$ 的本征子空间内. 无简并意味着该本征子空间是一维的，因此

$$
A\ket{\lambda}=a_\lambda\ket{\lambda}.
$$

也就是说，$C$ 的每个本征向量都是 $A$ 的本征向量；同理也都是 $B$ 的本征向量. 于是 $A$ 与 $B$ 在 $C$ 的本征基下同时对角化，从而 $[A,B]=0$，与题设 $[A,B]\neq 0$ 矛盾. 所以 $C$ 必有简并. $\square$

**（2）**对任意矩阵 $A$，有分解

$$
A=\frac{A+A^\dagger}{2}+\frac{A-A^\dagger}{2}.
$$

第一项是厄密矩阵，第二项是反厄密矩阵. 对酉矩阵 $U$，令

$$
H=\frac{U+U^\dagger}{2},\qquad K=\frac{U-U^\dagger}{2}.
$$

则 $H^\dagger=H$，$K^\dagger=-K$. 并且

$$
[H,K]=\frac14\left[U+U^\dagger,\,U-U^\dagger\right]=-\frac12\left[U,U^\dagger\right]=0,
$$

因为 $UU^\dagger=U^\dagger U=\mathbf{1}$. 故酉矩阵的厄密部分与反厄密部分对易. $\square$

**评分细则**

**(1)(2)** 各 10 分，如伪证根据证明步骤酌情给分.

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

**【解答】** 将 Bloch 表示写成矩阵：

$$
\rho=\frac12\left(\mathbf{1}+\mathbf{r}\cdot\bm{\sigma}\right)
=\frac12\begin{pmatrix}1+r_3 & r_1-\mathrm{i} r_2\\ r_1+\mathrm{i} r_2 & 1-r_3\end{pmatrix}.
$$

与 $\rho$ 的矩阵元比较，得

$$
\rho_{00}=\frac{1+r_3}{2},\qquad \rho_{11}=\frac{1-r_3}{2},\qquad
\rho_{01}=\frac{r_1-\mathrm{i} r_2}{2},\qquad \rho_{10}=\frac{r_1+\mathrm{i} r_2}{2}.
$$

反解出

$$
1=\rho_{00}+\rho_{11},\qquad r_1=\rho_{01}+\rho_{10},\qquad
r_2=\mathrm{i}\left(\rho_{01}-\rho_{10}\right),\qquad r_3=\rho_{00}-\rho_{11}.
$$

因此

$$
V=\begin{pmatrix}
1 & 0 & 0 & 1\\
0 & 1 & 1 & 0\\
0 & \mathrm{i} & -\mathrm{i} & 0\\
1 & 0 & 0 & -1
\end{pmatrix}.
$$

也可以直接读出其逆矩阵为

$$
V^{-1}=\frac12\begin{pmatrix}
1 & 0 & 0 & 1\\
0 & 1 & -\mathrm{i} & 0\\
0 & 1 & \mathrm{i} & 0\\
1 & 0 & 0 & -1
\end{pmatrix},
$$

求逆得到 $V$.

**评分细则**

正确写出 4 个矩阵元即得 10 分，写对 V 得 20 分，没写对视中间过程给分.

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

**【解答】** **（1）**相邻两个向量的角度差为 $\frac{4\pi}{5}$，故

$$
\braket{\varphi_j}{\varphi_{j+1} }=\sin^2\theta\cos\frac{4\pi}{5}+\cos^2\theta.
$$

利用 $\cos^2\theta=\frac{1}{\sqrt5}$，即 $\sin^2\theta=1-\frac{1}{\sqrt5}$，并注意 $\cos\frac{4\pi}{5}=-\cos\frac{\pi}{5}$，得

$$
\braket{\varphi_j}{\varphi_{j+1} }=\frac{1}{\sqrt5}\left[1-(\sqrt5-1)\cos\frac{\pi}{5}\right].
$$

代入 $\cos\frac{\pi}{5}=\frac{1+\sqrt5}{4}$：

$$
1-(\sqrt5-1)\cdot\frac{1+\sqrt5}{4}=1-\frac{5-1}{4}=0.
$$

所以 $\braket{\varphi_j}{\varphi_{j+1} }=0$. 于是

$$
\Pi_j\Pi_{j+1}=\ketbra{\varphi_j}{\varphi_j}\,\ketbra{\varphi_{j+1} }{\varphi_{j+1} }
=\ket{\varphi_j}\braket{\varphi_j}{\varphi_{j+1} }\bra{\varphi_{j+1} }=0.
$$

又 $\Pi_j,\Pi_{j+1}$ 都是厄密算子，且乘积为零，故 $[\Pi_j,\Pi_{j+1}]=\Pi_j\Pi_{j+1}-\Pi_{j+1}\Pi_j=0$.

**评分细则 (1)**：共 8 分，写出内积的结果和 $\cos\frac{\pi}{5}$ 的值各得 3 分，完成证明得 8 分.

**（2）**对每一对相邻的正交投影算子，非互文赋值必须满足

$$
v(\Pi_j)+v(\Pi_{j+1})\le 1.
$$

对 $j=0,1,2,3,4$ 求和（下标模 5）：

$$
2\sum_{j=0}^{4}v(\Pi_j)=\sum_{j=0}^{4}\left[v(\Pi_j)+v(\Pi_{j+1})\right]\le 5.
$$

因此 $\sum_{j=0}^{4}v(\Pi_j)\le\frac52$. 由于左边是整数，故

$$
\sum_{j=0}^{4}v(\Pi_j)\le 2.
$$

对隐变量分布求平均，即得非互文不等式

$$
\sum_{j=0}^{4}\langle\Pi_j\rangle_{NC}\le 2.
$$

**评分细则 (2)**：共 8 分，合理的证明均得 8 分，伪证同样根据证明情况酌情给分.

**（3）**对 $\ket{\psi}=(0,0,1)^T$，

$$
\bra{\psi}\Pi_j\ket{\psi}=\left|\braket{\varphi_j}{\psi}\right|^2=\cos^2\theta=\frac{1}{\sqrt5}.
$$

于是

$$
\sum_{j=0}^{4}\bra{\psi}\Pi_j\ket{\psi}=5\cdot\frac{1}{\sqrt5}=\sqrt5\approx 2.236>2.
$$

违反上述非互文不等式.

**评分细则 (3)**：共 4 分，算对即得 4 分.

## 问题 4（20 分）

$N$ 能级量子系统在其自身 Hamilton 量的支配下演化，演化算子用酉矩阵 $U(t)$ 表示，并设为已知. 考虑观测量 $A$ 的跃迁概率. $A$ 的本征值和本征向量分别记作 $a_i$ 和 $\ket{\alpha_i}$，且没有简并.

- (1) 写出观测量 $A$ 的跃迁概率 $p_{i\to j}$，即从本征态 $\ket{\alpha_i}$ 跃迁至另一个本征态 $\ket{\alpha_j}$ 的概率. 或者更准确地说，设 $t=0$ 时系统处于 $A$ 的某个本征态 $\ket{\alpha_i}$，在 $t$ 时刻测量 $A$，得到结果 $a_j$ 的概率.
- (2) 把跃迁概率 $p_{i\to j}$ 作为矩阵 $P$ 的矩阵元，证明矩阵 $P$ 是双随机矩阵.

**【解答】** **（1）**系统初态为 $\ket{\alpha_i}$，演化后为 $U(t)\ket{\alpha_i}$. 在 $t$ 时刻测量 $A$ 得到 $a_j$ 的概率为

$$
p_{i\to j}=\left|\bra{\alpha_j}U(t)\ket{\alpha_i}\right|^2
=\bra{\alpha_i}U^\dagger(t)\ket{\alpha_j}\bra{\alpha_j}U(t)\ket{\alpha_i}.
$$

**评分细则 (1)**：共 5 分，写出来即得 5 分.

**（2）**显然 $p_{ij}\ge 0$. 对行求和：

$$
\sum_j p_{ij}=\sum_j\bra{\alpha_i}U^\dagger\ket{\alpha_j}\bra{\alpha_j}U\ket{\alpha_i}
=\bra{\alpha_i}U^\dagger U\ket{\alpha_i}=\braket{\alpha_i}{\alpha_i}=1,
$$

其中用了完备性关系 $\sum_j\ketbra{\alpha_j}{\alpha_j}=\mathbf{1}$. 对列求和：

$$
\sum_i p_{ij}=\sum_i\bra{\alpha_i}U^\dagger\ket{\alpha_j}\bra{\alpha_j}U\ket{\alpha_i}
=\bra{\alpha_j}UU^\dagger\ket{\alpha_j}=\braket{\alpha_j}{\alpha_j}=1.
$$

所以 $P$ 的每行、每列之和都为 1，且元素非负，故 $P$ 是双随机矩阵.

**评分细则 (2)**：共 15 分，写出双随机矩阵定义 5 分，验证行和列各 5 分.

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

**【解答】** **（1）**在基 $\{\ket{01},\ket{10}\}$ 下，$H$ 的表示矩阵为

$$
H\doteq\hbar\begin{pmatrix}\Delta & J\\ J & -\Delta\end{pmatrix}.
$$

另外两个基矢 $\ket{00},\ket{11}$ 被 $H$ 作用后为零，而初态 $\ket{01}$ 不含这两个分量，故只需考虑上面的 $2\times2$ 块.

令

$$
\Omega=\sqrt{\Delta^2+J^2}.
$$

本征值为

$$
E_\pm=\pm\hbar\Omega.
$$

对应的归一化本征向量为

$$
\ket{E_+}\doteq\frac{1}{\sqrt{2\Omega(\Omega+\Delta)} }\begin{pmatrix}\Omega+\Delta\\ J\end{pmatrix},\qquad
\ket{E_-}\doteq\frac{1}{\sqrt{2\Omega(\Omega-\Delta)} }\begin{pmatrix}\Delta-\Omega\\ J\end{pmatrix}.
$$

初态

$$
\ket{01}\doteq\begin{pmatrix}1\\0\end{pmatrix}
=\sqrt{\frac{\Omega+\Delta}{2\Omega} }\ket{E_+}-\sqrt{\frac{\Omega-\Delta}{2\Omega} }\ket{E_-}.
$$

因此

$$
\ket{\Psi(t)}=e^{-\mathrm{i}\Omega t}\sqrt{\frac{\Omega+\Delta}{2\Omega} }\ket{E_+}-e^{\mathrm{i}\Omega t}\sqrt{\frac{\Omega-\Delta}{2\Omega} }\ket{E_-}.
$$

把它写回 $\{\ket{01},\ket{10}\}$ 基，得到

$$
\alpha(t)=\cos\Omega t-\mathrm{i}\frac{\Delta}{\Omega}\sin\Omega t,\qquad
\beta(t)=-\mathrm{i}\frac{J}{\Omega}\sin\Omega t.
$$

于是

$$
\ket{\Psi(t)}=\alpha(t)\ket{01}+\beta(t)\ket{10}.
$$

**评分细则 (1)**：共 15 分，$H$ 表示矩阵（无论是直接使用 $4\times4$ 还是其他）4 分，求出 H 本征值本征态 4 分，写出正确的演化方程 3 分，求出 $\ket{\Psi(t)}$ 具体形式 4 分.（结果对的，不管过程直接 15 分；其他解法视具体过程给分）

**（2）**由上式，

$$
|\beta(t)|^2=\frac{J^2}{\Omega^2}\sin^2\Omega t.
$$

最大纠缠要求 $|\alpha|=|\beta|=\frac{1}{\sqrt2}$，即

$$
|\beta(t)|^2=\frac12.
$$

这等价于

$$
\sin^2\Omega t=\frac{\Omega^2}{2J^2}.
$$

有解的条件是

$$
\frac{\Omega^2}{2J^2}\le 1\iff\Omega^2\le 2J^2\iff\Delta^2+J^2\le 2J^2\iff\Delta^2\le J^2\iff|J|\ge\Delta.
$$

当 $|J|=\Delta$ 时，$\Omega=\sqrt2\Delta$，在 $t=\frac{\pi}{2\Omega}$ 时 $\sin^2(\Omega t)=1$，达到最大纠缠；当 $|J|>\Delta$ 时，在更早的时刻即可达到 $|\beta|=1/\sqrt2$. 此时态为

$$
\frac{1}{\sqrt2}\left(\ket{01}+e^{\mathrm{i}\varphi}\ket{10}\right)
$$

（相差一个整体相位），是最大纠缠态.

若 $|J|<\Delta$，则 $|\beta|^2$ 的最大值 $J^2/\Omega^2<1/2$，不能演化到最大纠缠态.

**评分细则 (2)**：共 5 分，讨论清楚即得 5 分.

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

**【解答】** 由联合概率

$$
p(n,m)=\frac{e^{-\beta E_n^A} }{Z_A}\left|\bra{m^B}U(t)\ket{n^A}\right|^2
$$

及 $W_{mn}=E_m^B-E_n^A$，

$$
\left\langle e^{-\beta W}\right\rangle=\sum_{n,m}p(n,m)e^{-\beta W_{mn} }
=\sum_{n,m}\frac{e^{-\beta E_n^A} }{Z_A}\left|\bra{m^B}U\ket{n^A}\right|^2e^{-\beta\left(E_m^B-E_n^A\right)}.
$$

把模方写成 $\bra{m^B}U\ket{n^A}\bra{n^A}U^\dagger\ket{m^B}$，并合并指数：

$$
\left\langle e^{-\beta W}\right\rangle=\sum_{n,m}\frac{e^{-\beta E_m^B} }{Z_A}\bra{m^B}U\ket{n^A}\bra{n^A}U^\dagger\ket{m^B}.
$$

利用 $\sum_n\ketbra{n^A}{n^A}=\mathbf{1}$，

$$
\left\langle e^{-\beta W}\right\rangle=\sum_m\frac{1}{Z_A}\bra{m^B}e^{-\beta H_B}\ket{m^B}
=\frac{1}{Z_A}\operatorname{Tr}\left(e^{-\beta H_B}\right)=\frac{Z_B}{Z_A}.
$$

而

$$
\Delta F=F_B-F_A=-k_BT\ln Z_B+k_BT\ln Z_A=-k_BT\ln\frac{Z_B}{Z_A},
$$

故

$$
\frac{Z_B}{Z_A}=e^{-\beta\Delta F}.
$$

于是

$$
\left\langle e^{-\beta W}\right\rangle=e^{-\beta\Delta F}.\qquad\square
$$

**评分细则**

正确的证明均得 20 分，伪证或者证明进行到一半的同样视具体过程给分.
