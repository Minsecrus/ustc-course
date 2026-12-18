---
title: "2014 年秋季学期量子力学（A）期末试卷（石名俊班）"
---

# 2014 年秋季学期量子力学（A）期末试卷（石名俊班）

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2014-fall-final.pdf) · [⬇️ 下载 PDF（107 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2014-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2014-fall-final/2014-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2014-fall-final.pdf)

</div>

<div class="exam-body" v-pre>
<p>注意：本次考试为开卷考试。试卷共六题，任选其中五题，每题均为 20 分。</p>
<dl class="exam-list">
<dt><span>问题 1</span></dt>
<dd>
<p>一维运动的 Hamilton 量为 <span class="tex-math">H=\frac{P^2}{2m}+V(X)</span>. 将 <span class="tex-math">H</span> 的本征态记作 <span class="tex-math">|\varphi_n\rangle</span>, 即 <span class="tex-math">H|\varphi_n\rangle=E_n|\varphi_n\rangle</span>.</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>证明如下关系: <span class="tex-math tex-display">\langle\varphi_n|P|\varphi_{n'}\rangle=\alpha\langle\varphi_n|X|\varphi_{n'}\rangle,</span> 其中 <span class="tex-math">\alpha</span> 是某个依赖于能级差 <span class="tex-math">E_{n'}-E_n</span> 的数. 求出 <span class="tex-math">\alpha</span>.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>进一步证明如下结果: <span class="tex-math tex-display">\sum_{n'}(E_n-E_{n'})^2\bigl|\langle\varphi_n|X|\varphi_{n'}\rangle\bigr|^2=\frac{\hbar^2}{m^2}\langle\varphi_n|P^2|\varphi_n\rangle.</span></p>
</dd>
</dl>
</dd>
<dt><span>问题 2</span></dt>
<dd>
<p>角动量 <span class="tex-math">J^2</span> 和 <span class="tex-math">J_z</span> 的共同本征向量记作 <span class="tex-math">|j,m\rangle</span>, <span class="tex-math tex-display">J^2\left|j,m\right\rangle=\hbar^2j(j+1)\left|j,m\right\rangle,\qquad J_z\left|j,m\right\rangle=\hbar m\left|j,m\right\rangle.</span></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>对于某个 <span class="tex-math">|j,m\rangle</span>, 计算 <span class="tex-math tex-display">(\Delta J_x)^2+(\Delta J_y)^2+(\Delta J_z)^2.</span> 这里, <span class="tex-math">(\Delta J_x)^2=\langle J_x^2\rangle-\langle J_x\rangle^2</span> 等等.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>当 <span class="tex-math">m</span> 等于多少时, 上式有最小值? 最小值是多少?</p>
</dd>
</dl>
</dd>
<dt><span>问题 3</span></dt>
<dd>
<p>考虑一维运动情形中的与空间位置有关的线性项.</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>设质量为 <span class="tex-math">m</span> 的粒子的一维运动的势能是 <span class="tex-math">V(x)=-fx</span>, 其中 <span class="tex-math">f</span> 是正的实常数. 这就像是重力场中的运动. Hamilton 量是 <span class="tex-math tex-display">\begin{equation}
H=\frac{P^2}{2m}-fX. \tag{1}
\end{equation}</span> 求解 (1) 式的哈密顿量的本征态.</p>
<p><strong>注</strong> <span>可以选择你认为合适的表象表示这个本征态. 另外, 我们并不要求解出能量的本征值. 实际上, 为了确定能量的本征值, 我们需要用到特殊函数 (Bessel 函数和 Airy 函数), 这里不需要对此进行分析.</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>一维谐振子有 Hamilton 量 <span class="tex-math tex-display">H_0=\frac{P^2}{2m}+\frac12m\omega^2X^2.</span> 定义升降算子 <span class="tex-math tex-display">a=\frac{1}{\sqrt2}\biggl(\sqrt{\frac{m\omega}{\hbar}}X+i\frac{1}{\sqrt{m\hbar\,\omega}}P\biggr),\qquad
a^\dagger=\frac{1}{\sqrt2}\biggl(\sqrt{\frac{m\omega}{\hbar}}X-i\frac{1}{\sqrt{m\hbar\,\omega}}P\biggr).</span> 设想谐振子带有电荷 <span class="tex-math">q</span>, 并且将这样一个谐振子放在随时间变化的电场中. 电场的方向与 <span class="tex-math">x</span> 轴平行, 其大小记作 <span class="tex-math">\mathscr{E}(t)</span>. 为此我们需要在哈密顿量中添加另外的含时的势能项 <span class="tex-math">W(t)=-q\mathscr{E}(t)X</span>, 从而系统的 Hamilton 量变为 <span class="tex-math tex-display">\begin{equation}
H(t)=H_0+W(t)=H_0-q\mathscr{E}(t)X. \tag{2}
\end{equation}</span> 相应的 (含时的) 薛定谔方程的解记作 <span class="tex-math">|\psi(t)\rangle</span>.</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>用升降算子表示 (2) 式的 Hamilton 量 <span class="tex-math">H(t)</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>定义函数 <span class="tex-math tex-display">\alpha(t)=\langle\psi(t)|a|\psi(t)\rangle.</span> 证明 <span class="tex-math">\alpha(t)</span> 满足如下关系 <span class="tex-math tex-display">\frac{d}{dt}\alpha(t)=-i\omega\alpha(t)+i\lambda(t),</span> 其中 <span class="tex-math">\lambda(t)</span> 为 <span class="tex-math tex-display">\lambda(t)=\frac{q}{\sqrt{2m\hbar\,\omega}}\mathscr{E}(t).</span></p>
</dd>
</dl>
</dd>
</dl>
</dd>
<dt><span>问题 4</span></dt>
<dd>
<p>某个无自旋的量子系统的 Hamilton 量为 <span class="tex-math">H</span>, 具有旋转对称性. 轨道角动量为 <span class="tex-math">\bm{L}=\bm{R}\times\bm{P}</span>, 这里 <span class="tex-math">\bm{R}=(X,Y,Z)</span> 是空间位置算子, <span class="tex-math">\bm{P}=(P_x,P_y,P_z)</span> 是动量算子. <span class="tex-math">\bm{L}</span> 在 <span class="tex-math">z</span> 方向上的分量记作 <span class="tex-math">L_z</span>. 选择彼此对易的力学量集合为 <span class="tex-math">(H,L^2,L_z)</span>, 其中 <span class="tex-math">L^2=\bm{L}\cdot\bm{L}</span>. 这三个力学量的共同本征态记作 <span class="tex-math">|n,\ell,m\rangle</span>. <span class="tex-math tex-display">\begin{gather*}
H\left|n,\ell,m\right\rangle=E_n\left|n,\ell,m\right\rangle,\\
L^2\left|n,\ell,m\right\rangle=\hbar^2\ell(\ell+1)\left|n,\ell,m\right\rangle,\qquad L_z\left|n,\ell,m\right\rangle=\hbar m\left|n,\ell,m\right\rangle.
\end{gather*}</span> 绕 <span class="tex-math">z</span> 轴的选择变换可以表示为 <span class="tex-math tex-display">U(\phi)=e^{-i\phi L_z/\hbar},</span> 其中 <span class="tex-math">\phi</span> 是旋转的角度. 对于任意某个力学量 <span class="tex-math">A</span>, 我们用 <span class="tex-math">\tilde{A}</span> 表示选择变换后的形式, 即 <span class="tex-math tex-display">\tilde{A}=U(\phi)AU^\dagger(\phi)</span></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>令 <span class="tex-math">L_\pm=L_x\pm iL_y</span>. 计算 <span class="tex-math">\tilde{L}_+\left|n,\ell,m\right\rangle</span>, 并证明 <span class="tex-math">L_\pm</span> 正比于 <span class="tex-math">\tilde{L}_\pm</span>, 即, 二者只是相差某个常数因子, 给出这个常数因子的具体形式.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>计算对易子 <span class="tex-math">[X\pm iY,L_z]</span> 和 <span class="tex-math">[Z,L_z]</span>. 证明 <span class="tex-math">(X\pm iY)\left|n,\ell,m\right\rangle</span> 和 <span class="tex-math">Z\left|n,\ell,m\right\rangle</span> 都是 <span class="tex-math">L_z</span> 的本征向量, 并计算相应的本征值.</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>某个力学量 <span class="tex-math">A</span> 的矩阵元可以表示为 <span class="tex-math">\langle n',\ell',m'|A|n,\ell,m\rangle</span>. 用 <span class="tex-math">X\pm iY</span> 和 <span class="tex-math">Z</span> 的矩阵元表示 <span class="tex-math">\tilde{X}\pm i\tilde{Y}</span> 和 <span class="tex-math">\tilde{Z}</span> 的矩阵元.</p>
</dd>
</dl>
</dd>
<dt><span>问题 5</span></dt>
<dd>
<p>考虑一个具有角动量 <span class="tex-math">\bm{J}</span> 的量子系统, 并且角动量量子数 <span class="tex-math">j=1</span>. 描述这个量子系统的 Hilbert 空间的基向量选择为 <span class="tex-math">J_z</span> 的本征向量, 记作 <span class="tex-math">|m\rangle</span>, <span class="tex-math">m=+1,0,-1</span>. 设系统的 Hamilton 量是 <span class="tex-math tex-display">H_0=aJ_z+\frac{b}{\hbar}J_z^2,</span> 其中 <span class="tex-math">a</span> 和 <span class="tex-math">b</span> 均为正的实常数.</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>求该系统的能级. 在什么条件下出现能级的简并?</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>引入匀强磁场 <span class="tex-math">\bm{B}</span>, 磁场的指向为 <span class="tex-math">\bm{n}</span>, <span class="tex-math tex-display">\bm{n}=(\sin\theta\cos\phi,\ \sin\theta\sin\phi,\ \cos\theta).</span> 在 <span class="tex-math">\bm{n}</span> 方向上角动量的分量为 <span class="tex-math">J_n=\bm{n}\cdot\bm{J}</span>.</p>
<p>磁场的引入使得系统的 Hamilton 量多了一项 <span class="tex-math">W=\omega_0J_n</span>, 其中 <span class="tex-math">\omega_0=-\gamma|\bm{B}|</span>, 而 <span class="tex-math">\gamma</span> 是旋磁比, 设为负值, <span class="tex-math">\omega_0</span> 则是在磁场 <span class="tex-math">\bm{B}</span> 中的 Larmor 频率. 在 <span class="tex-math">H_0</span> 的本征向量上写出 <span class="tex-math">W</span> 的矩阵形式.</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>设 <span class="tex-math">b=a</span>, 且 <span class="tex-math">\omega_0\ll a</span>, 计算系统各个能级的一级修正 (即精确到 <span class="tex-math">\omega_0</span> 的一次项), 以及系统的基态量子态的一级修正.</p>
</dd>
</dl>
</dd>
<dt><span>问题 6</span></dt>
<dd>
<p>考虑对自旋 <span class="tex-math">1/2</span> 粒子的两个相继的测量过程. 系统 <span class="tex-math">Q</span> 的初态记作 <span class="tex-math">\rho</span>, 测量仪器 <span class="tex-math">M</span> 设为另一个自旋 <span class="tex-math">1/2</span> 的粒子, 初态是 <span class="tex-math">\varphi=|x{+}\rangle\langle x{+}|</span>, 这里 <span class="tex-math">|x{+}\rangle</span> 是 <span class="tex-math">\sigma_x</span> 的本征值为 <span class="tex-math">+1</span> 的本征态.</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>在第一个阶段中, 系统和仪器随时间的演化由酉变换 <span class="tex-math">U_1(t)</span> 决定, <span class="tex-math tex-display">U_1(t)=e^{igt\,\sigma_z\otimes\sigma_y},</span> 这里直积的次序是系统 <span class="tex-math">\otimes</span> 仪器, <span class="tex-math">g</span> 是常数, 表示系统和仪器之间的耦合强度. 在某个时刻 <span class="tex-math">t</span>, 对仪器进行投影测量, 测量算子是 <span class="tex-math">\Pi_0^M=|0\rangle\langle0|</span> 和 <span class="tex-math">\Pi_1^M=|1\rangle\langle1|</span>, 其中 <span class="tex-math">|0\rangle</span> 和 <span class="tex-math">|1\rangle</span> 分别是 <span class="tex-math">\sigma_z</span> 的本征值为 <span class="tex-math">+1</span> 和 <span class="tex-math">-1</span> 的本征态. 从对仪器的观测来说, 我们可以得到两个结果 <span class="tex-math">\sigma_z^M=+1</span> 和 <span class="tex-math">\sigma_z^M=-1</span> 出现的几率. 从系统的演化过程来说, 系统的量子态从初态 <span class="tex-math">\rho</span> 变化为另一个量子态 <span class="tex-math">\rho'</span>.</p>
<p>给出系统从 <span class="tex-math">\rho</span> 到 <span class="tex-math">\rho'</span> 的演化过程的操作算子 (即 Kraus 算子).</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>在相继的第二个测量过程中, 我们要对处于 <span class="tex-math">\rho'</span> 的系统 <span class="tex-math">Q</span> 进行严格测量, 测量对象是 <span class="tex-math">\sigma_x</span>. 为此, 我们应该再引入另一个测量仪器, 再建立系统和这个测量仪器之间的相互作用, 然后选择恰当的时刻对仪器进行观测, 如此等等. 不过, 为了叙述简便, 我们只是简单地说, 用投影算子 <span class="tex-math">\Pi_+^Q=|x{+}\rangle\langle x{+}|</span> 和 <span class="tex-math">\Pi_-^Q=|x{-}\rangle\langle x{-}|</span> 作用于 <span class="tex-math">\rho'</span>. 如果对测量结果不作选择, 那么就得到测量后的量子态 <span class="tex-math">\rho''</span>.</p>
<p>写出系统从初态 <span class="tex-math">\rho</span> 到末态 <span class="tex-math">\rho''</span> 的演化过程的操作算子.</p>
</dd>
</dl>
</dd>
</dl>
</div>
