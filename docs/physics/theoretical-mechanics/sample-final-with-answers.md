---
title: "理论力学期末试卷（样卷）及参考解答"
---

# 理论力学期末试卷（样卷）及参考解答

<div class="exam-links">

阅读：[试题](/physics/theoretical-mechanics/sample-final) / [答案](/physics/theoretical-mechanics/sample-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/pdf/sample-final-with-answers.pdf) · [⬇️ 下载 PDF（93 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/theoretical-mechanics/pdf/sample-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/latex/sample-final/sample-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/sample-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/sample-final-2.pdf)

</div>

<div class="exam-body" v-pre>
<p><strong>可能用到的一些公式：</strong></p>
<p>刚体的欧拉动力学方程与欧拉运动学方程： <span class="tex-math tex-display">\begin{aligned}
I_1\dot\omega_1-(I_2-I_3)\omega_2\omega_3&amp;=M_1\\
I_2\dot\omega_2-(I_3-I_1)\omega_3\omega_1&amp;=M_2\\
I_3\dot\omega_3-(I_1-I_2)\omega_1\omega_2&amp;=M_3
\end{aligned}
\qquad\qquad
\begin{aligned}
\omega_1&amp;=\dot\varphi\sin\theta\sin\psi+\dot\theta\cos\psi\\
\omega_2&amp;=\dot\varphi\sin\theta\cos\psi-\dot\theta\sin\psi\\
\omega_3&amp;=\dot\varphi\cos\theta+\dot\psi
\end{aligned}</span> 球坐标系中的速度分解：<span class="tex-math">\dot{\vec r}=\dot r\vec e_r+r\dot\theta\vec e_\theta+r\sin\theta\,\dot\varphi\vec e_\varphi</span></p>
<p>电磁场中运动的带电粒子的拉格朗日函数：<span class="tex-math">L=\frac12mv^2-e(\phi-\vec v\cdot\vec A)</span></p>
<p>正则变换生成函数的四种常用形式： <span class="tex-math tex-display">\begin{aligned}
&amp;F_1=F_1(q,Q,t), &amp;&amp; p_\alpha=\frac{\partial F_1}{\partial q_\alpha}, &amp;&amp; P_\alpha=-\frac{\partial F_1}{\partial Q_\alpha}, &amp;&amp; H'=H+\frac{\partial F_1}{\partial t}\\
&amp;F_2=F_2(q,P,t), &amp;&amp; p_\alpha=\frac{\partial F_2}{\partial q_\alpha}, &amp;&amp; Q_\alpha=\frac{\partial F_2}{\partial P_\alpha}, &amp;&amp; H'=H+\frac{\partial F_2}{\partial t}\\
&amp;F_3=F_3(p,Q,t), &amp;&amp; q_\alpha=-\frac{\partial F_3}{\partial p_\alpha}, &amp;&amp; P_\alpha=-\frac{\partial F_3}{\partial Q_\alpha}, &amp;&amp; H'=H+\frac{\partial F_3}{\partial t}\\
&amp;F_4=F_4(p,P,t), &amp;&amp; q_\alpha=-\frac{\partial F_4}{\partial p_\alpha}, &amp;&amp; Q_\alpha=\frac{\partial F_4}{\partial P_\alpha}, &amp;&amp; H'=H+\frac{\partial F_4}{\partial t}
\end{aligned}</span></p>
</div>

## 一、（20 分）

<div class="exam-body" v-pre>
<p>位于坐标原点具有磁荷 <span class="tex-math">b</span> 的磁单极子产生磁场，其矢势在球坐标系 <span class="tex-math">(r,\theta,\varphi)</span> 中可以表示为 <span class="tex-math tex-display">\vec A=\frac{b(1-\cos\theta)}{r\sin\theta}\vec e_\varphi</span> 其中 <span class="tex-math">\vec e_\varphi</span> 为方位角的单位矢量。考虑一个电荷为 <span class="tex-math">e</span>、质量为 <span class="tex-math">m</span> 的粒子在该磁场中的运动。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>写出球坐标系中该带电粒子的拉格朗日函数表达式，并找出至少两个独立的运动积分。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>在直角坐标系 <span class="tex-math">(x,y,z)</span> 中写下相应的哈密顿函数 <span class="tex-math">H</span> 以及关于第三个自由度 <span class="tex-math">(z,p_z)</span> 的哈密顿正则方程。</p>
</dd>
</dl>
<p><strong>【解答】</strong> （1）拉氏函数 <span class="tex-math tex-display">L=\frac12m\left(\dot r^2+r^2\dot\theta^2+r^2\sin^2\theta\,\dot\varphi^2\right)+eb(1-\cos\theta)\dot\varphi</span> 运动积分： <span class="tex-math tex-display">p_\varphi=mr^2\sin^2\theta\,\dot\varphi+eb(1-\cos\theta)=\text{const.},\qquad
H=\frac12m\left(\dot r^2+r^2\dot\theta^2+r^2\sin^2\theta\,\dot\varphi^2\right)=\text{const}</span> （2）拉格朗日函数 <span class="tex-math tex-display">L=\frac12m(\dot x^2+\dot y^2+\dot z^2)+\frac{eb}{r}\,\frac{x\dot y-\dot xy}{r+z}</span> 哈密顿函数 <span class="tex-math tex-display">H=\frac{1}{2m}\left\{\left(p_x+\frac{eb}{r(r+z)}y\right)^2+\left(p_y-\frac{eb}{r(r+z)}x\right)^2+p_z^2\right\}</span> 正则方程 <span class="tex-math tex-display">\dot z=\frac{p_z}{m},\qquad
\dot p_z=\frac{eb}{m}\frac{1}{r^3}\left\{yp_x-xp_y+\frac{eb(r-z)}{r}\right\}</span></p>
</div>

## 二、（20 分）

<div class="exam-body" v-pre>
<p>质量为 <span class="tex-math">m</span> 的拉格朗日陀螺，即重力场中绕定点转动的对称重陀螺，三个主转动惯量为 <span class="tex-math">I_1=I_2\neq I_3</span>，质心到固定点的距离为 <span class="tex-math">l</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>选取三个欧拉角作为广义坐标，写出哈密顿函数 <span class="tex-math">H(\phi,\theta,\psi,p_\varphi,p_\theta,p_\psi)</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>利用哈密顿-雅可比方程，求哈密顿主函数 <span class="tex-math">S(t,\phi,\theta,\psi)</span>。（可保留积分形式，无需求积）</p>
</dd>
</dl>
<p><strong>【解答】</strong> 1. <span class="tex-math tex-display">H=\frac{1}{2I_1}\left\{\frac{(p_\phi-p_\psi\cos\theta)^2}{\sin^2\theta}+p_\theta^2\right\}+\frac{p_\psi^2}{2I_3}+mgl\cos\theta</span> 2. 令 <span class="tex-math tex-display">S=-Et+p_\phi\phi+p_\psi\psi+W_\theta(\theta)</span> <span class="tex-math tex-display">\frac{1}{2I_1}\left\{\frac{(p_\phi-p_\psi\cos\theta)^2}{\sin^2\theta}+\left(\frac{dW_\theta}{d\theta}\right)^2\right\}+\frac{p_\psi^2}{2I_3}+mgl\cos\theta=E</span> <span class="tex-math tex-display">\Longrightarrow\frac{dW_\theta}{d\theta}=\pm\sqrt{2I_1\left(E-\frac{p_\psi^2}{2I_3}-mgl\cos\theta\right)-\frac{(p_\phi-p_\psi\cos\theta)^2}{\sin^2\theta}}</span> <span class="tex-math tex-display">\Longrightarrow S=-Et+p_\phi\phi+p_\psi\psi\pm\int\sqrt{2I_1\left(E-\frac{p_\psi^2}{2I_3}-mgl\cos\theta\right)-\frac{(p_\phi-p_\psi\cos\theta)^2}{\sin^2\theta}}\,d\theta</span></p>
</div>

## 三、（20 分）

<div class="exam-body" v-pre>
<p>以向下为 <span class="tex-math">x</span> 轴的正方向，讨论落体运动。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设初始时刻的位移为 <span class="tex-math">x(t=0)=x_0</span>，动量为 <span class="tex-math">p(t=0)=p_0</span>，证明 <span class="tex-math tex-display">x(t),\,p(t)\to x_0,\,p_0</span> 是正则变换。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>对此变换逐个判断四种常用生成函数是否存在；若存在，则求出各生成函数表达式和哈密顿函数 <span class="tex-math">K(t,x_0,p_0)</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>分别求出初值 <span class="tex-math">x_0,p_0</span> 这两个守恒量所对应的（准）对称变换。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 1. 变换关系 <span class="tex-math tex-display">\begin{cases}
x=x_0+\dfrac{p_0}{m}t+\dfrac12gt^2\\[1ex]
p=p_0+mgt
\end{cases}
\qquad
\begin{cases}
x_0=x-\dfrac{p}{m}t+\dfrac12gt^2\\[1ex]
p_0=p-mgt
\end{cases}</span> 判断可积性 <span class="tex-math tex-display">\delta F=p\delta x-p_0\delta x_0=mgt\,\delta x+\left(\frac pmt-gt^2\right)\delta p,\qquad
F=mgxt+\frac{p^2}{2m}t-pgt^2</span> 所以是正则变换。</p>
<p>2.（1）第一类生成函数 <span class="tex-math">F_1(t,x,x_0)</span>： <span class="tex-math">\dfrac{\partial x_0}{\partial p}=-\dfrac tm\neq0</span>，存在。生成函数为 <span class="tex-math tex-display">\left.\begin{aligned}
F_1(t,x,x_0)&amp;=F=mgxt+\frac{p^2}{2m}t-pgt^2\\
p&amp;=\frac mt(x-x_0)+\frac12mgt
\end{aligned}\right\}\Longrightarrow
F_1(t,x,x_0)=\frac12mgt(x+x_0)+\frac{m}{2t}(x-x_0)^2-\frac38mg^2t^3</span> 哈密顿函数 <span class="tex-math tex-display">\left.\begin{aligned}
&amp;\left.\begin{aligned}K&amp;=H+\frac{\partial F_1}{\partial t}\\ H&amp;=\frac{p^2}{2m}-mgx\end{aligned}\right\}\Longrightarrow K=\frac{p^2}{2m}-\frac12mg(x-x_0)-\frac{m}{2t^2}(x-x_0)^2-\frac98mg^2t^2\\
&amp;\qquad\qquad x=x_0+\frac{p_0}{m}t+\frac12gt^2,\qquad p=p_0+mgt
\end{aligned}\right\}\Longrightarrow K=-mg^2t^2</span></p>
<p>（2）第二类生成函数 <span class="tex-math">F_2(t,x,p_0)</span>： <span class="tex-math">\dfrac{\partial p_0}{\partial p}=1\neq0</span>，存在，生成函数为 <span class="tex-math tex-display">F_2(t,x,p_0)=F+x_0p_0=mgxt+xp_0-\frac12gt^2p_0-\frac{p_0^2}{2m}t-\frac12mg^2t^3</span> 哈密顿函数 <span class="tex-math tex-display">\left.\begin{aligned}K&amp;=H+\frac{\partial F_2}{\partial t}\\ H&amp;=\frac{p^2}{2m}-mgx\end{aligned}\right\}\Longrightarrow K=-mg^2t^2</span> （或：对应同一个生成函数 <span class="tex-math">F(t,x,p)</span>，故 <span class="tex-math">K</span> 与第一类变换时相等。）</p>
<p>（3）第三类生成函数 <span class="tex-math">F_3(t,p,x_0)</span>： <span class="tex-math">\dfrac{\partial x_0}{\partial x}=1\neq0</span>，存在，生成函数为 <span class="tex-math tex-display">F_3(t,p,x_0)=F-xp=-\frac{p^2}{2m}t+\frac12gt^2p-px_0+mgtx_0-\frac12mg^2t^3</span> 哈密顿函数 <span class="tex-math">K=-mg^2t^2</span>。</p>
<p>（4）第四类生成函数 <span class="tex-math">F_4(t,p,p_0)</span>： <span class="tex-math">\dfrac{\partial p_0}{\partial x}=0</span>，不存在。</p>
<p>3.（1）<span class="tex-math">x_0</span> 守恒，对应的无穷小对称变换 <span class="tex-math tex-display">\delta x=[x,\epsilon x_0]=-\frac tm\epsilon,\qquad \delta p=[p,\epsilon x_0]=-\epsilon</span> 对称变换为 <span class="tex-math tex-display">x'=x-\frac tm\lambda,\qquad p'=p-\lambda</span> （2）<span class="tex-math">p_0</span> 守恒，对应的无穷小对称变换 <span class="tex-math tex-display">\delta x=[x,\epsilon p_0]=\epsilon,\qquad \delta p=[p,\epsilon p_0]=0</span> 准对称变换为 <span class="tex-math tex-display">x'=x+\lambda,\qquad p'=p</span></p>
</div>

## 四、（10 分）

<div class="exam-body" v-pre>
<p>用弹性势能为 <span class="tex-math tex-display">mgl(\theta_1-\theta_2)^2</span> 的轻弹簧连接两个平面单摆。单摆的刚性杆长度分别为 <span class="tex-math">2l,\ l</span>；质点质量分别为 <span class="tex-math">m,\ m</span>；与垂直方向夹角为 <span class="tex-math">\theta_1,\theta_2</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/theoretical-mechanics/sample-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>写出微振动拉氏量。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求模态矩阵和自然频率。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 1. <span class="tex-math tex-display">L=\frac12\left(4ml^2\dot\theta_1^2+ml^2\dot\theta_2^2\right)-\frac12\left(4mgl\theta_1^2+3mgl\theta_2^2-4mgl\theta_1\theta_2\right)</span> 2. <span class="tex-math tex-display">\omega^2=\left(2\pm\sqrt2\right)\frac gl,\qquad
A=\frac14\begin{pmatrix}1-\sqrt2 &amp; 1+\sqrt2\\ 2 &amp; 2\end{pmatrix}</span></p>
</div>

## 五、（15 分）

<div class="exam-body" v-pre>
<p>取平面直角坐标系，以水平为 <span class="tex-math">x</span> 轴，向下为 <span class="tex-math">y</span> 轴。利用相空间的莫培督原理求抛物问题的相轨道。</p>
<p><strong>【解答】</strong> 相空间的莫培督原理（以 <span class="tex-math">x</span> 为参数） <span class="tex-math tex-display">\delta\int_{\mathrm A}^{\mathrm B}(p_x+p_yy')\,dx=0</span> 等能约束 <span class="tex-math tex-display">H=\frac{1}{2m}\left(p_x^2+p_y^2\right)-mgy=E\Longrightarrow y=\frac{1}{2m^2g}\left(p_x^2+p_y^2\right)-\frac{E}{mg}</span> 消去 <span class="tex-math">y</span>，得两个欧拉方程 <span class="tex-math tex-display">\left\{\begin{aligned}
\frac{1}{m^2g}\frac{d}{dx}(p_xp_y)&amp;=1+\frac{1}{m^2g}p_yp_x'\\
0&amp;=\frac{1}{m^2g}p_xp_x'
\end{aligned}\right.</span> <span class="tex-math tex-display">\Longrightarrow p_x=p_{x0}=\text{constant}\Longrightarrow p_y=\frac{m^2g}{p_{x0}}x+p_{y0}</span> 于是 <span class="tex-math tex-display">y(x)=\frac{m^2g}{2p_{x0}^2}x^2+\frac{p_{y0}}{p_{x0}}x+\frac{1}{mg}\left(\frac{p_{x0}^2+p_{y0}^2}{2m}-E\right),\qquad
p_y(x)=\frac{m^2g}{p_{x0}}x+p_{y0},\qquad
p_x(x)=p_{x0}</span></p>
</div>

## 六、（15 分）

<div class="exam-body" v-pre>
<p>自然长度为 <span class="tex-math">l</span>、弹性系数为 <span class="tex-math">k</span> 的轻弹簧，两端连结质量分别为 <span class="tex-math">m_1</span> 和 <span class="tex-math">m_2</span> 的质点，整个系统放置在光滑桌面上运动。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>写出系统的拉格朗日函数。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>找出足够多的循环坐标，用劳斯变换降阶，求出径向运动的一维等效拉氏量。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求一维等效运动的平衡点和微振动频率。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 1. 质心坐标 <span class="tex-math">(x,y)</span>，相对运动采用平面极坐标 <span class="tex-math">(r,\theta)</span>， <span class="tex-math tex-display">L=\frac12(m_1+m_2)(\dot x^2+\dot y^2)+\frac12\mu\left(\dot r^2+r^2\dot\theta^2\right)-\frac12k(r-l)^2</span> 其中折合质量 <span class="tex-math tex-display">\mu=\frac{m_1m_2}{m_1+m_2}</span> 2. 循环坐标 <span class="tex-math">\{x,y,\theta\}</span> <span class="tex-math tex-display">p_x=(m_1+m_2)\dot x,\qquad p_y=(m_1+m_2)\dot y,\qquad p_\theta=\mu r^2\dot\theta</span> <span class="tex-math tex-display">L_{\mathrm{eff}}=L-p_x\dot x-p_y\dot y-p_\theta\dot\theta=\frac12\mu\dot r^2-\frac{p_\theta^2}{2\mu}\frac{1}{r^2}-\frac12k(r-l)^2-\frac{p_x^2+p_y^2}{2(m_1+m_2)}</span> 3. 平衡点 <span class="tex-math tex-display">V_{\mathrm{eff}}(r)=\frac{p_\theta^2}{2\mu}\frac{1}{r^2}+\frac12k(r-l)^2</span> <span class="tex-math tex-display">\frac{dV_{\mathrm{eff}}}{dr}=-\frac{p_\theta^2}{\mu}\frac{1}{r^3}+k(r-l)=0\Longrightarrow r=r_0\ \text{（可不解）}</span> <span class="tex-math tex-display">V_{\mathrm{eff}}\approx V_0+\frac12\left(\frac{3p_\theta^2}{\mu}\frac{1}{r_0^4}+k\right)(r-r_0)^2</span> 微振动频率 <span class="tex-math tex-display">\omega^2=\frac1\mu\left(\frac{3p_\theta^2}{\mu}\frac{1}{r_0^4}+k\right)</span></p>
</div>
