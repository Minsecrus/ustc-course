---
title: "2023 年春季学期热力学与统计物理（A）期末试卷及参考解答"
---

# 2023 年春季学期热力学与统计物理（A）期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/physics/thermodynamics-statistical-physics/2023-spring-final) / [答案](/physics/thermodynamics-statistical-physics/2023-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/pdf/2023-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（92 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermodynamics-statistical-physics/pdf/2023-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/latex/2023-spring-final/2023-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2023-spring-final.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>一个系统中有 <span class="tex-math">N</span> 个可分辨的粒子，每个粒子可以处在 <span class="tex-math">|0\rangle</span> 和 <span class="tex-math">1\rangle</span>（原文如此）两个量子态上。这两个态的能量分别是 <span class="tex-math">0</span> 和 <span class="tex-math">\varepsilon</span>。体系的温度为 <span class="tex-math">T</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求系统的内能 <span class="tex-math">U</span> 和熵 <span class="tex-math">S</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
z &amp;= 1+e^{-\beta\varepsilon}\\
U &amp;= -N\Big(\frac{\partial\ln z}{\partial\beta}\Big)=\frac{N\varepsilon}{e^{\beta\varepsilon}+1}\\
S &amp;= Nk_B\ln z+\frac{U}{T}=Nk_B\ln(1+e^{-\beta\varepsilon})+Nk_B\frac{\beta\varepsilon}{e^{\beta\varepsilon}+1}
\end{align*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>量子态能量不变，求系统的热容。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">C=\Big(\frac{\partial U}{\partial T}\Big)=Nk_B\Big(\frac{\varepsilon}{k_BT}\Big)^2\frac{e^{\beta\varepsilon}}{(e^{\beta\varepsilon}+1)^2}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求系统中处于 <span class="tex-math">|0\rangle</span> 和 <span class="tex-math">|1\rangle</span> 两个态的粒子数 <span class="tex-math">n_0</span> 和 <span class="tex-math">n_1</span> 的平均值。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
U &amp;= \overline{n_0\times 0+n_1\times\varepsilon}=\overline{n_1}\varepsilon\\
\overline{n_1} &amp;= U/\varepsilon=N\frac{1}{e^{\beta\varepsilon}+1}\\
\overline{n_0} &amp;= \overline{N-n_1}=N_1-\overline{n_1}=N\frac{e^{\beta\varepsilon}}{e^{\beta\varepsilon}+1}
\end{align*}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>求粒子数 <span class="tex-math">n_0</span> 和 <span class="tex-math">n_1</span> 的涨落。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\Delta n_1^2 &amp;= \Big(\frac{\partial n_1}{\partial(-\beta\varepsilon)}\Big)=N\frac{e^{\beta\varepsilon}}{(e^{\beta\varepsilon}+1)^2}\\
\Delta n_0^2 &amp;= \overline{n_0^2}-\overline{n_0}^2=\overline{(N-n_1)^2}-(N-\overline{n_1})^2\\
&amp;= \overline{N^2-2Nn_1+n_1^2}-(N^2-2N\overline{n_1}+\overline{n_1}^2)\\
&amp;= (N^2-2N\overline{n_1}+\overline{n_1^2}-(N^2-2N\overline{n_1}+\overline{n_1}^2)\\
&amp;= \overline{n_1^2}-\overline{n_1}^2=\Delta n_1^2=N\frac{e^{\beta\varepsilon}}{(e^{\beta\varepsilon}+1)^2}
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>吸附在固体表面上的氢分子可以绕垂直于表面的轴（<span class="tex-math">z</span>-轴）转动。这种转动的本征态可以用角动量量子数 <span class="tex-math">l_z</span> 表征，相应的本征能量为 <span class="tex-math">\varepsilon_{l_z}=\hbar^2l_z^2/(2I)</span>。其中 <span class="tex-math">I</span> 为转动惯量，角动量量子数的取值范围是 <span class="tex-math">l_z=0,\pm1,\pm2,\cdots</span>。假设有 <span class="tex-math">N</span> 个氢分子被吸附在表面，系统温度为 <span class="tex-math">T</span>。不考虑分子直接的相互作用。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>请写出这种氢气分子的转动自由度的单粒子配分函数。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">z=\sum_{l_z=-\infty}^{\infty}e^{-\hbar^2l_z^2/(2Ik_BT)}=\sum_{l_z=-\infty}^{\infty}e^{-l_z^2\Theta_r/T}\qquad \Theta_r=\hbar^2/(2Ik_B)</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>请写出 <span class="tex-math">|l_z|=1</span> 和 <span class="tex-math">l_z=0</span> 氢分子粒子数之比。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\frac{a_{|l_z|=1}}{a_{l_z=0}}=\frac{a_{l_z=1}+a_{l_z=-1}}{a_{l_z=0}}=\frac{2e^{-1^2\Theta_r/T}}{e^{-0^2\Theta_r/T}}=2e^{-\Theta_r/T}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求在高温极限下（<span class="tex-math">k_BT\gg\hbar^2/(2I)</span>）转动自由度对内能和热容的贡献。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
z &amp;= \int_{-\infty}^{\infty}dl_z\,e^{-l_z^2\Theta_r/T}=\sqrt{\frac{T}{\Theta_r}}\int_{-\infty}^{\infty}dx\,e^{-x^2}=\sqrt{\frac{\pi T}{\Theta_r}}\\
U &amp;= Nk_BT^2\Big(\frac{\partial\ln z}{\partial T}\Big)=Nk_BT^2\frac{1}{2T}=\frac12Nk_BT\\
C &amp;= \Big(\frac{\partial U}{\partial T}\Big)=\frac12Nk_B
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>低温低密度时，二维电子会在空间中规则地排列成三角格子，形成 Wigner 晶体。Wigner 晶体的振动模式可以用声子描述，其色散关系为 <span class="tex-math">\varepsilon(\mathbf{p})=c\sqrt{|\mathbf{p}|}</span>，其中 <span class="tex-math">c</span> 是常数，<span class="tex-math">\mathbf{p}</span> 是声子（准）动量。声子是玻色子，服从玻色统计。在二维中，声子具有两种模式，分别对应横波和纵波。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求单位面积里声子态密度。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
g(\varepsilon) &amp;= 2\int\delta[\varepsilon-\varepsilon(\mathbf{p})]\frac{d^2p\,d^2r}{h^2}=\frac{4\pi}{h^2}\int\delta(\varepsilon-c\sqrt{p})\,p\,dp\\
&amp;= \frac{4\pi}{h^2}\frac{p}{cp^{-1/2}/2}\bigg|_{p=(\varepsilon/c)^2}=\frac{8\pi}{h^2c^4}\varepsilon^3
\end{align*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求单位面积里声子的总能量和温度 <span class="tex-math">T</span> 的关系。</p>
<p><strong>【解答】</strong> 低温下 <span class="tex-math tex-display">\begin{align*}
U &amp;= \int_0^{\infty}\varepsilon g(\varepsilon)\frac{1}{e^{\beta\varepsilon}-1}d\varepsilon=\frac{8\pi}{h^2c^4}\int_0^{\infty}\frac{\varepsilon^4}{e^{\beta\varepsilon}-1}d\varepsilon\\
&amp;= \frac{8\pi}{h^2c^4}(k_BT)^5\int_0^{\infty}\frac{x^4}{e^x-1}dx\propto T^5
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求单位面积里声子的热容和温度的关系。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">C=\Big(\frac{\partial U}{\partial T}\Big)=\frac{40\pi}{h^2c^4}k_B^5T^4\int_0^{\infty}\frac{x^4}{e^x-1}dx\propto T^4</span></p>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>一个晶格里有 <span class="tex-math">N</span> 个格点，不考虑不同格点的耦合，每个格点的能量为 <span class="tex-math tex-display">E=(n_\uparrow+n_\downarrow)\varepsilon+Un_\uparrow n_\downarrow,</span> 其中 <span class="tex-math">\varepsilon</span> 和 <span class="tex-math">U</span> 分别是单电子能量以及 Coulomb 相互作用能量，都是大于零的常数。<span class="tex-math">n_\uparrow</span> 和 <span class="tex-math">n_\downarrow</span> 则是这个格点上自旋向上和自旋向下电子数目。由于 Pauli 不相容原理，<span class="tex-math">n_\uparrow</span> 和 <span class="tex-math">n_\downarrow</span> 只能是 0 或者 1。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求系统温度为 <span class="tex-math">T</span>、化学势为 <span class="tex-math">\mu</span> 时，每个格点上的平均电子数 <span class="tex-math">n=\overline{n_\uparrow+n_\downarrow}</span>。画出温度为零时 <span class="tex-math">n</span> 和 <span class="tex-math">\mu</span> 的关系。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\Xi &amp;= \big[1+2e^{-\beta(\varepsilon-\mu)}+e^{-\beta(2\varepsilon+U-2\mu)}\big]^N\\
n &amp;= \frac1N\Big(\frac{\partial\ln\Xi}{\partial-\beta\varepsilon}\Big)=\frac{2e^{-\beta(\varepsilon-\mu)}+2e^{-\beta(2\varepsilon+U-2\mu)}}{1+2e^{-\beta(\varepsilon-\mu)}+e^{-\beta(2\varepsilon+U-2\mu)}}
\end{align*}</span> <span class="tex-math tex-display">\overset{\beta=\infty}{=}
\begin{cases}
0 &amp; \mu&lt;\varepsilon\\
1 &amp; \varepsilon&lt;\mu&lt;2\varepsilon+U\\
2 &amp; \mu&gt;2\varepsilon+U
\end{cases}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>证明每个格点上 <span class="tex-math">\overline{n_\uparrow^2}=\overline{n_\uparrow}</span>。</p>
<p><strong>【解答】</strong> 因为 <span class="tex-math">n_\uparrow</span> 只能是 0 或者 1，这两个值都满足 <span class="tex-math">n_\uparrow^2=n_\uparrow</span>，所以 <span class="tex-math">\overline{n_\uparrow^2}=\overline{n_\uparrow}</span>。同理，<span class="tex-math">\overline{n_\downarrow^2}=\overline{n_\downarrow}</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>请计算局域磁矩 <span class="tex-math">m^2=\overline{(n_\uparrow-n_\downarrow)^2}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
m^2 &amp;= \overline{(n_\uparrow-n_\downarrow)^2}=\overline{n_\uparrow^2+n_\downarrow^2-2n_\uparrow n_\downarrow}\\
&amp;= \overline{n_\uparrow+n_\downarrow}-2\overline{n_\uparrow n_\downarrow}=\overline{n}-2\Big(\frac{\partial\ln\Xi}{\partial-\beta U}\Big)\\
&amp;= \frac{2e^{-\beta(\varepsilon-\mu)}+2e^{-\beta(2\varepsilon+U-2\mu)}}{1+2e^{-\beta(\varepsilon-\mu)}+e^{-\beta(2\varepsilon+U-2\mu)}}-2\frac{e^{-\beta(2\varepsilon+U-2\mu)}}{1+2e^{-\beta(\varepsilon-\mu)}+e^{-\beta(2\varepsilon+U-2\mu)}}\\
&amp;= \frac{2e^{-\beta(\varepsilon-\mu)}}{1+2e^{-\beta(\varepsilon-\mu)}+e^{-\beta(2\varepsilon+U-2\mu)}}
\end{align*}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>画出温度为零时 <span class="tex-math">m</span> 和 <span class="tex-math">\mu</span> 的关系。</p>
<p><strong>【解答】</strong> （原解答第 3、4 问合并给出，接上一问结果） <span class="tex-math tex-display">m^2=\frac{2e^{-\beta(\varepsilon-\mu)}}{1+2e^{-\beta(\varepsilon-\mu)}+e^{-\beta(2\varepsilon+U-2\mu)}}
=\begin{cases}
0 &amp; \mu&lt;\varepsilon\\
1 &amp; \varepsilon&lt;\mu&lt;2\varepsilon+U\\
0 &amp; \mu&gt;2\varepsilon+U
\end{cases}</span></p>
</dd>
</dl>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>一个底面积为 <span class="tex-math">A</span>，高度为 <span class="tex-math">H</span> 的圆柱形容器内有由 <span class="tex-math">N</span> 个质量为 <span class="tex-math">M</span> 的原子组成的气体。系统温度为 <span class="tex-math">T</span>。假设高度 <span class="tex-math">H</span> 不大，重力加速度 <span class="tex-math">g</span> 保持不变。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>在不考虑重力时，求体系的等容热容。</p>
<p><strong>【解答】</strong> 不考虑重力的影响， <span class="tex-math tex-display">\begin{align*}
\varepsilon &amp;= \frac{\mathbf{p}^2}{2m}\\
z &amp;= \int e^{-\beta\varepsilon(\mathbf{p})}\frac{d^3p\,d^3r}{h^3}=AH\Big(\frac{2\pi mk_BT}{h^2}\Big)^{3/2}\\
U &amp;= Nk_BT^2\Big(\frac{\partial\ln z}{\partial T}\Big)=3Nk_BT/2\\
C_{AH} &amp;= \Big(\frac{\partial U}{\partial T}\Big)_{AH}=\frac{3Nk_B}{2}
\end{align*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求系统的内能 <span class="tex-math">U</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\varepsilon &amp;= \varepsilon(\mathbf{p},\mathbf{r})=\frac{\mathbf{p}^2}{2m}+mgz\\
z &amp;= \int e^{-\beta\varepsilon(\mathbf{p},\mathbf{r})}\frac{d^3p\,d^3r}{h^3}=\frac{4\pi A}{h^3}\int_0^{\infty}e^{-p^2/(2mk_BT)}p^2dp\int_0^He^{-mgz/(k_BT)}dz\\
&amp;= \frac{4\pi A}{h^3}(2mk_BT)^{3/2}\int_0^{\infty}x^2e^{-x^2}dx\times(k_BT/mg)\int_0^{mgH/k_BT}e^{-t}dt\\
&amp;= A\Big(\frac{2\pi mk_BT}{h^2}\Big)^{3/2}\frac{k_BT\big(1-e^{-mgH/k_BT}\big)}{mg}\\
&amp;= A\Big(\frac{2\pi mk_BT}{h^2}\Big)^{3/2}\frac{k_BT\big(1-e^{-\Theta_H/T}\big)}{mg}\qquad\qquad \Theta_H=mgH/k_B\\
U &amp;= Nk_BT^2\Big(\frac{\partial\ln z}{\partial T}\Big)=Nk_BT^2\Big(\frac32\frac1T+\frac1T-\frac{\Theta_H}{T^2}\frac{e^{-\Theta_H/T}}{1-e^{-\Theta_H/T}}\Big)\\
&amp;= \frac{5Nk_BT}{2}-Nk_B\Theta_H\frac{1}{e^{\Theta_H/T}-1}
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求系统的等容热容 <span class="tex-math">C_{A,H}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">C_{AH}=\Big(\frac{\partial U}{\partial T}\Big)_{AH}=\frac{5Nk_B}{2}-Nk_B\Big(\frac{\Theta_H}{T}\Big)^2\frac{e^{\Theta_H/T}}{(e^{\Theta_H/T}-1)^2}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>利用以上结果，解释为何在实验室中研究气体性质时通常不需要考虑重力的影响。典型气体原子质量 <span class="tex-math">m\sim5\times10^{-26}</span> kg，<span class="tex-math">k_B=1.38\times10^{-23}</span> J/K。</p>
<p><strong>【解答】</strong> 在实验室里，<span class="tex-math">H\sim1</span> m，<span class="tex-math">\Theta_H=mgH/k_B\sim0.05</span> K。因此一般有 <span class="tex-math">\Theta_H/T\ll1</span>， <span class="tex-math tex-display">\begin{align*}
U &amp;\simeq \frac{5Nk_BT}{2}-Nk_B\Theta_H\frac{1}{\Theta_H/T}=\frac{3Nk_BT}{2}\\
C_{AH} &amp;\simeq \frac{5Nk_B}{2}-Nk_B\Big(\frac{\Theta_H}{T}\Big)^2\frac{1}{(\Theta_H/T)^2}=\frac{3Nk_B}{2}
\end{align*}</span> 因此在实验室中可以忽略重力的作用。</p>
</dd>
</dl>
</dd>
</dl>
</div>
