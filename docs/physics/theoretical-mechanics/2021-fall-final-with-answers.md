---
title: "2021 年秋季学期理论力学期末试卷及参考解答"
---

# 2021 年秋季学期理论力学期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/physics/theoretical-mechanics/2021-fall-final) / [答案](/physics/theoretical-mechanics/2021-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/pdf/2021-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（97 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/theoretical-mechanics/pdf/2021-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/latex/2021-fall-final/2021-fall-final.tex) · [🗂️ 原合集](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/theoretical-mechanics-2021-fall-final-answers.pdf) · [🗂️ 原合集（第 4-5 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/theoretical-mechanics-2021-fall-phj-midterm-final.pdf)

</div>

**说明：本卷仅存参考解答（2022 年 1 月理论力学期末参考答案）。第一至三题为各班公共题，题干取自同期潘海俊班期末试题；第四至六题原题题干缺失，仅存参考解答。**
- **一、** （16%）
  已知对某三维体系的粒子

  $$
  H=\frac{\vec p^{\,2} }{2m}+\frac12 k\vec r^{\,2}
  $$

  力学量

  $$
  G=\sum_{i,j\in\{1,2,3\} }\frac12 A_{ij}p_ip_j+\frac12 B_{ij}x_ix_j+C_{ij}x_ip_j
  $$

  是运动常数，并且$A,B$均为对称矩阵。

  （1）求$A,B,C$矩阵满足的条件；

  （2）$G$可以看作多个独立的二次型守恒量的线性组合，求出独立守恒量的个数。

  **【解答】** （10 分+6 分）

  （1）由泊松定理，

  $$
  \frac{dG}{dt}=[G,H]=-\frac{k}{2}A_{ij}p_ir_j+\frac{1}{2m}B_{ij}r_ip_j-\frac1m C_{ij}p_ip_j+kC_{ij}r_ir_j=0
  \Longrightarrow\begin{cases}A=\dfrac1m D\\ B=kD\\ C^T=-C\end{cases}
  $$

  即$A,B$必须是成正比的对称矩阵，

  $$
  B=mkA
  $$

  并且$C$是反对称矩阵。

  （2）$G$可以写成

  $$
  G=D_{ij}\Big(\frac{1}{2m}p_ip_j+\frac12 kr_ir_j\Big)+\frac12 C_{ij}(r_ip_j-r_jp_i)
  $$

  是 9 个守恒量的线性组合，分别为对称张量

  $$
  \frac{1}{2m}p_ip_j+\frac12 kr_ir_j
  $$

  有 6 个独立分量；以及反对称张量

  $$
  r_ip_j-r_jp_i
  $$

  有 3 个独立分量（是角动量）。

- **二、** （18%）
  一维谐振子的哈密顿量为

  $$
  H(q,p)=\frac12(p^2+\omega^2q^2)
  $$

  如果选第一类生成函数（母函数）

  $$
  F_1(q,Q)=\frac12\omega q^2\cot(2\pi Q)
  $$

  （1）写出与母函数$F_1$对应的正则变换；

  （2）写出新的哈密顿量$K(Q,P)$；

  （3）根据新哈密顿量求解$q(t)$和$p(t)$。

  **【解答】** （6 分+4 分+8 分）

  （1）由母函数的微分关系：

  $$
  dF_1(q,Q,t)=p\,dq-P\,dQ+(\tilde H-H)\,dt
  $$

  易得：

  $$
  p=\frac{\partial F_1}{\partial q}=\omega q\cot(2\pi Q),\qquad P=-\frac{\partial F_1}{\partial Q}=\pi\omega q^2\csc^2(2\pi Q)
  $$

  整理后可得相应的正则变换为：

  $$
  q=\Big(\frac{P}{\pi\omega}\Big)^{1/2}\sin(2\pi Q),\qquad p=\Big(\frac{P\omega}{\pi}\Big)^{1/2}\cos(2\pi Q)
  $$

  （2）新的哈密顿函数为：

  $$
  \tilde H(Q,P)=\frac{\partial F_1}{\partial t}+H=H\big(q(Q,P),p(Q,P)\big)=\frac{\omega}{2\pi}P\equiv\nu P
  $$

  其中$\nu\equiv\frac{\omega}{2\pi}$为谐振子的频率。

  （3）根据哈密顿正则方程有：

  $$
  \dot Q=\frac{\partial\tilde H}{\partial P}=\nu,\qquad \dot P=-\frac{\partial\tilde H}{\partial Q}=0
  $$

  积分上两式：

  $$
  Q(t)=\nu(t-t_0),\qquad P(t)=\text{const.}=\frac{E}{\nu}
  $$

  代入正则变换，得：

  $$
  q(t)=a\sin\omega(t-t_0),\qquad p(t)=a\,\omega\cos\omega(t-t_0)
  $$

  其中$a$为谐振子的振幅，定义为：

  $$
  a\equiv\frac{\sqrt{2E} }{\omega}
  $$

- **三、** （16%）
  某单自由度体系的哈密顿量为

  $$
  H=\frac{p^2}{2}+\frac1q
  $$

  设

  $$
  q|_{t=0}=1,\qquad p|_{t=0}=0
  $$

  （1）写出该系统的哈密顿方程；

  （2）试利用哈密顿-雅可比方法求解$q(t)$。

  **【解答】** （2 分+14 分）

  注：所据题干（潘海俊班试题，注明“有部分魔改”）中势能项为$1/q$，本参考解答按$H=\dfrac{p^2}{2}+\dfrac{1}{q^2}$求解。

  （1）

  $$
  \dot q=\frac{\partial H}{\partial p}=p,\qquad \dot p=-\frac{\partial H}{\partial q}=\frac{2}{q^3}
  $$

  （2）哈密顿-雅可比方程为

  $$
  \frac12\Big(\frac{\partial W}{\partial q}\Big)^2+\frac{1}{q^2}=P
  $$

  所以

  $$
  S=W-Pt=\int\sqrt{2\Big(P-\frac{1}{q^2}\Big)}\,dq-Pt
  $$

  因而

  $$
  Q=\frac{\partial S}{\partial P}=\int\frac{dq}{\sqrt{2\big(P-\frac{1}{q^2}\big)} }-t=\frac{\sqrt{Pq^2-1} }{\sqrt2\,P}-t
  $$

  利用初始条件得到$P=H=1$，$Q=0$。由此给出

  $$
  t=\sqrt{\frac{q^2-1}{2} }
  $$

  由此得到

  $$
  q(t)=\sqrt{1+2t^2}
  $$

- **四、** （20%）
  （原题题干缺失，仅存参考解答）

  **【解答】** （2 分+5 分+4 分+9 分）

  （1）

  $$
  L=\frac12 m(\dot r^2+r^2\dot\varphi^2)+\frac12 M\big[\dot r^2+(r-l)^2\dot\theta^2\big]+Mg(l-r)\cos\theta
  $$

  （2）$\varphi$是循环坐标，广义动量

  $$
  p_\varphi=mr^2\dot\varphi=J
  $$

  是常数。

  $$
  L_{\mathrm{eff} }=L-p_\varphi\dot\varphi=\frac12(m+M)\dot r^2+\frac12 M(l-r)^2\dot\theta^2-\frac{J^2}{2mr^2}+Mg(l-r)\cos\theta
  $$

  $$
  V_{\mathrm{eff} }=\frac{J^2}{2mr^2}-Mg(l-r)\cos\theta
  $$

  （3）

  $$
  \frac{\partial V_{\mathrm{eff} } }{\partial r}=-\frac{J^2}{mr^3}+Mg\cos\theta,\qquad
  \frac{\partial V_{\mathrm{eff} } }{\partial\theta}=Mg(l-r)\sin\theta
  $$

  $$
  \frac{\partial V_{\mathrm{eff} } }{\partial\theta}=0\ \&\ \frac{\partial V_{\mathrm{eff} } }{\partial r}=0\Longrightarrow\theta_0=0,\ r_0=\Big(\frac{J^2}{mMg}\Big)^{\frac13}
  $$

  （4）取微振动坐标为$\eta_1,\eta_2$，

  $$
  \frac{\partial^2V_{\mathrm{eff} } }{\partial r^2}=\frac{3J^2}{mr^4},\qquad
  \frac{\partial^2V_{\mathrm{eff} } }{\partial\theta^2}=Mg(l-r)\cos\theta,\qquad
  \frac{\partial^2V_{\mathrm{eff} } }{\partial r\partial\theta}=-Mg\sin\theta
  $$

  弹性矩阵为

  $$
  K=\begin{pmatrix}\dfrac{3J^2}{mr_0^4}&0\\[2mm]0&Mg(l-r_0)\end{pmatrix}
  $$

  $$
  \begin{aligned}
  L_{\mathrm{eff} }&=\frac12(m+M)\dot r^2+\frac12 M(l-r)^2\dot\theta^2-\frac{J^2}{2mr^2}+Mg(l-r)\cos\theta\\
  &\approx\frac12(m+M)\dot\eta_1^2+\frac12 M(l-r_0)^2\dot\eta_2^2-\frac12\frac{3J^2}{mr_0^4}\eta_1^2-\frac12 Mg(l-r_0)\eta_2^2
  \end{aligned}
  $$

  $$
  \omega_1^2=\frac{3J^2}{m(m+M)r_0^4}=\frac{3J^2}{m(m+M)}\Big(\frac{J^2}{mMg}\Big)^{-\frac43}=\frac{3m^{\frac13}M^{\frac43}g^{\frac43} }{J^{\frac23}(m+M)}
  \Longrightarrow\omega_1=\Big(\frac{3}{m+M}\Big)^{\frac12}\Big(\frac{mM^4g^4}{J^2}\Big)^{\frac16}
  $$

  $$
  \omega_2^2=\frac{g(l-r_0)}{(l-r_0)^2}=\frac{g}{l-r_0}\Longrightarrow\omega_2=\sqrt{\frac{g}{l-r_0} }
  $$

- **五、** （20%）
  （原题题干缺失，仅存参考解答）

  **【解答】** （8 分+4 分+8 分）

  （1）相空间的哈密顿原理

  $$
  S=\int\{p_\alpha dq_\alpha-H(t,q,p)dt\}
  $$

  取参数变换前后的作用量相等，

  $$
  p_rdr+p_\theta d\theta-Hdt\equiv p_udu+p_vdv-\tilde Hd\tau
  $$

  $$
  p_rdr+p_\theta d\theta-\Big[\frac{1}{2m}\Big(p_r^2+\frac{1}{r^2}p_\theta^2\Big)+V\Big]dt=-\frac{1}{r^2}p_udr+p_vdt-\tilde Hd\theta
  $$

  $$
  \Longrightarrow\begin{cases}p_r=-\dfrac{1}{r^2}p_u\\[1mm] p_\theta=-\tilde H\\[1mm] \dfrac{1}{2m}\Big(p_r^2+\dfrac{1}{r^2}p_\theta^2\Big)+V=-p_v\end{cases}
  $$

  第一、第三式解出

  $$
  p_\theta=\pm\sqrt{2mr^2(-p_v-V)-r^2p_r^2}
  $$

  再代入第二式得，新的哈密顿函数应该取为

  $$
  \tilde H(\tau,u,v,p_u,p_v)=-p_\theta=\mp\sqrt{2mu^{-2}(-p_v-V)-u^2p_u^2}
  $$

  不妨取正号，

  $$
  \tilde H=\sqrt{2mu^{-2}(-p_v-V)-u^2p_u^2}=\sqrt{-2mu^{-2}p_v-2m\alpha-u^2p_u^2}
  $$

  这时的坐标约定，使得粒子为顺时针旋转，

  $$
  -p_\theta=-mr^2\dot\theta=\tilde H>0\Longrightarrow\dot\theta<0
  $$

  （2）$u(\tau)$的正则方程是

  $$
  \frac{du}{d\tau}=\frac{\partial\tilde H}{\partial p_u}=\frac{-u^2p_u}{\tilde H}
  $$

  （3）$\tilde H$不含$\tau$，

  $$
  \sqrt{2mu^{-2}(-p_v-V)-u^2p_u^2}=-J
  $$

  是常数。同时$v$是循环坐标，

  $$
  p_v=-E
  $$

  是常数，代入上一个首次积分，得

  $$
  \begin{gathered}
  2mu^{-2}(E-V)-u^2p_u^2=J^2\\
  u^2p_u^2=2mu^{-2}(E-V)-J^2\\
  \Longrightarrow u^2p_u=\pm\sqrt{2m(E-V)-J^2u^2}
  \end{gathered}
  $$

  不失一般性，取远日点向近日点运动这一段考察，

  $$
  p_u=-\frac{1}{r^2}p_r=-\frac{1}{r^2}m\dot r>0
  $$

  于是正负号选择为

  $$
  u^2p_u=\sqrt{2m(E-V)-J^2u^2}
  $$

  把上式代入正则方程，

  $$
  \frac{du}{d\tau}=\frac{-u^2p_u}{\tilde H}=\frac1J\sqrt{2m(E-V)-J^2u^2}
  $$

  这个等式可变形成为

  $$
  d\tau=\frac{J\,du}{\sqrt{2m(E-V)-J^2u^2} }=\frac{J\,du}{\sqrt{2mE-(J^2+2m\alpha)u^2} }
  $$

  积分得

  $$
  \tau=\tau_0+\int_{u_0}^{u}\frac{J\,du}{\sqrt{2mE-(J^2+2m\alpha)u^2} }=\gamma\arcsin\mu u
  $$

  其中的符号

  $$
  \gamma\overset{\text{def} }{=}\frac{J}{\sqrt{J^2+2m\alpha} },\qquad \mu\overset{\text{def} }{=}\sqrt{\frac{J^2+2m\alpha}{2mE} }
  $$

  并利用了

  $$
  \int\frac{dx}{\sqrt{1-x^2} }=\arcsin x+C
  $$

  两边取正弦函数，得

  $$
  u=\frac1\mu\sin\frac{\tau-\tau_0}{\gamma}
  $$

- **六、** （10%）
  （原题题干缺失，仅存参考解答）

  **【解答】** （4 分+6 分）

  （1）质心平动动能

  $$
  T_c=\frac12 m(\dot x^2+\dot y^2+\dot z^2)
  $$

  $$
  z=\frac l2\cos\theta\Longrightarrow\dot z=-\frac12 l\sin\theta\,\dot\theta
  $$

  $$
  T_c=\frac12 m(\dot x^2+\dot y^2)+\frac18 ml^2\sin^2\theta\,\dot\theta^2
  $$

  主转动惯量

  $$
  I_1=I_2=2\int_0^{l/2}x^2\frac ml\,dx=\frac{1}{12}ml^2,\qquad I_3=0
  $$

  随体系的角速度

  $$
  \begin{aligned}
  \omega_1&=\dot\phi\sin\theta\sin\psi+\dot\theta\cos\psi\\
  \omega_2&=\dot\phi\sin\theta\cos\psi-\dot\theta\sin\psi\\
  \omega_3&=\dot\phi\cos\theta+\dot\psi
  \end{aligned}
  $$

  绕质心的转动动能

  $$
  T'=\frac12 I_1(\omega_1^2+\omega_2^2)=\frac{1}{24}ml^2\big(\sin^2\theta\,\dot\phi^2+\dot\theta^2\big)
  $$

  总动能

  $$
  \begin{aligned}
  T=T_c+T'&=\frac12 m(\dot x^2+\dot y^2)+\frac18 ml^2\sin^2\theta\,\dot\theta^2+\frac{1}{24}ml^2\big(\sin^2\theta\,\dot\phi^2+\dot\theta^2\big)\\
  &=\frac12 m(\dot x^2+\dot y^2)+\frac{1}{24}ml^2(3\sin^2\theta+1)\dot\theta^2+\frac{1}{24}ml^2\sin^2\theta\,\dot\phi^2
  \end{aligned}
  $$

  重力势能

  $$
  V=mgz=\frac12 mgl\cos\theta
  $$

  拉氏量

  $$
  L=T-V=\frac12 m(\dot x^2+\dot y^2)+\frac{1}{24}ml^2(3\sin^2\theta+1)\dot\theta^2+\frac{1}{24}ml^2\sin^2\theta\,\dot\phi^2-\frac12 mgl\cos\theta
  $$

  （2）消去循环坐标$x,y,\phi$，

  $$
  p_x=m\dot x,\qquad p_y=m\dot y,\qquad p_\phi=\frac{1}{12}ml^2\sin^2\theta\,\dot\phi\overset{\text{def} }{=}J
  $$

  $$
  \Longrightarrow\dot x=\frac{p_x}{m},\qquad\dot y=\frac{p_y}{m},\qquad\dot\phi=\frac{12J}{ml^2\sin^2\theta}
  $$

  $$
  \begin{aligned}
  L_{\mathrm{eff} }&=L-p_x\dot x-p_y\dot y-p_\phi\dot\phi\\
  &=-\frac{1}{2m}\big(p_x^2+p_y^2\big)+\frac{1}{24}ml^2(3\sin^2\theta+1)\dot\theta^2-\frac{6p_\phi^2}{ml^2\sin^2\theta}-\frac12 mgl\cos\theta
  \end{aligned}
  $$

  舍弃规范项，等效拉氏量为

  $$
  L_{\mathrm{eff} }=\frac{1}{24}ml^2(3\sin^2\theta+1)\dot\theta^2-\frac{6J^2}{ml^2\sin^2\theta}-\frac12 mgl\cos\theta
  $$
