---
title: "2023 年春季学期数值分析期末试卷（回忆版）"
---

# 2023 年春季学期数值分析期末试卷（回忆版）

<div class="exam-links">

阅读：**试题** / [答案](/math/numerical-analysis/2023-spring-final-answers) / [试题+答案](/math/numerical-analysis/2023-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-analysis/pdf/2023-spring-final.pdf) · [⬇️ 下载 PDF（57 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-analysis/pdf/2023-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-analysis/latex/2023-spring-final/2023-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-analysis/raw/2023-spring-final.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>题目 1.</span></dt>
<dd>
<p>叙述多项式插值误差插值定理并给出定理的证明。</p>
</dd>
<dt><span>题目 2.</span></dt>
<dd>
<p><span class="tex-math tex-display">f(x) = |x + 2|,\quad x \in [-3, 0],</span> 构造一次多项式在连续函数范数意义下逼近 <span class="tex-math">f</span>。</p>
</dd>
<dt><span>题目 3.</span></dt>
<dd>
<p>证明对任意的二阶光滑 <span class="tex-math">f</span>，存在一个 <span class="tex-math">y</span>，使得 <span class="tex-math tex-display">\int_0^1 x f(x)\,\mathrm{d}x = \frac{1}{2} f\Bigl(\frac{2}{3}\Bigr) + \frac{1}{72} f''(y).</span></p>
</dd>
<dt><span>题目 4.</span></dt>
<dd>
<p>考虑积分公式 <span class="tex-math tex-display">\int_0^1 f(x)\,\mathrm{d}x = \frac{1}{N}\Bigl(a_0\bigl(f(x_0) + f(x_{N-1})\bigr) + a_1\bigl(f(x_1) + f(x_{N-2})\bigr) + \sum_{i=2}^{N-3} f(x_i)\Bigr),</span> 其中 <span class="tex-math">x_i = i/N</span>。</p>
<p>问最多可以如何选择 <span class="tex-math">a_0</span> 和 <span class="tex-math">a_1</span> 使得精度达到多少阶，并且计算出精度最高的时候的 <span class="tex-math">a_0</span> 和 <span class="tex-math">a_1</span>。</p>
</dd>
<dt><span>题目 5.</span></dt>
<dd>
<p>考虑空间 <span class="tex-math">V_h = \{v : v|_{I_j} \in P^k(I_j),\ 1 \le j \le N\}</span>，其中 <span class="tex-math">I_j = (x_{j-1}, x_j)</span>，<span class="tex-math">1 \le j \le N</span>，<span class="tex-math">x_j = jh</span>，<span class="tex-math">h = \frac{1}{N}</span>。 <span class="tex-math">P^k(I_j)</span> 是定义在区间 <span class="tex-math">I_j</span> 上次数不超过 <span class="tex-math">k</span> 的多项式。假设函数 <span class="tex-math">u \in C^{(k+2)}[0, 1]</span>，<span class="tex-math">u(x)</span> 在空间 <span class="tex-math">V_h</span> 的投影 <span class="tex-math">u_h</span> 满足 <span class="tex-math tex-display">\|u - u_h\|_2 \le \|u - v\|_2,\quad v \in V_h.</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>证明存在依赖于 <span class="tex-math">u(x)</span> 的导数的常数 <span class="tex-math">C</span>，使得 <span class="tex-math">\|u - u_h\|_2 \le C h^{k+1}</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">\phi(x) \in C^{(k+2)}[0, 1]</span>，证明存在依赖于 <span class="tex-math">u(x)</span> 和 <span class="tex-math">\phi(x)</span> 的常数 <span class="tex-math">C</span>，使得 <span class="tex-math tex-display">\Bigl|\int_0^1 \bigl(u(x) - u_h(x)\bigr)\phi(x)\,\mathrm{d}x\Bigr| \le C h^{2k+2}.</span></p>
</dd>
</dl>
</dd>
<dt><span>题目 6.</span></dt>
<dd>
<p>考虑单步法 <span class="tex-math tex-display">y_{n+1} = y_n + a h f(x_n, y_n) + b h f\bigl(x_n + r h,\ y_n + r h f(x_n, y_n)\bigr).</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>证明上述方法相容当且仅当 <span class="tex-math">a + b = 1</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>证明上述方法的精度不超过 <span class="tex-math">2</span> 阶。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>选择一组系数是 <span class="tex-math">a, b, r</span> 保证该单步方法是二阶的，并且把这个二阶单步方法写成欧拉向前格式的线性组合形式。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>用上一问的格式来求解常微分方程组 <span class="tex-math tex-display">y' = -\lambda y,\quad y(0) = 1,</span> 证明 <span class="tex-math">y_n</span> 有界的充要条件是 <span class="tex-math">h\lambda \le 2</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>考虑常微分方程组 <span class="tex-math tex-display">\begin{pmatrix} y_1'(x) \\ y_2'(x) \end{pmatrix}
= \begin{pmatrix} 0 &amp; 400 \\ -10 &amp; -1004 \end{pmatrix}
\begin{pmatrix} y_1(x) \\ y_2(x) \end{pmatrix},</span> 采用第三问的方法求解，<span class="tex-math">h = 0.01</span> 是否是合适的步长？说说你选取步长的方法。</p>
</dd>
</dl>
</dd>
</dl>
</div>
