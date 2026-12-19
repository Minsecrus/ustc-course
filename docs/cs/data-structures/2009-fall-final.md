---
title: "2009 年秋季学期数据结构及其算法期末试卷"
---

# 2009 年秋季学期数据结构及其算法期末试卷

<div class="exam-links">

[下载 PDF（108 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/data-structures/pdf/2009-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/data-structures/latex/2009-fall-final/2009-fall-final.tex)

</div>

## 一、判断题（每题 1 分，共 10 分）

<div class="exam-body" v-pre>
<p><span class="exam-note">（注：原卷本大题题号从 19 起编，照录。）</span></p>
<dl class="exam-list">
<dt><span>19.</span></dt>
<dd>
<p>采用顺序存储结构表示的线性表可以随机地访问任一个数据元素。 （）</p>
</dd>
<dt><span>20.</span></dt>
<dd>
<p>栈和队列都是限制存取位置的线性结构。 （）</p>
</dd>
<dt><span>21.</span></dt>
<dd>
<p>不管原始数据的初始排列状态如何，快速排序都是速度最快的一种排序方法。 （）</p>
</dd>
<dt><span>22.</span></dt>
<dd>
<p>若输入序列为 1,2,3,4,5,6，则通过一个栈可以输出序列 1,3,2,5,6,4。 （）</p>
</dd>
<dt><span>23.</span></dt>
<dd>
<p>当要求时间复杂度为 <span class="tex-math">O(n\log_2 n)</span> 的稳定排序算法时，可以采用堆排序或归并排序。 （）</p>
</dd>
<dt><span>24.</span></dt>
<dd>
<p>在二叉树的先序序列中，若结点 A 在结点 B 之前，则结点 A 一定是结点 B 的祖先。 （）</p>
</dd>
<dt><span>25.</span></dt>
<dd>
<p>如果一个完全二叉树的按层次遍历序列是大顶堆（最大堆），则在该二叉树中每个结点的值均 <span class="tex-math">\ge</span> 其所有子孙的值。 （）</p>
</dd>
<dt><span>26.</span></dt>
<dd>
<p>图 G 有 <span class="tex-math">n</span> 个顶点和 <span class="tex-math">e</span> 条边。用邻接矩阵表示法存储图 G 时，存储空间的大小只取决于 <span class="tex-math">n</span>，与 <span class="tex-math">e</span> 无关。 （）</p>
</dd>
<dt><span>27.</span></dt>
<dd>
<p>散列表的基本思想是用记录的关键码的值来确定记录的存储地址。 （）</p>
</dd>
<dt><span>28.</span></dt>
<dd>
<p>哈希表的存储空间越大，查找效率越高。 （）</p>
</dd>
</dl>
</div>

## 二、选择和填空（1–6 题每题 1 分，7–10 题每题 2 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设有一个带头结点的非空双向循环链表，指针域 prior 指向结点的直接前驱，指针域 next 指向直接后继。设指针 P 指向链表中的一个结点，指针 Q 指向一个待插入的新结点，能正确将 *Q 插入到 *P 之前的语句是（）。</p>
<pre><code>A. Q-&gt;prior=P-&gt;prior;  Q-&gt;next=P;  P-&gt;prior=Q;  P-&gt;prior-&gt;next=Q;
B. P-&gt;prior=Q;  Q-&gt;next=P;  P-&gt;prior-&gt;next=Q;  Q-&gt;prior=P;
C. Q-&gt;prior=P-&gt;prior;  Q-&gt;prior-&gt;next=Q;  P-&gt;prior=Q;  Q-&gt;next=P;</code></pre>
<p>D. 前三者都不正确</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>对由 <span class="tex-math">n\,(n&gt;0)</span> 个不同字符组成的电文采用二进制 Huffman 编码，每个字符编码的长度最长可达到（）个二进制位。</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A. <span class="tex-math">n-1</span></td>
<td style="text-align: left;">B. <span class="tex-math">n/2</span></td>
<td style="text-align: left;">C. <span class="tex-math">n+1</span></td>
<td style="text-align: left;">D. <span class="tex-math">n</span></td>
</tr>
</tbody>
</table>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>若串 S1=“ABCDEFG”，S2=“123”，则执行以下操作的结果是（）。</p>
<pre><code>concat(replace(S1.substring(S1.index(S1, &#39;E&#39;, 1, 3), S2, &quot;XY&quot;)</code></pre>
<table>
<tbody>
<tr>
<td style="text-align: left;">A. ABCD123XY</td>
<td style="text-align: left;">B. XYABC123G</td>
<td style="text-align: left;">C. ABC123GXY</td>
<td style="text-align: left;">D. ABCXY123</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>下列算法中经一趟排序未必能选出一个元素放在其最终位置的是（）。</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A. 选择</td>
<td style="text-align: left;">B. 起泡</td>
<td style="text-align: left;">C. 堆</td>
<td style="text-align: left;">D. 归并</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>以数组 A[0..m-1] 实现的循环队列中，其头尾指针分别为 front 和 rear，队列中最多存放 <span class="tex-math">m-1</span> 个元素，则队列中的元素个数为（）。</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A. (rear-front+m)%m</td>
<td style="text-align: left;">B. rear-front+1</td>
<td style="text-align: left;">C. (front-rear+m)%m</td>
<td style="text-align: left;">D. (rear-front)%m</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>对稀疏矩阵进行压缩存储的目的是（）。</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A. 便于运算</td>
<td style="text-align: left;">B. 便于输入和输出</td>
</tr>
<tr>
<td style="text-align: left;">C. 节省存储空间</td>
<td style="text-align: left;">D. 降低运算的时间复杂度</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>如果二叉排序树上包含了关键字值分别为 (16, 28, 40, 37, 19, 30) 等多个结点，则下列序列中（）不可能是在二叉排序树上查找关键字值等于 37 的结点而得到的比较序列。</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A. 16, 40, 28, 37</td>
<td style="text-align: left;">B. 19, 28, 40, 37</td>
<td style="text-align: left;">C. 40, 30, 28, 37</td>
<td style="text-align: left;">D. 40, 16, 30, 37</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>若以 (2, 3, 6, 7, 10) 作为叶子结点的权值构造 Huffman 树，则其带权路径长度是（）。</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>已知函数如下：<code>int f(int x){return ((x!=0)?x*f(x-1):2);}</code>。则 f(f(1)) 的返回值是<span class="blank"></span>。</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>对有 890 个结点的完全二叉树 T 按自上而下、自左而右的次序编号，树根的编号为 1，111 号结点位于 T 的第<span class="blank"></span>层，是 T<span class="blank"></span>子树上的结点；以 111 号结点为根的子树上有<span class="blank"></span>个结点；中序遍历以 111 号结点为根的子树时，最后被访问的结点的编号是<span class="blank"></span>。</p>
</dd>
</dl>
</div>

## 三、应用题（共 5 题，50 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>利用 Prim 算法和 Kruskal 算法，分别求出下图的最小生成树，把生成过程在右侧图中表示出来（画出生成树的边，并标出边生成的先后顺序 1、2、3……）。（10分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/data-structures/2009-fall-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知如下 AOE 图（图中权值为天数），请回答以下问题：（12分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>列表给出每项活动 <span class="tex-math">a_i</span> 的最早开始时间 <span class="tex-math">e(a_i)</span> 和最迟开始时间 <span class="tex-math">l(a_i)</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>完成此项工程至少需要多少时间；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>哪些活动是关键活动；</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>是否存在某项活动，当其提高速度后，可以缩短整个工程的工期。</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/data-structures/2009-fall-final-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>依次读入给定的整数序列 {7, 16, 4, 8, 20, 9, 6}，完成下列操作：（10分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>构造一棵二叉排序树，计算在等概率情况下该二叉排序树的平均查找长度 ASL；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若变更序列中元素的排列，可构造出平均查找长度达到最小的二叉排序树，列出满足上述要求的序列中的第一个元素。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>现有一有向图如下图所示，求从顶点 V1 到顶点 V4 顶点最短路径及其长度，要求给出求解过程。（10分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/data-structures/2009-fall-final-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>以二叉链表作为二叉树的存储结构，阅读算法 f5，并回答问题：（8分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设二叉树 T 如图所示，写出执行 f5(T) 的返回值；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>简述算法 f5 的功能。</p>
</dd>
</dl>
<div class="minipage">
<pre><code>int f5(BiTree* T){
    int m, n;
    if (!T)return 0;
    else {
        m = f5(T-&gt;lchild);
        n = f5(T-&gt;rchild);
        if (m &gt; n)return m + 1;
        else return n + 1;
    }
}</code></pre>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/data-structures/2009-fall-final-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</div>

## 四、算法设计（共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设一棵二叉树以二叉链表为存储结构，结点结构为 (lchild, data, rchild)，设计一个算法求二叉树中层次数为 L 的结点数。（9分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知不带头结点的单链表 L，链表中结点结构为 (data, next)，其中 data 为数据域，next 为指针域。请编写一算法，将该链表按结点数据域值的大小重新链接。要求处理过程中不得开辟任何结点空间。（11分）</p>
</dd>
</dl>
</div>
