---
title: "2018 年秋季学期理论力学期末试卷（A 卷）及参考解答"
---

# 2018 年秋季学期理论力学期末试卷（A 卷）及参考解答

<div class="exam-links">

阅读：[试题](/physics/theoretical-mechanics/2018-fall-final-a) / [答案](/physics/theoretical-mechanics/2018-fall-final-a-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/pdf/2018-fall-final-a-with-answers.pdf) · [⬇️ 下载 PDF（99 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/theoretical-mechanics/pdf/2018-fall-final-a-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/latex/2018-fall-final-a/2018-fall-final-a.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/2018-fall-final-a-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/2018-fall-final-a-2.pdf)

</div>

## 一、（25 分）

<div class="exam-body" v-pre>
<p>质量为 <span class="tex-math">m</span> 的粒子在平方反比吸引力作用下运动，势能为 <span class="tex-math">V=-\alpha/r</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>试以极坐标 <span class="tex-math">(r,\theta)</span> 为广义坐标写出粒子的哈密顿函数；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>试证明 <span class="tex-math">p_\theta</span> 以及下面的两个力学量 <span class="tex-math">F</span> 和 <span class="tex-math">G</span> 均为运动常数： <span class="tex-math tex-display">F=p_rp_\theta\cos\theta-\left(p_\theta^2/r-m\alpha\right)\sin\theta,\qquad
G=p_rp_\theta\sin\theta+\left(p_\theta^2/r-m\alpha\right)\cos\theta;</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设在 <span class="tex-math">\theta=\pi/2</span> 处，<span class="tex-math">r=r_0</span>、<span class="tex-math">p_\theta=\sqrt{m\alpha r_0}</span> 且 <span class="tex-math">p_r=\epsilon\sqrt{m\alpha/r_0}</span>，试由 (2) 问中的运动常数求解粒子的轨道方程。这里，<span class="tex-math">r_0,\epsilon</span> 为正常数。</p>
</dd>
</dl>
<p><strong>【解答】</strong> (a) <span class="tex-math">\displaystyle H=\frac{p_r^2}{2m}+\frac{p_\theta^2}{2mr^2}-\frac{\alpha}{r}</span> <span style="color: red">（建议 5 分）</span></p>
<p>(b) 由于 <span class="tex-math">\theta</span> 为循环坐标，因此 <span class="tex-math">p_\theta</span> 为运动常数；由于 <span class="tex-math tex-display">\begin{align*}
[F,H]&amp;=\left[F,\frac{p_r^2}{2m}+\frac{p_\theta^2}{2mr^2}-\frac{\alpha}{r}\right]
=\frac{p_r}{m}[F,p_r]+\frac{p_\theta}{mr^2}[F,p_\theta]-\frac{p_\theta^2}{mr^3}[F,r]+\frac{\alpha}{r^2}[F,r]\\
&amp;=\frac{p_r}{m}\frac{\partial F}{\partial r}+\frac{p_\theta}{mr^2}\frac{\partial F}{\partial\theta}+\left(\frac{p_\theta^2}{mr^3}-\frac{\alpha}{r^2}\right)\frac{\partial F}{\partial p_r}
\end{align*}</span> 因此：<span style="color: red">（建议 5 分）</span> <span class="tex-math tex-display">[F,H]=\frac{p_r}{m}\left(\frac{p_\theta^2}{r^2}\sin\theta\right)+\frac{p_\theta}{mr^2}\left[-p_rp_\theta\sin\theta-\left(\frac{p_\theta^2}{r}-m\alpha\right)\cos\theta\right]+\left(\frac{p_\theta^2}{mr^3}-\frac{\alpha}{r^2}\right)\left(p_\theta\cos\theta\right)=0</span> 同理<span style="color: red">（建议 5 分）</span> <span class="tex-math tex-display">\begin{align*}
[G,H]&amp;=\frac{p_r}{m}\frac{\partial G}{\partial r}+\frac{p_\theta}{mr^2}\frac{\partial G}{\partial\theta}+\left(\frac{p_\theta^2}{mr^3}-\frac{\alpha}{r^2}\right)\frac{\partial G}{\partial p_r}\\
&amp;=\frac{p_r}{m}\left(-\frac{p_\theta^2}{r^2}\cos\theta\right)+\frac{p_\theta}{mr^2}\left[p_rp_\theta\cos\theta-\left(\frac{p_\theta^2}{r}-m\alpha\right)\sin\theta\right]+\left(\frac{p_\theta^2}{mr^3}-\frac{\alpha}{r^2}\right)\left(p_\theta\sin\theta\right)=0
\end{align*}</span> 又由于 <span class="tex-math">F</span> 与 <span class="tex-math">G</span> 不显含时间 <span class="tex-math">t</span>，因此它们亦为运动常数。</p>
<p>(c) 由于 <span class="tex-math">\theta=\pi/2</span> 处，<span class="tex-math">r=r_0</span>、<span class="tex-math">p_\theta=\sqrt{m\alpha r_0}</span>、<span class="tex-math">p_r=\varepsilon\sqrt{m\alpha/r_0}</span>，因此 <span class="tex-math tex-display">F=p_rp_\theta\cos\theta-\left(\frac{p_\theta^2}{r}-m\alpha\right)\sin\theta=0,\qquad
G=p_rp_\theta\sin\theta+\left(\frac{p_\theta^2}{r}-m\alpha\right)\cos\theta=m\alpha\varepsilon</span> 将 <span class="tex-math">F</span> 和 <span class="tex-math">G</span> 组合得到 <span class="tex-math tex-display">F\sin\theta-G\cos\theta=\frac{p_\theta^2}{r}-m\alpha\quad\Rightarrow\quad\frac{m\alpha r_0}{r}-m\alpha=-m\alpha\varepsilon\cos\theta</span> 因此轨道方程为 <span class="tex-math">\displaystyle r=\frac{r_0}{1-\varepsilon\cos\theta}</span></p>
<p><span style="color: red">（建议 5 分）</span></p>
</div>

## 二、（10 分）

<div class="exam-body" v-pre>
<p>请问常数 <span class="tex-math">\alpha,\beta</span> 满足什么条件使得变换 <span class="tex-math">Q=\alpha p/q</span>，<span class="tex-math">P=\beta q^2</span> 是关于一个自由度系统的正则变换，并写出相应的生成函数 <span class="tex-math">F_1(q,Q)</span>。</p>
<p><strong>【解答】</strong> 正则变换要求 <span class="tex-math tex-display">\begin{align*}
p\,\mathrm{d}q-P\,\mathrm{d}Q&amp;=p\,\mathrm{d}q-\beta q^2\,\mathrm{d}\!\left(\frac{\alpha p}{q}\right)=p\,\mathrm{d}q-\alpha\beta q^2\left(\frac{\,\mathrm{d}p}{q}-\frac{p\,\mathrm{d}q}{q^2}\right)\\
&amp;=(1+\alpha\beta)p\,\mathrm{d}q-\alpha\beta q\,\mathrm{d}p=\,\mathrm{d}F_1
\end{align*}</span> 则 <span class="tex-math tex-display">\frac{\partial[(1+\alpha\beta)p]}{\partial p}=\frac{\partial(-\alpha\beta q)}{\partial q}</span> 即 <span class="tex-math">1+\alpha\beta=-\alpha\beta</span>，<span class="tex-math">\alpha\beta=-\dfrac12</span> <span style="color: red">（建议 5 分）</span></p>
<p>或者： <span class="tex-math tex-display">\frac{\partial(Q,P)}{\partial(q,p)}=1=-2\alpha\beta</span> <span class="blank"></span> <span class="tex-math tex-display">\,\mathrm{d}F_1=\,\mathrm{d}\!\left(\tfrac12pq\right),\quad F_1=\tfrac12pq</span> 由已知变换得 <span class="tex-math">p=\dfrac{qQ}{\alpha}</span>，得生成函数 <span class="tex-math tex-display">F_1(q,Q)=\frac12pq=\frac{q^2Q}{2\alpha}</span> <span style="color: red">（建议 5 分）</span></p>
</div>

## 三、（25 分）

<div class="exam-body" v-pre>
<p>一个带 <span class="tex-math">e</span> 电荷的粒子限制在平面运动，受到中心力 <span class="tex-math">V=kr^2/2</span> 以及垂直于平面的均匀磁场 <span class="tex-math">\vec B</span> 的作用，磁场的矢势为 <span class="tex-math">\vec A=\vec B\times\vec r/2</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>请在极坐标下建立关于哈密顿特征函数的哈密顿-雅可比方程，通过分离变量写出哈密顿特征函数的积分表达式；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>若初始 <span class="tex-math">t=0</span> 时 <span class="tex-math">p_\theta=0</span>，讨论该系统的运动。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{gather*}
\vec A=\frac{Br}{2}\vec e_\theta,\quad \vec A\cdot\dot{\vec r}=\frac{Br}{2}\vec e_\theta\cdot\left(\dot r\,\vec e_r+r\dot\theta\,\vec e_\theta\right)=\frac12qBr^2\dot\theta\\
L=\frac12m\left(\dot r^2+r^2\dot\theta^2\right)-\frac12kr^2+\frac12qBr^2\dot\theta
\end{gather*}</span> <span style="color: red">（建议 5 分）</span> <span class="tex-math tex-display">p_r=\frac{\partial L}{\partial\dot r}=m\dot r,\qquad p_\theta=\frac{\partial L}{\partial\dot\theta}=mr^2\dot\theta+\frac12qBr^2</span> 由勒让德变换得： <span class="tex-math tex-display">H=\dot rp_r+\dot\theta p_\theta-L=\frac{p_r^2}{2m}+\frac{\left(p_\theta-\frac12qBr^2\right)^2}{2mr^2}+\frac12kr^2</span> <span style="color: red">（建议 5 分）</span></p>
<p>显然：<span class="tex-math">p_\theta=L=\mathrm{const}</span>。因此，母函数可以令为： <span class="tex-math tex-display">S=-Et+L\theta+W_r(r)+A</span> 代入哈密顿-雅可比方程： <span class="tex-math tex-display">E=\frac1{2m}\left(\frac{\,\mathrm{d}W_r}{\,\mathrm{d}r}\right)^2+\frac{\left(L-\frac12qBr^2\right)^2}{2mr^2}+\frac12kr^2</span> 解得： <span class="tex-math tex-display">W_r(r)=\pm\int^r\sqrt{2mE-mkr^2-\left(L-qBr^2/2\right)^2/r^2}\,\,\mathrm{d}r</span> <span style="color: red">（建议 5 分）</span></p>
<p>如果：<span class="tex-math">p_\theta=L=0</span>，则： <span class="tex-math tex-display">\dot\theta=-\frac{qB}{2m},\qquad
W_r(r)=\pm\int^r\sqrt{2mE-\left(mk+q^2B^2/4\right)r^2}\,\,\mathrm{d}r</span> 从上两式可以看出，<span class="tex-math">\theta</span> 方向的运动形式为匀速转动，<span class="tex-math">r</span> 方向的运动为简谐振动。<span style="color: red">（建议 5 分）</span></p>
</div>

## 四、（20 分）

<div class="exam-body" v-pre>
<p>一维谐振子的哈密顿量为：<span class="tex-math">H=\dfrac{p^2}{2m}+\dfrac12m\omega^2x^2</span>，引入如下的复变量： <span class="tex-math tex-display">a=\sqrt{\frac{m\omega}{2}}\left(x+i\frac{p}{m\omega}\right),\qquad a^*=\sqrt{\frac{m\omega}{2}}\left(x-i\frac{p}{m\omega}\right).</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>用 <span class="tex-math">a,a^*</span> 来表示哈密顿量：<span class="tex-math">H=H(a,a^*)</span>；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>计算下列泊松括号 <span class="tex-math">[a,a^*]</span>，<span class="tex-math">[a,H]</span>，<span class="tex-math">[a^*,H]</span> 的值；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>用泊松括号计算得到 <span class="tex-math">a(t),a^*(t)</span> 随时间的演化方程并求解。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 1. 根据定义，我们有： <span class="tex-math tex-display">a^*a=\frac{m\omega}{2}\left(x^2+\frac{p^2}{m^2\omega^2}\right)</span> 因此哈密顿量为：<span style="color: red">（建议 6 分）</span> <span class="tex-math tex-display">H=\frac{p^2}{2m}+\frac12m\omega^2x^2=\omega a^*a</span> 2. 相应的 Poisson 括号为：<span style="color: red">（建议 9 分）</span> <span class="tex-math tex-display">\begin{gather*}
[a,a^*]=\frac{m\omega}{2}\left[x+i\frac{p}{m\omega},\,x-i\frac{p}{m\omega}\right]=-i\\
[a,H]=\omega[a,a^*a]=\omega[a,a^*]a=-i\omega a\\
[a^*,H]=\omega[a^*,a^*a]=\omega a^*[a^*,a]=i\omega a^*
\end{gather*}</span> 3. <span class="tex-math">a(t),a^*(t)</span> 随时间的演化方程为：<span style="color: red">（建议 5 分）</span> <span class="tex-math tex-display">\frac{\,\mathrm{d}a}{\,\mathrm{d}t}=[a,H]=-i\omega a,\qquad \frac{\,\mathrm{d}a^*}{\,\mathrm{d}t}=[a^*,H]=i\omega a^*</span> 积分得到： <span class="tex-math tex-display">a=a_0\mathrm{e}^{-i\omega t},\qquad a^*=a_0^*\mathrm{e}^{i\omega t}</span> 进一步得到：<span style="color: red">不作要求</span> <span class="tex-math tex-display">\begin{gather*}
x=\sqrt{\frac{2}{m\omega}}\,(a+a^*)=\sqrt{\frac{2}{m\omega}}\left(a_0\mathrm{e}^{-i\omega t}+a_0^*\mathrm{e}^{i\omega t}\right)\\
p=-i\sqrt{2m\omega}\,(a-a^*)=-i\sqrt{2m\omega}\left(a_0\mathrm{e}^{-i\omega t}-a_0^*\mathrm{e}^{i\omega t}\right)
\end{gather*}</span></p>
</div>

## 五、（20 分）

<div class="exam-body" v-pre>
<p>一个圆锥密度均匀为 <span class="tex-math">\rho</span>，底部的圆半径为 <span class="tex-math">R</span>，高为 <span class="tex-math">h</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求相对于圆锥顶点的主转动惯量 <span class="tex-math">I_1,I_2,I_3</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>以圆锥顶点为固定点，求该重对称陀螺的拉氏量及三个守恒量方程。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>重对称陀螺也能均匀进动（章动角 <span class="tex-math">\theta</span> 和进动角速度 <span class="tex-math">\dot\phi</span> 保持不变）。以圆锥顶点为固定点，求该重对称陀螺可以均匀进动的角速度 <span class="tex-math">\dot\phi</span>，并给出均匀进动的存在性条件。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 1. 建议如下的坐标系：<span class="tex-math">z</span> 轴为垂直于底面的对称轴。则计算得： <span class="tex-math tex-display">I_1=I_2=\frac{3}{20}M\left(R^2+4h^2\right),\qquad I_3=\frac{3}{10}MR^2</span> 提示：尽量利用平行轴定理。 <span class="tex-math tex-display">I_1=\int_0^h\left[\frac14\,\mathrm{d}m\cdot r^2+\,\mathrm{d}m\cdot z^2\right],\qquad \,\mathrm{d}m=\rho\pi r^2\,\mathrm{d}z,\quad r=\frac Rhz</span> <span style="color: red">（建议 6 分）</span></p>
<p>2. 刚体的质心为：<span style="color: red">（建议 3 分）</span> <span class="tex-math tex-display">l=\frac{\int_0^hz^3\,\mathrm{d}z}{\int_0^hz^2\,\mathrm{d}z}=\frac34h</span> 刚体的拉格朗日量为：<span style="color: red">（建议 6 分）</span> <span class="tex-math tex-display">L=\frac{I_1}{2}\left(\dot\theta^2+\dot\phi^2\sin^2\theta\right)+\frac{I_3}{2}\left(\dot\psi+\dot\phi\cos\theta\right)^2-\frac34mgh\cos\theta</span> 三个守恒量分别为： <span class="tex-math tex-display">\begin{gather*}
E=\frac{I_1}{2}\left(\dot\theta^2+\dot\phi^2\sin^2\theta\right)+\frac{I_3}{2}\left(\dot\psi+\dot\phi\cos\theta\right)^2+\frac34mgh\cos\theta\\
P_\phi=\frac{\partial L}{\partial\dot\phi}=\left(I_1\sin^2\theta+I_3\cos^2\theta\right)\dot\phi+I_3\cos\theta\,\dot\psi=\mathrm{const.}\\
P_\psi=\frac{\partial L}{\partial\dot\psi}=I_3\left(\dot\psi+\dot\phi\cos\theta\right)=I_3\omega_3=\mathrm{const.}
\end{gather*}</span> 3. 根据上面三个守恒量，得到 <span class="tex-math">\theta</span> 方向的运动方程为： <span class="tex-math tex-display">\begin{gather*}
\frac{I_1}{2}\dot\theta^2=E'-V_{\mathit{eff}}(\theta),\qquad E'=E-\frac{P_\psi^2}{2I_3}\\
V_{\mathit{eff}}(\theta)=\frac{\left(P_\phi-P_\psi\cos\theta\right)^2}{2I_1\sin^2\theta}+\frac34mgh\cos\theta
\end{gather*}</span> 均匀进动的条件为 <span class="tex-math">V_{\mathit{eff}}(\theta)</span> 取极小值，即： <span class="tex-math tex-display">E'=V_{\mathit{eff}}(\theta_0),\qquad \left.\frac{\,\mathrm{d}V_{\mathit{eff}}(\theta)}{\,\mathrm{d}\theta}\right|_{\theta=\theta_0}=0</span> 具体分析如下。令： <span class="tex-math tex-display">\begin{gather*}
\alpha=\frac{2E'}{I_1},\quad \beta=\frac{3Mgh}{2I_1},\quad a=\frac{P_\psi}{I_1},\quad b=\frac{P_\phi}{I_1},\quad \cos\theta=u\\
\dot u^2=(1-u^2)(\alpha-\beta u)-(b-au)^2\equiv f(u)
\end{gather*}</span> 另有： <span class="tex-math tex-display">\dot\phi=\frac{(b-au)}{1-u^2}</span> 由 <span class="tex-math">f(u_0)=0</span>，得到： <span class="tex-math tex-display">\alpha-\beta u_0=\frac{(b-au_0)^2}{(1-u_0^2)}</span> 由 <span class="tex-math">f'(u_0)=0</span>，得到： <span class="tex-math tex-display">\frac\beta2=\frac{a(b-au_0)}{(1-u_0^2)}-\frac{u_0(\alpha-\beta u_0)}{(1-u_0^2)}</span> 利用： <span class="tex-math tex-display">\dot\phi_0=\frac{(b-au_0)}{1-u_0^2}</span> 得到： <span class="tex-math tex-display">\frac\beta2=a\dot\phi_0-u_0\dot\phi_0^2</span> 这是关于 <span class="tex-math">\dot\phi_0</span> 的二次方程，方程有解的条件是： <span class="tex-math tex-display">\Delta=a^2-2\beta u_0\ge0</span> 即： <span class="tex-math tex-display">\omega_3\ge\frac{\sqrt{3Mgh\cos\theta_0I_1}}{I_3}</span> <span style="color: red">（建议 5 分）</span></p>
<p>解法二：根据欧拉-拉格朗日方程，得到 <span class="tex-math">\theta</span> 方向的运动方程为： <span class="tex-math tex-display">I_1\ddot\theta=\left(I_1\cos\theta\,\dot\phi^2-I_3\omega_3\dot\phi+3Mgh/4\right)\sin\theta</span> 均匀进动时，<span class="tex-math">\ddot\theta=0</span>，<span class="tex-math">\theta=\theta_0</span>，因此， <span class="tex-math tex-display">I_1\cos\theta\,\dot\phi^2-I_3\omega_3\dot\phi+3Mgh/4=0</span> 这是关于 <span class="tex-math">\dot\phi</span> 的二次方程，方程有解的条件： <span class="tex-math tex-display">\Delta=(I_3\omega_3)^2-3MghI_1\cos\theta_0\ge0</span> 即： <span class="tex-math tex-display">\omega_3\ge\frac{\sqrt{3MghI_1\cos\theta_0}}{I_3}</span></p>
</div>

## 附录：可能用到的公式

<div class="exam-body" v-pre>
<p>欧拉-拉格朗日方程：<span class="tex-math">\dfrac{\,\mathrm{d}}{\,\mathrm{d}t}\left(\dfrac{\partial L}{\partial\dot q_\alpha}\right)-\dfrac{\partial L}{\partial q_\alpha}=0</span>； 哈密顿正则方程：<span class="tex-math">\dot q_\alpha=\dfrac{\partial H}{\partial p_\alpha}</span>，<span class="tex-math">\dot p_\alpha=-\dfrac{\partial H}{\partial q_\alpha}</span></p>
<p>泊松括号的定义：<span class="tex-math">[f(q_\alpha,p_\alpha;t),g(q_\alpha,p_\alpha;t)]\equiv\sum_\alpha\left(\dfrac{\partial f}{\partial q_\alpha}\dfrac{\partial g}{\partial p_\alpha}-\dfrac{\partial f}{\partial p_\alpha}\dfrac{\partial g}{\partial q_\alpha}\right)</span></p>
<p>总角度速度 <span class="tex-math">\vec\omega</span> 在本体坐标系（随动惯性系）中的分量： <span class="tex-math tex-display">\omega_x=\dot\varphi\sin\theta\sin\psi+\dot\theta\cos\psi;\quad
\omega_y=\dot\varphi\sin\theta\cos\psi-\dot\theta\sin\psi;\quad
\omega_z=\dot\varphi\cos\theta+\dot\psi</span> 刚体运动的欧拉方程： <span class="tex-math tex-display">I_1\dot\omega_1-(I_2-I_3)\omega_2\omega_3=N_1,\quad
I_2\dot\omega_2-(I_3-I_1)\omega_3\omega_1=N_2,\quad
I_3\dot\omega_3-(I_1-I_2)\omega_1\omega_2=N_3</span> 正则变换（第一类母函数）： <span class="tex-math tex-display">\,\mathrm{d}F_1(q,Q,t)=p\,\mathrm{d}q-P\,\mathrm{d}Q+\frac{\partial F_1}{\partial t}\,\mathrm{d}t</span> 哈密顿-雅克比方程：<span class="tex-math">\dfrac{\partial}{\partial t}S(q_\alpha,t)+H\left(q_\alpha,\dfrac{\partial S}{\partial q_\alpha},t\right)=0</span> <span class="tex-math tex-display">S=-Et+W(q_\alpha)+A,\qquad H\left(q_\alpha,\frac{\partial W}{\partial q_\alpha}\right)=E</span> 在笛卡尔坐标系 <span class="tex-math">(x,y,z)</span>，柱坐标系 <span class="tex-math">(r,\phi,z)</span> 以及球坐标系 <span class="tex-math">(r,\theta,\phi)</span> 中两点之间的距离分别为： <span class="tex-math tex-display">\,\mathrm{d}s^2=\,\mathrm{d}x^2+\,\mathrm{d}y^2+\,\mathrm{d}z^2=\,\mathrm{d}r^2+r^2\,\mathrm{d}\phi^2+\,\mathrm{d}z^2=\,\mathrm{d}r^2+r^2\,\mathrm{d}\theta^2+r^2\sin^2\theta\,\mathrm{d}\phi^2</span></p>
</div>
