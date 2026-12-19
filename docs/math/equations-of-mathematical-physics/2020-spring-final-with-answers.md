---
title: "2020 年春季学期数学物理方程期末试卷及参考解答"
---

# 2020 年春季学期数学物理方程期末试卷及参考解答

<div class="exam-links">

[试题](/math/equations-of-mathematical-physics/2020-spring-final) / [答案](/math/equations-of-mathematical-physics/2020-spring-final-answers) / **试题+答案** · [下载 PDF（131 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/equations-of-mathematical-physics/pdf/2020-spring-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/latex/2020-spring-final/2020-spring-final.tex)

</div>

## 一、（12 分）

<div class="exam-body" v-pre>
<p>对于以下初值问题： <span class="tex-math tex-display">\begin{cases}
u_{tt}=u_{xx}+f(t,x), &amp; (t&gt;0,\ -\infty&lt;x&lt;+\infty)\\
u(0,x)=3x^2,\ u_t(0,x)=0
\end{cases}</span> (1) 当 <span class="tex-math">f(t,x)=0</span> 时，求初值问题的解；</p>
<p>(2) 当 <span class="tex-math">f(t,x)=\cos 2x+x^2t^2</span> 时，求初值问题的解.</p>
<p><strong>【解答】</strong> 第一题往往考察行波法或者通解法的使用. 可以直接应用行波法求解的定解问题的特点是，方程齐次. 而对于非齐次的方程，常用的解决方案有三种</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>齐次化原理——齐次化原理使用条件是初始条件是齐次的，如果初始条件非齐次，需要使用叠加原理做处理</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>特解法——基于叠加原理，对于定解问题没有任何要求，不过实际应用要考虑求解方便，所以适合应用特解法的场景也有一些限制. 我们习惯上会认为，非齐次项是若干独立变量的线性组合时，优先考虑特解法</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>固有函数展开法——由于行波法求解的定解问题是无界区域的问题，所以固有函数展开法不适用</p>
</dd>
</dl>
<p>根据上述对于非齐次问题处理方法选择的讨论，我们建议使用齐次化原理.</p>
<p>同时，本题是一类代表性的题目，其特点在于要求求解一个齐次方程问题和一个非齐次方程问题. 这样的题目要求提示我们使用齐次化原理来求解非齐次的问题.</p>
<p>(1) <span class="tex-math">f(t,x)=0</span> 时，直接应用达朗贝尔公式，得 <span class="tex-math tex-display">u=\frac32\left((x+t)^2+(x-t)^2\right)=3\left(x^2+t^2\right) \tag*{（6 分）}</span></p>
<p>(2) <span class="tex-math">f(t,x)=\cos 2x+x^2t^2</span> 时，利用叠加原理. 设 <span class="tex-math">u=u_1+u_2</span>，其中 <span class="tex-math tex-display">\begin{cases}
u_{1tt}=u_{1xx}+\cos 2x, &amp; (t&gt;0,\ -\infty&lt;x&lt;+\infty)\\
u_1(0,x)=3x^2,\ u_{1t}(0,x)=0
\end{cases}</span> <span class="tex-math tex-display">\begin{cases}
u_{2tt}=u_{2xx}+x^2t^2, &amp; (t&gt;0,\ -\infty&lt;x&lt;+\infty)\\
u_2(0,x)=0,\quad u_{2t}(0,x)=0
\end{cases}</span> 令 <span class="tex-math">u_1=V+\frac14\cos 2x</span>，得 <span class="tex-math">V</span> 满足齐次方程 <span class="tex-math tex-display">\begin{cases}
V_{tt}=V_{xx} &amp; (t&gt;0,\ -\infty&lt;x&lt;+\infty)\\
V(0,x)=3x^2-\frac14\cos 2x,\quad V_t(0,x)=0
\end{cases}</span> 应用达朗贝尔公式得 <span class="tex-math tex-display">\begin{align*}
V&amp;=\frac32\left((x+t)^2+(x-t)^2\right)-\frac12\times\frac14\bigl(\cos 2(x+t)+\cos 2(x+t)\bigr)\\
&amp;=3\left(x^2+t^2\right)-\frac14\cos 2x\cos 2t
\end{align*}</span> <span class="exam-errata">（勘误：首行末项 <span class="tex-math">\cos 2(x+t)</span> 应为 <span class="tex-math">\cos 2(x-t)</span>）</span> 因此 <span class="tex-math tex-display">u_1=\frac14\cos 2x+3\left(x^2+t^2\right)-\frac14\cos 2x\cos 2t</span> 利用齐次化原理可得 <span class="tex-math tex-display">u_2=\frac12\int_0^t\int_{x-(t-\tau)}^{x+(t-\tau)}\xi^2\tau^2\,d\xi\,d\tau
=\int_0^t\left[x^2(t-\tau)+\frac13(t-\tau)^3\right]\tau^2\,d\tau
=\frac1{12}x^2t^4+\frac{t^6}{180}</span> 所以，由叠加原理可得 <span class="tex-math tex-display">u=u_1+u_2=\frac14\cos 2x+3\left(x^2+t^2\right)-\frac14\cos 2x\cos 2t+\frac1{12}x^2t^4+\frac{t^6}{180} \tag*{（12 分）}</span></p>
</div>

## 二、（14 分）

<div class="exam-body" v-pre>
<p>求以下固有值问题的固有值和固有函数： <span class="tex-math tex-display">\begin{cases}
y''+\lambda y=0,\ (0&lt;x&lt;5)\\
y'(0)=0,\ y'(5)=0
\end{cases}</span> 并把 <span class="tex-math">f(x)=\delta(x-3)</span> 在固有函数系下展开.</p>
<p><strong>【解答】</strong> 固有值问题的求解也是每年的常见题型，一般也会出现在前几道题目中. 固有值问题求解本质上就是常微分方程定值问题的求解. 对于这类问题的求解方法，我们总结如下</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>特征根法——可以求解任意阶 (由于我们研究的定解问题主要是二阶线性偏微分方程问题，所以一般情况下我们遇到的固有值问题就是二阶线性常微分方程) 的常系数线性常微分方程</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>特殊函数法——这是我们的课程第三章主要介绍的内容，利用两类特殊函数可以求解相应的固有值问题</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>欧拉方程——这里单独提出欧拉方程，是因为这类方程对应的固有值问题的求解需要我们掌握，并且无法直接用以上两种常用方法解决. 欧拉方程的处理本质上是利用转化的思想，利用变量代换将其转化为常系数问题，进而可以使用特征根法求解. 转化思想是数学学习中的重要思想，在这门课程中也有很多重要的应用. 从考试角度出发，往往考察到的无法用以上两种方法求解的就是欧拉方程. 在这里建议有兴趣的读者，了解并掌握变量代换和函数变换两种常用转化方法在求解常微分方程问题中的应用</p>
</dd>
</dl>
<p>通过对常微分方程的分析，发现其为二阶常系数线性常微分方程，所以直接使用特征根法求解.</p>
<p>直接使用特征根法可以求解得到 (这里略去求解过程，详细求解方法可以参考助教制作的特征根法专题) <span class="tex-math tex-display">\lambda_n=\left(\frac{n\pi}{5}\right)^2,\quad y_n(x)=\cos\frac{n\pi x}{5} \tag*{（8 分）}</span> 设 <span class="tex-math tex-display">\delta(x-3)=\frac{a_0}{2}+\sum_{n=1}^{+\infty}a_n\cos\frac{n\pi x}{5},\quad (n=0,1,2\ldots)</span> 利用三角函数系的正交性，积分可得 <span class="tex-math tex-display">a_n=\frac25\int_0^5\delta(x-3)\cos\frac{n\pi x}{5}\,dx=\frac25\cos\frac{3n\pi}{5}</span> 所以展开式为 <span class="tex-math tex-display">\delta(x-3)=\frac15+\sum_{n=1}^{+\infty}\frac25\cos\frac{3n\pi}{5}\cos\frac{n\pi x}{5} \tag*{（14 分）}</span> 这道题目在今年的阅卷过程中发现，大量同学在细节上出现疏漏. 常见错误答案为 <span class="tex-math tex-display">\delta(x-3)=\frac25+\sum_{n=1}^{+\infty}\frac25\cos\frac{3n\pi}{5}\cos\frac{n\pi x}{5}</span> 即展开式常数项求解有误. 这里主要是在基于正交性利用积分求解系数的时候，忽略了 <span class="tex-math tex-display">\cos\frac{0\pi x}{5}=1\qquad \int_0^5\cos\frac{n\pi x}{5}\cdot\cos\frac{n\pi x}{5}\,dx=5</span> 这样就可以得到正确的结果. 而至于在待定系数写出展开式标准型的时候，常数项是否直接写 <span class="tex-math">a_0</span> 都是可以的. 只不过按照参考答案这样待定系数，积分计算式形式统一.</p>
</div>

## 三、

<div class="exam-body" v-pre>
<p>求解混合问题： <span class="tex-math tex-display">\begin{cases}
u_{tt}=u_{xx}+e^{-x},\ (t&gt;0,\ 0&lt;x&lt;4)\\
u(t,0)=u(t,4)=0\\
u(0,x)=\sin\pi x,\quad u_t(0,x)=0
\end{cases}</span></p>
<p><strong>【解答】</strong> 有界区域非齐次方程齐次边界问题. 常见的处理方法包括</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>特解法——基于叠加原理，对于定解问题没有任何要求，不过实际应用要考虑求解方便，所以适合应用特解法的场景也有一些限制. 我们习惯上会认为，非齐次项是若干独立变量的线性组合时，优先考虑特解法</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>固有函数展开法——适用于所有有界区域非齐次方程齐次边界问题</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>齐次化原理——齐次化原理使用条件是初始条件是齐次的，如果初始条件非齐次，需要使用叠加原理做处理</p>
</dd>
</dl>
<p>对于本题，由于非齐次项只和变量 <span class="tex-math">x</span> 有关，所以优先考虑特解法. 对于解决非齐次方程齐次边界问题时使用特解法，我们要求特解需要满足齐次边界 (这样转化后的定解问题才能直接使用分离变量法求解). 同时要特别注意，特解法的本质是叠加原理，在写出转化后的定解问题时，注意叠加原理使用的正确性 (往往出现定解条件没有按照叠加原理正确书写)</p>
<p>利用特解法. 设 <span class="tex-math">u=v+w</span>，并令特解 <span class="tex-math">w</span> 满足非齐次方程和齐次边界条件，解得 <span class="tex-math tex-display">w=\frac14\left(e^{-4}-1\right)x+1-e^{-x}</span> 则 <span class="tex-math">v</span> 满足的定解问题为 <span class="tex-math tex-display">\begin{cases}
v_{tt}=v_{xx},\ (t&gt;0,\quad 0&lt;x&lt;4)\\
v(t,0)=v(t,4)=0\\
v(0,x)=\sin\pi x+e^{-x}+\frac{1-e^{-4}}{4}x-1,\quad v_t(0,x)=0
\end{cases} \tag*{（6 分）}</span> 有界区域上的齐次方程齐次边界问题，直接使用分离变量法. 令 <span class="tex-math">v(t,x)=T(t)X(x)</span>，分离变量得到固有值问题 <span class="tex-math tex-display">\begin{cases}
X''+\lambda X=0, &amp; (0&lt;x&lt;4)\\
X(0)=0,\ X(4)=0
\end{cases}</span> 和方程 <span class="tex-math">T''+\lambda T=0</span>. 求解固有值问题得到 <span class="tex-math tex-display">\text{固有值}\lambda_n=\left(\frac{n\pi}{4}\right)^2,\ \text{固有函数}X_n(x)=B_n\sin\frac{n\pi x}{4}</span> 将固有值代入关于 <span class="tex-math">t</span> 的方程解得 <span class="tex-math tex-display">T_n(t)=C_n\cos\frac{n\pi t}{4}+D_n\sin\frac{n\pi t}{4}</span> 进而得到形式解 <span class="tex-math tex-display">v(t,x)=\sum_{n=1}^{+\infty}\left(C_n\cos\frac{n\pi t}{4}+D_n\sin\frac{n\pi t}{4}\right)\sin\frac{n\pi x}{4} \tag*{（12 分）}</span> 利用初始条件，基于固有函数系正交性进行积分运算可得 <span class="tex-math tex-display">\begin{align*}
u(t,x)&amp;=\frac14\left(e^{-4}-1\right)x+1-e^{-x}+\cos\pi t\sin\pi x\\
&amp;\quad+\sum_{n=1}^{+\infty}\left[\frac{2n\pi\left(1-e^{-4}(-1)^n\right)}{16+n^2\pi^2}+\frac{2(-1)^ne^{-4}-2}{n\pi}\right]\cos\frac{n\pi t}{4}\sin\frac{n\pi x}{4} \tag*{（16 分）}
\end{align*}</span></p>
</div>

## 四、（14 分）

<div class="exam-body" v-pre>
<p>求解均匀圆柱体上的边值问题： <span class="tex-math tex-display">\begin{cases}
\Delta_3u=0, &amp; \left(r=\sqrt{x^2+y^2}&lt;2,\ 0&lt;z&lt;4\right)\\
u|_{r=0}\ \text{有限},\ u|_{r=2}=0\\
u|_{z=0}=4-r^2, &amp; u|_{z=4}=0
\end{cases}</span></p>
<p><strong>【解答】</strong> 使用柱坐标，并注意到泛定方程和定解条件不显含 <span class="tex-math">\theta</span>，可设 <span class="tex-math">u=u(r,z)</span>，对应柱标方程 <span class="tex-math tex-display">\frac{\partial^2u}{\partial r^2}+\frac1r\frac{\partial u}{\partial r}+\frac{\partial^2u}{\partial z^2}=0</span> 用分离变量 <span class="tex-math">u=R(r)Z(z)</span>，代入方程和边界条件，得 Bessel 方程固有值问题 <span class="tex-math tex-display">\begin{cases}
r^2R''+rR'+\lambda r^2R=0\\
R(0)\ \text{有界},\ R(2)=0
\end{cases}</span> 和方程 <span class="tex-math tex-display">Z''-\lambda Z=0</span> 解固有值问题得到：固有值 <span class="tex-math tex-display">\lambda_n=\omega_n^2</span> 固有函数 <span class="tex-math tex-display">R_n(r)=J_0(\omega_nr)</span> <span class="tex-math">\omega_n</span> 是 <span class="tex-math">J_0(2\omega)=0</span> 的第 n 个正根. 相应地 <span class="tex-math tex-display">Z_n(z)=C_n\operatorname{ch}\omega_nz+D_n\operatorname{sh}\omega_nz</span> 所以，得到形式解 <span class="tex-math tex-display">u(r,z)=\sum_{n=1}^{+\infty}\left(C_n\operatorname{ch}\omega_nz+D_n\operatorname{sh}\omega_nz\right)J_0(\omega_nr) \tag*{（9 分）}</span> 代入初始条件可得 <span class="tex-math tex-display">u(r,0)=\sum_{n=1}^{+\infty}C_nJ_0(\omega_nx)=4-r^2,\quad
u(r,4)=\sum_{n=1}^{+\infty}\left(C_n\operatorname{ch}4\omega_n+D_n\operatorname{sh}4\omega_n\right)J_0(\omega_nr)=0</span> <span class="exam-errata">（勘误：原文作 <span class="tex-math">J_0(\omega_n x)</span>，应为 <span class="tex-math">J_0(\omega_n r)</span>）</span> 这样得到 <span class="tex-math tex-display">D_n=-\frac{\operatorname{ch}4\omega_n}{\operatorname{sh}4\omega_n}C_n</span> 和 <span class="tex-math tex-display">\begin{align*}
C_n&amp;=\frac{\int_0^2r\left(4-r^2\right)J_0(\omega_nr)\,dr}{N_{01}^2}\\
&amp;=\frac1{N_{01}^2}\frac1{\omega_n^2}\int_0^{2\omega_n}t\left(4-\frac{t^2}{\omega_n^2}\right)J_0(t)\,dt\\
&amp;=\frac1{N_{01}^2\omega_n^2}\left[\left(4-\frac{t^2}{\omega_n^2}\right)tJ_1(t)\Big|_0^{2\omega_n}+\frac2{\omega_n^2}\int_0^{2\omega_n}t^2J_1(t)\,dt\right]\\
&amp;=\frac1{2J_1^2(2\omega_n)\,\omega_n^2}\cdot\frac2{\omega_n^2}\cdot4\omega_n^2J_2(2\omega_n)=\frac{4J_2(2\omega_n)}{\omega_n^2J_1^2(2\omega_n)}\\
&amp;=\frac4{\omega_n^3J_1(2\omega_n)}
\end{align*}</span> 所以得到定解问题的解 <span class="tex-math tex-display">u(r,z)=\sum_{n=1}^{+\infty}\left[\left(\frac4{\omega_n^3J_1(2\omega_n)}\right)\operatorname{ch}\omega_nz-\left(\frac{4\operatorname{ch}4\omega_n}{\omega_n^3\operatorname{sh}4\omega_nJ_1(2\omega_n)}\right)\operatorname{sh}\omega_nz\right]J_0(\omega_nr) \tag*{（14 分）}</span></p>
</div>

## 五、（14 分）

<div class="exam-body" v-pre>
<p>求解以下定解问题，其中 <span class="tex-math">(r,\theta,\varphi)</span> 为球坐标. <span class="tex-math tex-display">\begin{cases}
\Delta_3u=0, &amp; (r&gt;3,\ 0\le\theta\le\pi,\ 0\le\varphi&lt;2\pi)\\
u|_{r=3}=\cos 2\theta-3, &amp; \lim\limits_{r\to+\infty}u=2020
\end{cases}</span></p>
<p><strong>【解答】</strong> 齐次 Laplace 方程在球外的球坐标求解公式 (轴对称情形) <span class="tex-math tex-display">u=A_0+\sum_{n=0}^{+\infty}B_nr^{-(n+1)}P_n(\cos\theta) \tag*{（9 分）}</span> 由 <span class="tex-math tex-display">\lim_{r\to+\infty}u=2020</span> 得 <span class="tex-math">A_0=2020</span>. 代入另一初始条件可得 <span class="tex-math tex-display">\begin{align*}
u(3,\theta)&amp;=A_0+\sum_{n=0}^{+\infty}B_n3^{-(n+1)}P_n(\cos\theta)=2\cos^2\theta-4\\
\Longrightarrow\ &amp; 2020+\sum_{n=0}^{+\infty}B_n3^{-(n+1)}P_n(x)=2x^2-4
\end{align*}</span> 即 <span class="tex-math tex-display">2020+\frac13B_0+\frac1{27}B_2P_2(x)=2020+\frac13B_0+\frac1{27}\times\frac{B_2}{2}\left(3x^2-1\right)=2x^2-4</span> 比较系数得 <span class="tex-math tex-display">B_2=36,\ B_0=-6070</span> 所以定解问题的解为 <span class="tex-math tex-display">u(r,\theta)=2020-6070r^{-1}+36r^{-3}P_2(\cos\theta)</span> 或者写作 <span class="tex-math tex-display">u(r,\theta)=2020-6070r^{-1}+18r^{-3}\left(3\cos^2\theta-1\right) \tag*{（14 分）}</span></p>
</div>

## 六、

<div class="exam-body" v-pre>
<p>求解初值问题 <span class="tex-math tex-display">\begin{cases}
u_t=u_{xx}+2u_x+5u, &amp; (t&gt;0,\ -\infty&lt;x&lt;+\infty)\\
u|_{t=0}=\varphi(x)
\end{cases}</span> 并求出 <span class="tex-math">\varphi(x)=4x</span> 时此问题的具体解.</p>
<p><strong>【解答】</strong> 由题意知，可以使用傅里叶变换法求解.</p>
<p>作傅里叶变换得 <span class="tex-math tex-display">\begin{cases}
\bar u_t=-\lambda^2\bar u-2i\lambda\bar u+5\bar u,\ t&gt;0\\
\bar u(0,\lambda)=\bar\varphi(\lambda)
\end{cases}</span> 解得 <span class="tex-math tex-display">\bar u=e^{5t}\bar\varphi(\lambda)e^{\left(-\lambda^2-2i\lambda\right)t} \tag*{（6 分）}</span> 由常用公式 (详见“数理方程经典问题专题整理”) <span class="tex-math tex-display">F^{-1}\left[e^{-\lambda^2t}\right]=\frac1{2\sqrt{\pi t}}\exp\left\{-\frac{x^2}{4t}\right\}</span> 可得 <span class="tex-math tex-display">\begin{align*}
F^{-1}\left[e^{-\lambda^2t-2i\lambda t}\right]&amp;=\frac1{2\pi}\int_{-\infty}^{+\infty}e^{-\lambda^2t-2i\lambda t}e^{-i\lambda x}\,d\lambda
=\frac1{2\pi}\int_{-\infty}^{+\infty}e^{-\lambda^2t}e^{-i\lambda(x+2t)}\,d\lambda\\
&amp;=\exp\left\{-\frac{(x+2t)^2}{4t}\right\}
\end{align*}</span> <span class="exam-errata">（勘误：漏写系数 <span class="tex-math">\frac{1}{2\sqrt{\pi t}}</span>）</span> 所以可得解为 <span class="tex-math tex-display">\begin{align*}
u(t,x)&amp;=e^{5t}F^{-1}\left[\bar\varphi(\lambda)e^{-\lambda^2t-2i\lambda t}\right]=\varphi(x)*\frac{e^{5t}}{2\sqrt{\pi t}}e^{-\frac{(x+2t)^2}{4t}}\\
&amp;=\frac{e^{5t}}{2\sqrt{\pi t}}\int_{-\infty}^{+\infty}\varphi(\xi)\exp\left\{-\frac{(x-\xi+2t)^2}{4t}\right\}d\xi \tag*{（12 分）}
\end{align*}</span> 当 <span class="tex-math">\varphi(x)=x</span><span class="exam-errata">（勘误：结合下式，应为 <span class="tex-math">\varphi(x)=4x</span>）</span> 时，对应具体解为 <span class="tex-math tex-display">u_1(t,x)=\frac{4e^{5t}}{2\sqrt{\pi t}}\int_{-\infty}^{+\infty}(x-\xi)\exp\left\{-\frac{(\xi+2t)^2}{4t}\right\}d\xi=4e^{5t}(x+2t) \tag*{（16 分）}</span></p>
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
<p><strong>【解答】</strong> (1) 利用镜像法 <span class="tex-math tex-display">M_0=(\xi,\eta),\ M_1=(\eta,\xi),\ M_2=(-\eta,-\xi),\ M_3=(-\xi,-\eta)</span> 记 <span class="tex-math">M=(x,y)</span>. 可得格林函数 <span class="tex-math tex-display">G=\frac1{2\pi}\ln\frac1{r(M,M_0)}-\frac1{2\pi}\ln\frac1{r(M,M_1)}-\frac1{2\pi}\ln\frac1{r(M,M_2)}+\frac1{2\pi}\ln\frac1{r(M,M_3)}</span> 即 <span class="tex-math tex-display">G=\frac1{4\pi}\ln\frac{\left[(x-\eta)^2+(y-\xi)^2\right]\cdot\left[(x+\eta)^2+(y+\xi)^2\right]}{\left[(x-\xi)^2+(y-\eta)^2\right]\cdot\left[(x+\xi)^2+(y+\eta)^2\right]} \tag*{（8 分）}</span></p>
<p>(2) 首先计算法向偏导数 <span class="tex-math tex-display">\frac{\partial G}{\partial\vec n}\bigg|_{y=x}=\frac1{\sqrt2}\left(\frac{\partial G}{\partial x}-\frac{\partial G}{\partial y}\right)\bigg|_{y=x}</span> 其中 <span class="tex-math tex-display">\begin{align*}
\frac{\partial G}{\partial x}=\frac1{4\pi}\biggl[&amp;\frac{2(x-\eta)}{(x-\eta)^2+(y-\xi)^2}+\frac{2(x+\eta)}{(x+\eta)^2+(y+\xi)^2}\\
&amp;-\frac{2(x-\xi)}{(x-\xi)^2+(y-\eta)^2}-\frac{2(x+\xi)}{(x+\xi)^2+(y+\eta)^2}\biggr]\\
\frac{\partial G}{\partial y}=\frac1{4\pi}\biggl[&amp;\frac{2(y-\xi)}{(x-\eta)^2+(y-\xi)^2}+\frac{2(y+\xi)}{(x+\eta)^2+(y+\xi)^2}\\
&amp;-\frac{2(y-\eta)}{(x-\xi)^2+(y-\eta)^2}-\frac{2(y+\eta)}{(x+\xi)^2+(y+\eta)^2}\biggr]
\end{align*}</span> 所以可得 <span class="tex-math tex-display">\begin{align*}
\frac{\partial G}{\partial\vec n}\bigg|_{y=x}&amp;=\frac1{\sqrt2\pi}\left[\frac{(\xi-\eta)}{(x-\xi)^2+(x-\eta)^2}-\frac{(\xi-\eta)}{(x+\xi)^2+(x+\eta)^2}\right]\\
&amp;=\frac4{\sqrt2\pi}\frac{\left(\xi^2-\eta^2\right)x}{\left[(x-\xi)^2+(x-\eta)^2\right]\left[(x+\xi)^2+(x+\eta)^2\right]}
\end{align*}</span> 注意到 <span class="tex-math">dl=\sqrt2\,dx</span>，所以可得 <span class="tex-math tex-display">u(\xi,\eta)=-\int_{y=x}\frac{\partial G}{\partial\vec n}g(x)\,dl=\frac4\pi\int_0^{+\infty}\frac{\left(\eta^2-\xi^2\right)x}{\left[(x-\xi)^2+(x-\eta)^2\right]\left[(x+\xi)^2+(x+\eta)^2\right]}g(x)\,dx \tag*{（14 分）}</span></p>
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
