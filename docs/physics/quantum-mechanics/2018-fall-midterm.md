---
title: "2018 年秋季学期量子力学（A）期中试卷（石名俊班）"
---

# 2018 年秋季学期量子力学（A）期中试卷（石名俊班）

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2018-fall-midterm.pdf) · [⬇️ 下载 PDF（78 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2018-fall-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2018-fall-midterm/2018-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2018-fall-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<p>注意：本次考试为开卷考试。试卷共六题，任选其中五题，每题均为 20 分。</p>
<dl class="exam-list">
<dt><span>问题 1</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{C}^n</span> 空间上的酉变换可以表示为 <span class="tex-math">U = A + iB</span>，其中 <span class="tex-math">A</span> 和 <span class="tex-math">B</span> 是厄密矩阵.</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>证明 <span class="tex-math">A^2 + B^2 = \mathds{1}</span>，并且 <span class="tex-math">[A, B] = 0</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>酉变换又可以写为 <span class="tex-math">U = e^{iH}</span>，其中 <span class="tex-math">H</span> 是厄密矩阵. 分析 <span class="tex-math">H</span> 和 <span class="tex-math">A</span>，<span class="tex-math">B</span> 之间的联系.</p>
</dd>
</dl>
</dd>
<dt><span>问题 2</span></dt>
<dd>
<p>考虑 <span class="tex-math">\mathbb{C}^n</span> 中的纯态 <span class="tex-math">|\psi\rangle</span>. 在力学量 <span class="tex-math">A</span> 的表象中，<span class="tex-math">|\psi\rangle</span> 可以表示为 <span class="tex-math tex-display">|\psi\rangle = \sum_{i=1}^{n} c_j\,|\alpha_j\rangle\,,\qquad c_j = \langle\alpha_j|\psi\rangle\,,\qquad \sum_{j=1}^{n} |c_j|^2 = 1</span> 其中 <span class="tex-math">|\alpha_j\rangle</span> 是 <span class="tex-math">A</span> 的本征态，相应的本征值为 <span class="tex-math">a_j</span>.</p>
<p>现在希望通过实验观测确定 <span class="tex-math">|\psi\rangle</span> 的具体形式，即各个系数 <span class="tex-math">c_j</span>. 由于 <span class="tex-math">c_j = |c_j|e^{i\phi_j}</span>，因此有待确定的实参数有 <span class="tex-math">2n</span> 个. 但是，考虑归一化条件，并且允许整体相位上的差异，就只需要确定 <span class="tex-math">2n-2</span> 个实参数. 其中 <span class="tex-math">|c_j|</span> 容易得到，因为 <span class="tex-math tex-display">|c_j|^2 = \text{测量结果为 $a_j$ 的几率}</span> 而几率需要无穷多个样本才能体现，所以，暂且假设有无穷多个处于相同状态 <span class="tex-math">|\psi\rangle</span> 的量子系统.</p>
<p>显然，测量力学量 <span class="tex-math">A</span> 无法得到各个幅角 <span class="tex-math">\phi_j</span> 的值，于是考虑另外一个力学量 <span class="tex-math">B</span>，当然，<span class="tex-math">A</span> 和 <span class="tex-math">B</span> 是不对易的.</p>
<p>说明如何通过对 <span class="tex-math">A</span> 和 <span class="tex-math">B</span> 的测量确定未知的量子态 <span class="tex-math">|\psi\rangle</span>.</p>
</dd>
<dt><span>问题 3</span></dt>
<dd>
<p>在上题中，假设可以有无穷多个处于相同状态的量子系统，从操作意义上说，相当于可以对未知量子态进行克隆. 为了进行量子态的克隆，需要两个量子系统. 第一个，记作 A 系统，承载着我们希望克隆的量子态 <span class="tex-math">|\psi\rangle</span>，它的形式是未知的. 第二个，记作 B 系统. 我们可以将它的初态制备成某个 <span class="tex-math">|\varphi\rangle</span>. 假设描述 A 系统的 Hilbert 空间 <span class="tex-math">\mathscr{H}^A</span> 和描述 B 系统的 Hilbert 空间 <span class="tex-math">\mathscr{H}^B</span> 的维数相同，它们是同构的.</p>
<p>量子克隆过程应该满足这样的要求：对于 A 系统任意的 <span class="tex-math">|\psi\rangle</span> 和 B 系统的初态 <span class="tex-math">|\varphi\rangle</span>，有 <span class="tex-math tex-display">|\psi\rangle \otimes |\varphi\rangle \xrightarrow{\quad U\quad} |\psi\rangle \otimes |\psi\rangle</span> 其中 <span class="tex-math">U</span> 是 <span class="tex-math">\mathscr{H}^A \otimes \mathscr{H}^B</span> 上的酉变换.</p>
<p>根据变换的线性性，证明不可能存在上述过程.</p>
</dd>
<dt><span>问题 4</span></dt>
<dd>
<p>考虑两个双值量子系统 A 和 B 构成的两体系统，描述它们 Hilbert 空间分别是 <span class="tex-math">\mathscr{H}^A = \mathbb{C}^2</span> 和 <span class="tex-math">\mathscr{H}^B = \mathbb{C}^2</span>. 在 <span class="tex-math">\mathscr{H}^A \otimes \mathscr{H}^B</span> 空间中，可以把两体量子纯态表示为 <span class="tex-math tex-display">|\Psi\rangle = \cos\alpha\,|00\rangle + \sin\alpha\,|11\rangle</span> 相应的密度矩阵记作 <span class="tex-math">\Psi = |\Psi\rangle\langle\Psi|</span>. 考虑 <span class="tex-math">0 &lt; \alpha &lt; \frac{\pi}{2}</span> 的情形.</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>说明部分转置后的结果 <span class="tex-math">\Psi^{T_A}</span> 不是真正的量子态.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>对 A 系统测量 <span class="tex-math">\sigma_x</span>，并且对测量结果不作选择. 写出测量后的量子态 <span class="tex-math">\rho</span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>对 <span class="tex-math">\rho</span> 作部分转置 <span class="tex-math">T_A</span>，其结果 <span class="tex-math">\rho^{T_A}</span> 符合密度矩阵的要求吗？</p>
</dd>
</dl>
</dd>
<dt><span>问题 5</span></dt>
<dd>
<p>量子态 <span class="tex-math">\rho</span> 的 von Neumann 熵定义为 <span class="tex-math tex-display">S(\rho) = -\sum_i \lambda_i \log\lambda_i</span> 其中 <span class="tex-math">\lambda_i</span> 是 <span class="tex-math">\rho</span> 的本征值.</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>对处于量子态 <span class="tex-math">\rho</span> 的量子系统测量力学量 <span class="tex-math">A</span>，对测量结果不作选择，测量后的量子态记作 <span class="tex-math">\rho'</span>. 给出熵 <span class="tex-math">S(\rho')</span> 的表达式，比较 <span class="tex-math">S(\rho)</span> 和 <span class="tex-math">S(\rho')</span> 的大小.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>举一个例子说明，在量子态的一般演化过程中，<span class="tex-math">\rho \longrightarrow \rho'</span>，熵可以减小，即 <span class="tex-math">S(\rho) &gt; S(\rho')</span>.</p>
</dd>
</dl>
</dd>
<dt><span>问题 6</span></dt>
<dd>
<p>两个自旋为 <span class="tex-math">1/2</span> 的粒子 A 和 B 组成两体量子系统. 在空间 <span class="tex-math">\mathbb{C}^2 \otimes \mathbb{C}^2</span> 中两体系统的初态是 <span class="tex-math tex-display">|\Psi(0)\rangle = \frac{1}{2}\,|00\rangle + \frac{1}{2}\,|10\rangle + \frac{1}{\sqrt{2}}\,|11\rangle</span> 让两体系统在如下哈密顿量的支配下随时间演化， <span class="tex-math tex-display">H = \frac{\hbar\omega_1}{2}\sigma_z^A + \frac{\hbar\omega_2}{2}\sigma_z^B</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>写出 <span class="tex-math">t</span> 时刻两体系统的量子态 <span class="tex-math">|\Psi(t)\rangle</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>计算在 <span class="tex-math">t</span> 时刻的期望值 <span class="tex-math">\langle\bm{\sigma}^A\rangle</span> 和 <span class="tex-math">\langle\bm{\sigma}^B\rangle</span>.</p>
</dd>
</dl>
</dd>
</dl>
</div>
