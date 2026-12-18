---
title: "2024 年秋季学期量子力学（A）期中试卷（A 卷）（杨焕雄班）"
---

# 2024 年秋季学期量子力学（A）期中试卷（A 卷）（杨焕雄班）

<div class="exam-links">

阅读：**试题** / [答案](/physics/quantum-mechanics/2024-fall-midterm-a-yhx-answers) / [试题+答案](/physics/quantum-mechanics/2024-fall-midterm-a-yhx-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2024-fall-midterm-a-yhx.pdf) · [⬇️ 下载 PDF（57 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2024-fall-midterm-a-yhx.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2024-fall-midterm-a-yhx/2024-fall-midterm-a-yhx.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2024-fall-midterm-a-yhx.pdf)

</div>

1. (a) 如下给定的函数中哪些函数可以是位置表象中某量子力学体系的候选波函数(5分)？  其中有无彼此等价的波函数(5分)？

   $$
   \begin{aligned}
   \psi_1(x,t)&=\sin\left(\frac{\pi x}{a}\right)\exp\left(-i\frac{\hbar\pi^2t}{2\mu a^2}\right)\\
   \psi_2(x,t)&=\frac{1}{\sqrt{a} }\sin\left(\frac{\pi x}{a}\right)\exp\left(-i\frac{\hbar\pi^2t}{2\mu a^2}\right)\\
   \psi_3(x,t)&=\sqrt{\frac{2}{a} }\,\sin\left(\frac{\pi x}{a}-\frac{\hbar\pi^2t}{2\mu a^2}\right)
   \end{aligned}
   $$

   (b) 请写出量子力学基本对易关系(5分)并据此计算 $\big[\hat{x}^2,\hat{p}\big]$(5分).  (c) 请写出位置表象中等效动量算符 $\hat{P}$ 的显示表达式(5分).

2. 某量子力学体系具有两个力学量 $A$ 与 $B$，它们分别用厄米算符 $\hat{A}$ 和 $\hat{B}$ 描写. 假设 $\hat{A}$ 与 $\hat{B}$ 的本征值均非简并. $\hat{A}$ 的本征值谱是 $\{a_1,a_2\}$，相应的归一化本征矢量分别是 $\ket{\psi_1}$ 与 $\ket{\psi_2}$. $\hat{B}$ 的本征值谱是 $\{b_1,b_2\}$，相应的归一化本征矢量分别是 $\ket{\phi_1}$ 与 $\ket{\phi_2}$. 已知两组本征态矢量之间存在关系：

   $$
   \ket{\psi_1}=\frac{1}{\sqrt{5} }\Big[\,\ket{\phi_1}+2\,\ket{\phi_2}\Big],\qquad\qquad
   \ket{\psi_2}=\frac{1}{\sqrt{5} }\Big[2\,\ket{\phi_1}-\ket{\phi_2}\Big]
   $$

   (a) 倘若对体系的力学量 $A$ 做了一次测量且获得了测量值 $a_1$. 请问此次测量刚完成后体系处在什么态(5分)? (b) 倘若接下来准备测量力学量 $B$. 请问有哪些可能的测量值(5分)、各个测量值出现的概率分别是多少(5分)? (c) 等待力学量 $B$ 的测量完成后，假设重新测量力学量 $A$. 请问获得测量值为 $a_1$ 的概率是多少(10分)?

3. 某量子力学体系具有两个力学量 $F$ 与 $G$，它们分别用厄米算符 $\hat{F}$ 和 $\hat{G}$ 描写. 假设 $\hat{F}$ 与 $\hat{G}$ 的本征值均非简并. $\hat{F}$ 的本征值谱是 $\{1,\ 2\}$，相应的归一化本征矢量分别是 $\ket{\psi_1}$ 与 $\ket{\psi_2}$. $G$ 的本征值谱是 $\{1,\ -1\}$，相应的归一化本征矢量分别是 $\ket{\phi_1}$ 与 $\ket{\phi_2}$. 倘若两组本征态矢量之间存在关系：

   $$
   \ket{\psi_1}=\sqrt{\frac{1}{3} }\,\ket{\phi_1}+\sqrt{\frac{2}{3} }\,\ket{\phi_2},\qquad\qquad
   \ket{\psi_2}=\sqrt{\frac{2}{3} }\,\ket{\phi_1}-\sqrt{\frac{1}{3} }\,\ket{\phi_2}
   $$

   (a) 倘若选择 $G$ 表象，请写出两个力学量矩阵及其本征函数的显示形式(5分). (b) 倘若选择 $F$ 表象，请写出两个力学量矩阵及其本征函数的显示形式(5分). (c) 请构造出 $F$ 表象与 $G$ 表象之间的表象变换矩阵和逆矩阵(5分).

   (d) 倘若对体系的这两个力学量进行测量，它们是否可以同时有确定的测量值(5分)？ 为什么(5分)？

4. 考虑一个二能级体系，其哈密顿算符在某力学量表象中表达为

   $$
   H=\begin{pmatrix}\epsilon_0&\alpha\\ i\epsilon_0&-\epsilon_0\end{pmatrix}
   $$

   式中约定 $\epsilon_0$ 和 $\alpha$ 是一些复常数且 $\epsilon_0>0$. (a) 请问参数 $\alpha$ 如何取值(5分)? (b) 请确定体系的能量本征值谱(5分). (c) 假设体系在 $t=0$ 时刻处在量子态

   $$
   \ket{\psi(0)}=\frac{1}{\sqrt{5} }\begin{pmatrix}i\\2\end{pmatrix}
   $$

   并自然演化到 $t$ 时刻($t>0$)，请确定量子态 $\ket{\psi(t)}$(5分)以及体系分别坍塌到 $\ket{1}=\begin{pmatrix}1\\0\end{pmatrix}$ 与 $\ket{2}=\begin{pmatrix}0\\1\end{pmatrix}$ 的概率(10分).
