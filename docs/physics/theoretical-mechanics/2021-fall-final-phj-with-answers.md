---
title: "2021 年秋季学期理论力学期末试卷（潘海俊班）及参考解答"
---

# 2021 年秋季学期理论力学期末试卷（潘海俊班）及参考解答

<div class="exam-links">

阅读：[试题](/physics/theoretical-mechanics/2021-fall-final-phj) / [答案](/physics/theoretical-mechanics/2021-fall-final-phj-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/pdf/2021-fall-final-phj-with-answers.pdf) · [⬇️ 下载 PDF（77 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/theoretical-mechanics/pdf/2021-fall-final-phj-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/latex/2021-fall-final-phj/2021-fall-final-phj.tex) · [🗂️ 原合集（第 4-6 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/theoretical-mechanics-2021-fall-phj-midterm-final.pdf) · [🗂️ 原合集（第 1-2 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/theoretical-mechanics-2021-fall-final-answers.pdf)

</div>

<div class="exam-body" v-pre>
<div class="center">
<p>2022 年 1 月 15 日 14:30–16:40（有部分魔改）</p>
</div>
</div>

## 一

<div class="exam-body" v-pre>
<p>一维谐振子的哈密顿量为 <span class="tex-math tex-display">H(q,p)=\frac12(p^2+\omega^2q^2)</span> 如果选第一类生成函数（母函数） <span class="tex-math tex-display">F_1(q,Q)=\frac12\omega q^2\cot(2\pi Q)</span> （1）写出与母函数 <span class="tex-math">F_1</span> 对应的正则变换；</p>
<p>（2）写出新的哈密顿量 <span class="tex-math">K(Q,P)</span>；</p>
<p>（3）根据新哈密顿量求解 <span class="tex-math">q(t)</span> 和 <span class="tex-math">p(t)</span>．</p>
<p><strong>【解答】</strong> （1）由母函数的微分关系： <span class="tex-math tex-display">dF_1(q,Q,t)=p\,dq-P\,dQ+(\tilde H-H)\,dt</span> 易得： <span class="tex-math tex-display">p=\frac{\partial F_1}{\partial q}=\omega q\cot(2\pi Q),\qquad P=-\frac{\partial F_1}{\partial Q}=\pi\omega q^2\csc^2(2\pi Q)</span> 整理后可得相应的正则变换为： <span class="tex-math tex-display">q=\Big(\frac{P}{\pi\omega}\Big)^{1/2}\sin(2\pi Q),\qquad p=\Big(\frac{P\omega}{\pi}\Big)^{1/2}\cos(2\pi Q)</span></p>
<p>（2）新的哈密顿函数为： <span class="tex-math tex-display">\tilde H(Q,P)=\frac{\partial F_1}{\partial t}+H=H\big(q(Q,P),p(Q,P)\big)=\frac{\omega}{2\pi}P\equiv\nu P</span> 其中 <span class="tex-math">\nu\equiv\dfrac{\omega}{2\pi}</span> 为谐振子的频率．</p>
<p>（3）根据哈密顿正则方程有： <span class="tex-math tex-display">\dot Q=\frac{\partial\tilde H}{\partial P}=\nu,\qquad \dot P=-\frac{\partial\tilde H}{\partial Q}=0</span> 积分上两式： <span class="tex-math tex-display">Q(t)=\nu(t-t_0),\qquad P(t)=\text{const.}=\frac{E}{\nu}</span> 代入正则变换，得： <span class="tex-math tex-display">q(t)=a\sin\omega(t-t_0),\qquad p(t)=a\,\omega\cos\omega(t-t_0)</span> 其中 <span class="tex-math">a</span> 为谐振子的振幅，定义为： <span class="tex-math tex-display">a\equiv\frac{\sqrt{2E}}{\omega}</span></p>
</div>

## 二

<div class="exam-body" v-pre>
<p>已知对某三维体系的粒子 <span class="tex-math tex-display">H=\frac{\vec p^{\,2}}{2m}+\frac12k\vec r^{\,2}</span> 力学量 <span class="tex-math tex-display">G=\sum_{i,j\in\{1,2,3\}}\frac12A_{ij}p_ip_j+\frac12B_{ij}x_ix_j+C_{ij}x_ip_j</span> 是运动常数，并且 <span class="tex-math">A,B</span> 均为对称矩阵．</p>
<p>（1）求 <span class="tex-math">A,B,C</span> 矩阵满足的条件；</p>
<p>（2）<span class="tex-math">G</span> 可以看作多个独立的二次型守恒量的线性组合，求出独立守恒量的个数．</p>
<p><strong>【解答】</strong> （1）由泊松定理， <span class="tex-math tex-display">\frac{dG}{dt}=[G,H]=-\frac k2A_{ij}p_ir_j+\frac1{2m}B_{ij}r_ip_j-\frac1mC_{ij}p_ip_j+kC_{ij}r_ir_j=0
\ \Longrightarrow\ \begin{cases}A=\dfrac1mD\\[4pt] B=kD\\[2pt] C^T=-C\end{cases}</span> 即 <span class="tex-math">A,B</span> 必须是成正比的对称矩阵， <span class="tex-math tex-display">B=mkA</span> 并且 <span class="tex-math">C</span> 是反对称矩阵．</p>
<p>（2）<span class="tex-math">G</span> 可以写成 <span class="tex-math tex-display">G=D_{ij}\Big(\frac1{2m}p_ip_j+\frac12kr_ir_j\Big)+\frac12C_{ij}(r_ip_j-r_jp_i)</span> 是 9 个守恒量的线性组合，分别为对称张量 <span class="tex-math tex-display">\frac1{2m}p_ip_j+\frac12kr_ir_j</span> 有 6 个独立分量；以及反对称张量 <span class="tex-math tex-display">r_ip_j-r_jp_i</span> 有 3 个独立分量（是角动量）．</p>
</div>

## 三

<div class="exam-body" v-pre>
<p>某单自由度体系的哈密顿量为 <span class="tex-math tex-display">H=\frac{p^2}{2}+\frac1q</span> 设 <span class="tex-math tex-display">q|_{t=0}=1,\qquad p|_{t=0}=0</span> （1）写出该系统的哈密顿方程；</p>
<p>（2）试利用哈密顿雅可比方法求解 <span class="tex-math">q(t)</span>．</p>
<p><strong>【解答】</strong> （注：参考答案按 <span class="tex-math">H=\dfrac{p^2}{2}+\dfrac1{q^2}</span> 求解．）</p>
<p>（1） <span class="tex-math tex-display">\dot q=\frac{\partial H}{\partial p}=p,\qquad \dot p=-\frac{\partial H}{\partial q}=\frac2{q^3}</span></p>
<p>（2）哈密顿-雅可比方程为 <span class="tex-math tex-display">\frac12\Big(\frac{\partial W}{\partial q}\Big)^2+\frac1{q^2}=P</span> 所以 <span class="tex-math tex-display">S=W-Pt=\int\sqrt{2\Big(P-\frac1{q^2}\Big)}\,dq-Pt</span> 因而 <span class="tex-math tex-display">Q=\frac{\partial S}{\partial P}=\int\frac{dq}{\sqrt{2\big(P-\frac1{q^2}\big)}}-t=\frac{\sqrt{Pq^2-1}}{\sqrt2\,P}-t</span> 利用初始条件得到 <span class="tex-math">P=H=1</span>，<span class="tex-math">Q=0</span>．由此给出 <span class="tex-math tex-display">t=\sqrt{\frac{q^2-1}{2}}</span> 由此得到 <span class="tex-math tex-display">q(t)=\sqrt{1+2t^2}</span></p>
</div>

## 四

<div class="exam-body" v-pre>
<p>对某在 <span class="tex-math">x</span> 轴上一维运动的质量为 <span class="tex-math">m</span> 的粒子，求出其哈密顿函数，哈密顿矢量场，和画出其典型相轨道：</p>
<p>（1）受力为 <span class="tex-math">F_x=-kx^3\quad(k&gt;0)</span>；</p>
<p>（2）受力为 <span class="tex-math">F_x=kx\quad(k&gt;0)</span>．</p>
</div>

## 五

<div class="exam-body" v-pre>
<p>对某体系 <span class="tex-math tex-display">\dot q=p\qquad \dot p=-2(q+p)</span> （1）判断 <span class="tex-math">(q,p)</span> 是否为哈密顿体系；</p>
<p>（2）如果在变换 <span class="tex-math tex-display">Q=qe^t\qquad P=(q+p)e^t</span> 下，是否 <span class="tex-math">(Q,P)</span> 为哈密顿体系；</p>
<p>（3）假设在初始 <span class="tex-math">t=0</span> 时，<span class="tex-math">(Q,P)</span> 的相平面上布满了足够多的相点，在时间 <span class="tex-math">t=\tau&gt;0</span> 的演化下，求位于相曲线内部的相点构成的面积 <span class="tex-math">S</span>；</p>
<p>（4）将 <span class="tex-math">(Q,P)</span> 对应到 <span class="tex-math">(q,p)</span> 的相平面上，求 <span class="tex-math">t=0</span> 和 <span class="tex-math">t=\tau&gt;0</span> 演化下位于相曲线内部的相点构成的面积 <span class="tex-math">S_0</span> 和 <span class="tex-math">S_\tau</span>．</p>
</div>

## 六

<div class="exam-body" v-pre>
<p>对某质量分布均匀为 <span class="tex-math">m</span>，长宽为 <span class="tex-math">a</span>，<span class="tex-math">\sqrt2a</span> 的薄板，可以沿着几何中心光滑转动，初始时刻在 <span class="tex-math">x_1,x_3</span> 平面内与 <span class="tex-math">x_1</span> 轴成 <span class="tex-math">30^\circ</span> 的部位有初始角速度 <span class="tex-math">\Omega</span>（见图 4）．</p>
<p>（1）求薄板沿各个方向的主转动惯量；</p>
<p>（2）求初始角动量同初始角速度的夹角；</p>
<p>（3）求沿 <span class="tex-math">x_2</span> 轴方向的角速度 <span class="tex-math">\omega_2(t)</span>；</p>
<p>（4）当时间趋于无限时，薄板的角速度会趋于恒定值，求出此角速度．</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/theoretical-mechanics/2021-fall-final-phj-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</div>
