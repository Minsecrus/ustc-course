---
title: "理论力学期中试卷（样卷）及参考解答"
---

# 理论力学期中试卷（样卷）及参考解答

<div class="exam-links">

阅读：[试题](/physics/theoretical-mechanics/sample-midterm) / [答案](/physics/theoretical-mechanics/sample-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/pdf/sample-midterm-with-answers.pdf) · [⬇️ 下载 PDF（99 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/theoretical-mechanics/pdf/sample-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/latex/sample-midterm/sample-midterm.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/sample-midterm-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/sample-midterm-2.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（20%）设在阳光暴晒下，马路上方空气折射率随高度 <span class="tex-math">y</span> 的变化规律为 <span class="tex-math tex-display">n(y)=n_0(1+Ay),\qquad A=0.8\times10^{-6}\,\mathrm{m}^{-1}</span> 一人站在马路上向前看，最远能看到水平距离多大的地面？设此人眼睛离地面高度为 <span class="tex-math">1.6\,\mathrm{m}</span>，利用费马原理求此距离。</p>
<p><strong>【解答】</strong> 取水平方向为 <span class="tex-math">x</span> 轴，人站立点为坐标原点。设最远地面的坐标为 <span class="tex-math">(a,0)</span>，光线轨迹为 <span class="tex-math tex-display">y=y(x),\qquad x\in[0,a]</span> 满足边界条件 <span class="tex-math tex-display">y(0)=h=1.6\,\mathrm{m},\qquad y(a)=0,\qquad y'(a)=0</span> 由费马原理， <span class="tex-math tex-display">\delta\int_0^a n(y)\sqrt{1+y'^2}\,dx=0</span> 广义能量积分为常数， <span class="tex-math tex-display">n(y)\frac{y'^2}{\sqrt{1+y'^2}}-n(y)\sqrt{1+y'^2}=-\frac{n(y)}{\sqrt{1+y'^2}}=c_1,
\qquad n^2=c_1^2(1+y'^2)</span> 由 <span class="tex-math">x=a</span> 处的边界条件得 <span class="tex-math">c_1^2=n_0^2</span>。解出一阶导数， <span class="tex-math tex-display">y'=-\sqrt{(1+Ay)^2-1}\quad(\because y'\le0),\qquad
dx=-\frac{dy}{\sqrt{(1+Ay)^2-1}}\approx-\frac{dy}{\sqrt{2Ay}}</span> 积分得 <span class="tex-math tex-display">x=-\sqrt{2y/A}+c_2\Longrightarrow y=\frac{A}{2}(x-c_2)^2</span> 由 <span class="tex-math">x=0</span> 处的边界条件， <span class="tex-math tex-display">c_2=\sqrt{2h/A},\qquad y=\left(\sqrt h-\sqrt{A/2}\,x\right)^2</span> 能看到的最远距离 <span class="tex-math tex-display">a=\sqrt{2h/A}=2\times10^3\,\mathrm{m}</span> <span>评分标准：写出方程 15 分；求解方程 3 分；答案正确 2 分。</span></p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（20%）质量为 <span class="tex-math">m</span>、摆长为 <span class="tex-math">l</span> 的两个单摆，悬挂在同一水平线上（<span class="tex-math">x</span>-轴）相距 <span class="tex-math">d</span> 的两个固定点。两个摆锤带有等量电荷 <span class="tex-math">Q</span>。</p>
<p>取垂直向下为 <span class="tex-math">y</span>-轴，摆锤被限制在 <span class="tex-math">xy</span>-平面内运动。求系统在微振动时的自然频率和模态矩阵。</p>
<p><strong>【解答】</strong> 坐标原点取在两个悬挂点的正中间，设两个单摆与垂直方向的偏角分别为 <span class="tex-math">\theta_1,\theta_2</span>。系统的动能为 <span class="tex-math tex-display">T=\frac12ml^2\left(\dot\theta_1^2+\dot\theta_2^2\right)</span> 势能 <span class="tex-math tex-display">V(\theta_1,\theta_2)=-mgl(\cos\theta_2+\cos\theta_1)+\frac{Q^2}{4\pi\varepsilon_0}
\frac{1}{\sqrt{(l\sin\theta_2-l\sin\theta_1+d)^2+(l\cos\theta_2-l\cos\theta_1)^2}}</span> 只保留到二阶项， <span class="tex-math tex-display">V(\theta_1,\theta_2)\sim\frac12mgl(\theta_1^2+\theta_2^2)+\frac{Q^2}{4\pi\varepsilon_0d}
\frac{1}{\sqrt{\left(1+\dfrac ld(\theta_2-\theta_1)\right)^2}}</span> 得刚度矩阵（与广义坐标选取有关） <span class="tex-math tex-display">K=\begin{pmatrix}
mgl+\dfrac{Q^2l^2}{2\pi\varepsilon_0d^3} &amp; -\dfrac{Q^2l^2}{2\pi\varepsilon_0d^3}\\[2ex]
-\dfrac{Q^2l^2}{2\pi\varepsilon_0d^3} &amp; mgl+\dfrac{Q^2l^2}{2\pi\varepsilon_0d^3}
\end{pmatrix}</span> 惯性矩阵 <span class="tex-math tex-display">M=\begin{pmatrix}ml^2&amp;0\\0&amp;ml^2\end{pmatrix}</span> 自然频率满足 <span class="tex-math tex-display">\det(-\omega^2M+K)=0,\qquad
\omega_1^2=\frac gl,\qquad \omega_2^2=\frac gl+\frac{Q^2}{\pi\varepsilon_0md^3}</span> 模态矢量为 <span class="tex-math tex-display">\vec a_1=(1,1)^T,\qquad \vec a_2=(-1,1)^T</span> 归一化后得模态矩阵为（与广义坐标选取有关） <span class="tex-math tex-display">A=(\vec a_1,\vec a_2)=\frac{1}{\sqrt{2ml^2}}\begin{pmatrix}1&amp;-1\\1&amp;1\end{pmatrix}</span> <span>评分标准：整体思路 10 分；计算结果 <span class="tex-math">M,K,\omega_1\omega_2,A</span> 各 2 分。</span></p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（20%）带电粒子在静电场、静磁场中运动，拉氏量为 <span class="tex-math tex-display">L=\frac12m\dot{\vec r}^{\,2}-q\varphi(\vec r)+q\vec A(\vec r)\cdot\dot{\vec r}</span> 其中势函数是齐次函数， <span class="tex-math tex-display">\varphi(\lambda\vec r)\equiv\lambda^a\varphi(\vec r),\qquad
\vec A(\lambda\vec r)\equiv\lambda^b\vec A(\vec r)</span> （1）还需满足什么条件，尺度变换 <span class="tex-math tex-display">t'=\lambda^2t,\qquad \vec r'(t')=\lambda\vec r(t)</span> 才是准对称变换？</p>
<p>（2）当势函数满足（1）中的条件时，求诺特守恒量。</p>
<p><strong>【解答】</strong> （1）考虑无穷小的变换， <span class="tex-math tex-display">\lambda=1+\epsilon,\qquad \Delta t=2\epsilon t,\qquad \Delta\vec r=\epsilon\vec r</span> <span class="tex-math tex-display">\begin{aligned}
L'dt'&amp;=\frac12m\lambda^{-2}\dot{\vec r}^{\,2}\lambda^2dt-\lambda^{a+2}q\varphi(\vec r)dt+\lambda^{b-1+2}q\vec A(\vec r)\cdot\dot{\vec r}dt\\
&amp;=Ldt-\epsilon(a+2)q\varphi(\vec r)dt+\epsilon(b+1)q\vec A(\vec r)\cdot\dot{\vec r}dt
\end{aligned}</span> 准对称变换的等价条件为 <span class="tex-math tex-display">-(a+2)q\varphi(\vec r)dt+(b+1)q\vec A(\vec r)\cdot d\vec r</span> 是时空坐标的全微分。即 <span class="tex-math tex-display">\frac{\partial}{\partial r_j}\{-(a+2)\varphi(\vec r)\}=0\Longleftrightarrow
\begin{cases}a+2=0\\ \text{或}\ \varphi(\vec r)=c_1,\ a=0\end{cases}</span> 且 <span class="tex-math tex-display">\nabla\times\left\{(b+1)\vec A(\vec r)\right\}=0\Longleftrightarrow
\begin{cases}b+1=0\\ \text{或}\ \vec A(\vec r)=\nabla\Phi(\vec r)\end{cases}</span> 共有四种情况满足条件，</p>
<dl class="exam-list">
<dt><span>a)</span></dt>
<dd>
<p>既有电场，<span class="tex-math">a=-2</span>；又有磁场，<span class="tex-math">b=-1</span>；规范项为 <span class="tex-math tex-display">df(t,\vec r,\epsilon)=-\epsilon(a+2)q\varphi(\vec r)dt+\epsilon(b+1)q\vec A(\vec r)\cdot\dot{\vec r}dt=0</span></p>
</dd>
<dt><span>b)</span></dt>
<dd>
<p>有电场，<span class="tex-math">a=-2</span>；无磁场，<span class="tex-math">\vec A(\vec r)=\nabla\Phi(\vec r)</span>，<span class="tex-math">\vec B=\nabla\times\vec A=\vec 0</span>； <span class="tex-math tex-display">df(t,\vec r,\epsilon)=\epsilon(b+1)q\nabla\Phi(\vec r)\cdot\dot{\vec r}dt=\epsilon(b+1)qd\Phi(\vec r)</span></p>
</dd>
<dt><span>c)</span></dt>
<dd>
<p>无电场，<span class="tex-math">\vec E=-\nabla\varphi-\frac{\partial\vec A}{\partial t}=\vec 0</span>；有磁场，<span class="tex-math">b=-1</span>； <span class="tex-math tex-display">df(t,\vec r,\epsilon)=\epsilon d\{2qc_1t\}</span></p>
</dd>
<dt><span>d)</span></dt>
<dd>
<p>无电场，也无磁场。 <span class="tex-math tex-display">\begin{aligned}
df(t,\vec r,\epsilon)&amp;=-\epsilon2qc_1dt+\epsilon(b+1)q\nabla\Phi(\vec r)\cdot\dot{\vec r}dt=-\epsilon2qc_1dt+\epsilon(b+1)qd\Phi(\vec r)\\
&amp;=\epsilon d\{-2qc_1t+(b+1)q\Phi(\vec r)\}
\end{aligned}</span></p>
</dd>
</dl>
<p>（2）广义动量 <span class="tex-math tex-display">\vec p=\frac{\partial L}{\partial\dot{\vec r}}=m\dot{\vec r}+q\vec A(\vec r)</span> 广义能量 <span class="tex-math tex-display">H=\vec p\cdot\dot{\vec r}-L=\left\{m\dot{\vec r}+q\vec A(\vec r)\right\}\cdot\dot{\vec r}
-\left\{\frac12m\dot{\vec r}^{\,2}-q\varphi(\vec r)+q\vec A(\vec r)\cdot\dot{\vec r}\right\}
=\frac12m\dot{\vec r}^{\,2}+q\varphi(\vec r)</span></p>
<dl class="exam-list">
<dt><span>a)</span></dt>
<dd>
<p>既有电场，又有磁场 <span class="tex-math tex-display">-H\Delta t+\vec p\cdot\Delta\vec r-df(t,\vec r,\epsilon)=-\left\{\frac12m\dot{\vec r}^{\,2}+q\varphi(\vec r)\right\}2\epsilon t+\left\{m\dot{\vec r}+q\vec A(\vec r)\right\}\cdot\epsilon\vec r</span> 守恒量为 <span class="tex-math tex-display">-m\dot{\vec r}^{\,2}t-2q\varphi(\vec r)t+m\dot{\vec r}\cdot\vec r+q\vec A(\vec r)\cdot\vec r</span></p>
</dd>
<dt><span>b)</span></dt>
<dd>
<p>有电场，<span class="tex-math">a=-2</span>；无磁场，<span class="tex-math">\vec A(\vec r)=\nabla\Phi(\vec r)</span>，<span class="tex-math">\vec B=\nabla\times\vec A=\vec 0</span> <span class="tex-math tex-display">-H\Delta t+\vec p\cdot\Delta\vec r-f(t,\vec r,\epsilon)=-\left\{\frac12m\dot{\vec r}^{\,2}+q\varphi(\vec r)\right\}2\epsilon t+\left\{m\dot{\vec r}+q\nabla\Phi(\vec r)\right\}\cdot\epsilon\vec r-\epsilon(b+1)q\Phi(\vec r)</span> 守恒量为 <span class="tex-math tex-display">\begin{aligned}
&amp;-\left\{\frac12m\dot{\vec r}^{\,2}+q\varphi(\vec r)\right\}2t+\left\{m\dot{\vec r}+q\nabla\Phi(\vec r)\right\}\cdot\vec r-(b+1)q\Phi(\vec r)\\
={}&amp;-m\dot{\vec r}^{\,2}t-2q\varphi(\vec r)t+m\dot{\vec r}\cdot\vec r+(b+1)q\Phi(\vec r)-(b+1)q\Phi(\vec r)\\
={}&amp;-m\dot{\vec r}^{\,2}t-2q\varphi(\vec r)t+m\dot{\vec r}\cdot\vec r
\end{aligned}</span></p>
</dd>
<dt><span>c)</span></dt>
<dd>
<p>无电场，<span class="tex-math">\vec E=-\nabla\varphi-\frac{\partial\vec A}{\partial t}=\vec 0</span>；有磁场，<span class="tex-math">b=-1</span> <span class="tex-math tex-display">-H\Delta t+\vec p\cdot\Delta\vec r-f(t,\vec r,\epsilon)=-\left\{\frac12m\dot{\vec r}^{\,2}+q\varphi(\vec r)\right\}2\epsilon t+\left\{m\dot{\vec r}+q\vec A(\vec r)\right\}\cdot\epsilon\vec r-\epsilon\{2qc_1t\}</span> 守恒量为 <span class="tex-math tex-display">\begin{aligned}
&amp;-\left\{\frac12m\dot{\vec r}^{\,2}+qc_1\right\}2t+\left\{m\dot{\vec r}+q\vec A(\vec r)\right\}\cdot\vec r-\{2qc_1t\}\\
={}&amp;-m\dot{\vec r}^{\,2}t+m\dot{\vec r}\cdot\vec r+q\vec A(\vec r)\cdot\vec r
\end{aligned}</span></p>
</dd>
<dt><span>d)</span></dt>
<dd>
<p>无电场，也无磁场 <span class="tex-math tex-display">\begin{gathered}
-H\Delta t+\vec p\cdot\Delta\vec r-df(t,\vec r,\epsilon)=-\left\{\frac12m\dot{\vec r}^{\,2}+q\varphi(\vec r)\right\}2\epsilon t\\
+\left\{m\dot{\vec r}+q\nabla\Phi(\vec r)\right\}\cdot\epsilon\vec r-\epsilon\{-2qc_1t+(b+1)q\Phi(\vec r)\}
\end{gathered}</span> 守恒量为 <span class="tex-math tex-display">\begin{aligned}
&amp;-\left\{\frac12m\dot{\vec r}^{\,2}+q\varphi(\vec r)\right\}2t+\left\{m\dot{\vec r}+q\nabla\Phi(\vec r)\right\}\cdot\vec r-\{-2qc_1t+(b+1)q\Phi(\vec r)\}\\
={}&amp;-m\dot{\vec r}^{\,2}t+m\dot{\vec r}\cdot\vec r
\end{aligned}</span></p>
</dd>
</dl>
<p><span>评分标准：证明是准对称变换 12 分；诺特守恒量 8 分。</span></p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（20%）已知一个物理系统的广义坐标为 <span class="tex-math tex-display">q_\alpha(t),\qquad \alpha=1,2,\cdots,n</span> 拉格朗日函数为 <span class="tex-math">L(t,q,\dot q)</span>。如果把时间 <span class="tex-math">t</span> 也看作广义坐标， <span class="tex-math tex-display">q_0\overset{\mathrm{def}}{=}t</span> 为了描述系统的演化过程，引进形式参数 <span class="tex-math">\tau</span>。现在有 <span class="tex-math">n+1</span> 个广义坐标， <span class="tex-math tex-display">q_\mu=q_\mu(\tau),\qquad \mu=0,1,\cdots,n.</span> 在这种描述下：</p>
<p>（1）求拉格朗日函数 <span class="tex-math">\Lambda\left(\tau,q,\dfrac{dq}{d\tau}\right)</span>。</p>
<p>（2）写出拉格朗日方程。</p>
<p>（3）求广义能量积分。</p>
<p><strong>【解答】</strong> （1）作用量为 <span class="tex-math tex-display">S=\int_{t=t_1}^{t=t_2}L(t,q,\dot q)dt
=\int_{\tau=\tau_1}^{\tau=\tau_2}L\left(q_0,q_\alpha,\frac{dq_\alpha}{dq_0}\right)\frac{dq_0}{d\tau}d\tau
=\int_{\tau=\tau_1}^{\tau=\tau_2}L\left(q_0,q_\alpha,\frac{dq_\alpha}{d\tau}\Big/\frac{dq_0}{d\tau}\right)\frac{dq_0}{d\tau}d\tau</span> 所以以参数为变量时，拉格朗日函数 <span class="tex-math tex-display">\Lambda\left(\tau,q,\frac{dq}{d\tau}\right)=L\left(q_0,q,\frac{dq_\alpha}{d\tau}\Big/\frac{dq_0}{d\tau}\right)\frac{dq_0}{d\tau}</span> （2）拉格朗日方程 <span class="tex-math tex-display">\frac{d}{d\tau}\frac{\partial\Lambda}{\partial\left(\dfrac{dq_\mu}{d\tau}\right)}-\frac{\partial\Lambda}{\partial q_\mu}=0</span> 逐个计算：<span class="tex-math">\mu=0</span> 时，方程为 <span class="tex-math tex-display">\frac{d}{d\tau}\left\{L+\frac{\partial L}{\partial\dot q_\alpha}\frac{-\dfrac{dq_\alpha}{d\tau}}{\left(\dfrac{dq_0}{d\tau}\right)^2}\frac{dq_0}{d\tau}\right\}-\frac{\partial L}{\partial t}\frac{dq_0}{d\tau}=0</span> <span class="tex-math tex-display">\frac{d}{d\tau}\left\{L-\frac{\partial L}{\partial\dot q_\alpha}\dot q_\alpha\right\}-\frac{\partial L}{\partial t}\frac{dq_0}{d\tau}=0</span> 此即 Beltrami identity， <span class="tex-math tex-display">\frac{dH}{dt}=-\frac{\partial L}{\partial t}</span> <span class="tex-math">\mu=\alpha=1,\cdots,n</span> 时， <span class="tex-math tex-display">\frac{d}{d\tau}\left\{\frac{\partial L}{\partial\dot q_\alpha}\frac{1}{\dfrac{dq_0}{d\tau}}\frac{dq_0}{d\tau}\right\}-\frac{\partial L}{\partial q_\alpha}\frac{dq_0}{d\tau}=0,
\qquad
\frac{d}{d\tau}\frac{\partial L}{\partial\dot q_\alpha}-\frac{\partial L}{\partial q_\alpha}\frac{dq_0}{d\tau}=0</span> （3）广义动量 <span class="tex-math tex-display">p_\mu=\frac{\partial\Lambda}{\partial q_\mu}</span> <span class="tex-math tex-display">\Longrightarrow p_0=L+\frac{\partial L}{\partial\dot q_\alpha}\frac{-\dfrac{dq_\alpha}{d\tau}}{\left(\dfrac{dq_0}{d\tau}\right)^2}\frac{dq_0}{d\tau}
=L-\frac{\partial L}{\partial\dot q_\alpha}\frac{\dfrac{dq_\alpha}{d\tau}}{\dfrac{dq_0}{d\tau}}=H</span> <span class="tex-math tex-display">p_\alpha=\frac{\partial L}{\partial\dot q_\alpha}\frac{1}{\dfrac{dq_0}{d\tau}}\frac{dq_0}{d\tau}=\frac{\partial L}{\partial\dot q_\alpha}</span> 广义能量积分 <span class="tex-math tex-display">\begin{aligned}
E&amp;=p_\mu\frac{dq_\mu}{d\tau}-\Lambda
=\left(L-\frac{\partial L}{\partial\dot q_\alpha}\frac{\dfrac{dq_\alpha}{d\tau}}{\dfrac{dq_0}{d\tau}}\right)\frac{dq_0}{d\tau}+p_\alpha\frac{dq_\alpha}{d\tau}-L\frac{dq_0}{d\tau}\\
&amp;=L\frac{dq_0}{d\tau}-\frac{\partial L}{\partial\dot q_\alpha}\frac{dq_\alpha}{d\tau}+\frac{\partial L}{\partial\dot q_\alpha}\frac{dq_\alpha}{d\tau}-L\frac{dq_0}{d\tau}\equiv0
\end{aligned}</span> <span>评分标准：拉格朗日函数 6 分；方程 8 分；广义能量积分 6 分。</span></p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（20%）长度为 <span class="tex-math">l</span>、密度为 <span class="tex-math">\rho</span> 的均匀无弹性鞭子，在直角坐标系中，任意时刻 <span class="tex-math">t</span> 时的形状为 <span class="tex-math tex-display">\vec r=\vec r(t,s)</span> 其中 <span class="tex-math">s\in[0,l]</span> 为弧长参数。鞭子的一端被握在手中强迫运动， <span class="tex-math tex-display">\vec r(t,0)=\vec a(t)</span> 其中 <span class="tex-math">\vec a(t)</span> 为已知函数。利用哈密顿原理，求鞭子的运动方程和自然边界条件。</p>
<p><strong>【解答】</strong> 动能 <span class="tex-math tex-display">T=\int_0^l\frac12\rho\left(\frac{\partial\vec r}{\partial t}\right)^2ds</span> 势能 <span class="tex-math tex-display">V=\int_0^l\rho gz\,ds</span> 无弹性约束 <span class="tex-math tex-display">\left(\frac{\partial\vec r}{\partial s}\right)^2-1=0,\qquad (t,s)\in[t_1,t_2]\times[0,l]</span> 强迫运动约束 <span class="tex-math tex-display">\vec r(t,0)=\vec a(t),\qquad t\in[t_1,t_2]</span> 引进拉氏乘子 <span class="tex-math">\alpha(t,s)</span>，<span class="tex-math">\vec\beta(t)</span>，得扩展作用量 <span class="tex-math tex-display">\begin{gathered}
S[\vec r]=\int_{t_1}^{t_2}dt\int_0^l\left\{\frac12\rho\left(\frac{\partial\vec r}{\partial t}\right)^2-\rho gz+\alpha(t,s)\left(\left(\frac{\partial\vec r}{\partial s}\right)^2-1\right)\right\}ds\\
+\int_{t_1}^{t_2}\vec\beta(t)\cdot\left(\vec r(t,0)-\vec a(t)\right)dt
\end{gathered}</span> 利用哈密顿原理， <span class="tex-math tex-display">\delta\vec r(t_1,s)=\delta\vec r(t_2,s)=0,\qquad \delta S=0</span> 得方程 <span class="tex-math tex-display">\rho\frac{\partial^2x}{\partial t^2}+2\frac{\partial}{\partial s}\alpha(t,s)\frac{\partial x}{\partial s}=0,\qquad
\rho\frac{\partial^2y}{\partial t^2}+2\frac{\partial}{\partial s}\alpha(t,s)\frac{\partial y}{\partial s}=0,\qquad
\rho\frac{\partial^2z}{\partial t^2}+2\frac{\partial}{\partial s}\alpha(t,s)\frac{\partial z}{\partial s}+\rho g=0</span> 和边界条件 <span class="tex-math tex-display">-2\alpha\frac{\partial\vec r}{\partial s}\bigg|_{s=0}+\vec\beta(t)=\vec 0,\qquad
2\alpha\frac{\partial\vec r}{\partial s}\bigg|_{s=l}=\vec 0</span> <span>评分标准：作用量和拉氏乘子 8 分；变分 2 分；运动方程 6 分；自然边界条件 4 分。</span></p>
</dd>
</dl>
</div>
