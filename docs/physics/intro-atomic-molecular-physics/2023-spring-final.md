---
title: "2023 年春季学期现代原子与分子物理导论期末试卷"
---

# 2023 年春季学期现代原子与分子物理导论期末试卷

<div class="exam-links">

**试题** / [答案](/physics/intro-atomic-molecular-physics/2023-spring-final-answers) / [试题+答案](/physics/intro-atomic-molecular-physics/2023-spring-final-with-answers) · [下载 PDF（896 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/intro-atomic-molecular-physics/pdf/2023-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/intro-atomic-molecular-physics/latex/2023-spring-final/2023-spring-final.tex)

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
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/intro-atomic-molecular-physics/2023-spring-final-img-02.png" alt="图 2" loading="lazy" /></span></div>
<p>图 1CG 系数表</p>
</div>
</div>

## 试题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（15 分）考虑氢原子，根据首页给出的表达式和波函数形式，用 <span class="tex-math">\mu_B</span>、<span class="tex-math">\mu_0</span>、<span class="tex-math">\mu_N</span>、<span class="tex-math">g_I</span> 和 <span class="tex-math">a_0</span> 等参数表示 <span class="tex-math">1\mathrm{S}_{1/2}</span>，<span class="tex-math">2\mathrm{S}_{1/2}</span>，<span class="tex-math">2\mathrm{P}_{1/2}</span> 和 <span class="tex-math">2\mathrm{P}_{3/2}</span> 的超精细分裂能级差，以及四个超精细能级分裂的比值。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>考虑 <span class="tex-math">^{87}</span>Rb 原子，核磁矩的大小可以忽略。</p>
<p>（a）（6 分）计算 <span class="tex-math">|5\mathrm{P}_{3/2}, F=2\rangle</span> 的 <span class="tex-math">g</span> 因子。</p>
<p>（b）（8 分）在外磁场为 <span class="tex-math">B</span> 时，<span class="tex-math">5\mathrm{S}_{1/2}\,|F=1, m_F=0\rangle</span> 到 <span class="tex-math">5\mathrm{S}_{1/2}\,|F=2, m_F=0\rangle</span> 的跃迁能量 <span class="tex-math">\Delta E</span>。当 <span class="tex-math">B=10^{-4}\ \mathrm{T}</span> 时，请将 <span class="tex-math">\Delta E</span> 中二阶塞曼效应（跃迁能量中与磁场大小成平方关系的部分）写成 <span class="tex-math">h\delta f</span> 的形式，并给出 <span class="tex-math">\delta f</span> 的数值结果（结果误差需要在 10% 以内）。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（15 分）<span class="exam-errata">（勘误：原文标 <span class="tex-math">15</span> 分，各小问分值之和为 <span class="tex-math">13</span> 分）</span>考虑一类氢原子核模型为电荷均匀分布、半径为 <span class="tex-math">R</span> 的球体，设该原子核的总电荷为 <span class="tex-math">Ze</span>，无穷远处的电势为零，求</p>
<p>（a）（6 分）该原子核电势的径向分布函数 <span class="tex-math">V(r)</span>。</p>
<p>（b）（7 分）使用一阶微扰理论和首页给出的波函数形式，计算该非点电荷的原子核引起的 <span class="tex-math">n</span>S 态原子能级的变化。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>分析原子光谱中的多普勒展宽及其抑制机制。</p>
<p>（a）（4 分）请解释原子光谱中多普勒展宽产生的机制；</p>
<p>（b）（4 分）光谱的功率展宽和多普勒展宽分别单独呈什么线型？</p>
<p>（b）<span class="exam-note">（注：原卷小问标号重复，依解答应为（c））</span>（6 分）请简要解释饱和吸收光谱抑制多普勒展宽的原理。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（a）（4 分）解释什么是原子能级跃迁中的偶极近似，并给出其成立的条件？</p>
<p>（b）（6 分）在电偶极跃迁条件下，<span class="tex-math">^{87}</span>Rb <span class="tex-math">|5\mathrm{S}_{1/2}\ F=1, m_F=1\rangle</span> 可以跃迁到 <span class="tex-math">5\mathrm{P}_{3/2}</span> 上的哪些态？</p>
<p>（c）（4 分）在 <span class="tex-math">^{87}</span>Rb 磁光阱中，请解释冷却光的波长应该如何选择？</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（12 分）计算 <span class="tex-math">^{87}</span>Rb <span class="tex-math">|5\mathrm{P}_{3/2}\ F=1, m_F=1\rangle</span> 自发辐射到 <span class="tex-math">|5\mathrm{S}_{1/2}\ F=1, m_F=0\rangle</span> 与 <span class="tex-math">|5\mathrm{S}_{1/2}\ F=1, m_F=1\rangle</span> 的几率比值。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>如下图所示，从 <span class="tex-math">t=0</span> 开始，一速度为定值的原子束依次通过两个作用区间。设原子内部为无弛豫的二能级结构（<span class="tex-math">|1\rangle</span> 和 <span class="tex-math">|2\rangle</span>），两个能级的能量本征值分别为 <span class="tex-math">\hbar\omega_1</span> 和 <span class="tex-math">\hbar\omega_2</span>（<span class="tex-math">\omega_1&gt;\omega_2</span>），且 <span class="tex-math">\omega_0=\omega_1-\omega_2</span>。两个作用区域的振荡场频率均为 <span class="tex-math">\omega</span>，与原子共振跃迁的失谐为 <span class="tex-math">\Delta=\omega_0-\omega</span>，两个场的相位差别为 <span class="tex-math">\Delta\phi=\phi_2-\phi_1</span>。在两个作用区间，只考虑原子与电场的电偶极相互作用 <span class="tex-math">H_E=-e\mathbf{r}E</span>，且电场强度满足 <span class="tex-math">|\langle 2|e\mathbf{r}|1\rangle|E_0 = \hbar\Omega_R</span>。在薛定谔表象下，原子态的演化可以写成 <span class="tex-math">|\psi(t)\rangle = C_1(t)|1\rangle + C_2(t)|2\rangle</span>。求：</p>
<p>a.（8 分）列出在 <span class="tex-math">0\le t\le T_1</span> 时，<span class="tex-math">C_1(t)</span> 与 <span class="tex-math">C_2(t)</span> 的演化方程，以及作旋转波近似后新的方程；</p>
<p>b.（10 分）已知 <span class="tex-math">0\le t\le T_1</span> 时，<span class="tex-math">C_1(t)</span> 与 <span class="tex-math">C_2(t)</span> 的结果为： <span class="tex-math tex-display">\begin{align*}
C_1(t) &amp;= \left\{C_1(0)\left[\cos\left(\frac{\Omega t}{2}\right) - i\frac{\Delta}{\Omega}\sin\left(\frac{\Omega t}{2}\right)\right] + i\frac{\Omega_R}{\Omega}\mathrm{e}^{-i\phi(0)}C_2(0)\sin\left(\frac{\Omega t}{2}\right)\right\}\mathrm{e}^{\frac{i\Delta t}{2}-i\omega_1 t}\\
C_2(t) &amp;= \left\{C_2(0)\left[\cos\left(\frac{\Omega t}{2}\right) + i\frac{\Delta}{\Omega}\sin\left(\frac{\Omega t}{2}\right)\right] + i\frac{\Omega_R}{\Omega}\mathrm{e}^{i\phi(0)}C_1(0)\sin\left(\frac{\Omega t}{2}\right)\right\}\mathrm{e}^{-\frac{i\Delta t}{2}-i\omega_2 t}
\end{align*}</span> 这里，<span class="tex-math">\Omega = \sqrt{\Omega_R^2+\Delta^2}</span>，<span class="tex-math">\phi(0)</span> 是电场在 <span class="tex-math">t=0</span> 时的相位。设 <span class="tex-math">C_1(0)=1</span>，<span class="tex-math">C_2(0)=0</span>，给出 <span class="tex-math">C_2(2T_1+T_2)</span> 的表达式。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/intro-atomic-molecular-physics/2023-spring-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</div>
