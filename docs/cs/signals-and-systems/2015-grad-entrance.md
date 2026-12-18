---
title: "2015 年硕士研究生入学考试信号与系统试卷"
---

# 2015 年硕士研究生入学考试信号与系统试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2015-grad-entrance.pdf) · [⬇️ 下载 PDF（83 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2015-grad-entrance.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2015-grad-entrance/2015-grad-entrance.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2015-grad-entrance.pdf)

</div>

## 一、计算题（1～5 题每题 6 分，6～10 题每题 8 分，共 70 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>对于以输入输出关系 <span class="tex-math">y(t)=e^{-2t}\displaystyle\int_{t-2}^{t}(e^{\tau})^2x(\tau+2)\,d\tau</span> 描述的系统，判断系统的记忆性、线性、时不变性、因果性、稳定性以及是否具有可逆性（无需说明理由）。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>试写出延时 <span class="tex-math">t_0=1</span> 的连续时间延时器的单位冲激响应 <span class="tex-math">h(t)</span>、频率响应 <span class="tex-math">H(\omega)</span> 和系统函数 <span class="tex-math">H(s)</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>计算 <span class="tex-math">\operatorname{sgn}(t^2-1)</span> 的 Fourier 变换。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>微分方程 <span class="tex-math">y'(t)+3y(t)=2x(t)</span> 描述一个起始松弛的连续时间系统，试求当输入信号 <span class="tex-math">x(t)=e^{2t}</span>，<span class="tex-math">-\infty&lt;t&lt;\infty</span> 时系统的输出 <span class="tex-math">y(t)</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>用递推算法求差分方程 <span class="tex-math">y[n]+0.5y[n-1]-0.5y[n-2]=\sum_{k=0}^{\infty}x[n-k]</span> 表示的离散时间因果 LTI 系统的单位冲激响应 <span class="tex-math">h[n]</span>，至少计算前 6 个序列值。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>试写出图 1.6 所示信号的闭合表达式，分别概画出信号 <span class="tex-math">\dfrac{\mathrm{d}}{\mathrm{d}t}x(t)</span>，<span class="tex-math">\dfrac{\mathrm{d}^2}{\mathrm{d}t^2}x(t)</span> 的波形。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2015-grad-entrance-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>已知序列 <span class="tex-math">x[n]=r^n\cos(\omega_0n)u[n]</span>，<span class="tex-math">-\infty&lt;n&lt;+\infty</span>。求 <span class="tex-math">x[n]</span> 的 Z 变换 <span class="tex-math">X(z)</span>，并给出相应的收敛域。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>已知<strong>单位阶跃响应</strong>的拉氏变换为 <span class="tex-math">S(s)=\dfrac{1}{(s^2+2s+5)(1-e^{-4s})}</span>，<span class="tex-math">\mathrm{Re}\{s\}&gt;0</span> 的连续时间 LTI 系统，试求其单位冲激响应 <span class="tex-math">h(t)</span>。</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>试画出信号 <span class="tex-math">x(t)=\dfrac{\sin(\pi t/2)}{\pi t}+\dfrac{\sin(\pi t/2-\pi)}{\pi t-2\pi}</span> 的幅度频谱曲线 <span class="tex-math">|X(\omega)|</span> 和相位频谱曲线 <span class="tex-math">\varphi(\omega)</span>，并求出对这个信号进行采样的奈奎斯特间隔 <span class="tex-math">T_s</span>。</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>试求信号 <span class="tex-math">x(t)=e^{-\pi t^2}</span> 的自相关函数 <span class="tex-math">R_x(t)</span>、信号 <span class="tex-math">x(t)</span> 的能量 <span class="tex-math">E_x</span> 及其能量谱密度函数 <span class="tex-math">\psi_x(\omega)</span>。可能利用的数学式：<span class="tex-math">\displaystyle\int_0^{\infty}e^{-(t/\tau)^2}\,dt=\sqrt{\pi}\,\tau/2</span></p>
</dd>
</dl>
<dl class="exam-list">
<dt><span>二、</span></dt>
<dd>
<p>已知 <span class="tex-math">x[n]</span> 是周期为 4 的周期序列，对序列 <span class="tex-math">x[n]</span> 在 <span class="tex-math">0\le n\le 7</span> 做 8 点 DFT 运算，得到 DFT 系数为：<span class="tex-math">X(0)=X(2)=X(4)=X(6)=1</span>，<span class="tex-math">X(1)=X(3)=X(5)=X(7)=0</span>。试求：（共 15 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>周期序列 <span class="tex-math">x[n]</span>，并概画出它的序列图形；（5 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>该周期序列 <span class="tex-math">x[n]</span> 通过单位冲激响应为 <span class="tex-math">h[n]=(-1)^n\dfrac{\sin^2(\pi n/2)}{\pi^2n^2}</span> 的数字滤波器后的输出 <span class="tex-math">y[n]</span>，并概画出它的序列图形。（10 分）</p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>某系统的结构如图 3 所示，其子系统 <span class="tex-math">H_0(\omega)</span> 的频率响应特性为（20 分） <span class="tex-math tex-display">H_0(\omega)=\begin{cases}1+\cos(\pi\omega/\omega_M), &amp; |\omega|&lt;\omega_M\\ 0, &amp; |\omega|&gt;\omega_M\end{cases}\text{，且有 }\omega_c\gg\omega_M\text{。}</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求系统的单位冲激响应 <span class="tex-math">h(t)</span>，并概画出 <span class="tex-math">h(t)</span> 的波形；（8 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求系统的频率响应 <span class="tex-math">H(\omega)</span>，并画出 <span class="tex-math">H(\omega)</span> 的波形；（6 分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求输入信号 <span class="tex-math">x(t)=1+[1+\sin(\omega_Mt/2)]\cos(\omega_ct)</span> 时的系统输出 <span class="tex-math">y(t)</span>。（6 分）</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2015-grad-entrance-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>某稳定的 LTI 系统，系统函数 <span class="tex-math">H(z)=\dfrac{z+6+8z^{-1}}{8z+6+z^{-1}}</span>，试求：（30 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>该系统所对应的差分方程，给出它的规范型实现方框图；（5 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>画出 <span class="tex-math">H(z)</span> 在 z 平面零极点分布和收敛域；（5 分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>概画该系统的幅频响应特性曲线和相频响应特性曲线；（8 分）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>当输入 <span class="tex-math">x[n]=-(-0.5)^{n-3}u[n]</span> 时，已知 <span class="tex-math">y[0]=4</span>，<span class="tex-math">y[-1]=-8</span>，求该系统的零输入响应 <span class="tex-math">y_{zi}[n]</span> 和零状态响应 <span class="tex-math">y_{zs}[n]</span>。（12 分）</p>
</dd>
</dl>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>采用频域变换方法设计一个数字高通滤波器，试选择合适的原型滤波器模型并推导系统函数 <span class="tex-math">H(z)</span>。要求如下：（15 分）</p>
<dl class="exam-list">
<dt><span>1）</span></dt>
<dd>
<p>系统采样频率为 100 kHz；</p>
</dd>
<dt><span>2）</span></dt>
<dd>
<p><span class="tex-math">0\leqslant f\leqslant 18</span> kHz 时，幅度衰减大于 15 dB；</p>
</dd>
<dt><span>3）</span></dt>
<dd>
<p><span class="tex-math">f\geqslant 38</span> kHz 时，幅度起伏小于 1 dB；</p>
</dd>
<dt><span>4）</span></dt>
<dd>
<p>滤波器的幅度响应随频率单调增加。</p>
</dd>
</dl>
</dd>
</dl>
</div>
