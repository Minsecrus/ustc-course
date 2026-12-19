---
title: "2025 年春季学期现代原子与分子物理导论期末试卷及参考解答"
---

# 2025 年春季学期现代原子与分子物理导论期末试卷及参考解答

<div class="exam-links">

[试题](/physics/intro-atomic-molecular-physics/2025-spring-final) / [答案](/physics/intro-atomic-molecular-physics/2025-spring-final-answers) / **试题+答案** · [下载 PDF（968 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/intro-atomic-molecular-physics/pdf/2025-spring-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/intro-atomic-molecular-physics/latex/2025-spring-final/2025-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>物理常数：</strong>普朗克常数 <span class="tex-math">h=6.63\times10^{-34}\,\mathrm{J\cdot s}</span>；玻尔兹曼常数 <span class="tex-math">k_B=1.38\times10^{-23}\,\mathrm{J/K}</span>。</p>
<p><strong>超精细结构 A、B 系数：</strong> <span class="tex-math tex-display">E=A\,\bm I\cdot\bm J+B\,\frac{3(\bm I\cdot\bm J)^2+\frac32(\bm I\cdot\bm J)-I(I+1)J(J+1)}{2I(2I-1)J(2J-1)}</span></p>
<p><strong>Pauli 矩阵性质：</strong><span class="tex-math">(\bm\sigma\cdot\bm A)(\bm\sigma\cdot\bm B)=\bm A\cdot\bm B+\bm i\bm\sigma\cdot(\bm A\times\bm B)</span></p>
<p>对氢原子主量子数为 <span class="tex-math">n</span>，轨道量子数为 <span class="tex-math">L</span> 时， <span class="tex-math tex-display">\left\langle\frac{1}{r^2}\right\rangle_{n,L}=\frac{1}{n^2}\frac{1}{a_0},\qquad
\left\langle\frac{1}{r^2}\right\rangle_{n,L}=\frac{1}{n^3\left(L+\frac12\right)}\frac{1}{a_0^2},\qquad
\left\langle\frac{1}{r^3}\right\rangle_{n,L}=\frac{1}{n^3L\left(L+\frac12\right)(L+1)}\frac{1}{a_0^3}</span> <span class="exam-errata">（勘误：第一式左端应为 <span class="tex-math">\left\langle\frac{1}{r}\right\rangle_{n,L}</span>）</span> 这里 <span class="tex-math">a_0</span> 是玻尔半径。</p>
<p><strong>Breit-Rabi 公式（忽略核磁矩）：</strong> <span class="tex-math tex-display">E_{F=I\pm1/2}=-\frac{\Delta E_{hfs}}{2(2I+1)}\pm\frac{\Delta E_{hfs}}{2}\left(1+\frac{4mx}{2I+1}+x^2\right)^{\frac12},</span> 这里，<span class="tex-math">x=\dfrac{g_J\mu_BB}{\Delta E_{hfs}}</span>。</p>
<p><strong>Rb 原子参数：</strong><span class="tex-math">^{87}</span>Rb 核自旋 <span class="tex-math">I=3/2</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/intro-atomic-molecular-physics/2025-spring-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
<p>图 1<span class="tex-math">^{87}</span>Rb <span class="tex-math">5P_{3/2}</span> 态能级图</p>
</div>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/intro-atomic-molecular-physics/2025-spring-final-with-answers-img-03.png" alt="图 3" loading="lazy" /></span></div>
<p>图 2CG 系数表</p>
</div>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（a）（6 分）请分析决定超精细 A 系数和 B 系数的相互作用来源。</p>
<p><strong>【解答】</strong> （a）超精细 A 系数来自两部分相互作用：</p>
<p>一是核磁矩与电子磁矩之间的偶极-偶极相互作用（2 分），</p>
<p>二是电子绕核子运动产生的磁场与核磁矩之间的耦合（2 分）。</p>
<p>超精细 B 系数来自核电四极矩与电子的电场梯度之间的耦合（2 分）。</p>
<p>（b）（4 分）<span class="tex-math">^{87}</span>Rb 原子 <span class="tex-math">5S_{1/2}</span> 态的超精细分裂有没有超精细 B 系数贡献？为什么？</p>
<p><strong>【解答】</strong> （b）<span class="tex-math">^{87}</span>Rb 原子 <span class="tex-math">5S_{1/2}</span> 态的超精细分裂没有超精细 B 系数贡献。（2 分）</p>
<p>超精细 B 系数出现的条件是需要电子角动量和核子角动量量子数同时大于 <span class="tex-math">1/2</span>，而 Rb 原子基态的电子角动量只有 <span class="tex-math">1/2</span>，不满足上述条件。（2 分）</p>
<p>（c）（6 分）根据试卷首页的超精细分裂表达式和图一，在只考虑 <span class="tex-math">^{87}</span>Rb 原子 <span class="tex-math">5P_{3/2}</span> 态的 <span class="tex-math">F=3</span>，<span class="tex-math">F=2</span> 和 <span class="tex-math">F=1</span> 态间的能级分裂情况下，用 <span class="tex-math">E_1</span> 和 <span class="tex-math">E_2</span> 表示 <span class="tex-math">5P_{3/2}</span> 态的超精细系数 <span class="tex-math">A</span> 和 <span class="tex-math">B</span>。</p>
<p><strong>【解答】</strong> （c）由超精细能级分裂的表达式得： <span class="tex-math tex-display">\begin{align*}
E_1&amp;=E_{F=3}-E_{F=2}=3A+B\quad\text{（2 分）}\\
E_2&amp;=E_{F=2}-E_{F=1}=2A-B\quad\text{（2 分）}
\end{align*}</span> 从而有： <span class="tex-math tex-display">A=\frac{E_1+E_2}{5}\quad\text{（1 分）},\qquad B=\frac{2E_1-3E_2}{5}\quad\text{（1 分）}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（15 分）考虑 <span class="tex-math">^{87}</span>Rb 原子，核磁矩的大小可以忽略。</p>
<p>(a)（5 分）对给定的 <span class="tex-math">F</span>，<span class="tex-math">J</span>，<span class="tex-math">I</span> 和 <span class="tex-math">S</span> 量子数，请将 <span class="tex-math">g_F</span> 的表达式写成 <span class="tex-math">g_s</span> 和 <span class="tex-math">g_L</span> 的一般表达式。并依此计算 <span class="tex-math">|5P_{3/2},F=1\rangle</span> 态的 <span class="tex-math">g_F</span>。</p>
<p><strong>【解答】</strong> （a）根据投影定理，有： <span class="tex-math tex-display">\begin{align*}
g_F&amp;=\frac{I\cdot F}{F(F+1)}g_I+\frac{J\cdot F}{F(F+1)}g_J=\frac{J\cdot F}{F(F+1)}\left[\frac{S\cdot J}{J(J+1)}g_S+\frac{L\cdot J}{J(J+1)}g_L\right]\\
&amp;=\frac{F(F+1)+J(J+1)-I(I+1)}{2F(F+1)}\biggl[\frac{J(J+1)+S(S+1)-L(L+1)}{2J(J+1)}g_S\\
&amp;\qquad+\frac{J(J+1)+L(L+1)-S(S+1)}{2J(J+1)}g_L\biggr]\quad\text{（3 分）}
\end{align*}</span> 代入 <span class="tex-math">F=1</span>, <span class="tex-math">J=3/2</span>, <span class="tex-math">L=1</span>, <span class="tex-math">S=1/2</span>，<span class="tex-math">g_s=2</span>, <span class="tex-math">g_L=1</span> 有： <span class="tex-math tex-display">g_{5P_{3/2},F=1}=2/3\quad\text{（2 分）}</span></p>
<p>(b)（4 分）请解释在外磁场存在的情况下，为什么 <span class="tex-math">5S_{1/2}\,|F=2,m_F=1\rangle</span> 有非线性塞曼频移，而 <span class="tex-math">5S_{1/2}\,|F=2,m_F=2\rangle</span> 没有非线性塞曼频移。</p>
<p><strong>【解答】</strong> （b）在外磁场下，原子的塞曼相互作用的哈密顿量 <span class="tex-math">H_B</span> 是磁偶极与外磁场耦合。碱金属原子基态非线性塞曼效应来源于 <span class="tex-math">H_B</span> 将基态 <span class="tex-math">m_F</span> 相同的两个能级耦合起来，产生新的本征态和本征能量。这样，<span class="tex-math">H_B</span> 可以将 <span class="tex-math">5S_{1/2}\,|F=2,m_F=1\rangle</span> 与 <span class="tex-math">5S_{1/2}\,|F=1,m_F=1\rangle</span> 耦合，产生非线性塞曼频移。（2 分）</p>
<p>而基态 <span class="tex-math">F=1</span> 态上没有 <span class="tex-math">m_F=2</span> 的能级，<span class="tex-math">5S_{1/2}\,|F=2,m_F=2\rangle</span> 在 <span class="tex-math">H_B</span> 作用下并不与其他态耦合，从而没有非线性塞曼频移。（2 分）</p>
<p>(c)（6 分）设基态的超精细相互作用可以写成 <span class="tex-math">AI\cdot J</span>（这里，<span class="tex-math">I</span> 和 <span class="tex-math">J</span> 均为无量纲的量子数）的形式，在外磁场为 <span class="tex-math">B</span> 时，计算 <span class="tex-math">5S_{1/2}\,|F=1,m_F=1\rangle</span> 到 <span class="tex-math">5S_{1/2}\,|F=2,m_F=2\rangle</span> 的跃迁能量 <span class="tex-math">\Delta E</span>（将结果展开保留到 <span class="tex-math">B^2</span> 项）。</p>
<p><strong>【解答】</strong> （c）根据超精细作用，有： <span class="tex-math tex-display">\Delta E_{hfs}=2A</span> 根据 Breit-Rabi 公式，两个能级的能量分别为： <span class="tex-math tex-display">\begin{align*}
E_{F=1,m_F=1}&amp;=-\frac{A}{4}-A\left[1+\frac{\mu_BB}{A}+\left(\frac{\mu_BB}{A}\right)^2\right]^{1/2}\\
E_{F=2,m_F=2}&amp;=\frac{3A}{4}+g_Jm_J\mu_BB=\frac{3A}{4}+\mu_BB
\end{align*}</span> 跃迁能量为： <span class="tex-math tex-display">\Delta E=A+\mu_BB+A\left[1+\frac{\mu_BB}{A}+\left(\frac{\mu_BB}{A}\right)^2\right]^{1/2}\quad\text{（3 分）}</span> 对上式最后一项进行二阶泰勒展开，保留到 <span class="tex-math">B</span> 的二阶项，有： <span class="tex-math tex-display">\Delta E=2A+\frac32\mu_BB+\frac{3(\mu_BB)^2}{8A}\quad\text{（3 分）}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（18 分）<span class="tex-math">m_L</span> 与 <span class="tex-math">m_S</span> 是电子的轨道和自旋量子数。考虑 <span class="tex-math">^{87}</span>Rb 原子，计算：</p>
<p>（a）（7 分）<span class="tex-math tex-display">\left\langle 5S_{1/2},F=1,m_F=1\middle|m_L+2m_S\middle|5S_{1/2},F=2,m_F=1\right\rangle</span></p>
<p><strong>【解答】</strong> （a）对 <span class="tex-math">5S_{1/2}</span> 态，利用 CG 系数表，有： <span class="tex-math tex-display">\begin{align*}
\left|F=2,m_F=1\right\rangle&amp;=\frac{\sqrt3}{2}\left|m_J=\tfrac 12,m_I=\tfrac 12\right\rangle+\frac12\left|m_J=-\tfrac 12,m_I=\tfrac 32\right\rangle\quad\text{（2 分）}\\
\left|F=1,m_F=1\right\rangle&amp;=-\frac12\left|m_J=\tfrac 12,m_I=\tfrac 12\right\rangle+\frac{\sqrt3}{2}\left|m_J=-\tfrac 12,m_I=\tfrac 32\right\rangle\quad\text{（2 分）}
\end{align*}</span> 对基态，还有 <span class="tex-math">L=m_L=0</span>，<span class="tex-math">m_s=m_J</span>，由此可得： <span class="tex-math tex-display">\begin{align*}
&amp;\left\langle F=1,m_F=1\middle|m_L+2m_S\middle|F=2,m_F=1\right\rangle\\
&amp;=2\left\langle F=1,m_F=1\middle|m_J\middle|F=2,m_F=1\right\rangle\\
&amp;=2\Bigl(-\frac{\sqrt3}{4}\left\langle m_J=\tfrac 12,m_I=\tfrac 12\middle|m_J\middle|m_J=\tfrac 12,m_I=\tfrac 12\right\rangle\\
&amp;\qquad+\frac{\sqrt3}{4}\left\langle m_J=-\tfrac 12,m_I=\tfrac 32\middle|m_J\middle|m_J=-\tfrac 12,m_I=\tfrac 32\right\rangle\Bigr)=-\frac{\sqrt3}{2}\quad\text{（3 分）}
\end{align*}</span></p>
<p>（b）（11 分）<span class="tex-math tex-display">\left\langle 5P_{3/2},F=2,m_F=1\middle|m_L+2m_S\middle|5P_{3/2},F=3,m_F=1\right\rangle</span></p>
<p><strong>【解答】</strong> （b）对 <span class="tex-math">5P_{3/2}</span> 态，利用 CG 系数表，有： <span class="tex-math tex-display">\begin{align*}
\left|F=3,m_F=1\right\rangle&amp;=\sqrt{\tfrac15}\left|m_J=\tfrac 32,m_I=-\tfrac 12\right\rangle+\sqrt{\tfrac35}\left|m_J=\tfrac 12,m_I=\tfrac 12\right\rangle\\
&amp;\qquad+\sqrt{\tfrac15}\left|m_J=-\tfrac 12,m_I=\tfrac 32\right\rangle\quad\text{（2 分）}\\
\left|F=2,m_F=1\right\rangle&amp;=\sqrt{\tfrac12}\left|m_J=\tfrac 32,m_I=-\tfrac 12\right\rangle-\sqrt{\tfrac12}\left|m_J=-\tfrac 12,m_I=\tfrac 32\right\rangle\\
&amp;\qquad\text{（2 分）（整体差一个负号算对）}\\
\left|J=\tfrac 32,m_J=\tfrac 32\right\rangle&amp;=\left|m_L=1,m_s=\tfrac 12\right\rangle\quad\text{（2 分）}\\
\left|J=\tfrac 32,m_J=-\tfrac 12\right\rangle&amp;=\sqrt{\tfrac23}\left|m_L=0,m_s=-\tfrac 12\right\rangle+\sqrt{\tfrac13}\left|m_L=-1,m_s=\tfrac 12\right\rangle\quad\text{（2 分）}
\end{align*}</span> <span class="tex-math tex-display">\begin{align*}
&amp;\left\langle F=2,m_F=1\middle|m_L+2m_S\middle|F=3,m_F=1\right\rangle\\
&amp;=\sqrt{\frac{1}{10}}\left\langle J=\tfrac 32,m_J=\tfrac 32\middle|m_J+m_S\middle|J=\tfrac 32,m_J=\tfrac 32\right\rangle\\
&amp;\qquad-\sqrt{\frac{1}{10}}\left\langle J=\tfrac 32,m_J=-\tfrac 12\middle|m_J+m_S\middle|J=\tfrac 32,m_J=-\tfrac 12\right\rangle\\
&amp;=2\sqrt{\frac{1}{10}}+\sqrt{\frac{1}{10}}\left\langle m_L=1,m_s=\tfrac 12\middle|m_s\middle|m_L=1,m_s=\tfrac 12\right\rangle\\
&amp;\qquad-\sqrt{\frac{1}{10}}\Bigl(\frac23\left\langle m_L=0,m_s=-\tfrac 12\middle|m_s\middle|m_L=0,m_s=-\tfrac 12\right\rangle\\
&amp;\qquad+\frac13\left\langle m_L=-1,m_s=\tfrac 12\middle|m_s\middle|m_L=-1,m_s=\tfrac 12\right\rangle\Bigr)\\
&amp;=\frac{8}{3\sqrt{10}}\quad\text{（3 分）}
\end{align*}</span> （如果由于 <span class="tex-math">|F=2,m_F=1\rangle</span> CG 系数展开整体差一个负号导致结果变为 <span class="tex-math">-\dfrac{8}{3\sqrt{10}}</span>，也算对）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（20 分）电子的电荷为 <span class="tex-math">-e</span>，自旋算符为 <span class="tex-math">\mathbf S=\dfrac{\hbar}{2}\bm\sigma</span>，动量算符为 <span class="tex-math">\mathbf p</span>。在氢原子中，电子感受到的电场算符为 <span class="tex-math">\mathbf E=-\nabla\Phi</span>，氢原子的波函数为 <span class="tex-math">|n,L\rangle</span>。</p>
<p>（a）（6 分）证明 <span class="tex-math">\mathbf p\times\mathbf E+\mathbf E\times\mathbf p=0</span></p>
<p><strong>【解答】</strong> （a）考虑 <span class="tex-math">(\mathbf p\times\mathbf E)</span> 的某个分量： <span class="tex-math tex-display">(\mathbf p\times\mathbf E)_i=\epsilon_{ijk}p_jE_k=\epsilon_{ijk}\bigl(E_kp_j+[p_j,E_k]\bigr)=\epsilon_{ijk}\left(E_kp_j-i\hbar\frac{\partial E_k}{\partial x_j}\right)\quad\text{（2 分）}</span> 根据 Levi-Civita 符号的性质有：<span class="tex-math">\epsilon_{ijk}E_kp_j=-\epsilon_{ikj}E_kp_j=-(\mathbf E\times\mathbf p)_i</span>（2 分）</p>
<p>根据叉乘的性质有：<span class="tex-math">\epsilon_{ijk}\dfrac{\partial E_k}{\partial x_j}=(\nabla\times\mathbf E)_i</span>（2 分）</p>
<p>合并上面各式可得：<span class="tex-math">\mathbf p\times\mathbf E+\mathbf E\times\mathbf p=-i\hbar(\nabla\times\mathbf E)</span></p>
<p>根据 Maxwell 方程知，在氢原子中，<span class="tex-math">\nabla\times\mathbf E=0</span>，所以有：<span class="tex-math">\mathbf p\times\mathbf E+\mathbf E\times\mathbf p=0</span></p>
<p>（b）（6 分）证明： <span class="tex-math tex-display">U=p^2e\Phi+e\Phi p^2-2(\bm\sigma\cdot\bm p)e\Phi(\bm\sigma\cdot\bm p)=e\hbar^2\nabla\cdot\bm E+2e\hbar\bm\sigma\cdot(\bm E\times\bm p)</span></p>
<p><strong>【解答】</strong> （b）根据 Pauli 矩阵的性质可得：<span class="tex-math">(\bm\sigma\cdot\bm p)^2=p^2</span>，这样可得： <span class="tex-math tex-display">\begin{align*}
U&amp;=(\bm\sigma\cdot\bm p)^2e\Phi+e\Phi(\bm\sigma\cdot\bm p)^2-2(\bm\sigma\cdot\bm p)e\Phi(\bm\sigma\cdot\bm p)=[\bm\sigma\cdot\bm p,[\bm\sigma\cdot\bm p,e\Phi]]\quad\text{（3 分）}\\
[\bm\sigma\cdot\bm p,e\Phi]&amp;=\bm\sigma\cdot[\bm p,e\Phi]=-ie\hbar\nabla\Phi=ie\hbar\bm\sigma\cdot\bm E\quad\text{（1 分）}\\
U&amp;=[\bm\sigma\cdot\bm p,ie\hbar\bm\sigma\cdot\bm E]=ie\hbar[(\bm\sigma\cdot\bm p)(\bm\sigma\cdot\bm E)-(\bm\sigma\cdot\bm E)(\bm\sigma\cdot\bm p)]\quad\text{（1 分）}
\end{align*}</span> <span class="exam-errata">（勘误：第 2 行 <span class="tex-math">-ie\hbar\nabla\Phi</span> 漏写 <span class="tex-math">\bm\sigma\cdot</span>）</span> 根据 Pauli 矩阵的另一个性质：<span class="tex-math">(\bm\sigma\cdot\bm A)(\bm\sigma\cdot\bm B)=\bm A\cdot\bm B+i\bm\sigma\cdot(\bm A\times\bm B)</span>，可得： <span class="tex-math tex-display">U=ie\hbar[(\bm\sigma\cdot\bm p)(\bm\sigma\cdot\bm E)-(\bm\sigma\cdot\bm E)(\bm\sigma\cdot\bm p)]=ie\hbar[\bm p,\bm E]+e\hbar\bm\sigma\cdot(\bm E\times\bm p-\bm p\times\bm E)\quad\text{（1 分）}</span> 代入 (a) 的结论有：<span class="tex-math">U=e\hbar^2\nabla\cdot\bm E+2e\hbar\bm\sigma\cdot(\bm E\times\bm p)</span>（1 分）</p>
<p>（c）（8 分）利用试卷首页给出的氢原子的波函数形式，计算对氢原子 <span class="tex-math">nP_{1/2}</span> 态 <span class="tex-math">U</span> 的期望值。</p>
<p><strong>【解答】</strong> （c）根据 Maxwell 方程，对氢原子有： <span class="tex-math tex-display">\begin{align*}
\nabla\cdot\bm E&amp;=\frac{\rho(e)}{\varepsilon_0}=\frac{e}{\varepsilon_0}\delta(\bm r)\quad\text{（2 分）}\\
\bm\sigma\cdot(\bm E\times\bm p)&amp;=\frac{e}{4\pi\varepsilon_0}\frac{1}{r^3}\bm\sigma\cdot(\bm r\times\bm p)=\frac{e}{4\pi\varepsilon_0}\frac{1}{r^3}\frac{2}{\hbar}\bm S\cdot\bm L\quad\text{（2 分）}
\end{align*}</span> 合并上面两式有：<span class="tex-math">U=\dfrac{e^2\hbar^2}{\varepsilon_0}\delta(\bm r)+\dfrac{e^2}{\pi\varepsilon_0}\dfrac{1}{r^3}\bm S\cdot\bm L</span>，其中第一项在 <span class="tex-math">L</span> 不为零时的期望值为零。这样，有： <span class="tex-math tex-display">\begin{align*}
\langle U\rangle_{n,L=1}&amp;=\frac{e^2\hbar^2}{\pi\varepsilon_0}\left\langle\frac{1}{r^3}\right\rangle_{n,L=1}\left[\frac{J(J+1)-s(s+1)-L(L+1)}{2}\right]_{J=\frac12,L=1}\\
&amp;=-\frac{e^2\hbar^2}{3n^3\pi\varepsilon_0}\frac{1}{a_0^3}\quad\text{（4 分）}
\end{align*}</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">^{171}</span>Yb 最外层有两个电子。它常用于激光冷却的能级结构和相关激发态自然寿命如图所示。由于 Yb 原子较重，其电子的组态介于 LS 耦合与 JJ 耦合之间，从而使基态向 <span class="tex-math">(6s6p)\,{}^3P_1</span> 的跃迁变得不完全禁戒。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/intro-atomic-molecular-physics/2025-spring-final-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p>(a)（4 分）请简要分析 <span class="tex-math">(6s6p)\,{}^1P_1</span> 能量比 <span class="tex-math">(6s6p)\,{}^3P_1</span> 高的原因。</p>
<p><strong>【解答】</strong> （a）<span class="tex-math">(6s6p)\,{}^1P_1</span> 中电子处于自旋单态，这样，它电子的空间波函数需要满足电子交换对称；而 <span class="tex-math">(6s6p)\,{}^3P_1</span> 中电子处于自旋三重态，电子的空间波函数需要满足电子交换反对称。（2 分）</p>
<p>空间波函数交换反对称的两个电子的距离要比交换对称的情况更远，这样，电子空间波函数交换反对称的态具有的库仑作用势能也要更低。（2 分）</p>
<p>(b)（6 分）在实验中，通常先使用 <span class="tex-math">6s^2\,{}^1S_0\to(6s6p)\,{}^1P_1</span> 跃迁作为冷却光实现第一级 MOT（蓝 MOT）。然后再将磁光阱的激光频率切换到 <span class="tex-math">6s^2\,{}^1S_0\to(6s6p)\,{}^3P_1</span> 跃迁附近，将第一级 MOT 转换为第二级 MOT（绿 MOT）。请简单分析这个操作先后顺序的原因。</p>
<p><strong>【解答】</strong> （b）基态到 <span class="tex-math">(6s6p)\,{}^1P_1</span> 态跃迁是被允许的偶极跃迁，跃迁速率相对较高，是个强跃迁，对原子有很好的减速效果，并可以俘获较多的原子。但由于其自然寿命较短，原子冷却的温度较高。（3 分）</p>
<p>基态到 <span class="tex-math">(6s6p)\,{}^3P_1</span> 跃迁速率相对较低，是个弱跃迁，直接用于冷却热原子效率较低。但由于其自然寿命较长，在第一级磁光阱基础上，将冷却光切换到该跃迁附近，可以对被束缚的原子做进一步冷却。（3 分）</p>
<p>(c)（5 分）请估算绿 MOT 中原子的激光冷却的多普勒极限温度。</p>
<p><strong>【解答】</strong> （c）基态到 <span class="tex-math">(6s6p)\,{}^3P_1</span> 跃迁的线宽为：<span class="tex-math">\Gamma=\dfrac{1}{\tau}</span></p>
<p>激光冷却的多普勒极限温度为： <span class="tex-math tex-display">T=\frac{\hbar\Gamma}{2k_B}=\frac{\hbar}{2k_B\tau}\quad\text{（2 分）}</span> <span class="tex-math">=4.4\ \mu\mathrm{K}</span>（3 分，结果在此精确结果 20% 以内算对，否则算错）</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（a）（6 分）请以二能级系统为例，简单分析饱和吸收谱的工作原理；</p>
<p><strong>【解答】</strong> （a）饱和吸收谱的工作原理包括三要素：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>需要两束频率相同，功率不同的光，且两束光相向传播。观测功率弱的光的吸收。（2 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>功率强的光和弱的光由于传播方向相反，相同速度的原子感受到两束光的多普勒频移相反。当光频率与二能级系统的跃迁频率不共振时，两束光分别与速度不同的原子共振作用，几乎互不干扰。（2 分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>当光频率与二能级系统的跃迁频率接近共振时，强光与弱光同时与速度接近零的原子相互作用。强光会引起该部分原子在激发态的布居趋于饱和，从而弱光的吸收相对减弱。（2 分）</p>
</dd>
</dl>
<p>（b）（5 分）请以三能级系统为例，简单分析饱和吸收谱中出现交叉峰的原因；</p>
<p><strong>【解答】</strong> （b）三能级系统的交叉峰出现的原因包括两个要素：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>当激光介于基态到两个激发态跃迁频率中间值时，强光和弱光可以同时与速度非零（<span class="tex-math">v</span>）的原子共振作用，从而出现饱和吸收效应。（3 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>速度 <span class="tex-math">v</span> 对应的多普勒频移的绝对值接近基态到两个激发态跃迁频率差的一半。（2 分）</p>
</dd>
</dl>
<p>（c）（5 分）近年来，一些实验研究发现，将原子充入没有缓冲气体、光传播方向厚度在百纳米量级的微型气室，可以有效抑制饱和吸收谱中的交叉峰，请简要分析原因。</p>
<p><strong>【解答】</strong> （c）微型气室压制交叉峰包括两个因素：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>激发态原子碰到气室壁会立即退激发；（2 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>由于气室厚度极小，交叉峰对应的速度为 <span class="tex-math">v</span> 的那些原子在极短的时间内碰壁，从而使原子在激发态的布居大幅缩减，进而抑制了饱和吸收现象。（3 分）</p>
</dd>
</dl>
<p>（从 Dicke Narrowing 角度分析算对，其他合理的解释可以酌情给分）</p>
</dd>
</dl>
</div>
