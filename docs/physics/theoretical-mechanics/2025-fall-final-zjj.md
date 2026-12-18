---
title: "2025 年秋季学期理论力学期末试卷（朱界杰班）"
---

# 2025 年秋季学期理论力学期末试卷（朱界杰班）

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/pdf/2025-fall-final-zjj.pdf) · [⬇️ 下载 PDF（87 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/theoretical-mechanics/pdf/2025-fall-final-zjj.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/latex/2025-fall-final-zjj/2025-fall-final-zjj.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/2025-fall-final-zjj.pdf)

</div>

## 可能用到的一些公式

<div class="exam-body" v-pre>
<p>拉格朗日方程： <span class="tex-math tex-display">\frac{d}{dt}\left(\frac{\partial L}{\partial \dot q_a}\right)-\frac{\partial L}{\partial q_a}=0</span> 哈密顿方程： <span class="tex-math tex-display">\dot q_a=\frac{\partial H}{\partial p_a},\qquad \dot p_a=-\frac{\partial H}{\partial q_a}</span> 主轴系中的欧拉运动学方程、欧拉动力学方程： <span class="tex-math tex-display">\begin{cases}
\omega_1=\sin\theta\sin\psi\,\dot\phi+\cos\psi\,\dot\theta\\
\omega_2=\sin\theta\cos\psi\,\dot\phi-\sin\psi\,\dot\theta\\
\omega_3=\cos\theta\,\dot\phi+\dot\psi
\end{cases}
\qquad
\begin{cases}
I_1\dot\omega_1-(I_2-I_3)\omega_2\omega_3=M_1\\
I_2\dot\omega_2-(I_3-I_1)\omega_3\omega_1=M_2\\
I_3\dot\omega_3-(I_1-I_2)\omega_1\omega_2=M_3
\end{cases}</span> 泊松括号的定义、泊松定理： <span class="tex-math tex-display">[f,g]=\frac{\partial f}{\partial q_a}\frac{\partial g}{\partial p_a}-\frac{\partial g}{\partial q_a}\frac{\partial f}{\partial p_a}</span> 哈密顿-雅可比方程、受限哈密顿-雅可比方程： <span class="tex-math tex-display">H\left(t,q,\frac{\partial S}{\partial q}\right)+\frac{\partial S}{\partial t}=0,\qquad
H\left(q,\frac{\partial W}{\partial q}\right)=E,\qquad S(t,q)=E+W(q)</span> 正则变换的第一类生成函数： <span class="tex-math tex-display">\begin{gathered}
p_a\,dq_a-P_a\,dQ_a+(K-H)\,dt=dF_1(t,q,Q)\\
p_a=\frac{\partial F_1}{\partial q_a},\qquad P_a=-\frac{\partial F_1}{\partial Q_a},\qquad K=H+\frac{\partial F_1}{\partial t}
\end{gathered}</span> 正则变换的第二类生成函数： <span class="tex-math tex-display">\begin{gathered}
p_a\,dq_a+Q_a\,dP_a+(K-H)\,dt=d(F+P_aQ_a)\equiv dF_2(t,q,P)\\
p_a=\frac{\partial F_2}{\partial q_a},\qquad Q_a=\frac{\partial F_2}{\partial P_a},\qquad K=H+\frac{\partial F_2}{\partial t}
\end{gathered}</span></p>
</div>

## 一、微振动（15%）

<div class="exam-body" v-pre>
<p>如图所示，两个小球通过刚性杆（质量可忽略）悬挂于 <span class="tex-math">O_1</span> 和 <span class="tex-math">O_2</span> 点。刚性杆的长度分别为 <span class="tex-math">2l</span>；小球质量分别为 <span class="tex-math">m,2m</span>。</p>
<p>用弹性势能为 <span class="tex-math tex-display">mgl(\theta_1-\theta_2)^2</span> 的轻弹簧连接两个刚性杆。弹簧的自然长度等于两个悬挂点的间距，左端固定在杆的中点，右端固定在杆的尾端。两根杆与垂直方向的夹角为 <span class="tex-math">\theta_1,\theta_2</span>。</p>
<p>为了简化问题，设系统在垂直平面内运动，小球没有垂直于纸面的位移分量。</p>
<p>(1) 写出此微振动系统拉氏函数、惯性矩阵和刚度矩阵。</p>
<p>(2) 求自然频率和简正模式。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/theoretical-mechanics/2025-fall-final-zjj-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</div>

## 二、哈密顿方程（20%）

<div class="exam-body" v-pre>
<p>一个球面摆用长度为 <span class="tex-math">l</span> 的轻绳悬挂在支座上。在伺服电机（servo motor）的驱动下，支座沿着水平轨道运动。</p>
<p>以水平轨道的向右作为 <span class="tex-math">x</span>-轴方向，向下作为 <span class="tex-math">z</span>-轴方向，垂直纸面向外作为 <span class="tex-math">y</span>-轴方向，建立直角坐标系。支座的水平坐标 <span class="tex-math">x_s(t)</span> 受控，是已知函数，取小球的水平坐标 <span class="tex-math">(x,y)</span> 作为广义坐标。在运动过程中摆线与垂直方向的夹角很小，为一阶小量。</p>
<p>(1) 保留到二阶小量，在惯性系中写出系统的拉格朗日函数 <span class="tex-math">L(x,y,\dot x,\dot y)</span>。</p>
<p>(2) 写出系统的哈密顿函数 <span class="tex-math">H(x,y,p_x,p_y)</span>。</p>
<p>(3) 写出系统的哈密顿方程。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/theoretical-mechanics/2025-fall-final-zjj-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
</div>

## 三、相空间的诺特定理（15%）

<div class="exam-body" v-pre>
<p>采用球坐标系，三维简谐振子的拉氏函数是 <span class="tex-math tex-display">L=\frac12 m\left(\dot r^2+r^2\dot\theta^2+r^2\sin^2\theta\,\dot\phi^2\right)-\frac12 kr^2</span></p>
<p>(1) 写出系统的哈密顿函数。</p>
<p>(2) 利用泊松括号，验证 <span class="tex-math tex-display">J^2\overset{\mathrm{def}}{=}\frac{p_\phi^2}{\sin^2\theta}+p_\theta^2</span> 是守恒量。</p>
<p>(3) 求此守恒量对应的相空间（准）对称变换。</p>
</div>

## 四、泊松括号（20%）

<div class="exam-body" v-pre>
<p>考虑一个质量为 <span class="tex-math">m</span> 的粒子在磁单极子产生的磁场中运动。磁场由磁矢势 <span class="tex-math">\vec A</span> 描述，对应的磁感应强度为 <span class="tex-math tex-display">\vec B=\frac{g}{r^2}\vec r,\qquad \hat r\overset{\mathrm{def}}{=}\frac{\vec r}{r}</span> 其中 <span class="tex-math">g</span> 为磁荷密度。根据最小耦合原理，粒子的哈密顿量是 <span class="tex-math tex-display">H=\frac{1}{2m}\left(\vec p-\frac{e}{c}\vec A\right)^2</span> 在该系统中，机械角动量 <span class="tex-math">\vec L_{\mathrm{mech}}=\vec r\times m\vec v</span> 不守恒。为此我们定义广义角动量（Poincaré 矢量）为： <span class="tex-math tex-display">\vec J=\vec r\times\left(\vec p-\frac{e}{c}\vec A\right)-\frac{eg}{c}\hat r</span></p>
<p>(1) 计算基本泊松括号 <span class="tex-math">[x_i,p_j]</span> 和 <span class="tex-math">[p_i,p_j]</span>。</p>
<p>(2) 利用泊松定理证明 <span class="tex-math">\vec J</span> 是守恒量。</p>
<p>(3) 计算得到 <span class="tex-math">\vec J</span> 的分量之间的对易关系。</p>
</div>

## 五、刚体力学和 H-J 方程（20%）

<div class="exam-body" v-pre>
<p>质量为 <span class="tex-math">m</span> 的拉格朗日陀螺（即重力场中绕定点转动的对称陀螺）的三个主转动惯量为 <span class="tex-math">I_1=I_2\neq I_3</span>，质心到定点的距离为 <span class="tex-math">l</span>。</p>
<p>(1) 选取三个欧拉角 <span class="tex-math">\phi,\theta,\psi</span> 作为广义坐标，写出刚体的哈密顿函数 <span class="tex-math">H(\phi,\theta,\psi,P_\phi,P_\theta,P_\psi)</span>。</p>
<p>(2) 利用哈密顿-雅可比方程，求积分形式的哈密顿主函数 <span class="tex-math">S(\phi,\theta,\psi,t;C_1,C_2,C_3)</span>，其中 <span class="tex-math">C_1,C_2,C_3</span> 为运动积分；</p>
<p>(3) 根据 <span class="tex-math">S(\phi,\theta,\psi,t;C_1,C_2,C_3)</span> 推导拉格朗日陀螺的运动方程（积分形式，不用求出具体积分）。</p>
</div>

## 六、正则变换（10%）

<div class="exam-body" v-pre>
<p>谐振子的哈密顿量为 <span class="tex-math tex-display">H(q,p)=\frac12(p^2+\omega^2q^2)</span> 如果我们选第一类生成函数（或称母函数）为 <span class="tex-math tex-display">F_1(q,Q)=\frac12\omega q^2\cot(2\pi Q)</span></p>
<p>(1) 写出与母函数 <span class="tex-math">F_1</span> 对应的正则变换。</p>
<p>(2) 写出新的哈密顿量 <span class="tex-math">K(Q,P)</span>。</p>
<p>(3) 根据新的哈密顿量以及相应的正则方程，写出谐振子的解 <span class="tex-math">q(t),p(t)</span>。</p>
<p>这是一个彩蛋</p>
</div>
