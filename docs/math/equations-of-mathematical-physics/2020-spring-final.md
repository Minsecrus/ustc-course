---
title: "2020 年春季学期数学物理方程期末试卷"
---

# 2020 年春季学期数学物理方程期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/equations-of-mathematical-physics/2020-spring-final-answers) / [试题+答案](/math/equations-of-mathematical-physics/2020-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/pdf/2020-spring-final.pdf) · [⬇️ 下载 PDF（57 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/equations-of-mathematical-physics/pdf/2020-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/latex/2020-spring-final/2020-spring-final.tex)

</div>

## 一、（12 分）

<div class="exam-body" v-pre>
<p>对于以下初值问题： <span class="tex-math tex-display">\begin{cases}
u_{tt}=u_{xx}+f(t,x), &amp; (t&gt;0,\ -\infty&lt;x&lt;+\infty)\\
u(0,x)=3x^2,\ u_t(0,x)=0
\end{cases}</span> (1) 当 <span class="tex-math">f(t,x)=0</span> 时，求初值问题的解；</p>
<p>(2) 当 <span class="tex-math">f(t,x)=\cos 2x+x^2t^2</span> 时，求初值问题的解.</p>
</div>

## 二、（14 分）

<div class="exam-body" v-pre>
<p>求以下固有值问题的固有值和固有函数： <span class="tex-math tex-display">\begin{cases}
y''+\lambda y=0,\ (0&lt;x&lt;5)\\
y'(0)=0,\ y'(5)=0
\end{cases}</span> 并把 <span class="tex-math">f(x)=\delta(x-3)</span> 在固有函数系下展开.</p>
</div>

## 三、

<div class="exam-body" v-pre>
<p>求解混合问题： <span class="tex-math tex-display">\begin{cases}
u_{tt}=u_{xx}+e^{-x},\ (t&gt;0,\ 0&lt;x&lt;4)\\
u(t,0)=u(t,4)=0\\
u(0,x)=\sin\pi x,\quad u_t(0,x)=0
\end{cases}</span></p>
</div>

## 四、（14 分）

<div class="exam-body" v-pre>
<p>求解均匀圆柱体上的边值问题： <span class="tex-math tex-display">\begin{cases}
\Delta_3u=0, &amp; \left(r=\sqrt{x^2+y^2}&lt;2,\ 0&lt;z&lt;4\right)\\
u|_{r=0}\ \text{有限},\ u|_{r=2}=0\\
u|_{z=0}=4-r^2, &amp; u|_{z=4}=0
\end{cases}</span></p>
</div>

## 五、（14 分）

<div class="exam-body" v-pre>
<p>求解以下定解问题，其中 <span class="tex-math">(r,\theta,\varphi)</span> 为球坐标. <span class="tex-math tex-display">\begin{cases}
\Delta_3u=0, &amp; (r&gt;3,\ 0\le\theta\le\pi,\ 0\le\varphi&lt;2\pi)\\
u|_{r=3}=\cos 2\theta-3, &amp; \lim\limits_{r\to+\infty}u=2020
\end{cases}</span></p>
</div>

## 六、

<div class="exam-body" v-pre>
<p>求解初值问题 <span class="tex-math tex-display">\begin{cases}
u_t=u_{xx}+2u_x+5u, &amp; (t&gt;0,\ -\infty&lt;x&lt;+\infty)\\
u|_{t=0}=\varphi(x)
\end{cases}</span> 并求出 <span class="tex-math">\varphi(x)=4x</span> 时此问题的具体解.</p>
</div>

## 七、（14 分）

<div class="exam-body" v-pre>
<p>已知平面区域 <span class="tex-math">D=\{(x,y)\,|\,y&gt;|x|\ge0\}</span>. 记 <span class="tex-math">c</span> 为区域边界. 求区域 <span class="tex-math">D</span> 内的第一边值问题的格林函数，并利用格林函数求解以下边值问题. <span class="tex-math tex-display">\begin{cases}
\Delta_2u=0, &amp; (x,y)\in D\\
u|_c=\begin{cases}
g(x), &amp; \text{当}x\ge0\\
0, &amp; \text{当}x&lt;0
\end{cases}
\end{cases}</span></p>
</div>

## 参考公式

<div class="exam-body" v-pre>
<p>1. 拉普拉斯算子 <span class="tex-math">\Delta_3</span> 在各个坐标系下的表达形式 <span class="tex-math tex-display">\begin{align*}
\Delta_3&amp;=\frac{\partial^2}{\partial x^2}+\frac{\partial^2}{\partial y^2}+\frac{\partial^2}{\partial z^2}=\frac1r\frac{\partial}{\partial r}\left(r\frac{\partial}{\partial r}\right)+\frac1{r^2}\frac{\partial^2}{\partial\theta^2}+\frac{\partial^2}{\partial z^2}\\
&amp;=\frac1{r^2}\frac{\partial}{\partial r}\left(r^2\frac{\partial}{\partial r}\right)+\frac1{r^2\sin\theta}\frac{\partial}{\partial\theta}\left(\sin\theta\frac{\partial}{\partial\theta}\right)+\frac1{r^2\sin^2\theta}\frac{\partial^2}{\partial\varphi^2}
\end{align*}</span></p>
<p>2. 若 <span class="tex-math">\omega</span> 是 <span class="tex-math">J_\nu(\omega a)=0</span> 的一个正根，则有模平方 <span class="tex-math tex-display">N_{\nu1}^2=\|J_\nu(\omega x)\|_1^2=\frac{a^2}{2}J_{\nu+1}^2(\omega a)</span> 若 <span class="tex-math">\omega</span> 是 <span class="tex-math">J'_\nu(\omega a)=0</span> 的一个正根，则有模平方 <span class="tex-math tex-display">N_{\nu2}^2=\|J_\nu(\omega x)\|_2^2=\frac12\left[a^2-\frac{\nu^2}{\omega^2}\right]J_\nu^2(\omega a)</span> 递推公式 <span class="tex-math tex-display">\begin{gather*}
\frac{d}{dx}\left(x^\nu J_\nu(x)\right)=x^\nu J_{\nu-1}(x),\quad \frac{d}{dx}\left(\frac{J_\nu(x)}{x^\nu}\right)=-\frac{J_{\nu+1}(x)}{x^\nu}\\
2J'_\nu(x)=J_{\nu-1}(x)-J_{\nu+1}(x),\quad \frac{2\nu}{x}J_\nu(x)=J_{\nu-1}(x)+J_{\nu+1}(x)
\end{gather*}</span></p>
<p>3. 勒让德多项式 <span class="tex-math tex-display">P_n(x)=\frac1{2^nn!}\frac{d^n}{dx^n}\left(x^2-1\right)^n,\ n=0,1,2,3,\ldots</span> 母函数 <span class="tex-math tex-display">\left(1-2xt+t^2\right)^{-\frac12}=\sum_{n=0}^{+\infty}P_n(x)t^n</span> 递推公式 <span class="tex-math tex-display">P'_{n+1}(x)-P'_{n-1}(x)=(2n+1)P_n(x)</span></p>
<p>4. <span class="tex-math tex-display">\frac1\pi\int_0^{+\infty}e^{-a^2\lambda^2t}\cos\lambda x\,d\lambda=\frac1{2a\sqrt{\pi t}}\exp\left(-\frac{x^2}{4a^2t}\right)</span></p>
<p>5. 由 Poisson 方程第一边值问题的格林函数 <span class="tex-math">G(M;M_0)</span> 求得第一边值问题解 <span class="tex-math">u(M)</span> 的公式 <span class="tex-math tex-display">\begin{gather*}
\text{空间区域: }u(M)=-\iint_S\varphi(M_0)\frac{\partial G}{\partial\vec n}(M;M_0)\,dS+\iiint_Vf(M_0)G(M;M_0)\,dM_0\\
\text{平面区域: }u(M)=-\int_l\varphi(M_0)\frac{\partial G}{\partial\vec n}(M;M_0)\,dl+\iint_Df(M_0)G(M;M_0)\,dM_0
\end{gather*}</span></p>
</div>
