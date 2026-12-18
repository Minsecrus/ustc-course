---
title: "2024 年春季学期热力学与统计物理（A）期中试卷及参考解答"
---

# 2024 年春季学期热力学与统计物理（A）期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/physics/thermodynamics-statistical-physics/2024-spring-midterm) / [答案](/physics/thermodynamics-statistical-physics/2024-spring-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/pdf/2024-spring-midterm-with-answers.pdf) · [⬇️ 下载 PDF（120 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermodynamics-statistical-physics/pdf/2024-spring-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/latex/2024-spring-midterm/2024-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2024-spring-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>天然气的运输和存储通常需要降温变为液化天然气以减小体积。用如下简化模型考虑天然气液化过程的能量消耗问题。常压下天然气的沸点 <span class="tex-math">T_l \simeq 110\ \mathrm{K}</span>（约为 <span class="tex-math">-160\,{}^\circ\mathrm{C}</span>），汽化热 <span class="tex-math">L = 8.19 \times 10^3\ \mathrm{J/mol}</span>。一个大气压下天然气的等压比热可近似为 <span class="tex-math tex-display">C_p = 18.13 + 8.34 \times 10^{-2} T\ (\mathrm{J/mol\cdot K})\text{。}</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>理想制冷机的工作过程可以看成是理想热机的逆过程，求一个理想制冷机把热量 <span class="tex-math">Q</span> 从温度为 <span class="tex-math">T_2</span> 的冷源转移到温度为 <span class="tex-math">T_1</span> 的热源需要的作工量 <span class="tex-math">W</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/thermodynamics-statistical-physics/2024-spring-midterm-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
&amp;Q_1 = W_{12} = R T_1 \ln \frac{V_2}{V_1} \\
&amp;Q_2 = W_{34} = R T_2 \ln \frac{V_4}{V_3} \\
&amp;\eta = \frac{W}{Q_1} = \frac{W}{W + Q_2} = 1 - \frac{T_2}{T_1} = \frac{T_1 - T_2}{T_1} \\
&amp;1 + \frac{Q_2}{W} = \frac{T_1}{T_1 - T_2} \\
&amp;\frac{Q_2}{W} = \frac{T_2}{T_1 - T_2} \Rightarrow W = \frac{T_1 - T_2}{T_2} Q_2
\end{align*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>如果液化天然气的制冷过程是单级的，即天然气直接和温度为 <span class="tex-math">T_l</span> 的冷源进行热交换，制冷机把这部分热从冷源转移到温度为 <span class="tex-math">T_o</span> 的环境中去。取 <span class="tex-math">T_o</span> 为室温（<span class="tex-math">300\ \mathrm{K}</span>），求这种情况下，把一摩尔天然气液化需要做功的最小值。</p>
<p><strong>【解答】</strong> 把一摩尔天然气从 <span class="tex-math">T_o</span> 开始到液化需要放出热量为 <span class="tex-math tex-display">\begin{align*}
Q &amp;= \int_{T_l}^{T_o} C_p(\tau)d\tau + L = \int_{T_l}^{T_o} (a + b\tau)d\tau + L \\
  &amp;= a(T_o - T_l) + b(T_o^2 - T_l^2)/2 + L = 6.69 \times 10^3 + 8.19 \times 10^3 \\
  &amp;\simeq 1.49 \times 10^4\ \mathrm{J}
\end{align*}</span> 做功 <span class="tex-math tex-display">W = \frac{T_o - T_l}{T_l} \times Q = \frac{300 - 110}{110} \times Q = 2.57 \times 10^4\ \mathrm{J}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>如果液化天然气的制冷过程是两级的，即有两个制冷机，一个工作于 <span class="tex-math">T_o</span> 和 <span class="tex-math">T_2</span> 之间，另一个工作于 <span class="tex-math">T_2</span> 和 <span class="tex-math">T_l</span> 之间。先把天然气和 <span class="tex-math">T_2</span> 冷源接触，当温度降到 <span class="tex-math">T_2</span> 后，再把天然气和 <span class="tex-math">T_l</span> 的冷源接触。取 <span class="tex-math">T_2</span> 为 <span class="tex-math">240\ \mathrm{K}</span>（丙烷的沸点），求在理想情况下，和单级过程相比，两级制冷过程能够节省多少作工量？</p>
<p><strong>【解答】</strong> 从 <span class="tex-math">T_o</span> 到 <span class="tex-math">T_2</span> 放出热量 <span class="tex-math tex-display">\begin{align*}
Q_1 &amp;= \int_{T_2}^{T_o} (a + b\tau)d\tau = a(T_o - T_2) + b(T_o^2 - T_2^2)/2 \\
W_1 &amp;= \frac{T_o - T_2}{T_2} Q_1
\end{align*}</span> 从 <span class="tex-math">T_2</span> 到液化放出热量 <span class="tex-math tex-display">\begin{align*}
Q_2 &amp;= \int_{T_l}^{T_2} (a + b\tau)d\tau + L = a(T_2 - T_l) + b(T_2^2 - T_l^2)/2 + L \\
    &amp;= Q - Q_1 \\
W_2 &amp;= \frac{T_o - T_l}{T_l} Q_2
\end{align*}</span> 节省的功为 <span class="tex-math tex-display">\begin{align*}
\Delta W &amp;= W - (W_1 + W_2) = \frac{T_o - T_l}{T_l}(Q_1 + Q_2) - \frac{T_o - T_2}{T_2} Q_1 - \frac{T_o - T_l}{T_l} Q_2 \\
         &amp;= \frac{T_o - T_l}{T_l} Q_1 - \frac{T_o - T_2}{T_2} Q_1 = \Bigl(\frac{T_o}{T_l} - \frac{T_o}{T_2}\Bigr) Q_1 \\
         &amp;= \Bigl(\frac{300}{110} - \frac{300}{240}\Bigr)\Bigl[18.13(300 - 240) - 8.34 \times 10^{-2} \times (300^2 - 240^2)/2\Bigr] \\
         &amp;= 3.8 \times 10^3\ J
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>节流过程是一个非常重要的制冷过程。其原理是：一个多孔塞把容器分为左右两个部分。左右两边各有一个活塞，一个推一个拉，使得左、右两边气体温度和压强分别保持在 <span class="tex-math">T_1</span>，<span class="tex-math">p_1</span> 和 <span class="tex-math">T_2</span>，<span class="tex-math">p_2</span>。整个容器对外绝热。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>证明理想的节流过程是等焓过程。</p>
<p><strong>【解答】</strong> 假设一开始气体都在左侧，内能为 <span class="tex-math">U_1</span>，体积为 <span class="tex-math">V_1</span>，完全到右侧后内能为 <span class="tex-math">U_2</span>，体积为 <span class="tex-math">V_2</span>。整个过程对外做功总量为 <span class="tex-math">\Delta W = p_2 V_2 - p_1 V_1</span>，吸热 <span class="tex-math">\Delta Q = 0</span>。由热力学第一定律 <span class="tex-math tex-display">\begin{align*}
U_2 - U_1 &amp;= \Delta Q - \Delta W = p_1 V_1 - p_2 V_2 \\
H_2 = U_2 + p_2 V_2 &amp;= U_1 + p_1 V_1 = H_1
\end{align*}</span> 因此节流过程是等焓过程。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知气体的状态方程 <span class="tex-math">V = V(T, p)</span> 和等压热容 <span class="tex-math">C_p = C_p(T, p)</span>，求该气体的 Joule-Thomson 系数 <span class="tex-math">\mu_{\mathrm{JT}}</span>，即 <span class="tex-math tex-display">\mu_{\mathrm{JT}} = \lim_{p_2 \to p_1} \frac{T_2 - T_1}{p_2 - p_1}</span></p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\mu_{\mathrm{JT}} &amp;= \Bigl(\frac{\partial T}{\partial p}\Bigr)_H = \frac{\partial(T, H)}{\partial(p, H)} = \frac{\partial(T, H)}{\partial(T, p)}\frac{\partial(T, p)}{\partial(p, H)} \\
                  &amp;= -\Bigl(\frac{\partial H}{\partial p}\Bigr)_T \Big/ \Bigl(\frac{\partial H}{\partial T}\Bigr)_p \\
dG &amp;= -SdT + Vdp \qquad H = G + TS \\
\Bigl(\frac{\partial H}{\partial p}\Bigr)_T &amp;= \Bigl(\frac{\partial G}{\partial p}\Bigr)_T + T\Bigl(\frac{\partial S}{\partial p}\Bigr)_T = V - T\Bigl(\frac{\partial V}{\partial T}\Bigr)_p \\
\Bigl(\frac{\partial H}{\partial T}\Bigr)_p &amp;= C_p \\
\mu_{\mathrm{JT}} &amp;= \frac{1}{C_p}\Bigl[T\Bigl(\frac{\partial V}{\partial T}\Bigr)_p - V\Bigr]
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求理想气体的 Joule-Thomson 系数。</p>
<p><strong>【解答】</strong> 理想气体 <span class="tex-math">V = RT/p</span>， <span class="tex-math tex-display">\begin{align*}
T\Bigl(\frac{\partial V}{\partial T}\Bigr)_p - V &amp;= 0 \\
\mu_{\mathrm{JT}} &amp;= 0
\end{align*}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>如果实际气体的状态方程可以用如下方程近似， <span class="tex-math tex-display">p = \frac{RT}{V} + \frac{c(T - T_b)}{V^2}</span> 其中 <span class="tex-math">c</span> 和 <span class="tex-math">T_b</span> 为大于零的常数。求该气体的 Joule-Thomson 系数。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\Bigl(\frac{\partial V}{\partial T}\Bigr)_p &amp;= \frac{\partial(V, p)}{\partial(T, p)} = \frac{\partial(V, p)}{\partial(V, T)}\frac{\partial(V, T)}{\partial(T, p)} \\
  &amp;= -\Bigl(\frac{\partial p}{\partial T}\Bigr)_V \Big/ \Bigl(\frac{\partial p}{\partial V}\Bigr)_T = -\Bigl[\frac{R}{V} + \frac{c}{V^2}\Bigr] \Big/ \Bigl[-\frac{RT}{V^2} - 2\frac{c(T - T_B)}{V^3}\Bigr] \\
T\Bigl(\frac{\partial V}{\partial T}\Bigr)_p - V &amp;= \frac{\frac{RT}{V} + \frac{cT}{V^2}}{\frac{RT}{V^2} + \frac{2c(T - T_B)}{V^3}} - V = \frac{c(2T_B - T)}{RT + 2c(T - T_B)/V} \\
\mu_{\mathrm{JT}} &amp;= \frac{1}{C_p}\frac{c(2T_B - T)}{RT + 2c(T - T_B)/V}
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>高温下的固体表面能对固体生长具有重要影响。用如下简化模型讨论高温下固体表面能的测量。假设在高温下，固体可以改变形状，但是体积保持不变。【提示：外力 <span class="tex-math">\mathcal{F}</span> 和表面张力对外做元功表达式：<span class="tex-math">\text{đ}W = -\mathcal{F}dL - \sigma dA</span>】</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>单位表面能只和温度有关，和总表面积 <span class="tex-math">A</span> 无关。已知表面张力系数 <span class="tex-math">\sigma(T)</span>，求单位表面的内能 <span class="tex-math">u(T)</span>、自由能 <span class="tex-math">f(T)</span> 和熵 <span class="tex-math">s(T)</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
dF &amp;= -SdT + \sigma dA \\
\Bigl(\frac{\partial S}{\partial A}\Bigr)_T &amp;= -\Bigl(\frac{\partial \sigma}{\partial T}\Bigr)_A = -\sigma' \\
S(T, A) &amp;= S(T, 0) - \sigma' A
\end{align*}</span> 当表面积为零时，表面熵为零，因此 <span class="tex-math tex-display">S(T, A) = -\sigma' A \qquad\qquad s(T) = \frac{S}{A} = -\sigma'</span> <span class="tex-math tex-display">\begin{align*}
U(T, A) &amp;= u(T)A = F + TS \\
u &amp;= \frac{U}{A} = \Bigl(\frac{\partial U}{\partial A}\Bigr)_T = \Bigl(\frac{\partial F}{\partial A}\Bigr)_T + T\Bigl(\frac{\partial S}{\partial A}\Bigr)_T = \sigma - T\sigma' \\
f &amp;= u - Ts = \sigma
\end{align*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>在不施加外力的情况下，达到平衡时固体的形状是什么？</p>
<p><strong>【解答】</strong> 在保持温度和体积不变，达到平衡后体系自由能极小，因此表面积应该极小。形状应该是球面。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>施加一个外力后固体被拉成一个圆柱体，其底面垂直于外力。当外力为 <span class="tex-math">\mathcal{F}</span> 时，达到平衡后圆柱体的底面半径为 <span class="tex-math">R</span>，高度为 <span class="tex-math">L</span>。请计算表面张力系数 <span class="tex-math">\sigma</span>。</p>
<p><strong>【解答】</strong> 变为底面半径为 <span class="tex-math">r</span> 长度为 <span class="tex-math">l</span> 的圆柱体后，表面积 <span class="tex-math">A = 2\pi r^2 + 2\pi r l</span>。总体积 <span class="tex-math">V = \pi r^2 l</span> 保持不变，因此 <span class="tex-math">l = V/(\pi r^2)</span>，<span class="tex-math">A = 2\pi r^2 + 2V/r</span>， <span class="tex-math tex-display">\begin{align*}
dF &amp;= -SdT + \mathcal{F}dl + \sigma dA = -SdT - \frac{2V\mathcal{F}}{\pi r^3}dr + \sigma(4\pi r - 2V/r^2)dr \\
   &amp;= -SdT + [\sigma(4\pi r - 2V/r^2) - 2V\mathcal{F}/(\pi r^3)]dr
\end{align*}</span> 达到平衡后，自由能极小，有 <span class="tex-math tex-display">\begin{align*}
&amp;\sigma(4\pi r - 2V/r^2) - 2V\mathcal{F}/(\pi r^3) = 0 \\
&amp;\sigma = \frac{2V\mathcal{F}}{\pi r^3}\frac{1}{4\pi r - 2V/r^2} = \frac{2\pi r^2 l \mathcal{F}}{\pi r^3}\frac{1}{4\pi r - 2\pi r^2 l/r^2} \\
&amp;\phantom{\sigma} = \frac{\mathcal{F}l}{\pi r(2r - l)}
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>用两流体模型讨论超流 <span class="tex-math">{}^4\mathrm{He}</span> 的热力效应（也称为喷泉效应）。在两流体模型中，<span class="tex-math">\lambda</span> 相变后液氦可以看成是超流液氦和正常液氦共存的系统。这是一种特殊的两相共存系统，二者共存于同一容器中并且达到相平衡。其中超流液氦可以看成是宏观量子系统，其熵和占据体积可以视为零。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/thermodynamics-statistical-physics/2024-spring-midterm-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>如图，用一个细管把两个液氦连接起来。管子很细，只有超流液氦可以通过，正常液氦无法通过。如果两边温度相同，两边的液面高度保持相同。请解释这个现象，即为何两边的正常液氦没有直接接触但液面仍然等高。</p>
<p><strong>【解答】</strong> 由于超流液氦可以通过细管，因此两边的超流液氦必须保持化学势相同。同时正常液体和超流液体也达到平衡，因此两边的正常流体化学势也相同。而化学势是温度 <span class="tex-math">T</span> 和压强 <span class="tex-math">p</span> 的函数，因此两边温度相同时，压强也相同。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>如果把右边液氦加热，温度提高 <span class="tex-math">\Delta T</span>，两边液面的高度会发生什么变化（不考虑液氦的蒸发）？假设液氦的摩尔体积随温度变化很小，重力加速度为 <span class="tex-math">g \simeq 10\,\mathrm{m/^2}</span>（原文如此），那么达到新的平衡后，两边液面高度相差多少？</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">d\mu = -sdT + vdp</span> 超流液氦的 <span class="tex-math">s</span> 和 <span class="tex-math">v</span> 均可以当成零，因此平衡时超流液氦的化学势是常数。由此正常液氦的化学势也是常数， <span class="tex-math tex-display">\begin{align*}
0 &amp;= -sdT + vdp \qquad\qquad \Rightarrow \qquad \frac{dp}{dT} = \frac{s}{v} \\
\Delta p &amp;= \rho g \Delta h = \int_T^{T+\Delta T} \frac{s}{v}dT \\
\Delta h &amp;= \int_T^{T+\Delta T} \frac{s}{v\rho g}dT = \int_T^{T+\Delta T} \frac{s}{mg}dT
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>低温常压下，液氦的等压比热 <span class="tex-math">c_p \simeq C T^{6.2}</span>，其中 <span class="tex-math">C = 2\ \mathrm{J/(mol\cdot K)}</span>，质量密度 <span class="tex-math">\rho \simeq 125\ \mathrm{kg/m^3}</span>，摩尔质量为 <span class="tex-math">4\ \mathrm{g}</span>。利用这些数据估计左右两个容器的温度分别是 <span class="tex-math">1\ \mathrm{K}</span> 和 <span class="tex-math">1.5\ \mathrm{K}</span> 时两边液面的高度差。</p>
<p><strong>【解答】</strong> 熵 <span class="tex-math tex-display">\begin{align*}
C_p(T) &amp;= C T^a \qquad a = 6.2 \\
S(T) &amp;= S(0) + \int_0^T \frac{C_p(\tau)}{\tau}d\tau = \int_0^T C\tau^{a-1}d\tau \\
     &amp;= \frac{C}{a} T^a \\
\Delta h &amp;= \int_1^{1.5} \frac{\frac{C}{a} T^a}{mg}dT \\
         &amp;= \frac{C}{a(a+1)mg}\bigl[T_2^{a+1} - T_1^{a+1}\bigr] \\
         &amp;\simeq 0.02\ \mathrm{m}
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>为了更好地描述实际气体，有人提出把 van der Waals 方程推广为更一般的两参数状态方程 <span class="tex-math tex-display">p(T, V) = \frac{RT}{V - b} - \frac{a(T)}{(V - b)^2}</span> 其中 <span class="tex-math">b</span> 为常数，反映气体分子之间的排斥作用；<span class="tex-math">a(T)</span> 是温度的函数，反映分子间的吸引作用。由于物理上的考虑，<span class="tex-math">b</span> 和 <span class="tex-math">a(T)</span> 需要满足一些条件。例如在相同条件下，排斥作用应该使得压强变大，因此 <span class="tex-math">b &gt; 0</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>在相同条件下，吸引作用应该使得压强减小。请问这一要求对 <span class="tex-math">a(T)</span> 或者其一阶导数 <span class="tex-math">a'(T)</span>、二阶导数 <span class="tex-math">a''(T)</span> 的符号有何约束？</p>
<p><strong>【解答】</strong> 考虑吸引作用后，<span class="tex-math">p</span> 减小，从 <span class="tex-math">p</span> 的表达式可以得到 <span class="tex-math">a(T) &gt; 0</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>计算实际气体和理想气体的熵的差别 <span class="tex-math">\Delta S(T, V)</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
dF &amp;= -SdT - pdV \\
C_V &amp;= T\Bigl(\frac{\partial S}{\partial T}\Bigr)_V \\
\Bigl(\frac{\partial C_V}{\partial V}\Bigr)_T &amp;= T\frac{\partial^2 S}{\partial V \partial T} = T\Bigl(\frac{\partial}{\partial T}\Bigl(\frac{\partial S}{\partial V}\Bigr)_T\Bigr)_V \\
  &amp;= T\Bigl(\frac{\partial^2 p}{\partial T^2}\Bigr)_V = -\frac{T a''}{V^2} \\
C_V(T, V) &amp;= C_V(T, \infty) + \int_\infty^V \Bigl(\frac{\partial C_V(T, v)}{\partial v}\Bigr)_T dv = C_V(T, \infty) - \int_\infty^V \frac{T a''}{v^2}dv \\
  &amp;= C_V^0(T) + \frac{T a''}{V} \\
dS &amp;= \Bigl(\frac{\partial S}{\partial T}\Bigr)_V dT + \Bigl(\frac{\partial S}{\partial V}\Bigr)_T dV = \frac{C_V}{T}dT + \Bigl(\frac{\partial p}{\partial T}\Bigr)_V dV \\
  &amp;= \Bigl[\frac{C_v^0(T)}{T} + \frac{a''}{V}\Bigr]dT + \Bigl[\frac{R}{V - b} - \frac{a'}{V^2}\Bigr]dV \\
S(T, V) &amp;= S_0(T_0, V_0) + R\ln\frac{V - b}{V_0 - b} + a'(T_0)\Bigl[\frac{1}{V} - \frac{1}{V_0}\Bigr] \\
  &amp;\quad + \int_{T_0}^T \frac{C_V^0(\tau)}{\tau}d\tau + \frac{a'(T) - a'(T_0)}{V} \\
  &amp;= S_0(T_0, V_0) + R\ln\frac{V - b}{V_0 - b} - \frac{a'(T_0)}{V_0} + \int_{T_0}^T \frac{C_V^0(\tau)}{\tau}d\tau + \frac{a'(T)}{V} \\
  &amp;= S_0(T_0, V_0) + R\ln\frac{V}{V - V_0} - \frac{a'(T_0)}{V_0} + \int_{T_0}^T \frac{C_V^0(\tau)}{\tau}d\tau + R\ln\frac{V - b}{V} + \frac{a'(T)}{V} \\
  &amp;= S_0(T, V) + R\ln\frac{V - b}{V} + \frac{a'(T)}{V} \\
\Delta S &amp;= R\ln\frac{V - b}{V} + \frac{a'(T)}{V}
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>考虑吸引相互作用后，系统更加微观有序，因此相同温度和体积时，吸引作用导致实际气体的熵低于理想气体的熵。利用这个条件判断 <span class="tex-math">a</span>、<span class="tex-math">a'(T)</span> 或者 <span class="tex-math">a''(T)</span> 的正负号。</p>
<p><strong>【解答】</strong> 相互作用导致熵减小，因此 <span class="tex-math">a'(T) &lt; 0</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>实验发现在相同温度下，实际气体的等容热容随压强增加变大。利用这个条件判断 <span class="tex-math">a</span>、<span class="tex-math">a'(T)</span> 或者 <span class="tex-math">a''(T)</span> 的正负号。</p>
<p><strong>【解答】</strong> 压强增大 <span class="tex-math">\Rightarrow</span> 体积减小，因此压强增大热容变大意味着体积减小时热容变大，因此 <span class="tex-math">a'' &gt; 0</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>
