---
title: "2024 年秋季学期微分方程引论期末试卷（B 卷）"
---

# 2024 年秋季学期微分方程引论期末试卷（B 卷）

<div class="exam-links">

[下载 PDF（65 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/ode-and-pde/pdf/2024-fall-final-b.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/ode-and-pde/latex/2024-fall-final-b/2024-fall-final-b.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>一、</strong>(1). (15分)用分离变量法求热传导方程的解. <span class="tex-math tex-display">\begin{cases}
  \partial_t^2 u-\partial_x^2 u=(f(x)+1)\mathrm{e}^{-t},\quad 0&lt;x&lt;l,\ t&gt;0, \\[3pt]
  u(x,0)=\varphi(x),\quad u_t(x,0)=\psi(x),\quad 0\le x\le l, \\[3pt]
  u(0,t)=\mathrm{e}^{-t},\quad u_x(l,t)=0,\quad t\ge 0.
\end{cases}</span> (2). (10分)证明这个方程的古典解是唯一的.</p>
<p><strong>二、(15分)</strong>设<span class="tex-math">B^+(R)=\{x=(x_1,x_2)\in\mathbb{R}^2\mid x_2&gt;0,\ |x|&lt;R\}</span>. 用格林函数法求边值问题 <span class="tex-math tex-display">\begin{cases}
  \Delta u=f(x), \\[2pt]
  u|_{\partial B^+(R)}=g(x)
\end{cases}</span> 的解.</p>
<p><strong>三、(15分)</strong>设<span class="tex-math">\varphi(x)</span>是<span class="tex-math">\mathbb{R}^n</span>中具有紧支集的光滑函数，考虑热方程初值问题 <span class="tex-math tex-display">\begin{cases}
  u_t-\Delta u+u=0,\quad x\in\mathbb{R}^n,\ t&gt;0, \\[3pt]
  u|_{t=0}=\varphi(x),\quad x\in\mathbb{R}^n.
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>用 Fourier 变换求解以上初值问题的解<span class="tex-math">u(x,t)</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>是否存在正整数<span class="tex-math">N</span>及常数<span class="tex-math">c&gt;0</span>，使得<span class="tex-math">\displaystyle\lim_{t\to+\infty}t^N|u(t,x)|=c</span>?</p>
</dd>
</dl>
<p><strong>四、(10分)</strong>令<span class="tex-math">\Omega\subset\mathbb{R}^3</span>是有界开集. 设<span class="tex-math">u\in C^2(\Omega)</span>满足平均值性质，即对于任意的<span class="tex-math">B(x,r)\subset\Omega</span>，有 <span class="tex-math tex-display">u(x)=\frac{1}{4\pi r^2}\int_{\partial B(x,r)}u(y)\,\mathrm{d}S(y).</span> 证明：<span class="tex-math">u</span>是调和函数.</p>
<p><strong>五、(15分)</strong>令<span class="tex-math">Q_T=(0,l)\times(0,T]</span>. 证明下面热传导方程 <span class="tex-math tex-display">\begin{cases}
  \partial_t u-\partial_{xx}u-\dfrac{2}{l-x+1}\partial_x u-\dfrac{2}{(l-x+1)^2}u=0,\quad 0&lt;x&lt;l,\ t&gt;0, \\[8pt]
  u(x,0)=0,\quad 0\le x\le l, \\[4pt]
  u(0,t)=0,\quad (u_x+x)(l,t)=0,\quad t\ge 0
\end{cases}</span></p>
<div class="flushright">
<p><span>（原卷标注：第二个边界条件应改为<span class="tex-math">(u_x+u)(l,t)=0</span>.）</span></p>
</div>
<p>在<span class="tex-math">C^{1,2}(Q_T)\cap C(\overline{Q}_T)</span>中只有零解.</p>
<p><strong>六、(15分)</strong>设<span class="tex-math">\varphi(x),\psi(x)</span>是具有紧支集的光滑函数，<span class="tex-math">u</span>是波动方程 <span class="tex-math tex-display">\begin{cases}
  \partial_{tt}u-\Delta u=0,\quad x\in\mathbb{R}^n,\ t\in\mathbb{R}, \\[3pt]
  u(x,0)=\varphi(x),\quad \partial_t u(x,0)=\psi(x),\quad x\in\mathbb{R}^n
\end{cases}</span> 的解.</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求<span class="tex-math">u</span>的 Fourier 变换，并由此证明：存在常数<span class="tex-math">C&gt;0</span>，使得对于任意的区间<span class="tex-math">I\subset\mathbb{R}</span>， <span class="tex-math tex-display">\left\|\int_I u\,\mathrm{d}t\right\|_{\dot{H}^2}\le C\left(\|\varphi\|_{\dot{H}^1}+\|\psi\|_{L^2}\right).</span> 其中<span class="tex-math">\|f\|_{\dot{H}^k}=\||\xi|^k\hat{f}(\xi)\|_{L^2}</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\|f\|_{\dot{H}^k}\ (k=1,2)</span>有另一等价定义：<span class="tex-math">\|f\|_{\dot{H}^2}=\|\Delta u\|_{L^2}</span>，<span class="tex-math">\|f\|_{\dot{H}^1}=\|\nabla f\|_{L^2}</span>. 用能量估计证明上面的结论，即 <span class="tex-math tex-display">\left\|\int_I u\,\mathrm{d}t\right\|_{\dot{H}^2}\le C\left(\|\varphi\|_{\dot{H}^1}+\|\psi\|_{L^2}\right).</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>如果<span class="tex-math">\varphi,\psi</span>具有支集<span class="tex-math">E=\{x\mid |x|\le R\}</span>，那么<span class="tex-math">E</span>的决定区域和影响区域是什么?</p>
</dd>
</dl>
<p>(本题中你可以不加证明地使用积分与求导交换顺序或交换积分顺序.)</p>
<p><strong>七、(15分)</strong>设<span class="tex-math">\Omega\subset\mathbb{R}^n</span>是一个有界开集. <span class="tex-math">x_0\in\partial\Omega</span>. 如果<span class="tex-math">u\in C^2(\Omega)\cap C(\overline{\Omega}\setminus\{x_0\})</span>满足 <span class="tex-math tex-display">\begin{cases}
  \Delta u=0,\quad x\in\Omega, \\[3pt]
  u|_{\partial\Omega\setminus\{x_0\}}=g(x), \\[3pt]
  \displaystyle\lim_{x\to x_0}|u(x)|\le M_0,
\end{cases}</span> 证明： <span class="tex-math tex-display">\sup_{x\in\Omega}|u(x)|\le\max\left\{M_0,\ \sup_{\partial\Omega\setminus\{x_0\}}|g(x)|\right\}.</span></p>
<p><span id="LastPage" data-label="LastPage"></span></p>
</div>
