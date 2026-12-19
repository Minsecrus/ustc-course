---
title: "2021 年春季学期力学（B）期末试卷（A 卷）参考解答"
---

# 2021 年春季学期力学（B）期末试卷（A 卷）参考解答

<div class="exam-links">

[试题](/physics/mechanics/2021-spring-final-b) / **答案** / [试题+答案](/physics/mechanics/2021-spring-final-b-with-answers) · [下载 PDF（113 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/mechanics/pdf/2021-spring-final-b-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/mechanics/latex/2021-spring-final-b/2021-spring-final-b.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>说明：</strong>共八道大题。本次考试允许携带一张写满笔记的 A4 纸，但不允许使用包括计算器在内的所有电子产品。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span style="color: red">本答案只做参考，如果有使用不同方法解题，也可以类似地按步骤给分。</span></p>
<p>地球潮汐现象由地球运动时受太阳和月球的引力引起，其中月球的作用占主导地位。在相对地球静止的参考系中，地球上海水受月球引力和地球绕月球转动非惯性参考系中的惯性离心力双重作用。（5 分）</p>
<p>其中惯性离心力如图所示红线所示，在地球任意位置都是不变的，它大小由地球质心与月球的距离所决定，在地球质心处与月球引力正好抵消。而当海水靠近月球时（图中 D 位置），月球引力大小超过惯性离心力，海水出现一次涨潮。而海水在背离月球位置（图中 B 位置），惯性离心力大小超过月球引力，海水也会出现一次涨潮。（5 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/mechanics/2021-spring-final-b-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>取直角坐标 <span class="tex-math">Oxy</span>，<span class="tex-math">x</span> 轴沿 <span class="tex-math">ON</span> 方向，<span class="tex-math">y</span> 轴竖直向上。则 <span class="tex-math">B</span> 点坐标为 <span class="tex-math tex-display">\begin{gather*}
x=r\cos\varphi+l\cos\Bigl(\frac{\pi}{2}-\frac{\varphi}{2}\Bigr)=r\cos\varphi+l\sin\frac{\varphi}{2},\\
y=r\sin\varphi-l\sin\Bigl(\frac{\pi}{2}-\frac{\varphi}{2}\Bigr)=r\sin\varphi-l\cos\frac{\varphi}{2},\\
\dot x=-r\sin\varphi\,\dot\varphi-l\cos\frac{\varphi}{2}\,\frac{\dot\varphi}{2}=-r\omega\sin\varphi+\frac12 l\omega\cos\frac{\varphi}{2},\\
\dot y=r\omega\cos\varphi+\frac12 l\omega\sin\frac{\varphi}{2},
\end{gather*}</span> <span class="exam-errata">（勘误：中间一步 <span class="tex-math">l\cos\frac{\varphi}{2}\,\frac{\dot\varphi}{2}</span> 前应为“<span class="tex-math">+</span>”号，与最右端结果一致；解答中 <span class="tex-math">l</span> 即题中的 <span class="tex-math">L</span>）</span> <span class="tex-math tex-display">v=\sqrt{\dot x^2+\dot y^2}=\Bigl[(r\omega)^2+\Bigl(\frac12 l\omega\Bigr)^2-rl\omega^2\sin\frac{\varphi}{2}\Bigr]^{1/2}\tag*{（2 分）}</span> <span class="tex-math tex-display">\begin{gather*}
\ddot x=-r\omega^2\cos\varphi-\frac14 l\omega^2\sin\frac{\varphi}{2},\\
\ddot y=-r\omega^2\sin\varphi+\frac14 l\omega^2\cos\frac{\varphi}{2},
\end{gather*}</span> <span class="tex-math tex-display">a=\sqrt{\ddot x^2+\ddot y^2}=\Bigl[(r\omega^2)^2+\Bigl(\frac14 l\omega^2\Bigr)^2-\frac12 rl\omega^4\sin\frac{\varphi}{2}\Bigr]^{1/2}\tag*{（2 分）}</span> <span class="tex-math tex-display">a_\tau=\frac{\mathrm{d}v}{\mathrm{d}t}=\frac{1}{2v}\frac{\mathrm{d}v^2}{\mathrm{d}t}=-\frac{1}{4v}rl\omega^3\cos\frac{\varphi}{2}\tag*{（2 分）}</span> <span class="tex-math">\varphi=0</span> 时： <span class="tex-math tex-display">\begin{align*}
v&amp;=\omega\Bigl(r^2+\frac14 l^2\Bigr)^{1/2} \qquad\text{（1 分）}\\
a&amp;=\omega^2\Bigl(r^2+\frac{1}{16}l^2\Bigr)^{1/2}=\frac14\omega^2(16r^2+l^2)^{1/2} \qquad\text{（1 分）}\\
a_\tau&amp;=-\frac{1}{4\omega\bigl(r^2+\frac14 l^2\bigr)^{1/2}}rl\omega^3=-\frac{rl\omega^2}{2(4r^2+l^2)^{1/2}} \qquad\text{（1 分）}\\
a_n&amp;=(a^2-a_\tau^2)^{1/2}=\frac{8r^2+l^2}{4(4r^2+l^2)^{1/2}}\omega^2 \qquad\text{（1 分）}\\
\rho&amp;=\frac{v^2}{a_n}=\frac{(4r^2+l^2)^{3/2}}{8r^2+l^2} \qquad\text{（2 分）}
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（1）由动量定理可得 <span class="tex-math tex-display">m\frac{\mathrm{d}v}{\mathrm{d}t}+u\frac{\mathrm{d}m}{\mathrm{d}t}=-mg</span> 代入 <span class="tex-math">m=m_0-m_1t</span>， <span class="tex-math tex-display">\mathrm{d}v=-\frac{m_1u}{m_0-m_1t}\mathrm{d}t-g\mathrm{d}t \tag*{（3 分）}</span> <span class="exam-errata">（勘误：按上式代入应为 <span class="tex-math">\mathrm{d}v=\frac{m_1u}{m_0-m_1t}\mathrm{d}t-g\mathrm{d}t</span>，与下面的积分结果一致）</span></p>
<p>两侧积分，由初始条件 <span class="tex-math">t=0</span> 时，<span class="tex-math">m=m_0</span>， <span class="tex-math tex-display">v=u\ln\frac{m_0}{m_0-m_1t}-gt \tag*{（2 分）}</span> （2）同样由动量定理 <span class="tex-math">\dfrac{\mathrm{d}p}{\mathrm{d}t}=F</span>， <span class="tex-math tex-display">m\frac{\mathrm{d}v}{\mathrm{d}t}+u\frac{\mathrm{d}m}{\mathrm{d}t}=-mg</span> 代入 <span class="tex-math">\dfrac{\mathrm{d}v}{\mathrm{d}t}=a</span>， <span class="tex-math tex-display">m(a+g)=-u\frac{\mathrm{d}m}{\mathrm{d}t}\quad\Rightarrow\quad\frac{a+g}{u}\mathrm{d}t=-\frac{\mathrm{d}m}{m} \tag*{（3 分）}</span> 两侧积分，由初始条件 <span class="tex-math">t=0</span> 时，<span class="tex-math">m=m_0</span>， <span class="tex-math tex-display">m=m_0\mathrm{e}^{-\frac{(a+g)}{u}t} \tag*{（2 分）}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（1）由有效势能的分析可知，对椭圆轨道和圆轨道，其轨迹的长轴的两个端点到轨道的一个焦点的距离满足： <span class="tex-math tex-display">r_1+r_2=-\frac{GMm}{E} \tag*{（2 分）}</span> 这里 <span class="tex-math">E</span> 是总能量：<span class="tex-math">E=-\dfrac{GMm}{R}+\dfrac12 mv^2</span>，所以加速后的能量是加速前的能量 <span class="tex-math">1/2</span>（因为总能量为负）。</p>
<p>初始时刻，在 <span class="tex-math">A</span> 点： <span class="tex-math tex-display">E_0=-\frac{GMm}{R_0}+\frac12 mv_0^2=-\frac12 mv_0^2 \tag*{（2 分）}</span> 加速后瞬间，在 <span class="tex-math">A</span> 点： <span class="tex-math tex-display">E_1=-\frac{GMm}{R_0}+\frac12 mv_1^2=-\frac12 mv_0^2\times\frac12=-\frac14 mv_0^2 \tag*{（2 分）}</span> 从而得： <span class="tex-math tex-display">v_1=\sqrt{\frac32}\,v_0 \tag*{（1 分）}</span> （2）根据开普勒第三定律，有： <span class="tex-math tex-display">\frac{T_0^2}{R_0^3}=\frac{T_1^2}{R_1^3} \tag*{（3 分）}</span> 这里 <span class="tex-math">R_1</span> 为椭圆轨道的半长轴，根据题中的条件有：<span class="tex-math">R_1=2R_0</span>。这样，可得 <span class="tex-math tex-display">T_1=2\sqrt2\,T_0=2\sqrt2\,\frac{2\pi R_0}{v_0} \tag*{（2 分）}</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>上盘与下盘间的摩擦力矩改变两圆盘角动量。根据摩擦力的方向和与转轴中心的位置，可以确定，圆盘 A 上任意微元产生的力矩都是沿着转轴方向。</p>
<p>考虑圆盘 A 上离转轴距离为 <span class="tex-math">r\to r+\mathrm{d}r</span> 间的微元对圆盘 B 产生的摩擦力矩 <span class="tex-math tex-display">\mathrm{d}M=r\,\mathrm{d}f=r\times\mu g\,\mathrm{d}m=r\times\mu g\times\frac{3m}{\pi R^2}2\pi r\,\mathrm{d}r \tag*{（2 分）}</span> 积分得到圆盘 A 对圆盘 B 产生的总力矩为 <span class="tex-math tex-display">M=\int_0^R\frac{6\mu mg}{R^2}r^2\,\mathrm{d}r=2\mu mgR \tag*{（2 分）}</span> <span class="tex-math tex-display">\begin{align*}
&amp;\text{圆盘 A 的转动：}I_A(\omega-\omega_0)=-M\Delta t \qquad\text{（2 分）}\\
&amp;\text{圆盘 B 的转动：}I_B(\omega-0)=M\Delta t \qquad\text{（2 分）}\\
&amp;\text{其中}\quad I_A=\frac32 mR^2,\ I_B=\frac12 mR^2 \qquad\text{（2 分）}
\end{align*}</span> 解得： <span class="tex-math tex-display">\omega=\frac34\omega_0,\quad \Delta t=\frac{3\omega_0R}{16\mu g} \tag*{（2 分）}</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/mechanics/2021-spring-final-b-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p>（1）沿 <span class="tex-math">x</span> 方向的力：重力分量，摩擦力 <span class="tex-math tex-display">mg\sin\theta-f=ma_c \tag*{（1 分）}</span> 对质心的力矩：摩擦力矩 <span class="tex-math tex-display">fR=I_c\alpha \tag*{（2 分）}</span> <span class="tex-math tex-display">I_c=\frac25 mR^2 \tag*{（1 分）}</span> 纯滚动条件：<span class="tex-math">a_c=R\alpha</span>。（2 分）</p>
<p>得： <span class="tex-math tex-display">a_c=\frac57 g\sin\theta \tag*{（1 分）}</span> （2）纯滚动静摩擦力不做功，机械能守恒： <span class="tex-math tex-display">mgh=\frac12 mv_c^2+\frac12 I_c\omega^2 \tag*{（2 分）}</span> 纯滚动条件 <span class="tex-math">v_c=R\omega</span>。（2 分）</p>
<p>得 <span class="tex-math tex-display">v_c=\sqrt{\frac{10}{7}gh} \tag*{（2 分）}</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p><span style="color: red"><strong>本题重点在于驱动力形式是 <span class="tex-math">\sin\omega t</span>，而不是通常课堂讲的 <span class="tex-math">\cos\omega t</span>。</strong></span></p>
<p>系统运动满足阻尼振子模型： <span class="tex-math tex-display">m\ddot x+h\dot x=k(x'-x)</span> 代入 <span class="tex-math">x'</span> 的运动条件有： <span class="tex-math tex-display">m\ddot x+h\dot x+kx=ka\sin(\omega t)</span> 阻尼因数 <span class="tex-math">\beta=h/2m</span>，弹簧的本征频率 <span class="tex-math">\omega_0=(k/m)^{1/2}</span>，方程变为： <span class="tex-math tex-display">\ddot x+2\beta\dot x+\omega_0^2x=a\omega_0^2\sin(\omega t) \tag*{（4 分）}</span> 方程的通解为： <span class="tex-math tex-display">x(t)=A_0\mathrm{e}^{-\beta t}\cos(\omega_ft+\varphi_f)+B\sin(\omega t-\varphi) \tag*{（4 分）}</span> 这里 <span class="tex-math tex-display">\begin{align*}
\omega_f&amp;=\sqrt{\omega_0^2-\beta^2} \qquad\text{（1 分）}\\
B&amp;=\frac{a\omega_0^2}{\sqrt{(\omega_0^2-\omega^2)^2+4\beta^2\omega^2}} \qquad\text{（1 分）}\\
\tan\varphi&amp;=\frac{2\beta\omega}{\omega_0^2-\omega^2} \qquad\text{（1 分）}
\end{align*}</span> 由初始条件 <span class="tex-math">t=0</span>，<span class="tex-math">x=0</span>，<span class="tex-math">v=0</span> 得： <span class="tex-math tex-display">\begin{gather*}
A_0\cos(\varphi_f)-B\sin(\varphi)=0,\\
-\beta A_0\cos(\varphi_f)-\omega_fA_0\sin(\varphi_f)+B\omega\cos(\varphi)=0,
\end{gather*}</span> 从而得： <span class="tex-math tex-display">\begin{align*}
A_0&amp;=B\sqrt{\sin^2\varphi+\Bigl(\frac{\omega\cos(\varphi)-\beta\sin(\varphi)}{\omega_f}\Bigr)^2} \qquad\text{（2 分）}\\
\tan\varphi_f&amp;=\frac{\omega\cos\varphi-\beta\sin\varphi}{\omega_f\sin\varphi} \qquad\text{（2 分）}
\end{align*}</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>（1）由已知的入射波在原点 <span class="tex-math">O</span> 的振动，可得左行的入射波为 <span class="tex-math tex-display">\xi_{\mathrm{IN}}=A\cos\Bigl(\omega t+\frac{2\pi}{\lambda}x\Bigr)\ (\mathrm{m}) \tag*{（2 分）}</span> （2）传播到反射点的相位为 <span class="tex-math tex-display">\omega t-\frac{2\pi}{\lambda}\cdot\frac54\lambda=\omega t-\frac52\pi \tag*{（2 分）}</span> 反射后相位有 <span class="tex-math">\pi</span> 突变，故反射波在反射点的相位为 <span class="tex-math">\omega t-\frac72\pi</span>，在 <span class="tex-math">O</span> 点的相位又比反射点的相位落后 <span class="tex-math">\frac52\pi</span>，故反射波在 <span class="tex-math">O</span> 点的相位为 <span class="tex-math tex-display">\omega t-\frac72\pi-\frac52\pi=\omega t-6\pi \tag*{（2 分）}</span> 据此，反射波的数学表达式为 <span class="tex-math tex-display">\xi_{\mathrm{OUT}}=A\cos\Bigl(\omega t-\frac{2\pi}{\lambda}x-6\pi\Bigr)\ (\mathrm{m})</span> 或等效地改述成 <span class="tex-math tex-display">\xi_{\mathrm{OUT}}=A\cos\Bigl(\omega t-\frac{2\pi}{\lambda}x\Bigr)\ (\mathrm{m}) \tag*{（2 分）}</span> （3）绳中的合成波为 <span class="tex-math tex-display">\xi=\xi_{\mathrm{IN}}+\xi_{\mathrm{OUT}}=2A\cos\Bigl(\frac{2\pi}{\lambda}x\Bigr)\cos\omega t\ (\mathrm{m}) \tag*{（2 分）}</span> 此即为驻波方程。当 <span class="tex-math">\frac{2\pi}{\lambda}x=(2k+1)\frac{\pi}{2}</span>，<span class="tex-math">k=0,\pm1,\pm2,\cdots</span> 时振幅为 0，对应波节，波节的位置可表述为 <span class="tex-math tex-display">x=\Bigl(k+\frac12\Bigr)\frac{\lambda}{2}\ (\mathrm{m}),\quad k=0,\pm1,\pm2,\cdots \tag*{（2 分）}</span> 类似地可导得振幅最大的各点，即波腹的位置为 <span class="tex-math tex-display">x=k\frac{\lambda}{2}\ (\mathrm{m}),\quad k=0,\pm1,\pm2,\cdots \tag*{（2 分）}</span> 驻波波形解图见下图：（2 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/mechanics/2021-spring-final-b-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</div>
