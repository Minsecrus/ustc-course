---
title: "2023 年秋季学期量子力学（A）期末试卷（石名俊班）"
---

# 2023 年秋季学期量子力学（A）期末试卷（石名俊班）

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2023-fall-final-smj.pdf) · [⬇️ 下载 PDF（82 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2023-fall-final-smj.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2023-fall-final-smj/2023-fall-final-smj.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2023-fall-final-smj.pdf)

</div>

<div class="exam-body" v-pre>
<p>本次考试为开卷考试。试卷共六题，任选五题，每题均为 20 分。</p>
<dl class="exam-list">
<dt><span>问题 1</span></dt>
<dd>
<p>我们遇到过如下变换:</p>
<p>平移变换 <span class="tex-math">T(\mathbf{d})</span>, 其中向量 <span class="tex-math">\mathbf{d}\in\mathbb{R}^3</span> 表示了空间位置平移的大小和方向.</p>
<p>旋转变换 <span class="tex-math">D(\mathbf{n},\phi)</span>, 即绕方向 <span class="tex-math">\mathbf{n}</span> 旋转角度 <span class="tex-math">\phi</span>.</p>
<p>空间反射 <span class="tex-math">\Pi</span>, 它改变了位置算子 <span class="tex-math">\mathbf{R}</span> 和动量算子 <span class="tex-math">\mathbf{P}</span> 的方向.</p>
<p>说明下面的变换是否对易.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">T(\mathbf{d})</span> 和 <span class="tex-math">T(\mathbf{d}')</span>, 其中 <span class="tex-math">\mathbf{d}</span> 和 <span class="tex-math">\mathbf{d}'</span> 方向不同.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">D(\mathbf{n},\phi)</span> 和 <span class="tex-math">D(\mathbf{n}',\phi')</span>, 其中 <span class="tex-math">\mathbf{n}</span> 和 <span class="tex-math">\mathbf{n}'</span> 方向不同.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">T(\mathbf{d})</span> 和 <span class="tex-math">\Pi</span>.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">D(\mathbf{n},\phi)</span> 和 <span class="tex-math">\Pi</span>.</p>
</dd>
</dl>
</dd>
<dt><span>问题 2</span></dt>
<dd>
<p>在考虑原子的电四极矩的时候, 需要计算 <span class="tex-math">X^2</span>, <span class="tex-math">Y^2</span> 或 <span class="tex-math">Z^2</span> 的矩阵元, 例如 <span class="tex-math">Z^2</span> 在 <span class="tex-math">s</span> 态和 <span class="tex-math">d</span> 态之间的矩阵元: <span class="tex-math tex-display">I\equiv\langle l'=0,m'=0|Z^2|l=2,m=0\rangle</span> 假设 <span class="tex-math">I</span> 是已知的, 用它表示 <span class="tex-math tex-display">\langle l'=0,m'=0|X^2|l=2,m\rangle</span> 这里需要考虑 <span class="tex-math">m=\pm2,\ \pm1,\ 0</span> 五种情况.</p>
</dd>
<dt><span>问题 3</span></dt>
<dd>
<p>考虑粒子的一维运动, 位置算子为 <span class="tex-math">X</span>, 动量算子为 <span class="tex-math">P</span>. 对于酉变换 <span class="tex-math tex-display">U(\lambda)=\exp\left\{\mathrm{i}\lambda\,\frac{XP+PX}{2\hbar}\right\},\qquad \lambda\in\mathbb{R}</span> 位置和动量分别变为 <span class="tex-math tex-display">\tilde{X}(\lambda)=U(\lambda)XU^{\dagger}(\lambda),\qquad \tilde{P}(\lambda)=U(\lambda)PU^{\dagger}(\lambda)</span> 证明 <span class="tex-math tex-display">\frac{\mathrm{d}\tilde{X}(\lambda)}{\mathrm{d}\lambda}=\tilde{X}(\lambda),\qquad \frac{\mathrm{d}\tilde{P}(\lambda)}{\mathrm{d}\lambda}=\tilde{P}(\lambda)</span> 并给出 <span class="tex-math">\tilde{X}(\lambda)</span> 和 <span class="tex-math">\tilde{P}(\lambda)</span> 的具体形式. 初条件可以设为 <span class="tex-math">\tilde{X}(0)=X</span>, <span class="tex-math">\tilde{P}(0)=P</span>.</p>
</dd>
<dt><span>问题 4</span></dt>
<dd>
<p>将氢原子置于方向垂直的匀强电场和匀强磁场中. <span class="tex-math tex-display">\pmb{\mathscr{E}}=\mathscr{E}_0\mathbf{e}_x,\qquad \mathbf{B}=B_0\mathbf{e}_z</span> 将外场带来的影响视为微扰, 不考虑电子的自旋以及精细结构, 在一级近似下计算第一激发态 <span class="tex-math">(n=2)</span> 的能级.</p>
<p>可能用到的函数和积分:</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">R_{2s}</span> 是 <span class="tex-math">2s</span> 态的径向波函数, <span class="tex-math">R_{2p}</span> 是 <span class="tex-math">2p</span> 态的径向波函数. <span class="tex-math tex-display">\int_0^{\infty}r^3R_{2s}(r)R_{2p}(r)\,\mathrm{d}r=-3\sqrt{3}\,a_0</span> 这里 <span class="tex-math">a_0=\frac{\hbar^2}{Me^2}</span> 是 Bohr 半径, <span class="tex-math">M</span> 表示电子的质量, <span class="tex-math">e^2=\frac{q^2}{4\pi\epsilon_0}</span>, 其中 <span class="tex-math">q&lt;0</span> 为电子电量.</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>球谐函数 <span class="tex-math tex-display">Y_0^0=\frac{1}{\sqrt{4\pi}},\qquad Y_1^{\pm1}=\mp\sqrt{\frac{3}{8\pi}}\sin\theta\,\mathrm{e}^{\pm\mathrm{i}\phi},\qquad Y_1^0=\sqrt{\frac{3}{4\pi}}\cos\theta</span></p>
</dd>
</dl>
</dd>
<dt><span>问题 5</span></dt>
<dd>
<p>先考虑一维经典谐振子, 质量为 <span class="tex-math">m</span>, 角频率为 <span class="tex-math">\omega</span>, 在 <span class="tex-math">t&lt;0</span> 时静止. 在 <span class="tex-math">t=0</span> 时对粒子施加一个冲力 <span class="tex-math">F(t)=\gamma\delta(t)</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>给出 <span class="tex-math">t&gt;0</span> 时振子的位置和动量.</p>
</dd>
</dl>
<p>在量子情形下考虑这个问题. 设 <span class="tex-math">t&lt;0</span> 时量子谐振子处于基态 <span class="tex-math">|0\rangle</span>, <span class="tex-math">t=0</span> 时受到外力 <span class="tex-math">F(t)=\gamma\delta(t)</span> 的作用.</p>
<dl class="exam-list">
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">t=0</span> 时, 粒子受到外力作用后, 它的量子态是什么形式?</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求出 <span class="tex-math">t&gt;0</span> 时粒子的量子态.</p>
</dd>
</dl>
</dd>
<dt><span>问题 6</span></dt>
<dd>
<p>为了考察电子的反常磁矩, 我们来分析电子在匀强磁场中的运动. 电子的质量记作 <span class="tex-math">M</span>, 带电量为 <span class="tex-math">q&lt;0</span>. 匀强磁场沿 <span class="tex-math">z</span> 方向, 即 <span class="tex-math">\mathbf{B}=B\mathbf{e}_z</span>. 电子的 Hamilton 量为 <span class="tex-math tex-display">H=\frac{1}{2M}(\mathbf{P}-q\mathbf{A})^2-\bm{\mu}\cdot\mathbf{B}</span> 矢量势 <span class="tex-math">\mathbf{A}</span> 选择为对称形式, <span class="tex-math">\mathbf{A}=\frac{1}{2}\mathbf{B}\times\mathbf{R}</span>. <span class="tex-math">\bm{\mu}</span> 是电子的磁矩, <span class="tex-math">\bm{\mu}=\gamma\mathbf{S}</span>. 其中旋磁比 <span class="tex-math">\gamma</span> 为 <span class="tex-math tex-display">\gamma=(1+a)\frac{q}{M}</span> 这里 <span class="tex-math">a</span> 是电子磁矩的反常量. 若 <span class="tex-math">a=0</span>, 则是我们通常遇到的情形.</p>
<p>电子的速度算子为 <span class="tex-math tex-display">\mathbf{V}=\frac{\mathbf{P}-q\mathbf{A}}{M}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>验证下面的对易关系: <span class="tex-math tex-display">[V_x,H]=\mathrm{i}\hbar\omega V_y,\qquad [V_y,H]=-\mathrm{i}\hbar\omega V_x,\qquad [V_z,H]=0</span> 其中 <span class="tex-math">\omega=\frac{qB}{M}</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>考虑下面三个期望值 <span class="tex-math tex-display">C_1(t)=\langle S_zV_z\rangle,\qquad C_2(t)=\langle S_xV_x+S_yV_y\rangle,\qquad C_3(t)=\langle S_xV_y-S_yV_x\rangle</span> 写出 <span class="tex-math">C_1(t)</span>, <span class="tex-math">C_2(t)</span> 和 <span class="tex-math">C_3(t)</span> 的时间演化方程.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求出 <span class="tex-math">t</span> 时刻 <span class="tex-math">\mathbf{S}\cdot\mathbf{V}</span> 的期望值.</p>
</dd>
</dl>
</dd>
</dl>
</div>
