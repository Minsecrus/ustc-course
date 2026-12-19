---
title: "2023 年春季学期算法基础期中试卷（陈雪班）及参考解答"
---

# 2023 年春季学期算法基础期中试卷（陈雪班）及参考解答

<div class="exam-links">

[试题](/cs/algorithms/2023-spring-midterm-cx) / [答案](/cs/algorithms/2023-spring-midterm-cx-answers) / **试题+答案** · [下载 PDF（111 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/algorithms/pdf/2023-spring-midterm-cx-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/algorithms/latex/2023-spring-midterm-cx/2023-spring-midterm-cx.tex)

</div>

<div class="exam-body" v-pre>
<p>先白送 10 分（加一下可以发现下面的题总分只有 90）。</p>
<dl class="exam-list">
<dt><span>题目 1.</span></dt>
<dd>
<p>下列正确的有（3 分）：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">n2^{\sqrt{\log n}}=n^{1+o(1)}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">n^4=\Omega(n)</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">n^2=O(n^3+2^n)</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">n=\Theta(2^n)</span></p>
</dd>
</dl>
<p><strong>【解答】</strong> 1、2、3。（民间答案原文："123 123 2 123"，依次为题目 1–4 的答案。）</p>
</dd>
<dt><span>题目 2.</span></dt>
<dd>
<p>下列正确的有（3 分）：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">T(n)=2T(n/2)+n\log n\Longrightarrow T(n)=\Theta(n\log^2 n)</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">T(n)=T(n-1)+n^3\Longrightarrow T(n)=\Theta(n^4)</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">T(n)=9T(n/3)+n^2\Longrightarrow T(n)=\Theta(n^3)</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">T(n)=\sqrt{n}\,T(\sqrt{n})+n\Longrightarrow T(n)=\Theta(n\log n)</span></p>
</dd>
</dl>
<p><strong>【解答】</strong> 1、2、3。<span class="exam-errata">（勘误：按主定理，选项 3 应为 <span class="tex-math">T(n)=\Theta(n^2\log n)</span>，疑不应选）</span></p>
</dd>
<dt><span>题目 3.</span></dt>
<dd>
<p>往大小为 <span class="tex-math">n</span> 的哈希表中插入元素，当插入元素冲突概率达到 10% 时，对插入元素数量的估计准确的是（2 分）：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\Theta(1)</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\Theta(\sqrt{n})</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">\Theta(n/\log n)</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">\Theta(n)</span></p>
</dd>
</dl>
<p><strong>【解答】</strong> 2。</p>
</dd>
<dt><span>题目 4.</span></dt>
<dd>
<p>红黑树可在 <span class="tex-math">O(\log n)</span> 内支持的操作有（2 分）：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>查找最大最小值</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>删除指定的元素</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>删除第 <span class="tex-math">k</span> 大的元素</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>合并两棵红黑树</p>
</dd>
</dl>
<p><strong>【解答】</strong> 1、2、3。</p>
</dd>
<dt><span>题目 5.</span></dt>
<dd>
<p>证明：对 <span class="tex-math">n</span> 个元素执行快速排序算法递归树的树高为 <span class="tex-math">O(\log n)</span> 级别。（10 分）</p>
<p><strong>【解答】</strong> （快速排序决策树期望树高。）</p>
<p><strong>证明.</strong> 设 <span class="tex-math">X_n</span> 为对 <span class="tex-math">n</span> 个数快速排序决策树树高的随机变量，而 <span class="tex-math">Y_n=2^{X_n}</span>。</p>
<p>可写出 <span class="tex-math">\mathbb{E}(X_n)</span> 的递归式： <span class="tex-math tex-display">\mathbb{E}(X_n)=\frac1n\sum_{i=1}^{n}\bigl(\mathbb{E}(\max\{X_{i-1},X_{n-i}\})+1\bigr)</span> 值得注意的是 <span class="tex-math">\max</span> 的期望不等于期望的 <span class="tex-math">\max</span>，这是我们要引入 <span class="tex-math">Y_n</span> 的原因。看一下 <span class="tex-math">Y_n</span> 的「递推式」： <span class="tex-math tex-display">\mathbb{E}(Y_n)\le\frac1n\sum_{i=1}^{n}\bigl(2\cdot\mathbb{E}(Y_{i-1}+Y_{n-i})\bigr)=\frac4n\sum_{i=0}^{n-1}Y_i</span> 接下来用归纳法易证：<span class="tex-math">\mathbb{E}Y_n\le cn^3</span>，则 <span class="tex-math">\mathbb{E}X_n=O(\mathbb{E}Y_n)=O(\log n)</span>。 <span class="tex-math">\square</span></p>
</dd>
<dt><span>题目 6.</span></dt>
<dd>
<p>Hadamard 变换：</p>
<p>有一长度为 <span class="tex-math">2^n</span> 的数列 <span class="tex-math">x(0\sim 2^n-1)</span>，对其执行 Hadamard 变换得到 <span class="tex-math">\hat{x}(0\sim 2^n-1)</span>。 <span class="tex-math tex-display">\hat{x}(v)=\sum_{u\in\{0,1\}^n}(-1)^{\langle v,u\rangle}x(u)</span> 其中 <span class="tex-math">\langle v,u\rangle</span> 表示两个向量的内积： <span class="tex-math tex-display">\langle v,u\rangle=\sum_{i=1}^{n}v_i\cdot u_i</span> 设计算法快速执行 Hadamard 变换。（15 分）</p>
<p><strong>【解答】</strong> 如果 <span class="tex-math">v</span> 为偶数（二进制最后一位为 0），则 <span class="tex-math">\forall u\in\{0,1\}^n,\ \langle v,u\rangle=\langle\lfloor v/2\rfloor,\lfloor u/2\rfloor\rangle</span>，故： <span class="tex-math tex-display">\hat{x}(v)=\sum_{u\text{ is even}}(-1)^{\langle\lfloor v/2\rfloor,\lfloor u/2\rfloor\rangle}x(u)+\sum_{u\text{ is odd}}(-1)^{\langle\lfloor v/2\rfloor,\lfloor u/2\rfloor\rangle}x(u)</span> 同理分析可得出 <span class="tex-math">v</span> 为奇数时候的表达式： <span class="tex-math tex-display">\hat{x}(v)=\sum_{u\text{ is even}}(-1)^{\langle\lfloor v/2\rfloor,\lfloor u/2\rfloor\rangle}x(u)-\sum_{u\text{ is odd}}(-1)^{\langle\lfloor v/2\rfloor,\lfloor u/2\rfloor\rangle}x(u)</span> 注意到 <span class="tex-math">\lfloor v/2\rfloor,\lfloor u/2\rfloor</span> 都是 <span class="tex-math">n-1</span> 位二进制数，则按照奇偶位分治我们就递归到了更加简单的子问题，之后流程与 FFT 完全一致。时间复杂度为 <span class="tex-math">O(n\log n)</span>。</p>
</dd>
<dt><span>题目 7.</span></dt>
<dd>
<p>两个长度为 <span class="tex-math">n</span> 的序列 <span class="tex-math">x_1,x_2,\dots,x_n</span> 与 <span class="tex-math">w_1,w_2,\dots,w_n</span>。设计算法求如下两个函数的最小值：（25 分） <span class="tex-math tex-display">\begin{gather*}
f_1(y)=\sum_{i=1}^{n}w_i(y-x_i)^2\\
f_2(y)=\sum_{i=1}^{n}w_i|y-x_i|
\end{gather*}</span></p>
<p><strong>【解答】</strong> （两个函数的最大值。<span class="exam-errata">（勘误：题目要求的是最小值）</span>）</p>
<p>对 <span class="tex-math">f_1(y)</span> 求导可得： <span class="tex-math tex-display">f_1'(y)=\sum_{i=1}^{n}w_i\,(2y-2x_i)</span> 令 <span class="tex-math">f_1'(y)=0</span> 得： <span class="tex-math tex-display">y=\frac{\sum_{i=1}^{n}w_ix_i}{\sum_{i=1}^{n}w_i}</span> 这就是 <span class="tex-math">f_1(y)</span> 的最小值点，时间复杂度为 <span class="tex-math">O(n)</span>。</p>
<p>先对 <span class="tex-math">x_{1\sim n}</span> 从小到大排序，然后对 <span class="tex-math">f_2(y)</span> 求导得： <span class="tex-math tex-display">f_2'(y)=-\sum_{i=1}^{p}w_i+\sum_{i=p+1}^{n}w_i\ (x\in[x_p,x_{p+1}])</span> <span class="exam-errata">（勘误：区间条件疑为 <span class="tex-math">y\in[x_p,x_{p+1}]</span>）</span></p>
<p>那再 for 一遍，看哪一个区间 <span class="tex-math">f_2'(y)</span> 变符号了，那么最小值点就在这个点附近的 <span class="tex-math">O(1)</span> 个点。</p>
<p>时间复杂度为 <span class="tex-math">O(n\log n)</span>，排序的复杂度。</p>
</dd>
<dt><span>题目 8.</span></dt>
<dd>
<p>一棵大小为 <span class="tex-math">n</span> 的树 <span class="tex-math">T</span>，根节点为 root。一个节点 <span class="tex-math">u</span> 的权值为 <span class="tex-math">u.w</span>，孩子序列为 <span class="tex-math">u.child</span>。设计算法求树的最大带权—<span class="tex-math">d</span> 独立集（一个点集合其中两两点距离不小于 <span class="tex-math">d</span>，集合的权值为内部所有点权值之和，要求权值最大的这样的集合）。（15 分）</p>
<p><strong>【解答】</strong> 设计一个动态规划，设 <span class="tex-math">f[u,i]</span> 表示选完 <span class="tex-math">u</span> 子树内的点，最后一个选的点与 <span class="tex-math">u</span> 的距离为 <span class="tex-math">i</span> 的最多选点个数。</p>
<p>考虑一种特殊的转移方式，一个一个孩子子树加入的转移。看下图辅助理解。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2023-spring-midterm-cx-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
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
<p>一个长度为 <span class="tex-math">n</span> 的序列 <span class="tex-math">a_1,a_2,\dots,a_n</span>，设计算法求长度为 <span class="tex-math">k</span> 的严格递增子序列的个数。（15 分）</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">f[i,j]</span> 表示以 <span class="tex-math">i</span> 为结尾，长度为 <span class="tex-math">j</span> 的子序列数量。则转移方程为： <span class="tex-math tex-display">f[i,j]=\sum_{k&lt;i\text{ and }a_k&lt;a_i}f[k,j-1]</span> 用一棵平衡树维护，通过插入顺序满足 <span class="tex-math">k&lt;i</span> 的限制，然后用 <span class="tex-math">a_i</span> 为平衡树的比较关键字，然后再维护子树内 <span class="tex-math">f</span> 的和，则可以 <span class="tex-math">O(\log n)</span> 内转移。</p>
<p>时间复杂度为 <span class="tex-math">O(nk\log n)</span>。</p>
</dd>
</dl>
</div>
