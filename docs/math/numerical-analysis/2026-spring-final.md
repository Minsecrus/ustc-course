---
title: "2026 年春季学期数值分析期末试卷"
---

# 2026 年春季学期数值分析期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-analysis/pdf/2026-spring-final.pdf) · [⬇️ 下载 PDF（56 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-analysis/pdf/2026-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-analysis/latex/2026-spring-final/2026-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-analysis/raw/2026-spring-final.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>给定 <span class="tex-math">f \in C^2[-1, 1]</span>，节点 <span class="tex-math">x_0 = -1</span>，<span class="tex-math">x_1 = 1</span>，求对应的拉格朗日插值函数以及误差估计，并证明误差估计中的等号可以取到。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>(1) 给定多项式空间 <span class="tex-math">\mathcal{P}</span>，求证若 <span class="tex-math">f \in C[-1, 1]</span> 是奇函数，则其最佳一致逼近也是奇函数。</p>
<p>(2) 求一个二次多项式，使之在 <span class="tex-math">C[-1, 1]</span> 中最佳逼近 <span class="tex-math">f(x) = \sin x</span>，只需列出方程，无需求解具体数值。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">r \in \mathbb{Z}</span>（考场上没有给出这一条），<span class="tex-math">m \in \mathbb{Z}^+</span>。证明若 <span class="tex-math">r</span> 不是 <span class="tex-math">m</span> 的倍数，则 <span class="tex-math tex-display">\int_{-\pi}^{\pi} \cos(rx)\,\mathrm{d}x,\quad \int_{-\pi}^{\pi} \sin(rx)\,\mathrm{d}x</span> 将 <span class="tex-math">[-\pi, \pi]</span> 划分为 <span class="tex-math">m</span> 个均匀区间的复化梯形公式是准确的。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设有积分公式 <span class="tex-math tex-display">\int_{-1}^{1} f(x)\,\mathrm{d}x \approx w_1 f(-1) + w_2 f\Bigl(-\frac{1}{3}\Bigr) + w_3 f\Bigl(\frac{1}{3}\Bigr) + w_4 f(1)</span> 求出 <span class="tex-math">w_1, w_2, w_3, w_4</span> 的值使之代数精度最高。此时，对于对五次多项式的积分，这个公式和 Simpson 公式哪个更为精确？</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>(1) 设 Chebyshev 多项式 <span class="tex-math">f_n(x) = \cos(n \arccos x)</span>。求证它是 <span class="tex-math">[-1, 1]</span> 上关于权重 <span class="tex-math">\frac{1}{\sqrt{1 - x^2}}</span> 的正交多项式，并证明递推公式 <span class="tex-math">f_{n+1}(x) = 2x f_n(x) - f_{n-1}(x)</span>。</p>
<p>(2) 给出 <span class="tex-math">[-1, 1]</span> 上关于权重 <span class="tex-math">\frac{1}{\sqrt{1 - x^2}}</span> 的三点高斯积分公式。它具有几阶代数精度？</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>考虑 ODE 的格式 <span class="tex-math tex-display">y_{n+1} + a y_{n-1} + b y_{n-2} = h f_n</span> (1) 求出 <span class="tex-math">a, b</span> 使得此方法是相容的。</p>
<p>(2) 此时它收敛吗？</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>考虑 ODE 的格式 <span class="tex-math tex-display">y_{n+1} = y_{n-1} + \frac{h}{8}\left(5 f_{n+1} + 6 f_n + 5 f_{n-1}\right)</span> (1) 求它的截断误差的最高次项。</p>
<p>(2) 求其特征方程的根 <span class="tex-math">r_1, r_2</span>。</p>
<p>(3) 写出 A-稳定性的定义以及本题中方法 A-稳定的条件，只需列出，无需求解。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>考虑 <span class="tex-math">\theta</span> 格式 <span class="tex-math tex-display">y_{n+1} = y_n + (1 - \theta) h f_n + \theta h f_{n+1},\quad \theta \in [0, 1]</span> 求证此方法是 A-稳定的，当且仅当 <span class="tex-math">\theta \ge \frac{1}{2}</span>。</p>
</dd>
</dl>
</div>
