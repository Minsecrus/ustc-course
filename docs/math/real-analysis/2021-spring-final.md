---
title: "2021 年春季学期实分析期末试卷"
---

# 2021 年春季学期实分析期末试卷

<div class="exam-links">

[下载 PDF（60 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/real-analysis/pdf/2021-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/real-analysis/latex/2021-spring-final/2021-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>(15分) 请写出上课时间、授课老师的名字，和三个包含人名的实分析概念或定理。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>(10分) 判断对错并给出理由</p>
<dl class="exam-list">
<dt><span>(1).</span></dt>
<dd>
<p><span class="tex-math">\{f_i\}_{i=1}^{\infty}</span> 是一列 <span class="tex-math">\mathbb{R}^n</span> 上一致有界的可积函数。假如这串函数几乎处处收敛到 <span class="tex-math">f</span>，则存在一个子列依测度收敛到 <span class="tex-math">f</span>。</p>
</dd>
<dt><span>(2).</span></dt>
<dd>
<p><span class="tex-math">\{f_i\}_{i=1}^{\infty}</span> 是一列 <span class="tex-math">\mathbb{R}^n</span> 上一致有界的非负可积函数。假如该函数列一致收敛到一个非负可积函数 <span class="tex-math">f</span>，则存在子列 <span class="tex-math">\{f_{i_k}\}_{k=1}^{\infty}</span> 满足 <span class="tex-math">\lim_{k \to \infty} \int f_{i_k} = \int f</span>。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>(15分) 设 <span class="tex-math">E \subset \mathbb{R}</span> 且 <span class="tex-math">0 &lt; m(E) &lt; \infty</span>，<span class="tex-math">f(x)</span> 在 <span class="tex-math">\mathbb{R}</span> 上非负可测。则 <span class="tex-math">f \in L^1(\mathbb{R})</span> 当且仅当 <span class="tex-math">g(x) = \int_E f(x - t)\,\mathrm{d}t</span> 在 <span class="tex-math">\mathbb{R}</span> 上可积。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>(15分) 假设 <span class="tex-math">f : \mathbb{R} \to \mathbb{R}</span> 是绝对连续的，那么</p>
<dl class="exam-list">
<dt><span>(1).</span></dt>
<dd>
<p><span class="tex-math">f</span> 将零测集映射到零测集。</p>
</dd>
<dt><span>(2).</span></dt>
<dd>
<p><span class="tex-math">f</span> 将可测集映射到可测集。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>(15分) 若 <span class="tex-math">f \in L^1(\mathbb{R}^d)</span> 且 <span class="tex-math">f</span> 不恒等于 <span class="tex-math">0</span>，试证明 Hardy–Littlewood 极大函数 <span class="tex-math">f^* \notin L^1(\mathbb{R}^d)</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>(15分) 定义在 <span class="tex-math">\mathbb{R}</span> 上的周期为 <span class="tex-math">2</span> 的函数 <span class="tex-math">H</span> 由下式给出 <span class="tex-math tex-display">H(x) = \begin{cases}
            0, &amp; \text{若}\; 2k - 1 &lt; x \le 2k, \\
            1, &amp; \text{若}\; 2k &lt; x \le 2k + 1,
        \end{cases}</span> 这里 <span class="tex-math">k \in \mathbb{Z}</span>。请证明下列函数 <span class="tex-math tex-display">f(x) = \sum_{n=1}^{\infty} \frac{1}{n^2} H(2^n x)</span> 不是 <span class="tex-math">[0, 1]</span> 上的有界变差函数。[提示：考虑由分点 <span class="tex-math">x_q = \frac{q}{2^k}</span>（这里 <span class="tex-math">k</span> 为某任意固定的自然数）构成的区间 <span class="tex-math">[0, 1]</span> 的划分。]</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>(15分) 在实分析期中改卷的过程中，助教看到李四同学在第三题的证明中使用了以下错误结论：“对于 <span class="tex-math">[0, 1]</span> 上的连续函数 <span class="tex-math">f</span>，可将 <span class="tex-math">[0, 1]</span> 区间分成可数多个子区间的并，使得 <span class="tex-math">f</span> 在每个子区间上是单调的。”本题我们来构造一个 <span class="tex-math">[0, 1]</span> 上的连续函数，且满足：在任何一个 <span class="tex-math">[0, 1]</span> 的子区间上都不单调。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>(5分) 证明：存在一个 <span class="tex-math">[0, 1]</span> 的可测子集 <span class="tex-math">A</span>，使得：对任何一个 <span class="tex-math">[0, 1]</span> 的子区间 <span class="tex-math">I</span> 均有 <span class="tex-math">0 &lt; m(A \cap I) &lt; m(I)</span>。[提示：用类似 Cantor 集合的构造方法构造这样的集合。]</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>(10分) 构造一个 <span class="tex-math">[0, 1]</span> 上的连续函数，且满足：在任何一个 <span class="tex-math">[0, 1]</span> 的子区间上都不单调。提示：利用第 (1) 小问结论和微积分基本定理。</p>
</dd>
</dl>
</dd>
</dl>
</div>
