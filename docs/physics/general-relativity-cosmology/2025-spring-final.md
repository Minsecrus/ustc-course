---
title: "2025 年春季学期广义相对论与宇宙学期末试卷"
---

# 2025 年春季学期广义相对论与宇宙学期末试卷

<div class="exam-links">

[下载 PDF（90 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/general-relativity-cosmology/pdf/2025-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/general-relativity-cosmology/latex/2025-spring-final/2025-spring-final.tex)

</div>

## 参考公式

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>Christoffel 符号：<span class="tex-math">\Gamma^{\lambda}{}_{\mu\nu} = \dfrac{g^{\lambda\rho}}{2}(\partial_{\mu} g_{\rho\nu} + \partial_{\nu} g_{\mu\rho} - \partial_{\rho} g_{\mu\nu})</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>协变微分：<span class="tex-math">\nabla_{\mu} Y^{\nu} = \partial_{\mu} Y^{\nu} + \Gamma^{\nu}{}_{\mu\lambda} Y^{\lambda}</span>，<span class="tex-math">\nabla_{\mu} \omega_{\nu} = \partial_{\mu} \omega_{\nu} - \Gamma^{\lambda}{}_{\mu\nu} \omega_{\lambda}</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>测地线方程：<span class="tex-math">\dfrac{\mathrm{d}^2 x^{\mu}}{\mathrm{d}\tau^2} + \Gamma^{\mu}{}_{\nu\rho} \dfrac{\mathrm{d}x^{\nu}}{\mathrm{d}\tau} \dfrac{\mathrm{d}x^{\rho}}{\mathrm{d}\tau} = 0</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>Schwarzschild 度规：<span class="tex-math">\mathrm{d}s^2 = -\left(1 - \dfrac{2GM}{r}\right)\mathrm{d}t^2 + \left(1 - \dfrac{2GM}{r}\right)^{-1}\mathrm{d}r^2 + r^2\mathrm{d}\Omega_2^2</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>静态时空的 de Sitter 度规：<span class="tex-math">\mathrm{d}s^2 = -\left(1 - \dfrac{r^2}{R^2}\right)\mathrm{d}t^2 + \left(1 - \dfrac{r^2}{R^2}\right)^{-1}\mathrm{d}r^2 + r^2\mathrm{d}\Omega_2^2</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>Reissner-Nordström 度规： <span class="tex-math tex-display">\mathrm{d}s^2 = -\left(1 - \frac{2GM}{r} + \frac{Q^2 + P^2}{r^2}\right)\mathrm{d}t^2 + \left(1 - \frac{2GM}{r} + \frac{Q^2 + P^2}{r^2}\right)^{-1}\mathrm{d}r^2 + r^2\mathrm{d}\Omega_2^2.</span> <span class="exam-errata">（勘误：与下一条视界公式及第 4(2) 题不一致：此处电荷项疑应为 <span class="tex-math">\frac{G(Q^2 + P^2)}{r^2}</span>；若保持此处度规不变，则视界公式应为 <span class="tex-math">r_\pm = GM \pm \sqrt{(GM)^2 - (Q^2 + P^2)}</span>，对应亚极端条件 <span class="tex-math">(GM)^2 &gt; Q^2 + P^2</span>）</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>亚极端（<span class="tex-math">GM^2 &gt; Q^2 + P^2</span>）下的 Reissner-Nordström 黑洞的事件视界：<br />
<span class="tex-math">r_{\pm} = GM \pm \sqrt{(GM)^2 - G(Q^2 + P^2)}</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>弯曲宇宙的 FRW 度规：<span class="tex-math">\mathrm{d}s^2 = -\mathrm{d}t^2 + a^2(t)\left[\dfrac{\mathrm{d}r^2}{1 - \kappa r^2} + r^2\mathrm{d}\Omega^2\right]</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>Friedmann 方程：<span class="tex-math">H^2 + \dfrac{\kappa}{a^2} = \dfrac{8\pi G}{3}\rho</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>物质组分占比：<span class="tex-math">\Omega_i = \dfrac{\rho_i}{\rho_{\mathrm{cr}}} = \dfrac{8\pi G}{3H^2}\rho_i</span>，其中 <span class="tex-math">\rho_{\mathrm{cr}} = \dfrac{3H^2}{8\pi G}</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>时空弯曲等效能量密度：<span class="tex-math">\rho_{\kappa} = -\dfrac{3\kappa}{8\pi G a^2}</span>，时空弯曲组分：<span class="tex-math">\Omega_{\kappa} = -\dfrac{\kappa}{a^2}</span>。<span class="exam-errata">（勘误：分母漏写 <span class="tex-math">H^2</span>，由 <span class="tex-math">\Omega_{\kappa} = \rho_{\kappa}/\rho_{\mathrm{cr}}</span> 应为 <span class="tex-math">\Omega_{\kappa} = -\frac{\kappa}{a^2 H^2}</span>）</span></p>
</dd>
</dl>
</div>

## 一、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>考虑度规 <span class="tex-math">g_{\mu\nu}</span> 的一个共形 Killing 矢量 <span class="tex-math">K</span>，满足：<span class="tex-math">\nabla_{\mu} K_{\nu} + \nabla_{\nu} K_{\mu} = \phi(x) g_{\mu\nu}</span>，其中 <span class="tex-math">\phi(x)</span> 是一个标量函数。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>利用测地线方程证明，沿类光测地线存在守恒量；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>考虑共形变换 <span class="tex-math">\tilde{g}_{\mu\nu} = \Omega^2(x) g_{\mu\nu}</span>，证明 <span class="tex-math">K</span> 也是 <span class="tex-math">\tilde{g}_{\mu\nu}</span> 的一个共形 Killing 矢量，其中 <span class="tex-math">\Omega(x)</span> 是一个正定的标量场。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>对于 Schwarzschild 度规，考虑坐标变换 <span class="tex-math">\mathrm{d}T = \mathrm{d}t + F(r)\mathrm{d}r</span>，其中 <span class="tex-math">F(r)</span> 是关于径向坐标 <span class="tex-math">r</span> 的标量函数。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>若变换后的坐标 <span class="tex-math">(T, r, \theta, \phi)</span> 在 <span class="tex-math">T = \text{const.}</span> 时是平直空间，求标量函数 <span class="tex-math">F(r)</span> 的具体形式。（这样的度规被称为 Painlevé-Gullstrand 度规。）</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>在 Painlevé-Gullstrand 度规中，<span class="tex-math">r = 2GM</span> 处是否是奇异的？请说明理由。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>引力波方程的推迟格林函数给出引力波满足： <span class="tex-math tex-display">\bar{h}_{\mu\nu}(t, \bm{x}) = 4G \int_V \mathrm{d}^3 y \, \frac{T_{\mu\nu}(t_{\mathrm{r}}, \bm{y})}{|\bm{x} - \bm{y}|}.</span> 其中推迟时间 <span class="tex-math">t_{\mathrm{r}} = t - |\bm{x} - \bm{y}|</span>，<span class="tex-math">V</span> 为有物质分布的范围。现在考虑线性引力场且物质源很远的情况，即 <span class="tex-math">r = |\bm{x}| \gg |\bm{y}|</span>，<span class="tex-math">|\bm{x} - \bm{y}| \approx r</span>。试证明引力波可以写为： <span class="tex-math tex-display">\bar{h}_{ij} = \frac{2G}{r} \frac{\mathrm{d}^2 I_{ij}}{\mathrm{d}t^2}.</span> 并写出物质四极矩 <span class="tex-math">I_{ij}</span> 的具体形式。</p>
<p>提示，你可以考虑如下等式和线性引力场近似下能-动量张量守恒 <span class="tex-math">\partial_{\mu} T^{\mu\nu} = 0</span> 等方程。 <span class="tex-math tex-display">\begin{align*}
  \int_V \mathrm{d}^3 y \, T^{ij}(t_{\mathrm{r}}, \bm{y})
  &amp;= \frac{1}{2} \int_V \partial_k (y^i T^{kj} + y^j T^{ik})
   - \frac{1}{2} \int_V \mathrm{d}^3 y \, (y^i \partial_k T^{kj} + y^j \partial_k T^{ik}) \\
  &amp;= -\frac{1}{2} \int_V \mathrm{d}^3 y \, (y^i \partial_k T^{kj} + y^j \partial_k T^{ik}).
\end{align*}</span> <span class="exam-errata">（勘误：上式第二个积分漏写积分微元 <span class="tex-math">\mathrm{d}^3 y</span>）</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>静态时空的 de Sitter 度规中，当 <span class="tex-math">r, \theta, \phi</span> 均为常数时的世界线是否为测地线？</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>考虑亚极端（<span class="tex-math">GM^2 &gt; Q^2 + P^2</span>）下的 Reissner-Nordström 黑洞，试证明光子在黑洞中径向运动方程满足 <span class="tex-math">\dfrac{\mathrm{d}t}{\mathrm{d}r} = \pm \dfrac{r^2}{(r - r_+)(r - r_-)}</span>，并求出此积分。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>考虑非平直宇宙空间，已知各组分能量密度随标度因子 <span class="tex-math">a</span> 的演化关系为 <span class="tex-math">\rho_{\mathrm{m}} \propto a^{-3}</span>，<span class="tex-math">\rho_{\mathrm{r}} \propto a^{-4}</span>，<span class="tex-math">\rho_{\Lambda} \propto a^0</span>，<span class="tex-math">\rho_{\kappa} \propto a^{-2}</span>，分别对应物质、辐射、宇宙学常数和时空弯曲等效能量密度。试证明各组分占比 <span class="tex-math">\Omega_i</span> 满足： <span class="tex-math tex-display">\Omega_{\kappa}(z) = \frac{\Omega_{\kappa 0}}{\Omega_{\mathrm{m}0}(1+z) + \Omega_{\mathrm{r}0}(1+z)^2 + \Omega_{\Lambda 0}(1+z)^{-2} + \Omega_{\kappa 0}}.</span> 其中 <span class="tex-math">z</span> 为宇宙学红移，下标物理量在现在的值。<span class="exam-note">（注：原句如此，意指下标 <span class="tex-math">0</span> 表示物理量在现在的值）</span></p>
</dd>
</dl>
</div>
