---
title: "2024 年秋季学期量子力学（A）期中试卷（B 卷）（杨焕雄班）及参考解答"
---

# 2024 年秋季学期量子力学（A）期中试卷（B 卷）（杨焕雄班）及参考解答

<div class="exam-links">

阅读：[试题](/physics/quantum-mechanics/2024-fall-midterm-b-yhx) / [答案](/physics/quantum-mechanics/2024-fall-midterm-b-yhx-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2024-fall-midterm-b-yhx-with-answers.pdf) · [⬇️ 下载 PDF（97 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2024-fall-midterm-b-yhx-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2024-fall-midterm-b-yhx/2024-fall-midterm-b-yhx.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2024-fall-midterm-b-yhx.pdf)

</div>

1. (a) 已知某量子态为 $\ket{\Psi}=e^{i\pi/5}\,\ket{a}+e^{i\pi/4}\,\ket{b}$，请把 $\bra{\Psi}$ 用 $\bra{a}$ 和 $\bra{b}$ 的线性组合表达出来(5分)?  (b) 设 $\hat{Q}$ 为态矢量空间中线性算符，$\ket{a}$ 和 $\ket{b}$ 为两个任意的态矢量。请问 $\hat{Q}$ 具有什么性质才能保证两个复数 $\langle a|\hat{Q}\,\ket{b}$ 和 $\langle b|\hat{Q}|a\rangle^*$ 相等(5分)?  (c) 请写出量子力学基本对易关系(5分)，并据此计算对易子 $\big[\hat{x}^2\hat{p},\ \hat{x}\hat{p}^2\big]$ 并把计算结果用 $\hat{x}^2\hat{p}^2$ 和 $\hat{x}\hat{p}$ 的组合表出(5分).  (d) 请写出动量表象中等效位置坐标算符 $\hat{X}$ 的显示表达式(5分).

   **【解答】**

   - $\bra{\Psi}=e^{-i\pi/5}\,\bra{a}+e^{-i\pi/4}\,\bra{b}$.
   - 注意到 $\langle b|\hat{Q}|a\rangle^*=\langle b|\hat{Q}|a\rangle^\dagger=\langle a|\hat{Q}^\dagger\,\ket{b}$，故只有当 $\hat{Q}$ 是厄米算符时($\hat{Q}^\dagger=\hat{Q}$)，题设的两个复数才相等。
   - 量子力学基本对易关系是

     $$
     \big[\hat{x},\ \hat{p}\big]=i\hbar
     $$

     题目提到的对易关系计算如下：

     $$
     \begin{aligned}
     \big[\hat{x}^2\hat{p},\ \hat{x}\hat{p}^2\big]&=\hat{x}^2\,\big[\hat{p},\ \hat{x}\hat{p}^2\big]+\big[\hat{x}^2,\ \hat{x}\hat{p}^2\big]\hat{p}\\
     &=\hat{x}^2\,\big[\hat{p},\ \hat{x}\big]\hat{p}^2+\hat{x}\,\big[\hat{x}^2,\ \hat{p}^2\big]\hat{p}\\
     &=-i\hbar\hat{x}^2\hat{p}^2+\hat{x}^2\,\big[\hat{x},\ \hat{p}^2\big]\hat{p}+\hat{x}\,\big[\hat{x},\ \hat{p}^2\big]\hat{x}\hat{p}\\
     &=i\hbar\hat{x}^2\hat{p}^2+2i\hbar\hat{x}\hat{p}\hat{x}\hat{p}\\
     &=i\hbar\hat{x}^2\hat{p}^2+2i\hbar\hat{x}\big(\hat{x}\hat{p}-i\hbar\big)\hat{p}=3i\hbar\hat{x}^2\hat{p}^2+2\hbar^2\hat{x}\hat{p}
     \end{aligned}
     $$

   - 动量表象中等效位置坐标算符的表达式是：

     $$
     \hat{X}=i\hbar\frac{\partial}{\partial p}
     $$

2. 设 $\ket{n}$ 是体系哈密顿算符 $\hat{H}$ 属于本征值

   $$
   E_n=n^2\epsilon_0,\qquad n=0,\ 1,\ 2,\ \cdots
   $$

   的本征矢量，满足正交归一条件 $\braket{m}{n}=\delta_{mn}$ 和完备性条件 $\sum_{n=0}^{\infty}\ket{n}\bra{n}=\hat{I}$. 现在假设体系处在量子态

   $$
   \ket{\Psi}=\frac{1}{\sqrt{2} }\sum_{n=0}^{\infty}\left(\frac{i}{3}\right)^{n/2}e^{in\pi}\,\ket{n}
   $$

   (a) 请把 $\ket{\Psi}$ 归一化(5分). (b) 倘若对体系的能量做一次测量，请问获得测量值分别为 $E=0$， $\epsilon_0$ 和 $E=2\epsilon_0$ 的概率是多少(15分)? (c) 请计算体系能量的系综平均值 $\langle E\rangle_\Psi$(5分).

   Hints:

   $$
   \sum_{n=0}^{\infty}1/3^n=3/2,\qquad\qquad\sum_{n=0}^{\infty}n^2/3^n=3/2
   $$

   **【解答】**

   - 设 $\ket{\psi}=N\,\ket{\Psi}$ 为归一化的态矢量，则：

     $$
     \begin{aligned}
     1&=\braket{\psi}{\psi}\\
     &=|N|^2\,\braket{\Psi}{\Psi}\\
     &=|N|^2\frac{1}{2}\sum_{m,n=0}^{\infty}(-i/3)^{m/2}(i/3)^{n/2}e^{i(n-m)\pi}\,\braket{m}{n}\\
     &=|N|^2\frac{1}{2}\sum_{m,n=0}^{\infty}(-i/3)^{m/2}(i/3)^{n/2}e^{i(n-m)\pi}\delta_{mn}\\
     &=|N|^2\frac{1}{2}\sum_{n=0}^{\infty}\frac{1}{3^n}\\
     &=\frac{3}{4}|N|^2\qquad\qquad\rightsquigarrow\quad N=\sqrt{\frac{4}{3} }
     \end{aligned}
     $$

     所以，

     $$
     \ket{\psi}=\sqrt{\frac{2}{3} }\sum_{n=0}^{\infty}\left(\frac{i}{3}\right)^{n/2}e^{in\pi}\,\ket{n}
     $$

   - 测量能量时获得测量值分别为 $E=0$ 和 $E=\epsilon_0$ 的概率幅分别是：

     $$
     \braket{0}{\psi}=\sqrt{\frac{2}{3} },\qquad\braket{1}{\psi}=\sqrt{\frac{2}{3} }\sqrt{\frac{i}{3} }\ e^{i\pi}=-\frac{\sqrt{2i} }{3}
     $$

     相应的概率是 $P_0=|\braket{0}{\psi}|^2=2/3$ 和 $P_1=|\braket{1}{\psi}|^2=2/9$. 因为 $E=2\epsilon_0$ 不在体系的能量本征值谱中，测量体系能量得到这个“测量值”的概率为零。
   - 体系能量的系综平均值为：

     $$
     \begin{aligned}
     \langle E\rangle_\Psi&=\langle\psi|\hat{H}\,\ket{\psi}\\
     &=\frac{2}{3}\sum_{m,n=0}^{\infty}(-i/3)^{m/2}(i/3)^{n/2}e^{i(n-m)\pi}\,\langle m|\hat{H}\,\ket{n}\\
     &=\frac{2}{3}\epsilon_0\sum_{m,n=0}^{\infty}(-i/3)^{m/2}(i/3)^{n/2}e^{i(n-m)\pi}n^2\delta_{mn}\\
     &=\frac{2}{3}\epsilon_0\sum_{n=0}^{\infty}\frac{n^2}{3^n}\\
     &=\epsilon_0
     \end{aligned}
     $$

3. 某量子力学体系具有两个力学量 $F$ 与 $G$，它们分别用厄米算符 $\hat{F}$ 和 $\hat{G}$ 描写. 假设 $\hat{F}$ 与 $\hat{G}$ 的本征值均非简并. $\hat{F}$ 的本征值谱是 $\{1,\ 0\}$，相应的归一化本征矢量分别是 $\ket{\psi_1}$ 与 $\ket{\psi_2}$. $G$ 的本征值谱是 $\{1,\ -1\}$，相应的归一化本征矢量分别是 $\ket{\phi_1}$ 与 $\ket{\phi_2}$. 倘若两组本征态矢量之间存在关系：

   $$
   \ket{\psi_1}=\sqrt{\frac{1}{3} }\,\ket{\phi_1}+\sqrt{\frac{2}{3} }\,\ket{\phi_2},\qquad\qquad
   \ket{\psi_2}=\sqrt{\frac{2}{3} }\,\ket{\phi_1}-\sqrt{\frac{1}{3} }\,\ket{\phi_2}
   $$

   (a) 倘若选择 $G$ 表象，请写出两个力学量矩阵及其本征函数的显示形式(5分). (b) 倘若选择 $F$ 表象，请写出两个力学量矩阵及其本征函数的显示形式(5分). (c) 请构造出 $F$ 表象与 $G$ 表象之间的表象变换矩阵和逆矩阵(5分).

   (d) 倘若对体系的这两个力学量进行测量，它们是否可以同时有确定的测量值(5分)? 为什么(5分)?

   **【解答】**

   - 选择 $G$ 表象，则 Hilbert 空间的正交归一基矢选择为 $\{\ket{\phi_i};\ i=1,2\}$. 力学量算符 $\hat{G}$ 由如下实对角矩阵表示：

     $$
     G^{(G)}=\begin{bmatrix}1&0\\0&-1\end{bmatrix}
     $$

     注意到 $\braket{\phi_i}{\phi_j}=\delta_{ij}$，我们看到 $G$ 属于本征值 $g_1=1$ 和 $g_2=-1$ 的本征函数分别为：

     $$
     \phi_1^{(G)}=\begin{bmatrix}\braket{\phi_1}{\phi_1}\\ \braket{\phi_2}{\phi_1}\end{bmatrix}=\begin{bmatrix}1\\0\end{bmatrix},\qquad
     \phi_2^{(G)}=\begin{bmatrix}\braket{\phi_1}{\phi_2}\\ \braket{\phi_2}{\phi_2}\end{bmatrix}=\begin{bmatrix}0\\1\end{bmatrix}
     $$

     按照题设的态叠加关系，

     $$
     \ket{\phi_1}=\sqrt{\frac{1}{3} }\,\ket{\psi_1}+\sqrt{\frac{2}{3} }\,\ket{\psi_2},\qquad\qquad
     \ket{\phi_2}=\sqrt{\frac{2}{3} }\,\ket{\psi_1}-\sqrt{\frac{1}{3} }\,\ket{\psi_2}
     $$

     我们有：

     $$
     \begin{aligned}
     \hat{F}\,\ket{\phi_1}&=\sqrt{\frac{1}{3} }\,\ket{\psi_1}\\
     &=\frac{1}{3}\ket{\phi_1}+\frac{\sqrt{2} }{3}\ket{\phi_2}\\
     \hat{F}\,\ket{\phi_2}&=\sqrt{\frac{2}{3} }\,\ket{\psi_1}\\
     &=\frac{\sqrt{2} }{3}\ket{\phi_1}+\frac{2}{3}\ket{\phi_2}
     \end{aligned}
     $$

     力学量算符 $\hat{F}$ 在 $G$ 表象基矢间的矩阵元 $F_{ij}=\langle\phi_i|\hat{F}\,\ket{\phi_j}$. 相应的矩阵是：

     $$
     F^{(G)}=\big(F_{ij}\big)=\begin{bmatrix}\frac{1}{3}&\frac{\sqrt{2} }{3}\\[2pt] \frac{\sqrt{2} }{3}&\frac{2}{3}\end{bmatrix}
     $$

     $F$ 属于本征值 $f_1=1$ 和 $f_2=0$ 的本征函数分别为：

     $$
     \psi_1^{(G)}=\begin{bmatrix}\braket{\phi_1}{\psi_1}\\ \braket{\phi_2}{\psi_1}\end{bmatrix}=\frac{1}{\sqrt{3} }\begin{bmatrix}1\\ \sqrt{2}\end{bmatrix},\qquad
     \psi_2^{(G)}=\begin{bmatrix}\braket{\phi_1}{\psi_2}\\ \braket{\phi_2}{\psi_2}\end{bmatrix}=\frac{1}{\sqrt{3} }\begin{bmatrix}\sqrt{2}\\ -1\end{bmatrix}
     $$

   - 选择 $F$ 表象，则 Hilbert 空间的正交归一基矢选择为 $\{\ket{\psi_i};\ i=1,2\}$. 力学量算符 $\hat{F}$ 由实对角矩阵

     $$
     F^{(F)}=\begin{bmatrix}1&0\\0&0\end{bmatrix}
     $$

     注意到 $\braket{\psi_i}{\psi_j}=\delta_{ij}$，我们看到 $F$ 属于本征值 $f_1=1$ 和 $f_2=2$（原文如此）的本征函数分别为：

     $$
     \psi_1^{(F)}=\begin{bmatrix}\braket{\psi_1}{\psi_1}\\ \braket{\psi_2}{\psi_1}\end{bmatrix}=\begin{bmatrix}1\\0\end{bmatrix},\qquad
     \psi_2^{(F)}=\begin{bmatrix}\braket{\psi_1}{\psi_2}\\ \braket{\psi_2}{\psi_2}\end{bmatrix}=\begin{bmatrix}0\\1\end{bmatrix}
     $$

     力学量算符 $\hat{G}$ 对于 $F$ 表象基矢的作用规则是：

     $$
     \begin{aligned}
     \hat{G}\,\ket{\psi_1}&=\sqrt{\frac{1}{3} }\,\ket{\phi_1}-\sqrt{\frac{2}{3} }\,\ket{\phi_2}\\
     &=-\frac{1}{3}\ket{\psi_1}+\frac{2\sqrt{2} }{3}\ket{\psi_2}\\
     \hat{G}\,\ket{\psi_2}&=\sqrt{\frac{2}{3} }\,\ket{\phi_1}+\sqrt{\frac{1}{3} }\,\ket{\phi_2}\\
     &=\frac{2\sqrt{2} }{3}\ket{\psi_1}+\frac{1}{3}\ket{\psi_2}
     \end{aligned}
     $$

     所以，$F$ 表象中的力学量矩阵 $G$ 的显示形式是：

     $$
     G^{(F)}=\begin{bmatrix}-\frac{1}{3}&\frac{2\sqrt{2} }{3}\\[2pt] \frac{2\sqrt{2} }{3}&\frac{1}{3}\end{bmatrix}
     $$

     $G$ 属于本征值 $g_1=1$ 和 $g_2=-1$ 的本征函数分别是：

     $$
     \phi_1^{(F)}=\begin{bmatrix}\braket{\psi_1}{\phi_1}\\ \braket{\psi_2}{\phi_1}\end{bmatrix}=\frac{1}{\sqrt{3} }\begin{bmatrix}1\\ \sqrt{2}\end{bmatrix},\qquad
     \phi_2^{(F)}=\begin{bmatrix}\braket{\psi_1}{\phi_2}\\ \braket{\psi_2}{\phi_2}\end{bmatrix}=\frac{1}{\sqrt{3} }\begin{bmatrix}\sqrt{2}\\ -1\end{bmatrix}
     $$

   - 表象变换矩阵和其逆矩阵分别为：

     $$
     \begin{aligned}
     S&=\begin{bmatrix}\braket{\phi_1}{\psi_1}&\braket{\phi_1}{\psi_2}\\ \braket{\phi_2}{\psi_1}&\braket{\phi_2}{\psi_2}\end{bmatrix}
     =\begin{bmatrix}\sqrt{\frac{1}{3} }&\sqrt{\frac{2}{3} }\\[2pt] \sqrt{\frac{2}{3} }&-\sqrt{\frac{1}{3} }\end{bmatrix}\\
     S^{-1}&=\begin{bmatrix}\braket{\psi_1}{\phi_1}&\braket{\psi_1}{\phi_2}\\ \braket{\psi_2}{\phi_1}&\braket{\psi_2}{\phi_2}\end{bmatrix}
     =\begin{bmatrix}\sqrt{\frac{1}{3} }&\sqrt{\frac{2}{3} }\\[2pt] \sqrt{\frac{2}{3} }&-\sqrt{\frac{1}{3} }\end{bmatrix}
     \end{aligned}
     $$

     显然，$S^{-1}=S^\dagger$. 注意到

     $$
     \braket{\psi_i}{\Psi}=\sum_j\braket{\psi_i}{\phi_j}\braket{\phi_j}{\Psi}\qquad\rightsquigarrow\quad\Psi^{(F)}=S^{-1}\Psi^{(G)}
     $$

     $S$ 是从 $F$ 表象到 $G$ 表象的表象变换矩阵，而 $S^{-1}$ 则是从 $G$ 表象到 $F$ 表象的表象变换矩阵。
   - 选择一个表象，例如 $G$ 表象。力学量算符 $\hat{F}$ 和 $\hat{G}$ 在其中的矩阵表示已经分别由(12)式和(7)式给出。简单的计算给出：

     $$
     \begin{aligned}
     FG&=\begin{bmatrix}\frac{1}{3}&\frac{\sqrt{2} }{3}\\[2pt] \frac{\sqrt{2} }{3}&\frac{2}{3}\end{bmatrix}\begin{bmatrix}1&0\\0&-1\end{bmatrix}
     =\begin{bmatrix}\frac{1}{3}&-\frac{\sqrt{2} }{3}\\[2pt] \frac{\sqrt{2} }{3}&-\frac{2}{3}\end{bmatrix}\\
     GF&=\begin{bmatrix}1&0\\0&-1\end{bmatrix}\begin{bmatrix}\frac{1}{3}&\frac{\sqrt{2} }{3}\\[2pt] \frac{\sqrt{2} }{3}&\frac{2}{3}\end{bmatrix}
     =\begin{bmatrix}\frac{1}{3}&\frac{\sqrt{2} }{3}\\[2pt] -\frac{\sqrt{2} }{3}&-\frac{2}{3}\end{bmatrix}
     \end{aligned}
     $$

     所以，

     $$
     [F,\ G]=\begin{bmatrix}0&-\frac{2\sqrt{2} }{3}\\[2pt] \frac{2\sqrt{2} }{3}&0\end{bmatrix}=-i\frac{2\sqrt{2} }{3}\sigma_2\neq0
     $$

     鉴于 $F$ 与 $G$ 不对易，对这两个力学量进行测量一般不会同时有确定的测量值，除非 $\langle\sigma_2\rangle_\Psi=0$.

4. 考虑一个二能级体系，其哈密顿算符在某力学量表象中表达为

   $$
   H=\begin{pmatrix}\epsilon_0&\alpha\\ \epsilon_0&-\epsilon_0\end{pmatrix}
   $$

   式中约定 $\epsilon_0$ 和 $\alpha$ 是两个复常数且 $\epsilon_0>0$. (a) 请问参数 $\alpha$ 如何取值(5分)? (b) 请确定体系的能量本征值谱(5分). (c) 假设体系在 $t=0$ 时刻处在力学量矩阵

   $$
   B=\beta\begin{pmatrix}3&1-i\sqrt{3}\\ 1+i\sqrt{3}&0\end{pmatrix},\qquad\qquad\beta>0
   $$

   属于本征值 $4\beta$ 的本征态并自然演化到 $t$ 时刻($t>0$)，请确定量子态 $\ket{\psi(t)}$(5分)以及体系分别坍塌到 $\ket{1}=\begin{pmatrix}1\\0\end{pmatrix}$ 与 $\ket{2}=\begin{pmatrix}0\\1\end{pmatrix}$ 的概率(10分).

   **【解答】**

   - 哈密顿算符 $H$ 必须由厄米矩阵表示。所以参数 $\alpha$ 取值只能是：

     $$
     \alpha=\epsilon_0
     $$

   - 设 $H$ 的本征值为 $E$，其取值决定于代数方程

     $$
     0=\begin{vmatrix}\epsilon_0-E&\epsilon_0\\ \epsilon_0&-\epsilon_0-E\end{vmatrix}=-\big(\epsilon_0^2-E^2\big)-\epsilon_0^2=E^2-2\epsilon_0^2
     $$

     所以，体系的能量本征值谱是：

     $$
     E_\pm=\pm\sqrt{2}\,\epsilon_0
     $$

     $H$ 属于本征值 $E_\pm$ 的本征矢量分别为：

     $$
     \begin{aligned}
     \ket{\psi_+}&=\frac{1}{2}\sqrt{2+\sqrt{2} }\begin{pmatrix}1\\ \sqrt{2}-1\end{pmatrix}=\frac{1}{2}\sqrt{2+\sqrt{2} }\,\Big[\ket{1}+(\sqrt{2}-1)\,\ket{2}\Big]\\
     \ket{\psi_-}&=\frac{1}{2}\sqrt{2+\sqrt{2} }\begin{pmatrix}\sqrt{2}-1\\ -1\end{pmatrix}=\frac{1}{2}\sqrt{2+\sqrt{2} }\,\Big[(\sqrt{2}-1)\,\ket{1}-\ket{2}\Big]
     \end{aligned}
     $$

     换言之，

     $$
     \begin{aligned}
     \ket{1}&=\frac{1}{2}\sqrt{2+\sqrt{2} }\,\Big[\ket{\psi_+}+(\sqrt{2}-1)\,\ket{\psi_-}\Big]\\
     \ket{2}&=\frac{1}{2}\sqrt{2+\sqrt{2} }\,\Big[(\sqrt{2}-1)\,\ket{\psi_+}-\ket{\psi_-}\Big]
     \end{aligned}
     $$

     为了继续讨论后续问题，现在求解力学量矩阵 $B$ 的本征值问题。设 $B$ 的本征值为 $b=\lambda\beta$，则无量纲本征值 $\lambda$ 决定于代数方程：

     $$
     0=\begin{vmatrix}3-\lambda&1-i\sqrt{3}\\ 1+i\sqrt{3}&-\lambda\end{vmatrix}
     =\lambda(\lambda-3)-(1+i\sqrt{3})(1-i\sqrt{3})=\lambda^2-3\lambda-4=(\lambda-4)(\lambda+1)
     $$

     所以 $\lambda_1=4$ 和 $\lambda_2=-1$. 题设的体系初态是力学量 $B$ 属于本征值 $b_1=4\beta$ 的本征矢量：

     $$
     \ket{\psi(0)}=\frac{1}{\sqrt{5} }\begin{pmatrix}1-i\sqrt{3}\\ 1\end{pmatrix}
     $$

     可以按照能量本征态 $\ket{\psi_\pm}$ 做如下展开：

     $$
     \begin{aligned}
     \ket{\psi(0)}&=\frac{1}{\sqrt{5} }\Big[(1-i\sqrt{3})\,\ket{1}+\ket{2}\Big]\\
     &=\frac{\sqrt{2+\sqrt{2} } }{2\sqrt{5} }\Big[(\sqrt{2}-i\sqrt{3})\,\ket{\psi_+}-(\sqrt{2}-1)(\sqrt{2}+i\sqrt{3})\,\ket{\psi_-}\Big]
     \end{aligned}
     $$

   - 哈密段算符 $H$ 不显含时间，故态矢量的时间演化算符是：

     $$
     \hat{U}(t)=\exp\left(-iHt/\hbar\right)
     $$

     体系自然演化到 $t$ 时刻，其态矢量是：

     $$
     \begin{aligned}
     \ket{\psi(t)}&=\hat{U}(t)\,\ket{\psi(0)}\\
     &=\frac{\sqrt{2+\sqrt{2} } }{2\sqrt{5} }\Big[(\sqrt{2}-i\sqrt{3})\hat{U}(t)\,\ket{\psi_+}-(\sqrt{2}-1)(\sqrt{2}+i\sqrt{3})\hat{U}(t)\,\ket{\psi_-}\Big]\\
     &=\frac{\sqrt{2+\sqrt{2} } }{2\sqrt{5} }\Big[(\sqrt{2}-i\sqrt{3})e^{-iE_+t/\hbar}\,\ket{\psi_+}\\
     &\qquad\qquad\qquad-(\sqrt{2}-1)(\sqrt{2}+i\sqrt{3})e^{-iE_-t/\hbar}\,\ket{\psi_-}\Big]\\
     &=\frac{2+\sqrt{2} }{4\sqrt{5} }\Big[(\sqrt{2}-i\sqrt{3})e^{-iE_+t/\hbar}-(\sqrt{2}-1)^2(\sqrt{2}+i\sqrt{3})e^{-iE_-t/\hbar}\Big]\,\ket{1}\\
     &\quad+\frac{2+\sqrt{2} }{4\sqrt{5} }\ (\sqrt{2}-1)\,\Big[(\sqrt{2}-i\sqrt{3})e^{-iE_+t/\hbar}+(\sqrt{2}+i\sqrt{3})e^{-iE_-t/\hbar}\Big]\,\ket{2}
     \end{aligned}
     $$

     $\ket{\psi(t)}$ 坍塌到 $\ket{1}$ 的概率为：

     $$
     \begin{aligned}
     P_1(t)&=\Big|\braket{1}{\psi(t)}\Big|^2\\
     &=\frac{3+2\sqrt{2} }{40}\Big|(\sqrt{2}-i\sqrt{3})e^{-iE_+t/\hbar}-(\sqrt{2}-1)^2(\sqrt{2}+i\sqrt{3})e^{-iE_-t/\hbar}\Big|^2\\
     &=\frac{1}{4}\Big[3-\cos\Big(2\sqrt{2}\,\epsilon_0t/\hbar\Big)\Big]
     \end{aligned}
     $$

     而 $\ket{\psi(t)}$ 坍塌到 $\ket{2}$ 的概率为：

     $$
     \begin{aligned}
     P_2(t)&=\Big|\braket{2}{\psi(t)}\Big|^2\\
     &=\frac{3+2\sqrt{2} }{40}\ (\sqrt{2}-1)^2\Big|(\sqrt{2}-i\sqrt{3})e^{-iE_+t/\hbar}+(\sqrt{2}+i\sqrt{3})e^{-iE_-t/\hbar}\Big|^2\\
     &=\frac{1}{4}\Big[1+\cos\Big(2\sqrt{2}\,\epsilon_0t/\hbar\Big)\Big]
     \end{aligned}
     $$
