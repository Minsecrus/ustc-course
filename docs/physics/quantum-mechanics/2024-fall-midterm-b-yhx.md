---
title: "2024 年秋季学期量子力学（A）期中试卷（B 卷）（杨焕雄班）"
---

# 2024 年秋季学期量子力学（A）期中试卷（B 卷）（杨焕雄班）

<div class="exam-links">

阅读：**试题** / [答案](/physics/quantum-mechanics/2024-fall-midterm-b-yhx-answers) / [试题+答案](/physics/quantum-mechanics/2024-fall-midterm-b-yhx-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2024-fall-midterm-b-yhx.pdf) · [⬇️ 下载 PDF（61 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2024-fall-midterm-b-yhx.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2024-fall-midterm-b-yhx/2024-fall-midterm-b-yhx.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2024-fall-midterm-b-yhx.pdf)

</div>

1. (a) 已知某量子态为 $\ket{\Psi}=e^{i\pi/5}\,\ket{a}+e^{i\pi/4}\,\ket{b}$，请把 $\bra{\Psi}$ 用 $\bra{a}$ 和 $\bra{b}$ 的线性组合表达出来(5分)?  (b) 设 $\hat{Q}$ 为态矢量空间中线性算符，$\ket{a}$ 和 $\ket{b}$ 为两个任意的态矢量。请问 $\hat{Q}$ 具有什么性质才能保证两个复数 $\langle a|\hat{Q}\,\ket{b}$ 和 $\langle b|\hat{Q}|a\rangle^*$ 相等(5分)?  (c) 请写出量子力学基本对易关系(5分)，并据此计算对易子 $\big[\hat{x}^2\hat{p},\ \hat{x}\hat{p}^2\big]$ 并把计算结果用 $\hat{x}^2\hat{p}^2$ 和 $\hat{x}\hat{p}$ 的组合表出(5分).  (d) 请写出动量表象中等效位置坐标算符 $\hat{X}$ 的显示表达式(5分).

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

3. 某量子力学体系具有两个力学量 $F$ 与 $G$，它们分别用厄米算符 $\hat{F}$ 和 $\hat{G}$ 描写. 假设 $\hat{F}$ 与 $\hat{G}$ 的本征值均非简并. $\hat{F}$ 的本征值谱是 $\{1,\ 0\}$，相应的归一化本征矢量分别是 $\ket{\psi_1}$ 与 $\ket{\psi_2}$. $G$ 的本征值谱是 $\{1,\ -1\}$，相应的归一化本征矢量分别是 $\ket{\phi_1}$ 与 $\ket{\phi_2}$. 倘若两组本征态矢量之间存在关系：

   $$
   \ket{\psi_1}=\sqrt{\frac{1}{3} }\,\ket{\phi_1}+\sqrt{\frac{2}{3} }\,\ket{\phi_2},\qquad\qquad
   \ket{\psi_2}=\sqrt{\frac{2}{3} }\,\ket{\phi_1}-\sqrt{\frac{1}{3} }\,\ket{\phi_2}
   $$

   (a) 倘若选择 $G$ 表象，请写出两个力学量矩阵及其本征函数的显示形式(5分). (b) 倘若选择 $F$ 表象，请写出两个力学量矩阵及其本征函数的显示形式(5分). (c) 请构造出 $F$ 表象与 $G$ 表象之间的表象变换矩阵和逆矩阵(5分).

   (d) 倘若对体系的这两个力学量进行测量，它们是否可以同时有确定的测量值(5分)? 为什么(5分)?

4. 考虑一个二能级体系，其哈密顿算符在某力学量表象中表达为

   $$
   H=\begin{pmatrix}\epsilon_0&\alpha\\ \epsilon_0&-\epsilon_0\end{pmatrix}
   $$

   式中约定 $\epsilon_0$ 和 $\alpha$ 是两个复常数且 $\epsilon_0>0$. (a) 请问参数 $\alpha$ 如何取值(5分)? (b) 请确定体系的能量本征值谱(5分). (c) 假设体系在 $t=0$ 时刻处在力学量矩阵

   $$
   B=\beta\begin{pmatrix}3&1-i\sqrt{3}\\ 1+i\sqrt{3}&0\end{pmatrix},\qquad\qquad\beta>0
   $$

   属于本征值 $4\beta$ 的本征态并自然演化到 $t$ 时刻($t>0$)，请确定量子态 $\ket{\psi(t)}$(5分)以及体系分别坍塌到 $\ket{1}=\begin{pmatrix}1\\0\end{pmatrix}$ 与 $\ket{2}=\begin{pmatrix}0\\1\end{pmatrix}$ 的概率(10分).
