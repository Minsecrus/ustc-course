---
title: "2020 年春季学期数学物理方程（A）期末试卷及参考解答"
---

# 2020 年春季学期数学物理方程（A）期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/equations-of-mathematical-physics/2020-spring-final-a) / [答案](/math/equations-of-mathematical-physics/2020-spring-final-a-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/pdf/2020-spring-final-a-with-answers.pdf) · [⬇️ 下载 PDF（98 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/equations-of-mathematical-physics/pdf/2020-spring-final-a-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/latex/2020-spring-final-a/2020-spring-final-a.tex) · [🗂️ 原合集（第 9-15 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/raw/mathphys-equations-a-collection-2015-2021.pdf)

</div>

## 一、（10 分）

<div class="exam-body" v-pre>
<p>求解定解问题 <span class="tex-math tex-display">\begin{cases}
u_{xx} + 3u_{xy} - 4u_{yy} = 0, \\
u(x,0) = \sin 3x,\quad u_y(x,0) = 2x.
\end{cases}</span></p>
<p><strong>【解答】</strong> 特征线方程为： <span class="tex-math tex-display">\left(\frac{\,\mathrm{d}y}{\,\mathrm{d}x}\right)^2 - 3\frac{\,\mathrm{d}y}{\,\mathrm{d}x} - 4 = 0</span> 得到两个首次积分： <span class="tex-math tex-display">x + y = c_1,\quad y - 4x = c_2.</span> 作变换 <span class="tex-math">\xi = x + y,\ \eta = y - 4x</span>，方程化为： <span class="tex-math tex-display">u_{\xi\eta} = 0 \Longrightarrow u = f(\xi) + g(\eta) = f(x+y) + g(y-4x) \tag*{（5分）}</span> 代入定解条件得到： <span class="tex-math tex-display">f(x) + g(-4x) = \sin 3x,\quad f'(x) + g'(-4x) = 2x</span> 解得： <span class="tex-math tex-display">f(x) = \frac{1}{5}(\sin 3x + 4x^2 + 4c),\quad g(-4x) = \frac{1}{5}(4\sin 3x - 4x^2 - 4c)</span> 即： <span class="tex-math tex-display">f(x) = \frac{1}{5}(\sin 3x + 4x^2 + 4c),\quad g(x) = \frac{1}{5}\left(-4\sin\frac{3}{4}x - \frac{1}{4}x^2 - 4c\right)</span> 所以，原定解问题解为： <span class="tex-math tex-display">\begin{align*}
u &amp;= \frac{1}{5}\left(\sin 3(x+y) + 4(x+y)^2 + 4c\right) + \frac{1}{5}\left(-4\sin\frac{3}{4}(y-4x) - \frac{1}{4}(y-4x)^2 - 4c\right) \\
  &amp;= \frac{1}{5}\sin(3x+3y) + \frac{4}{5}\sin\left(3x - \frac{3}{4}y\right) + \frac{3}{4}y^2 + 2xy. \tag*{（10分）}
\end{align*}</span></p>
</div>

## 二、（12 分）

<div class="exam-body" v-pre>
<p>考虑如下形式的一阶线性方程：考虑如下形式的一阶线性方程：（原文如此） <span class="tex-math tex-display">\frac{\partial u}{\partial x} - y\frac{\partial u}{\partial y} = f(x,y)</span></p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>在 <span class="tex-math">f(x,y) = 0</span> 时，求方程通解。</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>在 <span class="tex-math">f(x,y) = xy</span> 时，求满足 <span class="tex-math">u(0,y) = y</span> 的特解。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 1) 在 <span class="tex-math">f(x,y) = 0</span> 时，方程为： <span class="tex-math tex-display">\frac{\partial u}{\partial x} - y\frac{\partial u}{\partial y} = 0.</span> 其特征线方程为： <span class="tex-math tex-display">\frac{\,\mathrm{d}x}{1} = \frac{\,\mathrm{d}y}{-y} \Longrightarrow y\mathrm{e}^x = c</span> 作变量替换：<span class="tex-math">\xi = \mathrm{e}^x y,\ \eta = y</span>，方程化为 <span class="tex-math">\dfrac{\partial u}{\partial \eta} = 0</span>。解得通解： <span class="tex-math tex-display">u = F(\mathrm{e}^x y) \tag*{（6分）}</span></p>
<p>2) 在 <span class="tex-math">f(x,y) = xy</span> 时，仍使用变换：<span class="tex-math">\xi = \mathrm{e}^x y,\ \eta = y</span> <span class="tex-math tex-display">-\eta\frac{\partial u}{\partial \eta} = (\ln\xi - \ln\eta)\eta \Longrightarrow \frac{\partial u}{\partial \eta} = \ln\eta - \ln\xi</span> 解得： <span class="tex-math tex-display">u = \eta\ln\eta - \eta - \eta\ln\xi + \varphi(\xi) = \varphi(\mathrm{e}^x y) - y - xy \tag*{（10分）}</span> 这样 <span class="tex-math">u(0,y) = \varphi(y) - y = y</span>，即 <span class="tex-math">\varphi(y) = 2y</span>，最后得到 <span class="tex-math tex-display">u(x,y) = 2\mathrm{e}^x y - y - xy. \tag*{（12分）}</span></p>
</div>

## 三、（12 分）

<div class="exam-body" v-pre>
<p>求以下固有值问题的固有值和固有函数。 <span class="tex-math tex-display">\begin{cases}
y'' + \lambda y = 0,\quad (0 &lt; x &lt; 20) \\
y(0) = 0,\quad y'(20) = 0.
\end{cases}</span></p>
<p><strong>【解答】</strong> 直接讨论或根据 Strum-Liouville（原文如此）定理，固有值 <span class="tex-math">\lambda &gt; 0</span>，故可令 <span class="tex-math">\lambda = \omega^2</span>，代入方程得到 <span class="tex-math tex-display">y(x) = A\cos\omega x + B\sin\omega x \tag*{（6分）}</span> 由 <span class="tex-math">y(0) = 0</span>，得出 <span class="tex-math">A = 0</span>，因此 <span class="tex-math">y(x) = B\sin\omega x</span>。再由另一边界条件 <span class="tex-math">y'(20) = B\omega\cos 20\omega = 0</span>，得出 <span class="tex-math">\cos 20\omega = 0</span>，即 <span class="tex-math tex-display">20\omega = n\pi + \frac{\pi}{2} \Longrightarrow \omega_n = \frac{n\pi + \frac{\pi}{2}}{20},\quad n = 0, 1, 2, \dots</span> <span class="tex-math tex-display">\text{固有值：}\lambda_n = \left(\frac{n\pi + \frac{\pi}{2}}{20}\right)^2,\qquad \text{固有函数：}y_n(x) = \sin\frac{n\pi + \frac{\pi}{2}}{20}x \tag*{（12分）}</span></p>
</div>

## 四、（14 分）

<div class="exam-body" v-pre>
<p>求解定解问题： <span class="tex-math tex-display">\begin{cases}
u_{tt} = 4u_{xx} - 3u,\quad (t &gt; 0,\ 0 &lt; x &lt; 5) \\
u(t,0) = u(t,5) = 0, \\
u(0,x) = \varphi(x),\quad u_t(0,x) = 0.
\end{cases}</span></p>
<p><strong>【解答】</strong> 利用分离变量，令 <span class="tex-math">u = T(t)X(x)</span>，代入方程得到 <span class="tex-math tex-display">\frac{X''(x)}{X(x)} - \frac{3}{4} = \frac{1}{4}\frac{T''(t)}{T(t)} = -\lambda</span> 并利用边界条件，得到固有值问题： <span class="tex-math tex-display">\begin{cases}
X'' + \left(\lambda - \dfrac{3}{4}\right)X = 0,\quad (0 &lt; x &lt; 5) \\
X(0) = 0,\quad X(5) = 0.
\end{cases}</span> 并相应有 <span class="tex-math">T(t)</span> 的方程：<span class="tex-math">T''(t) + 4\lambda T = 0</span>。解固有值问题得到： <span class="tex-math tex-display">\lambda_n = \left(\frac{n\pi}{5}\right)^2 + \frac{3}{4},\quad X_n(x) = \sin\frac{n\pi}{5}x,\quad n = 1, 2, \dots \tag*{（7分）}</span> 相应地 <span class="tex-math tex-display">T_n(t) = C_n\cos\left(\sqrt{\frac{4n^2\pi^2}{25} + 3}\right)t + D_n\sin\left(\sqrt{\frac{4n^2\pi^2}{25} + 3}\right)t</span> 利用叠加原理，设 <span class="tex-math tex-display">u = \sum_{n=1}^{+\infty}\left[C_n\cos\left(\sqrt{\frac{4n^2\pi^2}{25} + 3}\right)t + D_n\sin\left(\sqrt{\frac{4n^2\pi^2}{25} + 3}\right)t\right]\sin\frac{n\pi}{5}x</span> 最后利用初值条件： <span class="tex-math tex-display">u(0,x) = \sum_{n=1}^{+\infty} C_n\sin\frac{n\pi}{5}x = \varphi(x) \Longrightarrow C_n = \frac{2}{5}\int_0^5 \varphi(\xi)\sin\frac{n\pi}{5}\xi\,\mathrm{d}\xi</span> 以及 <span class="tex-math">u_t(0,x) = 0</span> 得出 <span class="tex-math">D_n = 0</span>。最后求得 <span class="tex-math tex-display">u = \sum_{n=1}^{+\infty}\left(\frac{2}{5}\int_0^5 \varphi(\xi)\sin\frac{n\pi}{5}\xi\,\mathrm{d}\xi\right)\cos\left(\sqrt{\frac{4n^2\pi^2}{25} + 3}\right)t \cdot \sin\frac{n\pi}{5}x \tag*{（14分）}</span></p>
</div>

## 五、（14 分）

<div class="exam-body" v-pre>
<p>考虑如下定解问题： <span class="tex-math tex-display">\begin{cases}
u_t = a^2\Delta_3 u,\quad (t &gt; 0,\ x^2 + y^2 &lt; R^2,\ -\infty &lt; z &lt; +\infty) \\
u\big|_{x^2 + y^2 = R^2} = u_1, \\
u\big|_{t=0} = u_1 + R^2 - x^2 - y^2,
\end{cases}</span> 其中 <span class="tex-math">a, R, u_1</span> 均为给定的常数，且 <span class="tex-math">a &gt; 0,\ R &gt; 0</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>当 <span class="tex-math">u_1 = 0</span> 时，求解上述定解问题。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>当 <span class="tex-math">u_1 = 1</span> 时，求解上述定解问题。</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 由于 <span class="tex-math">z</span> 方向无限长并且定解条件只与 <span class="tex-math">r</span> 有关，故借助柱坐标方程化为： <span class="tex-math tex-display">u_t = a^2\left[\frac{1}{r}\frac{\partial}{\partial r}\left(r\frac{\partial u}{\partial r}\right)\right]</span> 作分离变量，令 <span class="tex-math">u = T(t)H(r)</span>，得到 <span class="tex-math tex-display">\frac{T'}{a^2 T} = \frac{H'' + \frac{1}{r}H'}{H} = -\lambda</span> 结合边界条件，得零阶 Bessel 方程国有值（原文如此）问题： <span class="tex-math tex-display">\begin{cases}
r^2 H'' + r H' + \lambda r^2 H = 0 \\
H(0)\ \text{有界},\quad H(R) = 0
\end{cases}</span> 和方程 <span class="tex-math tex-display">T' + \lambda a^2 T = 0.</span> 解固有值问题得到：固有值：<span class="tex-math">\lambda_n = \omega_n^2</span>，固有函数 <span class="tex-math">J_0(\omega_n r)</span>，而 <span class="tex-math">\omega_n</span> 是 <span class="tex-math">J_0(\omega R) = 0</span> 的第 <span class="tex-math">n</span> 个正根。相应地：<span class="tex-math">T_n(t) = \mathrm{e}^{-a^2\omega_n^2 t}</span>。设 <span class="tex-math tex-display">u(t,r) = \sum_{n=1}^{+\infty} C_n \mathrm{e}^{-a^2\omega_n^2 t} J_0(\omega_n r) \tag*{（7分）}</span> 再由初值条件： <span class="tex-math tex-display">u\big|_{t=0} = \sum_{n=1}^{+\infty} C_n J_0(\omega_n r) = R^2 - r^2</span> 根据 Bessel 函数系数确定公式 <span class="tex-math tex-display">\begin{align*}
C_n &amp;= \frac{\displaystyle\int_0^R r(R^2 - r^2)J_0(\omega_n r)\,\mathrm{d}r}{N_{01n}^2}
     = \frac{1}{N_{01n}^2}\frac{1}{\omega_n^2}\int_0^{\omega_n R} t\left(R^2 - \frac{t^2}{\omega_n^2}\right)J_0(t)\,\mathrm{d}t \\
    &amp;= \frac{1}{N_{01n}^2\omega_n^2}\left[\left.\left(R^2 - \frac{t^2}{\omega_n^2}\right)t J_1(t)\right|_0^{\omega_n R} + \frac{2}{\omega_n^2}\int_0^{\omega_n R} t^2 J_1(t)\,\mathrm{d}t\right] \\
    &amp;= \frac{2}{R^2 J_1^2(\omega_n R)\omega_n^2}\cdot \frac{2}{\omega_n^2}\cdot \omega_n^2 R^2 J_2(\omega_n R)
     = \frac{4 J_2(\omega_n R)}{\omega_n^2 J_1^2(\omega_n R)}
     = \frac{8}{\omega_n^3 R J_1(\omega_n R)}
\end{align*}</span> 所以得到解 <span class="tex-math tex-display">u = \sum_{n=1}^{+\infty} \frac{8}{\omega_n^3 R J_1(\omega_n R)}\mathrm{e}^{-a^2\omega_n^2 t} J_0(\omega_n r) \tag*{（12分）}</span></p>
<p>(2) 当 <span class="tex-math">u_1 = 1</span> 时，作变换 <span class="tex-math">V = u - u_1</span>，则 <span class="tex-math">V</span> 的定解问题同情形 (1)，因此这时 <span class="tex-math tex-display">u = u_1 + V = 1 + \sum_{n=1}^{+\infty} \frac{8}{\omega_n^3 R J_1(\omega_n R)}\mathrm{e}^{-a^2\omega_n^2 t} J_0(\omega_n r) \tag*{（14分）}</span></p>
</div>

## 六、（12 分）

<div class="exam-body" v-pre>
<p><span class="tex-math">(r,\theta,\varphi)</span> 为球坐标，考虑如下定解问题： <span class="tex-math tex-display">\begin{cases}
\Delta_3 u = 0,\quad r &lt; 2, \\
u\big|_{r=2} = f(\theta).
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>当 <span class="tex-math">f(\theta) = 1 + \cos^2\theta</span> 时，求解上述定解问题。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>当 <span class="tex-math">f(\theta) = \begin{cases} 4, &amp; 0 \le \theta \le \alpha, \\ 0, &amp; \alpha &lt; \theta \le \pi \end{cases}</span> 时，求解上述定解问题。</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 由于是球内问题，因此 <span class="tex-math tex-display">u(r,\theta) = \sum_{n=0}^{+\infty} A_n r^n P_n(\cos\theta). \tag*{（4分）}</span> 而 <span class="tex-math tex-display">u\big|_{r=2} = \sum_{n=0}^{+\infty} A_n 2^n P_n(\cos\theta) = 1 + \cos^2\theta \Longrightarrow \sum_{n=0}^{+\infty} A_n 2^n P_n(x) = 1 + x^2.</span> 比较得到：<span class="tex-math">A_0 P_0(x) + 4 A_2 P_2(x) = 1 + x^2 \Longrightarrow A_0 + 4 A_2 \times \dfrac{1}{2}(3x^2 - 1) = 1 + x^2</span>。比较系数，易得：<span class="tex-math">A_0 = \dfrac{4}{3},\ A_2 = \dfrac{1}{6}</span>。这样 <span class="tex-math tex-display">u(r,\theta) = \frac{4}{3} + \frac{1}{6}r^2 P_2(\cos\theta),\quad \left(\text{或 } u(r,\theta) = \frac{4}{3} + r^2\left(\frac{1}{4}\cos^2\theta - \frac{1}{12}\right)\right). \tag*{（8分）}</span></p>
<p>(2) 同样 <span class="tex-math tex-display">u(r,\theta) = \sum_{n=0}^{+\infty} A_n r^n P_n(\cos\theta).</span> 而 <span class="tex-math tex-display">u\big|_{r=2} = \sum_{n=0}^{+\infty} A_n 2^n P_n(\cos\theta) = f(\theta) = \begin{cases} 4, &amp; 0 \le \theta \le \alpha, \\ 0, &amp; \alpha &lt; \theta \le \pi. \end{cases}</span> 因此 <span class="tex-math tex-display">A_0 = \frac{1}{2}\int_0^\pi f(\theta) P_0(\cos\theta)\sin\theta\,\mathrm{d}\theta
    = \frac{4}{2}\int_0^\alpha P_0(\cos\theta)\sin\theta\,\mathrm{d}\theta
    = 2\int_0^\alpha \sin\theta\,\mathrm{d}\theta
    = 2(1 - \cos\alpha).</span> <span class="tex-math">n \ge 1</span> 时， <span class="tex-math tex-display">\begin{align*}
A_n 2^n &amp;= \frac{2n+1}{2}\int_0^\pi f(\theta) P_n(\cos\theta)\sin\theta\,\mathrm{d}\theta
         = \frac{2n+1}{2}\int_0^\alpha 4 P_n(\cos\theta)\sin\theta\,\mathrm{d}\theta \\
        &amp;= 2\int_{\cos\alpha}^1 (2n+1) P_n(x)\,\mathrm{d}x
         = 2\int_{\cos\alpha}^1 \left(P'_{n+1}(x) - P'_{n-1}(x)\right)\,\mathrm{d}x \\
        &amp;= 2\left(P_{n-1}(\cos\alpha) - P_{n+1}(\cos\alpha)\right),
\end{align*}</span> 即 <span class="tex-math tex-display">A_n = \frac{P_{n-1}(\cos\alpha) - P_{n+1}(\cos\alpha)}{2^{n-1}},\quad n \ge 1</span> 因此 <span class="tex-math tex-display">u(r,\theta) = 2(1-\cos\alpha) + \sum_{n=1}^{+\infty} \left[\frac{P_{n-1}(\cos\alpha) - P_{n+1}(\cos\alpha)}{2^{n-1}}\right] r^n P_n(\cos\theta). \tag*{（14分，原文如此）}</span></p>
</div>

## 七、（12 分）

<div class="exam-body" v-pre>
<p>求解初值问题： <span class="tex-math tex-display">\begin{cases}
u_t = u_{xx} + 20u_x + u,\quad (t &gt; 0,\ -\infty &lt; x &lt; +\infty) \\
u\big|_{t=0} = \delta(x-2) + 3\mathrm{e}^{-x^2}.
\end{cases}</span></p>
<p><strong>【解答】</strong> 记 <span class="tex-math">\delta(x-2) + 3\mathrm{e}^{-x^2} = \varphi(x)</span>，并令 <span class="tex-math">\widehat{u}(t,\lambda) = \displaystyle\int_{-\infty}^{+\infty} u(t,x)\mathrm{e}^{-\mathrm{i}\lambda x}\,\mathrm{d}x</span>，再作 Fourier 变换得： <span class="tex-math tex-display">\begin{cases}
\widehat{u}_t = -\lambda^2 \widehat{u} + 20\mathrm{i}\lambda \widehat{u} + \widehat{u}, \\
\widehat{u}\big|_{t=0} = \widehat{\varphi}(\lambda)
\end{cases}</span> 解得： <span class="tex-math tex-display">\widehat{u} = \widehat{\varphi}(\lambda)\mathrm{e}^{(-\lambda^2 + 20\mathrm{i}\lambda + 1)t}. \tag*{（5分）}</span> 因此 <span class="tex-math tex-display">\begin{align*}
u(t,x) &amp;= \frac{1}{2\pi}\int_{-\infty}^{+\infty} \widehat{\varphi}(\lambda)\mathrm{e}^{(-\lambda^2 + 20\mathrm{i}\lambda + 1)t}\mathrm{e}^{\mathrm{i}\lambda x}\,\mathrm{d}\lambda \\
       &amp;= \mathrm{e}^t \times \frac{1}{2\pi}\int_{-\infty}^{+\infty} \widehat{\varphi}(\lambda)\mathrm{e}^{-\lambda^2 t}\mathrm{e}^{\mathrm{i}\lambda(x+20t)}\,\mathrm{d}\lambda
\end{align*}</span> 记 <span class="tex-math">h(x) = \dfrac{1}{2\pi}\displaystyle\int_{-\infty}^{+\infty} \widehat{\varphi}(\lambda)\mathrm{e}^{-\lambda^2 t}\mathrm{e}^{\mathrm{i}\lambda x}\,\mathrm{d}x</span>（原文如此），则由上式知：<span class="tex-math">u(t,x) = \mathrm{e}^t h(x+20t)</span>，而 <span class="tex-math tex-display">h(x) = F^{-1}\left[\widehat{\varphi}(\lambda)\mathrm{e}^{-\lambda^2 t}\right]
     = \varphi(x) * \frac{1}{2\sqrt{\pi t}}\exp\left\{-\frac{x^2}{4t}\right\}
     = \frac{1}{2\sqrt{\pi t}}\int_{-\infty}^{+\infty} \varphi(\xi)\exp\left\{-\frac{(x-\xi)^2}{4t}\right\}\,\mathrm{d}\xi</span> 而 <span class="tex-math tex-display">\delta(x-2) * \frac{1}{2\sqrt{\pi t}}\exp\left(-\frac{x^2}{4t}\right) = \frac{1}{2\sqrt{\pi t}}\exp\left(-\frac{(x-2)^2}{4t}\right)</span> <span class="tex-math tex-display">\mathrm{e}^{-x^2} * \frac{1}{2\sqrt{\pi t}}\exp\left\{-\frac{x^2}{4t}\right\} = \frac{1}{\sqrt{1+4t}}\mathrm{e}^{-\frac{1}{1+4t}x^2}</span> 这样 <span class="tex-math tex-display">u(t,x) = \mathrm{e}^t h(x+20t) = \frac{\mathrm{e}^t}{2\sqrt{\pi t}}\exp\left(-\frac{(x-2+20t)^2}{4t}\right) + \frac{3\mathrm{e}^t}{\sqrt{1+4t}}\mathrm{e}^{-\frac{1}{1+4t}(x+20t)^2} \tag*{（12分）}</span></p>
</div>

## 八、（14 分）

<div class="exam-body" v-pre>
<p>已知空间区域 <span class="tex-math">V = \{(x,y,z) \mid x &gt; 0,\ y &gt; 0,\ -\infty &lt; z &lt; +\infty\}</span>，求 <span class="tex-math">V</span> 内 Poisson 方程第一边值问题的格林函数，并求解边值问题 <span class="tex-math tex-display">\begin{cases}
\Delta_3 u = 0,\quad (x,y,z) \in V \\
u = \begin{cases}
\varphi(x,z), &amp; \text{当 } y = 0,\ x \ge 0 \\
g(y,z), &amp; \text{当 } x = 0,\ y &gt; 0
\end{cases}
\end{cases}</span></p>
<p><strong>【解答】</strong> 1) 记 <span class="tex-math">M_0 = (\xi,\eta,\zeta)</span>，利用镜像法，在 <span class="tex-math">M_0 = (\xi,\eta,\zeta)</span> 放 <span class="tex-math">+\epsilon</span> 点电荷，在 <span class="tex-math">M_1 = (-\xi,\eta,\zeta)</span> 放 <span class="tex-math">-\epsilon</span> 点电荷，在 <span class="tex-math">M_2 = (\xi,-\eta,\zeta)</span> 放 <span class="tex-math">-\epsilon</span> 点电荷，<span class="tex-math">M_3 = (-\xi,-\eta,\zeta)</span> 放 <span class="tex-math">+\epsilon</span> 点电荷。产生的电场的势函数叠加即为格林函数： <span class="tex-math tex-display">G = \frac{1}{4\pi r(M,M_0)} - \frac{1}{4\pi r(M,M_1)} - \frac{1}{4\pi r(M,M_2)} + \frac{1}{4\pi r(M,M_3)}</span> 其中 <span class="tex-math tex-display">\begin{gather*}
r(M,M_0) = \sqrt{(x-\xi)^2 + (y-\eta)^2 + (z-\zeta)^2},\quad r(M,M_1) = \sqrt{(x+\xi)^2 + (y-\eta)^2 + (z-\zeta)^2} \\
r(M,M_2) = \sqrt{(x-\xi)^2 + (y+\eta)^2 + (z-\zeta)^2},\quad r(M,M_3) = \sqrt{(x+\xi)^2 + (y+\eta)^2 + (z-\zeta)^2} \tag*{（7分）}
\end{gather*}</span></p>
<p>2) 对于区域在 <span class="tex-math">y = 0</span> 的边界，其外法方向 <span class="tex-math">\vec{n}_0 = (0,-1,0)</span>，则 <span class="tex-math tex-display">\left.\frac{\partial G}{\partial \vec{n}_0}\right|_{\eta=0} = -\left.\frac{\partial G}{\partial \eta}\right|_{\eta=0}</span> <span class="tex-math tex-display">\begin{align*}
\left.\frac{\partial G}{\partial \eta}\right|_{\eta=0}
&amp;= \left.\frac{1}{4\pi}\left(\frac{y-\eta}{[(x-\xi)^2+(y-\eta)^2+(z-\zeta)^2]^{\frac{3}{2}}} + \frac{y+\eta}{[(x-\xi)^2+(y+\eta)^2+(z-\zeta)^2]^{\frac{3}{2}}}\right)\right|_{\eta=0} \\
&amp;\quad + \left.\frac{1}{4\pi}\left(-\frac{y-\eta}{[(x+\xi)^2+(y-\eta)^2+(z-\zeta)^2]^{\frac{3}{2}}} - \frac{y+\eta}{[(x+\xi)^2+(y+\eta)^2+(z-\zeta)^2]^{\frac{3}{2}}}\right)\right|_{\eta=0} \\
&amp;= \frac{1}{2\pi}\left(\frac{y}{[(x-\xi)^2+y^2+(z-\zeta)^2]^{\frac{3}{2}}} - \frac{y}{[(x+\xi)^2+y^2+(z-\zeta)^2]^{\frac{3}{2}}}\right)
\end{align*}</span> 同理 <span class="tex-math tex-display">\left.\frac{\partial G}{\partial \xi}\right|_{\xi=0} = \frac{1}{2\pi}\left(\frac{x}{[x^2+(y-\eta)^2+(z-\zeta)^2]^{\frac{3}{2}}} - \frac{x}{[x^2+(y+\eta)^2+(z-\zeta)^2]^{\frac{3}{2}}}\right).</span> 最后 <span class="tex-math tex-display">\begin{align*}
&amp; u(x,y,z) = \int_{\substack{\xi=0\\(\eta&gt;0)}} g(\eta,\zeta)\frac{\partial G}{\partial \xi}\,\mathrm{d}S_0 + \int_{\substack{\eta=0\\(\xi&gt;0)}} \varphi(\xi,\zeta)\frac{\partial G}{\partial \eta}\,\mathrm{d}S_0 \\
&amp;= \frac{1}{2\pi}\int_{-\infty}^{+\infty}\,\mathrm{d}\zeta \int_0^{+\infty}\left(\frac{y}{[(x-\xi)^2+y^2+(z-\zeta)^2]^{\frac{3}{2}}} - \frac{y}{[(x+\xi)^2+y^2+(z-\zeta)^2]^{\frac{3}{2}}}\right)\varphi(\xi,\zeta)\,\mathrm{d}\xi \\
&amp;\quad + \frac{1}{2\pi}\int_{-\infty}^{+\infty}\,\mathrm{d}\zeta \int_0^{+\infty}\left(\frac{x}{[x^2+(y-\eta)^2+(z-\zeta)^2]^{\frac{3}{2}}} - \frac{x}{[x^2+(y+\eta)^2+(z-\zeta)^2]^{\frac{3}{2}}}\right)g(\eta,\zeta)\,\mathrm{d}\eta \tag*{（14分）}
\end{align*}</span></p>
</div>

## 参考公式

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>直角坐标系：<span class="tex-math">\Delta_3 u = \dfrac{\partial^2 u}{\partial x^2} + \dfrac{\partial^2 u}{\partial y^2} + \dfrac{\partial^2 u}{\partial z^2}</span>，柱坐标系：<span class="tex-math">\Delta_3 u = \dfrac{1}{r}\dfrac{\partial}{\partial r}\left(r\dfrac{\partial u}{\partial r}\right) + \dfrac{1}{r^2}\dfrac{\partial^2 u}{\partial \theta^2} + \dfrac{\partial^2 u}{\partial z^2}</span>，</p>
<p>球坐标系：<span class="tex-math">\Delta_3 u = \dfrac{1}{r^2}\dfrac{\partial}{\partial r}\left(r^2\dfrac{\partial u}{\partial r}\right) + \dfrac{1}{r^2\sin\theta}\dfrac{\partial}{\partial \theta}\left(\sin\theta\dfrac{\partial u}{\partial \theta}\right) + \dfrac{1}{r^2\sin^2\theta}\dfrac{\partial^2 u}{\partial \varphi^2}</span>。</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>Bessel 函数在三类边界条件下的模平方分别为： <span class="tex-math tex-display">N_{\nu 1n}^2 = \frac{a^2}{2} J_{\nu+1}^2(\omega_{1n}a),</span> <span class="tex-math tex-display">N_{\nu 2n}^2 = \frac{1}{2}\left[a^2 - \frac{\nu^2}{\omega_{2n}^2}\right] J_\nu^2(\omega_{2n}a),\qquad
N_{\nu 3n}^2 = \frac{1}{2}\left[a^2 - \frac{\nu^2}{\omega_{3n}^2} + \frac{a^2\alpha^2}{\beta^2\omega_{3n}^2}\right] J_\nu^2(\omega_{3n}a).</span> Bessel 函数有递推公式： <span class="tex-math tex-display">\begin{align*}
(x^\nu J_\nu)' &amp;= x^\nu J_{\nu-1}, &amp; (x^{-\nu} J_\nu)' &amp;= -x^{-\nu} J_{\nu+1}, \\
2 J'_\nu &amp;= J_{\nu-1} - J_{\nu+1}, &amp; 2\nu x^{-1} J_\nu &amp;= J_{\nu-1} + J_{\nu+1}.
\end{align*}</span></p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p><span class="tex-math">n</span> 阶 Legendre 多项式：<span class="tex-math">P_n(x) = \dfrac{1}{2^n n!}\dfrac{\,\mathrm{d}^n}{\,\mathrm{d}x^n}(x^2 - 1)^n,\ n = 0, 1, 2, 3, \dots</span>；递推公式：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">(n+1)P_{n+1}(x) - (2n+1)x P_n(x) + n P_{n-1}(x) = 0</span>，</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">n P_n(x) - x P'_n(x) + P'_{n-1}(x) = 0</span>，</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">n P_{n-1}(x) - P'_n(x) + x P'_{n-1}(x) = 0</span>，</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">P'_{n+1}(x) - P'_{n-1}(x) = (2n+1)P_n(x)</span>。</p>
</dd>
</dl>
</dd>
<dt><span>4)</span></dt>
<dd>
<p><span class="tex-math">\dfrac{1}{\pi}\displaystyle\int_0^{+\infty} \mathrm{e}^{-a^2\lambda^2 t}\cos\lambda x\,\mathrm{d}\lambda = \dfrac{1}{2a\sqrt{\pi t}}\exp\left(-\dfrac{x^2}{4a^2 t}\right)</span></p>
</dd>
<dt><span>5)</span></dt>
<dd>
<p>由 <span class="tex-math">V</span> 内 Poisson 方程第一边值问题的格林函数 <span class="tex-math">G(M; M_0)</span>，求相应问题解 <span class="tex-math">u(M)</span> 的公式： <span class="tex-math tex-display">u(M) = \iiint_V f(M_0) G(M; M_0)\,\mathrm{d}M_0 - \iint_S \varphi(M_0)\frac{\partial G}{\partial \vec{n}_0}(M; M_0)\,\mathrm{d}S_0.</span></p>
</dd>
</dl>
</div>
