---
title: "2018 年秋季学期微分几何期末试卷"
---

# 2018 年秋季学期微分几何期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/pdf/2018-fall-final.pdf) · [⬇️ 下载 PDF（57 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/differential-geometry/pdf/2018-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/latex/2018-fall-final/2018-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/raw/2018-fall-final.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">a &gt; 0, b \ne 0</span> 为常数。考查曲面片 <span class="tex-math tex-display">\begin{align*}
  r = r(u,v) &amp;= (a\cos u,\, a\sin u,\, bv), \\
  &amp;\qquad 0 &lt; u &lt; 2\pi,\; -\infty &lt; v &lt; +\infty,
\end{align*}</span> 上的曲线 <span class="tex-math tex-display">\gamma(t) = (a\cos t,\, a\sin t,\, bt),\quad 0 &lt; t &lt; 2\pi.</span></p>
<p>(1) 求曲线 <span class="tex-math">\gamma</span> 的曲率和挠率。</p>
<p>(2) 设 <span class="tex-math">t_0 \in (0, 2\pi)</span>. 求曲面在 <span class="tex-math">\gamma(t_0)</span> 处沿切向量 <span class="tex-math">\gamma'(t_0)</span> 的法曲率。</p>
<p>(3) 判断曲线 <span class="tex-math">\gamma</span> 是否为曲面上的测地线并说明理由。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">M</span> 是 <span class="tex-math">\bm{E}^3</span> 中的一正则曲面片，可以参数化为 <span class="tex-math tex-display">\begin{align*}
  r = r(u,v) &amp;= (a\cosh v \cos u,\, a\cosh v \sin u,\, av), \\
  &amp;\qquad 0 &lt; u &lt; 2\pi,\; -\infty &lt; v &lt; +\infty,
\end{align*}</span> 这里 <span class="tex-math">a &gt; 0</span> 为常数。</p>
<p>(1) 证明： <span class="tex-math tex-display">e_1 := \frac{r_u}{a\cosh v},\quad e_2 := \frac{r_v}{a\cosh v}</span> 和 <span class="tex-math">e_3 := e_1 \wedge e_2</span> 给出 <span class="tex-math">M</span> 的一个正交活动标架。</p>
<p>(2) 记上述正交活动标架的运动方程为： <span class="tex-math tex-display">\begin{align*}
  dr &amp;= \omega_1 e_1 + \omega_2 e_2, \\
  de_i &amp;= \sum_{j=1}^{3} \omega_{ij} e_j,\quad i = 1, 2, 3.
\end{align*}</span> 求微分一形式 <span class="tex-math">\omega_1, \omega_2</span> 和 <span class="tex-math">\omega_{12}</span>.（表为 <span class="tex-math">du, dv</span> 的线性组合。）</p>
<p>(3) 利用 (2) 的结果，计算 <span class="tex-math">M</span> 的高斯曲率。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（15 分）在球面 <span class="tex-math">r = r(u,v) = (a\cos u \cos v,\, a\cos u \sin v,\, a\sin u)</span>，<span class="tex-math">-\pi/2 &lt; u &lt; \pi/2</span>，<span class="tex-math">0 \le v \le 2\pi</span> 上，考虑纬圆 <span class="tex-math">C(v) := r(u_0, v)</span>，<span class="tex-math">0 \le v \le 2\pi</span>，这里 <span class="tex-math">u_0 \in (0, \pi/2)</span>. 计算沿曲线 <span class="tex-math">C</span> 其测地曲率 <span class="tex-math">k_g</span> 的积分 <span class="tex-math">\oint_C k_g\,ds</span>.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（15 分）证明：</p>
<p>(1) 任意极小曲面必有高斯曲率 <span class="tex-math">K \le 0</span>.</p>
<p>(2) 高斯曲率 <span class="tex-math">K \equiv 0</span> 的连通极小曲面必为平面的一部分。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（30 分）设 <span class="tex-math">M</span> 是 <span class="tex-math">\bm{E}^3</span> 中的一正则曲面片，可以参数化为 <span class="tex-math">r = r(u,v)</span>. 则 <span class="tex-math">\{r_u, r_v, n\}</span> 为其自然标架场，这里 <span class="tex-math">n</span> 为单位法向量场。对任意一点 <span class="tex-math">p \in M</span>，记 <span class="tex-math tex-display">\mathcal{W} : T_p M \to T_p M</span> 为 Weingarten 变换。</p>
<p>(1) 给出 <span class="tex-math">\mathcal{W}(r_u)</span> 和 <span class="tex-math">\mathcal{W}(r_v)</span> 的值。</p>
<p>(2) 求变换 <span class="tex-math">\mathcal{W}</span> 在 <span class="tex-math">T_p M</span> 的基 <span class="tex-math">\{r_u, r_v\}</span> 下的矩阵表示。（给出计算过程。）</p>
<p>(3) 证明下式成立： <span class="tex-math tex-display">\frac{D}{dv}\frac{D}{du} r_u - \frac{D}{du}\frac{D}{dv} r_u = K \cdot |r_u \wedge r_v| \cdot \mathcal{R}_{\frac{\pi}{2}}(r_u),</span> 这里 <span class="tex-math">\frac{D}{du}, \frac{D}{dv}</span> 是求协变导数，<span class="tex-math">K</span> 是高斯曲率，<span class="tex-math">\mathcal{R}_{\frac{\pi}{2}}(r_u)</span> 是将 <span class="tex-math">r_u</span> 逆时针旋转 <span class="tex-math">\frac{\pi}{2}</span> 所得的向量，也即 <span class="tex-math tex-display">\mathcal{R}_{\frac{\pi}{2}}(r_u) = |r_u| \cdot \frac{(r_v)^\perp}{|(r_v)^\perp|},</span> 其中 <span class="tex-math">(r_v)^\perp := r_v - \left\langle r_v,\, \frac{r_u}{|r_u|} \right\rangle \cdot \frac{r_u}{|r_u|}</span>.</p>
</dd>
</dl>
</div>
