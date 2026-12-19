---
title: "2026 年春季学期天体力学与天体测量基础期末试卷"
---

# 2026 年春季学期天体力学与天体测量基础期末试卷

<div class="exam-links">

[下载 PDF（100 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/astronomy-core/pdf/2026-spring-final-celestial-mech.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/astronomy-core/latex/2026-spring-final-celestial-mech/2026-spring-final-celestial-mech.tex)

</div>

## 一、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<div class="minipage">
<p>如图所示，天球坐标系 <span class="tex-math">\{P, Q\}</span> 的定点 <span class="tex-math">P</span> 在固定坐标系 <span class="tex-math">\{p, q\}</span> 中的经纬度为： <span class="tex-math tex-display">\begin{cases}
a_P = t, \\
b_P = \dfrac{\pi}{3}.
\end{cases}</span> 其中 <span class="tex-math">t</span> 为时间.</p>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/astronomy-core/2026-spring-final-celestial-mech-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>求任意无旋天球坐标系 <span class="tex-math">\{P, Q\}</span> 中经度零点 <span class="tex-math">Q</span> 在坐标 <span class="tex-math">\{p, q\}</span> 中的经纬度；（10分）</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>写出从 <span class="tex-math">\{p, q\}</span> 到 <span class="tex-math">\{P, Q\}</span> 的坐标变换.（10分）</p>
</dd>
</dl>
<p><span class="exam-note">（注：原图中固定系与动系经度零点分别标为 <span class="tex-math">o</span>、<span class="tex-math">O</span>，题干（1）中写作 <span class="tex-math">Q</span>）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知四维时空 <span class="tex-math">(ct, x^1, x^2, x^3)</span> 中度规为： <span class="tex-math tex-display">g_{00} = -1 + \frac{2w}{c^2}, \quad g_{0i} = 0, \quad g_{ij} = \delta_{ij}\left(1 + \frac{2w}{c^2}\right).</span> 其中 <span class="tex-math">i, j = 1, 2, 3</span>，<span class="tex-math">\delta_{ij} = \begin{cases} 1, &amp; i = j, \\ 0, &amp; i \neq j. \end{cases}</span>，<span class="tex-math">w = -\dfrac{GM}{\sqrt{(x^2)^2 + (x^2)^2 + (x^3)^2}}</span><span class="exam-errata">（勘误：分母首项原文写作 <span class="tex-math">(x^2)^2</span>，疑为 <span class="tex-math">(x^1)^2</span>；且按度规 <span class="tex-math">g_{00} = -1 + 2w/c^2</span>、<span class="tex-math">g_{ij} = \delta_{ij}(1 + 2w/c^2)</span> 的弱场符号约定，引力势应取 <span class="tex-math">w = +GM/r</span>，原文多出负号）</span>. 已知某个时钟在 <span class="tex-math">0 \leqslant t \leqslant 1</span> 的时间段内坐标为： <span class="tex-math tex-display">x^1 = \frac{GM}{\alpha}\cos t, \quad x^2 = \frac{GM}{\alpha}\sin t, \quad x^3 = 0.</span> 其中 <span class="tex-math">\alpha &gt; 0</span> 是一个量纲为 <span class="tex-math">\left[\dfrac{GM}{L}\right]</span> 的常数. 已知时钟在 <span class="tex-math">t = 0</span> 时读数为 <span class="tex-math">0</span>，求时钟在 <span class="tex-math">t = 1</span> 时的读数.（10分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知在球坐标 <span class="tex-math">(ct, r, \alpha, \delta)</span> 下球对称史瓦西时空线元为： <span class="tex-math tex-display">\mathrm{d}s^2 = -\left(1 - \frac{2GM}{rc^2}\right)\mathrm{d}c^2 t^2 + \left(1 - \frac{2GM}{rc^2}\right)^{-1}\mathrm{d}r^2 + r^2(\cos\delta^2\mathrm{d}\alpha^2 + \mathrm{d}\delta^2).</span> <span class="exam-errata">（勘误：原文 <span class="tex-math">\mathrm{d}c^2 t^2</span> 应为 <span class="tex-math">c^2\mathrm{d}t^2</span>；<span class="tex-math">\cos\delta^2</span> 应为 <span class="tex-math">\cos^2\delta</span>）</span></p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>写出史瓦西度规 <span class="tex-math">g_{\mu\nu}</span> 的矩阵形式 <span class="tex-math">(g_{ab})</span>；（5分）</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>根据度规 <span class="tex-math">g_{\mu\nu}</span> 和 <span class="tex-math">g^{\mu\nu}</span> 的关系，写出 <span class="tex-math">g^{\mu\nu}</span> 的矩阵形式 <span class="tex-math">(g^{ab})</span>；（5分）</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>计算克里斯朵夫符号 <span class="tex-math">\Gamma^2_{\mu\nu}</span>，其中 <span class="tex-math">\mu, \nu = 0, 1, 2, 3</span>.（10分）</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">N</span> 体系统 <span class="tex-math">\{m_i\}_{i=1}^N</span> 在位形空间中的分布可以由质心坐标系中的位矢 <span class="tex-math">\{\vec{\xi}_i\}_{i=1}^N</span> 描述，系统关于质心的惯量矩 <span class="tex-math">J</span> 和力函数 <span class="tex-math">V</span> 分别为： <span class="tex-math tex-display">J = \frac{1}{M}\sum_{1 \leqslant i &lt; j \leqslant N} m_i m_j \rho_{ij}, \quad V = \sum_{1 \leqslant i &lt; j \leqslant N} \frac{m_i m_j}{\rho_{ij}}.</span> 其中 <span class="tex-math">M = \sum_{i=1}^N m_i</span>，<span class="tex-math">\rho_{ij} = |\vec{\xi}_i - \vec{\xi}_j|</span>.<span class="exam-errata">（勘误：惯量矩表达式原文写作 <span class="tex-math">\rho_{ij}</span>，应为 <span class="tex-math">\rho_{ij}^2</span>）</span> 试根据中心构型是函数 <span class="tex-math">JV^2</span> 的驻点这一条件，解出所有的 <span class="tex-math">N = 4</span>-体系统的 <span class="tex-math">3</span> 维中心构型.（10分）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>如图，考虑一个平面圆型限制性三体问题，选取合适的坐标系对物理量进行无量纲化，其中两体质量分别为 <span class="tex-math">m_1 = 1 - \mu</span>，<span class="tex-math">m_2 = \mu \in \left(0, \dfrac{1}{2}\right]</span>，此处不失一般性地假设 <span class="tex-math">m_1 &gt; m_2</span><span class="exam-errata">（勘误：含 <span class="tex-math">\mu = \frac{1}{2}</span> 时应为 <span class="tex-math">m_1 \geqslant m_2</span>）</span>，有限体绕转运动周期为 <span class="tex-math">2\pi</span>. 已知有限体的拉格朗日方程为： <span class="tex-math tex-display">\begin{cases}
\ddot{\xi} - 2\dot{\eta} = \xi - \dfrac{(1 - \mu)(\xi + \mu)}{r_1^3} - \dfrac{\mu(\xi - 1 + \mu)}{r_2^3}, \\[10pt]
\ddot{\eta} - 2\dot{\xi} = \eta - \dfrac{(1 - \mu)\eta}{r_1^3} - \dfrac{\mu\eta}{r_2^3}.
\end{cases}</span> <span class="exam-errata">（勘误：第二式科里奥利项原文写作 <span class="tex-math">-2\dot{\xi}</span>，应为 <span class="tex-math">+2\dot{\xi}</span>）</span></p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>试证明有限体存在雅可比积分：（10分） <span class="tex-math tex-display">\frac{\dot{\xi}^2 + \dot{\eta}^2}{2} - \left(\frac{\xi^2 + \eta^2}{2} + \frac{1 - \mu}{r_1} + \frac{\mu}{r_2}\right) = -C.</span></p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>对于 <span class="tex-math">\mu = \dfrac{1}{2}</span>，存在稳定平衡点 <span class="tex-math">\xi = \eta = 0</span>，计算运动积分常数 <span class="tex-math">C</span> 的值；<span class="exam-errata">（勘误：<span class="tex-math">\mu = \frac{1}{2}</span> 时 <span class="tex-math">(0,0)</span> 为共线平动点 <span class="tex-math">L_1</span>，实际上不稳定）</span>（5分）</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>对于 <span class="tex-math">\mu = \dfrac{1}{2}</span>，存在稳定平衡点 <span class="tex-math">\xi = 0</span>，<span class="tex-math">\eta = \dfrac{\sqrt{3}}{2}</span>，求 <span class="tex-math">C</span> 的值.<span class="exam-errata">（勘误：<span class="tex-math">\mu = \frac{1}{2} &gt; \frac{1-\sqrt{23/27}}{2}</span>，三角平动点 <span class="tex-math">L_4</span> 实际上也不稳定）</span>（5分）</p>
</dd>
</dl>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/astronomy-core/2026-spring-final-celestial-mech-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>对于延展体，在球坐标 <span class="tex-math">(r, \lambda, \varphi)</span> 下，距离其质心 <span class="tex-math">r</span> 处的引力势可以写为： <span class="tex-math tex-display">U(r, \lambda, \varphi) = -\frac{GM}{r}\sum_{n=0}^{+\infty}\left(\frac{R}{r}\right)^n\sum_{m=0}^{n} P_{nm}(\sin\varphi)(C_{nm}\cos m\lambda + S_{nm}\sin m\lambda).</span> 其中 <span class="tex-math">M, R</span> 为延展体的质量和特征半径，<span class="tex-math">P_n(a) = \dfrac{1}{(2n)!!}\dfrac{\mathrm{d}^n}{\mathrm{d}a^n}(a^2 - 1)^n</span> 为 <span class="tex-math">a</span> 的 <span class="tex-math">n</span> 次勒让德多项式，<span class="tex-math">P_{nm}(a) = (1 - a^2)^{\frac{m}{2}}\dfrac{\mathrm{d}^m}{\mathrm{d}a^m}P_n(a)</span> 为 <span class="tex-math">a</span> 的 <span class="tex-math">n</span> 次 <span class="tex-math">m</span> 阶连带勒让德多项式.</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>写出带谐项系数和田谐项系数的下标满足的条件；（4分）</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>已知 <span class="tex-math">C_{00} = 1</span>，计算 <span class="tex-math">n = 0</span> 阶的引力势 <span class="tex-math">U(r, \lambda, \varphi)</span>，并写出引力势满足的所有对称性；（4分）</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>假设 <span class="tex-math">C_{2m}</span> 和 <span class="tex-math">S_{2m}</span> 均为已知常数，计算在直角坐标中 <span class="tex-math">P</span> 点的引力势 <span class="tex-math">U(x, y, z)</span> 的 <span class="tex-math">n = 2</span> 阶项.（12分）</p>
</dd>
</dl>
</dd>
</dl>
</div>
