---
title: "2022 年春季学期恒星物理基础期末试卷参考解答"
---

# 2022 年春季学期恒星物理基础期末试卷参考解答

<div class="exam-links">

[试题](/physics/astronomy-core/2022-spring-final-stellar) / **答案** / [试题+答案](/physics/astronomy-core/2022-spring-final-stellar-with-answers) · [下载 PDF（85 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/astronomy-core/pdf/2022-spring-final-stellar-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/astronomy-core/latex/2022-spring-final-stellar/2022-spring-final-stellar.tex)

</div>

## 一、（20 分）

<div class="exam-body" v-pre>
<p><span style="color: red">（答案和评分标准仅供参考）</span></p>
<p>已知 <span class="tex-math">P_{\mathrm{gas}} = \beta P</span>，求 <span class="tex-math">\mathrm{d}\ln\rho</span>。</p>
<p>① 物态方程 <span class="tex-math">\rho = \rho(T, P, \mu)</span>。</p>
<p>物态方程： <span class="tex-math tex-display">P = \frac{\mathcal{R}}{\mu}\rho T + \frac{1}{3}aT^4. \qquad \textcolor{#c00}{\text{（4 分）}}</span> 因此 <span class="tex-math tex-display">\begin{align*}
\rho &amp;= \frac{\mu}{\mathcal{R}}\frac{1}{T}\left(P - \frac{1}{3}aT^4\right) \\
&amp;= \frac{\mu}{\mathcal{R}}\frac{1}{T}\beta P, \\
\therefore\ \ln\rho &amp;= \ln\mu + \ln\beta + \ln P - \ln T - \ln\mathcal{R}.
\end{align*}</span> <span style="color: red">（评分说明：题目已给出 <span class="tex-math">\rho = \rho(P, T, \mu)</span>，需写成 <span class="tex-math">\mathrm{d}\ln\rho = A\,\mathrm{d}\ln P + B\,\mathrm{d}\ln T + C\,\mathrm{d}\ln\mu</span> 形式。）</span></p>
<p>因此 <span class="tex-math tex-display">\mathrm{d}\ln\rho = \mathrm{d}(\ln\mu) + \mathrm{d}(\ln\beta) + \mathrm{d}(\ln P) - \mathrm{d}(\ln T).</span> <span style="color: red">其中</span> <span class="tex-math tex-display">\textcolor{#c00}{\frac{\partial\ln\beta}{\partial\ln P} = -\frac{P}{\beta}\frac{\partial(1-\beta)}{\partial P} = \frac{1-\beta}{\beta}, \qquad
\frac{\partial\ln\beta}{\partial\ln T} = -\frac{T}{\beta}\frac{\partial(1-\beta)}{\partial T} = \frac{4(\beta-1)}{\beta}.}</span> 故 <span class="tex-math tex-display">\begin{align*}
\mathrm{d}\ln\rho &amp;= \left[1 + \left(\frac{\partial\ln\beta}{\partial\ln P}\right)_T\right]\mathrm{d}\ln P \\
&amp;\quad - \left[1 - \left(\frac{\partial\ln\beta}{\partial\ln T}\right)_P\right]\mathrm{d}\ln T + \mathrm{d}\ln\mu \qquad \textcolor{#c00}{\text{（4 分）}} \\
&amp;= \frac{1}{\beta}\,\mathrm{d}\ln P - \frac{4-3\beta}{\beta}\,\mathrm{d}\ln T + \mathrm{d}\ln\mu. \qquad \textcolor{#c00}{\text{（4 分）}}
\end{align*}</span></p>
<p>② 若 <span class="tex-math">\beta = 0</span><span class="exam-errata">（勘误：忽略辐射压应为 <span class="tex-math">\beta = 1</span>）</span>，则 <span class="tex-math tex-display">\mathrm{d}\ln\rho = \mathrm{d}\ln P - \mathrm{d}\ln T + \mathrm{d}\ln\mu \quad \text{（perfect gas）}. \qquad \textcolor{#c00}{\text{（4 分）}}</span></p>
<p>③ <span class="tex-math tex-display">\begin{align*}
u &amp;= \frac{3}{2}\frac{\mathcal{R}}{\mu}T + \frac{1}{\rho}aT^4 \qquad \textcolor{#c00}{\text{（4 分）}} \\
&amp;= \frac{\mathcal{R}T}{\mu}\left[\frac{3}{2} + \frac{3(1-\beta)}{\beta}\right].
\end{align*}</span> 此处， <span class="tex-math tex-display">\frac{aT^4}{\rho} = \frac{3P_R}{\rho} = \frac{3(1-\beta)}{\rho}P = \frac{3(1-\beta)}{\beta}\frac{\mathcal{R}T}{\mu}.</span></p>
</div>

## 二、（20 分）

<div class="exam-body" v-pre>
<p>由流体静力平衡方程 <span class="tex-math tex-display">\frac{\partial P}{\partial m(r)} = -\frac{Gm(r)}{4\pi r^4}.</span> <span style="color: red">（评分说明：等同维里定律的推导过程，只是边界条件不为 <span class="tex-math">0</span>。）</span></p>
<p>对等式两边乘以 <span class="tex-math">4\pi r^3</span> 并从 <span class="tex-math">0</span> 到 <span class="tex-math">M</span> 积分，有 <span class="tex-math tex-display">\int_0^M 4\pi r^3 \frac{\mathrm{d}P}{\mathrm{d}m}\,\mathrm{d}m = \bigl[4\pi r^3 P\bigr]_0^M - \int_0^M 12\pi r^2 \frac{\mathrm{d}r}{\mathrm{d}m}P\,\mathrm{d}m, \qquad \textcolor{#c00}{\text{（5 分）}}</span> 即 <span class="tex-math tex-display">\int_0^M -\frac{Gm}{r}\,\mathrm{d}m = \bigl[4\pi r^3 P\bigr]_0^M - \int_0^M 12\pi r^2 \frac{\mathrm{d}r}{\mathrm{d}m}P\,\mathrm{d}m.</span> 又由质量守恒关系 <span class="tex-math tex-display">\frac{\mathrm{d}r}{\mathrm{d}m} = \frac{1}{4\pi r^2 \rho},</span> 可得 <span class="tex-math tex-display">\int_0^M 12\pi r^2 \frac{1}{4\pi r^2 \rho}P\,\mathrm{d}m = \int_0^M \frac{3P}{\rho}\,\mathrm{d}m. \qquad \textcolor{#c00}{\text{（5 分）}}</span> 因此 <span class="tex-math tex-display">\begin{align*}
\bigl[4\pi r^3 P\bigr]_0^M - \int_0^M \frac{3P}{\rho}\,\mathrm{d}m &amp;= -\int_0^M \frac{Gm}{r}\,\mathrm{d}m \\
\Rightarrow\ 4\pi R^3 P_f - \int_0^M \frac{3P}{\rho}\,\mathrm{d}m &amp;= -\int_0^M \frac{GM}{r}\,\mathrm{d}m.
\end{align*}</span> <span class="exam-errata">（勘误：上式右端积分分子中的 <span class="tex-math">GM</span> 应为 <span class="tex-math">Gm</span>）</span> 对等温、理想气体： <span class="tex-math tex-display">\begin{align*}
P &amp;= \frac{\mathcal{R}}{\mu}\rho T, \qquad \textcolor{#c00}{\text{（5 分）}} \\
\therefore\ \frac{3P}{\rho} &amp;= \frac{3\mathcal{R}T}{\mu}.
\end{align*}</span> 故 <span class="tex-math tex-display">\begin{align*}
4\pi R^3 P_f - \int_0^M \frac{3\mathcal{R}T}{\mu}\,\mathrm{d}m
&amp;= 4\pi R^3 P_f - 3\frac{M\mathcal{R}}{\mu}T \\
&amp;= -\int_0^M \frac{GM}{r}\,\mathrm{d}m. \qquad \textcolor{#c00}{\text{（5 分）}}
\end{align*}</span> <span class="exam-errata">（勘误：上式积分分子中的 <span class="tex-math">GM</span> 应为 <span class="tex-math">Gm</span>）</span></p>
</div>

## 三、（20 分）

<div class="exam-body" v-pre>
<p>流体静力平衡方程为 <span class="tex-math tex-display">\frac{\mathrm{d}P}{\mathrm{d}r} = -\rho\frac{GM}{r^2}. \qquad \textcolor{#c00}{\text{（2 分）}}</span></p>
<p>① 非相对论简并电子气： <span class="tex-math tex-display">\begin{align*}
P &amp;\propto \rho^{5/3} \simeq \frac{M^{5/3}}{R^5}, \qquad \textcolor{#c00}{\text{（3 分）}} \\
\frac{\mathrm{d}P}{\mathrm{d}r} &amp;\simeq \frac{M^{5/3}}{R^6}. \qquad \textcolor{#c00}{\text{（2 分）}}
\end{align*}</span></p>
<p>② 相对论完全简并： <span class="tex-math tex-display">\begin{align*}
P &amp;\propto \rho^{4/3} \simeq \frac{M^{4/3}}{R^4}, \qquad \textcolor{#c00}{\text{（3 分）}} \\
\frac{\mathrm{d}P}{\mathrm{d}r} &amp;\simeq \frac{M^{4/3}}{R^5}. \qquad \textcolor{#c00}{\text{（2 分）}}
\end{align*}</span> 又 <span class="tex-math tex-display">\rho\frac{GM}{r^2} \simeq \frac{M^2}{R^5}.</span> <span style="color: red">（评分说明：题目要求从平衡方程出发。）</span></p>
<p>由此可得：</p>
<dl class="exam-list">
<dt><span>①</span></dt>
<dd>
<p><span class="tex-math">\therefore\ M^{1/3}R = \mathrm{const}</span>，</p>
</dd>
<dt><span>②</span></dt>
<dd>
<p><span class="tex-math">M = \mathrm{const}</span>。<span style="color: red">（以上两式共 2 分）</span></p>
</dd>
</dl>
<p><span style="color: red">（放宽标准……）或解 <span class="tex-math">n = \frac{3}{2}</span> 与 <span class="tex-math">n = 3</span> 时的 Lane-Emden 方程（需要看到这两个表达式）：</span> <span class="tex-math tex-display">\textcolor{#c00}{(\xi_n / R)^2 = \frac{4\pi G}{K(1+n)}\rho_c^{(n-1)/n}, \qquad
M = 4\pi R^3 \rho_c \left[-\frac{1}{\xi}\frac{\mathrm{d}u}{\mathrm{d}\xi}\right]_{\xi_n}.}</span></p>
<p>③ <span class="tex-math tex-display">M \sim R^{-3}, \qquad L = T_{\mathrm{eff}}^4 R^2, \qquad \textcolor{#c00}{\text{（2 分）}}</span> <span class="exam-errata">（勘误：应为 <span class="tex-math">L = 4\pi R^2 \sigma T_{\mathrm{eff}}^4</span>（或用 <span class="tex-math">\propto</span>））</span> <span class="tex-math tex-display">\therefore\ \lg\frac{L}{L_\odot} = 4\lg\frac{T_{\mathrm{eff}}}{T_\odot} - \frac{2}{3}\lg\left(\frac{M}{M_\odot}\right) + C. \qquad \textcolor{#c00}{\text{（4 分）}}</span></p>
</div>

## 四、（20 分）

<div class="exam-body" v-pre>
<p><span style="color: red">（评分说明：至少要有推导过程。直接写 <span class="tex-math">t \propto R^{\frac{3}{2}}M^{-\frac{1}{2}}</span> 或 <span class="tex-math">t = \frac{1}{\sqrt{G\rho}}</span> 不得分。）</span></p>
<p>① 运动方程： <span class="tex-math tex-display">\ddot{r} = -\frac{Gm}{r^2} - \frac{1}{\rho}\,\frac{\mathrm{d}P}{\mathrm{d}r}. \qquad \textcolor{#c00}{\text{（4 分）}}</span> 对表面 <span class="tex-math">R</span> 附近列方程： <span class="tex-math tex-display">\ddot{R} = -\frac{GM}{R^2} - \frac{1}{\rho}\,\frac{\mathrm{d}P}{\mathrm{d}R}. \qquad \textcolor{#c00}{\text{（4 分）}}</span> 若 <span class="tex-math">\dfrac{1}{\rho}\,\dfrac{\mathrm{d}P}{\mathrm{d}R} \ll \dfrac{GM}{R^2}</span><span style="color: red">（设 <span class="tex-math">\ddot{R}</span> 不变）</span>，则 <span class="tex-math tex-display">-\ddot{R} = \frac{GM}{R^2}, \qquad R = \frac{1}{2}\ddot{R}\,t_{\mathrm{dy}}^2, \qquad \textcolor{#c00}{\text{（4 分）}}</span> 自由落体时标： <span class="tex-math tex-display">t_{\mathrm{free}} = \left(\frac{2R^3}{GM}\right)^{\frac{1}{2}}. \qquad \textcolor{#c00}{\text{（4 分）}}</span> <span style="color: red">（注：亦可使用开普勒第三定律得到精确解：）</span> <span class="tex-math tex-display">\textcolor{#c00}{\sqrt{\frac{1}{8}}\,\frac{\pi}{\sqrt{GM/R^3}}.}</span></p>
<p>② <span class="tex-math tex-display">T \cdot \sqrt{\bar{\rho}} = \mathrm{const}. \qquad \textcolor{#c00}{\text{（4 分）}}</span> <span style="color: red">（评分说明：② 若用波动方程需列出方程具体形式；有 <span class="tex-math">t_{\mathrm{free}} \simeq \sqrt{\frac{R^3}{GM}} \cdot A</span> 即可；亦能以微扰形式做严格解。）</span></p>
</div>

## 五、（20 分）

<div class="exam-body" v-pre>
<p>由恒星结构方程： <span class="tex-math tex-display">\begin{cases}
\dfrac{\mathrm{d}P}{\mathrm{d}r} = -\rho\dfrac{Gm}{r^2}, &amp; \textcolor{#c00}{\text{（3 分）}} \\[12pt]
\dfrac{\mathrm{d}T}{\mathrm{d}r} = -\dfrac{3}{4ac}\cdot\dfrac{\kappa\rho}{T^3}\dfrac{F}{4\pi r^2}. &amp; \textcolor{#c00}{\text{（3 分）}}
\end{cases}</span> 又辐射压 <span class="tex-math tex-display">P_{\mathrm{rad}} = \frac{1}{3}aT^4. \qquad \textcolor{#c00}{\text{（2 分）}}</span> 联立上两式，得 <span class="tex-math tex-display">\Rightarrow\ \frac{\mathrm{d}P_{\mathrm{rad}}}{\mathrm{d}r} = -\frac{\kappa\rho}{c}\frac{F}{4\pi r^2}. \qquad \textcolor{#c00}{\text{（5 分）}}</span> 与流体静力平衡方程相除，得 <span class="tex-math tex-display">\frac{\mathrm{d}P_{\mathrm{rad}}}{\mathrm{d}P} = \frac{\kappa F}{4\pi cGm}. \qquad \textcolor{#c00}{\text{（5 分）}}</span> 当 <span class="tex-math">P_{\mathrm{rad}} \to P</span><span class="exam-note">（注：原文作 when <span class="tex-math">P_{\mathrm{rad}} \to P</span>）</span>， <span class="tex-math tex-display">\Rightarrow\ F. \qquad \textcolor{#c00}{\text{（2 分）}}</span></p>
</div>
