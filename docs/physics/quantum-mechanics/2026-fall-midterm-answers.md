---
title: "2026 年秋季学期量子力学（A）期中试卷（石名俊班）参考解答"
---

# 2026 年秋季学期量子力学（A）期中试卷（石名俊班）参考解答

<div class="exam-links">

阅读：[试题](/physics/quantum-mechanics/2026-fall-midterm) / **答案** / [试题+答案](/physics/quantum-mechanics/2026-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2026-fall-midterm-answers.pdf) · [⬇️ 下载 PDF（98 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2026-fall-midterm-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2026-fall-midterm/2026-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2026-fall-midterm.pdf)

</div>

共六题，任选五题，每题 20 分

## 问题 1（20 分）

**（1）**反证. 设 $C$ 无简并. 设 $\ket{\lambda}$ 是 $C$ 的任一本征向量，本征值为 $\lambda$. 由 $[A,C]=0$，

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

将 Bloch 表示写成矩阵：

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

**（1）**相邻两个向量的角度差为 $\frac{4\pi}{5}$，故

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

**（1）**系统初态为 $\ket{\alpha_i}$，演化后为 $U(t)\ket{\alpha_i}$. 在 $t$ 时刻测量 $A$ 得到 $a_j$ 的概率为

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

**（1）**在基 $\{\ket{01},\ket{10}\}$ 下，$H$ 的表示矩阵为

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

由联合概率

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
