---
title: "2022 年秋季学期计算物理（B）期末试卷（张志勇班）（回忆版）"
---

# 2022 年秋季学期计算物理（B）期末试卷（张志勇班）（回忆版）

<div class="exam-links">

阅读：**试题** / [答案](/physics/computational-physics/2022-fall-final-zzy-answers) / [试题+答案](/physics/computational-physics/2022-fall-final-zzy-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/pdf/2022-fall-final-zzy.pdf) · [⬇️ 下载 PDF（69 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/computational-physics/pdf/2022-fall-final-zzy.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/latex/2022-fall-final-zzy/2022-fall-final-zzy.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/2022-fall-final-zzy.pdf) · [🗂️ 原合集（第 12-15 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/computational-physics-b-final-collection-2021-2025.pdf)

</div>

1. 线性同余法产生伪随机数，$a=5,\ c=1,\ m=16,\ x_0=1$，写出公式并计算前两个随机数。

2. MC 抽样

   $$
   f(x)=3x^2,\quad 0\le x\le 1
   $$

   - (1) 直接抽样法，写出抽样步骤或流程图(5)

   - (2) 第一类舍选法，写出抽样步骤或流程图(5)

   - (3) 比较两种方法的优势和不足(5)

3. 为什么 Metropolis 方法可以应用于无法归一化的分布密度函数(5)  用 Metropolis 方法抽样自由度为 4 的 $\chi^2$ 分布

   $$
   f(x)=\frac{1}{2^{\frac{n}{2} }\Gamma\left(\frac{n}{2}\right)}x^{\frac{n}{2}-1}e^{-x}\quad\text{（原文如此）}
   $$

   抽样步骤或流程图(5)

4. 有限差分法解 Laplace(10)  $x=[0,2,4,6,8],\ y=[0,2,4]$，$5*3$ 格点，$u(0,y)=u(x,0)=u(x,4)=0,\ u(8,y)=\sin\dfrac{\pi y}{4},\ \Delta u=0$，求中间三个格点的值。

5. 比较有限元素法和有限差分法，优势和不足(5)

6. 分子动力学

   - (1) 周期性边界条件的目的？最小像力原理的定义？(5)

   - (2) 二维 $10\times 10$ 正方形区域划分为 100 个元胞，每个元胞中心放置一个粒子，$r<r_c=3$，求右下角粒子有相互作用的粒子数(5)

   - (3) LJ 势公式，参数物理意义，在何处取到负数极值(5)

   - (4) 微正则系综定义以及 verlet 速度算法步骤(5)

7. MMA 计算自由落体 $F=-mg-bv$，给出微分方程和 mma 代码

8. 机器学习

   - (1) 判断(5)

     - (a) 聚类是监督学习
     - (b) 批量梯度下降适用于特征数 $n$ 较大的情况
     - (c) 袋装算法需要较大数据量
     - (d) 减小正则化系数可以防止过拟合
     - (e) 决策树的关键是如何分割

   - (2) BP 流程(5)

   - (3) PCA 的主要思想，在图中画出两个 PCA 方向(5)

9. 单程序多数据和多程序多数据分别是什么(5)

10. 请谈一谈在这门课教授的**计算方法**中，哪些是你未来可以应用到学习和科研中的？(5)

By xqq  感谢群友补充
