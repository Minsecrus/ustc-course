---
title: "2005 年秋季学期数学物理方程（B）期末试卷及参考解答"
---

# 2005 年秋季学期数学物理方程（B）期末试卷及参考解答

<div class="exam-links">

[试题](/math/equations-of-mathematical-physics/2005-fall-final-b) / [答案](/math/equations-of-mathematical-physics/2005-fall-final-b-answers) / **试题+答案** · [下载 PDF（82 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/equations-of-mathematical-physics/pdf/2005-fall-final-b-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/latex/2005-fall-final-b/2005-fall-final-b.tex)

</div>

## 一、填空题（30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>方程 <span class="tex-math">u_{xy} + u_y = 1</span> 的通解是 <span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\mathrm{e}^{-x}f(y) + g(x) + y</span>，<span class="tex-math">f</span> 及 <span class="tex-math">g</span> 为一阶可微的任意函数。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>固有值问题：<span class="tex-math">y'' + \lambda y = 0,\ y(0) = 0,\ y'(\pi) = 0</span> 的固有值 <span class="tex-math">\lambda_n = \underline{\hspace{3cm}}</span>，对应的固有函数 <span class="tex-math">y_n(x) = \underline{\hspace{3cm}}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\lambda_n = {}^2,\ n = 0, 1, 2, \cdots,\ y_n(x) = \sin\left(n + \dfrac{1}{2}\right)x</span>. <span class="exam-errata">（勘误：原文漏印底数，应为 <span class="tex-math">\lambda_n = \left(n + \frac{1}{2}\right)^2</span>）</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">P_{2006}(x)</span> 是 <span class="tex-math">2006</span> 阶勒让德多项式，计算 <span class="tex-math">\displaystyle\int_{-1}^1 x^{2005} P_{2006}(x)\,\mathrm{d}x = \underline{\hspace{3cm}}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">0</span>.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>计算 <span class="tex-math">\delta(x - a)</span> 的傅里叶变换 <span class="tex-math">F(\delta(x - a)) = \underline{\hspace{3.5cm}}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\mathrm{e}^{\mathrm{i}\lambda a}</span>.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>试将函数 <span class="tex-math">f(x) = x^3\ (-1 &lt; x &lt; 1)</span> 按勒让德多项式展开：<span class="tex-math">f(x) = \underline{\hspace{4cm}}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">f(x) = \dfrac{3}{5}P_1(x) + \dfrac{2}{5}P_3(x)</span>.</p>
</dd>
</dl>
</div>

## 二、（15 分）求解定解问题

<div class="exam-body" v-pre>
<p><span class="tex-math tex-display">\begin{cases}
u_{tt} = u_{xx} + 2x,\quad (t &gt; 0,\ -\infty &lt; x &lt; +\infty), \\
u(0,x) = 0,\ u_t(0,x) = 0.
\end{cases}</span></p>
<p><strong>【解答】</strong> <span class="tex-math">u = xt^2</span>.</p>
</div>

## 三、（15 分）求解定解问题

<div class="exam-body" v-pre>
<p><span class="tex-math tex-display">\begin{cases}
u_t = u_{xx},\quad (t &gt; 0,\ 0 &lt; x &lt; \pi), \\
u(t,0) = 0,\ u(t,\pi) = 100, \\
u(0,x) = \dfrac{100}{\pi}x + \delta\!\left(x - \dfrac{\pi}{x}\right).
\end{cases}</span> <span class="exam-errata">（勘误：原卷初值中 <span class="tex-math">\delta\bigl(x - \frac{\pi}{x}\bigr)</span> 疑为 <span class="tex-math">\delta\bigl(x - \frac{\pi}{2}\bigr)</span>）</span></p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">u(t,x) = \frac{100}{\pi}x + \frac{2}{\pi}\sum_{n=0}^{+\infty} (-1)^k \mathrm{e}^{-(2k+1)^2 t} \sin(2k+1)x.</span> <span class="exam-errata">（勘误：求和指标 <span class="tex-math">n</span> 应为 <span class="tex-math">k</span>）</span></p>
</div>

## 四、（15 分）求解定解问题

<div class="exam-body" v-pre>
<p><span class="tex-math tex-display">\begin{cases}
\dfrac{1}{x}\dfrac{\partial}{\partial x}\!\left(x\dfrac{\partial u}{\partial x}\right) = \dfrac{\partial^2 u}{\partial t^2},\quad (0 &lt; x &lt; l,\ t &gt; 0), \\[6pt]
u(t,0)\text{ 有限},\ u(t,l) = 0, \\
u\big|_{t=0} = f(x),\ u_t\big|_{t=0} = 0.
\end{cases}</span></p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">u(t,x) = \frac{2}{l^2}\sum_{n=1}^{+\infty} \frac{\int_0^l x f(x) J_0(\omega_n x)\,\mathrm{d}x}{J_1^2(\omega_n l)} \cos\omega_n l\, J_0(\omega_n x).</span> <span class="exam-errata">（勘误：此处 <span class="tex-math">\cos\omega_n l</span> 应为 <span class="tex-math">\cos\omega_n t</span>，其中 <span class="tex-math">\omega_n</span> 为方程 <span class="tex-math">J_0(\omega l) = 0</span> 的第 <span class="tex-math">n</span> 个正根）</span></p>
</div>

## 五、（10 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求出区域 <span class="tex-math">D = \{(x,y): x^2 + y^2 &lt; 1,\ y &gt; 0\}</span> 上的格林函数 <span class="tex-math">G(x,y;\xi,\eta),\ (\xi,\eta) \in D</span>，即求解定解问题 <span class="tex-math tex-display">\begin{cases}
\Delta_2 G = -\delta(x - \xi, y - \eta),\quad (x,y) \in D, \\
G(x,y)\big|_{x^2+y^2=1} = 0,\ G(x,0) = 0.
\end{cases}</span></p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">G(x,y;\xi,\eta) = \frac{1}{2\pi}\ln\frac{r(M,M_1)r(M,M_2)}{r(M,M_0)r(M,M_3)},</span> <span class="tex-math">M_0(\rho,\theta)\ \ \varepsilon_0</span>，<span class="tex-math">M_1\!\left(\dfrac{1}{\rho},\theta\right)\ \ -\dfrac{\varepsilon_0}{\rho}</span>，<span class="tex-math">M_2(\rho,-\theta)\ \ -\varepsilon_0</span>，<span class="tex-math">M_3\!\left(\dfrac{1}{\rho},-\theta\right)\ \ \dfrac{\varepsilon_0}{\rho}</span>. <span class="exam-errata">（勘误：二维圆域镜像电荷电量应为 <span class="tex-math">-\varepsilon_0</span>（位于 <span class="tex-math">M_1</span>）与 <span class="tex-math">+\varepsilon_0</span>（位于 <span class="tex-math">M_3</span>），而非三维球域的 <span class="tex-math">\mp\frac{\varepsilon_0}{\rho}</span>；所给 <span class="tex-math">G</span> 的表达式本身正确）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>写出定解问题 <span class="tex-math tex-display">\begin{cases}
\Delta_2 u = -f(x,y),\quad (x,y) \in D, \\
u(x,y)\big|_{x^2+y^2=1} = 0,\ u(x,0) = \phi(x)
\end{cases}</span> 的解的积分表达式。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">u(x,y) = \int_{-1}^1 \varphi(\xi)\frac{\partial G(x,y;\xi,0)}{\partial\eta}\,\mathrm{d}\xi + \int_{-1}^1 \,\mathrm{d}\xi \int_0^{\sqrt{1-\xi^2}} f(\xi,\eta) G(x,y;\xi,\eta)\,\mathrm{d}\eta.</span> <span class="exam-note">（注：题干中边值函数记作 <span class="tex-math">\phi</span>，原答案记作 <span class="tex-math">\varphi</span>）</span></p>
</dd>
</dl>
</div>

## 六、（15 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求出方程 <span class="tex-math">u_t = a^2 u_{xx} + bu</span> 的柯西问题的基本解 <span class="tex-math">U(t,x)</span>，其中 <span class="tex-math">a</span> 和 <span class="tex-math">b</span> 是常数，即求解定解问题 <span class="tex-math tex-display">\begin{cases}
u_t = a^2 u_{xx} + bu,\quad (t &gt; 0,\ -\infty &lt; x &lt; +\infty), \\
u(0,x) = \delta(x).
\end{cases}</span></p>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求解柯西问题 <span class="tex-math tex-display">\begin{cases}
u_t = a^2 u_{xx} + bu,\quad (t &gt; 0,\ -\infty &lt; x &lt; +\infty), \\
u(0,x) = 1 + x^2.
\end{cases}</span></p>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
</dl>
</div>

## 参考公式

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>勒让德方程 <span class="tex-math">(1 - x^2)y'' - 2xy' + n(n+1)y = 0,\ (n = 0, 1, 2, \cdots,\ -1 &lt; x &lt; 1)</span>；勒让德多项式：<span class="tex-math">P_n(x) = \dfrac{1}{2^n n!}\dfrac{\,\mathrm{d}^n}{\,\mathrm{d}x^n}(x^2 - 1)^n</span>，特别地，<span class="tex-math">P_0(x) = 1</span>，<span class="tex-math">P_1(x) = x</span>，<span class="tex-math">P_2(x) = \dfrac{1}{2}(3x^2 - 1)</span>，<span class="tex-math">P_3(x) = \dfrac{1}{2}(5x^2 - 3x)</span><span class="exam-errata">（勘误：应为 <span class="tex-math">P_3(x) = \frac{1}{2}(5x^3 - 3x)</span>）</span>，<span class="tex-math">P_4(x) = \dfrac{1}{8}(35x^4 - 30x^2 + 3)</span>，<span class="tex-math">P_5(x) = \dfrac{1}{8}(63x^5 - 70x^3 + 15x)</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>贝塞尔方程是 <span class="tex-math">x^2 y'' + xy' + (x^2 - \nu^2)y = 0,\ (\nu \ge 0,\ 0 &lt; x &lt; a)</span>，贝塞尔函数具有微分关系式： <span class="tex-math tex-display">\frac{\,\mathrm{d}}{\,\mathrm{d}x}[x^\nu J_\nu(x)] = x^\nu J_{\nu-1}(x)</span> 和 <span class="tex-math tex-display">\frac{\,\mathrm{d}}{\,\mathrm{d}x}\!\left[\frac{J_\nu(x)}{x^\nu}\right] = -\frac{J_{\nu+1}(x)}{x^\nu}.</span> 贝塞尔函数在第一、二类边界条件下的模平方 <span class="tex-math">N_\nu^2 = \displaystyle\int_0^n x J_\nu^2(\omega x)\,\mathrm{d}x</span><span class="exam-errata">（勘误：积分上限 <span class="tex-math">n</span> 应为 <span class="tex-math">a</span>）</span> 分别是 <span class="tex-math tex-display">N_{\nu 1}^2 = \frac{a^2}{2} J_{\nu+1}^2(\omega a),\qquad
N_{\nu 2}^2 = \frac{1}{2}\left[a^2 - \left(\frac{\nu}{\omega}\right)^2\right] J_\nu^2(\omega a).</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>积分 <span class="tex-math">\displaystyle\int_{-\infty}^{+\infty} \mathrm{e}^{-x^2}\,\mathrm{d}x = \sqrt{\pi}</span>. <span class="tex-math">f(x)</span> 的傅里叶变换定义为 <span class="tex-math">\mathcal{F}(\lambda) = \displaystyle\int_{-\infty}^{+\infty} f(x)\mathrm{e}^{\mathrm{i}\lambda x}\,\mathrm{d}x</span>. <span class="tex-math">F(\lambda) = \mathrm{e}^{-a|\lambda|}</span> 的傅里叶反变换是 <span class="tex-math">f(x) = \dfrac{1}{2\pi}\displaystyle\int_{-\infty}^{+\infty} F(\lambda)\mathrm{e}^{-\mathrm{i}\lambda x}\,\mathrm{d}\lambda = \dfrac{a}{\pi(x^2 + a^2)}</span>，<span class="tex-math">F(\lambda) = \mathrm{e}^{-\lambda^2 t}</span> 的傅里叶反变换是 <span class="tex-math">f(x) = \dfrac{1}{2\sqrt{\pi t}}\mathrm{e}^{-\frac{x^2}{4t}}</span>.</p>
</dd>
</dl>
</div>
