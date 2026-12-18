---
title: "2016 年秋季学期理论力学期末试卷及参考解答"
---

# 2016 年秋季学期理论力学期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/physics/theoretical-mechanics/2016-fall-final) / [答案](/physics/theoretical-mechanics/2016-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/pdf/2016-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（89 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/theoretical-mechanics/pdf/2016-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/latex/2016-fall-final/2016-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/2016-fall-final.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（20 分）在有心力场中由于对称性，质点的轨道位于一个平面内，不妨假设该平面为 <span class="tex-math">xy</span> 平面。试求质点在有心力场 <span class="tex-math">V=\frac{1}{2}kr^2=\frac{1}{2}k(x^2+y^2)</span> 中的运动轨道，其中 <span class="tex-math">k</span> 为常数。</p>
<p><strong>【解答】</strong> 该系统为空间振子，其拉格朗日量为： <span class="tex-math tex-display">L=\frac{1}{2}m(\dot{x}^2+\dot{y}^2)+\frac{1}{2}k\,(x^2+y^2)\qquad\text{（原文如此）}</span> 代入欧拉-拉格朗日方程得： <span class="tex-math tex-display">m\ddot{x}+kx=0,\quad m\ddot{y}+ky=0</span> 动力学方程的解为： <span class="tex-math tex-display">x=x_0\cos(\omega t+\varphi_{10}),\qquad y=y_0\cos(\omega t+\varphi_{20})</span> 其中 <span class="tex-math">\omega^2=\frac{k}{m}</span>，不妨令： <span class="tex-math tex-display">\omega t+\varphi_{10}\equiv\varphi,\ \omega t+\varphi_{20}\equiv\varphi+\delta</span> 则： <span class="tex-math tex-display">x=x_0\cos\varphi,\quad y=y_0\cos(\varphi+\delta)=y_0(\cos\varphi\cos\delta-\sin\varphi\sin\delta)</span> 解得： <span class="tex-math tex-display">\cos\varphi=\frac{x}{x_0},\qquad \sin\varphi=-\frac{y}{y_0\sin\delta}+\operatorname{ctg}\delta\,\frac{x}{x_0}</span> 利用：<span class="tex-math">\cos^2\varphi+\sin^2\varphi=1</span>，最终得到系统的轨迹为： <span class="tex-math tex-display">\frac{x^2}{x_0^2}+\frac{y^2}{y_0^2}-2\cos\delta\,\frac{xy}{x_0y_0}=\sin^2\delta</span> 这是一个以原点为中心的椭圆。当 <span class="tex-math">\delta=0,\pi</span> 时，椭圆方程退化为直线方程： <span class="tex-math tex-display">\left(\frac{x}{x_0}\mp\frac{y}{y_0}\right)^2=0</span></p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（20 分）已知一维系统的拉格朗日函数为（其中 <span class="tex-math">m,g,\gamma</span> 均是大于 0 的常数）： <span class="tex-math tex-display">L(q,\dot{q},t)=e^{\gamma t}\left(\frac{1}{2}m\dot{q}^2-mgq\right)</span> 这个拉格朗日函数可用于描述一个质量为 <span class="tex-math">m</span> 的质点，在势场 <span class="tex-math">V(q)=mgq</span> 中做一维运动、且受到正比于其速度的阻力 <span class="tex-math">-m\gamma\dot{q}</span> 的情况。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>求系统的哈密顿函数；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>证明变换 <span class="tex-math">Q=q,\ P=p+\frac{mg}{\gamma}e^{\gamma t}</span> 为正则变换，并得到母函数 <span class="tex-math">F(q,P,t)</span>；</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>求正则变换之后的哈密顿函数 <span class="tex-math">K(Q,P,t)</span>，并由 <span class="tex-math">K</span> 给出正则方程，进一步求解 <span class="tex-math">q(t)</span>，其中初始条件为：<span class="tex-math">q(t=0)=q_0,\ \dot{q}(t=0)=0</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 由拉格朗日函数得到的方程为 <span class="tex-math tex-display">\frac{d}{dt}\left(e^{\gamma t}m\dot{q}\right)+mgqe^{\gamma t}=0</span></p>
<p>(1) <span class="tex-math">p=\frac{\partial L}{\partial\dot{q}}=e^{\gamma t}m\dot{q}</span>， <span class="tex-math tex-display">H(q,p,t)=p\dot{q}-L=e^{\gamma t}\Bigl(\frac{1}{2}m\dot{q}^2+mgq\Bigr)=e^{-\gamma t}\frac{1}{2m}p^2+mgqe^{\gamma t}</span></p>
<p>(2) 易知：<span class="tex-math">p=P-\frac{mg}{\gamma}e^{\gamma t}</span>，<span class="tex-math">Q=q</span>，</p>
<p>因为：<span class="tex-math">\frac{\partial p}{\partial P}=1=\frac{\partial Q}{\partial q}</span>，所以：该变换为正则变换。</p>
<p>由 <span class="tex-math tex-display">p\delta q+Q\delta P=\left(P-\frac{mg}{\gamma}e^{\gamma t}\right)\delta q+q\delta P=\delta\left(-\frac{mg}{\gamma}e^{\gamma t}q+qP\right)=\delta F(q,P,t)</span> 即：<span class="tex-math">F(q,P,t)=q\left(-\dfrac{mg}{\gamma}e^{\gamma t}+P\right)</span> <span class="tex-math tex-display">\begin{aligned}
K(Q,P,t)=H+\frac{\partial F}{\partial t}&amp;=e^{-\gamma t}\frac{1}{2m}p^2+mgqe^{\gamma t}-mgqe^{\gamma t}\\
&amp;=e^{-\gamma t}\frac{1}{2m}\left(P-\frac{mg}{\gamma}e^{\gamma t}\right)^2
\end{aligned}</span> 因不显含 <span class="tex-math">Q</span>，故 <span class="tex-math">P</span> 是守恒量。</p>
<p>(3) 正则方程为 <span class="tex-math tex-display">\begin{gathered}
\dot{Q}=\frac{\partial K}{\partial P}=e^{-\gamma t}\left(\frac{P}{m}-\frac{g}{\gamma}e^{\gamma t}\right)\\
\dot{P}=0
\end{gathered}</span> 解得 <span class="tex-math tex-display">q=Q=-e^{-\gamma t}\frac{P}{m\gamma}-\frac{gt}{\gamma}+c</span> 其中 <span class="tex-math">c</span> 和 <span class="tex-math">P</span> 是常数。由初始条件得： <span class="tex-math tex-display">c=q_0+\frac{g}{\gamma^2},\qquad P=\frac{mg}{\gamma}</span></p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（20 分）<span class="tex-math">xy</span>-平面中质量为 <span class="tex-math">m</span> 的带电谐振子在磁场中运动时拉氏量可以写成 <span class="tex-math tex-display">L\bigl(t,\vec{r},\dot{\vec{r}}\bigr)=\frac{1}{2}m\dot{\vec{r}}^{\,T}A(t)\dot{\vec{r}}-\frac{1}{2}m\omega_0^2\vec{r}^{\,T}A(t)\vec{r}=\sum_{i,j=1}^{2}\frac{1}{2}m\bigl(A_{ij}\dot{r}_i\dot{r}_j-\omega_0^2A_{ij}r_ir_j\bigr)</span> 其中 <span class="tex-math">\vec{r}=(x,y)^T\equiv(r_1,r_2)^T</span> 是振子的直角坐标，转动矩阵 <span class="tex-math">A</span>（<span class="tex-math">A^{-1}=A^T=A,\ A^2=1</span>）为实对称矩阵，定义为： <span class="tex-math tex-display">A(t)=\begin{pmatrix}\sin\omega_Lt &amp; \cos\omega_Lt\\ \cos\omega_Lt &amp; -\sin\omega_Lt\end{pmatrix}</span></p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>写出广义动量 <span class="tex-math">\vec{p}</span> 的表达式；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>作勒让德变换，写出系统的哈密顿量 <span class="tex-math">H(t,\vec{r},\vec{p})</span>；</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>利用泊松括号，检验物理量 <span class="tex-math tex-display">J_z=\vec{r}^{\,T}AJ\vec{p}+\frac{1}{2}m\omega_L\vec{r}^{\,2}=\sum_{i,j=1}^{2}(AJ)_{ij}r_ip_j+\frac{1}{2}m\omega_L\sum_{i=1}^{2}r_i^2</span> 是不是守恒量，其中反对称矩阵 <span class="tex-math">J</span>（<span class="tex-math">J_{ij}=-J_{ji}</span>）定义为 <span class="tex-math">J=\begin{pmatrix}0&amp;-1\\1&amp;0\end{pmatrix}</span>，并且：<span class="tex-math">AJA=-J</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> （1）广义动量 <span class="tex-math tex-display">\vec{p}=mA(t)\dot{\vec{r}}</span></p>
<p>（2）解出广义速度 <span class="tex-math tex-display">\begin{gathered}
A(t)^2=1,\qquad A^{-1}=A\\
m\dot{\vec{r}}=A(t)\vec{p}
\end{gathered}</span> 作勒让德变换，得哈密顿量 <span class="tex-math tex-display">\begin{aligned}
H&amp;=\vec{p}\cdot\dot{\vec{r}}-L=\vec{p}\cdot\dot{\vec{r}}-\frac{1}{2}m\dot{\vec{r}}^{\,T}A(t)\dot{\vec{r}}+\frac{1}{2}m\omega_0^2\vec{r}^{\,T}A(t)\vec{r}\\
&amp;=\frac{1}{2m}\vec{p}^{\,T}A(t)\vec{p}+\frac{1}{2}m\omega_0^2\vec{r}^{\,T}A(t)\vec{r}
\end{aligned}</span></p>
<p>（3）先计算泊松括号，</p>
<p>方法 1：利用基本对易关系 <span class="tex-math tex-display">\begin{aligned}
[J_z,H]&amp;=\Bigl[\vec{r}^{\,T}AJ\vec{p}+\frac{1}{2}m\omega_L\vec{r}^{\,2},\ \frac{1}{2m}\vec{p}^{\,T}A\vec{p}+\frac{1}{2}m\omega_0^2\vec{r}^{\,T}A\vec{r}\Bigr]\\
&amp;=\Bigl[\vec{r}^{\,T}AJ\vec{p},\frac{1}{2m}\vec{p}^{\,T}A\vec{p}\Bigr]+\Bigl[\vec{r}^{\,T}AJ\vec{p},\frac{1}{2}m\omega_0^2\vec{r}^{\,T}A\vec{r}\Bigr]+\Bigl[\frac{1}{2}m\omega_L\vec{r}^{\,2},\frac{1}{2m}\vec{p}^{\,T}A\vec{p}\Bigr]\\
&amp;\qquad\qquad+\Bigl[\frac{1}{2}m\omega_L\vec{r}^{\,2},\frac{1}{2}m\omega_0^2\vec{r}^{\,T}A\vec{r}\Bigr]\\
&amp;=\Bigl[\vec{r}^{\,T},\frac{1}{2m}\vec{p}^{\,T}A\vec{p}\Bigr]AJ\vec{p}+\vec{r}^{\,T}AJ\Bigl[\vec{p},\frac{1}{2}m\omega_0^2\vec{r}^{\,T}A\vec{r}\Bigr]+\Bigl[\frac{1}{2}m\omega_L\vec{r}^{\,2},\frac{1}{2m}\vec{p}^{\,T}A\vec{p}\Bigr]+0\\
&amp;=\frac{1}{m}\vec{p}^{\,T}AAJ\vec{p}-\vec{r}^{\,T}AJ(m\omega_0^2A\vec{r})+\frac{1}{4}\omega_L\bigl[\vec{r}^{\,2},\vec{p}^{\,T}A(t)\vec{p}\bigr]\\
&amp;=\frac{1}{m}\vec{p}^{\,T}J\vec{p}-m\omega_0^2\vec{r}^{\,T}(-J)\vec{r}+\frac{1}{2}\omega_Lr_j\bigl[r_j,\vec{p}^{\,T}A(t)\vec{p}\bigr]\\
&amp;=0-0+\omega_L\vec{r}^{\,T}A(t)\vec{p}=\omega_L\vec{r}^{\,T}A\vec{p}
\end{aligned}</span> 又由 <span class="tex-math tex-display">\dot{A}J=\omega_L\begin{pmatrix}\cos\omega_Lt &amp; -\sin\omega_Lt\\ -\sin\omega_Lt &amp; -\cos\omega_Lt\end{pmatrix}\begin{pmatrix}0&amp;-1\\1&amp;0\end{pmatrix}=\omega_L\begin{pmatrix}-\sin\omega_Lt &amp; -\cos\omega_Lt\\ -\cos\omega_Lt &amp; \sin\omega_Lt\end{pmatrix}=-\omega_LA</span> 得 <span class="tex-math tex-display">\frac{\partial J_z}{\partial t}=\vec{r}^{\,T}\dot{A}J\vec{p}=-\omega_L\vec{r}^{\,T}A\vec{p}</span> 第二种计算泊松括号的方法（利用定义直接计算）： <span class="tex-math tex-display">[J_z,H]=\sum_{\alpha=1}^{2}\frac{\partial(J_z,H)}{\partial(r_\alpha,p_\alpha)}=\sum_{\alpha=1}^{2}\begin{vmatrix}\displaystyle\sum_i(AJ)_{\alpha i}p_i+m\omega_Lr_\alpha &amp; \displaystyle\sum_i(AJ)_{i\alpha}r_i\\[3ex] \displaystyle -m\omega_0^2\sum_jA_{\alpha j}r_j &amp; \displaystyle\frac{1}{m}\sum_jA_{\alpha j}p_j\end{vmatrix}</span> <span class="tex-math tex-display">\begin{aligned}
&amp;=\frac{1}{m}\sum_{\alpha,i,j}(AJ)_{\alpha i}A_{\alpha j}p_ip_j+\omega_L\sum_{\alpha,j}A_{\alpha j}r_\alpha p_j+m\omega_0^2\sum_{\alpha,i,j}(AJ)_{i\alpha}A_{\alpha j}r_ir_j\\
&amp;=\frac{1}{m}\sum_{\alpha,i,j}A_{j\alpha}(AJ)_{\alpha i}p_ip_j+\omega_L\sum_{\alpha,j}A_{\alpha j}r_\alpha p_j+m\omega_0^2\sum_{\alpha,i,j}(AJ)_{i\alpha}A_{\alpha j}r_ir_j\\
&amp;=\frac{1}{m}\sum_{i,j}(AAJ)_{ij}p_ip_j+\omega_L\sum_{ij}A_{ij}r_ip_j+m\omega_0^2\sum_{ij}(AJA)_{ij}r_ir_j\\
&amp;=\frac{1}{m}\sum_{ij}J_{ij}p_ip_j-m\omega_0^2\sum_{ij}J_{ij}r_ir_j+\omega_L\sum_{ij}A_{ij}r_ip_j\\
&amp;=0-0+\omega_L\sum_{ij}A_{ij}r_ip_j
\end{aligned}</span></p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（25 分）质量为 <span class="tex-math">m</span> 的质点在地球表面附近运动的哈密度函数为： <span class="tex-math tex-display">H=\frac{1}{2m}\bigl(p_x^2+p_y^2\bigr)+mgy</span> 其中 <span class="tex-math">x</span> 为水平坐标，<span class="tex-math">y</span> 为垂直坐标。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求哈密顿主函数 <span class="tex-math">W(x,y)</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>通过哈密顿-雅克比（Hamilton-Jacobi）方法求解 <span class="tex-math">x(t),y(t)</span>，其中初始条件为： <span class="tex-math tex-display">x(t=0)=0,\ y(t=0)=h,\ \dot{x}(t=0)=v_0,\ \dot{y}(t=0)=0\text{。}</span></p>
</dd>
</dl>
<p><strong>【解答】</strong> （1） <span class="tex-math tex-display">\frac{1}{2m}\left[\left(\frac{\partial W}{\partial x}\right)^2+\left(\frac{\partial W}{\partial y}\right)^2\right]+mgy=E</span> 分离变量：<span class="tex-math">W(x,y)\equiv W_x(x)+W_y(y)</span> <span class="tex-math tex-display">\frac{1}{2m}\left[\left(\frac{dW_x}{dx}\right)^2+\left(\frac{dW_y}{dy}\right)^2\right]+mgy=E</span> 得到： <span class="tex-math tex-display">\begin{gathered}
\frac{1}{2m}\left(\frac{dW_x}{dx}\right)^2=\frac{\alpha^2}{2m}\\
\frac{1}{2m}\left(\frac{dW_y}{dy}\right)^2+mgy=E-\frac{\alpha^2}{2m}
\end{gathered}</span> 解得： <span class="tex-math tex-display">\begin{gathered}
W_x(x)=\alpha x\\
W_y(y)=\int\sqrt{2m\Bigl(E-\frac{\alpha^2}{2m}-mgy\Bigr)}\,dy=-\frac{2\sqrt{2m}}{3mg}\left(E-\frac{\alpha^2}{2m}-mgy\right)^{3/2}
\end{gathered}</span> 最终： <span class="tex-math tex-display">W(x,y)=\alpha x-\frac{2\sqrt{2m}}{3mg}\left(E-\frac{\alpha^2}{2m}-mgy\right)^{3/2}</span></p>
<p>（2） <span class="tex-math tex-display">Q_1=\frac{\partial W}{\partial\alpha}=x+\frac{\alpha}{mg}\sqrt{E-\frac{\alpha^2}{2m}-mgy}</span> <span class="tex-math tex-display">Q_2=-t+\frac{\partial W}{\partial E}=-t-\frac{1}{mg}\sqrt{E-\frac{\alpha^2}{2m}-mgy}</span> 解得： <span class="tex-math tex-display">\begin{gathered}
x(t)=Q_1+\frac{\alpha}{m}(t+Q_2)\\
y(t)=\frac{E-\alpha^2/2m}{mg}-\frac{1}{2}g(t+Q_1)^2\quad\text{（原文如此）}
\end{gathered}</span> 由初始条件得： <span class="tex-math tex-display">Q_1=Q_2=0,\ \alpha=mv_0,\ E=mgh+\frac{1}{2}mv_0^2</span> 即： <span class="tex-math tex-display">\begin{gathered}
x(t)=v_0t\\
y(t)=h-\frac{1}{2}gt^2
\end{gathered}</span></p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（15 分）质量为 <span class="tex-math">m</span>，半长轴 <span class="tex-math">a</span>、半短轴为 <span class="tex-math">b</span> 的椭圆形匀质盘绕通过其中心且在盘平面内的固定轴 <span class="tex-math">e_{AO}</span> 作匀速转动，角速度为 <span class="tex-math">\omega_0</span>。转轴与椭圆半长轴的夹角为 <span class="tex-math">\alpha</span>，转轴质量可以忽略。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求主转动惯量；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>写出角速度在主轴系中的分量；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求该椭圆盘所受到力矩。</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/theoretical-mechanics/2016-fall-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> 以椭圆盘中心 O 为原点，建立如图所示的主轴坐标系，<span class="tex-math">e_1</span> 沿短轴方向，<span class="tex-math">e_3</span> 沿长轴方向，<span class="tex-math">e_2</span> 垂直纸面向里。转动角速度在此主轴系的分量为 <span class="tex-math tex-display">\omega_1=-\omega_0\sin\alpha,\ \omega_2=0,\ \omega_3=\omega_0\cos\alpha.</span> 因为匀速转动，所以 <span class="tex-math">\dot{\omega}_1=\dot{\omega}_2=\dot{\omega}_3=0</span></p>
<p>（1）主转动惯量 <span class="tex-math tex-display">\begin{aligned}
I_1&amp;=\iint\rho(y^2+z^2)ds=\frac{m}{\pi ab}\iint z^2dxdz=\frac{m}{\pi ab}\int_{-a}^{a}z^2dz\int_{-b\sqrt{1-z^2/a^2}}^{b\sqrt{1-z^2/a^2}}dx\\
&amp;=\frac{2m}{\pi a}\int_{-a}^{a}z^2\sqrt{1-\frac{z^2}{a^2}}\,dz
\end{aligned}</span> 令 <span class="tex-math tex-display">z=a\cos\frac{\theta}{2}</span> <span class="tex-math tex-display">I_1=\frac{ma^2}{4\pi}\int_0^{2\pi}\frac{1-\cos2\theta}{2}d\theta=\frac{ma^2}{4}</span> 类似地，<span class="tex-math">I_3=\dfrac{mb^2}{4}</span></p>
<p>（2）转动角速度在此主轴系的分量为 <span class="tex-math tex-display">\omega_1=-\omega_0\sin\alpha,\ \omega_2=0,\ \omega_3=\omega_0\cos\alpha.</span> 因为匀速转动，所以 <span class="tex-math">\dot{\omega}_1=\dot{\omega}_2=\dot{\omega}_3=0</span></p>
<p>（3）由欧拉动力学方程 <span class="tex-math tex-display">\begin{cases}
I_1\dot{\omega}_1-(I_2-I_3)\omega_2\omega_3=N_1\\
I_2\dot{\omega}_2-(I_3-I_1)\omega_3\omega_1=N_2\\
I_3\dot{\omega}_3-(I_1-I_2)\omega_1\omega_2=N_3
\end{cases}</span> 可得 <span class="tex-math">N_1=N_3=0,\ N_2=(I_1-I_3)\omega_3\omega_1=-\dfrac{m(a^2-b^2)}{4}\omega_0^2\sin\alpha\cos\alpha</span></p>
<p>圆盘所受到的力矩大小为 <span class="tex-math">\dfrac{m(a^2-b^2)}{4}\omega_0^2\sin\alpha\cos\alpha</span>，方向为沿 <span class="tex-math">-e_2</span></p>
</dd>
</dl>
</div>
