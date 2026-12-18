---
title: "2021 年春季学期热力学与统计物理（A）期末试卷"
---

# 2021 年春季学期热力学与统计物理（A）期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/physics/thermodynamics-statistical-physics/2021-spring-final-answers) / [试题+答案](/physics/thermodynamics-statistical-physics/2021-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/pdf/2021-spring-final.pdf) · [⬇️ 下载 PDF（87 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermodynamics-statistical-physics/pdf/2021-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/latex/2021-spring-final/2021-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2021-spring-final.pdf)

</div>

<div class="exam-body" v-pre>
<p>【答题中可能用到的数学关系和物理常数： <span class="tex-math tex-display">\begin{gather*}
\int_0^{\infty}x^2e^{-x^2}dx=\frac{\sqrt{\pi}}{4}\,;\qquad\int_0^{\infty}e^{-x^2}dx=\frac{\sqrt{\pi}}{2}\,;\\
\int x^ne^{-x}dx=-\sum_{m=0}^{n}\frac{n!x^{n-m}}{(n-m)!}e^{-x}=-[x^n+nx^{n-1}+\cdots+n(n-1)\cdots2x+n!]e^{-x};\\
\int_0^{\infty}\frac{x^{p-1}}{e^x-1}dx=\Gamma(p)\zeta(p);\qquad\int_0^{\infty}\frac{x^{p-1}}{e^x+1}dx=\Bigl(1-\frac{1}{2^{p-1}}\Bigr)\Gamma(p)\zeta(p),
\end{gather*}</span> 其中 <span class="tex-math">\Gamma(p)</span> 是欧拉 <span class="tex-math">\Gamma</span> 函数。<span class="tex-math">\Gamma(p+1)=p\Gamma(p)</span>；当 <span class="tex-math">p</span> 是整数时 <span class="tex-math">\Gamma(p+1)=p!</span>；<span class="tex-math">\Gamma(1/2)=\sqrt{\pi}</span>。<span class="tex-math">\zeta(p)=\sum_{n=1}^{\infty}n^{-p}</span> 是黎曼 <span class="tex-math">\zeta</span> 函数。<span class="tex-math">\zeta(3/2)\simeq2.612</span>，<span class="tex-math">\zeta(2)=\pi^2/6</span>，<span class="tex-math">\zeta(5/2)\simeq1.3415</span>，<span class="tex-math">\zeta(3)\simeq1.202</span>，<span class="tex-math">\zeta(4)=\pi^4/90</span>。</p>
<p>Boltzmann 常数 <span class="tex-math">k_B=1.38\times10^{-23}</span> J/K；电子质量 <span class="tex-math">m_e=9.1\times10^{-31}</span> kg；光速 <span class="tex-math">c=3\times10^{8}</span> m/s。】</p>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>一高分子链可以看成是有 <span class="tex-math">N</span> 个节的链条，每个节长度可以为 <span class="tex-math">a</span> 或者 <span class="tex-math">b</span>。第 <span class="tex-math">i</span> 个节的振动可以用频率为 <span class="tex-math">\omega_i</span> 的简谐振子来描述，可能的能量为 <span class="tex-math">\varepsilon_{in}=(n_i+1/2)\hbar\omega_i</span>，<span class="tex-math">n_i=0,1,2,\cdots</span> 为振动量子数。当节的长度为 <span class="tex-math">a</span> 时 <span class="tex-math">\omega_i=\omega_a</span>，长度为 <span class="tex-math">b</span> 时 <span class="tex-math">\omega_i=\omega_b</span>，且 <span class="tex-math">\omega_a&gt;\omega_b</span>。系统温度为 <span class="tex-math">T</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求系统的配分函数。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求此高分子链的平均长度 <span class="tex-math">L</span> 和能量，并写出低温和高温极限。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求长度的涨落。</p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>利用下面模型理解磁陷阱蒸发降温：有 <span class="tex-math">N</span> 个质量为 <span class="tex-math">m</span> 的粒子被约束在二维磁陷阱里，位于 <span class="tex-math">\mathbf{r}=(x,y)</span>，动量为 <span class="tex-math">\mathbf{p}=(p_x,p_y)</span> 的粒子能量为 <span class="tex-math tex-display">\varepsilon(\mathbf{r},\mathbf{p})=\frac{\mathbf{p}^2}{2m}+\frac{1}{2}m\omega^2\mathbf{r}^2,</span> 其中 <span class="tex-math">\omega</span> 表征磁场约束强度。不考虑相互作用和全同性。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求单粒子的态密度。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>系统原来的温度为 <span class="tex-math">T</span>，把磁陷阱约束减低，假设能量大于 <span class="tex-math">\varepsilon_m</span> 的粒子脱离陷阱，其余粒子仍然留在陷阱里。求剩余的粒子数 <span class="tex-math">N'</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>恢复磁陷阱约束强度，剩余粒子重新达到平衡。假设恢复平衡过程系统总能量保持不变，求此时温度。</p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>由于相对论效应，物质和能量可以互相转换，因此在高温时需要考虑粒子和反粒子对的产生和湮灭。以电子和正电子为例，考虑相对论效应后，电子数 <span class="tex-math">N_e</span> 和正电子数 <span class="tex-math">N_p</span> 都不是确定的量，但是总电荷是确定的，即 <span class="tex-math">Q=-e(N_e-N_p)</span> 是常数，其中 <span class="tex-math">-e</span> 为电子电荷。正负电子都是自旋为 <span class="tex-math">1/2</span> 的费米子。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>假设正负电子单粒子能级为 <span class="tex-math">\varepsilon_l^i</span>，相应的简并度为 <span class="tex-math">\omega_l^i</span>，其中 <span class="tex-math">l</span> 为能级指标，<span class="tex-math">i=e,p</span> 分别代表电子和正电子。不考虑相互作用，求总能量为 <span class="tex-math">E</span>，电荷数为 <span class="tex-math">Q</span> 时正负电子的最可几分布函数。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>动量为 <span class="tex-math">\mathbf{p}</span> 的正负电子的能量都是 <span class="tex-math">\varepsilon(\mathbf{p})=\sqrt{m_e^2c^4+c^2\mathbf{p}^2}\simeq m_ec^2+\frac{\mathbf{p}^2}{2m_e}</span>，其中 <span class="tex-math">m_e</span> 为电子质量。在 <span class="tex-math">T=0</span> K 时，体积为 <span class="tex-math">V</span> 里的电荷 <span class="tex-math">Q=-eN</span>（<span class="tex-math">N&gt;0</span>），求此时电子的化学势 <span class="tex-math">\mu_e</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>同第 2 小题，求低温下（<span class="tex-math">k_BT\ll m_ec^2</span>）正电子数密度。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>在日常环境下，是否需要考虑正电子对系统的贡献？</p>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>在半径为 <span class="tex-math">R</span> 里的纳米环中心加上磁通量为 <span class="tex-math">\Phi</span> 的磁场。电子在此纳米环里的本征态由角动量量子数 <span class="tex-math">l</span> 描述，本征能量为 <span class="tex-math tex-display">E_l=\frac{\hbar^2(l+\Phi/\Phi_0)^2}{2m^*R^2},\quad l=0,\pm1,\pm2,\cdots,</span> 其中 <span class="tex-math">\Phi_0=h/e</span> 为量子磁通，<span class="tex-math">m^*</span> 为电子有效质量。环中电子数比较少，可以不考虑全同性。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>请写出单粒子配分函数。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求每个电子的平均能量 <span class="tex-math">u</span>，并证明它是磁通 <span class="tex-math">\Phi</span> 的周期函数。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>每个电子对电流 <span class="tex-math">j</span> 的贡献为 <span class="tex-math">2\pi R\frac{\partial u}{\partial\Phi}</span>，求低温和高温极限下电流和磁通的关系，并大体画出 <span class="tex-math">\Phi</span>–<span class="tex-math">j</span> 曲线。</p>
</dd>
</dl>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>研究铁磁系统时常常利用自旋波理论：假设 <span class="tex-math">T=0</span> K 时，系统具有完全的铁磁序，所有粒子自旋都指向同一个方向，例如 <span class="tex-math">z</span> 轴。对磁有序的偏离可以用元激发磁振子（magnon）来描述。磁振子可以看成是自旋为零的玻色子，并且其粒子数不守恒，化学势为零。没有外磁场时，低能下磁振子的色散关系为 <span class="tex-math tex-display">\varepsilon(\mathbf{p})=\alpha\mathbf{p}^2,</span> 其中 <span class="tex-math">\mathbf{p}</span> 为动量，<span class="tex-math">\alpha&gt;0</span> 为常数。系统的磁矩大小可以表示成 <span class="tex-math tex-display">M=M_0-\gamma n,</span> 其中 <span class="tex-math">M_0</span> 是最大磁矩，<span class="tex-math">n</span> 为磁振子密度，<span class="tex-math">\gamma</span> 为常数。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求低温下三维铁磁系统磁矩和温度的关系。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>用这种方法得到的磁矩小于零时意味着系统的自发磁矩消失，变为顺磁相，系统不再有长程序。求三维铁磁系统的相变温度。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>证明在自旋波理论下，有限温度下二维系统没有铁磁长程序。</p>
</dd>
</dl>
</dd>
</dl>
</div>
