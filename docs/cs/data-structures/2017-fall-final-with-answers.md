---
title: "2017 年秋季学期数据结构及其算法期末试卷（A 卷）及参考解答"
---

# 2017 年秋季学期数据结构及其算法期末试卷（A 卷）及参考解答

<div class="exam-links">

阅读：[试题](/cs/data-structures/2017-fall-final) / [答案](/cs/data-structures/2017-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/data-structures/pdf/2017-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（117 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/data-structures/pdf/2017-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/data-structures/latex/2017-fall-final/2017-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/data-structures/raw/2017-fall-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/data-structures/raw/2017-fall-final-2.pdf) · [🗂️ 原合集](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/data-structures/raw/data-structures-solutions-2017-2018.md)

</div>

## 一、选择题（共 20 分，1–6 每题 1 分，其余每题 2 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>从逻辑上可以把数据结构分为（）两大类。</p>
<p>A. 动态结构、静态结构 B. 顺序结构、链式结构<br />
C. 线性结构、非线性结构 D. 基本结构、构造型结构</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>若某线性表最常用的操作是存取任一指定序号的元素和在最后进行插入和删除运算，则利用（）存储方式最节省时间。</p>
<p>A. 顺序表 B. 双链表 C. 带头结点的双循环链表 D. 单循环链表</p>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>若允许表达式内多种括号混合嵌套，则为检查表达式中括号是否正确配对的算法，通常选用的辅助结构是（）。</p>
<p>A. 栈 B. 线性表 C. 队列 D. 二叉排序树</p>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>对于顺序存储的线性表，访问结点和增加/删除结点的时间复杂度为（）。</p>
<p>A. <span class="tex-math">O(n)</span>，<span class="tex-math">O(n)</span> B. <span class="tex-math">O(n)</span>，<span class="tex-math">O(1)</span> C. <span class="tex-math">O(1)</span>，<span class="tex-math">O(n)</span> D. <span class="tex-math">O(1)</span>，<span class="tex-math">O(1)</span></p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>栈和队列的共同特点是（）。</p>
<p>A. 只允许在端点处插入和删除元素 B. 都是先进后出<br />
C. 都是先进先出  D. 没有共同点</p>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>10.（原文如此）设有 6 个结点的无向连通图，该图至少应有（）条边。</p>
<p>A. 5 B. 6 C. 7 D. 8</p>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>在关键字序列 <span class="tex-math">(12, 23, 34, 45, 56, 67, 78, 89, 91)</span> 中二分查找关键字为 45 结点时，所需进行的比较次数分别为（）。</p>
<p>A. 3 B. 4 C. 5 D. 6</p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>下列序列中，（）是执行第一趟快速排序后得到的序列。</p>
<p>A. <code>[da,ax,eb,de,bb]ff[ha,gc]</code> B. <code>[cd,eb,ax,da]ff[ha,gc,bb]</code><br />
C. <code>[gc,ax,eb,cd,bb]ff[da,ha]</code> D. <code>[ax,bb,cd,da]ff[eb,gc,ha]</code></p>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>一个有 500 个顶点、500 条边的有向图的邻接矩阵有（）个非零元素？</p>
<p>A. 500 B. 400 C. 300 D. 200</p>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>算术表达式 <code>a+b*(c+d/e)</code> 转为后缀表达式后为（）。</p>
<p>A. <code>ab+cde/*</code> B. <code>abcde/+*+</code> C. <code>abcde/*++</code> D. <code>abcde*/++</code></p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>11.</span></dt>
<dd>
<p>在一棵三叉树中度为 3 的结点数为 2 个，度为 2 的结点数为 1 个，度为 1 的结点数为 2 个，则度为 0 的结点数为（）个。</p>
<p>A. 4 B. 5 C. 6 D. 7</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>12.</span></dt>
<dd>
<p>下面的序列中能构成最小堆（小根堆）的是（）。</p>
<p>A. <span class="tex-math">10, 60, 20, 50, 30, 26, 35, 40</span> B. <span class="tex-math">70, 40, 36, 30, 20, 16, 28, 10</span><br />
C. <span class="tex-math">20, 60, 50, 40, 30, 10, 8, 72</span>   D. <span class="tex-math">10, 30, 20, 50, 40, 26, 35, 60</span></p>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>13.</span></dt>
<dd>
<p>下列各种排序算法中平均时间复杂度为 <span class="tex-math">O(n^2)</span> 是（）。</p>
<p>A. 快速排序 B. 堆排序 C. 归并排序 D. 冒泡排序</p>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>14.</span></dt>
<dd>
<p>设有向无环图 <span class="tex-math">G</span> 中的有向边集合 <span class="tex-math">E = \{\langle 1,2\rangle, \langle 2,3\rangle, \langle 3,4\rangle, \langle 1,4\rangle\}</span>，则下列属于该有向无环图 <span class="tex-math">G</span> 的一种拓扑排序序列是（）。</p>
<p>A. <span class="tex-math">1,2,3,4</span> B. <span class="tex-math">2,3,4,1</span> C. <span class="tex-math">1,4,2,3</span> D. <span class="tex-math">1,2,4,3</span></p>
<p><strong>【解答】</strong> A</p>
</dd>
</dl>
</div>

## 二、填空题（共 20 分，1–4 每题 1 分，其余每空 2 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">L</span> 是一个带有头结点的单链表的头指针，则该链表为空的判断条件是 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <code>L==NULL</code></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>在希尔、快速、归并、堆、基数排序中，平均时间复杂度为 <span class="tex-math">O(n \log n)</span> 并且稳定的排序方法是 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> 归并</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设字符串 <code>S="Tree &amp; Graph"</code>，则字符串 <code>S</code> 的存储长度为 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">13</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>求无向图的最小生成树的两种算法中，<span class="blank"></span> 更适合稀疏图。</p>
<p><strong>【解答】</strong> <code>Kruskal</code></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>程序段 <code>j=2; while (j+2 &lt; n) ++j;</code> 的时间复杂度是 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">O(n)</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设有一个按行优先次序存储的三维数组 <code>A[3][4][5]</code>，已知其首元素 <code>A[0][0][0]</code> 的地址为 1000，元素 <code>A[1][2][1]</code> 的地址为 1186，每个数组元素占 <span class="blank"></span> 字节数；存储地址为 1342 的数组元素的下标是 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">6</span>；<code>A[2][3][2]</code></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>写出 <code>ReplaceAll("ababababa","aba","XY")</code> 的结果串 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <code>XYbXYba</code></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>若对有向图执行拓扑排序算法，不能成功，则该图存在 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> 环</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>二叉树中两个结点 <span class="tex-math">m</span> 和 <span class="tex-math">n</span> 互为兄弟，后序遍历该二叉树时 <span class="tex-math">m</span> 在 <span class="tex-math">n</span> 之后，则先序遍历时 <span class="tex-math">m</span> 在 <span class="tex-math">n</span> <span class="blank"></span>。</p>
<p><strong>【解答】</strong> 之后</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>对一个长度为 9 的有序表进行二分查找，查找成功时的最多比较次数是 <span class="blank"></span> 次。</p>
<p><strong>【解答】</strong> <span class="tex-math">4</span></p>
</dd>
<dt><span>11.</span></dt>
<dd>
<p>一个循环队列存放在长度为 <span class="tex-math">n</span> 的数组中，不加队空或队满的标记，且只记录队头指针 <code>front</code> 和队列长度 <code>length</code>，则循环队列的长度最大为 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">n</span></p>
</dd>
</dl>
</div>

## 三、应用题（共 40 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>由 2017 个结点构成的完全二叉树 <span class="tex-math">T</span>，从根结点开始，自上而下，从左向右连续编号 <span class="tex-math">0, 1\cdots</span>，其左、右子树分别为 <span class="tex-math">TL, TR</span>。结点 <span class="tex-math">S</span> 编号为 2016。回答下面问题：（<span class="tex-math">3\times 3 = 9</span> 分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">S</span> 在 <span class="tex-math">TL</span> 还是 <span class="tex-math">TR</span> 上？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">S</span> 在其所在的子树上，位于其左侧的叶子结点有多少个？</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>若 <span class="tex-math">S</span> 在 <span class="tex-math">Tx</span> 子树上，且 <span class="tex-math">Tx</span> 的层次数为 4，画出 <span class="tex-math">Tx</span> 子树。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><code>TR</code></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">480</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>略</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知关键字序列 <span class="tex-math">(11, 41, 31, 22, 46, 30, 13, 01, 70)</span>，哈希函数 <span class="tex-math">H(\text{key}) = \text{key} \bmod 11</span>，表长 <span class="tex-math">m = 11</span>，试用线性探测法解决冲突，构建哈希表。（<span class="tex-math">3\times 3 = 9</span> 分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>画出构建的哈希表 HT 示意图。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若在 HT 中删除关键字 22，求此时哈希表 HT 的关键字查找成功的平均查找长度（假设所有关键字等概率）。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求删除关键字 22 后哈希表查找不成功的平均查找长度。</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/data-structures/2017-fall-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>哈希表 HT 示意图如下：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/data-structures/2017-fall-final-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\dfrac{1+1+1+1+3+2+4+2}{8} = \dfrac{15}{8}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\dfrac{2+1+5+4+3+2+1+1+5+4+3}{11} = \dfrac{31}{11}</span></p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>对序列 <span class="tex-math">(34, 85, 43, 72, 95, 40, 49, 58, 65, 20)</span> 进行下列排序算法的：（<span class="tex-math">3\times 3 = 9</span> 分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>堆排序，排出一个最大值后重新调整为堆的状态；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>2 路归并排序，两趟以后的结果；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>增量为 3 的希尔排序一趟以后的结果。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><code>85,72,49,65,20,40,43,34,58,95</code></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><code>34,85,43,72,95,40,49,20,58,65</code></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><code>20,58,40,34,85,43,49,95,65,72</code></p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>一特殊矩阵 <code>A[n][n]</code> 如下，将其进行压缩存储到 <code>B[0..2n-2]</code> 中，若 <code>A[i][j]</code> 存储在 <code>B[k]</code> 中，试写出 <span class="tex-math">k</span> 与 <span class="tex-math">(i, j)</span> 的函数关系。（7 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/data-structures/2017-fall-final-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> <code>k=i==0?0:i*3+j-n</code></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（6 分）已知某图的存储如下，从顶点 <span class="tex-math">V_0</span> 出发，使用 Dijkstra 算法求解从 <span class="tex-math">V_0</span> 到其他顶点的最短路径。当求出 <span class="tex-math">V_0</span> 到 <span class="tex-math">V_2</span> 的最短路径后，请写出此时 <code>S</code>，<code>D</code> 和 <code>P</code> 数组相应的状态。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/data-structures/2017-fall-final-with-answers-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> </p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/data-structures/2017-fall-final-with-answers-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</div>

## 四、算法设计（共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>现有一个带有头结点的单链表，该链表的头结点指针为 <code>pHead</code>（每个结点两个分量：<code>val</code> 值和 <code>next</code> 指针），编写一个函数完成以下任务：（3 分和 5 分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>利用数组 <code>A</code>，<span class="tex-math">n</span> 个整数，建立数组的链表。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>完成该链表内容的颠倒。（如：<code>4, 3, 5 =&gt; 5, 3, 4</code>）</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<pre><code>template&lt;class T&gt;void createList(Listnode*&amp; pHead,T* A,int n){
    if(!pHead)pHead=new Listnode;
    pHead-&gt;next=NULL;
    if(n&lt;=0)return;
    Listnode* cur=pHead;
    for(int i=0;i&lt;n;i++){
        Listnode* tmp=new Listnode;
        tmp-&gt;next=cur-&gt;next;
        tmp-&gt;val=A[i];
        cur-&gt;next=tmp;
        cur=tmp;
    }
}</code></pre>
</dd>
<dt><span>(2)</span></dt>
<dd>
<pre><code>void reverseList(Listnode* pHead){
    if(!pHead||!pHead-&gt;next||!pHead-&gt;next-&gt;next)return;
    Listnode *cur=pHead-&gt;next,*i=cur-&gt;next,*j;
    cur-&gt;next=NULL;
    while(i){
        j=i-&gt;next;
        i-&gt;next=cur;
        cur=i;
        i=j;
    }
    pHead-&gt;next=cur;
}</code></pre>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>现有一个二叉树根结点指针 <code>pBTree</code>，编程完成以下任务：（5 分和 7 分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>判断该二叉树是否为一个二叉检索树</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>计算该二叉检索树关键字等概率情况下的 ASL。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<pre><code>bool Check(Treenode* pBTree){
    if(!pBTree)return 1;
    if(pBTree-&gt;lChild&amp;&amp;pBTree-&gt;lChild-&gt;val&gt;pBTree-&gt;val)return 0;
    if(pBTree-&gt;rChild&amp;&amp;pBTree-&gt;rChild-&gt;val&lt;pBTree-&gt;val)return 0;
    return Check(pBTree-&gt;lChild)&amp;&amp;Check(pBTree-&gt;rChild);
}</code></pre>
</dd>
<dt><span>(2)</span></dt>
<dd>
<pre><code>void dfs(const Treenode* pBTree,int&amp; sum,int&amp; nodeNum,int dep=1){
    if(!pBTree)return;
    nodeNum++;
    sum+=dep++;
    dfs(pBTree-&gt;lChild,sum,nodeNum,dep);
    dfs(pBTree-&gt;rChild,sum,nodeNum,dep);
}
double ASL(const Treenode* pBTree){
    if(!pBTree)return 0;
    int sum=0,nodeNum=0;
    dfs(pBTree,sum,nodeNum);
    return sum/nodeNum;
}</code></pre>
</dd>
</dl>
</dd>
</dl>
</div>
