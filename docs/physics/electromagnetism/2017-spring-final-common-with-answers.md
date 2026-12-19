---
title: "2017 年春季学期电磁学期末考试公共试题及参考解答"
---

# 2017 年春季学期电磁学期末考试公共试题及参考解答

<div class="exam-links">

[试题](/physics/electromagnetism/2017-spring-final-common) / [答案](/physics/electromagnetism/2017-spring-final-common-answers) / **试题+答案** · [下载 PDF（92 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/electromagnetism/pdf/2017-spring-final-common-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electromagnetism/latex/2017-spring-final-common/2017-spring-final-common.tex)

</div>

<div class="exam-body" v-pre>
<div class="center">
<p>（总分 50 分）</p>
</div>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（15 分）两个无限大载流平面间距为 <span class="tex-math">d</span>，载有电流密度为 <span class="tex-math">i</span>，电流方向相反，但每块平面中间都有一个小槽，小槽宽度为 <span class="tex-math">a</span>，两条槽中无电流，且距离也为 <span class="tex-math">d</span>. 求三个区域（I, II, III）中 A、B 和 C 三点处的磁感应强度大小与方向，距离见图所示，平面的厚度不计。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electromagnetism/2017-spring-final-common-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> 本题可以用叠加原理求解，把每个无电流的槽等效于两个电流方向相反、大小为 <span class="tex-math">I = ia</span> 的叠加，结果就为无电流的槽。因此相当于整个无限大载流平面（无槽）面电流为 <span class="tex-math">i</span>，和两根无限长直导线，电流为 <span class="tex-math">I</span>，<span class="tex-math">i</span> 方向与 <span class="tex-math">I</span> 相反所产生的磁感应强度的叠加。</p>
<p>如图，一个无限大载流平面的磁场可利用安培环路定理，有 <span class="tex-math tex-display">\oint\vec{B}\cdot\mathrm{d}\vec{l} = \mu_0I,\qquad 2BL = \mu_0iL,\qquad B = \frac{\mu_0}{2}i,</span> 方向如图所示。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electromagnetism/2017-spring-final-common-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p>两个无限大载流平面，电流方向相反。叠加后磁场为：I, III 区域为零；中间区域（II）的磁场为 <span class="tex-math tex-display">\vec{B} = -\mu_0i\,\vec{e}_{z},</span> <span class="tex-math">\vec{e}_{z}</span> 方向水平向右为正方向。</p>
<p>一根无限长直导线产生的磁场，由安培环路定理有 <span class="tex-math tex-display">B\cdot 2\pi r = \mu_0ia,\qquad\text{即}\quad B = \frac{\mu_0ia}{2\pi r}.</span></p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electromagnetism/2017-spring-final-common-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
<p>A 点由两根无限长导线产生的磁场大小为 <span class="tex-math tex-display">\begin{align*}
\vec{B}_A &amp;= -\frac{\mu_0ia}{2\pi r}\vec{e}_{z} + \frac{\mu_0ia}{2\pi(r+d)}\vec{e}_{z}\\
&amp;= -\frac{\mu_0ia}{2\pi}\left(\frac{1}{r}-\frac{1}{r+d}\right)\vec{e}_{z} = -\frac{\mu_0ia}{2\pi}\frac{d}{r(r+d)}\vec{e}_{z}
\end{align*}</span> B 点由两根无限长导线产生的磁场大小为 <span class="tex-math tex-display">\vec{B}_B = \frac{\mu_0ia}{\pi d}\vec{e}_{z} + \frac{\mu_0ia}{\pi d}\vec{e}_{z} = \frac{2\mu_0ia}{\pi d}\vec{e}_{z}</span> C 点由两根无限长导线产生的磁场大小为 <span class="tex-math tex-display">\vec{B}_C = \vec{B}_A = -\frac{\mu_0ia}{2\pi}\frac{d}{r(r+d)}\vec{e}_{z}</span> 综合以上结果，得到 A, B, C 三点的磁感应强度为 <span class="tex-math tex-display">\begin{cases}
A\text{点：}\quad \vec{B}_A = -\dfrac{\mu_0ia}{2\pi}\dfrac{d}{r(r+d)}\vec{e}_{z}\\[10pt]
B\text{点：}\quad \vec{B}_B = \mu_0i\left(\dfrac{2a}{\pi d}-1\right)\vec{e}_{z}\\[10pt]
C\text{点：}\quad \vec{B}_C = -\dfrac{\mu_0ia}{2\pi}\dfrac{d}{r(r+d)}\vec{e}_{z}
\end{cases}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（15 分）一同轴电缆，中心是半径为 <span class="tex-math">a</span> 的圆柱实心导线，外部是半径为 <span class="tex-math">b</span> 的导体薄圆筒，之间充满相对磁导率为 <span class="tex-math">\mu_r</span> 的介质。电流从实心圆柱导线流进，从外筒流出，设内、外导线电流分布均匀，求：</p>
<p>(1) 介质内外 <span class="tex-math">\bm{B}</span>、<span class="tex-math">\bm{H}</span> 和 <span class="tex-math">\bm{M}</span> 的分布；（6 分）</p>
<p>(2) 界面处的磁化电流密度；（6 分）</p>
<p>(3) 电缆单位长度的自感系数。（8 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electromagnetism/2017-spring-final-common-with-answers-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> （1）由安培环路定理，有 <span class="tex-math tex-display">\oint\vec{H}\cdot\mathrm{d}\vec{l} = \sum I</span> 有： <span class="tex-math tex-display">\begin{gather*}
r&lt;a,\quad 2\pi rH_1 = \frac{I}{\pi a^2}\pi r^2,\quad H_1 = \frac{I}{2\pi a^2}r,\quad B_1 = \frac{\mu_0Ir}{2\pi a^2},\quad M_1 = 0\\
a&lt;r&lt;b,\quad H_2 = \frac{I}{2\pi r},\quad B_2 = \frac{\mu_0\mu_rI}{2\pi r},\quad M_2 = \frac{(\mu_r-1)I}{2\pi r}\\
r&gt;b,\quad H_3 = 0,\quad B_3 = 0,\quad M_3 = 0
\end{gather*}</span></p>
<p>（2）内表面，<span class="tex-math">r=a</span> 处， <span class="tex-math tex-display">i_{m1} = \vec{n}\times(\vec{M}_1-\vec{M}_2) = -\vec{n}\times\vec{M}_2 = -(\mu_r-1)\frac{I}{2\pi a}\vec{n}\times\vec{e}_l = (\mu_r-1)\frac{I}{2\pi a}\vec{e},</span> <span class="tex-math">\vec{e}_l</span> 为电流右旋方向单位矢量，<span class="tex-math">\vec{e}</span> 为电流方向单位矢量。</p>
<p>外表面，<span class="tex-math">r=b</span> 处 <span class="tex-math tex-display">i_{m2} = \vec{n}\times(\vec{M}_2-\vec{M}_3) = \vec{n}\times\vec{M}_2 = (\mu_r-1)\frac{I}{2\pi b}\vec{n}\times\vec{e}_l = (1-\mu_r)\frac{I}{2\pi b}\vec{e}</span></p>
<p>（3）能量密度： <span class="tex-math tex-display">\begin{cases}
r&lt;a, &amp; \omega_{m1} = \dfrac{1}{2}B_1H_1 = \dfrac{\mu_0I^2r^2}{8\pi^2a^4}\\[10pt]
a&lt;r&lt;b, &amp; \omega_{m2} = \dfrac{1}{2}B_2H_2 = \dfrac{\mu_0\mu_rI^2}{8\pi^2r^2}\\[10pt]
r&gt;b, &amp; \omega_{m3} = 0
\end{cases}</span> 磁场的能量：<span class="tex-math">W_m = \displaystyle\iiint_V\omega_m\,r\,\mathrm{d}\varphi\,\mathrm{d}r\,\mathrm{d}z</span> <span class="tex-math tex-display">\begin{cases}
W_{m1} = \dfrac{\mu_0lI^2}{16\pi}, &amp; r&lt;a\\[10pt]
W_{m2} = \dfrac{\mu_0\mu_rlI^2}{4\pi}\ln\dfrac{b}{a}, &amp; a&lt;r&lt;b\\[10pt]
W_{m3} = 0, &amp; r&gt;b
\end{cases}</span> 磁场能量为：<span class="tex-math">W = W_{m1}+W_{m2}+W_{m3} = \dfrac{1}{2}LI^2</span></p>
<p>所以单位长度的自感系数 <span class="tex-math">L_0</span> 为： <span class="tex-math tex-display">L_0 = \frac{\mu_0}{2\pi}\left[\frac{1}{4}+\mu_r\ln\frac{b}{a}\right]</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（20 分）一个半径为 <span class="tex-math">a</span> 的大线圈接到一个电动势为 <span class="tex-math">\mathscr{E}</span> 的电源上，使之通有电流 <span class="tex-math">I</span>，其轴上有一个无限小线圈，两者共轴，小线圈面积为 <span class="tex-math">S</span>，电阻为 <span class="tex-math">r</span>.</p>
<p>(1) 设 <span class="tex-math">t=0</span> 时刻两者距离为 <span class="tex-math">z_0</span>，此时小线圈沿轴运动的速度为 <span class="tex-math">v</span>，求小线圈中感应电流大小和方向。（6 分）</p>
<p>(2) 求出此时小线圈受到的安培力；（提示 <span class="tex-math">\vec{F} = m\dfrac{\partial B}{\partial z}\vec{e}_{z}</span>，<span class="tex-math">m</span> 为小线圈的磁矩）（4 分）</p>
<p>(3) 在线圈运动过程中，为了维持大线圈中的电流 <span class="tex-math">I</span> 不变，则需要改变其电动势的值，请给出 <span class="tex-math">\Delta\mathscr{E}</span> 的大小，是增加还是减少？（10 分）（近似认为此时的 <span class="tex-math">v</span> 为常数）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electromagnetism/2017-spring-final-common-with-answers-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> （1）大线圈在轴线上的磁感应强度为 <span class="tex-math tex-display">B(z) = \frac{\mu_0}{2}\frac{Ia^2}{(a^2+z^2)^{3/2}}</span> 小线圈在 <span class="tex-math">t=0</span> 瞬间的磁通量为 <span class="tex-math tex-display">\Phi = \vec{B}\cdot\vec{S} = BS = \frac{\mu_0}{2}\frac{Ia^2S}{(a^2+z^2)^{3/2}}</span> 小线圈中的感应电流为 <span class="tex-math tex-display">i = \frac{\mathscr{E}}{r} = -\frac{1}{r}\frac{\mathrm{d}\Phi}{\mathrm{d}t} = -\frac{S}{r}\frac{\mathrm{d}B}{\mathrm{d}z}\cdot\frac{\mathrm{d}z}{\mathrm{d}t} = \frac{3\mu_0}{2r}\frac{Ia^2Svz}{(a^2+z^2)^{5/2}}</span> 即 <span class="tex-math tex-display">i(z_0) = \frac{3\mu_0Ia^2Sv}{2r}\frac{z_0}{(a^2+z_0^2)^{5/2}}</span> 电流的方向同 <span class="tex-math">I</span>，即按右手螺旋方向为 <span class="tex-math">z</span> 正方向。</p>
<p>（2）小线圈的磁矩为 <span class="tex-math">\vec{m} = iS\vec{e}_{z}</span>，其所受到的梯度力为 <span class="tex-math tex-display">\begin{align*}
\vec{F} = m\frac{\partial B}{\partial z}\vec{e}_{z} &amp;= m\left(-\frac{3\mu_0Ia^2}{2}\frac{z}{(a^2+z^2)^{5/2}}\right)\vec{e}_{z}\\
&amp;= \left(\frac{3\mu_0Ia^2S^2v}{2r}\frac{z}{(a^2+z^2)^{5/2}}\right)\left(-\frac{3\mu_0Ia^2}{2}\frac{z}{(a^2+z^2)^{5/2}}\right)\vec{e}_{z}\\
&amp;= -\left(\frac{3\mu_0Ia^2S}{2}\right)^2\frac{z^2v}{r(a^2+z^2)^5}\vec{e}_{z}
\end{align*}</span> <span class="tex-math">z</span> 用 <span class="tex-math">z_0</span> 代入，即为小线圈在 <span class="tex-math">z_0</span> 处受到的作用力，其方向沿 <span class="tex-math">-z</span> 方向，即为阻尼力。</p>
<p>（3）无源小线圈向右运动，而远离大线圈时，其贡献于后者的正向磁通量 <span class="tex-math">\Phi_{21}</span> 要减少，相应的互感电动势 <span class="tex-math">\mathscr{E}_{21}</span> 为正向，即 <span class="tex-math">\mathscr{E}_{21}&gt;0</span>，为维持 <span class="tex-math">I</span> 不变，有源大线圈中的电动势需要改变一个 <span class="tex-math">\Delta\mathscr{E}</span>，即使 <span class="tex-math">\Delta\mathscr{E}+\mathscr{E}_{21} = 0</span>，即 <span class="tex-math tex-display">\Delta\mathscr{E} = -\mathscr{E}_{21} = -\left(-\frac{\mathrm{d}\Phi_{21}}{\mathrm{d}t}\right) = M\frac{\mathrm{d}i}{\mathrm{d}t}</span> 由上面（1）的磁通量结果，可以得到两线圈之间的互感系数为 <span class="tex-math tex-display">M = \frac{\Phi}{I} = \frac{\mu_0}{2}\frac{a^2S}{(a^2+z^2)^{3/2}}</span> 由（1）得到的 <span class="tex-math">i</span>，有 <span class="tex-math tex-display">\begin{align*}
\frac{\mathrm{d}i}{\mathrm{d}t} &amp;= \frac{3\mu_0a^2ISv}{2r}\frac{\mathrm{d}}{\mathrm{d}t}\frac{z}{(a^2+z^2)^{5/2}} = \frac{3\mu_0a^2ISv^2}{2r}\frac{1-\dfrac{5z^2}{z^2+a^2}}{(a^2+z^2)^{5/2}}\\
&amp;= \frac{3\mu_0a^2ISv^2}{2r}\frac{a^2-4z^2}{(a^2+z^2)^{7/2}}
\end{align*}</span> 最终有 <span class="tex-math tex-display">\begin{align*}
\Delta\varepsilon = M\frac{\mathrm{d}i}{\mathrm{d}t} &amp;= \frac{\mu_0}{2}\frac{a^2S}{(a^2+z^2)^{3/2}}\cdot\frac{3\mu_0a^2ISv^2}{2r}\frac{a^2-4z^2}{(a^2+z^2)^{7/2}}\\
&amp;= \frac{3\mu_0^2a^4IS^2v^2}{4r}\frac{a^2-4z^2}{(a^2+z^2)^{52}}
\end{align*}</span> <span class="exam-errata">（勘误：末式分母指数原文作 52，应为 <span class="tex-math">3/2+7/2 = 5</span>）</span></p>
<p>可见，<span class="tex-math">\Delta\mathscr{E}&gt;0</span> 或 <span class="tex-math">\Delta\mathscr{E}&lt;0</span> 取决于 <span class="tex-math">(a^2-4z^2)</span>，当 <span class="tex-math tex-display">z&gt;a/2\text{ 时，}\Delta\mathscr{E}&lt;0;\qquad z&lt;a/2\text{ 时，}\Delta\mathscr{E}&gt;0.</span></p>
</dd>
</dl>
</div>
