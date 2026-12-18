---
title: "2023 年秋季学期微分几何期末试卷及参考解答"
---

# 2023 年秋季学期微分几何期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/differential-geometry/2023-fall-final) / [答案](/math/differential-geometry/2023-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/pdf/2023-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（119 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/differential-geometry/pdf/2023-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/latex/2023-fall-final/2023-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/raw/2023-fall-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/raw/2023-fall-final-2.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>【14分】设曲面 <span class="tex-math">S:\bm{r}=\bm{r}(u,v)</span> 的第一基本形式为 <span class="tex-math">\mathrm{I}=E\,du\,du+2F\,du\,dv+G\,dv\,dv</span>，求 Christoffel 符号 <span class="tex-math">\Gamma_{12}^2</span>。</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">(u^1, u^2)=(u,v)</span>，则 <span class="tex-math tex-display">\begin{align*}
\Gamma_{12}^{2}
&amp;= \frac{1}{2}g^{21}\left(\frac{\partial g_{11}}{\partial u^2} + \frac{\partial g_{12}}{\partial u^1} - \frac{\partial g_{12}}{\partial u^1}\right) \\
&amp;\quad + \frac{1}{2}g^{22}\left(\frac{\partial g_{21}}{\partial u^2} + \frac{\partial g_{22}}{\partial u^1} - \frac{\partial g_{12}}{\partial u^2}\right) \\
&amp;= \frac{1}{2}g^{21}\frac{\partial g_{11}}{\partial u^2} + \frac{1}{2}g^{22}\frac{\partial g_{22}}{\partial u^1}.
\end{align*}</span> 现 <span class="tex-math">(g_{ij}) = \begin{pmatrix} E &amp; F \\ F &amp; G \end{pmatrix}</span>，<span class="tex-math">(g^{ij}) = \begin{pmatrix} E &amp; F \\ F &amp; G \end{pmatrix}^{-1} = \dfrac{1}{EG-F^2}\begin{pmatrix} G &amp; -F \\ -F &amp; E \end{pmatrix}</span>，</p>
<p>故 <span class="tex-math tex-display">\begin{align*}
\Gamma_{12}^{2}
&amp;= \frac{1}{2}\left(\frac{-F}{EG-F^2}\right)\frac{\partial E}{\partial v} + \frac{1}{2}\left(\frac{E}{EG-F^2}\right)\frac{\partial G}{\partial u} \\
&amp;= \frac{1}{2}\frac{1}{EG-F^2}\left(E\frac{\partial G}{\partial u} - F\frac{\partial E}{\partial v}\right).
\end{align*}</span></p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>【16分】设 <span class="tex-math">\{\bm{r};e_1,e_2,e_3\}</span> 为曲面 <span class="tex-math">S:\bm{r}=\bm{r}(u,v)</span> 的一个正交标架，其中 <span class="tex-math">e_3</span> 为曲面 <span class="tex-math">S</span> 的单位法向量场。设 <span class="tex-math">\bar{e}_1=\cos\theta\,e_1+\sin\theta\,e_2</span>，<span class="tex-math">\bar{e}_2=-\sin\theta\,e_1+\cos\theta\,e_2</span>，<span class="tex-math">\bar{e}_3=e_3</span>，其中 <span class="tex-math">\theta=\theta(u,v)</span> 为任意可微函数。记 <span class="tex-math">\omega^i:=\langle d\bm{r},e_i\rangle</span>，<span class="tex-math">\bar{\omega}^i:=\langle d\bm{r},\bar{e}_i\rangle</span>，<span class="tex-math">\omega_i^j:=\langle de_i,e_j\rangle</span>，<span class="tex-math">\bar{\omega}_i^j:=\langle d\bar{e}_i,\bar{e}_j\rangle</span>。求：<span class="tex-math">\bar{\omega}_1^2-\omega_1^2</span> 与 <span class="tex-math">(\bar{\omega}^1\bar{\omega}_2^3-\bar{\omega}^2\bar{\omega}_1^3)-(\omega^1\omega_2^3-\omega^2\omega_1^3)</span>。</p>
<p><strong>【解答】</strong> 已有 <span class="tex-math tex-display">\begin{pmatrix}\bar{e}_1 \\ \bar{e}_2\end{pmatrix}
= \begin{pmatrix}\cos\theta &amp; \sin\theta \\ -\sin\theta &amp; \cos\theta\end{pmatrix}\begin{pmatrix}e_1 \\ e_2\end{pmatrix}
\triangleq A\begin{pmatrix}e_1 \\ e_2\end{pmatrix},</span> 因 <span class="tex-math tex-display">\begin{align*}
\,\mathrm{d}\vec{r}
&amp;= \begin{pmatrix}\omega^1 &amp; \omega^2\end{pmatrix}\begin{pmatrix}e_1 \\ e_2\end{pmatrix} \\
&amp;= \begin{pmatrix}\bar{\omega}^1 &amp; \bar{\omega}^2\end{pmatrix}\begin{pmatrix}\bar{e}_1 \\ \bar{e}_2\end{pmatrix}
 = \begin{pmatrix}\bar{\omega}^1 &amp; \bar{\omega}^2\end{pmatrix}A\begin{pmatrix}e_1 \\ e_2\end{pmatrix},
\end{align*}</span> 有 <span class="tex-math">\begin{pmatrix}\omega^1 &amp; \omega^2\end{pmatrix} = \begin{pmatrix}\bar{\omega}^1 &amp; \bar{\omega}^2\end{pmatrix}A</span>，或者 <span class="tex-math">\begin{pmatrix}\bar{\omega}^1 &amp; \bar{\omega}^2\end{pmatrix} = \begin{pmatrix}\omega^1 &amp; \omega^2\end{pmatrix}A^{-1}</span>。</p>
<p><span class="tex-math tex-display">\begin{align*}
\,\mathrm{d}\bar{e}_1 &amp;= -\sin\theta\,\mathrm{d}\theta\, e_1 + \cos\theta\,\mathrm{d}e_1 + \cos\theta\,\mathrm{d}\theta\, e_2 + \sin\theta\,\mathrm{d}e_2, \\
\,\mathrm{d}\bar{e}_2 &amp;= -\cos\theta\,\mathrm{d}\theta\, e_1 - \sin\theta\,\mathrm{d}e_1 - \sin\theta\,\mathrm{d}\theta\, e_2 + \cos\theta\,\mathrm{d}e_2.
\end{align*}</span> 则 <span class="tex-math tex-display">\begin{align*}
\bar{\omega}_1^2 = \langle \,\mathrm{d}\bar{e}_1, \bar{e}_2\rangle
&amp;= \langle -\sin\theta\,\mathrm{d}\theta\, e_1 + \cos\theta\,\mathrm{d}e_1 + \cos\theta\,\mathrm{d}\theta\, e_2 + \sin\theta\,\mathrm{d}e_2,\; -\sin\theta\, e_1 + \cos\theta\, e_2\rangle \\
&amp;= (\sin^2\theta\,\mathrm{d}\theta + \cos^2\theta\,\mathrm{d}\theta) + \cos^2\theta\,\omega_1^2 - \sin^2\theta\,\omega_2^1 \\
&amp;= \,\mathrm{d}\theta + \omega_1^2.
\end{align*}</span> 故 <span class="tex-math">\bar{\omega}_1^2 - \omega_1^2 = \,\mathrm{d}\theta</span>。</p>
<p><span class="tex-math tex-display">\begin{align*}
\bar{\omega}_1^3 &amp;= \langle \,\mathrm{d}\bar{e}_1, \bar{e}_3\rangle = \langle \,\mathrm{d}\bar{e}_1, e_3\rangle = \cos\theta\,\omega_1^3 + \sin\theta\,\omega_2^3, \\
\bar{\omega}_2^3 &amp;= \langle \,\mathrm{d}\bar{e}_2, \bar{e}_3\rangle = \langle \,\mathrm{d}\bar{e}_2, e_3\rangle = -\sin\theta\,\omega_1^3 + \cos\theta\,\omega_2^3.
\end{align*}</span> 从而： <span class="tex-math tex-display">\begin{pmatrix}\bar{\omega}_2^3 \\ -\bar{\omega}_1^3\end{pmatrix}
= \begin{pmatrix}\cos\theta &amp; \sin\theta \\ -\sin\theta &amp; \cos\theta\end{pmatrix}\begin{pmatrix}\omega_2^3 \\ -\omega_1^3\end{pmatrix}
= A\begin{pmatrix}\omega_2^3 \\ -\omega_1^3\end{pmatrix},</span> 故 <span class="tex-math tex-display">\begin{align*}
\bar{\omega}^1\bar{\omega}_2^3 - \bar{\omega}^2\bar{\omega}_1^3
&amp;= \begin{pmatrix}\bar{\omega}^1 &amp; \bar{\omega}^2\end{pmatrix}\begin{pmatrix}\bar{\omega}_2^3 \\ -\bar{\omega}_1^3\end{pmatrix} \\
&amp;= \begin{pmatrix}\omega^1 &amp; \omega^2\end{pmatrix}A^{-1}A\begin{pmatrix}\omega_2^3 \\ -\omega_1^3\end{pmatrix} \\
&amp;= \begin{pmatrix}\omega^1 &amp; \omega^2\end{pmatrix}\begin{pmatrix}\omega_2^3 \\ -\omega_1^3\end{pmatrix}
 = \omega^1\omega_2^3 - \omega^2\omega_1^3.
\end{align*}</span> 故 <span class="tex-math">(\bar{\omega}^1\bar{\omega}_2^3 - \bar{\omega}^2\bar{\omega}_1^3) - (\omega^1\omega_2^3 - \omega^2\omega_1^3) = 0</span>。</p>
<p>综上： <span class="tex-math tex-display">\begin{align*}
1^\circ\colon &amp;\ \bar{\omega}_1^2 - \omega_1^2 = \,\mathrm{d}\theta, \\
2^\circ\colon &amp;\ (\bar{\omega}^1\bar{\omega}_2^3 - \bar{\omega}^2\bar{\omega}_1^3) - (\omega^1\omega_2^3 - \omega^2\omega_1^3) = 0.
\end{align*}</span></p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>【18分】是否存在曲面分别以如下 <span class="tex-math">\phi_1,\phi_2</span> 为第一、第二基本形式？说明理由。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\phi_1=du\,du+dv\,dv,\qquad \phi_2=du\,du+3\,dv\,dv</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\phi_1=du\,du+dv\,dv,\qquad \phi_2=-du\,du</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\phi_1=4\cos^2 v\,du\,du+dv\,dv,\qquad \phi_2=du\,du+4\cos^2 v\,dv\,dv,\qquad(\cos v&gt;0)</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 由曲面论基本定理，只须验证 <span class="tex-math">\phi_1, \phi_2</span> 是否满足 Gauss–Codazzi 方程：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>Gauss 方程： <span class="tex-math tex-display">-\frac{1}{\sqrt{EG}}\left(\left(\frac{(\sqrt{E})_v}{\sqrt{G}}\right)_v + \left(\frac{(\sqrt{G})_u}{\sqrt{E}}\right)_u\right) = \frac{LN}{EG}.</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>Codazzi 方程： <span class="tex-math tex-display">\begin{aligned}
L_v &amp;= H E_v, \\
N_u &amp;= H G_u,
\end{aligned}
\qquad \text{其中}\; H = \frac{1}{2}\left(\frac{L}{E} + \frac{N}{G}\right).</span></p>
</dd>
</dl>
<p>这里 <span class="tex-math">\mathrm{I} = E\,\mathrm{d}u\,\mathrm{d}u + G\,\mathrm{d}v\,\mathrm{d}v</span>，<span class="tex-math">\mathrm{II} = L\,\mathrm{d}u\,\mathrm{d}u + N\,\mathrm{d}v\,\mathrm{d}v</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>令 <span class="tex-math">E=1</span>，<span class="tex-math">G=1</span>，<span class="tex-math">L=1</span>，<span class="tex-math">N=3</span>，Gauss 方程左边 <span class="tex-math">=0</span>，右边 <span class="tex-math">=3</span>，不成立，故不存在曲面。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>令 <span class="tex-math">E=1</span>，<span class="tex-math">G=1</span>，<span class="tex-math">L=-1</span>，<span class="tex-math">N=0</span>，则</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>Gauss 方程：左边 <span class="tex-math">=0</span>，右边 <span class="tex-math">=0</span>，成立；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>Codazzi 方程：左边 <span class="tex-math">=0</span>，右边 <span class="tex-math">=0</span>，成立。</p>
</dd>
</dl>
<p>故存在曲面。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>令 <span class="tex-math">E = 4\cos^2 v</span>，<span class="tex-math">G = 1</span>，<span class="tex-math">L = 1</span>，<span class="tex-math">N = 4\cos^2 v</span>，<span class="tex-math">H = \dfrac{1}{2}\left(\dfrac{1}{4\cos^2 v} + 4\cos^2 v\right)</span>，</p>
<p>Gauss 方程： <span class="tex-math tex-display">\text{左边} = -\frac{1}{2\cos v}\big((2\cos v)_{vv}\big) = -\frac{-2\cos v}{2\cos v} = 1,\qquad \text{右边} = 1,\quad \text{成立}.</span> Codazzi 方程：<span class="tex-math">L_v = 0</span>，但 <span class="tex-math tex-display">H E_v = \frac{1}{2}\left(\frac{1}{4\cos^2 v} + 4\cos^2 v\right)(-8\cos v\sin v) \not\equiv 0,</span> 故 Codazzi 方程不成立，不存在曲面。</p>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>【12分】设曲面 <span class="tex-math">S</span> 的主曲率 <span class="tex-math">k_1,k_2</span> 为光滑函数，曲面参数 <span class="tex-math">(u,v)</span> 使得 <span class="tex-math">\bm{r}_u,\bm{r}_v</span> 分别为主曲率 <span class="tex-math">k_1,k_2</span> 对应的主方向。设曲面一点 <span class="tex-math">P_0</span> 处 <span class="tex-math">k_1(P_0)&gt;k_2(P_0)</span>，且 <span class="tex-math">P_0</span> 为 <span class="tex-math">k_1</span> 的局部极大值点，为 <span class="tex-math">k_2</span> 的局部极小值点。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>记曲面 <span class="tex-math">S</span> 的第一，第二基本形式分别为 <span class="tex-math">\mathrm{I}=E\,du\,du+G\,dv\,dv</span>，<span class="tex-math">\mathrm{II}=L\,du\,du+N\,dv\,dv</span>。求解 <span class="tex-math">k_1,k_2</span> 的表达式以及 <span class="tex-math">\dfrac{\partial E}{\partial v}(P_0)</span>，<span class="tex-math">\dfrac{\partial G}{\partial u}(P_0)</span> 的数值。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：<span class="tex-math">P_0</span> 处的 Gauss 曲率 <span class="tex-math">K(P_0)\le 0</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>(1)</strong> 一方面 <span class="tex-math">W\begin{pmatrix}\vec{r}_u \\ \vec{r}_v\end{pmatrix} = \begin{pmatrix} k_1 &amp; 0 \\ 0 &amp; k_2 \end{pmatrix}\begin{pmatrix}\vec{r}_u \\ \vec{r}_v\end{pmatrix}</span>，另一方面 <span class="tex-math tex-display">W\begin{pmatrix}\vec{r}_u \\ \vec{r}_v\end{pmatrix}
= \begin{pmatrix} L &amp; 0 \\ 0 &amp; N \end{pmatrix}\begin{pmatrix} E &amp; 0 \\ 0 &amp; G \end{pmatrix}^{-1}\begin{pmatrix}\vec{r}_u \\ \vec{r}_v\end{pmatrix}
= \begin{pmatrix} \dfrac{L}{E} &amp; 0 \\ 0 &amp; \dfrac{N}{G} \end{pmatrix}\begin{pmatrix}\vec{r}_u \\ \vec{r}_v\end{pmatrix},</span> 故 <span class="tex-math">k_1 = \dfrac{L}{E}</span>，<span class="tex-math">k_2 = \dfrac{N}{G}</span>。</p>
<p>因 <span class="tex-math">P_0</span> 是 <span class="tex-math">k_1</span> 局部极大值点，则 <span class="tex-math">0 = \left(\dfrac{L}{E}\right)_v(P_0) = \dfrac{L_v E - L E_v}{E^2}(P_0) = 0</span>，故 <span class="tex-math tex-display">\begin{equation*}
L_v(P_0) = \frac{L}{E}(P_0) E_v(P_0) = k_1(P_0) E_v(P_0). \tag{1}
\end{equation*}</span> 由 Codazzi 方程， <span class="tex-math tex-display">\begin{equation*}
L_v(P_0) = \frac{1}{2}\big(k_1(P_0) + k_2(P_0)\big) E_v(P_0). \tag{2}
\end{equation*}</span> 结合 (1), (2) 有： <span class="tex-math tex-display">\frac{1}{2}\big(k_1(P_0) - k_2(P_0)\big) E_v(P_0) = 0 \xRightarrow[\,k_1(P_0)&gt;k_2(P_0)\,]{} E_v(P_0) = 0.</span> 因 <span class="tex-math">P_0</span> 是 <span class="tex-math">k_2</span> 的局部极小值点，则 <span class="tex-math">0 = \left(\dfrac{N}{G}\right)_u(P_0) = \dfrac{N_u G - N G_u}{G^2}(P_0) = 0</span>，故 <span class="tex-math tex-display">\begin{equation*}
N_u(P_0) = \frac{N}{G}(P_0) G_u(P_0) = k_2(P_0) G_u(P_0). \tag{3}
\end{equation*}</span> 由 Codazzi 方程： <span class="tex-math tex-display">\begin{equation*}
N_u(P_0) = \frac{1}{2}\big(k_1(P_0) + k_2(P_0)\big) G_u(P_0). \tag{4}
\end{equation*}</span> 结合 (3), (4) 有： <span class="tex-math tex-display">\frac{1}{2}\big(k_2(P_0) - k_1(P_0)\big) G_u(P_0) = 0 \xRightarrow[\,k_1(P_0)&gt;k_2(P_0)\,]{} G_u(P_0) = 0.</span></p>
<p><strong>(2) 证明：</strong>因 <span class="tex-math">P_0</span> 是 <span class="tex-math">k_1</span> 局部极大值点，有： <span class="tex-math tex-display">\begin{equation*}
0 \ge \left(\frac{L}{E}\right)_{vv}(P_0) = \left(\frac{L_v E - L E_v}{E^2}\right)_v(P_0) \xlongequal{E_v(P_0)=0} \frac{L_{vv}E - L E_{vv}}{E^2}(P_0). \tag{5}
\end{equation*}</span> 由 Codazzi 方程 <span class="tex-math">L_v = H E_v</span> 关于 <span class="tex-math">v</span> 求导： <span class="tex-math tex-display">\begin{equation*}
L_{vv}(P_0) = H E_{vv}(P_0). \tag{6}
\end{equation*}</span> 结合 (5), (6) 知：<span class="tex-math">(HE - L)E_{vv}(P_0) \le 0</span>，</p>
<p>因： <span class="tex-math tex-display">(HE - L)(P_0) = E(P_0)\left(H(P_0) - \frac{L}{E}(P_0)\right) = E(P_0)\cdot\frac{1}{2}\big(k_2(P_0) - k_1(P_0)\big) &lt; 0,</span> 有 <span class="tex-math">E_{vv}(P_0) \ge 0</span>。</p>
<p>因 <span class="tex-math">P_0</span> 是 <span class="tex-math">k_2</span> 局部极小值点，有： <span class="tex-math tex-display">\begin{equation*}
0 \le \left(\frac{N}{G}\right)_{uu}(P_0) = \left(\frac{N_u G - N G_u}{G^2}\right)_u(P_0) \xlongequal{G_u(P_0)=0} \frac{N_{uu}G - N G_{uu}}{G^2}(P_0). \tag{7}
\end{equation*}</span> 又由 Codazzi 方程：<span class="tex-math">N_u = H G_u</span> 关于 <span class="tex-math">u</span> 求导： <span class="tex-math tex-display">\begin{equation*}
N_{uu}(P_0) = H G_{uu}(P_0). \tag{8}
\end{equation*}</span> 由 (7), (8) 可知：<span class="tex-math">(HG - N)G_{uu}(P_0) \ge 0</span>。</p>
<p>因 <span class="tex-math tex-display">(HG - N)(P_0) = G(P_0)\left(H(P_0) - \frac{N}{G}(P_0)\right) = G(P_0)\cdot\frac{1}{2}\big(k_1(P_0) - k_2(P_0)\big) &gt; 0,</span> 有 <span class="tex-math">G_{uu}(P_0) \ge 0</span>。</p>
<p>故 <span class="tex-math tex-display">\begin{align*}
K(P_0)
&amp;= -\frac{1}{\sqrt{EG}}\left(\left(\frac{(\sqrt{E})_v}{\sqrt{G}}\right)_v + \left(\frac{(\sqrt{G})_u}{\sqrt{E}}\right)_u\right)(P_0) \\
&amp;= -\frac{1}{\sqrt{EG}}\left(\left(\frac{\frac{1}{2}E_v}{\sqrt{EG}}\right)_v + \left(\frac{\frac{1}{2}G_u}{\sqrt{EG}}\right)_u\right)(P_0) \\
&amp;\xlongequal[\,G_u(P_0)=0\,]{\,E_v(P_0)=0\,} -\frac{1}{\sqrt{EG}}\left(\frac{1}{2}\frac{E_{vv}}{\sqrt{EG}} + \frac{1}{2}\frac{G_{uu}}{\sqrt{EG}}\right)(P_0) \\
&amp;= -\frac{1}{2}\frac{1}{EG}(E_{vv} + G_{uu})(P_0)
\underset{\mathclap{\substack{\uparrow \\[2pt] \text{已证}\; E_{vv}(P_0)\ge 0\;\text{且}\; E(P_0)&gt;0 \\[1pt] G_{uu}(P_0)\ge 0,\; G(P_0)&gt;0}}}{\le} 0.
\end{align*}</span></p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>【10分】判断曲面 <span class="tex-math">\bm{r}(u,v)=(u\cos v,\,u\sin v,\,\log u)</span> 与 <span class="tex-math">\tilde{\bm{r}}(x,y)=(x\cos y,\,x\sin y,\,y)</span> 是否等距，并证明之。</p>
<p><strong>【解答】</strong> 曲面 <span class="tex-math">\vec{r}(u,v)</span>：<span class="tex-math">\vec{r}_u = \left(\cos v, \sin v, \dfrac{1}{u}\right)</span>，<span class="tex-math">\vec{r}_v = (-u\sin v, u\cos v, 0)</span>， <span class="tex-math tex-display">E = \vec{r}_u \cdot \vec{r}_u = 1 + \frac{1}{u^2},\qquad F = \vec{r}_u \cdot \vec{r}_v = 0,\qquad G = \vec{r}_v \cdot \vec{r}_v = u^2,</span> <span class="tex-math tex-display">\mathrm{I} = \left(1 + \frac{1}{u^2}\right)\,\mathrm{d}u^2 + u^2\,\mathrm{d}v^2,</span></p>
<p>Gauss 曲率 <span class="tex-math tex-display">\begin{align*}
K &amp;= -\frac{1}{\sqrt{EG}}\left(\left(\frac{(\sqrt{E})_v}{\sqrt{G}}\right)_v + \left(\frac{(\sqrt{G})_u}{\sqrt{E}}\right)_u\right) \\
  &amp;= -\frac{1}{\sqrt{1+u^2}}\left(\frac{u}{\sqrt{1+u^2}}\right)_u = -\frac{1}{(1+u^2)^2}.
\end{align*}</span></p>
<p>曲面 <span class="tex-math">\tilde{r}(x,y)</span>：<span class="tex-math">\tilde{r}_x = (\cos y, \sin y, 0)</span>，<span class="tex-math">\tilde{r}_y = (-x\sin y, x\cos y, 1)</span>， <span class="tex-math tex-display">\tilde{E} = \tilde{r}_x \cdot \tilde{r}_x = 1,\qquad \tilde{F} = \tilde{r}_x \cdot \tilde{r}_y = 0,\qquad \tilde{G} = \tilde{r}_y \cdot \tilde{r}_y = x^2 + 1,</span> 则 <span class="tex-math">\tilde{\mathrm{I}} = \,\mathrm{d}x^2 + (x^2 + 1)\,\mathrm{d}y^2</span>，</p>
<p>Gauss 曲率 <span class="tex-math tex-display">\begin{align*}
\tilde{K} &amp;= -\frac{1}{\sqrt{\tilde{E}\tilde{G}}}\left(\left(\frac{(\sqrt{\tilde{E}})_y}{\sqrt{\tilde{G}}}\right)_y + \left(\frac{(\sqrt{\tilde{G}})_x}{\sqrt{\tilde{E}}}\right)_x\right) \\
          &amp;= -\frac{1}{\sqrt{1+x^2}}\left(\sqrt{x^2+1}\right)_{xx} = -\frac{1}{(1+x^2)^2}.
\end{align*}</span></p>
<p>若 <span class="tex-math">r(u,v)</span> 和 <span class="tex-math">\tilde{r}(x,y)</span> 等距，由 Gauss 绝妙定理有 <span class="tex-math">K \underset{\mathclap{\substack{\uparrow \\ \text{参数对应}}}}{=} \tilde{K}</span>，故有参数对应：<span class="tex-math">u = x</span>（假设 <span class="tex-math">x &gt; 0</span>），但 <span class="tex-math tex-display">\begin{align*}
\mathrm{I}(u,v) = \left(1 + \frac{1}{u^2}\right)\,\mathrm{d}u^2 + u^2\,\mathrm{d}v^2
&amp;\xlongequal[\,v=f(y)\,]{u=x} \left(1 + \frac{1}{x^2}\right)\,\mathrm{d}x^2 + x^2 f'(y)^2 \,\mathrm{d}y^2 \\
&amp;\neq \,\mathrm{d}x^2 + (1+x^2)\,\mathrm{d}y^2 = \tilde{\mathrm{I}}(x,y),
\end{align*}</span> 矛盾，故曲面 <span class="tex-math">\vec{r}(u,v)</span> 和 <span class="tex-math">\tilde{r}(x,y)</span> 不等距。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>【10分】在单位球面 <span class="tex-math">S^2</span> 上，求在 <span class="tex-math">P_0=\frac{\sqrt{2}}{2}(1,0,1)</span> 处的切向量 <span class="tex-math">v=\frac{\sqrt{2}}{2}(-1,0,1)</span> 沿着曲线 <span class="tex-math">\gamma(t)=\frac{\sqrt{2}}{2}(\cos t,\sin t,1)</span>（<span class="tex-math">t\in[0,2\pi]</span>）平行移动回到 <span class="tex-math">P_0</span> 处的切向量 <span class="tex-math">v'</span>。</p>
<p><strong>【解答】</strong> 设球面 <span class="tex-math">\mathbb{S}^2</span> 参数方程：<span class="tex-math">\vec{r}(u,v) = (\cos u\cos v, \cos u\sin v, \sin u)</span>，<span class="tex-math">u \in \left(-\dfrac{\pi}{2}, \dfrac{\pi}{2}\right)</span>，<span class="tex-math">v \in (0, 2\pi)</span>。</p>
<p>令 <span class="tex-math">u = \dfrac{\pi}{4}</span>，<span class="tex-math">v = t</span> 即有 <span class="tex-math">\mathbb{S}^2</span> 上曲线 <span class="tex-math">\gamma(t) = \dfrac{\sqrt{2}}{2}(\cos t, \sin t, 1)</span>，<span class="tex-math">P_0 = \gamma(0)</span>。</p>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/differential-geometry/2023-fall-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<div class="minipage">
<p><span class="tex-math tex-display">\begin{align*}
\vec{r}_u &amp;= (-\sin u\cos v,\; -\sin u\sin v,\; \cos u), \\
\vec{r}_v &amp;= (-\cos u\sin v,\; \cos u\cos v,\; 0).
\end{align*}</span> 取正交标架 <span class="tex-math tex-display">\begin{align*}
e_1 &amp;= (-\sin u\cos v,\; -\sin u\sin v,\; \cos u), \\
e_2 &amp;= (-\sin v,\; \cos v,\; 0),
\end{align*}</span> 有 <span class="tex-math">\omega_1 = \,\mathrm{d}u</span>，<span class="tex-math">\omega_2 = \cos u\,\mathrm{d}v</span>，</p>
</div>
<p>因 <span class="tex-math tex-display">\begin{cases}
\,\mathrm{d}\omega_1 = \,\mathrm{d}(\,\mathrm{d}u) = 0, \\
\,\mathrm{d}\omega_1 = \omega_{12} \wedge \omega_2,
\end{cases}
\qquad
\begin{cases}
\,\mathrm{d}\omega_2 = \,\mathrm{d}(\cos u\,\mathrm{d}v) = -\sin u\,\mathrm{d}u \wedge \,\mathrm{d}v, \\
\,\mathrm{d}\omega_2 = \omega_{21} \wedge \omega_1 = \omega_1 \wedge \omega_{12} = \,\mathrm{d}u \wedge \omega_{12},
\end{cases}</span> 故 <span class="tex-math">\omega_{12} = -\sin u\,\mathrm{d}v</span>。</p>
<p>限制在曲线 <span class="tex-math">\gamma(t)</span> 上有： <span class="tex-math tex-display">e_1 = \frac{\sqrt{2}}{2}(-\cos t, -\sin t, 1),\qquad e_2 = (-\sin t, \cos t, 0),\qquad \omega_{12} = -\frac{\sqrt{2}}{2}\,\mathrm{d}t.</span> 设 <span class="tex-math">V(t) = f^1(t)e_1 + f^2(t)e_2</span> 是沿 <span class="tex-math">\gamma(t)</span> 的 <span class="tex-math">\mathbb{S}^2</span> 上的向量场，沿 <span class="tex-math">\gamma(t)</span> 平行移动，满足 <span class="tex-math">V(0) = v = \dfrac{\sqrt{2}}{2}(-1,0,1) = e_1</span>，即 <span class="tex-math">f^1(0) = 1</span>，<span class="tex-math">f^2(0) = 0</span>。</p>
<p>故 <span class="tex-math tex-display">\begin{align*}
0 = \frac{D V(t)}{\,\mathrm{d}t}
&amp;= \frac{\,\mathrm{d}f^1(t)}{\,\mathrm{d}t}e_1 + f^1(t)\frac{D e_1}{\,\mathrm{d}t} + \frac{\,\mathrm{d}f^2(t)}{\,\mathrm{d}t}e_2 + f^2(t)\frac{D e_2}{\,\mathrm{d}t} \\
&amp;= \frac{\,\mathrm{d}f^1(t)}{\,\mathrm{d}t}e_1 + f^1(t)\frac{\omega_{12}}{\,\mathrm{d}t}e_2 + \frac{\,\mathrm{d}f^2(t)}{\,\mathrm{d}t}e_2 + f^2(t)\frac{\omega_{21}}{\,\mathrm{d}t}e_1 \\
&amp;= \left(\frac{\,\mathrm{d}f^1(t)}{\,\mathrm{d}t} + \frac{\sqrt{2}}{2}f^2(t)\right)e_1 + \left(\frac{\,\mathrm{d}f^2(t)}{\,\mathrm{d}t} - \frac{\sqrt{2}}{2}f^1(t)\right)e_2
\end{align*}</span> <span class="tex-math">\Longleftrightarrow</span> 常微分方程组 <span class="tex-math tex-display">\begin{cases}
\dfrac{\,\mathrm{d}f^1(t)}{\,\mathrm{d}t} + \dfrac{\sqrt{2}}{2}f^2(t) = 0, \\[8pt]
\dfrac{\,\mathrm{d}f^2(t)}{\,\mathrm{d}t} - \dfrac{\sqrt{2}}{2}f^1(t) = 0, \\[6pt]
f^1(0) = 1,\quad f^2(0) = 0,
\end{cases}
\qquad \text{解得}\quad
\begin{aligned}
f^1(t) &amp;= \cos\left(\frac{\sqrt{2}}{2}t\right), \\[4pt]
f^2(t) &amp;= \sin\left(\frac{\sqrt{2}}{2}t\right).
\end{aligned}</span> 故 <span class="tex-math">V(t) = \cos\left(\dfrac{\sqrt{2}}{2}t\right)e_1 + \sin\left(\dfrac{\sqrt{2}}{2}t\right)e_2</span>，则 <span class="tex-math tex-display">\begin{align*}
v' = V(2\pi)
&amp;= \cos(\sqrt{2}\pi)\frac{\sqrt{2}}{2}(-1,0,1) + \sin(\sqrt{2}\pi)(0,1,0) \\
&amp;= \left(-\frac{\sqrt{2}}{2}\cos(\sqrt{2}\pi),\; \sin(\sqrt{2}\pi),\; \frac{\sqrt{2}}{2}\cos(\sqrt{2}\pi)\right).
\end{align*}</span></p>
<p><strong>另法：</strong>设 <span class="tex-math">\beta(t)</span> 是和 <span class="tex-math">e_1</span> 的夹角，则可设 <span class="tex-math">V(t) = \cos\beta(t)\, e_1 + \sin\beta(t)\, e_2</span>（<span class="tex-math">V(0) = v = e_1</span>）。</p>
<p>由 <span class="tex-math">V(t)</span> 沿 <span class="tex-math">\gamma(t)</span> 平行移动有： <span class="tex-math tex-display">\begin{align*}
0 = \frac{D V(t)}{\,\mathrm{d}t}
&amp;= -\sin\beta(t)\frac{\,\mathrm{d}\beta}{\,\mathrm{d}t}e_1 + \cos\beta(t)\frac{\omega_{12}}{\,\mathrm{d}t}e_2 \\
&amp;\quad + \cos\beta(t)\frac{\,\mathrm{d}\beta}{\,\mathrm{d}t}e_2 + \sin\beta(t)\frac{\omega_{21}}{\,\mathrm{d}t}e_1 \\
&amp;= -\sin\beta(t)\left(\frac{\,\mathrm{d}\beta}{\,\mathrm{d}t} + \frac{\omega_{12}}{\,\mathrm{d}t}\right)e_1 + \cos\beta(t)\left(\frac{\,\mathrm{d}\beta}{\,\mathrm{d}t} + \frac{\omega_{12}}{\,\mathrm{d}t}\right)e_2,
\end{align*}</span> 则 <span class="tex-math tex-display">\frac{\,\mathrm{d}\beta}{\,\mathrm{d}t} + \frac{\omega_{12}}{\,\mathrm{d}t} = \left\langle \frac{D V(t)}{\,\mathrm{d}t},\; -\sin\beta(t)\, e_1 + \cos\beta(t)\, e_2\right\rangle = 0,</span> 故 <span class="tex-math tex-display">\,\mathrm{d}\beta = -\omega_{12} = \frac{\sqrt{2}}{2}\,\mathrm{d}t \implies \beta(2\pi) = \int_0^{2\pi} \frac{\sqrt{2}}{2}\,\mathrm{d}t + \underbrace{\beta(0)}_{=\,0} = \sqrt{2}\pi.</span> 故 <span class="tex-math tex-display">\begin{align*}
v' &amp;= \cos(\sqrt{2}\pi)e_1(2\pi) + \sin(\sqrt{2}\pi)e_2(2\pi) \\
   &amp;= \left(-\frac{\sqrt{2}}{2}\cos(\sqrt{2}\pi),\; \sin(\sqrt{2}\pi),\; \frac{\sqrt{2}}{2}\cos(\sqrt{2}\pi)\right).
\end{align*}</span></p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>【10分】求曲面 <span class="tex-math">\bm{r}(u,v)=(u\cos v,\,u\sin v,\,v)</span> 上的测地线。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\vec{r}_u &amp;= (\cos v, \sin v, 0), &amp; E &amp;= \vec{r}_u \cdot \vec{r}_u = 1,\qquad F = \vec{r}_u \cdot \vec{r}_v = 0, \\
\vec{r}_v &amp;= (-u\sin v, u\cos v, 1), &amp; G &amp;= \vec{r}_v \cdot \vec{r}_v = u^2 + 1.
\end{align*}</span> 设 <span class="tex-math">\vec{\gamma}(s) = \vec{r}(u(s), v(s))</span> 是 <span class="tex-math">\vec{r}(u,v)</span> 中的测地线，<span class="tex-math">s</span> 是弧长参数，<span class="tex-math">\theta</span> 是切向量 <span class="tex-math">\dfrac{\,\mathrm{d}\vec{\gamma}(s)}{\,\mathrm{d}s}</span> 和 <span class="tex-math">e_1 = \vec{r}_u</span> 的夹角，则由 Liouville 公式： <span class="tex-math tex-display">\begin{align*}
&amp;\frac{\,\mathrm{d}\theta}{\,\mathrm{d}s} = \frac{1}{2}\frac{1}{\sqrt{G}}\frac{\partial\ln E}{\partial v}\cos\theta - \frac{1}{2\sqrt{E}}\frac{\partial\ln G}{\partial u}\sin\theta = -\frac{1}{2}\frac{2u}{u^2+1}\sin\theta = -\frac{u}{u^2+1}\sin\theta, \quad \cnum{1} \\[4pt]
&amp;\begin{cases}
\dfrac{\,\mathrm{d}u}{\,\mathrm{d}s} = \dfrac{1}{\sqrt{E}}\cos\theta = \cos\theta, &amp; \cnum{2} \\[8pt]
\dfrac{\,\mathrm{d}v}{\,\mathrm{d}s} = \dfrac{1}{\sqrt{G}}\sin\theta = \dfrac{1}{\sqrt{u^2+1}}\sin\theta. &amp; \cnum{3}
\end{cases}
\end{align*}</span> <span class="tex-math tex-display">\begin{align*}
\frac{\cnum{1}}{\cnum{2}}
&amp;\implies \frac{\,\mathrm{d}\theta}{\,\mathrm{d}u} = -\frac{u}{u^2+1}\frac{\sin\theta}{\cos\theta}
 \implies \frac{\cos\theta}{\sin\theta}\,\mathrm{d}\theta = -\frac{u}{u^2+1}\,\mathrm{d}u \\
&amp;\implies \int \frac{\,\mathrm{d}(\sin\theta)}{\sin\theta} = -\frac{1}{2}\int \frac{\,\mathrm{d}(u^2+1)}{u^2+1}
 \implies \ln|\sin\theta| + \frac{1}{2}\ln(u^2+1) = \tilde{C},
\end{align*}</span> 从而：<span class="tex-math">\sin\theta \cdot \sqrt{u^2+1} = C</span>（常数）。</p>
<p>则 <span class="tex-math tex-display">\cos\theta = \sqrt{1 - \sin^2\theta} = \sqrt{1 - \left(\frac{C}{\sqrt{u^2+1}}\right)^2} = \frac{\sqrt{u^2+1-C^2}}{\sqrt{u^2+1}}.</span> 故 <span class="tex-math tex-display">\frac{\cnum{2}}{\cnum{3}} \implies \frac{\,\mathrm{d}u}{\,\mathrm{d}v} = \sqrt{u^2+1}\frac{\cos\theta}{\sin\theta} = \frac{\sqrt{u^2+1}\sqrt{u^2+1-C^2}}{C},</span> 即 <span class="tex-math tex-display">\frac{\,\mathrm{d}u}{\sqrt{u^2+1}\cdot\sqrt{u^2+1-C^2}} = \frac{1}{C}\,\mathrm{d}v,</span> 故 <span class="tex-math tex-display">v = C\int \frac{\,\mathrm{d}u}{\sqrt{u^2+1}\cdot\sqrt{u^2+1-C^2}} + \tilde{\tilde{C}}.</span></p>
</dd>
<dt><span>八、</span></dt>
<dd>
<p>【10分】已知 <span class="tex-math">\gamma(s)</span> 是 <span class="tex-math">R^3</span> 中以弧长为参数的光滑闭曲线，曲率 <span class="tex-math">k(s)&gt;0</span>。若其主法向量在单位球面上轨迹是简单闭曲线，并把球面分成两部分。求：这两部分的面积比。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">\{\gamma(s); \vec{t}(s), \vec{n}(s), \vec{b}(s)\}</span> 是 <span class="tex-math">\gamma(s)</span> 的 Frenet 标架，设 <span class="tex-math">\rho</span> 是主法向量 <span class="tex-math">\vec{n}(s)</span> 的弧长参数，因 <span class="tex-math">\dfrac{\,\mathrm{d}}{\,\mathrm{d}s}\vec{n}(s) = -k(s)\vec{t}(s) + \tau(s)\vec{b}(s)</span>，则 <span class="tex-math">|\dot{\vec{n}}(s)|^2 = k^2(s) + \tau^2(s)</span>，于是 <span class="tex-math">\dfrac{\,\mathrm{d}\rho}{\,\mathrm{d}s} = \sqrt{k^2 + \tau^2}</span>。</p>
<p>考虑 <span class="tex-math">\vec{n}(s)</span> 在 <span class="tex-math">\mathbb{S}^2</span> 上围成的区域 <span class="tex-math">D</span>，注意到 <span class="tex-math">\mathbb{S}^2</span> 的 Gauss 曲率 <span class="tex-math">K=1</span>，记 <span class="tex-math">k_g</span> 是 <span class="tex-math">\vec{n}(s)</span> 在 <span class="tex-math">\mathbb{S}^2</span> 上曲线的测地曲率，则由 Gauss–Bonnet 公式： <span class="tex-math tex-display">\iint_D 1\,\mathrm{d}A + \int_{\partial D} k_g \,\mathrm{d}\rho = 2\pi.</span> 下面计算 <span class="tex-math">\vec{n}(s)</span> 的测地曲率 <span class="tex-math tex-display">\begin{align*}
k_g &amp;= \left\langle -\frac{\,\mathrm{d}^2\vec{n}}{\,\mathrm{d}\rho^2},\; \underbrace{\vec{n}(\rho)}_{\mathclap{\substack{\uparrow \\[1pt] \text{球面}\;\mathbb{S}^2\;\text{在}\;\mathbb{R}^3\;\text{中单位法向量}}}} \wedge \frac{\,\mathrm{d}\vec{n}}{\,\mathrm{d}\rho}\right\rangle \\
    &amp;= \left(\vec{n}(\rho),\; \frac{\,\mathrm{d}\vec{n}}{\,\mathrm{d}\rho},\; \frac{\,\mathrm{d}^2\vec{n}}{\,\mathrm{d}\rho^2}\right).
\end{align*}</span> 注意到： <span class="tex-math tex-display">\frac{\,\mathrm{d}\vec{n}}{\,\mathrm{d}\rho} = \frac{\,\mathrm{d}\vec{n}}{\,\mathrm{d}s}\frac{\,\mathrm{d}s}{\,\mathrm{d}\rho},\qquad
\frac{\,\mathrm{d}^2\vec{n}}{\,\mathrm{d}\rho^2} = \frac{\,\mathrm{d}^2\vec{n}}{\,\mathrm{d}s^2}\left(\frac{\,\mathrm{d}s}{\,\mathrm{d}\rho}\right)^2 + \frac{\,\mathrm{d}\vec{n}}{\,\mathrm{d}s}\frac{\,\mathrm{d}^2 s}{\,\mathrm{d}\rho^2},</span> 则 <span class="tex-math tex-display">k_g = \left(\vec{n}(\rho),\; \frac{\,\mathrm{d}\vec{n}}{\,\mathrm{d}s},\; \frac{\,\mathrm{d}^2\vec{n}}{\,\mathrm{d}s^2}\right)\left(\frac{\,\mathrm{d}s}{\,\mathrm{d}\rho}\right)^3.</span> 由 Frenet 公式 <span class="tex-math">\dfrac{\,\mathrm{d}\vec{n}}{\,\mathrm{d}s} = -k\vec{t} + \tau\vec{b} \implies \dfrac{\,\mathrm{d}^2\vec{n}}{\,\mathrm{d}s^2} = -\dot{k}\vec{t} - k\tau\vec{n} + \dot{\tau}\vec{b} - \tau^2\vec{n} = -\dot{k} - (k\tau + \tau^2)\vec{n} + \dot{\tau}\vec{b}</span>，</p>
<p>故 <span class="tex-math tex-display">\left(\vec{n},\; \frac{\,\mathrm{d}\vec{n}}{\,\mathrm{d}s},\; \frac{\,\mathrm{d}^2\vec{n}}{\,\mathrm{d}s^2}\right)
= \begin{vmatrix}
0 &amp; 1 &amp; 0 \\
-k &amp; 0 &amp; \tau \\
-\dot{k} &amp; -(k\tau+\tau^2) &amp; \dot{\tau}
\end{vmatrix}
= k\dot{\tau} - \tau\dot{k}.</span> 进而： <span class="tex-math tex-display">k_g = (k\dot{\tau} - \tau\dot{k})\frac{1}{k^2+\tau^2}\left(\frac{\,\mathrm{d}s}{\,\mathrm{d}\rho}\right) = \frac{\,\mathrm{d}}{\,\mathrm{d}s}\left(\arctan\left(\frac{\tau}{k}\right)\right)\frac{\,\mathrm{d}s}{\,\mathrm{d}\rho}</span></p>
<p><span class="tex-math tex-display">\implies \int_{\partial D} k_g \,\mathrm{d}\rho = \int_{\partial D} \,\mathrm{d}\left(\arctan\left(\frac{\tau}{k}\right)\right)
\underset{\mathclap{\substack{\uparrow \\[1pt] \text{Stokes 公式}\;\partial(\partial D)=\varnothing}}}{=} 0.</span> 故 <span class="tex-math">\operatorname{Area}(D) = 2\pi = \dfrac{1}{2}\operatorname{Area}(\mathbb{S}^2)</span>（<span class="tex-math">\operatorname{Area}(\mathbb{S}^2) = 4\pi</span>）。</p>
<p>故球面二部分面积比为 <span class="tex-math">1:1</span>。</p>
</dd>
</dl>
<p><strong>参考公式：</strong></p>
<p>(1) 正交参数系 Gauss 方程 <span class="tex-math tex-display">-\frac{1}{\sqrt{EG}}\left\{\left(\frac{(\sqrt{E})_v}{\sqrt{G}}\right)_v+\left(\frac{(\sqrt{G})_u}{\sqrt{E}}\right)_u\right\}=\frac{LN-M^2}{EG}.</span></p>
<p>(2) 正交参数系 Codazzi 方程 <span class="tex-math tex-display">\begin{cases}
\left(\dfrac{L}{\sqrt{E}}\right)_v-\left(\dfrac{M}{\sqrt{E}}\right)_u-N\dfrac{(\sqrt{E})_v}{G}-M\dfrac{(\sqrt{G})_u}{\sqrt{EG}}=0,\\[2.2ex]
\left(\dfrac{N}{\sqrt{G}}\right)_u-\left(\dfrac{M}{\sqrt{G}}\right)_v-L\dfrac{(\sqrt{G})_u}{E}-M\dfrac{(\sqrt{E})_v}{\sqrt{EG}}=0.
\end{cases}</span></p>
</div>
