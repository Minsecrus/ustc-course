---
title: "2022 年新生入学考试（数学）试卷及参考解答"
---

# 2022 年新生入学考试（数学）试卷及参考解答

<div class="exam-links">

[试题](/entrance/math-entrance/2022-entrance) / [答案](/entrance/math-entrance/2022-entrance-answers) / **试题+答案** · [下载 PDF（81 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/entrance/math-entrance/pdf/2022-entrance-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/entrance/math-entrance/latex/2022-entrance/2022-entrance.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">\theta = 100^\circ</span>，求 <span class="tex-math">P = (\sin\theta + \cos\theta)(1 - 4\sin\theta\cos\theta)</span> 的值。（10分）</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
    P &amp;= \sin\theta + \cos\theta - 2(1 - \cos 2\theta)\cos\theta - 2\sin\theta(1 + \cos 2\theta) \\
      &amp;= -\sin\theta - \cos\theta + 2\cos\theta\cos 2\theta - 2\sin\theta\cos 2\theta \\
      &amp;= \cos 3\theta - \sin 3\theta = \cos 60^\circ + \sin 60^\circ = \frac{1 + \sqrt{3}}{2}. \tag*{（10分）}
\end{align*}</span></p>
<p><strong>另解：</strong> 令 <span class="tex-math">\alpha = \theta + \dfrac{\pi}{4}</span>，有 <span class="tex-math">\sin\theta + \cos\theta = \sqrt{2}\sin\left(\theta + \dfrac{\pi}{4}\right) = \sqrt{2}\sin\alpha</span>， <span class="tex-math tex-display">2\sin\theta\cos\theta = (\sin\theta + \cos\theta)^2 - 1 = (\sqrt{2}\sin\alpha)^2 - 1 = 2\sin^2\alpha - 1.</span> <span class="tex-math tex-display">\begin{align*}
    \therefore\quad P &amp;= \sqrt{2}\sin\alpha\bigl(1 - 2(2\sin^2\alpha - 1)\bigr) \\
      &amp;= \sqrt{2}\sin\alpha(3 - 4\sin^2\alpha) = \sqrt{2}(3\sin\alpha - 4\sin^3\alpha) = \sqrt{2}\sin 3\alpha = \sqrt{2}\sin 75^\circ \\
      &amp;= \sqrt{2} \cdot \frac{\sqrt{2}+\sqrt{6}}{4} = \frac{1+\sqrt{3}}{2}.
\end{align*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>袋中共有 <span class="tex-math">m+n</span> 个小球，<span class="tex-math">m</span> 个红球，<span class="tex-math">n</span> 个蓝球，除了颜色之外完全相同。每次从袋中随机取出一个小球，若为红球则放回袋中；若为蓝球则不放回，直至取出所有蓝球。求取球次数的数学期望。<span>（10分）</span></p>
<p><strong>【解答】</strong> 设 <span class="tex-math">a_n</span> 是所求数学期望。<span class="tex-math">a_0 = 0</span>，<span class="tex-math">a_n = 1 + \dfrac{m}{m+n}a_n + \dfrac{n}{m+n}a_{n-1}</span>，<span class="tex-math">\forall\, n \ge 1</span>。（5分）</p>
<p>由此可得，<span class="tex-math">a_n = \dfrac{m+n}{n} + a_{n-1} = \cdots = n + m\displaystyle\sum_{k=1}^n \frac{1}{k}</span>。（5分）</p>
<p><strong>另解：</strong> 先证引理 1：在袋中有 <span class="tex-math">x</span> 个红球，<span class="tex-math">y</span> 个蓝球，取到红球放回，直到取到一个蓝球才结束，则结束时取球次数的期望为 <span class="tex-math">\dfrac{x+y}{y}</span>。</p>
<p>设期望为 <span class="tex-math">E</span>，则第一次取球有 <span class="tex-math">2</span> 种可能：</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>为蓝球，步数为 <span class="tex-math">1</span>，概率为 <span class="tex-math">\dfrac{y}{x+y}</span>；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>为红球，概率为 <span class="tex-math">\dfrac{x}{x+y}</span>，第一步白走。</p>
</dd>
</dl>
<p>故 <span class="tex-math tex-display">E = 1 \cdot \frac{y}{x+y} + (E+1) \cdot \frac{x}{x+y} \Longrightarrow E = \frac{x+y}{y}.</span> 应用上述引理，第一个蓝球为 <span class="tex-math">\dfrac{m+n}{n}</span>，第二个为 <span class="tex-math">\dfrac{m+n-1}{n-1}</span>，<span class="tex-math">\dots</span>，故 <span class="tex-math tex-display">E = \frac{m+n}{n} + \frac{m+n-1}{n-1} + \cdots + \frac{m+1}{1} = n + m\left(\frac{1}{n} + \frac{1}{n-1} + \cdots + 1\right).</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设映射 <span class="tex-math">f \colon \mathbb{N}\to \mathbb{R}</span> 满足： <span class="tex-math tex-display">f(1) = 2,\qquad f(m+n) = \frac{1}{2}f(2n) + 2f(m) - f(m-n) - n,\qquad \forall\, m \ge n.</span> 求 <span class="tex-math">f(2022)</span> 的值。（20分）</p>
<p><strong>【解答】</strong> 在题设中，令 <span class="tex-math">m = n = 0</span>，得 <span class="tex-math">f(0) = 0</span>；令 <span class="tex-math">m = n = 1</span>，得 <span class="tex-math">f(2) = 6</span>。（5分）</p>
<p>令 <span class="tex-math">n = 1</span>，得 <span class="tex-math">f(m+1) = 2f(m) - f(m-1) + 2</span>，<span class="tex-math">\forall\, m \ge 1</span>。（5分）</p>
<p><span class="tex-math">f(m+1) - f(m) = f(m) - f(m-1) + 2 = \cdots = f(1) - f(0) + 2m = 2(m+1)</span>。（5分）</p>
<p><span class="tex-math">f(2022) = 2(1 + 2 + \cdots + 2022) = 2022 \times 2023 = 4090506</span>。（5分）</p>
<p><strong>另解：</strong> 令 <span class="tex-math">m = n = 0</span>，有 <span class="tex-math">f(0) = \dfrac{1}{2}f(0) + 2f(0) - f(0) \Rightarrow f(0) = 0</span>。</p>
<p>令 <span class="tex-math">m = n = x</span>，有 <span class="tex-math">f(2x) = \dfrac{1}{2}f(2x) + 2f(x) - f(0) - x</span>，即 <span class="tex-math tex-display">f(2x) = 4f(x) - 2x \quad \circled{1},\qquad f(2) = 4 \cdot f(1) - 2 = 6.</span> 令 <span class="tex-math">m = x+2,\; n = x</span>，有 <span class="tex-math">f(2x+2) = \dfrac{1}{2}f(2x) + 2f(x+2) - f(2) - x</span>，应用 ① 有 <span class="tex-math tex-display">\begin{align*}
    4f(x+1) - 2(x+1) &amp;= [2f(x) - x] + 2f(x+2) - 6 - x, \\
    4f(x+1) &amp;= 2f(x) + 2f(x+2) - 4.
\end{align*}</span> <span class="tex-math">\therefore\; f(x+2) - f(x+1) = f(x+1) - f(x) + 2</span>。由 <span class="tex-math">f(1) - f(0) = 2</span> 可知 <span class="tex-math tex-display">f(x+1) - f(x) = 2(x+1),\qquad \therefore\; f(2022) = 2 + 4 + 6 + \cdots + 4044 = 4090506.</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设点 <span class="tex-math">A</span> 是圆 <span class="tex-math">C_1</span> 的圆心，线段 <span class="tex-math">AB</span> 是圆 <span class="tex-math">C_2</span> 的直径，圆 <span class="tex-math">C_1</span>、<span class="tex-math">C_2</span> 相交于 <span class="tex-math">E</span>、<span class="tex-math">F</span> 两点，点 <span class="tex-math">G</span> 是线段 <span class="tex-math">EF</span> 的中点，点 <span class="tex-math">H</span> 是 <span class="tex-math">G</span> 关于 <span class="tex-math">A</span> 的对称点，线段 <span class="tex-math">BH</span> 是圆 <span class="tex-math">C_3</span> 的直径，圆 <span class="tex-math">C_1</span>、<span class="tex-math">C_3</span> 相交于 <span class="tex-math">P</span>、<span class="tex-math">Q</span> 两点。证明：线段 <span class="tex-math">PQ</span> 是 <span class="tex-math">C_1</span> 的直径。（20分）</p>
<p><strong>【解答】</strong> <strong>证明：</strong> 建立直角坐标系，设 <span class="tex-math">A(0, 0)</span>，<span class="tex-math">B(b, 0)</span>，<span class="tex-math">C_1 : x^2 + y^2 = 1</span>，<span class="tex-math">C_2 : x^2 - bx + y^2 = 0</span>。（5分）</p>
<p>联立 <span class="tex-math">C_1, C_2</span> 方程，得 <span class="tex-math">G, H = \left(\pm\dfrac{1}{b}, 0\right)</span>，其中 <span class="tex-math">b &gt; 1</span>。（5分）</p>
<p>从而 <span class="tex-math">C_3 : (x - b)\left(x + \dfrac{1}{b}\right) + y^2 = 0</span>。（5分）</p>
<p>联立 <span class="tex-math">C_1, C_3</span> 方程，得 <span class="tex-math">P, Q = (0, \pm 1)</span>。故 <span class="tex-math">PQ</span> 是 <span class="tex-math">C_1</span> 的直径。（5分）</p>
<p><strong>另解：</strong> <span class="tex-math">\because\; AB</span> 为直径，<span class="tex-math">\therefore\; \angle AEB = 90^\circ</span> 且 <span class="tex-math">AB \perp EF</span>，<span class="tex-math">\therefore\; AE^2 = AG \cdot AB</span>，</p>
<p><span class="tex-math">\therefore\; AP^2 = AG \cdot AB = AH \cdot AB</span>。<a href="#fn1" class="footnote-ref" id="fnref1" role="doc-noteref"><sup>1</sup></a>过 <span class="tex-math">A</span> 作 <span class="tex-math">AB</span> 的垂线交 <span class="tex-math">\odot C_1</span> 于 <span class="tex-math">P', Q'</span>，则 <span class="tex-math tex-display">(AP')^2 = (AP)^2 = AH \cdot AB \quad \text{且} \quad AP' \perp BA,</span> <span class="tex-math">\therefore\; \triangle HAP' \sim \triangle P'AB \Rightarrow \angle HP'B = 90^\circ</span>，<span class="tex-math">\therefore\; P'</span> 在 <span class="tex-math">\odot C_3</span> 上。同理 <span class="tex-math">Q'</span> 在 <span class="tex-math">\odot C_3</span> 上，而 <span class="tex-math">\odot C_1</span> 与 <span class="tex-math">\odot C_3</span> 只存在 <span class="tex-math">2</span> 个交点 <span class="tex-math">P, Q</span>，<span class="tex-math">\therefore\; PQ</span> 即为 <span class="tex-math">P'Q'</span>，<span class="tex-math">\therefore\; PQ</span> 为直径。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/entrance/math-entrance/2022-entrance-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">a</span>、<span class="tex-math">b</span>、<span class="tex-math">c</span> 都是正数且 <span class="tex-math">a+b+c=1</span>，求 <span class="tex-math tex-display">S = \frac{1}{a^2+b^2} + \frac{1}{a^2+c^2} + \frac{1}{b^2+c^2}</span> 的取值范围。（20分）</p>
<p><strong>【解答】</strong> 不妨设 <span class="tex-math">a \ge b \ge c</span>。取定 <span class="tex-math">c</span>， <span class="tex-math tex-display">\begin{align*}
    S &amp;= \frac{1}{a^2+b^2} + \frac{a^2+b^2+2c^2}{a^2b^2+(a^2+b^2)c^2+c^4} \\
      &amp;= \frac{1}{(1-c)^2-2ab} + \frac{(1-c)^2-2(ab-c^2)}{(ab-c^2)^2+c^2(1-c)^2}
\end{align*}</span> 可视为 <span class="tex-math">x = ab - c^2</span> 的函数， <span class="tex-math tex-display">S = f(x) = \frac{1}{(1-c)^2-2c^2-2x} + \frac{(1-c)^2-2x}{x^2+c^2(1-c)^2}. \tag*{（5分）}</span> 由 <span class="tex-math tex-display">f'(x) = \frac{2}{(a^2+b^2)^2} - \frac{2}{(a^2+c^2)(b^2+c^2)} - \frac{2x(a^2+b^2-2c^2)}{[(a^2+c^2)(b^2+c^2)]^2} \le 0,</span> <span class="tex-math">0 &lt; c \le \dfrac{1}{3}</span>，<span class="tex-math">(1-c)^2 + 4c^2 &lt; 1</span>，得 <span class="tex-math tex-display">S \ge f\!\left(\frac{(1-c)^2}{4} - c^2\right) = \frac{2}{(1-c)^2} + \frac{8}{(1-c)^2+4c^2} &gt; 2 + 8 = 10. \tag*{（10分）}</span> 当 <span class="tex-math">(a, b, c) \to \left(\dfrac{1}{2}, \dfrac{1}{2}, 0\right)</span> 时，<span class="tex-math">S \to 10</span>。当 <span class="tex-math">(a, b, c) \to (1, 0, 0)</span> 时，<span class="tex-math">S \to +\infty</span>。</p>
<p>由函数的连续性，<span class="tex-math">S</span> 的取值范围是 <span class="tex-math">(10, +\infty)</span>。（5分）</p>
<p><strong>另解：</strong> 不妨令 <span class="tex-math">a \ge b \ge c</span>， <span class="tex-math tex-display">\begin{align*}
    &amp;\; \frac{1}{a^2+c^2} + \frac{1}{b^2+c^2} \ge \frac{2}{ab+c^2} \\
    \Leftrightarrow\;&amp; \frac{(ab+c^2) - (a^2+c^2)}{a^2+c^2} + \frac{(ab+c^2) - (b^2+c^2)}{b^2+c^2} \ge 0 \\
    \Leftrightarrow\;&amp; \frac{b(a-b)}{b^2+c^2} \ge \frac{a(a-b)}{a^2+c^2} \\
    \Leftrightarrow\;&amp; b(a^2+c^2) \ge a(b^2+c^2) \Leftrightarrow ab(a-b) \ge (a-b)c^2 \text{ 成立。}
\end{align*}</span> <span class="tex-math tex-display">\begin{align*}
    \therefore\;&amp; \frac{1}{a^2+b^2} + \frac{1}{b^2+c^2} + \frac{1}{c^2+a^2} \ge \frac{1}{a^2+b^2} + \frac{2}{ab+c^2} &gt; \frac{1}{a^2+(b+c)^2} + \frac{2}{a(b+c)} \\
    &amp;= \frac{1}{a^2+(1-a)^2} + \frac{2}{a(1-a)} = \frac{1}{1-2t} + \frac{2}{t} \left(t = a(1-a) \in \left(0, \frac{1}{4}\right]\right) = \frac{2-3t}{(1-2t)t} \ge 10.
\end{align*}</span> 故 <span class="tex-math">\sum \dfrac{1}{a^2+b^2} &gt; 10</span>。</p>
<p>所以范围为 <span class="tex-math">(10, +\infty)</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">\alpha_1, \dots, \alpha_5</span> 是 <span class="tex-math">\mathbb{R}^3</span> 中任意 <span class="tex-math">5</span> 个非零向量，证明：必存在非零向量 <span class="tex-math">\beta \in \mathbb{R}^3</span>，它与 <span class="tex-math">\alpha_1, \dots, \alpha_5</span> 中至多一个向量的夹角是钝角。（20分）</p>
<p><strong>【解答】</strong> <strong>证明：</strong> 设 <span class="tex-math">\alpha_i = \overrightarrow{OA_i}</span>。情形 1：<span class="tex-math">O, A_1, \dots, A_5</span> 中存在四点共面（此平面记作 <span class="tex-math">\pi</span>）。</p>
<p>若 <span class="tex-math">O \notin \pi</span>，<span class="tex-math">A_1, \dots, A_4 \in \pi</span>，则存在 <span class="tex-math">\pi</span> 的法向量 <span class="tex-math">\beta</span>，它与 <span class="tex-math">\alpha_1, \dots, \alpha_4</span> 的夹角都是锐角。（5分）</p>
<p>若 <span class="tex-math">O, A_1, A_2, A_3 \in \pi</span>，则存在 <span class="tex-math">\pi</span> 的法向量 <span class="tex-math">\beta</span>，它与 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 的夹角是直角，与 <span class="tex-math">\alpha_4</span> 的夹角是锐角或直角。（5分）</p>
<p>情形 2：<span class="tex-math">O, A_1, \dots, A_5</span> 中任意三点不共线、任意四点不共面。</p>
<p>若 <span class="tex-math">O</span> 在四面体 <span class="tex-math">A_1 A_2 A_3 A_4</span> 外部，则可过 <span class="tex-math">O</span> 作平面 <span class="tex-math">\pi</span>，使得 <span class="tex-math">A_1, \dots, A_4</span> 在 <span class="tex-math">\pi</span> 的同侧。存在 <span class="tex-math">\pi</span> 的法向量 <span class="tex-math">\beta</span>，它与 <span class="tex-math">\alpha_1, \dots, \alpha_4</span> 的夹角都是锐角。（5分）</p>
<p>若 <span class="tex-math">O</span> 在 <span class="tex-math">A_1 A_2 A_3 A_4</span> 的内部，则无论 <span class="tex-math">A_5</span> 在 <span class="tex-math">A_1 A_2 A_3 A_4</span> 的内部或外部，<span class="tex-math">O</span> 必在 <span class="tex-math">A_1 A_2 A_3 A_5</span>、<span class="tex-math">A_1 A_2 A_4 A_5</span>、<span class="tex-math">A_1 A_3 A_4 A_5</span>、<span class="tex-math">A_2 A_3 A_4 A_5</span> 之一的外部。同上，存在 <span class="tex-math">\beta</span> 满足题目要求。（5分）</p>
<p><strong>另解：</strong> （下文中 <span class="tex-math">\vec{a}_i</span> 即题设中的 <span class="tex-math">\alpha_i</span>。）对 <span class="tex-math">\vec{a}_1, \vec{a}_2</span> 取一个 <span class="tex-math">\vec{n}</span> 使 <span class="tex-math">\vec{n} \cdot \vec{a}_1 = 0,\; \vec{n} \cdot \vec{a}_2 = 0</span>，考察 <span class="tex-math">\vec{n} \cdot \vec{a}_3,\; \vec{n} \cdot \vec{a}_4,\; \vec{n} \cdot \vec{a}_5</span> 这 <span class="tex-math">3</span> 个数，可为正数，负数，零。若负数的个数 <span class="tex-math">\le 1</span>，则 <span class="tex-math">\vec{n}</span> 与 <span class="tex-math">\vec{a}_1 \sim \vec{a}_5</span> 中至多一个向量的夹角为钝角，证毕。</p>
<p>若负数的个数 <span class="tex-math">\ge 2</span>，则正数的个数 <span class="tex-math">\le 1</span>，则考虑 <span class="tex-math">\vec{m} = -\vec{n}</span>，<span class="tex-math">\vec{m} \cdot \vec{a}_3,\; \vec{m} \cdot \vec{a}_4,\; \vec{m} \cdot \vec{a}_5</span> 中负数的个数 <span class="tex-math">\le 1</span>，则仍然存在一个向量符合题中要求，证毕。</p>
</dd>
</dl>
<section id="footnotes" class="footnotes footnotes-end-of-document" role="doc-endnotes">
<hr />
<ol>
<li id="fn1"><p>原文此处误印为 <span class="tex-math">AG \cdot GB</span>，且下句“<span class="tex-math">\odot C</span>”漏下标，应为 <span class="tex-math">\odot C_1</span>。<a href="#fnref1" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
</ol>
</section>
</div>
