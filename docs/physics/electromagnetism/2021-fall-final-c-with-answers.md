---
title: "2021 年秋季学期电磁学期末试卷（C 卷）及参考解答"
---

# 2021 年秋季学期电磁学期末试卷（C 卷）及参考解答

<div class="exam-links">

[试题](/physics/electromagnetism/2021-fall-final-c) / [答案](/physics/electromagnetism/2021-fall-final-c-answers) / **试题+答案** · [下载 PDF（87 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/electromagnetism/pdf/2021-fall-final-c-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electromagnetism/latex/2021-fall-final-c/2021-fall-final-c.tex)

</div>

<div class="exam-body" v-pre>
<div class="center">
<p>（50 分）</p>
</div>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（18 分）两个同轴的圆柱面半径分别为 <span class="tex-math">a</span> 和 <span class="tex-math">b</span>，<span class="tex-math">b&gt;a</span>，高度为 <span class="tex-math">h</span>，且 <span class="tex-math">h\gg b</span>。内圆柱面带 <span class="tex-math">+Q</span> 电荷，外圆柱面带 <span class="tex-math">-Q</span> 的电荷，两个圆柱面共同沿中心轴以匀角速度 <span class="tex-math">\omega</span> 转动，忽略边缘效应。</p>
<p>（1）求空间的磁感应强度分布（6 分）；</p>
<p>（2）计算外圆柱面单位面积的磁场力，并与电场力相比较；（8 分）</p>
<p>（3）计算磁场的能量（4 分）；</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electromagnetism/2021-fall-final-c-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> （1）内外圆柱面的电荷面密度为： <span class="tex-math tex-display">\sigma_1=\frac{Q}{2\pi ah},\quad\sigma_2=-\frac{Q}{2\pi bh}</span> 两个圆柱面转动形成面电流密度 <span class="tex-math">i</span>， <span class="tex-math tex-display">i_1=\sigma_1v=\sigma_1\omega a=\frac{Q}{2\pi ah}\omega a=\frac{Q\omega}{2\pi h}</span> <span class="tex-math tex-display">i_2=\sigma_2v=\sigma_2\omega b=-\frac{Q}{2\pi bh}\omega b=-\frac{Q\omega}{2\pi h}</span> 两个圆柱面的面电流等效于两个螺线管，对应的 <span class="tex-math">nI=i</span>，不考虑边缘效应，螺线管只在内部产生磁场，因此有： <span class="tex-math tex-display">\vec B_1=\vec B_1'+\vec B_2'=\left(\mu_0i_1+\mu_0i_2\right)\vec e_z=\left(\frac{\mu_0Q\omega}{2\pi h}-\frac{\mu_0Q\omega}{2\pi h}\right)\vec e_z=0,\quad r&lt;a</span> <span class="tex-math tex-display">\vec B_2=\vec B_1'+\vec B_2'=0+\mu_0i_2\vec e_z=-\frac{\mu_0Q\omega}{2\pi h}\vec e_z,\quad a&lt;r&lt;b</span> <span class="tex-math tex-display">\vec B_3=\vec B_1'+\vec B_2'=0+0=0,\quad r&gt;b</span></p>
<p>（2）先计算电场力：根据高斯定理 <span class="tex-math">\displaystyle\oiint_S\vec E\cdot d\vec S=\frac{Q}{\varepsilon_0}</span>，可以计算出三个区域的电场强度。 <span class="tex-math tex-display">2\pi rhE_1=0\quad\Rightarrow\quad E_1=0,\quad r&lt;a</span> <span class="tex-math tex-display">2\pi rhE_2=\frac{Q}{\varepsilon_0}\quad\Rightarrow\quad\vec E_2=\frac{Q}{2\pi\varepsilon_0h}\frac1r\vec e_r,\quad a&lt;r&lt;b</span> <span class="tex-math tex-display">2\pi rhE_3=\frac{Q-Q}{\varepsilon_0}\quad\Rightarrow\quad E_3=0,\quad r&gt;b</span> 外圆柱面单位面积的静电力为： <span class="tex-math tex-display">f_{Eb}=\frac12\left(E_2\left(r=b^-\right)+E_3\left(r=b^+\right)\right)\sigma=-\frac{Q^2}{8\pi^2\varepsilon_0b^2h^2}\text{，方向沿径向向内}</span> 再计算磁场力。</p>
<p>外圆柱面单位面积的磁场力为： <span class="tex-math tex-display">\vec f_{Bb}=\sigma_2\vec v\times\left(\frac{\vec B_2+B_3}{2}\right)=\frac{-Q}{2\pi bh}\omega b\vec e_\varphi\times\frac12\left(-\frac{\mu_0Q\omega}{2\pi h}\vec e_z\right)=+\frac{\mu_0Q^2\omega^2}{8\pi^2h^2}\vec e_r</span> 因为 <span class="tex-math">c^2=\dfrac{1}{\varepsilon_0\mu_0}</span>，所以有： <span class="tex-math tex-display">\left|\frac{f_{Eb}}{f_{Bb}}\right|=\frac{\dfrac{Q^2}{8\pi^2\varepsilon_0b^2h^2}}{\dfrac{\mu_0Q^2\omega^2}{8\pi^2h^2}}=\frac{1}{\varepsilon_0\mu_0b^2\omega^2}=\frac{c^2}{v_b^2}</span></p>
<p>（3）由于磁场只局限在两个圆柱面之间，而且为均匀磁场，因此磁能为： <span class="tex-math tex-display">W_B=\frac{1}{2\mu_0}B^2\cdot\pi\left(b^2-a^2\right)h=\frac{1}{2\mu_0}\left(\frac{\mu_0Q\omega}{2\pi h}\right)^2\pi\left(b^2-a^2\right)h=\frac{\mu_0Q^2\omega^2}{8\pi h}\left(b^2-a^2\right)</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（17 分）</p>
<p>（1）一个半径为 <span class="tex-math">R</span> 的磁化球，相对磁导率为 <span class="tex-math">\mu_r</span>，磁化强度 <span class="tex-math">M</span> 沿 <span class="tex-math">z</span> 轴方向，且均匀磁化。已知球内磁感应强度是均匀的，球外为等效电偶极矩<span class="exam-errata">（勘误：疑为“磁偶极矩”）</span>产生的磁场。求球内外的磁感应强度；（10 分）</p>
<p>（2）该磁化球产生的总磁场能量。（7 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electromagnetism/2021-fall-final-c-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> （1）由于题目给定已知球内磁场为均匀的，因此只需求出球心处的磁感应强度。磁化球表面的磁化电流为： <span class="tex-math tex-display">\vec i=\vec n\times\vec M=M\sin\theta\vec e_\theta</span> <span class="exam-errata">（勘误：面磁化电流沿圆周方向，疑为 <span class="tex-math">\vec e_\varphi</span>）</span></p>
<p>球面圆环带上的电流为：<span class="tex-math">dI=M\sin\theta R\,d\theta</span>，该圆环电流在球心处的磁感应强度为： <span class="tex-math tex-display">dB_0=\frac{\mu_0}{2}\frac{r^2dI}{\left(z^2+r^2\right)^{3/2}}=\frac{\mu_0}{2}\frac{R^2\sin^2\theta M\sin\theta R\,d\theta}{\left(R^2\sin^2\theta+R^2\cos^2\theta\right)^{3/2}}=\frac{\mu_0}{2}\sin^3\theta M\,d\theta</span> <span class="tex-math tex-display">\begin{aligned}
B_0&amp;=\frac{\mu_0M}{2}\int_0^\pi\sin^3\theta\,d\theta=-\frac{\mu_0M}{2}\int_0^\pi\sin^2\theta\,d\cos\theta=-\frac{\mu_0M}{2}\int_0^\pi\left(1-\cos^2\theta\right)d\cos\theta\\
&amp;=-\frac{\mu_0M}{2}\left(\cos\theta-\frac13\cos^3\theta\right)\bigg|_0^\pi=-\frac{\mu_0M}{2}\left[\left(-1-\frac13(-1)\right)-\left(1-\frac13\right)\right]=-\frac{\mu_0M}{2}\left(-\frac43\right)=\frac23\mu_0M
\end{aligned}</span> 球内磁场各处大小均与球心处磁感应强度的值相同，方向均沿 <span class="tex-math">M</span> 方向。</p>
<p>磁化球等效于一个磁矩，该磁矩为： <span class="tex-math tex-display">\vec m=\vec MV=\frac43\pi R^3\vec M</span> 球外的磁感应强度为该磁矩产生，因此为： <span class="tex-math tex-display">\vec B_{\text{外}}=\frac{\mu_0}{4\pi}\left[\frac{3\left(\vec m\cdot\vec r\right)}{r^5}\vec r-\frac{\vec m}{r^3}\right]</span> <strong>【另解】</strong>磁化球等效于一个磁矩，该磁矩为： <span class="tex-math tex-display">\vec m=\vec MV=\frac43\pi R^3\vec M</span> 设球内外的磁感应强度分别为 <span class="tex-math">\vec B_{\text{内}}=B_0\hat z</span> 和 <span class="tex-math tex-display">\vec B_{\text{外}}=\frac{\mu_0}{4\pi r^3}\left[3\left(\vec m\cdot\hat r\right)\hat r-\vec m\right]=\mu_0M\frac{R^3}{3r^3}\left[\left(2\cos\theta\right)\hat r+\left(\sin\theta\right)\hat\theta\right]</span> 由磁感应强度的法向分量连续，<span class="tex-math">\hat r\cdot\left(\vec B_{\text{外}}-\vec B_{\text{内}}\right)_{r=R}=0</span>，得到 <span class="tex-math tex-display">B_0=\frac23\mu_0M</span></p>
<p>（2）磁化球的磁能为球内磁能和球外磁能两部分，</p>
<p>球内为均匀磁场，磁能密度为： <span class="tex-math tex-display">w_1=\frac12\vec B\cdot\vec H=\frac12B\cdot\frac{B}{\mu_0\mu_r}=\frac{1}{2\mu_0\mu_r}B^2=\frac{1}{2\mu_0\mu_r}\left(\frac23\mu_0M\right)^2=\frac{2\mu_0}{9\mu_r}M^2</span> 球内磁能为： <span class="tex-math tex-display">W_1=w_1V=\frac{2\mu_0}{9\mu_r}M^2\frac43\pi R^3=\frac{8\pi\mu_0R^3}{27\mu_r}M^2</span> 球外的磁能密度为： <span class="tex-math tex-display">w_2=\frac{1}{2\mu_0}\vec B_{\text{外}}^2=\frac{1}{2\mu_0}\left(B_r^2+B_\theta^2\right)=\frac{\mu_0M^2R^6}{18}\frac{1}{r^6}\left(4\cos^2\theta+\sin^2\theta\right)=\frac{\mu_0M^2R^6}{18}\frac{1}{r^6}\left(1+3\cos^2\theta\right)</span> 球面体积元为 <span class="tex-math">dV=2\pi r^2\sin\theta\,d\theta\,dr</span>，因此球外磁能为： <span class="tex-math tex-display">\begin{aligned}
W_2&amp;=\frac{\mu_0M^2R^6}{18}2\pi\int_R^\infty\frac{1}{r^6}r^2dr\int_0^\pi\left(1+3\cos^2\theta\right)\sin\theta\,d\theta=\frac{\pi\mu_0M^2R^6}{9}\left(-\frac{1}{3r^3}\right)\bigg|_R^\infty\left(-\cos\theta-\cos^3\theta\right)\bigg|_0^\pi\\
&amp;=\frac{\pi\mu_0M^2R^6}{9}\left(\frac{1}{3R^3}\right)4=\frac{4\pi\mu_0R^3}{27}M^2
\end{aligned}</span> 总磁能为： <span class="tex-math tex-display">W=W_1+W_2=\frac{8\pi\mu_0R^3}{27\mu_r}M^2+\frac{4\pi\mu_0R^3}{27}M^2=\frac{4\pi\mu_0R^3}{27}M^2\left(\frac{2}{\mu_r}+1\right)</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（15 分）一个平行板电容器由两个半径为 <span class="tex-math">R</span> 的金属圆盘组成，初始间距为 <span class="tex-math">h_0</span>，下极板保持静止，上极板以速度 <span class="tex-math">v</span> 匀速离开下极板，因此在 <span class="tex-math">t</span> 时刻的间距为 <span class="tex-math">h(t)=h_0+vt</span>，设任何时刻均有 <span class="tex-math">h\ll R</span>，即忽略边缘效应并忽略变化的磁场带来的电场，假设速度 <span class="tex-math">v</span> 很小，两个极板之间始终接有恒定的电源，电压为 <span class="tex-math">U</span>。求：</p>
<p>（1）两个极板之间的磁场，并求玻印廷矢量；（8 分）</p>
<p>（2）求从电容器侧面单位时间流出的能量，并求电源所接收的功率。（7 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electromagnetism/2021-fall-final-c-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> （1）两个极板之间接上电源，电压不变，即： <span class="tex-math tex-display">\vec E=-\frac Uh\vec e_z=-\frac{U}{h_0+vt}\vec e_z</span> 电场随时间变化，因此有位移电流，对应产生的磁感应强度为： <span class="tex-math tex-display">2\pi rB=\mu_0I_D=\pi\mu_0r^2\frac{dD}{dt}=\pi\varepsilon_0\mu_0r^2U\frac{v}{\left(h_0+vt\right)^2}</span> <span class="tex-math tex-display">\vec B=\frac{\varepsilon_0\mu_0rU}{2}\frac{v}{\left(h_0+vt\right)^2}\vec e_\varphi=\frac{rU}{2c^2}\frac{v}{\left(h_0+vt\right)^2}\vec e_\varphi</span> <span class="tex-math tex-display">\vec S=\frac{1}{\mu_0}\vec E\times\vec B=\frac{1}{\mu_0}\left(-\frac{U}{h_0+vt}\vec e_z\right)\times\left[\frac{rU}{2c^2}\frac{v}{\left(h_0+vt\right)^2}\vec e_\varphi\right]=\frac{rU^2}{2\mu_0c^2}\frac{v}{\left(h_0+vt\right)^3}\vec e_r=\frac{r\varepsilon_0U^2}{2}\frac{v}{\left(h_0+vt\right)^3}\vec e_r</span> 方向为从电容器侧面指向外。</p>
<p>（2）单位时间从电容器侧面流出的能量为： <span class="tex-math tex-display">\iint\vec S\cdot d\vec s=S\left(r=R\right)\cdot2\pi R\left(h_0+vt\right)=\frac{\varepsilon_0\pi R^2U^2v}{\left(h_0+vt\right)^2}=\frac{\varepsilon_0\pi R^2U^2v}{\left(h_0+vt\right)^2}</span> 电源回路中的传导电流为：<span class="tex-math">I=\dfrac{dQ}{dt}=\dfrac{d\left(CU\right)}{dt}=-U\varepsilon_0\pi R^2\dfrac{v}{\left(h_0+vt\right)^2}</span></p>
<p>这个电流是流到电源的，因此电源接收到的功率为： <span class="tex-math tex-display">P=-UI=\frac{U^2\varepsilon_0\pi R^2v}{\left(h_0+vt\right)^2}</span> 正好等于单位时间从电容器侧面流出的能流，即电容器从侧面流出的能量是由电源接收的。</p>
<p>（说明：（3）本问题简化了能量的讨论，只计算独立的两部分：单位面积的流出能量和电源接收的能量，避免去讨论整个系统能量守恒问题，因为整个系统能量守恒满足： <span class="tex-math tex-display">-\iint\vec S\cdot d\vec s=\frac{dW}{dt}+\vec F\cdot\vec v</span> <span class="tex-math">W</span> 是整个电容器内部的电场和磁场能量，<span class="tex-math">F</span> 是保持极板匀速运动需要的力，可以证明该等式成立，证明过程略。）</p>
</dd>
</dl>
</div>
