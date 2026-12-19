---
title: "2005 年秋季学期数据结构期末试卷及参考解答"
---

# 2005 年秋季学期数据结构期末试卷及参考解答

<div class="exam-links">

[试题](/cs/data-structures/2005-fall-final) / [答案](/cs/data-structures/2005-fall-final-answers) / **试题+答案** · [下载 PDF（113 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/data-structures/pdf/2005-fall-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/data-structures/latex/2005-fall-final/2005-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<p><span class="exam-note">（注：原卷标注日期为 2005.11.25；本卷所附解答均为原卷上的学生手写作答与批注，未经核对，仅供参考。原卷所附扫描页不完整：填空题第 4 题后半与第 5 题、算法设计第 3 题缺失，应用题所引图 (a)、图 (b) 及第 5、8 题的图亦未见于原卷。）</span></p>
</div>

## 一、选择题（每个空只有一个正确答案）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>数据结构一般包括三个方面的内容（）。</p>
<dl class="exam-list">
<dt><span>A.</span></dt>
<dd>
<p>操作对象、逻辑存储和数据映象</p>
</dd>
<dt><span>B.</span></dt>
<dd>
<p>逻辑结构、存储结构和数据运算</p>
</dd>
<dt><span>C.</span></dt>
<dd>
<p>顺序结构、链式结构和索引结构</p>
</dd>
<dt><span>D.</span></dt>
<dd>
<p>算法、算法分析和算法描述</p>
</dd>
</dl>
<p><strong>【解答】</strong> （手写）B</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>在数据结构中，从逻辑上可以把数据结构分为（）。</p>
<dl class="exam-list">
<dt><span>A.</span></dt>
<dd>
<p>动态结构和静态结构</p>
</dd>
<dt><span>B.</span></dt>
<dd>
<p>紧凑结构和非紧凑结构</p>
</dd>
<dt><span>C.</span></dt>
<dd>
<p>线性结构和非线性结构</p>
</dd>
<dt><span>D.</span></dt>
<dd>
<p>内部结构和外部结构</p>
</dd>
</dl>
<p><strong>【解答】</strong> （手写）C。页边批注：线性：线性表、栈、队列；非线性：图、树。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>在有 <span class="tex-math">n</span> 个结点的完全二叉树中，编号最大的分支结点的编号是（）。</p>
<dl class="exam-list">
<dt><span>A.</span></dt>
<dd>
<p><span class="tex-math">\lfloor n/2\rfloor</span></p>
</dd>
<dt><span>B.</span></dt>
<dd>
<p><span class="tex-math">\lceil n/2\rceil</span></p>
</dd>
<dt><span>C.</span></dt>
<dd>
<p><span class="tex-math">\lfloor n/2\rfloor+1</span></p>
</dd>
<dt><span>D.</span></dt>
<dd>
<p><span class="tex-math">\lceil n/2\rceil+1</span></p>
</dd>
</dl>
<p><strong>【解答】</strong> （手写）A。页边批注：用特值法，即找最后一个结点的父结点。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>线性表若采用链式存储结构存储时，要求内存中可用存储单元（）。</p>
<dl class="exam-list">
<dt><span>A.</span></dt>
<dd>
<p>不一定连续的</p>
</dd>
<dt><span>B.</span></dt>
<dd>
<p>部分地址必须是连续的</p>
</dd>
<dt><span>C.</span></dt>
<dd>
<p>必须是连续的</p>
</dd>
<dt><span>D.</span></dt>
<dd>
<p>一定是不连续的</p>
</dd>
</dl>
<p><strong>【解答】</strong> （手写）A</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>一个栈的入栈序列是 1，2，3，4，则栈的不可能的输出序列是（）。</p>
<dl class="exam-list">
<dt><span>A.</span></dt>
<dd>
<p>1，2，4，3</p>
</dd>
<dt><span>B.</span></dt>
<dd>
<p>2，1，3，4</p>
</dd>
<dt><span>C.</span></dt>
<dd>
<p>1，4，3，2</p>
</dd>
<dt><span>D.</span></dt>
<dd>
<p>4，3，1，2</p>
</dd>
</dl>
<p><strong>【解答】</strong> （手写）D</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>采用邻接表存储的图的深度优先搜索遍历算法类似于二叉树的（）。</p>
<dl class="exam-list">
<dt><span>A.</span></dt>
<dd>
<p>按层遍历</p>
</dd>
<dt><span>B.</span></dt>
<dd>
<p>前序遍历</p>
</dd>
<dt><span>C.</span></dt>
<dd>
<p>中序遍历</p>
</dd>
<dt><span>D.</span></dt>
<dd>
<p>后序遍历</p>
</dd>
</dl>
<p><strong>【解答】</strong> （手写）B。（A 旁批注“广度优先”。）</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>若构造一棵具有 <span class="tex-math">n</span> 个结点的二叉排序树，最坏情况下，其深度不会超过（）。</p>
<dl class="exam-list">
<dt><span>A.</span></dt>
<dd>
<p><span class="tex-math">n/2</span></p>
</dd>
<dt><span>B.</span></dt>
<dd>
<p><span class="tex-math">n</span></p>
</dd>
<dt><span>C.</span></dt>
<dd>
<p><span class="tex-math">(n+1)/2</span></p>
</dd>
<dt><span>D.</span></dt>
<dd>
<p><span class="tex-math">n+1</span></p>
</dd>
</dl>
<p><strong>【解答】</strong> （手写）B。页边批注：有序时插入，即退化为单支树；随机输入时平衡（p227）。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>带头结点的单链表 head 为空的判定条件是（）。</p>
<dl class="exam-list">
<dt><span>A.</span></dt>
<dd>
<p><code>head==NULL</code></p>
</dd>
<dt><span>B.</span></dt>
<dd>
<p><code>head-&gt;next==NULL</code></p>
</dd>
<dt><span>C.</span></dt>
<dd>
<p><code>head-&gt;next==head</code></p>
</dd>
<dt><span>D.</span></dt>
<dd>
<p><code>head!=NULL</code></p>
</dd>
</dl>
<p><strong>【解答】</strong> （手写）B</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>在一个单链表中，若 <code>*p</code> 结点不是终端结点，在 <code>*p</code> 之后插入 <code>*s</code> 结点，则执行（）。</p>
<dl class="exam-list">
<dt><span>A.</span></dt>
<dd>
<p><code>s-&gt;next=p; p-&gt;next=s;</code></p>
</dd>
<dt><span>B.</span></dt>
<dd>
<p><code>s-&gt;next=p-&gt;next; p-&gt;next=s;</code></p>
</dd>
<dt><span>C.</span></dt>
<dd>
<p><code>s-&gt;next=p-&gt;next; p=s;</code></p>
</dd>
<dt><span>D.</span></dt>
<dd>
<p><code>p-&gt;next=s; s-&gt;next=p;</code></p>
</dd>
</dl>
<p><strong>【解答】</strong> （手写）B</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>设数组 data[m] 作为循环队列 SQ 的存储空间，front 为队头指针，rear 为队尾指针，则执行出队操作后其头指针 front 值为（）。</p>
<dl class="exam-list">
<dt><span>A.</span></dt>
<dd>
<p><code>front=(front+1)%m</code></p>
</dd>
<dt><span>B.</span></dt>
<dd>
<p><code>front=(front+1)%(m-1)</code></p>
</dd>
<dt><span>C.</span></dt>
<dd>
<p><code>front=(front-1)%m</code></p>
</dd>
<dt><span>D.</span></dt>
<dd>
<p><code>front=front+1</code></p>
</dd>
</dl>
<p><strong>【解答】</strong> （手写）A</p>
</dd>
</dl>
</div>

## 二、填空题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>一个 <span class="tex-math">n\times n</span> 的下三角矩阵 A 中的元素 <span class="tex-math">a_{ij}\ (i\geq j,\ 1\leq i,j\leq n)</span> 按行存于一个一维数组 <span class="tex-math">B[1..n(n+1)/2]</span> 中，对其中的任一元素 <span class="tex-math">a_{ij}</span>，若在 B 中的位置为 <span class="tex-math">k</span>，则 <span class="tex-math">k=</span><span class="blank"></span>。</p>
<p><strong>【解答】</strong> （手写）<span class="tex-math">\dfrac{i(i-1)}{2}+j</span>（旁有推导 <span class="tex-math">(1+\cdots+(i-1))+j</span>）。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>一棵哈夫曼树有 19 个结点，则其叶子结点的个数是<span class="blank"></span>。</p>
<p><strong>【解答】</strong> （手写）10（旁注 <span class="tex-math">2n-1=19</span>）。</p>
<p><span class="exam-note">（注：原卷此题编号即为 8，排在第 1、2 题之间。）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>将两个长度分别为 <span class="tex-math">m</span> 和 <span class="tex-math">n\ (m&gt;n)</span> 的排好序的表归并成一个排好序的表，至少要进行<span class="blank"></span>次键值比较。</p>
<p><strong>【解答】</strong> （手写）<span class="tex-math">n</span>（旁注 <span class="tex-math">\min\{m,n\}=n</span>）。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设二维数组 <code>M: array[-1..4, 0..3] of integer</code>，每个元素（整数）占 2 个存储单元，元素按行的顺序存储，数组的起始地址为 200，元素 M[2,1] 的地址是<span class="blank"></span>。</p>
<p><strong>【解答】</strong> （手写）<span class="tex-math">200+[3\times4+1]\times2=226</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>线性表 <span class="tex-math">L=(a_1,a_2,\dots,a_n)</span> 采用顺序存储，假定在不同的 <span class="tex-math">n+1</span> 个位置上插入的概率<span class="exam-illegible">[原卷字迹不清：原卷此页到此为止，后文缺失]</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>有一个有序表为 [1, 3, 9, 12, 32, 41, 45, 62, 75, 77, 82, 95, 100]，当二分查找值为 82 的结点时，<span class="blank"></span>次比较后查找成功。</p>
<p><strong>【解答】</strong> （手写）4</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>在一个无向图的邻接表中，若表结点的个数是 <span class="tex-math">m</span>，则图中边的条数是<span class="blank"></span>条。</p>
<p><strong>【解答】</strong> （手写）<span class="tex-math">\dfrac{m}{2}</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>设一个闭散列表的容量为 <span class="tex-math">m</span>，用线性探测法解决冲突，要插入一个键值，若插入成功，至多要进行<span class="blank"></span>次比较。</p>
<p><strong>【解答】</strong> （手写）<span class="tex-math">m</span></p>
</dd>
</dl>
</div>

## 三、应用题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>已知一棵二叉树如图 (a) 所示，分别写出遍历该树的前、中、后序遍历序列。</p>
<p><strong>【解答】</strong> （手写）前序：ABDEGCFH；中序：DBGEACHF；后序：DGEBHFCA。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>对于一个栈，给出输入项 1，2，3。如果输入（入栈）顺序为：1、2、3，试给出全部可能的输出（出栈）序列。</p>
<p><strong>【解答】</strong> （手写）1,2,3；2,1,3；3,2,1；2,3,1；1,3,2。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知一组电文由 7 种字符组成，字符在电文中出现的频率分别是 8，11，13<span style="color: red">[据上下文补]</span>，5，17，25，21，用这 7 个字符设计哈夫曼树和哈夫曼编码（6 分）。</p>
<p><strong>【解答】</strong> （手写）所画哈夫曼树（左分支为 0、右分支为 1）：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/data-structures/2005-fall-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>编码：a（8）：1111；b（11）：110；c（13）：010；d（5）：1110；e（17）：011；f（25）：00；g（21）：10。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>给有如上图 (b) 的一无向图，完成下述要求：（8 分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若按顺序输入顶点对（边）：(1,3)，(2,3)，(3,4)，(1,2)，(3,5)，(4,1)，(2,5)，用头插法画出邻接表。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>分别写出从顶点 <span class="tex-math">v_4</span> 为出发点的 DFS 和 BFS 序列。</p>
</dd>
</dl>
<p><strong>【解答】</strong> （手写）(1) 邻接表： <span class="tex-math tex-display">\begin{aligned}
&amp;1\to4\to3\\
&amp;2\to5\to1\to3\\
&amp;3\to5\to4\to2\to1\\
&amp;4\to1\to3\\
&amp;5\to2\to3
\end{aligned}</span> (2) DFS：4 1 2 5 3；BFS：4 1 3 2 5。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>按普里姆算法画出下图从①出发的一棵最小生成树。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>已知关键字序列 (40, 17, 60, 18, 73, 7, 85, 24, 65, 32)，写出快速排序的每一趟排序结果（按升序）；写出建成小根堆的每一步结果。</p>
<p><strong>【解答】</strong> （手写）快速排序各趟：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\{17\ 24\ 18\ 7\}\ 40\ \{85\ 73\ 65\ 60\}</span>（第一趟有涂改，括号前另写有“32”，<span class="exam-illegible">[原卷字迹不清：部分数字]</span>）</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\{7\ 17\ 24\ 18\}\ 32\ 40\ \{60\ 73\ 65\}\ 85</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">7\ \{17\ 24\ 18\}\ 32\ 40\ 60\ \{73\ 65\}\ 85</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">7\ 17\ \{24\ 18\}\ 32\ 40\ 60\ 65\ 73\ 85</span></p>
</dd>
</dl>
<p>建小根堆部分仅有一幅以 40 为根的草图，<span class="exam-illegible">[原卷字迹不清]</span>，未转录。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>选取散列函数（哈希函数）<span class="tex-math">H(key)=(3\times key)\bmod 11</span>。用线性探测法处理冲突；试在 0—10 的散列（哈希）地址空间中对关键字序列（14, 23, 01, 38, 20, 35, 27, 55, 32, 12），构造散列表，并求等概率情况下查找成功和不成功的平均查找长度。</p>
<p><strong>【解答】</strong> （手写）题末“查找成功”下写有“26”，“不成功”下写有“6”，无过程。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>已知给定的二叉树是由森林变换过来的。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>将该二叉树还原成森林；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>写出森林的先根遍历序列和后根遍历序列。</p>
</dd>
</dl>
</dd>
</dl>
</div>

## 四、算法设计

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>已知一个以 head 为头结点指针的单链表，试用冒泡排序法对链表按数据域值从小到大进行排序。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知存在一棵以 T 为根结点指针的二叉排序树，试写一个递归算法 Search(T, k) 查找树中结点关键字为 <span class="tex-math">k</span> 的结点，若找到则返回其结点地址，否则返回空指针。并分析其时间复杂度。</p>
<p><strong>【解答】</strong> （手写，前有一段划掉的草稿）</p>
<pre><code>Search(T, k){
    if(!T) return NULL;
    if(T-&gt;data==k) return T;
    else if(!search(T-&gt;lchild,k))
        return search(T-&gt;rchild,k);
    else return search(T-&gt;lchild,k);
}</code></pre>
<p>（未写时间复杂度分析。）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设计算法以判断有 <span class="tex-math">n</span> 个顶点的无向图 G 是否是一棵树；若是，则返回 true，否则返回 false。</p>
<p>（注：本算法中可以调用以下几个函数：</p>
<p>firstadj(G,v)——返回图 G 中顶点 v 的第一个邻接点的号码，若不存在，则返回 0；</p>
<p>nextadj(G,v,w)——返回图 G 中顶点 v 的邻接点中处于 w 之后的邻接点的号码，若不存在，则返回 0；</p>
<p>另外，如果涉及到栈或队列操作，可直接采用引用的形式，不必写出其实现形式）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>已知顺序表有整型数组 data 和整型变量 listlen 两个分量，前者下标范围从 0 到 <span class="tex-math">n</span>，用于存放元素的值，后者记录表中的实际元素个数，并已知 data 中的元素按从小到大的次序排列，设计算法以删除表中重复的元素，并要求时间复杂度为 <span class="tex-math">O(n)</span>。例如，对表 <span class="tex-math">\{1,1,2,3,3,4,6,8,9,9\}</span> 执行的结果为 <span class="tex-math">\{1,2,3,4,6,8,9\}</span>。</p>
</dd>
</dl>
</div>
