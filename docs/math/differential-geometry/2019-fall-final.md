---
title: "2019 年秋季学期微分几何期末试卷"
---

# 2019 年秋季学期微分几何期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/pdf/2019-fall-final.pdf) · [⬇️ 下载 PDF（70 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/differential-geometry/pdf/2019-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/latex/2019-fall-final/2019-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/raw/2019-fall-final.pdf)

</div>

<div class="exam-body" v-pre>
<p>注 1：回忆三维欧氏空间中二维曲面在正交参数系下的高斯方程如下。设 <span class="tex-math">S : \vec{r} = \vec{r}(u, v)</span> 为 <span class="tex-math">\mathbb{R}^3</span> 中的正则光滑曲面，<span class="tex-math">(u, v)</span> 为正交参数系。如果 <span class="tex-math">S</span> 的第一、第二基本形式分别 <span class="tex-math tex-display">\mathrm{I} = E\,du\,du + G\,dv\,dv, \qquad \mathrm{II} = L\,du\,du + 2M\,du\,dv + N\,dv\,dv,</span> 则如下方程成立： <span class="tex-math tex-display">-\frac{1}{\sqrt{EG}} \left\{ \left( \frac{(\sqrt{E})_v}{\sqrt{G}} \right)_v + \left( \frac{(\sqrt{G})_u}{\sqrt{E}} \right)_u \right\} = \frac{LN - M^2}{EG}.</span></p>
<p>注 2：本试卷共四个大题，满分 120 分（含 20 分附加题）。</p>
<dl class="exam-list">
<dt><span>一.</span></dt>
<dd>
<p>设 <span class="tex-math">S : \vec{r} = \vec{r}(u, v)</span>，<span class="tex-math">(u, v) \in D</span> 为 <span class="tex-math">\mathbb{R}^3</span> 中的正则光滑曲面。已知其第一基本形式为 <span class="tex-math tex-display">ds^2 = du\,du + (u - v)^2\,dv\,dv.</span> 这里，<span class="tex-math">D = \{(u, v) \in \mathbb{R}^2 \mid u &gt; v\}</span> 为 <span class="tex-math">\mathbb{R}^2</span> 的一个区域。求 <span class="tex-math">S</span> 的高斯曲率。(5分)</p>
</dd>
<dt><span>二.</span></dt>
<dd>
<p>考察欧氏空间 <span class="tex-math">\mathbb{R}^3</span> 中的单位球面 <span class="tex-math tex-display">S^2 := \left\{ (x, y, z) \in \mathbb{R}^3 \,\middle|\, x^2 + y^2 + z^2 = 1 \right\}.</span> 回顾到由球极投影给出的 <span class="tex-math">S^2 - \{(0, 0, 1)\}</span> 的参数化为 <span class="tex-math tex-display">x = \frac{2u}{1 + u^2 + v^2}, \qquad y = \frac{2v}{1 + u^2 + v^2}, \qquad z = \frac{u^2 + v^2 - 1}{1 + u^2 + v^2}.</span></p>
<dl class="exam-list">
<dt><span>i)</span></dt>
<dd>
<p>计算 <span class="tex-math">S^2 - \{(0, 0, 1)\}</span> 在 <span class="tex-math">(u, v)</span> 参数下的第一基本形式和高斯曲率。(15分)</p>
</dd>
<dt><span>ii)</span></dt>
<dd>
<p>记南极点 <span class="tex-math">(0, 0, -1)</span> 为 <span class="tex-math">P</span>。取 <span class="tex-math">P</span> 处的长度为 <span class="tex-math">2\pi/3</span>、且方向与东经 <span class="tex-math">117^\circ</span> 经线（方向与 <span class="tex-math">z</span> 增大方向一致）在 <span class="tex-math">P</span> 点的切向量同向的 <span class="tex-math">S^2</span> 的切向量 <span class="tex-math">\vec{v}</span>。求点 <span class="tex-math">\exp_P(\vec{v})</span> 的经纬度。(5分)</p>
</dd>
<dt><span>iii)</span></dt>
<dd>
<p>试判断 <span class="tex-math">S^2 - \{(0, 0, 1)\}</span> 上是否存在光滑的单位切向量场。如有请构造，如没有请详述理由。(10分)</p>
</dd>
<dt><span>iv)</span></dt>
<dd>
<p>试判断 <span class="tex-math">S^2 - \{(0, 0, 1)\}</span> 上是否存在沿 <span class="tex-math">S^2 - \{(0, 0, 1)\}</span> 上任意光滑曲线均平行的非零光滑切向量场。如有请构造，如没有请详述理由。(附加题 10分)</p>
</dd>
</dl>
</dd>
<dt><span>三.</span></dt>
<dd>
<p>考虑正则曲面片 <span class="tex-math tex-display">S : \vec{r} = \vec{r}(u, v) = (f(u)\cos v,\, f(u)\sin v,\, g(u)), \quad u \in (-\infty, +\infty),\ v \in (-\pi, \pi).</span> 其中，<span class="tex-math">f, g : (-\infty, +\infty) \to \mathbb{R}</span> 均为光滑函数，满足 <span class="tex-math">f &gt; 0</span>，<span class="tex-math">g' &gt; 0</span>，<span class="tex-math">f'^2 + g'^2 = 1</span>。</p>
<dl class="exam-list">
<dt><span>i)</span></dt>
<dd>
<p>设 <span class="tex-math">C : u = u(s),\ v = v(s)</span> 是 <span class="tex-math">S</span> 上的一条光滑测地线，其中 <span class="tex-math">s</span> 为弧长参数。证明 <span class="tex-math">\bigl\langle \frac{d\vec{r}(u(s), v(s))}{ds},\ \frac{\partial \vec{r}}{\partial v}(u(s), v(s)) \bigr\rangle</span> 是与 <span class="tex-math">s</span> 无关的常数。(10分)</p>
</dd>
<dt><span>ii)</span></dt>
<dd>
<p>设 <span class="tex-math">v_0 \in (-\pi, \pi)</span> 为一固定值，求 <span class="tex-math">u</span>-曲线 <span class="tex-math">\vec{r} = \vec{r}(u, v_0)</span>，<span class="tex-math">u \in (-\infty, +\infty)</span> 的测地曲率。设 <span class="tex-math">u_0 \in (-\infty, +\infty)</span> 为一固定值，求 <span class="tex-math">v</span>-曲线 <span class="tex-math">\vec{r} = \vec{r}(u_0, v)</span>，<span class="tex-math">v \in (-\pi, \pi)</span> 的测地曲率。(10分)</p>
</dd>
<dt><span>iii)</span></dt>
<dd>
<p>设 <span class="tex-math">u_0 \in (-\infty, +\infty)</span> 为一固定值。考虑有向曲线 <span class="tex-math">C_{u_0} : \vec{r} = \vec{r}(u_0, v)</span>，<span class="tex-math">v \in (0, \pi/2)</span>。（方向为参数增大方向。）求积分 <span class="tex-math tex-display">\int_{C_{u_0}} k_g \, ds,</span> 这里 <span class="tex-math">k_g</span> 为 <span class="tex-math">C_{u_0}</span> 的测地曲率，<span class="tex-math">s</span> 为 <span class="tex-math">C_{u_0}</span> 的弧长参数。(5分)</p>
</dd>
<dt><span>iv)</span></dt>
<dd>
<p>判断切向量 <span class="tex-math">\vec{r}_u, \vec{r}_v</span> 是否为 Weingarten 变换的特征向量并说明理由。(10分)</p>
</dd>
<dt><span>v)</span></dt>
<dd>
<p>求 <span class="tex-math">\int_{\vec{r}(D)} K \, dA</span>。其中，<span class="tex-math">D := \{(u, v) \in \mathbb{R}^2 \mid u \in (0, 1),\ v \in (0, \pi/2)\}</span>，<span class="tex-math">K</span> 为 <span class="tex-math">S</span> 的高斯曲率，<span class="tex-math">dA</span> 为面积元。(10分)</p>
</dd>
</dl>
</dd>
<dt><span>四.</span></dt>
<dd>
<p>设 <span class="tex-math">C : \vec{r}_0 = \vec{r}_0(s)</span>，<span class="tex-math">s \ge 0</span> 为 <span class="tex-math">\mathbb{R}^3</span> 中的一条以 <span class="tex-math">s</span> 为弧长参数的正则光滑闭曲线，满足 <span class="tex-math tex-display">\forall s \ge 0, \qquad \vec{r}_0(s) = \vec{r}_0(s + L).</span> 这里，<span class="tex-math">L</span> 是一个正的常数。考虑由如下偏微分方程初值问题给出的 <span class="tex-math">C</span> 在 <span class="tex-math">\mathbb{R}^3</span> 中的运动： <span class="tex-math tex-display">\begin{align*}
  \frac{\partial \vec{r}(s, t)}{\partial t} &amp;= \frac{\partial \vec{r}(s, t)}{\partial s} \times \frac{\partial^2 \vec{r}(s, t)}{\partial s^2}, \qquad s, t &gt; 0, \\
  \vec{r}(s, 0) &amp;= \vec{r}_0(s), \qquad s \ge 0, \\
  \vec{r}(s, t) &amp;= \vec{r}(s + L, t), \qquad s \ge 0,\ t &gt; 0.
\end{align*}</span> 这里“<span class="tex-math">\times</span>”指向量外积（向量积）。假定上述初值问题在 <span class="tex-math">0 \le t &lt; M,\ s \ge 0</span> 时有光滑解 <span class="tex-math">\vec{r}(s, t)</span>。其中 <span class="tex-math">M</span> 是某个正数。记 <span class="tex-math">\kappa(s, t)</span> 为曲线 <span class="tex-math">\vec{r}(s, t)</span> 在 <span class="tex-math">t</span> 时刻的曲率，假定 <span class="tex-math">\kappa(s, t) &gt; 0</span>（<span class="tex-math">\forall s \ge 0,\ \forall t \in [0, M)</span>）。记 <span class="tex-math">\tau(s, t)</span> 为曲线 <span class="tex-math">\vec{r}(s, t)</span> 在 <span class="tex-math">t</span> 时刻的挠率。考虑如下问题：</p>
<dl class="exam-list">
<dt><span>i)</span></dt>
<dd>
<p>证明：对任意固定的 <span class="tex-math">t \in [0, M)</span>，参数 <span class="tex-math">s</span> 是曲线 <span class="tex-math">\vec{r}(s, t)</span> 的弧长参数。(5分)</p>
</dd>
<dt><span>ii)</span></dt>
<dd>
<p>证明：<span class="tex-math">\kappa = \kappa(s, t)</span> 满足如下运动方程： <span class="tex-math tex-display">\frac{\partial \kappa}{\partial t} = -2\tau \frac{\partial \kappa}{\partial s} - \kappa \frac{\partial \tau}{\partial s}.</span> (10分)</p>
</dd>
<dt><span>iii)</span></dt>
<dd>
<p>证明：积分 <span class="tex-math">\int_0^L \kappa(s, t)^2 \, ds</span> 是与 <span class="tex-math">t</span> 无关的常数。(5分)</p>
</dd>
<dt><span>iv)</span></dt>
<dd>
<p>试证明：积分 <span class="tex-math">\int_0^L \tau(s, t) \, ds</span> 和 <span class="tex-math">\int_0^L \kappa(s, t)^2 \tau(s, t) \, ds</span> 均是与 <span class="tex-math">t</span> 无关的常数。[ 提示：可以写出 <span class="tex-math">\tau = \tau(s, t)</span> 满足的运动方程。 ]（附加题 10分）</p>
</dd>
</dl>
</dd>
</dl>
</div>
