---
title: "2023 年秋季学期电磁学期中试卷及参考解答"
---

# 2023 年秋季学期电磁学期中试卷及参考解答

<div class="exam-links">

[试题](/physics/electromagnetism/2023-fall-midterm) / [答案](/physics/electromagnetism/2023-fall-midterm-answers) / **试题+答案** · [下载 PDF（133 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/electromagnetism/pdf/2023-fall-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electromagnetism/latex/2023-fall-midterm/2023-fall-midterm.tex)

</div>

## 一、填空【11 分】

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>一边长为 <span class="tex-math">a</span> 的正三角形顶点上分别放置了电量为 <span class="tex-math">q,2q,2q</span> 的三个点电荷，则三角形重心 <span class="tex-math">O</span> 处的电场强度为<span class="blank"></span>，方向为<span class="blank"></span>。将一个电量为 <span class="tex-math">q</span> 的电荷从无穷远处移动到 <span class="tex-math">O</span> 点，外力需做功<span class="blank"></span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electromagnetism/2023-fall-midterm-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> 评分说明：对于不能得满分的情况，分为以下五种，分别记为情况 I, II, III, IV, V： I. 答案正确但是过程较少；II. 答案错误但是思路正确；III. 答案正确但是思路错误或者没有过程；IV. 答案错误、过程错误较多但与正确答案有一定联系；V. 答案错误并与正确答案相去甚远或仅作答很小的一部分。比情况 I 更好的情况，得满分；比情况 V 更差的情况，得 0 分。</p>
<p>第一空答案：<span class="tex-math">\dfrac{3q}{4\pi\epsilon_0a^2}</span> 「2 分。等价表达式都得满分，但是回答 <span class="tex-math">\dfrac{3q}{4\pi\epsilon_0a^2},\dfrac{3q^2}{4\pi\epsilon_0a^2},\dfrac{3q^2}{4\pi\epsilon_0a}</span> 不得分」；<span class="exam-errata">（勘误：所列“不得分”的第一个表达式与正确答案相同，疑有误）</span></p>
<p>第二空答案：<span class="tex-math">e_x</span> 「2 分。回答“竖直向上”“<span class="tex-math">X</span> 轴正方向”“<span class="tex-math">\mathbf i</span> 方向”都得满分，但是回答 <span class="tex-math">-e_x</span> 不得分」；<span class="exam-errata">（勘误：按题图坐标系，竖直向上为 <span class="tex-math">y</span> 轴正方向）</span></p>
<p>第三空答案：<span class="tex-math">\dfrac{5\sqrt3q^2}{4\pi\epsilon_0a}</span> 「2 分。等价表达式都得满分，但是回答 <span class="tex-math">\dfrac{5\sqrt3q}{4\pi\epsilon_0a},\dfrac{5\sqrt3q}{4\pi\epsilon_0a^2},\dfrac{5\sqrt3q^2}{4\pi\epsilon_0a^2}</span> 不得分」。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知 5 个薄导体板相互靠得很近，带电量如右图，单位为库伦，若导体板达到静电平衡，则各板 10 个表面从左至右的电荷量分别为<span class="blank"></span>库伦。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electromagnetism/2023-fall-midterm-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> 答案：<span class="tex-math">-2,\ 10,\ -10,\ 5,\ -5,\ -6,\ 6,\ 1,\ -1,\ -2</span> 「5 分。每个正确得 0.5 分，并将最后得分四舍五入」。</p>
</dd>
</dl>
</div>

## 二、【12 分】

<div class="exam-body" v-pre>
<p>半径为 <span class="tex-math">R_1</span> 的导体球外套一个与它同心的导体球壳，壳的内外半径分别为 <span class="tex-math">R_2,R_3</span>，球与壳之间充满空气，壳外也是空气。使球带电 <span class="tex-math">Q</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求这个系统储存的静电能。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>如果用导线把球与球壳连接，系统的静电能又如何？</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electromagnetism/2023-fall-midterm-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> (1) 根据高斯定理，电场强度为 <span class="tex-math tex-display">\mathbf E=\begin{cases}
\mathbf 0, &amp; r&lt;R_1,\\[2pt]
\dfrac{Q}{4\pi\epsilon_0r^2}\hat{\mathbf r}, &amp; R_1&lt;r&lt;R_2,\\[2pt]
\mathbf 0, &amp; R_2&lt;r&lt;R_3,\\[2pt]
\dfrac{Q}{4\pi\epsilon_0r^2}\hat{\mathbf r}, &amp; r&gt;R_3,
\end{cases}</span> 电能为 <span class="tex-math tex-display">W=\int_{\mathbb R^3}\frac12\epsilon_0\mathbf E^2\,\mathrm{d}V=\left(\int_{R_1}^{R_2}+\int_{R_3}^{\infty}\right)\frac12\epsilon_0\left(\frac{Q}{4\pi\epsilon_0r^2}\right)^2 4\pi r^2\,\mathrm{d}r=\frac{Q^2}{8\pi\epsilon_0}\left(\frac1{R_1}-\frac1{R_2}+\frac1{R_3}\right).</span> 「8 分。情况 I – V 分别得 7, 5, 3, 2, 1 分」。</p>
<p>(2) 接上导线后，导体球与导体球壳电势相等。令此时导体球带电量为 <span class="tex-math">q</span>，根据高斯定理，电场强度为 <span class="tex-math tex-display">\mathbf E=\begin{cases}
\mathbf 0, &amp; r&lt;R_1,\\[2pt]
\dfrac{q}{4\pi\epsilon_0r^2}\hat{\mathbf r}, &amp; R_1&lt;r&lt;R_2,\\[2pt]
\mathbf 0, &amp; R_2&lt;r&lt;R_3,\\[2pt]
\dfrac{Q}{4\pi\epsilon_0r^2}\hat{\mathbf r}, &amp; r&gt;R_3,
\end{cases}</span> 电势为 <span class="tex-math tex-display">V(r)=\int_r^{\infty}\mathbf E\cdot\,\mathrm{d}\mathbf R=\begin{cases}
\dfrac{Q}{4\pi\epsilon_0R_3}+\dfrac{q}{4\pi\epsilon_0}\left(\dfrac1{R_1}-\dfrac1{R_2}\right), &amp; r&lt;R_1,\\[8pt]
\dfrac{Q}{4\pi\epsilon_0R_3}+\dfrac{q}{4\pi\epsilon_0}\left(\dfrac1{r}-\dfrac1{R_2}\right), &amp; R_1&lt;r&lt;R_2,\\[8pt]
\dfrac{Q}{4\pi\epsilon_0R_3}, &amp; R_2&lt;r&lt;R_3,\\[8pt]
\dfrac{Q}{4\pi\epsilon_0R}, &amp; R&gt;R_3,
\end{cases}</span> <span class="exam-errata">（勘误：最后一行的 <span class="tex-math">R</span> 应为 <span class="tex-math">r</span>）</span></p>
<p>因为导体球与导体球壳电势相等，所以 <span class="tex-math tex-display">\frac{Q}{4\pi\epsilon_0R_3}+\frac{q}{4\pi\epsilon_0}\left(\frac1{R_1}-\frac1{R_2}\right)=\frac{Q}{4\pi\epsilon_0R_3},\qquad q=0,</span> 所以电场强度为 <span class="tex-math tex-display">\mathbf E=\begin{cases}
\mathbf 0, &amp; r&lt;R_3,\\[2pt]
\dfrac{Q}{4\pi\epsilon_0r^2}\hat{\mathbf r}, &amp; r&gt;R_3,
\end{cases}</span> 电能为 <span class="tex-math tex-display">W=\int_{\mathbb R^3}\frac12\epsilon_0\mathbf E^2\,\mathrm{d}V=\int_{R_3}^{\infty}\frac12\epsilon_0\left(\frac{Q}{4\pi\epsilon_0r^2}\right)^2 4\pi r^2\,\mathrm{d}r=\frac{Q^2}{8\pi\epsilon_0R_3}.</span> 「4 分。情况 I – V 分别得 3, 3, 1, 1, 0 分」</p>
</div>

## 三、【11 分】

<div class="exam-body" v-pre>
<p>内外两层导体球壳半径分别为 <span class="tex-math">R_1,R_2</span>，厚度忽略不计。在腔内离球心的距离为 <span class="tex-math">d</span> 处 <span class="tex-math">(d&lt;R_1)</span> 固定一点电荷 <span class="tex-math">q</span>，选无穷远为电势零点。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求球心 <span class="tex-math">O</span> 处的电势。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>若内外两层导体球壳内 <span class="tex-math">(R_1&lt;r&lt;R_2)</span> 充满绝对介电常数为 <span class="tex-math">\epsilon</span> 的电介质，求球心 <span class="tex-math">O</span> 处的电势。</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electromagnetism/2023-fall-midterm-with-answers-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> (1) 如图所示，令内部的导体球壳内半径与外半径分别为 <span class="tex-math">R_1-\delta_1,R_1</span>，内表面与外表面分别记为 <span class="tex-math">S_1,S_2</span>；外部的导体球壳内半径与外半径分别为 <span class="tex-math">R_2-\delta_2,R_2</span>，内表面与外表面分别记为 <span class="tex-math">S_3,S_4</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electromagnetism/2023-fall-midterm-with-answers-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
<dl class="exam-list">
<dt><span>I.</span></dt>
<dd>
<p>选取半径为 <span class="tex-math">r_1\,(R_1-\delta_1&lt;r_1&lt;R_1)</span> 的球面「高斯面」，根据高斯定理，可得表面 <span class="tex-math">S_1</span> 带电量为 <span class="tex-math">-q</span>；</p>
</dd>
<dt><span>II.</span></dt>
<dd>
<p>根据内球壳总体不带电的性质，可得表面 <span class="tex-math">S_2</span> 带电量为 <span class="tex-math">q</span>；</p>
</dd>
<dt><span>III.</span></dt>
<dd>
<p>选取半径为 <span class="tex-math">r_2\,(R_2-\delta_2&lt;r_2&lt;R_2)</span> 的球面「高斯面」，根据高斯定理，可得表面 <span class="tex-math">S_3</span> 带电量为 <span class="tex-math">-q</span>；</p>
</dd>
<dt><span>IV.</span></dt>
<dd>
<p>根据外球壳总体不带电的性质，可得表面 <span class="tex-math">S_4</span> 带电量为 <span class="tex-math">q</span>。</p>
</dd>
</dl>
<p>而表面 <span class="tex-math">S_1,S_2,S_3,S_4</span> 均为球面，球面与球心 <span class="tex-math">O</span> 处的距离处处相等。因此，球心 <span class="tex-math">O</span> 处的电势为 <span class="tex-math tex-display">V=\lim_{\delta_1\to0,\delta_2\to0}\frac1{4\pi\epsilon_0}\left(\frac qd-\frac{q}{R_1-\delta_1}+\frac q{R_1}-\frac q{R_2-\delta_2}+\frac q{R_2}\right)=\frac{q}{4\pi\epsilon_0d}.</span> 「5 分。情况 I – V 分别得 4, 4, 4, 2, 1 分」</p>
<p>(2) 由 (1) 可得，表面 <span class="tex-math">S_1</span> 带电量为 <span class="tex-math">-q</span>，表面 <span class="tex-math">S_2</span> 自由电荷的电量为 <span class="tex-math">q</span>，表面 <span class="tex-math">S_3</span> 自由电荷的电量为 <span class="tex-math">-q</span>，表面 <span class="tex-math">S_4</span> 带电量为 <span class="tex-math">q</span>。令表面 <span class="tex-math">S_2,S_3</span> 极化电荷的电量分别为 <span class="tex-math">q_2',q_3'</span>，电介质内部极化电荷的密度为 <span class="tex-math">\rho'</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electromagnetism/2023-fall-midterm-with-answers-fig-06.svg" alt="图 6" loading="lazy" /></span></div>
</div>
<p>选取半径为 <span class="tex-math">r_3\,(R_1&lt;r_3&lt;R_2-\delta_2)</span> 的球面「高斯面」，根据高斯定理，电位移矢量为 <span class="tex-math tex-display">D=\frac{q}{4\pi r_3^2},</span> 因此，极化矢量为 <span class="tex-math tex-display">P=D-\epsilon_0E=\left(1-\frac{\epsilon_0}{\epsilon}\right)D=\left(1-\frac{\epsilon_0}{\epsilon}\right)\frac{q}{4\pi r_3^2},\qquad
\rho'=-\operatorname{div}\mathbf P\equiv0,</span> 因此，极化电荷只分布在表面 <span class="tex-math">S_2,S_3</span> 上。 <span class="tex-math tex-display">q_2'=-\int_{\partial B(0,r_3)}\mathbf P\cdot\,\mathrm{d}\mathbf A=-P(r_3)4\pi r_3^2=-\left(1-\frac{\epsilon_0}{\epsilon}\right)q,\qquad
q_3'=-q_2'=\left(1-\frac{\epsilon_0}{\epsilon}\right)q,</span> 因此，球心 <span class="tex-math">O</span> 处的电势为 <span class="tex-math tex-display">\begin{aligned}
V&amp;=\lim_{\delta_1\to0,\delta_2\to0}\frac1{4\pi\epsilon_0}\left(\frac qd-\frac{q}{R_1-\delta_1}+\frac q{R_1}-\frac q{R_2-\delta_2}+\frac q{R_2}+\frac{q_2'}{R_1}+\frac{q_3'}{R_2-\delta_2}\right)\\
&amp;=\frac{q}{4\pi\epsilon_0}\left(\frac1d-\left(1-\frac{\epsilon_0}{\epsilon}\right)\left(\frac1{R_1}-\frac1{R_2}\right)\right).
\end{aligned}</span> 「6 分。情况 I – V 分别得 5, 5, 4, 3, 1 分」</p>
</div>

## 四、【12 分】

<div class="exam-body" v-pre>
<p>一人在雷雨天站在大地表面。设大地的电导率为 <span class="tex-math">\sigma</span>。雷电通过离人水平距离为 <span class="tex-math">L</span>，半径为 <span class="tex-math">R</span>，上表面与地面齐平，电导率为 <span class="tex-math">\sigma_0</span> 的导体半球向大地流入强度为 <span class="tex-math">I</span> 的电流。求</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>当人向雷电击中方向迈出距离为 <span class="tex-math">a</span> 的一步时两脚之间的电势差。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>半球面上和大地中的电荷分布。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>大地所发的焦耳热功率密度分布。</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electromagnetism/2023-fall-midterm-with-answers-fig-07.svg" alt="图 7" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> (1) 电流密度分布为 <span class="tex-math tex-display">J=\frac{I}{2\pi r^2},\quad r&gt;0,</span> 电场强度分布为 <span class="tex-math tex-display">E=\begin{cases}
\dfrac{I}{2\pi\sigma_0r^2}, &amp; 0&lt;r&lt;R,\\[6pt]
\dfrac{I}{2\pi\sigma r^2}, &amp; r&gt;R,
\end{cases}</span> 因此两脚之间的电势差为 <span class="tex-math tex-display">V=\int_{L-a/2}^{L+a/2}E\,\mathrm{d}r=\frac{I}{2\pi\sigma}\left(\frac1{L-a/2}-\frac1{L+a/2}\right)=\frac{I}{2\pi\sigma}\frac{a}{L^2-a^2/4}\approx\frac{I}{2\pi\sigma}\frac{a}{L^2}.</span> 「5 分。表达式可能不尽相同，但是只要在 <span class="tex-math">a\ll L</span> 的情况下，近似结果与答案相同则得满分；计算结果为负值，但是绝对值近似结果与答案相同也得满分。情况 I – V 分别得 4, 4, 3, 2, 1 分」</p>
<p>(2) 半球面上的电荷面密度为 <span class="tex-math tex-display">\rho_S=\epsilon_0\left(\lim_{r\searrow R}E-\lim_{r\nearrow R}E\right)\equiv\frac{\epsilon_0I}{2\pi R^2}\left(\frac1\sigma-\frac1{\sigma_0}\right),</span> 大地中的电荷密度为 <span class="tex-math tex-display">\rho=\epsilon_0(\operatorname{div}\mathbf E)\equiv0.</span> 「5 分。情况 I – V 分别得 4, 4, 3, 2, 1 分」</p>
<p>(3) 焦耳热功率密度为 <span class="tex-math tex-display">p=\frac{J^2}{\sigma}=\frac{I^2}{4\pi^2r^4\sigma}.</span> 「2 分。情况 I – V 分别得 1, 1, 1, 1, 1 分」</p>
</div>

## 五、【15 分】

<div class="exam-body" v-pre>
<p>一半径为 <span class="tex-math">R</span> 的导体球的球心位于 <span class="tex-math">x</span> 轴上的 <span class="tex-math">O</span> 点处，置于平行于 <span class="tex-math">x</span> 轴的均匀外场 <span class="tex-math">E_0</span> 中，并达到静电平衡，求</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>导体球表面的电荷面密度。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>导体球在外场 <span class="tex-math">E_0</span> 中的电势能。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">x</span> 轴上距离球心为 <span class="tex-math">r\,(r\gg R)</span> 处的电场强度。</p>
</dd>
</dl>
<p>「提示：静电平衡下的导体球可等效为位于球心处的电偶极子」</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electromagnetism/2023-fall-midterm-with-answers-fig-08.svg" alt="图 8" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> (1) 导体球在外场中极化，产生的感应电荷相当于下图所示的情况，根据习题 1.12 的结论，可以得出，在下图所示的情况中，空白区域内部电场是匀强电场，电场强度为</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electromagnetism/2023-fall-midterm-with-answers-fig-09.svg" alt="图 9" loading="lazy" /></span></div>
</div>
<p><span class="tex-math tex-display">\mathbf E=-\frac{\rho}{3\epsilon_0}\mathbf d,</span> 这个电场强度与外电场抵消了，因为导体球内部电场强度为 <span class="tex-math">\mathbf 0</span>，所以 <span class="tex-math tex-display">\mathbf E+\mathbf E_0=\mathbf 0,\qquad \mathbf d=\frac{3\epsilon_0}{\rho}\mathbf E_0,</span> 等效的电偶极矩为 <span class="tex-math tex-display">\mathbf p=q\mathbf d=\rho\frac43\pi R^3\mathbf d=4\pi\epsilon_0R^3\mathbf E_0,</span> 因此导体球表面的电荷面密度为 <span class="tex-math tex-display">\rho_S=\epsilon_0\lim_{r\searrow R}\mathbf E\cdot\mathbf n=\epsilon_0\left(E_0\cos\theta+\frac{2p\cos\theta}{4\pi\epsilon_0R^3}\right)=3\epsilon_0E_0\cos\theta.</span> 「9 分。表达式与高斯定理、电荷面密度计算相关至少能得 5 分，如果过程与题目相关性较大至少能得 6 分」</p>
<p>(2) 电势能为 <span class="tex-math tex-display">W=-pE_0=qd=-4\pi\epsilon_0R^3E_0^2.</span> <span class="exam-errata">（勘误：中间等式 <span class="tex-math">=qd</span> 疑有误）</span> 「3 分。情况 I – V 分别得 2, 2, 2, 1, 1 分」</p>
<p>(3) 电场强度为 <span class="tex-math tex-display">\mathbf E=\mathbf E_0+\mathbf E_p=\mathbf E_0+\frac{2\mathbf p}{4\pi\epsilon_0r^3}=\left(1+\frac{2R^3}{r^3}\right)\mathbf E_0.</span> 「3 分。情况 I – V 分别得 2, 2, 2, 1, 1 分」</p>
</div>

## 六、【14 分】

<div class="exam-body" v-pre>
<p>如图，一带电圆盘 <span class="tex-math">A</span> 的半径为 <span class="tex-math">a</span>，一带电球 <span class="tex-math">B</span> 的半径为 <span class="tex-math">b</span>，二者的中心距离为 <span class="tex-math">d</span>，中心连线和圆盘面垂直，圆盘 <span class="tex-math">A</span> 电荷均匀分布，面电荷密度为 <span class="tex-math">\sigma_a</span>，球 <span class="tex-math">B</span> 的电量为 <span class="tex-math">Q_B</span>，其体电荷密度按照 <span class="tex-math">\rho_B=C\mathrm{e}^{r/b}</span> 的形式随半径变化，<span class="tex-math">C</span> 是待定常数。忽略静电感应，求</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>球 <span class="tex-math">B</span> 电荷分布形式中的常数 <span class="tex-math">C</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>圆盘 <span class="tex-math">A</span> 对球 <span class="tex-math">B</span> 的库伦力作用。</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electromagnetism/2023-fall-midterm-with-answers-fig-10.svg" alt="图 10" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> (1) 对于 B 球，在距离球心为 <span class="tex-math">r</span>–<span class="tex-math">r+\,\mathrm{d}r</span> 的区域 <span class="tex-math">B(0,r+\,\mathrm{d}r)\setminus B^0(0,r)</span> 内，电荷量为 <span class="tex-math tex-display">\,\mathrm{d}Q_B=\rho_B4\pi r^2\,\mathrm{d}r=C\mathrm{e}^{r/b}4\pi r^2\,\mathrm{d}r,</span> 因此， <span class="tex-math tex-display">Q_B=\int_0^bC\mathrm{e}^{r/b}4\pi r^2\,\mathrm{d}r=4\pi Cb^3\int_0^1x^2\mathrm{e}^x\,\mathrm{d}x=4\pi(\mathrm{e}-2)Cb^3,</span> 其中 <span class="tex-math">x=r/b</span>，因此， <span class="tex-math tex-display">C=\frac{Q_B}{4\pi(\mathrm{e}-2)b^3}.</span> 「8 分。表达式包含 <span class="tex-math">\int\rho_B\,\mathrm{d}V,\ \int\rho_B4\pi r^2\,\mathrm{d}r</span> 至少能得 7 分，如果不是等价表达式则得 0 分」</p>
<p>(2) 根据高斯定理，B 球在球外产生的电场强度为 <span class="tex-math tex-display">\mathbf E=\frac{Q_B}{4\pi\epsilon_0R^2}\hat{\mathbf R},</span> 投影到 <span class="tex-math">Z</span> 轴的分量为 <span class="tex-math tex-display">E_z=-\frac{Q_B}{4\pi\epsilon_0(r^2+d^2)}\frac{d}{(r^2+d^2)^{1/2}}=-\frac{Q_B}{4\pi\epsilon_0}\frac{d}{(r^2+d^2)^{3/2}},</span> 对于盘 A，在距离圆心为 <span class="tex-math">r</span>–<span class="tex-math">r+\,\mathrm{d}r</span> 的区域 <span class="tex-math">B(0,r+\,\mathrm{d}r)\setminus B^0(0,r)</span> 内，电荷量为 <span class="tex-math tex-display">\,\mathrm{d}Q_A=\sigma_A2\pi r\,\mathrm{d}r,</span> 这个区域受到的电场力为 <span class="tex-math tex-display">\,\mathrm{d}F_{BA}=E_z\,\mathrm{d}Q_A=-\frac{\sigma_AQ_B}{2\epsilon_0}\frac{rd}{(r^2+d^2)^{3/2}}\,\mathrm{d}r,</span> 因此盘 A 受到的总电场力为 <span class="tex-math tex-display">F_{BA}=-\frac{\sigma_AQ_B}{2\epsilon_0}\int_0^a\frac{rd}{(r^2+d^2)^{3/2}}\,\mathrm{d}r=-\frac{\sigma_AQ_B}{2\epsilon_0}\int_0^{a/d}\frac{x}{(1+x^2)^{3/2}}\,\mathrm{d}x=-\frac{\sigma_AQ_B}{2\epsilon_0}\left(1-\frac{1}{\sqrt{1+(a/d)^2}}\right),</span> 盘 A 对球 B 的库仑力作用为 <span class="tex-math tex-display">F_{AB}=-F_{BA}=\frac{\sigma_AQ_B}{2\epsilon_0}\left(1-\frac{1}{\sqrt{1+(a/d)^2}}\right),</span> 方向为 <span class="tex-math">Z</span> 轴正方向。</p>
<p>「6 分。表达式与受力计算或电场强度相关至少能得 5 分，如果只有文字说明，没有表达式则得 0 分」</p>
</div>

## 七、【25 分】

<div class="exam-body" v-pre>
<p>圆柱体导体半径为 <span class="tex-math">a</span>，长度为 <span class="tex-math">l</span>，外面套一个与它共轴且等长的导体圆筒，筒的外半径为 <span class="tex-math">b</span>，两筒之间充满两层厚度相同的均匀导电介质，从内层到外层电导率分别为 <span class="tex-math">\sigma_1,\sigma_2</span>，介电常数分别为 <span class="tex-math">\epsilon_1,\epsilon_2</span>，如图所示，忽略边缘效应。假设从圆柱通向圆筒的恒定电流为 <span class="tex-math">I</span>，求</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>导体圆柱与圆筒之间的电阻。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>导体圆柱与圆筒之间的电容。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>导电介质内电流密度分布，电场强度分布和电势差 <span class="tex-math">V_{AC},V_{CB}</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>各交界面上的自由，极化以及总电荷面密度。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>外筒表面受到的静电压强。</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electromagnetism/2023-fall-midterm-with-answers-fig-11.svg" alt="图 11" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> (1) 电阻为 <span class="tex-math tex-display">R=\frac1{\sigma_1}\int_a^{(a+b)/2}\frac{\,\mathrm{d}r}{2\pi rl}+\frac1{\sigma_2}\int_{(a+b)/2}^b\frac{\,\mathrm{d}r}{2\pi rl}=\frac1{2\pi l}\left(\frac1{\sigma_1}\log\frac{a+b}{2a}+\frac1{\sigma_2}\log\frac{2b}{a+b}\right).</span> 「3 分。情况 I – V 分别得 2, 2, 2, 1, 1 分」</p>
<p>(2) 令内筒与外筒带电量分别为 <span class="tex-math">Q,-Q</span>，根据高斯定理，电场强度为 <span class="tex-math tex-display">E=\begin{cases}
\dfrac{Q}{2\pi\epsilon_1rl}, &amp; a&lt;r&lt;\dfrac{a+b}2,\\[8pt]
\dfrac{Q}{2\pi\epsilon_2rl}, &amp; \dfrac{a+b}2&lt;r&lt;b,
\end{cases}</span> 内筒与外筒的电势差为 <span class="tex-math tex-display">V=\int_a^bE\,\mathrm{d}r=\frac{Q}{2\pi l}\left(\frac1{\epsilon_1}\log\frac{a+b}{2a}+\frac1{\epsilon_2}\log\frac{2b}{a+b}\right),</span> 电容为 <span class="tex-math tex-display">C=\frac QV=\frac{2\pi l}{\frac1{\epsilon_1}\log\frac{a+b}{2a}+\frac1{\epsilon_2}\log\frac{2b}{a+b}}.</span> 「3 分。情况 I – V 分别得 2, 2, 2, 1, 1 分」</p>
<p>(3) 电流密度为 <span class="tex-math tex-display">J=\frac{I}{2\pi rl},\quad a&lt;r&lt;b,</span> 电场强度为 <span class="tex-math tex-display">E=\frac J\sigma=\begin{cases}
\dfrac{I}{2\pi\sigma_1rl}, &amp; a&lt;r&lt;\dfrac{a+b}2,\\[8pt]
\dfrac{I}{2\pi\sigma_2rl}, &amp; \dfrac{a+b}2&lt;r&lt;b,
\end{cases}</span> 电势差为 <span class="tex-math tex-display">V_{AC}=\int_a^{(a+b)/2}E\,\mathrm{d}r=\frac{I}{2\pi\sigma_1l}\log\frac{a+b}{2a},\qquad
V_{CB}=\int_{(a+b)/2}^bE\,\mathrm{d}r=\frac{I}{2\pi\sigma_2l}\log\frac{2b}{a+b}.</span> 「10 分。得分分为两部分：a) 电流密度计算正确得 2 分，电场强度每个区域计算正确得 2 分，电势差每个计算正确得 2 分，这一部分得分记为 <span class="tex-math">A\,(A\le10)</span>；b) 表达式与题目相关得 2 分。最后得分为 <span class="tex-math">\max(A,2)</span>」</p>
<p>(4) 电位移矢量为 <span class="tex-math tex-display">D=\epsilon E=\begin{cases}
\dfrac{I}{2\pi rl}\dfrac{\epsilon_1}{\sigma_1}, &amp; a&lt;r&lt;\dfrac{a+b}2,\\[8pt]
\dfrac{I}{2\pi rl}\dfrac{\epsilon_2}{\sigma_2}, &amp; \dfrac{a+b}2&lt;r&lt;b,
\end{cases}</span> 极化矢量为 <span class="tex-math tex-display">P=D-\epsilon_0E=\begin{cases}
\dfrac{I}{2\pi rl}\dfrac{\epsilon_1-\epsilon_0}{\sigma_1}, &amp; a&lt;r&lt;\dfrac{a+b}2,\\[8pt]
\dfrac{I}{2\pi rl}\dfrac{\epsilon_2-\epsilon_0}{\sigma_2}, &amp; \dfrac{a+b}2&lt;r&lt;b,
\end{cases}</span> 关于界面 A： <span class="tex-math tex-display">\rho_{S,\mathrm{free}}=\lim_{r\searrow a}D=\frac{I}{2\pi al}\frac{\epsilon_1}{\sigma_1},\quad
\rho_{S,\mathrm{ind}}=-\lim_{r\searrow a}P=-\frac{I}{2\pi al}\frac{\epsilon_1-\epsilon_0}{\sigma_1},\quad
\rho_{S,\mathrm{total}}=\epsilon_0\lim_{r\searrow a}E=\frac{I}{2\pi al}\frac{\epsilon_0}{\sigma_1},</span> 关于界面 B： <span class="tex-math tex-display">\rho_{S,\mathrm{free}}=-\lim_{r\nearrow b}D=-\frac{I}{2\pi bl}\frac{\epsilon_2}{\sigma_2},\quad
\rho_{S,\mathrm{ind}}=\lim_{r\nearrow b}P=\frac{I}{2\pi bl}\frac{\epsilon_2-\epsilon_0}{\sigma_2},\quad
\rho_{S,\mathrm{total}}=-\epsilon_0\lim_{r\nearrow b}E=-\frac{I}{2\pi bl}\frac{\epsilon_0}{\sigma_2},</span> 关于界面 C： <span class="tex-math tex-display">\begin{aligned}
\rho_{S,\mathrm{free}}&amp;=\lim_{r\searrow(a+b)/2}D-\lim_{r\nearrow(a+b)/2}D=\frac{I}{\pi(a+b)l}\left(\frac{\epsilon_2}{\sigma_2}-\frac{\epsilon_1}{\sigma_1}\right),\\
\rho_{S,\mathrm{ind}}&amp;=-\left(\lim_{r\searrow(a+b)/2}P-\lim_{r\nearrow(a+b)/2}P\right)=-\frac{I}{\pi(a+b)l}\left(\frac{\epsilon_2-\epsilon_0}{\sigma_2}-\frac{\epsilon_1-\epsilon_0}{\sigma_1}\right),\\
\rho_{S,\mathrm{total}}&amp;=\epsilon_0\left(\lim_{r\searrow(a+b)/2}E-\lim_{r\nearrow(a+b)/2}E\right)=\frac{I}{\pi(a+b)l}\left(\frac{\epsilon_0}{\sigma_2}-\frac{\epsilon_0}{\sigma_1}\right),
\end{aligned}</span> 「6 分。得分分为三部分：a) <span class="tex-math">r=a,b</span> 处每个计算正确得 0.5 分，<span class="tex-math">r=(a+b)/2</span> 处每个计算正确得 1 分，这一部分得分记为 <span class="tex-math">A\,(A\le6)</span>；b) <span class="tex-math">D,P</span> 每个区域计算正确得 0.5 分，这一部分得分记为 <span class="tex-math">B\,(B\le2)</span>；c) 回答 <span class="tex-math">P=D-\epsilon_0E</span> 或等价表达式得 1 分。最后得分为 <span class="tex-math">\max(A,B,1)</span>，并四舍五入」</p>
<p>(5) 假设静电压强是 Pressure，静电力将外筒内表面向外推出体积 <span class="tex-math">\Delta\mathrm{Vol}</span>「非常小」，此时静电力做功为 <span class="tex-math tex-display">\mathrm{Work}=\mathrm{Pressure}\cdot\Delta\mathrm{Vol},</span> 做功转化为电场能量的变化，这个变化为 <span class="tex-math tex-display">\Delta\mathrm{Energy}\approx\left(\frac12\lim_{r\nearrow b}D\lim_{r\nearrow b}E\right)\Delta\mathrm{Vol}=\left(\frac12\frac{I}{2\pi bl}\frac{\epsilon_2}{\sigma_2}\frac{I}{2\pi\sigma_2bl}\right)\Delta\mathrm{Vol}=\left(\frac{I^2\epsilon_2}{8\pi^2b^2l^2\sigma_2^2}\right)\Delta\mathrm{Vol},</span> <span class="tex-math tex-display">\mathrm{Work}=\Delta\mathrm{Energy},</span> 因此， <span class="tex-math tex-display">\mathrm{Pressure}=\frac{I^2\epsilon_2}{8\pi^2b^2l^2\sigma_2^2}.</span> 「3 分。情况 I – V 分别得 2, 2, 2, 1, 1 分」</p>
</div>
