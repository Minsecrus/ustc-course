---
title: "2023 年秋季学期几何学基础期末试卷（A 卷）及参考解答"
---

# 2023 年秋季学期几何学基础期末试卷（A 卷）及参考解答

<div class="exam-links">

阅读：[试题](/math/foundations-of-geometry/2023-fall-final) / [答案](/math/foundations-of-geometry/2023-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/foundations-of-geometry/pdf/2023-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（79 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/foundations-of-geometry/pdf/2023-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/foundations-of-geometry/latex/2023-fall-final/2023-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/foundations-of-geometry/raw/2023-fall-final.pdf)

</div>

{ 注：}若在答题中使用线性代数结果，需给出证明，否则不得分。

## 一、（15分）

利用仿射变换将方程 $x^2+y^2+z^2+xy+yz+zx+x+y+z+c=0$ 化成无交叉项形式（$c\in\mathbb{R}$ 为常数），并按 $c$ 分类判断曲面的类型。

**【解答】** 

$$
\text{原方程} \equiv (x+y)^2 + (y+z)^2 + (z+x)^2 + (x+y) + (y+z) + (z+x) + 2c = 0.
$$

作仿射变换 $x' = x+y,\; y' = y+z,\; z' = z+x$，得

$$
x'^2 + y'^2 + z'^2 + x' + y' + z' + 2c = 0. \tag*{\textcolor{red!70!black}{\small $10'$} }
$$

作仿射变换 $x_1 = x' + \frac{1}{2},\; y_1 = y' + \frac{1}{2},\; z_1 = z' + \frac{1}{2}$，得

$$
x_1^2 + y_1^2 + z_1^2 + 2c - \frac{3}{4} = 0.
$$

故曲面为

$$
\begin{cases}
    \text{椭球面}, & c < \dfrac{3}{8}, \\[6pt]
    \text{单点},   & c = \dfrac{3}{8}, \\[6pt]
    \text{空集},   & c > \dfrac{3}{8}.
  \end{cases}
  \tag*{\textcolor{red!70!black}{\small $5'$} }
$$

## 二、（15分）

设 $p_1=[1,0,0],\, p_2=[2,3,1],\, p_3=[1,0,2]$ 为射影平面 $\mathbb{R}\mathbb{P}^2$ 中三个点。求三条射影直线 $p_1p_2, p_2p_3, p_3p_1$ 的方程并求出所有保持这三条射影直线不动的射影变换。

**【解答】** 设 $[x,y,z]$ 为 $\mathbb{R}\mathbb{P}^2$ 的齐次坐标。

1. 三条射影直线的方程为：

   $$
   \begin{aligned}
   p_1p_2 &: y - 3z = 0, \\
       p_2p_3 &: 2x - y - z = 0, \\
       p_3p_1 &: y = 0. \tag*{\textcolor{red!70!black}{\small $9'$} }
   \end{aligned}
   $$

2. 变换 $T$ 保直线 $p_1p_2, p_2p_3, p_3p_1$ 不动 $\Leftrightarrow T(p_i) = p_i,\; i=1,2,3$。

   设 $T$ 由矩阵 $A \in GL_3(\mathbb{R})$ 表示，则

   $$
   A\begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix} = \lambda_1\begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix}, \quad
       A\begin{pmatrix} 2 \\ 3 \\ 1 \end{pmatrix} = \lambda_2\begin{pmatrix} 2 \\ 3 \\ 1 \end{pmatrix}, \quad
       A\begin{pmatrix} 1 \\ 0 \\ 2 \end{pmatrix} = \lambda_3\begin{pmatrix} 1 \\ 0 \\ 2 \end{pmatrix}, \quad
       \lambda_1, \lambda_2, \lambda_3 \neq 0.
   $$

   令

   $$
   P = \begin{pmatrix} 1 & 2 & 1 \\ 0 & 3 & 0 \\ 0 & 1 & 2 \end{pmatrix},
       \quad \text{则}\, AP = PD, \quad
       \text{其中}\, D = \begin{pmatrix} \lambda_1 & & \\ & \lambda_2 & \\ & & \lambda_3 \end{pmatrix}.
   $$

   则 $[A]$ 保直线 $\Leftrightarrow A = PDP^{-1}$。$6'$

## 三、（15分，原印20分）

设 $f \in \mathbb{R}[x,y]$ 为二次多项式且 $f(x,y)=0$ 有 $2$ 个以上的解（“$2$ 个以上的”为卷面手写补充）。设 $F(x,y,z)$ 为 $f(x,y)$ 的齐次化。求证：$f(x,y)=0$ 是一个圆当且仅当 $F(x,y,z)=0$ 包含点 $[1, \pm\mathrm{i}, 0]$。

**【解答】** $(\Rightarrow)$ 设 $f=0$ 是圆，则 $f(x,y) = (x-a)^2 + (y-b)^2 - r^2$。齐次化得

$$
F(x,y,z) = (x-az)^2 + (y-bz)^2 - r^2 z^2.
$$

令 $z=0$，则 $x^2+y^2=0$，由此知 $[1,\pm\mathrm{i},0]$ 是 $F(x,y,z)=0$ 的解。$5'$

$(\Leftarrow)$ 因 $F(x,y,z)$ 为齐次 $2$ 次多项式，由 $[1,\pm\mathrm{i},0]$ 为 $F(x,y,z)=0$ 的解，得 $F(x,y,0) = ax^2 + bxy + cy^2$ 在 $(1,\pm\mathrm{i})$ 处取值为 $0$，

$$
\begin{aligned}
&\Rightarrow b = 0,\; a = c \\
  &\Rightarrow F(x,y,z) = ax^2 + ay^2 + zG(x,y,z),\quad G(x,y,z) \text{ 为一次齐次多项式,} \\
  &\Rightarrow f(x,y) = ax^2 + ay^2 + g(x,y),\quad g(x,y) \text{ 为一次多项式,} \\
  &\Rightarrow f(x,y) = 0 \Leftrightarrow (x-\alpha)^2 + (y-\beta)^2 = \gamma.
\end{aligned}
$$

又 $\#\{f(x,y)=0\} > 1 \Rightarrow \gamma > 0 \Rightarrow f(x,y)=0$ 为圆。$\square$\;red!70!black{ $10'$}

## 四、（20分，原印15分）

求证：对一个 $\mathbb{R}\mathbb{P}^1$ 上的非平凡射影变换 $\varphi \neq \mathrm{Id}$，下列三个陈述等价：

1. $\varphi^2 = \mathrm{Id}$；
2. 存在两个相异的点 $p,q \in \mathbb{R}\mathbb{P}^1$ 满足 $\varphi(p)=q$ 且 $\varphi(q)=p$；
3. 设 $\varphi$ 由矩阵 $A = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$ 表示，则 $a+d=0$。

**【解答】** $(1 \Rightarrow 2)$ $\varphi \neq \mathrm{Id} \Rightarrow \exists\, p \in \mathbb{R}\mathbb{P}^1 \text{ s.t. } \varphi(p) \neq p$。取 $q = \varphi(p)$，则 $\varphi(q) = \varphi^2(p) = p$。$5'$

$(2 \Rightarrow 1)$ 由结构定理，存在射影变换 $\psi \colon \mathbb{R}\mathbb{P}^1 \to \mathbb{R}\mathbb{P}^1 \text{ s.t. } \psi(p) = [1,0],\; \psi(q) = [0,1]$。

令变换 $\Phi = \psi \circ \varphi \circ \psi^{-1}$，则 $\Phi([1,0]) = [0,1]$，$\Phi([0,1]) = [1,0]$。$2'$ or 讨论

设 $\Phi$ 由 $\begin{pmatrix} a & b \\ c & d \end{pmatrix}$ 表示，则

$$
\begin{pmatrix} a & b \\ c & d \end{pmatrix} \begin{pmatrix} 1 \\ 0 \end{pmatrix} = \lambda \begin{pmatrix} 0 \\ 1 \end{pmatrix}, \quad
  \begin{pmatrix} a & b \\ c & d \end{pmatrix} \begin{pmatrix} 0 \\ 1 \end{pmatrix} = \mu \begin{pmatrix} 1 \\ 0 \end{pmatrix}, \quad \lambda,\mu \neq 0,
$$

$$
\Rightarrow \begin{pmatrix} a & b \\ c & d \end{pmatrix} = \begin{pmatrix} 0 & \mu \\ \lambda & 0 \end{pmatrix},\; \lambda,\mu \neq 0
  \Rightarrow \begin{pmatrix} a & b \\ c & d \end{pmatrix}^2 = \begin{pmatrix} 0 & \mu \\ \lambda & 0 \end{pmatrix}^2 = \begin{pmatrix} \lambda\mu & 0 \\ 0 & \lambda\mu \end{pmatrix}.
$$

$\Rightarrow \Phi^2 = \mathrm{Id} \Rightarrow \varphi^2 = \mathrm{Id}$。$10'$

$(1 \Leftrightarrow 3)$

$$
\begin{pmatrix} a & b \\ c & d \end{pmatrix}^2
  = \begin{pmatrix} a^2+bc & b(a+d) \\ c(a+d) & d^2+bc \end{pmatrix}
  = \begin{pmatrix} \lambda & 0 \\ 0 & \lambda \end{pmatrix} \quad (\lambda \neq 0) \quad (\equiv \varphi^2 = \mathrm{Id})
$$

$\Leftrightarrow a+d = 0$（细节？）。$\square$\;red!70!black{ $5'$}

## 五、（20分，原印15分）

求证：$\mathbb{R}\mathbb{P}^2$ 上任意射影变换均存在不动点。

**【解答】** 设射影变换 $\varphi \colon \mathbb{R}\mathbb{P}^2 \to \mathbb{R}\mathbb{P}^2$ 由矩阵 $A \in GL_3(\mathbb{R})$ 诱导。

$\varphi(p) = p$ 有解 $p \in \mathbb{R}\mathbb{P}^2$ 等价于方程 $Ax = \lambda x$ 对某 $\lambda \in \mathbb{R}\setminus\{0\}$ 有非零解 $x \neq 0$（$x \in \mathbb{R}^3$）

$$
\begin{aligned}
&\Leftrightarrow \exists\, \lambda \neq 0 \text{ s.t. 方程}\, (A - \lambda I_3)x = 0 \text{ 有非零解}\quad \left(I_3 = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix}\right) \\
  &\Leftrightarrow \exists\, \lambda \neq 0 \text{ s.t. 矩阵}\, A - \lambda I_3 \text{ 的三个行向量共面（$x$ 可取该平面法向量）} \\
  &\Leftrightarrow \exists\, \lambda \neq 0 \text{ s.t. } \det(A - \lambda I_3) = 0. \tag*{\textcolor{red!70!black}{\small $10'$} }
\end{aligned}
$$

由行列式展开知以 $\lambda$ 为参数的函数 $f(\lambda) = \det(A - \lambda I_3)$ 为一三次多项式，且首项系数为 $-1$。故

$$
\lim_{\lambda\to+\infty} f(\lambda) = -\infty, \qquad \lim_{\lambda\to-\infty} f(\lambda) = +\infty. \tag*{\textcolor{red!70!black}{\small $4'$} }
$$

由介值定理知 $\exists\, \lambda_0 \in \mathbb{R} \text{ s.t. } f(\lambda_0) = 0$。

又 $A \in GL_3(\mathbb{R}) \Rightarrow f(0) = \det(A) \neq 0$，故 $\lambda_0 \neq 0$。$\square$\;red!70!black{（余 $6'$，原件分项数字涂改）}

## 六、（10+5分）

$x_1, x_2 \in \mathbb{R}^2$ 为两个不共线的非零向量。令 $\Gamma = \{nx_1 + mx_2 \mid m,n \in \mathbb{Z}\}$ 为 $\mathbb{R}^2$ 的子集。

1. 令 $GL_2(\mathbb{R})$ 为 $\mathbb{R}^2$ 上所有可逆线性变换构成的群。求证：$\{g \in GL_2(\mathbb{R}) \mid g(\Gamma) = \Gamma\}$ 是 $GL_2(\mathbb{R})$ 的一个无限子群。
2. 现在将 $\mathbb{R}^2 = \mathbb{C}$ 视为复平面，令 $GL_1(\mathbb{C})$ 为 $\mathbb{C}$ 上可逆复线性变换构成的群。求证：$\{g \in GL_1(\mathbb{C}) \mid g(\Gamma) = \Gamma\}$ 是 $GL_1(\mathbb{C})$ 的一个有限子群。（提示：$\mathbb{C}$ 上的复线性变换均为 $z \mapsto az$ 型，其中 $a \in \mathbb{C}$ 是固定常数，$z \in \mathbb{C}$ 是变元）

**【解答】** 验证子群：略。$4+4$

1. 设

   $$
   x_1 = \begin{pmatrix} x_{11} \\ x_{21} \end{pmatrix}, \quad
       x_2 = \begin{pmatrix} x_{12} \\ x_{22} \end{pmatrix}, \quad
       \text{令}\, \Phi = \begin{pmatrix} x_{11} & x_{12} \\ x_{21} & x_{22} \end{pmatrix}.
   $$

   则

   $$
   \begin{aligned}
   A(\Gamma) \subseteq \Gamma &\Rightarrow \exists\, Z \in \mathbb{Z}^{2\times 2} \text{ s.t. } A\Phi = \Phi Z, \\
       A^{-1}(\Gamma) \subseteq \Gamma &\Rightarrow \exists\, Z' \in \mathbb{Z}^{2\times 2} \text{ s.t. } A^{-1}\Phi = \Phi Z'.
   \end{aligned}
   $$

   于是

   $$
   A(\Gamma) = \Gamma \Rightarrow ZZ' = (\Phi^{-1}A\Phi)(\Phi^{-1}A^{-1}\Phi) = I_2 \;\text{\&}\; Z'Z = I_2 \Rightarrow Z \in GL_2(\mathbb{Z}).
       \tag*{\textcolor{red!70!black}{\small $3$} }
   $$

   反之，对 $Z \in GL_2(\mathbb{Z})$，$A = \Phi Z \Phi^{-1}$ 满足 $A(\Gamma) = \Gamma$。因此

   $$
   \{g \in GL_2(\mathbb{R}) \mid g(\Gamma) = \Gamma\} = \Phi GL_2(\mathbb{Z}) \Phi^{-1}.
   $$

   由于 $GL_2(\mathbb{Z})$ 为无限群（例如 $\begin{pmatrix} n & n+1 \\ n-1 & n \end{pmatrix} \in GL_2(\mathbb{Z})$），1) 得证。

2. 设 $\alpha \in \mathbb{C}^* \text{ s.t. } \alpha\Gamma = \Gamma$，取 $\Gamma_0$ 是 $\Gamma$ 中长度最小的非 $0$ 向量构成之集，则 $\alpha\Gamma_0 \subseteq \Gamma_0$。由此知 $|\alpha| = 1$（red!70!black{ $2$}），即 $\alpha = \mathrm{e}^{\mathrm{i}\theta}$ 表示旋转变换。又 $\Gamma_0$ 是有限集，故满足 $\mathrm{e}^{\mathrm{i}\theta}\Gamma_0 \subseteq \Gamma_0$ 的 $\theta$ 只有有限个。故 $\{g \in GL_1(\mathbb{C}) \mid g(\Gamma) = \Gamma\}$ 为有限群。$\square$\;red!70!black{ $2$}
