---
title: "2024 年秋季学期量子力学（A）期中试卷（A 卷）（杨焕雄班）参考解答"
---

# 2024 年秋季学期量子力学（A）期中试卷（A 卷）（杨焕雄班）参考解答

<div class="exam-links">

阅读：[试题](/physics/quantum-mechanics/2024-fall-midterm-a-yhx) / **答案** / [试题+答案](/physics/quantum-mechanics/2024-fall-midterm-a-yhx-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2024-fall-midterm-a-yhx-answers.pdf) · [⬇️ 下载 PDF（79 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2024-fall-midterm-a-yhx-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2024-fall-midterm-a-yhx/2024-fall-midterm-a-yhx.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2024-fall-midterm-a-yhx.pdf)

</div>

1.

   - $\psi_1(x,t)$ 和 $\psi_2(x,t)$ 是量子力学体系合格的候选波函数，它们彼此等价。
   - 量子力学基本对易关系是 $\big[\hat{x},\hat{p}\big]=i\hbar$. 由此可推论：

     $$
     \big[\hat{x}^2,\ \hat{p}\big]=\hat{x}\,\big[\hat{x},\ \hat{p}\big]+\big[\hat{x},\ \hat{p}\big]\hat{x}=2i\hbar\,\hat{x}
     $$

   - 位置表象中等效动量算符的表达式是 $\hat{P}=-i\hbar\,\partial/\partial x$.

2.

   - 此次测量完成后，体系处在由态矢量 $\ket{\psi_1}$ 描写的量子态。
   - 接下来测量力学量 $B$，可能的测量值是 $b_1$ 和 $b_2$. 测量值 $b_1$ 出现的概率是 $P_1=\frac{1}{5}=0.2$, $b_2$ 出现的概率是 $P_2=\frac{4}{5}=0.8$.
   - 由于

     $$
     \ket{\phi_1}=\frac{1}{\sqrt{5} }\Big[\,\ket{\psi_1}+2\,\ket{\psi_2}\Big],\qquad\qquad
     \ket{\phi_2}=\frac{1}{\sqrt{5} }\Big[2\,\ket{\psi_1}-\ket{\psi_2}\Big]
     $$

     倘若第二步测量力学量 $B$ 时获得的测量值为 $b_1$，则接下来重新测量力学量 $A$ 获得测量值 $a_1$ 的概率是：

     $$
     P'_1=\Big|\frac{1}{\sqrt{5} }\Big|^2=\frac{1}{5}=0.2
     $$

     倘若第二步测量力学量 $B$ 时获得的测量值为 $b_2$，则接下来重新测量力学量 $A$ 获得测量值 $a_1$ 的概率是：

     $$
     P'_2=\Big|\frac{2}{\sqrt{5} }\Big|^2=\frac{4}{5}=0.8
     $$

3.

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
     \hat{F}\,\ket{\phi_1}&=\sqrt{\frac{1}{3} }\,\ket{\psi_1}+2\sqrt{\frac{2}{3} }\,\ket{\psi_2}\\
     &=\frac{5}{3}\ket{\phi_1}-\frac{\sqrt{2} }{3}\ket{\phi_2}\\
     \hat{F}\,\ket{\phi_2}&=\sqrt{\frac{2}{3} }\,\ket{\psi_1}-2\sqrt{\frac{1}{3} }\,\ket{\psi_2}\\
     &=-\frac{\sqrt{2} }{3}\ket{\phi_1}+\frac{4}{3}\ket{\phi_2}
     \end{aligned}
     $$

     力学量算符 $\hat{F}$ 在 $G$ 表象基矢间的矩阵元 $F_{ij}=\langle\phi_i|\hat{F}\,\ket{\phi_j}$. 相应的矩阵是：

     $$
     F^{(G)}=\big(F_{ij}\big)=\begin{bmatrix}\frac{5}{3}&-\frac{\sqrt{2} }{3}\\[2pt] -\frac{\sqrt{2} }{3}&\frac{4}{3}\end{bmatrix}
     $$

     $F$ 属于本征值 $f_1=1$ 和 $f_2=2$ 的本征函数分别为：

     $$
     \psi_1^{(G)}=\begin{bmatrix}\braket{\phi_1}{\psi_1}\\ \braket{\phi_2}{\psi_1}\end{bmatrix}=\frac{1}{\sqrt{3} }\begin{bmatrix}1\\ \sqrt{2}\end{bmatrix},\qquad
     \psi_2^{(G)}=\begin{bmatrix}\braket{\phi_1}{\psi_2}\\ \braket{\phi_2}{\psi_2}\end{bmatrix}=\frac{1}{\sqrt{3} }\begin{bmatrix}\sqrt{2}\\ -1\end{bmatrix}
     $$

   - 选择 $F$ 表象，则 Hilbert 空间的正交归一基矢选择为 $\{\ket{\psi_i};\ i=1,2\}$. 力学量算符 $\hat{F}$ 由实对角矩阵

     $$
     F^{(F)}=\begin{bmatrix}1&0\\0&2\end{bmatrix}
     $$

     注意到 $\braket{\psi_i}{\psi_j}=\delta_{ij}$，我们看到 $F$ 属于本征值 $f_1=1$ 和 $f_2=2$ 的本征函数分别为：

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
     FG&=\begin{bmatrix}\frac{5}{3}&-\frac{\sqrt{2} }{3}\\[2pt] -\frac{\sqrt{2} }{3}&\frac{4}{3}\end{bmatrix}\begin{bmatrix}1&0\\0&-1\end{bmatrix}
     =\begin{bmatrix}\frac{5}{3}&\frac{\sqrt{2} }{3}\\[2pt] -\frac{\sqrt{2} }{3}&-\frac{4}{3}\end{bmatrix}\\
     GF&=\begin{bmatrix}1&0\\0&-1\end{bmatrix}\begin{bmatrix}\frac{5}{3}&-\frac{\sqrt{2} }{3}\\[2pt] -\frac{\sqrt{2} }{3}&\frac{4}{3}\end{bmatrix}
     =\begin{bmatrix}\frac{5}{3}&-\frac{\sqrt{2} }{3}\\[2pt] \frac{\sqrt{2} }{3}&-\frac{4}{3}\end{bmatrix}
     \end{aligned}
     $$

     所以，

     $$
     [F,\ G]=\begin{bmatrix}0&\frac{2\sqrt{2} }{3}\\[2pt] -\frac{2\sqrt{2} }{3}&0\end{bmatrix}=i\frac{2\sqrt{2} }{3}\sigma_2\neq0
     $$

     鉴于 $F$ 与 $G$ 不对易，对这两个力学量进行测量一般不会同时有确定的测量值，除非 $\langle\sigma_2\rangle_\Psi=0$.

4.

   - 哈密顿算符 $H$ 必须由厄米矩阵表示。所以参数 $\alpha$ 取值只能是：

     $$
     \alpha=-i\epsilon_0
     $$

   - 设 $H$ 的本征值为 $E$，其取值决定于代数方程

     $$
     0=\begin{vmatrix}\epsilon_0-E&-i\epsilon_0\\ i\epsilon_0&-\epsilon_0-E\end{vmatrix}=-\big(\epsilon_0^2-E^2\big)-\epsilon_0^2=E^2-2\epsilon_0^2
     $$

     所以，体系的能量本征值谱是：

     $$
     E_\pm=\pm\sqrt{2}\,\epsilon_0
     $$

     $H$ 属于本征值 $E_\pm$ 的本征矢量分别为：

     $$
     \begin{aligned}
     \ket{\psi_+}&=\frac{1}{2}\sqrt{2+\sqrt{2} }\begin{pmatrix}i\\ 1-\sqrt{2}\end{pmatrix}=\frac{1}{2}\sqrt{2+\sqrt{2} }\,\Big[i\,\ket{1}-(\sqrt{2}-1)\,\ket{2}\Big]\\
     \ket{\psi_-}&=\frac{1}{2}\sqrt{2+\sqrt{2} }\begin{pmatrix}\sqrt{2}-1\\ -i\end{pmatrix}=\frac{1}{2}\sqrt{2+\sqrt{2} }\,\Big[(\sqrt{2}-1)\,\ket{1}-i\,\ket{2}\Big]
     \end{aligned}
     $$

     换言之，

     $$
     \begin{aligned}
     \ket{1}&=\frac{1}{2}\sqrt{2+\sqrt{2} }\,\Big[-i\,\ket{\psi_+}+(\sqrt{2}-1)\,\ket{\psi_-}\Big]\\
     \ket{2}&=\frac{1}{2}\sqrt{2+\sqrt{2} }\,\Big[-(\sqrt{2}-1)\,\ket{\psi_+}+i\,\ket{\psi_-}\Big]
     \end{aligned}
     $$

     题设的体系初态可以按照能量本征态做如下展开：

     $$
     \begin{aligned}
     \ket{\psi(0)}&=\frac{1}{\sqrt{5} }\Big[i\,\ket{1}+2\,\ket{2}\Big]\\
     &=\frac{\sqrt{2+\sqrt{2} } }{2\sqrt{5} }\Big[(3-2\sqrt{2})\,\ket{\psi_+}+i(\sqrt{2}+1)\,\ket{\psi_-}\Big]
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
     &=\frac{\sqrt{2+\sqrt{2} } }{2\sqrt{5} }\Big[(3-2\sqrt{2})\hat{U}(t)\,\ket{\psi_+}+i(\sqrt{2}+1)\hat{U}(t)\,\ket{\psi_-}\Big]\\
     &=\frac{\sqrt{2+\sqrt{2} } }{2\sqrt{5} }\Big[(3-2\sqrt{2})e^{-iE_+t/\hbar}\,\ket{\psi_+}+i(\sqrt{2}+1)e^{-iE_-t/\hbar}\,\ket{\psi_-}\Big]\\
     &=i\,\frac{2+\sqrt{2} }{4\sqrt{5} }\Big[(3-2\sqrt{2})e^{-iE_+t/\hbar}+e^{-iE_-t/\hbar}\Big]\,\ket{1}\\
     &\quad+\frac{2+\sqrt{2} }{4\sqrt{5} }\Big[(7-5\sqrt{2})e^{-iE_+t/\hbar}+(\sqrt{2}+1)e^{-iE_-t/\hbar}\Big]\,\ket{2}
     \end{aligned}
     $$

     $\ket{\psi(t)}$ 坍塌到 $\ket{1}$ 的概率为：

     $$
     \begin{aligned}
     P_1(t)&=\Big|\braket{1}{\psi(t)}\Big|^2\\
     &=\frac{3+2\sqrt{2} }{40}\Big|(3-2\sqrt{2})e^{-iE_+t/\hbar}+e^{-iE_-t/\hbar}\Big|^2\\
     &=\frac{1}{20}\Big[3+\cos\Big(2\sqrt{2}\,\epsilon_0t/\hbar\Big)\Big]
     \end{aligned}
     $$

     而 $\ket{\psi(t)}$ 坍塌到 $\ket{2}$ 的概率为：

     $$
     \begin{aligned}
     P_2(t)&=\Big|\braket{2}{\psi(t)}\Big|^2\\
     &=\frac{3+2\sqrt{2} }{40}\Big|(7-5\sqrt{2})e^{-iE_+t/\hbar}+(\sqrt{2}+1)e^{-iE_-t/\hbar}\Big|^2\\
     &=\frac{1}{20}\Big[17-\cos\Big(2\sqrt{2}\,\epsilon_0t/\hbar\Big)\Big]
     \end{aligned}
     $$
