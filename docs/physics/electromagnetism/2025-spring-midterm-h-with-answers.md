---
title: "2025 年春季学期电磁学（H）期中试卷（回忆版）及参考解答"
---

# 2025 年春季学期电磁学（H）期中试卷（回忆版）及参考解答

<div class="exam-links">

[试题](/physics/electromagnetism/2025-spring-midterm-h) / [答案](/physics/electromagnetism/2025-spring-midterm-h-answers) / **试题+答案** · [下载 PDF（128 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/electromagnetism/pdf/2025-spring-midterm-h-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electromagnetism/latex/2025-spring-midterm-h/2025-spring-midterm-h.tex)

</div>

<div class="exam-body" v-pre>
<p><span class="exam-recall-note">（回忆版注：本试卷为中国科学技术大学 2025 年春季学期电磁学 H 课程试卷，出题人为叶邦角教授等。本卷为整理者的回忆版本，难免有错误或疏漏，解答也有值得商榷之处。）</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>正方体边长 <span class="tex-math">2a</span>，在每个面的面心放置一个电偶极子，大小为 <span class="tex-math">p</span>，方向都朝向同一个方向，这个方向任意。求正方体体心的电场。</p>
<p><strong>【解答】</strong> 一个电偶极子在相对它位矢 <span class="tex-math">\boldsymbol{r}</span> 处的电场为： <span class="tex-math tex-display">\boldsymbol{E}=-\frac{\boldsymbol{p}}{4\pi\varepsilon_0 r^3}+\frac{3\left(\boldsymbol{p}\cdot\boldsymbol{e}_r\right)\boldsymbol{e}_r}{4\pi\varepsilon_0 r^3}</span> 以中心为原点建立直角坐标系，则合电场可以写为： <span class="tex-math tex-display">\boldsymbol{E}=\sum_{i=1}^{6}\left[-\frac{\boldsymbol{p}}{4\pi\varepsilon_0 a^3}+\frac{3\left(\boldsymbol{p}\cdot\boldsymbol{e}_{i\to O}\right)\boldsymbol{e}_{i\to O}}{4\pi\varepsilon_0 a^3}\right]=-\frac{6\boldsymbol{p}}{4\pi\varepsilon_0 a^3}+\frac{3}{4\pi\varepsilon_0 a^3}\sum_{i=1}^{6}\left(\boldsymbol{p}\cdot\boldsymbol{e}_{i\to O}\right)\boldsymbol{e}_{i\to O}</span> 对于上下两个电偶极子，第二项中的求和为： <span class="tex-math tex-display">\left(\boldsymbol{p}\cdot\boldsymbol{e}_{1\to O}\right)\boldsymbol{e}_{1\to O}+\left(\boldsymbol{p}\cdot\boldsymbol{e}_{2\to O}\right)\boldsymbol{e}_{2\to O}=\left(\boldsymbol{p}\cdot\boldsymbol{e}_z\right)\boldsymbol{e}_z+\left(\boldsymbol{p}\cdot\left(-\boldsymbol{e}_z\right)\right)\left(-\boldsymbol{e}_z\right)=2p_z\boldsymbol{e}_z</span> 其它方位的电偶极子同理，则总电场为： <span class="tex-math tex-display">\boldsymbol{E}=-\frac{6\boldsymbol{p}}{4\pi\varepsilon_0 a^3}+\frac{3}{4\pi\varepsilon_0 a^3}\left(2p_x\boldsymbol{e}_x+2p_y\boldsymbol{e}_y+2p_z\boldsymbol{e}_z\right)=-\frac{6\boldsymbol{p}}{4\pi\varepsilon_0 a^3}+\frac{6\boldsymbol{p}}{4\pi\varepsilon_0 a^3}=\boldsymbol{0}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>半径为 <span class="tex-math">R</span> 的导体球接地，在距离球心 <span class="tex-math">d</span> 处放置一个电偶极子 <span class="tex-math">p</span>，方向为正好背离球心的方向。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>求所有电像的位置以及电荷量（或偶极矩）。</p>
<p><strong>【解答】</strong> 以球心向电偶极子的方向为 <span class="tex-math">z</span> 轴，建立球坐标。将电偶极子 <span class="tex-math">p</span> 看作两个相距 <span class="tex-math">l\ll R,d</span> 的点电荷 <span class="tex-math">\pm q</span>，有 <span class="tex-math">p=ql</span>，即正电荷 <span class="tex-math">q</span> 位于距离球心 <span class="tex-math">d+\frac{l}{2}</span> 处，负电荷 <span class="tex-math">-q</span> 位于距离球心 <span class="tex-math">d-\frac{l}{2}</span> 处。它们分别的像电荷为：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>在距离球心 <span class="tex-math">\frac{R^2}{d+\frac{l}{2}}\approx \frac{R^2}{d}\left(1-\frac{l}{2d}\right)</span> 处的电荷 <span class="tex-math">-\frac{R}{d+\frac{l}{2}}q=-\frac{R}{d}\left(1-\frac{l}{2d}\right)q</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>在距离球心 <span class="tex-math">\frac{R^2}{d-\frac{l}{2}}\approx \frac{R^2}{d}\left(1+\frac{l}{2d}\right)</span> 处的电荷 <span class="tex-math">\frac{R}{d-\frac{l}{2}}q=\frac{R}{d}\left(1+\frac{l}{2d}\right)q</span>。</p>
</dd>
</dl>
<p>它们的总电量为 <span class="tex-math">-\frac{R}{d}\left(1-\frac{l}{2d}\right)q+\frac{R}{d}\left(1+\frac{l}{2d}\right)q=\frac{R}{d^2}ql=\frac{R}{d^2}p</span>，零阶近似位于距离球心 <span class="tex-math">\frac{R^2}{d}</span> 处。另外，两个像电荷的零阶项一正一负，组成一个像电偶极子，为 <span class="tex-math">\left(\frac{R}{d}q\right)\left[\frac{R^2}{d}\left(1+\frac{l}{2d}\right)-\frac{R^2}{d}\left(1-\frac{l}{2d}\right)\right]=\frac{R^3}{d^3}ql=\frac{R^3}{d^3}p</span>，它的方向与原电偶极子相同。总结为两个不同的像电荷或像电偶极子：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>在距离球心 <span class="tex-math">\frac{R^2}{d}</span> 处的像电荷 <span class="tex-math">\frac{R}{d^2}p</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>在距离球心 <span class="tex-math">\frac{R^2}{d}</span> 处的像电偶极子 <span class="tex-math">\frac{R^3}{d^3}p</span>，方向与原电偶极子同向，即背离球心。</p>
</dd>
</dl>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>求空间中电势的分布和系统的电场能。前者可以引入位置参数而不全部用球坐标表达。</p>
<p><strong>【解答】</strong> 为表达方便，设场点 P 到原电偶极子和像的距离分别为 <span class="tex-math">r_1,r_2</span>，到两处的连线分别与 <span class="tex-math">z</span> 轴正向夹角为 <span class="tex-math">\alpha_1,\alpha_2</span>，可以表达为位置的函数： <span class="tex-math tex-display">\begin{align*}
r_1\left(r,\theta\right)&amp;=\sqrt{r^2+d^2-2dr\cos\theta}\\
r_2\left(r,\theta\right)&amp;=\sqrt{r^2+\left(\frac{R^2}{d}\right)^2-2\frac{R^2}{d}r\cos\theta}\\
\alpha_1\left(r,\theta\right)&amp;=\arccos\frac{r \cos\theta-d}{\sqrt{r^2+d^2-2dr\cos\theta}}\\
\alpha_2\left(r,\theta\right)&amp;=\arccos\frac{r \cos\theta-\frac{R^2}{d}}{\sqrt{r^2+\left(\frac{R^2}{d}\right)^2-2\frac{R^2}{d}r\cos\theta}}
\end{align*}</span> 空间电势分布由像电荷、像电偶极子和原电偶极子三部分产生，为： <span class="tex-math tex-display">\varphi\left(\boldsymbol{r}\right)=\frac{1}{4\pi\varepsilon_0}\left(\frac{\frac{R}{d^2}p}{r_2}+\frac{\frac{R^3}{d^3}p\cos\alpha_2}{r_2^2}+\frac{p\cos\alpha_1}{r_1^2}\right)</span> 再求系统的电场能，用公式 <span class="tex-math">W_\text{e}=\iiint \frac{1}{2}\rho \varphi \,\mathrm{d}V</span>，由于导体球接地，所以只要算电偶极子部分的电场能即可： <span class="tex-math tex-display">W_\text{e}=\frac{1}{2}q \varphi\left(\boldsymbol{r}_+\right)+\frac{1}{2}\left(-q\right) \varphi\left(\boldsymbol{r}_-\right)\approx\frac{1}{2}q\boldsymbol{\nabla}\varphi \cdot \boldsymbol{l}=-\frac{1}{2}\boldsymbol{p}\cdot\boldsymbol{E}</span> 导体球在电偶极子处产生的电场即像电荷和像电偶极子在该处产生的电场，为： <span class="tex-math tex-display">\boldsymbol{E}=\frac{1}{4\pi\varepsilon_0}\frac{\frac{R}{d^2}p}{\left(d-\frac{R^2}{d}\right)^2}\boldsymbol{e}_z+\frac{1}{4\pi\varepsilon_0}\frac{2\frac{R^3}{d^3}p}{\left(d-\frac{R^2}{d}\right)^3}\boldsymbol{e}_z=\frac{p}{4\pi\varepsilon_0}\frac{R\left(d^2+R^2\right)}{\left(d^2-R^2\right)^3}\boldsymbol{e}_z</span> 则电场能为： <span class="tex-math tex-display">W_\text{e}=-\frac{1}{2}\boldsymbol{p}\cdot\boldsymbol{E}=-\frac{p^2}{8\pi\varepsilon_0}\frac{R\left(d^2+R^2\right)}{\left(d^2-R^2\right)^3}</span></p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>求电偶极子的受力。</p>
<p><strong>【解答】</strong> 采用虚功原理求受力。设电偶极子到球心距离为 <span class="tex-math">z</span>，上式中将 <span class="tex-math">d</span> 代换成 <span class="tex-math">z</span>，将电场能看作 <span class="tex-math">z</span> 的函数： <span class="tex-math tex-display">W_\text{e}\left(z\right)=-\frac{1}{2}\boldsymbol{p}\cdot\boldsymbol{E}=-\frac{p^2}{8\pi\varepsilon_0}\frac{R\left(z^2+R^2\right)}{\left(z^2-R^2\right)^3}</span> 设用一个外力 <span class="tex-math">F_\text{ext}</span> 沿 <span class="tex-math">z</span> 方向将电偶极子拉动虚位移 <span class="tex-math">\mathrm{d}z</span>，则由虚功原理，有： <span class="tex-math tex-display">F_\text{ext}\delta z=\delta W_\text{e} =\frac{\mathrm{d}W_\text{e}}{\mathrm{d}z}\delta z\quad\Rightarrow F_\text{ext}=\frac{\mathrm{d}W_\text{e}}{\mathrm{d}z}</span> 而由受力平衡，电偶极子受到的电场力为 <span class="tex-math">F_\text{e}=-F_\text{ext}=-\frac{\mathrm{d}W_\text{e}}{\mathrm{d}z}</span>（以 <span class="tex-math">z</span> 为正方向），则： <span class="tex-math tex-display">F_\text{e}=-\frac{\mathrm{d}W_\text{e}}{\mathrm{d}z}=\frac{p^2}{2\pi\varepsilon_0}\frac{Rz\left(z^2+2R^2\right)}{\left(z^2-R^2\right)^4}</span> <span class="exam-errata">（勘误：按上式求导，右端应带负号，与下式一致）</span></p>
<p>代入 <span class="tex-math">z=d</span> 得到： <span class="tex-math tex-display">F_\text{e}=-\frac{p^2}{2\pi\varepsilon_0}\frac{Rd\left(d^2+2R^2\right)}{\left(d^2-R^2\right)^4}</span> 正方向为 <span class="tex-math">z</span> 轴正向，即远离球心的方向。因此为引力。</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p>假定这个导体球半径趋于无穷大，而电偶极子到导体球表面的距离 <span class="tex-math">h=d-R</span> 不变，这时就等效于一个无穷大导体平板。在此极限下，求电偶极子的受力。</p>
<p><strong>【解答】</strong> 在上一问中代入 <span class="tex-math">h=d-R</span>，并认为 <span class="tex-math">h\ll R</span> 作近似有： <span class="tex-math tex-display">F_\text{e}=-\frac{p^2}{2\pi\varepsilon_0}\frac{R\left(R+h\right)\left(\left(R+h\right)^2+2R^2\right)}{\left(\left(R+h\right)^2-R^2\right)^4}\approx-\frac{3p^2R^4}{32\pi \varepsilon_0 h^4}</span> <span class="exam-errata">（勘误：按左式取极限应为 <span class="tex-math">-\dfrac{3p^2}{32\pi\varepsilon_0 h^4}</span>，原文多了因子 <span class="tex-math">R^4</span>）</span></p>
<p>为引力。这也就给出了一个电偶极子在无限大导体平板上受到的力。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>考虑两个半径分别为 <span class="tex-math">a,b</span> 的介质球 1,2（1 在 2 左边），相对介电常数都是 <span class="tex-math">\varepsilon_\text{r}</span>，相距 <span class="tex-math">d\gg a,b</span>，在空间中加上向右的匀强电场 <span class="tex-math">E_0</span>。（已知：一个半径为 <span class="tex-math">R</span>、相对介电常数为 <span class="tex-math">\varepsilon_\text{r}</span> 的球体在外电场 <span class="tex-math">E_0</span> 的作用下会产生一个电偶极矩 <span class="tex-math">p=4\pi \varepsilon_0 \alpha R^3 E_0</span>，其中常数 <span class="tex-math">\alpha=\frac{\varepsilon_\text{r}-1}{\varepsilon_\text{r}+2}</span>）本题中我们只考虑电偶极矩而不考虑电四极矩。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>要求考虑一阶近似，求两个球的电偶极矩。</p>
<p><strong>【解答】</strong> 先考虑零阶近似，两个球各自在外场 <span class="tex-math">E_0</span> 的极化下先产生一个电偶极矩（以与 <span class="tex-math">E_0</span> 同向为正方向，下同）： <span class="tex-math tex-display">p_{10}=4\pi\varepsilon_0\alpha a^3 E_0,\qquad p_{20}=4\pi\varepsilon_0\alpha b^3 E_0</span> 随后两个电偶极矩都会在对方处产生一个附加电场： <span class="tex-math tex-display">E_{12}=\frac{1}{4\pi\varepsilon_0}\frac{2p_{10}}{d^3}=\frac{2\alpha a^3 }{d^3}E_0,\qquad
E_{21}=\frac{1}{4\pi\varepsilon_0}\frac{2p_{20}}{d^3}=\frac{2\alpha b^3 }{d^3}E_0</span> 这个电场会让另一个球产生一个新的极化： <span class="tex-math tex-display">\begin{align*}
\Delta p_{1}&amp;=4\pi\varepsilon_0\alpha a^3 E_{21}=\frac{8\pi\varepsilon_0 \alpha^2a^3b^3}{d^3}E_0\\
\Delta p_{2}&amp;=4\pi\varepsilon_0\alpha b^3 E_{12}=\frac{8\pi\varepsilon_0 \alpha^2a^3b^3}{d^3}E_0
\end{align*}</span> 则在一阶近似下两个球的电偶极矩分别为： <span class="tex-math tex-display">\begin{align*}
p_{1}&amp;=4\pi\varepsilon_0\alpha a^3 E_0+\frac{8\pi\varepsilon_0 \alpha^2a^3b^3}{d^3}E_0\\
p_{2}&amp;=4\pi\varepsilon_0\alpha b^3 E_0+\frac{8\pi\varepsilon_0 \alpha^2a^3b^3}{d^3}E_0
\end{align*}</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>求两个介质球内部电场。</p>
<p><strong>【解答】</strong> 内部电场由三部分产生，原电场 <span class="tex-math">E_0</span>，自身极化产生的退极化场，以及另一个球在自身处的电场（在计算另一个球在自身处的电场时直接用零阶近似即可）： <span class="tex-math tex-display">\begin{align*}
E_1&amp;=E_0-\frac{p_1}{4\pi\varepsilon_0 a^3}+E_{21}=E_0-\left(\alpha E_0+\frac{2\alpha^2 b^3}{d^3}E_0\right)+\frac{2\alpha b^3 }{d^3}E_0=\left(1-\alpha\right)E_0\\
E_2&amp;=E_0-\frac{p_2}{4\pi\varepsilon_0 a^3}+E_{12}=E_0-\left(\alpha E_0+\frac{2\alpha^2 a^3}{d^3}E_0\right)+\frac{2\alpha a^3 }{d^3}E_0=\left(1-\alpha\right)E_0
\end{align*}</span> <span class="exam-errata">（勘误：<span class="tex-math">E_2</span> 式中分母疑为 <span class="tex-math">4\pi\varepsilon_0 b^3</span>）</span></p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>如果将两个球换为导体球，求两个球的电偶极矩和内部电场。</p>
<p><strong>【解答】</strong> 当两球为导体时，即 <span class="tex-math">\varepsilon_0\to+\infty</span><span class="exam-errata">（勘误：疑为 <span class="tex-math">\varepsilon_\text{r}\to+\infty</span>）</span>，此时 <span class="tex-math">\alpha=\frac{\varepsilon_\text{r}-1}{\varepsilon_\text{r}+2}\to 1</span>，则有： <span class="tex-math tex-display">E_1=E_2=0</span> 这符合我们对于导体内部无静电场的认知。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>空间中有半径 <span class="tex-math">a</span> 的导体球；外面从半径 <span class="tex-math">a</span> 到半径 <span class="tex-math">b</span> 包裹着一层相对介电常数 <span class="tex-math">\varepsilon_\text{r}</span>，电导率 <span class="tex-math">\sigma</span> 的漏电介质；再半径 <span class="tex-math">b</span> 外面整个空间都填充相对介电常数为 <span class="tex-math">1</span>，电导率为 <span class="tex-math">\sigma_0</span> 的介质。在初始状态下，让导体球带电 <span class="tex-math">Q_0</span>。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>求系统的电阻、电容、初始状态静电能。</p>
<p><strong>【解答】</strong> 电容和电阻容易求得： <span class="tex-math tex-display">\begin{align*}
C&amp;=\frac{Q}{\varphi}=\frac{Q}{\int_a^b \frac{1}{4\pi\varepsilon_0\varepsilon_\text{r}}\frac{Q}{r^2}\mathrm{d}r+\int_b^{+\infty} \frac{1}{4\pi\varepsilon_0}\frac{Q}{r^2}\mathrm{d}r}=\frac{4\pi\varepsilon_0}{\frac{1}{\varepsilon_\text{r}}\left(\frac{1}{a}-\frac{1}{b}\right)+\frac{1}{b}}\\
R&amp;=\int_a^b \frac{\mathrm{d}r}{\sigma \cdot 4\pi r^2} +\int_b^{+\infty} \frac{\mathrm{d}r}{\sigma_0 \cdot 4\pi r^2}=\frac{1}{4\pi}\left(\frac{1}{\sigma}\left(\frac{1}{a}-\frac{1}{b}\right)+\frac{1}{\sigma_0 b}\right)
\end{align*}</span> 当带电 <span class="tex-math">Q_0</span> 时，当做电容器的储能得到： <span class="tex-math tex-display">W_{\text{e}0}=\frac{Q_0^2}{2C}=\frac{\frac{1}{\varepsilon_\text{r}}\left(\frac{1}{a}-\frac{1}{b}\right)+\frac{1}{b}}{8\pi\varepsilon_0}Q_0^2</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>求在漏电过程中任意时刻 <span class="tex-math">t</span> 任意半径 <span class="tex-math">r</span> 处，电场强度 <span class="tex-math">\boldsymbol{E}</span> 和传导电流密度 <span class="tex-math">\boldsymbol{j}</span>。</p>
<p><strong>【解答】</strong> 设在 <span class="tex-math">r</span> 以内包裹的所有自由电荷量为 <span class="tex-math">q=q\left(r,t\right)</span>，由电位移矢量的 Gauss 定理，<span class="tex-math">r</span> 处的电场 <span class="tex-math">\boldsymbol{E}=E\left(r,t\right)\boldsymbol{e}_r</span> 满足： <span class="tex-math tex-display">4\pi r^2 D=q\quad\Rightarrow \quad E=
\begin{dcases}
\frac{D}{\varepsilon_0\varepsilon_\text{r}}=\frac{q}{4\pi\varepsilon_0\varepsilon_\text{r}r^2}&amp;a&lt;r&lt;b\\
\frac{D}{\varepsilon_0}=\frac{q}{4\pi\varepsilon_0r^2}&amp;r&gt;b
\end{dcases}</span> 设电流为 <span class="tex-math">\boldsymbol{j}=j\left(r,t\right)\boldsymbol{e}_r</span>，它满足 Ohm 定律。考虑一个半径 <span class="tex-math">r</span> 的球面的电荷通量，由电荷守恒： <span class="tex-math tex-display">4\pi r^2 j=-\frac{\partial q}{\partial t}</span> 这里： <span class="tex-math tex-display">j=
\begin{dcases}
\sigma E=\frac{\sigma q}{4\pi\varepsilon_0\varepsilon_\text{r}r^2}&amp;a&lt;r&lt;b\\
\sigma_0 E=\frac{\sigma_0 q}{4\pi\varepsilon_0r^2}&amp;r&gt;b
\end{dcases}</span> 代入上式得到： <span class="tex-math tex-display">\begin{align*}
\frac{\sigma q}{\varepsilon_0\varepsilon_\text{r}}=-\frac{\partial q}{\partial t}&amp;\quad a&lt;r&lt;b\\
\frac{\sigma_0 q}{\varepsilon_0}=-\frac{\partial q}{\partial t}&amp;\quad r&gt;b
\end{align*}</span> 由于上式与 <span class="tex-math">r</span> 无关，退化为常微分方程。结合初始条件 <span class="tex-math">q\left(r,t=0\right)=Q_0</span>，解得： <span class="tex-math tex-display">q\left(r,t\right)=
\begin{dcases}
Q_0 \mathrm{e}^{-\frac{\sigma}{\varepsilon_0\varepsilon_\text{r}}t}&amp;a&lt;r&lt;b\\
Q_0 \mathrm{e}^{-\frac{\sigma_0}{\varepsilon_0}t}&amp;r&gt;b
\end{dcases}</span> 将上式的解代入 <span class="tex-math">E,j</span> 中即可得到： <span class="tex-math tex-display">\begin{align*}
E\left(r,t\right)&amp;=
\begin{dcases}
\frac{q}{4\pi\varepsilon_0\varepsilon_\text{r}r^2}=\frac{Q_0}{4\pi\varepsilon_0\varepsilon_\text{r}r^2}\mathrm{e}^{-\frac{\sigma}{\varepsilon_0\varepsilon_\text{r}}t}&amp;a&lt;r&lt;b\\
\frac{q}{4\pi\varepsilon_0r^2}=\frac{Q_0}{4\pi\varepsilon_0r^2}\mathrm{e}^{-\frac{\sigma_0}{\varepsilon_0}t}&amp;r&gt;b
\end{dcases}\\
j\left(r,t\right)&amp;=
\begin{dcases}
\frac{\sigma q}{4\pi\varepsilon_0\varepsilon_\text{r}r^2}=\frac{\sigma Q_0}{4\pi\varepsilon_0\varepsilon_\text{r}r^2}\mathrm{e}^{-\frac{\sigma}{\varepsilon_0\varepsilon_\text{r}}t}&amp;a&lt;r&lt;b\\
\frac{\sigma_0 q}{4\pi\varepsilon_0r^2}=\frac{\sigma_0 Q_0}{4\pi\varepsilon_0r^2}\mathrm{e}^{-\frac{\sigma_0}{\varepsilon_0}t}&amp;r&gt;b
\end{dcases}
\end{align*}</span></p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>求两种介质的分界面（半径 <span class="tex-math">b</span> 处）任意时刻 <span class="tex-math">t</span> 的自由电荷量。</p>
<p><strong>【解答】</strong> 要求出分界面处的自由电荷量，只需在半径 <span class="tex-math">b</span> 的内外无限靠近分界面处各作一个球面，它们内部所包含的自由电荷量之差即为分界面处自由电荷量： <span class="tex-math tex-display">\Delta q \left(t\right)=q\left(r=b_+,t\right)-q\left(r=b_-,t\right)=Q_0\left( \mathrm{e}^{-\frac{\sigma_0}{\varepsilon_0}t}-\mathrm{e}^{-\frac{\sigma}{\varepsilon_0\varepsilon_\text{r}}t}\right)</span></p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p>使用焦耳热功率密度，计算整个漏电过程中产生的焦耳热。</p>
<p><strong>【解答】</strong> 先求出任意位置任意时刻的热功率密度： <span class="tex-math tex-display">\omega\left(r,t\right)=jE=
\begin{dcases}
\frac{\sigma Q_0}{4\pi\varepsilon_0\varepsilon_\text{r}r^2}\mathrm{e}^{-\frac{\sigma}{\varepsilon_0\varepsilon_\text{r}}t}\cdot\frac{Q_0}{4\pi\varepsilon_0\varepsilon_\text{r}r^2}\mathrm{e}^{-\frac{\sigma}{\varepsilon_0\varepsilon_\text{r}}t}=\frac{\sigma Q_0^2}{16\pi^2\varepsilon_0^2\varepsilon_\text{r}r^4}\mathrm{e}^{-\frac{2\sigma}{\varepsilon_0\varepsilon_\text{r}^2}t}&amp;a&lt;r&lt;b\\
\frac{\sigma_0 Q_0}{4\pi\varepsilon_0r^2}\mathrm{e}^{-\frac{\sigma_0}{\varepsilon_0}t}\cdot\frac{Q_0}{4\pi\varepsilon_0r^2}\mathrm{e}^{-\frac{\sigma_0}{\varepsilon_0}t}=\frac{\sigma_0 Q_0^2}{16\pi^2\varepsilon_0^2r^4}\mathrm{e}^{-\frac{2\sigma_0}{\varepsilon_0}t}&amp;r&gt;b
\end{dcases}</span> <span class="exam-errata">（勘误：第一行最右端疑为 <span class="tex-math">\frac{\sigma Q_0^2}{16\pi^2\varepsilon_0^2\varepsilon_\text{r}^2r^4}\mathrm{e}^{-\frac{2\sigma}{\varepsilon_0\varepsilon_\text{r}}t}</span>，与下式一致）</span></p>
<p>由此计算在整个放电时间中整个空间电流产生的热： <span class="tex-math tex-display">\begin{gathered}
Q=\int_0^{+\infty}\iiint  \omega\,\mathrm{d}V\mathrm{d}t\\
=\int_0^{+\infty}\left[\int_a^b \frac{\sigma Q_0^2}{16\pi^2\varepsilon_0^2\varepsilon_\text{r}^2r^4}\mathrm{e}^{-\frac{2\sigma}{\varepsilon_0\varepsilon_\text{r}}t}4\pi r^2\mathrm{d}r+\int_b^{+\infty}\frac{\sigma_0 Q_0^2}{16\pi^2\varepsilon_0^2r^4}\mathrm{e}^{-\frac{2\sigma_0}{\varepsilon_0}t}4\pi r^2\mathrm{d}r\right]\mathrm{d}t
\end{gathered}</span> 积分得： <span class="tex-math tex-display">Q=\frac{\frac{1}{\varepsilon_\text{r}}\left(\frac{1}{a}-\frac{1}{b}\right)+\frac{1}{b}}{8\pi\varepsilon_0}Q_0^2=W_\text{e}</span> 恰好等于初始时刻电容器的储能，说明所有的能量都转化为了电流的热耗散。</p>
</dd>
</dl>
</dd>
</dl>
</div>
