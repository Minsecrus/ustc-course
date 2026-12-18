---
title: "2020 年秋季学期理论力学第一次期中试卷（袁业飞班）"
---

# 2020 年秋季学期理论力学第一次期中试卷（袁业飞班）

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/pdf/2020-fall-midterm1.pdf) · [⬇️ 下载 PDF（76 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/theoretical-mechanics/pdf/2020-fall-midterm1.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/latex/2020-fall-midterm1/2020-fall-midterm1.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/2020-fall-midterm1.pdf)

</div>

<div class="exam-body" v-pre>
<div class="center">
<p>考试时间：2020 年 10 月 30 日，9:45–11:45（120 分钟）</p>
</div>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/theoretical-mechanics/2020-fall-midterm1-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>变分法（25 分）</strong>。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>根据费马原理，证明光的折射定律： <span class="tex-math tex-display">\begin{equation}
n_1\sin\theta_1=n_2\sin\theta_2
\end{equation}</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>我们可以将太阳周围的弯曲时空等价为折射率为：<span class="tex-math">n(r)=1-V(r)=1+GM_\odot/c^2r</span> 的光学介质，其中 <span class="tex-math">V(r)</span> 为太阳的引力势能。试估算星光掠过太阳表面的偏折角。<strong>提示：</strong>你当然可以根据费马原理直接写出光线的运动方程并求解。另一种简单的思路是，光基本走直线：<span class="tex-math">r\cos\phi=R_\odot</span>，其中 <span class="tex-math">\phi</span> 在近日点取为 0。由于光的折射，从半径 <span class="tex-math">r\to r+\Delta r</span> 之间，导致偏折角的变化为 <span class="tex-math">\Delta\phi</span>。两者应该满足如下的光的折射定律： <span class="tex-math tex-display">\begin{equation}
n(r+\Delta r)\cos(\phi+\Delta\phi)\simeq n(r)\cos\phi
\end{equation}</span></p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>哈密顿定理：最小作用量原理（25 分）</strong>。考虑质量为 <span class="tex-math">m</span> 的粒子在地球表面的重力场（重力加速度为 <span class="tex-math">g</span>）中垂向运动。粒子的拉格朗日量为： <span class="tex-math tex-display">\begin{equation}
L(z,\dot z)=\frac12m\dot z^2-mgz
\end{equation}</span> 假设粒子在 <span class="tex-math">t_0=0</span> 时的位置为 <span class="tex-math">z_0=0</span>，在 <span class="tex-math">t_1</span> 时的位置为 <span class="tex-math">z=z_1</span>。根据哈密顿原理，我们要猜测粒子的轨道运动方程：<span class="tex-math">z(t)</span>，使得作用量： <span class="tex-math tex-display">\begin{equation}
S[z(t)]=\int_0^{t_1}L(z,\dot z)dt
\end{equation}</span> 取极值。假设我们猜测粒子的运动方程有如下的形式： <span class="tex-math tex-display">\begin{equation}
z(t)=z_0+v_0t+\frac12at^2
\end{equation}</span> 其中参数 <span class="tex-math">z_0</span> 和 <span class="tex-math">v_0</span> 的选择使得 <span class="tex-math">z(t)</span> 通过两个端点：<span class="tex-math">(0,0),(t_1,z_1)</span>。<span class="tex-math">a</span> 是一个可调参数。根据 <span class="tex-math">z(t)</span> 的表达式计算作用量 <span class="tex-math">S</span> 的值。显然，<span class="tex-math">S</span> 是可调参数 <span class="tex-math">a</span> 的函数。如果 <span class="tex-math">S</span> 取极值，那么相应的 <span class="tex-math">a</span> 是多少？</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>拉格朗日力学（25 分）</strong>。考虑在转动参考系中质量为 <span class="tex-math">m</span> 的自由粒子的运动。假设转动参考系坐标为 <span class="tex-math">(x',y',z')</span>，实验室参考系（惯性系）坐标为 <span class="tex-math">(x,y,z)</span>，开始时两参考系坐标轴重合。转动参考系绕 <span class="tex-math">z'</span> 轴转动： <span class="tex-math tex-display">\begin{equation}
x'=x\cos\theta(t)+y\sin\theta(t),\quad y'=-x\sin\theta(t)+y\cos\theta(t),\quad z'=z
\end{equation}</span> 其中 <span class="tex-math">\theta(t)</span> 为给定的函数。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>写出系统在转动参考系中的拉格朗日量 <span class="tex-math">L=L(x',y',z',\dot x',\dot y',\dot z',t)</span>。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>根据欧拉-拉格朗日方程写出系统在转动参考系中的动力学方程，并说明哪些项分别对应科里奥利力，离心力和欧拉力（与 <span class="tex-math">d\omega/dt</span> 有关，<span class="tex-math">\omega\equiv\dot\theta</span>）。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>Noether 定理（25 分）</strong>。考虑光线在平面介质中的传播。根据费马原理，光线的作用量为： <span class="tex-math tex-display">\begin{equation}
S[x(t),y(t)]=\frac1c\int_{t_0}^{t_1}n(x(t),y(t))\sqrt{\dot x^2+\dot y^2}dt
\end{equation}</span></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>假设介质的折射率 <span class="tex-math">n=n(y)</span> 只与 <span class="tex-math">y</span> 坐标有关，即系统具有沿着 <span class="tex-math">x</span> 方向的平移不变性。试根据 Noether 定理，证明光的折射定律：<span class="tex-math">n\cos\theta=\text{const.}</span>，其中 <span class="tex-math">\cos\theta=\dot x/\sqrt{\dot x^2+\dot y^2}</span>。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>假设介质折射率相对于原点具有旋转对称性，类似第一题的第二小题（1b）。试根据 Noether 定理证明如下的守恒量–Smith-Helmholtz 不变量： <span class="tex-math tex-display">\begin{equation}
n(x\sin\theta-y\cos\theta)=\text{const.}
\end{equation}</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
