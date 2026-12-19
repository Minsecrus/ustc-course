---
title: "2021 年春季学期数学物理方程（B）期末试卷及参考解答"
---

# 2021 年春季学期数学物理方程（B）期末试卷及参考解答

<div class="exam-links">

[试题](/math/equations-of-mathematical-physics/2021-spring-final-b) / [答案](/math/equations-of-mathematical-physics/2021-spring-final-b-answers) / **试题+答案** · [下载 PDF（91 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/equations-of-mathematical-physics/pdf/2021-spring-final-b-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/latex/2021-spring-final-b/2021-spring-final-b.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（12 分）求解以下初值问题： <span class="tex-math tex-display">\begin{cases}
u_{tt}=9u_{xx}+f(t,x), &amp; (t&gt;0,\ -\infty&lt;x&lt;+\infty)\\
u|_{t=0}=x^3,\quad u_t|_{t=0}=\sin x.
\end{cases}</span> (1) 当 <span class="tex-math">f(t,x)=0</span> 时，求此定解问题的解；</p>
<p>(2) 当 <span class="tex-math">f(t,x)=x+xt</span> 时，求出此定解问题的解。</p>
<p><strong>【解答】</strong> (1) <span class="tex-math">f(t,x)=0</span> 时，用达朗贝尔公式 <span class="tex-math tex-display">\begin{aligned}
u&amp;=\frac12\left[(x+3t)^3+(x-3t)^3\right]+\frac{1}{2\times3}\int_{x-3t}^{x+3t}\sin\xi\,\mathrm{d}\xi\\
&amp;=x^3+27t^2x+\frac13\sin x\sin 3t \qquad (6\text{分})
\end{aligned}</span></p>
<p>(2) <span class="tex-math">f(t,x)=x+xt</span> 时，利用叠加原理设 <span class="tex-math">u=u_1+u_2</span>，其中 <span class="tex-math tex-display">\begin{cases}
u_{1tt}=9u_{1xx}, &amp; (t&gt;0,\ -\infty&lt;x&lt;+\infty)\\
u_1(0,x)=x^3,\ \ u_{1t}(0,x)=\sin x.
\end{cases}</span> <span class="tex-math tex-display">\begin{cases}
u_{2tt}=9u_{2xx}+x+xt, &amp; (t&gt;0,\ -\infty&lt;x&lt;+\infty)\\
u_2(0,x)=0,\ \ u_{2t}(0,x)=0.
\end{cases}</span> 利用冲量原理： <span class="tex-math tex-display">\begin{aligned}
u_2&amp;=\frac{1}{2\times3}\int_0^t\int_{x-3(t-\tau)}^{x+3(t-\tau)}(\xi+\xi\tau)\,\mathrm{d}\xi\,\mathrm{d}\tau
=x\int_0^t\left[(t-\tau)(1+\tau)\right]\,\mathrm{d}\tau\\
&amp;=\frac12xt^2+\frac16xt^3
\end{aligned}</span> 也可以用特解法求出 <span class="tex-math">u_2</span>。最后 <span class="tex-math tex-display">u=u_1+u_2=x^3+27t^2x+\frac13\sin x\sin3t+\frac12xt^2+\frac16xt^3 \qquad (12\text{分})</span></p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（14 分）求解定解问题： <span class="tex-math tex-display">\begin{cases}
u_{tt}=a^2u_{xx}+1, &amp; (0&lt;x&lt;l,\ t&gt;0)\\
u(t,0)=0,\ \ u_x(t,l)=0,\\
u|_{t=0}=\varphi(x),\ \ u_t|_{t=0}=\psi(x),
\end{cases}</span></p>
<p><strong>【解答】</strong> 设 <span class="tex-math">u=u_1+u_2</span>，先解 <span class="tex-math">u_1</span>（齐次问题）。固有值和固有函数为： <span class="tex-math tex-display">\lambda_n=\left[\frac{(2n+1)\pi}{2l}\right]^2,\quad X_n(x)=\sin\frac{(2n+1)\pi x}{2l},\qquad n=0,1,\cdots \quad (7\text{分})</span> 设级数解为 <span class="tex-math tex-display">u_1(t,x)=\sum_{n=0}^{+\infty}\Bigl[C_n\cos\frac{(2n+1)\pi at}{2l}+D_n\sin\frac{(2n+1)\pi at}{2l}\Bigr]\sin\frac{(2n+1)\pi x}{2l}</span> 由初始条件得 <span class="tex-math tex-display">C_n=\frac2l\int_0^l\varphi(\xi)\sin\frac{(2n+1)\pi\xi}{2l}\,\mathrm{d}\xi,</span> <span class="tex-math tex-display">D_n=\frac{4}{(2l+1)\pi a}\int_0^l\psi(\xi)\sin\frac{(2n+1)\pi\xi}{2l}\,\mathrm{d}\xi\quad (10\text{分})</span> <span class="exam-errata">（勘误：分母中 <span class="tex-math">2l+1</span> 应为 <span class="tex-math">2n+1</span>）</span> 对于 <span class="tex-math">u_2</span>（非齐次问题） <span class="tex-math tex-display">1=\sum_{n=0}^{+\infty}f_n\sin\frac{(2n+1)\pi x}{2l},\qquad f_n=\frac{4}{(2n+1)\pi},\qquad
u_2=\sum_{n=0}^{+\infty}T_n(t)\sin\frac{(2n+1)\pi x}{2l},</span> <span class="tex-math">T_n(t)</span> 满足 <span class="tex-math">T''+\lambda_na^2T=\dfrac{4}{(2n+1)\pi}</span>，<span class="tex-math">T(0)=T'(0)=0</span>， <span class="tex-math tex-display">T_n(t)=\frac{16l^2}{(2n+1)^3a^2\pi^3}-\frac{16l^2}{(2n+1)^3a^2\pi^3}\cos\frac{(2n+1)\pi at}{2l}\qquad(14\text{分})</span> 最后 <span class="tex-math">u=u_1+u_2</span>。</p>
<p>本题也可以用特解法和齐次化原理法求解。</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（14 分）求解定解问题： <span class="tex-math tex-display">\begin{cases}
\Delta_2u=0, &amp; (1&lt;r&lt;e,\ 0&lt;\theta&lt;\frac{\pi}{3})\\
u|_{r=1}=0,\ \ u|_{r=e}=0,\\
u|_{\theta=0}=0,\ \ u|_{\theta=\frac{\pi}{3}}=\varphi(r),
\end{cases}</span> 这里 <span class="tex-math">(r,\theta)</span> 为极坐标，<span class="tex-math">e</span> 为自然对数底。</p>
<p><strong>【解答】</strong> 极坐标系下， <span class="tex-math tex-display">r^2\frac{\partial^2u}{\partial^2r}+r\frac{\partial u}{\partial r}+\frac{\partial^2u}{\partial^2\theta}=0,\qquad u=R(r)\Theta(\theta),</span> <span class="tex-math tex-display">\begin{cases}
r^2R''+rR'+\lambda R=0, &amp; (1&lt;x&lt;e)\\
R(1)=R(e)=0,
\end{cases}</span> <span class="exam-errata">（勘误：区间 <span class="tex-math">1&lt;x&lt;e</span> 应为 <span class="tex-math">1&lt;r&lt;e</span>）</span> <span class="tex-math tex-display">\lambda_n=(n\pi)^2,\quad R_n(r)=\sin(n\pi\ln r)\qquad(8\text{分})</span> <span class="tex-math tex-display">\Theta_n(\theta)=C_n\cosh n\pi\theta+D_n\sinh n\pi\theta,</span> <span class="tex-math tex-display">u(r,\theta)=\sum_{n=1}^{+\infty}(C_n\sinh n\pi\theta+D_n\cosh n\pi\theta)\sin(n\pi\ln r),</span> <span class="tex-math tex-display">C_n=0,\quad D_n=\frac{2}{\sinh\frac{n\pi^2}{3}}\int_1^e\varphi(r)\sin(n\pi\ln r)\frac1r\,\mathrm{d}r\qquad(8\text{分})</span></p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（14 分）求解圆柱体上的定解问题： <span class="tex-math tex-display">\begin{cases}
\Delta_3u=0, &amp; (r=\sqrt{x^2+y^2}&lt;1,\ 0&lt;z&lt;2)\\
u|_{r=0}\ \text{有界},\ \ u|_{r=1}=0,\\
u|_{z=0}=r-r^2,\ \ u|_{z=2}=0.
\end{cases}</span></p>
<p><strong>【解答】</strong> 使用柱坐标，并注意到泛定方程和定解条件不显含 <span class="tex-math">\theta</span>，可设 <span class="tex-math">u=u(r,z)</span>，对应柱标方程为 <span class="tex-math tex-display">\frac{\partial^2u}{\partial r^2}+\frac1r\frac{\partial u}{\partial r}+\frac{\partial^2u}{\partial z^2}=0</span> 用分离变量 <span class="tex-math">u=R(r)Z(z)</span>，代入方程和边界条件，得 Bessel 方程固有值问题 <span class="tex-math tex-display">\begin{cases}
r^2R''+rR'+\lambda r^2R=0\\
R(0)\ \text{有界},\ \ R(1)=0
\end{cases}</span> 和方程 <span class="tex-math">Z''-\lambda Z=0</span>。</p>
<p>解固有值问题得到：固有值 <span class="tex-math">\lambda_n=\omega_n^2</span>，固有函数 <span class="tex-math">J_0(\omega_nr)</span>，而 <span class="tex-math">\omega_n</span> 是 <span class="tex-math">J_0(x)=0</span> 的第 <span class="tex-math">n</span> 个正根。相应地：<span class="tex-math">Z_n(z)=C_n\mathrm{ch}\,\omega_nz+D_n\mathrm{sh}\,\omega_nz</span>。设 <span class="tex-math tex-display">u(r,z)=\sum_{n=1}^{+\infty}\left(C_n\mathrm{ch}\,\omega_nz+D_n\mathrm{sh}\,\omega_nz\right)J_0(\omega_nr)\qquad(9\text{分})</span> <span class="tex-math tex-display">u(r,0)=\sum_{n=1}^{+\infty}C_nJ_0(\omega_nx)=r-r^2,</span> <span class="exam-errata">（勘误：<span class="tex-math">J_0(\omega_nx)</span> 应为 <span class="tex-math">J_0(\omega_nr)</span>）</span> <span class="tex-math tex-display">u(r,2)=\sum_{n=1}^{+\infty}\left(C_n\mathrm{ch}\,2\omega_n+D_n\mathrm{sh}\,2\omega_n\right)J_0(\omega_nr)=0</span> 这样得到 <span class="tex-math">D_n=-\dfrac{\mathrm{ch}\,2\omega_n}{\mathrm{sh}\,2\omega_n}C_n</span>，而 <span class="tex-math tex-display">\begin{aligned}
C_n&amp;=\frac{\int_0^1r(r-r^2)J_0(\omega_nr)\,\mathrm{d}r}{N_{01}^2}
=\frac{1}{N_{01}^2}\frac{1}{\omega_n^2}\int_0^{\omega_n}t\left(\frac{t}{\omega_n}-\frac{t^2}{\omega_n^2}\right)J_0(t)\,\mathrm{d}t\\
&amp;=\frac{1}{N_{01}^2\omega_n^2}\left[\Bigl(\frac{t}{\omega_n}-\frac{t^2}{\omega_n^2}\Bigr)tJ_1(t)\Big|_0^{\omega_n}-\int_0^{\omega_n}\Bigl(\frac{1}{\omega_n}-\frac{2t}{\omega_n^2}\Bigr)tJ_1(t)\,\mathrm{d}t\right]\\
&amp;=\frac{8}{\omega_n^3J_1(\omega_n)}-\frac{2}{\omega_n^3J_1^2(\omega_n)}\int_0^{\omega_n}J_0(t)\,\mathrm{d}t\qquad(14\text{分})
\end{aligned}</span></p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（14 分）(1) 将 <span class="tex-math">f(x)=1+x+x^2</span> 展开成勒让德-傅里叶级数。</p>
<p>(2) 计算积分 <span class="tex-math">\displaystyle\int_{-1}^1P'_{2019}(x)P'_{2021}(x)\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> (1) 设 <span class="tex-math tex-display">1+x+x^2=C_0P_0(x)+C_1P_1(x)+C_2P_2(x),</span> <span class="tex-math tex-display">P_2=\frac23,\quad P_1=1,\quad P_0=\frac43\qquad(7\text{分})</span> <span class="exam-errata">（勘误：<span class="tex-math">P_2,P_1,P_0</span> 应为系数 <span class="tex-math">C_2,C_1,C_0</span>）</span></p>
<p>(2) <span class="tex-math tex-display">\begin{aligned}
\int_{-1}^1P'_{2019}(x)P'_{2021}(x)\,\mathrm{d}x&amp;=\int_{-1}^1P'_{2019}(x)\,\mathrm{d}P_{2021}(x)\\
&amp;=P'_{2019}(x)P_{2021}(x)\Big|_{-1}^1-\int_{-1}^1P'_{2019}(x)P_{2021}(x)\,\mathrm{d}x\\
&amp;=P'_{2019}(1)+P'_{2019}(-1)-0=2019\times2020=4078380
\end{aligned}</span> <span class="tex-math tex-display">P'_{2019}(1)-P'_{2017}(1)=(2\times2019+1)P_{2018}(1)</span></p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（16 分）对于初值问题： <span class="tex-math tex-display">\begin{cases}
u_t=u_{xx}+5u_x+f(t,x), &amp; (t&gt;0,\ -\infty&lt;x&lt;+\infty)\\
u|_{t=0}=\varphi(x).
\end{cases}</span> (1) 利用傅里叶变换求其基本解；</p>
<p>(2) 利用基本解求解以上初值问题。</p>
<p><strong>【解答】</strong> (1) <span class="tex-math tex-display">\begin{cases}
u_t=u_{xx}+5u_x, &amp; (t&gt;0,\ -\infty&lt;x&lt;+\infty)\\
u|_{t=0}=\delta(x).
\end{cases}</span> 作 Fourier 变换： <span class="tex-math tex-display">\begin{cases}
\overline{u}_t=-\lambda^2\overline{u}+5i\lambda\overline{u}, &amp; t&gt;0,\\
\overline{u}(0,\lambda)=1,
\end{cases}</span> 解得 <span class="tex-math tex-display">\overline{u}=e^{(-\lambda^2+5i\lambda)t}\qquad(6\text{分})</span> 由于 <span class="tex-math">F^{-1}[e^{-\lambda^2t}]=\frac{1}{2\sqrt{\pi t}}\exp\{-\frac{x^2}{4t}\}</span>，所以 <span class="tex-math tex-display">\begin{aligned}
F^{-1}[e^{-\lambda^2t+5i\lambda t}]&amp;=\frac{1}{2\pi}\int_{-\infty}^{+\infty}e^{-\lambda^2t+5i\lambda t}e^{i\lambda x}\,\mathrm{d}\lambda
=\frac{1}{2\pi}\int_{-\infty}^{+\infty}e^{-\lambda^2t}e^{i\lambda(x+5t)}\,\mathrm{d}\lambda\\
&amp;=\frac{1}{2\sqrt{\pi t}}\exp\Bigl\{-\frac{(x+5t)^2}{4t}\Bigr\},
\end{aligned}</span> (2) 因此 <span class="tex-math tex-display">u(t,x)=\varphi(x)*\frac{1}{2\sqrt{\pi t}}e^{-\frac{(x+5t)^2}{4t}}+\int_0^t\frac{1}{2\sqrt{\pi(t-\tau)}}e^{-\frac{(x+5(t-\tau))^2}{4(t-\tau)}}*f(\tau,x)\,\mathrm{d}\tau\qquad(16\text{分})</span></p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>（16 分）设半空间 <span class="tex-math">V=\{(x,y,z)\mid x&gt;1,\ y,z\in\mathbb{R}\}</span>，</p>
<p>(1) 用镜像法求出 <span class="tex-math">V</span> 内的格林函数 <span class="tex-math">\begin{cases}
\Delta_3G=-\delta(M-M_0) &amp; (M,\ M_0\in V)\\
G|_{x=1}=0,
\end{cases}</span></p>
<p>(2) 求解定解问题 <span class="tex-math">\begin{cases}
u_{xx}+u_{yy}+9u_{zz}=0 &amp; (x&gt;0)\\
u|_{x=0}=\varphi(y,z),
\end{cases}</span></p>
<p><strong>【解答】</strong> (1) 利用镜像法，<span class="tex-math">M_0=(\xi,\eta,\zeta)</span>，<span class="tex-math">M_1=(2-\xi,\eta,\zeta)</span>，而 <span class="tex-math">M=(x,y,z)</span>。这样格林函数 <span class="tex-math tex-display">\begin{aligned}
G&amp;=\frac{1}{4\pi r(M,M_0)}-\frac{1}{4\pi r(M,M_1)}\\
&amp;=\frac{1}{4\pi}\Bigl[\frac{1}{[(x-\xi)^2+(\eta-y)^2+(\zeta-z)^2]^{\frac32}}-\frac{1}{[(x+\xi-2)^2+(\eta-y)^2+(\zeta-z)^2]^{\frac32}}\Bigr]
\end{aligned}</span> <span class="exam-errata">（勘误：分母指数 <span class="tex-math">\frac{3}{2}</span> 应为 <span class="tex-math">\frac{1}{2}</span>）</span></p>
<p>(2) 设 <span class="tex-math">z'=\dfrac z3</span>， <span class="tex-math tex-display">\begin{cases}
u_{xx}+u_{yy}+u_{z'z'}=0 &amp; (x&gt;0)\\
u|_{x=0}=\varphi(y,3z'),
\end{cases}</span> <span class="tex-math tex-display">u(\xi,\eta,\zeta)=\frac{1}{2\pi}\int_{-\infty}^{+\infty}\int_{-\infty}^{+\infty}\frac{\varphi(y,3z')\xi}{[\xi^2+(\eta-y)^2+(\zeta-z')^2]^{\frac32}}\,\mathrm{d}y\,\mathrm{d}z'</span></p>
</dd>
</dl>
</div>

## 参考公式

<div class="exam-body" v-pre>
<p>1) 直角坐标系：<span class="tex-math">\Delta_3u=\dfrac{\partial^2u}{\partial x^2}+\dfrac{\partial^2u}{\partial y^2}+\dfrac{\partial^2u}{\partial z^2}</span>， 柱坐标系：<span class="tex-math">\Delta_3u=\dfrac1r\dfrac{\partial}{\partial r}\Bigl(r\dfrac{\partial u}{\partial r}\Bigr)+\dfrac{1}{r^2}\dfrac{\partial^2u}{\partial\theta^2}+\dfrac{\partial^2u}{\partial z^2}</span>，</p>
<p>球坐标系：<span class="tex-math">\Delta_3u=\dfrac{1}{r^2}\dfrac{\partial}{\partial r}\Bigl(r^2\dfrac{\partial u}{\partial r}\Bigr)+\dfrac{1}{r^2\sin\theta}\dfrac{\partial}{\partial\theta}\Bigl(\sin\theta\dfrac{\partial u}{\partial\theta}\Bigr)+\dfrac{1}{r^2\sin^2\theta}\dfrac{\partial^2u}{\partial\varphi^2}</span>。</p>
<p>2) 若 <span class="tex-math">\omega</span> 是 <span class="tex-math">J_\nu(\omega a)=0</span> 的一个正根，则有模平方 <span class="tex-math">N_{\nu1}^2=\|J_\nu(\omega x)\|_1^2=\dfrac{a^2}{2}J_{\nu+1}^2(\omega a)</span>。</p>
<p>若 <span class="tex-math">\omega</span> 是 <span class="tex-math">J'_\nu(\omega a)=0</span> 的一个正根，则有模平方 <span class="tex-math">N_{\nu2}^2=\|J_\nu(\omega x)\|_2^2=\dfrac12\Bigl[a^2-\dfrac{\nu^2}{\omega^2}\Bigr]J_\nu^2(\omega a)</span>。</p>
<p>递推公式： <span class="tex-math tex-display">\frac{\mathrm{d}}{\mathrm{d}x}\bigl(x^\nu J_\nu(x)\bigr)=x^\nu J_{\nu-1}(x),\qquad
\frac{\mathrm{d}}{\mathrm{d}x}\left(\frac{J_\nu(x)}{x^\nu}\right)=-\frac{J_{\nu+1}(x)}{x^\nu},</span> <span class="tex-math tex-display">2J'_\nu(x)=J_{\nu-1}(x)-J_{\nu+1}(x),\qquad \frac{2\nu}{x}J_\nu(x)=J_{\nu-1}(x)+J_{\nu+1}(x).</span></p>
<p>3) 勒让德多项式：<span class="tex-math">P_n(x)=\dfrac{1}{2^nn!}\dfrac{\mathrm{d}^n}{\mathrm{d}x^n}(x^2-1)^n</span>，<span class="tex-math">n=0,1,2,3,\ldots</span></p>
<p>母函数：<span class="tex-math">(1-2xt+t^2)^{-\frac12}=\displaystyle\sum_{n=0}^{+\infty}P_n(x)t^n</span>，递推公式：<span class="tex-math">P'_{n+1}(x)-P'_{n-1}(x)=(2n+1)P_n(x)</span>。</p>
<p>4) <span class="tex-math">\displaystyle\frac1\pi\int_0^{+\infty}e^{-a^2\lambda^2t}\cos\lambda x\,\mathrm{d}\lambda=\frac{1}{2a\sqrt{\pi t}}\exp\Bigl(-\frac{x^2}{4a^2t}\Bigr)</span></p>
<p>5) 由 Poisson 方程第一边值问题的格林函数 <span class="tex-math">G(M;M_0)</span>，求得第一边值问题解 <span class="tex-math">u(M)</span> 的公式：</p>
<p>空间区域：<span class="tex-math">\displaystyle u(M)=-\iint_S\varphi(M_0)\frac{\partial G}{\partial\vec n}(M;M_0)\,\mathrm{d}S+\iiint_Vf(M_0)G(M;M_0)\,\mathrm{d}M_0</span>，</p>
<p>平面区域：<span class="tex-math">\displaystyle u(M)=-\int_l\varphi(M_0)\frac{\partial G}{\partial\vec n}(M;M_0)\,\mathrm{d}l+\iint_Df(M_0)G(M;M_0)\,\mathrm{d}M_0</span>。</p>
</div>
