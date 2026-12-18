---
title: "2026 年春季学期现代原子与分子物理导论期末试卷参考解答"
---

# 2026 年春季学期现代原子与分子物理导论期末试卷参考解答

<div class="exam-links">

阅读：[试题](/physics/intro-atomic-molecular-physics/2026-spring-final) / **答案** / [试题+答案](/physics/intro-atomic-molecular-physics/2026-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/intro-atomic-molecular-physics/pdf/2026-spring-final-answers.pdf) · [⬇️ 下载 PDF（365 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/intro-atomic-molecular-physics/pdf/2026-spring-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/intro-atomic-molecular-physics/latex/2026-spring-final/2026-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>已知公式与参数</strong></p>
<p><strong>超精细结构 A、B 系数：</strong> <span class="tex-math tex-display">E = A\,\bm{I}\cdot\bm{J} + B\,\frac{3(\bm{I}\cdot\bm{J})^2+\frac{3}{2}(\bm{I}\cdot\bm{J})-I(I+1)J(J+1)}{2I(2I-1)J(2J-1)}</span> Pauli 矩阵性质：<span class="tex-math">\sigma_i^2 = I</span>，<span class="tex-math">\{\sigma_i,\sigma_j\}=0</span>  (<span class="tex-math">i\neq j</span>)</p>
<p><strong>氢原子 <span class="tex-math">n=1</span>，<span class="tex-math">2</span> 态波函数</strong></p>
<p><strong>径向</strong><span class="tex-math">R_{10}=2(1/a_0)^{\frac{3}{2}}e^{-r/a_0}</span>，<span class="tex-math">R_{21}=\dfrac{2}{\sqrt{3}}(1/2a_0)^{\frac{3}{2}}(r/2a_0)e^{-r/2a_0}</span></p>
<p>这里，<span class="tex-math">a_0</span> 为玻尔半径</p>
<p><strong>角向</strong><span class="tex-math">Y_{0,0}=\dfrac{1}{\sqrt{4\pi}}</span>，<span class="tex-math">Y_{1,\pm1}=\mp\sqrt{\dfrac{3}{8\pi}}\sin\theta\,e^{\pm i\phi}</span></p>
<p><strong>Breit-Rabi 公式（忽略核磁矩）：</strong> <span class="tex-math tex-display">E_{F=I\pm 1/2}=-\frac{\Delta E_{hfs}}{2(2I+1)}\pm\frac{\Delta E_{hfs}}{2}\left(1+\frac{4mx}{2I+1}+x^2\right)^{\frac{1}{2}},</span> 这里，<span class="tex-math">x=\dfrac{g_J\mu_B B}{\Delta E_{hfs}}</span>.</p>
<p><strong>Rb 原子参数：</strong> <span class="tex-math">^{85}</span>Rb 核自旋 <span class="tex-math">I=5/2</span>，<span class="tex-math">^{87}</span>Rb 核自旋 <span class="tex-math">I=3/2</span>，</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/intro-atomic-molecular-physics/2026-spring-final-answers-img-01.png" alt="图 1" loading="lazy" /></span></div>
<p>图 1CG 系数表</p>
</div>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>(a) 氢原子 2P 态分裂成 <span class="tex-math">2P_{3/2}</span> 和 <span class="tex-math">2P_{1/2}</span> 态是精细分裂，它产生的主要物理机制是自旋-轨道耦合（或者核绕电子相对运动产生的磁场与电子角动量的耦合）。</p>
<p>(b) 氢原子 <span class="tex-math">1S_{1/2}</span>（原文如此）态分裂成 <span class="tex-math">F=1</span> 和 <span class="tex-math">F=0</span> 态是超精细分裂，它产生的主要物理机制是氢原子核自旋的磁偶极与电子自旋的磁偶极之间的偶极-偶极相互作用（3 分）以及电子绕核自旋运动产生的磁场与核自旋的耦合（3 分）</p>
<p>(c) 由题干可得，<span class="tex-math">2P_{3/2}</span> 与 <span class="tex-math">2P_{1/2}</span> 的 A 系数比值为 <span class="tex-math">A_{3/2}/A_{1/2}=1/5</span>（2 分）</p>
<p>由超精细作用的能级表达式为 <span class="tex-math">E=A\,I\cdot J=\dfrac{A}{2}\left[F(F+1)-I(I+1)-J(J+1)\right]</span>，</p>
<p>所以，超精细分裂为：<span class="tex-math">\Delta E=\dfrac{A}{2}\left[F(F+1)-F'(F'+1)\right]</span></p>
<p>对 <span class="tex-math">2P_{1/2}</span>，<span class="tex-math">F=1</span>，<span class="tex-math">F'=0</span>，有：<span class="tex-math">\Delta E_{1/2}=A_{1/2}</span>（2 分）</p>
<p>对 <span class="tex-math">2P_{3/2}</span>，<span class="tex-math">F=2</span>，<span class="tex-math">F'=1</span>，有：<span class="tex-math">\Delta E_{3/2}=2A_{3/2}</span>（2 分）</p>
<p>从而有 <span class="tex-math">\dfrac{\Delta E_{3/2}}{\Delta E_{1/2}}=\dfrac{2}{5}</span>（2 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>(a) 根据 CG 系数表，有： <span class="tex-math tex-display">\begin{align*}
\lvert 5P_{3/2}\ F=1,\ m_F=1\rangle
&amp;=\sqrt{\tfrac{3}{10}}\,\lvert J=3/2,\ m_J=3/2,\ I=3/2,\ m_I=-1/2\rangle\\
&amp;\quad-\sqrt{\tfrac{2}{5}}\,\lvert J=3/2,\ m_J=1/2,\ I=3/2,\ m_I=1/2\rangle\\
&amp;\quad+\sqrt{\tfrac{3}{10}}\,\lvert J=3/2,\ m_J=-1/2,\ I=3/2,\ m_I=3/2\rangle\quad\text{（3 分）}\\[4pt]
\lvert 5S_{1/2}\ F=1,\ m_F=0\rangle
&amp;=-\sqrt{\tfrac{1}{2}}\,\lvert J=1/2,\ m_J=1/2,\ I=3/2,\ m_I=-1/2\rangle\\
&amp;\quad+\sqrt{\tfrac{1}{2}}\,\lvert J=1/2,\ m_J=-1/2,\ I=3/2,\ m_I=1/2\rangle\quad\text{（3 分）}\\[4pt]
\lvert 5S_{1/2}\ F=1,\ m_F=1\rangle
&amp;=-\tfrac{1}{2}\,\lvert J=1/2,\ m_J=1/2,\ I=3/2,\ m_I=1/2\rangle\\
&amp;\quad+\tfrac{\sqrt{3}}{2}\,\lvert J=1/2,\ m_J=-1/2,\ I=3/2,\ m_I=3/2\rangle\quad\text{（3 分）}
\end{align*}</span></p>
<p>(b) <span class="tex-math">\lvert 5P_{3/2}\ F=1,\ m_F=1\rangle</span> 到 <span class="tex-math">\lvert 5S_{1/2}\ F=1,\ m_F=0\rangle</span> 的跃迁为 <span class="tex-math">\sigma^-</span> 跃迁，跃迁矩阵元为： <span class="tex-math tex-display">\begin{align*}
&amp;\langle 5S_{1/2}\ F=1,\ m_F=0\,\vert\,\hat{T}^1_{-1}\,\vert\,5P_{3/2}\ F=1,\ m_F=1\rangle\\
&amp;=-\sqrt{\tfrac{3}{20}}\,\langle J=1/2,\ m_J=1/2\,\vert\,\hat{T}^1_{-1}\,\vert\,J=3/2,\ m_J=3/2\rangle\\
&amp;\quad-\sqrt{\tfrac{1}{5}}\,\langle J=1/2,\ m_J=-1/2\,\vert\,\hat{T}^1_{-1}\,\vert\,J=3/2,\ m_J=1/2\rangle
=-\sqrt{\tfrac{5}{24}}\,C\quad\text{（3 分）}
\end{align*}</span> <span class="tex-math">\lvert 5P_{3/2}\ F=1,\ m_F=1\rangle</span> 到 <span class="tex-math">\lvert 5S_{1/2}\ F=1,\ m_F=1\rangle</span> 的跃迁为 <span class="tex-math">\pi</span> 跃迁，跃迁矩阵元为： <span class="tex-math tex-display">\begin{align*}
&amp;\langle 5S_{1/2}\ F=1,\ m_F=1\,\vert\,\hat{T}^1_{0}\,\vert\,5P_{3/2}\ F=1,\ m_F=1\rangle\\
&amp;=\sqrt{\tfrac{1}{10}}\,\langle J=1/2,\ m_J=1/2\,\vert\,\hat{T}^1_{0}\,\vert\,J=3/2,\ m_J=1/2\rangle\\
&amp;\quad+\tfrac{3}{2}\sqrt{\tfrac{1}{10}}\,\langle J=1/2,\ m_J=-1/2\,\vert\,\hat{T}^1_{0}\,\vert\,J=3/2,\ m_J=-1/2\rangle
=-\sqrt{\tfrac{5}{24}}\,C\quad\text{（3 分）}
\end{align*}</span> 所以，两者的跃迁几率正比于矩阵元的模平方，均为 <span class="tex-math">\frac{5}{24}|C|^2</span>，跃迁几率比值为： <span class="tex-math tex-display">\boxed{W(m_F=1\to m_F=0):W(m_F=1\to m_F=1)=1:1}\quad\text{（2 分）}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>(a) 电场的振荡项 <span class="tex-math">\cos(\omega t)</span> 可以写成 <span class="tex-math tex-display">\cos(\omega t)=\frac{1}{2}\left(e^{-i\omega t}+e^{i\omega t}\right)</span> 其中第一项代表原子吸收光子到更高能级态，第二项代表原子放出光子到更低的态。因此，在二能级系统的演化方程中，涉及到从高能级到低能级的跃迁，只保留电场中的 <span class="tex-math">e^{i\omega t}</span> 项；反之，只保留电场中的 <span class="tex-math">e^{-i\omega t}</span> 项。（类似意思都可以算正确，如保留振荡频率较小的项，舍去快速振荡项等）（5 分）</p>
<p>(b) 比如：在远失谐的偶极阱中，因为在旋转波近似中舍去的项与保留的项大小可比，在计算阱深的时候不能做旋转波近似。（5 分）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>(a) 在偶极跃迁情况下，<span class="tex-math">^{87}</span>Rb <span class="tex-math">5S_{1/2}\ F=2,\ m_F=1</span> 可以激发到 <span class="tex-math">5P_{3/2}</span> 上的以下态： <span class="tex-math tex-display">\lvert F'=1,\ m_F=0,1\rangle,\quad \lvert F'=2,\ m_F=0,1,2\rangle,\quad \lvert F'=3,\ m_F=0,1,2\rangle</span> （写对一个态给一分，写错扣一分，最低分为 0 分）</p>
<p>(b) 冷却光偏振为圆偏振光（<span class="tex-math">\sigma^+</span> 或 <span class="tex-math">\sigma^-</span>，两者均可）。（2 分）</p>
<p>波长在较 <span class="tex-math">\lvert 5S_{1/2},\ F=2,\ m_F=2\rangle\to\lvert 5P_{3/2},\ F=3,\ m_F=3\rangle</span>（<span class="tex-math">\lvert 5S_{1/2},\ F=2,\ m_F=-2\rangle\to\lvert 5P_{3/2},\ F=3,\ m_F=-3\rangle</span> 也可以）跃迁红失谐 <span class="tex-math">3\Gamma</span> 左右。（2 分，写出红失谐就可以给 2 分）</p>
<p>(c) 一般激光波长会选择与 <span class="tex-math">^{87}</span>Rb <span class="tex-math">\lvert 5S_{1/2},\ F=2\rangle</span> 到 <span class="tex-math">\lvert 5P_{1/2},\ F=2\rangle</span> 跃迁共振（2 分）</p>
<p>因为这个跃迁存在暗态 <span class="tex-math">\lvert 5S_{1/2},\ F=2,\ m_F=2\rangle</span>（或者 <span class="tex-math">\lvert 5S_{1/2},\ F=2,\ m_F=-2\rangle</span>）（2 分）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>(a) <span class="tex-math">^{87}</span>Rb 原子 <span class="tex-math">\lvert 5S_{1/2},\ F=2,\ m_F=2\rangle</span> 没有非线性塞曼效应（2 分）</p>
<p>因为非线性赛曼效应来自于赛曼效应将不同 <span class="tex-math">F</span>，但相同 <span class="tex-math">m_F</span> 态耦合产生的。但基态 <span class="tex-math">m_F=2</span> 的只有 <span class="tex-math">\lvert 5S_{1/2},\ F=2,\ m_F=2\rangle</span>，没有其他态可以通过塞曼效应与之耦合，所以它没有非线性塞曼效应。（4 分）</p>
<p>(b) <span class="tex-math">^{87}</span>Rb 原子的 <span class="tex-math">\lvert 5S_{1/2},\ F=2,\ m_F=0\rangle</span> 与 <span class="tex-math">\lvert 5S_{1/2},\ F=1,\ m_F=0\rangle</span> 之间的跃迁是钟跃迁（2 分）</p>
<p>因为这个跃迁的一阶塞曼效应为零（跃迁频率对磁场大小一阶无关）。（2 分）</p>
<p>(c) 根据卷首给出的 Breit-Rabi 公式，有： <span class="tex-math tex-display">\begin{align*}
E_{F,m1}-E_{F',m2}
&amp;=\frac{\Delta E_{hfs}}{2}\left(1+\frac{4m_1x}{2I+1}+x^2\right)^{\frac{1}{2}}+\frac{\Delta E_{hfs}}{2}\left(1+\frac{4m_2x}{2I+1}+x^2\right)^{\frac{1}{2}}\\
&amp;=\Delta E_{hfs}+\Delta E_{hfs}\frac{(m_1+m_2)x}{2I+1}+\frac{\Delta E_{hfs}x^2}{2}-\Delta E_{hfs}\frac{m_1^2+m_2^2}{(2I+1)^2}x^2\\
&amp;=\Delta E_{hfs}+\frac{(m_1+m_2)}{2I+1}g_s\mu_B B+\left[1-2\frac{m_1^2+m_2^2}{(2I+1)^2}\right]\frac{(g_s\mu_B B)^2}{2\Delta E_{hfs}}\quad\text{（4 分）}
\end{align*}</span> 对钟跃迁，有：<span class="tex-math">c_1=2\dfrac{\mu_B^2}{\Delta E_{hfs}}</span>（2 分）</p>
<p>对 <span class="tex-math">\lvert 5S_{1/2},\ F=1,\ m_F=-1\rangle</span> 到 <span class="tex-math">\lvert 5S_{1/2},\ F=2,\ m_F=1\rangle</span> 跃迁：<span class="tex-math">c_2=\dfrac{3}{2}\dfrac{\mu_B^2}{\Delta E_{hfs}}</span>（2 分）</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><span class="tex-math tex-display">x=r\sin\theta\cos\varphi=-r\sqrt{\frac{2\pi}{3}}\left(Y_{11}-Y_{1-1}\right)=-r\sqrt{\frac{2\pi}{3}}\left(Y_{11}^*-Y_{1-1}^*\right)\quad\text{（3 分）}</span> <span class="tex-math tex-display">\begin{align*}
&amp;\langle n=1,L=0,m_L=0|x|n=2,L=1,m_L=1\rangle
=\iiint R_{10}^*Y_{00}^*\,x\,R_{21}Y_{11}\,r^2\,dr\,d\Omega\\
&amp;=-\frac{1}{\sqrt{6}}\int_0^\infty R_{10}^*R_{21}r^3\,dr\int\left(Y_{11}^*-Y_{1-1}^*\right)Y_{11}\,d\Omega\\
&amp;=-\frac{1}{\sqrt{6}}\int_0^\infty R_{10}^*R_{21}r^3\,dr=-\frac{1}{6a_0^4}\int_0^\infty r^4e^{-\frac{3r}{2a_0}}\,dr\quad\text{（4 分）}
\end{align*}</span> 利用 <span class="tex-math">L_n=\displaystyle\int_0^\infty r^n e^{-r}\,dr=nL_{n-1}=n!</span> 可得： <span class="tex-math tex-display">\langle n=1,L=0,m_L=0|x|n=2,L=1,m_L=1\rangle=-\frac{2^4a_0}{3^6}\int_0^\infty r^4e^{-r}\,dr=-\frac{128a_0}{243}\quad\text{（3 分）}</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>根据密度矩阵的归一化性质，有： <span class="tex-math tex-display">\mathrm{Tr}(\rho)=a\,\mathrm{Tr}(I)+\bm{b}\cdot\mathrm{Tr}(\bm{\sigma})=1\quad\text{（3 分）}</span> 根据泡利矩阵的性质 <span class="tex-math">\mathrm{Tr}(\sigma_i)=0</span>，<span class="tex-math">\mathrm{Tr}(I)=2</span>（2 分）</p>
<p>有 <span class="tex-math">a=1/2</span>。</p>
<p>根据算符期望值的定义有： <span class="tex-math tex-display">\langle\bm{S}\rangle=\mathrm{Tr}(\rho\bm{S})=a\,\mathrm{Tr}(\bm{S})+\mathrm{Tr}\Big[\Big(\sum_i b_i\sigma_i\Big)\bm{S}\Big]\quad\text{（2 分）}</span> 考虑 <span class="tex-math">\bm{S}=\dfrac{\hbar}{2}\bm{\sigma}</span>，有：<span class="tex-math">\mathrm{Tr}(\bm{S})=0</span>。另根据 Pauli 矩阵性质 <span class="tex-math">\sigma_i^2=I</span>，<span class="tex-math">\{\sigma_i,\sigma_j\}=0</span>  (<span class="tex-math">i\neq j</span>)，有： <span class="tex-math tex-display">\mathrm{Tr}\Big[\Big(\sum_i b_i\sigma_i\Big)S_j\Big]=\langle S_j\rangle=\sum_i b_i\,\mathrm{Tr}(\sigma_iS_j)=\frac{\hbar}{2}\sum_i b_i\,\mathrm{Tr}(\sigma_i\sigma_j)=\frac{\hbar}{2}b_j\,\mathrm{Tr}(I)=\hbar b_j\quad\text{（3 分）}</span> 所以，<span class="tex-math">b_j=\langle S_j\rangle/\hbar</span>，从而有 <span class="tex-math">\bm{b}=\langle\bm{S}\rangle/\hbar</span></p>
<p>代入原表达式有： <span class="tex-math tex-display">\rho=aI+\bm{b}\cdot\bm{\sigma}=\frac{I}{2}+\frac{\langle\bm{S}\rangle}{\hbar}\cdot\bm{\sigma}=\frac{I}{2}+\frac{2}{\hbar^2}\langle\bm{S}\rangle\cdot\bm{S}</span></p>
</dd>
</dl>
</div>
