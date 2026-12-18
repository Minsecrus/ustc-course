---
title: "2017 年秋季学期量子力学（A）期中试卷（石名俊班）"
---

# 2017 年秋季学期量子力学（A）期中试卷（石名俊班）

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2017-fall-midterm.pdf) · [⬇️ 下载 PDF（87 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2017-fall-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2017-fall-midterm/2017-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2017-fall-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<p>注意：本次考试为开卷考试。试卷共六题，任选其中五题，每题均为 20 分。</p>
<dl class="exam-list">
<dt><span>问题 1</span></dt>
<dd>
<p><strong>(Trace distance)</strong>两个量子态，密度矩阵分别是 <span class="tex-math">\rho</span> 和 <span class="tex-math">\rho'</span>。定义它们的 trace distance <span class="tex-math tex-display">D(\rho,\rho')=\frac12\operatorname{Tr}\,\lvert\rho-\rho'\rvert</span> 其中 <span class="tex-math">\lvert A\rvert\equiv\sqrt{A^\dagger A}</span>。</p>
<p> 对于 <span class="tex-math">\mathbb{C}^2</span> 空间中的量子态，给出 <span class="tex-math">D(\rho,\rho')</span> 的具体形式。</p>
</dd>
<dt><span>问题 2</span></dt>
<dd>
<p><strong>(不确定关系)</strong>设量子系统的量子态为 <span class="tex-math">\rho</span>，观测量 <span class="tex-math">A</span> 的期望值是 <span class="tex-math">\langle A\rangle=\operatorname{Tr}(A\rho)</span>，方差 <span class="tex-math tex-display">(\Delta A)^2=\bigl\langle A-\langle A\rangle\,\mathds{1}\bigr\rangle^2=\langle A^2\rangle-\langle A\rangle^2</span> 对于另一个观测量 <span class="tex-math">B</span>，类似地有 <span class="tex-math">(\Delta B)^2</span>。通常说的不确定关系有如下形式 <span class="tex-math tex-display">(\Delta A)(\Delta B)\geqslant\frac12\bigl\lvert\langle[A,B]\rangle\bigr\rvert</span> 这种形式的不确定关系依赖于量子态的具体形式，故而存在一些理解上的问题。例如，如果系统处于 <span class="tex-math">A</span> 或 <span class="tex-math">B</span> 的某个本征态（在有限维空间中这是可能的），那么上述不等式的两端均为零，于是无法反映这个特定的量子态在测量 <span class="tex-math">A</span> 或测量 <span class="tex-math">B</span> 的时候表现出的不确定性。</p>
<p>现在不妨考虑相加形式的不确定关系，例如 <span class="tex-math tex-display">\begin{equation*}
(\Delta A)^2+(\Delta B)^2\geqslant\text{某个下限}\tag{1}
\end{equation*}</span> 在 <span class="tex-math">\mathbb{C}^2</span> 空间中，设 <span class="tex-math tex-display">A=\bm{a}\cdot\bm{\sigma},\qquad B=\bm{b}\cdot\bm{\sigma}</span> 其中 <span class="tex-math">\bm{a}</span> 和 <span class="tex-math">\bm{b}</span> 是 <span class="tex-math">\mathbb{R}^3</span> 中的单位向量。</p>
<p> 求出 (1) 式中的下限，并且给出达到该下限的时候系统的量子态。</p>
</dd>
<dt><span>问题 3</span></dt>
<dd>
<p><strong>(几何相)</strong>考虑 <span class="tex-math">\mathbb{C}^2</span> 空间中的量子态 <span class="tex-math">\lvert \psi\rangle</span>，它的密度矩阵形式是 <span class="tex-math">\psi=\lvert \psi\rangle\langle \psi\rvert</span>，可以用 Bloch 向量表示为 <span class="tex-math tex-display">\psi=\frac12(\mathds{1}+\bm{r}\cdot\bm{\sigma}),\qquad \lvert\bm{r}\rvert=1</span> 设想 <span class="tex-math">\psi</span> 经历了这样的酉演化过程（用 Bloch 向量表示）：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>初始时刻 <span class="tex-math">\psi_0=\frac12(\mathds{1}+\sigma_z)</span>，即初始时刻的 Bloch 向量是 <span class="tex-math">z</span> 轴上的单位向量，指向 Bloch 球面的北极点 <span class="tex-math">N</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>从 Bloch 球面的北极点出发，在 <span class="tex-math">xz</span> 平面内沿经线运动到 <span class="tex-math">x</span> 轴上的 <span class="tex-math">A</span> 点，此时量子态是 <span class="tex-math tex-display">\psi_A=\frac12(\mathds{1}+\sigma_x)</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>在 Bloch 球面的赤道上运动到 <span class="tex-math">y</span> 轴上的 <span class="tex-math">B</span> 点，此时量子态是 <span class="tex-math tex-display">\psi_B=\frac12(\mathds{1}+\sigma_y)</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>从 <span class="tex-math">B</span> 点沿 <span class="tex-math">yz</span> 平面中的经线回到出发地北极点 <span class="tex-math">N</span>。整个过程如下图所示。</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/quantum-mechanics/2017-fall-midterm-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<dl class="exam-list">
<dt></dt>
<dd>
<p>构造适当的哈密顿量，实现这样的演化过程。当然，在三个不同的演化过程中，哈密顿量是不同的。</p>
</dd>
<dt></dt>
<dd>
<p>计算每一段演化过程中的几何相，<span class="tex-math">\gamma_{NA}</span>，<span class="tex-math">\gamma_{AB}</span>，<span class="tex-math">\gamma_{BN}</span>。</p>
</dd>
<dt></dt>
<dd>
<p>计算整个演化过程中的几何相 <span class="tex-math">\gamma</span>。</p>
</dd>
</dl>
</dd>
<dt><span>问题 4</span></dt>
<dd>
<p><strong>(Partial transpose)</strong>考虑两个双值量子系统 A 和 B 构成的两体系统。在 <span class="tex-math">\mathbb{C}^2\otimes\mathbb{C}^2</span> 空间中，可以把两体量子纯态表示为 <span class="tex-math tex-display">\lvert \Psi\rangle=\cos\alpha\lvert 00\rangle+\sin\alpha\lvert 11\rangle</span> 设 <span class="tex-math">0&lt;\alpha&lt;\frac{\pi}{2}</span>。考虑在描述子系统 A 的空间 <span class="tex-math">\mathbb{C}^2</span> 中作转置变换（即部分转置）。</p>
<p> 部分转置变换的结果不能描述一个真正的量子态。</p>
</dd>
<dt><span>问题 5</span></dt>
<dd>
<p><strong>(No-cloning theorem)</strong>为了进行量子态的克隆，需要两个量子系统。第一个，记作 A 系统，承载着我们希望克隆的量子态 <span class="tex-math">\lvert \psi\rangle</span>，它的形式是未知的。第二个，记作 B 系统。我们可以将它的初态制备成某个 <span class="tex-math">\lvert \varphi\rangle</span>。假设描述 A 系统的 Hilbert 空间 <span class="tex-math">\mathscr{H}^A</span> 和描述 B 系统的 Hilbert 空间 <span class="tex-math">\mathscr{H}^B</span> 的维数相同，它们是同构的。</p>
<p>量子克隆过程应该满足这样的要求：对于 A 系统任意的 <span class="tex-math">\lvert \psi\rangle</span> 和 B 系统的初态 <span class="tex-math">\lvert \varphi\rangle</span>，有 <span class="tex-math tex-display">\lvert \psi\rangle\otimes\lvert \varphi\rangle\xrightarrow{\quad U\quad}\lvert \psi\rangle\otimes\lvert \psi\rangle</span> 其中 <span class="tex-math">U</span> 是 <span class="tex-math">\mathscr{H}^A\otimes\mathscr{H}^B</span> 上的酉变换。</p>
<p> 证明不可能存在上述过程。</p>
</dd>
<dt><span>问题 6</span></dt>
<dd>
<p>两个自旋为 <span class="tex-math">1/2</span> 的粒子 A 和 B 组成两体量子系统。空间 <span class="tex-math">\mathbb{C}^2\otimes\mathbb{C}^2</span> 的基向量选择为 <span class="tex-math tex-display">\lvert 00\rangle,\quad\lvert 01\rangle,\quad\lvert 10\rangle,\quad\lvert 11\rangle</span> 两体系统的初态是 <span class="tex-math tex-display">\lvert \Psi(0)\rangle=\frac12\lvert 00\rangle+\frac12\lvert 10\rangle+\frac{1}{\sqrt2}\lvert 11\rangle</span></p>
<dl class="exam-list">
<dt></dt>
<dd>
<p>在 <span class="tex-math">t=0</span> 时刻，测量 A 的力学量 <span class="tex-math">\sigma_z^A</span>，得到结果 <span class="tex-math">+1</span> 的几率是多少？在得到这个结果的前提下，测量 B 的力学量 <span class="tex-math">\sigma_x^B</span>，会得到什么结果？几率分别是多少？</p>
</dd>
<dt></dt>
<dd>
<p>对处于 <span class="tex-math">\lvert \Psi(0)\rangle</span> 的两体系统，分别测量 A 和 B 的力学量 <span class="tex-math">\sigma_z^A</span> 和 <span class="tex-math">\sigma_z^B</span>，得到相反结果的几率是多少？</p>
</dd>
<dt></dt>
<dd>
<p>现在，不考虑上述测量过程，而是让两体系统在如下哈密顿量的支配下随时间演化， <span class="tex-math tex-display">H=\frac{\hbar\omega_1}{2}\sigma_z^A+\frac{\hbar\omega_2}{2}\sigma_z^B</span> 写出 <span class="tex-math">t</span> 时刻两体系统的量子态 <span class="tex-math">\lvert \Psi(t)\rangle</span>。计算在 <span class="tex-math">t</span> 时刻的期望值 <span class="tex-math">\langle\bm{\sigma}^A\rangle</span> 和 <span class="tex-math">\langle\bm{\sigma}^B\rangle</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>
