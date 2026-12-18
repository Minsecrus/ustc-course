---
title: "2022 年秋季学期计算物理（B）期末试卷（吴雨生班）（回忆版）"
---

# 2022 年秋季学期计算物理（B）期末试卷（吴雨生班）（回忆版）

<div class="exam-links">

阅读：**试题** / [答案](/physics/computational-physics/2022-fall-final-wys-answers) / [试题+答案](/physics/computational-physics/2022-fall-final-wys-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/pdf/2022-fall-final-wys.pdf) · [⬇️ 下载 PDF（71 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/computational-physics/pdf/2022-fall-final-wys.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/latex/2022-fall-final-wys/2022-fall-final-wys.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/2022-fall-final-wys-1.png) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/2022-fall-final-wys-2.jpg) · [🗂️ 原合集（第 7-11 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/computational-physics-b-final-collection-2021-2025.pdf)

</div>

1. $I=\displaystyle\int_{-\infty}^{\infty}\frac{1}{2}x^2e^{-|x|}\,dx$

   - (1) 直接抽样法，抽 $e^{-|x|}$。

   - (2) 抽正态分布。

2. $f(x,y)=6(x-y),\quad 0\le y\le x\le 1$

   用条件抽样法  抽 $(x,y)$，画流程图或步骤。

   手写回忆版此处只写作“$f(x,y)=\cdots$”，具体形式据汇编版补全。

3. 伪代码写 Metropolis 流程。

4. $D:[0,1]\times[0,1]$  分成 $16$ 个格子

   $$
   \begin{cases}
   \nabla^2\phi=0,\\
   \phi|_{\partial D}=g(x,y)=xy,
   \end{cases}
   \qquad \text{求 }\phi_{11},\ \phi_{33}.
   $$

   其中 $x_i=i/4,\ y_j=j/4,\ \phi_{ij}\approx\phi(x_i,y_j)$。

   手写回忆版未写出 $g(x,y)$ 的具体形式，且第二个下标字迹模糊；$g(x,y)=xy$ 与 $\phi_{33}$ 据汇编版补全。

5. 分子动力学

   - (1) 求某个分子受到多少个其它分子力。

     手写回忆版未给出具体数据。汇编版补全为：在周期性边界条件和最小像力约定下，二维正方形区域边长为 $L=10$，均匀划分为 $10\times 10$ 个小格，每个小格中心有一个粒子，截断距离 $r_c=0.35L$，目标粒子为右下角粒子。

   - (2) L-J 势解释：$r=\,?\,\sigma$ 时力为 $0$，$r<$ 时排斥。

   - (3) L-J 势  求 $\vec{F}_i$。

6. mma 求解基态能量，试探波函数 $\psi_0=f_0(r)$，$\psi_1=f_1(r)$。

   {手写回忆版未写出具体函数。汇编版补全为：三维球对称量子体系，采用自然单位 $\hbar=1$，哈密顿量 $\hat{H}=-\dfrac{\nabla^2}{2\mu}+ar^3$，两个 $s$ 态试探基函数

   $$
   \psi_0(r,\lambda)=\frac{\lambda^{3/2} }{\sqrt{\pi} }e^{-\lambda r},\qquad
   \psi_1(r,\lambda)=\frac{\lambda^{3/2} }{\sqrt{3\pi} }(3-2\lambda r)e^{-\lambda r},
   $$

   球对称内积 $\langle f|g\rangle=4\pi\int_0^{\infty}r^2f(r)g(r)\,dr$；用 $\{\psi_0,\psi_1\}$ 张成二维变分子空间，对哈密顿量矩阵较低本征值关于 $\lambda$ 取极小，给出基态能量的变分上界。}

   - (1) 量纲分析。

   - (2) mma 代码证明 $\langle\psi_0|\psi_1\rangle=0$，正交归一。

   - (3) 求 $H$ 矩阵及基态能量（用 mma 代码）。

7. 机器学习

   - (1) 判断。具体题目原卷信息缺失，从略。

   - (2) ROC 解释。

   - (3) 画决策树，划分数据集。

     | $x_1$ | $x_2$ | $y$ |
     | --- | --- | --- |
     | 0 | 0 | 0 |
     | 0 | 1 | 0 |
     | 1 | 0 | 0 |
     | 1 | 1 | 1 |

     手写回忆版未记录训练数据，上表据汇编版补全。
