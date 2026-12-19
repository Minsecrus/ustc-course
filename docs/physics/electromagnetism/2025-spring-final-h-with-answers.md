---
title: "2025 年春季学期电磁学（H）期末试卷（回忆版）及参考解答"
---

# 2025 年春季学期电磁学（H）期末试卷（回忆版）及参考解答

<div class="exam-links">

[试题](/physics/electromagnetism/2025-spring-final-h) / [答案](/physics/electromagnetism/2025-spring-final-h-answers) / **试题+答案** · [下载 PDF（124 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/electromagnetism/pdf/2025-spring-final-h-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electromagnetism/latex/2025-spring-final-h/2025-spring-final-h.tex)

</div>

<div class="exam-body" v-pre>
<p><span class="exam-recall-note">（回忆版注：本试卷为中国科学技术大学 2025 年春季学期电磁学 H 课程试卷，出题人为叶邦角教授等。本卷为整理者的回忆版本，难免有错误或疏漏，解答也有值得商榷之处。）</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>一电阻率和粗细均匀导体圆环半径为 <span class="tex-math">R</span>，以环心建立极坐标在 <span class="tex-math">\theta=0</span> 位置，用直导线从无穷远处沿径向引入电流 <span class="tex-math">I</span>，并在 <span class="tex-math">\theta=\theta_0</span> 位置，用另一根直导线从环上将电流沿径向引向无穷远处。求环心处磁感应强度。</p>
<p><strong>【解答】</strong> 两根直导线在环心显然不产生磁场。考虑圆环上的电流，两侧的电阻之比为 <span class="tex-math">\theta_0:\left(2\pi-\theta_0\right)</span>，则电流之比为 <span class="tex-math">\left(2\pi-\theta_0\right):\theta_0</span>。又由于两边的长度之比恰好是 <span class="tex-math">\theta_0:\left(2\pi-\theta_0\right)</span>，所以两边产生的磁场大小恰好相等，而方向相反，则环心处没有磁场。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>空间中有一导体空心圆筒半径 <span class="tex-math">R</span>，周围的空间被分为三块，绝对磁导率分别为 <span class="tex-math">\mu_1,\mu_2,\mu_3</span>，且相对圆心的张角分别为 <span class="tex-math">\theta_1,\theta_2,\theta_3</span>，现在在圆筒上沿轴向通电流 <span class="tex-math">I</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electromagnetism/2025-spring-final-h-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>求三个介质内的磁感应强度和磁场强度分布。</p>
<p><strong>【解答】</strong> 由于磁感应强度在分界面上的法向连续性，三个介质中的磁感应强度相同为 <span class="tex-math">B</span>，根据磁场强度的环路定理有： <span class="tex-math tex-display">\oint\boldsymbol{H}\cdot\mathrm{d}\boldsymbol{l}=\left(\frac{\theta_1}{\mu_1}+\frac{\theta_2}{\mu_2}+\frac{\theta_3}{\mu_3}\right)Br=I\quad\Rightarrow \quad B=\frac{I}{\left(\frac{\theta_1}{\mu_1}+\frac{\theta_2}{\mu_2}+\frac{\theta_3}{\mu_3}\right)r}</span> 各个区域的磁场强度也容易求出： <span class="tex-math tex-display">H_i=\frac{B}{\mu_i}=\frac{\frac{1}{\mu_i} I}{\left(\frac{\theta_1}{\mu_1}+\frac{\theta_2}{\mu_2}+\frac{\theta_3}{\mu_3}\right)r}</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>求圆筒表面各个区域的自由电流和磁化电流分布。</p>
<p><strong>【解答】</strong> 自由电流分布可以通过磁场强度的边值关系 <span class="tex-math">\Delta\boldsymbol{H}\times \boldsymbol{n} =\boldsymbol{i}^\text{cond}</span> 求出，这里研究圆筒表面，由于筒内部无磁场，有： <span class="tex-math tex-display">i_i^\text{cond}=H_i\left(r=R\right)=\frac{\frac{1}{\mu_i} I}{\left(\frac{\theta_1}{\mu_1}+\frac{\theta_2}{\mu_2}+\frac{\theta_3}{\mu_3}\right)R}</span> 要求磁化电流，可以先求磁化强度： <span class="tex-math tex-display">M_i=\frac{\mu_i-\mu_0}{\mu_0}H_i=\frac{\left(\frac{1}{\mu_0}-\frac{1}{\mu_i}\right) I}{\left(\frac{\theta_1}{\mu_1}+\frac{\theta_2}{\mu_2}+\frac{\theta_3}{\mu_3}\right)r}</span> 则根据 <span class="tex-math">\boldsymbol{M}\times \boldsymbol{n}=\boldsymbol{i}^\text{mag}</span> 磁化电流面密度为： <span class="tex-math tex-display">i_i^\text{mag}=M\left(r=R\right)=\frac{\mu_i-\mu_0}{\mu_0}H_i=\frac{\left(\frac{1}{\mu_0}-\frac{1}{\mu_i}\right) I}{\left(\frac{\theta_1}{\mu_1}+\frac{\theta_2}{\mu_2}+\frac{\theta_3}{\mu_3}\right)R}</span></p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>真空中的同轴电缆，内外半径分别为 <span class="tex-math">a,b</span> 且为薄圆筒。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>向内外圆筒中分别输入方向相反电流 <span class="tex-math">I</span>，求空间中磁感应强度分布以及同轴电缆的单位长度自感。</p>
<p><strong>【解答】</strong> 磁感应强度： <span class="tex-math tex-display">B\left(r\right)=
\begin{dcases}
0&amp;r&lt;a\\
\frac{\mu_0 I}{2\pi r}&amp;a&lt;r&lt;b\\
0&amp;r&gt;b
\end{dcases}</span> 单位长度电感为： <span class="tex-math tex-display">L=\frac{\int_a^b \frac{\mu_0 I}{2\pi r}\mathrm{d}r}{I}=\frac{\mu_0}{2\pi}\ln\frac{b}{a}</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>现在把电流改为一个随时间变化的电流，变化率恒定为 <span class="tex-math">k</span>，已知半径 <span class="tex-math">r=a</span> 处涡旋电场强度为 <span class="tex-math">E_a</span>，求涡旋电场。</p>
<p><strong>【解答】</strong> 由于 <span class="tex-math">r&lt;a</span> 内部无磁场，因此电场无散无旋，又由于边界上为恒定值 <span class="tex-math">E_a</span>，则内部电场为恒定值 <span class="tex-math">E=E_a</span>，同理外部也是匀强电场 <span class="tex-math">E=E_b</span>。考虑两个筒之间的部分，做一个纵截面内的长方形环路，从 <span class="tex-math">a</span> 到 <span class="tex-math">r</span>，长度为 <span class="tex-math">l</span>，对它列涡旋电场的环路定理有 <span class="tex-math">\oint \boldsymbol{E}\cdot\mathrm{d}\boldsymbol{l}=-\iint\frac{\partial}{\partial t}\boldsymbol{B}\cdot\mathrm{d}\boldsymbol{S}</span>，有： <span class="tex-math tex-display">El-E_a l=\int_a^r \frac{\partial}{\partial t}B\left(r^\prime\right)l\,\mathrm{d}r^\prime=\frac{\mu_0 kl}{2\pi}\ln\frac{r}{a}\quad\Rightarrow\quad E\left(r\right)=E_a+\frac{\mu_0 k}{2\pi}\ln\frac{r}{a}</span> 代入 <span class="tex-math">r=b</span> 可以算出 <span class="tex-math">E_b=E_a+\frac{\mu_0 k}{2\pi}\ln\frac{b}{a}</span>，这也就是外部的匀强电场的场强。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>在一个半径为 <span class="tex-math">R</span> 球面上均匀地布置 <span class="tex-math">N\gg 1</span> 个经线圈导线，现在北极点发出电流 <span class="tex-math">I</span>，流过这些经线后在南极汇合。设 A,B 两点在赤道面上，分别距离球心 <span class="tex-math">a,b</span> 且有 <span class="tex-math">a&lt;R&lt;b</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electromagnetism/2025-spring-final-h-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>求 A,B 两点的位移电流密度。</p>
<p><strong>【解答】</strong> 由于北极点总是流出电流，南极点总是流入电流，两个极点都有电荷的积累。设南极点的积累电荷为 <span class="tex-math">Q=Q\left(t\right)</span>，则有 <span class="tex-math">I=\frac{\mathrm{d}Q}{\mathrm{d}t}</span>。则 A,B 两点的位移电流是由于南北极点在场点产生的电场随时间变化导致。所以我们先求 A,B 点电场： <span class="tex-math tex-display">\begin{align*}
\boldsymbol{E}_\text{A}&amp;=\frac{1}{4\pi\varepsilon_0}\frac{2QR}{\left(R^2+a^2\right)^{\frac{3}{2}}}\boldsymbol{e}_z\\
\boldsymbol{E}_\text{B}&amp;=\frac{1}{4\pi\varepsilon_0}\frac{2QR}{\left(R^2+b^2\right)^{\frac{3}{2}}}\boldsymbol{e}_z
\end{align*}</span> 则位移电流密度为： <span class="tex-math tex-display">\begin{align*}
\boldsymbol{j}_\text{A}^\text{D}&amp;=\varepsilon_0\frac{\partial }{\partial t}\boldsymbol{E}_\text{A}=\frac{1}{4\pi}\frac{2IR}{\left(R^2+a^2\right)^{\frac{3}{2}}}\boldsymbol{e}_z\\
\boldsymbol{j}_\text{B}^\text{D}&amp;=\varepsilon_0\frac{\partial }{\partial t}\boldsymbol{E}_\text{B}=\frac{1}{4\pi}\frac{2IR}{\left(R^2+b^2\right)^{\frac{3}{2}}}\boldsymbol{e}_z
\end{align*}</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>求 A,B 两点的磁场。</p>
<p><strong>【解答】</strong> 求磁场用环路定理 <span class="tex-math">\oint \boldsymbol{B}\cdot\mathrm{d}\boldsymbol{l}=\mu_0\iint\left(\boldsymbol{j}^\text{cond}+\boldsymbol{j}^\text{D}\right)\cdot \mathrm{d}\boldsymbol{S}</span>。对于 A 点，取半径 <span class="tex-math">a</span> 的环路，中间没有传导电流，故只要计算位移电流的通量（上一问已经算出了 <span class="tex-math">a</span> 处的位移电流密度，只要将 <span class="tex-math">a</span> 改为 <span class="tex-math">r</span> 即为球内赤道面上任意一点的位移电流密度）： <span class="tex-math tex-display">\begin{gather*}
2\pi a B_\text{A}=\mu_0\int_0^a \frac{1}{4\pi}\frac{2IR}{\left(R^2+r^2\right)^{\frac{3}{2}}} 2\pi r\,\mathrm{d}r=\mu_0 I\left(1-\frac{R}{\sqrt{R^2+a^2}}\right)\\
\Rightarrow \quad \boldsymbol{B}_\text{A}=\frac{\mu_0 I}{2\pi a}\left(1-\frac{R}{\sqrt{R^2+a^2}}\right)\boldsymbol{e}_\phi
\end{gather*}</span> B 点同理，但是这里传导电流不再为零： <span class="tex-math tex-display">\begin{gather*}
2\pi b B_\text{B}=\mu_0\left(\int_0^b \frac{1}{4\pi}\frac{2IR}{\left(R^2+r^2\right)^{\frac{3}{2}}} 2\pi r\,\mathrm{d}r-I\right)=-\mu_0 I\frac{R}{\sqrt{R^2+b^2}}\\
\Rightarrow \quad \boldsymbol{B}_\text{B}=-\frac{\mu_0 I}{2\pi b}\frac{R}{\sqrt{R^2+b^2}}\boldsymbol{e}_\phi
\end{gather*}</span></p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>设 <span class="tex-math">t=0</span> 时刻南北极都没有净电荷且电流恒定，求任意时刻 A 点的能量密度和能流密度。</p>
<p><strong>【解答】</strong> 此时 <span class="tex-math">Q\left(t\right)=It</span>。计算能量密度： <span class="tex-math tex-display">\begin{align*}
w_\text{A}&amp;=\frac{1}{2}\varepsilon_0 \boldsymbol{E}_\text{A}^2+\frac{1}{2\mu_0}\boldsymbol{B}_\text{A}^2=\frac{I^2R^2t^2}{8\pi^2\varepsilon_0\left(R^2+a^2\right)^3}+\frac{\mu_0 I^2}{8\pi^2 a^2}\left(1-\frac{R}{\sqrt{R^2+a^2}}\right)^2\\
w_\text{B}&amp;=\frac{1}{2}\varepsilon_0 \boldsymbol{E}_\text{B}^2+\frac{1}{2\mu_0}\boldsymbol{B}_\text{B}^2=\frac{I^2R^2t^2}{8\pi^2\varepsilon_0\left(R^2+b^2\right)^3}+\frac{\mu_0 I^2R^2}{8\pi^2 b^2\left(R^2+b^2\right)}
\end{align*}</span> 计算能流密度： <span class="tex-math tex-display">\begin{align*}
\boldsymbol{S}_\text{A}&amp;=\boldsymbol{E}_\text{A}\times\frac{1}{\mu_0}\boldsymbol{B}_\text{A}=-\frac{I^2Rt}{4\pi^2\varepsilon_0\left(R^2+a^2\right)^{\frac{3}{2}}}\left(1-\frac{R}{\sqrt{R^2+a^2}}\right)\boldsymbol{e}_r\\
\boldsymbol{S}_\text{B}&amp;=\boldsymbol{E}_\text{B}\times\frac{1}{\mu_0}\boldsymbol{B}_\text{B}=\frac{I^2R^2t}{4\pi^2\varepsilon_0\left(R^2+a^2\right)^2}\boldsymbol{e}_r
\end{align*}</span> <span class="exam-errata">（勘误：按 <span class="tex-math">\boldsymbol{E}\times\boldsymbol{B}/\mu_0</span> 计算，<span class="tex-math">\boldsymbol{S}_\text{A}</span> 分母疑漏因子 <span class="tex-math">a</span>；<span class="tex-math">\boldsymbol{S}_\text{B}</span> 疑为 <span class="tex-math">\dfrac{I^2R^2t}{4\pi^2\varepsilon_0 b\left(R^2+b^2\right)^2}\boldsymbol{e}_r</span>）</span></p>
<p>原题只要求求出 A 点的能量密度和能流密度。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>如图，两个线圈匝数分别为 <span class="tex-math">N_1,N_2</span>，电流分别为 <span class="tex-math">I_1,I_2</span>，认为铁芯的相对磁导率 <span class="tex-math">\mu_\text{r} \gg 1</span>。有两处空气隙，尺寸相同，厚度为 <span class="tex-math">h</span>，正对面积为 <span class="tex-math">S</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electromagnetism/2025-spring-final-h-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>求两处缝隙分别的磁感应强度和磁场强度。</p>
<p><strong>【解答】</strong> 两处线圈的磁动势分别为 <span class="tex-math">E_{1}=N_1I_1</span>，<span class="tex-math">E_{2}=N_2I_2</span>，空气隙的磁阻均为 <span class="tex-math">R=\frac{h}{\mu_0 S}</span>，根据磁路定理列方程： <span class="tex-math tex-display">R\Phi_1=E_2,\qquad R\Phi_2=E_1+E_2</span> <span class="exam-errata">（勘误：第一式疑为 <span class="tex-math">R\Phi_1=E_1</span>，与下面 <span class="tex-math">\Phi_1</span> 的结果一致）</span></p>
<p>解得两个空气隙的磁通量： <span class="tex-math tex-display">\begin{align*}
\Phi_1&amp;=\frac{E_2}{R}=\frac{\mu_0 N_1 I_1}{h}S\\
\Phi_2&amp;=\frac{E_1+E_2}{R}=\frac{\mu_0 \left(N_1 I_1+N_2 I_2\right)}{h}S
\end{align*}</span> 因此可得磁感应强度和磁场强度： <span class="tex-math tex-display">\begin{align*}
B_1&amp;=\frac{\Phi_1}{S}=\frac{\mu_0 N_1 I_1}{h},&amp; H_1&amp;=\frac{B_1}{\mu_0}=\frac{N_1 I_1}{h}\\
B_2&amp;=\frac{\Phi_2}{S}=\frac{\mu_0 \left(N_1 I_1+N_2 I_2\right)}{h},&amp; H_2&amp;=\frac{B_2}{\mu_0}=\frac{N_1 I_1+N_2 I_2}{h}
\end{align*}</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>求两个线圈分别的自感以及互感。</p>
<p><strong>【解答】</strong> 将两个线圈分开看待，线圈 1 在自身中产生的磁通为 <span class="tex-math">\frac{2\mu_0 N_1 I_1}{h}S</span>，线圈 2 在自身中产生的磁通为 <span class="tex-math">\frac{\mu_0 N_2 I_2}{h}S</span>，则它们的自感分别为（要乘上自身的匝数得到全磁通）： <span class="tex-math tex-display">L_1=\frac{2\mu_0 N_1^2}{h}S,\qquad L_2=\frac{\mu_0 N_1^2}{h}S</span> <span class="exam-errata">（勘误：<span class="tex-math">L_2</span> 疑为 <span class="tex-math">\dfrac{\mu_0 N_2^2}{h}S</span>）</span></p>
<p>并且线圈 2 在线圈 1 中产生的磁通为 <span class="tex-math">\frac{\mu_0N_2 I_2}{h}S</span>，则互感为（也要乘上线圈 1 的匝数）： <span class="tex-math tex-display">M=\frac{\mu_0 N_1 N_2}{h}S</span></p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>求左边缝隙处上下铁芯之间的吸力。</p>
<p><strong>【解答】</strong> 求上下铁芯之间的引力，可用静磁压强公式： <span class="tex-math tex-display">F=w_m S=\frac{1}{2\mu_0}B_1^2 S=\frac{\mu_0 N_1^2 I_1^2 S^2}{2h^2}</span> <span class="exam-errata">（勘误：按中间式计算，最右端应为 <span class="tex-math">\dfrac{\mu_0 N_1^2 I_1^2 S}{2h^2}</span>）</span></p>
<p>另外也可以用磁荷观点以及电磁类比得到同样的结果，不再赘述。</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>在相对介电常数、相对磁导率分别为 <span class="tex-math">\varepsilon_\text{r},\mu_\text{r}</span> 的介质中有电磁波 <span class="tex-math">\boldsymbol{E}=\boldsymbol{E}_0\mathrm{e}^{-\mathrm{i}\left(\omega t-\boldsymbol{k}\cdot \boldsymbol{r}\right)}</span>，<span class="tex-math">\boldsymbol{B}=\boldsymbol{B}_0\mathrm{e}^{-\mathrm{i}\left(\omega t-\boldsymbol{k}\cdot \boldsymbol{r}\right)}</span>。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>证明 <span class="tex-math">\boldsymbol{k}\cdot\boldsymbol{E}=0</span>，<span class="tex-math">\boldsymbol{k}\cdot\boldsymbol{B}=0</span>。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>证明 <span class="tex-math">\sqrt{\varepsilon_0\varepsilon_\text{r}}E_0=\frac{B_0}{\sqrt{\mu_0\mu_\text{r}}}</span>。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>证明波速为 <span class="tex-math">v=\frac{c}{n}</span>，其中 <span class="tex-math">n=\frac{1}{\sqrt{\mu_\text{r}\varepsilon_\text{r}}}</span><span class="exam-errata">（勘误：应为 <span class="tex-math">n=\sqrt{\mu_\text{r}\varepsilon_\text{r}}</span>）</span>。</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p>求电磁波的能量密度 <span class="tex-math">w</span> 和能流密度 <span class="tex-math">S</span>。</p>
</dd>
<dt><span>(e)</span></dt>
<dd>
<p>证明 <span class="tex-math">\boldsymbol{S}=\frac{c}{n}w\boldsymbol{e}_{k}</span>，其中 <span class="tex-math">\boldsymbol{e}_{k}=\frac{\boldsymbol{k}}{k}</span> 为波矢方向的单位矢量。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 本题就是证明基本结论，在任意一本教科书上都能找到答案，在此略去。</p>
</dd>
</dl>
</div>
