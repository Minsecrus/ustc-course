---
title: "2024 年春季学期电动力学期末试卷参考解答"
---

# 2024 年春季学期电动力学期末试卷参考解答

<div class="exam-links">

阅读：[试题](/physics/electrodynamics/2024-spring-final) / **答案** / [试题+答案](/physics/electrodynamics/2024-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/pdf/2024-spring-final-answers.pdf) · [⬇️ 下载 PDF（84 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/electrodynamics/pdf/2024-spring-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/latex/2024-spring-final/2024-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/raw/2024-spring-final.pdf)

</div>

## 简答（40分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>此拉氏密度具有规范变换<span class="tex-math">A_\mu(x)\to A'_\mu(x)=A_\mu(x)+\partial_\mu\alpha(x)</span>下的不变性。所以，它适用于任一规范。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>电偶极子的电荷体密度为<span class="tex-math">\rho(\bm{r})=-\bm{p}\cdot\bm{\nabla}\delta^{(3)}(\bm{r})</span>. 电场强度分布的散度与旋度分别为<span class="tex-math">\bm{\nabla}\cdot\bm{E}(\bm{r})=-\bm{p}\cdot\bm{\nabla}\delta^{(3)}(\bm{r})/\epsilon_0</span>和<span class="tex-math">\bm{\nabla}\times\bm{E}(\bm{r})=0</span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>磁偶极子与外磁场之间的相互作用有效势能为<span class="tex-math">U=-\bm{\mu}\cdot\bm{B}</span>. 所以，外磁场施加给磁偶极子的洛伦兹力是：<span class="tex-math">\bm{F}=-\bm{\nabla}U=\bm{\nabla}(\bm{\mu}\cdot\bm{B})</span>. 答案<span class="tex-math">\bm{F}=(\bm{\mu}\cdot\bm{\nabla})\bm{B}</span>也算正确.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>库仑规范中有推迟势： <span class="tex-math tex-display">\bm{A}(t,\bm{x})=\frac{\mu_0}{4\pi}\int_V\mathrm{d}^3x'\,\frac{\bm{j}_T(t-|\bm{x}-\bm{x}'|/c,\ \bm{x}')}{|\bm{x}-\bm{x}'|}</span> 式中<span class="tex-math">\bm{j}_T(t',\bm{x}')</span>是电流密度矢量的横分量(无散分量)。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>理想导体的特点是体内无电磁场分布。所以，电磁波在绝缘电磁介质和导体分界面<span class="tex-math">S</span>上的边界条件是： <span class="tex-math tex-display">\bm{n}\times\bm{E}_1\Big|_S=0,\qquad \frac{\partial E_{1n}}{\partial n}\Big|_S=0,\qquad \bm{n}\times\bm{H}_1\Big|_S=\bm{\alpha}</span> 式中<span class="tex-math">\bm{n}</span>为分界面的单位法矢量，从导体指向介质。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>时空平移对称性。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p><span class="tex-math">w</span>的取值与惯性系的选择无关。这是因为 <span class="tex-math tex-display">w=\frac{1}{2}\epsilon_0\left(\bm{E}^2-\frac{\bm{B}^2}{\mu_0\epsilon_0}\right)=\frac{1}{2}\epsilon_0\left(\bm{E}^2-c^2\bm{B}^2\right)</span> 是一个4-标量。因为<span class="tex-math">w\neq-\Theta^{00}</span>，不能把<span class="tex-math">w</span>解释为电磁场的能量体密度。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>利用电磁学恒等式 <span class="tex-math tex-display">\int_V\mathrm{d}^3x(x_iJ_j+x_jJ_i)=\frac{1}{3}\dot{\widetilde{\mathscr{D}}}_{ij}</span> 可知： <span class="tex-math tex-display">\begin{align*}
\int_V\mathrm{d}^3x\ x_iJ_j&amp;=\frac{1}{2}\int_V\mathrm{d}^3x(x_iJ_j-x_jJ_i)+\frac{1}{2}\int_V\mathrm{d}^3x(x_iJ_j+x_jJ_i)\\
&amp;=\epsilon_{ijk}\left[\frac{1}{2}\int_V\mathrm{d}^3x\ \bm{r}\times\bm{J}(t,\bm{r})\right]^k+\frac{1}{6}\dot{\widetilde{\mathscr{D}}}_{ij}\\
&amp;=\epsilon_{ijk}m^k+\frac{1}{6}\dot{\widetilde{\mathscr{D}}}_{ij}
\end{align*}</span> 式中 <span class="tex-math tex-display">\bm{m}=\frac{1}{2}\int_V\mathrm{d}^3x\ \bm{r}\times\bm{J}(t,\bm{r})</span> 是电流分布的磁偶极矩矢量。</p>
</dd>
</dl>
</div>

## 计算（60分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>9.</span></dt>
<dd>
<p>电磁场的能量体密度和能流密度矢量分别是 <span class="tex-math tex-display">u=\frac{1}{2}\epsilon_0\bm{E}^2+\frac{1}{2\mu_0}\bm{B}^2,\qquad \bm{S}=\frac{1}{\mu_0}\bm{E}\times\bm{B}</span> 所以， <span class="tex-math tex-display">\begin{align*}
\bm{S}^2&amp;=\frac{1}{\mu_0^2}(\bm{E}\times\bm{B})\cdot(\bm{E}\times\bm{B})=\frac{1}{\mu_0^2}\bm{E}\cdot\Big[\bm{B}\times(\bm{E}\times\bm{B})\Big]\\
&amp;=\frac{1}{\mu_0^2}\bm{E}\cdot\Big[\bm{B}^2\bm{E}-(\bm{E}\cdot\bm{B})\bm{B}\Big]\\
&amp;=\frac{1}{\mu_0^2}\Big[\bm{E}^2\bm{B}^2-(\bm{E}\cdot\bm{B})^2\Big]
\end{align*}</span> <span class="tex-math tex-display">u^2=\frac{1}{4\mu_0^2}\left(\bm{B}^2+\frac{\bm{E}^2}{c^2}\right)^2=\frac{1}{4\mu_0^2}\left(\bm{B}^2-\frac{\bm{E}^2}{c^2}\right)^2+\frac{1}{\mu_0^2c^2}\bm{E}^2\bm{B}^2</span> 以上两式联立可知： <span class="tex-math tex-display">\bm{S}^2-c^2u^2=-\frac{1}{\mu_0^2}(\bm{E}\cdot\bm{B})^2-\frac{c^2}{4\mu_0^2}\left(\bm{B}^2-\frac{\bm{E}^2}{c^2}\right)^2</span> 注意到<span class="tex-math">\bm{E}\cdot\bm{B}</span>和<span class="tex-math">\bm{B}^2-\bm{E}^2/c^2</span>是两个著名的4-标量，我们得到结论：<span class="tex-math">\bm{S}^2-c^2u^2</span>在洛伦兹推动变换下保持不变。</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>振荡偶极子的电偶极矩矢量可写成如下复数形式， <span class="tex-math tex-display">\bm{p}=\bm{p}_0e^{-i\omega t}=ql\bm{e}_3e^{-i\omega t}</span> 它激发的电偶极辐射电磁场的推迟矢势为： <span class="tex-math tex-display">\begin{align*}
\bm{A}(t,\bm{r})&amp;=\frac{\mu_0e^{ikR}}{4\pi R}\dot{\bm{p}}\\
&amp;=-i\frac{\mu_0\omega\ ql\ e^{i(kR-\omega t)}}{4\pi R}\bm{e}_3\\
&amp;=-i\frac{\mu_0\omega\ ql\ e^{i(kR-\omega t)}}{4\pi R}\big(\cos\theta\bm{e}_R-\sin\theta\bm{e}_\theta\big)
\end{align*}</span> 辐射场的磁感应强度与电场强度分别为： <span class="tex-math tex-display">\begin{align*}
\bm{B}(t,\bm{r})&amp;=\bm{\nabla}\times\bm{A}(t,\bm{r})\\
&amp;=ik\bm{e}_R\times\bm{A}(t,\bm{r})\\
&amp;=\frac{\mu_0\omega^2\ ql\ e^{i(kR-\omega t)}}{4\pi cR}\bm{e}_R\times\big(\cos\theta\bm{e}_R-\sin\theta\bm{e}_\theta\big)\\
&amp;=-\frac{\mu_0\omega^2\ ql\ e^{i(kR-\omega t)}}{4\pi cR}\sin\theta\bm{e}_\phi\\
\bm{E}(t,\bm{r})&amp;=\frac{ic^2}{\omega}\bm{\nabla}\times\bm{B}(t,\bm{r})\\
&amp;=-c\bm{e}_R\times\bm{B}(t,\bm{r})\\
&amp;=-\frac{\mu_0\omega^2\ ql\ e^{i(kR-\omega t)}}{4\pi R}\sin\theta\bm{e}_\theta
\end{align*}</span> <span class="tex-math">t&gt;0</span>时刻能流密度矢量的瞬时值是： <span class="tex-math tex-display">\bm{S}(t,\bm{r})=\frac{1}{\mu_0}\bm{E}(t,\bm{r})\times\bm{B}(t,\bm{r})=\frac{\mu_0\omega^4q^2l^2\sin^2\theta}{16\pi^2cR^2}\bm{e}_R\cos^2(kR-\omega t)</span> 相应的辐射功率瞬时值是： <span class="tex-math tex-display">P=\oint_S R^2\mathrm{d}\Omega\bm{e}_R\cdot\bm{S}(t,\bm{r})=\frac{\mu_0\omega^4q^2l^2}{6\pi c}\cos^2(kR-\omega t)</span> 其在一个周期内的平均值是： <span class="tex-math tex-display">\langle P\rangle=\frac{\omega}{2\pi}\int_0^{2\pi/\omega}P\mathrm{d}t=\frac{\mu_0\omega^4q^2l^2}{12\pi c}</span></p>
</dd>
<dt><span>11.</span></dt>
<dd>
<p>电场强度复矢量的实部是： <span class="tex-math tex-display">\bm{E}(\bm{r},t)=E_0\Big[\bm{e}_1\cos(\omega t-kz)-\bm{e}_2\sin(\omega t-kz)\Big]</span> 我们看到：若较早时刻<span class="tex-math">t_1</span>的位相<span class="tex-math">\omega t_1-kz=0</span>，则<span class="tex-math">\bm{E}=E_0\bm{e}_1</span>. 若下一时刻<span class="tex-math">t_2</span>的位相<span class="tex-math">\omega t_2-kz=\pi/2</span>，则<span class="tex-math">\bm{E}=-E_0\bm{e}_2</span>. 这表明逆着电磁波传播方向看，电场强度矢量以角速度<span class="tex-math">\omega</span>顺时针旋转。所以，此平面电磁波的极化特性是右旋偏振。</p>
<p>对于时谐电磁波而言，Faraday电磁感应定律表达为： <span class="tex-math tex-display">\bm{\nabla}\times\bm{E}(\bm{r},t)=i\omega\bm{B}(\bm{r},t),\qquad \rightsquigarrow\quad \bm{B}(\bm{r},t)=-\frac{i}{\omega}\bm{\nabla}\times\bm{E}(\bm{r},t)</span> 此平面电磁波的磁感应强度和平均能流密度矢量分别为： <span class="tex-math tex-display">\begin{align*}
\bm{B}(\bm{r},t)&amp;=\frac{k}{\omega}\bm{e}_3\times E_0(\bm{e}_1-i\bm{e}_2)\exp[i(kz-\omega t)]\\
&amp;=\frac{E_0}{c}(\bm{e}_2+i\bm{e}_1)\exp[i(kz-\omega t)]\\
\langle\bm{S}\rangle&amp;=\frac{1}{2\mu_0}\mathrm{Re}\Big[\bm{E}^*(\bm{r},t)\times\bm{B}(\bm{r},t))\Big]\\
&amp;=\frac{E_0^2}{2\mu_0c}\mathrm{Re}\big[(\bm{e}_1+i\bm{e}_2)\times(\bm{e}_2+i\bm{e}_1)\big]\\
&amp;=\frac{E_0^2}{\mu_0c}\ \bm{e}_3
\end{align*}</span> 注意到场强与电磁势之间的关系，<span class="tex-math">\bm{E}=-\bm{\nabla}\phi-\partial_t\bm{A}</span>，<span class="tex-math">\bm{B}=\bm{\nabla}\times\bm{A}</span>. 我们可以试设此平面电磁波的标势<span class="tex-math">\phi=0</span>，矢势满足<span class="tex-math">\bm{E}=i\omega\bm{A}</span>. 换言之， <span class="tex-math tex-display">\phi(t,\bm{r})=0,\qquad \bm{A}(t,\bm{r})=-\frac{i}{\omega}E_0(\bm{e}_1-i\bm{e}_2)\exp[i(kz-\omega t)]</span> 显然，这组电磁势是在库仑规范中写出的，<span class="tex-math">\bm{\nabla}\cdot\bm{A}(t,\bm{r})=0</span>. 也可以认为选择的是Lorenz规范.</p>
</dd>
</dl>
</div>
