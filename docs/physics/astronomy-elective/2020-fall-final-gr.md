---
title: "2020 年秋季学期广义相对论期末试卷（回忆版，AI 重构）"
---

# 2020 年秋季学期广义相对论期末试卷（回忆版，AI 重构）

<div class="exam-links">

[下载 PDF（89 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/astronomy-elective/pdf/2020-fall-final-gr.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/astronomy-elective/latex/2020-fall-final-gr/2020-fall-final-gr.tex)

</div>

<div class="exam-body" v-pre>
<p><span class="exam-recall-note">（回忆版注：本卷根据评课社区回忆内容结合课程讲义由 AI（Gemini 3）重构生成，并非真题原卷。）</span></p>
</div>

## 一、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>在狭义相对论的闵可夫斯基空间（Minkowski Spacetime）中，麦克斯韦方程组（Maxwell Equations）可以写为协变形式。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>定义电磁场张量 <span class="tex-math">F^{\mu\nu}</span>。已知电场 <span class="tex-math">\bm{E}</span> 和磁场 <span class="tex-math">\bm{B}</span>，写出 <span class="tex-math">F^{\mu\nu}</span> 的分量形式（矩阵形式）。</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p><strong>[EX]</strong> 证明非齐次麦克斯韦方程组 <span class="tex-math">\nabla \cdot \bm{E} = 4\pi \rho</span> 和 <span class="tex-math">\nabla \times \bm{B} - \dfrac{\partial \bm{E}}{\partial t} = 4\pi \bm{J}</span> 可以统一写为： <span class="tex-math tex-display">\partial_\alpha F^{\alpha\beta} = -4\pi J^\beta,</span> 其中 <span class="tex-math">J^\beta = (\rho, \bm{J})</span> 是四维电流密度矢量。</p>
</dd>
</dl>
<p>根据广义协变原理（Principle of General Covariance），将上述麦克斯韦方程组推广到一般的黎曼空间（Riemannian Space）。</p>
<dl class="exam-list">
<dt><span>（3）</span></dt>
<dd>
<p>写出黎曼空间中推广后的麦克斯韦方程组形式。</p>
</dd>
<dt><span>（4）</span></dt>
<dd>
<p>说明在黎曼空间中，普通的偏导数 <span class="tex-math">\partial_\mu</span> 应替换为什么数学运算？并写出该运算对二阶张量 <span class="tex-math">F^{\mu\nu}</span> 的具体表达式（利用克里斯托费尔符号 <span class="tex-math">\Gamma^\lambda_{\mu\nu}</span>）。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>考虑一个由地球和太阳组成的双星系统（视为质点），假设它们绕共同质心作圆周运动。根据广义相对论，该系统会通过引力波辐射损失能量。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p><strong>[EX]</strong> 写出双星系统的四极矩引力辐射功率公式（Quadrupole Formula）。<br />
（提示：<span class="tex-math">P = -\dfrac{\mathrm{d}E}{\mathrm{d}t} = \dfrac{32}{5}\dfrac{G^4}{c^5}\cdots</span>）</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>由于能量损失，地球绕太阳的轨道半径 <span class="tex-math">r</span> 和公转周期 <span class="tex-math">T</span> 会随时间变化。利用牛顿力学中的能量-轨道半径关系 <span class="tex-math">E = -\dfrac{GMm}{2r}</span> 和开普勒第三定律，推导轨道周期变化率 <span class="tex-math">\dot{T}</span> 与 <span class="tex-math">T</span> 的关系式。</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p><strong>[EX]</strong> 假设初始时刻 <span class="tex-math">t = 0</span> 时周期为 <span class="tex-math">T_0</span>，计算周期 <span class="tex-math">T(t)</span> 随时间 <span class="tex-math">t</span> 的函数关系。说明该系统会导致周期减小还是增大？</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>在史瓦西度规（Schwarzschild Metric）描述的球对称引力场中，考虑一个有质量粒子的运动。度规形式为： <span class="tex-math tex-display">ds^2 = -\left(1 - \frac{2GM}{r}\right) dt^2 + \left(1 - \frac{2GM}{r}\right)^{-1} dr^2 + r^2 d\Omega^2.</span></p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>写出粒子在赤道平面（<span class="tex-math">\theta = \pi/2</span>）运动的有效势能（Effective Potential）<span class="tex-math">V_{\mathrm{eff}}(r)</span> 的表达式。</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p><strong>[EX]</strong> 证明对于有质量粒子，存在一个最内稳定圆轨道（Innermost Stable Circular Orbit, ISCO）。计算该轨道的半径 <span class="tex-math">r_{\mathrm{ISCO}}</span>（用中心天体质量 <span class="tex-math">M</span> 表示）。</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>计算粒子在 ISCO 轨道上的单位质量引力势能（或具体的能量 <span class="tex-math">E</span>）。<span class="exam-note">（注：此处“具体的能量”系英文 specific energy（单位质量能量/比能）的直译。）</span></p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>本题考察中子星和白矮星的相关物理性质。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p><strong>[EX]</strong> 对于由简并费米子气体（如电子或中子）组成的致密星体，计算其费米能（Fermi Energy）<span class="tex-math">E_F</span> 与粒子数密度 <span class="tex-math">n</span> 的关系。（分相对论性和非相对论性两种情况讨论）。</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p><strong>[EX]</strong> 估算中子星的<strong>最小自转周期</strong>。假设中子星质量 <span class="tex-math">M \approx 1.4 M_\odot</span>，半径 <span class="tex-math">R \approx 10\,\mathrm{km}</span>，利用牛顿引力下的质量脱落极限（Keplerian limit）进行估算。</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p><strong>[EX]</strong> 中子星的非球对称性（椭率 <span class="tex-math">\epsilon</span>）会导致引力波辐射。若已知某中子星的自转频率为 <span class="tex-math">f</span>，距离地球为 <span class="tex-math">d</span>，且观测到的引力波特征应变振幅为 <span class="tex-math">h_0</span>，请根据四极辐射公式推导计算该中子星椭率 <span class="tex-math">\epsilon</span> 的表达式。</p>
</dd>
</dl>
</dd>
</dl>
</div>
