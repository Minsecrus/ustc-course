---
title: "2023 年秋季学期力学（A）期末试卷及参考解答"
---

# 2023 年秋季学期力学（A）期末试卷及参考解答

<div class="exam-links">

[试题](/physics/mechanics/2023-fall-final-a) / [答案](/physics/mechanics/2023-fall-final-a-answers) / **试题+答案** · [下载 PDF（132 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/mechanics/pdf/2023-fall-final-a-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/mechanics/latex/2023-fall-final-a/2023-fall-final-a.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>说明：</strong>本次考试为半开卷考试。不能简单给出结果，需写出分析过程。涉及到计算如没有计算器可以估算。</p>
</div>

## 一、简要回答题（每题 5 分，共 25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>地球上为什么会有潮汐现象？太阳和月球哪一个对地球上潮汐的影响大？为什么？</p>
<p><strong>【解答】</strong> 引力与距离 <span class="tex-math">r</span> 的平方成反比、引力的梯度与 <span class="tex-math">r</span> 的立方成反比，距离越小，梯度越大；天体不同位置的距离 <span class="tex-math">r</span> 不一致，存在引力差，进而产生潮汐现象。（3 分）地月之间的距离比日地之间的小很多，所以月球的影响大。（2 分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>分析并估算你平时正常行走时所受科氏力的大小。合肥纬度约为 <span class="tex-math">30^\circ</span>。</p>
<p><strong>【解答】</strong> 取行走速度 <span class="tex-math">V=1\,\mathrm{m/s}</span>，人体质量 <span class="tex-math">m=65\,\mathrm{kg}</span>（速度和质量设置合理，1 分）</p>
<p>地球自转角速度 <span class="tex-math">\omega=7.3\times10^{-5}\,\mathrm{rad/s}</span>（1 分）</p>
<p><span class="tex-math">F_{\mathrm{cor}}=2m\vec\omega\times\vec v</span>（1 分）</p>
<p>南北向行走：<span class="tex-math">F_{\mathrm{cor}1}=2m\omega\sin(30^\circ)=4.75\times10^{-3}\,\mathrm N</span>，（1 分）</p>
<p>东西向行走：<span class="tex-math">F_{\mathrm{cor}2}=2m\omega\sin(90^\circ)=9.49\times10^{-3}\,\mathrm N</span>，（1 分）</p>
<p>所以，<span class="tex-math">4.75\times10^{-3}\,\mathrm N&lt;F_{\mathrm{cor}}&lt;9.49\times10^{-3}\,\mathrm N</span>（未讨论方向的区别只给其中一个的 1 分） <span class="exam-note">（注：两式中已代入 <span class="tex-math">V=1\,\mathrm{m/s}</span>）</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>往暖水瓶灌水时会听到发出的声音声调逐渐升高，解释这一现象产生的物理原因。</p>
<p><strong>【解答】</strong> 向暖水瓶灌水时水与瓶壁撞击会激发声波。由于暖水瓶一端封闭一端开放，声波形成驻波，其波长满足： <span class="tex-math tex-display">\lambda=\frac{2L}{n+\frac12},\qquad(n=0,1,2,\dots)</span> 其中，<span class="tex-math">L</span> 是暖水瓶中未注水的部分，尤其是基频波长为 <span class="tex-math">\lambda=4L</span>。对应的频率 <span class="tex-math">\nu=c/\lambda</span>，随着 <span class="tex-math">L</span> 减小频率增大，因此声调升高。</p>
<p>提到驻波，得 2 分，给出驻波波长关系得 2 分，其余部分 1 分。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>在狭义相对论中，事件的时序依赖于参考系的选择，不再是绝对的。这样会不会导致有因果关系的两个事件在某个参考系中先后次序颠倒？为什么？</p>
<p><strong>【解答】</strong> 不会（2 分）。设两个事件在一个参考系中的时空坐标为 <span class="tex-math">(t_1,x_1)</span>，<span class="tex-math">(t_2,x_2)</span>，为了书写简单，将空间位置信息用一维表示。两个事件有因果关系，可知 <span class="tex-math">\dfrac{x_2-x_1}{t_2-t_1}&lt;c</span>。由洛伦兹变换，可以验证两事件的时间差 <span class="tex-math">t_2-t_1</span> 的符号是确定的（不可能随参考系的选择而改变）。（3 分）</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>欧洲大型强子对撞机 LHC 是目前世界上能量最高的强子对撞机。科学家利用一系列复杂的加速设备将质子的能量增加到 <span class="tex-math">6.8\times10^{12}\,\mathrm{eV}</span>，其速度非常接近光速。控制两束该能量的质子相向运动，以地面为参考建立静止的坐标系，假设它们初始时刻的速度都可以认为是光速 <span class="tex-math">c</span>，且分别沿 <span class="tex-math">x</span> 轴的正方向和负方向相向运动，在坐标原点处发生碰撞。请问，在地面上的科学家看来，这两束质子的相对速度是多少？是否违背狭义相对论中爱因斯坦光速不变原理？请做出解释。</p>
<p><strong>【解答】</strong> 在地面科学家看来，两束质子的相对运动速度是 <span class="tex-math">2c</span>。（2 分）</p>
<p>这不违背爱因斯坦光速不变原理，狭义相对论里只规定了在任何一个惯性参考系，物体的运动速度不能超过真空光速，但两个质子（A 和 B）之间的相对速度是在科学家（C）看来的速度，并不是在 A 看来 B 的速度。在 C 看来 A 的速度没有超光速，在 C 看来，B 也没有超光速。因此，并不违背光速不变原理。（3 分）</p>
</dd>
</dl>
</div>

## 二、（15 分）

<div class="exam-body" v-pre>
<p>参考系 <span class="tex-math">K'</span> 相对于惯性系 <span class="tex-math">K</span> 以速度 <span class="tex-math">\vec v</span> 匀速运动。在参考系 <span class="tex-math">K</span> 中，一质量为 <span class="tex-math">m</span> 的物体在常力 <span class="tex-math">\vec F</span> 作用下沿与 <span class="tex-math">\vec v</span> 相同的方向直线运动，速度由 <span class="tex-math">\vec u_1</span> 变为 <span class="tex-math">\vec u_2</span>。在参考系 <span class="tex-math">K'</span> 中观察，该物体的速度和动能变化为多少？与参考系 <span class="tex-math">K</span> 中的结果是否相同？伽利略变换在这种情况下适用吗？如何解释？</p>
<p><strong>【解答】</strong> 由伽利略变换，参考系 <span class="tex-math">K'</span> 中，物体运动速度由 <span class="tex-math">\vec u_1-\vec v</span> 变为 <span class="tex-math">\vec u_2-\vec v</span>，变化了 <span class="tex-math">\vec u_2-\vec u_1</span>；与参考系 <span class="tex-math">K</span> 中的结果相同。（2 分）</p>
<p>动能变化为 <span class="tex-math tex-display">\frac12m\bigl[(u_2-v)^2-(u_2-v)^2\bigr]=\frac12m(u_2^2-u_2^2)-m(u_2-u_1)v</span> <span class="exam-errata">（勘误：两处方括号/圆括号中的第二项应分别为 <span class="tex-math">(u_1-v)^2</span> 与 <span class="tex-math">u_1^2</span>）</span></p>
<p>与参考系 <span class="tex-math">K</span> 中的结果不同，相差 <span class="tex-math">m(u_2-u_1)v</span>。（3 分）</p>
<p>伽利略变换仍适用，原因是在两个参考系中力的作用距离不同，所以做功大小不同。</p>
<p>都是惯性系，加速度相同，<span class="tex-math">a=F/m=\dfrac{u_2-u_1}{\Delta t}</span>。力的作用时间保持相同，设为 <span class="tex-math">\Delta t</span>，<span class="tex-math">\Delta t=\dfrac{u_2-u_1}{F}m</span>。（2 分）</p>
<p>在参考系 <span class="tex-math">K</span> 中，位移为 <span class="tex-math">s</span>，有 <span class="tex-math">s=u_1t+\frac12a(\Delta t)^2</span>，<span class="tex-math">Fs=\frac12m(u_2^2-u_1^2)</span>。（3 分）<span class="exam-errata">（勘误：<span class="tex-math">u_1t</span> 应为 <span class="tex-math">u_1\Delta t</span>）</span></p>
<p>在参考系 <span class="tex-math">K'</span> 中，位移为 <span class="tex-math">s'</span>，有 <span class="tex-math">s'=(u_1-v)\Delta t+\frac12a(\Delta t)^2=s-v\Delta t</span>，（3 分）</p>
<p>所以有，<span class="tex-math">Fs'=Fs-Fv\Delta t=\frac12m(u_2^2-u_1^2)-m(u_2-u_1)v</span>，与动能变化相等，伽利略变换适用。（2 分）</p>
</div>

## 三、（20 分）

<div class="exam-body" v-pre>
<p>将一个半径 1 米的光滑金属圆环挂在水平的钉子上，(1) 使其在垂直于钉子的平面内作小幅摆动。其摆动是不是简谐振动？如果是，计算其摆动周期；如果不是，请说明理由。(2) 使上述圆环在平行于钉子的平面内作小幅摆动（即摆动方向与钉子平行）。其摆动是不是简谐振动？如果是，计算其摆动周期；如果不是，请说明理由。（忽略悬挂点的移动）</p>
<p><strong>【解答】</strong> （1）圆环对中心轴的转动惯量：<span class="tex-math">I_0=MR^2</span>。（2 分）</p>
<p>由平行轴定理，圆环对挂点的转动惯量：<span class="tex-math">I=I_0+MR^2=2MR^2</span>。（3 分）</p>
<p>则复摆方程：<span class="tex-math">I\ddot\varphi+mgr\sin\varphi=0</span>，（<span class="tex-math">\varphi\approx\sin\varphi</span>）（2 分）</p>
<p>周期公式： <span class="tex-math tex-display">T=2\pi\sqrt{\frac{I}{mgr}}=2\pi\sqrt{\frac{2mr^2}{mgr}}=2\pi\sqrt{\frac{2r}{g}} \tag*{（2 分）}</span> 代入数值，<span class="tex-math">T=2.84\,\mathrm s</span>。（1 分）</p>
<p>（2）由正交轴定理，圆环绕直径的转动惯量 <span class="tex-math">I=I_0/2=MR^2/2</span>。（3 分）</p>
<p>同样由平行轴定理，圆环绕挂点的转动惯量：<span class="tex-math">I=MR^2+MR^2/2=3MR^2/2</span>。（2 分）</p>
<p>周期公式： <span class="tex-math tex-display">T=2\pi\sqrt{\frac{I}{mgr}}=2\pi\sqrt{\frac{3mr^2}{2mgr}}=2\pi\sqrt{\frac{3r}{2g}} \tag*{（4 分）}</span> 代入数值，<span class="tex-math">T=2.46\,\mathrm s</span>。（1 分）</p>
</div>

## 四、（10 分）

<div class="exam-body" v-pre>
<p>一平面简谐波自左向右传播，在其传播方向上相距 <span class="tex-math">2\,\mathrm{cm}</span> 的 A、B 两点，B 点相位落后 A 点 <span class="tex-math">\pi/6</span>。已知波源的频率为 <span class="tex-math">10\,\mathrm{Hz}</span>，求波长与波速。若波源在 A 点左侧一定距离处以 <span class="tex-math">40\,\mathrm{cm/s}</span> 的速度沿从 A 到 B 的方向运动，B 点的相位将比 A 点落后多少？</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\Delta\varphi=\frac{2\pi\Delta x}{\lambda},\quad\lambda=\frac{2\pi\Delta x}{\Delta\varphi}=\frac{2\pi\times2\,\mathrm{cm}}{\pi/6}=24\,\mathrm{cm}. \tag*{（3 分）}</span> <span class="tex-math tex-display">c=\nu\lambda=10\,\mathrm{Hz}\times24\,\mathrm{cm}=240\,\mathrm{cm/s}. \tag*{（2 分）}</span> 因多普勒效应， <span class="tex-math tex-display">\lambda'=\lambda-v_s/\nu=(24-40/10)\,\mathrm{cm}=20\,\mathrm{cm}. \tag*{（3 分）}</span> 则 B 点的相位将比 A 点落后 <span class="tex-math tex-display">\Delta\varphi=\frac{2\pi\Delta x}{\lambda'}=\frac{2\pi\times2}{20}=\frac{\pi}{5}. \tag*{（2 分）}</span></p>
</div>

## 五、（20 分）

<div class="exam-body" v-pre>
<p>相距 <span class="tex-math">H</span> 的两块平行板之间充满粘滞系数为 <span class="tex-math">\eta</span> 的液体，液体中有一面积为 <span class="tex-math">S</span> 的薄板以速度 <span class="tex-math">v</span> 平行两板水平移动，由于粘性带动液体运动。假设垂直方向速度大小的分布规律是线性的，求当薄板距离其中一边为 <span class="tex-math">h</span> 时受到的阻力。在何位置受到的阻力最小？</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/mechanics/2023-fall-final-a-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> 平板带动两侧液体流动，速度呈线性分布，至边界流速为 0，板处速度为 <span class="tex-math">v</span>。（2 分）</p>
<p>平板一边受到的粘滞应力为： <span class="tex-math tex-display">\tau_1=\eta\cdot\frac{v}{H-h} \tag*{（4 分）}</span> 平板另一边受到的粘滞应力为： <span class="tex-math tex-display">\tau_2=\eta\cdot\frac{v}{h} \tag*{（4 分）}</span> 两侧粘滞力方向一致，合力为： <span class="tex-math tex-display">F=(\tau_1+\tau_2)\cdot S=\eta\cdot\frac{vH}{(H-h)h} \tag*{（6 分）}</span> 要求阻力最小则分母最大，所以有：<span class="tex-math">H-h=h</span>，即 <span class="tex-math">h=\dfrac H2</span>。（3 分）</p>
<p>即板在中间位置时受到的阻力最小为： <span class="tex-math tex-display">F_{\min}=\frac{4\eta v}{H} \tag*{（1 分）}</span> <span class="exam-errata">（勘误：上两式右端均漏乘面积 <span class="tex-math">S</span>，应为 <span class="tex-math">\eta S\frac{vH}{(H-h)h}</span> 与 <span class="tex-math">\frac{4\eta Sv}{H}</span>）</span></p>
</div>

## 六、（10 分）

<div class="exam-body" v-pre>
<p>如右图所示，有一直木棒静止于地面 S 系（<span class="tex-math">Oxy</span>），测得木棒长度为 <span class="tex-math">L_1</span>，与 <span class="tex-math">x</span> 轴夹角 <span class="tex-math">\theta_1=30^\circ</span>。现使木棒沿 <span class="tex-math">x</span> 轴正方向以高速 <span class="tex-math">v</span> 运动（<span class="tex-math">S'</span> 系）。当在 S 系中的静止观察者测得木棒与 <span class="tex-math">x</span> 轴夹角 <span class="tex-math">\theta_2=45^\circ</span> 时，观察者测得的木棒长度 <span class="tex-math">L_2</span> 为多大？<span class="tex-math">v</span> 又为多大？</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/mechanics/2023-fall-final-a-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p><strong>常用物理量：</strong></p>
<table>
<tbody>
<tr>
<td style="text-align: left;">万有引力常数 <span class="tex-math">G=6.6742\times10^{-11}\,\mathrm{N\cdot m^2\cdot kg^{-2}}</span></td>
<td style="text-align: left;">月球平均半径 <span class="tex-math">R_{\text{月}}=1.74\times10^{6}\,\mathrm m</span></td>
</tr>
<tr>
<td style="text-align: left;">地球平均半径 <span class="tex-math">R_{\text{地}}=6.37\times10^{6}\,\mathrm m</span></td>
<td style="text-align: left;">月球质量 <span class="tex-math">M_{\text{月}}=7.35\times10^{22}\,\mathrm{kg}</span></td>
</tr>
<tr>
<td style="text-align: left;">地球质量 <span class="tex-math">M_{\text{地}}=5.97\times10^{24}\,\mathrm{kg}</span></td>
<td style="text-align: left;">日地平均距离 <span class="tex-math">1.496\times10^{11}\,\mathrm m</span></td>
</tr>
<tr>
<td style="text-align: left;">太阳质量 <span class="tex-math">M_{\text{日}}=1.99\times10^{30}\,\mathrm{kg}</span></td>
<td style="text-align: left;">地月平均距离 <span class="tex-math">3.844\times10^{8}\,\mathrm m</span></td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> 在 <span class="tex-math">S'</span> 系中，木棒在 <span class="tex-math">x'</span> 轴和 <span class="tex-math">y'</span> 轴的空间间隔分别为 <span class="tex-math tex-display">\Delta x'=L_1\cos\theta_1=\frac{\sqrt3}{2}L_1,\qquad\Delta y'=L_1\sin\theta_1=\frac12L_1\qquad(1)\quad\text{2 分}</span> 根据洛伦兹长度收缩，在 S 系中空间间隔 <span class="tex-math tex-display">\begin{align*}
&amp;\Delta x=\sqrt{1-v^2/c^2}\,\Delta x'=\frac{\sqrt3}{2}L_1\sqrt{1-v^2/c^2}\qquad(2)\quad\text{1 分}\\
&amp;\Delta y=\Delta y'=\frac12L_1\qquad(3)\quad\text{1 分}
\end{align*}</span> 根据题意， <span class="tex-math tex-display">\begin{align*}
&amp;\Delta x=L_2\cos\theta_2=\frac{\sqrt2}{2}L_2\qquad(4)\quad\text{1 分}\\
&amp;\Delta y=L_2\sin\theta_2=\frac{\sqrt2}{2}L_2\qquad(5)\quad\text{1 分}
\end{align*}</span> 联立 (3) 和 (5) 可得 <span class="tex-math tex-display">L_2=\frac{\sqrt2}{2}L_1\qquad(6)\quad\text{2 分}</span> 由 (2) 和 (4) 可得 <span class="tex-math">\frac{\sqrt2}{2}L_2=\sqrt{1-v^2/c^2}\,\frac{\sqrt3}{2}L_1</span>，代入 (6) 可得 <span class="tex-math tex-display">v=\frac{\sqrt6}{3}c\quad\text{2 分}</span> 又：根据 (4) 和 (5) 可得 <span class="tex-math tex-display">\tan\theta_2=\frac{\Delta y}{\Delta x}=\frac{1}{\sqrt{1-v^2/c^2}}\frac{\Delta'_y}{\Delta'_x}=\frac{1}{\sqrt{1-v^2/c^2}}\tan\theta_2</span> <span class="exam-errata">（勘误：最右端应为 <span class="tex-math">\tan\theta_1</span>）</span></p>
<p>代入 (1)–(3)，同样可解得 <span class="tex-math tex-display">v=\frac{\sqrt6}{3}c</span></p>
</div>
