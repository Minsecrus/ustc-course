---
title: "2025 年秋季学期计算物理（B）期末试卷（高阳班）（回忆版）"
---

# 2025 年秋季学期计算物理（B）期末试卷（高阳班）（回忆版）

<div class="exam-links">

阅读：**试题** / [答案](/physics/computational-physics/2025-fall-final-gy-answers) / [试题+答案](/physics/computational-physics/2025-fall-final-gy-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/pdf/2025-fall-final-gy.pdf) · [⬇️ 下载 PDF（100 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/computational-physics/pdf/2025-fall-final-gy.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/latex/2025-fall-final-gy/2025-fall-final-gy.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/2025-fall-final-gy.pdf) · [🗂️ 原合集（第 29-33 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/computational-physics-b-final-collection-2021-2025.pdf)

</div>

<div class="exam-body" v-pre>
<p>注：本卷题面由 AI（Gemini 3）根据评课社区回忆内容结合课程生成，并非真题原文；参考解答取自评课社区回忆整理的解答集，按其回忆题面作答（部分题目据此给出了具体数据）。</p>
</div>

## 一、蒙特卡洛抽样

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>考虑宽度为 <span class="tex-math">L=1</span> 的一维无限深方势阱（<span class="tex-math">0\leqslant x\leqslant 1</span>）. 系统处于混合态，其中有 <span class="tex-math">0.8</span> 的概率位于基态 <span class="tex-math">\psi_1(x)</span>，有 <span class="tex-math">0.2</span> 的概率位于第一激发态 <span class="tex-math">\psi_2(x)</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>写出该混合态的位置概率密度函数 <span class="tex-math">P(x)</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>阐述如何利用<strong>舍选法（Rejection Method）</strong>对该系统的位置 <span class="tex-math">x</span> 进行抽样（需给出具体的比较函数和步骤）.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>说明如何基于生成的随机样本点，获得观测量 <span class="tex-math">F(x)=x^2</span> 的期望值.</p>
</dd>
</dl>
</dd>
</dl>
</div>

## 二、随机游走与线性方程组

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">M</span> 为 <span class="tex-math">100</span> 阶三对角方阵，其主对角元为 <span class="tex-math">1-a</span>，次对角元均为 <span class="tex-math">-b</span>. 已知参数满足 <span class="tex-math">a+2b=1</span> <span class="tex-math">(a,b&gt;0)</span>.</p>
<p>请设计一个基于<strong>随机游走（Random Walk）</strong>的算法，求解线性方程组 <span class="tex-math">MX=Y</span>. 请明确定义随机游走的转移概率、边界处理以及解的统计估算方法.</p>
</dd>
</dl>
</div>

## 三、有限差分法

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>3.</span></dt>
<dd>
<p>在极坐标系 <span class="tex-math">(r,\theta)</span> 下，考虑定义在圆环区域上的 Laplace 方程： <span class="tex-math tex-display">\nabla^2u=\frac{1}{r}\frac{\partial}{\partial r}\left(r\frac{\partial u}{\partial r}\right)+\frac{1}{r^2}\frac{\partial^2u}{\partial\theta^2}=0</span> 请给出该方程的有限差分离散格式（中心差分），并说明边界条件的处理方式.</p>
</dd>
</dl>
</div>

## 四、线性代数迭代法

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>4.</span></dt>
<dd>
<p>考虑一个三阶线性方程组 <span class="tex-math">Ax=b</span>（注：此处回忆版未给出具体数值，考试时请代入试卷给定的具体矩阵 <span class="tex-math">A</span> 和向量 <span class="tex-math">b</span>）.</p>
<p>要求使用 <strong>Gauss-Seidel 迭代法</strong>，给定初值 <span class="tex-math">x^{(0)}</span>，请手动计算前两步迭代结果 <span class="tex-math">x^{(1)}</span> 和 <span class="tex-math">x^{(2)}</span>.</p>
</dd>
</dl>
</div>

## 五、网格剖分

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>5.</span></dt>
<dd>
<p>给定平面上的点集，包含单位圆边界上的 <span class="tex-math">8</span> 个点： <span class="tex-math tex-display">P_n=\left(\cos\frac{n\pi}{4},\sin\frac{n\pi}{4}\right),\quad n=0,1,\cdots,7</span> 以及圆内部的 <span class="tex-math">2</span> 个点：<span class="tex-math">Q_1=(0.1,0)</span>，<span class="tex-math">Q_2=(-0.1,0)</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>请画出或描述一种合适的 <strong>Delaunay 三角剖分</strong>方案.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>阐述在计算机程序中应如何设计数据结构来有效地存储此剖分（包括节点信息、单元连接关系等）.</p>
</dd>
</dl>
</dd>
</dl>
</div>

## 六、一维有限元

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>6.</span></dt>
<dd>
<p>考虑定义在区间 <span class="tex-math">[0,1]</span> 上的边值问题： <span class="tex-math tex-display">y''+\pi^2y=0</span> 边界条件为：<span class="tex-math">y(0)=1/2</span>、<span class="tex-math">y(1)+0.2y'(1)=-0.67</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>给出该微分方程对应的泛函 <span class="tex-math">J[y]</span>，并证明该泛函取极值的条件即为原微分方程成立（需包含自然边界条件的推导）.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>选取节点 <span class="tex-math">x_i\in\{0,0.2,0.5,1\}</span> 进行离散，请列出求解该问题的有限元线性方程组（刚度矩阵和载荷向量的形式，不必算出最终数值解）.</p>
</dd>
</dl>
</dd>
</dl>
</div>

## 七、分子动力学与自旋模型

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>7.</span></dt>
<dd>
<p>考虑类似于 Ising 模型的自旋系统，哈密顿量 <span class="tex-math">H</span> 仅包含相邻自旋的相互作用. 自旋的时间演化遵从如下方程（Landau-Lifshitz-Gilbert 方程形式）： <span class="tex-math tex-display">\frac{d\mathbf{S}_i}{dt}=\alpha(\mathbf{S}_i\times\mathbf{B}_i)+\beta\left(\mathbf{S}_i\times\frac{d\mathbf{S}_i}{dt}\right)</span> 其中有效场 <span class="tex-math">\mathbf{B}_i=-\frac{\partial H}{\partial\mathbf{S}_i}</span>.</p>
<p>请结合<strong>分子动力学（Molecular Dynamics）</strong>的思想，设计一套数值算法求解一维链状系统中的平衡态构型.</p>
</dd>
</dl>
</div>

## 八、最小像力约定与邻近搜索

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>8.</span></dt>
<dd>
<p>在二维正方形区域 <span class="tex-math">\varOmega=[0,1]\times[0,1]</span> 中采用周期性边界条件. 设有五个粒子，坐标分别为： <span class="tex-math tex-display">1{:}\ (0.1,0.1)\qquad 2{:}\ (0.2,0.3)\qquad 3{:}\ (0.3,0.9)\qquad 4{:}\ (0.4,0.4)\qquad 5{:}\ (0.8,0.8)</span> 设定相互作用的截断距离为 <span class="tex-math">r_c=0.4</span>. 根据<strong>最小像力约定（Minimum Image Convention）</strong>：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>判断哪些粒子（或其像）会对粒子 <span class="tex-math">1</span> 产生作用力.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>给出这些对粒子 <span class="tex-math">1</span> 施加力的源粒子（或其像）在计算力时使用的实际坐标.</p>
</dd>
</dl>
</dd>
</dl>
</div>
