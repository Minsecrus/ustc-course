---
title: "2016 年春季学期原子物理学（A）期末试卷及参考解答"
---

# 2016 年春季学期原子物理学（A）期末试卷及参考解答

<div class="exam-links">

[试题](/physics/atomic-physics/2016-spring-final) / [答案](/physics/atomic-physics/2016-spring-final-answers) / **试题+答案** · [下载 PDF（133 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/atomic-physics/pdf/2016-spring-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/atomic-physics/latex/2016-spring-final/2016-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>物理学常数：</strong></p>
<table>
<tbody>
<tr>
<td style="text-align: left;">电子电荷 <span class="tex-math">e = 1.60 \times 10^{-19}\,\mathrm{C}</span>，</td>
<td style="text-align: left;">电子质量 <span class="tex-math">m_{\mathrm{e}} = 9.11 \times 10^{-31}\,\mathrm{kg} = 0.511\,\mathrm{MeV}/c^2</span></td>
</tr>
<tr>
<td style="text-align: left;">Planck 常数 <span class="tex-math">h = 6.63 \times 10^{-34}\,\mathrm{J\cdot s}</span>，</td>
<td style="text-align: left;">真空光速 <span class="tex-math">c = 3.00 \times 10^8\,\mathrm{m\cdot s^{-1}}</span></td>
</tr>
<tr>
<td style="text-align: left;">真空磁导率 <span class="tex-math">\mu_0 = 4\pi \times 10^{-7}\,\mathrm{N\cdot A^{-2}}</span>，</td>
<td style="text-align: left;">真空介电常数 <span class="tex-math">\varepsilon_0 = 8.85 \times 10^{-12}\,\mathrm{C^2\cdot J^{-1}\cdot m^{-1}}</span></td>
</tr>
<tr>
<td style="text-align: left;">Rydberg 常数 <span class="tex-math">R_\infty = 10973731\,\mathrm{m^{-1}}</span>，</td>
<td style="text-align: left;">原子质量单位 <span class="tex-math">\mathrm{u} = 1.66 \times 10^{-27}\,\mathrm{kg} = 931\,\mathrm{MeV}/c^2</span></td>
</tr>
<tr>
<td style="text-align: left;">玻尔半径 <span class="tex-math">a_1 = 0.529 \times 10^{-10}\,\mathrm{m}</span>，</td>
<td style="text-align: left;">阿伏伽德罗常数 <span class="tex-math">N_{\mathrm{A}} = 6.022 \times 10^{23}\,\mathrm{mol^{-1}}</span></td>
</tr>
<tr>
<td style="text-align: left;">玻尔兹曼常数 <span class="tex-math">k = 8.62 \times 10^{-5}\,\mathrm{eV\cdot K^{-1}}</span></td>
<td style="text-align: left;"></td>
</tr>
</tbody>
</table>
<p>精细结构常数 <span class="tex-math">\alpha = \dfrac{e^2}{4\pi\varepsilon_0}\dfrac{1}{\hbar c} = \dfrac{1}{137.036}</span>，Bohr 磁子 <span class="tex-math">\mu_B = \dfrac{e\hbar}{2m_{\mathrm{e}}} = 0.927 \times 10^{-23}\,\mathrm{J\cdot T^{-1}}</span></p>
<p><strong>组合常数：</strong> <span class="tex-math tex-display">\frac{e^2}{4\pi\varepsilon_0} = 1.44\,\mathrm{fm\cdot MeV}, \qquad m_{\mathrm{e}}c^2 = 0.511\,\mathrm{MeV}, \qquad hc = 1.240\,\mathrm{nm\cdot keV}</span></p>
</div>

## 一、选择题（每题 3 分，共 30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>在一次使用金箔做 <span class="tex-math">\alpha</span> 粒子散射实验的过程中，探测器分别在散射角 <span class="tex-math">120^\circ</span> 和 <span class="tex-math">90^\circ</span> 处，相同时间内测量到的粒子数之比为（）</p>
<p>A. <span class="tex-math">2:3</span> B. <span class="tex-math">4:9</span> C. <span class="tex-math">9:16</span> D. <span class="tex-math">16:9</span></p>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>导致碱金属原子能级精细结构劈裂的原因是（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A. 原子实的极化和轨道贯穿</td>
<td style="text-align: left;">B. 运动的相对论效应</td>
</tr>
<tr>
<td style="text-align: left;">C. 自旋-轨道相互作用</td>
<td style="text-align: left;">D. 以上三者都是</td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>在弗兰克-赫兹实验中，观测到 <span class="tex-math">\mathrm{Hg}</span> 原子发出的波长为 <span class="tex-math">184.9\,\mathrm{nm}</span> 的光谱线，若不考虑反冲，使 <span class="tex-math">\mathrm{Hg}</span> 原子发出该谱线的电子的动能应当为（）</p>
<p>A. <span class="tex-math">4.68\,\mathrm{eV}</span> B. <span class="tex-math">4.9\,\mathrm{eV}</span> C. <span class="tex-math">5.78\,\mathrm{eV}</span> D. <span class="tex-math">6.73\,\mathrm{eV}</span></p>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>在戴维逊-革末实验中，通过测量被 <span class="tex-math">\mathrm{Ni}</span> 晶体散射的电子束在空间的分布特征，（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A. 确定了 <span class="tex-math">e/m</span> 的值</td>
<td style="text-align: left;">B. 证实了电子的波动性</td>
</tr>
<tr>
<td style="text-align: left;">C. 认定了光电效应的确实性</td>
<td style="text-align: left;">D. 测量了 <span class="tex-math">\mathrm{Ni}</span> 原子的大小</td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>基态氧原子核外电子的排布为 <span class="tex-math">1\mathrm{s}^2 2\mathrm{s}^2 2\mathrm{p}^4</span>，依据泡利原理和洪德定则，其能量最低的原子态为（）</p>
<p>A. <span class="tex-math">2{}^1\mathrm{S}_0</span> B. <span class="tex-math">2{}^3\mathrm{P}_0</span> C. <span class="tex-math">2{}^3\mathrm{P}_2</span> D. <span class="tex-math">2{}^3\mathrm{S}_1</span></p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><span class="tex-math">\mathrm{Be}</span> 为周期表中第 <span class="tex-math">4</span> 号元素，在基态和激发态，其价电子按 <span class="tex-math">LS</span> 耦合的方式形成原子态。若将 <span class="tex-math">\mathrm{Be}</span> 原子激发为 <span class="tex-math">2\mathrm{s}3\mathrm{p}</span> 的电子组态，通过电偶极跃迁能够发出的光谱线的数目为（）</p>
<p>A. <span class="tex-math">4</span> B. <span class="tex-math">9</span> C. <span class="tex-math">10</span> D. <span class="tex-math">6</span></p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>基态 <span class="tex-math">\mathrm{Sc}</span> 原子（原子序数为 <span class="tex-math">21</span>）核外电子排布为 <span class="tex-math">[\mathrm{Ar}]3\mathrm{d}4\mathrm{s}^2</span>，一束基态的 <span class="tex-math">\mathrm{Sc}</span> 原子通过斯特恩-格拉赫磁场后将成为（）</p>
<p>A. <span class="tex-math">2</span> 束 B. <span class="tex-math">3</span> 束 C. <span class="tex-math">4</span> 束 D. <span class="tex-math">6</span> 束</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>根据能级多重性的交替规律，周期表中第二主族的锶原子（<span class="tex-math">Z=38</span>）能级多重结构是（）</p>
<p>A. 双重 B. 一、三重 C. 单重 D. 二、四重</p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>基态氢原子在波导腔中，当微波发生器频率调到 <span class="tex-math">1.40 \times 10^{10}\,\mathrm{Hz}</span> 时，发生了顺磁共振。此时恒定磁场的 <span class="tex-math">B</span> 值应为（）</p>
<p>A. <span class="tex-math">0.02\,\mathrm{T}</span> B. <span class="tex-math">0.500\,\mathrm{T}</span> C. <span class="tex-math">5.00\,\mathrm{T}</span> D. <span class="tex-math">1.40\,\mathrm{T}</span></p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>电子组态 <span class="tex-math">2\mathrm{p}3\mathrm{d}</span> 可形成 <span class="tex-math">{}^3\mathrm{D}_{3,2,1}</span>，<span class="tex-math">2\mathrm{s}2\mathrm{p}</span> 可形成 <span class="tex-math">{}^3\mathrm{P}_{2,1,0}</span>，<span class="tex-math">{}^3\mathrm{D}_{3,2,1} \to {}^3\mathrm{P}_{2,1,0}</span> 电偶极辐射跃迁所产生的光谱线的数为（）</p>
<p>A. <span class="tex-math">9</span> B. <span class="tex-math">7</span> C. <span class="tex-math">6</span> D. <span class="tex-math">0</span></p>
<p><strong>【解答】</strong> D</p>
</dd>
</dl>
</div>

## 二、填空题（每空 2 分，共 30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>按照玻尔的氢原子模型，电子从 <span class="tex-math">n=5</span> 的轨道向 <span class="tex-math">n=2</span> 的轨道跃迁，发出的光谱线的波长为 <span class="blank"></span><span class="tex-math">\,\mathrm{nm}</span>，跃迁后原子的角动量为 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">434.1</span>（<span class="tex-math">\mathrm{nm}</span>）；<span class="tex-math">2\hbar</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>氢原子亚稳态 <span class="tex-math">2{}^2\mathrm{S}_{1/2}</span> 的寿命为 <span class="tex-math">10^{-1}\,\mathrm{s}</span>，激发态 <span class="tex-math">2{}^2\mathrm{P}_{1/2}</span> 的寿命为 <span class="tex-math">10^{-9}\,\mathrm{s}</span>，这两个能级的自然宽度相差 <span class="blank"></span> 倍。</p>
<p><strong>【解答】</strong> <span class="tex-math">10^8</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>处于 <span class="tex-math">{}^3\mathrm{P}_0</span> 态的镁原子，在弱磁场中将分裂为 <span class="blank"></span> 个能级。而处于 <span class="tex-math">{}^3\mathrm{P}_2</span> 态的镁原子，在弱磁场中将分裂为 <span class="blank"></span> 个能级。</p>
<p><strong>【解答】</strong> <span class="tex-math">1</span>；<span class="tex-math">5</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">\mathrm{Ti}</span> 原子 <span class="tex-math">3\mathrm{d}^3 4\mathrm{s}</span> 组态形成的 <span class="tex-math">5</span> 重态能级相对于基态分别高出 <span class="tex-math">6556.833\,\mathrm{cm}^{-1}</span>、<span class="tex-math">6598.764\,\mathrm{cm}^{-1}</span>、<span class="tex-math">6661.004\,\mathrm{cm}^{-1}</span>、<span class="tex-math">6742.755\,\mathrm{cm}^{-1}</span>、<span class="tex-math">6842.965.0\,\mathrm{cm}^{-1}</span><span class="exam-errata">（勘误：多出小数部分 .0，应为 <span class="tex-math">6842.965\,\mathrm{cm}^{-1}</span>）</span>，该 <span class="tex-math">5</span> 重态为 <span class="blank"></span>，其中能量最低能级的总角动量量子数 <span class="tex-math">J =</span> <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">{}^5\mathrm{F}_{12345}</span>；<span class="tex-math">1</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>钕原子的电子组态为 <span class="tex-math">[\mathrm{Xe}]4\mathrm{f}^4 6\mathrm{s}^2</span>，基态能级为 <span class="blank"></span>，铒原子的电子组态为 <span class="tex-math">[\mathrm{Xe}]4\mathrm{f}^{12} 6\mathrm{s}^2</span>，基态能级为 <span class="blank"></span>。已知上述两原子中的电子均以 <span class="tex-math">LS</span> 方式耦合。</p>
<p><strong>【解答】</strong> <span class="tex-math">{}^5\mathrm{I}_4</span>；<span class="tex-math">{}^3\mathrm{H}_6</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><span class="tex-math">\mathrm{Hg}</span> 原子的电子组态为 <span class="tex-math">6\mathrm{s}6\mathrm{d}</span>，按 <span class="tex-math">jj</span> 耦合方式，形成的能级数为 <span class="blank"></span>，<br />
耦合结果表示为 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">4</span>；<span class="tex-math">\left(\dfrac{1}{2},\dfrac{3}{2}\right)_{1,2},\ \left(\dfrac{1}{2},\dfrac{5}{2}\right)_{2,3}</span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>从 <span class="tex-math">\mathrm{X}</span> 射线管发出的 <span class="tex-math">\mathrm{K}\alpha</span> 线的波长为 <span class="tex-math">0.071\,\mathrm{nm}</span>，该射线管阳极靶材料的原子序数为 <span class="blank"></span>。<span class="tex-math">\mathrm{K}\alpha</span> <span class="tex-math">\mathrm{X}</span> 射线是由 <span class="blank"></span> 跃迁产生的，实际上包含 <span class="blank"></span> 条波长很接近的谱线。</p>
<p><strong>【解答】</strong> <span class="tex-math">42</span>；<span class="tex-math">2\mathrm{p}\to 1\mathrm{s}</span> 或 <span class="tex-math">{}^2\mathrm{S}_{1/2}\to {}^2\mathrm{P}_{1/2}</span>；<span class="tex-math">2</span>。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>由实验测得 <span class="tex-math">{}^1\mathrm{H}{}^{35}\mathrm{Cl}</span> 分子的转动常数 <span class="tex-math">B = 10.397\,\mathrm{cm}^{-1}</span>，该分子的约化质量为 <span class="tex-math">1.63 \times 10^{-27}\,\mathrm{kg}</span>，则 <span class="tex-math">\mathrm{HCl}</span> 分子中两原子的平衡距离为 <span class="blank"></span><span class="tex-math">\,\mathrm{nm}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">0.129</span>（<span class="tex-math">\mathrm{nm}</span>）。</p>
</dd>
</dl>
</div>

## 三、计算题（共 40 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>（10 分）</strong> 氢原子中电子的波函数为 <span class="tex-math">\psi_{211} = \dfrac{1}{8\sqrt{\pi}} \left(\dfrac{1}{a_1}\right)^{\frac{3}{2}} \left(\dfrac{r}{a_1}\right) \mathrm{e}^{-\frac{r}{2a_1}} \sin\theta\,\mathrm{e}^{\mathrm{i}\varphi}</span>，其中 <span class="tex-math">a_1</span> 为第一玻尔半径。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>计算电子沿径向分布的几率密度；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求出电子沿径向出现几率极大的壳层的半径；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>这一状态的电子，轨道角动量是多少？该角动量在 <span class="tex-math">z</span> 方向的分量是多少？</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 沿径向分布的几率密度为 <span class="tex-math tex-display">\begin{align*}
  R_{21}^2 r^2
  &amp;= r^2 \iint |\psi_{211}|^2 \sin\theta \,\mathrm{d}\theta \,\mathrm{d}\varphi
   = \frac{1}{64\pi} \left(\frac{1}{a_1}\right)^3 \left(\frac{r}{a_1}\right)^2 \mathrm{e}^{-\frac{r}{a_1}} r^2 \int_0^\pi \sin^2\theta \,\mathrm{d}\theta \int_0^{2\pi} \,\mathrm{d}\varphi \\
  &amp;= \frac{2\pi}{64\pi} \left(\frac{1}{a_1}\right)^3 \left(\frac{r}{a_1}\right)^2 \mathrm{e}^{-\frac{r}{a_1}} r^2 \int_0^\pi \frac{1-\cos 2\theta}{2} \,\mathrm{d}\theta
   = \frac{\pi}{64} \left(\frac{1}{a_1}\right)^3 \left(\frac{r}{a_1}\right)^2 r^2 \mathrm{e}^{-\frac{r}{a_1}} \\
  &amp;= \frac{\pi}{64} \left(\frac{1}{a_1}\right)^5 r^4 \mathrm{e}^{-\frac{r}{a_1}}
\end{align*}</span></p>
<p>(2) <span class="tex-math tex-display">\begin{align*}
  \frac{\,\mathrm{d}(R_{21}^2 r^2)}{\,\mathrm{d}r}
  &amp;= \frac{\pi}{64}\left(\frac{1}{a_1}\right)^5 \frac{\,\mathrm{d}\bigl(r^4 \mathrm{e}^{-\frac{r}{a_1}}\bigr)}{\,\mathrm{d}r}
   = \frac{\pi}{64}\left(\frac{1}{a_1}\right)^5 \left(4r^3 \mathrm{e}^{-\frac{r}{a_1}} - \frac{1}{a_1} r^4 \mathrm{e}^{-\frac{r}{a_1}}\right) \\
  &amp;= \frac{\pi}{64}\left(\frac{1}{a_1}\right)^5 \left(\frac{4}{r} - \frac{1}{a_1}\right) r^4 \mathrm{e}^{-\frac{r}{a_1}}
\end{align*}</span> <span class="tex-math">r = 0</span>，<span class="tex-math">r = 4a_1</span> 导数为零，取极大值的条件为 <span class="tex-math">r = 4a_1</span>。</p>
<p>(3) 轨道角动量 <span class="tex-math">p_l = \sqrt{1(1+1)}\hbar = \sqrt{2}\hbar</span></p>
<p>轨道角动量在 <span class="tex-math">z</span> 方向的分量 <span class="tex-math">p_{lz} = +1\hbar</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>（8 分）</strong> 右表为 <span class="tex-math">\mathrm{Na}</span> 原子的几个能量较低的能级与基态能级的差值。</p>
<div class="minipage">
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\mathrm{Na}</span> 原子是单个价电子的原子；原子态为双重态，但某些双重态只有单一能级，为什么？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>将表中的电子组态（只需要写出价电子态即可）和原子态填写完整；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>若原子被激发到 <span class="tex-math">29172.889\,\mathrm{cm}^{-1}</span> 的能级，向低能级跃迁能够产生哪些电偶极辐射？</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>若原子被激发到 <span class="tex-math">30272.58\,\mathrm{cm}^{-1}</span> 的能级，向低能级跃迁能够产生哪些电偶极辐射？</p>
</dd>
</dl>
</div>
<div class="minipage">
<table>
<thead>
<tr>
<th style="text-align: center;">电子组态</th>
<th style="text-align: center;">原子态</th>
<th style="text-align: center;">能级(<span class="tex-math">\mathrm{cm}^{-1}</span>)</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"><span class="tex-math">0.000</span></td>
</tr>
<tr>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"><span class="tex-math">16956.172</span></td>
</tr>
<tr>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"><span class="tex-math">16973.368</span></td>
</tr>
<tr>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"><span class="tex-math">25739.991</span></td>
</tr>
<tr>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"><span class="tex-math">29172.839</span></td>
</tr>
<tr>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"><span class="tex-math">29172.889</span></td>
</tr>
<tr>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"><span class="tex-math">30266.99</span></td>
</tr>
<tr>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"><span class="tex-math">30272.58</span></td>
</tr>
</tbody>
</table>
</div>
<p><strong>【解答】</strong> (1) <span class="tex-math">\mathrm{S}</span> 能级是单层的，因为轨道角动量为 <span class="tex-math">0</span>，没有自旋-轨道相互作用，因而不会导致能级分裂。或者，总角动量量子数只能取单一的 <span class="tex-math">1/2</span>，因而能级是单层的。</p>
<p>(2) 见下表：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">电子组态</th>
<th style="text-align: center;">原子态</th>
<th style="text-align: center;">能级(<span class="tex-math">\mathrm{cm}^{-1}</span>)</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">3\mathrm{s}</span></td>
<td style="text-align: center;"><span class="tex-math">3{}^2\mathrm{S}_{1/2}</span></td>
<td style="text-align: center;"><span class="tex-math">0.000</span></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">3\mathrm{p}</span></td>
<td style="text-align: center;"><span class="tex-math">3{}^2\mathrm{P}_{1/2}</span></td>
<td style="text-align: center;"><span class="tex-math">16956.172</span></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">3\mathrm{p}</span></td>
<td style="text-align: center;"><span class="tex-math">3{}^2\mathrm{P}_{3/2}</span></td>
<td style="text-align: center;"><span class="tex-math">16973.368</span></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">4\mathrm{s}</span></td>
<td style="text-align: center;"><span class="tex-math">4{}^2\mathrm{S}_{1/2}</span></td>
<td style="text-align: center;"><span class="tex-math">25739.991</span></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">3\mathrm{d}</span></td>
<td style="text-align: center;"><span class="tex-math">3{}^2\mathrm{D}_{3/2}</span></td>
<td style="text-align: center;"><span class="tex-math">29172.839</span></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">3\mathrm{d}</span></td>
<td style="text-align: center;"><span class="tex-math">3{}^2\mathrm{D}_{5/2}</span></td>
<td style="text-align: center;"><span class="tex-math">\mathbf{29172.889}</span></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">4\mathrm{p}</span></td>
<td style="text-align: center;"><span class="tex-math">4{}^2\mathrm{P}_{1/2}</span></td>
<td style="text-align: center;"><span class="tex-math">30266.99</span></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">4\mathrm{p}</span></td>
<td style="text-align: center;"><span class="tex-math">4{}^2\mathrm{P}_{3/2}</span></td>
<td style="text-align: center;"><span class="tex-math">30272.58</span></td>
</tr>
</tbody>
</table>
</div>
<p>(3) 这一能级的原子态为 <span class="tex-math">3{}^2\mathrm{D}_{5/2}</span>，可能的电偶极跃迁为 <span class="tex-math">3{}^2\mathrm{D}_{5/2} \to 3{}^2\mathrm{P}_{3/2}</span>，以及 <span class="tex-math">3{}^2\mathrm{P}_{3/2} \to 3{}^2\mathrm{S}_{1/2}</span></p>
<p>(4) （原卷未附解答）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>（8 分）</strong> <span class="tex-math">\mathrm{Ge}</span> 原子基态的电子组态为 <span class="tex-math">4\mathrm{s}^2 4\mathrm{p}^2</span>，某一激发态的电子组态为 <span class="tex-math">4\mathrm{s}^2 4\mathrm{p}5\mathrm{s}</span>，电子按 <span class="tex-math">LS</span> 方式耦合成原子态。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">4\mathrm{s}^2 4\mathrm{p}^2</span> 能形成哪些能级，基态能级是什么？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">4\mathrm{s}^2 4\mathrm{p}5\mathrm{s}</span> 能形成哪些能级？</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>从组态 <span class="tex-math">4\mathrm{s}^2 4\mathrm{p}5\mathrm{s}</span> 向组态 <span class="tex-math">4\mathrm{s}^2 4\mathrm{p}^2</span> 的电偶极辐射跃迁有哪些？能够发出多少条光谱线？</p>
</dd>
</dl>
<p><strong>【解答】</strong> （原卷未附解答）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>（8 分）</strong> 钇原子（<span class="tex-math">\mathrm{Y}</span>）的波长为 <span class="tex-math">407.7359\,\mathrm{nm}</span> 的谱线是 <span class="tex-math">{}^2\mathrm{F}_{5/2} \to {}^2\mathrm{D}_{3/2}</span> 跃迁发出的，在 <span class="tex-math">1\,\mathrm{T}</span> 的弱外磁场中，该谱线将产生塞曼分裂。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>分别计算上述相关能级的朗德因子；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>画图表示相关能级在外磁场中的分裂情况；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>上述光谱线分裂为几条谱线？计算分裂后的谱线相对于原谱线移动的波数；</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>在垂直于磁场方向能观察到几条谱线？在平行于磁场方向能观察到几条谱线？</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) <span class="tex-math tex-display">g_{LS} = 1 + \frac{J^{*2} - L^{*2} + S^{*2}}{2J^{*2}} = 1 + \frac{J(J+1) - L(L+1) + S(S+1)}{2J \times (J+1)}</span> <span class="tex-math">{}^2\mathrm{F}_{5/2}</span> 能级 <span class="tex-math tex-display">g_2 = 1 + \frac{5/2 \times (5/2+1) - 3 \times 4 + 1/2 \times (1/2+1)}{2 \times 5/2 \times (5/2+1)^2} = \frac{6}{7}</span> <span class="tex-math">{}^2\mathrm{D}_{3/2}</span> 能级（原件两处分母 <span class="tex-math">(J+1)</span> 均多印平方） <span class="tex-math tex-display">g_1 = 1 + \frac{3/2 \times (3/2+1) - 2 \times 3 + 1/2 \times (1/2+1)}{2 \times 3/2 \times (3/2+1)^2} = \frac{4}{5}</span></p>
<p>(2) <span class="tex-math">{}^2\mathrm{F}_{5/2}</span> 能级分裂为 <span class="tex-math">6</span> 个能级，<span class="tex-math">{}^2\mathrm{D}_{3/2}</span> 能级分裂为 <span class="tex-math">4</span> 个能级。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/atomic-physics/2016-spring-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>(3) <span class="tex-math">\Delta \tilde{\nu}' = (M_2 g_2 - M_1 g_1)\dfrac{\mu_B B}{hc} = (M_2 g_2 - M_1 g_1) L</span></p>
<p><span class="tex-math">L = \dfrac{\mu_B B}{hc} = 0.467\,\mathrm{cm}^{-1}</span></p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/atomic-physics/2016-spring-final-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p><span class="exam-errata">（勘误：图中左下 <span class="tex-math">g_2 = 4/5</span> 为原件所印，意为 <span class="tex-math">g_1 = 4/5</span>）</span></p>
<p>共分裂为 <span class="tex-math">12</span> 条，移动的波数分别为 <span class="tex-math tex-display">\begin{align*}
  &amp;\frac{33}{35}L,\ \frac{31}{35}L,\ \frac{29}{35}L,\ \frac{27}{35}L,\ \frac{3}{35}L,\ \frac{1}{35}L, \\
  &amp;{-\frac{1}{35}}L,\ -\frac{3}{35}L,\ -\frac{27}{35}L,\ -\frac{29}{35}L,\ -\frac{31}{35}L,\ -\frac{33}{35}L \\
  ={}&amp; 0.440\,\mathrm{cm}^{-1},\ 0.414\,\mathrm{cm}^{-1},\ 0.387\,\mathrm{cm}^{-1},\ 0.360\,\mathrm{cm}^{-1},\ 0.040\,\mathrm{cm}^{-1},\ 0.013\,\mathrm{cm}^{-1}, \\
  &amp;{-0.013}\,\mathrm{cm}^{-1},\ -0.040\,\mathrm{cm}^{-1},\ -0.360\,\mathrm{cm}^{-1},\ -0.387\,\mathrm{cm}^{-1},\ -0.414\,\mathrm{cm}^{-1},\ -0.440\,\mathrm{cm}^{-1}
\end{align*}</span></p>
<p>(4) 在垂直于磁场方向上观察到 <span class="tex-math">12</span> 条，平行于磁场方向上观察到 <span class="tex-math">8</span> 条。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>（6 分）</strong> <span class="tex-math">{}^{12}\mathrm{C}{}^{18}\mathrm{O}</span> 分子的键长 <span class="tex-math">R_0 = 0.1128\,\mathrm{nm}</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>该分子纯转动谱线的间隔是多少？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若测量该分子的拉曼散射，计算小拉曼位移光谱线的间隔以及第一条反斯托克斯线与第一条斯托克斯线之间的波数差。</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 跃迁的选择定则为 <span class="tex-math">\Delta J = \pm 1</span>，纯转动谱线波数 <span class="tex-math">\tilde{\nu}_r = \dfrac{h}{8\pi^2 I c} 2J_2 = 2BJ_2</span>，</p>
<p>相邻谱线间隔 <span class="tex-math">\Delta\tilde{\nu}_r = \dfrac{h}{8\pi^2 I c}\bigl[2J_2 - 2(J_2 - 1)\bigr] = \dfrac{2h}{8\pi^2 I c} = 2B</span>，其中 <span class="tex-math">B = \dfrac{h}{8\pi^2 I c}</span></p>
<p>转动惯量 <span class="tex-math tex-display">\begin{align*}
  I = \mu R_0^2 &amp;= \frac{m_1 m_2}{m_1 + m_2} R_0^2 = \frac{12 \times 18}{12 + 18} \times 1.66 \times 10^{-27} \times (0.1128 \times 10^{-9})^2\,\mathrm{kg\cdot m^2} \\
  &amp;= 1.521 \times 10^{-46}\,\mathrm{kg\cdot m^2}
\end{align*}</span></p>
<p>转动常数 <span class="tex-math">B = \dfrac{h}{8\pi^2 I c} = 184.0\,\mathrm{m}^{-1} = 1.840\,\mathrm{cm}^{-1}</span></p>
<p>或 <span class="tex-math">I = \mu R_0^2 = \dfrac{m_1 m_2}{m_1 + m_2} R_0^2 = \dfrac{12 \times 18}{12 + 18}\,\mathrm{u} \times (0.1128\,\mathrm{nm})^2 = 0.09161\,\mathrm{u\cdot nm^2}</span></p>
<p><span class="tex-math tex-display">B = \frac{hc}{8\pi^2 I c^2} = \frac{1.24\,\mathrm{nm\cdot keV}}{8\pi^2 \times 0.0916 \times 931 \times 10^3\,\mathrm{keV\cdot nm^2}} = 1.842 \times 10^{-7}\,\mathrm{nm}^{-1} = 1.842\,\mathrm{cm}^{-1}</span></p>
<p>于是 <span class="tex-math">\Delta\tilde{\nu}_r = 2B = 3.680\,\mathrm{cm}^{-1}</span> 或 <span class="tex-math">\Delta\tilde{\nu}_r = 2B = 3.683\,\mathrm{cm}^{-1}</span></p>
<p>(2) 小拉曼散射位移是在转动能级上产生的，选择定则为 <span class="tex-math">\Delta J_R = 0, \pm 2</span>。</p>
<p>于是小拉曼位移光谱线的间隔为 <span class="tex-math tex-display">\tilde{\nu}_{J+1} - \tilde{\nu}_J = 4B = 7.360\,\mathrm{cm}^{-1} \quad\text{或}\quad \tilde{\nu}_{J+1} - \tilde{\nu}_J = 4B = 7.365\,\mathrm{cm}^{-1}</span></p>
<p>第 <span class="tex-math">1</span> 条斯托克斯线和第 <span class="tex-math">1</span> 条反斯托克斯线之间 <span class="tex-math tex-display">\tilde{\nu}_{J=0} - \tilde{\nu}_{J'=0} = 12B = 22.08\,\mathrm{cm}^{-1} \quad\text{或}\quad \tilde{\nu}_{J=0} - \tilde{\nu}_{J'=0} = 12B = 22.10\,\mathrm{cm}^{-1}</span></p>
</dd>
</dl>
</div>
