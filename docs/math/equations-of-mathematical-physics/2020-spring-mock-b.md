---
title: "2020 年春季学期数学物理方程（B）模拟试卷"
---

# 2020 年春季学期数学物理方程（B）模拟试卷

<div class="exam-links">

**试题** / [答案](/math/equations-of-mathematical-physics/2020-spring-mock-b-answers) / [试题+答案](/math/equations-of-mathematical-physics/2020-spring-mock-b-with-answers) · [下载 PDF（73 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/equations-of-mathematical-physics/pdf/2020-spring-mock-b.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/latex/2020-spring-mock-b/2020-spring-mock-b.tex)

</div>

## 一、（本题 10 分）

<div class="exam-body" v-pre>
<p>求一维弦振动问题的解。 <span class="tex-math tex-display">\begin{cases}
u_{tt} = u_{xx}\ (-\infty &lt; x &lt; \infty,\ t &gt; 0)\\
u(x,-x) = \varphi(x)\\
u(x,x) = \psi(x)
\end{cases}</span></p>
</div>

## 二、（本题 10 分）

<div class="exam-body" v-pre>
<p>求右行单波方程初值问题的解。 <span class="tex-math tex-display">\begin{cases}
\dfrac{\partial u}{\partial t} + a\dfrac{\partial u}{\partial x} = 0\ (-\infty &lt; x &lt; \infty,\ t &gt; 0)\\
u(x,0) = \varphi(x)
\end{cases}</span></p>
</div>

## 三、（本题 20 分）

<div class="exam-body" v-pre>
<p>求解热传导问题的解。已知定解问题描述的是一个长为 <span class="tex-math">l</span> 的均匀杆的温度变化问题，请说明定解条件所表达的物理意义。 <span class="tex-math tex-display">\begin{cases}
u_t - a^2 u_{xx} = 0\ (0 &lt; x &lt; l,\ t &gt; 0)\\
u(0,t) - h u_x(0,t) = u_1,\ u(l,t) + h u_x(l,t) = u_2\\
u(x,0) = u_0
\end{cases}</span></p>
</div>

## 四、（本题 15 分）

<div class="exam-body" v-pre>
<p>求高维波动方程的解。 <span class="tex-math tex-display">\begin{cases}
u_{tt} = a^2\Delta u\ (0 &lt; x, y, z &lt; 1,\ t &gt; 0)\\
u(x,y,z;0) = \sin\pi x\sin\pi y\sin\pi z\\
u_t(x,y,z;0) = 0\\
u(0,y,z;t) = u(1,y,z;t) = 0\\
u(x,0,z;t) = u(x,1,z;t) = 0\\
u(x,y,0;t) = u(x,y,1;t) = 0
\end{cases}</span></p>
</div>

## 五、（本题 15 分）

<div class="exam-body" v-pre>
<p>有一个内径为 <span class="tex-math">a</span>，外径为 <span class="tex-math">2a</span> 的均匀球壳，其内、外表面温度分别为 <span class="tex-math">0</span> 和 <span class="tex-math">u_0</span>。试求球壳内的温度分布。</p>
</div>

## 六、（本题 15 分）

<div class="exam-body" v-pre>
<p>求解定解问题。 <span class="tex-math tex-display">\begin{cases}
u_{tt} = a^2\Delta_3 u\ (t &gt; 0,\ r &gt; 0)\\
u|_{r=0}\ \text{有界},\ r = \sqrt{x^2+y^2+z^2}\\
u|_{t-0} = 0,\ u_t|_{t-0} = \left(1+r^2\right)^{-2}
\end{cases}</span> <span class="exam-errata">（勘误：第三行下标 <span class="tex-math">t-0</span> 应为 <span class="tex-math">t=0</span>）</span></p>
</div>

## 七、（本题 15 分）

<div class="exam-body" v-pre>
<p>请写出定解问题对应的格林函数，并利用基本解方法求解定解问题。 <span class="tex-math tex-display">\begin{cases}
u_t - a^2 u_{xx} = A\sin\omega t\ (0 &lt; x &lt; l,\ t &gt; 0)\\
u_x|_{x=0} = 0,\ u_x|_{x=l} = 0\\
u|_{t=0} = 0
\end{cases}</span></p>
</div>

## 参考公式

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>拉普拉斯算子 <span class="tex-math">\Delta_3</span> 在各个坐标系下的表达形式 <span class="tex-math tex-display">\begin{aligned}
\Delta_3 &amp;= \frac{\partial^2}{\partial x^2} + \frac{\partial^2}{\partial y^2} + \frac{\partial^2}{\partial z^2} = \frac{1}{r}\frac{\partial}{\partial r}\left(r\frac{\partial}{\partial r}\right) + \frac{1}{r^2}\frac{\partial^2}{\partial\theta^2} + \frac{\partial^2}{\partial z^2}\\
&amp;= \frac{1}{r^2}\frac{\partial}{\partial r}\left(r^2\frac{\partial}{\partial r}\right) + \frac{1}{r^2\sin\theta}\frac{\partial}{\partial\theta}\left(\sin\theta\frac{\partial}{\partial\theta}\right) + \frac{1}{r^2\sin^2\theta}\frac{\partial^2}{\partial\varphi^2}
\end{aligned}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>Legendre 方程：<span class="tex-math">\left[\left(1-x^2\right)y'\right]' + \lambda y = 0</span>；<span class="tex-math">n</span> 阶 Legendre 多项式 <span class="tex-math tex-display">P_n(x) = \sum_{k=0}^{\left[\frac{n}{2}\right]}\frac{(-1)^k(2n-2k)!}{2^n k!(n-k)!(n-2k)!}x^{n-2k} = \frac{1}{2^n n!}\frac{\mathrm{d}^n}{\mathrm{d}x^n}\left(x^2-1\right)^n</span> Legendre 多项式的母函数：<span class="tex-math">\left(1-2xt+t^2\right)^{-\frac{1}{2}} = \sum_{n=0}^{\infty}P_n(x)t^n,\ |t| &lt; 1</span>；</p>
<p>Legendre 多项式的模平方：<span class="tex-math">\|P_n(x)\|^2 = \dfrac{2}{2n+1}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">\nu</span> 阶 Bessel 方程：<span class="tex-math">x^2y'' + xy' + \left(x^2-\nu^2\right)y = 0</span>；<span class="tex-math">\nu</span> 阶 Bessel 函数： <span class="tex-math tex-display">J_\nu(x) = \sum_{k=0}^{+\infty}\frac{(-1)^k}{k!\,\Gamma(k+\nu+1)}\left(\frac{x}{2}\right)^{2k+\nu};\qquad
\text{Bessel 函数的母函数：}\ e^{\frac{x}{2}\left(\zeta-\zeta^{-1}\right)} = \sum_{n=-\infty}^{+\infty}J_n(x)\zeta^n</span> Bessel 函数在三类边界条件下的模平方： <span class="tex-math tex-display">N_{\nu 1n}^2 = \frac{a^2}{2}J_{\nu+1}^2(\omega_{1n}a),\qquad
N_{\nu 2n}^2 = \frac{1}{2}\left[a^2 - \frac{\nu^2}{\omega_{2n}^2}\right]J_\nu^2(\omega_{2n}a),</span> <span class="tex-math tex-display">N_{\nu 3n}^2 = \frac{1}{2}\left[a^2 - \frac{\nu^2}{\omega_{2n}^2} + \frac{a^2\alpha^2}{\beta^2\omega_{3n}^2}\right]J_\nu^2(\omega_{3n}a)</span> <span class="exam-errata">（勘误：括号内第二项分母 <span class="tex-math">\omega_{2n}^2</span> 应为 <span class="tex-math">\omega_{3n}^2</span>）</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>傅里叶变换和逆变换：<span class="tex-math">\mathcal{F}[f](\lambda) = \int_{-\infty}^{+\infty}f(x)e^{-i\lambda x}\,\mathrm{d}x</span>；<span class="tex-math">\mathcal{F}^{-1}[F](x) = \dfrac{1}{2\pi}\int_{-\infty}^{+\infty}F(\lambda)e^{i\lambda x}\,\mathrm{d}\lambda</span> <span class="tex-math tex-display">\mathcal{F}^{-1}\left[e^{-\lambda^2}\right] = \frac{1}{2\sqrt{\pi}}e^{-\frac{x^2}{4}}</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>拉普拉斯变换：<span class="tex-math">L[f(t)] = \int_0^{+\infty}f(t)e^{-pt}\,\mathrm{d}t,\ p = \sigma + is</span>；<span class="tex-math">L\left[e^{\alpha t}\right] = \dfrac{1}{p-\alpha}</span> <span class="tex-math tex-display">L\left[t^\alpha\right] = \frac{\Gamma(\alpha+1)}{p^{\alpha+1}},\quad L[\sin t] = \frac{1}{p^2+1},\quad L[\cos t] = \frac{p}{p^2+1},\quad L\left[\frac{1}{\sqrt{\pi t}}e^{-\frac{\alpha^2}{4t}}\right] = \frac{e^{-a\sqrt{p}}}{\sqrt{p}}</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>拉普拉斯方程 <span class="tex-math">\Delta_3 u = \delta(M)</span> 的基本解：</p>
<p>二维，<span class="tex-math">U(x,y) = -\dfrac{1}{2\pi}\ln\dfrac{1}{r},\quad r = \sqrt{x^2+y^2}</span></p>
<p>三维，<span class="tex-math">U(x,y,z) = -\dfrac{1}{4\pi r},\quad r = \sqrt{x^2+y^2+z^2}</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>设 <span class="tex-math">G(M;M_0)</span> 是三维 Poisson 方程第一边值问题 <span class="tex-math tex-display">\begin{cases}
\Delta_3 u = -f(M),\ (M = (x,y,z) \in V)\\
u|s = \varphi(M)
\end{cases}</span> 对应的格林函数，则 <span class="tex-math tex-display">u(M_0) = -\iint_S\varphi(M)\frac{\partial G}{\partial n}(M;M_0)\,dS + \iiint_V f(M)G(M;M_0)\,dM\cdot\left(\text{其中}\ M_0 = (\xi,\eta,\zeta)\right)</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>积分公式 <span class="tex-math tex-display">\int_0^{+\infty}\frac{\cos\omega x}{1+x^2}\,\mathrm{d}x = \frac{\pi}{2}\mathrm{e}^{-\omega}</span></p>
</dd>
</dl>
</div>
