---
title: "2025 年春季学期量子物理期末试卷"
---

# 2025 年春季学期量子物理期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/physics/quantum-physics/2025-spring-final-answers) / [试题+答案](/physics/quantum-physics/2025-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-physics/pdf/2025-spring-final.pdf) · [⬇️ 下载 PDF（72 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-physics/pdf/2025-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-physics/latex/2025-spring-final/2025-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-physics/raw/2025-spring-final.pdf)

</div>

## 简答题

1. 在求解氢原子薛定谔方程的过程中出现了 3 个量子数，给出这些量子数的物理解释，各量子数如何取值？

2. 简述斯特恩-盖拉赫实验及物理意义。

3. 设氢原子的核外电子组态为 2p 3p，在 LS 耦合下可能形成的原子态有哪些？

4. 对于双自旋体系，分别给出其非耦合表象和耦合表象的本征态（完备基）。

5. 写出耦合表象两电子自旋波函数的单重态和三重态，以及 $S_1^2,S_2^2,S^2,S_z$ 的相应取值。

6. 写出用 CNOT 门将一个直积态转换成纠缠态的过程。

7. 如何区分纯态和混合态？单比特量子态的纯态和混合态在 Bloch 球上如何区分？

8. 什么是泡利不相容原理以及量子不可克隆定理？

9. 写出 Bell 基，画出双量子比特门 -- Bell 基制备的线路。

10. 量子比特可以由二能级量子系统来实现，请列举两类典型的二能级量子系统，并分别说明如何实现对这两类量子比特的操控。

## 计算题

1. 假设氢原子处于 $n=3,\ l=1$ 的状态，则原子的轨道角动量在空间有哪些可能的取向？各个可能取向的角动量与 $z$ 轴之间的夹角？

2. 粒子处于态 $\psi=\dfrac{1}{\sqrt{2} }Y_{10}+cY_{20}$，其中 $Y_{lm}$ 为球谐函数，求：(1) 归一化系数 $c$；(2) $L_z$ 的可能值；(3) 测得到 $L^2=6\hbar^2$ 的概率。

3. 证明：若两个厄米算子 $A,B$ 的乘积 $AB$ 也是厄米算子，则 $A,B$ 应该满足什么条件？

4. 已知 $\ket{\Psi}_A=\dfrac{1}{\sqrt{2} }\left(\ket{0}_A+i\ket{1}_A\right)$，$\ket{\Psi}_B=\dfrac{1}{\sqrt{2} }\left(\ket{0}_B-\ket{1}_B\right)$，求它们的直积态。

5. 计算纯态 $\ket{\Psi}=\dfrac{1}{\sqrt{2} }\left(\ket{H}+\ket{V}\right)$ 和混合态 $\left\{\dfrac{1}{2}:\ket{H};\dfrac{1}{2}:\ket{V}\right\}$ 的各自密度算子的形式。

6. 对于自旋 1/2 的系统，定义升降算子 $S_\pm=S_x\pm iS_y$。(1) 写出 $S_\pm$ 在 $S_z$ 表象中的矩阵；(2) 计算 $S_-\ket{\uparrow}$ 和 $S_+\ket{\downarrow}$；(3) 验证 $S_+S_-$ 的特征值。

7. 一个自旋 1/2 的粒子处在自旋状态 $N\begin{pmatrix}3i\\4\end{pmatrix}$，求：(1) 归一化系数 $N$；(2) 测量 $S_x,S_y,S_z$ 得到的期望值分别是多少？

8. 两比特系统初始态为 $\ket{\varphi_0}=\dfrac{1}{2}\Big(\ket{00}+\ket{01}+\ket{10}+\ket{11}\Big)$。(1) 对其作用受控相位门

   $$
   CZ=\begin{pmatrix}1&0&0&0\\0&1&0&0\\0&0&1&0\\0&0&0&-1\end{pmatrix},
   $$

   求输出态 $\ket{\varphi_1}$；(2) 再对第一个比特作用 Hadamard 门，求最终态 $\ket{\varphi_2}$；(3) 测量得到 $\ket{11}$ 的概率是多少？

9. 两个态 $\ket{\Psi_1},\ket{\Psi_2}$ 的保真度定义为 $F=\left|\langle\Psi_1|\Psi_2\rangle\right|^2$，计算如下两个量子态之间的保真度：

   $$
   \ket{\Psi_1}=\cos\frac{\theta_1}{2}\ket{0}+\sin\frac{\theta_1}{2}\ket{1},\qquad
   \ket{\Psi_2}=\cos\frac{\theta_2}{2}\ket{0}+i\sin\frac{\theta_2}{2}\ket{1}.
   $$

10. Alice 和 Bob 共享一对纠缠光子（量子信道）$\ket{\Phi^+}=\dfrac{1}{\sqrt{2} }\Big(\ket{00}+\ket{11}\Big)$，推导 Alice 如何将任意量子态 $\ket{\Psi}=\alpha\ket{0}+\beta\ket{1}$ 通过量子隐形传态过程来传给 Bob？
