---
title: "热学期中试卷（物理系第一套）及参考解答"
---

# 热学期中试卷（物理系第一套）及参考解答

<div class="exam-links">

[试题](/physics/thermal-physics/undated-midterm-set1) / [答案](/physics/thermal-physics/undated-midterm-set1-answers) / **试题+答案** · [下载 PDF（107 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermal-physics/pdf/undated-midterm-set1-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermal-physics/latex/undated-midterm-set1/undated-midterm-set1.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>（一）</span></dt>
<dd>
<p>某种刚性单原子分子的摩尔质量为 <span class="tex-math">M_m</span>，它处于液态时的密度为 <span class="tex-math">\rho</span>，现在由这种分子组成的气体，其温度为 <span class="tex-math">T</span>，压强为 <span class="tex-math">p</span>，试求下列物理量的表达式：(1) 分子直径 <span class="tex-math">d</span>；(2) 平均自由程 <span class="tex-math">\bar{\lambda}</span>；(3) 黏性系数 <span class="tex-math">\eta</span>。</p>
<p><strong>【解答】</strong> (1) <span class="tex-math">\rho = nm = n\dfrac{M_m}{N_A}</span>，其中 <span class="tex-math">n</span> 为气体分子数密度，显然 <span class="tex-math">\dfrac{1}{n}</span> 是一个分子所分摊到的体积。设它等于分子直径的 3 次方，即 <span class="tex-math tex-display">d = \left[\frac{M_m}{\rho N_A}\right]^{1/3}</span> （若设 <span class="tex-math">\dfrac{1}{n} = \dfrac{4}{3}\pi\left(\dfrac{d}{2}\right)^3</span> 也可以）。</p>
<p>(2) <span class="tex-math tex-display">\bar{\lambda} = \frac{1}{\sqrt{2}\pi d^2 n} = \frac{kT}{\sqrt{2}\pi d^2 p} = \frac{kT}{\sqrt{2}\pi p}\times\left[\frac{\rho N_A}{M_m}\right]^{2/3}</span></p>
<p>(3) <span class="tex-math tex-display">\eta = \frac{1}{3}\rho\bar{v}\cdot\bar{\lambda} = \frac{1}{3}\rho\sqrt{\frac{8RT}{\pi M_m}}\cdot\frac{kT}{\sqrt{2}\pi p}\times\left[\frac{\rho N_A}{M_m}\right]^{2/3}</span></p>
</dd>
<dt><span>（二）</span></dt>
<dd>
<p>有一容器与恒温热源相接触，容器内装有压强为 <span class="tex-math">P_0</span> 的低压理想气体，容器壁有一很小的小孔与容器外真空空间相连接，因而有气体从小孔逸出到真空空间中，由于小孔很小，故气体逸出非常缓慢，试问这时容器内的气体是否处于平衡态？为什么？若容器内气体分子速率分布为 <span class="tex-math">f(v)\,\mathrm{d}v</span>，则逸出小孔气体分子的速率分布是怎样的？</p>
<p><strong>【解答】</strong> 有气体逸出说明有粒子流，所以系统处于非平衡态。但是气体逸出非常缓慢，可以近似认为处于平衡态。</p>
<p>单位时间内从单位面积小孔逸出的气体分子数为 <span class="tex-math tex-display">\frac{1}{4}n\bar{v} = \frac{1}{4}n\int_0^{\infty} v f(v)\,\mathrm{d}v .</span> 单位时间内从单位面积小孔逸出的速率从 <span class="tex-math">v\sim v+\mathrm{d}v</span><span class="exam-illegible">[原卷字迹不清]</span>气体分子数为 <span class="tex-math tex-display">\frac{1}{4}n v f(v)\,\mathrm{d}v .</span> 逸出小孔气体分子的速率分布是 <span class="tex-math tex-display">F(v)\,\mathrm{d}v = \frac{\dfrac{1}{4}n v f(v)\,\mathrm{d}v}{\dfrac{1}{4}n\bar{v}} = \frac{v f(v)\,\mathrm{d}v}{\bar{v}}</span></p>
</dd>
<dt><span>（三）</span></dt>
<dd>
<p>设某种气体分子的速率分布的表达式为 <span class="tex-math">f(v)\,\mathrm{d}v</span>，其最概然速率为 <span class="tex-math">v_p</span>。(1) 试分别写出<span style="color: red">[据上下文补]</span>所有小于 <span class="tex-math">v_p</span> 的分子的速率之和及平均速率的表达式；(2) 试以分子相对于 <span class="tex-math">v_p</span> 的大小 <span class="tex-math">u</span> <span class="tex-math">\left(u = \dfrac{v}{v_p}\right)</span> 来表示麦克斯韦速率分布；(3) 试求出在 <span class="tex-math">(1-0.01)\,v_p</span> 到 <span class="tex-math">(1+0.01)\,v_p</span> 的速率范围内的分子数，设气体总分子数为 <span class="tex-math">N</span>。</p>
<p><strong>【解答】</strong> (1) 所有小于 <span class="tex-math">v_p</span> 的分子的速率之和 <span class="tex-math">=\displaystyle\int_0^{v_p} v f(v)\,\mathrm{d}v</span>；</p>
<p>所有小于 <span class="tex-math">v_p</span> 的分子的平均速率为 <span class="tex-math tex-display">\frac{\displaystyle\int_0^{v_p} v f(v)\,\mathrm{d}v}{\displaystyle\int_0^{v_p} f(v)\,\mathrm{d}v} .</span></p>
<p>(2) <span class="tex-math tex-display">g(u)\,\mathrm{d}u = \frac{4}{\sqrt{\pi}}\exp(u^2)\cdot u^2\,\mathrm{d}u</span> <span class="exam-errata">（勘误：指数中漏写负号，应为 <span class="tex-math">\exp(-u^2)</span>）</span></p>
<p>(3) <span class="tex-math tex-display">N\int_{1-0.01}^{1+0.01} g(u)\,\mathrm{d}u \approx N g(1)\times 0.02 = \frac{2}{25\mathrm{e}\sqrt{\pi}}</span> <span class="exam-errata">（勘误：右端漏写因子 <span class="tex-math">N</span>）</span></p>
</dd>
<dt><span>（四）</span></dt>
<dd>
<p>某种单原子理想气体按照能量的概率分布可表示为： <span class="tex-math tex-display">F(\varepsilon)\,\mathrm{d}\varepsilon = A\exp\{-\varepsilon/kT\}\,\mathrm{d}\varepsilon</span> 其中 <span class="tex-math">A</span> 为归一化因子。试计算：(1) <span class="tex-math">A=?</span>；(2) 能量 <span class="tex-math">\varepsilon</span> 高于 <span class="tex-math">kT</span> 的分子百分数；(3) 气体分子的平均能量；(4) 这种气体分子有些什么自由度，并举出可适用于这种气体模型的一个实例；(5) 这种气体分子的速率分布表达式及速度分布表达式。</p>
<p><strong>【解答】</strong> (1) <span class="tex-math tex-display">\int_0^{\infty} A\exp(-\varepsilon/kT)\,\mathrm{d}\varepsilon = AkT = 1 ,</span> 所以 <span class="tex-math">A = 1/kT</span>。</p>
<p>(2) <span class="tex-math tex-display">\int_{kT}^{\infty}\frac{1}{kT}\exp\left(-\frac{\varepsilon}{kT}\right)\mathrm{d}\varepsilon = \frac{1}{\mathrm{e}}</span></p>
<p>(3) <span class="tex-math tex-display">\bar{\varepsilon} = \int_0^{\infty}\varepsilon\cdot\frac{1}{kT}\exp\left(-\frac{\varepsilon}{kT}\right)\mathrm{d}\varepsilon = kT</span></p>
<p>(4) 有 2 个自由度。因为是气体，所以是 2 个平动自由度。例如在低温下固体表面吸附的单分子层，假如能够忽略衬底分子与被吸附分子间相互作用，则单分子层可近似认为是 2 维理想气体。</p>
<p>(5) 这是 2 维理想气体的麦克斯韦速度分布，所以速度分布表达式为 <span class="tex-math tex-display">f(v_x)\,\mathrm{d}v_x\,f(v_y)\,\mathrm{d}v_y = \left[\frac{m}{2\pi kT}\right]\exp\left[-\frac{m(v_x^2+v_y^2)}{2kT}\right]\mathrm{d}v_x\,\mathrm{d}v_y</span> 速率分布表达式为 <span class="tex-math tex-display">f(v)\,\mathrm{d}v = 2\pi v\,\mathrm{d}v\cdot\left[\frac{m}{2\pi kT}\right]\exp\left[-\frac{mv^2}{2kT}\right] = \left[\frac{m}{kT}\right]\exp\left[\frac{mv^2}{2kT}\right]v\,\mathrm{d}v</span> <span class="exam-errata">（勘误：末项指数中漏写负号，应为 <span class="tex-math">\exp\left[-\frac{mv^2}{2kT}\right]</span>）</span></p>
</dd>
<dt><span>（五）</span></dt>
<dd>
<p>(1) 麦克斯韦速度分布与速率分布分别表示在速度空间中怎样一个空间范围内的概率？(2) 试举出气体分子与器壁作非弹性碰撞的一个例子。</p>
<p><strong>【解答】</strong> (1) 表示在速度空间中一个气体分子的代表点在 <span class="tex-math">v_x\sim v_x+\mathrm{d}v_x,\ v_y\sim v_y+\mathrm{d}v_y,\ v_z\sim v_z+\mathrm{d}v_z</span> 空间范围内的概率。</p>
<p>(2) 气体分子与器壁作非弹性碰撞的例子如：</p>
<p>1. 例如若室内温度与室外温度不同时，热量从室内传递到室外是先通过室内气体分子与器壁作非弹性碰撞，把能量从室内传递给器壁，然后室外气体分子与器壁又发生非弹性碰撞，器壁又把能量传递给室外气体。</p>
<p>2. 又如真空喷镀，在玻璃上喷镀上一薄层金属，它是通过从真空加热炉的金属中蒸发出来的气体分子，去碰撞其温度远低于气体的玻璃，这时金属原子被粘附在玻璃表面上。显然金属原子与玻璃器壁之间的碰撞是完全非弹性碰撞，气体分子与器壁作非弹性碰撞的一个例子。</p>
</dd>
<dt><span>（六）</span></dt>
<dd>
<p>如图所示，一个体积为 <span class="tex-math">V</span> 的玻璃球内装有初始压强为 <span class="tex-math">p_0</span> 的水蒸汽。球内温度保持为 <span class="tex-math">T</span>，现将细管（其横截面为单位面积）的下端插入液氮中，假定进入细管内的分子都凝聚在管底，求玻璃球内水蒸汽（视为理想气体）的压强变为 <span class="tex-math">p</span> 时所需的时间。</p>
<p>（原卷此处未附图。）</p>
<p><strong>【解答】</strong> 由于进入细管的水蒸汽都凝结在细管底，于是细管仍然可以被认为是真空。在 <span class="tex-math">\mathrm{d}t</span> 从玻璃球进入细管的分子数为 <span class="tex-math">\dfrac{1}{4}n\bar{v}a\,\mathrm{d}t</span>，于是有 <span class="tex-math tex-display">\begin{align}
V\frac{\mathrm{d}n}{\mathrm{d}t} &amp;= -(1/4)\,n\bar{v}A \tag{1}
\end{align}</span> 又 <span class="tex-math tex-display">\begin{align}
p &amp;= nkT \tag{2}
\end{align}</span> 因为是不变的<span class="exam-errata">（勘误：漏写符号 <span class="tex-math">T</span>，应为“因为 <span class="tex-math">T</span> 是不变的”）</span>，由 (1)、(2) 式可以得到 <span class="tex-math tex-display">\begin{align}
p &amp;= p_0\exp[-(1/4)(A\bar{v}/V)t] \qquad\text{(3)}\\
t &amp;= \frac{4V}{A\bar{v}}\ln\frac{p}{p_0} - \frac{4V}{A}\sqrt{\frac{\pi m}{8kT}}\ln\frac{p}{p_0} \qquad\text{(4)}
\end{align}</span> <span class="exam-errata">（勘误：式 (4) 中两项之间应为等号，且 <span class="tex-math">\ln\frac{p}{p_0}</span> 应为 <span class="tex-math">\ln\frac{p_0}{p}</span>）</span></p>
</dd>
<dt><span>（七）</span></dt>
<dd>
<p>一束狭窄的分子射线束射入盛有气体的容器中，气体压强充分低，试问：(1) 射线束分子行进 <span class="tex-math">x</span> 距离尚未被碰撞的概率 <span class="tex-math">P(x\to\infty)</span> 是多少？（可直接写出公式）设气体分子平均自由程 <span class="tex-math">\bar{\lambda}</span> 已知。(2) 若射线中分子流量在沿射线方向 <span class="tex-math">L</span> 距离上降到原来的 <span class="tex-math">1/n</span> 倍，试问这时射线束分子的平均自由程 <span class="tex-math">\bar{\lambda}_1=?</span>。</p>
<p><strong>【解答】</strong> (1) <span class="tex-math tex-display">P(x\to\infty) = \int_x^{\infty}\frac{1}{\bar{\lambda}}\exp\left(-\frac{x}{\bar{\lambda}}\right)\mathrm{d}x = \exp\left(-\frac{x}{\bar{\lambda}}\right)</span></p>
<p>(2) 设分子射线束开始时的分子数为 <span class="tex-math">N_0</span>，行进 <span class="tex-math">L</span> 距离后的分子数为 <span class="tex-math tex-display">N_0\exp\left(-\frac{L}{\bar{\lambda}}\right) = N_0\cdot\frac{1}{n}</span> 所以 <span class="tex-math tex-display">\bar{\lambda} = \frac{L}{\ln n}</span></p>
</dd>
<dt><span>（八）</span></dt>
<dd>
<p>已知某气体的热导率正比于 <span class="tex-math">\sqrt{T}</span>，两个装有这种气体的容器分别保持温度 <span class="tex-math">T_1</span> 和 <span class="tex-math">T_2</span> 不变，两容器间用一根严密包裹着的玻璃管相连，设气体对流效应和玻璃管的热传导可忽略。试求传热达稳态时管子中点的温度。</p>
<p><strong>【解答】</strong> 设玻璃管长度为 <span class="tex-math">L</span>，建立坐标系，玻璃管两端的坐标分别为 <span class="tex-math">0</span>，<span class="tex-math">x</span><span class="exam-errata">（勘误：应为 <span class="tex-math">0</span>，<span class="tex-math">L</span>）</span>。问题是要求出温度沿 <span class="tex-math">x</span> 的分布。由于已经达到稳态，则各点的热流相等，所以 <span class="tex-math tex-display">\frac{\mathrm{d}q}{\mathrm{d}t} = k\sqrt{T}\,\frac{\mathrm{d}T}{\mathrm{d}x}A</span> 其中 <span class="tex-math">k</span> 为一个比例系数。也就是说 <span class="tex-math tex-display">\frac{\mathrm{d}T}{\mathrm{d}x}\sqrt{T} = C = \mathrm{const}</span> 对上式分离变量积分可以得到 <span class="tex-math tex-display">T = \left(\frac{3}{2}Cx + B\right)^{2/3}</span> 将边界条件 <span class="tex-math">T(0)=T_1</span>，<span class="tex-math">T(L)=T_2</span> 分别代入上式，得到 <span class="tex-math tex-display">T(x) = \left(\frac{T_2^{3/2}-T_1^{3/2}}{L}x + T_1^{3/2}\right)^{2/3}</span> 将 <span class="tex-math">x = L/2</span> 代入，得到 <span class="tex-math tex-display">T(L/2) = \left(\frac{1}{2}T_1^{3/2} + \frac{1}{2}T_2^{3/2}\right)^{2/3}</span></p>
</dd>
</dl>
</div>
