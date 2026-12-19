---
title: "2023 年秋季学期算法基础期末样卷"
---

# 2023 年秋季学期算法基础期末样卷

<div class="exam-links">

**试题** / [答案](/cs/algorithms/2023-fall-sample-final-answers) / [试题+答案](/cs/algorithms/2023-fall-sample-final-with-answers) · [下载 PDF（129 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/algorithms/pdf/2023-fall-sample-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/algorithms/latex/2023-fall-sample-final/2023-fall-sample-final.tex)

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
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>(T,F)</strong> 红黑树是高度平衡的二叉树，其左右子树的高度差不超过 <span class="tex-math">2</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>(T,F)</strong> 任意给定一个带权图 <span class="tex-math">G</span>，无论其权重如何，其最小生成树是唯一的。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>(T,F)</strong> 最坏情况下，基于二叉堆的堆排序的时间复杂度为 <span class="tex-math">O(n^2)</span>，其中 <span class="tex-math">n</span> 是输入规模。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>(T,F)</strong> 在 Johnson 最短路径算法中，任意两点间的最短路径权重在重新赋权前后均不变。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><strong>(T,F)</strong> 有且仅有两个字符串 <span class="tex-math">t\in\{0,1\}^\star</span> 满足：各位置上的前缀函数值依次为 <span class="tex-math">0,1,2,3,2,1,0</span>。</p>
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
</dd>
<dt><span>2.</span></dt>
<dd>
<p>候鸟越冬时自北向南迁徙（假设迁徙路径为直线，长度为 <span class="tex-math">n</span> 公里），因路途遥远，需要在途中的树林进行休息（每次休息半天），以摄食补充体力。假设每两次休息间，候鸟至多能飞行 <span class="tex-math">y</span> 公里（匀速飞行）。出发时，候鸟已经经过了充分休整。</p>
<p>(a) 现已知路途中树林位置分布（共 <span class="tex-math">k</span> 座树林，从近到远分别距离迁徙路径起点 <span class="tex-math">l_i</span>（<span class="tex-math">1\le i\le k</span>）公里），请设计候鸟的休息策略，以尽早完成迁徙；你的策略应当具有线性最坏时间复杂度。</p>
<p>(b) 请证明 (a) 中给出的休息策略的最优性。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>请看下面的流网络图，根据 <span class="smallcaps">Ford-Fulkerson</span> 方法求解该图从 <span class="tex-math">s</span> 到 <span class="tex-math">t</span> 的最大流（画出残存网络和网络流图，标明增广路径）。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2023-fall-sample-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>(a) 用自己的话简要描述你对 NP 问题、NPC 问题、NP-hard 问题的理解。</p>
<p>(b) 判断以下命题正误并简要说明理由：若 <span class="tex-math">L_1,L_2</span> 满足 <span class="tex-math">L_1\le_p L_2</span> 且 <span class="tex-math">L_2\le_p L_1</span>，则 <span class="tex-math">L_1,L_2</span> 要么都是 NP-hard 问题，要么都不是 NP-hard 问题。</p>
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
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>叠叠乐</strong></p>
<p>(a) 在一次图书漂流活动中，小明需要将收集到的旧书叠起来以充分利用存储室的空间。为了保证叠起来的书保持稳定，要求上层书的尺寸（长宽分别为 <span class="tex-math">p\times q</span>）必须严格小于下层书的尺寸（长宽分别为 <span class="tex-math">r\times s</span>），即 <span class="tex-math">p&lt;r</span> 且 <span class="tex-math">q&lt;s</span>。此外，为了便于统计书名和书的数量，所有书的书脊必须朝向同一面（即书的长宽不能调换）。现在已知有 <span class="tex-math">n</span> 本旧书，它们的长宽分别为 <span class="tex-math">a_i\times b_i</span>（<span class="tex-math">1\le i\le n</span>，<span class="tex-math">a_i&gt;b_i</span>），试设计最坏时间复杂度尽可能优的算法求这些书最多可能叠多少层。</p>
<p>(b) 积木同样可以堆叠。不过，积木的尺寸有三个维度，分别是长、宽、高。每块积木都能够以任意方向进行堆叠（即可以选择任意一面作为底面，底面的长宽也可以调换）。为了保持稳定，要求上层积木的底面（尺寸为 <span class="tex-math">p\times q</span>）必须严格小于下层积木的顶面（尺寸为 <span class="tex-math">r\times s</span>），即 <span class="tex-math">p&lt;r</span> 且 <span class="tex-math">q&lt;s</span>，或 <span class="tex-math">p&lt;s</span> 且 <span class="tex-math">q&lt;r</span>。现在已知有 <span class="tex-math">n</span> 种尺寸各异的积木（尺寸为 <span class="tex-math">a_i\times b_i\times c_i</span>（<span class="tex-math">1\le i\le n</span>）），每种尺寸的积木至少有三块，试设计最坏时间复杂度为 <span class="tex-math">O(n^2)</span> 的算法求这些积木最多可能叠多高。</p>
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
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>虫洞</strong></p>
<p>公元 2233 年，人类发明了虫洞科技，小花作为首席算法顾问参与了银河系虫洞线路的规划设计。每个虫洞都是双向的，且可以建造在任意两颗行星之间。通过前期调研，小花已经获知了各行星对之间虫洞建造代价的具体数值，不仅如此，她还发现这些建造代价满足非负性与三角不等式，后者意味着：对于星球 <span class="tex-math">u,v,w</span>，在 <span class="tex-math">u,v</span> 和 <span class="tex-math">v,w</span> 之间各建造一个虫洞的代价一定不小于直接在 <span class="tex-math">u,w</span> 之间建造虫洞的代价。</p>
<p>行星分为两类，一类为宜居行星，一类为非宜居行星。小花希望组建一张至少包含了所有宜居行星的超光速星际交通网络，使得网络内任意两颗行星都能通过一条虫洞路径相连。请你帮助小花设计一个多项式时间 2-近似确定性算法，以最小化总建造代价。</p>
<p>算法设计、近似比证明占比分别为 4 分、6 分。</p>
</dd>
</dl>
</div>
