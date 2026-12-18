---
title: "2019 年秋季学期理论力学期末试卷及参考解答"
---

# 2019 年秋季学期理论力学期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/physics/theoretical-mechanics/2019-fall-final) / [答案](/physics/theoretical-mechanics/2019-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/pdf/2019-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（133 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/theoretical-mechanics/pdf/2019-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/latex/2019-fall-final/2019-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/2019-fall-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/2019-fall-final-2.pdf) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/2019-fall-final-3.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（20 分）位于坐标原点具有磁荷 <span class="tex-math">b</span> 的磁单极子产生磁场，其矢势在球坐标系 <span class="tex-math">(r,\theta,\varphi)</span> 中可以表示为 <span class="tex-math">\vec{A}=\dfrac{b(1-\cos\theta)}{r\sin\theta}\vec{e}_{\varphi}</span>，其中 <span class="tex-math">\vec{e}_{\varphi}</span> 为方位角的单位矢量。考虑一个电荷为 <span class="tex-math">e</span>、质量为 <span class="tex-math">m</span> 的粒子在该磁场中的运动。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>写出球坐标系中该带电粒子的拉格朗日函数的具体表达式，并找出至少两个独立的运动积分；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>在直角坐标系 <span class="tex-math">(x,y,z)</span> 中写下相应的哈密顿函数 <span class="tex-math">H</span> 以及关于第三个自由度 <span class="tex-math">(z,p_z)</span> 的哈密顿正则方程。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>1.</strong> <span class="tex-math tex-display">\begin{align*}
L &amp;= \frac{1}{2}mv^2-e(\phi-\vec{v}\cdot\vec{A})=\frac{1}{2}m\left(\dot{r}^2+r^2\dot{\theta}^2+r^2\sin^2\theta\,\dot{\varphi}^2\right)+e\vec{v}\cdot\vec{A}\\
&amp;= \frac{1}{2}m\left(\dot{r}^2+r^2\dot{\theta}^2+r^2\sin^2\theta\,\dot{\varphi}^2\right)+eb(1-\cos\theta)\dot{\varphi} \tag{1}
\end{align*}</span> 运动积分：</p>
<p>(1) <span class="tex-math">\varphi</span> 为循环坐标，所以与其共轭的广义动量为运动积分： <span class="tex-math tex-display">\begin{equation*}
p_{\varphi}=\frac{\partial L}{\partial\dot{\varphi}}=mr^2\sin^2\theta\,\dot{\varphi}+eb(1-\cos\theta)=\text{const.} \tag{2}
\end{equation*}</span> (2) <span class="tex-math">L</span> 不显含时间，所以广义能量（哈密顿量）为运动积分： <span class="tex-math tex-display">\begin{equation*}
H=p_r\dot{r}+p_{\theta}\dot{\theta}+p_{\varphi}\dot{\varphi}-L=\frac{1}{2}m\left(\dot{r}^2+r^2\dot{\theta}^2+r^2\sin^2\theta\,\dot{\varphi}^2\right)=\text{const} \tag{3}
\end{equation*}</span></p>
<p><strong>2.</strong> 直角坐标系与球坐标系的关系有 <span class="tex-math">x=\tan\varphi</span>（原文如此），所以有 <span class="tex-math">\dot{\varphi}=\frac{x\dot{y}-\dot{x}y}{x^2+y^2}</span>。因此直角坐标系下拉格朗日函数为： <span class="tex-math tex-display">\begin{equation*}
L=\frac{1}{2}m\left(\dot{x}^2+\dot{y}^2+\dot{z}^2\right)+eb\frac{r-z}{r}\frac{x\dot{y}-\dot{x}y}{x^2+y^2}=\frac{1}{2}m\left(\dot{x}^2+\dot{y}^2+\dot{z}^2\right)+\frac{eb}{r}\frac{x\dot{y}-\dot{x}y}{r+z} \tag{4}
\end{equation*}</span> 其中 <span class="tex-math">r=\sqrt{x^2+y^2+z^2}</span>。可得 <span class="tex-math tex-display">\begin{equation*}
p_x=m\dot{x}-\frac{eb}{r(r+z)}y,\quad p_y=m\dot{y}+\frac{eb}{r(r+z)}x,\quad p_z=m\dot{z} \tag{5}
\end{equation*}</span> 不难获得哈密顿函数 <span class="tex-math tex-display">\begin{equation*}
H=\frac{1}{2m}\left[\left(p_x+\frac{eb}{r(r+z)}y\right)^2+\left(p_y-\frac{eb}{r(r+z)}x\right)^2+p_z^2\right] \tag{6}
\end{equation*}</span> 所求正则方程组为 <span class="tex-math tex-display">\begin{align*}
\dot{z} &amp;= \frac{\partial H}{\partial p_z}=\frac{p_z}{m} \qquad\text{(7)}\\
\dot{p}_z &amp;= -\frac{\partial H}{\partial z}=-\frac{eb}{m}\left[\left(p_x+\frac{eb}{r(r+z)}y\right)y-\left(p_y-\frac{eb}{r(r+z)}x\right)x\right]\frac{\partial}{\partial z}\frac{1}{r(r+z)}\\
&amp;= \frac{eb}{m}\left[yp_x-xp_y+\frac{eb(r-z)}{r}\right]\frac{z(2r+z)+r^2}{r^3(r+z)^2}\\
&amp;= \frac{eb}{mr^3}\left[yp_x-xp_y+\frac{eb(r-z)}{r}\right] \qquad\text{(8)}
\end{align*}</span></p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（10 分）以向下为 <span class="tex-math">x</span>-轴的正方向，讨论落体运动。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设初始时刻的位移为 <span class="tex-math">x(t=0)=x_0</span>，动量为 <span class="tex-math">p(t=0)=p_0</span>，证明： <span class="tex-math tex-display">x(t),p(t)\to x_0,p_0</span> 是正则变换。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>对此变换判断第三、第四种生成函数是否存在；若存在，则求出各生成函数表达式和哈密顿函数 <span class="tex-math">K(t,x_0,p_0)</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> （原卷第 1 小问旁有手写批注：用哈密顿力学求 <span class="tex-math">x(t)</span> 与 <span class="tex-math">p(t)</span>。）</p>
<p><strong>(a)</strong> 变换关系 <span class="tex-math tex-display">\begin{equation*}
\left\{\begin{aligned}
&amp;x=x_0+\frac{p_0}{m}t+\frac{1}{2}gt^2\\
&amp;p=p_0+mgt
\end{aligned}\right. \tag{9}
\end{equation*}</span> <span class="tex-math tex-display">\begin{equation*}
\left\{\begin{aligned}
&amp;x_0=x-\frac{p}{m}t+\frac{1}{2}gt^2\\
&amp;p_0=p-mgt
\end{aligned}\right. \tag{10}
\end{equation*}</span> 判断可积性 <span class="tex-math tex-display">\begin{align*}
\delta F &amp;= p\delta x-p_0\delta x_0=p\delta x-(p-mgt)\delta\left(x-\frac{p}{m}t+\frac{1}{2}gt^2\right)\\
&amp;= mgt\delta x+\left(\frac{p}{m}t-gt^2\right)\delta p \tag{11}
\end{align*}</span> 即： <span class="tex-math tex-display">\begin{equation*}
F=mgxt+\frac{p^2}{2m}t-pgt^2 \tag{12}
\end{equation*}</span> 所以是正则变换。或者： <span class="tex-math tex-display">\begin{equation*}
\frac{\partial(x_0,p_0)}{\partial(x,p)}=1 \tag{13}
\end{equation*}</span> 因此是正则变换。</p>
<p><strong>(b)</strong> 第三类生成函数 <span class="tex-math">F_3(p,x_0,t)</span> <span class="tex-math tex-display">\begin{equation*}
\frac{\partial x_0}{\partial x}=1\neq 0 \tag{14}
\end{equation*}</span> 所以 <span class="tex-math">F_3(p,x_0,t)</span> 存在，生成函数为 <span class="tex-math tex-display">\begin{equation*}
\left.\begin{aligned}
F_3(t,p,x_0)=F-xp=mgxt&amp;+\frac{p^2}{2m}t-pgt^2-xp\\
x&amp;=x_0+\frac{p}{m}t-\frac{1}{2}gt^2
\end{aligned}\right\}\Rightarrow \tag{15}
\end{equation*}</span> <span class="tex-math tex-display">\begin{equation*}
F_3(t,p,x_0)=-\frac{p^2}{2m}t+\frac{1}{2}gt^2p-px_0+mgtx_0-\frac{1}{2}mg^2t^3 \tag{16}
\end{equation*}</span> 旧的哈密顿函数为： <span class="tex-math tex-display">\begin{equation*}
H=\frac{p^2}{2m}-mgx \tag{17}
\end{equation*}</span> 新的哈密顿函数为： <span class="tex-math tex-display">\begin{equation*}
\widetilde{H}=H+\frac{\partial F_3}{\partial t}=-mg^2t^2 \tag{18}
\end{equation*}</span> 第四类生成函数 <span class="tex-math">F_4(p,p_0,t)</span> <span class="tex-math tex-display">\begin{equation*}
\frac{\partial p_0}{\partial x}=0 \tag{19}
\end{equation*}</span> 所以第四类生成函数 <span class="tex-math">F_4(p,p_0,t)</span> 不存在。</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（25 分）质量为 <span class="tex-math">m</span> 的拉格朗日陀螺，即重力场中绕定点转动的对称陀螺的三个主转动惯量为：<span class="tex-math">I_1=I_2\neq I_3</span>，其中质心到固定点的距离为 <span class="tex-math">l</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>写出选取三个欧拉角作为广义坐标时的刚体的哈密顿函数 <span class="tex-math">H(\varphi,\theta,\psi,P_{\varphi},P_{\theta},P_{\psi})</span>；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>通过哈密顿-雅可比方程求积分形式的哈密度主函数 <span class="tex-math">S(\varphi,\theta,\psi,t;C_1,C_2,C_3)</span>，其中 <span class="tex-math">C_1,C_2,C_3</span> 为运动积分。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>根据主函数 <span class="tex-math">S(\varphi,\theta,\psi,t;C_1,C_2,C_3)</span>，试导出刚体积分形式的运动方程。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>(a)</strong> 系统的拉格朗日量为： <span class="tex-math tex-display">\begin{equation*}
L=\frac{I_1}{2}\left(\dot{\theta}^2+\dot{\varphi}^2\sin^2\theta\right)^2+\frac{I_3}{2}\left(\dot{\psi}+\dot{\varphi}\cos\theta\right)^2-mgl\cos\theta \tag{20}
\end{equation*}</span> 广义动量为： <span class="tex-math tex-display">\begin{equation*}
\begin{aligned}
P_{\theta} &amp;= I_1\dot{\theta}\\
P_{\varphi} &amp;= (I_1\sin^2\theta+I_3\cos^2\theta)\dot{\varphi}+I_3\cos\theta\,\dot{\psi}\\
P_{\psi} &amp;= I_3(\dot{\psi}+\cos\theta\,\dot{\varphi})
\end{aligned} \tag{21}
\end{equation*}</span> 系统存在三个运动积分：<span class="tex-math">E,P_{\varphi},P_{\psi}</span>。<br />
通过勒让德变换，得到系统的哈密顿量： <span class="tex-math tex-display">\begin{equation*}
H=\frac{1}{2I_1}\left[\frac{(P_{\varphi}-P_{\psi}\cos\theta)^2}{\sin^2\theta}+P_{\theta}^2\right]+\frac{P_{\psi}^2}{2I_3}+mgl\cos\theta \tag{22}
\end{equation*}</span> 令： <span class="tex-math tex-display">\begin{equation*}
S=-Et+P_{\varphi}\varphi+P_{\psi}\psi+W_{\theta}(\theta) \tag{23}
\end{equation*}</span> 代入哈密顿-雅可比方程，得： <span class="tex-math tex-display">\begin{equation*}
E=\frac{1}{2I_1}\left[\frac{(P_{\varphi}-P_{\psi}\cos\theta)^2}{\sin^2\theta}+\left(\frac{\partial W_{\theta}}{\partial\theta}\right)^2\right]+\frac{P_{\psi}^2}{2I_3}+mgl\cos\theta \tag{24}
\end{equation*}</span> 求得： <span class="tex-math tex-display">\begin{equation*}
\frac{dW_{\theta}}{d\theta}=\pm\sqrt{2I_1\left(E-\frac{P_{\psi}^2}{2I_3}-mgl\cos\theta\right)-\frac{(P_{\varphi}-P_{\psi}\cos\theta)^2}{\sin^2\theta}}\equiv\pm\sqrt{\Delta(\theta;E,P_{\varphi},P_{\psi})} \tag{25}
\end{equation*}</span> 最终得到： <span class="tex-math tex-display">\begin{equation*}
S=-Et+P_{\varphi}\varphi+P_{\psi}\psi\pm\int^{\theta}\sqrt{\Delta(\theta';E,P_{\varphi},P_{\psi})}\,d\theta' \tag{26}
\end{equation*}</span> 由 <span class="tex-math">Q_{\alpha}=\frac{\partial S}{\partial P_{\alpha}}=\mathit{const.}</span>，<span class="tex-math">P_{\alpha}</span> 分别取 <span class="tex-math">(E,P_{\varphi},P_{\psi})</span>，得到如下的运动方程： <span class="tex-math tex-display">\begin{equation*}
\begin{aligned}
0 &amp;= \frac{\partial S}{\partial E}=-t\pm\int^{\theta}\frac{I_1}{\sqrt{\Delta(\theta';E,P_{\varphi},P_{\psi})}}d\theta'\\
0 &amp;= \frac{\partial S}{\partial P_{\varphi}}=-t\pm\int^{\theta}\frac{-\left(P_{\varphi}-P_{\psi}\cos\theta'\right)/\sin^2\theta'}{\sqrt{\Delta(\theta';E,P_{\varphi},P_{\psi})}}d\theta'\\
0 &amp;= \frac{\partial S}{\partial P_{\psi}}=-t\pm\int^{\theta}\frac{-\frac{I_1}{I_3}P_{\psi}+\frac{\left(P_{\varphi}-P_{\psi}\cos\theta'\right)}{\sin^2\theta'}\cos\theta'}{\sqrt{\Delta(\theta';E,P_{\varphi},P_{\psi})}}d\theta'
\end{aligned} \tag{27}
\end{equation*}</span></p>
<p><strong>(b)</strong>（原参考答案此处无内容）</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（25 分）讨论质量为 <span class="tex-math">m</span> 的人造卫星围绕地球（质量为 <span class="tex-math">M</span>）作束缚态轨道运动。假设地球非球对称质量分布所引起的引力势为高阶小量（一般作球谐函数展开），显然卫星的轨道近似为椭圆。设卫星的轨道半长轴为 <span class="tex-math">a</span>，引入无量纲化的卫星的角动量和 Runge-Lenz 矢量（偏心率矢量）： <span class="tex-math tex-display">\vec{j}=\frac{1}{\sqrt{GMa}}\vec{r}\times\vec{p},\qquad \vec{e}=\frac{1}{GM}\vec{p}\times(\vec{r}\times\vec{p})-\frac{\vec{r}}{r}</span> 试证明：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">[x_i,L_j]=\epsilon_{ijk}x_k</span>；<span class="tex-math">[p_i,L_j]=\epsilon_{ijk}p_k</span>；<span class="tex-math">[L_i,L_j]=\epsilon_{ijk}L_k</span>；其中 <span class="tex-math">\vec{L}=\vec{r}\times\vec{p}</span>；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">[j_i,j_j]=\frac{1}{\sqrt{GMa}}\epsilon_{ijk}j_k</span>；<span class="tex-math">[j_i,e_j]=\frac{1}{\sqrt{GMa}}\epsilon_{ijk}e_k</span>；<span class="tex-math">[e_i,e_j]=\frac{1}{\sqrt{GMa}}\epsilon_{ijk}j_k</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>方法一</strong></p>
<p><strong>(a)</strong> <span class="tex-math tex-display">\begin{equation*}
\begin{aligned}
&amp;[x_1,L_1]=[x_1,x_2p_3-x_3p_2]=0\\
&amp;[x_1,L_2]=[x_1,x_3p_1-x_1p_3]=[x_1,x_3p_1]=x_3\\
&amp;[x_1,L_3]=[x_1,x_1p_2-x_2p_1]=-[x_1,x_2p_1]=-x_2
\end{aligned} \tag{28}
\end{equation*}</span> 同理可证： <span class="tex-math tex-display">\begin{equation*}
\begin{aligned}
&amp;[x_2,L_1]=-x_3,\quad [x_2,L_2]=0,\quad [x_2,L_3]=x_1\\
&amp;[x_3,L_1]=x_2,\quad [x_3,L_2]=-x_1,\quad [x_3,L_3]=0
\end{aligned} \tag{29}
\end{equation*}</span> 即： <span class="tex-math tex-display">\begin{equation*}
[x_i,L_j]=\varepsilon_{ijk}x_k \tag{30}
\end{equation*}</span> <span class="tex-math tex-display">\begin{equation*}
\begin{aligned}
&amp;[p_1,L_1]=[p_1,x_2p_3-x_3p_2]=0\\
&amp;[p_1,L_2]=[p_1,x_3p_1-x_1p_3]=-p_3[p_1,x_1]=p_3\\
&amp;[p_1,L_3]=[p_1,x_1p_2-x_2p_1]=p_2[p_1,x_1]=-p_2
\end{aligned} \tag{31}
\end{equation*}</span> 同理可证： <span class="tex-math tex-display">\begin{equation*}
\begin{aligned}
&amp;[p_2,L_1]=-p_3,\quad [p_2,L_2]=0,\quad [p_2,L_3]=p_1\\
&amp;[p_3,L_1]=p_2,\quad [p_3,L_2]=-p_1,\quad [p_3,L_3]=0
\end{aligned} \tag{32}
\end{equation*}</span> 即： <span class="tex-math tex-display">\begin{equation*}
[p_i,L_j]=\varepsilon_{ijk}p_k \tag{33}
\end{equation*}</span> <span class="tex-math tex-display">\begin{equation*}
\begin{aligned}
[L_1,L_1]&amp;=[x_2p_3-x_3p_2,x_2p_3-x_3p_2]\\
&amp;=[x_2p_3,-x_3p_2]-[x_3p_2,x_2p_3]=0
\end{aligned} \tag{34}
\end{equation*}</span> <span class="tex-math tex-display">\begin{equation*}
\begin{aligned}
[L_1,L_2]&amp;=[x_2p_3-x_3p_2,x_3p_1-x_1p_3]\\
&amp;=[x_2p_3,x_3p_1]+[x_2p_3,-x_1p_3]+[-x_3p_2,x_3p_1]+[x_3p_2,x_1p_3]\\
&amp;=x_2p_1[p_3,x_3]+0+0+x_1p_2[x_3,p_3]\\
&amp;=-x_2p_1+x_1p_2=L_3
\end{aligned} \tag{35}
\end{equation*}</span> 同理可证： <span class="tex-math tex-display">\begin{equation*}
[L_1,L_3]=-L_2,\quad [L_2,L_3]=L_1 \tag{36}
\end{equation*}</span> 即： <span class="tex-math tex-display">\begin{equation*}
[L_i,L_j]=\varepsilon_{ijk}L_k \tag{37}
\end{equation*}</span></p>
<p><strong>(b)</strong> <span class="tex-math tex-display">\begin{align*}
[j_i,j_j] &amp;= \frac{1}{\sqrt{GMa}}\frac{1}{\sqrt{GMa}}[L_i,L_j]\\
&amp;= \frac{1}{\sqrt{GMa}}\cdot\frac{1}{\sqrt{GMa}}\varepsilon_{ijk}L_k\\
&amp;= \frac{1}{\sqrt{GMa}}\varepsilon_{ijk}j_k \tag{38}
\end{align*}</span> <span class="tex-math tex-display">\begin{equation*}
[j_1,e_1]=\frac{1}{\sqrt{GMa}}\left[L_1,\frac{1}{GM}(p_2L_3-p_3L_2)-\frac{x_1}{r}\right] \tag{39}
\end{equation*}</span> 先计算： <span class="tex-math tex-display">\begin{align*}
[L_1,p_2L_3-p_3L_2] &amp;= [L_1,p_2L_3]-[L_1,p_3L_2]\\
&amp;= [L_1,p_2]L_3+p_2[L_1,L_3]-[L_1,p_3]L_2-p_3[L_1,L_2]\\
&amp;= p_3L_3-p_2L_2+p_2L_2-p_3L_3=0 \tag{40}
\end{align*}</span> <span class="tex-math tex-display">\begin{equation*}
\left[L_1,\frac{x_1}{r}\right]=\frac{1}{r}[L_1,x_1]+x_1\left[L_1,\frac{1}{r}\right]=x_1\left[L_1,\frac{1}{r}\right] \tag{41}
\end{equation*}</span> <span class="tex-math tex-display">\begin{align*}
\left[L_1,\frac{1}{r}\right] &amp;= \frac{\partial}{\partial x_1}\left(\frac{1}{r}\right)[L_1,x_1]+\frac{\partial}{\partial x_2}\left(\frac{1}{r}\right)[L_1,x_2]+\frac{\partial}{\partial x_3}\left(\frac{1}{r}\right)[L_1,x_3]\\
&amp;= 0+\left(-\frac{1}{r^3}\right)x_2x_3+\left(-\frac{1}{r^3}\right)x_3(-x_2)=0 \tag{42}
\end{align*}</span> 同理可证： <span class="tex-math tex-display">\begin{equation*}
\left[L_2,\frac{1}{r}\right]=\left[L_3,\frac{1}{r}\right]=0 \tag{43}
\end{equation*}</span> 因此： <span class="tex-math tex-display">\begin{equation*}
[j_1,e_1]=0 \tag{44}
\end{equation*}</span> <span class="tex-math tex-display">\begin{equation*}
[j_1,e_2]=\frac{1}{\sqrt{GMa}}\left[L_1,\frac{1}{GM}(p_3L_1-p_1L_3)-\frac{x_2}{r}\right] \tag{45}
\end{equation*}</span> 先计算： <span class="tex-math tex-display">\begin{equation*}
[L_1,p_3L_1-p_1L_3]=[L_1,p_3]L_1-p_1[L_1,L_3]=-p_2L_1+p_1L_2=(\vec{p}\times\vec{L})_3 \tag{46}
\end{equation*}</span> <span class="tex-math tex-display">\begin{equation*}
\left[L_1,-\frac{x_2}{r}\right]=-x_2\left[L_1,\frac{1}{r}\right]+\frac{1}{r}[L_1,-x_2]=-\frac{x_3}{r} \tag{47}
\end{equation*}</span> 即： <span class="tex-math tex-display">\begin{equation*}
[j_1,e_2]=e_3 \tag{48}
\end{equation*}</span> 同理可证： <span class="tex-math tex-display">\begin{equation*}
[j_1,e_3]=-e_2,\quad [j_2,e_3]=e_1 \tag{49}
\end{equation*}</span> 即： <span class="tex-math tex-display">\begin{equation*}
[j_i,e_j]=\varepsilon_{ijk}e_k \tag{50}
\end{equation*}</span> <span class="tex-math tex-display">\begin{equation*}
[e_1,e_2]=\left[\frac{1}{GM}(p_2L_3-p_3L_2)-\frac{x_1}{r},\frac{1}{GM}(p_3L_1-p_1L_3)-\frac{x_2}{r}\right] \tag{51}
\end{equation*}</span> 先计算： <span class="tex-math tex-display">\begin{align*}
&amp;[p_2L_3-p_3L_2,p_3L_1-p_1L_3]\\
={}&amp;[p_2L_3,p_3L_1]-[p_2L_3,p_1L_3]-[p_3L_2,p_3L_1]+[p_3L_2,p_1L_3]\\
={}&amp;p_2[L_3,p_3L_1]+[p_2,p_3L_1]L_3-p_2[L_3,p_1L_3]-[p_2,p_1L_3]L_3\\
&amp;-p_3[L_2,p_3L_1]-[p_3,p_3L_1]L_2+p_3[L_2,p_1L_3]+[p_3,p_1L_3]L_2\\
={}&amp;p_2p_3L_2+(-p_3)p_3L_3-p_2^2L_3-p_1^2L_3\\
&amp;-p_3[L_2,p_3]L_1-p_3^2[L_2,L_1]-p_2p_3L_2+p_3[L_2,p_1]L_3+p_3p_1[L_2,L3]\\
={}&amp;p_2p_3L_2-p_3^2L_3-p_2^2L_3-p_1^2L_3\\
&amp;-p_1p_3L_1+p_3^2L_3-p_2p_3L_2+p_3(-p_3)L_3+p_1p_3L_1\\
={}&amp;-p^2L_3 \tag{52}
\end{align*}</span> 继续计算： <span class="tex-math tex-display">\begin{align*}
&amp;\left[p_2L_3-p_3L_2,\frac{x_2}{r}\right]\\
={}&amp;[p_2L_3-p_3L_2,x_2]\frac{1}{r}+\left[p_2L_3-p_3L_2,\frac{1}{r}\right]x_2\\
={}&amp;\{-L_3-p_2x_1\}\frac{1}{r}+\left\{L_3\left[p_2,\frac{1}{r}\right]-L_2\left[p_3,\frac{1}{r}\right]\right\}x_2\\
={}&amp;\{-L_3-x_1p_2\}\frac{1}{r}+\frac{1}{r^3}\{x_2L_3-x_3L_2\}x_2 \tag{53}
\end{align*}</span> <span class="tex-math tex-display">\begin{align*}
&amp;\left[\frac{x_1}{r},p_3L_1-p_1L_3\right]\\
={}&amp;\frac{1}{r}[x_1,p_3L_1-p_1L_3]+x_1\left[\frac{1}{r},p_3L_1-p_1L_3\right]\\
={}&amp;\frac{1}{r}\{-L_3+x_2p_1\}+x_1\left\{L_1\left[\frac{1}{r},p_3\right]-L_3\left[\frac{1}{r_1},p_1\right]\right\}\\
={}&amp;\frac{1}{r}\{-L_3+x_2p_1\}+x_1\frac{1}{r^3}\{-L_1x_3+L_3x_1\} \tag{54}
\end{align*}</span> 两式相加： <span class="tex-math tex-display">\begin{align*}
&amp;\frac{1}{r}\{-2L_3+p_1x_2-p_2x_1\}+\frac{1}{r^3}\left\{(x_1^2+x_2^2)L_3-x_1x_3L_1-x_2x_3L_2\right\}\\
={}&amp;\frac{1}{r}\{-3L_3\}+\frac{1}{r^3}\left\{(x_1^2+x_2^2)L_3-x_1x_3L_1-x_2x_3L_2\right\}\\
={}&amp;-\frac{2}{r}L_3-\frac{x_3}{r^3}\{x_3L_3+x_1L_1+x_2L_2\}\\
={}&amp;-\frac{2}{r}L_3-\frac{x_3}{r^3}\vec{r}\cdot\vec{L} \tag{55}
\end{align*}</span> 因此， <span class="tex-math tex-display">\begin{align*}
[e_1,e_2] &amp;= \frac{1}{(GM)^2}\left(-p^2L_3\right)+\frac{1}{GM}\left\{\frac{2}{r}L_3+\frac{x_3}{r^3}\vec{r}\cdot\vec{L}\right\}\\
&amp;= \frac{L_3}{(GM)^2}\left(-p^2+\frac{2GM}{r}\right)+\frac{1}{GM}\cdot\frac{x_3}{r^3}(\vec{r}\cdot\vec{L})\\
&amp;= \frac{L_3}{(GM)^2}(-2E)+\frac{1}{GM}\frac{x_3}{r^3}(\vec{r}\cdot\vec{L}) \tag{56}
\end{align*}</span> 利用： <span class="tex-math tex-display">\begin{equation*}
E=-\frac{GM}{2a},\quad \vec{r}\cdot\vec{L}=0 \tag{57}
\end{equation*}</span> 可得： <span class="tex-math tex-display">\begin{equation*}
[e_1,e_2]=\frac{L_3}{GMa}=\frac{1}{\sqrt{GMa}}j_3 \tag{58}
\end{equation*}</span> 同理可证： <span class="tex-math tex-display">\begin{equation*}
[e_1,e_3]=-\frac{1}{\sqrt{GMa}}j_2,\quad [e_2,e_3]=\frac{1}{\sqrt{GMa}}j_1 \tag{59}
\end{equation*}</span> 即： <span class="tex-math tex-display">\begin{equation*}
[e_i,e_j]=\frac{1}{\sqrt{GMa}}\varepsilon_{ijk}j_k \tag{60}
\end{equation*}</span></p>
<p><strong>方法二</strong></p>
<p><strong>(a)</strong> <span class="tex-math tex-display">\begin{equation*}
\begin{aligned}
[x_i,L_j]&amp;=[x_i,\varepsilon_{jlm}x_lp_m]\\
&amp;=\frac{\partial}{\partial p_i}[\varepsilon_{jlm}x_lp_m]\\
&amp;=\varepsilon_{jlm}x_l\delta_{im}\\
&amp;=\varepsilon_{jli}x_l=\varepsilon_{ijl}x_l
\end{aligned} \tag{61}
\end{equation*}</span> <span class="tex-math tex-display">\begin{equation*}
\begin{aligned}
[p_i,L_i]&amp;=-\frac{\partial}{\partial x_i}L_j=-\frac{\partial}{\partial x_i}\varepsilon_{jlm}x_lp_m\\
&amp;=-\varepsilon_{jlm}p_m\delta_{il}\\
&amp;=-\varepsilon_{jim}p_m=\varepsilon_{ijm}p_m
\end{aligned} \tag{62}
\end{equation*}</span> <span class="tex-math tex-display">\begin{equation*}
\begin{aligned}
[L_i,L_j]&amp;=[\varepsilon_{ilm}x_lp_m,L_j]=\varepsilon_{ilm}x_l[p_m,L_j]+\varepsilon_{ilm}[x_l,L_j]p_m\\
&amp;=\varepsilon_{ilm}\varepsilon_{mjn}x_lp_n+\varepsilon_{ilm}\varepsilon_{ljn}x_np_m\\
&amp;=\varepsilon_{ilm}\varepsilon_{mjn}x_lp_n+\varepsilon_{imn}\varepsilon_{mjl}x_lp_n\\
&amp;=(\varepsilon_{mil}\varepsilon_{mjn}+\varepsilon_{mni}\varepsilon_{mjl})x_lp_n\\
&amp;=(\delta_{ij}\delta_{ln}-\delta_{in}\delta_{lj}+\delta_{nj}\delta_{il}-\delta_{nl}\delta_{ij})x_lp_n\\
&amp;=(\delta_{il}\delta_{nj}-\delta_{in}\delta_{lj})x_lp_n\\
&amp;=\varepsilon_{ijk}\varepsilon_{lnk}x_lp_n\\
&amp;=\varepsilon_{ijk}L_k
\end{aligned} \tag{63}
\end{equation*}</span></p>
<p><strong>(b)</strong> <span class="tex-math tex-display">\begin{align*}
[j_i,j_j] &amp;= \frac{1}{\sqrt{GMa}}\frac{1}{\sqrt{GMa}}[L_i,L_j]\\
&amp;= \frac{1}{\sqrt{GMa}}\cdot\frac{1}{\sqrt{GMa}}\varepsilon_{ijk}L_k\\
&amp;= \frac{1}{\sqrt{GMa}}\varepsilon_{ijk}j_k \tag{64}
\end{align*}</span> <span class="tex-math tex-display">\begin{equation*}
\begin{aligned}
[j_i,e_j]&amp;=\frac{1}{\sqrt{GMa}}\left[L_i,\frac{1}{GM}\varepsilon_{jlm}p_lL_m-\frac{x_j}{r}\right]\\
&amp;=\frac{1}{\sqrt{GMa}}\frac{1}{GM}[L_i,\varepsilon_{jlm}p_lL_m]-\frac{1}{\sqrt{Gma}}\left[L_i,\frac{x_j}{r}\right]
\end{aligned} \tag{65}
\end{equation*}</span> 分别计算第一项： <span class="tex-math tex-display">\begin{equation*}
\begin{aligned}
[L_i,\varepsilon_{jlm}p_lL_m]&amp;=\varepsilon_{jlm}[L_i,p_l]L_m+\varepsilon_{jlm}p_l[L_i,L_m]\\
&amp;=\varepsilon_{jlm}\varepsilon_{iln}p_nL_m+\varepsilon_{jlm}\varepsilon_{imn}p_lL_n\\
&amp;=(\varepsilon_{jmn}\varepsilon_{iml}+\varepsilon_{jlm}\varepsilon_{imn})p_kL_n\\
&amp;=(\delta_{ji}\delta_{nl}-\delta_{jl}\delta_{ni}+\delta_{jn}\delta_{li}-\delta_{ji}\delta_{ln})p_lL_n\\
&amp;=(\delta_{jn}\delta_{li}-\delta_{jl}\delta_{ni})p_lL_n\\
&amp;=\varepsilon_{ijk}\varepsilon_{kln}p_lL_n=\varepsilon_{ijk}(\vec{p}\times\vec{L})_k
\end{aligned} \tag{66}
\end{equation*}</span> 第二项： <span class="tex-math tex-display">\begin{equation*}
\begin{aligned}
&amp;\left[L_i,\tfrac{x_i}{r}\right]=\tfrac{1}{r}[L_i,x_j]+x_j\left[L_i,\tfrac{1}{r}\right]\\
&amp;=\tfrac{1}{r}\varepsilon_{ijk}x_k+x_j\left(-\tfrac{\partial L_i}{\partial p_k}\right)\left(\tfrac{\partial}{\partial x^k}\tfrac{1}{r}\right)\\
&amp;=\varepsilon_{ijk}\tfrac{x_k}{r}+x_j\cdot\tfrac{1}{r^3}\cdot x_k\tfrac{\partial L_i}{\partial p_k}\\
&amp;=\varepsilon_{ijk}\tfrac{x_k}{r}+x_j\tfrac{1}{r^3}\cdot x_k[x_k,L_i]\\
&amp;=\varepsilon_{ijk}\tfrac{x_k}{r}+x_j\cdot\tfrac{1}{r^3}\varepsilon_{ilk}x_lx_k\\
&amp;=\varepsilon_{ijk}\tfrac{x_k}{r}
\end{aligned} \tag{67}
\end{equation*}</span> 因此， <span class="tex-math tex-display">\begin{align*}
[j_i,e_j] &amp;= \frac{1}{\sqrt{GMa}}\frac{1}{GM}[L_i,\varepsilon_{jlm}p_lL_m]-\frac{1}{\sqrt{Gma}}\left[L_i,\frac{x_j}{r}\right]\\
&amp;= \frac{1}{\sqrt{GMa}}\left(\frac{1}{GM}\varepsilon_{ijk}(\vec{p}\times\vec{L})_k-\varepsilon_{ijk}\frac{x_k}{r}\right)\\
&amp;= \varepsilon_{ijk}e_k \tag{68}
\end{align*}</span></p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（20 分）如图所示，质量为 <span class="tex-math">m</span>，半径为 <span class="tex-math">r</span> 的匀质圆盘竖直放置于水平面上，圆盘中心 B 通过长为 <span class="tex-math">l</span> 并垂直于盘面的轻杆光滑连接到固定点 A，A 点高出水平面的距离也为 <span class="tex-math">r</span>，这样 AB 始终平行于水平面，盘面始终保持竖直。当圆盘在水平面上作无滑动滚动时，其中心 B 绕着 A 点作圆周运动。如果圆盘中心 B 围绕 A 点以大小为 <span class="tex-math">\omega_0</span> 的角速度作匀速圆周运动，求圆盘对水平面施加的力（只需求出力的大小即可）。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/theoretical-mechanics/2019-fall-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> 先建立坐标系。在某时刻实验室坐标系与随体惯性系重合。选 <span class="tex-math">A</span> 为坐标原点，<span class="tex-math">\vec{AB}</span> 轴为 <span class="tex-math">z</span> 轴，<span class="tex-math">y</span> 轴垂直向上，<span class="tex-math">A-xyz</span> 形成右手坐标系。<br />
根据无滑滚动条件，考虑 <span class="tex-math">B</span> 点的速度，得到自转角速度 <span class="tex-math">\omega</span> 为： <span class="tex-math tex-display">\begin{equation*}
\omega_0l=\omega r\Rightarrow\omega=\frac{l}{r}\omega_0 \tag{69}
\end{equation*}</span> 刚体的三个惯量主轴分别为： <span class="tex-math tex-display">\begin{equation*}
I_3=\frac{1}{2}mr^2,\quad I_1=I_2=\frac{1}{4}mr^2+ml^2 \tag{70}
\end{equation*}</span> 刚体的角速度的角加速度分别为： <span class="tex-math tex-display">\begin{equation*}
\omega_1=0,\quad \omega_2=\omega_0,\quad \omega_3=-\omega=-\frac{l}{r}\omega_0 \tag{71}
\end{equation*}</span></p>
<p><strong>方法一：在实验室坐标系中讨论</strong> <span class="tex-math tex-display">\begin{equation*}
\vec{N}=\frac{d\vec{L}}{dt}=\frac{d}{dt}\left[I_2\omega_2\vec{e}_{y'}+I_3\omega_3\vec{e}_{z'}\right]=I_3\omega_3\frac{d}{dt}\vec{e}_{z'}=I_3\omega_3\omega_2\vec{e}_{x'}=-\frac{1}{2}mrl\omega_0^2\vec{e}_{x'} \tag{72}
\end{equation*}</span> 由 <span class="tex-math">N_1=-F_2l-rF_3,\quad F_2=N-mg,\quad F_3=0</span>，得： <span class="tex-math tex-display">\begin{equation*}
N=\frac{1}{2}mr\omega_0^2+mg \tag{73}
\end{equation*}</span></p>
<p><strong>方法二：在随动惯性系中讨论</strong> <span class="tex-math tex-display">\begin{equation*}
\dot{\omega}_1=\omega_2\omega_3,\quad \dot{\omega}_2=\dot{\omega}_3=0 \tag{74}
\end{equation*}</span> 代入欧拉方程： <span class="tex-math tex-display">\begin{align*}
N_1 &amp;= I_1\dot{\omega}_1-(I_2-I_3)\omega_2\omega_3=I_3\omega_2\omega_3=-\frac{1}{2}mrl\omega_0^2 \qquad\text{(75)}\\
N_2 &amp;= N_3=0 \qquad\text{(76)}
\end{align*}</span> 由 <span class="tex-math">N_1=-F_2l-rF_3,\quad F_2=N-mg,\quad F_3=0</span>，得： <span class="tex-math tex-display">\begin{equation*}
N=\frac{1}{2}mr\omega_0^2+mg \tag{77}
\end{equation*}</span></p>
</dd>
</dl>
</div>

## 附录：可能用到的公式

<div class="exam-body" v-pre>
<p>欧拉-拉格朗日方程：<span class="tex-math">\dfrac{d}{dt}\left(\dfrac{\partial L}{\partial\dot{q}_{\alpha}}\right)-\dfrac{\partial L}{\partial q_{\alpha}}=0</span>；哈密顿正则方程：<span class="tex-math">\dot{q}_{\alpha}=\dfrac{\partial H}{\partial p_{\alpha}},\ \dot{p}_{\alpha}=-\dfrac{\partial H}{\partial q_{\alpha}}</span></p>
<p>泊松括号的定义：<span class="tex-math">[f(q_{\alpha},p_{\alpha};t),g(q_{\alpha},p_{\alpha};t)]\equiv\sum_{\alpha}\left(\dfrac{\partial f}{\partial q_{\alpha}}\dfrac{\partial g}{\partial p_{\alpha}}-\dfrac{\partial f}{\partial p_{\alpha}}\dfrac{\partial g}{\partial q_{\alpha}}\right)</span></p>
<p>总角度速度 <span class="tex-math">\vec{\omega}</span> 在本体坐标系（随动惯性系）中的分量： <span class="tex-math tex-display">\omega_x=\dot{\varphi}\sin\theta\sin\psi+\dot{\theta}\cos\psi;\quad \omega_y=\dot{\varphi}\sin\theta\cos\psi-\dot{\theta}\sin\psi;\quad \omega_z=\dot{\varphi}\cos\theta+\dot{\psi}</span> 刚体运动的欧拉方程： <span class="tex-math tex-display">I_1\dot{\omega}_1-(I_2-I_3)\omega_2\omega_3=N_1,\quad I_2\dot{\omega}_2-(I_3-I_1)\omega_3\omega_1=N_2,\quad I_3\dot{\omega}_3-(I_1-I_2)\omega_1\omega_2=N_3</span> 正则变换（第一类母函数）： <span class="tex-math tex-display">dF_1(q,Q,t)=p\,dq-P\,dQ+\frac{\partial F_1}{\partial t}dt</span> 哈密顿-雅克比方程：<span class="tex-math">\dfrac{\partial}{\partial t}S(q_{\alpha},t)+H\left(q_{\alpha},\dfrac{\partial S}{\partial q_{\alpha}},t\right)=0</span> <span class="tex-math tex-display">S=-Et+W(q_{\alpha})+A,\quad H\left(q_{\alpha},\frac{\partial W}{\partial q_{\alpha}}\right)=E</span> 在笛卡尔坐标系 <span class="tex-math">(x,y,z)</span>，柱坐标系 <span class="tex-math">(r,\phi,z)</span> 以及球坐标系 <span class="tex-math">(r,\theta,\phi)</span> 中两点之间的距离分别为： <span class="tex-math tex-display">ds^2=dx^2+dy^2+dx^2=dr^2+r^2d\phi^2+dz^2=dr^2+r^2d\theta^2+r^2\sin^2\theta\,d\phi^2</span></p>
</div>
