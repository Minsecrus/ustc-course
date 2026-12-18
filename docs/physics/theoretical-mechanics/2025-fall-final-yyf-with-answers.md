---
title: "2025 年秋季学期理论力学期末试卷（袁业飞班）及参考解答"
---

# 2025 年秋季学期理论力学期末试卷（袁业飞班）及参考解答

<div class="exam-links">

阅读：[试题](/physics/theoretical-mechanics/2025-fall-final-yyf) / [答案](/physics/theoretical-mechanics/2025-fall-final-yyf-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/pdf/2025-fall-final-yyf-with-answers.pdf) · [⬇️ 下载 PDF（117 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/theoretical-mechanics/pdf/2025-fall-final-yyf-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/latex/2025-fall-final-yyf/2025-fall-final-yyf.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/2025-fall-final-yyf.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>拉格朗日力学（25 分）。讨论二维的弹簧振子的运动，即质量为 <span class="tex-math">m</span> 的粒子在如下的势场中运动：<span class="tex-math">V(x,y)=\frac12k\left(x^2+y^2\right)</span>，其中 <span class="tex-math">k</span> 为常数。已选力心为坐标原点，并选笛卡尔坐标 <span class="tex-math">x,y</span> 为广义坐标。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>写出系统的拉格朗日量，并根据欧拉-拉格朗日方程推导出粒子的动力学方程；</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>证明在一般情况下，粒子的运动轨道为椭圆；</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>在什么情况下轨道退化为直线？</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>二维谐振子的拉格朗日量为：<span style="color: red"><span class="tex-math">\cdots\cdots 5'</span></span> <span class="tex-math tex-display">\begin{equation}
L=\frac12m\left(\dot x^2+\dot y^2\right)-\frac12k\left(x^2+y^2\right)
\end{equation}</span> 代入欧拉-拉格朗日方程，得到：<span style="color: red"><span class="tex-math">\cdots\cdots 5'</span></span> <span class="tex-math tex-display">\begin{align}
m\ddot x&amp;=-kx,\\
m\ddot y&amp;=-ky.
\end{align}</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>谐振子的解为：<span style="color: red"><span class="tex-math">\cdots\cdots 5'</span></span> <span class="tex-math tex-display">\begin{align}
x&amp;=a\cos\omega t,\\
y&amp;=b\cos(\omega t+\alpha)
\end{align}</span> 其中 <span class="tex-math">\alpha</span> 为 <span class="tex-math">x,y</span> 方向振动的位相差。</p>
<p>利用和差化积公式，消去含时间 <span class="tex-math">t</span> 的项，得到：<span style="color: red"><span class="tex-math">\cdots\cdots 5'</span></span> <span class="tex-math tex-display">\begin{align}
\cos\alpha&amp;=\cos(\omega t+\alpha)\cos\omega t+\sin(\omega t+\alpha)\sin(\omega t)\\
&amp;=\frac{xy}{ab}+\sqrt{(1-x^2/a^2)(1-y^2/b^2)}
\end{align}</span> 整理得到： <span class="tex-math tex-display">\begin{equation}
\frac{1}{a^2\sin^2\alpha}x^2-2\frac{\cos\alpha}{ab\sin^2\alpha}xy+\frac{1}{b^2\sin^2\alpha}y^2=1
\end{equation}</span> 容易检验方程的左边是正定的： <span class="tex-math tex-display">\begin{equation}
\frac{1}{a^2b^2\sin^4\alpha}-\frac{\cos^2\alpha}{a^2b^2\sin^2\alpha}=\frac{1}{a^2b^2\sin^2\alpha}&gt;0
\end{equation}</span> 因此这是一个椭圆方程, 中心为坐标的原点。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>根据方程（4）和（5）易知，当 <span class="tex-math">\alpha=0,\pi</span> 时，轨道退化为直线：<span style="color: red"><span class="tex-math">\cdots\cdots 5'</span></span> <span class="tex-math tex-display">\begin{equation}
y=\pm\frac{b}{a}x
\end{equation}</span></p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>哈密顿力学（25 分）。考察一个质量为 <span class="tex-math">m</span>、电荷量为 <span class="tex-math">q</span> 的粒子，在三维空间中运动。空间中存在均匀磁场 <span class="tex-math">\vec B=B\hat z</span> 和均匀电场 <span class="tex-math">\vec E=E\hat x</span>（交叉场）。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>选取规范 <span class="tex-math">\vec A=(0,Bx,0)</span> 和标量势 <span class="tex-math">\phi=-Ex</span>，写出系统的拉格朗日量 <span class="tex-math">L</span> 和哈密顿量 <span class="tex-math">H(x,y,z,p_x,p_y,p_z)</span>。 （6 分）</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>利用哈密顿正则方程求解 <span class="tex-math">p_y(t)</span> 和 <span class="tex-math">p_z(t)</span>，并说明这两个动量分量是否守恒。若守恒，指出对应的循环坐标。 （6 分）</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>引入新的坐标变量 <span class="tex-math">x'=x-\frac{mcE}{qB^2}</span>（坐标平移），写出变换后的哈密顿量，并说明该系统在 <span class="tex-math">x-y</span> 平面内的运动可以等效为一个在移动中心做圆周运动（回旋运动）的粒子。 （8 分）</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>带电粒子的拉氏量为：<span style="color: red"><span class="tex-math">\cdots\cdots 2'</span></span> <span class="tex-math tex-display">L=\frac12m(\dot x^2+\dot y^2+\dot z^2)+\frac{qB}{c}x\dot y+qEx</span> 广义动量：<span style="color: red"><span class="tex-math">\cdots\cdots 3'</span></span> <span class="tex-math tex-display">\begin{gather*}
p_x=\frac{\partial L}{\partial\dot x}=m\dot x\\
p_y=\frac{\partial L}{\partial\dot y}=m\dot y+\frac{qB}{c}x\\
p_z=m\dot z
\end{gather*}</span> 哈密顿量：<span style="color: red"><span class="tex-math">\cdots\cdots 5'</span></span> <span class="tex-math tex-display">\begin{align}
H&amp;=p_x\dot x+p_y\dot y+p_z\dot z-L\\
&amp;=\frac{p_x^2+\left(p_y-\frac{qB}{c}x\right)^2+p_z^2}{2m}-qEx
\end{align}</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>显眼，<span class="tex-math">y,z</span> 为循环坐标，相应的守恒量为：<span class="tex-math">p_y,p_z</span>。<span style="color: red"><span class="tex-math">\cdots\cdots 6'</span></span></p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>根据哈密顿正则方程，得到 <span class="tex-math">x</span> 方向的运动方程为：<span style="color: red"><span class="tex-math">\cdots\cdots 5'</span></span> <span class="tex-math tex-display">\begin{equation}
\dot p_x=-\frac{\partial H}{\partial x}=\frac{p_y}{m}-\frac{q^2B^2}{mc^2}x+qE
\end{equation}</span> 即： <span class="tex-math tex-display">\begin{equation}
\ddot x=\frac1m\left(\frac{p_y}{m}+qE\right)-\omega_B^2x\equiv-\omega_B^2(x-x_c)
\end{equation}</span> 其中 <span class="tex-math">\omega_B=qB/mc</span> 为回旋频率，以及： <span class="tex-math tex-display">\begin{equation}
x_c\equiv\frac{p_yc}{qB}+\frac{mc^2E}{qB^2}
\end{equation}</span> 解得：<span style="color: red"><span class="tex-math">\cdots\cdots 2'</span></span> <span class="tex-math tex-display">\begin{equation}
x(t)=x_c+A\cos(\omega_Bt+\phi)
\end{equation}</span> 代入 <span class="tex-math">y</span> 方向的运动方程，得到： <span class="tex-math tex-display">\begin{equation}
\dot y=\frac{p_y}{m}-\omega_Bx(t)=\frac{p_y}{m}-\omega_B(x_c+A\cos(\omega_Bt+\phi))
\end{equation}</span> 直接积分，得到：<span style="color: red"><span class="tex-math">\cdots\cdots 2'</span></span> <span class="tex-math tex-display">\begin{equation}
y(t)=-\frac{cE}{B}t-A\sin(\omega_Bt+\phi)+y_0
\end{equation}</span></p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>考虑一个质量为 <span class="tex-math">m</span> 的粒子在磁单极子产生的磁场中运动。磁场由矢量势 <span class="tex-math">\vec A</span> 描述，磁场强度为 <span class="tex-math">\vec B=\frac{g}{r^2}\hat r</span>（<span class="tex-math">g</span> 为磁荷强度）。根据最小耦合原理，粒子的哈密顿量为 <span class="tex-math">H=\frac{1}{2m}(\vec p-\frac ec\vec A)^2</span>。已知在该系统中，机械角动量 <span class="tex-math">\vec L_{\mathrm{mech}}=\vec r\times m\vec v</span> 不守恒。定义广义角动量（Poincaré 矢量）为： <span class="tex-math tex-display">\vec J=\vec r\times\left(\vec p-\frac ec\vec A\right)-\frac{eg}{c}\hat r</span></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>计算基本泊松括号 <span class="tex-math">[x_i,p_j]</span> 和 <span class="tex-math">[p_i,p_j]</span>；</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>通过泊松括号证明 <span class="tex-math">\vec J</span> 是守恒量；</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>计算得到 <span class="tex-math">\vec J</span> 的分量之间的对易关系。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>根据基本泊松括号的定义：<span style="color: red"><span class="tex-math">\cdots\cdots 2'</span></span> <span class="tex-math tex-display">\begin{equation}
[x_i,p_j]=\sum_{k=1}^{3}\left(\frac{\partial x_i}{\partial x_k}\frac{\partial p_j}{\partial p_k}-\frac{\partial p_j}{\partial x_k}\frac{\partial x_j}{\partial p_k}\right)=\sum_k\delta_{ik}\delta_{jk}=\delta_{ij}
\end{equation}</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>注意到，广义角动量不显含 <span class="tex-math">t</span>，所以只需证明 <span class="tex-math">[J,H]=0</span>。即： <span class="tex-math tex-display">\begin{equation}
\frac{df}{dt}=[f,H]=0\quad\textcolor{#c00}{{\cdots\cdots 2'}}
\end{equation}</span> 记动理动量 (Kinetic Momentum) <span class="tex-math">\bm\pi=m\bm v=\bm p-\frac ec\bm A</span>，所以哈密顿量和广义角动量分量可写为： <span class="tex-math tex-display">H=\sum_l\frac{1}{2m}\pi_l\pi_l,\quad J_i=\epsilon_{ijk}x_j\pi_k-\frac{eg}{c}\frac{x_i}{r}</span> 首先计算 <span class="tex-math">\pi</span> 的对易关系：<span style="color: red"><span class="tex-math">\cdots\cdots 2'</span></span> <span class="tex-math tex-display">\begin{align*}
[\pi_i,\pi_j]&amp;=\left[p_i-\frac ecA_i,p_j-\frac ecA_j\right]\\
&amp;=-\frac ec[p_i,A_j]-\frac ec[A_i,p_j]\\
&amp;=\frac ec\left(\frac{\partial A_j}{\partial x_i}-\frac{\partial A_i}{\partial x_j}\right)=\frac ec\epsilon_{ijk}B_k=\frac{eg}{c}\epsilon_{ijk}\frac{x_k}{r^3}
\end{align*}</span> 同时有 <span class="tex-math">[x_i,\pi_j]=[x_i,p_j]=\delta_{ij}</span>。<span style="color: red"><span class="tex-math">\cdots\cdots 1'</span></span></p>
<p>计算 <span class="tex-math">[J_i,H]</span>：<span style="color: red"><span class="tex-math">\cdots\cdots 5'</span></span> <span class="tex-math tex-display">[J_i,H]=\frac{1}{2m}\left[\epsilon_{ijk}x_j\pi_k-\frac{eg}{c}\frac{x_i}{r},\pi_l\pi_l\right]=\frac{\pi_l}{m}\left[\epsilon_{ijk}x_j\pi_k-\frac{eg}{c}\frac{x_i}{r},\pi_l\right]</span> 上式右侧第一项展开： <span class="tex-math tex-display">[\epsilon_{ijk}x_j\pi_k,\pi_l]=\epsilon_{ijk}(x_j[\pi_k,\pi_l]+[x_j,\pi_l]\pi_k)</span> 代入 <span class="tex-math">[\pi_k,\pi_l]=\frac{eg}{c}\epsilon_{klm}\frac{x_m}{r^3}</span> 并利用 <span class="tex-math">\epsilon_{ijk}\epsilon_{klm}=\delta_{il}\delta_{jm}-\delta_{im}\delta_{jl}</span> 化简可得： <span class="tex-math tex-display">[\epsilon_{ijk}x_j\pi_k,\pi_l]=\frac{eg}{cr^3}(r^2\delta_{il}-x_ix_l)+\epsilon_{ilk}\pi_k</span> 右侧第二项展开： <span class="tex-math tex-display">\left[\frac{x_i}{r},\pi_l\right]=\frac{\partial}{\partial x_l}\left(\frac{x_i}{r}\right)=\frac{\partial}{\partial x_l}(x_i(x_kx_k)^{-1/2})=\frac{\delta_{il}}{r}-\frac{x_ix_l}{r^3}</span> 综合上述结果： <span class="tex-math tex-display">\begin{align*}
[J_i,H]&amp;=\frac{\pi_l}{m}\left[\left(\frac{eg}{cr^3}(r^2\delta_{il}-x_ix_l)+\epsilon_{ilk}\pi_k\right)-\frac{eg}{c}\left(\frac{\delta_{il}}{r}-\frac{x_ix_l}{r^3}\right)\right]\\
&amp;=\frac{eg}{mcr^3}\epsilon_{ilk}\pi_l\pi_k=0
\end{align*}</span> 因为 <span class="tex-math">\epsilon_{ilk}</span> 是反对称的，而 <span class="tex-math">\pi_l\pi_k</span> 是对称的，故缩并为 0。得证。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>直接计算 <span class="tex-math">[J_i,J_j]</span>：<span style="color: red"><span class="tex-math">\cdots\cdots 8'</span></span> <span class="tex-math tex-display">[J_i,J_j]=\left[\epsilon_{iab}x_a\pi_b-\frac{eg}{c}\frac{x_i}{r},\epsilon_{jcd}x_c\pi_d-\frac{eg}{c}\frac{x_j}{r}\right]</span> 展开为四项。</p>
<p><strong>第一项：</strong><span class="tex-math">\epsilon_{iab}\epsilon_{jcd}[x_a\pi_b,x_c\pi_d]</span> <span class="tex-math tex-display">[x_a\pi_b,x_c\pi_d]=x_a[\pi_b,x_c]\pi_d+x_ax_c[\pi_b,\pi_d]+[x_a,x_c]\pi_d\pi_b+x_c[x_a,\pi_d]\pi_b</span> 记 <span class="tex-math">L_i=\epsilon_{iab}x_a\pi_b</span> 为运动角动量，注意到 <span class="tex-math">[\pi_a,\pi_b]\neq0</span> 将引入新的不属于原本角动量对易关系的项，整理得： <span class="tex-math tex-display">[L_i,L_j]=\epsilon_{ijk}L_k+\epsilon_{iab}\epsilon_{jcd}x_ax_c[\pi_b,\pi_d]=\epsilon_{ijk}L_k+\frac{eg}{c}\epsilon_{ijk}\frac{x_k}{r}</span> <strong>第二项和第三项（交叉项）：</strong> <span class="tex-math tex-display">\left[L_i,\frac{x_j}{r}\right]=\epsilon_{iab}x_a\left[\pi_b,\frac{x_j}{r}\right]=\epsilon_{iab}x_a\left(\frac{\delta_{bj}}{r}-\frac{x_bx_j}{r^3}\right)=\frac1r\epsilon_{ijk}x_k</span> 同理： <span class="tex-math tex-display">\left[\frac{x_i}{r},L_j\right]=-\left[L_j,\frac{x_i}{r}\right]=-\frac1r\epsilon_{jki}x_k=\frac1r\epsilon_{ijk}x_k</span> 注意前面的系数符号，此处需仔细处理。在 <span class="tex-math">[J_i,J_j]</span> 中，这两项对应为 <span class="tex-math">-[L_i,\frac{eg}{c}\frac{x_j}{r}]-[\frac{eg}{c}\frac{x_i}{r},L_j]</span>。</p>
<p><strong>第四项：</strong> <span class="tex-math tex-display">\left[\frac{x_i}{r},\frac{x_j}{r}\right]=0</span> (因为坐标之间互相对易)。</p>
<p><strong>综合所有项：</strong> <span class="tex-math tex-display">\begin{align*}
[J_i,J_j]&amp;=[L_i,L_j]-\frac{eg}{c}\left[L_i,\frac{x_j}{r}\right]-\frac{eg}{c}\left[\frac{x_i}{r},L_j\right]+0\\
&amp;=\left(\epsilon_{ijk}L_k+\frac{eg}{c}\epsilon_{ijk}\frac{x_k}{r}\right)-\frac{eg}{c}\left(\frac1r\epsilon_{ijk}x_k\right)-\frac{eg}{c}\left(\frac1r\epsilon_{ijk}x_k\right)\\
&amp;=\epsilon_{ijk}L_k-\frac{eg}{c}\epsilon_{ijk}\frac{x_k}{r}\\
&amp;=\epsilon_{ijk}\left(L_k-\frac{eg}{c}\frac{x_k}{r}\right)\\
&amp;=\epsilon_{ijk}J_k
\end{align*}</span> 证毕，<span class="tex-math">\vec J</span> 的分量满足标准的角动量代数关系。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>谐振子的哈密顿量为：<span class="tex-math">H=\frac12\left(p^2\omega^2q^2\right)</span>，如果我们选第一类生成函数（或称母函数）为：<span class="tex-math">F_1(q,Q)=\frac12\omega q^2\cot(2\pi Q)</span>。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>写出与母函数 <span class="tex-math">F_1</span> 对应的正则变换；</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>写出新的哈密顿量 <span class="tex-math">K(Q,P)</span>；</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>根据新的哈密顿量以及相应的正则方程，写出谐振子的解：<span class="tex-math">q(t),p(t)</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>根据 <span class="tex-math tex-display">\begin{equation}
p\,\mathrm dq-P\,\mathrm dQ+(K-H)\mathrm dt=\mathrm dF_1
\end{equation}</span> 得到：<span style="color: red"><span class="tex-math">\cdots\cdots 2'</span></span> <span class="tex-math tex-display">\begin{align}
p&amp;=\frac{\partial F_1}{\partial q}=\omega q\cot(2\pi Q)\\
P&amp;=-\frac{\partial F_1}{\partial Q}=\pi\omega q^2\csc^2(2\pi Q)
\end{align}</span> 因此得到相应的正则变换为：<span style="color: red"><span class="tex-math">\cdots\cdots 2'</span></span> <span class="tex-math tex-display">\begin{align}
q&amp;=\sqrt{\frac{P}{\pi\omega}}\sin(2\pi Q)\\
q&amp;=\omega\sqrt{\frac{P}{\pi\omega}}\cos(2\pi Q)
\end{align}</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>新的哈密顿函数为：<span style="color: red"><span class="tex-math">\cdots\cdots 2'</span></span> <span class="tex-math tex-display">\begin{equation}
K=H+\frac{\partial F_1}{\partial t}=\frac{\omega}{2\pi}P
\end{equation}</span></p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>根据正则方程有： <span class="tex-math tex-display">\begin{align}
\dot Q&amp;=\frac{\partial H}{\partial P}=\frac{\omega}{2\pi}\\
\dot P&amp;=-\frac{\partial H}{\partial Q}=0
\end{align}</span> 因此有：<span style="color: red"><span class="tex-math">\cdots\cdots 2'</span></span> <span class="tex-math tex-display">\begin{equation}
Q(t)=\frac{\omega}{2\pi}\left(t-t_0\right),\quad P(t)=P_0=cont
\end{equation}</span> 最终有：<span style="color: red"><span class="tex-math">\cdots\cdots 2'</span></span> <span class="tex-math tex-display">\begin{align}
q(t)&amp;=\sqrt{\frac{P_0}{\pi\omega}}\sin\omega\left(t-t_0\right)\\
p(t)&amp;=\omega\sqrt{\frac{f_0}{\pi\omega}}\cos\omega\left(t-t_0\right)
\end{align}</span></p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>质量为 <span class="tex-math">m</span> 的拉格朗日陀螺，即重力场中绕定点转动的对称陀螺的三个主转动惯量为：<span class="tex-math">I_1=I_2\neq I_3</span>，其中质心到固定点的距离为 <span class="tex-math">l</span>。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>选取三个欧拉角（<span class="tex-math">\phi,\theta,\psi</span>）作为广义坐标，写出刚体的哈密顿函数 <span class="tex-math">H(\phi,\theta,\psi,p_\phi,p_\theta,p_\psi)</span>；</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>通过哈密顿-雅可比方程求积分形式的哈密度主函数 <span class="tex-math">S(\phi,\theta,\psi,t;C_1,C_2,C_3)</span>，其中 <span class="tex-math">C_1,C_2,C_3</span> 为运动积分；</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>根据 <span class="tex-math">S(\phi,\theta,\psi,t;C_1,C_2,C_3)</span> 推导拉格朗日陀螺的运动方程（积分形式，不用具体积分）。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>刚体的拉格朗日量为：<span style="color: red"><span class="tex-math">\cdots\cdots 2'</span></span> <span class="tex-math tex-display">\begin{equation}
L=\frac{I_1}{2}\dot\theta^2+\frac{I_1}{2}\sin^2\theta\dot\phi^2+\frac{I_3}{2}\left(\dot\psi+\dot\phi\cos\theta\right)^2-mgl\cos\theta
\end{equation}</span> 正则动量分别为：<span style="color: red"><span class="tex-math">\cdots\cdots 2'</span></span> <span class="tex-math tex-display">\begin{align}
p_\phi&amp;=\frac{\partial L}{\partial\dot\phi}=I_1\sin^2\theta\dot\phi+I_3\left(\dot\psi+\dot\phi\cos\theta\right)\cos\theta\\
p_\theta&amp;=\frac{\partial L}{\partial\dot\theta}=I_1\dot\theta\\
p_\psi&amp;=\frac{\partial L}{\partial\dot\psi}=I_3\left(\dot\psi+\dot\phi\cos\theta\right)
\end{align}</span> 反解，得到： <span class="tex-math tex-display">\begin{align}
\dot\phi&amp;=\frac{p_\phi-p_\psi\cos\theta}{I_1\sin^2\theta}\\
\dot\theta&amp;=\frac{p_\theta}{I_1}\\
\dot\psi+\dot\phi\cos\theta&amp;=\frac{p_\psi}{I_3}
\end{align}</span> 根据勒让德变换，得到：<span style="color: red"><span class="tex-math">\cdots\cdots 2'</span></span> <span class="tex-math tex-display">\begin{align}
H&amp;=T+V\\
&amp;=\frac{I_1}{2}\dot\theta^2+\frac{I_1}{2}\sin^2\theta\dot\phi^2+\frac{I_3}{2}\left(\dot\psi+\dot\phi\cos\theta\right)^2+mgl\cos\theta\\
&amp;=\frac{p_\theta^2}{2I_1}+\frac{(p_\phi-p_\psi\cos\theta)^2}{2I_1\sin^2\theta}+\frac{p_\psi^2}{2I_3}+mgl\cos\theta
\end{align}</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>不含时的哈密顿-雅可比方程为：<span style="color: red"><span class="tex-math">\cdots\cdots 2'</span></span> <span class="tex-math tex-display">\begin{equation}
E=\frac{1}{2I_1}\left(\frac{\partial W}{\partial\theta}\right)^2+\frac{1}{2I_1\sin^2\theta}\left(\frac{\partial W}{\partial\phi}-\frac{\partial W}{\partial\psi}\cos\theta\right)^2+\frac{1}{2I_3}\left(\frac{\partial W}{\partial\psi}\right)^2+mgl\cos\theta
\end{equation}</span> 假设 <span class="tex-math">W(\phi,\theta,\psi)</span> 可分离变量：<span style="color: red"><span class="tex-math">\cdots\cdots 2'</span></span> <span class="tex-math tex-display">\begin{equation}
W(\phi,\theta,\psi)=P_\phi\phi+P_\psi\psi+W_\theta(\theta)
\end{equation}</span> 其中 <span class="tex-math">E,P_\phi,P_\psi</span> 为三个首积分。代入哈密顿-雅可比方程得到：<span style="color: red"><span class="tex-math">\cdots\cdots 2'</span></span> <span class="tex-math tex-display">\begin{equation}
\frac{\mathrm dW_\theta}{\mathrm d\theta}=\pm\sqrt{2I_1(E-mgl\cos\theta)-\frac{I_1}{I_3}P_\psi^2-\frac{1}{\sin^2\theta}\left(P_\phi-P_\psi\cos\theta\right)^2}
\end{equation}</span> 因此有：<span style="color: red"><span class="tex-math">\cdots\cdots 2'</span></span> <span class="tex-math tex-display">\begin{equation}
S=-Et+P_\phi\phi+P_\psi\psi\pm\int^\theta\mathrm d\theta\sqrt{2I_1(E-mgl\cos\theta)-\frac{I_1}{I_3}P_\psi^2-\frac{1}{\sin^2\theta}\left(P_\phi-P_\psi\cos\theta\right)^2}
\end{equation}</span></p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>由 <span class="tex-math">S</span> 得到：<span style="color: red"><span class="tex-math">\cdots\cdots 6'</span></span> <span class="tex-math tex-display">\begin{align}
Q_\phi&amp;=\frac{\partial S}{\partial P_\phi}\\
&amp;=\phi\pm\int^\theta\mathrm d\theta\frac{(P_\phi-P_\psi\cos\theta)/\sin^2\theta}{\sqrt{2I_1(E-mgl\cos\theta)-\tfrac{I_1}{I_3}P_\psi^2-\tfrac{1}{\sin^2\theta}\left(P_\phi-P_\psi\cos\theta\right)^2}}\\
Q_\psi&amp;=\frac{\partial S}{\partial P_\psi}\\
&amp;=\psi\pm\int^\theta\mathrm d\theta\frac{-\frac{I_1}{I_3}P_\psi+(P_\phi-P_\psi\cos\theta)\frac{\cos\theta}{\sin^2\theta}}{\sqrt{2I_1(E-mgl\cos\theta)-\tfrac{I_1}{I_3}P_\psi^2-\tfrac{1}{\sin^2\theta}\left(P_\phi-P_\psi\cos\theta\right)^2}}\\
Q_E&amp;=\frac{\partial S}{\partial E}\\
&amp;=-t\pm\int^\theta\mathrm d\theta\frac{I_1}{\sqrt{2I_1(E-mgl\cos\theta)-\tfrac{I_1}{I_3}P_\psi^2-\tfrac{1}{\sin^2\theta}\left(P_\phi-P_\psi\cos\theta\right)^2}}
\end{align}</span> 以及：<span style="color: red"><span class="tex-math">\cdots\cdots 3'</span></span><span style="color: red">（附加分，上三式给出了广义坐标随时间的演化，原则上还需要得到正则动量随时间的演化。）</span> <span class="tex-math tex-display">\begin{align}
p_\phi&amp;=\frac{\partial S}{\partial\phi}=P_\phi=const.\\
p_\psi&amp;=\frac{\partial S}{\partial\psi}=P_\psi=const.\\
p_\theta&amp;=\frac{\partial S}{\partial\theta}=\pm\sqrt{2I_1(E-mgl\cos\theta)-\frac{I_1}{I_3}P_\psi^2-\frac{1}{\sin^2\theta}\left(P_\phi-P_\psi\cos\theta\right)^2}
\end{align}</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
