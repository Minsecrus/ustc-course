---
title: "2023 年春季学期现代原子与分子物理导论期末试卷参考解答"
---

# 2023 年春季学期现代原子与分子物理导论期末试卷参考解答

<div class="exam-links">

阅读：[试题](/physics/intro-atomic-molecular-physics/2023-spring-final) / **答案** / [试题+答案](/physics/intro-atomic-molecular-physics/2023-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/intro-atomic-molecular-physics/pdf/2023-spring-final-answers.pdf) · [⬇️ 下载 PDF（910 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/intro-atomic-molecular-physics/pdf/2023-spring-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/intro-atomic-molecular-physics/latex/2023-spring-final/2023-spring-final.tex)

</div>

## 已知公式与常数

<div class="exam-body" v-pre>
<p>玻尔磁矩 <span class="tex-math">\mu_B = h\times 14\ \mathrm{GHz/T}</span>，<span class="tex-math">h</span> 是普朗克常数。</p>
<p>投影定理 <span class="tex-math">\langle m'|\mathbf{V}|m\rangle = \dfrac{\mathbf{V}\cdot\mathbf{J}}{J(J+1)}\langle m'|\bm{J}|m\rangle</span>。</p>
<p>类氢原子 <span class="tex-math">n</span>s 态波函数在原子核处分布 <span class="tex-math">\psi(0) = \dfrac{1}{\sqrt{\pi}}\left(\dfrac{Z}{na_0}\right)^{3/2}</span>，<span class="tex-math">a_0</span> 为玻尔半径。</p>
<p><strong>超精细结构 A、B 系数</strong>： <span class="tex-math tex-display">E = A\,\bm{I}\cdot\bm{J} + B\,\frac{3(\bm{I}\cdot\bm{J})^2+\frac{3}{2}(\bm{I}\cdot\bm{J})-I(I+1)J(J+1)}{2I(2I-1)J(2J-1)}</span> 当 <span class="tex-math">L=0</span> 时，<span class="tex-math">A = \dfrac{4\mu_0}{3\pi}\mu_B g_I\mu_N\left(\dfrac{Z}{na_0}\right)^3</span>；</p>
<p>当 <span class="tex-math">L\neq 0</span> 时，<span class="tex-math">A = \dfrac{\mu_0}{2\pi}\mu_B g_I\mu_N\dfrac{1}{J(J+1)}\dfrac{1}{L+1/2}\left(\dfrac{Z}{na_0}\right)^3</span>。</p>
<p><strong>Breit-Rabi 公式（忽略核磁矩）</strong>： <span class="tex-math tex-display">E_{F=I\pm 1/2} = -\frac{\Delta E_{hfs}}{2(2I+1)} \pm \frac{\Delta E_{hfs}}{2}\left(1+\frac{4mx}{2I+1}+x^2\right)^{\frac{1}{2}},</span> 这里，<span class="tex-math">x = \dfrac{g_J\mu_B B}{\Delta E_{hfs}}</span>，<span class="tex-math">\Delta E_{hfs}</span> 是超精细分裂能量。</p>
<p><strong>Rb 原子参数</strong>：</p>
<div class="center">
<table>
<tbody>
<tr>
<td style="text-align: left;"><span class="tex-math">^{87}</span>Rb 核自旋</td>
<td style="text-align: left;"><span class="tex-math">I=3/2</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">^{87}</span>Rb 基态超精细分裂频率</td>
<td style="text-align: left;"><span class="tex-math">\Delta E/h = 6.8\ \mathrm{GHz}</span></td>
</tr>
</tbody>
</table>
</div>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/intro-atomic-molecular-physics/2023-spring-final-answers-img-01.png" alt="图 1" loading="lazy" /></span></div>
<p>图 1CG 系数表</p>
</div>
</div>

## 试题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>超精细分裂为 <span class="tex-math">E=A\bm{I}\cdot\bm{J}=E = A\bm{I}\cdot\bm{J} = \dfrac{1}{2}A[F(F+1)-I(I+1)-J(J+1)]</span>（2 分）</p>
<p>对 <span class="tex-math">n</span>S 态，<span class="tex-math">A_{nL,J}=\dfrac{4\mu_0}{3\pi}\mu_B g_I\mu_N\left(\dfrac{1}{na_0}\right)^3</span>，对 <span class="tex-math">n</span>P 态，<span class="tex-math">A_{nL,J}=\dfrac{\mu_0}{3\pi}\mu_B g_I\mu_N\dfrac{1}{J(J+1)}\left(\dfrac{1}{na_0}\right)^3</span>。</p>
<p>对 <span class="tex-math">1\mathrm{S}_{1/2}</span>，<span class="tex-math">\Delta E = A_{10,1/2} = \dfrac{4\mu_0}{3\pi}\mu_B g_I\mu_N\left(\dfrac{1}{a_0}\right)^3</span>（3 分）</p>
<p>对 <span class="tex-math">2\mathrm{S}_{1/2}</span>，<span class="tex-math">\Delta E = A_{20,1/2} = \dfrac{\mu_0}{6\pi}\mu_B g_I\mu_N\left(\dfrac{1}{a_0}\right)^3</span>（3 分）</p>
<p>对 <span class="tex-math">2\mathrm{P}_{1/2}</span>，<span class="tex-math">\Delta E = A_{21,1/2} = \dfrac{\mu_0}{18\pi}\mu_B g_I\mu_N\left(\dfrac{1}{a_0}\right)^3</span>（3 分）</p>
<p>对 <span class="tex-math">2\mathrm{P}_{3/2}</span>，<span class="tex-math">\Delta E = 2A_{21,3/2} = \dfrac{\mu_0}{45\pi}\mu_B g_I\mu_N\left(\dfrac{1}{a_0}\right)^3</span>（3 分）</p>
<p>所以，四个能级的超精细分裂的比值为：<span class="tex-math">120:15:5:2</span>（1 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（a）<span class="tex-math">H_B = -\bm{\mu}\cdot\bm{B} = g_F\mu_B\bm{F}\cdot\bm{B} = (g_J\mu_B\bm{J}-g_I\mu_N\bm{I})\cdot\bm{B}</span></p>
<p>在忽略核磁矩的情况下，由投影定理得： <span class="tex-math tex-display">g_F = \frac{\bm{J}\cdot\bm{F}}{F(F+1)}g_J = \frac{F(F+1)+J(J+1)-I(I+1)}{2F(F+1)}g_J = \frac{g_J}{2}\quad\text{（2 分）}</span> 进一步由投影定理得： <span class="tex-math tex-display">g_J = \frac{\bm{L}\cdot\bm{J}}{J(J+1)}g_L + \frac{\bm{S}\cdot\bm{J}}{J(J+1)}g_s = \frac{4}{3}\quad\text{（2 分）}</span> 综合得，<span class="tex-math">g_F = 2/3</span>（2 分）</p>
<p>（b）根据 Breit-Rabi 公式： <span class="tex-math tex-display">\begin{align*}
E_{F=2,m_F=0} &amp;= -\frac{\Delta E_{hfs}}{2(2I+1)} + \frac{\Delta E_{hfs}}{2}\left(1+\left(\frac{g_J\mu_B B}{\Delta E_{hfs}}\right)^2\right)^{\frac{1}{2}}\\
E_{F=1,m_F=0} &amp;= -\frac{\Delta E_{hfs}}{2(2I+1)} - \frac{\Delta E_{hfs}}{2}\left(1+\left(\frac{g_J\mu_B B}{\Delta E_{hfs}}\right)^2\right)^{\frac{1}{2}}
\end{align*}</span> 对基态，有 <span class="tex-math">g_J = g_s = 2</span>（2 分）</p>
<p>综合得： <span class="tex-math tex-display">\Delta E = \Delta E_{hfs}\left(1+\left(\frac{g_J\mu_B B}{\Delta E_{hfs}}\right)^2\right)^{\frac{1}{2}} \approx \Delta E_{hfs} + \frac{2(\mu_B B)^2}{\Delta E_{hfs}}\quad\text{（2 分）}</span> 所以二阶塞曼效应为：<span class="tex-math">h\delta f = \dfrac{2(\mu_B B)^2}{\Delta E_{hfs}}</span>（2 分）</p>
<p>这样有，<span class="tex-math">\delta f = \dfrac{2(\mu_B B)^2}{h\Delta E_{hfs}} = 576\ \mathrm{Hz}</span>（2 分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（a）类比于引力，半径为 <span class="tex-math">R</span> 的电荷 <span class="tex-math">Ze</span> 对距离为 <span class="tex-math">r</span> 的电子的库伦作用力为： <span class="tex-math tex-display">\begin{align*}
F &amp;= -\frac{Ze^2}{4\pi\varepsilon_0 r^2}, &amp;&amp; r&gt;R\\
F &amp;= -\frac{Ze^2}{4\pi\varepsilon_0 r^2}\left(\frac{r}{R}\right)^3 = -\frac{Ze^2 r}{4\pi\varepsilon_0 R^3}, &amp;&amp; r\le R\quad\text{（2 分）}
\end{align*}</span> 对上式积分得到： <span class="tex-math tex-display">\begin{align*}
V(r) &amp;= \frac{Ze}{4\pi\varepsilon_0 r}, &amp;&amp; r&gt;R\quad\text{（2 分）}\\
V(r) &amp;= -\frac{Ze}{4\pi\varepsilon_0}\frac{1}{2R}\left(\frac{r^2}{R^2}-3\right), &amp;&amp; r\le R\quad\text{（2 分）}
\end{align*}</span> （b）相对于核的点电荷模型，由非点状结构的核模型引入的哈密顿量的修正为： <span class="tex-math tex-display">\begin{align*}
H' &amp;= \frac{Ze^2}{4\pi\varepsilon_0}\frac{1}{2R}\left(\frac{r^2}{R^2}-3+\frac{2R}{r}\right), &amp;&amp; r\le R\\
H' &amp;= 0, &amp;&amp; r&gt;R\quad\text{（3 分）}
\end{align*}</span> 由此得到的对 <span class="tex-math">n</span>S 态的能量修正为 <span class="tex-math tex-display">\begin{align*}
\Delta E &amp;= \langle ns|H'|ns\rangle = 4\pi\int_0^R |\psi_{ns}(0)|^2 H' r^2\,\mathrm{d}r\quad\text{（2 分）}\\
&amp;= 4\left(\frac{Z}{na_0}\right)^3\int_0^R \frac{Ze^2}{4\pi\varepsilon_0}\frac{1}{2R}\left(\frac{r^2}{R^2}-3+\frac{2R}{r}\right)r^2\,\mathrm{d}r = \frac{Z^4e^2}{10\pi\varepsilon_0}\frac{R^2}{n^3a_0^3}\quad\text{（2 分）}
\end{align*}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（a）光谱中的多普勒展宽是由于运动的原子会产生多普勒频移（2 分），而原子速度又呈现麦克斯韦分布（2 分），所以原子共振线的多普勒频移也呈现出与速度相关的的分布，这个分布就是多普勒展宽的来源。</p>
<p>（b）光谱的功率展宽呈洛伦兹线型（2 分），而多普勒展宽呈高斯线型（2 分）。</p>
<p>（c）饱和吸收光谱中，波长相同的一束强光与一束弱光相向传播。（2 分）</p>
<p>对速度不为零的原子来说，其感受到的强光与弱光的多普勒频移相反，不会同时发生共振吸收的情况。当激光频率扫描时，弱光的透射呈现多普勒展宽的背景信号。（1 分）</p>
<p>而速度趋于零的那一部分原子，它的多普勒效应相对于自然展宽可以忽略，这样它们可以同时共振地与两束光相互作用。在强光作用下，与该光共振的速度为零的原子的跃迁趋于饱和，而弱光的透射会增强。这样，在饱和吸收光谱中，原子光谱在多普勒展宽的背景上会在共振位置附近出现一个受限于功率展宽的窄峰。（3 分）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（a）偶极近似就是在跃迁波长远大于原子等效尺寸（波尔半径）的情况下，将跃迁矩阵元中的 <span class="tex-math">\mathrm{e}^{ikr}</span> 近似为 1。（成立条件 2 分，近似结果 2 分）</p>
<p>（b）在电偶极跃迁条件下，<span class="tex-math">|5\mathrm{S}_{1/2}\ F=1, m_F=1\rangle</span> 可以跃迁到：<span class="tex-math">|5\mathrm{P}_{3/2}\ F=0, m_F=0\rangle</span>，<span class="tex-math">|5\mathrm{P}_{3/2}\ F=1, m_F=0\rangle</span>，<span class="tex-math">|5\mathrm{P}_{3/2}\ F=1, m_F=1\rangle</span>，<span class="tex-math">|5\mathrm{P}_{3/2}\ F=2, m_F=0\rangle</span>，<span class="tex-math">|5\mathrm{P}_{3/2}\ F=2, m_F=1\rangle</span>，<span class="tex-math">|5\mathrm{P}_{3/2}\ F=2, m_F=2\rangle</span>（写对一个态给 1 分，写错一个扣 1 分）</p>
<p>（c）磁光阱中，激光波长应该选在 <span class="tex-math">|5\mathrm{S}_{1/2}\ F=2, m_F=\pm 2\rangle</span> 到 <span class="tex-math">|5\mathrm{S}_{1/2}\ F=3, m_F=\pm 3\rangle</span>（原文如此）跃迁波长的红失谐位置（跃迁的 <span class="tex-math">m_F</span> 写成单一正号或负号都可以，跃迁写对给 2 分，红失谐写对给 2 分）。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>根据 CG 系数表，有： <span class="tex-math tex-display">\begin{align*}
|5\mathrm{P}_{3/2}\ F=1, m_F=1\rangle ={}&amp; \sqrt{\tfrac{3}{10}}\,|J=3/2, m_J=3/2, I=3/2, m_I=-1/2\rangle\\
&amp;- \sqrt{\tfrac{2}{5}}\,|J=3/2, m_J=1/2, I=3/2, m_I=1/2\rangle\\
&amp;+\sqrt{\tfrac{3}{10}}\,|J=3/2, m_J=-1/2, I=3/2, m_I=3/2\rangle\quad\text{（2 分）}\\[4pt]
|5\mathrm{S}_{1/2}\ F=1, m_F=0\rangle ={}&amp; -\sqrt{\tfrac{1}{2}}\,|J=1/2, m_J=1/2, I=3/2, m_I=-1/2\rangle\\
&amp;+ \sqrt{\tfrac{1}{2}}\,|J=1/2, m_J=-1/2, I=3/2, m_I=1/2\rangle\quad\text{（2 分）}\\[4pt]
|5\mathrm{S}_{1/2}\ F=1, m_F=1\rangle ={}&amp; -\tfrac{1}{2}\,|J=1/2, m_J=1/2, I=3/2, m_I=1/2\rangle\\
&amp;+ \tfrac{\sqrt{3}}{2}\,|J=1/2, m_J=-1/2, I=3/2, m_I=3/2\rangle\quad\text{（2 分）}
\end{align*}</span> <span class="tex-math">|5\mathrm{P}_{3/2}\ F=1, m_F=1\rangle</span> 到 <span class="tex-math">|5\mathrm{S}_{1/2}\ F=1, m_F=0\rangle</span> 的跃迁为 <span class="tex-math">\sigma</span>-跃迁，跃迁矩阵元为： <span class="tex-math tex-display">\begin{align*}
&amp;\langle 5\mathrm{S}_{1/2}\ F=1, m_F=0|1,-1|5\mathrm{P}_{3/2}\ F=1, m_F=1\rangle\\
&amp;\quad= -\sqrt{\tfrac{3}{20}}\,\langle J=1/2, m_J=1/2|1,-1|J=3/2, m_J=3/2\rangle\\
&amp;\qquad - \sqrt{\tfrac{1}{5}}\,\langle J=1/2, m_J=-1/2|1,-1|J=3/2, m_J=1/2\rangle = -\sqrt{\tfrac{5}{24}}\,C\quad\text{（2 分）}
\end{align*}</span> <span class="tex-math">|5\mathrm{P}_{3/2}\ F=1, m_F=1\rangle</span> 到 <span class="tex-math">|5\mathrm{S}_{1/2}\ F=1, m_F=1\rangle</span> 的跃迁为 <span class="tex-math">\pi</span> 跃迁，跃迁矩阵元为： <span class="tex-math tex-display">\begin{align*}
&amp;\langle 5\mathrm{S}_{1/2}\ F=1, m_F=1|1,0|5\mathrm{P}_{3/2}\ F=1, m_F=1\rangle\\
&amp;\quad= \sqrt{\tfrac{1}{10}}\,\langle J=1/2, m_J=1/2|1,0|J=3/2, m_J=1/2\rangle\\
&amp;\qquad + \tfrac{3}{2}\sqrt{\tfrac{1}{10}}\,\langle J=1/2, m_J=-1/2|1,0|J=3/2, m_J=-1/2\rangle = -\sqrt{\tfrac{5}{24}}\,C\quad\text{（2 分）}
\end{align*}</span> 所以，二者的跃迁几率比值为 <span class="tex-math">1:1</span>（2 分）</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（a）系统的哈密顿量为： <span class="tex-math tex-display">H = \hbar\begin{pmatrix} \omega_1 &amp; -\Omega_R\cos(\omega t+\phi_1)\\ -\Omega_R\cos(\omega t+\phi_1) &amp; \omega_2 \end{pmatrix}</span> 根据薛定谔方程，系统的演化为： <span class="tex-math tex-display">i\hbar\frac{\partial}{\partial t}|\psi(t)\rangle = H|\psi(t)\rangle</span> 从而有： <span class="tex-math tex-display">\begin{pmatrix} \dot{C}_1(t)\\ \dot{C}_2(t) \end{pmatrix} = \begin{pmatrix} -i\omega_1 C_1(t) + i\Omega_R\cos(\omega t+\phi_1)\,C_2(t)\\ -i\omega_2 C_2(t) + i\Omega_R\cos(\omega t+\phi_1)\,C_1(t) \end{pmatrix}\quad\text{（4 分）}</span> 作代换 <span class="tex-math">C_i(t) = c_i(t)\mathrm{e}^{-i\omega_i t}</span>，略去高频振荡部分（旋转波近似），得： <span class="tex-math tex-display">\begin{pmatrix} \dot{c}_1(t)\\ \dot{c}_2(t) \end{pmatrix} = \begin{pmatrix} i\frac{\Omega_R}{2}c_2(t)\mathrm{e}^{-i(\omega-\omega_0)t-i\phi_1}\\ i\frac{\Omega_R}{2}c_1(t)\mathrm{e}^{i(\omega-\omega_0)t+i\phi_1} \end{pmatrix} = \begin{pmatrix} i\frac{\Omega_R}{2}c_2(t)\mathrm{e}^{i\Delta t-i\phi_1}\\ i\frac{\Omega_R}{2}c_1(t)\mathrm{e}^{-i\Delta t+i\phi_1} \end{pmatrix}\quad\text{（4 分）}</span></p>
<p>（b）根据 <span class="tex-math">C_1(0)=1</span>，<span class="tex-math">C_2(0)=0</span>，在 <span class="tex-math">t=T_1</span> 时，由所给的表达式有： <span class="tex-math tex-display">\begin{align*}
C_1(T_1) &amp;= \left\{\left[\cos\left(\frac{\Omega T_1}{2}\right) - i\frac{\Delta}{\Omega}\sin\left(\frac{\Omega T_1}{2}\right)\right]\right\}\mathrm{e}^{\frac{i\Delta T_1}{2}-i\omega_1 T_1}\quad\text{（1 分）}\\
C_2(T_1) &amp;= \left\{i\frac{\Omega_R}{\Omega}\mathrm{e}^{i\phi_1}\sin\left(\frac{\Omega T_1}{2}\right)\right\}\mathrm{e}^{-\frac{i\Delta T_1}{2}-i\omega_2 T_1}\quad\text{（1 分）}
\end{align*}</span> 在 <span class="tex-math">t=T_1</span> 到 <span class="tex-math">T_1+T_2</span> 的过程中，原子自由演化： <span class="tex-math tex-display">\begin{align*}
C_1(T_1+T_2) &amp;= \left\{\left[\cos\left(\frac{\Omega T_1}{2}\right) - i\frac{\Delta}{\Omega}\sin\left(\frac{\Omega T_1}{2}\right)\right]\right\}\mathrm{e}^{\frac{i\Delta T_1}{2}-i\omega_1(T_1+T_2)}\quad\text{（2 分）}\\
C_2(T_1+T_2) &amp;= \left\{i\frac{\Omega_R}{\Omega}\mathrm{e}^{i\phi_1}\sin\left(\frac{\Omega T_1}{2}\right)\right\}\mathrm{e}^{-\frac{i\Delta T_1}{2}-i\omega_2(T_1+T_2)}\quad\text{（2 分）}
\end{align*}</span> 从 <span class="tex-math">t=T_1+T_2</span> 开始，又可以使用（b）中给出的演化结果，但需要使用 <span class="tex-math">C_i(T_1+T_2)</span> 作为 <span class="tex-math">C_i(0)</span>，以及将场的初始相位换为区间二的电场在 <span class="tex-math">t=T_1+T_2</span> 时的相位 <span class="tex-math">\omega(T_1+T_2)+\phi_2</span>。在 <span class="tex-math">t=2T_1+T_2</span> 时 <span class="tex-math tex-display">\begin{align*}
C_2(2T_1+T_2) ={}&amp; \Bigg\{i\frac{\Omega_R}{\Omega}\mathrm{e}^{i\phi_1}\sin\left(\frac{\Omega T_1}{2}\right)\left[\cos\left(\frac{\Omega T_1}{2}\right) + i\frac{\Delta}{\Omega}\sin\left(\frac{\Omega T_1}{2}\right)\right]\\
&amp;\qquad\times\mathrm{e}^{-\frac{i\Delta T_1}{2}-i\omega_2(T_1+T_2)}\\
&amp;+ i\frac{\Omega_R}{\Omega}\mathrm{e}^{i[\omega(T_1+T_2)+\phi_2]}\left[\cos\left(\frac{\Omega T_1}{2}\right) - i\frac{\Delta}{\Omega}\sin\left(\frac{\Omega T_1}{2}\right)\right]\\
&amp;\qquad\times\sin\left(\frac{\Omega T_1}{2}\right)\mathrm{e}^{\frac{i\Delta T_1}{2}-i\omega_1(T_1+T_2)}\Bigg\}\mathrm{e}^{-\frac{i\Delta T_1}{2}-i\omega_2 T_1}\\
={}&amp; i\frac{\Omega_R}{\Omega}\mathrm{e}^{i\phi_1}\sin\left(\frac{\Omega T_1}{2}\right)\mathrm{e}^{-i\Delta T_1-i\omega_2(2T_1+T_2)}\Bigg\{\left[\cos\left(\frac{\Omega T_1}{2}\right) + i\frac{\Delta}{\Omega}\sin\left(\frac{\Omega T_1}{2}\right)\right]\\
&amp;+ \mathrm{e}^{i\Delta\phi}\mathrm{e}^{-i\Delta T_2}\left[\cos\left(\frac{\Omega T_1}{2}\right) - i\frac{\Delta}{\Omega}\sin\left(\frac{\Omega T_1}{2}\right)\right]\Bigg\}\quad\text{（4 分）}
\end{align*}</span></p>
</dd>
</dl>
</div>
