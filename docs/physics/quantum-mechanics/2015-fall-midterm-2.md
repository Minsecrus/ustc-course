---
title: "2015 年秋季学期量子力学（A）期中试卷（石名俊班）（11 月 18 日）"
---

# 2015 年秋季学期量子力学（A）期中试卷（石名俊班）（11 月 18 日）

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2015-fall-midterm-2.pdf) · [⬇️ 下载 PDF（96 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2015-fall-midterm-2.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2015-fall-midterm-2/2015-fall-midterm-2.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2015-fall-midterm-2.pdf)

</div>

<div class="exam-body" v-pre>
<p>注意: 本次考试为开卷考试. 试卷共六题, 任选其中五题, 每题均为 20 分.</p>
<dl class="exam-list">
<dt><span>问题 1</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 和 <span class="tex-math">B</span> 是 Hilbert 空间 <span class="tex-math">\mathscr{H}</span> 上的两个算子或矩阵. 证明: 如果对于所有 <span class="tex-math">\lvert \psi\rangle\in\mathscr{H}</span>, 始终有 <span class="tex-math">\langle\psi|A|\psi\rangle=\langle\psi|B|\psi\rangle</span>, 那么 <span class="tex-math">A=B</span>.</p>
</dd>
<dt><span>问题 2</span></dt>
<dd>
<p>两个自旋为 <span class="tex-math">1/2</span> 的粒子 A 和 B 组成两体量子系统. 空间 <span class="tex-math">\mathbb{C}^2\otimes\mathbb{C}^2</span> 的基向量选择为 <span class="tex-math tex-display">\lvert 00\rangle,\quad \lvert 01\rangle,\quad \lvert 10\rangle,\quad \lvert 1\rangle\ \text{（原文如此）}</span> 这里略去了直积符号, 例如, <span class="tex-math">\lvert 00\rangle=\lvert 0\rangle\otimes\lvert 0\rangle</span>. 而 <span class="tex-math">\lvert 0\rangle</span> 和 <span class="tex-math">\lvert 1\rangle</span> 分别对应于 <span class="tex-math">\sigma_z</span> 的本征值 <span class="tex-math">+1</span> 和 <span class="tex-math">-1</span>. 两体系统的初态是 <span class="tex-math tex-display">\lvert \Psi(0)\rangle=\frac{1}{2}\lvert 00\rangle+\frac{1}{2}\lvert 10\rangle+\frac{1}{\sqrt{2}}\lvert 11\rangle</span></p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>在 <span class="tex-math">t=0</span> 时刻, 测量 A 的力学量 <span class="tex-math">\sigma_z^A</span>, 得到结果 <span class="tex-math">+1</span> 的几率是多少? 在得到这个结果的前提下, 测量 B 的力学量 <span class="tex-math">\sigma_x^B</span>, 会得到什么结果? 几率分别是多少?</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>对处于 <span class="tex-math">\lvert \Psi(0)\rangle</span> 的两体系统, 分别测量 A 和 B 的力学量 <span class="tex-math">\sigma_z^A</span> 和 <span class="tex-math">\sigma_z^B</span>, 得到相反结果的几率是多少?</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>现在, 不考虑上述测量过程, 而是让两体系统在如下哈密顿量的支配下随时间演化, <span class="tex-math tex-display">H=\frac{\hbar\omega_1}{2}\sigma_z^A+\frac{\hbar\omega_2}{2}\sigma_z^B</span> 写出 <span class="tex-math">t</span> 时刻两体系统的量子态 <span class="tex-math">\lvert \Psi(t)\rangle</span>. 计算在 <span class="tex-math">t</span> 时刻的期望值 <span class="tex-math">\langle\bm{\sigma}^A\rangle</span> 和 <span class="tex-math">\langle\bm{\sigma}^B\rangle</span>.</p>
</dd>
</dl>
</dd>
<dt><span>问题 3</span></dt>
<dd>
<p>我们知道, 条件几率是这样的: 在事件 <span class="tex-math">A</span> 出现的前提下, 事件 B 出现的几率是 <span class="tex-math tex-display">p(B|A)=\frac{p(A,B)}{p(A)}</span> 其中 <span class="tex-math">p(A)</span> 是事件 <span class="tex-math">A</span> 出现的几率, <span class="tex-math">p(A,B)</span> 是两个事件都出现的联合几率. 而我们可以在条件项里再多加一个事件 <span class="tex-math">C</span>, 于是前提条件变为 “事件 <span class="tex-math">A</span> 和事件 <span class="tex-math">C</span> 都出现”, 在这种情况下, 出现事件 <span class="tex-math">B</span> 的几率是 <span class="tex-math tex-display">p(B|A,C)=\frac{p(A,B|C)}{p(A|C)}</span> 现在考虑对自旋 <span class="tex-math">1/2</span> 粒子的测量过程. 首先制备一个 <span class="tex-math">\mathbb{C}^2</span> 上的量子态 <span class="tex-math tex-display">\lvert \psi\rangle=\alpha\lvert 0\rangle+\beta\lvert 1\rangle</span> 这里设 <span class="tex-math">\alpha</span> 和 <span class="tex-math">\beta</span> 为实数, 且 <span class="tex-math">\alpha^2+\beta^2=1</span>.</p>
<p>然后依次对 <span class="tex-math">\lvert \psi\rangle</span> 进行三次不同的测量: 在 <span class="tex-math">t_1</span> 时刻测量 <span class="tex-math">\sigma_z</span>, 在 <span class="tex-math">t_2</span> 时刻测量 <span class="tex-math">\sigma_n=\sigma_x\sin\theta+\sigma_z\cos\theta</span>, 在 <span class="tex-math">t_3</span> 时刻测量 <span class="tex-math">\sigma_x</span>. <span class="tex-math">t_1&lt;t_2&lt;t_3</span>.</p>
<p>有如下三个事件:</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">C</span>: 在第一次测量中, 观测 <span class="tex-math">\sigma_z</span> 得到结果 <span class="tex-math">+1</span>.</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">B</span>: 在第二次测量中, 观测 <span class="tex-math">\sigma_n</span> 得到结果 <span class="tex-math">+1</span>.</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">A</span>: 在第三次测量中, 观测 <span class="tex-math">\sigma_x</span> 得到结果 <span class="tex-math">+1</span>.</p>
</dd>
</dl>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>考虑这样的条件: “第一次和第三次测量的结果都是 <span class="tex-math">+1</span>”, 在此条件下, 计算第二次测量的结果是 <span class="tex-math">+1</span> 的几率, 即 <span class="tex-math tex-display">p(B|C,A)</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>是否存在这样的量子态 <span class="tex-math">\lvert ??\rangle\in\mathbb{C}^2</span>, 对某个力学量进行观测, 可以得到上述几率?</p>
</dd>
</dl>
</dd>
<dt><span>问题 4</span></dt>
<dd>
<p><strong>(No-cloning theorem)</strong> 为了进行量子态的克隆, 需要两个量子系统. 第一个, 记作 A 系统, 承载着我们希望克隆的量子态 <span class="tex-math">\lvert \psi\rangle</span>, 它的形式是未知的. 第二个, 记作 B 系统. 我们可以将它的初态制备成某个 <span class="tex-math">\lvert \varphi\rangle</span>. 假设描述 A 系统的 Hilbert 空间 <span class="tex-math">\mathscr{H}^A</span> 和描述 B 系统的 Hilbert 空间 <span class="tex-math">\mathscr{H}^B</span> 的维数相同, 它们是同构的.</p>
<p>量子克隆过程应该满足这样的要求: 对于 A 系统任意的 <span class="tex-math">\lvert \psi\rangle</span> 和 B 系统的初态 <span class="tex-math">\lvert \varphi\rangle</span>, 有 <span class="tex-math tex-display">\lvert \psi\rangle\otimes\lvert \varphi\rangle\xrightarrow{\qquad U\qquad}\lvert \psi\rangle\otimes\lvert \psi\rangle</span> 其中 <span class="tex-math">U</span> 是 <span class="tex-math">\mathscr{H}^A\otimes\mathscr{H}^B</span> 上的酉变换.</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>证明不可能存在上述过程.</p>
</dd>
</dl>
</dd>
<dt><span>问题 5</span></dt>
<dd>
<p>设 <span class="tex-math">\rho_1</span> 和 <span class="tex-math">\rho_2</span> 分别是两个 Hilbert 空间 <span class="tex-math">\mathscr{H}^A=\mathbb{C}^n</span> 和 <span class="tex-math">\mathscr{H}^B=\mathbb{C}^n</span> 中的量子态的密度矩阵. 我们来构造一个直和空间 <span class="tex-math">\mathscr{H}=\mathscr{H}^A\oplus\mathscr{H}^B</span> 上的密度矩阵 <span class="tex-math tex-display">\rho=\begin{pmatrix} \frac{1}{2}\rho_1 &amp; X\\[2pt] X^\dagger &amp; \frac{1}{2}\rho_2 \end{pmatrix}</span> 其中 <span class="tex-math">X</span> 是 <span class="tex-math">n\times n</span> 的矩阵, 添加因子 <span class="tex-math">\frac{1}{2}</span> 是为了满足条件 <span class="tex-math">\operatorname{Tr}(\rho)=1</span>. 但是, 密度矩阵应该是半正定的, 即 <span class="tex-math">\rho\geqslant 0</span>. 为了满足这个条件, <span class="tex-math">X</span> 不能是任意的.</p>
<p>现在我们考虑一个简单的情形, 设 <span class="tex-math">\rho_2</span> 是最大混合态, 即 <span class="tex-math">\rho_2=\frac{\mathds{1}}{n}</span>.</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>证明如下形式的 <span class="tex-math">\rho</span> 是半正定的. <span class="tex-math tex-display">\rho=\begin{pmatrix} \frac{1}{2}\rho_1 &amp; \frac{1}{2\sqrt{n}}\sqrt{\rho_1}\,U\\[4pt] \frac{1}{2\sqrt{n}}U^\dagger\sqrt{\rho_1} &amp; \frac{1}{2n}\mathds{1}\end{pmatrix}</span></p>
</dd>
</dl>
<p>其中的 <span class="tex-math">U</span> 是 <span class="tex-math">\mathbb{C}^n</span> 上的酉变换. 而 <span class="tex-math">\sqrt{\rho_1}</span> 可以这么理解: 因为 <span class="tex-math">\rho_1\geqslant 0</span>, 它的本征值是非负的, 记作 <span class="tex-math">\lambda_j</span>. <span class="tex-math">\rho_1</span> 的对角形式记作 <span class="tex-math">\Lambda=V\rho_1V^\dagger=\operatorname{diag}(\lambda_1,\lambda_2,\cdots,\lambda_n)</span>, 其中 <span class="tex-math">V</span> 是使得 <span class="tex-math">\rho_1</span> 对角化的 <span class="tex-math">\mathbb{C}^n</span> 上的酉变换, 容易写出 <span class="tex-math">\sqrt{\Lambda}=\operatorname{diag}(\sqrt{\lambda_1},\sqrt{\lambda_2},\cdots,\sqrt{\lambda_n})</span>, 于是 <span class="tex-math">\sqrt{\rho_1}</span> 可以表示为 <span class="tex-math">\sqrt{\rho_1}=V^\dagger\sqrt{\Lambda}V</span>.</p>
</dd>
<dt><span>问题 6</span></dt>
<dd>
<p><strong>(MZ 干涉仪)</strong> 考虑双值量子系统经过 MZ 干涉仪的过程. 其中的分束器都是 <span class="tex-math">50:50</span> 类型的, 也就是我们说的 Hadamard 变换.</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/quantum-mechanics/2015-fall-midterm-2-fig-01.svg" alt="图 1" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/physics/quantum-mechanics/2015-fall-midterm-2-fig-02.svg" alt="图 2" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/physics/quantum-mechanics/2015-fall-midterm-2-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>计算在上图描述的三个不同的过程中, 探测器 <span class="tex-math">\mathrm{D}_0</span> 和 <span class="tex-math">\mathrm{D}_1</span> 观测到粒子的几率.</p>
<dl class="exam-list">
<dt><span>–</span></dt>
<dd>
<p>左图, 类似于我们课堂上讨论过的情形, 并且在干涉仪内部的两条路径没有任何对系统的变换.</p>
</dd>
<dt><span>–</span></dt>
<dd>
<p>中图, 移去了第二个分束器 BS2.</p>
</dd>
<dt><span>–</span></dt>
<dd>
<p>右图, 保留了第二个分束器, 但是, 在上方路径上设置了挡板, 使粒子不能穿过.</p>
</dd>
</dl>
</dd>
</dl>
</dd>
</dl>
</div>
