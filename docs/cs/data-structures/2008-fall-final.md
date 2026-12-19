---
title: "2008 年秋季学期数据结构及其算法期末试卷"
---

# 2008 年秋季学期数据结构及其算法期末试卷

<div class="exam-links">

[下载 PDF（114 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/data-structures/pdf/2008-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/data-structures/latex/2008-fall-final/2008-fall-final.tex)

</div>

## 一、选择和填空（选择每题 1 分，填空每题 2 分，共 26 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>按增长率升序排列函数 <span class="tex-math">2^{100}</span>, <span class="tex-math">(2/3)^n</span>, <span class="tex-math">n^n</span>, <span class="tex-math">n</span>, <span class="tex-math">n^{3/2}</span>, <span class="tex-math">\log_2 n</span>, <span class="tex-math">n\log_2 n</span>：<span class="blank"></span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">n</span> 个结点的完全二叉树中，叶子结点数是<span class="blank"></span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>如果进站的车厢序列为 123，则可能得到的出站车厢序列是<span class="blank"></span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>对 <span class="tex-math">n</span> 个结点的单链表查找值为 <span class="tex-math">x</span> 的结点，在查找成功的情况下，平均需比较<span class="blank"></span>个结点。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>树高为 <span class="tex-math">h</span> 的二叉树上只有度为 0 和 2 的结点，则它所包含的结点数至少为<span class="blank"></span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>已知一个图的邻接矩阵表示，计算第 <span class="tex-math">i</span> 个结点的入度方法是<span class="blank"></span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>有一个长度为 12 的有序表，按二分查找法对该表进行查找，在表内各元素等概率情况下，查找成功所需的平均比较次数为<span class="blank"></span>。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>已知 5 个字符的权值分别为 4，2，3，7，5，构造相应的 Huffman 树，其带权路径长度（WPL）为<span class="blank"></span>。</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>按照二叉树的定义，具有 3 个结点的二叉树有（）种。</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A. 3</td>
<td style="text-align: left;">B. 4</td>
<td style="text-align: left;">C. 5</td>
<td style="text-align: left;">D. 6</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>某二叉树的前序遍历结点访问顺序是 abdgcefh，中序遍历结点访问顺序是 dgbaechf，则其后序遍历结点访问顺序是（）。</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A. bdgcefha</td>
<td style="text-align: left;">B. gdbecfba</td>
<td style="text-align: left;">C. bdgaechf</td>
<td style="text-align: left;">D. gdbehfca</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>11.</span></dt>
<dd>
<p>图的深度优先遍历算法类似于二叉树的（）。</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A. 先序遍历</td>
<td style="text-align: left;">B. 中序遍历</td>
<td style="text-align: left;">C. 后序遍历</td>
<td style="text-align: left;">D. 层序遍历</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>12.</span></dt>
<dd>
<p>判断一个有向图是否存在回路，除了可以利用拓扑排序方法外，还可以利用（）。</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A. 求关键路径法</td>
<td style="text-align: left;">B. 求最短路径法</td>
<td style="text-align: left;">C. 广度优先遍历法</td>
<td style="text-align: left;">D. 深度优先遍历法</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>13.</span></dt>
<dd>
<p>线性表若采取链式存储结构，则要求内存中可用存储单元的地址（）。</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A. 必须是连续的</td>
<td style="text-align: left;">B. 部分地址必须是连续的</td>
<td style="text-align: left;">C. 一定是不连续的</td>
<td style="text-align: left;">D. 连续与否都行</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>14.</span></dt>
<dd>
<p>设有 1000 个无序元素，希望用最快的速度挑选出其中前 3 个最大的元素，最好采用（）。</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A. 起泡排序</td>
<td style="text-align: left;">B. 快速排序</td>
<td style="text-align: left;">C. 堆排序</td>
<td style="text-align: left;">D. 归并排序</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>15.</span></dt>
<dd>
<p>在待排序的元素序列基本有序的前提下，效率最高的排序方法是（）。</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A. 插入排序</td>
<td style="text-align: left;">B. 选择排序</td>
<td style="text-align: left;">C. 快速排序</td>
<td style="text-align: left;">D. 归并排序</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>16.</span></dt>
<dd>
<p>以下关于 <span class="tex-math">n</span> 个结点连通网的最小生成树的描述中，错误的是（）。</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A. 含 <span class="tex-math">n-1</span> 条边</td>
<td style="text-align: left;">B. 没有回路</td>
<td style="text-align: left;">C. 含权值最小的 <span class="tex-math">n-1</span> 条边</td>
<td style="text-align: left;">D. 含 <span class="tex-math">n</span> 个结点</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>17.</span></dt>
<dd>
<p>设有两个串 p 和 q，求 q 在 p 中首次出现的位置的运算称作（）。</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A. 连接</td>
<td style="text-align: left;">B. 模式匹配</td>
<td style="text-align: left;">C. 求子串</td>
<td style="text-align: left;">D. 求串长</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>18.</span></dt>
<dd>
<p>在具有 <span class="tex-math">n</span> 个单元的循环队列中，队满时共有（）个元素。</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A. <span class="tex-math">n/2</span></td>
<td style="text-align: left;">B. <span class="tex-math">n-1</span></td>
<td style="text-align: left;">C. <span class="tex-math">\log_2 n</span></td>
<td style="text-align: left;">D. <span class="tex-math">n^2</span></td>
</tr>
</tbody>
</table>
</dd>
</dl>
</div>

## 二、应用题（共五题，50 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>给定一组关键字 (14, 3, 17, 32, 9, 31, 6, 12, 24, 7, 20)，写出用下列算法从小到大排序时第一趟结束时的序列：（9分）</p>
<p>(1) 起泡排序(2) 归并排序(3) 基数排序</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>按照低下标优先存储的原则存储整数数组 A[8][7][6][5]，每个整数占用 4 个字节。假设第一个元素的地址是 100，试计算下列几个元素的存储地址：<span class="tex-math">a_{0000}</span>、<span class="tex-math">a_{1111}</span>、<span class="tex-math">a_{1234}</span>。（6分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知后缀表达式为“abcde+f*/-g*+h-”，其中所有运算符都是双目运算符。（10分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>画出等价的表达式二叉树；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>写出等价的、包含括号的中缀表达式；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>用表达式二叉树的树根的一个空栈 S 为实参，调用下面算法，写出算法执行后全局变量 m 的值。</p>
<pre><code>int m = 0;//全局变量
void cal(BiTree* T, Stack&amp; S) {
    if (!T) return;
    push(S, T);
    if (m &lt; StackLength(S))m = StackLength(S);
    cal(T-&gt;lchild, S);
    cal(T-&gt;rchild, S);
    pop(S);
}</code></pre>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>AOE 网 G 及其存储结构如图 1 所示，其存储类型定义如下：（14分）</p>
<pre><code>#define N 20
typedef struct {
    int arcs[N][N];           //邻接矩阵
    char vexs[N];             //存放顶点的数组
    int vexnum, arcnum, kind; //顶点数、边数、图的类型
}MGraph;</code></pre>
<div class="center">
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/data-structures/2008-fall-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<div class="minipage">
<table>
<tbody>
<tr>
<td style="text-align: right;">G.vexs</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">2</td>
<td style="text-align: center;">3</td>
<td style="text-align: center;">4</td>
<td style="text-align: center;">5</td>
<td style="text-align: center;">6</td>
<td style="text-align: center;">7</td>
</tr>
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
</tbody>
</table>
<table>
<tbody>
<tr>
<td style="text-align: right;">G.arcs</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">2</td>
<td style="text-align: center;">3</td>
<td style="text-align: center;">4</td>
<td style="text-align: center;">5</td>
<td style="text-align: center;">6</td>
<td style="text-align: center;">7</td>
</tr>
<tr>
<td style="text-align: right;">0</td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;">6</td>
<td style="text-align: center;">5</td>
<td style="text-align: center;">30</td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
</tr>
<tr>
<td style="text-align: right;">1</td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;">11</td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;">43</td>
<td style="text-align: center;">6</td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
</tr>
<tr>
<td style="text-align: right;">2</td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;">12</td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
</tr>
<tr>
<td style="text-align: right;">3</td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;">8</td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;">18</td>
<td style="text-align: center;">12</td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
</tr>
<tr>
<td style="text-align: right;">4</td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;">8</td>
</tr>
<tr>
<td style="text-align: right;">5</td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;">38</td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;">24</td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
</tr>
<tr>
<td style="text-align: right;">6</td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;">22</td>
</tr>
<tr>
<td style="text-align: right;">7</td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
</tr>
</tbody>
</table>
</div>
</div>
<p><span class="exam-errata">（勘误：图 1 中 a8=13，而邻接矩阵中 G.arcs[2][5]=12，二者不一致）</span></p>
<p>求解下列问题：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>用 G 和 int v=0 做实参，执行算法调用 DFS1(G, v);。写出算法的输出序列。</p>
<pre><code>int visited[N] = { 0 };//全局数组
void DFS1(MGraph G, int v) {
    int i;
    printf(G.vexs[v]);
    visited[v] = 1;
    for (i = 0; i &lt; G.vexnum; i++)
        if (!visited[i] &amp;&amp; G.arcs[v][i] != ∞)DFS1(G, i);
}//DFS1</code></pre>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>用 G 和 int v=0 做实参，执行算法调用 DFS2(G, v);。写出算法的输出序列。</p>
<pre><code>int visited[N] = { 0 };//全局数组
void DFS2(MGraph G, int v) {
    int i;
    visited[v] = 1;
    for (i = 0; i &lt; G.vexnum; i++)
        if (!visited[i] &amp;&amp; G.arcs[v][i] != ∞)DFS2(G, i);
    printf(G.vexs[v]);
}//DFS2</code></pre>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>写出 AOE 网中每个顶点的最早发生时间和最迟发生时间、每个活动的最早开始时间和最迟开始时间；写出 AOE 网的关键路径；哪些活动提前一天完成将导致整个工程提前一天完成。</p>
<div class="center">
<p>每个顶点的最早发生时间 ve 和最迟发生时间 vl</p>
<table>
<thead>
<tr>
<th style="text-align: center;">顶点</th>
<th style="text-align: left;">V1</th>
<th style="text-align: left;">V2</th>
<th style="text-align: left;">V3</th>
<th style="text-align: left;">V4</th>
<th style="text-align: left;">V5</th>
<th style="text-align: left;">V6</th>
<th style="text-align: left;">V7</th>
<th style="text-align: left;">V8</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">ve</td>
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
<td style="text-align: center;">vl</td>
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
<p>每个活动的最早开始时间 e(i) 和最迟开始时间 l(i)</p>
<table>
<thead>
<tr>
<th style="text-align: center;">活动</th>
<th style="text-align: center;">a1</th>
<th style="text-align: center;">a2</th>
<th style="text-align: center;">a3</th>
<th style="text-align: center;">a4</th>
<th style="text-align: center;">a5</th>
<th style="text-align: center;">a6</th>
<th style="text-align: center;">a7</th>
<th style="text-align: center;">a8</th>
<th style="text-align: center;">a9</th>
<th style="text-align: center;">a10</th>
<th style="text-align: center;">a11</th>
<th style="text-align: center;">a12</th>
<th style="text-align: center;">a13</th>
<th style="text-align: center;">a14</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">e(i)</td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;">l(i)</td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
</tr>
</tbody>
</table>
</div>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>有 10 个元素欲形成二叉检索树，元素值和概率的对应关系如下表，按照某种次序插入二叉检索树后形成图 2。（11分）</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">元素的值</th>
<th style="text-align: center;">26</th>
<th style="text-align: center;">14</th>
<th style="text-align: center;">23</th>
<th style="text-align: center;">1</th>
<th style="text-align: center;">66</th>
<th style="text-align: center;">20</th>
<th style="text-align: center;">55</th>
<th style="text-align: center;">5</th>
<th style="text-align: center;">18</th>
<th style="text-align: center;">9</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">概率</td>
<td style="text-align: center;">0.25</td>
<td style="text-align: center;">0.1</td>
<td style="text-align: center;">0.08</td>
<td style="text-align: center;">0.02</td>
<td style="text-align: center;">0.1</td>
<td style="text-align: center;">0.14</td>
<td style="text-align: center;">0.12</td>
<td style="text-align: center;">0.06</td>
<td style="text-align: center;">0.08</td>
<td style="text-align: center;">0.05</td>
</tr>
</tbody>
</table>
</div>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>请将这 10 个元素填写到下图所示的二叉检索树中。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求这棵二叉检索树在查找成功情况下的平均查找长度 ASL。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>现要删除值为 18 的元素，画出删除操作后二叉检索树的形状。</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/data-structures/2008-fall-final-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</div>

## 三、算法设计（共 24 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>利用两个栈 S1 和 S2 来模拟一个队列。若不存在栈溢出问题，则请写出用栈的操作来实现队列的入队列 EnQueue 和出队列 DeQueue 的算法。（8分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>现有一个单链表（每个结点包含 data 域和 next 域，不带头结点），其头指针为 pHead，假设其内容已从小到大排好序。（12分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>完成一个折半查找算法 BiSearch(pHead, key, low, high)，若找到则返回相应的序号，否则返回 <span class="tex-math">-1</span>。要求空间复杂度为 <span class="tex-math">O(1)</span>。（8 分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若找不到，则将 key 插入到其中适当位置，使得该链表仍然有序。（4 分）</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>编写一个算法，判断一个二叉树是否是完全二叉树。设二叉树的根为 T，每个结点的三个域分别是 data、lchild 和 rchild。（4分）</p>
</dd>
</dl>
</div>
