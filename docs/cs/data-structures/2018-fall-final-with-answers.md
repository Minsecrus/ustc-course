---
title: "2018 年秋季学期数据结构及其算法期末试卷（A 卷）及参考解答"
---

# 2018 年秋季学期数据结构及其算法期末试卷（A 卷）及参考解答

<div class="exam-links">

阅读：[试题](/cs/data-structures/2018-fall-final) / [答案](/cs/data-structures/2018-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/data-structures/pdf/2018-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（122 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/data-structures/pdf/2018-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/data-structures/latex/2018-fall-final/2018-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/data-structures/raw/2018-fall-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/data-structures/raw/2018-fall-final-2.pdf) · [🗂️ 原合集](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/data-structures/raw/data-structures-solutions-2017-2018.md)

</div>

## 一、选择题（共 15 分，1–11 每题 1 分，其余 2 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>若长度为 <span class="tex-math">n</span> 的线性表采用顺序存储结构，在其第 <span class="tex-math">i</span> 个位置插入一个新元素的算法的时间复杂度为（）<span class="tex-math">(1\le i\le n+1)</span>。</p>
<p>A. <span class="tex-math">O(0)</span> B. <span class="tex-math">O(1)</span> C. <span class="tex-math">O(n)</span> D. <span class="tex-math">O(n^2)</span></p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设森林 F 中有三棵树，第一、第二、第三棵树的结点个数分别为 M1、M2 和 M3。与森林 F 对应的二叉树根结点的右子树上的结点个数是（）。</p>
<p>A. M1 B. M1+M2 C. M3 D. M2+M3</p>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>将有关二叉树的概念推广到三叉树，则一棵有 244 个结点的完全三叉树的高度（）。</p>
<p>A. 4 B. 5 C. 6 D. 7</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>以下说法中，正确的是（）。</p>
<p>A. 堆是一种完全二叉树<br />
B. 用顺序表来存储大顶堆，表头元素最大，表尾元素最小<br />
C. 堆排序的时间复杂度最高可以达到 <span class="tex-math">O(n^2)</span><br />
D. 堆排序的空间复杂度是 <span class="tex-math">O(\log n)</span></p>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">n</span> 个结点的完全有向图含有边的数目（）。</p>
<p>A. <span class="tex-math">n*n</span> B. <span class="tex-math">n(n+1)</span> C. <span class="tex-math">n/2</span> D. <span class="tex-math">n*(n-1)</span></p>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>下面关于求关键路径的说法不正确的是（）。</p>
<p>A. 求关键路径是以拓扑排序为基础的<br />
B. 一个事件的最早开始时间同以该事件为尾的弧的活动最早开始时间相同<br />
C. 一个事件的最迟开始时间为以该事件为尾的弧的活动最迟开始时间与该活动的持续时间的差<br />
D. 关键活动一定位于关键路径上</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>下列哪一种图的邻接矩阵是对称矩阵？（）。</p>
<p>A. 有向图 B. 无向图 C. AOV 网 D. AOE 网</p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>在用邻接表表示图时，拓扑排序算法时间复杂度为（）。</p>
<p>A. <span class="tex-math">O(n)</span> B. <span class="tex-math">O(n+e)</span> C. <span class="tex-math">O(n^2)</span> D. <span class="tex-math">O(n^3)</span></p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>若串 <code>S = "software"</code>，其子串的数目为（）。</p>
<p>A. 16 B. 26 C. 36 D. 46</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>下列基于排序码比较的排序算法中，（）算法的最坏情况下的时间复杂度不高于 <span class="tex-math">O(n\log n)</span>。</p>
<p>A. 起泡排序 B. 希尔排序 C. 归并排序 D. 快速排序</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>11.</span></dt>
<dd>
<p>以下方法中，平均查找长度与表长无关的方法是（）。</p>
<p>A. 顺序查找 B. 折半查找 C. 哈希查找 D. 二叉平衡树查找</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>12.</span></dt>
<dd>
<p>已知一棵二叉树的前序遍历序列为 ABCDEF，中序遍历序列为 CBAEDF，则后序遍历的结果为（）。</p>
<p>A. CBEFDA B. FEDCBA C. CBEDFA D. 不定</p>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>13.</span></dt>
<dd>
<p>下列序列中，（）是执行第一趟快速排序后得到的序列。</p>
<p>A. <code>[da, ax, eb, de, bb]ff[ha, gc]</code> B. <code>[cd, eb, ax, da]ff[ha, gc, bb]</code><br />
C. <code>[gc, ax, eb, cd, bb]ff[da, ha]</code> D. <code>[ax, bb, cd, da]ff[eb, gc, ha]</code></p>
<p><strong>【解答】</strong> A</p>
</dd>
</dl>
</div>

## 二、填空题（共 15 分，1–5 每题 1 分，其余 2 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><code>S</code> 是一个不带头结点的链栈的栈顶指针，判断栈为空的条件是<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <code>S==NULL</code></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>在希尔、快速、归并、堆、基数排序中，平均时间复杂度为<span class="blank"></span>的排序方法是基数排序。</p>
<p><strong>【解答】</strong> <span class="tex-math">O(d(n+rd))</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设一个无向图有 <span class="tex-math">n</span> 个顶点和 <span class="tex-math">e</span> 条边，则用邻接矩阵存储该无向图的空间复杂度是<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">O(n^2)</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>一棵二叉树有 <span class="tex-math">n</span> 个结点，用普通二叉链表表示时，链表中有<span class="blank"></span>个空指针，用中序线索二叉链表表示时，链表中有<span class="blank"></span>个空指针。</p>
<p><strong>【解答】</strong> <span class="tex-math">n+1</span>；<span class="tex-math">2</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>程序段 <code>i=0; while (i*i&lt;=n) s+=(i++);</code> 的时间复杂度是<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">o(\sqrt{n})</span>（原文如此）</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>一棵度为 4 的树中，如果度为 4 的结点有 2 个，度为 3 的结点有 1 个，没有度为 2 的结点，度为 1 的结点有 5 个，则度为 0 的结点有<span class="blank"></span>个。</p>
<p><strong>【解答】</strong> <span class="tex-math">9</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>一棵完全二叉树有 2018 个结点，则根的右子树有<span class="blank"></span>个结点。</p>
<p><strong>【解答】</strong> <span class="tex-math">994</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>有 10 个顶点的有向图，它不是强连通的，则图中最多有<span class="blank"></span>条边。</p>
<p><strong>【解答】</strong> <span class="tex-math">81</span></p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>如果一棵深度为 5 的二叉树的先序遍历序列与中序遍历序列相同，则该二叉树的结点数为<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">5</span></p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>在关键字序列（13, 35, 57, 79, 91, 123, 234, 345, 456）中二分查找关键字 123 时，进行了<span class="blank"></span>次比较。</p>
<p><strong>【解答】</strong> <span class="tex-math">3</span></p>
</dd>
</dl>
</div>

## 三、应用题（共 50 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设有数组 <code>a[5][4][x]</code>，按行优先次序存储。已知 <code>a[0][0][0]</code> 的地址是 1000，<code>a[1][2][3]</code> 的地址是 1180，<code>a[2][3][4]</code> 的地址是 1324，求：（4+2+3=9 分）</p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>数组 <code>a</code> 的第三维长度 <span class="tex-math">x</span>；</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>每个数组元素的长度；</p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p>如果采用列优先次序存储，给出元素 <code>a[2][3][4]</code> 的地址。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 1)、2) <span class="tex-math tex-display">\begin{cases}4x+2x+3=\dfrac{180}{V}\\[2mm] 8x+3x+4=\dfrac{324}{V}\end{cases}\Rightarrow\begin{cases}x=7\\ V=4\end{cases}</span></p>
<p>3) <span class="tex-math">1000+(20\times4+5\times3+2)\times V=1388</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知关键字序列 (33, 19, 20, 11, 35, 30, 13, 01, 48)，取哈希函数 <span class="tex-math">H(\mathit{key})=\mathit{key}\bmod 11</span>，表长 <span class="tex-math">m=11</span>，试用线性探测法 <span class="tex-math">p(i,k)=i</span> 解决冲突，填写构建后的哈希表，并计算删除关键字 35 以后的关键字查找成功的平均查找长度（3+3=6 分）</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">0</th>
<th style="text-align: center;">1</th>
<th style="text-align: center;">2</th>
<th style="text-align: center;">3</th>
<th style="text-align: center;">4</th>
<th style="text-align: center;">5</th>
<th style="text-align: center;">6</th>
<th style="text-align: center;">7</th>
<th style="text-align: center;">8</th>
<th style="text-align: center;">9</th>
<th style="text-align: center;">10</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
</tbody>
</table>
</div>
<p><strong>【解答】</strong> 哈希表：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">0</th>
<th style="text-align: center;">1</th>
<th style="text-align: center;">2</th>
<th style="text-align: center;">3</th>
<th style="text-align: center;">4</th>
<th style="text-align: center;">5</th>
<th style="text-align: center;">6</th>
<th style="text-align: center;">7</th>
<th style="text-align: center;">8</th>
<th style="text-align: center;">9</th>
<th style="text-align: center;">10</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">33</td>
<td style="text-align: center;">11</td>
<td style="text-align: center;">35</td>
<td style="text-align: center;">13</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">48</td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;">19</td>
<td style="text-align: center;">20</td>
<td style="text-align: center;">30</td>
</tr>
</tbody>
</table>
</div>
<p>删除 35 后查找成功的平均查找长度：<span class="tex-math">\dfrac{1+2+2+4+2+1+1+3}{8}=2</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知一个完全二叉树 T 有 2018 个结点，从根节点开始自上往下自左向右，从 1 开始编号，考虑编号为 2018 的结点 S1，编号为 1013 的结点 S2：（2+3+4=9 分）</p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>求 S1 和 S2 结点共同的最近的祖先结点 S3 的编号是多少？</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>由 S1 到 S3、S2 到 S3 两条路径及经过的结点（含首尾结点）构成的二叉树记作 T1，结点编号作为 data 域，对 T1 进行中序遍历的，写出中序遍历序列；</p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p>将 2）中中序遍历序列依次插入一颗新的空二叉树查找树 T2，在插入过程中使用旋转平衡，保持 T2 是一颗平衡二叉树，画出二叉树 T2 的最终状态</p>
</dd>
</dl>
<p><strong>【解答】</strong> 1) 两条路径如下（箭头由子结点指向父结点，L/R 表示该结点是父结点的左/右孩子），交于 126：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/data-structures/2018-fall-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>2) <code>504,2018,1009,252,126,506,1013,253</code></p>
<p>3) 略</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>AOE 网 G 如题图，求：（3+4+4+3=14 分）</p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>写出从 V1 出发的 DFS 序列，并画出相应的 DFS 生成树；</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>计算每个顶点的最早发生时间和最迟发生时间；</p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p>计算每条边的最早开始时间和最迟开始时间；</p>
</dd>
<dt><span>4)</span></dt>
<dd>
<p>给出 G 的所有关键路径。</p>
</dd>
</dl>
<p>题 1）和题 2）答题要求：当有若干个顶点同时可选时，优先选取序号最小的顶点。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/data-structures/2018-fall-final-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<div class="center">
<table>
<tbody>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: center;">V1</td>
<td style="text-align: center;">V2</td>
<td style="text-align: center;">V3</td>
<td style="text-align: center;">V4</td>
<td style="text-align: center;">V5</td>
<td style="text-align: center;">V6</td>
<td style="text-align: center;">V7</td>
<td style="text-align: center;">V8</td>
</tr>
<tr>
<td style="text-align: right;">顶点最早发生时间 VE</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: right;">顶点最迟发生时间 VL</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
</tbody>
</table>
<table>
<tbody>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: center;"><span class="tex-math">a_1</span></td>
<td style="text-align: center;"><span class="tex-math">a_2</span></td>
<td style="text-align: center;"><span class="tex-math">a_3</span></td>
<td style="text-align: center;"><span class="tex-math">a_4</span></td>
<td style="text-align: center;"><span class="tex-math">a_5</span></td>
<td style="text-align: center;"><span class="tex-math">a_6</span></td>
<td style="text-align: center;"><span class="tex-math">a_7</span></td>
<td style="text-align: center;"><span class="tex-math">a_8</span></td>
<td style="text-align: center;"><span class="tex-math">a_9</span></td>
<td style="text-align: center;"><span class="tex-math">a_{10}</span></td>
<td style="text-align: center;"><span class="tex-math">a_{11}</span></td>
<td style="text-align: center;"><span class="tex-math">a_{12}</span></td>
<td style="text-align: center;"><span class="tex-math">a_{13}</span></td>
<td style="text-align: center;"><span class="tex-math">a_{14}</span></td>
</tr>
<tr>
<td style="text-align: right;">活动最早开始时间 <span class="tex-math">e(i)</span></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: right;">活动最迟开始时间 <span class="tex-math">l(i)</span></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
</tbody>
</table>
</div>
<p><strong>【解答】</strong> 1) DFS 生成树：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/data-structures/2018-fall-final-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
<p>2)</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: left;"></th>
<th style="text-align: center;">V1</th>
<th style="text-align: center;">V2</th>
<th style="text-align: center;">V3</th>
<th style="text-align: center;">V4</th>
<th style="text-align: center;">V5</th>
<th style="text-align: center;">V6</th>
<th style="text-align: center;">V7</th>
<th style="text-align: center;">V8</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">最早开始时间</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">6</td>
<td style="text-align: center;">14</td>
<td style="text-align: center;">9</td>
<td style="text-align: center;">29</td>
<td style="text-align: center;">25</td>
<td style="text-align: center;">18</td>
<td style="text-align: center;">20</td>
</tr>
<tr>
<td style="text-align: left;">最晚开始时间</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">6</td>
<td style="text-align: center;">14</td>
<td style="text-align: center;">10</td>
<td style="text-align: center;">29</td>
<td style="text-align: center;">25</td>
<td style="text-align: center;">18</td>
<td style="text-align: center;">20</td>
</tr>
</tbody>
</table>
</div>
<p>3)</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: left;"></th>
<th style="text-align: center;"><span class="tex-math">a_1</span></th>
<th style="text-align: center;"><span class="tex-math">a_2</span></th>
<th style="text-align: center;"><span class="tex-math">a_3</span></th>
<th style="text-align: center;"><span class="tex-math">a_4</span></th>
<th style="text-align: center;"><span class="tex-math">a_5</span></th>
<th style="text-align: center;"><span class="tex-math">a_6</span></th>
<th style="text-align: center;"><span class="tex-math">a_7</span></th>
<th style="text-align: center;"><span class="tex-math">a_8</span></th>
<th style="text-align: center;"><span class="tex-math">a_9</span></th>
<th style="text-align: center;"><span class="tex-math">a_{10}</span></th>
<th style="text-align: center;"><span class="tex-math">a_{11}</span></th>
<th style="text-align: center;"><span class="tex-math">a_{12}</span></th>
<th style="text-align: center;"><span class="tex-math">a_{13}</span></th>
<th style="text-align: center;"><span class="tex-math">a_{14}</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">最早开始时间</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">6</td>
<td style="text-align: center;">6</td>
<td style="text-align: center;">9</td>
<td style="text-align: center;">9</td>
<td style="text-align: center;">14</td>
<td style="text-align: center;">14</td>
<td style="text-align: center;">6</td>
<td style="text-align: center;">18</td>
<td style="text-align: center;">20</td>
<td style="text-align: center;">18</td>
<td style="text-align: center;">18</td>
<td style="text-align: center;">25</td>
</tr>
<tr>
<td style="text-align: left;">最晚开始时间</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">5</td>
<td style="text-align: center;">7</td>
<td style="text-align: center;">6</td>
<td style="text-align: center;">10</td>
<td style="text-align: center;">13</td>
<td style="text-align: center;">15</td>
<td style="text-align: center;">14</td>
<td style="text-align: center;">6</td>
<td style="text-align: center;">18</td>
<td style="text-align: center;">20</td>
<td style="text-align: center;">18</td>
<td style="text-align: center;">20</td>
<td style="text-align: center;">25</td>
</tr>
</tbody>
</table>
</div>
<p>4) <code>V1-V2-V7-V8-V6-V5</code>；<code>V1-V2-V7-V6-V5</code>；<code>V1-V2-V3-V7-V8-V6-V5</code>；<code>V1-V2-V3-V7-V6-V5</code></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>数组 A 中存放了 12 个关键字，对 A 按升序进行堆排序，求：（6 分）</p>
<div class="center">
<table>
<tbody>
<tr>
<td style="text-align: center;">A</td>
<td style="text-align: center;">38</td>
<td style="text-align: center;">23</td>
<td style="text-align: center;">31</td>
<td style="text-align: center;">41</td>
<td style="text-align: center;">17</td>
<td style="text-align: center;">40</td>
<td style="text-align: center;">25</td>
<td style="text-align: center;">53</td>
<td style="text-align: center;">47</td>
<td style="text-align: center;">35</td>
<td style="text-align: center;">27</td>
<td style="text-align: center;">56</td>
</tr>
<tr>
<td style="text-align: center;"></td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">2</td>
<td style="text-align: center;">3</td>
<td style="text-align: center;">4</td>
<td style="text-align: center;">5</td>
<td style="text-align: center;">6</td>
<td style="text-align: center;">7</td>
<td style="text-align: center;">8</td>
<td style="text-align: center;">9</td>
<td style="text-align: center;">10</td>
<td style="text-align: center;">11</td>
</tr>
</tbody>
</table>
</div>
<p>1）用筛选算法将 A 建成大顶堆，写出 A 的数据状态。</p>
<div class="center">
<table>
<tbody>
<tr>
<td style="text-align: center;">A</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: center;"></td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">2</td>
<td style="text-align: center;">3</td>
<td style="text-align: center;">4</td>
<td style="text-align: center;">5</td>
<td style="text-align: center;">6</td>
<td style="text-align: center;">7</td>
<td style="text-align: center;">8</td>
<td style="text-align: center;">9</td>
<td style="text-align: center;">10</td>
<td style="text-align: center;">11</td>
</tr>
</tbody>
</table>
</div>
<p>2）现将 A 中堆顶元素排序到位，并将其他元素调整成大顶堆，写出 A 的数据状态。</p>
<div class="center">
<table>
<tbody>
<tr>
<td style="text-align: center;">A</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: center;"></td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">2</td>
<td style="text-align: center;">3</td>
<td style="text-align: center;">4</td>
<td style="text-align: center;">5</td>
<td style="text-align: center;">6</td>
<td style="text-align: center;">7</td>
<td style="text-align: center;">8</td>
<td style="text-align: center;">9</td>
<td style="text-align: center;">10</td>
<td style="text-align: center;">11</td>
</tr>
</tbody>
</table>
</div>
<p><strong>【解答】</strong> 1)</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">56</th>
<th style="text-align: center;">53</th>
<th style="text-align: center;">40</th>
<th style="text-align: center;">47</th>
<th style="text-align: center;">35</th>
<th style="text-align: center;">38</th>
<th style="text-align: center;">25</th>
<th style="text-align: center;">41</th>
<th style="text-align: center;">23</th>
<th style="text-align: center;">17</th>
<th style="text-align: center;">27</th>
<th style="text-align: center;">31</th>
</tr>
</thead>
<tbody>
</tbody>
</table>
</div>
<p>2)</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">53</th>
<th style="text-align: center;">47</th>
<th style="text-align: center;">40</th>
<th style="text-align: center;">41</th>
<th style="text-align: center;">35</th>
<th style="text-align: center;">38</th>
<th style="text-align: center;">25</th>
<th style="text-align: center;">31</th>
<th style="text-align: center;">23</th>
<th style="text-align: center;">17</th>
<th style="text-align: center;">27</th>
<th style="text-align: center;">56</th>
</tr>
</thead>
<tbody>
</tbody>
</table>
</div>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>读下列一段代码，写出实参调用 <code>func(list,0,4)</code> 的输出结果。（6 分）</p>
<pre><code>int list[4]={1,2,3,4};
void Swap(int &amp;a,int &amp;b){int t=a;a=b;b=t;}
void func (int a[],int k,int n){
   int i,state;
   if (k == n-1)  {
      state=0;
      for(i=0;i&lt;n;i++)
         if(a[i]%2!=(i+1)%2){state=1;break;};
      if(!state){
         for(i=0;i&lt;n;i++) printf(&quot;%d&quot;,list[i]);
         printf(&quot;\n&quot;);
      };
      return;
   }
   for(i=k;i&lt;n;i++)  {
      Swap(a[k],a[i]);
      func(a,k+1,n);
      Swap(a[k],a[i]);
   }
}</code></pre>
<p><strong>【解答】</strong> </p>
<pre><code>1234
1432
3214
3412</code></pre>
</dd>
</dl>
</div>

## 四、算法设计（共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>现有一个带有头结点的单链表，该链表的头结点指针为 <code>pHead</code>（每个结点两个分量：<code>val</code> 值和 <code>next</code> 指针），编写一个函数完成以下任务：（3+7=10 分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>编写一个函数 <code>GetMinVal(NODE *pHead, int &amp;minx)</code>，获取该链表当前最小值，放到 <code>minx</code> 中；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>编写一个链表排序函数 <code>SortLinkedList(NODE *pHead)</code>，使用选择法完成链表内容的排序。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<pre><code>void GetMinVal(NODE* pHead,int&amp; minx){
    return minx=pHead-&gt;next?min(minx,min(GetMinVal(pHead-&gt;next),pHead-&gt;next-&gt;val)):pHead-&gt;val;
}</code></pre>
<p>（参考答案代码原文如此：<code>void</code> 函数带返回值，递归调用缺少参数。）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<pre><code>void SortLinkedList(NODE* pHead){
    for(NODE* i=pHead-&gt;next,k;i;i=i-&gt;next){
        k=i;
        for(NODE* j=i-&gt;next;j;j=j-&gt;next)
            if(j-&gt;val&lt;k-&gt;val)j=k;
        if(i!=k)swap(i-&gt;val,k-&gt;val);
    }
}</code></pre>
<p>（参考答案代码原文如此：<code>k</code> 应声明为 <code>NODE*</code>，<code>j=k</code> 应为 <code>k=j</code>。）</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>现有一个二叉树根结点指针 <code>pBTree</code>，编程完成以下任务：（4+6=10 分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>判断该二叉树是否为一个二叉检索树</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>计算该二叉检索树查找成功的平均查找长度。（提示：每个结点层次值之和除以结点总数）。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<pre><code>bool Check(const node* pBTree){
    if(!pBTree)return 1;
    if(pBTree-&gt;lChild&amp;&amp;pBTree-&gt;lChild-&gt;val&gt;pBTree-&gt;val)return 0;
    if(pBTree-&gt;rChild&amp;&amp;pBTree-&gt;rChild-&gt;val&lt;pBTree-&gt;val)return 0;
    return Check(pBTree-&gt;lChild)&amp;&amp;Check(pBTree-&gt;rChild);
}</code></pre>
</dd>
<dt><span>(2)</span></dt>
<dd>
<pre><code>void Calc(const node* p,int&amp; nodeNum,int&amp; sum,int dep=1){
    if(!p)return;
    sum+=dep++;
    nodeNum++;
    Check(p-&gt;lChild,nodeNum,sum,dep);
    Check(p-&gt;rChild,nodeNum,sum,dep);
}
double ASL(const node* p){
    if(!p)return 0;
    int nodeNum=0,sum=0;
    Calc(p,nodeNum,sum);
    return (double)sum/nodeNum;
}</code></pre>
<p>（参考答案代码原文如此：<code>Calc</code> 中的两处递归调用写成了 <code>Check</code>。）</p>
</dd>
</dl>
</dd>
</dl>
</div>
