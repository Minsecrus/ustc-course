---
title: "2015 年秋季学期量子力学（A）期中试卷（石名俊班）（11 月 15 日）"
---

# 2015 年秋季学期量子力学（A）期中试卷（石名俊班）（11 月 15 日）

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2015-fall-midterm-1.pdf) · [⬇️ 下载 PDF（103 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2015-fall-midterm-1.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2015-fall-midterm-1/2015-fall-midterm-1.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2015-fall-midterm-1.pdf)

</div>

<div class="exam-body" v-pre>
<p>注意: 本次考试为开卷考试. 试卷共六题, 任选其中五题, 每题均为 20 分.</p>
<dl class="exam-list">
<dt><span>问题 1</span></dt>
<dd>
<p><strong>(Sakurai 书第一章习题 23)</strong> 将 <span class="tex-math">\mathbb{C}^3</span> 空间的基向量记作 <span class="tex-math">\lvert 1\rangle</span>, <span class="tex-math">\lvert 2\rangle</span>, <span class="tex-math">\lvert 3\rangle</span>. 两个厄密矩阵 <span class="tex-math">A</span> 和 <span class="tex-math">B</span> 在这组基上表示为 <span class="tex-math tex-display">A=\begin{pmatrix} a &amp; 0 &amp; 0\\ 0 &amp; -a &amp; 0\\ 0 &amp; 0 &amp; -a \end{pmatrix},\qquad
B=\begin{pmatrix} b &amp; 0 &amp; 0\\ 0 &amp; 0 &amp; -ib\\ 0 &amp; ib &amp; 0 \end{pmatrix}</span> 其中 <span class="tex-math">a</span> 和 <span class="tex-math">b</span> 为实数.</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>显然 <span class="tex-math">A</span> 有简并的本征值, <span class="tex-math">B</span> 也有简并情况么?</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>证明 <span class="tex-math">[A,B]=0</span>.</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>找到一组新的基向量, 使得在这组基上 <span class="tex-math">A</span> 和 <span class="tex-math">B</span> 都是对角的.</p>
</dd>
</dl>
</dd>
<dt><span>问题 2</span></dt>
<dd>
<p><strong>(Trace distance)</strong> 两个量子态, 密度矩阵分别是 <span class="tex-math">\rho</span> 和 <span class="tex-math">\rho'</span>. 定义它们的 trace distance <span class="tex-math tex-display">D(\rho,\rho')=\frac{1}{2}\operatorname{Tr}\lvert\rho-\rho'\rvert</span> 其中 <span class="tex-math">\lvert A\rvert\equiv\sqrt{A^\dagger A}</span>. 对于 <span class="tex-math">\mathbb{C}^2</span> 空间中的量子态, 给出 <span class="tex-math">D(\rho,\rho')</span> 的具体形式.</p>
</dd>
<dt><span>问题 3</span></dt>
<dd>
<p><strong>(最短演化时间)</strong> 考虑自旋 <span class="tex-math">1/2</span> 粒子的量子态 <span class="tex-math">\lvert \psi\rangle</span>, 设 <span class="tex-math tex-display">\lvert \psi\rangle=\begin{pmatrix} \cos\frac{\theta}{2}\\[2pt] \sin\frac{\theta}{2} \end{pmatrix}</span> 我们希望让 <span class="tex-math">\lvert \psi\rangle</span> 经历酉演化过程变换到另一个量子态 <span class="tex-math">\lvert \psi'\rangle</span>, <span class="tex-math tex-display">\lvert \psi'\rangle=\begin{pmatrix} e^{-i\frac{\phi}{2}}\cos\frac{\theta}{2}\\[2pt] e^{i\frac{\phi}{2}}\sin\frac{\theta}{2} \end{pmatrix}</span> 从实验上说, 需要设定适当的磁场和演化时间来实现这个过程. 假设磁场的强度是给定的, 但是磁场的指向可以随意选择. 粒子的哈密顿量可以表示为 <span class="tex-math tex-display">H=\omega\sigma_n,\qquad \sigma_n=\bm{\sigma}\cdot\bm{n}</span> 其中 <span class="tex-math">\omega</span> 是定值, <span class="tex-math">\bm{n}</span> 是 <span class="tex-math">\mathbb{R}^3</span> 中的单位向量, 代表磁场的指向.</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>找到最佳的 <span class="tex-math">\bm{n}</span>, 使得从 <span class="tex-math">\lvert \psi\rangle</span> 到 <span class="tex-math">\lvert \psi'\rangle</span> 的演化时间最短.</p>
</dd>
</dl>
</dd>
<dt><span>问题 4</span></dt>
<dd>
<p><strong>(几何相)</strong> 考虑 <span class="tex-math">\mathbb{C}^2</span> 空间中的量子态 <span class="tex-math">\lvert \psi\rangle</span>, 它的密度矩阵形式是 <span class="tex-math">\psi=\lvert \psi\rangle\!\langle \psi\rvert</span>, 可以用 Bloch 向量表示为 <span class="tex-math tex-display">\psi=\frac{1}{2}(\mathds{1}+\bm{r}\cdot\bm{\sigma}),\qquad \lvert\bm{r}\rvert=1</span> 设想 <span class="tex-math">\psi</span> 经历了这样的酉演化过程 (用 Bloch 向量表示):</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>初始时刻 <span class="tex-math">\psi_0=\frac{1}{2}(\mathds{1}+\sigma_z)</span>, 即初始时刻的 Bloch 向量是 <span class="tex-math">z</span> 轴上的单位向量, 指向 Bloch 球面的北极点 <span class="tex-math">N</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>从 Bloch 球面的北极点出发, 在 <span class="tex-math">xz</span> 平面内沿经线运动到 <span class="tex-math">x</span> 轴上的 <span class="tex-math">A</span> 点, 此时量子态是 <span class="tex-math tex-display">\psi_A=\frac{1}{2}(\mathds{1}+\sigma_x)</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>在 Bloch 球面的赤道上运动到 <span class="tex-math">y</span> 轴上的 <span class="tex-math">B</span> 点, 此时量子态是 <span class="tex-math tex-display">\psi_B=\frac{1}{2}(\mathds{1}+\sigma_y)</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>从 <span class="tex-math">B</span> 点沿 <span class="tex-math">yz</span> 平面中的经线回到出发地北极点 <span class="tex-math">N</span>. 整个过程如下图所示.</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/quantum-mechanics/2015-fall-midterm-1-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>构造适当的哈密顿量, 实现这样的演化过程. 当然, 在三个不同的演化过程中, 哈密顿量是不同的.</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>计算每一段演化过程中的几何相, <span class="tex-math">\gamma_{NA}</span>, <span class="tex-math">\gamma_{AB}</span>, <span class="tex-math">\gamma_{BN}</span>.</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>计算整个演化过程中的几何相 <span class="tex-math">\gamma</span>.</p>
</dd>
</dl>
</dd>
<dt><span>问题 5</span></dt>
<dd>
<p><strong>(MZ 干涉仪)</strong> 我们讨论过纯态情形下的 MZ 干涉仪. 如果双值量子态系统处于混合态 <span class="tex-math">\rho</span>, 那么输入态是 <span class="tex-math">\lvert H\rangle\!\langle H\rvert\otimes\rho</span>, 其中 <span class="tex-math">\lvert H\rangle</span> 表示水平方向上的空间路径, 如图所示.</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/quantum-mechanics/2015-fall-midterm-1-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p>图中的 <span class="tex-math">U</span> 和 <span class="tex-math">V</span> 都是针对双值量子系统的量子态的酉变换, <span class="tex-math">U,V\in\mathrm{U}(2)</span>. 课堂中讨论的情形是 <span class="tex-math">V=e^{\imath\chi}</span>.</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>计算在探测器 <span class="tex-math">D_0</span> 上探测到粒子的几率 <span class="tex-math">p_0</span>.</p>
</dd>
</dl>
</dd>
<dt><span>问题 6</span></dt>
<dd>
<p><strong>(Dirac-Kirkwood 分布)</strong> 考虑某个量子系统, 它的状态用 <span class="tex-math">\mathbb{C}^N</span> 中的密度矩阵 <span class="tex-math">\rho</span> 来描述. 该量子系统有两个力学量 <span class="tex-math">A</span> 和 <span class="tex-math">B</span>, 假定它们都是非简并的, 本征分解形式是 <span class="tex-math tex-display">A=\sum_{j=1}^{N}a_j\lvert \alpha_j\rangle\!\langle \alpha_j\rvert,\qquad
B=\sum_{k=1}^{N}b_k\lvert \beta_k\rangle\!\langle \beta_k\rvert</span> 考虑相继测量, 先测量 <span class="tex-math">A</span>, 后测量 <span class="tex-math">B</span>, 它们是一个测量序列中的两次测量. 事件 “先得到结果 <span class="tex-math">a_j</span>, 然后得到结果 <span class="tex-math">b_k</span>” 的几率可以表示为 <span class="tex-math tex-display">\begin{equation}
p(a_j,b_k)=p(a_j)p(b_k|a_j)\tag{1}
\end{equation}</span> 其中 <span class="tex-math">p(a_j)</span> 是测量 <span class="tex-math">A</span> 得到结果 <span class="tex-math">a_j</span> 的几率, <span class="tex-math">p(a_j)=\langle\alpha_j|\rho|\alpha_j\rangle</span>; <span class="tex-math">p(b_k|a_j)</span> 是条件几率, 在得到结果 <span class="tex-math">a_j</span> 的前提下继续测量 <span class="tex-math">B</span> 并得到结果 <span class="tex-math">b_k</span> 的几率, 显然, <span class="tex-math">p(b_k|a_j)=\lvert\langle\alpha_j|\beta_k\rangle\rvert^2</span>. 联合几率 <span class="tex-math">p(a_j,b_k)</span> 可以写为 <span class="tex-math tex-display">\begin{equation}
p(a_j,b_k)=\operatorname{Tr}(\Pi_k^B\Pi_j^A\rho\,\Pi_j^A\Pi_k^B)=\operatorname{Tr}(\rho\,\Pi_j^A\Pi_k^B\Pi_j^A)\tag{2}
\end{equation}</span> 其中 <span class="tex-math">\Pi_j^A=\lvert \alpha_j\rangle\!\langle \alpha_j\rvert</span>, <span class="tex-math">\Pi_k^B=\lvert \beta_k\rangle\!\langle \beta_k\rvert</span> 是投影算子.</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>证明联合几率的两个表达式 (1) 和 (2) 是等价的.</p>
</dd>
</dl>
<p>上面的 <span class="tex-math">p(a_j,b_k)</span> 是我们熟悉的形式. Dirac 和 Kirkwood (DK) 又定义了另一种形式的 “几率”, 记作 <span class="tex-math">q(a_j,b_k)</span>, <span class="tex-math tex-display">\begin{equation}
q(a_j,b_k)=\operatorname{Tr}(\rho\,\Pi_j^A\Pi_k^B)\tag{3}
\end{equation}</span> 由于 <span class="tex-math">\Pi_j^A\Pi_k^B</span> 不是厄密算子 (除非 <span class="tex-math">A</span> 和 <span class="tex-math">B</span> 彼此对易), 一般情况下, <span class="tex-math">q(a_j,b_k)</span> 可能是一个复数, 因而不是通常意义上的几率. 虽然如此, 我们还是保留 “几率” 这个称呼. 近年来对 DK 几率有了进一步的研究并揭示了新的意义.</p>
<p>我们关注的问题是, 用 DK 几率表示密度矩阵. 如果选择 <span class="tex-math">B</span> 表象, 密度矩阵的矩阵元是 <span class="tex-math">\langle\beta_m|\rho|\beta_n\rangle</span>, 这是我们熟悉的. 现在希望看到通常的密度矩阵的矩阵元与 DK 几率之间的联系.</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>用 <span class="tex-math">q(a_j,b_k)</span> 表示 <span class="tex-math">\langle\beta_m|\rho|\beta_n\rangle</span>.</p>
</dd>
</dl>
</dd>
</dl>
</div>
