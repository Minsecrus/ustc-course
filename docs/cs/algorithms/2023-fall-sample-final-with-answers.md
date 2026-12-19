---
title: "2023 年秋季学期算法基础期末样卷及参考解答"
---

# 2023 年秋季学期算法基础期末样卷及参考解答

<div class="exam-links">

[试题](/cs/algorithms/2023-fall-sample-final) / [答案](/cs/algorithms/2023-fall-sample-final-answers) / **试题+答案** · [下载 PDF（165 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/algorithms/pdf/2023-fall-sample-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/algorithms/latex/2023-fall-sample-final/2023-fall-sample-final.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>主定理</strong>：令 <span class="tex-math">a\ge 1</span> 和 <span class="tex-math">b&gt;1</span> 是常数，<span class="tex-math">f(n)</span> 是一个函数，<span class="tex-math">T(n)</span> 是定义在非负整数上的递归式： <span class="tex-math tex-display">T(n)=aT(n/b)+f(n)</span> 其中我们将 <span class="tex-math">n/b</span> 解释为 <span class="tex-math">\lfloor n/b\rfloor</span> 或 <span class="tex-math">\lceil n/b\rceil</span>。那么 <span class="tex-math">T(n)</span> 有如下渐进界：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>若对某个常数 <span class="tex-math">\varepsilon&gt;0</span> 有 <span class="tex-math">f(n)=O(n^{\log_b a-\varepsilon})</span>，则 <span class="tex-math">T(n)=\Theta(n^{\log_b a})</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>若对整数 <span class="tex-math">k\ge 0</span> 有 <span class="tex-math">f(n)=\Theta(n^{\log_b a}\lg^k n)</span>，则 <span class="tex-math">T(n)=\Theta(n^{\log_b a}\lg^{k+1} n)</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>若对某个常数 <span class="tex-math">\varepsilon&gt;0</span> 有 <span class="tex-math">f(n)=\Omega(n^{\log_b a+\varepsilon})</span>，且对某个常数 <span class="tex-math">c&lt;1</span> 和所有足够大的 <span class="tex-math">n</span> 有 <span class="tex-math">af(n/b)\le cf(n)</span>，则 <span class="tex-math">T(n)=\Theta(f(n))</span>。</p>
</dd>
</dl>
</div>

## 一、判断题（根据表述判断正误，如果命题错误请简要说明理由；每题 5 分，共 30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>(T,F)</strong> 递归式 <span class="tex-math">T(n)=5T(\frac{n}{2})+n^{2.5}+n^{1.5}</span> 的解满足 <span class="tex-math">T(n)=\Theta(n^{2.5})</span>。</p>
<p><strong>【解答】</strong> 正确。注意到 <span class="tex-math">2^{2.5}=5.65</span>，易验证存在 <span class="tex-math">c&lt;1</span>，<span class="tex-math">af(n/b)\le cf(n)</span>，且存在 <span class="tex-math">\varepsilon&gt;0</span>，使得 <span class="tex-math">f(n)=\Omega\left(n^{\log_b a+\varepsilon}\right)</span>，故 <span class="tex-math">T(n)=\Theta(n^{2.5})</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>(T,F)</strong> 红黑树是高度平衡的二叉树，其左右子树的高度差不超过 <span class="tex-math">2</span>。</p>
<p><strong>【解答】</strong> 错误。可以举出反例，左子树上有两层红色节点，而右子树上没有红色节点。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>(T,F)</strong> 任意给定一个带权图 <span class="tex-math">G</span>，无论其权重如何，其最小生成树是唯一的。</p>
<p><strong>【解答】</strong> 错误。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>(T,F)</strong> 最坏情况下，基于二叉堆的堆排序的时间复杂度为 <span class="tex-math">O(n^2)</span>，其中 <span class="tex-math">n</span> 是输入规模。</p>
<p><strong>【解答】</strong> 正确，最坏情况下，堆排序的时间复杂度为 <span class="tex-math">O(n\lg n)</span>，因此也一定是 <span class="tex-math">O(n^2)</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>(T,F)</strong> 在 Johnson 最短路径算法中，任意两点间的最短路径权重在重新赋权前后均不变。</p>
<p><strong>【解答】</strong> 错误。最短路径不变，但最短路径的权重可能改变。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><strong>(T,F)</strong> 有且仅有两个字符串 <span class="tex-math">t\in\{0,1\}^\star</span> 满足：各位置上的前缀函数值依次为 <span class="tex-math">0,1,2,3,2,1,0</span>。</p>
<p><strong>【解答】</strong> 错误。因为 <span class="tex-math">\pi[4]=3</span>，所以 <span class="tex-math">t[1:3]=t[2:4]</span>，即 <span class="tex-math">t[1]=t[2]=t[3]=t[4]</span>。若 <span class="tex-math">t[4]=t[5]</span>，则 <span class="tex-math">\pi[5]=4</span>，若 <span class="tex-math">t[4]\ne t[5]</span>，则 <span class="tex-math">\pi[5]=0</span>，无论如何都不可能使得 <span class="tex-math">\pi[5]=2</span>，因此 <span class="tex-math">t</span> 不存在。</p>
</dd>
</dl>
</div>

## 二、简答题（根据题目要求写出解答过程；每题 10 分，共 40 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>在“红黑树森林”上进行操作，操作共有两种：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\mathrm{MakeTree}(T,x)</span>：在森林中新建一棵红黑树 <span class="tex-math">T</span>，<span class="tex-math">T</span> 中只有唯一的元素 <span class="tex-math">x</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\mathrm{Union}(T_1,T_2)</span>：如果 <span class="tex-math">T_1</span> 所含元素个数多于 <span class="tex-math">T_2</span>，将 <span class="tex-math">T_2</span> 中的所有元素添加到 <span class="tex-math">T_1</span> 中，然后将 <span class="tex-math">T_2</span> 从森林中删去，否则，将 <span class="tex-math">T_1</span> 中的所有元素添加到 <span class="tex-math">T_2</span> 中，然后将 <span class="tex-math">T_1</span> 从森林中删去。</p>
</dd>
</dl>
<p>请使用合适的方法给出由 MakeTree、Union 所组成的操作序列（序列长度为 <span class="tex-math">n</span>）在一个初始为空的红黑树森林上运行的最坏摊还时间的一个尽量紧确的渐近上界。（用 <span class="tex-math">O</span> 记号表示）</p>
<p><strong>【解答】</strong> 采用聚合分析。对于每个元素，初始时，它所在的树大小为 <span class="tex-math">1</span>，当它第一次作为“小树”的成员被移动到“大树”后，它所在的树大小至少变为 <span class="tex-math">2</span>，以此类推，每次移动都至少使其所在的树大小翻倍，因此每个元素至多被移动了 <span class="tex-math">O(\lg n)</span> 次。一共 <span class="tex-math">O(n)</span> 个元素，每次移动用时 <span class="tex-math">O(\lg n)</span>，故序列总运行时间 <span class="tex-math">O\left(n\lg^2 n\right)</span>，即每次操作的最坏摊还代价为 <span class="tex-math">O\left(\lg^2 n\right)</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>候鸟越冬时自北向南迁徙（假设迁徙路径为直线，长度为 <span class="tex-math">n</span> 公里），因路途遥远，需要在途中的树林进行休息（每次休息半天），以摄食补充体力。假设每两次休息间，候鸟至多能飞行 <span class="tex-math">y</span> 公里（匀速飞行）。出发时，候鸟已经经过了充分休整。</p>
<p>(a) 现已知路途中树林位置分布（共 <span class="tex-math">k</span> 座树林，从近到远分别距离迁徙路径起点 <span class="tex-math">l_i</span>（<span class="tex-math">1\le i\le k</span>）公里），请设计候鸟的休息策略，以尽早完成迁徙；你的策略应当具有线性最坏时间复杂度。</p>
<p>(b) 请证明 (a) 中给出的休息策略的最优性。</p>
<p><strong>【解答】</strong> (a) 每次选取 <span class="tex-math">y</span> 公里范围内，可以到达的最远树林进行休息；</p>
<p>(b) 假设前述休息策略给出的休息点序列为 <span class="tex-math">g_1,g_2,\ldots,g_m</span>。而最优休息策略给出的休息点序列为 <span class="tex-math">o_1,o_2,\ldots,o_m</span>。因 <span class="tex-math">g_1</span> 是第一次可以到达的最远休息点，所以 <span class="tex-math">o_2-g_1&lt;o_2-o_1</span>，故可以用 <span class="tex-math">g_1</span> 替换 <span class="tex-math">o_1</span>。因此，我们可以通过局部最优，来构造全局最优解。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>请看下面的流网络图，根据 <span class="smallcaps">Ford-Fulkerson</span> 方法求解该图从 <span class="tex-math">s</span> 到 <span class="tex-math">t</span> 的最大流（画出残存网络和网络流图，标明增广路径）。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2023-fall-sample-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> 增广路径：<span class="tex-math">s\to b\to a\to t</span>。流量增加 <span class="tex-math">2</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>(a) 用自己的话简要描述你对 NP 问题、NPC 问题、NP-hard 问题的理解。</p>
<p>(b) 判断以下命题正误并简要说明理由：若 <span class="tex-math">L_1,L_2</span> 满足 <span class="tex-math">L_1\le_p L_2</span> 且 <span class="tex-math">L_2\le_p L_1</span>，则 <span class="tex-math">L_1,L_2</span> 要么都是 NP-hard 问题，要么都不是 NP-hard 问题。</p>
<p><strong>【解答】</strong> (a) 问题定义：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>NP 问题指的是在多项式时间内可以被验证的问题。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>NP-hard 问题不一定是 NP 问题，但是所有 NP 问题都能在多项式时间内规约到该问题。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>NPC 问题具有两个性质：(1) NPC 问题是一个 NP 问题，(2) 所有的 NP 问题都可以在多项式时间内归约为 NPC 问题。</p>
</dd>
</dl>
<p>(b) 命题正确。否则，不妨设 <span class="tex-math">L_1\in\mathrm{NPH}</span> 但 <span class="tex-math">L_2\notin\mathrm{NPH}</span>，那么 <span class="tex-math">\forall L\in\mathrm{NP}</span>，<span class="tex-math">L\le_p L_1</span>，又因为 <span class="tex-math">L_1\le_p L_2</span>，结合“<span class="tex-math">\le_p</span>”的传递性，知：<span class="tex-math">\forall L\in\mathrm{NP}</span>，<span class="tex-math">L\le_p L_2</span>，即 <span class="tex-math">L_2\in\mathrm{NPH}</span>，矛盾！</p>
</dd>
</dl>
</div>

## 三、综合题（根据题目要求写出解答过程；每题 15 分，共 30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>3SUM</strong></p>
<p>给定三组整数列表 <span class="tex-math">a_1,\ldots,a_n</span>，<span class="tex-math">b_1,\ldots,b_n</span>，<span class="tex-math">c_1,\ldots,c_n</span>，判断是否存在 <span class="tex-math">i,j,k</span> 使得 <span class="tex-math">a_i+b_j+c_k=0</span>，若存在，请给出一组解。</p>
<p>(a) 请设计一个最坏时间复杂度尽可能优的算法解决题干中问题。</p>
<p>(b) 假设列表中所有元素都在 <span class="tex-math">[-M,M]</span> 的范围内（<span class="tex-math">M&gt;n</span>）。设计一个最坏时间复杂度为 <span class="tex-math">O(M\log M)</span> 的算法解决题干中问题。</p>
<p>提示：第二问可能需要使用快速多项式乘法。</p>
<p><strong>【解答】</strong> (a) <span class="tex-math">O(n^2\lg n)</span> 方法：<span class="tex-math">\forall i,j</span>，直接计算 <span class="tex-math">a_i+b_j</span>。然后对第三个列表进行排序，会使用 <span class="tex-math">O(n\lg n)</span> 次运算。最终，对在第一步中计算出来的每个和 <span class="tex-math">a_i+b_j</span>，我们进行二分搜索来判断 <span class="tex-math">-(a_i+b_j)</span> 是否在第三个列表中。总的时间复杂度即 <span class="tex-math">O(n^2\lg n)</span>。</p>
<p><span class="tex-math">O(n^2)</span> 方法：对前两个列表进行排序，然后遍历第三个列表，对每个 <span class="tex-math">c_k</span>，在前两个列表中使用双指针向内搜索法寻找 <span class="tex-math">a_i+b_j=-c_k</span>，每次搜索用时 <span class="tex-math">O(n)</span>。总用时 <span class="tex-math">O(n^2)</span>。</p>
<p>(b) 首先，对三个列表进行排序。然后，将所有元素各加 <span class="tex-math">M</span>。此时问题转化为：对于递增非负整数数列 <span class="tex-math">a,b,c</span>，寻找 <span class="tex-math">i,j,k</span> 使得 <span class="tex-math">a_i+b_j+c_k=3M</span>。令 <span class="tex-math">S</span> 为 <span class="tex-math">a</span>-列表的元素集，<span class="tex-math">T</span> 为 <span class="tex-math">b</span>-列表的元素集。构造多项式 <span class="tex-math">A(x)=\sum_{i\in S}x^i</span>，<span class="tex-math">B(x)=\sum_{j\in T}x^j</span>，<span class="tex-math">D(x)=A(x)B(x)</span>，则在 <span class="tex-math">D(x)</span> 中，<span class="tex-math">x^p</span> 前的系数为：<span class="tex-math">|\{i\in S,\ j\in T: i+j=p\}|</span>。使用 FFT 算法，计算 <span class="tex-math">D(x)</span> 各项系数共用时 <span class="tex-math">O(M\lg M)</span>。遍历 <span class="tex-math">D(x)</span> 中各非零项 <span class="tex-math">x^p</span>，在 <span class="tex-math">c</span>-列表中二分搜索寻找 <span class="tex-math">c_k=3M-p</span>。一旦找到了某个满足条件的 <span class="tex-math">c_k</span>，则遍历 <span class="tex-math">a</span>-列表各元素 <span class="tex-math">a_i</span>，在 <span class="tex-math">b</span>-列表中二分搜索寻找 <span class="tex-math">b_j=3M-c_k-a_i</span>，最终找到的 <span class="tex-math">(i,j,k)</span> 即为一组解。最坏时间复杂度 <span class="tex-math">O(M\lg M)</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>叠叠乐</strong></p>
<p>(a) 在一次图书漂流活动中，小明需要将收集到的旧书叠起来以充分利用存储室的空间。为了保证叠起来的书保持稳定，要求上层书的尺寸（长宽分别为 <span class="tex-math">p\times q</span>）必须严格小于下层书的尺寸（长宽分别为 <span class="tex-math">r\times s</span>），即 <span class="tex-math">p&lt;r</span> 且 <span class="tex-math">q&lt;s</span>。此外，为了便于统计书名和书的数量，所有书的书脊必须朝向同一面（即书的长宽不能调换）。现在已知有 <span class="tex-math">n</span> 本旧书，它们的长宽分别为 <span class="tex-math">a_i\times b_i</span>（<span class="tex-math">1\le i\le n</span>，<span class="tex-math">a_i&gt;b_i</span>），试设计最坏时间复杂度尽可能优的算法求这些书最多可能叠多少层。</p>
<p>(b) 积木同样可以堆叠。不过，积木的尺寸有三个维度，分别是长、宽、高。每块积木都能够以任意方向进行堆叠（即可以选择任意一面作为底面，底面的长宽也可以调换）。为了保持稳定，要求上层积木的底面（尺寸为 <span class="tex-math">p\times q</span>）必须严格小于下层积木的顶面（尺寸为 <span class="tex-math">r\times s</span>），即 <span class="tex-math">p&lt;r</span> 且 <span class="tex-math">q&lt;s</span>，或 <span class="tex-math">p&lt;s</span> 且 <span class="tex-math">q&lt;r</span>。现在已知有 <span class="tex-math">n</span> 种尺寸各异的积木（尺寸为 <span class="tex-math">a_i\times b_i\times c_i</span>（<span class="tex-math">1\le i\le n</span>）），每种尺寸的积木至少有三块，试设计最坏时间复杂度为 <span class="tex-math">O(n^2)</span> 的算法求这些积木最多可能叠多高。</p>
<p><strong>【解答】</strong> (a) 解法 1，同 (b)，只需要简化摆放方式为 <span class="tex-math">(a_i,b_i,1)</span> 即可。时间复杂度为 <span class="tex-math">O(n^2)</span>。</p>
<p>解法 2，基于二分查找的动态规划，时间复杂度为 <span class="tex-math">O(n\lg n)</span>。</p>
<p>设 <span class="tex-math">f[j]</span> 表示经过排序后的第二维度 <span class="tex-math">s</span> 的前 <span class="tex-math">i</span> 个元素可以组成的长度为 <span class="tex-math">j</span> 的最长严格递增子序列的末尾元素的最小值，如果不存在长度为 <span class="tex-math">j</span> 的最长严格递增子序列，对应的 <span class="tex-math">f</span> 值无定义。在定义范围内，可以看出 <span class="tex-math">f</span> 值是严格单调递增的，因为越长的子序列的末尾元素显然越大。</p>
<p>在进行状态转移时，我们考虑当前的元素 <span class="tex-math">s_i</span>：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>如果 <span class="tex-math">s_i</span> 大于 <span class="tex-math">f</span> 中的最大值，那么 <span class="tex-math">s_i</span> 就可以接在 <span class="tex-math">f</span> 中的最大值之后，形成一个长度更长的严格递增子序列；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>否则我们找出 <span class="tex-math">f</span> 中比 <span class="tex-math">r_i</span> 严格小的最大的元素 <span class="tex-math">f[j_0]</span>，即 <span class="tex-math">f[j_0]&lt;s_i\le f[j_0+1]</span>，那么 <span class="tex-math">s_i</span> 可以接在 <span class="tex-math">f[j_0]</span> 之后，形成一个长度为 <span class="tex-math">j_0+1</span> 的严格递增子序列，因此需要对 <span class="tex-math">f[j_0]+1</span> 进行更新： <span class="tex-math tex-display">f[j_0+1]=s_i</span> 我们可以在 <span class="tex-math">f</span> 上进行二分查找，找出满足要求的 <span class="tex-math">j_0</span>。</p>
</dd>
</dl>
<p><span class="exam-errata">（勘误：“比 <span class="tex-math">r_i</span> 严格小”疑为“比 <span class="tex-math">s_i</span> 严格小”；“对 <span class="tex-math">f[j_0]+1</span> 进行更新”疑为“对 <span class="tex-math">f[j_0+1]</span> 进行更新”）</span></p>
<p>在遍历所有的 <span class="tex-math">s_i</span> 之后，<span class="tex-math">f</span> 中最后一个有定义的元素的下标增加 <span class="tex-math">1</span>（下标从 <span class="tex-math">0</span> 开始）即为最长严格递增子序列的长度。</p>
<p>(b) 将每种积木的尺寸 <span class="tex-math">a_i,b_i,c_i</span> 整理为 <span class="tex-math">x_i\le y_i\le z_i</span> 的形式，并构造 3 种摆放方式 <span class="tex-math">(x_i,y_i,z_i)</span>、<span class="tex-math">(x_i,z_i,y_i)</span> 和 <span class="tex-math">(y_i,z_i,x_i)</span>。（每种积木可能的摆放方式）（或者构造 6 种摆放方式）</p>
<p>对所有摆放方式（共 <span class="tex-math">O(n)</span> 种）按 <span class="tex-math">x,y,z</span> 的字典顺序进行排序，时间复杂度为 <span class="tex-math">O(n\lg n)</span>。得到排序后的摆放方式序列 <span class="tex-math">\{P_i \mid P_i=(r_i,s_i,t_i)\}</span>。</p>
<p>采用动态规划，求解以各个排列方式的积木为最底部的积木最大高度 <span class="tex-math">h(P_i)</span>。</p>
<p><span class="tex-math">h(P_1)=t_1</span>（<span class="tex-math">P_1</span> 不能叠放在其他积木上，最大高度为自身高度 <span class="tex-math">t_1</span>）。积木 <span class="tex-math">P_i</span> 只可能叠放在积木 <span class="tex-math">P_j</span>（<span class="tex-math">1\le j\le i-1</span>）下方（因为经过排序，后续积木的底面比积木 <span class="tex-math">P_i</span> 长或宽），且要求 <span class="tex-math">r_i&gt;r_j</span> 且 <span class="tex-math">s_i&gt;s_j</span>（前面的积木的底面至少有一个维度小于等于积木 <span class="tex-math">P_i</span>）。故有，通过动态规划，每次都选取使得积木塔尽可能高的排列方式： <span class="tex-math tex-display">h(P_i)=t_i+\max\,\{0\}\cup\{h(P_j) \mid 1\le j\le i-1,\ r_i&gt;r_j,\ s_i&gt;s_j\}</span> 求 <span class="tex-math">h(P_i)</span> 的时间复杂度为 <span class="tex-math">O(n)</span>。共求 <span class="tex-math">O(n)</span> 次，时间复杂度为 <span class="tex-math">O(n^2)</span>。</p>
<p>最后对所有 <span class="tex-math">h(P_i)</span> 求 <span class="tex-math">\max</span>，时间复杂度为 <span class="tex-math">O(n)</span>。</p>
<p>总时间复杂度为 <span class="tex-math">O(n^2)</span>。</p>
</dd>
</dl>
</div>

## 四、附加题（根据题目要求写出解答过程；题目二选一，每题 10 分，共 10 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>砸金蛋</strong></p>
<p>在 LINKE 团队 2023 年年终师生交流会上，小牛参与了“砸金蛋”游戏。游戏规则如下：</p>
<p>主持人拿出 <span class="tex-math">n</span> 枚金蛋排成一排，每枚金蛋内有一张纸条，纸条上写有一个整数。金蛋内的数字满足以下条件：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>相邻两枚金蛋内的数字之差恰好为 <span class="tex-math">1</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>至少有一枚金蛋内的数字为 <span class="tex-math">0</span></p>
</dd>
</dl>
<p>例如：<span class="tex-math">1,2,3,2,3,2,1,0,-1,-2,-1,0</span> 即为一个合法的金蛋数字序列。</p>
<p>游戏开始后，小牛可以砸开任意一个金蛋并查看其内的数字，如果数字是 <span class="tex-math">0</span>，则游戏结束，否则游戏继续，直到砸出的数字是 <span class="tex-math">0</span> 为止。记游戏结束时剩余未砸开的金蛋数量为 <span class="tex-math">k</span>，则小牛可获得价值 <span class="tex-math">k</span> 元的豪华奖品。</p>
<p>请你帮助小牛设计一个具有最优常数渐近竞争比的确定性算法，以最大化小牛的收益。</p>
<p>记金蛋数字序列为 <span class="tex-math">s</span>，<span class="tex-math">s</span> 的长度（即金蛋个数）为 <span class="tex-math">\mathrm{len}(s)</span>，“常数渐近竞争比”指的是当金蛋数量充分大时，算法的竞争比趋于一个有限常数： <span class="tex-math tex-display">r_\infty=\lim_{n\to\infty}\left(\max_{\mathrm{len}(s)\ge n}\frac{\mathrm{OPT}(s)}{\mathrm{ALG}(s)}\right)</span> <span class="tex-math">\mathrm{ALG}(s)</span> 是你所设计的算法以 <span class="tex-math">s</span> 为输入时，小牛获得的奖品价值；<span class="tex-math">\mathrm{OPT}(s)</span> 是掌握完全信息的最优算法以 <span class="tex-math">s</span> 为输入时，小牛获得的奖品价值，在此问题中，显然 <span class="tex-math">\mathrm{OPT}(s)=\mathrm{len}(s)-1</span>。</p>
<p>算法设计、渐近竞争比计算、最优性证明占比分别为 2 分、2 分、6 分。</p>
<p><strong>【解答】</strong> 首先砸开第一个蛋，若为偶数，则之后依次砸开第 <span class="tex-math">3,5,7,\ldots</span> 个金蛋，若为奇数，则之后依次砸开第 <span class="tex-math">2,4,6,\ldots</span> 个金蛋。显然，当金蛋总数为 <span class="tex-math">n</span> 时，至多砸开 <span class="tex-math">\left\lceil\frac{n+1}{2}\right\rceil</span> 个蛋就能砸出 <span class="tex-math">0</span>，故： <span class="tex-math tex-display">\begin{gather*}
\max_{\mathrm{len}(s)=n}\frac{\mathrm{OPT}(s)}{\mathrm{ALG}(s)}=\frac{n-1}{n-\left\lceil\frac{n+1}{2}\right\rceil}=
\begin{cases} 2, &amp; n\text{ 为奇数}\\ \frac{2n-2}{n-2}, &amp; n\text{ 为偶数}\end{cases}\\
\max_{\mathrm{len}(s)\ge n}\frac{\mathrm{OPT}(s)}{\mathrm{ALG}(s)}=
\begin{cases} \frac{2n-4}{n-3}, &amp; n\text{ 为奇数}\\ \frac{2n-2}{n-2}, &amp; n\text{ 为偶数}\end{cases}\\
r_\infty=\lim_{n\to\infty}\left(\max_{\mathrm{len}(s)\ge n}\frac{\mathrm{OPT}(s)}{\mathrm{ALG}(s)}\right)=2
\end{gather*}</span> 即上述算法是渐近 2-竞争的。以下证明不存在更优的算法：</p>
<p>显然，若要达到更优的常数渐近竞争比，当金蛋数量充分大时，算法在任意一个输入实例上所砸开的金蛋数都必须小于金蛋总数的一半。</p>
<p>令金蛋数量为 <span class="tex-math">2k</span>，考虑以下 <span class="tex-math">k</span> 组输入：<span class="tex-math">s_1,s_2,\ldots,s_k</span>，满足： <span class="tex-math tex-display">s_i[j]=\begin{cases} 1, &amp; j\text{ 为奇数}\\ 2, &amp; j\text{ 为偶数且 } j\ne 2i\\ 0, &amp; j=2i \end{cases}</span> 假设 <span class="tex-math">A^\star</span> 是更优的算法，记这 <span class="tex-math">k</span> 组输入中使得 <span class="tex-math">A^\star</span> 砸开金蛋数最多的输入实例为 <span class="tex-math">s_m</span>，则 <span class="tex-math">s_m[2],s_m[4],\ldots,s_m[2k]</span> 中一定有某个 <span class="tex-math">s_m[2p]</span> 没被砸开。易验证，当 <span class="tex-math">A^\star</span> 以 <span class="tex-math">s_p</span> 作为输入时，需要比 <span class="tex-math">s_m</span> 多砸开一个蛋，这与 <span class="tex-math">s_m</span> 是砸开金蛋数最多的输入实例矛盾，因此更优的算法不存在。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>虫洞</strong></p>
<p>公元 2233 年，人类发明了虫洞科技，小花作为首席算法顾问参与了银河系虫洞线路的规划设计。每个虫洞都是双向的，且可以建造在任意两颗行星之间。通过前期调研，小花已经获知了各行星对之间虫洞建造代价的具体数值，不仅如此，她还发现这些建造代价满足非负性与三角不等式，后者意味着：对于星球 <span class="tex-math">u,v,w</span>，在 <span class="tex-math">u,v</span> 和 <span class="tex-math">v,w</span> 之间各建造一个虫洞的代价一定不小于直接在 <span class="tex-math">u,w</span> 之间建造虫洞的代价。</p>
<p>行星分为两类，一类为宜居行星，一类为非宜居行星。小花希望组建一张至少包含了所有宜居行星的超光速星际交通网络，使得网络内任意两颗行星都能通过一条虫洞路径相连。请你帮助小花设计一个多项式时间 2-近似确定性算法，以最小化总建造代价。</p>
<p>算法设计、近似比证明占比分别为 4 分、6 分。</p>
<p><strong>【解答】</strong> 该问题被称为“度量斯坦纳树问题”（Metric Steiner Tree Problem），其与最小生成树的不同在于：斯坦纳树可以包含图中的一些“非必要点”以进一步最小化边权之和。</p>
<p>算法设计：在由所有宜居行星构成的子图上找出最小生成树。</p>
<p>该算法显然是一个多项式时间确定性算法，为证明它是 2-近似的，只需证明以下引理：对于原图中任意一棵斯坦纳树 <span class="tex-math">T_s</span>，都能找到一棵宜居行星子图中的生成树 <span class="tex-math">T_p</span>，使得 <span class="tex-math">T_p</span> 的边权和不超过 <span class="tex-math">T_s</span> 边权和的 <span class="tex-math">2</span> 倍。</p>
<p>引理证明：将 <span class="tex-math">T_s</span> 的每条边都变成双重边，然后任意选取一个顶点，从该点出发找一条欧拉回路 <span class="tex-math">T_e</span>（因为每条边都变成了双重边，因此每个顶点的度数都为偶数，因此 <span class="tex-math">T_e</span> 一定存在）。在 <span class="tex-math">T_e</span> 中将所有非宜居行星以及所有已经访问过的宜居行星跳过，即得到了 <span class="tex-math">T_p</span>（这样得到的 <span class="tex-math">T_p</span> 事实上一定是链状的）。由边权的三角不等式，直接跳过一些中间节点一定比沿着 <span class="tex-math">T_e</span> 上的边走更短，因此 <span class="tex-math">T_p</span> 的边权和一定不大于 <span class="tex-math">T_e</span> 的边权和，而 <span class="tex-math">T_e</span> 的边权和为 <span class="tex-math">T_s</span> 边权和的 <span class="tex-math">2</span> 倍，这就证明了引理。</p>
</dd>
</dl>
</div>
