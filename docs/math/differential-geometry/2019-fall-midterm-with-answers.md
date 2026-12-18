---
title: "2019 年秋季学期微分几何期中试卷及参考解答"
---

# 2019 年秋季学期微分几何期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/differential-geometry/2019-fall-midterm) / [答案](/math/differential-geometry/2019-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/pdf/2019-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（103 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/differential-geometry/pdf/2019-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/latex/2019-fall-midterm/2019-fall-midterm.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/raw/2019-fall-midterm-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/raw/2019-fall-midterm-2.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">S : \vec{r} = \vec{r}(u, v) = (u, v, f(u, v))^{T}</span>，<span class="tex-math">(u, v) \in D</span> 为 <span class="tex-math">\mathbb{R}^{3}</span> 中的光滑参数曲面。其中，<span class="tex-math">D</span> 为 <span class="tex-math">\mathbb{R}^{2}</span> 上的的（原文如此）单连通区域。计算曲面 <span class="tex-math">S</span> 的 Gauss 曲率和平均曲率。</p>
<p><strong>【解答】</strong> <em>Proof.</em> 计算可知 <span class="tex-math tex-display">\mathbf{r}_u = (1, 0, f_u),\quad \mathbf{r}_v = (0, 1, f_v),\quad \mathbf{n} = \frac{(-f_u, -f_v, 1)}{\sqrt{1 + f_u^2 + f_v^2}},</span> <span class="tex-math tex-display">\mathbf{r}_{uu} = (0, 0, f_{uu}),\quad \mathbf{r}_{uv} = (0, 0, f_{uv}),\quad \mathbf{r}_{vv} = (0, 0, f_{vv}).</span> 从而得出第一基本量： <span class="tex-math tex-display">\begin{align*}
  E &amp;= \langle \mathbf{r}_u, \mathbf{r}_u \rangle = 1 + f_u^2, \\
  F &amp;= \langle \mathbf{r}_u, \mathbf{r}_v \rangle = f_u f_v, \\
  G &amp;= \langle \mathbf{r}_v, \mathbf{r}_v \rangle = 1 + f_v^2 \quad\cdots\cdots\ (5')
\end{align*}</span> 第二基本量： <span class="tex-math tex-display">\begin{align*}
  L &amp;= \langle \mathbf{r}_{uu}, \mathbf{n} \rangle = \frac{f_{uu}}{\sqrt{1 + f_u^2 + f_v^2}}, \\
  M &amp;= \langle \mathbf{r}_{uv}, \mathbf{n} \rangle = \frac{f_{uv}}{\sqrt{1 + f_u^2 + f_v^2}}, \\
  N &amp;= \langle \mathbf{r}_{vv}, \mathbf{n} \rangle = \frac{f_{vv}}{\sqrt{1 + f_u^2 + f_v^2}} \quad\cdots\cdots\ (5')
\end{align*}</span> Gauss 曲率为： <span class="tex-math tex-display">K = \frac{LN - M^2}{EG - F^2} = \frac{f_{uu} f_{vv} - f_{uv}^2}{(1 + f_u^2 + f_v^2)^2} \quad\cdots\cdots\ (5')</span> 平均曲率为： <span class="tex-math tex-display">H = \frac{1}{2}\,\frac{LG - 2MF + NE}{EG - F^2} = \frac{f_{uu}(1 + f_v^2) + f_{vv}(1 + f_u^2) - 2 f_{uv} f_u f_v}{2(1 + f_u^2 + f_v^2)^{\frac{3}{2}}} \quad\cdots\cdots\ (5')</span> <strong>其中平均曲率 <span class="tex-math">H</span> 少 <span class="tex-math">1/2</span> 的扣 1 分。</strong></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（20 分）考虑 <span class="tex-math">\mathbb{R}^{3}</span> 中的参数曲面 <span class="tex-math">S : \vec{r} = \vec{r}(u, v) = (u, v, f(u, v))^{T}</span>，<span class="tex-math">u, v \in (-\pi/2, \pi/2)</span>。其中，<span class="tex-math">f(u, v) = \log\cos(u) - \log\cos(v)</span>。</p>
<p>(i) 计算曲面 <span class="tex-math">S</span> 的第一基本形式和第二基本形式。</p>
<p>(ii) 证明 <span class="tex-math">S</span> 是极小曲面。</p>
<p><strong>【解答】</strong> <em>Proof.</em> (i) <span class="tex-math">(8')</span> 带入 1 中的计算可得： <span class="tex-math tex-display">\begin{align*}
  E &amp;= 1 + f_u^2 = \frac{1}{\cos^2 u}; \\
  F &amp;= f_u f_v = -\tan u \tan v; \\
  G &amp;= 1 + f_v^2 = \frac{1}{\cos^2 v}; \\
  L &amp;= \frac{f_{uu}}{\sqrt{1 + f_u^2 + f_v^2}} = -\frac{1}{\cos^2 u}\,\frac{1}{\sqrt{1 + \tan^2 u + \tan^2 v}}; \\
  M &amp;= \frac{f_{uv}}{\sqrt{1 + f_u^2 + f_v^2}} = 0; \\
  N &amp;= \frac{f_{vv}}{\sqrt{1 + f_u^2 + f_v^2}} = \frac{1}{\cos^2 v}\,\frac{1}{\sqrt{1 + \tan^2 u + \tan^2 v}}.
\end{align*}</span> 于是第一基本形式为： <span class="tex-math tex-display">\mathbf{I} = \frac{1}{\cos^2 u}\,du\,du - 2\tan u \tan v\,du\,dv + \frac{1}{\cos^2 v}\,dv\,dv \quad\cdots\cdots\ (4')</span> 第二基本形式为： <span class="tex-math tex-display">\mathbf{II} = \frac{1}{\sqrt{1 + \tan^2 u + \tan^2 v}}\Bigl(-\frac{1}{\cos^2 u}\,du\,du + \frac{1}{\cos^2 v}\,dv\,dv\Bigr) \quad\cdots\cdots\ (4')</span></p>
<p>(ii) <span class="tex-math">(12')</span> <span class="tex-math tex-display">\begin{align*}
  H &amp;= \frac{1}{2}\,\frac{LG - 2MF + NE}{EG - F^2} \\
    &amp;= \frac{1}{2}\,\frac{1}{\sqrt{1 + \tan^2 u + \tan^2 v}\,(EG - F^2)}\Bigl(-\frac{1}{\cos^2 u}\,\frac{1}{\cos^2 v} + \frac{1}{\cos^2 v}\,\frac{1}{\cos^2 u}\Bigr) \\
    &amp;= 0 \quad\cdots\cdots\ (12')
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">C : \vec{r} = \vec{r}(s)</span>，<span class="tex-math">s \in [c, d] \subset (a, b)</span> 为 <span class="tex-math">\mathbb{R}^{2}</span> 中的正则光滑曲线，其中 <span class="tex-math">s</span> 为弧长参数。记 <span class="tex-math">\vec{t}(s) = \vec{r}'(s)</span>，并记 <span class="tex-math">\vec{n}(s)</span> 为 <span class="tex-math">\mathbb{R}^{2}</span> 上由 <span class="tex-math">\vec{t}(s)</span> 逆时针旋转 <span class="tex-math">\pi/2</span> 得到的向量。我们知道： <span class="tex-math tex-display">\vec{t}'(s) = \kappa(s)\,\vec{n}(s).</span> 其中，<span class="tex-math">\kappa(s)</span> 为平面曲线 <span class="tex-math">C</span> 的曲率。如下定义函数 <span class="tex-math">\theta = \theta(s)</span>，<span class="tex-math">s \in [c, d]</span>： <span class="tex-math tex-display">\theta(s) = \int_{c}^{s} \kappa(u)\,du.</span> 试证：<span class="tex-math">\forall s_{1}, s_{2} \in [c, d]</span>， <span class="tex-math tex-display">\bigl(\vec{t}(s_{2}), \vec{n}(s_{2})\bigr)
  = \bigl(\vec{t}(s_{1}), \vec{n}(s_{1})\bigr)
  \begin{pmatrix}
    \cos\bigl(\theta(s_2) - \theta(s_1)\bigr)&amp; -\sin\bigl(\theta(s_2) - \theta(s_1)\bigr)\\
    \sin\bigl(\theta(s_2) - \theta(s_1)\bigr)&amp; \cos\bigl(\theta(s_2) - \theta(s_1)\bigr)
  \end{pmatrix}.</span></p>
<p><strong>【解答】</strong> <em>Proof.</em> 记 <span class="tex-math tex-display">\bigl(\vec{x}(s_2), \vec{y}(s_2)\bigr) = \bigl(\vec{t}(s_1), \vec{n}(s_1)\bigr)
  \begin{pmatrix}
    \cos\bigl(\theta(s_2) - \theta(s_1)\bigr)&amp; -\sin\bigl(\theta(s_2) - \theta(s_1)\bigr)\\
    \sin\bigl(\theta(s_2) - \theta(s_1)\bigr)&amp; \cos\bigl(\theta(s_2) - \theta(s_1)\bigr)
  \end{pmatrix}.</span> 对 <span class="tex-math">s_2</span> 求导有： <span class="tex-math tex-display">\begin{align*}
  \frac{d\bigl(\vec{x}(s_2), \vec{y}(s_2)\bigr)}{ds_2}
  &amp;= \bigl(\vec{t}(s_1), \vec{n}(s_1)\bigr)
  \begin{pmatrix}
    -\sin\bigl(\theta(s_2) - \theta(s_1)\bigr)\,\dot\theta(s_2) &amp; -\cos\bigl(\theta(s_2) - \theta(s_1)\bigr)\,\dot\theta(s_2) \\
    \cos\bigl(\theta(s_2) - \theta(s_1)\bigr)\,\dot\theta(s_2) &amp; -\sin\bigl(\theta(s_2) - \theta(s_1)\bigr)\,\dot\theta(s_2)
  \end{pmatrix} \\
  &amp;= \bigl(\vec{t}(s_1), \vec{n}(s_1)\bigr)
  \begin{pmatrix}
    \cos\bigl(\theta(s_2) - \theta(s_1)\bigr)&amp; -\sin\bigl(\theta(s_2) - \theta(s_1)\bigr)\\
    \sin\bigl(\theta(s_2) - \theta(s_1)\bigr)&amp; \cos\bigl(\theta(s_2) - \theta(s_1)\bigr)
  \end{pmatrix}
  \begin{pmatrix}
    0 &amp; -\kappa(s_2) \\
    \kappa(s_2) &amp; 0
  \end{pmatrix} \\
  &amp;= \bigl(\vec{x}(s_2), \vec{y}(s_2)\bigr)
  \begin{pmatrix}
    0 &amp; -\kappa(s_2) \\
    \kappa(s_2) &amp; 0
  \end{pmatrix}
\end{align*}</span> 且 <span class="tex-math">\bigl(\vec{x}(s_2), \vec{y}(s_2)\bigr)\big|_{s_2 = s_1} = \bigl(\vec{t}(s_1), \vec{n}(s_1)\bigr)</span>。</p>
<p>由微分方程解的唯一性，知 <span class="tex-math tex-display">\bigl(\vec{x}(s_2), \vec{y}(s_2)\bigr) = \bigl(\vec{t}(s_2), \vec{n}(s_2)\bigr).</span> <strong>ps.（除解方程和利用常微分方程存在唯一性等方法。知道要证明 <span class="tex-math">\theta</span> 是旋转角度 3 分，标架方程 3 分，剩余过程 9 分酌情给分，所有作不严谨的近似不可以作为证明。）</strong></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">C : \vec{r} = \vec{r}(s)</span>，<span class="tex-math">s \in (a, b)</span> 为 <span class="tex-math">\mathbb{R}^{3}</span> 中的正则光滑曲线，其中 <span class="tex-math">s</span> 为弧长参数。记 <span class="tex-math">\kappa(s), \tau(s)</span> 为 <span class="tex-math">C</span> 的曲率和挠率。假定 <span class="tex-math">C</span> 落在某个半径为 <span class="tex-math">R</span> 的球面上并且 <span class="tex-math">\tau(s)</span> 处处非零。</p>
<p>(i) 试证 <span class="tex-math">\kappa(s)</span> 处处非零。</p>
<p>(ii) 试证 <span class="tex-math">\dfrac{\kappa}{\tau}\dfrac{d}{ds}\Bigl(\dfrac{1}{\kappa^{2}\tau}\dfrac{d\kappa}{ds}\Bigr)</span> 为常数，并求出这个常数。</p>
<p><strong>【解答】</strong> <em>Proof.</em> (i) <span class="tex-math">(5')</span> 由 <span class="tex-math">\vec{r} = \vec{r}(s)</span> 落在半径为 <span class="tex-math">R</span> 的球面上知，存在 <span class="tex-math">\vec{r}_0</span> 使得 <span class="tex-math tex-display">\langle \vec{r}(s) - \vec{r}_0, \vec{r}(s) - \vec{r}_0 \rangle = R^2 \quad \forall s \in (a, b).</span> 求导可得 <span class="tex-math tex-display">\begin{equation}
  \langle \dot{\vec{r}}, \vec{r} - \vec{r}_0 \rangle = 0 \tag{4.1}
\end{equation}</span> 再求导可知： <span class="tex-math tex-display">\begin{equation}
  \langle \ddot{\vec{r}}, \vec{r} - \vec{r}_0 \rangle + \langle \dot{\vec{r}}, \dot{\vec{r}} \rangle = 0 \tag{4.2}
\end{equation}</span> 由 <span class="tex-math">s</span> 为弧长参数可知 <span class="tex-math">\langle \dot{\vec{r}}, \dot{\vec{r}} \rangle = 1</span>，而 <span class="tex-math">\ddot{\vec{r}} = \kappa(s)\vec{n}(s)</span>，故由 (4.2) 可知，<span class="tex-math">\kappa(s)</span> 处处非零。</p>
<p>(ii) <span class="tex-math">(10')</span> 对 (4.2) 求导有： <span class="tex-math tex-display">\langle \dddot{\vec{r}}, \vec{r} - \vec{r}_0 \rangle + 3\langle \ddot{r}, \dot{r} \rangle = 0</span> 也就是： <span class="tex-math tex-display">\begin{equation}
  \langle \dddot{\vec{r}}, \vec{r} - \vec{r}_0 \rangle = 0 \tag{4.3}
\end{equation}</span> 从而 <span class="tex-math tex-display">\begin{align*}
  0 &amp;= \langle (\kappa(s)\vec{n}(s))', \vec{r} - \vec{r}_0 \rangle \\
    &amp;= \langle \dot\kappa(s)\vec{n}(s) + \kappa(s)(-\kappa(s)\vec{t}(s) + \tau(s)\vec{b}(s)), \vec{r} - \vec{r}_0 \rangle \\
    &amp;\overset{(4.1)}{=\!=\!=} \langle \dot\kappa(s)\vec{n}(s) + \kappa(s)\tau(s)\vec{b}(s), \vec{r} - \vec{r}_0 \rangle
\end{align*}</span> 于是 <span class="tex-math tex-display">\begin{equation}
  \langle \dot\kappa(s)\vec{n}(s) + \kappa(s)\tau(s)\vec{b}(s), \vec{r} - \vec{r}_0 \rangle = 0 \tag{4.4}
\end{equation}</span> 再对 (4.4) 求导可知 <span class="tex-math tex-display">\begin{align*}
  0 &amp;= \langle (\dot\kappa(s)\vec{n}(s) + \kappa(s)\tau(s)\vec{b}(s))', \vec{r} - \vec{r}_0 \rangle + \langle \kappa(s)\vec{n}(s) + \kappa(s)\tau(s)\vec{b}(s), \vec{t}(s) \rangle \\
    &amp;= \langle (\dot\kappa(s)\vec{n}(s) + \kappa(s)\tau(s)\vec{b}(s))', \vec{r} - \vec{r}_0 \rangle \\
    &amp;= \langle (\ddot\kappa - \kappa\tau^2)\vec{n} + (2\dot\kappa\tau + \kappa\dot\tau)\vec{b} - \dot\kappa\kappa\vec{t}, \vec{r} - \vec{r}_0 \rangle \\
    &amp;\overset{(4.1)}{=\!=\!=} \langle (\ddot\kappa - \kappa\tau^2)\vec{n} + (2\dot\kappa\tau + \kappa\dot\tau)\vec{b}, \vec{r} - \vec{r}_0 \rangle
\end{align*}</span> 从而 <span class="tex-math tex-display">\begin{equation}
  \langle (\ddot\kappa - \kappa\tau^2)\vec{n} + (2\dot\kappa\tau + \kappa\dot\tau)\vec{b}, \vec{r} - \vec{r}_0 \rangle = 0 \tag{4.5}
\end{equation}</span> 结合 (4.1),(4.4),(4.5) 可知 <span class="tex-math tex-display">\vec{t}(s),\quad \dot\kappa(s)\vec{n}(s) + \kappa(s)\tau(s)\vec{b}(s),\quad (\ddot\kappa - \kappa\tau^2)\vec{n} + (2\dot\kappa\tau + \kappa\dot\tau)\vec{b}</span> 均与 <span class="tex-math">\vec{r} - \vec{r}_0</span> 垂直，故其应在同一个平面上，混合积为 0。也就是 <span class="tex-math tex-display">\begin{equation}
  \begin{aligned}
  0 &amp;= \langle \vec{t}(s) \wedge (\dot\kappa(s)\vec{n}(s) + \kappa(s)\tau(s)\vec{b}(s)), (\ddot\kappa - \kappa\tau^2)\vec{n} + (2\dot\kappa\tau + \kappa\dot\tau)\vec{b} \rangle \\
    &amp;= -\kappa\tau(\ddot\kappa - \kappa\tau^2) + \dot\kappa(2\dot\kappa\tau + \kappa\dot\tau)
  \end{aligned} \tag{4.6}
\end{equation}</span> 另一方面， <span class="tex-math tex-display">\frac{d}{ds}\Bigl(\frac{1}{\kappa^2\tau}\frac{d\kappa}{ds}\Bigr)
  = \frac{\ddot\kappa(\kappa^2\tau) - \dot\kappa(2\kappa\dot\kappa\tau + \kappa^2\dot\tau)}{(\kappa^2\tau)^2}
  = \frac{\ddot\kappa\kappa\tau - 2\dot\kappa^2\tau - \kappa\dot\kappa\dot\tau}{\kappa^3\tau^2}</span> 结合 (4.6) 可知，<span class="tex-math">\ddot\kappa\kappa\tau - 2\dot\kappa^2\tau - \kappa\dot\kappa\dot\tau = \kappa^2\tau^3</span>，故 <span class="tex-math tex-display">\frac{\kappa}{\tau}\frac{d}{ds}\Bigl(\frac{1}{\kappa^2\tau}\frac{d\kappa}{ds}\Bigr) = 1.</span> <strong>ps.（第一问我们知道 <span class="tex-math">\kappa = 0</span> 的时候，不能定义标架，题目本身有些问题，基本都给了分，同样，所有称在附近为直线的这样的描述是不能作为证明的。第二问对球面曲线方程求导，并得到曲率挠率关系 3 分，过程正确 6 分，结果常数算出为 1 满分）</strong></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（30 分）给定 <span class="tex-math">\mathbb{R}^{3}</span> 中的正则光滑曲线 <span class="tex-math">C : \vec{\rho} = \vec{\rho}(u)</span>，<span class="tex-math">u \in (u_{0}, u_{1})</span>。这里，<span class="tex-math">u</span> 为弧长参数。记 <span class="tex-math">\kappa(u)</span> 为曲线 <span class="tex-math">C</span> 的曲率。假定 <span class="tex-math">\forall u \in (u_{0}, u_{1})</span> 有 <span class="tex-math">0 &lt; \kappa(u) &lt; 1/a</span>，其中 <span class="tex-math">a</span> 是一个正实数。记 <span class="tex-math">\vec{N} = \vec{N}(u)</span> 和 <span class="tex-math">\vec{B} = \vec{B}(u)</span> 为曲线 <span class="tex-math">C</span> 的主法向量和副法向量。考察参数曲面 <span class="tex-math tex-display">S : \vec{r} = \vec{r}(u, v) = \vec{\rho}(u) + a\vec{N}(u)\cos v + a\vec{B}(u)\sin v,
  \quad u \in (u_{0}, u_{1}),\ v \in (0, 2\pi).</span></p>
<p>(i) 证明：<span class="tex-math">S</span> 为正则曲面。</p>
<p>(ii) 判断 <span class="tex-math">\vec{r}_{u}(u, v)</span> 和 <span class="tex-math">\vec{r}_{v}(u, v)</span> 是否为 <span class="tex-math">S</span> 在点 <span class="tex-math">\vec{r}(u, v)</span> 处的主方向，并说明理由。</p>
<p>(iii) 当 <span class="tex-math">\vec{\rho}</span> 为平面曲线时，求曲面 <span class="tex-math">S</span> 的主曲率、平均曲率，并判断该曲面是否为极小曲面。<a href="#fn1" class="footnote-ref" id="fnref1" role="doc-noteref"><sup>1</sup></a></p>
<p><strong>【解答】</strong> <em>Proof.</em> (i) <span class="tex-math">(8')</span> 记 <span class="tex-math">\vec{T}(u)</span> 为曲线 <span class="tex-math">C</span> 的切向量。则 <span class="tex-math tex-display">\begin{align*}
  \mathbf{r}_u &amp;= \mathbf{T}(u) + a(-\kappa(u)\mathbf{T}(u) + \tau(u)\mathbf{B}(u))\cos v + a(-\tau(u)\mathbf{N}(u))\sin v \\
  &amp;= (1 - a\kappa(u)\cos v)\mathbf{T}(u) - a\tau(u)\sin v\,\mathbf{N}(u) + a\tau(u)\cos v\,\mathbf{B}(u) \quad\cdots\cdots\ (2') \\
  \mathbf{r}_v &amp;= -a\mathbf{N}(u)\sin v + a\mathbf{B}(u)\cos v \quad\cdots\cdots\ (2')
\end{align*}</span> 从而 <span class="tex-math">\mathbf{r}_u \wedge \mathbf{r}_v = -a(1 - a\kappa(u)\cos v)(\cos v\,\mathbf{N}(u) + \sin v\,\mathbf{B}(u))</span>，<span class="tex-math">v \in (0, 2\pi)</span> <span class="tex-math">\cdots\cdots\ (2')</span></p>
<p>由 <span class="tex-math">\kappa(u) &lt; 1/a</span> 可知 <span class="tex-math">\mathbf{r}_u \wedge \mathbf{r}_v \ne 0</span>。<span class="tex-math">\cdots\cdots\ (2')</span></p>
<p>从而 <span class="tex-math">S</span> 为正则曲面（可微性显然）。</p>
<p><strong>ps.（凡得出 <span class="tex-math">\mathbf{r}_u \wedge \mathbf{r}_v \ne 0</span> 的均可得 8 分，未得出者按步骤给分）</strong></p>
<p>(ii) <span class="tex-math">(12')</span> <span class="tex-math tex-display">\mathbf{n} = \frac{\mathbf{r}_u \wedge \mathbf{r}_v}{|\mathbf{r}_u \wedge \mathbf{r}_v|} = -\cos v\,\mathbf{N}(u) - \sin v\,\mathbf{B}(u) \quad\cdots\cdots\ (1')</span> 从而可知： <span class="tex-math tex-display">\begin{align*}
  -\mathbf{n}_u &amp;= -\kappa(u)\cos v\,\mathbf{T}(u) + \tau(u)\cos v\,\mathbf{B}(u) - \tau(u)\sin v\,\mathbf{N}(u) \quad\cdots\cdots\ (1') \\
  -\mathbf{n}_v &amp;= \frac{1}{a}\mathbf{r}_v \quad\cdots\cdots\ (1')
\end{align*}</span> 于是 <span class="tex-math">\mathcal{W}(r_v) = -\mathbf{n}_v = \frac{1}{a}\mathbf{r}_v</span>，可得 <span class="tex-math">r_v</span> 为主方向 <span class="tex-math">\cdots\cdots\ (1')</span></p>
<p><strong>ps.（凡得出 <span class="tex-math">r_v</span> 为主方向的均可以得到上述 4 分，未得出者按步骤给分）</strong></p>
<p>下面来考察 <span class="tex-math">\mathbf{r}_u</span>： <span class="tex-math tex-display">\mathbf{n}_u \text{ 为主方向} \Leftrightarrow \exists \lambda(u, v)\ \text{s.t.}\ \mathcal{W}(r_u) = -\mathbf{n}_u = \lambda\mathbf{r}_u
  \iff
  \begin{cases}
    \lambda(1 - a\kappa(u)\cos v) = -\kappa(u)\cos v \\
    -a\lambda\tau(u)\sin v = -\tau(u)\sin v \\
    a\lambda\tau(u)\cos v = \tau(u)\cos v
  \end{cases} \tag{5.1}</span> 情形 1：在 <span class="tex-math">(u, v)</span> 处有 <span class="tex-math">\tau(u) = 0</span>，则 <span class="tex-math tex-display">\lambda = \frac{\kappa(u)\cos v}{a\kappa(u)\cos v - 1}</span> 此时 <span class="tex-math">r_u</span> 为主方向 <span class="tex-math">\cdots\cdots\ (4')</span></p>
<p>情形 2：在 <span class="tex-math">(u, v)</span> 处有 <span class="tex-math">\tau(u) \ne 0</span>，则 <span class="tex-math">\lambda = 1/a</span>（由式 (5.1) 的 2，3 两式），再代入 1 式可得 <span class="tex-math">\frac{1}{a} = -\dfrac{\kappa(u)\cos v}{1 - a\kappa(u)\cos v} \Leftrightarrow \frac{1}{a} = 0</span>，这是不可能的。从而此时 <span class="tex-math">r_u</span> 不为主方向 <span class="tex-math">\cdots\cdots\ (4')</span></p>
<p><strong>ps.（凡是用 <span class="tex-math">\langle r_u, r_v \rangle = 0</span> 判断主方向的：得出 <span class="tex-math">\tau = 0</span> 时，<span class="tex-math">r_u, r_v</span> 为主方向得 4 分；认为 <span class="tex-math">\langle r_u, r_v \rangle \ne 0</span> 得出 <span class="tex-math">r_u, r_v</span> 均非主方向的不得分。此外按步骤给分）</strong></p>
<p>(iii) <span class="tex-math">(10')</span> 此时 <span class="tex-math">\tau(u) = 0</span>，对应情形 1。<span class="tex-math">\cdots\cdots\ (2')</span></p>
<p><strong>ps.（第二问没有算对的同学，得出第一、第二基本量得 2 分）</strong></p>
<p>从而主曲率为 <span class="tex-math">-\dfrac{\kappa(u)\cos v}{1 - a\kappa(u)\cos v}</span>，<span class="tex-math">\dfrac{1}{a}</span> <span class="tex-math">\cdots\cdots\ (4')</span></p>
<p>平均曲率为： <span class="tex-math tex-display">H = \frac{1}{2}\Bigl(\frac{1}{a} - \frac{\kappa(u)\cos v}{1 - a\kappa(u)\cos v}\Bigr) \quad\cdots\cdots\ (2')</span> 而 <span class="tex-math">H = 0 \Leftrightarrow \cos v = \dfrac{1}{2a\kappa(u)}</span>，<span class="tex-math">\forall (u, v)</span>，这是不可能的，故非极小曲面 <span class="tex-math">\cdots\cdots\ (2')</span></p>
</dd>
</dl>
<section id="footnotes" class="footnotes footnotes-end-of-document" role="doc-endnotes">
<hr />
<ol>
<li id="fn1"><p>原卷此处下方有手写批注“<span class="tex-math">\tau = 0</span>，<span style="color: red">[原卷字迹不清]</span>”。<a href="#fnref1" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
</ol>
</section>
</div>
