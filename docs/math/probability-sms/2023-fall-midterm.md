---
title: "2023 年秋季学期概率论期中试卷"
---

# 2023 年秋季学期概率论期中试卷

<div class="exam-links">

**试题** / [答案](/math/probability-sms/2023-fall-midterm-answers) / [试题+答案](/math/probability-sms/2023-fall-midterm-with-answers) · [下载 PDF（63 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-sms/pdf/2023-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-sms/latex/2023-fall-midterm/2023-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>（15 分）</strong> <span class="tex-math">X_1</span> 和 <span class="tex-math">X_2</span> 是概率空间 <span class="tex-math">(\Omega, \mathcal{F}, P)</span> 上两个独立的随机变量且有相同的分布函数 <span class="tex-math">F(x)</span>，记 <span class="tex-math">U = \max\{X_1, X_2\}</span>，<span class="tex-math">V = \min\{X_1, X_2\}</span>。回答：</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>证明 <span class="tex-math">U, V</span> 也为随机变量；</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>求 <span class="tex-math">(U, V)</span> 的联合分布函数。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>（15 分）</strong> 设 <span class="tex-math">X</span> 服从二项分布 <span class="tex-math">B(n, p)</span>，求 <span class="tex-math">X</span> 的概率母函数和四阶矩 <span class="tex-math">\mathbb{E}[X^4]</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>（10 分）</strong> 对重复试验中对称的抛币随机游走 <span class="tex-math">S_n = \sum_{k=1}^{n} X_k</span>，<span class="tex-math">S_0 = 0</span>，求 <span class="tex-math">\mathbb{E}[S_n]</span> 和 <span class="tex-math">\mathrm{Cov}(S_m, S_n)</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>（20 分）</strong> 小朋友放进池塘投掷 <span class="tex-math">N</span> 枚均匀硬币，<span class="tex-math">N</span> 服从参数为 <span class="tex-math">\lambda</span> 的泊松分布。记 <span class="tex-math">X, Y</span> 分别为撒出的硬币中正面和反面的个数。回答：</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>证明 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 独立；</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>求条件期望 <span class="tex-math">\mathbb{E}[N|X]</span>。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>（20 分）</strong> 线性代数与概率论的关联可能催生有趣的数学问题与方法，试回答两个问题：</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p><span class="tex-math">\bm{X} = (X_1, X_2, \dots, X_n)</span> 为随机向量，<span class="tex-math">\bm{X}</span> 的协方差矩阵存在并记为 <span class="tex-math">\Sigma = (\sigma_{ij})_{1\le i,j\le n}</span>，这里 <span class="tex-math">\sigma_{ij} = \mathrm{Cov}(X_i, X_j)</span>。证明：<span class="tex-math">\det(\Sigma) = 0</span> 当且仅当 <span class="tex-math">X_1, X_2, \dots, X_n</span> 线性相关的概率为 <span class="tex-math">1</span>，即存在不全为 <span class="tex-math">0</span> 且相等常值的 <span class="tex-math">a_1, a_2, \dots, a_n</span> 满足 <span class="tex-math">P(a_1 X_1 + a_2 X_2 + \dots + a_n X_n = b) = 1</span>；<span class="exam-errata">（勘误：原文“相等常值的”疑为“取常值的”，且未交代常数 <span class="tex-math">b</span> 的存在量词。）</span></p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>试利用概率方法证明：总存在任意矩阵元为 <span class="tex-math">+1</span> 或 <span class="tex-math">-1</span> 的方阵 <span class="tex-math">A = (a_{ij})_{1\le i,j\le n,\, a_{ij}\in\{-1,1\}}</span> 满足 <span class="tex-math tex-display">\det(A) \ge \sqrt{n!}.</span></p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><strong>（20 分）</strong> 称概率空间 <span class="tex-math">(\Omega, \mathcal{F}, P)</span> 为无原子的，若任给事件 <span class="tex-math">A \in \mathcal{F}</span>，当 <span class="tex-math">P(A) &gt; 0</span> 时均存在事件 <span class="tex-math">B \subset A</span> 满足 <span class="tex-math tex-display">0 &lt; P(B) &lt; P(A).</span></p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>设 <span class="tex-math">\Omega</span> 为有限样本空间，证明概率空间 <span class="tex-math">(\Omega, \mathcal{F}, P)</span> 不是无原子的；</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>举例给出一个无原子的概率空间 <span class="tex-math">(\Omega, \mathcal{F}, P)</span>，详细描述其三要素；</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>对无原子的概率空间 <span class="tex-math">(\Omega, \mathcal{F}, P)</span>，证明任给事件 <span class="tex-math">A \in \mathcal{F}</span>，<span class="tex-math">P(A) &gt; 0</span> 及 <span class="tex-math">\varepsilon &gt; 0</span>，必存在事件 <span class="tex-math">B \subset A</span> 满足 <span class="tex-math tex-display">0 &lt; P(B) &lt; \varepsilon.</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
