---
title: "2024 年秋季学期微分几何（H）期末试卷（回忆版）及参考解答"
---

# 2024 年秋季学期微分几何（H）期末试卷（回忆版）及参考解答

<div class="exam-links">

阅读：[试题](/math/differential-geometry/2024-fall-final-h) / [答案](/math/differential-geometry/2024-fall-final-h-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/pdf/2024-fall-final-h-with-answers.pdf) · [⬇️ 下载 PDF（117 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/differential-geometry/pdf/2024-fall-final-h-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/latex/2024-fall-final-h/2024-fall-final-h.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/raw/2024-fall-final-h.pdf)

</div>

<div class="exam-body" v-pre>
<p>说明：这个没有原卷拍照，只有回忆版。大部分题目背景是作业题/往年试题，经整理者从答案和记忆中恢复而来，可能有所偏差。由于时间久远，分数分布已经忘却。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>[24分]</strong> 按下列要求作答。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设曲线 <span class="tex-math">\vec{r}(t)</span> 的曲率为 <span class="tex-math">\kappa(t)</span>，挠率为 <span class="tex-math">\tau(t)</span>。问：曲线 <span class="tex-math">\vec{r}(-t)</span> 的曲率和挠率为多少？</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>判断对错。</p>
<dl class="exam-list">
<dt><span>(a).</span></dt>
<dd>
<p>是否存在球 <span class="tex-math">\mathbb{S}^2</span> 与平面的（局部）等距变换？</p>
</dd>
<dt><span>(b).</span></dt>
<dd>
<p><span class="tex-math">\mathbb{S}^2</span> 上一向量沿大圆方向平行移动一周后与原向量重合。</p>
</dd>
<dt><span>(c).</span></dt>
<dd>
<p>（忘记了。）</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>从下面四个定理中选取一个叙述。</p>
<dl class="exam-list">
<dt><span>(a).</span></dt>
<dd>
<p>Liebmann 定理；</p>
</dd>
<dt><span>(b).</span></dt>
<dd>
<p>Hadamard 定理；</p>
</dd>
<dt><span>(c).</span></dt>
<dd>
<p>Cohn-Vossen 定理；</p>
</dd>
<dt><span>(d).</span></dt>
<dd>
<p>Hilbert 定理。</p>
</dd>
</dl>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>曲率 <span class="tex-math">\bar{\kappa}(t) = \kappa(-t)</span>，挠率 <span class="tex-math">\bar{\tau}(t) = \tau(-t)</span>。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<dl class="exam-list">
<dt><span>i.</span></dt>
<dd>
<p>错。若存在，则高斯曲率为 <span class="tex-math">0</span>。而由定义，高斯曲率为 <span class="tex-math">1</span>。</p>
</dd>
<dt><span>ii.</span></dt>
<dd>
<p>对。<span class="tex-math">\mathbb{S}^2</span> 上沿大圆弧的平行移动与沿该大圆弧与球面相切的圆柱面上的平行移动相同。</p>
</dd>
<dt><span>iii.</span></dt>
<dd>
<p>错。若存在，则有整体定义的正交活动标架，由 Gauss-Bonnet 公式， <span class="tex-math tex-display">\int_{\mathbb{S}^2} K \,\mathrm{d}V = \int_{\mathbb{S}^2} K \omega^1 \wedge \omega^2 = -\int_{\mathbb{S}^2} \mathrm{d}\omega_1^2 = 0,</span> 与 <span class="tex-math">K \equiv +1</span> 矛盾。</p>
</dd>
</dl>
</dd>
<dt><span>(c)</span></dt>
<dd>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><strong>Liebmann 定理</strong>：设 <span class="tex-math">M</span> 为 <span class="tex-math">\mathbb{E}^3</span> 中一个紧致、连通、具有常高斯曲率的曲面，则 <span class="tex-math">M</span> 是一个球面。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><strong>Hadamard 定理</strong>：设 <span class="tex-math">M</span> 为 <span class="tex-math">\mathbb{E}^3</span> 中的紧致、连通曲面。若 <span class="tex-math">M</span> 的高斯曲率处处为正，则 <span class="tex-math">M</span> 是凸曲面。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><strong>Cohn-Vossen 定理</strong>：<span class="tex-math">\mathbb{E}^3</span> 中两个等距的卵形面是合同的。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><strong>Hilbert 定理</strong>：<span class="tex-math">\mathbb{E}^3</span> 中不存在常负高斯曲率的完备曲面。</p>
</dd>
</dl>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>[16分]</strong> 设 <span class="tex-math">M</span> 为 <span class="tex-math">\mathbb{E}^3</span> 中正则曲面，<span class="tex-math">\alpha(s) = r(u(s), v(s))</span> 为 <span class="tex-math">M</span> 上一条正则曲线，<span class="tex-math">s</span> 为弧长参数。记 <span class="tex-math">\mathbf{t}(s) = \alpha'(s)</span> 为曲线的切向量，<span class="tex-math">\mathbf{h}(s) \in T_{\alpha(s)}M</span> 为曲面在 <span class="tex-math">\alpha(s)</span> 点处与 <span class="tex-math">\mathbf{t}(s)</span> 正交的单位切向量，且 <span class="tex-math">\{\mathbf{t}(s), \mathbf{h}(s)\}</span> 与曲面的定向相同，即 <span class="tex-math">\mathbf{t}(s) \wedge \mathbf{h}(s) = \mathbf{n}(s)</span>，其中 <span class="tex-math">\mathbf{n}(s)</span> 为曲面 <span class="tex-math">M</span> 在 <span class="tex-math">\alpha(s)</span> 处的单位法向量。定义曲线 <span class="tex-math">\alpha(s) \subset M</span> 在 <span class="tex-math">\alpha(s)</span> 处的测地挠率为 <span class="tex-math tex-display">\tau_g(s) = \left\langle \frac{\mathrm{d}\mathbf{n}}{\mathrm{d}s}, \mathbf{h}(s) \right\rangle.</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>证明：曲线 <span class="tex-math">\alpha(s)</span> 为曲面 <span class="tex-math">M</span> 上的曲率线，当且仅当其测地挠率 <span class="tex-math">\tau_g</span> 恒为零。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>证明：直纹面 <span class="tex-math">\widetilde{r}(s, t) = \alpha(s) + t\vec{n}(s)</span> 可展当且仅当 <span class="tex-math">\alpha(s)</span> 为曲率线。</p>
</dd>
</dl>
<p><strong>注：</strong>本题实为第九次作业题。</p>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>记 <span class="tex-math">W</span> 为 Weingarten 变换，则有 <span class="tex-math tex-display">W(\alpha'(s)) = W(u'(s) r_u + v'(s) r_v) = -u'(s) n_u - v'(s) n_v = -\frac{\mathrm{d}n}{\mathrm{d}s}.</span> 若 <span class="tex-math">\alpha(s)</span> 为曲率线，则 <span class="tex-math">\alpha'(s)</span> 为主方向，即 <span class="tex-math">\exists\,\lambda \in \mathbb{R}</span> 使得 <span class="tex-math">W(\alpha'(s)) = \lambda \alpha'(s)</span>，即 <span class="tex-math">-\frac{\mathrm{d}n}{\mathrm{d}s} = \lambda \alpha'(s)</span>。从而 <span class="tex-math tex-display">\left\langle \frac{\mathrm{d}n}{\mathrm{d}s}, h(s) \right\rangle = \langle -\lambda \alpha'(s), h(s) \rangle = 0.</span> 若 <span class="tex-math">\left\langle \frac{\mathrm{d}n}{\mathrm{d}s}, h(s) \right\rangle = 0</span>，又由 <span class="tex-math">\left\langle \frac{\mathrm{d}n}{\mathrm{d}s}, h(s) \right\rangle = 0</span>（原文如此，应为 <span class="tex-math">n(s)</span>）知 <span class="tex-math">\frac{\mathrm{d}n}{\mathrm{d}s} = \lambda \alpha'(s)</span> 对某个 <span class="tex-math">\lambda</span> 成立。故 <span class="tex-math">\alpha'(s)</span> 为主方向，从而 <span class="tex-math">\alpha(s)</span> 是曲率线。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>回忆 <span class="tex-math">\bar{r}(s, t) = \alpha(s) + t n(s)</span> 的高斯曲率恒为 <span class="tex-math">0</span> 当且仅当 <span class="tex-math tex-display">\begin{equation*}
        (\alpha'(s), n(s), n'(s)) = 0. \tag{$*$}
\end{equation*}</span> 若 <span class="tex-math">\alpha(s)</span> 为曲率线，由 (a)，<span class="tex-math">n'(s) \parallel \alpha'(s)</span>，故 <span class="tex-math">(*)</span> 成立，高斯曲率为 <span class="tex-math">0</span>。</p>
<p>若 <span class="tex-math">(*)</span> 成立，注意到</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\langle n(s), \alpha'(s) \rangle = 0</span>，</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\langle n(s), n'(s) \rangle = 0</span>，</p>
</dd>
</dl>
<p>则有 <span class="tex-math">n(s) \parallel \alpha'(s) \wedge n'(s)</span>。不妨设 <span class="tex-math">\lambda n(s) = \alpha'(s) \wedge n'(s)</span>。故由 <span class="tex-math">(*)</span> 可得 <span class="tex-math tex-display">0 = -(\alpha'(s), n'(s), n(s)) = -\langle \alpha'(s) \wedge n'(s), n(s) \rangle = -\lambda.</span> 故 <span class="tex-math">\lambda = 0</span>，即 <span class="tex-math">\alpha'(s) \wedge n'(s) = 0 \implies \alpha'(s) \parallel n'(s)</span>。由 (a) 知，<span class="tex-math">\alpha(s)</span> 为曲率线。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>[20分]</strong> 设 <span class="tex-math">D \subseteq \mathbb{R}^2</span> 为一欧氏区域，<span class="tex-math">\phi \colon D \to \left(0, \frac{\pi}{2}\right)</span> 为一光滑函数。定义： <span class="tex-math tex-display">\begin{align*}
    I &amp;= \cos^2 \phi \,\mathrm{d}u \otimes \mathrm{d}u + \sin^2 \phi \,\mathrm{d}v \otimes \mathrm{d}v, \\
    II &amp;= \sin \phi \cos \phi (\mathrm{d}u \otimes \mathrm{d}u - \mathrm{d}v \otimes \mathrm{d}v),
\end{align*}</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设存在正则曲面片 <span class="tex-math">r \colon D \to \mathbb{R}^3</span> 以 <span class="tex-math">I, II</span> 为其第一、第二基本形式。求其在正交活动标架 <span class="tex-math tex-display">\vec{e}_1 = \frac{\vec{r}_u}{\cos \phi}, \qquad \vec{e}_2 = \frac{\vec{r}_v}{\sin \phi}</span> 下的五个微分 <span class="tex-math">1</span>-形式： <span class="tex-math tex-display">\omega^1, \omega^2, \omega_1^3, \omega_1^2, \omega_2^3.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>给出存在正则曲面片 <span class="tex-math">r \colon D \to \mathbb{R}^3</span> 以以上 <span class="tex-math">I, II</span> 为其第一、第二基本形式的充要条件。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>若存在这样的曲面片，求其高斯曲率。</p>
</dd>
</dl>
<p><strong>注：</strong>本题实为 23 年期末最后一题。</p>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>计算外微分： <span class="tex-math tex-display">\begin{align*}
        \mathrm{d}\omega^1 &amp;= \mathrm{d}(\cos\phi \,\mathrm{d}u) = -\sin\phi \cdot \phi_v \,\mathrm{d}v \wedge \mathrm{d}u \\
        &amp;= \sin\phi \cdot \phi_v \,\mathrm{d}u \wedge \mathrm{d}v \\
        &amp;= \frac{\sin\phi \cdot \phi_v}{\sin\phi \cos\phi}\,\omega^1 \wedge \omega^2 = \frac{\phi_v}{\cos\phi}\,\omega^1 \wedge \omega^2, \\
        \mathrm{d}\omega^2 &amp;= \mathrm{d}(\sin\phi \,\mathrm{d}v) = \cos\phi \cdot \phi_u \,\mathrm{d}u \wedge \mathrm{d}v \\
        &amp;= \frac{\cos\phi \cdot \phi_u}{\sin\phi \cos\phi}\,\omega^1 \wedge \omega^2 = \frac{\phi_u}{\sin\phi}\,\omega^1 \wedge \omega^2.
\end{align*}</span> 故而 <span class="tex-math tex-display">\omega_1^2 = \frac{\phi_v}{\cos\phi}\,\omega^1 + \frac{\phi_u}{\sin\phi}\,\omega^2 = \phi_v \,\mathrm{d}u + \phi_u \,\mathrm{d}v.</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>为验证存在性，由曲面论基本定理，需验证 Codazzi 方程和 Gauss 方程。 回忆： <span class="tex-math tex-display">\begin{alignat*}
{2}
        \text{Gauss 方程：}\quad &amp;\mathrm{d}\omega_1^2 = \omega_1^3 \wedge \omega_3^2, &amp;&amp;\qquad \cnum{1} \\[4pt]
        \text{Codazzi 方程：}\quad &amp;\begin{cases}
            \mathrm{d}\omega_1^3 = \omega_1^2 \wedge \omega_2^3, \\[2pt]
            \mathrm{d}\omega_2^3 = \omega_2^1 \wedge \omega_1^3.
        \end{cases} &amp;&amp;\qquad
        \begin{matrix} \cnum{2} \\[4pt] \cnum{3} \end{matrix}
\end{alignat*}</span> 对 ，有 <span class="tex-math tex-display">\mathrm{d}\omega_1^3 = \mathrm{d}(\sin\phi \,\mathrm{d}u) = \cos\phi \cdot \phi_v \,\mathrm{d}v \wedge \mathrm{d}u = -\cos\phi \cdot \phi_v \,\mathrm{d}u \wedge \mathrm{d}v,</span> 而 <span class="tex-math tex-display">\omega_1^2 \wedge \omega_2^3 = (\phi_v \,\mathrm{d}u + \phi_u \,\mathrm{d}v) \wedge (-\cos\phi \,\mathrm{d}v) = -\cos\phi \cdot \phi_v \,\mathrm{d}u \wedge \mathrm{d}v,</span> 即 <span class="tex-math">\mathrm{d}\omega_1^3 = \omega_1^2 \wedge \omega_2^3</span>。</p>
<p>同样地，对 有 <span class="tex-math tex-display">\mathrm{d}\omega_2^3 = \mathrm{d}(-\cos\phi \,\mathrm{d}v) = \sin\phi \cdot \phi_u \,\mathrm{d}u \wedge \mathrm{d}v,</span> 而 <span class="tex-math tex-display">\omega_2^1 \wedge \omega_1^3 = (-\phi_v \,\mathrm{d}u - \phi_u \,\mathrm{d}v) \wedge \sin\phi \,\mathrm{d}u = -\sin\phi \cdot \phi_u \,\mathrm{d}v \wedge \mathrm{d}u = \sin\phi \cdot \phi_u \,\mathrm{d}u \wedge \mathrm{d}v,</span> 即 <span class="tex-math">\mathrm{d}\omega_2^3 = \omega_2^1 \wedge \omega_1^3</span>。即 Codazzi 方程总是满足的。</p>
<p>而对 ，有 <span class="tex-math tex-display">\begin{align*}
        \mathrm{d}\omega_1^2 &amp;= \mathrm{d}(\phi_v \,\mathrm{d}u + \phi_u \,\mathrm{d}v) = \phi_{vv} \,\mathrm{d}v \wedge \mathrm{d}u + \phi_{uu} \,\mathrm{d}u \wedge \mathrm{d}v \\
        &amp;= (\phi_{uu} - \phi_{vv}) \,\mathrm{d}u \wedge \mathrm{d}v,
\end{align*}</span> 而 <span class="tex-math tex-display">\omega_1^3 \wedge \omega_3^2 = \sin\phi \,\mathrm{d}u \wedge \cos\phi \,\mathrm{d}v = \sin\phi \cos\phi \,\mathrm{d}u \wedge \mathrm{d}v.</span> 故 Gauss 方程满足当且仅当 <span class="tex-math">\phi_{uu} - \phi_{vv} = \sin\phi \cos\phi</span>。</p>
<p>又注意到 <span class="tex-math">I = \omega^1 \otimes \omega^1 + \omega^2 \otimes \omega^2 = \cos^2\phi \,\mathrm{d}u \otimes \mathrm{d}u + \sin^2\phi \,\mathrm{d}v \otimes \mathrm{d}v</span>，<span class="tex-math">\begin{pmatrix} \cos^2\phi &amp; 0 \\ 0 &amp; \sin^2\phi \end{pmatrix}</span> 处处正定。由曲面论基本定理知，存在性的充要条件是 <span class="tex-math tex-display">\phi_{uu} - \phi_{vv} = \sin\phi \cos\phi.</span></p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>若存在，则 <span class="tex-math">\phi_{uu} - \phi_{vv} = \sin\phi \cos\phi</span> 成立。知 <span class="tex-math tex-display">K = \frac{-\mathrm{d}\omega_1^2}{\omega^1 \wedge \omega^2} = \frac{-(\phi_{uu} - \phi_{vv})\,\mathrm{d}u \wedge \mathrm{d}v}{\sin\phi \cos\phi \,\mathrm{d}u \wedge \mathrm{d}v} = -1.</span></p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>[15分]</strong> 设 <span class="tex-math">r = r(\rho, \theta)</span> 为正则曲面 <span class="tex-math">M</span> 在 <span class="tex-math">p \in M</span> 点附近的测地极坐标系，其中 <span class="tex-math">\rho &lt; \varepsilon_0</span>，<span class="tex-math">\varepsilon_0</span> 充分小。对 <span class="tex-math">t \in (0, \varepsilon_0)</span>，记 <span class="tex-math">S_t(p)</span> 为以 <span class="tex-math">p</span> 点为心、半径为 <span class="tex-math">t</span> 的测地圆；其包围的区域 <span class="tex-math">B_t(p)</span> 称为半径为 <span class="tex-math">t</span> 的测地圆盘。设 <span class="tex-math">A_t</span> 为 <span class="tex-math">B_t(p)</span> 的面积。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>计算 <span class="tex-math">\sqrt{G}</span> 到 <span class="tex-math">o(\rho^3)</span> 的 Taylor 展开。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>证明：当 <span class="tex-math">t</span> 很小时成立 <span class="tex-math tex-display">A_t = \pi t^2 - \frac{\pi}{12} t^4 K(p) + o(t^4).</span></p>
</dd>
</dl>
<p><strong>注：</strong>本题实为第九次作业题。</p>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>由 <span class="tex-math">\sqrt{G}(\rho, \theta)</span> 的泰勒展开式 <span class="tex-math tex-display">\begin{align*}
        \sqrt{G}(\rho, \theta) &amp;= \lim_{\rho \to 0} (\sqrt{G})(\rho, \theta) + \lim_{\rho \to 0} (\sqrt{G})_\rho(\rho, \theta) \cdot \rho \\
        &amp;\quad + \lim_{\rho \to 0} (\sqrt{G})_{\rho\rho}(\rho, \theta) \cdot \frac{\rho^2}{2} + \lim_{\rho \to 0} (\sqrt{G})_{\rho\rho\rho}(\rho, \theta) \cdot \frac{\rho^3}{3!} + o(\rho^4).
\end{align*}</span> 由 <span class="tex-math">\lim_{\rho \to 0} (\sqrt{G})(\rho, \theta) = 0</span>，<span class="tex-math">\lim_{\rho \to 0} (\sqrt{G})_\rho(\rho, \theta) = 1</span>。由于 <span class="tex-math">(\sqrt{G})_{\rho\rho} + K\sqrt{G} = 0</span> 知 <span class="tex-math tex-display">\lim_{\rho \to 0} (\sqrt{G})_{\rho\rho}(\rho, \theta) = -\lim_{\rho \to 0} K(\rho, \theta)\sqrt{G}(\rho, \theta) = 0</span> <span class="tex-math tex-display">\begin{align*}
        \implies \lim_{\rho \to 0} (\sqrt{G})_{\rho\rho\rho}(\rho, \theta) &amp;= \lim_{\rho \to 0} (-K\sqrt{G})_\rho \\
        &amp;= \lim_{\rho \to 0} \bigl(-K_\rho \sqrt{G}(\rho, \theta) - K (\sqrt{G})_\rho(\rho, \theta)\bigr) \\
        &amp;= -K(p).
\end{align*}</span> 从而有 <span class="tex-math tex-display">\sqrt{G}(\rho, \theta) = \rho - \frac{\rho^3}{3!} K(p) + o(\rho^3).</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>计算 <span class="tex-math tex-display">\begin{align*}
        A_t &amp;= \int_0^{2\pi} \int_0^t \sqrt{G}(\rho, \theta) \,\mathrm{d}\rho \,\mathrm{d}\theta \\
        &amp;= \int_0^{2\pi} \int_0^t \left(\rho - \frac{\rho^3}{3!} K(p) + o(\rho^3)\right) \,\mathrm{d}\rho \,\mathrm{d}\theta \\
        &amp;= 2\pi \left(\int_0^t \rho \,\mathrm{d}\rho - \frac{K(p)}{6} \int_0^t \rho^3 \,\mathrm{d}\rho + \int_0^t o(\rho^3) \,\mathrm{d}\rho\right) \\
        &amp;= 2\pi \left(\frac{t^2}{2} - \frac{K(p)}{6} \cdot \frac{t^4}{4} + \int_0^t o(\rho^3) \,\mathrm{d}\rho\right) \\
        &amp;= \pi t^2 - \frac{\pi}{12} K(p) t^4 + \int_0^t o(\rho^3) \,\mathrm{d}\rho.
\end{align*}</span> 由此 <span class="tex-math tex-display">\frac{\pi}{12} K(p) = \frac{\pi t^2 - A_t}{t^4} + \frac{\int_0^t o(\rho^3) \,\mathrm{d}\rho}{t^4} \implies K(p) = \frac{12}{\pi} \lim_{t \to 0} \frac{\pi t^2 - A_t}{t^4}.</span></p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>[25分]</strong> 考虑旋转曲面 <span class="tex-math tex-display">r(u, v) = (f(u)\cos v, f(u)\sin v, u), \quad f &gt; 0, \quad u \in \mathbb{R},\; v \in (0, 2\pi).</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>纬圆 <span class="tex-math">u = u_0</span> 为测地线当且仅当 <span class="tex-math">f'(u_0) = 0</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>考虑悬链线，此时 <span class="tex-math">f(u) = \cosh u</span>。计算主曲率、高斯曲率和渐进方向。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>证明：悬链线上存在唯一闭测地线。</p>
</dd>
</dl>
<p><strong>注：</strong>本题背景类似第九题。</p>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>纬圆 <span class="tex-math">u = u_0</span> 为曲线 <span class="tex-math tex-display">c(v) = (f(u_0)\cos v, f(u_0)\sin v, u_0).</span> 因为 <span class="tex-math">c'(v) = (-f(u_0)\sin v, f(u_0)\cos v, 0)</span>，知 <span class="tex-math">\langle c'(v), c'(v) \rangle = f(u_0)^2 \implies |c'(v)| = f(u_0)</span>。取弧长参数 <span class="tex-math">s = \int_0^v f(u_0) \,\mathrm{d}v = f(u_0) v</span>，可弧长参数化为 <span class="tex-math tex-display">c(s) = \left(f(u_0)\cos\frac{s}{f(u_0)},\; f(u_0)\sin\frac{s}{f(u_0)},\; u_0\right).</span> 其测地曲率为 <span class="tex-math tex-display">k_g(s) = \left\langle \frac{\mathrm{d}^2 c}{\mathrm{d}s^2},\; n(s) \wedge c'(s) \right\rangle,</span> 其中 <span class="tex-math tex-display">\begin{align*}
        \frac{\mathrm{d}c}{\mathrm{d}s} &amp;= \left(-\sin\frac{s}{f(u_0)},\; \cos\frac{s}{f(u_0)},\; 0\right), \\
        \frac{\mathrm{d}^2 c}{\mathrm{d}s^2} &amp;= \left(-\frac{1}{f(u_0)}\cos\frac{s}{f(u_0)},\; -\frac{1}{f(u_0)}\sin\frac{s}{f(u_0)},\; 0\right).
\end{align*}</span> 另一方面， <span class="tex-math tex-display">\begin{align*}
        n(u, v) &amp;= \frac{r_u \wedge r_v}{|r_u \wedge r_v|} = \frac{(f'(u)\cos v, f'(u)\sin v, 1) \wedge (-f\sin v, f\cos v, 0)}{|r_u \wedge r_v|} \\
        &amp;= \frac{(-f\cos v, -f\sin v, f f')}{\sqrt{f^2 + f^2 (f')^2}} = \frac{(-\cos v, -\sin v, f'(u))}{\sqrt{1 + (f')^2}}.
\end{align*}</span> 从而 <span class="tex-math tex-display">n(s) = \frac{\left(-\cos\dfrac{s}{f(u_0)},\; -\sin\dfrac{s}{f(u_0)},\; f'(u_0)\right)}{\sqrt{1 + (f'(u_0))^2}},</span> <span class="tex-math tex-display">\begin{align*}
        n(s) \wedge c'(s) &amp;= \frac{1}{\sqrt{1 + f'(u_0)^2}}
        \begin{vmatrix}
            i &amp; j &amp; k \\
            -\cos\dfrac{s}{f(u_0)} &amp; -\sin\dfrac{s}{f(u_0)} &amp; f'(u_0) \\[8pt]
            -\sin\dfrac{s}{f(u_0)} &amp; \cos\dfrac{s}{f(u_0)} &amp; 0
        \end{vmatrix} \\
        &amp;= \frac{1}{\sqrt{1 + f'(u_0)^2}} \left(-f'(u_0)\cos\frac{s}{f(u_0)},\; -f'(u_0)\sin\frac{s}{f(u_0)},\; -1\right).
\end{align*}</span> 这意味着 <span class="tex-math tex-display">k_g(s) = \frac{1}{\sqrt{1 + f'(u_0)^2}} \cdot \left(\frac{f'(u_0)}{f(u_0)}\right).</span> 故而纬圆 <span class="tex-math">u = u_0</span> 为测地线 <span class="tex-math">\iff k_g(s) = 0 \iff f'(u_0) = 0</span>。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>我们首先计算 <span class="tex-math">E, F, G, L, M, N</span> 如下： <span class="tex-math tex-display">\begin{align*}
        r_u &amp;= (f'(u)\cos v,\; f'(u)\sin v,\; 1), \\
        r_{uu} &amp;= (f''(u)\cos v,\; f''(u)\sin v,\; 0), \\
        r_{uv} &amp;= (-f'(u)\sin v,\; f'(u)\cos v,\; 0), \\
        r_v &amp;= (-f(u)\sin v,\; f(u)\cos v,\; 0), \\
        r_{vv} &amp;= (-f(u)\cos v,\; -f(u)\sin v,\; 0).
\end{align*}</span> 回忆上面 <span class="tex-math">n = \dfrac{1}{\sqrt{1 + f'(u)^2}}(-\cos v, -\sin v, f'(u))</span>。注意 <span class="tex-math">f(u) = \cosh u</span>，<span class="tex-math">f'(u) = \sinh u</span>，<span class="tex-math">1 + f'(u)^2 = \cosh^2(u)</span>。从而 <span class="tex-math tex-display">\begin{align*}
        E &amp;= \langle r_u, r_u \rangle = 1 + f'(u)^2 = \cosh^2 u, \\
        F &amp;= \langle r_u, r_v \rangle = 0, \\
        G &amp;= \langle r_v, r_v \rangle = f(u)^2 = \cosh^2(u), \\
        L &amp;= \langle r_{uu}, n \rangle = \frac{1}{\sqrt{\cosh^2 u}}(-f''(u)) = -1, \\
        M &amp;= \langle r_{uv}, n \rangle = 0, \\
        N &amp;= \langle r_{vv}, n \rangle = \frac{1}{\cosh u}(f(u)) = 1.
\end{align*}</span> Weingarten 变换在 <span class="tex-math">\{r_u, r_v\}</span> 下的矩阵表示为 <span class="tex-math tex-display">\begin{pmatrix} L &amp; M \\ M &amp; N \end{pmatrix}
        \begin{pmatrix} E &amp; F \\ F &amp; G \end{pmatrix}^{-1}
        =
        \begin{pmatrix} -1 &amp; 0 \\ 0 &amp; 1 \end{pmatrix}
        \begin{pmatrix} \dfrac{1}{\cosh^2 u} &amp; 0 \\[8pt] 0 &amp; \dfrac{1}{\cosh^2 u} \end{pmatrix}
        =
        \begin{pmatrix} -\dfrac{1}{\cosh^2 u} &amp; 0 \\[8pt] 0 &amp; \dfrac{1}{\cosh^2 u} \end{pmatrix}.</span> 因此，主曲率为 <span class="tex-math">k_1 = -\dfrac{1}{\cosh^2 u}</span>，<span class="tex-math">k_2 = \dfrac{1}{\cosh^2 u}</span>，高斯曲率 <span class="tex-math">K = k_1 k_2 = -\dfrac{1}{\cosh^4 u}</span>， 渐近方向为 <span class="tex-math">\pm\left(\dfrac{r_u}{|r_u|} \pm \dfrac{r_v}{|r_v|}\right)</span>。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>注意到 <span class="tex-math">f'(u) = \sinh u = 0 \iff u = 0</span>。由 (a) 知纬圆中只有 <span class="tex-math">u = 0</span> 为测地线，这证明了存在性。</p>
<p>下证唯一性。设有另一条闭测地线 <span class="tex-math">\widetilde{c}</span>。</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>若 <span class="tex-math">u = 0</span> 与 <span class="tex-math">\widetilde{c}</span> 不相交，则对 <span class="tex-math">u = 0</span> 和 <span class="tex-math">\widetilde{c}</span> 所围区域应用 Gauss-Bonnet 公式有</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/differential-geometry/2024-fall-final-h-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><span class="tex-math tex-display">\int K \,\mathrm{d}V + \int_\ell k_g \,\mathrm{d}s + \int_{-\ell} k_g \,\mathrm{d}s + 2\pi = 2\pi
            \implies \int K \,\mathrm{d}V = 0,</span> 与 <span class="tex-math">K = -\dfrac{1}{\cosh^4 u} &lt; 0</span> 矛盾。</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>若 <span class="tex-math">u = 0</span> 与 <span class="tex-math">\widetilde{c}</span> 相交，由高斯-博内公式得</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/differential-geometry/2024-fall-final-h-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p><span class="tex-math tex-display">\int K \,\mathrm{d}V + \theta_1 + \theta_2 = 2\pi.</span> 显然 <span class="tex-math">\theta_1 + \theta_2 &lt; 2\pi</span>，知 <span class="tex-math">\int K \,\mathrm{d}V = 2\pi - \theta_1 - \theta_2 &gt; 0</span>，与 <span class="tex-math">K = -\dfrac{1}{\cosh^4 u} &lt; 0</span> 矛盾。</p>
</dd>
</dl>
<p><strong>注：</strong>也有同学用极值原理证出来了。</p>
</dd>
</dl>
</dd>
</dl>
</div>
