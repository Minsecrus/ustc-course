---
title: "2017 年秋季学期微分方程 I 期末试卷"
---

# 2017 年秋季学期微分方程 I 期末试卷

<div class="exam-links">

[下载 PDF（56 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/ode-and-pde/pdf/2017-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/ode-and-pde/latex/2017-fall-final/2017-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（20 分）求解 <span class="tex-math tex-display">\begin{cases}
    u_{tt} = a^2 u_{xx} + 2xt, &amp; t &gt; 0,\ -\infty &lt; x &lt; +\infty, \\[4pt]
    u|_{t=0} = x^2,\ u_t|_{t=0} = \sin 2x, &amp; -\infty &lt; x &lt; +\infty.
  \end{cases}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（20 分）求解 <span class="tex-math tex-display">\begin{cases}
    \Delta_2 u = 1, &amp; 1 &lt; r &lt; 2, \\[4pt]
    u|_{r=1} = \dfrac{5}{4} + \cos^2\theta, &amp; 0 \le \theta \le 2\pi, \\[8pt]
    u|_{r=2} = 1 + \sin^2\theta, &amp; 0 \le \theta \le 2\pi.
  \end{cases}</span> 这里 <span class="tex-math">(r,\theta)</span> 为极坐标.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（20 分）求解方程组 <span class="tex-math tex-display">\begin{cases}
    u_t = u_{xx} + v, &amp; t &gt; 0,\ x \in (0,\pi), \\[3pt]
    v_t = v_{xx}, &amp; t &gt; 0,\ x \in (0,\pi), \\[3pt]
    u(t,0) = u(t,\pi) = v(t,0) = v(t,\pi) = 0, &amp; t &gt; 0, \\[3pt]
    u(0,x) = \sin x, &amp; x \in [0,\pi], \\[3pt]
    v(0,x) = \sin 2x, &amp; x \in [0,\pi].
  \end{cases}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（20 分）考虑 <span class="tex-math tex-display">\begin{cases}
    u_t = u_{xx} + u_x, &amp; t &gt; 0,\ x \in (0,2\pi), \\[3pt]
    u(t,0) = u(t,2\pi), &amp; t &gt; 0, \\[3pt]
    u_x(t,0) = u_x(t,2\pi), &amp; t &gt; 0, \\[3pt]
    u(0,x) = \sin 2x, &amp; x \in [0,2\pi].
  \end{cases}</span></p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>（7 分）写出相应的分离变量方程.</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>（8 分）把关于 <span class="tex-math">x</span> 的方程化为 Strum-Liouville 型，并判断是否满足 Strum-Liouville 定理条件，说明理由.</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>（5 分）求解.</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（20 分）考虑方程 <span class="tex-math">u_t = u_{xx} + u</span>，<span class="tex-math">t &gt; 0</span>，<span class="tex-math">x \in \mathbb{R}</span>. 设初值函数满足 <span class="tex-math tex-display">u(0,x) =
  \begin{cases}
    \cos x, &amp; x \in \left(-\dfrac{\pi}{2}, \dfrac{\pi}{2}\right), \\[8pt]
    0, &amp; x \in \mathbb{R} \setminus \left(-\dfrac{\pi}{2}, \dfrac{\pi}{2}\right).
  \end{cases}</span></p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>（6 分）求解（可以用积分表示）.</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>（5 分）试证明：对任意给定 <span class="tex-math">t &gt; 0</span>，<span class="tex-math">u(t,x)</span> 在 <span class="tex-math">x \in [0,+\infty)</span> 上为单调减函数.</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>（5 分）试证明：对任意给定 <span class="tex-math">x \in \mathbb{R}</span>，<span class="tex-math">\lim\limits_{t\to+\infty} u(t,x) = +\infty</span>.</p>
</dd>
<dt><span>(iv)</span></dt>
<dd>
<p>（4 分）试证明：对任意 <span class="tex-math">A &gt; 0</span>，存在 <span class="tex-math">T &gt; 0</span>，使得当 <span class="tex-math">t &gt; T</span> 时，存在且只存在一对 <span class="tex-math">x^{\pm}(t)</span>，<span class="tex-math">x^-(t) &lt; x^+(t)</span> 使得 <span class="tex-math">u(t, x^-(t)) = u(t, x^+(t)) = A</span> 且 <span class="tex-math">\lim\limits_{t\to+\infty} \frac{x^-(t)}{t} = \lim\limits_{t\to+\infty} \frac{x^+(t)}{t} = 2</span>.（提示：可以考虑上下极限，用反证法）</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（20 分）令 <span class="tex-math">l,T</span> 为正常数，且 <span class="tex-math">U_T = (0,T] \times (0,l)</span>；<span class="tex-math">\overline{U_T} = [0,T] \times [0,l]</span>；<span class="tex-math">\Gamma_T = \overline{U_T} \setminus U_T</span>. 函数 <span class="tex-math">c(t,x) \in C(\overline{U_T})</span> 且 <span class="tex-math">c(t,x) &gt; 0</span>，<span class="tex-math">\forall (t,x) \in \overline{U_T}</span>，设函数 <span class="tex-math">u = u(t,x) \in C^2(U_T) \cap C(\overline{U_T})</span>.</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>（14 分）求证：如果 <span class="tex-math">u_t - u_{xx} + c(t,x)u \ge 0</span>，<span class="tex-math">\forall (t,x) \in U_T</span>，则 <span class="tex-math">\min_{\overline{U_T}} u \ge -\max_{\Gamma_T} u^-</span>. 这里 <span class="tex-math">u^- := -\min\{u,0\}</span>.</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>（6 分）求证：如果 <span class="tex-math">u</span> 满足 <span class="tex-math tex-display">\begin{cases}
      u_t = u_{xx} - c(t,x)u + u, &amp; (t,x) \in U_T, \\[3pt]
      u(t,0) = u(t,l) = 0, &amp; t \in (0,T], \\[3pt]
      u(0,x) - \sin\left(\dfrac{\pi}{l}x\right), &amp; x \in [0,l],
    \end{cases}</span> <span class="exam-errata">（勘误：初值条件中 <span class="tex-math">-</span> 疑为 <span class="tex-math">=</span>）</span> 则 <span class="tex-math">u(t,x) \ge 0</span>，<span class="tex-math">\forall (t,x) \in U_T</span>.</p>
</dd>
</dl>
</dd>
</dl>
<p><strong>附：</strong></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>可直接利用达朗贝尔公式.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">F^{-1}\bigl[e^{-a^2\lambda^2 t}\bigr] = \dfrac{1}{2a\sqrt{\pi t}}\exp\!\left(-\dfrac{x^2}{4a^2 t}\right).</span></p>
</dd>
</dl>
</div>
