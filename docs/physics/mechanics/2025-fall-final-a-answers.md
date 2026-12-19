---
title: "2025 年秋季学期力学（A）期末试卷参考解答"
---

# 2025 年秋季学期力学（A）期末试卷参考解答

<div class="exam-links">

[试题](/physics/mechanics/2025-fall-final-a) / **答案** / [试题+答案](/physics/mechanics/2025-fall-final-a-with-answers) · [下载 PDF（58 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/mechanics/pdf/2025-fall-final-a-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/mechanics/latex/2025-fall-final-a/2025-fall-final-a.tex)

</div>

## 一、简答题（每题 5 分，共 25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>能，略。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>潮汐，略。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">\dfrac{A_1A_2}{\sqrt{A_1^2-A_2^2}}\sqrt{2gh}</span></p>
<p>流量守恒 <span class="tex-math">A_1v_1=A_2v_2</span></p>
<p>伯努利方程 <span class="tex-math">\dfrac12\rho v_1^2+\rho gh=\dfrac12\rho v_2^2</span></p>
<p>解得流量 <span class="tex-math">A_1v_1=A_2v_2=\dfrac{A_1A_2}{\sqrt{A_1^2-A_2^2}}\sqrt{2gh}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">A\cos(\omega t+kx-2kx_0+\phi_0+\pi)</span></p>
<p>反射波方向相反 <span class="tex-math">y'=A\cos(\omega t+kx+\phi')</span></p>
<p>半波损失 <span class="tex-math">y'(x_0)=-y(x_0)</span></p>
<p>解得 <span class="tex-math">y'=A\cos(\omega t+kx-2kx_0+\phi_0+\pi)</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>钟慢，略。</p>
</dd>
</dl>
</div>

## 二、（15 分）

<div class="exam-body" v-pre>
<p>偏东 <span class="tex-math">7.7\times10^{-3}\,\mathrm{m}</span>。</p>
<p>水平方向受科里奥利力 <span class="tex-math">\ddot x=-2\omega\dot y</span> (1)</p>
<p><span class="tex-math">y</span> 方向自由落体 <span class="tex-math">\dot y=-gt</span> (2)</p>
<p>(2) 代入 (1)，积分两次，得 <span class="tex-math">x=\dfrac13\omega gt^3</span>。</p>
<p><span class="tex-math">t=\sqrt{\dfrac{2h}{g}}</span>，地球自转角速度 <span class="tex-math">\omega=\dfrac{2\pi}{60\times60\times24}\,\mathrm{s^{-1}}</span>，代入即得答案。</p>
</div>

## 三、（15 分）

<div class="exam-body" v-pre>
<p><span class="tex-math">T=2\pi\sqrt{\dfrac{m+\frac{J}{R^2}}{k}}</span></p>
<p><span class="tex-math">E=\dfrac12 mv^2+\dfrac12 J\left(\dfrac{v}{R}\right)^2+\dfrac12 kx^2=\dfrac12\left(m+\dfrac{J}{R^2}\right)v^2+\dfrac12 kx^2</span> 是简谐运动的等价描述。</p>
<p>若对上面的说法有疑问，将两边对 <span class="tex-math">t</span> 求导 <span class="tex-math">\left(m+\dfrac{J}{R^2}\right)\dot vv+k\dot xx=0</span>，</p>
<p>化简得简谐运动标准形式 <span class="tex-math">\ddot x+\dfrac{k}{m+\frac{J}{R^2}}x=0</span>。</p>
</div>

## 四、（15 分）

<div class="exam-body" v-pre>
<p>（1）<span class="tex-math">\theta=\arccos\left(1-\dfrac{54m^2v_0^2}{(3m+2M)(27m+16M)gl}\right)</span></p>
<p>以杆上端为参考点，角动量守恒 <span class="tex-math">L_{\text{弹}}=(I_{\text{弹}}+I_{\text{杆}})\omega</span>， <span class="tex-math tex-display">L_{\text{弹}}=\frac34 mv_0l,\quad I_{\text{弹}}=\frac{9}{16}ml^2,\quad I_{\text{杆}}=\frac13 Ml^2</span> 解得 <span class="tex-math tex-display">\omega=\frac{\frac34 m}{\frac{9}{16}m+\frac13 M}\,\frac{v_0}{l}=\frac{36m}{27m+16M}\,\frac{v_0}{l}</span> 能量守恒 <span class="tex-math tex-display">\frac12(I_{\text{弹}}+I_{\text{杆}})\omega^2=\frac12 Mgl(1-\cos\theta)+\frac34 mgl(1-\cos\theta)</span> 解得 <span class="tex-math">\theta=\arccos\left(1-\dfrac{54m^2v_0^2}{(3m+2M)(27m+16M)gl}\right)</span>。</p>
<p>（2）<span class="tex-math">\theta=\arccos\left(1-\dfrac{27m^2v_0^2}{64M^2gl}\right)</span></p>
<p>类似地，角动量守恒 <span class="tex-math">\frac38 mv_0l=\frac13 Ml^2\omega</span>，解得 <span class="tex-math">\omega=\dfrac{9mv_0}{8Ml}</span>。</p>
<p>能量守恒 <span class="tex-math">\frac12\left(\frac13 Ml^2\right)\omega^2=\frac12 Mgl(1-\cos\theta)</span>，</p>
<p>解得 <span class="tex-math">\theta=\arccos\left(1-\dfrac{27m^2v_0^2}{64M^2gl}\right)</span>。</p>
</div>

## 五、（15 分）

<div class="exam-body" v-pre>
<p>（1）<span class="tex-math">\dfrac{\mathrm{d}p}{\mathrm{d}r}=\rho\dfrac{v^2}{r}</span></p>
<p>取微元，压强差提供向心力 <span class="tex-math">\rho\dfrac{v^2}{r}s\,\mathrm{d}r=s\,\mathrm{d}p</span>，化简即得答案。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/mechanics/2025-fall-final-a-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>（2）伯努利方程 <span class="tex-math">\frac12\rho v^2+p=C</span>，</p>
<p>两边微分 <span class="tex-math">\rho v\,\mathrm{d}v+\mathrm{d}p=0</span>，</p>
<p>代入（1）结果 <span class="tex-math">\rho v\,\mathrm{d}v+\rho\dfrac{v^2}{r}\mathrm{d}r=0</span>，</p>
<p>即 <span class="tex-math">\mathrm{d}(vr)=v\,\mathrm{d}r+r\,\mathrm{d}v=0</span>，<span class="tex-math">vr=C</span>。</p>
</div>

## 六、（15 分）

<div class="exam-body" v-pre>
<p><span class="tex-math">\dfrac{10}{3}\,\mathrm{s}</span></p>
<p>光的多普勒效应 <span class="tex-math">\nu'=\nu\sqrt{\dfrac{1+\frac{v}{c}}{1-\frac{v}{c}}}</span>，代入即得答案。</p>
</div>
