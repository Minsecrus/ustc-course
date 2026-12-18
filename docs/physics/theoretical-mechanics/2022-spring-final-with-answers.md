---
title: "2022 年春季学期理论力学期末试卷及参考解答"
---

# 2022 年春季学期理论力学期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/physics/theoretical-mechanics/2022-spring-final) / [答案](/physics/theoretical-mechanics/2022-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/pdf/2022-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（87 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/theoretical-mechanics/pdf/2022-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/latex/2022-spring-final/2022-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/2022-spring-final.pdf)

</div>

<div class="exam-body" v-pre>
<p><span>说明：本卷仅存参考答案，原题题干缺失；各题分值据参考答案标注。</span></p>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（20%） （原题题干缺失，仅存参考解答）据参考解答，本题为带电双摆的微振动问题。</p>
<p><strong>【解答】</strong> </p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/theoretical-mechanics/2022-spring-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>解：仅考虑垂直平面内的振动，可取两根绳子与垂直方向的夹角 <span class="tex-math">\theta_1,\theta_2</span> 作为广义坐标。由于电场很小，两个夹角均为小量。</p>
<p>动能 <span class="tex-math tex-display">T\approx\frac12 ml^2\left(\dot\theta_1^2+\dot\theta_2^2\right)</span> 惯性矩阵 <span class="tex-math tex-display">M=ml^2\begin{pmatrix}1&amp;0\\0&amp;1\end{pmatrix}</span> （4分）</p>
<p>势能 <span class="tex-math tex-display">V=2mgl-mgl(\cos\theta_1+\cos\theta_2)+\frac{\alpha}{\sqrt{(a+l\sin\theta_2-l\sin\theta_1)^2+(l\cos\theta_2-l\cos\theta_1)^2}}-\frac{\alpha}{a}</span> （4分）</p>
<p>把势能函数展开到二阶， <span class="tex-math tex-display">\alpha\overset{\text{def}}{=}\frac{e^2}{4\pi\varepsilon_0}</span> <span class="tex-math tex-display">V\approx\frac12 mgl(\theta_1^2+\theta_2^2)+\frac{\alpha}{a}\left\{\frac{l^2}{a^2}(\theta_2-\theta_1)^2-\frac{l}{a}(\theta_2-\theta_1)\right\}</span> （2分）</p>
<p>势能中的一次项不改变弹性矩阵， <span class="tex-math tex-display">\frac{\partial^2V}{\partial\theta_1\partial\theta_1}=mgl+2\frac{l^2\alpha}{a^3},\quad
\frac{\partial^2V}{\partial\theta_1\partial\theta_2}=-\frac{2l^2\alpha}{a^3},\quad
\frac{\partial^2V}{\partial\theta_2\partial\theta_2}=mgl+2\frac{l^2\alpha}{a^3}</span> <span class="tex-math tex-display">K=\begin{pmatrix} mgl+2\dfrac{l^2\alpha}{a^3} &amp; -2\dfrac{l^2\alpha}{a^3}\\[2ex] -2\dfrac{l^2\alpha}{a^3} &amp; mgl+2\dfrac{l^2\alpha}{a^3}\end{pmatrix}</span> （6分）</p>
<p>自然频率 <span class="tex-math tex-display">\det(K-\omega^2M)=0\Longrightarrow\omega^2=\frac{g}{l},\ \frac{g}{l}+\frac{4\alpha}{ma^3}</span> （4分）</p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（14%） （原题题干缺失，仅存参考解答）据参考解答，本题为由给定拉格朗日量求正则动量、哈密顿量与哈密顿方程，并反求拉氏量的问题，共两小问。</p>
<p><strong>【解答】</strong> （1） <span class="tex-math tex-display">\begin{aligned}
&amp;L\,dt=\frac12\ln y\,d\ln x-\frac12\ln x\,d\ln y-(a\ln x+b\ln y-x-y)\,dt\\
\Longleftrightarrow\ &amp;L\,dt=\ln y\,d\ln x-(a\ln x+b\ln y-x-y)\,dt=p\,dq-H\,dt
\end{aligned}</span> （3分） <span class="tex-math tex-display">\Longrightarrow p=\ln y,\qquad H=aq+bp-\mathrm{e}^q-\mathrm{e}^p</span> （3分）</p>
<p>哈密顿方程 <span class="tex-math tex-display">\dot q=b-\mathrm{e}^p,\qquad \dot p=-a+\mathrm{e}^q</span> （2分）</p>
<p>（2） <span class="tex-math tex-display">\dot q=\frac{\partial H}{\partial p}=b-\mathrm{e}^p\Longrightarrow p=\ln(b-\dot q)</span> （3分） <span class="tex-math tex-display">\tilde L=\dot q p-H=(b-\dot q)[1-\ln(b-\dot q)]+\mathrm{e}^q-aq</span> （3分）</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（20%） （原题题干缺失，仅存参考解答）据参考解答，本题为验证变换 <span class="tex-math">Q=\arctan(p,q)</span>，<span class="tex-math">P=\frac12(q^2+p^2)</span> 是正则变换并求四类生成函数的问题，共两小问。</p>
<p><strong>【解答】</strong> （1） <span class="tex-math tex-display">Q=\arctan(p,q),\qquad P=\frac12(q^2+p^2)</span> <span class="tex-math tex-display">dP\wedge dQ=d\left\{\frac12(q^2+p^2)\right\}\wedge d\arctan(p,q)=(q\,dq+p\,dp)\wedge\left(-\frac{q}{p^2+q^2}dp+\frac{p}{p^2+q^2}dq\right)=dp\wedge dq</span> 即 <span class="tex-math">p\,dq-P\,dQ</span> 可积，因此是正则变换。 （5分）</p>
<p>（2） <span class="tex-math tex-display">dF=p\,dq-P\,dQ=\frac12(q\,dp+p\,dq),\qquad F=\frac12 pq</span> （3分）</p>
<p>① 由于 <span class="tex-math tex-display">\left(\frac{\partial Q}{\partial p}\right)_q=-\frac{q}{p^2+q^2}\neq0</span> 存在第一类生成函数， <span class="tex-math tex-display">F_1(t,q,Q)=F=\frac12 pq=\frac12 q^2\cot Q</span> （3分）</p>
<p>② 由于 <span class="tex-math tex-display">\left(\frac{\partial P}{\partial p}\right)_q=p\neq0</span> 存在第二类生成函数， <span class="tex-math tex-display">F_2(t,q,P)=F+PQ=\pm\left\{\frac12 q\sqrt{2P-q^2}+\frac12 P\arctan\left(\sqrt{2P-q^2},q\right)\right\}</span> （3分）</p>
<p>③ 由于 <span class="tex-math tex-display">\left(\frac{\partial Q}{\partial q}\right)_p=\frac{p}{p^2+q^2}\neq0</span> 存在第三类生成函数， <span class="tex-math tex-display">F_3(t,p,Q)=F-pq=-\frac12 pq=-\frac12 p^2\tan Q</span> （3分）</p>
<p>④ 由于 <span class="tex-math tex-display">\left(\frac{\partial P}{\partial q}\right)_p=2q\neq0</span> 存在第四类生成函数， <span class="tex-math tex-display">F_4(t,p,P)=F+PQ-pq=PQ-\frac12 pq=\pm\left(P\arctan\left(p,\sqrt{2P-p^2}\right)-\frac12 p\sqrt{2P-p^2}\right)</span> （3分）</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（16%） （原题题干缺失，仅存参考解答）据参考解答，本题为哈密顿量 <span class="tex-math">H=\dfrac{p^n}{2}-\dfrac{c}{2x^n}</span> 系统的尺度变换对称性及其诺特守恒量问题，共两小问。</p>
<p><strong>【解答】</strong> （1）记 <span class="tex-math tex-display">\lambda=1+\epsilon</span> 在尺度变换下， <span class="tex-math tex-display">p\,dq-H\,dt=p\,dq-\left(\frac{p^n}{2}-\frac{c}{2x^n}\right)dt\to\lambda^{a+1}p\,dq-\left(\frac{p^n}{2}\lambda^{na}-\frac{c}{2x^n}\lambda^{-n}\right)\lambda^b\,dt</span> （4分）</p>
<p>仅当 <span class="tex-math tex-display">a=-1,\qquad b=n</span> 时为对称变换。 （4分）</p>
<p>（2）上述对称变换的诺特守恒量是 <span class="tex-math tex-display">G=-nHt+px=px-\frac{nt}{2}p^n+\frac{cnt}{2}x^{-n}</span> （4分）</p>
<p>以此为生成元，得 <span class="tex-math tex-display">A=[x,G]=x-\frac{n^2t}{2}p^{n-1},\qquad
B=[p,G]=-p+\frac{cn^2t}{2}x^{-n-1}</span> （4分）</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（10%） （原题题干缺失，仅存参考解答）据参考解答，本题为斜坡上单摆在斜坡仰角缓慢变化时的绝热不变量与振幅变化问题。</p>
<p><strong>【解答】</strong> 记斜坡仰角为 <span class="tex-math">\alpha</span>，小球质量为 <span class="tex-math">m</span>，绳长为 <span class="tex-math">l</span>，单摆与沿斜坡向下方向的夹角为 <span class="tex-math">\theta</span>。</p>
<p>拉氏函数 <span class="tex-math tex-display">L\approx\frac12 ml^2\dot\theta^2-\frac12 mgl\sin\alpha\,\theta^2</span> （4分）</p>
<p>绝热不变量 <span class="tex-math tex-display">\begin{aligned}
\oint p\,d\theta&amp;=\oint ml^2\dot\theta\,d\theta=4\int_0^{\theta_0}\sqrt{2ml^2\frac12 mgl\sin\alpha\,(\theta_0^2-\theta^2)}\,d\theta\\
&amp;=4mg^{\frac12}l^{\frac32}\sqrt{\sin\alpha}\,\theta_0^2\int_0^1\sqrt{1-\mu^2}\,d\mu\propto\theta_0^2\sqrt{\sin\alpha}
\end{aligned}</span> <span class="tex-math tex-display">\theta_0\propto\frac{1}{\sqrt[4]{\sin\alpha}}</span> （4分）</p>
<p>当仰角变化时，<span class="tex-math">\alpha=30^\circ\to90^\circ</span>，振幅变为 <span class="tex-math tex-display">\theta_0\to\frac{1}{\sqrt[4]{2}}\theta_0</span> （2分）</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（20%） （原题题干缺失，仅存参考解答）据参考解答，本题为圆盘在水平地面上纯滚动的约束、拉格朗日量及（用拉氏乘子的）运动方程问题，共三小问。</p>
<p><strong>【解答】</strong> （1）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/theoretical-mechanics/2022-spring-final-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p>如图，记圆盘的质心为 <span class="tex-math">C</span> 点，与地面接触点为 A。以向上为 <span class="tex-math">z</span> 轴。</p>
<p>矢量 <span class="tex-math">\overrightarrow{\mathrm{CA}}</span> 的方位角是 <span class="tex-math tex-display">\left(\theta+\frac{\pi}{2},\ \phi-\frac{\pi}{2}\right)</span> 所以 A 点的坐标为 <span class="tex-math tex-display">\vec r_A=\vec r_C+\vec r_{CA}</span> 其中 <span class="tex-math tex-display">\vec r_C=\begin{pmatrix}x\\y\\z\end{pmatrix},\qquad
\vec r_{CA}=\begin{pmatrix}x_{CA}\\y_{CA}\\z_{CA}\end{pmatrix}=\begin{pmatrix}a\cos\theta\sin\phi\\-a\cos\theta\cos\phi\\-a\sin\theta\end{pmatrix}</span> 圆盘与地面保持接触，有几何约束：<span class="tex-math">z_A=z-a\sin\theta=0</span></p>
<p>接触点 A 的瞬时速度为 <span class="tex-math tex-display">\dot{\vec r}_A=\dot{\vec r}_C+\vec\omega\times\vec r_{CA}</span> <span class="tex-math tex-display">\vec\omega\times\vec r_{CA}=\begin{vmatrix}\vec e_x&amp;\vec e_y&amp;\vec e_z\\ \omega_x&amp;\omega_y&amp;\omega_z\\ x_{CA}&amp;y_{CA}&amp;z_{CA}\end{vmatrix}
=a\begin{pmatrix}\cos\theta\cos\phi\,\dot\phi-\sin\theta\sin\phi\,\dot\theta+\cos\phi\,\dot\psi\\
\cos\theta\sin\phi\,\dot\phi+\sin\theta\cos\phi\,\dot\theta+\sin\phi\,\dot\psi\\
-\cos\theta\,\dot\theta\end{pmatrix}</span> 纯滚动约束是 <span class="tex-math tex-display">\begin{cases}
\dot x+a\left(\cos\theta\cos\phi\,\dot\phi-\sin\theta\sin\phi\,\dot\theta+\cos\phi\,\dot\psi\right)=0\\
\dot y+a\left(\cos\theta\sin\phi\,\dot\phi+\sin\theta\cos\phi\,\dot\theta+\sin\phi\,\dot\psi\right)=0\\
\dot z-a\cos\theta\,\dot\theta=0
\end{cases}</span> 第三个微分约束方程可由几何约束推得，不独立。（6，几何约束 2 分，两个微分约束 4分）</p>
<p>（2） <span class="tex-math tex-display">I_3=\frac12 ma^2,\qquad I_1=I_2=\frac14 ma^2</span> <span class="tex-math tex-display">\begin{aligned}
L&amp;=\frac12 m(\dot x^2+\dot y^2+\dot z^2)+\frac12(I_1\omega_1^2+I_2\omega_2^2+I_3\omega_3^2)-mgz\\
&amp;=\frac12 m(\dot x^2+\dot y^2)+\frac18 ma^2\left[(4\cos^2\theta+1)\dot\theta^2+\dot\phi^2\sin^2\theta+2\left(\cos\theta\,\dot\phi+\dot\psi\right)^2\right]-mga\sin\theta
\end{aligned}</span> （7分）</p>
<p>（3）由 Holder 规则，纯滚动约束给出 2 个变分约束方程， <span class="tex-math tex-display">\begin{aligned}
&amp;\delta x+a\cos\theta\cos\phi\,\delta\phi-a\sin\theta\sin\phi\,\delta\theta+a\cos\phi\,\delta\psi=0\\
&amp;\delta y+a\cos\theta\sin\phi\,\delta\phi+a\sin\theta\cos\phi\,\delta\theta+a\sin\phi\,\delta\psi=0
\end{aligned}</span> （2分）</p>
<p>引进拉氏乘子 <span class="tex-math">\lambda_1(t),\lambda_2(t)</span>，得运动方程： <span class="tex-math tex-display">\begin{aligned}
m\ddot x&amp;=\lambda_1\\
m\ddot y&amp;=\lambda_2\\
\frac14 ma^2\frac{d}{dt}\left\{\sin^2\theta\,\dot\phi+2\cos\theta\left(\cos\theta\,\dot\phi+\dot\psi\right)\right\}&amp;=a\cos\theta\left(\lambda_1\cos\phi+\lambda_2\sin\phi\right)\\
\frac14 ma^2\frac{d}{dt}\left\{(4\cos^2\theta+1)\dot\theta\right\}&amp;=\frac18 ma^2\left\{-4\sin2\theta\,\dot\theta^2+\sin2\theta\,\dot\phi^2\right.\\
&amp;\qquad\left.-4\sin\theta\left(\cos\theta\,\dot\phi+\dot\psi\right)\right\}\\
&amp;\quad-mga\cos\theta+a\sin\theta\left(-\lambda_1\sin\phi+\lambda_2\cos\phi\right)\\
\frac12 ma^2\frac{d}{dt}\left\{\cos\theta\,\dot\phi+\dot\psi\right\}&amp;=a\left(\lambda_1\cos\phi+\lambda_2\sin\phi\right)
\end{aligned}</span> （5分）</p>
</dd>
</dl>
</div>
