---
title: "2018 年秋季学期理论力学期末试卷（A 卷）参考解答"
---

# 2018 年秋季学期理论力学期末试卷（A 卷）参考解答

<div class="exam-links">

阅读：[试题](/physics/theoretical-mechanics/2018-fall-final-a) / **答案** / [试题+答案](/physics/theoretical-mechanics/2018-fall-final-a-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/pdf/2018-fall-final-a-answers.pdf) · [⬇️ 下载 PDF（75 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/theoretical-mechanics/pdf/2018-fall-final-a-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/latex/2018-fall-final-a/2018-fall-final-a.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/2018-fall-final-a-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/2018-fall-final-a-2.pdf)

</div>

## 一、（25 分）

(a) $\displaystyle H=\frac{p_r^2}{2m}+\frac{p_\theta^2}{2mr^2}-\frac{\alpha}{r}$ 5

(b) 由于 $\theta$ 为循环坐标，因此 $p_\theta$ 为运动常数；由于

$$
\begin{aligned}
[F,H]&=\left[F,\frac{p_r^2}{2m}+\frac{p_\theta^2}{2mr^2}-\frac{\alpha}{r}\right]
=\frac{p_r}{m}[F,p_r]+\frac{p_\theta}{mr^2}[F,p_\theta]-\frac{p_\theta^2}{mr^3}[F,r]+\frac{\alpha}{r^2}[F,r]\\
&=\frac{p_r}{m}\frac{\partial F}{\partial r}+\frac{p_\theta}{mr^2}\frac{\partial F}{\partial\theta}+\left(\frac{p_\theta^2}{mr^3}-\frac{\alpha}{r^2}\right)\frac{\partial F}{\partial p_r}
\end{aligned}
$$

因此：5

$$
[F,H]=\frac{p_r}{m}\left(\frac{p_\theta^2}{r^2}\sin\theta\right)+\frac{p_\theta}{mr^2}\left[-p_rp_\theta\sin\theta-\left(\frac{p_\theta^2}{r}-m\alpha\right)\cos\theta\right]+\left(\frac{p_\theta^2}{mr^3}-\frac{\alpha}{r^2}\right)\left(p_\theta\cos\theta\right)=0
$$

同理5

$$
\begin{aligned}
[G,H]&=\frac{p_r}{m}\frac{\partial G}{\partial r}+\frac{p_\theta}{mr^2}\frac{\partial G}{\partial\theta}+\left(\frac{p_\theta^2}{mr^3}-\frac{\alpha}{r^2}\right)\frac{\partial G}{\partial p_r}\\
&=\frac{p_r}{m}\left(-\frac{p_\theta^2}{r^2}\cos\theta\right)+\frac{p_\theta}{mr^2}\left[p_rp_\theta\cos\theta-\left(\frac{p_\theta^2}{r}-m\alpha\right)\sin\theta\right]+\left(\frac{p_\theta^2}{mr^3}-\frac{\alpha}{r^2}\right)\left(p_\theta\sin\theta\right)=0
\end{aligned}
$$

又由于 $F$ 与 $G$ 不显含时间 $t$，因此它们亦为运动常数。

(c) 由于 $\theta=\pi/2$ 处，$r=r_0$、$p_\theta=\sqrt{m\alpha r_0}$、$p_r=\varepsilon\sqrt{m\alpha/r_0}$，因此

$$
F=p_rp_\theta\cos\theta-\left(\frac{p_\theta^2}{r}-m\alpha\right)\sin\theta=0,\qquad
G=p_rp_\theta\sin\theta+\left(\frac{p_\theta^2}{r}-m\alpha\right)\cos\theta=m\alpha\varepsilon
$$

将 $F$ 和 $G$ 组合得到

$$
F\sin\theta-G\cos\theta=\frac{p_\theta^2}{r}-m\alpha\quad\Rightarrow\quad\frac{m\alpha r_0}{r}-m\alpha=-m\alpha\varepsilon\cos\theta
$$

因此轨道方程为 $\displaystyle r=\frac{r_0}{1-\varepsilon\cos\theta}$

5

## 二、（10 分）

正则变换要求

$$
\begin{aligned}
p\,\mathrm{d} q-P\,\mathrm{d} Q&=p\,\mathrm{d} q-\beta q^2\,\mathrm{d}\!\left(\frac{\alpha p}{q}\right)=p\,\mathrm{d} q-\alpha\beta q^2\left(\frac{\,\mathrm{d} p}{q}-\frac{p\,\mathrm{d} q}{q^2}\right)\\
&=(1+\alpha\beta)p\,\mathrm{d} q-\alpha\beta q\,\mathrm{d} p=\,\mathrm{d} F_1
\end{aligned}
$$

则

$$
\frac{\partial[(1+\alpha\beta)p]}{\partial p}=\frac{\partial(-\alpha\beta q)}{\partial q}
$$

即 $1+\alpha\beta=-\alpha\beta$，$\alpha\beta=-\dfrac12$ 5

或者：

$$
\frac{\partial(Q,P)}{\partial(q,p)}=1=-2\alpha\beta
$$

0.4pt

$$
\,\mathrm{d} F_1=\,\mathrm{d}\!\left(\tfrac12pq\right),\quad F_1=\tfrac12pq
$$

由已知变换得 $p=\dfrac{qQ}{\alpha}$，得生成函数

$$
F_1(q,Q)=\frac12pq=\frac{q^2Q}{2\alpha}
$$

5

## 三、（25 分）

$$
\begin{gathered}
\vec A=\frac{Br}{2}\vec e_\theta,\quad \vec A\cdot\dot{\vec r}=\frac{Br}{2}\vec e_\theta\cdot\left(\dot r\,\vec e_r+r\dot\theta\,\vec e_\theta\right)=\frac12qBr^2\dot\theta\\
L=\frac12m\left(\dot r^2+r^2\dot\theta^2\right)-\frac12kr^2+\frac12qBr^2\dot\theta
\end{gathered}
$$

5

$$
p_r=\frac{\partial L}{\partial\dot r}=m\dot r,\qquad p_\theta=\frac{\partial L}{\partial\dot\theta}=mr^2\dot\theta+\frac12qBr^2
$$

由勒让德变换得：

$$
H=\dot rp_r+\dot\theta p_\theta-L=\frac{p_r^2}{2m}+\frac{\left(p_\theta-\frac12qBr^2\right)^2}{2mr^2}+\frac12kr^2
$$

5

显然：$p_\theta=L=\mathrm{const}$。因此，母函数可以令为：

$$
S=-Et+L\theta+W_r(r)+A
$$

代入哈密顿-雅可比方程：

$$
E=\frac1{2m}\left(\frac{\,\mathrm{d} W_r}{\,\mathrm{d} r}\right)^2+\frac{\left(L-\frac12qBr^2\right)^2}{2mr^2}+\frac12kr^2
$$

解得：

$$
W_r(r)=\pm\int^r\sqrt{2mE-mkr^2-\left(L-qBr^2/2\right)^2/r^2}\,\,\mathrm{d} r
$$

5

如果：$p_\theta=L=0$，则：

$$
\dot\theta=-\frac{qB}{2m},\qquad
W_r(r)=\pm\int^r\sqrt{2mE-\left(mk+q^2B^2/4\right)r^2}\,\,\mathrm{d} r
$$

从上两式可以看出，$\theta$ 方向的运动形式为匀速转动，$r$ 方向的运动为简谐振动。5

## 四、（20 分）

1. 根据定义，我们有：

$$
a^*a=\frac{m\omega}{2}\left(x^2+\frac{p^2}{m^2\omega^2}\right)
$$

因此哈密顿量为：6

$$
H=\frac{p^2}{2m}+\frac12m\omega^2x^2=\omega a^*a
$$

2. 相应的 Poisson 括号为：9

$$
\begin{gathered}
[a,a^*]=\frac{m\omega}{2}\left[x+i\frac{p}{m\omega},\,x-i\frac{p}{m\omega}\right]=-i\\
[a,H]=\omega[a,a^*a]=\omega[a,a^*]a=-i\omega a\\
[a^*,H]=\omega[a^*,a^*a]=\omega a^*[a^*,a]=i\omega a^*
\end{gathered}
$$

3. $a(t),a^*(t)$ 随时间的演化方程为：5

$$
\frac{\,\mathrm{d} a}{\,\mathrm{d} t}=[a,H]=-i\omega a,\qquad \frac{\,\mathrm{d} a^*}{\,\mathrm{d} t}=[a^*,H]=i\omega a^*
$$

积分得到：

$$
a=a_0\mathrm{e}^{-i\omega t},\qquad a^*=a_0^*\mathrm{e}^{i\omega t}
$$

进一步得到：red{不作要求}

$$
\begin{gathered}
x=\sqrt{\frac{2}{m\omega} }\,(a+a^*)=\sqrt{\frac{2}{m\omega} }\left(a_0\mathrm{e}^{-i\omega t}+a_0^*\mathrm{e}^{i\omega t}\right)\\
p=-i\sqrt{2m\omega}\,(a-a^*)=-i\sqrt{2m\omega}\left(a_0\mathrm{e}^{-i\omega t}-a_0^*\mathrm{e}^{i\omega t}\right)
\end{gathered}
$$

## 五、（20 分）

1. 建议如下的坐标系：$z$ 轴为垂直于底面的对称轴。则计算得：

$$
I_1=I_2=\frac{3}{20}M\left(R^2+4h^2\right),\qquad I_3=\frac{3}{10}MR^2
$$

提示：尽量利用平行轴定理。

$$
I_1=\int_0^h\left[\frac14\,\mathrm{d} m\cdot r^2+\,\mathrm{d} m\cdot z^2\right],\qquad \,\mathrm{d} m=\rho\pi r^2\,\mathrm{d} z,\quad r=\frac Rhz
$$

6

2. 刚体的质心为：3

$$
l=\frac{\int_0^hz^3\,\mathrm{d} z}{\int_0^hz^2\,\mathrm{d} z}=\frac34h
$$

刚体的拉格朗日量为：6

$$
L=\frac{I_1}{2}\left(\dot\theta^2+\dot\phi^2\sin^2\theta\right)+\frac{I_3}{2}\left(\dot\psi+\dot\phi\cos\theta\right)^2-\frac34mgh\cos\theta
$$

三个守恒量分别为：

$$
\begin{gathered}
E=\frac{I_1}{2}\left(\dot\theta^2+\dot\phi^2\sin^2\theta\right)+\frac{I_3}{2}\left(\dot\psi+\dot\phi\cos\theta\right)^2+\frac34mgh\cos\theta\\
P_\phi=\frac{\partial L}{\partial\dot\phi}=\left(I_1\sin^2\theta+I_3\cos^2\theta\right)\dot\phi+I_3\cos\theta\,\dot\psi=\mathrm{const.}\\
P_\psi=\frac{\partial L}{\partial\dot\psi}=I_3\left(\dot\psi+\dot\phi\cos\theta\right)=I_3\omega_3=\mathrm{const.}
\end{gathered}
$$

3. 根据上面三个守恒量，得到 $\theta$ 方向的运动方程为：

$$
\begin{gathered}
\frac{I_1}{2}\dot\theta^2=E'-V_{\mathit{eff} }(\theta),\qquad E'=E-\frac{P_\psi^2}{2I_3}\\
V_{\mathit{eff} }(\theta)=\frac{\left(P_\phi-P_\psi\cos\theta\right)^2}{2I_1\sin^2\theta}+\frac34mgh\cos\theta
\end{gathered}
$$

均匀进动的条件为 $V_{\mathit{eff} }(\theta)$ 取极小值，即：

$$
E'=V_{\mathit{eff} }(\theta_0),\qquad \left.\frac{\,\mathrm{d} V_{\mathit{eff} }(\theta)}{\,\mathrm{d}\theta}\right|_{\theta=\theta_0}=0
$$

具体分析如下。令：

$$
\begin{gathered}
\alpha=\frac{2E'}{I_1},\quad \beta=\frac{3Mgh}{2I_1},\quad a=\frac{P_\psi}{I_1},\quad b=\frac{P_\phi}{I_1},\quad \cos\theta=u\\
\dot u^2=(1-u^2)(\alpha-\beta u)-(b-au)^2\equiv f(u)
\end{gathered}
$$

另有：

$$
\dot\phi=\frac{(b-au)}{1-u^2}
$$

由 $f(u_0)=0$，得到：

$$
\alpha-\beta u_0=\frac{(b-au_0)^2}{(1-u_0^2)}
$$

由 $f'(u_0)=0$，得到：

$$
\frac\beta2=\frac{a(b-au_0)}{(1-u_0^2)}-\frac{u_0(\alpha-\beta u_0)}{(1-u_0^2)}
$$

利用：

$$
\dot\phi_0=\frac{(b-au_0)}{1-u_0^2}
$$

得到：

$$
\frac\beta2=a\dot\phi_0-u_0\dot\phi_0^2
$$

这是关于 $\dot\phi_0$ 的二次方程，方程有解的条件是：

$$
\Delta=a^2-2\beta u_0\ge0
$$

即：

$$
\omega_3\ge\frac{\sqrt{3Mgh\cos\theta_0I_1} }{I_3}
$$

5

解法二：根据欧拉-拉格朗日方程，得到 $\theta$ 方向的运动方程为：

$$
I_1\ddot\theta=\left(I_1\cos\theta\,\dot\phi^2-I_3\omega_3\dot\phi+3Mgh/4\right)\sin\theta
$$

均匀进动时，$\ddot\theta=0$，$\theta=\theta_0$，因此，

$$
I_1\cos\theta\,\dot\phi^2-I_3\omega_3\dot\phi+3Mgh/4=0
$$

这是关于 $\dot\phi$ 的二次方程，方程有解的条件：

$$
\Delta=(I_3\omega_3)^2-3MghI_1\cos\theta_0\ge0
$$

即：

$$
\omega_3\ge\frac{\sqrt{3MghI_1\cos\theta_0} }{I_3}
$$
