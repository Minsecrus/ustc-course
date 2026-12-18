---
title: "2016 年春季学期电动力学期末试卷及参考解答"
---

# 2016 年春季学期电动力学期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/physics/electrodynamics/2016-spring-final) / [答案](/physics/electrodynamics/2016-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/pdf/2016-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（128 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/electrodynamics/pdf/2016-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/latex/2016-spring-final/2016-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/raw/2016-spring-final.pdf)

</div>

## 第一题（25 分）

<div class="exam-body" v-pre>
<p>介电常数为 <span class="tex-math">\varepsilon</span> 的无限大均匀介质中有匀强电场 <span class="tex-math">\vec{E}_0</span>，现在挖去一个半径为 <span class="tex-math">a</span> 的球体。求空间各处静电势的分布。</p>
<p><strong>【解答】</strong> 球坐标系（以 <span class="tex-math">\vec{E}_0</span> 方向为 <span class="tex-math">z</span> 轴）下静电势一般解为 <span class="tex-math tex-display">\varphi=\sum_{n=0}^{\infty}\Bigl(a_n r^n+\frac{b_n}{r^{n+1}}\Bigr)P_n(\cos\theta)</span> 考虑到问题的对称性以及球内电势（设为 <span class="tex-math">\varphi_1</span>）有限，而球外电势（设为 <span class="tex-math">\varphi_2</span>）在远处主要贡献为 <span class="tex-math">-\vec{E}_0\cdot\vec{r}=-E_0 r\cos\theta</span>，不妨设 <span class="tex-math tex-display">\varphi_1=a_1 r\cos\theta \quad\text{and}\quad \varphi_2=\frac{c_0}{r}+\Bigl(b_1 r+\frac{c_1}{r^2}\Bigr)\cos\theta \qquad \text{\textcolor{#c00}{\textbf{（5 分）}}}</span> 由渐近条件不难得到 <span class="tex-math tex-display">b_1=-E_0 \qquad \text{\textcolor{#c00}{\textbf{（5 分）}}}</span> 而由 <span class="tex-math">r=a</span> 处的边值关系 <span class="tex-math tex-display">\begin{align*}
\varphi_2=\varphi_1 \qquad &amp;\Rightarrow\qquad \frac{c_0}{a}+\Bigl(b_1 a+\frac{c_1}{a^2}\Bigr)\cos\theta=a_1 a\cos\theta\\
\varepsilon\frac{\partial\varphi_2}{\partial r}=\varepsilon_0\frac{\partial\varphi_1}{\partial r} \qquad &amp;\Rightarrow\qquad -\varepsilon\frac{c_0}{a^2}+\varepsilon\Bigl(b_1-\frac{2c_1}{a^3}\Bigr)\cos\theta=\varepsilon_0 a_1\cos\theta
\end{align*}</span> 此二式对于任意 <span class="tex-math">\theta</span> 成立，因而有 <span class="tex-math">c_0=0</span> 以及 <span class="tex-math tex-display">\begin{cases}
b_1+\dfrac{c_1}{a^3}=a_1\\[2ex]
b_1-\dfrac{2c_1}{a^3}=\dfrac{\varepsilon_0}{\varepsilon}a_1
\end{cases}
\qquad\Rightarrow\qquad
\begin{cases}
a_1=\dfrac{3\varepsilon}{2\varepsilon+\varepsilon_0}b_1=-\dfrac{3\varepsilon}{2\varepsilon+\varepsilon_0}E_0\\[2ex]
c_1=\dfrac{\varepsilon-\varepsilon_0}{2\varepsilon+\varepsilon_0}a^3 b_1=-\dfrac{\varepsilon-\varepsilon_0}{2\varepsilon+\varepsilon_0}a^3E_0
\end{cases}
\qquad \text{\textcolor{#c00}{\textbf{（5 分）}}}</span> 因而有 <span class="tex-math tex-display">\begin{align*}
\text{球内}\ (r&lt;a):&amp;\quad \varphi_1=-\frac{3\varepsilon}{2\varepsilon+\varepsilon_0}E_0 r\cos\theta=-\frac{3\varepsilon}{2\varepsilon+\varepsilon_0}\vec{E}_0\cdot\vec{r} \qquad \text{\textcolor{#c00}{\textbf{（5 分）}}}\\
\text{球外}\ (r&gt;a):&amp;\quad \varphi_2=-\Bigl(r+\frac{\varepsilon-\varepsilon_0}{2\varepsilon+\varepsilon_0}\frac{a^3}{r^2}\Bigr)E_0\cos\theta=-\vec{E}_0\cdot\vec{r}-\frac{\varepsilon-\varepsilon_0}{2\varepsilon+\varepsilon_0}\frac{a^3}{r^3}\vec{E}_0\cdot\vec{r} \qquad \text{\textcolor{#c00}{\textbf{（5 分）}}}
\end{align*}</span></p>
</div>

## 第二题（25 分）

<div class="exam-body" v-pre>
<p>设真空中有两块相互平行的无限大平板导体，其相邻的两面上存在面电荷和面电流，面电荷密度分别为 <span class="tex-math">\sigma</span> 和 <span class="tex-math">-\sigma</span>，面电流密度分别为 <span class="tex-math">\vec{\alpha}</span> 和 <span class="tex-math">-\vec{\alpha}</span>，若能找到一个参考系，其中只有电场而没有磁场。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>试给出 <span class="tex-math">\sigma</span>、<span class="tex-math">\vec{\alpha}</span> 应满足的条件；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>给出该参考系的速度；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求出该参考系中的电场。</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 如图取坐标系（<span class="tex-math">z</span> 轴垂直于纸面向外），由电场 Gauss 定理以及磁场的 Ampere 环路定理不难得到 <span class="tex-math tex-display">\vec{E}=\frac{\sigma}{\varepsilon_0}\hat{y} \quad\text{and}\quad \vec{B}=\mu_0\alpha\hat{z} \qquad \text{\textcolor{#c00}{\textbf{（5 分）}}}</span> 由于可以找到一个参考系，其中只有电场而没有磁场，这意味着该电磁场是类电的，因而满足 <span class="tex-math">E&gt;cB</span>。 由此得到 <span class="tex-math tex-display">\frac{\alpha}{\sigma}&lt;\frac{1}{c\varepsilon_0\mu_0}=c</span></p>
<p>(2) 由于平行于运动方向的电磁场分量不变，因而在其中 <span class="tex-math">\vec{B}'=0</span> 的参考系以沿着 <span class="tex-math">xy</span> 平面的某个方向运动，不妨设该参考系沿着 <span class="tex-math">x</span> 轴以速度 <span class="tex-math">v</span> 运动（如果在该参考系中 <span class="tex-math">\vec{B}'=0</span>，在相对于该参考系沿着 <span class="tex-math">y</span> 轴运动的其他参考系中磁场也为零），由于 <span class="tex-math tex-display">\vec{B}'_{\parallel}=\vec{B}_{\parallel}=0</span> 而 <span class="tex-math tex-display">\vec{B}'_{\perp}=\gamma\Bigl(\vec{B}_{\perp}-\frac{\vec{v}\times\vec{E}}{c^2}\Bigr)=\gamma\Bigl(\mu_0\alpha-\frac{v\sigma}{\varepsilon_0c^2}\Bigr)\hat{z}</span> 由 <span class="tex-math">\vec{B}'_{\perp}=0</span> 得到 <span class="tex-math tex-display">\mu_0\alpha-\frac{v\sigma}{\varepsilon_0c^2}=0 \qquad\Rightarrow\qquad v=\frac{\mu_0\varepsilon_0\alpha c^2}{\sigma}=\frac{\alpha}{\sigma}&gt;0</span> 沿着 <span class="tex-math">x</span> 轴正向。</p>
<p>(3) 由于 <span class="tex-math tex-display">\gamma=\frac{1}{\sqrt{1-v^2/c^2}}=\frac{1}{\sqrt{1-\alpha^2/c^2\sigma^2}}=\frac{c\sigma}{\sqrt{c^2\sigma^2-\alpha^2}}</span> 在该参考系中，电场为 <span class="tex-math tex-display">\begin{gather*}
\vec{E}'_{\parallel}=\vec{E}_{\parallel}=0\\
\vec{E}'_{\perp}=\gamma\bigl(\vec{E}_{\perp}+\vec{v}\times\vec{B}\bigr)=\gamma(E-vB)\,\hat{y}=\gamma\frac{\sigma}{\varepsilon_0}\Bigl(1-\frac{1}{c^2}\frac{\alpha^2}{\sigma^2}\Bigr)\hat{y}=\frac{\sqrt{c^2\sigma^2-\alpha^2}}{c\varepsilon_0}\,\hat{y}
\end{gather*}</span> 即 <span class="tex-math tex-display">\vec{E}'=\sqrt{1-\frac{\alpha^2}{c^2\sigma^2}}\,\vec{E}</span></p>
</div>

## 第三题（18 分）

<div class="exam-body" v-pre>
<div class="minipage">
<p>相距为 <span class="tex-math">2a</span> 的两个点电荷 <span class="tex-math">+e</span> 和 <span class="tex-math">-e</span> 绕着二者连线中心在 <span class="tex-math">xy</span> 平面内作匀速圆周运动，角速度为 <span class="tex-math">\omega</span>（设 <span class="tex-math">d\ll c/\omega</span>）（原文如此）。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>辐射主要来自哪个多极矩？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>试求辐射功率的角分布；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>试计算总的辐射功率；</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>如果在 <span class="tex-math">z=-b</span> 处放一无限大的理想导体平板（设 <span class="tex-math">b\ll c/\omega</span>），试问辐射主要来自哪个多极矩？请简述理由。</p>
</dd>
</dl>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electrodynamics/2016-spring-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> <span style="color: red"><strong>第一问 3 分，其余每小问 5 分</strong></span></p>
<p>(1) 在远处，由于 <span class="tex-math">r\gg\mathord{\rlap{\raisebox{0.95ex}{$\mkern 0.5mu\scriptscriptstyle-$}}\lambda}=c/\omega\gg a</span>，辐射主要来自电偶极辐射。</p>
<p>(2) 电偶极辐射的矢量势为 <span class="tex-math tex-display">\vec{A}(\vec{r},t)=\frac{\mu_0}{4\pi r}\dot{\vec{p}}\Bigl(t-\frac{r}{c}\Bigr)=\frac{\mu_0}{4\pi r}\dot{\vec{p}}</span> 电磁场为 <span class="tex-math tex-display">\vec{B}=\frac{1}{c}\dot{\vec{A}}\times\hat{r}=\frac{\mu_0}{4\pi c}\frac{\ddot{\vec{p}}\times\hat{r}}{r}
\quad\text{and}\quad
\vec{E}=c\vec{B}\times\hat{r}=\frac{\mu_0}{4\pi}\frac{(\ddot{\vec{p}}\times\hat{r})\times\hat{r}}{r}</span> 平均能流密度为 <span class="tex-math tex-display">\langle\vec{S}\rangle=\frac{1}{\mu_0}\langle\vec{E}\times\vec{B}\rangle=\frac{\mu_0\hat{r}}{16\pi^2cr^2}\bigl\langle(\ddot{\vec{p}}\times\hat{r})^2\bigr\rangle</span> 由于 <span class="tex-math tex-display">\vec{p}(t)=p_0(\cos\omega t,\sin\omega t,0) \quad\text{where } p_0=2ea</span> 所以 <span class="tex-math tex-display">(\ddot{\vec{p}}\times\hat{r})^2=\ddot{\vec{p}}^{\,2}-(\ddot{\vec{p}}\cdot\hat{r})^2=\omega^4p^2-\omega^4\bigl[(\ddot{\vec{p}}\cdot\hat{r})^2\bigr]</span> 因而 <span class="tex-math tex-display">\bigl\langle(\ddot{\vec{p}}\cdot\hat{r})^2\bigr\rangle
=\omega^4p_0^2\left\langle
\begin{aligned}
&amp;\cos^2\omega t\sin^2\theta\cos^2\varphi+\sin^2\omega t\sin^2\theta\sin^2\varphi\\
&amp;+2\sin\omega t\cos\omega t\sin^2\theta\sin\varphi\cos\varphi
\end{aligned}
\right\rangle
=\frac{1}{2}\omega^4p_0^2\sin^2\theta</span> 所以 <span class="tex-math tex-display">\langle\vec{S}\rangle=\frac{\mu_0\omega^4p_0^2\hat{r}}{32\pi^2cr^2}\bigl(1+\cos^2\theta\bigr)</span> 辐射功率角分布为 <span class="tex-math tex-display">\frac{dP}{d\Omega}=\bigl|\langle\vec{S}\rangle\bigr|r^2=\frac{\mu_0\omega^4p_0^2}{32\pi^2c}\bigl(1+\cos^2\theta\bigr)=\frac{\mu_0e^2a^2\omega^4}{8\pi^2c}\bigl(1+\cos^2\theta\bigr)</span></p>
<p>(3) 总的辐射功率为 <span class="tex-math tex-display">P=\int\frac{dP}{d\Omega}d\Omega=\frac{\mu_0e^2a^2\omega^4}{8\pi^2c}\times2\pi\times\int_0^{\pi}\bigl(1+\cos^2\theta\bigr)\sin\theta\,d\theta=\frac{2\mu_0e^2a^2\omega^4}{3\pi c}</span></p>
<p>(4) 如果在 <span class="tex-math">z=-b</span> 处放一无限大的理想导体平板，由于每一电荷都有一个等量异号的像电荷，因而系统总的电偶极矩为零，而且总的磁偶极矩也为零，所以第一个非零的多极矩是电四极矩。</p>
</div>

## 第四题（20 分）

<div class="exam-body" v-pre>
<div class="minipage">
<p>边长为 <span class="tex-math">a=8\ \mathrm{cm}</span> 和 <span class="tex-math">b=6\ \mathrm{cm}</span> 的矩形波导管（如图）被用来<strong>以横磁（TM）模式传输电磁波，TM 模意指磁场与传播方向（此处为 <span class="tex-math">z</span> 方向）垂直</strong>。假设管壁均为理想导体。</p>
<p><strong>提示：如果前两问未解出，你仍可以利用所带 A4 纸上的公式直接求解下面的问题。</strong></p>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electrodynamics/2016-spring-final-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>请由 Maxwell 方程证明：电磁波以 TM 模在波导管中传输时电磁场的 <span class="tex-math">x</span>、<span class="tex-math">y</span> 分量可以由 <span class="tex-math">E_z</span> 的一阶导数表示出来，写出这些关系式；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>由边界条件以及 <span class="tex-math">E_z</span> 的波动方程导出 <span class="tex-math">E_z</span> 的表达式；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>试证明频率为 <span class="tex-math">f=4\times10^9\ \mathrm{Hz}</span> 的电磁波在波导管中能以 TM 模传输；</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>求频率为 <span class="tex-math">f=4\times10^9\ \mathrm{Hz}</span> 的电磁波以 TM 模传输时的色散关系（即 <span class="tex-math">\omega</span> 与波数 <span class="tex-math">k</span> 的关系），由此给出其相速度 <span class="tex-math">v_p</span> 以及群速度 <span class="tex-math">v_g</span>（表示为光速 <span class="tex-math">c</span> 的倍数）；二者乘积 <span class="tex-math">v_pv_g</span> 等于多少？</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>如果电磁波以 TM 模形式传输，试问其最低截止频率 <span class="tex-math">f_c</span> 等于多少？对于频率恰好等于最低截止频率一半的电磁波，其衰减长度约为多少厘米？（衰减长度定义为功率减小为最初数值的 <span class="tex-math">1/e</span> 的长度）。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <span style="color: red"><strong>每小问 4 分</strong></span></p>
<p>(1) 由于电磁场分量都具有 <span class="tex-math">u=u_0(x,y)e^{i(kz-\omega t)}</span> 的形式，因而将其代入 Maxwell 方程 <span class="tex-math tex-display">\nabla\times\vec{E}=-\partial_t\vec{B} \quad\text{and}\quad \nabla\times\vec{B}=\frac{1}{c^2}\partial_t\vec{E}</span> 可得 <span class="tex-math tex-display">\left.
\begin{aligned}
E_x&amp;=\frac{ik}{\gamma^2}\frac{\partial E_z}{\partial x}, &amp;\qquad E_y&amp;=\frac{ik}{\gamma^2}\frac{\partial E_z}{\partial y}\\
B_x&amp;=-\frac{i\omega}{c^2\gamma^2}\frac{\partial E_z}{\partial y}, &amp;\qquad B_y&amp;=\frac{i\omega}{c^2\gamma^2}\frac{\partial E_z}{\partial x}
\end{aligned}
\right.,
\qquad \text{where }\ \gamma^2\equiv\frac{\omega^2}{c^2}-k^2</span></p>
<p>(2) 由 <span class="tex-math">E_z</span> 满足的波动方程 <span class="tex-math tex-display">\nabla^2E_z=\frac{1}{c^2}\frac{\partial^2E_z}{\partial t^2}
\qquad\Rightarrow\qquad
\nabla^2E_z=-\frac{\omega^2}{c^2}E_z
\qquad\Rightarrow\qquad
\bigl(\partial_x^2+\partial_y^2\bigr)E_z+\gamma^2E_z=0</span> 由于电场切向分量等于零给出其解为 <span class="tex-math tex-display">E_z=E_0\sin\frac{n\pi x}{a}\sin\frac{m\pi y}{b}</span> 这里 <span class="tex-math">n</span>、<span class="tex-math">m</span> 为整数。因而 <span class="tex-math tex-display">\gamma^2=\pi^2\Bigl(\frac{n^2}{a^2}+\frac{m^2}{b^2}\Bigr)</span> 角频率 <span class="tex-math tex-display">\omega=c\sqrt{k^2+\gamma^2}=c\sqrt{k^2+\pi^2\Bigl(\frac{n^2}{a^2}+\frac{m^2}{b^2}\Bigr)}</span></p>
<p>(3) 截止频率对应于 <span class="tex-math">k=0</span>，因而有 <span class="tex-math tex-display">\omega_c=c\pi\sqrt{\frac{n^2}{a^2}+\frac{m^2}{b^2}} \quad\text{of}\quad f_c=\frac{\omega_c}{2\pi}=\frac{c}{2}\sqrt{\frac{n^2}{a^2}+\frac{m^2}{b^2}}</span> 对于 TM 模，<span class="tex-math">n</span>、<span class="tex-math">m</span> 全不为零，否则 <span class="tex-math">E_z=0</span>，从而电磁场为零。所以最低截止频率 <span class="tex-math tex-display">f_{c11}=\frac{c}{2}\sqrt{\frac{1}{a^2}+\frac{1}{b^2}}=\frac{1}{2}\times3\times10^{10}\times\sqrt{\frac{1}{8^2}+\frac{1}{6^2}}=\frac{25}{8}\times10^9\approx3.1\times10^9\ \mathrm{Hz}&lt;4\times10^9\ \mathrm{Hz}</span> 因而频率为 <span class="tex-math">f=4\times10^9\ \mathrm{Hz}</span> 的电磁波在波导管中能以 TM 模传输；</p>
<p>(4) 由于 <span class="tex-math tex-display">f_{c12}=\frac{c}{2}\sqrt{\frac{1}{a^2}+\frac{2^2}{b^2}}&gt;f_{c21}=\frac{c}{2}\sqrt{\frac{2^2}{a^2}+\frac{1}{b^2}}=\frac{5}{4}\sqrt{13}\times10^9\approx4.5\times10^9\ \mathrm{Hz}&gt;4.0\times10^9\ \mathrm{Hz}</span> 因而 <span class="tex-math">f=4\times10^9\ \mathrm{Hz}</span> 的电磁波在波导管中只能以 <span class="tex-math">\mathrm{TM}_{11}</span> 模传输；色散关系为 <span class="tex-math tex-display">\omega=c\sqrt{k^2+\pi^2\Bigl(\frac{1}{a^2}+\frac{1}{b^2}\Bigr)}</span> 由此得到 <span class="tex-math tex-display">k=\frac{\omega}{c}\sqrt{1-\frac{\pi^2c^2}{\omega^2}\Bigl(\frac{1}{a^2}+\frac{1}{b^2}\Bigr)}=\frac{\omega}{c}\sqrt{1-\frac{c^2}{4f^2}\Bigl(\frac{1}{a^2}+\frac{1}{b^2}\Bigr)}</span> 相速度为 <span class="tex-math tex-display">v_p=\frac{\omega}{k}=\frac{c}{\sqrt{1-\dfrac{c^2}{4f^2}\Bigl(\dfrac{1}{a^2}+\dfrac{1}{b^2}\Bigr)}}=\frac{32}{\sqrt{399}}c\approx1.6c</span> 群速度为 <span class="tex-math tex-display">v_g=\frac{d\omega}{dk}=\frac{ck}{\sqrt{k^2+\pi^2\Bigl(\dfrac{1}{a^2}+\dfrac{1}{b^2}\Bigr)}}=\frac{c^2k}{\omega}=\frac{c^2}{v_p}=\frac{\sqrt{399}}{32}c\approx\frac{5}{8}c=0.62c</span> 相速度与群速度严格等于光速平方：<span class="tex-math">v_pv_g=c^2</span>。</p>
<p>(5) 波数用截止频率表示为 <span class="tex-math tex-display">k=\frac{1}{c}\sqrt{\omega^2-\omega_{c11}^2}</span> 当 <span class="tex-math">\omega&lt;\omega_{c11}</span> 时，波不能传输，对于 <span class="tex-math">\omega=\omega_{c11}/2</span>，有 <span class="tex-math tex-display">k=\frac{1}{c}\sqrt{\Bigl(\frac{\omega_{c11}}{2}\Bigr)^2-\omega_{c11}^2}=i\frac{\sqrt{3}\,\omega_{c11}}{2c}</span> <span class="tex-math">E_z</span> 可以写为 <span class="tex-math tex-display">E_z\propto E_0e^{ikz}=E_0e^{-\sqrt{3}\,\omega_{c11}z/2c}</span> 功率 <span class="tex-math tex-display">P\propto|E_z|^2\propto P_0e^{-\sqrt{3}\,\omega_{c11}z/c}</span> 衰减长度 <span class="tex-math">d</span> 满足 <span class="tex-math">P(z=d)/P(0)=1/e</span>，因此 <span class="tex-math tex-display">\frac{\sqrt{3}\,\omega_{c11}d}{c}=1
\qquad\Rightarrow\qquad
d=\frac{c}{\sqrt{3}\,\omega_{11}}=\frac{ab}{\sqrt{3}\,\pi\sqrt{a^2+b^2}}=\frac{8\sqrt{3}}{5\pi}=0.88\ \mathrm{cm}</span></p>
</div>

## 第五题简答题（12 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>假如你发明了一个函数 <span class="tex-math">\varphi_0(\vec{r},t)</span>，并以你的姓氏定义一种规范：<span class="tex-math">\varphi(\vec{r},t)=\varphi_0(\vec{r},t)</span>（对于任意的 <span class="tex-math">\vec{r}</span> 和 <span class="tex-math">t</span>）。试问：对于<strong>任意</strong>电磁势 <span class="tex-math">(\varphi,\vec{A})</span>，是否可以通过规范变换 <span class="tex-math tex-display">\varphi'=\varphi-\partial_t\psi,\quad \vec{A}'=\vec{A}+\nabla\psi</span> 使 <span class="tex-math">(\varphi',\vec{A}')</span> 满足你所定义的规范？如果可以，给出一种找到相应规范函数 <span class="tex-math">\psi</span> 的方法，如果不可以，请给出你的理由；</p>
<p><strong>【解答】</strong> <span style="color: red"><strong>每小问 3 分</strong></span>可以。为了满足相应规范，要求 <span class="tex-math tex-display">\varphi'=\varphi-\partial_t\psi=\varphi_0 \qquad\Rightarrow\qquad \partial_t\psi=\varphi-\varphi_0</span> 故只需取规范函数为 <span class="tex-math">\psi=\int(\varphi-\varphi_0)\,dt</span> 即可。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>假如你发明了一个函数 <span class="tex-math">\vec{A}_0(\vec{r},t)</span>，并以你的姓氏定义一种规范：<span class="tex-math">\vec{A}(\vec{r},t)=\vec{A}_0(\vec{r},t)</span>（对于任意的 <span class="tex-math">\vec{r}</span> 和 <span class="tex-math">t</span>）。试问：对于<strong>任意</strong>电磁势 <span class="tex-math">(\varphi,\vec{A})</span>，是否可以通过规范变换 <span class="tex-math tex-display">\varphi'=\varphi-\partial_t\psi,\quad \vec{A}'=\vec{A}+\nabla\psi</span> 使 <span class="tex-math">(\varphi',\vec{A}')</span> 满足你所定义的规范？如果可以，给出一种找到相应规范函数 <span class="tex-math">\psi</span> 的方法，如果不可以，请给出你的理由；</p>
<p><strong>【解答】</strong> 不可以。如果可以满足相应规范，这意味着 <span class="tex-math tex-display">\vec{A}_0=\vec{A}+\nabla\psi \qquad\Rightarrow\qquad \nabla\times\vec{A}=\nabla\times\vec{A}_0</span> 如果磁场 <span class="tex-math">\vec{B}=\nabla\times\vec{A}\neq\nabla\times\vec{A}_0</span>，则无法找到相应的规范函数 <span class="tex-math">\psi</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设两个事件 <span class="tex-math">A</span> 和 <span class="tex-math">B</span> 在 <span class="tex-math">K</span> 系中的时空坐标分别为（仅考察一维情形） <span class="tex-math tex-display">(ct_A,x_A)=(2,4),\qquad (ct_B,x_B)=\bigl(4\sqrt{3},6\bigr)</span> 各量均以“米”为单位。是否可以找到一个参考系使得这两个事件同时或者同地发生？如果不可以，请说明理由，如果可以，找出一个这样的参考系；</p>
<p><strong>【解答】</strong> 由于 <span class="tex-math tex-display">-(ct_B-ct_A)^2+(x_B-x_A)^2=-\bigl(2\sqrt{3}\bigr)^2+2^2=-8&lt;0,</span> 因而，两事件是类时的，可以找到一个参考系使得二者同时发生，但是由于速度不能超过光速，故不存在使得二者同地发生的参考系。使得二者同时发生的参考系相对于 <span class="tex-math">K</span> 系的速度 <span class="tex-math">v</span> 满足 <span class="tex-math tex-display">\beta=\frac{v}{c}=\tan\theta=\frac{x_B-x_A}{ct_B-ct_A}=\frac{1}{\sqrt{3}} \qquad\Rightarrow\qquad v=\frac{c}{\sqrt{3}}</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>考察总电量为 <span class="tex-math">Q</span> 的均匀带电球面，其半径 <span class="tex-math">R(t)</span> 随时间周期性变化 <span class="tex-math tex-display">R(t)=R_0(2+\sin\omega t)</span> 球面上的电荷显然作加速运动，但该系统不会发出辐射。为什么？电磁场能量的最大与最小值之比等于多少？</p>
<p><strong>【解答】</strong> 由于电流沿着径向分布，其大小仅依赖于到球心距离而与方位无关，由对称性知，空间各点无磁场，故尽管电荷加速度，但该系统不会发射出辐射。由对称性，电场沿着径向，由 Gauss 定理不难得到球内电场始终为零（球的半径在变化），球外电场则等于位于中心的点电荷 <span class="tex-math">Q</span> 产生的电场，因此电磁场能量就等于静态情形半径为 <span class="tex-math">R</span> 的均匀带电球面的静电场能量，有 <span class="tex-math tex-display">W\propto\frac{1}{R(t)} \qquad\Rightarrow\qquad \frac{W_{\max}}{W_{\min}}=\frac{1/R_{\min}}{1/R_{\max}}=\frac{R_{\max}}{R_{\min}}=\frac{3R_0}{R_0}=3</span></p>
</dd>
</dl>
</div>
