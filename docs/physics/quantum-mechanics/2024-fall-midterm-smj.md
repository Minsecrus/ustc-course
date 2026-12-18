---
title: "2024 年秋季学期量子力学（A）期中试卷（石名俊班）"
---

# 2024 年秋季学期量子力学（A）期中试卷（石名俊班）

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2024-fall-midterm-smj.pdf) · [⬇️ 下载 PDF（77 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2024-fall-midterm-smj.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2024-fall-midterm-smj/2024-fall-midterm-smj.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2024-fall-midterm-smj.pdf)

</div>

<div class="exam-body" v-pre>
<p>本次考试为开卷考试；共 6 道题，每道题满分 20 分，取分数最高的 5 题之和计分.</p>
</div>

### 解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>已知矩阵 <span class="tex-math">\mathbf{A},\mathbf{B}\in\mathbb{C}^N</span> 可逆，且矩阵 <span class="tex-math">(\mathbf{A}-\lambda\mathbf{B})</span> 也可逆，其中 <span class="tex-math">\lambda\in\mathbb{R}</span> 是一个小的实数，现在考虑对 <span class="tex-math">(\mathbf{A}-\lambda\mathbf{B})^{-1}</span> 展开，即存在矩阵 <span class="tex-math">\mathbf{C}_n</span> 使得下式成立： <span class="tex-math tex-display">(\mathbf{A}-\lambda\mathbf{B})^{-1}=\sum_{n=0}^{\infty}\lambda^n\mathbf{C}_n</span> 求 <span class="tex-math">\mathbf{C}_n</span> 的具体形式. 注意，这里 <span class="tex-math">\lambda</span> 是一个“小的实数”并不是要求做近似处理，而是保证 <span class="tex-math">(\mathbf{A}-\lambda\mathbf{B})^{-1}</span> 在展开后的求和形式下收敛.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>考虑一个在磁场中运动的自旋 <span class="tex-math">\dfrac{1}{2}</span> 粒子，磁场方向始终沿 <span class="tex-math">z</span> 正方向，但随时间变化，满足下面关系： <span class="tex-math tex-display">\bm{B}(t)=B(t)e_z,\ B(t)=\beta t,\ \beta&gt;0</span> 已知当 <span class="tex-math">t=0</span> 时粒子的状态为 <span class="tex-math tex-display">|\psi(0)\rangle=\cos\frac{\theta}{2}\,|0\rangle+\sin\frac{\theta}{2}\,|1\rangle</span> 其中 <span class="tex-math">|0\rangle,|1\rangle</span> 为 <span class="tex-math">\sigma_z</span> 的本征态，即 <span class="tex-math">|0\rangle=|z+\rangle,|1\rangle=|z-\rangle</span>. 求：在粒子的 Bloch 向量演化一周后，粒子作为一个量子系统的整体相位差、动力学相以及几何相.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>考虑一个 <span class="tex-math">4\times4</span> 的矩阵 <span class="tex-math">U</span>： <span class="tex-math tex-display">U=\begin{pmatrix}
\dfrac{1}{\sqrt{2}} &amp; 0 &amp; 0 &amp; \dfrac{1}{\sqrt{2}}\\[8pt]
0 &amp; \dfrac{1}{\sqrt{2}} &amp; \dfrac{1}{\sqrt{2}} &amp; 0\\[8pt]
0 &amp; \dfrac{\mathrm{i}}{\sqrt{2}} &amp; -\dfrac{\mathrm{i}}{\sqrt{2}} &amp; 0\\[8pt]
\dfrac{1}{\sqrt{2}} &amp; 0 &amp; 0 &amp; -\dfrac{1}{\sqrt{2}}
\end{pmatrix}</span></p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>证明 <span class="tex-math">U</span> 是一个酉矩阵；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>一个双值量子系统处于混合态，其密度矩阵表示为： <span class="tex-math tex-display">\rho=\begin{pmatrix}\rho_{11} &amp; \rho_{12}\\ \rho_{21} &amp; \rho_{22}\end{pmatrix}</span> 已知该量子系统的 Bloch 向量为 <span class="tex-math">\bm{r}=(r_x,r_y,r_z)</span>，证明： <span class="tex-math tex-display">\begin{pmatrix}1\\ r_x\\ r_y\\ r_z\end{pmatrix}=\sqrt{2}\,U\begin{pmatrix}\rho_{11}\\ \rho_{12}\\ \rho_{21}\\ \rho_{22}\end{pmatrix}</span></p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>一个三能级系统的 Hamilton 量可以表示成如下形式： <span class="tex-math tex-display">H=-\lambda\bigl(|e_1\rangle\langle e_2|+|e_2\rangle\langle e_3|+|e_3\rangle\langle e_1|\bigr)+\text{H.C.}</span> 其中 <span class="tex-math">\{|e_i\rangle\},i=1,2,3</span> 是 <span class="tex-math">\mathbb{C}^3</span> 的一组基，H.C. 表示前面项的厄密共轭项.</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>求该系统的能级和能量本征态；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>已知 <span class="tex-math">t=0</span> 时系统处于 <span class="tex-math">|e_1\rangle</span> 的状态，求系统在演化过程中状态什么时候回到 <span class="tex-math">|e_1\rangle</span>？（允许相因子有差异）</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>已知一个双自旋 <span class="tex-math">\dfrac{1}{2}</span> 粒子组成的量子系统的状态为 <span class="tex-math tex-display">|\varPsi\rangle=\alpha\,|00\rangle+\beta\,|11\rangle</span> 其中 <span class="tex-math">\alpha,\beta\in\mathbb{R}</span> 且 <span class="tex-math">\alpha^2+\beta^2=1</span>. 对系统总的 <span class="tex-math">x</span> 方向上的自旋角动量 <span class="tex-math">S_x</span> 进行测量，求测量结果为 <span class="tex-math">0</span> 的概率.</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>现在对 Mach-Zehnder 干涉仪做一些改动，将第一个分束器 BS 改为极化分束器 PBS.“极化”原本是光学的概念，这里我们只是做一个名词上的借用. 极化分束器对粒子的作用为：在粒子通过极化分束器时，只有自旋状态为 <span class="tex-math">|0\rangle</span> 的粒子能从水平方向通过，即路径为 <span class="tex-math">|H\rangle</span>；只有自旋状态为 <span class="tex-math">|1\rangle</span> 的粒子能从竖直方向通过，即路径为 <span class="tex-math">|1\rangle</span>（原文如此）.</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/quantum-mechanics/2024-fall-midterm-smj-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
<p>图 1：将 Mach-Zehnder 干涉仪的第一个分束器改为极化分束器 (polarizing beam splitter)</p>
</div>
<p>现在考虑一个入射时自旋状态为 <span class="tex-math tex-display">|\psi\rangle=c_0\,|0\rangle+c_1\,|1\rangle</span> 的粒子进入上述改动后的 MZ 干涉仪，逐步写出粒子在干涉仪中的变换，并求出最终在 <span class="tex-math">D_0</span> 上观测到现象的概率.</p>
</dd>
</dl>
</div>
