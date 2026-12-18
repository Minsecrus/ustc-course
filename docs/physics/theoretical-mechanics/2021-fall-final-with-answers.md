---
title: "2021 年秋季学期理论力学期末试卷及参考解答"
---

# 2021 年秋季学期理论力学期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/physics/theoretical-mechanics/2021-fall-final) / [答案](/physics/theoretical-mechanics/2021-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/pdf/2021-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（97 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/theoretical-mechanics/pdf/2021-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/latex/2021-fall-final/2021-fall-final.tex) · [🗂️ 原合集](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/theoretical-mechanics-2021-fall-final-answers.pdf) · [🗂️ 原合集（第 4-5 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/theoretical-mechanics-2021-fall-phj-midterm-final.pdf)

</div>

<div class="exam-body" v-pre>
<p><span>说明：本卷仅存参考解答（2022 年 1 月理论力学期末参考答案）。第一至三题为各班公共题，题干取自同期潘海俊班期末试题；第四至六题原题题干缺失，仅存参考解答。</span></p>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（16%） 已知对某三维体系的粒子 <span class="tex-math tex-display">H=\frac{\vec p^{\,2}}{2m}+\frac12 k\vec r^{\,2}</span> 力学量 <span class="tex-math tex-display">G=\sum_{i,j\in\{1,2,3\}}\frac12 A_{ij}p_ip_j+\frac12 B_{ij}x_ix_j+C_{ij}x_ip_j</span> 是运动常数，并且<span class="tex-math">A,B</span>均为对称矩阵。</p>
<p>（1）求<span class="tex-math">A,B,C</span>矩阵满足的条件；</p>
<p>（2）<span class="tex-math">G</span>可以看作多个独立的二次型守恒量的线性组合，求出独立守恒量的个数。</p>
<p><strong>【解答】</strong> （10 分+6 分）</p>
<p>（1）由泊松定理， <span class="tex-math tex-display">\frac{dG}{dt}=[G,H]=-\frac{k}{2}A_{ij}p_ir_j+\frac{1}{2m}B_{ij}r_ip_j-\frac1m C_{ij}p_ip_j+kC_{ij}r_ir_j=0
\Longrightarrow\begin{cases}A=\dfrac1m D\\ B=kD\\ C^T=-C\end{cases}</span> 即<span class="tex-math">A,B</span>必须是成正比的对称矩阵， <span class="tex-math tex-display">B=mkA</span> 并且<span class="tex-math">C</span>是反对称矩阵。</p>
<p>（2）<span class="tex-math">G</span>可以写成 <span class="tex-math tex-display">G=D_{ij}\Big(\frac{1}{2m}p_ip_j+\frac12 kr_ir_j\Big)+\frac12 C_{ij}(r_ip_j-r_jp_i)</span> 是 9 个守恒量的线性组合，分别为对称张量 <span class="tex-math tex-display">\frac{1}{2m}p_ip_j+\frac12 kr_ir_j</span> 有 6 个独立分量；以及反对称张量 <span class="tex-math tex-display">r_ip_j-r_jp_i</span> 有 3 个独立分量（是角动量）。</p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（18%） 一维谐振子的哈密顿量为 <span class="tex-math tex-display">H(q,p)=\frac12(p^2+\omega^2q^2)</span> 如果选第一类生成函数（母函数） <span class="tex-math tex-display">F_1(q,Q)=\frac12\omega q^2\cot(2\pi Q)</span></p>
<p>（1）写出与母函数<span class="tex-math">F_1</span>对应的正则变换；</p>
<p>（2）写出新的哈密顿量<span class="tex-math">K(Q,P)</span>；</p>
<p>（3）根据新哈密顿量求解<span class="tex-math">q(t)</span>和<span class="tex-math">p(t)</span>。</p>
<p><strong>【解答】</strong> （6 分+4 分+8 分）</p>
<p>（1）由母函数的微分关系： <span class="tex-math tex-display">dF_1(q,Q,t)=p\,dq-P\,dQ+(\tilde H-H)\,dt</span> 易得： <span class="tex-math tex-display">p=\frac{\partial F_1}{\partial q}=\omega q\cot(2\pi Q),\qquad P=-\frac{\partial F_1}{\partial Q}=\pi\omega q^2\csc^2(2\pi Q)</span> 整理后可得相应的正则变换为： <span class="tex-math tex-display">q=\Big(\frac{P}{\pi\omega}\Big)^{1/2}\sin(2\pi Q),\qquad p=\Big(\frac{P\omega}{\pi}\Big)^{1/2}\cos(2\pi Q)</span></p>
<p>（2）新的哈密顿函数为： <span class="tex-math tex-display">\tilde H(Q,P)=\frac{\partial F_1}{\partial t}+H=H\big(q(Q,P),p(Q,P)\big)=\frac{\omega}{2\pi}P\equiv\nu P</span> 其中<span class="tex-math">\nu\equiv\frac{\omega}{2\pi}</span>为谐振子的频率。</p>
<p>（3）根据哈密顿正则方程有： <span class="tex-math tex-display">\dot Q=\frac{\partial\tilde H}{\partial P}=\nu,\qquad \dot P=-\frac{\partial\tilde H}{\partial Q}=0</span> 积分上两式： <span class="tex-math tex-display">Q(t)=\nu(t-t_0),\qquad P(t)=\text{const.}=\frac{E}{\nu}</span> 代入正则变换，得： <span class="tex-math tex-display">q(t)=a\sin\omega(t-t_0),\qquad p(t)=a\,\omega\cos\omega(t-t_0)</span> 其中<span class="tex-math">a</span>为谐振子的振幅，定义为： <span class="tex-math tex-display">a\equiv\frac{\sqrt{2E}}{\omega}</span></p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（16%） 某单自由度体系的哈密顿量为 <span class="tex-math tex-display">H=\frac{p^2}{2}+\frac1q</span> 设 <span class="tex-math tex-display">q|_{t=0}=1,\qquad p|_{t=0}=0</span></p>
<p>（1）写出该系统的哈密顿方程；</p>
<p>（2）试利用哈密顿-雅可比方法求解<span class="tex-math">q(t)</span>。</p>
<p><strong>【解答】</strong> （2 分+14 分）</p>
<p>注：所据题干（潘海俊班试题，注明“有部分魔改”）中势能项为<span class="tex-math">1/q</span>，本参考解答按<span class="tex-math">H=\dfrac{p^2}{2}+\dfrac{1}{q^2}</span>求解。</p>
<p>（1） <span class="tex-math tex-display">\dot q=\frac{\partial H}{\partial p}=p,\qquad \dot p=-\frac{\partial H}{\partial q}=\frac{2}{q^3}</span></p>
<p>（2）哈密顿-雅可比方程为 <span class="tex-math tex-display">\frac12\Big(\frac{\partial W}{\partial q}\Big)^2+\frac{1}{q^2}=P</span> 所以 <span class="tex-math tex-display">S=W-Pt=\int\sqrt{2\Big(P-\frac{1}{q^2}\Big)}\,dq-Pt</span> 因而 <span class="tex-math tex-display">Q=\frac{\partial S}{\partial P}=\int\frac{dq}{\sqrt{2\big(P-\frac{1}{q^2}\big)}}-t=\frac{\sqrt{Pq^2-1}}{\sqrt2\,P}-t</span> 利用初始条件得到<span class="tex-math">P=H=1</span>，<span class="tex-math">Q=0</span>。由此给出 <span class="tex-math tex-display">t=\sqrt{\frac{q^2-1}{2}}</span> 由此得到 <span class="tex-math tex-display">q(t)=\sqrt{1+2t^2}</span></p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（20%） （原题题干缺失，仅存参考解答）</p>
<p><strong>【解答】</strong> （2 分+5 分+4 分+9 分）</p>
<p>（1） <span class="tex-math tex-display">L=\frac12 m(\dot r^2+r^2\dot\varphi^2)+\frac12 M\big[\dot r^2+(r-l)^2\dot\theta^2\big]+Mg(l-r)\cos\theta</span></p>
<p>（2）<span class="tex-math">\varphi</span>是循环坐标，广义动量 <span class="tex-math tex-display">p_\varphi=mr^2\dot\varphi=J</span> 是常数。 <span class="tex-math tex-display">L_{\mathrm{eff}}=L-p_\varphi\dot\varphi=\frac12(m+M)\dot r^2+\frac12 M(l-r)^2\dot\theta^2-\frac{J^2}{2mr^2}+Mg(l-r)\cos\theta</span> <span class="tex-math tex-display">V_{\mathrm{eff}}=\frac{J^2}{2mr^2}-Mg(l-r)\cos\theta</span></p>
<p>（3） <span class="tex-math tex-display">\frac{\partial V_{\mathrm{eff}}}{\partial r}=-\frac{J^2}{mr^3}+Mg\cos\theta,\qquad
\frac{\partial V_{\mathrm{eff}}}{\partial\theta}=Mg(l-r)\sin\theta</span> <span class="tex-math tex-display">\frac{\partial V_{\mathrm{eff}}}{\partial\theta}=0\ \&amp;\ \frac{\partial V_{\mathrm{eff}}}{\partial r}=0\Longrightarrow\theta_0=0,\ r_0=\Big(\frac{J^2}{mMg}\Big)^{\frac13}</span></p>
<p>（4）取微振动坐标为<span class="tex-math">\eta_1,\eta_2</span>， <span class="tex-math tex-display">\frac{\partial^2V_{\mathrm{eff}}}{\partial r^2}=\frac{3J^2}{mr^4},\qquad
\frac{\partial^2V_{\mathrm{eff}}}{\partial\theta^2}=Mg(l-r)\cos\theta,\qquad
\frac{\partial^2V_{\mathrm{eff}}}{\partial r\partial\theta}=-Mg\sin\theta</span> 弹性矩阵为 <span class="tex-math tex-display">K=\begin{pmatrix}\dfrac{3J^2}{mr_0^4}&amp;0\\[2mm]0&amp;Mg(l-r_0)\end{pmatrix}</span> <span class="tex-math tex-display">\begin{aligned}
L_{\mathrm{eff}}&amp;=\frac12(m+M)\dot r^2+\frac12 M(l-r)^2\dot\theta^2-\frac{J^2}{2mr^2}+Mg(l-r)\cos\theta\\
&amp;\approx\frac12(m+M)\dot\eta_1^2+\frac12 M(l-r_0)^2\dot\eta_2^2-\frac12\frac{3J^2}{mr_0^4}\eta_1^2-\frac12 Mg(l-r_0)\eta_2^2
\end{aligned}</span> <span class="tex-math tex-display">\omega_1^2=\frac{3J^2}{m(m+M)r_0^4}=\frac{3J^2}{m(m+M)}\Big(\frac{J^2}{mMg}\Big)^{-\frac43}=\frac{3m^{\frac13}M^{\frac43}g^{\frac43}}{J^{\frac23}(m+M)}
\Longrightarrow\omega_1=\Big(\frac{3}{m+M}\Big)^{\frac12}\Big(\frac{mM^4g^4}{J^2}\Big)^{\frac16}</span> <span class="tex-math tex-display">\omega_2^2=\frac{g(l-r_0)}{(l-r_0)^2}=\frac{g}{l-r_0}\Longrightarrow\omega_2=\sqrt{\frac{g}{l-r_0}}</span></p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（20%） （原题题干缺失，仅存参考解答）</p>
<p><strong>【解答】</strong> （8 分+4 分+8 分）</p>
<p>（1）相空间的哈密顿原理 <span class="tex-math tex-display">S=\int\{p_\alpha dq_\alpha-H(t,q,p)dt\}</span> 取参数变换前后的作用量相等， <span class="tex-math tex-display">p_rdr+p_\theta d\theta-Hdt\equiv p_udu+p_vdv-\tilde Hd\tau</span> <span class="tex-math tex-display">p_rdr+p_\theta d\theta-\Big[\frac{1}{2m}\Big(p_r^2+\frac{1}{r^2}p_\theta^2\Big)+V\Big]dt=-\frac{1}{r^2}p_udr+p_vdt-\tilde Hd\theta</span> <span class="tex-math tex-display">\Longrightarrow\begin{cases}p_r=-\dfrac{1}{r^2}p_u\\[1mm] p_\theta=-\tilde H\\[1mm] \dfrac{1}{2m}\Big(p_r^2+\dfrac{1}{r^2}p_\theta^2\Big)+V=-p_v\end{cases}</span> 第一、第三式解出 <span class="tex-math tex-display">p_\theta=\pm\sqrt{2mr^2(-p_v-V)-r^2p_r^2}</span> 再代入第二式得，新的哈密顿函数应该取为 <span class="tex-math tex-display">\tilde H(\tau,u,v,p_u,p_v)=-p_\theta=\mp\sqrt{2mu^{-2}(-p_v-V)-u^2p_u^2}</span> 不妨取正号， <span class="tex-math tex-display">\tilde H=\sqrt{2mu^{-2}(-p_v-V)-u^2p_u^2}=\sqrt{-2mu^{-2}p_v-2m\alpha-u^2p_u^2}</span> 这时的坐标约定，使得粒子为顺时针旋转， <span class="tex-math tex-display">-p_\theta=-mr^2\dot\theta=\tilde H&gt;0\Longrightarrow\dot\theta&lt;0</span></p>
<p>（2）<span class="tex-math">u(\tau)</span>的正则方程是 <span class="tex-math tex-display">\frac{du}{d\tau}=\frac{\partial\tilde H}{\partial p_u}=\frac{-u^2p_u}{\tilde H}</span></p>
<p>（3）<span class="tex-math">\tilde H</span>不含<span class="tex-math">\tau</span>， <span class="tex-math tex-display">\sqrt{2mu^{-2}(-p_v-V)-u^2p_u^2}=-J</span> 是常数。同时<span class="tex-math">v</span>是循环坐标， <span class="tex-math tex-display">p_v=-E</span> 是常数，代入上一个首次积分，得 <span class="tex-math tex-display">\begin{gathered}
2mu^{-2}(E-V)-u^2p_u^2=J^2\\
u^2p_u^2=2mu^{-2}(E-V)-J^2\\
\Longrightarrow u^2p_u=\pm\sqrt{2m(E-V)-J^2u^2}
\end{gathered}</span> 不失一般性，取远日点向近日点运动这一段考察， <span class="tex-math tex-display">p_u=-\frac{1}{r^2}p_r=-\frac{1}{r^2}m\dot r&gt;0</span> 于是正负号选择为 <span class="tex-math tex-display">u^2p_u=\sqrt{2m(E-V)-J^2u^2}</span> 把上式代入正则方程， <span class="tex-math tex-display">\frac{du}{d\tau}=\frac{-u^2p_u}{\tilde H}=\frac1J\sqrt{2m(E-V)-J^2u^2}</span> 这个等式可变形成为 <span class="tex-math tex-display">d\tau=\frac{J\,du}{\sqrt{2m(E-V)-J^2u^2}}=\frac{J\,du}{\sqrt{2mE-(J^2+2m\alpha)u^2}}</span> 积分得 <span class="tex-math tex-display">\tau=\tau_0+\int_{u_0}^{u}\frac{J\,du}{\sqrt{2mE-(J^2+2m\alpha)u^2}}=\gamma\arcsin\mu u</span> 其中的符号 <span class="tex-math tex-display">\gamma\overset{\text{def}}{=}\frac{J}{\sqrt{J^2+2m\alpha}},\qquad \mu\overset{\text{def}}{=}\sqrt{\frac{J^2+2m\alpha}{2mE}}</span> 并利用了 <span class="tex-math tex-display">\int\frac{dx}{\sqrt{1-x^2}}=\arcsin x+C</span> 两边取正弦函数，得 <span class="tex-math tex-display">u=\frac1\mu\sin\frac{\tau-\tau_0}{\gamma}</span></p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（10%） （原题题干缺失，仅存参考解答）</p>
<p><strong>【解答】</strong> （4 分+6 分）</p>
<p>（1）质心平动动能 <span class="tex-math tex-display">T_c=\frac12 m(\dot x^2+\dot y^2+\dot z^2)</span> <span class="tex-math tex-display">z=\frac l2\cos\theta\Longrightarrow\dot z=-\frac12 l\sin\theta\,\dot\theta</span> <span class="tex-math tex-display">T_c=\frac12 m(\dot x^2+\dot y^2)+\frac18 ml^2\sin^2\theta\,\dot\theta^2</span> 主转动惯量 <span class="tex-math tex-display">I_1=I_2=2\int_0^{l/2}x^2\frac ml\,dx=\frac{1}{12}ml^2,\qquad I_3=0</span> 随体系的角速度 <span class="tex-math tex-display">\begin{aligned}
\omega_1&amp;=\dot\phi\sin\theta\sin\psi+\dot\theta\cos\psi\\
\omega_2&amp;=\dot\phi\sin\theta\cos\psi-\dot\theta\sin\psi\\
\omega_3&amp;=\dot\phi\cos\theta+\dot\psi
\end{aligned}</span> 绕质心的转动动能 <span class="tex-math tex-display">T'=\frac12 I_1(\omega_1^2+\omega_2^2)=\frac{1}{24}ml^2\big(\sin^2\theta\,\dot\phi^2+\dot\theta^2\big)</span> 总动能 <span class="tex-math tex-display">\begin{aligned}
T=T_c+T'&amp;=\frac12 m(\dot x^2+\dot y^2)+\frac18 ml^2\sin^2\theta\,\dot\theta^2+\frac{1}{24}ml^2\big(\sin^2\theta\,\dot\phi^2+\dot\theta^2\big)\\
&amp;=\frac12 m(\dot x^2+\dot y^2)+\frac{1}{24}ml^2(3\sin^2\theta+1)\dot\theta^2+\frac{1}{24}ml^2\sin^2\theta\,\dot\phi^2
\end{aligned}</span> 重力势能 <span class="tex-math tex-display">V=mgz=\frac12 mgl\cos\theta</span> 拉氏量 <span class="tex-math tex-display">L=T-V=\frac12 m(\dot x^2+\dot y^2)+\frac{1}{24}ml^2(3\sin^2\theta+1)\dot\theta^2+\frac{1}{24}ml^2\sin^2\theta\,\dot\phi^2-\frac12 mgl\cos\theta</span></p>
<p>（2）消去循环坐标<span class="tex-math">x,y,\phi</span>， <span class="tex-math tex-display">p_x=m\dot x,\qquad p_y=m\dot y,\qquad p_\phi=\frac{1}{12}ml^2\sin^2\theta\,\dot\phi\overset{\text{def}}{=}J</span> <span class="tex-math tex-display">\Longrightarrow\dot x=\frac{p_x}{m},\qquad\dot y=\frac{p_y}{m},\qquad\dot\phi=\frac{12J}{ml^2\sin^2\theta}</span> <span class="tex-math tex-display">\begin{aligned}
L_{\mathrm{eff}}&amp;=L-p_x\dot x-p_y\dot y-p_\phi\dot\phi\\
&amp;=-\frac{1}{2m}\big(p_x^2+p_y^2\big)+\frac{1}{24}ml^2(3\sin^2\theta+1)\dot\theta^2-\frac{6p_\phi^2}{ml^2\sin^2\theta}-\frac12 mgl\cos\theta
\end{aligned}</span> 舍弃规范项，等效拉氏量为 <span class="tex-math tex-display">L_{\mathrm{eff}}=\frac{1}{24}ml^2(3\sin^2\theta+1)\dot\theta^2-\frac{6J^2}{ml^2\sin^2\theta}-\frac12 mgl\cos\theta</span></p>
</dd>
</dl>
</div>
