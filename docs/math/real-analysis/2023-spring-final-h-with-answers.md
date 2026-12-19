---
title: "2023 年春季学期实分析（H）期末试卷及参考解答"
---

# 2023 年春季学期实分析（H）期末试卷及参考解答

<div class="exam-links">

[试题](/math/real-analysis/2023-spring-final-h) / [答案](/math/real-analysis/2023-spring-final-h-answers) / **试题+答案** · [下载 PDF（65 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/real-analysis/pdf/2023-spring-final-h-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/real-analysis/latex/2023-spring-final-h/2023-spring-final-h.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（10 分）举例说明下面两个包含关系均为真包含关系 <span class="tex-math tex-display">Lip[0,1] \subset AC[0,1] \subset BV[0,1]</span> <span>前一小问来自第 26 次课 ppt 的第 12 页，后一小问来自第 24 次课 ppt 的第 28 页。</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（10 分）已知有两列非负可积函数 <span class="tex-math">\{f_j\}</span>，<span class="tex-math">\{g_j\}</span> 分别几乎处处收敛到 <span class="tex-math">f</span>，<span class="tex-math">g</span>，且 <span class="tex-math">|f_j(x)| \leqslant g(x)</span><span class="exam-errata">（勘误：应为 <span class="tex-math">|f_j(x)| \leqslant g_j(x)</span>）</span>，若 <span class="tex-math">\{g_j\}</span> 依 <span class="tex-math">L^1</span> 范数收敛，试证明：<span class="tex-math">\{f_j\}</span> 也依 <span class="tex-math">L^1</span> 范数收敛。</p>
<p><span>本题出自第 15 次课 ppt 第 26、27 页。</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（10 分）已知有两列非负可积函数 <span class="tex-math">\{f_j\}</span>，<span class="tex-math">\{g_j\}</span> 分别依测度收敛到 <span class="tex-math">f</span>，<span class="tex-math">g</span>，试判断：<span class="tex-math">\{f_j g_j\}</span> 是否依测度收敛到 <span class="tex-math">fg</span>？解释理由。</p>
<p><span>本题改编自作业题课本 P127 页第 12 题。</span></p>
<p><strong>【解答】</strong> 是。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（10 分）举例说明 Fubini 定理对一般可测函数不一定正确。</p>
<p><span>本题出自第 21 次课 ppt 的第 23 页。</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（10 分）证明 <span class="tex-math">\mathbb{R}^3</span> 中存在可数个互不相交的闭集小球 <span class="tex-math">B_j \subset [0,1]^3</span>，使得 <span class="tex-math tex-display">m\bigl([0,1]^3 \setminus (\cup_j B_j)\bigr) = 0</span></p>
<p><strong>【解答】</strong> 包含于 <span class="tex-math">[0,1]^3</span> 的所有小球 <span class="tex-math">B_j</span> 构成 <span class="tex-math">[0,1]^3</span> 的 Vitali 覆盖，由 Vitali 覆盖定理本题得证。（高维 Vitali 覆盖定理在第 22 次 ppt 的第 23 页注记）</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">f(x) \in L^1(E)</span> 是一个可积函数请写出分布函数 <span class="tex-math">f_*(t)</span> 的定义并证明 <span class="tex-math tex-display">\int_E |f(x)| \,\mathrm{d}x = \int_0^\infty f_*(t) \,\mathrm{d}t</span> <span>本题出自第 23 次课 ppt 的第 <span class="tex-math">4\sim 8</span> 页。</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（10 分）判断对错并给出理由。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>单调递增函数 <span class="tex-math">f:\mathbb{R}\to\mathbb{R}</span> 的导数几乎处处存在，导函数可测且 <span class="tex-math tex-display">f'(x) \in L^+(\mathbb{R}) \cap L^1(\mathbb{R})</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">f:[0,1]\to\mathbb{R}</span> 是单调函数，则 <span class="tex-math">\int_0^1 f'(x) = f(1) - f(0)</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>函数 <span class="tex-math">f:\mathbb{R}\to\mathbb{R}</span> 广义黎曼可积，Lebesgue 可积，则两个积分值相同。</p>
</dd>
</dl>
<p><span>本题（1）小问来自第 23 次课 ppt 的第 12 页，（2）小问来自第 23 次课 ppt 的第 30 页，（3）小问来自第 20 次课 ppt 的第 28 页。</span></p>
<p><strong>【解答】</strong> （1）错误，反例：<span class="tex-math">f(x) = x</span>，<span class="tex-math">f'(x) = 1</span>，不可积。（2）错误，反例：康托函数。（3）正确。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>（10 分）证明 <span class="tex-math">L^\infty(E)</span> 空间是 Banach 空间。</p>
<p><span>本题出自第 28 次课 ppt 的第 27 页。</span></p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">f:[0,1]\to\mathbb{R}</span> <span class="tex-math tex-display">f(x) = \begin{cases}
    x^{3/2} \sin\!\left(\frac{1}{x}\right) &amp; x &gt; 0 \\
    0 &amp; x = 0
  \end{cases}</span> 证明 <span class="tex-math">V_0^1 f \leqslant 3</span></p>
<p><span>本题出自第 26 次课 ppt 的第 <span class="tex-math">4\sim 6</span> 页。</span></p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">f \in L^1[a,b]</span>，证明 <span class="tex-math tex-display">\lim_{h\to 0} \frac{1}{h} \int_x^{x+h} |f(t) - f(x)| \,\mathrm{d}t = 0</span> 几乎处处成立。</p>
<p><span>本题出自第 25 次课 ppt 的第 <span class="tex-math">26\sim 28</span> 页。</span></p>
</dd>
</dl>
</div>
