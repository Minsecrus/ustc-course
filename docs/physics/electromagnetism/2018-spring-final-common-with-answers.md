---
title: "2018 年春季学期电磁学期末考试公共试题及参考解答"
---

# 2018 年春季学期电磁学期末考试公共试题及参考解答

<div class="exam-links">

[试题](/physics/electromagnetism/2018-spring-final-common) / [答案](/physics/electromagnetism/2018-spring-final-common-answers) / **试题+答案** · [下载 PDF（97 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/electromagnetism/pdf/2018-spring-final-common-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electromagnetism/latex/2018-spring-final-common/2018-spring-final-common.tex)

</div>

<div class="exam-body" v-pre>
<div class="center">
<p>（任意矢量 <span class="tex-math">\vec A</span> 满足：<span class="tex-math">\nabla\times\left(\nabla\times\vec A\right)=\nabla\left(\nabla\cdot\vec A\right)-\nabla^2\vec A</span>）</p>
</div>
</div>

## 一、公共题（共 50 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（17 分）<strong>磁镜</strong></p>
<p>（1）一个半径为 <span class="tex-math">R</span>，电流为 <span class="tex-math">I</span> 的电流圆环，求在轴线上的磁感应强度。（5 分）</p>
<p>（2）设两个线圈各有 <span class="tex-math">N</span> 匝线圈，通以相同的电流为 <span class="tex-math">I</span>，两个线圈的半径都为 <span class="tex-math">R</span>. 如果两个线圈之间的距离为 <span class="tex-math">10R</span>，这时两个线圈之间的磁场就形成了一个磁镜，带电粒子在磁镜中磁矩是守恒量。宇宙射线中的带电粒子在各个方向均匀进入这个磁镜中，则什么角度范围内的带电粒子进入这个磁镜后会被捕获？（6 分）</p>
<p>（3）带电粒子在磁镜中运动，如果磁感应强度为 <span class="tex-math">B</span> 处的回旋半径 <span class="tex-math">a</span>，证明：（6 分） <span class="tex-math tex-display">a\sqrt{B}=\text{不变量}</span></p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electromagnetism/2018-spring-final-common-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> （1）设电流环的轴线为 <span class="tex-math">x</span> 轴，在圆环上取一段圆弧，则该电流元在轴线上的磁感应强度为： <span class="tex-math tex-display">dB=\frac{\mu_0}{4\pi}\frac{IRd\varphi}{r^2}=\frac{\mu_0}{4\pi}\frac{IRd\varphi}{\left(R^2+x^2\right)}</span> 方向垂直于 <span class="tex-math">r</span> 方向，整个电流环在该点叠加的磁感应强度沿 <span class="tex-math">x</span> 轴方向，所以 <span class="tex-math tex-display">B=\int_0^{2\pi}\frac{\mu_0}{4\pi}\frac{IRd\varphi}{\left(R^2+x^2\right)}\sin\theta
=\int_0^{2\pi}\frac{\mu_0}{4\pi}\frac{IR^2d\varphi}{\left(R^2+x^2\right)^{3/2}}
=\frac{\mu_0}{2}\frac{IR^2}{\left(R^2+x^2\right)^{3/2}}</span></p>
<p>（2）载流 <span class="tex-math">N</span> 匝圆线圈（位于坐标原点）在轴线上某点的磁感应强度为： <span class="tex-math tex-display">B_x=\frac{\mu_0}{2}\frac{NIR^2}{\left(R^2+x^2\right)^{3/2}}</span> 坐标原点取在两个线圈的中心处，假设两个线圈中心距离为 <span class="tex-math">d</span>，则两组线圈叠加的磁场为：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electromagnetism/2018-spring-final-common-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p><span class="tex-math tex-display">B_x=\frac{\mu_0}{2}\frac{NIR^2}{\left(R^2+\left(\dfrac d2+x\right)^2\right)^{3/2}}
+\frac{\mu_0}{2}\frac{NIR^2}{\left(R^2+\left(\dfrac d2-x\right)^2\right)^{3/2}}</span> 如果两个线圈之间的距离为 <span class="tex-math">10R</span>，则每个线圈中心处的磁场为最大，其值为 <span class="tex-math tex-display">\begin{aligned}
B_{\max}&amp;=\frac{\mu_0}{2}\frac{NIR^2}{\left(R^2+\left(5R+5R\right)^2\right)^{3/2}}
+\frac{\mu_0}{2}\frac{NIR^2}{\left(R^2+\left(5R-5R\right)^2\right)^{3/2}}\\
&amp;=\frac{\mu_0}{2}\frac{NIR^2}{\left(101R^2\right)^{3/2}}+\frac{\mu_0}{2}\frac{NI}{R}
\approx\frac{\mu_0}{2}\frac{NI}{1000R}+\frac{\mu_0}{2}\frac{NI}{R}
\approx\frac{\mu_0}{2}\frac{NI}{R}
\end{aligned}</span> 中心处磁场为最小，其值为： <span class="tex-math tex-display">B_{\min}=\frac{\mu_0}{2}\frac{NIR^2}{\left(26R^2\right)^{3/2}}+\frac{\mu_0}{2}\frac{NIR^2}{\left(26R^2\right)^{3/2}}
=\frac{\mu_0NI}{\sqrt{17576}\,R}\approx0.0075\frac{\mu_0NI}{R}</span> 带电粒子在磁镜中磁矩是守恒量，磁矩为 <span class="tex-math tex-display">\mu=SI=\pi R^2\frac{q}{T}=\frac12\frac{mv_\perp^2}{B}=\frac{mv^2\sin^2\theta}{2B}</span> 所以 <span class="tex-math tex-display">\frac{\frac12mv^2\sin^2\theta}{B_{\min}}=\frac{\frac12mv^2}{B_{\max}}</span> <span class="tex-math tex-display">\sin\theta=\sqrt{\frac{B_{\min}}{B_{\max}}}=\sqrt{\frac{0.0075}{0.5}}=0.1228</span> <span class="tex-math tex-display">\theta=7.06^\circ</span> 即宇宙射线中的带电粒子是以水平轴线成 <span class="tex-math">14.12^\circ</span> 的左右两个锥体之外上下两个锥体内进入该磁镜时，会被磁镜捕获。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electromagnetism/2018-spring-final-common-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
<p>（3）因为带电粒子在 <span class="tex-math">B</span> 处的回旋半径为 <span class="tex-math tex-display">a=\frac{mv\sin\theta}{qB},\quad\text{则 }a^2=\frac{m^2v^2\sin^2\theta}{q^2B^2}</span> <span class="tex-math tex-display">\mu=\frac{\frac12mv^2\sin^2\theta}{B},\quad v^2\sin^2\theta=\frac{2\mu B}{m}\text{，代入上式，有}</span> <span class="tex-math tex-display">a^2=\frac{m^22\mu B}{q^2B^2m}=\frac{2m\mu}{q^2B}</span> 即： <span class="tex-math tex-display">a\sqrt{B}=\sqrt{\frac{2m\mu}{q^2}}=\text{守恒量}</span> 因为电量，质量（非相对论）和磁矩都是不变量；所以该式是不变量。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（16 分）<strong>同轴电缆</strong></p>
<p>同轴电缆的内导体是半径为 <span class="tex-math">a</span> 的空心圆柱，外导体是半径为 <span class="tex-math">b</span> 的薄圆柱面，其厚度可以忽略不计，内、外导体间填充有绝对磁导率分别为 <span class="tex-math">\mu_1</span>、<span class="tex-math">\mu_2</span> 和 <span class="tex-math">\mu_3</span> 的三种磁介质，每种磁介质均占三分之一的圆柱间体积，分界面正好沿半径方向，如图所示. 设内圆柱面内沿轴线方向流有大小相等，方向相反的电流，电流面密度为 <span class="tex-math">i</span>；求：</p>
<p>（1）各区域的磁感应强度和磁场强度；（8 分）</p>
<p>（2）同轴电缆单位长度所储存的磁场能量；（4 分）</p>
<p>（3）同轴电缆单位长度的自感。（4 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electromagnetism/2018-spring-final-common-with-answers-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> （1）由安培环路定律，得： <span class="tex-math tex-display">\begin{cases}
\vec H_0=0 &amp; (0&lt;r&lt;a)\\[2pt]
\vec H_1+\vec H_2+\vec H_3=\dfrac{3i2\pi a}{2\pi r}\vec e_\phi=\dfrac{3ia}{r}\vec e_\phi &amp; (a&lt;r&lt;b)\\[6pt]
\vec H_4=0 &amp; (r&gt;b)
\end{cases}</span> 由于 <span class="tex-math">\vec B=\mu\vec H</span>，所以 <span class="tex-math tex-display">\begin{cases}
\vec B_0=0 &amp; (0&lt;r&lt;a)\\[2pt]
\dfrac{\vec B_1}{\mu_1}+\dfrac{\vec B_2}{\mu_2}+\dfrac{\vec B_3}{\mu_3}=\dfrac{3ia}{r}\vec e_\phi &amp; (a&lt;r&lt;b)\\[6pt]
\vec B_4=0 &amp; (r&gt;b)
\end{cases}</span> 因为同轴电缆线内外导体间的磁场沿 <span class="tex-math">\varphi</span>，即沿圆柱体的圆周方向，在三种介质分界面上只有法向分量，由边界条件知，<span class="tex-math">B_1=B_2=B_3</span>，所以 <span class="tex-math tex-display">\vec B_1=\vec B_2=\vec B_3=\frac{3ia}{r\left(\dfrac1{\mu_1}+\dfrac1{\mu_2}+\dfrac1{\mu_3}\right)}\vec e_\phi=\frac{3\mu'ia}{r}\vec e_\phi,\quad(a&lt;r&lt;b)</span> <span class="tex-math">\vec e_\varphi</span> 是沿圆周方向的单位矢量，按圆柱体内电流的右手螺线方向；<span class="tex-math">\dfrac1{\mu'}=\dfrac1{\mu_1}+\dfrac1{\mu_2}+\dfrac1{\mu_3}</span>.</p>
<p>（2）长度为 <span class="tex-math">l</span> 的同轴电缆内的磁场能量为 <span class="tex-math tex-display">\begin{aligned}
W_m&amp;=\frac12\int_a^b\frac{B_1^2}{\mu_1}\frac23\pi rl\,dr+\frac12\int_a^b\frac{B_2^2}{\mu_2}\frac23\pi rl\,dr+\frac12\int_a^b\frac{B_3^2}{\mu_3}\frac23\pi rl\,dr\\
&amp;=3\pi\mu'i^2a^2l\ln\left(\frac ba\right)
\end{aligned}</span> 单位长度的磁能为：<span class="tex-math">\dfrac{W_m}{l}=3\pi\mu'i^2a^2\ln\left(\dfrac ba\right)</span></p>
<p>（3）由 <span class="tex-math">W_m=\dfrac12LI^2</span>；得到：<span class="tex-math">W_m=\dfrac12L\left(2\pi ai\right)^2=2\pi^2a^2Li^2</span></p>
<p>单位长度的自感为： <span class="tex-math tex-display">L=\frac{2W_m}{I^2l}=\frac{W_m}{2\pi^2a^2i^2l}=\frac{3\pi\mu'i^2a^2l\ln\left(\dfrac ba\right)}{2\pi^2a^2i^2l}=\frac{3\mu'}{2\pi}\ln\left(\frac ba\right)</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（17 分）<strong>“涡流”</strong></p>
<p>（1）一个半径为 <span class="tex-math">a</span>，非常薄（厚度为 <span class="tex-math">b</span>）的导体圆盘放置在 <span class="tex-math">xy</span> 平面上，导体的电导率为 <span class="tex-math">\sigma</span>，磁导率为 <span class="tex-math">\mu_0</span>，原点在圆盘中心，空间加上磁场为：<span class="tex-math">\vec B=B_0\cos\left(\omega t+\varphi\right)\vec e_z</span>，请给出圆盘上半径为 <span class="tex-math">r</span> 处的涡流密度 <span class="tex-math">j_f</span>.（6 分）</p>
<p>（2）请求出圆盘的总磁矩，并给出远处 <span class="tex-math">P</span> 点（<span class="tex-math">r\gg a</span>）由涡流产生的磁感应强度。（6 分）</p>
<p>（3）导体置于随时间变化的磁场中时，导体内部会出现“涡流”，即导体中自由电子在涡旋电场作用下形成的电流，涡旋电流又产生磁场，相当于一种“自激”效应。如果导体的电导率为 <span class="tex-math">\sigma</span>，磁导率为 <span class="tex-math">\mu_0</span>，当涡流达到稳恒流动时（<span class="tex-math">\nabla\cdot\vec j_f=0</span>），请证明：涡流密度 <span class="tex-math">j_f</span> 满足以下方程：（5 分） <span class="tex-math tex-display">\nabla^2\vec j_f=\sigma\mu_0\frac{\partial\vec j_f}{\partial t}</span></p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electromagnetism/2018-spring-final-common-with-answers-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> （1）取一半径为 <span class="tex-math">r</span> 的圆，根据电磁感应定律，由于涡旋电场沿圆的切线方向，大小处处相等，故 <span class="tex-math tex-display">2\pi rE=-\frac{\partial B}{\partial t}\pi r^2=B_0\omega\pi r^2\sin\left(\omega t+\varphi\right)</span> <span class="tex-math tex-display">\vec E=\frac{B_0\omega r}{2}\sin\left(\omega t+\varphi\right)\vec e_\theta</span> 所以，有： <span class="tex-math tex-display">\vec j_f=\sigma\vec E=\frac{B_0\sigma\omega r}{2}\sin\left(\omega t+\varphi\right)\vec e_\theta</span></p>
<p>（2）圆盘的磁矩为： <span class="tex-math tex-display">dm=\pi r^2dI=\pi r^2j_fb\,dr=\frac{\pi B_0\sigma b\omega\sin\left(\omega t+\varphi\right)r^3dr}{2}</span> 总磁矩为： <span class="tex-math tex-display">m=\int_0^adm=\frac{\pi B_0\sigma b\omega\sin\left(\omega t+\varphi\right)}{2}\int_0^ar^3dr=\frac{\pi B_0\sigma b\omega a^4\sin\left(\omega t+\varphi\right)}{8}</span> <span class="tex-math tex-display">\vec m=m\vec e_z</span> <span class="tex-math tex-display">\begin{cases}
B_r=\dfrac{\mu_0}{4\pi}\dfrac{2m_{/\!/}}{R^3}=\dfrac{\mu_0}{16}\dfrac{B_0\sigma b\omega a^4\sin\left(\omega t+\varphi\right)}{R^3}\cos\theta\\[10pt]
B_\theta=-\dfrac{\mu_0}{4\pi}\dfrac{m_\perp}{R^3}=-\dfrac{\mu_0}{32}\dfrac{B_0\sigma b\omega a^4\sin\left(\omega t+\varphi\right)}{R^3}\sin\theta
\end{cases}</span></p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electromagnetism/2018-spring-final-common-with-answers-fig-06.svg" alt="图 6" loading="lazy" /></span></div>
</div>
<p>或者总磁感应强度为：（这部分可计算，如没有计算不扣分） <span class="tex-math tex-display">B=\sqrt{B_r^2+B_\theta^2}=\frac{\mu_0}{32}\frac{B_0\sigma b\omega a^4\sin\left(\omega t+\varphi\right)}{R^3}\sqrt{1+3\cos^2\theta}</span> 方向，与 <span class="tex-math">r</span> 方向成 <span class="tex-math">\alpha</span> 角度，其值为： <span class="tex-math tex-display">\tan\alpha=\frac{B_\theta}{B_r}=\frac12\tan\theta</span></p>
<p>（3）根据电磁感应定律，有 <span class="tex-math tex-display">\nabla\times\vec E=-\frac{\partial\vec B}{\partial t}</span> 稳定的涡流满足：<span class="tex-math">\nabla\cdot\vec j=0</span>，涡流产生的磁感应强度满足 <span class="tex-math">\nabla\times\vec B=\mu_0\vec j_f</span>，</p>
<p>根据欧姆定律，<span class="tex-math">\vec j_f=\sigma\vec E</span>，代入上式 <span class="tex-math tex-display">\nabla\times\sigma\vec E=-\sigma\frac{\partial\vec B}{\partial t},\quad\nabla\times\vec j_f=-\sigma\frac{\partial\vec B}{\partial t}</span> 对该式两边用 <span class="tex-math">\nabla</span> 左叉乘，则 <span class="tex-math tex-display">\nabla\times\left(\nabla\times\vec j_f\right)=-\sigma\frac{\partial\left(\nabla\times\vec B\right)}{\partial t}=-\sigma\mu_0\frac{\partial\vec j_f}{\partial t}</span> 因为： <span class="tex-math tex-display">\nabla\times\left(\nabla\times\vec j_f\right)=\nabla\left(\nabla\cdot\vec j_f\right)-\nabla^2\vec j_f=-\nabla^2\vec j_f</span> 最终得： <span class="tex-math tex-display">\nabla^2\vec j_f=\sigma\mu_0\frac{\partial\vec j_f}{\partial t}</span></p>
</dd>
</dl>
</div>
