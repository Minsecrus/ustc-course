---
title: "2021 年春季学期数学物理方程（B）期末试卷"
---

# 2021 年春季学期数学物理方程（B）期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/equations-of-mathematical-physics/2021-spring-final-b-answers) / [试题+答案](/math/equations-of-mathematical-physics/2021-spring-final-b-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/pdf/2021-spring-final-b.pdf) · [⬇️ 下载 PDF（60 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/equations-of-mathematical-physics/pdf/2021-spring-final-b.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/latex/2021-spring-final-b/2021-spring-final-b.tex)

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
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（14 分）求解定解问题： <span class="tex-math tex-display">\begin{cases}
u_{tt}=a^2u_{xx}+1, &amp; (0&lt;x&lt;l,\ t&gt;0)\\
u(t,0)=0,\ \ u_x(t,l)=0,\\
u|_{t=0}=\varphi(x),\ \ u_t|_{t=0}=\psi(x),
\end{cases}</span></p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（14 分）求解定解问题： <span class="tex-math tex-display">\begin{cases}
\Delta_2u=0, &amp; (1&lt;r&lt;e,\ 0&lt;\theta&lt;\frac{\pi}{3})\\
u|_{r=1}=0,\ \ u|_{r=e}=0,\\
u|_{\theta=0}=0,\ \ u|_{\theta=\frac{\pi}{3}}=\varphi(r),
\end{cases}</span> 这里 <span class="tex-math">(r,\theta)</span> 为极坐标，<span class="tex-math">e</span> 为自然对数底。</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（14 分）求解圆柱体上的定解问题： <span class="tex-math tex-display">\begin{cases}
\Delta_3u=0, &amp; (r=\sqrt{x^2+y^2}&lt;1,\ 0&lt;z&lt;2)\\
u|_{r=0}\ \text{有界},\ \ u|_{r=1}=0,\\
u|_{z=0}=r-r^2,\ \ u|_{z=2}=0.
\end{cases}</span></p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（14 分）(1) 将 <span class="tex-math">f(x)=1+x+x^2</span> 展开成勒让德-傅里叶级数。</p>
<p>(2) 计算积分 <span class="tex-math">\displaystyle\int_{-1}^1P'_{2019}(x)P'_{2021}(x)\,\mathrm{d}x</span>。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（16 分）对于初值问题： <span class="tex-math tex-display">\begin{cases}
u_t=u_{xx}+5u_x+f(t,x), &amp; (t&gt;0,\ -\infty&lt;x&lt;+\infty)\\
u|_{t=0}=\varphi(x).
\end{cases}</span> (1) 利用傅里叶变换求其基本解；</p>
<p>(2) 利用基本解求解以上初值问题。</p>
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
