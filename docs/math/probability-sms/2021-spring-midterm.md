---
title: "2021 年春季学期概率论期中试卷"
---

# 2021 年春季学期概率论期中试卷

<div class="exam-links">

[下载 PDF（59 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-sms/pdf/2021-spring-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-sms/latex/2021-spring-midterm/2021-spring-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>(15分)</strong> 设 <span class="tex-math">X</span> 为随机变量，令 <span class="tex-math">G(x)=\mathbb{P}(X&lt;x)</span>，证明 <span class="tex-math">G(x)</span> 左连续。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>(15分)</strong> 对 <span class="tex-math">N\ge 1</span>，记 <span class="tex-math">\mathbb{P}_N</span> 为 <span class="tex-math">\Omega_N=\{1,2,\dots,N\}</span> 上均匀概率测度，通过模 <span class="tex-math">q</span> 的余数可定义随机变量 <span class="tex-math tex-display">\pi_q : \Omega_N \to Z_q = \{0,1,\dots,q-1\}.</span> 对两个不同素数 <span class="tex-math">q_1</span> 和 <span class="tex-math">q_2</span>，证明 <span class="tex-math">\pi_{q_1}</span> 和 <span class="tex-math">\pi_{q_2}</span> 渐近独立，即 <span class="tex-math">\forall a_i \in Z_{q_i}</span> 有 <span class="tex-math tex-display">\lim_{N\to\infty}\mathbb{P}_N(\pi_{q_1}=a_1,\;\pi_{q_2}=a_2)
    = \lim_{N\to\infty}\mathbb{P}_N(\pi_{q_1}=a_1) \times \lim_{N\to\infty}\mathbb{P}_N(\pi_{q_2}=a_2).</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>(15分)</strong> 设 <span class="tex-math">(X,Y)</span> 为取值整数值的随机向量，联合分布列为 <span class="tex-math">f(x,y)</span>，证明 <span class="tex-math tex-display">\begin{align*}
    f(x,y) &amp;= \mathbb{P}(X\ge x,\,Y\le y) - \mathbb{P}(X\ge x+1,\,Y\le y) \\
           &amp;\qquad - \mathbb{P}(X\ge x,\,Y\le y-1) + \mathbb{P}(X\ge x+1,\,Y\le y-1),
\end{align*}</span> 并求出掷一均匀骰子 <span class="tex-math">r</span> 次中最小值 <span class="tex-math">X_{\min}</span> 与最大值<a href="#fn1" class="footnote-ref" id="fnref1" role="doc-noteref"><sup>1</sup></a> <span class="tex-math">X_{\min}</span> 的联合分布列。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>(15分)</strong> <span class="tex-math">\zeta</span> 小盆友有 <span class="tex-math">N</span> 块积木，<span class="tex-math">N</span> 服从参数为 <span class="tex-math">\lambda</span> 的泊松分布，<span class="tex-math">\delta</span> 小盆友独立地以 <span class="tex-math">1/2</span> 概率拿走每一块。若 <span class="tex-math">\delta</span> 小盆友的积木块数为 <span class="tex-math">K</span>，求 <span class="tex-math">\mathbb{E}[K]</span> 和 <span class="tex-math">\mathbb{E}[N|K]</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>(20分)</strong> 给定 <span class="tex-math">b&gt;a&gt;0</span>，离散随机变量 <span class="tex-math">X</span> 取值于区间 <span class="tex-math">[a,b]</span>，试回答</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>证明 <span class="tex-math">\mathrm{Var}(X) \le \frac{1}{4}(b-a)^2</span>；</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>当 <span class="tex-math">X</span> 变化时，找出并验证乘积 <span class="tex-math">\mathbb{E}[X]\mathbb{E}[1/X]</span> 的取值范围。</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><strong>(20分)</strong> 直线上简单随机游动 <span class="tex-math">S_n=\sum_{k=1}^n X_k</span>，<span class="tex-math">S_0=0</span>，这里 <span class="tex-math">P(X_1=1)=p</span>，<span class="tex-math">P(X_1=-1)=1-p</span>，<span class="tex-math">0&lt;p&lt;1</span>。记 <span class="tex-math">S_0,S_1,\dots,S_n</span> 中互不相同的值个数为 <span class="tex-math">R_n</span>。试证明</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p><span class="tex-math">\mathbb{P}(R_n = R_{n-1} + 1) = \mathbb{P}(S_1\cdots S_n \ne 0)</span>；</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>当 <span class="tex-math">n\to\infty</span> 时，<span class="tex-math">\frac{1}{n}\mathbb{E}[R_n] \to \mathbb{P}(S_k\ne 0,\;\forall k\ge 1)</span>；</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p><span class="tex-math">\mathbb{P}(S_k\ne 0,\;\forall k\ge 1) = |2p-1|</span>。</p>
</dd>
</dl>
</dd>
</dl>
<section id="footnotes" class="footnotes footnotes-end-of-document" role="doc-endnotes">
<hr />
<ol>
<li id="fn1"><p>原卷此处印作“最大值 <span class="tex-math">X_{\min}</span>”，应为 <span class="tex-math">X_{\max}</span>。<a href="#fnref1" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
</ol>
</section>
</div>
