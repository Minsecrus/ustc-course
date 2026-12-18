---
title: "2024 年春季学期数值分析期末试卷"
---

# 2024 年春季学期数值分析期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-analysis/pdf/2024-spring-final.pdf) · [⬇️ 下载 PDF（65 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-analysis/pdf/2024-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-analysis/latex/2024-spring-final/2024-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-analysis/raw/2024-spring-final.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>题目 1.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">f(x) = \left|x^2 - 2\right|</span>，<span class="tex-math">x \in [-1, 1]</span>，构造 <span class="tex-math">2</span> 次多项式 <span class="tex-math">p(x)</span>，使得 <span class="tex-math tex-display">\max_{x \in [-1, 1]} |f(x) - p(x)|</span> 最小。</p>
</dd>
<dt><span>题目 2.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">f \in C^{n+1}[a, b]</span>，多项式 <span class="tex-math">p</span> 是 <span class="tex-math">f</span> 在不同结点 <span class="tex-math">x_0, x_1, \dots, x_n</span> 上的 Lagrange 插值多项式，<span class="tex-math">\deg p \leqslant n</span>。</p>
<p>证明：对 <span class="tex-math">[a, b]</span> 中每个 <span class="tex-math">x</span>，都存在互不相同的 <span class="tex-math">\eta_i</span>；<span class="tex-math">i = 1, 2, \cdots, n</span> 和 <span class="tex-math">\xi_x \in (a, b)</span> 使得 <span class="tex-math tex-display">f'(x) - p'(x) = \frac{1}{n!} f^{(n+1)}(\xi_x) \prod_{i=1}^{n} (x - \eta_i).</span></p>
</dd>
<dt><span>题目 3.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">f \in C^4[-1, 1]</span>，</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>构造 Hermite 插值多项式 <span class="tex-math">p_3(x)</span>，满足 <span class="tex-math tex-display">p_3(-1) = f(-1),\quad p_3(1) = f(1),\quad p_3'(-1) = f'(-1),\quad p_3'(1) = f'(1).</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>利用插值多项式 <span class="tex-math">p_3(x)</span> 推导出数值积分公式 <span class="tex-math">I(f)</span> 逼近 <span class="tex-math">\int_{-1}^{1} f(x)\,\mathrm{d}x</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>证明数值积分公式满足如下误差表达式 <span class="tex-math tex-display">\left|\int_{-1}^{1} f(x)\,\mathrm{d}x - I(F)\right| \leqslant \frac{2}{45} \max_{x \in [-1, 1]} \left|f^{(4)}(x)\right|.</span></p>
</dd>
</dl>
</dd>
<dt><span>题目 4.</span></dt>
<dd>
<p>（16 分）区间 <span class="tex-math">[a, b]</span> 上的边值问题 <span class="tex-math tex-display">\begin{cases}
-y'' + y = g(x), \\
y(a) = \alpha,\quad y(b) = \beta
\end{cases}</span> 的解 <span class="tex-math">y(x)</span> 是充分光滑的函数。考虑该方程的如下数值格式 <span class="tex-math tex-display">-\frac{1}{h^2}\left(y_{j-1} - 2y_j + y_{j+1}\right) + \beta_{-1} y_{j-1} + \beta_0 y_j + \beta_1 y_{j+1}
= \beta_{-1} g_{j-1} + \beta_0 g_j + \beta_1 g_{j+1},</span> 其中 <span class="tex-math">\beta_{-1}, \beta_0, \beta_1</span> 是常数，<span class="tex-math">T_j</span> 是格式的局部截断误差。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>若 <span class="tex-math">\beta_{-1} = \beta_1 = \dfrac{1}{12}</span>，<span class="tex-math">\beta_0 = \dfrac{5}{6}</span>。证明 <span class="tex-math tex-display">T_j = \frac{1}{240} h^4 y^{(6)}(x_j) + Z_j^{(4)} h^6,</span> 其中 <span class="tex-math">\left|Z_j^{(4)}\right| \leqslant \frac{1}{60480} M</span>，<span class="tex-math">M &gt; 0</span> 为有界量。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>给出该格式的整体误差收敛阶的证明。</p>
</dd>
</dl>
</dd>
<dt><span>题目 5.</span></dt>
<dd>
<p>（24 分）考虑无穷积分 <span class="tex-math">\int_0^{+\infty} f(x)\,\mathrm{d}x</span>，函数 <span class="tex-math">f</span> 充分光滑，<span class="tex-math">f'(0) \neq 0</span>，且 <span class="tex-math">x \to +\infty</span> 时 <span class="tex-math">f(x)</span> 衰减速度同 <span class="tex-math">x^{-1-\alpha}</span>，其中 <span class="tex-math">\alpha &gt; 0</span>。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>给出利用 <span class="tex-math">n</span> 个均匀单元的复化梯形公式计算 <span class="tex-math">\int_0^{L} f(x)\,\mathrm{d}x</span> 的公式，当 <span class="tex-math">n \to +\infty</span> 且 <span class="tex-math">L</span> 固定时分析其误差。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>当利用以上方法近似无穷积分时，如何选择 <span class="tex-math">L</span> 使其随 <span class="tex-math">n</span> 变化时误差下降速度最快？并给出此时误差下降的速度。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>利用变量代换 <span class="tex-math">x = L(1 + y)/(1 - y)</span>，<span class="tex-math">y = (x - L)/(x + L)</span> 代入无穷积分得到 <span class="tex-math">\int_{-1}^{1} F_L(y)\,\mathrm{d}y</span>，利用 <span class="tex-math">n</span> 个均匀单元上的复化梯形公式计算时，对于固定的 <span class="tex-math">L</span> 给出其误差公式。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>比较上述两种近似无穷积分的方法，那种更优？</p>
</dd>
</dl>
</dd>
<dt><span>题目 6.</span></dt>
<dd>
<p>（25 分）考虑多步方法 <span class="tex-math tex-display">y_{n+1} = \alpha y_n + \frac{h}{2}\Bigl(2(1 - \alpha) f(x_{n+1}, y_{n+1}) + 3\alpha f(x_n, y_n) - \alpha f(x_{n-1}, y_{n-1})\Bigr),</span> 其中 <span class="tex-math">\alpha</span> 是实数，<span class="tex-math">h &gt; 0</span>。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>分析方法的相容性和收敛阶与 <span class="tex-math">\alpha</span> 之间的关系，确定使得该多步法精度最高的 <span class="tex-math">\alpha^*</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>考虑如下常微分方程组 <span class="tex-math tex-display">y'(x) = \begin{pmatrix} 0 &amp; 500 \\ -10 &amp; -1005 \end{pmatrix} y(x),\qquad
y(x) = \begin{pmatrix} y_1(x) \\ y_2(x) \end{pmatrix},</span> 采用 <span class="tex-math">\alpha^*</span> 对应的多步方法求解以上常微分方程组，<span class="tex-math">h = 0.01</span> 是否为合适的步长？如果不是，给出你对步长 <span class="tex-math">h</span> 的选择，并给出合理的理由。</p>
</dd>
</dl>
</dd>
</dl>
</div>
