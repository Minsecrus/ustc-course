---
title: "2023 年秋季学期计算物理（B）期末试卷（吴雨生班）（回忆版）"
---

# 2023 年秋季学期计算物理（B）期末试卷（吴雨生班）（回忆版）

<div class="exam-links">

阅读：**试题** / [答案](/physics/computational-physics/2023-fall-final-answers) / [试题+答案](/physics/computational-physics/2023-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/pdf/2023-fall-final.pdf) · [⬇️ 下载 PDF（88 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/computational-physics/pdf/2023-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/latex/2023-fall-final/2023-fall-final.tex) · [🗂️ 原合集（第 15-21 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/computational-physics-b-final-collection-2021-2025.pdf)

</div>

### 题 1. 蒙特卡洛方法

<div class="exam-body" v-pre>
<p>考虑在高能物理中描述不稳定粒子的不变质量谱的 Breit–Wigner 分布 <span class="tex-math tex-display">f(x)=\frac{k}{(x^2-m^2)^2+m^2\Gamma^2},\qquad x\in[m,+\infty),</span> 其中 <span class="tex-math">k</span> 为归一化常数。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>使用第一类舍选法对 <span class="tex-math">f(x)</span> 抽样，给出抽样效率并探讨如何优化抽样范围。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>使用第二类舍选法对 <span class="tex-math">f(x)</span> 抽样，<span class="tex-math">h(x)=\dfrac{m}{x^2}</span>，给出抽样效率并探讨与 (1) 的区别。</p>
</dd>
</dl>
</div>

### 题 2. 蒙特卡洛方法

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对 <span class="tex-math">f(x)=n(1-e^{-x})^{n-1}e^{-x},\ n\in\mathbb{N}^+,\ x\in[0,\infty)</span>，证明 <span class="tex-math">x</span> 的抽样方法为 <span class="tex-math tex-display">x=\max\{-\ln\xi_1,-\ln\xi_2,\dots,-\ln\xi_n\},\qquad \xi_i\in[0,1].</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>利用 (1) 中结论，结合叠加原理，对满足如下分布密度函数的随机变量进行抽样，画出流程框图或写出抽样步骤： <span class="tex-math tex-display">f(x)=\frac32\bigl(e^{-x}-2e^{-2x}+e^{-3x}\bigr)+\frac{1}{\sqrt{2\pi}}e^{-x^2/2}.</span></p>
</dd>
</dl>
</div>

### 题 3. 蒙特卡洛方法

<div class="exam-body" v-pre>
<p>在 2D-Ising Model 中，<span class="tex-math">H(\vec s,\vec J)=-\dfrac12\sum_{i\ne j}J_{ij}s_is_j</span>。系统在温度 <span class="tex-math">T</span> 下为平衡态，系统态满足 Boltzmann 分布 <span class="tex-math">\sim\dfrac1Z e^{-H(\vec s,\vec J)/(k_BT)}</span>。写出用 Metropolis 方法完成系统态抽样的步骤，给出系统总磁矩的期望，探讨其与温度的依赖关系。</p>
</div>

### 题 4. 数值微分方程

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>推导二阶 Runge–Kutta 公式。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>用有限元法求解一类 Poisson 方程 <span class="tex-math tex-display">\nabla^2\phi=-\frac{\rho}{\epsilon},\qquad \phi|_L=\phi_0,</span> 其 <span class="tex-math">\delta I(\phi)=0</span> 的泛函为 <span class="tex-math tex-display">I(\phi)=\int_D\Bigl[\frac{\epsilon}{2}(\nabla\phi)^2-\rho\phi\Bigr]dS.</span></p>
</dd>
</dl>
</div>

### 题 5. 分子动力学

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>将边长为 <span class="tex-math">L</span> 的正方形区域均匀划分为 100 格子，每格中央有一粒子，<span class="tex-math">r_c=0.35L</span>。使用周期性边界条件和最小像力约定，请问多少粒子与最右侧粒子有相互作用。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>什么是对关联函数？写出 Lennard–Jones 势下对关联函数随距离变化的特征。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>写出求解 Verlet 速度形式的基本流程。</p>
</dd>
</dl>
</div>

### 题 6. 变分法与 Mathematica

<div class="exam-body" v-pre>
<p>有球对称势能函数 <span class="tex-math tex-display">\hat H=-\frac{\nabla^2}{2\mu}+ar^3,</span> 试探基函数为 <span class="tex-math tex-display">\Psi_0(r,\lambda)=\frac{\lambda^{3/2}}{\sqrt{\pi}}e^{-\lambda r},\qquad
\Psi_1(r,\lambda)=\frac{\lambda^{3/2}}{\sqrt{3\pi}}(3-2\lambda r)e^{-\lambda r}.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>写出 <span class="tex-math">\lambda</span> 与 <span class="tex-math">a</span> 的量纲。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>写出验证基函数归一化与正交性的 Mathematica 代码。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>写出用变分法计算系统基态能量上限的 Mathematica 代码。</p>
</dd>
</dl>
</div>

### 题 7. 机器学习

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>以下哪些选项是正确的：</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>无监督学习可以预言数据类别。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>随机梯度下降法需要更大样本完成训练。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>数据个数远多于特征数时为稀疏情形。</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p>逻辑回归可以通过将 Softmax 函数作用线性回归实现。</p>
</dd>
<dt><span>(e)</span></dt>
<dd>
<p>决策树的末端叶子处 Gini 杂度为 0。</p>
</dd>
<dt><span>(f)</span></dt>
<dd>
<p>神经元网络反向传播用来计算代价函数梯度。</p>
</dd>
</dl>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>写出决定系数公式，并说明如何用其判断训练优度。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>有如下数据集，用其训练一神经元网络对数据进行分类。写出具体流程、网络结构、代价函数与传递系数。</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">数据 <span class="tex-math">X</span></th>
<th style="text-align: center;">标签</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">\{1,2,3\}</span></td>
<td style="text-align: center;">A</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\{2,3,5\}</span></td>
<td style="text-align: center;">A</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\{3,4,5\}</span></td>
<td style="text-align: center;">A</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\{7,8,9\}</span></td>
<td style="text-align: center;">A</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\{-1,2,3\}</span></td>
<td style="text-align: center;">B</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\{2,-4,5\}</span></td>
<td style="text-align: center;">B</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\{3,7,-9\}</span></td>
<td style="text-align: center;">B</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\{-2,8,-7\}</span></td>
<td style="text-align: center;">B</td>
</tr>
</tbody>
</table>
</div>
</dd>
</dl>
</div>
