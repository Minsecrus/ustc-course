---
title: "2020 年春季学期应用随机过程期中试卷"
---

# 2020 年春季学期应用随机过程期中试卷

<div class="exam-links">

[下载 PDF（52 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/applied-stochastic-processes-sms/pdf/2020-spring-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/applied-stochastic-processes-sms/latex/2020-spring-midterm/2020-spring-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（15 分）已知 <span class="tex-math">X = \{X_n, n \ge 0\}</span> 为一马氏链，其状态空间为 <span class="tex-math">S = \{0, 1, 2, 3, \cdots\}</span>，一步转移概率为：<span class="tex-math">p_{00} = 0</span>，<span class="tex-math">p_{0i} = p_i &gt; 0</span>，<span class="tex-math">p_{i,i-1} = 1</span>，<span class="tex-math">i \ge 1</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>分析该马氏链各状态的周期；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>以下判断是否正确：<span class="tex-math">X</span> 所有状态为常返态。若正确给出证明；若不正确给出反例。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>以下判断是否正确：<span class="tex-math">X</span> 所有状态为正常返态的充要条件为 <span class="tex-math">\sum_{n \in S} n p_n &lt; \infty</span>。若正确给出证明；若不正确给出反例。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（70 分）<span class="tex-math">X = \{X_n, n \ge 0\}</span> 为一马氏链，其状态空间为 <span class="tex-math">S = \{1, 2, 3, 4, 5, 6, 7\}</span>，一步转移概率矩阵 <span class="tex-math">\mathbb{P}</span> 为： <span class="tex-math tex-display">\mathbb{P} = \begin{pmatrix}
0 &amp; \frac{1}{3} &amp; \frac{2}{3} &amp; 0 &amp; 0 &amp; 0 &amp; 0 \\[6pt]
\frac{1}{2} &amp; 0 &amp; \frac{1}{2} &amp; 0 &amp; 0 &amp; 0 &amp; 0 \\[6pt]
0 &amp; 1 &amp; 0 &amp; 0 &amp; 0 &amp; 0 &amp; 0 \\[6pt]
0 &amp; \frac{1}{3} &amp; \frac{1}{3} &amp; 0 &amp; \frac{1}{3} &amp; 0 &amp; 0 \\[6pt]
0 &amp; 0 &amp; 0 &amp; \frac{1}{2} &amp; \frac{1}{4} &amp; 0 &amp; \frac{1}{4} \\[6pt]
0 &amp; 0 &amp; 0 &amp; 0 &amp; 0 &amp; \frac{2}{5} &amp; \frac{3}{5} \\[6pt]
0 &amp; 0 &amp; 0 &amp; 0 &amp; 0 &amp; \frac{3}{4} &amp; \frac{1}{4}
\end{pmatrix}</span> 问题：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>画出转移概率图，由马氏链的分解定理对该马氏链划分；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>分析每个状态的性质，包含瞬时，零常返，非零常返，周期；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>计算每个状态的平均返回时间 <span class="tex-math">\mu_i</span>，<span class="tex-math">i \in S</span>；</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>求 <span class="tex-math">\lim_{n \to \infty} p_{ij}(n)</span>，<span class="tex-math">\forall i, j \in S</span>；</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>求 <span class="tex-math">f_{66}(n)</span>，<span class="tex-math">f_{67}(n)</span>，<span class="tex-math">f_{44}(n)</span>，<span class="tex-math">f_{45}(n)</span>，<span class="tex-math">n = 0, 1, 2, 3, \cdots</span>；</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>求 <span class="tex-math">\sum_{n=1}^{\infty} P(X_n = i,\, T_k \ge n \mid X_0 = k)</span>，这里 <span class="tex-math">k = 1</span>，<span class="tex-math">i = 1, 2, 4</span>；</p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p>求 <span class="tex-math">X_0 = 5</span> 的条件下，不经过 <span class="tex-math">1</span>，首次到达 <span class="tex-math">6</span> 的平均时间；</p>
</dd>
<dt><span>(8)</span></dt>
<dd>
<p>求 <span class="tex-math">X_0 = 5</span> 的条件下，不经过 <span class="tex-math">1</span>，首次到达 <span class="tex-math">6</span>，经过 <span class="tex-math">7</span> 的平均次数。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（15 分）某研究员每隔一段时间观察一次实验进度，间隔时间等概率地为 <span class="tex-math">10</span> 分钟、<span class="tex-math">20</span> 分钟和 <span class="tex-math">30</span> 分钟。假设他在某整点进行了一次观察，请问：平均多长时间后，他再一次恰好在整点进行观察？</p>
</dd>
</dl>
</div>
