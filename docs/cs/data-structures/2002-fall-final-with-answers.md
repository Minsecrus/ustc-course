---
title: "2002 年秋季学期数据结构期末试卷及参考解答"
---

# 2002 年秋季学期数据结构期末试卷及参考解答

<div class="exam-links">

[试题](/cs/data-structures/2002-fall-final) / [答案](/cs/data-structures/2002-fall-final-answers) / **试题+答案** · [下载 PDF（113 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/data-structures/pdf/2002-fall-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/data-structures/latex/2002-fall-final/2002-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<p><span class="exam-note">（注：原卷标注日期为 2003.1；本卷所附解答均为原卷上的学生手写作答与批注，未经核对，仅供参考。）</span></p>
</div>

## 一、填空题（24 分，每空 1.5 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>假设一循环队列用数组 A[0..m-1] 存放其元素值，已知其头尾指针分别是 front（指向队头元素）和 rear（指向队尾元素的下一个），则当前队列中元素的个数是<span class="blank"></span>。</p>
<p><strong>【解答】</strong> （手写）<code>(rear - front + m) % m</code></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>栈和队列均是运算受限的线性表，栈的特点是<span class="blank"></span>，队列的特点是<span class="blank"></span>。</p>
<p><strong>【解答】</strong> （手写）先进后出；先进先出。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>若已知一个栈的入栈序列是 <span class="tex-math">1,2,3,\dots,n</span>，其输出序列为 <span class="tex-math">p_1,p_2,p_3,\dots,p_n</span>，若 <span class="tex-math">p_1=n</span>，则 <span class="tex-math">p_i\ (1&lt;i&lt;n+1)</span> 为<span class="blank"></span>。</p>
<p><strong>【解答】</strong> （手写）<span class="tex-math">n+1-i</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="exam-illegible">[原卷字迹不清：被手写字遮挡]</span>度为 <span class="tex-math">k\ (k\geq 1)</span> 的二叉哈夫曼树中，至少有<span class="blank"></span>个结点，至多有<span class="blank"></span>个结点。</p>
<p><strong>【解答】</strong> （手写）<span class="tex-math">2k-1</span>；<span class="tex-math">2^k-1</span>。（题首页边另有手写“高”字。）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>具有 5 个结点的不同形态的二叉树有<span class="blank"></span>棵，具有 5 个结点的不同形态的树有<span class="blank"></span>棵。</p>
<p><strong>【解答】</strong> （手写）第一空所填数字涂改，<span class="exam-illegible">[原卷字迹不清]</span>；旁有组合数算式（分子部分<span class="exam-illegible">[原卷字迹不清]</span>）：<span class="tex-math">\dfrac{\cdots}{n+1}=\dfrac{\cdots}{6}=\dfrac{10\times9\times8\times7\times6}{5\times4\times3\times2\times1}\Big/6</span>。第二空后写有“34”。（页边另有手写批注，<span class="exam-illegible">[原卷字迹不清]</span>。）</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>在平衡二叉树中插入一个结点后造成了不平衡，设最低的不平衡结点为 A，并已知插入前，A 的左孩子的平衡因子为 <span class="tex-math">-1</span>，右孩子的平衡因子为 0，则应做<span class="blank"></span>型调整以使其平衡。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>高度为 5 的完全二叉树中至少有<span class="blank"></span>个 2 度结点，至多有<span class="blank"></span>个结点有左孩子。</p>
<p><strong>【解答】</strong> （手写）第一空：7（有涂改，旁圈注 <span class="tex-math">2^{?}-1</span>，指数<span class="exam-illegible">[原卷字迹不清]</span>）；第二空：15（旁圈注 <span class="tex-math">2^4-1</span>）。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>具有 8 个顶点的无向图至少应有<span class="blank"></span>条边才能确保它是一个连通图，至多有<span class="blank"></span>条边才能保证它仍是一个非连通图。</p>
<p><strong>【解答】</strong> （手写）7；21（旁注 <span class="tex-math">C_7^2</span>）。</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>判断一个有向图是否存在回路除了可以用拓扑排序方法外，还可以用<span class="blank"></span>方法。</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>广义表 <span class="tex-math">(((a),()),((a,b),a),b)</span> 的表头是<span class="blank"></span>，表尾是<span class="blank"></span>。</p>
</dd>
</dl>
</div>

## 二、解答题（41 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>试推导含 <span class="tex-math">n</span> 个结点的完全 <span class="tex-math">k</span> 叉树的深度 <span class="tex-math">H</span>。（5 分）</p>
<p><strong>【解答】</strong> （手写）<span class="tex-math">[\log_2 n]+1</span>；<span class="tex-math">\left\lceil \log_k(nk-n\cdots)\right\rceil+1</span>（括号内末项涂改，<span class="exam-illegible">[原卷字迹不清]</span>）。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>某二叉树的先序遍历结点访问顺序是 abdgcefh，中序遍历的结点访问顺序是 dgbaechf，试写出其后序遍历的结点访问顺序，并画出该二叉树。（8 分）</p>
<p><strong>【解答】</strong> （手写）后序遍历：gdbehfca。所画二叉树：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/data-structures/2002-fall-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>画出下图所示无向图中的最小生成树和深度优先生成树（从 A 出发）。（10 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/data-structures/2002-fall-final-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p><span class="exam-note">（注：原卷题干作“画出右图所示……”；图中 AB、FH 两条边的权值被手写记号部分遮挡，按残存笔画识读为 4。）</span></p>
<p><strong>【解答】</strong> （手写）学生在图中用“<span class="tex-math">\surd</span>”标记了边 AB、AC、BE、EF、FH、GH，D–G 边处亦有记号（<span class="exam-illegible">[原卷字迹不清]</span>）；另手绘了一棵从 A 出发的生成树草图（<span class="exam-illegible">[原卷字迹不清]</span>，未转录）。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>画出关键字插入序列为 <span class="tex-math tex-display">[45,\ 24,\ 53,\ 12,\ 30,\ 6,\ 16,\ 18]</span> 的二叉排序树以及在此基础上删除关键字 24 之后的二叉排序树。（10 分）</p>
<p><strong>【解答】</strong> （手写）所画二叉排序树：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/data-structures/2002-fall-final-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
<p>（结点 6 在原卷中被页边裁切，仅见连线。）删除 24 之后的二叉排序树另有手绘草图及圈注，<span class="exam-illegible">[原卷字迹不清]</span>，未转录。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>已知字母 A、B、C、D、E、F、G 出现的概率分别是 0.03, 0.02, 0.10, 0.12, 0.15, 0.28, 0.30，试为其设计哈夫曼编码。（8 分）</p>
<p><strong>【解答】</strong> （手写，另附手绘哈夫曼树）A：11111，B：11110，C：1110，D：110，E：10，F：00，G：01。</p>
</dd>
</dl>
</div>

## 三、算法设计（35 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>现有一大块空闲区（简称被管理内存区）可用于动态存储管理，请按如下管理模式为其编写初始化 xinit、分配 xalloc 和释放 xfree 算法。（20 分）</p>
<p>1）系统为被管理内存区引入一个目录信息，其信息结构定义如下：</p>
<pre><code>typedef struct area{
    char  *startptr;   // 被管理内存区的起始地址
    int   size;        // 被管理内存区的大小
    char  *curptr;     // 被管理内存区当前可分配的起始地址
}Area;
Area areaInfo;         // 当前的被管理内存区的目录信息</code></pre>
<p>2）在实际运行中，被管理内存区或者是一整块空闲区；或者被分隔成两部分：前半部为已分配区（由多次分配的区间顺序组成），后半部为空闲区（起始位置存放在 areaInfo.curptr 中）。</p>
<p>3）引入一个双向循环链表（已分配目录表，其结点空间通过 malloc 获得，不占用被管理内存区）来记载已分配区中的各次分配情况，每一次分配对应于表中的一个结点，该结点记载相应分配区的目录信息，存储结构如下：</p>
<pre><code>typedef struct node{
    struct node  *prev, *next;  // 直接前驱结点和直接后继结点的指针
    char         *startptr;     // 该次分配的内存区起始地址
    int          size;          // 该次分配的内存区的大小（字节数）
    char         flag;          // 0-在用，1-不再使用，但空间尚未回收
}Node, *DLink;</code></pre>
<p>当有分配请求时，根据所需分配的 size，从 areaInfo.curptr 指向的空闲区中<span class="exam-illegible">[原卷字迹不清：疑为“去”]</span>分配。若当前被管理内存区所剩的空闲空间不够，则返回 NULL；否则修改 areaInfo.curptr，在已分配目录表的表尾增加一个记载当前被分配区的目录信息的结点（flag 置为 0），并返回当前被分配区的起始地址。</p>
<p>当要释放某内存区时，若该内存区不是最近分配的，则将该内存区对应的目录信息结点（该结点显然不是表尾结点）的 flag 置为 1；否则回收该区域，释放对应的目录结点；若被回收区域前面的分配区也已经不再使用，则也一并回收。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>试写一个算法，在以邻接矩阵方式存储的有向图 G 中求顶点 <span class="tex-math">v_i</span> 到顶点 <span class="tex-math">v_j</span> 的长度为 <span class="tex-math">k</span> 的简单路径数。（15 分）</p>
</dd>
</dl>
</div>
