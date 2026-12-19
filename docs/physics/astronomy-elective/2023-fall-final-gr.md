---
title: "2023 年秋季学期广义相对论期末试卷（回忆版，AI 重构）"
---

# 2023 年秋季学期广义相对论期末试卷（回忆版，AI 重构）

<div class="exam-links">

[下载 PDF（99 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/astronomy-elective/pdf/2023-fall-final-gr.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/astronomy-elective/latex/2023-fall-final-gr/2023-fall-final-gr.tex)

</div>

<div class="exam-body" v-pre>
<p><span class="exam-recall-note">（回忆版注：本卷根据评课社区回忆内容结合课程讲义由 AI（Gemini 3）重构生成，并非真题原卷。）</span></p>
</div>

## 一、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>考虑一个静态球对称的弱引力场，其线元形式如下： <span class="tex-math tex-display">\begin{equation}
\mathrm{d}s^2 = -\left(1 - 2\alpha\frac{GM}{r}\right)\mathrm{d}t^2 + \left(1 + 2\gamma\frac{GM}{r}\right)\mathrm{d}r^2 + r^2\mathrm{d}\Omega^2
\end{equation}</span> 其中 <span class="tex-math">M</span> 为中心天体质量，<span class="tex-math">\alpha</span> 和 <span class="tex-math">\gamma</span> 为常数参数<span class="exam-note">（注：式 (1) 取自然单位制 <span class="tex-math">c = 1</span>，第 (4) 问恢复了光速 <span class="tex-math">c</span>）</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>利用测地线方程或拉格朗日量守恒律，写出光子在赤道平面（<span class="tex-math">\theta = \pi/2</span>）运动的能量守恒方程和角动量守恒方程。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>推导光子的轨道微分方程 <span class="tex-math">u(\phi)</span>，其中 <span class="tex-math">u = 1/r</span>。保留到 <span class="tex-math">GM</span> 的一阶项（弱场近似）。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设光子从无穷远处入射，瞄准距离（Impact Parameter）为 <span class="tex-math">b</span>。计算光线掠过大质量天体后的总偏折角 <span class="tex-math">\delta\phi</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>结合结果说明：如果通过观测测得光线偏折角为爱因斯坦预言值 <span class="tex-math">4GM/bc^2</span>，这是否足以证明广义相对论的正确性？（提示：讨论参数 <span class="tex-math">\alpha</span> 和 <span class="tex-math">\gamma</span> 对结果的贡献）。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>在黎曼几何中，自由粒子（或光子）沿测地线运动。定义粒子运动的作用量 <span class="tex-math">S</span> 为路径长度（或固有时的积分）： <span class="tex-math tex-display">\begin{equation}
S = \int_{\lambda_1}^{\lambda_2} L(x^\mu, \dot{x}^\mu)\,\mathrm{d}\lambda
\end{equation}</span> 选取拉格朗日量为 <span class="tex-math">L = \frac{1}{2}g_{\mu\nu}\dot{x}^\mu\dot{x}^\nu</span>，其中 <span class="tex-math">\dot{x}^\mu = \frac{\mathrm{d}x^\mu}{\mathrm{d}\lambda}</span>，<span class="tex-math">\lambda</span> 为仿射参数<span class="exam-note">（注：严格而言，路径长度（或固有时）的被积函数为 <span class="tex-math">\sqrt{|g_{\mu\nu}\dot{x}^\mu\dot{x}^\nu|}</span>；取 <span class="tex-math">L = \frac{1}{2}g_{\mu\nu}\dot{x}^\mu\dot{x}^\nu</span> 可在仿射参数下等价给出测地线方程，且同样适用于光子）</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>写出欧拉-拉格朗日方程（Euler-Lagrange Equation）的一般形式： <span class="tex-math tex-display">\begin{equation}
\frac{\mathrm{d}}{\mathrm{d}\lambda}\left(\frac{\partial L}{\partial \dot{x}^\sigma}\right) - \frac{\partial L}{\partial x^\sigma} = 0
\end{equation}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>计算 <span class="tex-math">\frac{\partial L}{\partial \dot{x}^\sigma}</span> 和 <span class="tex-math">\frac{\partial L}{\partial x^\sigma}</span> 的具体表达式。（注意：度规张量 <span class="tex-math">g_{\mu\nu}</span> 是坐标 <span class="tex-math">x</span> 的函数）。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>将上述结果代入欧拉-拉格朗日方程，并利用度规的对称性，详细推导并证明测地线方程为： <span class="tex-math tex-display">\begin{equation}
\frac{\mathrm{d}^2 x^\sigma}{\mathrm{d}\lambda^2} + \Gamma^\sigma_{\mu\nu}\frac{\mathrm{d}x^\mu}{\mathrm{d}\lambda}\frac{\mathrm{d}x^\nu}{\mathrm{d}\lambda} = 0
\end{equation}</span> 其中 <span class="tex-math">\Gamma^\sigma_{\mu\nu} = \frac{1}{2}g^{\sigma\rho}(\partial_\mu g_{\nu\rho} + \partial_\nu g_{\mu\rho} - \partial_\rho g_{\mu\nu})</span> 是克里斯托费尔符号。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>考虑一个由三个黑洞组成的系统：一个质量为 <span class="tex-math">M</span> 的超大质量黑洞静止在原点，两个质量均为 <span class="tex-math">m</span>（<span class="tex-math">m \ll M</span>）的恒星级黑洞在同一平面内绕 <span class="tex-math">M</span> 作圆周运动。这两个小黑洞始终位于直径的两端（即相位差为 <span class="tex-math">180^\circ</span>），轨道半径均为 <span class="tex-math">R</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>分析其中一个小黑洞 <span class="tex-math">m</span> 的受力情况（考虑中心黑洞 <span class="tex-math">M</span> 的引力和另一个小黑洞 <span class="tex-math">m</span> 的引力）。利用牛顿力学推导该系统的轨道角速度 <span class="tex-math">\omega</span> 的表达式。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>建立坐标系，设轨道平面为 <span class="tex-math">xy</span> 平面。计算该双小黑洞系统（不包括静止的 <span class="tex-math">M</span>）的质量四极矩张量 <span class="tex-math">Q_{ij}</span> 的非零分量。</p>
<p>（提示：<span class="tex-math">Q_{ij} = \sum_A m_A (3x_i^A x_j^A - r_A^2\delta_{ij})</span>。利用 <span class="tex-math">x_1 = -x_2</span> 的对称性简化计算）。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>根据四极辐射公式 <span class="tex-math">P = \frac{G}{5c^5}\langle \dddot{Q}_{ij}\dddot{Q}^{ij}\rangle</span><span class="exam-errata">（勘误：按第 (2) 问所给定义 <span class="tex-math">Q_{ij} = \sum_A m_A (3x_i^A x_j^A - r_A^2\delta_{ij})</span>，四极辐射公式的系数应为 <span class="tex-math">G/(45c^5)</span>；系数 <span class="tex-math">G/(5c^5)</span> 对应无迹四极矩定义 <span class="tex-math">Q_{ij} = \sum_A m_A (x_i^A x_j^A - r_A^2\delta_{ij}/3)</span>）</span>，计算该系统发射引力波的平均功率 <span class="tex-math">\bar{P}</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>如果忽略中心黑洞 <span class="tex-math">M</span>，仅考虑这两个小黑洞在相互引力作用下绕共同质心（相距 <span class="tex-math">2R</span>）旋转，其引力波辐射功率 <span class="tex-math">P_{\mathrm{binary}}</span> 是多少？比较两种情况下的辐射效率差异。</p>
</dd>
</dl>
</dd>
</dl>
</div>
