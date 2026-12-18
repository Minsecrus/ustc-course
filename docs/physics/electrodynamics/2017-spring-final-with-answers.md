---
title: "2017 年春季学期电动力学期末试卷及参考解答"
---

# 2017 年春季学期电动力学期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/physics/electrodynamics/2017-spring-final) / [答案](/physics/electrodynamics/2017-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/pdf/2017-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（99 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/electrodynamics/pdf/2017-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/latex/2017-spring-final/2017-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/raw/2017-spring-final.pdf)

</div>

### 第一题（20 分）

<div class="exam-body" v-pre>
<div class="minipage">
<p>已知半径为 <span class="tex-math">a</span> 的球壳上的电势分布为 <span class="tex-math tex-display">\varphi(r,\theta)\big|_{r=a}=V_0\cos 2\theta</span> 其中 <span class="tex-math">V_0</span> 为已知常数。球内电势有限，而当 <span class="tex-math">r\to\infty</span> 时，有 <span class="tex-math">\varphi\to 0</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>试计算球壳内外的电势；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>试求球壳内、外的电场；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>试确定空间的电荷分布？</p>
</dd>
</dl>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electrodynamics/2017-spring-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> (1) 问题具有转动对称性，一般解为 <span class="tex-math">\displaystyle\varphi(r,\theta)=\sum_{l=0}^{\infty}\Big(A_l r^l+\frac{B_l}{r^{l+1}}\Big)P_l(\cos\theta)</span>。</p>
<p>由于 <span class="tex-math">P_0(\cos\theta)=1</span>， <span class="tex-math">P_2(\cos\theta)=\dfrac12\big(3\cos^2\theta-1\big)</span>，因而 <span class="tex-math tex-display">\varphi(r,\theta)\big|_{r=a}=V_0\cos2\theta=V_0\big(2\cos^2\theta-1\big)=\frac{V_0}{3}\big[4P_2(\cos\theta)-P_0(\cos\theta)\big]</span> 不妨设球内电势为 <span class="tex-math">\varphi_1(r,\theta)=A_0P_0(\cos\theta)+A_2r^2P_2(\cos\theta)</span></p>
<p>比较 <span class="tex-math">\varphi_1(a,\theta)=\varphi(r,\theta)\big|_{r=a}</span> 得到 <span class="tex-math">A_0=-\dfrac{V_0}{3}</span>  and  <span class="tex-math">A_2=\dfrac{4V_0}{3a^2}</span></p>
<p>因而 <span class="tex-math">\varphi_1(r,\theta)=-\dfrac{V_0}{3}\Big(1+2\dfrac{r^2}{a^2}-6\dfrac{r^2}{a^2}\cos^2\theta\Big)</span></p>
<p>不妨设球外电势为 <span class="tex-math">\varphi_2(r,\theta)=\dfrac{B_0}{r}P_0(\cos\theta)+\dfrac{B_2}{r^3}P_2(\cos\theta)</span></p>
<p>比较 <span class="tex-math">\varphi_2(a,\theta)=\varphi(r,\theta)\big|_{r=a}</span> 得到 <span class="tex-math">B_0=-\dfrac{V_0a}{3}</span>  and  <span class="tex-math">B_2=\dfrac{4V_0a^3}{3}</span></p>
<p>因而 <span class="tex-math">\varphi_2(r,\theta)=-\dfrac{V_0}{3}\Big(\dfrac{a}{r}+2\dfrac{a^3}{r^3}-6\dfrac{a^3}{r^3}\cos^2\theta\Big)</span></p>
<p>(2) 电场 <span class="tex-math tex-display">\begin{align*}
\vec{E}_1&amp;=-\nabla\varphi_1=\frac{4V_0r}{3a^2}\big(1-3\cos^2\theta\big)\hat{r}+\Big(\frac{4V_0r}{a^2}\cos\theta\sin\theta\Big)\hat{\theta}\\
\vec{E}_2&amp;=-\nabla\varphi_2=-\frac{V_0a}{3r^2}\Big(1+6\frac{a^2}{r^2}-18\frac{a^2}{r^2}\cos^2\theta\Big)\hat{r}+\Big(\frac{4V_0a^3}{r^4}\cos\theta\sin\theta\Big)\hat{\theta}
\end{align*}</span></p>
<p>(3) 电荷 <span class="tex-math">\sigma=\varepsilon_0\hat{r}\cdot\big(\vec{E}_2-\vec{E}_1\big)=\dfrac{\varepsilon_0V_0}{3a}\big(15\cos2\theta+4\big)</span></p>
</div>

### 第二题（20 分）

<div class="exam-body" v-pre>
<div class="minipage">
<p>总电量为 <span class="tex-math">Q</span>、长为 <span class="tex-math">L</span> 的均匀带电细棒绕着与其垂直的轴以角速度 <span class="tex-math">\omega</span> 转动，设转轴经过细棒一端，并且 <span class="tex-math">\omega\ll c/L</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>写出转动细棒的电偶极矩；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>写出转动细棒电偶极辐射功率的平均值；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>写出转动细棒的磁偶极矩及磁偶极辐射功率的平均值。</p>
</dd>
</dl>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electrodynamics/2017-spring-final-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> (1) 由于 <span class="tex-math">p_0=\displaystyle\int_0^L\frac{Q}{L}r\,\mathrm{d}r=\frac{QL}{2}</span>，所以 <span class="tex-math">\vec{p}=\dfrac{QL}{2}\big(\hat{x}\cos\omega t+\hat{y}\sin\omega t\big)</span>，</p>
<p>写为复数形式为 <span class="tex-math">\vec{p}=\dfrac{QL}{2}\big(\hat{x}+i\hat{y}\big)e^{-i\omega t}</span></p>
<p>(2) 由于 <span class="tex-math">\dfrac{d\langle P\rangle}{d\Omega}=\dfrac{\omega^4\mu_0}{32\pi^2c}\big|\vec{p}\times\hat{r}\big|^2</span>，而 <span class="tex-math tex-display">\begin{align*}
\big|\vec{p}\times\hat{r}\big|^2&amp;=\vec{p}\cdot\vec{p}^{\,*}-\big(\vec{p}\cdot\hat{r}\big)\big(\vec{p}^{\,*}\cdot\hat{r}\big)=\frac{Q^2L^2}{4}\Big[\big(\hat{x}+i\hat{y}\big)\cdot\big(\hat{x}-i\hat{y}\big)-\big(\hat{x}\cdot\hat{r}+i\hat{y}\cdot\hat{r}\big)\big(\hat{x}\cdot\hat{r}-i\hat{y}\cdot\hat{r}\big)\Big]\\
&amp;=\frac{Q^2L^2}{4}\Big\{2-\Big[\big(\hat{x}\cdot\hat{r}\big)^2+\big(\hat{y}\cdot\hat{r}\big)^2\Big]\Big\}=\frac{Q^2L^2}{4}\Big\{2-\Big[1-\big(\hat{z}\cdot\hat{r}\big)^2\Big]\Big\}=\frac{Q^2L^2}{4}\big(1+\cos^2\theta\big)
\end{align*}</span> 因而 <span class="tex-math">\dfrac{d\langle P\rangle}{d\Omega}=\dfrac{\omega^4\mu_0Q^2L^2}{128\pi^2c}\big(1+\cos^2\theta\big)</span></p>
<p>又由于 <span class="tex-math">\displaystyle\int\big(1+\cos^2\theta\big)d\Omega=2\pi\int_0^{\pi}\big(1+\cos^2\theta\big)\sin\theta\, d\theta=2\pi\int_{-1}^{+1}\big(1+u^2\big)du=\frac{16\pi}{3}</span></p>
<p>所以 <span class="tex-math">\displaystyle\langle P\rangle=\int\frac{d\langle P\rangle}{d\Omega}d\Omega=\frac{\omega^4\mu_0Q^2L^2}{24\pi c}</span></p>
<p>(3) 磁偶极矩为 <span class="tex-math">\displaystyle\vec{m}=\frac12\int_0^L\vec{r}\times\frac{Q}{L}\vec{v}\,\mathrm{d}r=\frac{Q}{2L}\int_0^L\vec{r}\times\big(\vec{\omega}\times\vec{r}\big)dr=\hat{z}\frac{\omega Q}{2L}\int_0^Lr^2dr=\hat{z}\frac{\omega QL^2}{6}</span></p>
<p>由于 <span class="tex-math">\vec{m}</span> 不随时间变化，所以没有磁偶极辐射。</p>
</div>

### 第三题（20 分）

<div class="exam-body" v-pre>
<p>一根无限长电中性直导线载有如下描述的随时间变化的电流： <span class="tex-math tex-display">I(t)=\begin{cases}0 &amp; \text{for } t\le 0\\ I_0 &amp; \text{for } t&gt;0\end{cases}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>试确定到导线的距离为 <span class="tex-math">s</span> 的点处在 <span class="tex-math">t</span> 时刻的电磁场；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>在极限 <span class="tex-math">ct\to\infty</span> 下，电磁场趋于什么？在极限 <span class="tex-math">s\to0</span> 下，电磁场又趋于什么？</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 由于导线是电中性的，因而标量势为零。</p>
<p>设导线位于 <span class="tex-math">z</span> 轴上，则在 <span class="tex-math">P</span> 点的推迟矢量势为 <span class="tex-math tex-display">\vec{A}(s,t)=\hat{z}\frac{\mu_0}{4\pi}\int_{-\infty}^{+\infty}\frac{I(t_r)}{\mathbb{R}}dz=\hat{z}\frac{\mu_0I_0}{4\pi}\int\limits_{|z|\le\sqrt{c^2t^2-s^2}}\frac{dx}{\sqrt{s^2+z^2}}</span> 当 <span class="tex-math">t&lt;s/c</span> 时，矢量势为零，因而电磁场也为零。而当 <span class="tex-math">t\ge s/c</span> 时，有 <span class="tex-math tex-display">\begin{aligned}
\vec{A}(s,t)&amp;=\hat{z}\frac{\mu_0I_0}{5\pi}\times2\int_0^{\sqrt{c^2t^2-s^2}}\frac{dx}{\sqrt{s^2+z^2}}=\hat{z}\frac{\mu_0I_0}{2\pi}\Big[\ln\Big(z+\sqrt{s^2+z^2}\Big)\Big]_0^{\sqrt{c^2t^2-s^2}}\\
&amp;=\hat{z}\frac{\mu_0I_0}{2\pi}\ln\bigg(\frac{ct+\sqrt{c^2t^2-s^2}}{s}\bigg)
\end{aligned}</span> （式中 <span class="tex-math">5\pi</span> 原文如此。）</p>
<p>电场：<span class="tex-math">\vec{E}(s,t)=-\partial_t\vec{A}=-\hat{z}\dfrac{\mu_0I_0}{2\pi}\dfrac{c}{\sqrt{c^2t^2-s^2}}</span></p>
<p>磁场：<span class="tex-math">\vec{B}(s,t)=\nabla\times\vec{A}=-\hat{\phi}\partial_sA_z=+\hat{\phi}\dfrac{\mu_0I_0}{2\pi s}\dfrac{ct}{\sqrt{c^2t^2-s^2}}</span></p>
<p>(2) 当 <span class="tex-math">t\to\infty</span> 时回到了静态情形：<span class="tex-math">\vec{E}(s,t\to\infty)=0</span>  and  <span class="tex-math">\vec{B}(s,t\to\infty)=\hat{\phi}\dfrac{\mu_0I_0}{2\pi s}</span></p>
<p>当 <span class="tex-math">s\to0</span> 时：<span class="tex-math">\vec{E}(s\to0,t)=-\hat{z}\dfrac{\mu_0I_0}{2\pi t}</span>  and  <span class="tex-math">\vec{B}(s\to0,t)=+\hat{\phi}\dfrac{\mu_0I_0}{2\pi s}</span></p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electrodynamics/2017-spring-final-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
</div>

### 第四题（20 分）

<div class="exam-body" v-pre>
<div class="minipage">
<p>考察如图所示的矩形波导管：在 <span class="tex-math">z</span> 方向上无限长，横向尺度为 <span class="tex-math">L_x=2L</span>、<span class="tex-math">L_y=L</span>。设管壁为理想导体。</p>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electrodynamics/2017-spring-final-with-answers-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>试写出管壁上 <span class="tex-math">\vec{E}</span> 和 <span class="tex-math">\vec{B}</span> 满足的边界条件；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>试写出最低模式的电磁场 <span class="tex-math">\vec{E}</span> 与 <span class="tex-math">\vec{B}</span> 的表达式；</p>
<p>（提示：最低模式的电场只有 <span class="tex-math">y</span> 分量）</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>对于可以在波导管中传输的最低模式的电磁波，求其相速度以及群速度；</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>波导管中容许传播的波模很自然地可以分为两类，这两类分别是什么？物理上它们有什么不同？</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 由于管壁为理想导体，因而有边界条件 <span class="tex-math">\hat{n}\times\vec{E}\big|_S=0</span>  and  <span class="tex-math">\hat{n}\cdot\vec{B}\big|_S=0</span></p>
<p>其中 <span class="tex-math">\hat{n}</span> 垂直于管壁。或用电磁场在传播方向（<span class="tex-math">z</span> 轴）上的分量表示为 <span class="tex-math">\vec{E}_z\big|_S=0</span>  and  <span class="tex-math">\dfrac{\partial B_z}{\partial z}\Big|_S=0</span></p>
<p>(2) 由于最低模式电场只有 <span class="tex-math">y</span> 分量，故可设  <span class="tex-math">\vec{E}(\vec{r},t)=\hat{y}E(x,y)e^{i(hz-\omega t)}</span>  而  <span class="tex-math">\vec{B}(\vec{r},t)=\vec{B}(x,y)e^{i(hz-\omega t)}</span></p>
<p>由 Faraday 定律以及 Ampere-Maxwell 定律可得 <span class="tex-math">\nabla\times\vec{E}=+i\omega\vec{B}</span>  and  <span class="tex-math">\nabla\times\vec{B}=-\dfrac{i\omega}{c^2}\dfrac{\partial\vec{E}}{\partial t}</span></p>
<p>由其横向的分量方程得到 <span class="tex-math tex-display">\begin{array}{llll}
-ihE_y=i\omega B_x &amp; (\mathrm{I}a) \qquad\qquad &amp; \partial_yB_z=0 &amp; (\mathrm{I}c)\\[4pt]
B_y=0 &amp; (\mathrm{I}b) &amp; ihB_x-\partial_xB_z=-\big(i\omega/c^2\big)E_y &amp; (\mathrm{I}d)
\end{array}</span> 其中，<span class="tex-math">(\mathrm{I}c)</span> 意味着 <span class="tex-math">B_z=B_z(x)</span>，而由 <span class="tex-math">(\mathrm{I}a)</span> 与 <span class="tex-math">(\mathrm{I}d)</span> 得到 <span class="tex-math tex-display">B_x=i\frac{h}{\gamma^2}\frac{\partial B_z}{\partial x}\quad(\mathrm{II}a)\qquad\text{and}\qquad E_y=-\frac{\omega}{h}B_x=-i\frac{\omega}{\gamma^2}\frac{\partial B_z}{\partial x}\quad(\mathrm{II}b)</span> 其中 <span class="tex-math">\gamma^2=\dfrac{\omega^2}{c^2}-h^2 \quad (\mathrm{III})</span></p>
<p>利用 <span class="tex-math">(\mathrm{II}a)</span> 式以及 <span class="tex-math">\nabla\cdot\vec{B}=0</span> 可以得到 <span class="tex-math">B_z(x)</span> 满足的方程： <span class="tex-math tex-display">\frac{ih}{\gamma^2}\frac{\partial^2B_z(x)}{\partial x^2}+ihB_z(x)=0\quad\Rightarrow\quad\frac{\partial^2B_z(x)}{\partial x^2}+\gamma^2B_z(x)=0</span> 其满足边界条件 <span class="tex-math">\dfrac{\partial B_z}{\partial n}\Big|_S=0</span> that is <span class="tex-math">\dfrac{\partial B_z}{\partial x}\Big|_{x=0,2L}=0</span></p>
<p>的解为 <span class="tex-math">B_z=B_0\cos\gamma x</span>，其中 <span class="tex-math">\gamma=\pi/(2L)</span>。因此，在该模式下波导管中的电磁场为 <span class="tex-math tex-display">B_z=B_0\cos\frac{\pi x}{2L}e^{i(hz-\omega t)},\quad B_x=-i\frac{2hL}{\pi}B_0\sin\frac{\pi x}{2L}e^{i(hz-\omega t)},\quad E_y=i\frac{2\omega L}{\pi}B_0\sin\frac{\pi x}{2L}e^{i(hz-\omega t)}</span></p>
<p>(3) 最低模式的色散关系可由 (III) 以及 <span class="tex-math">\gamma=\pi/(2L)</span> 得到：<span class="tex-math">\omega=c\sqrt{h^2+\pi^2/(4L^2)}</span></p>
<p>相速度为 <span class="tex-math">v_p=\dfrac{\omega}{h}=c\sqrt{1+\pi^2/(4h^2L^2)}</span>；群速度为 <span class="tex-math">v_g=\dfrac{\partial\omega}{\partial h}=\dfrac{c}{\sqrt{1+\pi^2/(4h^2L^2)}}=\dfrac{c^2}{v_p}</span></p>
<p>(4) 波导管中的行波可分为两类：横电（TE：<span class="tex-math">E_z=0</span>）与横磁（TM：<span class="tex-math">B_z=0</span>）</p>
</div>

### 第五题（20 分）

<div class="exam-body" v-pre>
<p>两重叠的无限长均匀线电荷分布于 <span class="tex-math">K</span> 系的 <span class="tex-math">x</span> 轴上。相对于 <span class="tex-math">K</span> 系，线 <span class="tex-math">a</span> 静止而线 <span class="tex-math">b</span> 以速度 <span class="tex-math">(3/5)c</span> 沿着 <span class="tex-math">x</span> 轴正方向运动，并且 <span class="tex-math">K</span> 系中测量的线 <span class="tex-math">a</span> 与线 <span class="tex-math">b</span> 的线电荷密度等量异号，即 <span class="tex-math">\lambda_a=\lambda=-\lambda_b</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>试写出 <span class="tex-math">K</span> 系中的电场 <span class="tex-math">\vec{E}</span> 与磁场 <span class="tex-math">\vec{B}</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>试写出到 <span class="tex-math">x</span> 轴的距离为 <span class="tex-math">s</span> 的静止检验点电荷 <span class="tex-math">+q</span> 受到的合力；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>已知在 <span class="tex-math">K'</span> 系中线 <span class="tex-math">b</span> 静止，试写出 <span class="tex-math">K'</span> 系的电场 <span class="tex-math">E'</span> 与磁场 <span class="tex-math">\vec{B}'</span>；</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>在 <span class="tex-math">K'</span> 系，(2) 问在 <span class="tex-math">K</span> 系中静止的检验电荷 <span class="tex-math">+q</span> 向后运动，试写出在 <span class="tex-math">K'</span> 系中 <span class="tex-math">+q</span> 受到的电力、磁力以及合力。</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 在 <span class="tex-math">K</span> 系中，由于导线整体电中性，因此 <span class="tex-math">\vec{E}=0</span>。净电流为 <span class="tex-math">I=-\lambda\dfrac35c</span>，所以磁场 <span class="tex-math tex-display">\vec{B}=\frac{\mu_0I}{2\pi s}\hat{\phi}=-\frac{3\mu_0c\lambda}{10\pi s}\hat{\phi}\text{，其中 } s=\sqrt{y^2+z^2}\text{。}</span></p>
<p>(2) 作用于检验电荷上的电力与磁力均为零，合力为零。</p>
<p>(3) 在 <span class="tex-math">K'</span> 系中，两线的电荷密度大小不相等： <span class="tex-math tex-display">\lambda'_a=\frac{\lambda}{\sqrt{1-(3/5)^2}}=\frac54\lambda\quad\text{and}\quad\lambda'_b=-\lambda\sqrt{1-(3/5)^2}=-\frac45\lambda</span> 净电荷密度为 <span class="tex-math">\lambda'=\lambda'_a+\lambda'_b=\dfrac{9}{20}\lambda</span>，净电流为 <span class="tex-math">I'=\lambda'_a\Big(-\dfrac35c\Big)=-\dfrac34\lambda c</span>，所以 <span class="tex-math tex-display">\vec{E}'=\frac{\mu_0c^2\lambda'}{2\pi s}\hat{s}=\frac{9\mu_0c^2\lambda}{40\pi s}\hat{s},\qquad\vec{B}'=\frac{\mu_0I'}{2\pi s}\hat{\phi}=-\frac{3\mu_0c\lambda}{8\pi s}\hat{\phi}</span> 也可 <span class="tex-math">\vec{E}'=\gamma\vec{v}\times\vec{B}</span> 以及 <span class="tex-math">\vec{B}'=\gamma\vec{B}</span> 直接求得，其中 <span class="tex-math">\gamma=1\Big/\sqrt{1-(3/5)^2}=5/4</span>。</p>
<p>(4) 检验电荷 <span class="tex-math">q</span> 以速度 <span class="tex-math">(3/5)c</span> 向后运动，受到的电力为 <span class="tex-math">q\vec{E}'=\dfrac{9\mu_0c^2\lambda q}{40\pi s}\hat{s}</span></p>
<p>磁力为 <span class="tex-math">q\Big(-\dfrac35c\Big)\hat{x}\times\vec{B}'=-\dfrac{9\mu_0c^2\lambda q}{40\pi s}\hat{s}</span></p>
<p>合力为零（正如相对性原理预期：粒子在一个惯性系中匀速直线运动，在另一个惯性中也是如此）。</p>
</div>
