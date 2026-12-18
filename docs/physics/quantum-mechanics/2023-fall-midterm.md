---
title: "2023 年秋季学期量子力学（A）期中试卷（杨焕雄班）"
---

# 2023 年秋季学期量子力学（A）期中试卷（杨焕雄班）

<div class="exam-links">

阅读：**试题** / [答案](/physics/quantum-mechanics/2023-fall-midterm-answers) / [试题+答案](/physics/quantum-mechanics/2023-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2023-fall-midterm.pdf) · [⬇️ 下载 PDF（61 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2023-fall-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2023-fall-midterm/2023-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2023-fall-midterm.html)

</div>

1. 考虑一个二能级体系，其哈密顿算符在某力学量表象中表达为

   $$
   H=\begin{bmatrix} E_0 & \eta\\ \eta & E_0\end{bmatrix}
   $$

   式中约定 $E_0>0$. (a) 请问矩阵元 $\eta$ 可否取值纯虚数（5 分）？(b) 请确定体系的能量本征值谱（5 分）. (c) 假设体系在 $t=0$ 时刻处在量子态

   $$
   |\psi(0)\rangle=\frac{1}{\sqrt{2} }\begin{pmatrix}1\\ i\end{pmatrix}
   $$

   并自然演化到 $t$ 时刻（$t>0$），请确定量子态 $|\psi(t)\rangle$（5 分）以及体系分别坍塌到 $|1\rangle=\begin{pmatrix}1\\0\end{pmatrix}$ 与 $|2\rangle=\begin{pmatrix}0\\1\end{pmatrix}$ 的概率（10 分）.

2. 某量子力学体系具有两个力学量 $A$ 与 $B$，它们分别用厄米算符 $\hat{A}$ 和 $\hat{B}$ 描写. 假设 $\hat{A}$ 与 $\hat{B}$ 的本征值均非简并. $\hat{A}$ 的本征值谱是 $\{a_1,a_2\}$，相应的归一化本征矢量分别是 $|\psi_1\rangle$ 与 $|\psi_2\rangle$. $\hat{B}$ 的本征值谱是 $\{b_1,b_2\}$，相应的归一化本征矢量分别是 $|\phi_1\rangle$ 与 $|\phi_2\rangle$. 倘若两组本征态矢量之间存在关系：

   $$
   |\psi_1\rangle=\frac{1}{5}\Big[3\,|\phi_1\rangle+4\,|\phi_2\rangle\Big],\qquad
   |\psi_2\rangle=\frac{1}{5}\Big[4\,|\phi_1\rangle-3\,|\phi_2\rangle\Big]
   $$

   (a) 倘若对体系的力学量 $A$ 做了一次测量且获得了测量值 $a_1$. 请问此次测量刚完成后体系处在什么态（5 分）？(b) 倘若接下来准备测量力学量 $B$. 请问有哪些可能的测量值（5 分）、各个测量值出现的概率分别是多少（5 分）？(c) 等待力学量 $B$ 的测量完成后，假设重新测量力学量 $A$. 请问获得测量值为 $a_1$ 的概率是多少（10 分）？

3. 质量为 $m$ 的玻色型简谐振子在 $t=0$ 时刻所处的量子态是

   $$
   \Psi(x,0)=A\Big(1-2\sqrt{\frac{m\omega}{\hbar} }\,x\Big)^2\exp\Big[-\frac{m\omega}{2\hbar}x^2\Big]
   $$

   (a) 请确定归一化常数 $A$（5 分）并计算 $\Psi(x,0)$ 态下简谐振子的能量平均值（10 分）. (b) 倘若谐振子自然演化一段时间后其波函数变为

   $$
   \Psi(x,t)=B\Big(1+2\sqrt{\frac{m\omega}{\hbar} }\,x\Big)^2\exp\Big[-\frac{m\omega}{2\hbar}x^2\Big]
   $$

   式中 $B$ 是波函数新的归一化常数. 请计算时间参数 $t$ 的最小可能值（10 分）. Hint：已知位置表象中简谐振子的归一化基态能量本征函数是

   $$
   \Psi_0(x)=\Big(\frac{m\omega}{\pi\hbar}\Big)^{\frac14}\exp\Big[-\frac{m\omega}{2\hbar}x^2\Big]
   $$

   且占有数算符本征值的升降算符在位置表象中可表为：

   $$
   \hat{a}=\sqrt{\frac{m\omega}{2\hbar} }\,x+\sqrt{\frac{\hbar}{2m\omega} }\,\frac{\mathrm{d} }{\mathrm{d}x},\qquad
   \hat{a}^\dagger=\sqrt{\frac{m\omega}{2\hbar} }\,x-\sqrt{\frac{\hbar}{2m\omega} }\,\frac{\mathrm{d} }{\mathrm{d}x}
   $$

4. 质量为 $m$，能量为 $E$（$E>0$）的微观粒子进入到阶梯型势场

   $$
   V(x)=V_0\theta(x)=\begin{cases}0 & x<0;\\ V_0 & x>0\end{cases}
   $$

   假设粒子从左侧（即 $x<0$ 的区间）入射且 $E<V_0$. 请给出 $x$ 轴上个区间的定态波函数分布（10 分）并计算反射系数（10 分）与透射系数（5 分）.
