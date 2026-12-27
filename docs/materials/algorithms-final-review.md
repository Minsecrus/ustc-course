---
pageClass: material-page
title: "算法基础期末复习（陈雪班）"
---

# 算法基础期末复习（陈雪班）

<div class="exam-links">

[全部资料](/materials/) · [算法基础](/cs/algorithms/) · [下载 PDF（128 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/cs-review/pdf/algorithms-final-review.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/cs-review/algorithms-final-review.tex)

</div>

> **复习提纲**　从最短路、次小生成树到流与匹配，补充线性规划、初等数论、字符串匹配与多项式归约。 按陈雪班期末复习材料选题，重新编写推导和例题。班级标注仅说明课程背景。

<div class="exam-body" v-pre>
<p>按陈雪班期末复习材料选题重写。图中有 <span class="tex-math">n</span> 个顶点、<span class="tex-math">m</span> 条边。复杂度默认用邻接表存图，单次权值运算耗时为常数。</p>
</div>

## 一、最短路先看负边与可达性

<div class="exam-body" v-pre>
<p><strong>单源，非负边。</strong> Dijkstra 每次取出暂定距离最小的未定点 <span class="tex-math">u</span>，用 <span class="tex-math">d(u)+w(u,v)</span> 松弛邻点。证明时，在一条到 <span class="tex-math">u</span> 的最短路上取第一个未定点 <span class="tex-math">x</span>。其前驱已完成松弛，且从 <span class="tex-math">x</span> 到 <span class="tex-math">u</span> 的后缀非负，所以 <span class="tex-math">u</span> 此时可以定值。可降键二叉堆耗时 <span class="tex-math">O((n+m)\log n)</span>，斐波那契堆的摊还总时间为 <span class="tex-math">O(m+n\log n)</span>。若允许同一点反复入堆，取出时要跳过旧距离，堆大小可达 <span class="tex-math">O(m)</span>。</p>
<p><strong>单源，允许负边。</strong> Bellman–Ford 初始化 <span class="tex-math">d(s)=0</span>，其余为无穷。扫描所有边 <span class="tex-math">i</span> 轮后，至多经过 <span class="tex-math">i</span> 条边的路径都已得到考虑。无可达负环时，最短路可以取为简单路径，因此 <span class="tex-math">n-1</span> 轮足够。若下一轮仍能从有限距离出发松弛，就存在从 <span class="tex-math">s</span> 可达的负环。时间为 <span class="tex-math">O(nm+n)</span>。队列优化只把距离变小的点加入待处理集合，最坏时间仍需按原量级估计。</p>
<p><strong>反例。</strong> 若 <span class="tex-math">s</span> 只连向 <span class="tex-math">a</span>，另有孤立分量 <span class="tex-math">b\to c\to b</span>，两边权分别为 <span class="tex-math">1,-2</span>，从 <span class="tex-math">s</span> 出发无法发现该负环。要检验全图，可以新增一个源点，向每个顶点连权为零的边。</p>
</div>

### 全源问题的两种处理

<div class="exam-body" v-pre>
<p>Floyd–Warshall 适合稠密图。令 <span class="tex-math">D^{(k)}_{ij}</span> 表示中间点限于前 <span class="tex-math">k</span> 个顶点的最短距离，初值取直接边的最小权值，对角线还要考虑空路径。无负环时有 <span class="tex-math tex-display">D^{(k)}_{ij}=\min\{D^{(k-1)}_{ij},D^{(k-1)}_{ik}+D^{(k-1)}_{kj}\}.</span> 原地更新时 <span class="tex-math">k</span> 放在最外层。总时间 <span class="tex-math">O(n^3)</span>，空间 <span class="tex-math">O(n^2)</span>。若最后 <span class="tex-math">D_{kk}&lt;0</span>，则任意能到 <span class="tex-math">k</span> 且可从 <span class="tex-math">k</span> 到达终点的点对，都可借绕行把路径权降到任意小。</p>
<p>Johnson 先加零权超级源，用 Bellman–Ford 得到势函数 <span class="tex-math">h(v)</span>。若发现负环就停止。否则由三角不等式， <span class="tex-math tex-display">w'(u,v)=w(u,v)+h(u)-h(v)\ge0,\qquad
 d(s,t)=d'(s,t)-h(s)+h(t).</span> 沿一条路径求和，中间点的势抵消，同一对端点间的路径次序不变。去掉超级源，对每个点做一次二叉堆 Dijkstra，总时间为 <span class="tex-math">O(n(n+m)\log n)</span>。</p>
</div>

## 二、生成树与一条边的替换

<div class="exam-body" v-pre>
<p>考虑无向连通带权图。Kruskal 从小到大扫描边，用并查集跳过会成环的边，排序主导时间 <span class="tex-math">O(m\log m)</span>。Prim 从一个点出发，每步选跨出已建树的最轻边，二叉堆实现耗时 <span class="tex-math">O(m\log n)</span>。两者都可用割性质证明。若最优树缺少所选轻边，加入后形成的环上必有另一条跨割边，交换不会增重。</p>
<p>设已求出最小生成树 <span class="tex-math">T</span>，总权为 <span class="tex-math">W</span>。加入非树边 <span class="tex-math">(u,v)</span>，权为 <span class="tex-math">w</span>，再从树上 <span class="tex-math">u,v</span> 路径删去权为 <span class="tex-math">x</span> 的边，新树的权为 <span class="tex-math">W+w-x</span>。记路径最大权为 <span class="tex-math">a</span>、严格次大权为 <span class="tex-math">b</span>。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>允许同权的另一棵树时取 <span class="tex-math">x=a</span>。若要求树权严格增加，<span class="tex-math">w&gt;a</span> 时也取 <span class="tex-math">a</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>若 <span class="tex-math">w=a</span> 且要求严格增加，取 <span class="tex-math">x=b</span>。路径上没有较小权值时跳过这条非树边。全部候选为空时，对应的另一棵树不存在。</p>
</dd>
</dl>
<p>例如三角形三条边权为 <span class="tex-math">2,4,4</span>，一棵最小树权为 <span class="tex-math">6</span>。加剩下的 <span class="tex-math">4</span>，删 <span class="tex-math">4</span> 得另一棵权为 <span class="tex-math">6</span> 的树，删 <span class="tex-math">2</span> 得严格次小权 <span class="tex-math">8</span>。大图可用倍增预处理每个点向上 <span class="tex-math">2^j</span> 条边的祖先及沿途最大的两个不同权值，每次查路径耗时 <span class="tex-math">O(\log n)</span>。</p>
</div>

## 三、网络流与匹配

### 由剩余网络给出最优性证据

<div class="exam-body" v-pre>
<p>容量 <span class="tex-math">c</span>、流量 <span class="tex-math">f</span> 的一条弧贡献正向剩余容量 <span class="tex-math">c-f</span> 和反向剩余容量 <span class="tex-math">f</span>。反向弧允许撤销先前选择。每次沿源到汇的剩余路径增广该路径上的最小剩余容量。找不到路径时，令 <span class="tex-math">S</span> 为从源仍能到达的点集。原图中从 <span class="tex-math">S</span> 指向外面的弧已满，反向跨入 <span class="tex-math">S</span> 的弧流量为零，故流值等于割容量，达到了上界。</p>
<p>Edmonds–Karp 用广度优先搜索选边数最少的增广路，耗时 <span class="tex-math">O(nm^2)</span>。Dinic 按剩余距离分层，只沿层数加一的弧增广，直到本轮分层图中所有源汇路径均被阻断，再重建分层。它求的是阻塞流，单次路径选择无需使增广量最大。普通容量网络的时间上界为 <span class="tex-math">O(n^2m)</span>。</p>
</div>

### 把二分匹配写成单位容量流

<div class="exam-body" v-pre>
<p>Berge 引理指出，匹配 <span class="tex-math">M</span> 最大当且仅当不存在两端未匹配且交替经过非匹配边、匹配边的增广路。将二分图每条边从左侧指向右侧，另设源连所有左点、所有右点连汇，各边容量均为一。整数最大流中取流量为一的左右边，得到最大匹配。</p>
<p><strong>例。</strong> 左点 <span class="tex-math">a,b</span>，右点 <span class="tex-math">1,2</span>，边为 <span class="tex-math">a1,a2,b1</span>。先选 <span class="tex-math">a1</span> 后，从 <span class="tex-math">b</span> 走 <span class="tex-math">b,1,a,2</span>，翻转沿途匹配状态，得到 <span class="tex-math">b1,a2</span>。在流网络中 <span class="tex-math">1\to a</span> 正是反向剩余弧。</p>
<p>二分图中最小点覆盖大小等于最大匹配大小。由未匹配左点出发，沿非匹配边向右、匹配边向左可达的点集记为 <span class="tex-math">Z</span>。最大匹配对应的一个最小点覆盖是 <span class="tex-math">(L\setminus Z)\cup(R\cap Z)</span>。其补集给出最大独立集。若问题改为两侧各 <span class="tex-math">k</span> 点的最大权完美匹配，可用 <span class="tex-math">O(k^3)</span> 的匈牙利算法处理指派问题。</p>
</div>

## 四、用对偶变量验证线性规划解

<div class="exam-body" v-pre>
<p>约定原问题为最大化 <span class="tex-math">c^Tx</span>，约束 <span class="tex-math">Ax\le b,\ x\ge0</span>。最小化目标可先取负，方向相反的不等式两侧同乘 <span class="tex-math">-1</span>，等式可以拆成两条不等式，自由变量可以写成两个非负变量之差。松弛变量 <span class="tex-math">s=b-Ax\ge0</span> 把约束改写成 <span class="tex-math">Ax+s=b</span>。</p>
<p>对偶为最小化 <span class="tex-math">b^Ty</span>，约束 <span class="tex-math">A^Ty\ge c,\ y\ge0</span>。任意一对可行解满足弱对偶性 <span class="tex-math tex-display">c^Tx\le y^TAx\le b^Ty.</span> 若两端相等就同时最优。若原问题目标向上无界，对偶必不可行。仅知原问题不可行，则无法确定对偶是不可行还是无界。</p>
<p><strong>例。</strong> 最大化 <span class="tex-math">3x_1+2x_2</span>，要求 <span class="tex-math">x_1+x_2\le4,\ x_1\le2,\ x_1,x_2\ge0</span>。把第一条约束乘 <span class="tex-math">2</span> 再加第二条，得到目标至多为 <span class="tex-math">10</span>。这给出对偶可行解 <span class="tex-math">y=(2,1)</span>，而 <span class="tex-math">x=(2,2)</span> 正好取得 <span class="tex-math">10</span>。</p>
</div>

## 五、整数同余与字符串匹配

<div class="exam-body" v-pre>
<p><strong>线性同余。</strong> 设 <span class="tex-math">n&gt;0,\ d=\gcd(a,n)</span>。由 <span class="tex-math">ax-ny=b</span> 可知，<span class="tex-math">ax\equiv b\pmod n</span> 有解当且仅当 <span class="tex-math">d</span> 整除 <span class="tex-math">b</span>。若 <span class="tex-math">au+nv=d</span>，可取 <span class="tex-math">x_0=u(b/d)</span>，模 <span class="tex-math">n</span> 的不同解为 <span class="tex-math">x_0+j(n/d)</span>，其中 <span class="tex-math">0\le j&lt;d</span>。例如 <span class="tex-math">6x\equiv9\pmod {15}</span> 化为 <span class="tex-math">2x\equiv3\pmod5</span>，得到 <span class="tex-math">x\equiv4,9,14\pmod{15}</span>。</p>
<p>模数两两互素时，中国剩余定理保证一组余数在模数乘积下唯一确定一个剩余类。如 <span class="tex-math">x\equiv2\pmod3</span>、<span class="tex-math">x\equiv3\pmod5</span> 共同给出 <span class="tex-math">x\equiv8\pmod{15}</span>。欧拉定理 <span class="tex-math">a^{\varphi(n)}\equiv1\pmod n</span> 要求 <span class="tex-math">n&gt;1</span> 且 <span class="tex-math">\gcd(a,n)=1</span>。模数为素数 <span class="tex-math">p</span> 时，<span class="tex-math">\varphi(p)=p-1</span>。</p>
<p><strong>Rabin–Karp。</strong> 设文本长 <span class="tex-math">N</span>，模式长 <span class="tex-math">M\le N</span>。用基数 <span class="tex-math">B</span> 对窗口编码，取模 <span class="tex-math">q</span>。从第 <span class="tex-math">i</span> 个窗口移到下一个时， <span class="tex-math tex-display">H_{i+1}=\bigl((H_i-t_i B^{M-1})B+t_{i+M}\bigr)\bmod q.</span> 滚动更新前先算好 <span class="tex-math">B^{M-1}\bmod q</span>。指纹相等时逐字符核验，才能排除碰撞。若有 <span class="tex-math">z</span> 个候选窗口，总代价至多 <span class="tex-math">O(N+M+zM)</span>，大量重复的文本会达到二次量级。</p>
</div>

## 六、判定问题与多项式归约

<div class="exam-body" v-pre>
<p>证明问题 <span class="tex-math">B</span> 为 NP 完全，先交代如何在多项式时间验证一个肯定证书，再从已知 NP 完全问题 <span class="tex-math">A</span> 构造 <span class="tex-math">A\le_p B</span>。需要证明两个方向都保持肯定回答。时间按输入编码长度计算，例如整数 <span class="tex-math">N</span> 的二进制长度为 <span class="tex-math">\Theta(\log N)</span>，素性判定属于 P。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><strong>从三元合取范式的可满足性到团。</strong> 有 <span class="tex-math">k</span> 个子句时，每个文字的每次出现各建一点。来自不同子句且互不矛盾的两点连边。满足赋值允许每句选一个真文字，形成 <span class="tex-math">k</span> 点团。反向看，团每句至多取一点，所以恰好每句取一点，且选中的文字可同时取真。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><strong>从团到点覆盖。</strong> 图中至少 <span class="tex-math">k</span> 个点的团对应补图中至少 <span class="tex-math">k</span> 个点的独立集，再取顶点集的补，得到补图中大小至多 <span class="tex-math">n-k</span> 的点覆盖。两次对应均可逆。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><strong>从哈密顿回路到旅行商判定。</strong> 在同一顶点集上建完全图，原图有边处费用为 <span class="tex-math">0</span>，其余为 <span class="tex-math">1</span>。总费用至多 <span class="tex-math">0</span> 的巡回必只走原有边，反之亦然。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><strong>子集和。</strong> 可提交被选元素的下标集作证书。正整数情形按目标值 <span class="tex-math">T</span> 制表的 <span class="tex-math">O(nT)</span> 算法属于伪多项式时间，因为 <span class="tex-math">T</span> 可能对其二进制长度呈指数增长。</p>
</dd>
</dl>
</div>
