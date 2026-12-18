---
title: "2025 年春季学期热力学与统计物理（A）期末试卷及参考解答"
---

# 2025 年春季学期热力学与统计物理（A）期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/physics/thermodynamics-statistical-physics/2025-spring-final) / [答案](/physics/thermodynamics-statistical-physics/2025-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/pdf/2025-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（109 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermodynamics-statistical-physics/pdf/2025-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/latex/2025-spring-final/2025-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2025-spring-final.pdf)

</div>

<div class="exam-body" v-pre>
<p>【答题中可能用到的数学关系： <span class="tex-math tex-display">\begin{align*}
&amp;\ln N! \simeq N \ln N - N &amp;
&amp;(1+x)^{\alpha} = 1 + \alpha x + \frac{\alpha(\alpha-1)}{2} x^2 + \cdots \\
&amp;\int_{0}^{\infty} x^{p-1} e^{-x} \,\mathrm{d}x = \Gamma(p) &amp;
&amp;\int_{0}^{\infty} x^{p} e^{-x^2} \,\mathrm{d}x = \frac{1}{2} \Gamma\!\left(\frac{p+1}{2}\right) \\
&amp;\int_{0}^{\infty} \frac{x^{\nu-1}}{\frac{1}{\lambda} e^{x} - 1} \,\mathrm{d}x = \Gamma(\nu) F_{\nu}(\lambda) &amp;
&amp;\text{其中：}\quad F_{\nu}(\lambda) = \sum_{l=1}^{\infty} \frac{\lambda^{l}}{l^{\nu}}
\end{align*}</span> 上面的 <span class="tex-math">\Gamma(p)</span> 是欧拉 <span class="tex-math">\Gamma</span> 函数。<span class="tex-math">\Gamma(p+1) = p\Gamma(p)</span>；当 <span class="tex-math">p</span> 是整数时 <span class="tex-math">\Gamma(p+1) = p!</span>；<span class="tex-math">\Gamma(1/2) = \sqrt{\pi}</span>。】</p>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>氢分子的转动能级 <span class="tex-math">\varepsilon_l = l(l+1)k_B\Theta_r</span>，<span class="tex-math">\Theta_r \simeq 88\,\mathrm{K}</span>。由于核自旋的全同性，当 <span class="tex-math">l</span> 为偶数时，简并度为 <span class="tex-math">(2l+1)</span>，这种氢分子称为仲氢；当 <span class="tex-math">l</span> 为奇数时，简并度为 <span class="tex-math">3(2l+1)</span>，这种氢分子称为正氢。正常情况下，正氢分子之间可以很快达到平衡，仲氢分子之间也可以很快达到平衡，但是正氢和仲氢之间转换非常缓慢，需要很长时间才能达到真正的平衡态。不考虑相互作用的影响。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求常温（可以当成是远高于 <span class="tex-math">\Theta_r</span>）下，一摩尔完全平衡的氢气中正氢摩尔数 <span class="tex-math">N_o</span> 和仲氢的摩尔数 <span class="tex-math">N_p</span>。</p>
<p><strong>【解答】</strong> 室温下配分函数 <span class="tex-math tex-display">\begin{align*}
z_o &amp;= \sum_{l=0,2,\cdots} \omega_l e^{-\beta\varepsilon_l} = \sum_{l=0,2,\cdots} (2l+1) e^{-l(l+1)\Theta_r/T} \\
&amp;\simeq \frac{1}{2} \int_{0}^{\infty} e^{-l(l+1)\Theta_r/T} (2l+1) \,\mathrm{d}l = \frac{T}{2\Theta_r} \\
z_p &amp;= \sum_{l=1,3,\cdots} \omega_l e^{-\beta\varepsilon_l} = 3 \sum_{l=1,3,\cdots} (2l+1) e^{-l(l+1)\Theta_r/T} \\
&amp;\simeq \frac{3}{2} \int_{0}^{\infty} e^{-l(l+1)\Theta_r/T} (2l+1) \,\mathrm{d}l = \frac{3T}{2\Theta_r} \\
z &amp;= z_o + z_p = \frac{2T}{\Theta_r}
\end{align*}</span> 一摩尔氢中 <span class="tex-math tex-display">\begin{align*}
a_l &amp;= \frac{N_A}{z} \omega_l e^{-\beta\varepsilon_l} = \frac{N_A \omega_l}{z} e^{-l(l+1)\Theta_r/T} \\
N_o &amp;= \sum_{l=1,3,\cdots} a_l = \sum_{l,3,\cdots} \frac{1}{z} \omega_l e^{-\beta\varepsilon_l} \\
&amp;= \frac{z_o}{z} = \frac{3 N_A T / (2\Theta_r)}{2T / \Theta_r} = \frac{3 N_A}{4} \\
N_p &amp;= \frac{z_p}{z} = \frac{N_A}{4}
\end{align*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>把一摩尔氢气从常温常压下开始降温并液化。降温过程比较快，正氢和仲氢的摩尔数仍然是室温时的 <span class="tex-math">N_o</span> 和 <span class="tex-math">N_p</span>。求刚刚液化时氢分子旋转自由度对内能的贡献。已知常压下，氢的沸点 <span class="tex-math">T_b = 20\,\mathrm{K}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
z_o &amp;= \sum_{l=1,3,\cdots} \omega_l e^{-\beta\varepsilon_l} \simeq 3\bigl[3 e^{-2\Theta_r/T} + 7 e^{-12\Theta_r/T}\bigr] = 9 e^{-2\Theta_r/T}\left[1 + \frac{7}{3} e^{-12\Theta_r/T}\right] \\
U_o &amp;= N_o k_B T^2 \frac{\partial \ln z_o}{\partial T} \simeq N_o k_B T^2 \frac{\partial}{\partial T}\left[-\frac{2\Theta_r}{T} + \ln 9 + \frac{7}{3} e^{-10\Theta_r/T}\right] \\
&amp;= 2 N_o k_B \Theta_r + \frac{14}{3} N_o k_B \Theta_r e^{-10\Theta_r/T} \simeq \frac{3 N_A}{2} k_B \Theta_r \\
z_p &amp;= \sum_{l=0,2,\cdots} \omega_l e^{-\beta\varepsilon_l} \simeq 1 + 5 e^{-6\Theta_r/T} \\
U_p &amp;= N_p k_B T^2 \frac{\partial \ln z_p}{\partial T} = N_p k_B T^2 \frac{\partial}{\partial T}\left[5 e^{-6\Theta_r/T}\right] \\
&amp;\simeq \frac{15 N_A k_B \Theta_r}{2} e^{-6\Theta_r/T} \simeq 0 \\
U &amp;= U_o + U_p \simeq \frac{3 N_A}{2} k_B \Theta_r
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>保持温度为 <span class="tex-math">T_b</span>，旋转自由度慢慢达到真正的平衡态。求这个过程一摩尔氢释放的热量（即自旋自由度的内能变化）。这些热量可以使多少摩尔液氢气化？已知氢的气化潜热 <span class="tex-math">L = 0.45\,\mathrm{kJ/mol}</span>，<span class="tex-math">N_A k_B \Theta_r = 0.73\,\mathrm{kJ}</span>，<span class="tex-math">N_A</span> 是阿伏伽德罗常数。</p>
<p><strong>【解答】</strong> 完全平衡后 <span class="tex-math tex-display">\begin{align*}
z &amp;= z_o + z_p = \sum_{l} \omega_l e^{-\beta\varepsilon_l} \simeq 1 + 9 e^{-2\Theta_r/T} \\
U' &amp;= N_A k_B T^2 \frac{\partial \ln z}{\partial T} \simeq N_A k_B T^2 \frac{\partial}{\partial T}\left[9 e^{-2\Theta_r/T}\right] \\
&amp;\simeq 18 N_A k_B \Theta_r e^{-2\Theta_r/T} \simeq 0 \\
Q &amp;= U - U' \simeq \frac{3 N_A k_B \Theta_r}{2} = 1.10\,\mathrm{kJ} \\
\Delta N &amp;= Q / L = 2.43\,\mathrm{mol}
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>有 <span class="tex-math">N</span> 个无相互作用、可以分辨的粒子处在一维谐振子势中，每个粒子可能能量 <span class="tex-math">(n+1/2)\hbar\omega</span>，其中 <span class="tex-math">n = 0, 1, 2, \cdots</span> 是量子数，<span class="tex-math">\omega</span> 为常数，每个能量的简并度均为 <span class="tex-math">1</span>。系统温度为 <span class="tex-math">T</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求系统平均能量 <span class="tex-math">U</span>。</p>
<p><strong>【解答】</strong> 单粒子配分函数 <span class="tex-math tex-display">\begin{align*}
z &amp;= \sum_{\mu} e^{-\beta(n+1/2)\hbar\omega} = \frac{e^{-\beta\hbar\omega/2}}{1 - e^{-\beta\hbar\omega}} \\
Z &amp;= z^N \quad \Rightarrow \quad \ln Z = -\frac{N\beta\hbar\omega}{2} + \frac{N}{1 - e^{-\beta\hbar\omega}} \\
U &amp;= -\left(\frac{\partial \ln Z}{\partial \beta}\right)_{N\omega} = \frac{N\hbar\omega}{2} + \frac{N\hbar\omega}{e^{\beta\hbar\omega} - 1}
\end{align*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求保持 <span class="tex-math">\omega</span> 不变时系统的热容。</p>
<p><strong>【解答】</strong> 热容 <span class="tex-math tex-display">C = \left(\frac{\partial U}{\partial T}\right)_{N\omega} = N \left(\frac{\hbar\omega}{k_B T}\right)^{2} \frac{e^{\beta\hbar\omega}}{(e^{\beta\hbar\omega} - 1)^2}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求能量的涨落 <span class="tex-math">\overline{\Delta E^2}</span>。</p>
<p><strong>【解答】</strong> 能量涨落 <span class="tex-math tex-display">\begin{align*}
\overline{\Delta E^2} &amp;= \overline{(E - \overline{E})^2} = \overline{E^2} - \overline{E}^2 = \frac{1}{Z}\frac{\partial^2 Z}{\partial \beta^2} - \overline{E}^2 = \frac{\partial^2 \ln Z}{\partial \beta^2} = -\frac{\partial U}{\partial \beta} \\
&amp;= k_B T^2 \frac{\partial U}{\partial T} = N(\hbar\omega)^2 \frac{e^{\beta\hbar\omega}}{(e^{\beta\hbar\omega} - 1)^2}
\end{align*}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>求能量的三阶矩，即 <span class="tex-math">\overline{\Delta E^3}</span>。</p>
<p><strong>【解答】</strong> 能量三阶矩 <span class="tex-math tex-display">\begin{align*}
\overline{(E - \overline{E})^3} &amp;= \overline{E^3 - 3 E^2 \overline{E} + 3 E \overline{E}^2 - \overline{E}^3} \\
&amp;= \overline{E^3} - 3 \overline{E^2}\,\overline{E} + 2 \overline{E}^3 \\
\frac{\partial^3 \ln Z}{\partial \beta^3} &amp;= \frac{\partial^2}{\partial \beta^2}\left[\frac{1}{Z}\frac{\partial Z}{\partial \beta}\right] = \frac{\partial}{\partial \beta}\left[-\frac{1}{Z^2}\left(\frac{\partial Z}{\partial \beta}\right)^{2} + \frac{1}{Z}\frac{\partial^2 Z}{\partial \beta^2}\right] \\
&amp;= \frac{2}{Z^2}\left(\frac{\partial Z}{\partial \beta}\right)^{3} - \frac{2}{Z^2}\frac{\partial Z}{\partial \beta}\frac{\partial^2 Z}{\partial \beta^2} - \frac{1}{Z}^2 \frac{\partial Z}{\partial \beta}\frac{\partial^2 Z}{\partial \beta^2} + \frac{1}{Z}\frac{\partial^3 Z}{\partial \beta^3} \\
&amp;= 2\left(\frac{1}{Z}\frac{\partial Z}{\partial \beta}\right)^{3} - 3\frac{1}{Z}\frac{\partial Z}{\partial \beta} \times \frac{1}{Z}\frac{\partial^2 Z}{\partial \beta^2} + \frac{1}{Z}\frac{\partial^3 Z}{\partial \beta^3} \\
&amp;= -2\overline{E}^3 + 3\overline{E}\,\overline{E^2} - \overline{E^3} \\
\overline{\Delta E^3} &amp;= -\frac{\partial^3 \ln Z}{\partial \beta^3} = -\frac{\partial \overline{\Delta E^2}}{\partial \beta} = N(\hbar\omega)^3 \left[-\frac{e^{\beta\hbar\omega}}{(e^{\beta\hbar\omega} - 1)^2} + \frac{2 e^{2\beta\hbar\omega}}{(e^{\beta\hbar\omega} - 1)^3}\right] \\
&amp;= N(\hbar\omega)^3 \frac{e^{\beta\hbar\omega}(e^{\beta\hbar\omega} + 1)}{(e^{\beta\hbar\omega} - 1)^3}
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>用简化的硬球势模型讨论非理想气体的方程。假设原子作用力程为 <span class="tex-math">a</span>，把体积为 <span class="tex-math">V</span> 的空间均匀分为 <span class="tex-math">V/a^3</span> 个小格子，每个格子体积为 <span class="tex-math">a^3</span>。原子可以处在不同格子里，在小格子内可以当作是自由的经典粒子，但是每个格子里最多只有一个原子。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求温度为 <span class="tex-math">T</span> 时，每个格子内粒子的单粒子配分函数 <span class="tex-math">z(T)</span>。</p>
<p><strong>【解答】</strong> 每个格子内的单粒子配分函数 <span class="tex-math tex-display">\begin{align*}
z(T) &amp;= \int e^{-\beta p^2 / 2m} \frac{\,\mathrm{d}^3 p \,\mathrm{d}^3 r}{h^3} = \frac{4\pi a^3}{h^3} \int_{0}^{\infty} e^{-p^2 / (2 m k_B T)} p^2 \,\mathrm{d}p \\
&amp;= a^3 \left(\frac{2\pi m k_B T}{h^2}\right)^{3/2}
\end{align*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>当系统中有 <span class="tex-math">N</span> 个粒子时，求系统的配分函数 <span class="tex-math">Z(N, T, V)</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">N</span> 个粒子放在 <span class="tex-math">N_0 = V/a^3</span> 个格子里，每个格子最多放一个粒子，共有 <span class="tex-math">C_{N_0}^{N} = N_0! / [N!(N_0 - N)!]</span> 中方法，系统的配分函数为 <span class="tex-math tex-display">\begin{align*}
Z &amp;= C_{N_0}^{N} z^N = \frac{N_0!}{N!(N_0 - N)!} z^N \qquad \text{考虑全同} \\
Z &amp;= \frac{N_0!}{(N_0 - N)!} z^N \qquad \text{不考虑全同，这两个结果都给分}
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>同上一小题，求系统的压强 <span class="tex-math">p</span>。</p>
<p><strong>【解答】</strong> 压强 <span class="tex-math tex-display">\begin{align*}
p &amp;= k_B T \left(\frac{\partial \ln Z}{\partial V}\right)_{NT} = k_B T \frac{\partial}{\partial V}\bigl[N_0 \ln N_0 - N \ln N - (N_0 - N)\ln(N_0 - N) + N \ln z\bigr] \\
&amp;= k_B T \ln \frac{N_0}{N_0 - N} \frac{\partial N_0}{\partial V} = \frac{k_B T}{a^3} \ln \frac{V}{V - N a^3}
\end{align*}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>证明当 <span class="tex-math">N a^3 \ll V</span> 时状态方程可以写成 <span class="tex-math">p(V - N a^3/2) = N k_B T</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
p &amp;= -\frac{k_B T}{a^3} \ln(1 - N a^3/V) = \frac{k_B T}{a^3}\left[\frac{N a^3}{V} + \frac{1}{2}\left(\frac{N a^3}{V}\right)^{2} + \cdots\right] \\
&amp;= \frac{N k_B T}{V}\left[1 + \frac{N a^3}{2V} + \cdots\right] \\
N k_B T &amp;= \frac{pV}{1 + N a^3 / 2V + \cdots} = pV(1 - N a^3 / 2V + \cdots) \\
&amp;= p(V - N a^3/2 + \cdots) \simeq p(V - N a^3/2)
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>利用 Stoner 模型解释金属中电子自发磁化现象。在平均场近似下，动量为 <span class="tex-math">\mathbf{p}</span>、自旋为 <span class="tex-math">\sigma</span> 的电子能量为 <span class="tex-math tex-display">\varepsilon_{\sigma}(\mathbf{p}) = \frac{\mathbf{p}^2}{2m} + I \frac{N_{-\sigma}}{N}</span> <span class="tex-math">m</span> 为电子质量，<span class="tex-math">\sigma = \pm 1</span> 代表自旋方向，<span class="tex-math">I &gt; 0</span> 则是交换作用强度。自旋为 <span class="tex-math">\sigma</span> 的电子数密度是 <span class="tex-math">N_{\sigma}</span>，取电子自旋磁矩为 <span class="tex-math">1</span>，则 <span class="tex-math">M = (N_{+1} - N_{-1})</span> 是系统的磁矩密度。总电子数密度 <span class="tex-math">N = N_{+1} + N_{-1}</span> 是一个常数，并且 <span class="tex-math">N</span> 很大，可以把温度近似为 <span class="tex-math">0\,\mathrm{K}</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">I = 0</span> 时系统的自发磁矩为零，求此时单位体积里电子的费米能量 <span class="tex-math">\varepsilon_F</span> 和总能量。</p>
<p><strong>【解答】</strong> <span class="tex-math">I = 0</span> 时，单位体积中，<span class="tex-math">N_{+1} = N_{-1} = N/2</span>， <span class="tex-math tex-display">\begin{align*}
N_{\sigma} &amp;= \int_{|\mathbf{p}| &lt; p_{F\sigma}} \frac{\,\mathrm{d}^3 p}{h^3} = \frac{4\pi p_{F\sigma}^{3}}{3 h^3} \\
p_F &amp;= p_{F\sigma} = \left(\frac{3 h^3 N_{\sigma}}{8\pi}\right)^{1/3} = \left(\frac{3 h^3 N}{8\pi}\right)^{1/3} = h\left(\frac{3N}{8\pi}\right)^{1/3} \\
\varepsilon_F &amp;= \varepsilon_{F\sigma} = \frac{p_{F\sigma}^{2}}{2m} = \frac{h^2}{2m}\left(\frac{3 N_{\sigma}}{4\pi}\right)^{2/3} = \frac{h^2}{2m}\left(\frac{3N}{8\pi}\right)^{2/3} \\
U_{\sigma} &amp;= \int_{|\mathbf{p}| &lt; p_{F\sigma}} \frac{p^2}{2m} \frac{\,\mathrm{d}^3 p}{h^3} = \frac{2\pi}{5 m h^3} p_{F\sigma}^{5} = \frac{2\pi h^2}{5m}\left(\frac{3 N_{\sigma}}{4\pi}\right)^{5/3} \\
U_0 &amp;= 2 U_{\sigma} = \frac{4\pi h^2}{5m}\left(\frac{3N}{8\pi}\right)^{5/3} = \frac{3}{5} N \varepsilon_F
\end{align*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求 <span class="tex-math">I \neq 0</span> 时单位体积下电子总能量和总磁矩 <span class="tex-math">M</span> 之间的关系。</p>
<p><strong>【解答】</strong> <span class="tex-math">I \neq 0</span> 时， <span class="tex-math tex-display">\begin{align*}
N_{\sigma} &amp;= \frac{N + \sigma M}{2} \\
U_{\sigma} &amp;= \frac{2\pi h^2}{5m}\left(\frac{3 N_{\sigma}}{4\pi}\right)^{2/3} + I \frac{N_{\sigma} N_{-\sigma}}{N} \\
U &amp;= U_{+1} + U_{-1} = \frac{2\pi h^2}{5m}\left(\frac{3}{4\pi}\right)^{5/3} \bigl(N_{+1}^{5/3} + N_{-1}^{5/3}\bigr) + 2 I \frac{N_{+1} N_{-1}}{N} \\
&amp;= \frac{2\pi h^2}{5m}\left(\frac{3N}{8\pi}\right)^{5/3}\left[\left(1 + \frac{M}{N}\right)^{5/3} + \left(1 - \frac{M}{N}\right)^{5/2}\right] + \frac{IN}{2}\left(1 - \frac{M^2}{N^2}\right) \\
&amp;= \frac{3}{10} N \varepsilon_F \left[\left(1 + \frac{M}{N}\right)^{5/3} + \left(1 - \frac{M}{N}\right)^{5/2}\right] + \frac{IN}{2}\left(1 - \frac{M^2}{N^2}\right)
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求系统有自发磁矩的条件。</p>
<p><strong>【解答】</strong> 假设 <span class="tex-math">M \ll N</span>，把 <span class="tex-math">U</span> 按照 <span class="tex-math">M/N</span> 展开 <span class="tex-math tex-display">\begin{align*}
U &amp;= \frac{3}{5} N \varepsilon_F \left[1 + \frac{1}{2} \cdot \frac{5}{3} \cdot \frac{2}{3} \cdot \frac{M^2}{N^2} + \cdots\right] + \frac{IN}{2}\left[1 - \frac{M^2}{N^2}\right] \\
&amp;= \frac{3}{5} N \varepsilon_F + \frac{IN}{2} + \left[\frac{\varepsilon_F}{3} - \frac{I}{2}\right] \frac{M^2}{N} + \cdots
\end{align*}</span> 平衡时系统自由能/内能极小。当 <span class="tex-math">I &lt; 2\varepsilon_F/3</span> 时，能量随磁矩 <span class="tex-math">|M|</span> 增大而增大，因此平衡时 <span class="tex-math">M = 0</span>，无自发磁化。当 <span class="tex-math">I &gt; 2\varepsilon_F/3</span> 时，能量随 <span class="tex-math">|M|</span> 增大而减小，因此平衡时 <span class="tex-math">|M| \neq 0</span>，可以产生自发磁化。</p>
</dd>
</dl>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>讨论 <span class="tex-math">d</span> 维空间里自由粒子的玻色-爱因斯坦凝聚（BEC）。<span class="tex-math">d</span> 维单位“体积”里粒子单粒子态密度 <span class="tex-math">g(\varepsilon) = C_d \varepsilon^{d/2 - 1}</span>，<span class="tex-math">C_d</span> 为常数。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>计算温度为 <span class="tex-math">T</span>，化学势为 <span class="tex-math">\mu</span> 且不发生 BEC 时系统的粒子数密度和内能密度。</p>
<p><strong>【解答】</strong> 粒子数密度和内能密度 <span class="tex-math tex-display">\begin{align*}
N(T, \mu) &amp;= \int_{0}^{\infty} g(\varepsilon) \frac{1}{e^{\beta(\varepsilon-\mu)} - 1} \,\mathrm{d}\varepsilon = C_d \int_{0}^{\infty} \frac{\varepsilon^{d/2 - 1}}{e^{\beta\varepsilon}/\lambda - 1} \,\mathrm{d}\varepsilon \qquad \lambda = e^{\beta\mu} \\
&amp;= C_d (k_B T)^{d/2} \int_{0}^{\infty} \frac{x^{d/2 - 1}}{e^{x}/\lambda - 1} \,\mathrm{d}x = C_d (k_B T)^{d/2} F_{d/2}(\lambda) \\
U(T, \mu) &amp;= \int_{0}^{\infty} \varepsilon g(\varepsilon) \frac{1}{e^{\beta(\varepsilon-\mu)} - 1} \,\mathrm{d}\varepsilon = C_d \int_{0}^{\infty} \frac{\varepsilon^{d/2}}{e^{\beta\varepsilon}/\lambda - 1} \,\mathrm{d}\varepsilon \\
&amp;= C_d (k_B T)^{d/2 + 1} \int_{0}^{\infty} \frac{x^{d/2}}{e^{x}/\lambda - 1} \,\mathrm{d}x = C_d (k_B T)^{d/2 + 1} F_{d/2 + 1}(\lambda)
\end{align*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>假设系统的粒子数密度为 <span class="tex-math">N</span>，求发生 BEC 的温度 <span class="tex-math">T_c</span>。</p>
<p><strong>【解答】</strong> 发生 BEC 后 <span class="tex-math">\mu = 0</span>，<span class="tex-math">\lambda = 1</span> <span class="tex-math tex-display">\begin{align*}
N &amp;= C_d (k_B T_c)^{d/2} F_{d/2}(1) \\
T_c &amp;= \frac{1}{k_B}\left[\frac{N}{C_d F_{d/2}(1)}\right]^{2/d}
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>能够发生 BEC 的维度 <span class="tex-math">d</span> 需要满足什么条件？</p>
<p><strong>【解答】</strong> 发生 BEC 条件 <span class="tex-math tex-display">F_{\nu}(\lambda) = \sum_{l=1}^{\infty} \frac{\lambda^l}{l^{\nu}} \quad \Rightarrow \quad F_{\nu}(1) = \sum_{l=1}^{\infty} \frac{1}{l^{\nu}}</span> 当 <span class="tex-math">\nu \le 1</span> 时 <span class="tex-math">F_{\nu}(1) = \infty</span>，因此 <span class="tex-math">d \le 2</span> 时，<span class="tex-math">T_c = 0</span>。所以在 <span class="tex-math">T \neq 0\,\mathrm{K}</span> 能够发生 BEC 的条件是 <span class="tex-math">d &gt; 2</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>在 <span class="tex-math">T = T_c</span> 时，BEC 前后等容热容发生变化的 <span class="tex-math">d</span> 需要满足什么条件？</p>
<p><strong>【解答】</strong> <span class="tex-math">T \ge T_c</span> 时， <span class="tex-math tex-display">\begin{align*}
C_V &amp;= \left(\frac{\partial U}{\partial T}\right)_{NV} = \frac{\partial(U, N)}{\partial(T, N)} = \frac{\partial(U, N)}{\partial(T, \lambda)} \frac{\partial(T, \lambda)}{\partial(T, N)} \\
&amp;= \left(\frac{\partial U}{\partial T}\right)_{\lambda} - \left(\frac{\partial U}{\partial \lambda}\right)_{T} \left(\frac{\partial N}{\partial T}\right)_{\lambda} \Big/ \left(\frac{\partial N}{\partial \lambda}\right)_{T}
\end{align*}</span> 当 <span class="tex-math">T \le T_c</span> 时，<span class="tex-math">\mu \equiv 0</span>，<span class="tex-math">\lambda \equiv 1</span> <span class="tex-math tex-display">C_V = \left(\frac{\partial U}{\partial T}\right)_{\lambda}</span> 在 <span class="tex-math">T = T_c</span> 时，<span class="tex-math">\lambda = 1</span> <span class="tex-math tex-display">\begin{align*}
\Delta C_V &amp;= C_V(T_c + 0^{+}) - C_V(T_c - 0^{+}) = -\left(\frac{\partial U}{\partial \lambda}\right)_{T} \left(\frac{\partial N}{\partial T}\right)_{\lambda} \Big/ \left(\frac{\partial N}{\partial \lambda}\right)_{T}\bigg|_{\lambda=1} \\
&amp;= -C_d (k_B T_c)^{d/2 + 1} F_{d/2}(1) \times \frac{d}{2} C_d (k_B T_c)^{d/2 - 1} F_{d/2}(1) \big/ \bigl[C_d (k_B T_c)^{d/2} F_{d/2 - 1}(1)\bigr] \\
&amp;= -C_d (k_B T_c)^{d/2} F_{d/2}(1)^{2} / F_{d/2 - 1}(1)
\end{align*}</span> 当 <span class="tex-math">d/2 - 1 \le 1</span> 时，<span class="tex-math">\Delta C_V = 0</span>。因此 <span class="tex-math">d &gt; 4</span> 时，<span class="tex-math">\Delta C_v</span> 不为零。</p>
</dd>
</dl>
</dd>
</dl>
</div>
