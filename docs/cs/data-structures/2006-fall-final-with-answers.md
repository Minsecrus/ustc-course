---
title: "2006 年秋季学期数据结构及其算法期末试卷及参考解答"
---

# 2006 年秋季学期数据结构及其算法期末试卷及参考解答

<div class="exam-links">

[试题](/cs/data-structures/2006-fall-final) / [答案](/cs/data-structures/2006-fall-final-answers) / **试题+答案** · [下载 PDF（96 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/data-structures/pdf/2006-fall-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/data-structures/latex/2006-fall-final/2006-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<p><span class="exam-note">（注：本卷所附解答均为原卷上的学生手写作答与批注，未经核对，仅供参考。原卷所附扫描页不完整：应用题第 3 题的图及其后的试题（含第三大题）缺失。）</span></p>
<h2 class="unnumbered" id="一选择和填空1sim6-题每题-2-分其余每题-4-分共-28-分">一、选择和填空（1<span class="tex-math">\sim</span>6 题，每题 2 分，其余每题 4 分，共 28 分）</h2>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>在线性表中最常用的操作是获取第 <span class="tex-math">i</span> 个元素，则采用（）存储方式最节省时间。</p>
<p>A、顺序表B、单链表C、双向链表D、单循环链表</p>
<p><strong>【解答】</strong> （手写）A</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>在一个单链表中，<code>*p</code> 结点不是最后结点，在 <code>*p</code> 之后插入结点 <code>*s</code>，则执行（）。</p>
<dl class="exam-list">
<dt><span>A、</span></dt>
<dd>
<p><code>s-&gt;next = p; p-&gt;next = s;</code></p>
</dd>
<dt><span>B、</span></dt>
<dd>
<p><code>s-&gt;next = p-&gt;next; p-&gt;next = s;</code></p>
</dd>
<dt><span>C、</span></dt>
<dd>
<p><code>s-&gt;next = p; p = s;</code></p>
</dd>
<dt><span>D、</span></dt>
<dd>
<p><code>p-&gt;next = s; s-&gt;next = p;</code></p>
</dd>
</dl>
<p><strong>【解答】</strong> （手写）B</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>两个序列如下：L1 = {25, 57, 48, 37, 92, 86, 12, 33}，L2 = {25, 37, 33, 12, 48, 57, 86, 92}，用冒泡排序方法分别对序列 L1 和 L2 进行排序，交换次序较少的是序列<span class="blank"></span>。</p>
<p><strong>【解答】</strong> （手写）L2（页边批注“逆序”）。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>关键字集合 {50, 26, 38, 80, 70, 90, 8, 30, 40, 20} 进行快速排序，第一趟排序后的结果是<span class="blank"></span>。</p>
<p><strong>【解答】</strong> （手写）<span class="tex-math">\{26\ 38\ 40\ 30\ 8\}\ 50\ \{90\ 70\ 80\}</span>（括号内前三个数被划线，开头处有涂改，<span class="exam-illegible">[原卷字迹不清]</span>）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设一个栈 s 和队列 Q 初态皆为空，元素 1,2,3,4,5,6 依次进栈，一个元素出栈后即进队列 Q，若这 5 个元素队列的次序是 3,5,4,6,2,1，则栈 s 至少应容纳<span class="blank"></span>个元素。<span class="exam-errata">（勘误：原文作“5 个元素”，题中实有 6 个元素）</span></p>
<p><strong>【解答】</strong> （手写）4</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>用一维数组 Q[0..49] 存放一个循环队列，队头指示器 front 指向队头元素的位置，队尾指示器 rear 指向队尾元素的下一个位置，队列中的元素个数最多不超过 49。当 front = 49，rear = 23 时，队列中有<span class="blank"></span>个元素。</p>
<p><strong>【解答】</strong> （手写）24（页边写有公式 <span class="tex-math">(\text{rear}-\text{front}+m) \bmod m</span>，旁注“mod 50”）。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>已知 5 个字符的权值分别为 4，2，15<span class="exam-illegible">[原卷字迹不清：该数字有重叠笔画，疑为 15 或 18]</span>，7，5，构造相应哈夫曼树，其带权路径长度（WPL）值 =<span class="blank"></span>。</p>
<p><strong>【解答】</strong> （手写）52</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>已知哈希表下标范围为 0<span class="tex-math">\sim</span>9，哈希散列函数为 <span class="tex-math">H(key)=key \bmod 9</span>，处理冲突方法采用线性探测再散列法（<span class="tex-math">d=1,-1,2,-2,\cdots</span>），依次插入关键字序列 8，18，25，44，34，21，19，23 后的哈希表是<span class="blank"></span>。</p>
<p><strong>【解答】</strong> （手写，照原样转录）</p>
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
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">34</td>
<td style="text-align: center;">19</td>
<td style="text-align: center;">18</td>
<td style="text-align: center;">21</td>
<td style="text-align: center;"></td>
<td style="text-align: center;">23</td>
<td style="text-align: center;"></td>
<td style="text-align: center;">25</td>
<td style="text-align: center;">8</td>
<td style="text-align: center;">44</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>设栈 S = {1,2,3,4,5,6,7}，其中 7 为栈顶元素。请写出调用 algo(S) 后，栈 S 内容为<span class="blank"></span>。（这里 Pop 和 DeQueue 都直接返回元素值）</p>
<pre><code>void algo(Stack &amp;S)
{
  int i=0; Queue Q; Stack T;
  InitQueue(Q); InitStack(T);
  while (!StackEmpty(S)) {
    if ((i=!i)!=0) Push(T,Pop(S));
    else EnQueue(Q,Pop(S));
  }
  while (!QueueEmpty(Q)) Push(S,DeQueue(Q));
  while (!StackEmpty(T)) Push(S,Pop(T));
}</code></pre>
<p><strong>【解答】</strong> （原卷未作答，仅圈出 <code>(i=!i)!=0</code>。）</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>下面函数 f 的返回值为 1，<span class="tex-math">-1</span> 和 0 时，分别表示<span class="blank"></span>。</p>
<pre><code>int f(char s1[], char s2[])
{
  int i=0, j=0;
  while(s1[i] &amp;&amp; s2[j]) {
    if (s1[i] &gt; s2[j]) return 1;
    else if (s1[i] &lt; s2[j]) return -1;
    else i++, j++;
  }
  if (s1[i]) return 1;
  else if (s2[j]) return -1;
  else return 0;
}</code></pre>
<p><span class="exam-note">（注：原卷 <code>else</code> 分支中的分隔符印刷不清，按语法记作逗号。）</span></p>
<p><strong>【解答】</strong> （手写）s1 的字符串比 s2 字符串大、小、相等。</p>
</dd>
</dl>
</div>

## 二、应用题（共 50 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>某一森林由以下双亲–孩子有序对给出：(#,A), (A,B), (B,C), (B,D), (B,E), (#,F), (F,G), (#,H), (H,I), (H,J), (I,K)：（14 分）</p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>写出后序遍历森林的序列；（3 分）</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>转化为相应的二叉树；（4 分）</p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p>写出 2) 中二叉树的中序遍历序列；（3 分）</p>
</dd>
<dt><span>4)</span></dt>
<dd>
<p>用 2) 中二叉树的树根作为实参，调用下面的算法，写出算法执行的结果；（4 分）</p>
</dd>
</dl>
<pre><code>int TD(BiTree T) {
    if (!T) return 0;
    else {
        h1=TD(T-&gt;lchild);
        h2=TD(T-&gt;rchild);
        return (h1+1&gt;h2 ? h1+1 : h2);
    }
}</code></pre>
<p><strong>【解答】</strong> （手写）1) CDEBA GF KIJH。</p>
<p>2) 所画二叉树：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/data-structures/2006-fall-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>3) CDEBAGFKIJH。</p>
<p>4) 未作答。（页首另有手写“4|2|70”字样，含义不明。）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设有一个稀疏矩阵 M 如图，（10 分）</p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>写出其三元组顺序表。（3 分）</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>给出其转置矩阵 T 的三元组顺序表。（3 分）</p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p>完成表格内容。num[col] 表示 M 中第 col 列非零元素数；rpos[col] 表示 T 中第 col 行在 T.data[] 中起始位置。（4 分）</p>
</dd>
</dl>
<p><span class="tex-math tex-display">M=\begin{pmatrix}
0&amp;4&amp;0&amp;0&amp;0&amp;0&amp;0\\
0&amp;0&amp;0&amp;3&amp;0&amp;0&amp;1\\
8&amp;0&amp;0&amp;0&amp;0&amp;0&amp;0\\
0&amp;0&amp;0&amp;5&amp;0&amp;0&amp;0\\
0&amp;7&amp;0&amp;0&amp;0&amp;2&amp;0
\end{pmatrix}
\qquad
\begin{array}{|c|c|c|c|c|c|c|c|}
\hline
\text{col} &amp; 1 &amp; 2 &amp; 3 &amp; 4 &amp; 5 &amp; 6 &amp; 7\\ \hline
\text{num[col]} &amp; &amp; &amp; &amp; &amp; &amp; &amp; \\ \hline
\text{rpos[col]} &amp; 1 &amp; &amp; &amp; &amp; &amp; &amp; \\ \hline
\end{array}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>如下图（假设节点字母在前的节点其物理存储也在前）（14 分）</p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>画出邻接矩阵存储结构示意图；（3 分）</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>根据邻接矩阵，绘出从顶点 A 出发的深度优先生成树；（3 分）</p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p>根据邻接矩阵，绘出从顶点 <span class="exam-illegible">[原卷字迹不清：疑为 E]</span> 出发的广度优先生成树；（4 分）</p>
</dd>
<dt><span>4)</span></dt>
<dd>
<p>根据普里姆（Prim）算法，求它的最小生成树；（4 分）</p>
</dd>
</dl>
<p><span class="exam-note">（注：原卷此题所附的图缺失。）</span></p>
</dd>
</dl>
</div>
