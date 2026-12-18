---
title: "2021 年秋季学期计算物理（B）期末试卷（回忆版）"
---

# 2021 年秋季学期计算物理（B）期末试卷（回忆版）

<div class="exam-links">

阅读：**试题** / [答案](/physics/computational-physics/2021-fall-final-answers) / [试题+答案](/physics/computational-physics/2021-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/pdf/2021-fall-final.pdf) · [⬇️ 下载 PDF（75 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/computational-physics/pdf/2021-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/latex/2021-fall-final/2021-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/2021-fall-final.pdf) · [🗂️ 原合集（第 3-7 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/computational-physics-b-final-collection-2021-2025.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p><strong>蒙特卡洛方法</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>给定 Gamma 分布 <span class="tex-math tex-display">f(x)=\frac{\lambda^n}{\Gamma(n)}x^{n-1}e^{-\lambda x},\qquad x\ge 0,\ n\in\mathbb{N}^+,\ \lambda&gt;0,</span> 用变换法对其进行抽样并证明。<span>（注：原回忆：和作业题差不多，但是要自己写出抽样。）</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>给定二维随机变量的联合概率密度 <span class="tex-math">f(x,y)</span>，写出利用边缘分布与条件分布进行抽样的步骤。</p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p><strong>蒙特卡洛方法</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>给定积分 <span class="tex-math">I=\int_D g(x)\,dx</span> 以及两个不同的分布密度函数 <span class="tex-math">p_1(x),p_2(x)</span>。设对 <span class="tex-math">k=1,2</span>，<span class="tex-math">p_k(x)&gt;0</span> 覆盖 <span class="tex-math">g(x)</span> 的非零区域，<span class="tex-math">\int_D p_k(x)\,dx=1</span>。用重要抽样法写出两种情况下的蒙特卡洛估计量、方差并比较，写出步骤。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>解释方差不一样的原因。</p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p><strong>有限差分法</strong></p>
<p>用五点差分格式解 Laplace 方程 <span class="tex-math">\nabla^2u=0</span>，计算三个内点的函数值。取网格 <span class="tex-math tex-display">x=0,2,4,6,8,\qquad y=0,2,4,</span> 边界条件为 <span class="tex-math tex-display">u(0,y)=u(x,0)=u(x,4)=0,\qquad u(8,y)=\sin\frac{\pi y}{4}.</span> 求 <span class="tex-math">(2,2),(4,2),(6,2)</span> 三个内点处的函数值。</p>
<p><span>（注：原回忆版仅记“五点差分格式解 Laplace 方程，计算三个点”，上述网格与边界数据为汇编版补全。）</span></p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p><strong>蒙特卡洛方法</strong></p>
<p>写出减除法进行蒙特卡洛抽样的步骤。设目标密度可写为 <span class="tex-math tex-display">p(x)=\frac{g(x)-h(x)}{C},\qquad 0\le h(x)\le g(x),\qquad C=\int\bigl[g(x)-h(x)\bigr]dx,</span> 并且容易从 <span class="tex-math">q(x)=g(x)/G,\ G=\int g(x)\,dx</span> 抽样。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p><strong>分子动力学</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>用最小像力和周期性边界条件计算给定粒子受到多少个粒子的作用。设二维正方形周期区域边长 <span class="tex-math">L=10</span>，均匀划分为 <span class="tex-math">10\times 10</span> 个小格，每个小格中心放置一个粒子，目标粒子为右下角粒子，截断距离 <span class="tex-math">r_c=0.35L</span>。</p>
<p><span>（注：原回忆版未给出具体数据，上述数据为汇编版补全。）</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>写出 Lennard–Jones 势的表达式，说明 <span class="tex-math">\epsilon</span> 和 <span class="tex-math">\sigma</span> 的物理意义，并说明势能极小值的位置。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>给定 <span class="tex-math">r^n</span> 和 <span class="tex-math">v^n</span>，写出用 Verlet 算法计算 <span class="tex-math">r^{n+1}</span> 和 <span class="tex-math">v^{n+1}</span> 的步骤。</p>
</dd>
</dl>
</dd>
<dt><span>六、</span></dt>
<dd>
<p><strong>变分法与 Mathematica</strong></p>
<p>用 Mathematica 解球坐标系下的量子力学变分问题。设 <span class="tex-math tex-display">\hat{H}=-\frac{\nabla^2}{2\mu}+ar^3,\qquad
\Psi_0(r,\lambda)=\frac{\lambda^{3/2}}{\sqrt{\pi}}e^{-\lambda r},\qquad
\Psi_1(r,\lambda)=\frac{\lambda^{3/2}}{\sqrt{3\pi}}(3-2\lambda r)e^{-\lambda r}.</span> <span>（注：原回忆版只记“题目给定了试探波函数”，上述具体形式为汇编版补全。）</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>采用自然单位制，分析题目中三个参数的量纲（表示为能量量纲 <span class="tex-math">\dim[E]</span> 的幂次）。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>根据要求用 Mathematica 代码定义 <span class="tex-math">\Psi_0,\Psi_1</span> 及哈密顿量。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>证明两个 <span class="tex-math">s</span> 态波函数的正交性与归一性。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>用 Mathematica 表示哈密顿量矩阵，然后用变分法求基态能量。<span>（注：据原回忆，题目给定了矩阵相关的函数。）</span></p>
</dd>
</dl>
</dd>
<dt><span>七、</span></dt>
<dd>
<p><strong>机器学习（随机森林）</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>几道判断题。</p>
</dd>
</dl>
<p><span>（注：第 (2)、(3) 小题原回忆版未记录具体题目内容。）</span></p>
</dd>
</dl>
</div>
