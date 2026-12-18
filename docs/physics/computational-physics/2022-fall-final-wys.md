---
title: "2022 年秋季学期计算物理（B）期末试卷（吴雨生班）（回忆版）"
---

# 2022 年秋季学期计算物理（B）期末试卷（吴雨生班）（回忆版）

<div class="exam-links">

阅读：**试题** / [答案](/physics/computational-physics/2022-fall-final-wys-answers) / [试题+答案](/physics/computational-physics/2022-fall-final-wys-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/pdf/2022-fall-final-wys.pdf) · [⬇️ 下载 PDF（71 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/computational-physics/pdf/2022-fall-final-wys.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/latex/2022-fall-final-wys/2022-fall-final-wys.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/2022-fall-final-wys-1.png) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/2022-fall-final-wys-2.jpg) · [🗂️ 原合集（第 7-11 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/computational-physics-b-final-collection-2021-2025.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">I=\displaystyle\int_{-\infty}^{\infty}\frac{1}{2}x^2e^{-|x|}\,dx</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>直接抽样法，抽 <span class="tex-math">e^{-|x|}</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>抽正态分布。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">f(x,y)=6(x-y),\quad 0\le y\le x\le 1</span></p>
<p>用条件抽样法抽 <span class="tex-math">(x,y)</span>，画流程图或步骤。</p>
<p><span>（注：手写回忆版此处只写作“<span class="tex-math">f(x,y)=\cdots</span>”，具体形式据汇编版补全。）</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>伪代码写 Metropolis 流程。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">D:[0,1]\times[0,1]</span>分成 <span class="tex-math">16</span> 个格子 <span class="tex-math tex-display">\begin{cases}
\nabla^2\phi=0,\\
\phi|_{\partial D}=g(x,y)=xy,
\end{cases}
\qquad \text{求 }\phi_{11},\ \phi_{33}.</span> 其中 <span class="tex-math">x_i=i/4,\ y_j=j/4,\ \phi_{ij}\approx\phi(x_i,y_j)</span>。</p>
<p><span>（注：手写回忆版未写出 <span class="tex-math">g(x,y)</span> 的具体形式，且第二个下标字迹模糊；<span class="tex-math">g(x,y)=xy</span> 与 <span class="tex-math">\phi_{33}</span> 据汇编版补全。）</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>分子动力学</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求某个分子受到多少个其它分子力。</p>
<p><span>（注：手写回忆版未给出具体数据。汇编版补全为：在周期性边界条件和最小像力约定下，二维正方形区域边长为 <span class="tex-math">L=10</span>，均匀划分为 <span class="tex-math">10\times 10</span> 个小格，每个小格中心有一个粒子，截断距离 <span class="tex-math">r_c=0.35L</span>，目标粒子为右下角粒子。）</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>L-J 势解释：<span class="tex-math">r=\,?\,\sigma</span> 时力为 <span class="tex-math">0</span>，<span class="tex-math">r&lt;</span> 时排斥。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>L-J 势求 <span class="tex-math">\vec{F}_i</span>。</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>mma 求解基态能量，试探波函数 <span class="tex-math">\psi_0=f_0(r)</span>，<span class="tex-math">\psi_1=f_1(r)</span>。</p>
<p><span>（注：手写回忆版未写出具体函数。汇编版补全为：三维球对称量子体系，采用自然单位 <span class="tex-math">\hbar=1</span>，哈密顿量 <span class="tex-math">\hat{H}=-\dfrac{\nabla^2}{2\mu}+ar^3</span>，两个 <span class="tex-math">s</span> 态试探基函数 <span class="tex-math tex-display">\psi_0(r,\lambda)=\frac{\lambda^{3/2}}{\sqrt{\pi}}e^{-\lambda r},\qquad
\psi_1(r,\lambda)=\frac{\lambda^{3/2}}{\sqrt{3\pi}}(3-2\lambda r)e^{-\lambda r},</span> 球对称内积 <span class="tex-math">\langle f|g\rangle=4\pi\int_0^{\infty}r^2f(r)g(r)\,dr</span>；用 <span class="tex-math">\{\psi_0,\psi_1\}</span> 张成二维变分子空间，对哈密顿量矩阵较低本征值关于 <span class="tex-math">\lambda</span> 取极小，给出基态能量的变分上界。）</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>量纲分析。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>mma 代码证明 <span class="tex-math">\langle\psi_0|\psi_1\rangle=0</span>，正交归一。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求 <span class="tex-math">H</span> 矩阵及基态能量（用 mma 代码）。</p>
</dd>
</dl>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>机器学习</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>判断。<span>（注：具体题目原卷信息缺失，从略。）</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>ROC 解释。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>画决策树，划分数据集。</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">x_1</span></th>
<th style="text-align: center;"><span class="tex-math">x_2</span></th>
<th style="text-align: center;"><span class="tex-math">y</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
</tr>
</tbody>
</table>
</div>
<p><span>（注：手写回忆版未记录训练数据，上表据汇编版补全。）</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
