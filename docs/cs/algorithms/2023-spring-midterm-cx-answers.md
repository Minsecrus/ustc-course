---
title: "2023 年春季学期算法基础期中试卷（陈雪班）参考解答"
---

# 2023 年春季学期算法基础期中试卷（陈雪班）参考解答

<div class="exam-links">

[试题](/cs/algorithms/2023-spring-midterm-cx) / **答案** / [试题+答案](/cs/algorithms/2023-spring-midterm-cx-with-answers) · [下载 PDF（96 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/algorithms/pdf/2023-spring-midterm-cx-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/algorithms/latex/2023-spring-midterm-cx/2023-spring-midterm-cx.tex)

</div>

<div class="exam-body" v-pre>
<p>先白送 10 分（加一下可以发现下面的题总分只有 90）。</p>
<dl class="exam-list">
<dt><span>题目 1.</span></dt>
<dd>
<p>1、2、3。（民间答案原文："123 123 2 123"，依次为题目 1–4 的答案。）</p>
</dd>
<dt><span>题目 2.</span></dt>
<dd>
<p>1、2、3。<span class="exam-errata">（勘误：按主定理，选项 3 应为 <span class="tex-math">T(n)=\Theta(n^2\log n)</span>，疑不应选）</span></p>
</dd>
<dt><span>题目 3.</span></dt>
<dd>
<p>2。</p>
</dd>
<dt><span>题目 4.</span></dt>
<dd>
<p>1、2、3。</p>
</dd>
<dt><span>题目 5.</span></dt>
<dd>
<p>（快速排序决策树期望树高。）</p>
<p><strong>证明.</strong> 设 <span class="tex-math">X_n</span> 为对 <span class="tex-math">n</span> 个数快速排序决策树树高的随机变量，而 <span class="tex-math">Y_n=2^{X_n}</span>。</p>
<p>可写出 <span class="tex-math">\mathbb{E}(X_n)</span> 的递归式： <span class="tex-math tex-display">\mathbb{E}(X_n)=\frac1n\sum_{i=1}^{n}\bigl(\mathbb{E}(\max\{X_{i-1},X_{n-i}\})+1\bigr)</span> 值得注意的是 <span class="tex-math">\max</span> 的期望不等于期望的 <span class="tex-math">\max</span>，这是我们要引入 <span class="tex-math">Y_n</span> 的原因。看一下 <span class="tex-math">Y_n</span> 的「递推式」： <span class="tex-math tex-display">\mathbb{E}(Y_n)\le\frac1n\sum_{i=1}^{n}\bigl(2\cdot\mathbb{E}(Y_{i-1}+Y_{n-i})\bigr)=\frac4n\sum_{i=0}^{n-1}Y_i</span> 接下来用归纳法易证：<span class="tex-math">\mathbb{E}Y_n\le cn^3</span>，则 <span class="tex-math">\mathbb{E}X_n=O(\mathbb{E}Y_n)=O(\log n)</span>。 <span class="tex-math">\square</span></p>
</dd>
<dt><span>题目 6.</span></dt>
<dd>
<p>如果 <span class="tex-math">v</span> 为偶数（二进制最后一位为 0），则 <span class="tex-math">\forall u\in\{0,1\}^n,\ \langle v,u\rangle=\langle\lfloor v/2\rfloor,\lfloor u/2\rfloor\rangle</span>，故： <span class="tex-math tex-display">\hat{x}(v)=\sum_{u\text{ is even}}(-1)^{\langle\lfloor v/2\rfloor,\lfloor u/2\rfloor\rangle}x(u)+\sum_{u\text{ is odd}}(-1)^{\langle\lfloor v/2\rfloor,\lfloor u/2\rfloor\rangle}x(u)</span> 同理分析可得出 <span class="tex-math">v</span> 为奇数时候的表达式： <span class="tex-math tex-display">\hat{x}(v)=\sum_{u\text{ is even}}(-1)^{\langle\lfloor v/2\rfloor,\lfloor u/2\rfloor\rangle}x(u)-\sum_{u\text{ is odd}}(-1)^{\langle\lfloor v/2\rfloor,\lfloor u/2\rfloor\rangle}x(u)</span> 注意到 <span class="tex-math">\lfloor v/2\rfloor,\lfloor u/2\rfloor</span> 都是 <span class="tex-math">n-1</span> 位二进制数，则按照奇偶位分治我们就递归到了更加简单的子问题，之后流程与 FFT 完全一致。时间复杂度为 <span class="tex-math">O(n\log n)</span>。</p>
</dd>
<dt><span>题目 7.</span></dt>
<dd>
<p>（两个函数的最大值。<span class="exam-errata">（勘误：题目要求的是最小值）</span>）</p>
<p>对 <span class="tex-math">f_1(y)</span> 求导可得： <span class="tex-math tex-display">f_1'(y)=\sum_{i=1}^{n}w_i\,(2y-2x_i)</span> 令 <span class="tex-math">f_1'(y)=0</span> 得： <span class="tex-math tex-display">y=\frac{\sum_{i=1}^{n}w_ix_i}{\sum_{i=1}^{n}w_i}</span> 这就是 <span class="tex-math">f_1(y)</span> 的最小值点，时间复杂度为 <span class="tex-math">O(n)</span>。</p>
<p>先对 <span class="tex-math">x_{1\sim n}</span> 从小到大排序，然后对 <span class="tex-math">f_2(y)</span> 求导得： <span class="tex-math tex-display">f_2'(y)=-\sum_{i=1}^{p}w_i+\sum_{i=p+1}^{n}w_i\ (x\in[x_p,x_{p+1}])</span> <span class="exam-errata">（勘误：区间条件疑为 <span class="tex-math">y\in[x_p,x_{p+1}]</span>）</span></p>
<p>那再 for 一遍，看哪一个区间 <span class="tex-math">f_2'(y)</span> 变符号了，那么最小值点就在这个点附近的 <span class="tex-math">O(1)</span> 个点。</p>
<p>时间复杂度为 <span class="tex-math">O(n\log n)</span>，排序的复杂度。</p>
</dd>
<dt><span>题目 8.</span></dt>
<dd>
<p>设计一个动态规划，设 <span class="tex-math">f[u,i]</span> 表示选完 <span class="tex-math">u</span> 子树内的点，最后一个选的点与 <span class="tex-math">u</span> 的距离为 <span class="tex-math">i</span> 的最多选点个数。</p>
<p>考虑一种特殊的转移方式，一个一个孩子子树加入的转移。看下图辅助理解。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2023-spring-midterm-cx-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>初始化为 <span class="tex-math">f[u,0]=u.w,\ f[u,i]=0\ (i\ge1)</span>，考虑加入一个儿子 <span class="tex-math">v</span> 的子树时如何转移。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>儿子部分不选点，没有更新。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>已加入部分不选点，全部从儿子部分过继过来。即 <span class="tex-math">f[u,i]=\max\{f[u,i],f[v,i+1]\}</span>。<span class="exam-errata">（勘误：按 <span class="tex-math">f</span> 的定义疑为 <span class="tex-math">f[v,i-1]</span>）</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>已加入部分和儿子部分都选点，不妨设儿子部分最后一个选的点与 <span class="tex-math">v</span> 距离为 <span class="tex-math">j</span>，则当且仅当 <span class="tex-math">i+j+1\ge d</span> 的时候可以转移，转移到 <span class="tex-math">\min\{i,j+1\}</span> 的位置，即 <span class="tex-math tex-display">f[u,\min\{i,j+1\}]=\max\{f[u,\min\{i,j+1\}],\ f[u,i]+f[v,j]\}.</span></p>
</dd>
</dl>
<p>这样转移要加入一个辅助数组 <span class="tex-math">g[u,i]</span>，转移时将当前的 <span class="tex-math">f[u,i]</span> 全部拷贝到 <span class="tex-math">g[u,i]</span> 上，然后用 <span class="tex-math">g[u,i]</span> 代替上述转移式等号右边的 <span class="tex-math">f</span>，防止转移时 <span class="tex-math">f</span> 互相影响。</p>
<p>这样直接转移是 <span class="tex-math">O(nd^2)</span> 时间复杂度的，第三种转移在用一个前缀和优化可做到 <span class="tex-math">O(n)</span> 时间复杂度。还可以用长链剖分（超纲知识）优化到线性。</p>
</dd>
<dt><span>题目 9.</span></dt>
<dd>
<p>设 <span class="tex-math">f[i,j]</span> 表示以 <span class="tex-math">i</span> 为结尾，长度为 <span class="tex-math">j</span> 的子序列数量。则转移方程为： <span class="tex-math tex-display">f[i,j]=\sum_{k&lt;i\text{ and }a_k&lt;a_i}f[k,j-1]</span> 用一棵平衡树维护，通过插入顺序满足 <span class="tex-math">k&lt;i</span> 的限制，然后用 <span class="tex-math">a_i</span> 为平衡树的比较关键字，然后再维护子树内 <span class="tex-math">f</span> 的和，则可以 <span class="tex-math">O(\log n)</span> 内转移。</p>
<p>时间复杂度为 <span class="tex-math">O(nk\log n)</span>。</p>
</dd>
</dl>
</div>
