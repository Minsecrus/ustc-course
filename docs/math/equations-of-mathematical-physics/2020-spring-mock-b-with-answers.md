---
title: "2020 年春季学期数学物理方程（B）模拟试卷及参考解答"
---

# 2020 年春季学期数学物理方程（B）模拟试卷及参考解答

<div class="exam-links">

[试题](/math/equations-of-mathematical-physics/2020-spring-mock-b) / [答案](/math/equations-of-mathematical-physics/2020-spring-mock-b-answers) / **试题+答案** · [下载 PDF（108 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/equations-of-mathematical-physics/pdf/2020-spring-mock-b-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/latex/2020-spring-mock-b/2020-spring-mock-b.tex)

</div>

## 一、（本题 10 分）

<div class="exam-body" v-pre>
<p>求一维弦振动问题的解。 <span class="tex-math tex-display">\begin{cases}
u_{tt} = u_{xx}\ (-\infty &lt; x &lt; \infty,\ t &gt; 0)\\
u(x,-x) = \varphi(x)\\
u(x,x) = \psi(x)
\end{cases}</span></p>
<p><strong>【解答】</strong> 解：泛定方程的通解为： <span class="tex-math tex-display">u(x,t) = f_1(x+t) + f_2(x-t)</span> 由定解条件可知： <span class="tex-math tex-display">\begin{aligned}
f_1(0) + f_2(2x) &amp;= \varphi(x)\\
f_1(2x) + f_2(0) &amp;= \psi(x)
\end{aligned}</span> ……（5 分）</p>
<p>令 <span class="tex-math">2x = y</span>，则上式变为： <span class="tex-math tex-display">\begin{cases}
f_1(0) + f_2(y) = \varphi\left(\frac{y}{2}\right)\\
f_1(y) + f_2(0) = \psi\left(\frac{y}{2}\right)
\end{cases}</span> 其中，<span class="tex-math">-\infty &lt; y &lt; \infty</span>，上述方程可化为： <span class="tex-math tex-display">\begin{cases}
f_1(y) = \psi\left(\frac{y}{2}\right) - f_2(0)\\
f_2(y) = \varphi\left(\frac{y}{2}\right) - f_1(0)
\end{cases}</span> 所以， <span class="tex-math tex-display">f_1(x+t) = \psi\left(\tfrac{x+t}{2}\right) - f_1(0),\quad f_2(x-t) = \varphi\left(\tfrac{x-t}{2}\right) - f_2(0)</span> 因此： <span class="tex-math tex-display">u(x,t) = \psi\left(\tfrac{x+t}{2}\right) + \varphi\left(\tfrac{x-t}{2}\right) - [f_1(0) + f_2(0)]</span> 在上述解得关于 <span class="tex-math">f_1(y)</span> 和 <span class="tex-math">f_2(y)</span> 的等式中令 <span class="tex-math">y = 0</span> 可得： <span class="tex-math tex-display">f_1(0) + f_2(0) = \tfrac{1}{2}[\varphi(0) + \psi(0)]</span> 所以，此定解问题的解为： <span class="tex-math tex-display">u(x,t) = \psi\left(\tfrac{x+t}{2}\right) + \varphi\left(\tfrac{x-t}{2}\right) + \frac{\varphi(0)+\psi(0)}{2}</span> ……（10 分）</p>
</div>

## 二、（本题 10 分）

<div class="exam-body" v-pre>
<p>求右行单波方程初值问题的解。 <span class="tex-math tex-display">\begin{cases}
\dfrac{\partial u}{\partial t} + a\dfrac{\partial u}{\partial x} = 0\ (-\infty &lt; x &lt; \infty,\ t &gt; 0)\\
u(x,0) = \varphi(x)
\end{cases}</span></p>
<p><strong>【解答】</strong> 解：将泛定方程两边分别对 <span class="tex-math">t</span> 和 <span class="tex-math">x</span> 求导，得 <span class="tex-math tex-display">\begin{aligned}
u_{tt} + a u_{xt} &amp;= 0\\
u_{tx} + a u_{xx} &amp;= 0
\end{aligned}</span> 整理两个等式得一维波动方程： <span class="tex-math tex-display">u_{tt} - a^2 u_{xx} = 0</span> 方程的通解为： <span class="tex-math tex-display">u(x,t) = f_1(x+at) + f_2(x-at)</span> ……（5 分）</p>
<p>将通解带入原泛定方程中，得： <span class="tex-math tex-display">a f_1'(x+at) - a f_2'(x-at) + a f_1'(x+at) + a f_2'(x-at) = 0</span> 即： <span class="tex-math tex-display">2a f_1'(x+at) = 0</span> 由此可得： <span class="tex-math tex-display">f_1(x+at) = C</span> 将通解带入定解条件中，得： <span class="tex-math tex-display">f_1(x) + f_2(x) = \varphi(x)</span> 即： <span class="tex-math tex-display">f_2(x) = \varphi(x) - f_1(x)</span> 因此可得： <span class="tex-math tex-display">f_2(x-at) = \varphi(x-at) - C</span> 将 <span class="tex-math">f_1(x+at) = C</span> 和 <span class="tex-math">f_2(x-at) = \varphi(x-at) - C</span> 带入方程通解得： <span class="tex-math tex-display">u(x,t) = \varphi(x-at)</span> ……（10 分）</p>
</div>

## 三、（本题 20 分）

<div class="exam-body" v-pre>
<p>求解热传导问题的解。已知定解问题描述的是一个长为 <span class="tex-math">l</span> 的均匀杆的温度变化问题，请说明定解条件所表达的物理意义。 <span class="tex-math tex-display">\begin{cases}
u_t - a^2 u_{xx} = 0\ (0 &lt; x &lt; l,\ t &gt; 0)\\
u(0,t) - h u_x(0,t) = u_1,\ u(l,t) + h u_x(l,t) = u_2\\
u(x,0) = u_0
\end{cases}</span></p>
<p><strong>【解答】</strong> 解：首先求解定解问题。根据定解问题可知，利用分离变量法求解。由于边界条件非齐次，所以先将边界条件齐次化</p>
<p>令： <span class="tex-math tex-display">u(x,t) = v(x,t) + w(x,t)</span> 其中， <span class="tex-math tex-display">w(x,t) = \frac{u_2-u_1}{l+2h}(h+x) + u_2</span> <span class="exam-errata">（勘误：上式末尾常数项应为 <span class="tex-math">+u_1</span>）</span> ……（5 分）</p>
<p>则，<span class="tex-math">v(x,t)</span> 满足定解问题： <span class="tex-math tex-display">\begin{cases}
v_t - a^2 v_{xx} = 0\\
v(0,t) - h v_x(0,t) = 0\\
v(l,t) + h v_x(l,t) = 0\\
v(x,0) = u_0 - u_2 + \dfrac{u_1-u_2}{l+2h}(h+x)
\end{cases}</span> 分离变量得固有值问题和关于 <span class="tex-math">t</span> 的常微分方程： <span class="tex-math tex-display">\begin{cases}
X'' + \lambda X = 0\\
X(0) - hX'(0) = 0,\ X(l) + hX'(l) = 0\\
T'(t) + \lambda a^2 T(t) = 0
\end{cases}</span> ……（10 分）</p>
<p>由施刘定理可知，由可数个非负固有值 <span class="tex-math">\lambda</span> 满足： <span class="tex-math tex-display">\tan\sqrt{\lambda}\,l = \frac{2h\sqrt{\lambda}}{h^2\lambda - 1}</span> 进一步得固有函数： <span class="tex-math tex-display">X_n(x) = \sin\sqrt{\lambda_n}\,x + h\sqrt{\lambda_n}\cos\sqrt{\lambda_n}\,x</span> 将固有值带入关于 <span class="tex-math">t</span> 的常微分方程并解之得： <span class="tex-math tex-display">T_n(t) = a_n \mathrm{e}^{-\lambda_n a^2 t}</span> 整理得形式解： <span class="tex-math tex-display">v(x,t) = \sum_{n=1}^{\infty} a_n \mathrm{e}^{-\lambda_n a^2 t}\left(\sin\sqrt{\lambda_n}\,x + h\sqrt{\lambda_n}\cos\sqrt{\lambda_n}\,x\right)</span> ……（15 分）</p>
<p>将定解条件在固有函数系上展开，并比较对应项系数得： <span class="tex-math tex-display">\begin{aligned}
a_n &amp;= \frac{1}{N_n^2}\left\{\left[(u_0-u_2) + \frac{(u_1-u_2)h}{l+2h}\right]\frac{2}{\sqrt{\lambda_n}} + \frac{u_1-u_2}{l+2h}\,\frac{l}{\sqrt{\lambda_n}}\right\}\\
&amp;= \frac{2u_0+u_1-3u_2}{N_n^2\sqrt{\lambda_n}} = \frac{4u_0+2u_1-6u_2}{\sqrt{\lambda_n}\left[l(h^2\lambda_n+1)+2h\right]}
\end{aligned}</span> 带入形式解，得到关于 <span class="tex-math">v(x,t)</span> 的解。将求得的 <span class="tex-math">v(x,t)</span> 与 <span class="tex-math">w(x,t)</span> 相加，得定解问题的解： <span class="tex-math tex-display">\begin{aligned}
u(x,t) = u_2 + \frac{u_2-u_1}{l+2h}(h+x) &amp;+ \sum_{n=1}^{\infty}\frac{4u_0+2u_1-6u_2}{\sqrt{\lambda_n}\left[l(h^2\lambda_n+1)+2h\right]}\mathrm{e}^{-\lambda_n a^2 t}\\
&amp;\cdot\left(\sin\sqrt{\lambda_n}\,x + h\sqrt{\lambda_n}\cos\sqrt{\lambda_n}\,x\right)
\end{aligned}</span> ……（18 分）</p>
<p>由题意知，定解问题描述长为 <span class="tex-math">l</span> 的均匀杆的温度变化问题，由定解条件可知，表达的物理意义为：杆的初始温度为 <span class="tex-math">u_0</span>，杆的侧面绝热，两端分别与温度为 <span class="tex-math">u_1</span> 和 <span class="tex-math">u_2</span> 的介质进行热交换。</p>
<p>……（20 分）</p>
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
<p><strong>【解答】</strong> 解：由题知，利用分离变量法求解。令 <span class="tex-math tex-display">u(x,y,z;t) = X(x)Y(y)Z(z)T(t)</span> 带入方程整理得： <span class="tex-math tex-display">\frac{T''}{a^2 T} = \frac{X''}{X} + \frac{Y''}{Y} + \frac{Z''}{Z}</span> 进一步，得： <span class="tex-math tex-display">\begin{cases}
T''(t) - a^2\mu T(t) = 0\\
X''(x) - \alpha X(x) = 0\\
Y''(y) - \beta Y(y) = 0\\
Z''(z) - \gamma Z(z) = 0
\end{cases}</span> ……（5 分）</p>
<p>解关于 <span class="tex-math">x</span>、<span class="tex-math">y</span>、<span class="tex-math">z</span> 的固有值问题得： <span class="tex-math tex-display">\begin{gathered}
\alpha = -m^2\pi^2,\ X_m(x) = a_m\sin m\pi x,\ m = 1, 2, \cdots\\
\beta = -n^2\pi^2,\ Y_n(y) = b_n\sin n\pi y,\ n = 1, 2, \cdots\\
\gamma = -l^2\pi^2,\ Z_l(z) = c_l\sin l\pi z,\ l = 1, 2, \cdots
\end{gathered}</span> 将 <span class="tex-math">\mu = \alpha + \beta + \gamma = -(m^2+n^2+l^2)\pi^2</span> 带入关于 <span class="tex-math">T</span> 的常微分方程得： <span class="tex-math tex-display">T'' + a^2\left(n^2+m^2+l^2\right)T = 0</span> <span class="exam-errata">（勘误：上式漏写因子 <span class="tex-math">\pi^2</span>）</span> 记： <span class="tex-math tex-display">a^2\left(m^2+n^2+l^2\right)\pi^2 = \omega^2</span> 于是得： <span class="tex-math tex-display">T_{m,n,l}(t) = A'_{mnl}\cos\omega t + B'_{mnl}\sin\omega t</span> 因此，方程的形式解为： <span class="tex-math tex-display">u(x,y,z;t) = \sum_{m,n,l=1}^{\infty}\left(A_{mnl}\cos\omega t + B_{mnl}\sin\omega t\right)\cdot\sin m\pi x\sin n\pi y\sin l\pi z</span> ……（10 分）</p>
<p>将定解条件在固有函数系上展开，比较对应项系数，得 <span class="tex-math tex-display">A_{111} = 1,\ A_{mnl} = 0\ (m, n, l \ne 1),\ B_{mnl} = 0</span> 因此，定解问题的解为： <span class="tex-math tex-display">u(x,y,z;t) = \cos\sqrt{3}\pi at\sin\pi x\sin\pi y\sin\pi z</span> ……（15 分）</p>
</div>

## 五、（本题 15 分）

<div class="exam-body" v-pre>
<p>有一个内径为 <span class="tex-math">a</span>，外径为 <span class="tex-math">2a</span> 的均匀球壳，其内、外表面温度分别为 <span class="tex-math">0</span> 和 <span class="tex-math">u_0</span>。试求球壳内的温度分布。</p>
<p><strong>【解答】</strong> 解：首先根据问题描述写出定解问题： <span class="tex-math tex-display">\begin{cases}
\Delta u = 0,\ a &lt; r &lt; 2a\\
u|_{r=a} = 0,\ u|_{r=2a} = u_0
\end{cases}</span> ……（5 分）</p>
<p>由题意知：<span class="tex-math">u</span> 只和 <span class="tex-math">r</span> 有关，所以，定解问题可以转化为： <span class="tex-math tex-display">\begin{cases}
\dfrac{1}{r^2}\dfrac{\mathrm{d}}{\mathrm{d}r}\left(r^2\dfrac{\mathrm{d}u}{\mathrm{d}r}\right) = 0\\
u|_{r=a} = 0,\ u|_{r=2a} = u_0
\end{cases}</span> ……（10 分）</p>
<p>进而得到方程解为： <span class="tex-math tex-display">u(r,\theta) = u(r) = 2u_0\left(1 - \frac{a}{r}\right)</span> ……（15 分）</p>
<p>说明：由于问题具有对称性，因此可以直接转化为关于 <span class="tex-math">r</span> 的常微分方程求解，而不需要分离变量利用特殊函数进行求解，这一点值得注意。</p>
</div>

## 六、（本题 15 分）

<div class="exam-body" v-pre>
<p>求解定解问题。 <span class="tex-math tex-display">\begin{cases}
u_{tt} = a^2\Delta_3 u\ (t &gt; 0,\ r &gt; 0)\\
u|_{r=0}\ \text{有界},\ r = \sqrt{x^2+y^2+z^2}\\
u|_{t-0} = 0,\ u_t|_{t-0} = \left(1+r^2\right)^{-2}
\end{cases}</span> <span class="exam-errata">（勘误：第三行下标 <span class="tex-math">t-0</span> 应为 <span class="tex-math">t=0</span>）</span></p>
<p><strong>【解答】</strong> 解：由于定解问题具有对称性，只和 <span class="tex-math">r</span> 相关，所以定解问题可以写作： <span class="tex-math tex-display">\begin{cases}
u_{tt} = a^2\dfrac{1}{r^2}\dfrac{\partial}{\partial r}\left(r^2\dfrac{\partial}{\partial r}\right)u\ (t &gt; 0,\ r &gt; 0)\\
u|_{r=0}\ \text{有界},\ r = \sqrt{x^2+y^2+z^2}\\
u|_{t-0} = 0,\ u_t|_{t-0} = \left(1+r^2\right)^{-2}
\end{cases}</span> ……（3 分）</p>
<p>对 <span class="tex-math">t</span> 做拉普拉斯变换得： <span class="tex-math tex-display">L[u_{tt}] = p^2 U - pU(0,r) - u_t(0,r) = p^2 U - \left(1+r^2\right)^{-2}</span> 得到常微分方程： <span class="tex-math tex-display">p^2 U - \left(1+r^2\right)^{-2} = a^2\frac{d^2U}{dr^2} + \frac{2a^2}{r}\frac{dU}{dr}</span> ……（7 分）</p>
<p>利用常数变易法求解常微分方程，并做反变换得： <span class="tex-math tex-display">u = \frac{t}{\left[1+(r-at)^2\right]\left[1+(r+at)^2\right]}</span> ……（15 分）</p>
</div>

## 七、（本题 15 分）

<div class="exam-body" v-pre>
<p>请写出定解问题对应的格林函数，并利用基本解方法求解定解问题。 <span class="tex-math tex-display">\begin{cases}
u_t - a^2 u_{xx} = A\sin\omega t\ (0 &lt; x &lt; l,\ t &gt; 0)\\
u_x|_{x=0} = 0,\ u_x|_{x=l} = 0\\
u|_{t=0} = 0
\end{cases}</span></p>
<p><strong>【解答】</strong> 解：由题意知，格林函数满足固有值问题： <span class="tex-math tex-display">\begin{cases}
G_t - a^2 G_{xx} = \delta(x-x_0)\,\delta(t-t_0)\\
G_x|_{x=0} = 0,\ G_x|_{x=l} = 0\\
G|_{t=0} = 0
\end{cases}</span> ……（3 分）</p>
<p>利用固有函数展开法，令： <span class="tex-math tex-display">G(x,t;x_0,t_0) = \sum_{n=0}^{\infty} T_n(t)\cos\frac{n\pi}{l}x</span> 其中 <span class="tex-math">T_n(t)</span> 满足： <span class="tex-math tex-display">\begin{cases}
T_n'(t) + \dfrac{a^2n^2\pi^2}{l^2}T_n(t) = \delta(t-t_0)\dfrac{2}{l}\cos\dfrac{n\pi x_0}{l}\\
T_n(0) = 0
\end{cases}</span> 解得： <span class="tex-math tex-display">T_n(t) = \begin{cases}
\dfrac{2}{l}\cos\dfrac{n\pi x_0}{l}\,\mathrm{e}^{-\left(\frac{n\pi a}{l}\right)^2(t-t_0)}, &amp; t \ge t_0\\
0, &amp; t &lt; t_0
\end{cases}</span> 进而得到格林函数为： <span class="tex-math tex-display">G(x,t;x_0,t_0) = \begin{cases}
\dfrac{2}{l}\displaystyle\sum_{n=0}^{\infty}\cos\frac{n\pi x_0}{l}\cos\frac{n\pi x}{l}\,\mathrm{e}^{-\left(\frac{n\pi}{l}\right)^2(t-t_0)}, &amp; t \ge t_0\\
0, &amp; t &lt; t_0
\end{cases}</span> ……（10 分）</p>
<p>由定解问题形式知，解的积分表达式为： <span class="tex-math tex-display">u(x,t) = \int_0^t\int_0^l A\sin\omega t_0\, G(x,t;x_0,t_0)\,\mathrm{d}x_0\mathrm{d}t_0</span> 所以，定解问题的解为： <span class="tex-math tex-display">\begin{aligned}
u(x,t) &amp;= \int_0^t\int_0^l A\sin\omega t_0\,\frac{2}{l}\sum_{n=0}^{\infty}\cos\frac{n\pi x_0}{l}\cos\frac{n\pi x}{l}\,\mathrm{e}^{-\left(\frac{nxu}{l}\right)^2(t-t_0)}\,\mathrm{d}x_0\mathrm{d}t_0\\
&amp;= \frac{2A}{l}\sum_{n=0}^{\infty}\mathrm{e}^{-\left(\frac{m\pi a}{l}\right)^2}\cos\frac{n\pi x}{l}\int_0^t\mathrm{e}^{\left(\frac{n\pi\alpha}{l}\right)^2 t_0}\sin\omega t_0\,\mathrm{d}t_0\int_0^l\cos\frac{n\pi x_0}{l}\,\mathrm{d}x_0
\end{aligned}</span> <span class="exam-errata">（勘误：第一行指数中的 <span class="tex-math">\frac{nxu}{l}</span> 应为 <span class="tex-math">\frac{n\pi a}{l}</span>；第二行首指数应为 <span class="tex-math">-\left(\frac{n\pi a}{l}\right)^2 t</span>，积分内指数中 <span class="tex-math">\alpha</span> 应为 <span class="tex-math">a</span>）</span> 又： <span class="tex-math tex-display">\int_0^1\cos\frac{n\pi x_0}{l}\,\mathrm{d}x_0 = \begin{cases}
l, &amp; n = 0\\
0, &amp; n \ne 0
\end{cases}</span> <span class="exam-errata">（勘误：上式积分上限 <span class="tex-math">1</span> 应为 <span class="tex-math">l</span>）</span> 所以，解为： <span class="tex-math tex-display">u(x,t) = \frac{2A}{l}\int_0^t\sin\omega t_0\,\mathrm{d}t_0\cdot l = \frac{A}{\omega}(1 - \cos\omega t)</span> ……（15 分）</p>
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
