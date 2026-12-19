---
title: "2025 年春季学期广义相对论与宇宙学期中试卷"
---

# 2025 年春季学期广义相对论与宇宙学期中试卷

<div class="exam-links">

[下载 PDF（65 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/general-relativity-cosmology/pdf/2025-spring-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/general-relativity-cosmology/latex/2025-spring-midterm/2025-spring-midterm.tex)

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
<p>Riemann 曲率张量：<span class="tex-math">R^{\rho}{}_{\sigma\mu\nu} = \partial_{\mu} \Gamma^{\rho}{}_{\nu\sigma} - \partial_{\nu} \Gamma^{\rho}{}_{\mu\sigma} + \Gamma^{\lambda}{}_{\nu\sigma}\Gamma^{\rho}{}_{\mu\lambda} - \Gamma^{\lambda}{}_{\mu\sigma}\Gamma^{\rho}{}_{\nu\lambda}</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>Ricci 张量：<span class="tex-math">R_{\sigma\nu} = R^{\rho}{}_{\mu\rho\nu} = \partial_{\rho} \Gamma^{\rho}{}_{\nu\mu} - \partial_{\nu} \Gamma^{\rho}{}_{\rho\mu} + \Gamma^{\sigma}{}_{\nu\mu}\Gamma^{\rho}{}_{\rho\sigma} - \Gamma^{\sigma}{}_{\rho\mu}\Gamma^{\rho}{}_{\nu\sigma}</span>；<span class="exam-errata">（勘误：左侧下标 <span class="tex-math">\sigma</span> 应为 <span class="tex-math">\mu</span>，即 <span class="tex-math">R_{\mu\nu} = R^{\rho}{}_{\mu\rho\nu}</span>）</span><br />
Ricci 标量：<span class="tex-math">R = R_{\mu\nu} g^{\mu\nu}</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>张量的联络：<span class="tex-math">\nabla_{\rho} T^{\mu_1\cdots\mu_p}{}_{\nu_1\cdots\nu_p} = \partial_{\rho} T^{\mu_1\cdots\mu_p}{}_{\nu_1\cdots\nu_p} + \Gamma^{\mu_1}{}_{\rho\lambda} T^{\lambda\cdots\mu_p}{}_{\nu_1\cdots\nu_p} + \cdots - \Gamma^{\lambda}{}_{\rho\nu_1} T^{\mu_1\cdots\mu_p}{}_{\lambda\cdots\nu_p} - \cdots</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>爱因斯坦场方程：<span class="tex-math">G_{\mu\nu} = R_{\mu\nu} - \dfrac{1}{2} R g_{\mu\nu} = 8\pi G T_{\mu\nu}</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>能-动量张量：<span class="tex-math">T_{\mu\nu} = -\dfrac{2}{\sqrt{-g}} \dfrac{\delta S_M}{\delta g^{\mu\nu}}</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>Killing 矢量场定义及性质：<span class="tex-math">\nabla_{\mu} K_{\nu} + \nabla_{\nu} K_{\mu} = 0</span>，<span class="tex-math">\nabla^{\rho} \nabla_{\rho} K_{\mu} = -R_{\mu}{}^{\sigma} K_{\sigma}</span>，<span class="tex-math">\nabla_{\mu} \nabla_{\rho} K^{\mu} = R_{\mu\rho} K^{\mu}</span>，<span class="tex-math">K^{\mu} \nabla_{\mu} R = 0</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>可能用到的结果：<span class="tex-math">\delta \sqrt{-g} = -\dfrac{\sqrt{-g}}{2} g_{\mu\nu} \delta g^{\mu\nu}</span>，<span class="tex-math">\Gamma^{\rho}{}_{\rho\mu} = \dfrac{1}{\sqrt{-g}} \partial_{\mu} \sqrt{-g}</span>。</p>
</dd>
</dl>
</div>

## 一、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>牛顿力学的引力势为 <span class="tex-math tex-display">\Phi(r) = -\frac{GM}{r}.</span> 试论证通过坐标变换 <span class="tex-math">x'^i = x'^i(x^j, t)</span>，<span class="tex-math">t' = t</span> 能否消除引力效应？（不考虑 <span class="tex-math">r = 0</span> 点）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知标量场拉氏密度： <span class="tex-math tex-display">\mathscr{L}_{\phi} = -\frac{1}{2} g^{\mu\nu} \nabla_{\mu}\phi \nabla_{\nu}\phi - V(\phi).</span></p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>求标量场的能-动量张量 <span class="tex-math">T_{\mu\nu}</span>，及其迹 <span class="tex-math">T = g^{\mu\nu} T_{\mu\nu}</span>；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>若标量场可视为理想流体 <span class="tex-math">T_{\mu\nu} = p g_{\mu\nu} + (p + \rho) u_{\mu} u_{\nu}</span>，4-速度已经归一化 <span class="tex-math">u_{\mu} u^{\mu} = -1</span>，对比（1）的结果，分别写出标量场能量密度 <span class="tex-math">\rho</span>、压强 <span class="tex-math">p</span> 和速度 <span class="tex-math">u_{\mu}</span>。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>我们可以将 Killing 矢量场与电磁场做类比，对 Killing 矢量 <span class="tex-math">K_{\mu}</span>，构造张量 <span class="tex-math">F_{\mu\nu} = \nabla_{\mu} K_{\nu} - \nabla_{\nu} K_{\mu}</span>。试证明张量 <span class="tex-math">F_{\mu\nu}</span> 满足方程 <span class="tex-math">\nabla_{\mu} F^{\nu\mu} = J^{\nu}</span>，并写出源 <span class="tex-math">J^{\nu}</span> 与能-动量张量的关系，并论证其是否满足守恒条件 <span class="tex-math">\nabla_{\nu} J^{\nu} = 0</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>写出下列方程在共形变换 <span class="tex-math">\tilde{g}_{\mu\nu} = \omega^2(x) g_{\mu\nu}</span> 后的形式：</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>标量场：<span class="tex-math">\square \phi = 0</span>；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>自由 Maxwell 方程：<span class="tex-math">\nabla_{\mu} F^{\mu\nu} = 0</span>；<span class="tex-math">\nabla_{[\rho} F_{\mu\nu]} = 0</span>。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>人们曾用如下形式来表示引力场的作用量： <span class="tex-math tex-display">S = \frac{1}{16\pi G} \int \mathrm{d}^4 x \, \sqrt{-g} \, g^{\mu\nu} (-\Gamma^{\sigma}{}_{\nu\mu}\Gamma^{\rho}{}_{\rho\sigma} + \Gamma^{\sigma}{}_{\rho\mu}\Gamma^{\rho}{}_{\nu\sigma}).</span> 试论证其是否与 Einstein-Hilbert 作用量 <span class="tex-math">S_H = \dfrac{1}{16\pi G} \int \mathrm{d}^4 x \, \sqrt{-g} \, R</span> 等价？</p>
<p>（提示：作用量等价表示其只有表面项不同；可以利用度规相容性 <span class="tex-math">\nabla_{\rho} g_{\mu\nu} = 0</span> 处理 <span class="tex-math">\partial_{\rho} g_{\mu\nu}</span>。）</p>
</dd>
</dl>
</div>
