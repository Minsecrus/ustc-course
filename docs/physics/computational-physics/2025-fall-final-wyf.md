---
title: "2025 年秋季学期计算物理（B）期末试卷（魏逸丰班）（回忆版）"
---

# 2025 年秋季学期计算物理（B）期末试卷（魏逸丰班）（回忆版）

<div class="exam-links">

阅读：**试题** / [答案](/physics/computational-physics/2025-fall-final-wyf-answers) / [试题+答案](/physics/computational-physics/2025-fall-final-wyf-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/pdf/2025-fall-final-wyf.pdf) · [⬇️ 下载 PDF（93 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/computational-physics/pdf/2025-fall-final-wyf.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/latex/2025-fall-final-wyf/2025-fall-final-wyf.tex) · [🗂️ 原合集（第 33-38 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/computational-physics-b-final-collection-2021-2025.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>题 1.</span></dt>
<dd>
<p><strong>蒙特卡洛方法</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>取 <span class="tex-math">a=5,\ c=3,\ m=32,\ x_0=6</span>。用线性同余法产生 <span class="tex-math">[0,1]</span> 区间内均匀分布的伪随机数，写出产生的前三个数 <span class="tex-math">(\xi_1,\xi_2,\xi_3)</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>用 Metropolis 方法对标准正态分布抽样：<span class="tex-math">f(x)=\dfrac{1}{\sqrt{2\pi}}e^{-x^2/2}</span>。取起点 <span class="tex-math">x_0=0</span>，试探点范围为 <span class="tex-math">[x_i-\delta,x_i+\delta]</span>，<span class="tex-math">\delta=2</span>。用 (1) 中得到的随机数 <span class="tex-math">\xi_1</span> 产生试探点，用 <span class="tex-math">\xi_2</span> 判断是否接受。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>上述哪一步体现 Metropolis 方法可以不考虑分布密度函数的归一化？</p>
</dd>
</dl>
</dd>
<dt><span>题 2.</span></dt>
<dd>
<p><strong>蒙特卡洛方法</strong></p>
<p>产生服从如下概率分布的随机变量：<span class="tex-math">p(x)=6x(1-x),\ x\in[0,1]</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>使用第一类舍选法抽样，写出步骤，指出 <span class="tex-math">L</span> 值和舍选效率。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>用第二类舍选法，比较函数 <span class="tex-math">g(x)=2x,\ x\in[0,1]</span>，写出 <span class="tex-math">L</span> 值、舍选效率，并比较两种方法及原因。</p>
</dd>
</dl>
</dd>
<dt><span>题 3.</span></dt>
<dd>
<p><strong>有限差分法</strong></p>
<p>给定 <span class="tex-math tex-display">\frac{\partial^2\phi}{\partial x^2}+\frac{\partial^2\phi}{\partial y^2}=f(x,y),\qquad \phi|_{\Gamma}=F(s).</span> 取步长 <span class="tex-math">h</span>，进行二维离散化。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>推导二阶微商的差分格式，并给出 0 点位置的五点差分格式。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>比较有限元法和有限差分法的异同。</p>
</dd>
</dl>
</dd>
<dt><span>题 4.</span></dt>
<dd>
<p><strong>有限元法</strong></p>
<p>考虑 <span class="tex-math">\dfrac{d^2u}{dx^2}=1,\ 0\le x\le 1,\ u(0)=u(1)=0</span>，泛函形式为 <span class="tex-math tex-display">I[u]=\int_0^1\Bigl[\frac{1}{2}\Bigl(\frac{du}{dx}\Bigr)^2+u\Bigr]dx.</span> 将区间 <span class="tex-math">[0,1]</span> 平均划分为 4 个单元，<span class="tex-math">\Delta x=1/4</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>进行元素内线性插值，写出 <span class="tex-math">u(x)</span> 和 <span class="tex-math">u'(x)</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>做元素分析，写出每个元素上的子泛函表达式。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>对总泛函求极值，求解线性方程组，求节点处 <span class="tex-math">u(0.25),u(0.5),u(0.75)</span> 的值。</p>
</dd>
</dl>
</dd>
<dt><span>题 5.</span></dt>
<dd>
<p><strong>分子动力学</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设二维正方形区域尺寸为 <span class="tex-math">10\times10</span>，分成 100 个小格子，将五个粒子分别放在 <span class="tex-math">A(2,3)</span>, <span class="tex-math">B(7,1)</span>, <span class="tex-math">C(5,6)</span>, <span class="tex-math">D(8,4)</span>, <span class="tex-math">E(6,2)</span>。考虑周期性边界条件和最小像力约定，若 <span class="tex-math">r_c=3.0</span>，计算或画图说明需要考虑哪些粒子间相互作用。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>利用 Verlet 速度形式求解分子动力学问题的基本流程。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>沿用第 (1) 问中的区域、粒子坐标、周期性边界条件、最小像力约定和截断距离 <span class="tex-math">r_c=3.0</span>。在 Lennard–Jones 势作用下，粒子 <span class="tex-math">i</span> 受到粒子 <span class="tex-math">j</span> 的相互作用力在 <span class="tex-math">x</span> 方向上的分量为 <span class="tex-math tex-display">F_{ij,x}=48\Bigl(\frac{\epsilon}{\sigma^2}\Bigr)(x_i-x_j)\Bigl[\Bigl(\frac{\sigma}{r_{ij}}\Bigr)^{14}-\frac{1}{2}\Bigl(\frac{\sigma}{r_{ij}}\Bigr)^{8}\Bigr],</span> <span class="tex-math">y</span> 方向同理。令 <span class="tex-math">\epsilon=\sigma=1,\ m=1</span>，所有粒子初速度均为 0，<span class="tex-math">\Delta t=0.1</span>。只保留第 (1) 问判定出的截断半径内相互作用，用速度 Verlet 形式将体系推进一步，求一步后 <span class="tex-math">B</span> 粒子的位置和速度。</p>
</dd>
</dl>
</dd>
<dt><span>题 6.</span></dt>
<dd>
<p><strong>机器学习</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>判断题：</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>神经元网络是非监督学习的一个典型例子。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>增加模型复杂性可降低偏差。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>梯度下降算法的最适学习率可由代价函数梯度计算。</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p>正则化方法旨在人为干预避免过拟合问题的出现。</p>
</dd>
<dt><span>(e)</span></dt>
<dd>
<p>决策树分类方案中，每个节点样本的分类杂度越大越好。</p>
</dd>
</dl>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>画出单层 3 个变量、一个隐藏层 4 个神经元、输出层 2 个 Softmax 变量的神经元网络，写出训练的具体步骤。</p>
</dd>
</dl>
</dd>
<dt><span>题 7.</span></dt>
<dd>
<p><strong>机器学习</strong></p>
<p>给定数据如下，要求训练一个以温度 <span class="tex-math">T</span> 预测长度变化 <span class="tex-math">\Delta L</span> 的模型。</p>
<div class="center">
<table>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">T/{}^\circ\mathrm{C}</span></td>
<td style="text-align: center;">20</td>
<td style="text-align: center;">40</td>
<td style="text-align: center;">60</td>
<td style="text-align: center;">80</td>
<td style="text-align: center;">100</td>
<td style="text-align: center;">120</td>
<td style="text-align: center;">140</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\Delta L/\mathrm{mm}</span></td>
<td style="text-align: center;">0.12</td>
<td style="text-align: center;">0.25</td>
<td style="text-align: center;">0.37</td>
<td style="text-align: center;">0.52</td>
<td style="text-align: center;">0.61</td>
<td style="text-align: center;">0.78</td>
<td style="text-align: center;">0.95</td>
</tr>
</tbody>
</table>
</div>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>计算回归树根节点样本方差。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>以下 3 个分裂点谁最优？A: <span class="tex-math">T\le 30^\circ\mathrm{C}</span>，B: <span class="tex-math">T\le 70^\circ\mathrm{C}</span>，C: <span class="tex-math">T\le 110^\circ\mathrm{C}</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>用最佳分裂点构建第一层，计算左右两个子节点的预测值。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>装袋构建样本训练集（有放回地抽 7 次），问其作用和优势。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>为什么集成学习（随机森林）通常比单个回归树或决策树表现更好？</p>
</dd>
</dl>
</dd>
</dl>
</div>
