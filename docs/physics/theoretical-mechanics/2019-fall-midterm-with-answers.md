---
title: "2019 年秋季学期理论力学期中试卷及参考解答"
---

# 2019 年秋季学期理论力学期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/physics/theoretical-mechanics/2019-fall-midterm) / [答案](/physics/theoretical-mechanics/2019-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/pdf/2019-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（122 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/theoretical-mechanics/pdf/2019-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/latex/2019-fall-midterm/2019-fall-midterm.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/2019-fall-midterm-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/2019-fall-midterm-2.pdf) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/2019-fall-midterm-3.pdf)

</div>

### 一、（20%）

<div class="exam-body" v-pre>
<p>弹性圈的自然长度为 <span class="tex-math">l_0</span>，劲度系数为 <span class="tex-math">k</span>，质量为 <span class="tex-math">m</span>，水平地套在垂直放置的光滑锥面上，锥顶朝上，锥顶角为 <span class="tex-math">2\alpha</span>。利用虚功原理，求在平衡时圆锥顶点与弹性圈所在平面的距离。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/theoretical-mechanics/2019-fall-midterm-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> </p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/theoretical-mechanics/2019-fall-midterm-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p><strong>解法 1：</strong>势能<a href="#fn1" class="footnote-ref" id="fnref1" role="doc-noteref"><sup>1</sup></a> <span class="tex-math tex-display">\begin{align*}
  V &amp;= -mgz + \frac{1}{2}k(2\pi z\tan\alpha - l)^2 \qquad\text{\textcolor{#c00}{10分}} \\
  \delta V &amp;= \{-mg + k(2\pi z\tan\alpha - l)2\pi\tan\alpha\}\delta z = 0 \qquad\text{\textcolor{#c00}{8分}} \\
  2\pi z\tan\alpha &amp;= \frac{mg}{2\pi k\tan\alpha} + l \qquad\text{\textcolor{#c00}{2分}}
\end{align*}</span></p>
<p><strong>解法 2：</strong>如图，取一小段橡皮绳微元来分析。这段绳受到三个主动力的作用。其中有两个主动力为弹性张力，其方向在水平面内，大小为 <span class="tex-math">k(2\pi z\tan\alpha - l)</span>；这两个力的合力为 <span class="tex-math">2 \times k(2\pi z\tan\alpha - l)\cos\left(\dfrac{\pi}{2} - \dfrac{\,\mathrm{d}\theta}{2}\right) = k(2\pi z\tan\alpha - l)\,\mathrm{d}\theta</span> <span style="color: red!75!black">（3分）</span>，方向在水平面内，指向橡皮圈的圆心。另一个主动力是重力，垂直向下，大小为 <span class="tex-math">\dfrac{m}{2\pi}\,\mathrm{d}\theta\, g</span> <span style="color: red!75!black">（2分）</span>。 <span style="color: red!75!black">（共 5 分）</span></p>
<p>设橡皮绳微元沿侧面向下发生虚位移，其 <span class="tex-math">z</span> 分量为 <span class="tex-math">\delta z</span> <span style="color: red!75!black">（2分）</span>，水平分量为 <span class="tex-math">\delta z\tan\alpha</span> <span style="color: red!75!black">（3分）</span>，由虚功原理 <span style="color: red!75!black">（共 5 分）</span> <span class="tex-math tex-display">\begin{align*}
  \sum_i \vec{F}_i \cdot \delta\vec{r}_i &amp;= 0 \qquad\text{\textcolor{#c00}{4分}} \\
  -k(2\pi z\tan\alpha - l)\,\mathrm{d}\theta \cdot \delta z\tan\alpha + \frac{m}{2\pi}\,\mathrm{d}\theta\, g \cdot \delta z &amp;= 0 \qquad\text{\textcolor{#c00}{4分}} \\
  -k(2\pi z\tan\alpha - l)\tan\alpha + \frac{mg}{2\pi} &amp;= 0 \\
  2\pi z\tan\alpha &amp;= \frac{mg}{2\pi k\tan\alpha} + l \qquad\text{\textcolor{#c00}{2分}}
\end{align*}</span></p>
<p><span style="color: red!75!black"><strong>【手写评分批注】</strong>笔误扣 1 分，每个式子笔误限 1 处。</span></p>
</div>

### 二、（20 分）

<div class="exam-body" v-pre>
<p>两个质点构成的系统拉氏量为 <span class="tex-math tex-display">L = \frac{1}{2}m_1\dot{\vec{r}}_1^{\,2} + \frac{1}{2}m_2\dot{\vec{r}}_2^{\,2} - V(\vec{r}_1 - \vec{r}_2)</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明伽利略推动 <span class="tex-math tex-display">\vec{r}_i \to \vec{r}_i + \vec{v}_0 t</span> 是准对称变换，其中 <span class="tex-math">\vec{v}_0</span> 是常数。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求此变换对应的诺特守恒量。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>解：</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>变换为 <span class="tex-math tex-display">\begin{align*}
    t' &amp;= t \quad \textcolor{#c00}{(1)} \\
    \vec{r}_i' &amp;= \vec{r}_i + \vec{v}_0 t \quad \textcolor{#c00}{(2)} \tag*{\textcolor{#c00}{共 5 分}} \\
    \dot{\vec{r}}_i' &amp;= \dot{\vec{r}}_i + \vec{v}_0 \quad \textcolor{#c00}{(2)}
\end{align*}</span> 得<a href="#fn2" class="footnote-ref" id="fnref2" role="doc-noteref"><sup>2</sup></a> <span class="tex-math tex-display">\begin{align*}
    L'\,\mathrm{d}t' &amp;= \left\{\frac{1}{2}m_1\dot{\vec{r}}_1^{\prime\,2} + \frac{1}{2}m_2\dot{\vec{r}}_2^{\prime\,2} - V(\vec{r}_1' - \vec{r}_2')\right\}\,\mathrm{d}t' \\
    &amp;= \left\{\frac{1}{2}m_1(\dot{\vec{r}}_1 + \vec{\epsilon})^2 + \frac{1}{2}m_2(\dot{\vec{r}}_1 + \vec{\epsilon})^2 - V(\vec{r}_1 - \vec{r}_2)\right\}\,\mathrm{d}t \quad \textcolor{#c00}{(3)} \qquad\text{\textcolor{#c00}{共 5 分}} \\
    &amp;= L\,\mathrm{d}t + (m_1\dot{\vec{r}}_1 + m_2\dot{\vec{r}}_2)\cdot \vec{\epsilon}\,\mathrm{d}t + \mathcal{O}(\epsilon^2) \quad \textcolor{#c00}{(2)} \\
    &amp;= L\,\mathrm{d}t + \,\mathrm{d}\big\{(m_1\vec{r}_1 + m_2\vec{r}_2)\cdot \vec{\epsilon}\big\} + \mathcal{O}(\epsilon^2) \qquad\text{\textcolor{#c00}{正负号等笔误扣 1 分}}
\end{align*}</span> 所以是准对称变换。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>由 <span class="tex-math tex-display">\begin{align*}
    \Delta t &amp;= 0\ \textcolor{#c00}{(1)}, \qquad \Delta\vec{r}_i = \vec{\epsilon} t\ \textcolor{#c00}{(1)}, \qquad \Delta\varphi = (m_1\vec{r}_1 + m_2\vec{r}_2)\cdot \vec{\epsilon}\ \textcolor{#c00}{(1)} \tag*{\textcolor{#c00}{共 5 分}} \\
    \vec{p}_i &amp;= \frac{\partial L}{\partial \dot{\vec{r}}_i} = m_i\dot{\vec{r}}_i \quad (\text{$i$ 不求和})\ \textcolor{#c00}{(2)}
\end{align*}</span> <span class="tex-math tex-display">\begin{align*}
    \underline{-H\Delta t + \vec{p}_i \cdot \Delta\vec{r}_i - \Delta\varphi} &amp;= (m_1\dot{\vec{r}}_1 + m_2\dot{\vec{r}}_2)\cdot \vec{\epsilon} t - (m_1\vec{r}_1 + m_2\vec{r}_2)\cdot \vec{\epsilon} \tag*{\textcolor{#c00}{下划线式 2 分}}
\end{align*}</span> 守恒量为<a href="#fn3" class="footnote-ref" id="fnref3" role="doc-noteref"><sup>3</sup></a> <span class="tex-math tex-display">\begin{align*}
    (m_1\dot{\vec{r}}_1 + m_2\dot{\vec{r}}_2)t - (m_1\vec{r}_1 + m_2\vec{r}_2) &amp;= M(\vec{v}_C t - \vec{r}_c) = M\vec{r}_c(0) \tag*{\textcolor{#c00}{3分}}
\end{align*}</span></p>
</dd>
</dl>
<p><span style="color: red!75!black"><strong>【手写评分批注】</strong>笔误扣 1 分；每个式子笔误限 1 处。</span></p>
</div>

### 三、（20 分）

<div class="exam-body" v-pre>
<p>自聚焦光线具有轴对称的折射率 <span class="tex-math tex-display">n = n_0\sqrt{1 - \alpha^2 r}</span> 柱坐标 <span class="tex-math">(r, \theta, z)</span> 中，<span class="tex-math">z</span> 为光纤轴向坐标，<span class="tex-math">r</span> 为点到光纤中轴的距离。</p>
<p>设在光纤中传播的光线轨迹为 <span class="tex-math">r = r(z),\,\theta = \theta(z)</span>。利用费马原理写出相应的拉氏量和拉氏方程。</p>
<p><strong>【解答】</strong> <strong>解：</strong>光程 <span class="tex-math tex-display">\begin{align*}
  S[r, \theta] &amp;= \int_{z_1}^{z_2} n_0\sqrt{1 - \alpha^2 r}\sqrt{1 + r^{\prime 2} + r^2\theta^{\prime 2}}\,\mathrm{d}z \tag*{\textcolor{#c00}{(5)}}
\end{align*}</span> 拉氏量为 <span class="tex-math tex-display">\begin{align*}
  L &amp;= n_0\sqrt{(1 - \alpha^2 r)(1 + r^{\prime 2} + r^2\theta^{\prime 2})} \tag*{\textcolor{#c00}{(10)}}
\end{align*}</span> 拉氏方程 <span class="tex-math tex-display">\begin{gather*}
  \frac{\,\mathrm{d}}{\,\mathrm{d}z}\frac{r'\sqrt{1 - \alpha^2 r}}{\sqrt{1 + r^{\prime 2} + r^2\theta^{\prime 2}}} + \frac{\alpha^2(1 + r^{\prime 2}) + (3\alpha^2 r^2 - 2r)\theta^{\prime 2}}{2\sqrt{(1 - \alpha^2 r)(1 + r^{\prime 2} + r^2\theta^{\prime 2})}} = 0 \qquad\text{\textcolor{#c00}{(4)}} \\
  \frac{\,\mathrm{d}}{\,\mathrm{d}z}\left(r^2\theta'\sqrt{\frac{1 - \alpha^2 r}{1 + r^{\prime 2} + r^2\theta^{\prime 2}}}\right) = 0 \qquad\text{\textcolor{#c00}{(4)}}
\end{gather*}</span></p>
<p><span style="color: red!75!black"><strong>【手写等价形式与求导展开】</strong></span></p>
<p><span style="color: red!75!black">第一个方程亦可写作（or）：</span> <span class="tex-math tex-display">\textcolor{#c00}{
  \frac{\,\mathrm{d}}{\,\mathrm{d}z}\frac{r'\sqrt{1 - \alpha^2 r}}{\sqrt{1 + r^{\prime 2} + r^2\theta^{\prime 2}}} - \left[-\frac{\alpha^2\sqrt{1 + r^{\prime 2} + r^2\theta^{\prime 2}}}{2\sqrt{1 - \alpha^2 r}} + \frac{\sqrt{1 - \alpha^2 r}\,\theta^{\prime 2} r}{\sqrt{1 + r^{\prime 2} + r^2\theta^{\prime 2}}}\right] = 0
}</span> <span style="color: red!75!black">第一式首项对 <span class="tex-math">z</span> 求导展开：</span> <span class="tex-math tex-display">\textcolor{#c00}{
  \begin{aligned}
    \frac{\,\mathrm{d}}{\,\mathrm{d}z}\frac{r'\sqrt{1 - \alpha^2 r}}{\sqrt{1 + r^{\prime 2} + r^2\theta^{\prime 2}}}
    &amp;= \frac{r''\sqrt{1 - \alpha^2 r}}{\sqrt{1 + r^{\prime 2} + r^2\theta^{\prime 2}}} + \frac{r'}{\sqrt{1 + r^{\prime 2} + r^2\theta^{\prime 2}}}\cdot\frac{\left(\frac{1}{2}\right)(-\alpha^2)r'}{\sqrt{1 - \alpha^2 r}} \\
    &amp;\quad + \frac{r'\sqrt{1 - \alpha^2 r}\cdot\left(-\frac{1}{2}\right)(2r'r'' + 2rr'\theta^{\prime 2} + 2r^2\theta'\theta'')}{(1 + r^{\prime 2} + r^2\theta^{\prime 2})^{\frac{3}{2}}}
  \end{aligned}
}</span> <span style="color: red!75!black">第二式对 <span class="tex-math">z</span> 求导展开：</span> <span class="tex-math tex-display">\textcolor{#c00}{
  \begin{aligned}
    \frac{\,\mathrm{d}}{\,\mathrm{d}z}\left(r^2\theta'\sqrt{\frac{1 - \alpha^2 r}{1 + r^{\prime 2} + r^2\theta^{\prime 2}}}\right)
    &amp;= \sqrt{\frac{1 - \alpha^2 r}{1 + r^{\prime 2} + r^2\theta^{\prime 2}}}\cdot (2rr'\theta' + r^2\theta'') + \frac{r^2\theta'\left(-\frac{\alpha^2}{2}\right)}{\sqrt{1 + r^{\prime 2} + r^2\theta^{\prime 2}}}\cdot\frac{r'}{\sqrt{1 - \alpha^2 r}} \\
    &amp;\quad + r^2\theta'\sqrt{1 - \alpha^2 r}\cdot\frac{-\frac{1}{2}(2r'r'' + 2rr'\theta^{\prime 2} + 2r^2\theta'\theta'')}{(1 + r^{\prime 2} + r^2\theta^{\prime 2})^{\frac{3}{2}}}
  \end{aligned}
}</span></p>
<div style="color: red!75!black">
<p><strong>【手写评分批注】</strong></p>
<dl class="exam-list">
<dt></dt>
<dd>
<p>仅写 Lagrange 方程形式给 2 分，每个方程写对给 4 分 / 仅一个方程正确给 6 分。</p>
</dd>
<dt></dt>
<dd>
<p>写成含时形式拉氏量给 8 分。</p>
</dd>
</dl>
</div>
</div>

### 四、（20 分）

<div class="exam-body" v-pre>
<p>在库伦势 <span class="tex-math">V = \dfrac{\alpha}{r}</span> 中运动的带电粒子，作平面运动，<span class="tex-math">(r, \theta)</span> 为平面的极坐标。令广义坐标 <span class="tex-math">u = \dfrac{1}{r}</span>，利用莫培督原理，求粒子的轨迹 <span class="tex-math">u = u(\theta)</span> 满足的方程。</p>
<p><strong>【解答】</strong> <strong>解：</strong>莫培督原理 <span class="tex-math tex-display">\begin{align*}
  0 = \delta\int_{s_1}^{s_2} \,\mathrm{d}s &amp;= \delta\int_{\theta_1}^{\theta_2} \sqrt{2m[E - V(r)]}\sqrt{r^{\prime 2} + r^2}\,\mathrm{d}\theta \\
  &amp;= \delta\int_{\theta_1}^{\theta_2} \sqrt{2m(E - \alpha u)}\sqrt{\frac{1}{u^4}u^{\prime 2} + \frac{1}{u^2}}\,\mathrm{d}\theta \\
  &amp;= \delta\int_{\theta_1}^{\theta_2} \frac{1}{u^2}\sqrt{2m(E - \alpha u)}\sqrt{u^{\prime 2} + u^2}\,\mathrm{d}\theta \tag*{\textcolor{#c00}{(10)}}
\end{align*}</span> <span style="color: red!75!black">（写出拉氏方程形式 5 分；以下具体展开与化简共 5 分：<span class="tex-math">\frac{\partial F}{\partial u'}</span> 1 分，<span class="tex-math">\frac{\partial F}{\partial u}</span> 2 分，化简 2 分）</span> <span> <span class="tex-math tex-display">\begin{align*}
  &amp;\frac{\,\mathrm{d}}{\,\mathrm{d}\theta}\frac{1}{u^2}\sqrt{E - \alpha u}\frac{u'}{\sqrt{u^{\prime 2} + u^2}} + \frac{2}{u^3}\sqrt{E - \alpha u}\sqrt{u^{\prime 2} + u^2} + \frac{1}{2u^2}\frac{\alpha}{\sqrt{E - \alpha u}}\sqrt{u^{\prime 2} + u^2} \\
  &amp;\qquad - \frac{1}{u}\sqrt{E - \alpha u}\frac{1}{\sqrt{u^{\prime 2} + u^2}} = 0 \\
  &amp;\frac{2}{u}\frac{\sqrt{E - \alpha u}}{\sqrt{u^{\prime 2} + u^2}} + \frac{\alpha}{2\sqrt{E - \alpha u}\sqrt{u^{\prime 2} + u^2}} + \frac{1}{u^2}\sqrt{E - \alpha u}\left(\frac{\,\mathrm{d}}{\,\mathrm{d}\theta}\frac{u'}{\sqrt{u^{\prime 2} + u^2}} - \frac{u}{\sqrt{u^{\prime 2} + u^2}}\right) = 0 \\
  &amp;\frac{2}{u}\frac{\sqrt{E - \alpha u}}{\sqrt{u^{\prime 2} + u^2}} + \frac{\alpha}{2\sqrt{E - \alpha u}\sqrt{u^{\prime 2} + u^2}} \\
  &amp;\qquad + \frac{\sqrt{E - \alpha u}}{u^2}\left(\frac{u''}{\sqrt{u^{\prime 2} + u^2}} - \frac{u^{\prime 2}(u'' + u)}{(u^{\prime 2} + u^2)^{\frac{3}{2}}} - \frac{u}{\sqrt{u^{\prime 2} + u^2}}\right) = 0 \\
  &amp;\frac{2}{u}\frac{\sqrt{E - \alpha u}}{\sqrt{u^{\prime 2} + u^2}} + \frac{\alpha}{2\sqrt{E - \alpha u}\sqrt{u^{\prime 2} + u^2}} + \frac{\sqrt{E - \alpha u}}{u^2}\frac{1}{(u^{\prime 2} + u^2)^{\frac{3}{2}}}(uu'' - 2u^{\prime 2} - u^2) = 0 \\
  &amp;4(E - \alpha u)(u^{\prime 2} + u^2) + \alpha u(u^{\prime 2} + u^2) + 2(E - \alpha u)(uu'' - 2u^{\prime 2} - u^2) = 0 \\
  &amp;2(E - \alpha u)(u^{\prime 2} + u^2) + \alpha u(u^{\prime 2} + u^2) + 2(E - \alpha u)(uu'' - u^{\prime 2}) = 0 \\
  &amp;2(E - \alpha u)uu'' + \alpha uu^{\prime 2} + 2Eu^2 - \alpha u^3 = 0 \\
  &amp;2(E - \alpha u)u'' + \alpha(u^{\prime 2} + u^2) + 2(E - \alpha u)u = 0 \\
  &amp;2(E - \alpha u)u'' + \alpha u^{\prime 2} + 2Eu - \alpha u^2 = 0 \tag*{（原卷黑笔手写等价形式）}
\end{align*}</span></span> <span>（注：原卷第四式第三项系数印刷为 <span class="tex-math">\frac{\sqrt{E - \alpha u}}{u^2}</span>，通分约去公因子 <span class="tex-math">u</span> 后实应为 <span class="tex-math">\frac{\sqrt{E - \alpha u}}{u}</span>，第五式去分母后结果已恢复正确。）</span></p>
<p>注：如果把广义能量积分 <span class="tex-math tex-display">\begin{gather*}
  J = \sqrt{2m(E - \alpha u)}\frac{1}{\sqrt{u^{\prime 2} + u^2}} \quad \textcolor{#c00}{(= C)}, \qquad
  \frac{u^{\prime 2} + u^2}{2(E - \alpha u)} = \frac{m}{J^2}
\end{gather*}</span> 代入，则方程化简为 Binet 方程：<span class="tex-math">u'' + u = \dfrac{m\alpha}{J^2}</span>。</p>
<p><span style="color: red!75!black"><strong>【手写旁注（先用 <span class="tex-math">r</span>，后换成 <span class="tex-math">u</span>）】</strong><span class="tex-math">\displaystyle \sqrt{2m(E - V)}\cdot\frac{-r^2}{\sqrt{r^2 + r^{\prime 2}}} = \mathrm{const}</span></span></p>
<div style="color: red!75!black">
<p><strong>【手写评分批注】</strong></p>
<dl class="exam-list">
<dt></dt>
<dd>
<p>写出首次积分亦视为正确；结果不正确扣 5 分。</p>
</dd>
<dt></dt>
<dd>
<p>写出拉氏方程的形式，但没有具体写出表达式扣 5 分。</p>
</dd>
<dt></dt>
<dd>
<p>仅用经典形式莫培督原理，无法得出轨迹方程，只给原理分（10）。</p>
</dd>
<dt></dt>
<dd>
<p>仅写出莫培督原理形式给 2 分；仅写出 Lagrange 方程形式给两分（2）。</p>
</dd>
<dt></dt>
<dd>
<p>使用广义能量，计算出错扣 5 分，未化简扣 2。</p>
</dd>
</dl>
</div>
</div>

### 五、（20%）

<div class="exam-body" v-pre>
<p>考虑弦的横向振动 <span class="tex-math">\psi = \psi(t, x)</span>（<span class="tex-math">x \in [-a, a]</span>），在小曲率近似下，Lagrange 密度为 <span class="tex-math tex-display">\mathcal{L} = \frac{1}{2}\rho(\partial_t \psi)^2 - \frac{1}{2}Y(\partial_x \psi)^2</span> 设弦的两端固定，则任意时刻弦的形状可写成 <span class="tex-math">(x^2 - a^2)f(x)</span>，低频近似下可展开为 <span class="tex-math tex-display">\psi(t, x) = q_1(t)(x^2 - a^2) + q_2(t)(x^2 - a^2)x</span> 其中 <span class="tex-math">q_1(t),\,q_2(t)</span> 为展开系数，可作为描述弦振动的广义坐标。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求拉氏量 <span class="tex-math">L(t, q, \dot{q})</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>写出 <span class="tex-math">q_1(t),\,q_2(t)</span> 满足的运动方程。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>解：</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span style="color: red!75!black">（10%）</span> <span class="tex-math tex-display">\begin{align*}
    \partial_t \psi &amp;= \dot{q}_1(t)(x^2 - a^2) + \dot{q}_2(t)(x^2 - a^2)x \\
    \partial_x \psi &amp;= q_1(t)\cdot 2x + q_2(t)(3x^2 - a^2)
\end{align*}</span> 作用量 <span class="tex-math">S = \displaystyle\int_{t_1}^{t_2} \,\mathrm{d}t \int_{-a}^{a} \,\mathrm{d}x\,\mathcal{L}</span>，拉氏量为 <span class="tex-math tex-display">\begin{align*}
    L &amp;= \int_{-a}^{a} \,\mathrm{d}x\,\mathcal{L} \\
    &amp;= \frac{1}{2}\rho\dot{q}_1^2 \int_{-a}^{a} (x^2 - a^2)^2 \,\mathrm{d}x + \rho\dot{q}_1\dot{q}_2 \int_{-a}^{a} (x^2 - a^2)^2 x \,\mathrm{d}x + \frac{1}{2}\rho\dot{q}_2^2 \int_{-a}^{a} (x^2 - a^2)^2 x^2 \,\mathrm{d}x \\
    &amp;\quad - \frac{1}{2}Yq_1^2 \int_{-a}^{a} 4x^2 \,\mathrm{d}x - Yq_1 q_2 \int_{-a}^{a} 2x(3x^2 - a^2)\,\mathrm{d}x - \frac{1}{2}Yq_2^2 \int_{-a}^{a} (3x^2 - a^2)^2 \,\mathrm{d}x \\
    &amp;= \frac{1}{2}\rho\dot{q}_1^2 \cdot \frac{16a^5}{15} + \rho\dot{q}_1\dot{q}_2 \cdot 0 + \frac{1}{2}\rho\dot{q}_2^2 \cdot \frac{16a^7}{105} - \frac{1}{2}Yq_1^2 \cdot \frac{8a^3}{3} - Yq_1 q_2 \cdot 0 - \frac{1}{2}Yq_2^2 \cdot \frac{8a^5}{5} \\
    &amp;= \frac{8\rho a^5}{105}(7\dot{q}_1^2 + a^2\dot{q}_2^2) - \frac{4Ya^3}{15}(5q_1^2 + 3a^2 q_2^2) \\
    &amp;\textcolor{#c00}{= \frac{8}{15}\rho a^5 \dot{q}_1^2 + \frac{8}{105}\rho a^7 \dot{q}_2^2 - \frac{4}{3}Ya^3 q_1^2 - \frac{4}{5}a^5 q_2^2}
\end{align*}</span> <span><span style="color: red!75!black">（注：此处红笔手写展开式末项漏写系数 <span class="tex-math">Y</span>，实应为 <span class="tex-math">-\frac{4}{5}Ya^5 q_2^2</span>。）</span></span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>运动方程 <span style="color: red!75!black">（10%）</span> <span class="tex-math tex-display">\begin{align*}
    2\rho a^2 \ddot{q}_1 + 5Yq_1 &amp;= 0 \\
    2\rho a^2 \ddot{q}_2 + 21Yq_2 &amp;= 0
\end{align*}</span></p>
</dd>
</dl>
<div style="color: red!75!black">
<p><strong>【手写评分批注】</strong></p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>错一个系数扣 2 分（拉氏量）。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>没有拉氏量，写出拉氏方程不得分。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">L</span> 未化简扣 4 分；部分化简且方程对扣 2 分。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>方程错 1 个系数扣 2 分。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>用场方程 <span class="tex-math">\rho\partial_t^2 \psi - Y\partial_x^2 \psi = 0</span> 推导不出，给 2 分。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>拉氏量交叉项算错（不为 <span class="tex-math">0</span>），<span class="tex-math">-2</span>；方程多交叉项 <span class="tex-math">-2</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>错正负号，每个扣 1 分。</p>
</dd>
</dl>
</div>
<section id="footnotes" class="footnotes footnotes-end-of-document" role="doc-endnotes">
<hr />
<ol>
<li id="fn1"><p>原题弹性圈自然长度记作 <span class="tex-math">l_0</span>，参考解答中简记为 <span class="tex-math">l</span>。<a href="#fnref1" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn2"><p>原卷解答第二行取无穷小参数 <span class="tex-math">\vec{v}_0 = \vec{\epsilon}</span>，且第二项印刷为 <span class="tex-math">\frac{1}{2}m_2(\dot{\vec{r}}_1 + \vec{\epsilon})^2</span>，实应为 <span class="tex-math">\frac{1}{2}m_2(\dot{\vec{r}}_2 + \vec{\epsilon})^2</span>。<a href="#fnref2" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn3"><p>原卷末项印刷为 <span class="tex-math">M\vec{r}_c(0)</span>；由质心匀速运动 <span class="tex-math">\vec{r}_c(t) = \vec{r}_c(0) + \vec{v}_c t</span>，严格应为 <span class="tex-math">-M\vec{r}_c(0)</span>。<a href="#fnref3" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
</ol>
</section>
</div>
