---
title: "2021 年秋季学期电磁学期末试卷（B 卷）参考解答"
---

# 2021 年秋季学期电磁学期末试卷（B 卷）参考解答

<div class="exam-links">

[试题](/physics/electromagnetism/2021-fall-final-b) / **答案** / [试题+答案](/physics/electromagnetism/2021-fall-final-b-with-answers) · [下载 PDF（94 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/electromagnetism/pdf/2021-fall-final-b-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electromagnetism/latex/2021-fall-final-b/2021-fall-final-b.tex)

</div>

## 第一题单选题（30 分，共 10 题，每题 3 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>A</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>A</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>A</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>C</p>
</dd>
</dl>
</div>

## 第二题简答题（20 分，共 2 题，每题 10 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
</dd>
<dt><span>2.</span></dt>
<dd>
</dd>
</dl>
</div>

## 第三题计算题（50 分，共 3 题）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（1）内外圆柱面的电荷面密度为： <span class="tex-math tex-display">\sigma_1=\frac{Q}{2\pi ah},\quad\sigma_2=-\frac{Q}{2\pi bh}</span> 两个圆柱面转动形成面电流密度 <span class="tex-math">i</span>， <span class="tex-math tex-display">i_1=\sigma_1v=\sigma_1\omega a=\frac{Q}{2\pi ah}\omega a=\frac{Q\omega}{2\pi h}</span> <span class="tex-math tex-display">i_2=\sigma_2v=\sigma_2\omega b=-\frac{Q}{2\pi bh}\omega b=-\frac{Q\omega}{2\pi h}</span> 两个圆柱面的面电流等效于两个螺线管，对应的 <span class="tex-math">nI=i</span>，不考虑边缘效应，螺线管只在内部产生磁场，因此有： <span class="tex-math tex-display">\vec B_1=\vec B_1'+\vec B_2'=\left(\mu_0i_1+\mu_0i_2\right)\vec e_z=\left(\frac{\mu_0Q\omega}{2\pi h}-\frac{\mu_0Q\omega}{2\pi h}\right)\vec e_z=0,\quad r&lt;a</span> <span class="tex-math tex-display">\vec B_2=\vec B_1'+\vec B_2'=0+\mu_0i_2\vec e_z=-\frac{\mu_0Q\omega}{2\pi h}\vec e_z,\quad a&lt;r&lt;b</span> <span class="tex-math tex-display">\vec B_3=\vec B_1'+\vec B_2'=0+0=0,\quad r&gt;b</span></p>
<p>（2）先计算电场力：根据高斯定理 <span class="tex-math">\displaystyle\oiint_S\vec E\cdot d\vec S=\frac{Q}{\varepsilon_0}</span>，可以计算出三个区域的电场强度。 <span class="tex-math tex-display">2\pi rhE_1=0\quad\Rightarrow\quad E_1=0,\quad r&lt;a</span> <span class="tex-math tex-display">2\pi rhE_2=\frac{Q}{\varepsilon_0}\quad\Rightarrow\quad\vec E_2=\frac{Q}{2\pi\varepsilon_0h}\frac1r\vec e_r,\quad a&lt;r&lt;b</span> <span class="tex-math tex-display">2\pi rhE_3=\frac{Q-Q}{\varepsilon_0}\quad\Rightarrow\quad E_3=0,\quad r&gt;b</span> 内圆柱面单位面积的静电力为： <span class="tex-math tex-display">f_{Ea}=\frac12\left(E_1\left(r=a^-\right)+E_2\left(r=a^+\right)\right)\sigma=\frac{Q}{4\pi\varepsilon_0h}\frac1a\cdot\frac{Q}{2\pi ah}=\frac{Q^2}{8\pi^2\varepsilon_0a^2h^2}\text{，方向沿径向向外}</span> 外圆柱面单位面积的静电力为： <span class="tex-math tex-display">f_{Eb}=\frac12\left(E_2\left(r=b^-\right)+E_3\left(r=b^+\right)\right)\sigma=-\frac{Q^2}{8\pi^2\varepsilon_0b^2h^2}\text{，方向沿径向向内}</span> 再计算磁场力。</p>
<p>内圆柱面单位面积的磁场力为： <span class="tex-math tex-display">\vec f_{Ba}=\sigma_1\vec v\times\left(\frac{\vec B_1+\vec B_2}{2}\right)=\frac{Q}{2\pi ah}\omega a\vec e_\varphi\times\frac12\left(-\frac{\mu_0Q\omega}{2\pi h}\vec e_z\right)=-\frac{\mu_0Q^2\omega^2}{8\pi^2h^2}\vec e_r</span> 外圆柱面单位面积的磁场力为： <span class="tex-math tex-display">\vec f_{Bb}=\sigma_2\vec v\times\left(\frac{\vec B_2+\vec B_3}{2}\right)=\frac{-Q}{2\pi bh}\omega b\vec e_\varphi\times\frac12\left(-\frac{\mu_0Q\omega}{2\pi h}\vec e_z\right)=+\frac{\mu_0Q^2\omega^2}{8\pi^2h^2}\vec e_r</span> 只需比较外圆柱面的电场力与磁场力，因为 <span class="tex-math">c^2=\dfrac{1}{\varepsilon_0\mu_0}</span>，所以有： <span class="tex-math tex-display">\left|\frac{f_{Eb}}{f_{Bb}}\right|=\frac{\dfrac{Q^2}{8\pi^2\varepsilon_0b^2h^2}}{\dfrac{\mu_0Q^2\omega^2}{8\pi^2h^2}}=\frac{1}{\varepsilon_0\mu_0b^2\omega^2}=\frac{c^2}{v_b^2}</span></p>
<p>（3）由于磁场只局限在两个圆柱面之间，而且为均匀磁场，因此磁能为： <span class="tex-math tex-display">W_B=\frac{1}{2\mu_0}B^2\cdot\pi\left(b^2-a^2\right)h=\frac{1}{2\mu_0}\left(\frac{\mu_0Q\omega}{2\pi h}\right)^2\pi\left(b^2-a^2\right)h=\frac{\mu_0Q^2\omega^2}{8\pi h}\left(b^2-a^2\right)</span></p>
<p>（4）圆柱面转动形成的电流强度为：<span class="tex-math">I=ih=\dfrac{Q\omega}{2\pi h}\cdot h=\dfrac{Q\omega}{2\pi}</span></p>
<p>内圆柱面，根据磁能的表达式：<span class="tex-math">W_{Ba}=\dfrac12L_aI^2</span>， <span class="tex-math tex-display">W_{Ba}=\frac{1}{2\mu_0}B_1'^2\cdot\pi a^2h=\frac{1}{2\mu_0}\left(\frac{\mu_0Q\omega}{2\pi h}\right)^2\pi a^2h=\frac{\mu_0Q^2\omega^2a^2}{8\pi h}</span> 求得内圆柱面自感系数为： <span class="tex-math tex-display">L_a=\frac{2W_{Ba}}{I^2}=\frac{2\cdot\dfrac{\mu_0Q^2\omega^2}{8\pi h}a^2}{\left(\dfrac{Q\omega}{2\pi}\right)^2}=\frac{\mu_0\pi}{h}a^2</span> <strong>【另解】</strong>内圆柱面截面的磁通量为： <span class="tex-math tex-display">\Phi_a=\pi a^2B_1'=\pi a^2\frac{\mu_0Q\omega}{2\pi h}=\frac{\mu_0Q\omega}{2h}a^2</span> <span class="tex-math tex-display">L_a=\frac{\Phi_a}{I}=\frac{\mu_0Q\omega}{2h}a^2\cdot\frac{2\pi}{Q\omega}=\frac{\mu_0\pi}{h}a^2</span> 对外圆柱面有： <span class="tex-math tex-display">W_{Bb}=\frac{1}{2\mu_0}B_2'^2\cdot\pi b^2h=\frac{1}{2\mu_0}\left(\frac{\mu_0Q\omega}{2\pi h}\right)^2\pi b^2h=\frac{\mu_0Q^2\omega^2b^2}{8\pi h}</span> <span class="tex-math tex-display">L_b=\frac{2W_{Bb}}{I^2}=\frac{2\cdot\dfrac{\mu_0Q^2\omega^2}{8\pi h}b^2}{\left(\dfrac{Q\omega}{2\pi}\right)^2}=\frac{\mu_0\pi}{h}b^2</span> 现在求两个圆柱面之间的互感系数：外部圆柱的电流 <span class="tex-math">I</span> 在内部圆柱面中产生的磁感应强度为： <span class="tex-math tex-display">\vec B_2'=\mu_0\vec i_2=-\frac{\mu_0Q\omega}{2\pi h}\vec e_z,\quad r&lt;a</span> 磁通量为： <span class="tex-math tex-display">\Phi_{ab}=\pi a^2B_2'=\pi a^2\frac{\mu_0Q\omega}{2\pi h}=\frac{\mu_0Q\omega}{2h}a^2</span> <span class="tex-math tex-display">M=\frac{\Phi_{ab}}{I}=\frac{\mu_0Q\omega}{2h}a^2\cdot\frac{2\pi}{Q\omega}=\frac{\mu_0\pi}{h}a^2</span> <span class="tex-math tex-display">M^2&lt;L_1L_2</span> <strong>【另解】</strong>由于互感磁能为 <span class="tex-math tex-display">W_{ab}=W_B-W_{Ba}-W_{Bb}=-\frac{\mu_0\omega^2Q^2}{4\pi h}a^2=MI^2</span> 所以互感系数为 <span class="tex-math tex-display">M=\frac{W_{ab}}{I^2}=-\mu_0\frac{\pi a^2}{h}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（1）由题目已知球内磁场为均匀的，因此只需求出球心处的磁感应强度。 磁化球表面的磁化电流为： <span class="tex-math tex-display">\vec i=\vec n\times\vec M=M\sin\theta\vec e_\phi</span> 球面圆环带上的电流为：<span class="tex-math">dI=M\sin\theta R\,d\theta</span>，该圆环电流在球心处的磁感应强度为： <span class="tex-math tex-display">dB_0=\frac{\mu_0}{2}\frac{r^2dI}{\left(z^2+r^2\right)^{3/2}}=\frac{\mu_0}{2}\frac{R^2\sin^2\theta M\sin\theta R\,d\theta}{\left(R^2\sin^2\theta+R^2\cos^2\theta\right)^{3/2}}=\frac{\mu_0}{2}\sin^3\theta M\,d\theta</span> <span class="tex-math tex-display">\begin{aligned}
B_0&amp;=\frac{\mu_0M}{2}\int_0^\pi\sin^3\theta\,d\theta=-\frac{\mu_0M}{2}\int_0^\pi\sin^2\theta\,d\cos\theta=-\frac{\mu_0M}{2}\int_0^\pi\left(1-\cos^2\theta\right)d\cos\theta\\
&amp;=-\frac{\mu_0M}{2}\left(\cos\theta-\frac13\cos^3\theta\right)\bigg|_0^\pi=-\frac{\mu_0M}{2}\left[\left(-1-\frac13(-1)\right)-\left(1-\frac13\right)\right]=-\frac{\mu_0M}{2}\left(-\frac43\right)=\frac23\mu_0M
\end{aligned}</span> 球内磁场各处大小均与球心处磁感应强度的值相同，方向均沿 <span class="tex-math">M</span> 方向。</p>
<p>磁化球等效于一个磁矩，该磁矩为： <span class="tex-math tex-display">\vec m=\vec MV=\frac43\pi R^3\vec M</span> 球外的磁感应强度为该磁矩产生，因此为： <span class="tex-math tex-display">\vec B_{\text{外}}=\frac{\mu_0}{4\pi}\left[\frac{3\left(\vec m\cdot\vec r\right)}{r^5}\vec r-\frac{\vec m}{r^3}\right]</span> <strong>【另解】</strong>磁化球等效于一个磁矩，该磁矩为： <span class="tex-math tex-display">\vec m=\vec MV=\frac43\pi R^3\vec M</span> 设球内外的磁感应强度分别为 <span class="tex-math">\vec B_{\text{内}}=B_0\hat z</span> 和 <span class="tex-math tex-display">\vec B_{\text{外}}=\frac{\mu_0}{4\pi r^3}\left[3\left(\vec m\cdot\hat r\right)\hat r-\vec m\right]=\mu_0M\frac{R^3}{3r^3}\left[\left(2\cos\theta\right)\hat r+\left(\sin\theta\right)\hat\theta\right]</span> 由磁感应强度的法向分量连续，<span class="tex-math">\hat r\cdot\left(\vec B_{\text{外}}-\vec B_{\text{内}}\right)_{r=R}=0</span>，得到 <span class="tex-math tex-display">B_0=\frac23\mu_0M</span></p>
<p>（2）磁介质球在均匀的外磁场中将被磁化，假设磁化强度为 <span class="tex-math">M</span>，对顺磁性材料，则磁介质内部（球心）的总磁感应强度为： <span class="tex-math tex-display">\vec B=\vec B_0+\vec B'=\vec B_0+\frac23\mu_0\vec M</span> 根据磁介质的特性方程： <span class="tex-math tex-display">\vec M=\left(\mu_r-1\right)\vec H=\left(\mu_r-1\right)\frac{\vec B}{\mu_0\mu_r}</span> 有 <span class="tex-math tex-display">\vec B=\vec B_0+\frac23\mu_0\left(\mu_r-1\right)\frac{\vec B}{\mu_0\mu_r}=B_0+\frac{2\left(\mu_r-1\right)}{3\mu_r}\vec B</span> 因此 <span class="tex-math tex-display">\vec B=\frac{3\mu_r}{\mu_r+2}\vec B_0</span> 磁化强度为 <span class="tex-math tex-display">\vec M=\left(\mu_r-1\right)\frac{\vec B}{\mu_0\mu_r}=\left(\mu_r-1\right)\frac{1}{\mu_0\mu_r}\cdot\frac{3\mu_r}{\mu_r+2}\vec B_0=\frac{3\left(\mu_r-1\right)}{\mu_0\left(\mu_r+2\right)}\vec B_0</span> 球外的磁感应强度等效于一个放在球心的磁矩 <span class="tex-math">\vec m=\vec MV=\dfrac{4\pi\left(\mu_r-1\right)R^3}{\mu_0\left(\mu_r+2\right)}\vec B_0</span> 和一个均匀磁场 <span class="tex-math">\vec B_0</span> 叠加，即 <span class="tex-math tex-display">\vec B_{\text{外}}=\frac{\mu_0}{4\pi}\left[\frac{3\left(\vec m\cdot\vec r\right)}{r^5}\vec r-\frac{\vec m}{r^3}\right]+\vec B_0</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（1）取垂直于电容器极板方向为 <span class="tex-math">z</span> 方向，即极板沿 <span class="tex-math">z</span> 轴运动，电容为： <span class="tex-math tex-display">C=\frac{\varepsilon_0\pi R^2}{h_0+vt}</span> 两个极板之间的电势差为： <span class="tex-math tex-display">V=\frac{Q_0}{C}=Q_0\frac{h_0+vt}{\varepsilon_0\pi R^2}</span> 电场强度为： <span class="tex-math tex-display">E=\frac Vh=\frac{Q_0}{\varepsilon_0\pi R^2}</span> 由于电量保持恒定，因此，两个极板之间的位移电流为零，此外两个极板之间的传导电流也为零，所以，两个极板之间的磁感应强度为零。（说明：此时电容器内部存储的静电能是增加的， <span class="tex-math">W_E=\dfrac{Q_0^2}{2C}=\dfrac{Q_0^2}{2\varepsilon_0\pi R^2}\left(h_0+vt\right)</span>，<span class="tex-math">\dfrac{dW_E}{dt}=\dfrac{Q_0^2}{2\varepsilon_0\pi R^2}vt</span><span class="exam-errata">（勘误：疑为 <span class="tex-math">\dfrac{Q_0^2}{2\varepsilon_0\pi R^2}v</span>）</span>，增加的能量来自于移动极板的外力做功，由于极板匀速运动，外力必须等于极板的静电力，证明略。）</p>
<p><strong>【另解】</strong>由于忽略边缘效应，因此，空间中磁场可以认为是电荷均匀分布的无限大平面垂直于平面运动时所产生的。而速度 <span class="tex-math">v</span> 很小，因此，磁场与电流满足 BS 定律。而由于每一个与极板垂直的平面均为电流分布的对称平面，由此可断定，空间各点的磁感应强度为零。</p>
<p>（2）两个极板之间接上电源，电压不变，即： <span class="tex-math tex-display">\vec E=-\frac Uh\vec e_z=-\frac{U}{h_0+vt}\vec e_z</span> 电场随时间变化，因此有位移电流，对应产生的磁感应强度为： <span class="tex-math tex-display">2\pi rB=\mu_0I_D=\pi\mu_0r^2\frac{dD}{dt}=\pi\varepsilon_0\mu_0r^2U\frac{v}{\left(h_0+vt\right)^2}</span> <span class="tex-math tex-display">\vec B=\frac{\varepsilon_0\mu_0rU}{2}\frac{v}{\left(h_0+vt\right)^2}\vec e_\varphi=\frac{rU}{2c^2}\frac{v}{\left(h_0+vt\right)^2}\vec e_\varphi</span> <span class="tex-math tex-display">\vec S=\frac{1}{\mu_0}\vec E\times\vec B=\frac{1}{\mu_0}\left(-\frac{U}{h_0+vt}\vec e_z\right)\times\left[\frac{rU}{2c^2}\frac{v}{\left(h_0+vt\right)^2}\vec e_\varphi\right]=\frac{rU^2}{2\mu_0c^2}\frac{v}{\left(h_0+vt\right)^3}\vec e_r=\frac{r\varepsilon_0U^2}{2}\frac{v}{\left(h_0+vt\right)^3}\vec e_r</span> 方向为从电容器侧面指向外。</p>
<p>（3）单位时间从电容器侧面流出的能量为： <span class="tex-math tex-display">-\iint\vec S\cdot d\vec s=S\left(r=R\right)\cdot2\pi R\left(h_0+vt\right)=\frac{\varepsilon_0\pi R^2U^2v}{\left(h_0+vt\right)^2}=\frac{\varepsilon_0\pi R^2U^2v}{\left(h_0+vt\right)^2}</span> 电源回路中的传导电流为：<span class="tex-math">I=\dfrac{dQ}{dt}=\dfrac{d\left(CU\right)}{dt}=-U\varepsilon_0\pi R^2\dfrac{v}{\left(h_0+vt\right)^2}</span></p>
<p>这个电流是流到电源的，因此电源接收到的功率为： <span class="tex-math tex-display">P=-UI=\frac{U^2\varepsilon_0\pi R^2v}{\left(h_0+vt\right)^2}</span> 正好等于单位时间从电容器侧面流出的能流，即电容器从侧面流出的能量是由电源接收的。</p>
<p>（说明：（3）本问题简化了能量的讨论，只计算独立的两部分：单位面积的流出能量和电源接收的能量，避免去讨论整个系统能量守恒问题，因为整个系统能量守恒满足： <span class="tex-math tex-display">-\iint\vec S\cdot d\vec s=\frac{dW}{dt}+\vec F\cdot\vec v</span> <span class="tex-math">W</span> 是整个电容器内部的电场和磁场能量，<span class="tex-math">F</span> 是保持极板匀速运动需要的力，可以证明该等式成立，证明过程略。）</p>
</dd>
</dl>
</div>
