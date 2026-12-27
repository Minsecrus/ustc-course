---
pageClass: material-page
title: "算法基础期中复习（陈雪班）"
---

# 算法基础期中复习（陈雪班）

<div class="exam-links">

[全部资料](/materials/) · [算法基础](/cs/algorithms/) · [下载 PDF（114 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/cs-review/pdf/algorithms-midterm-review.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/cs-review/algorithms-midterm-review.tex)

</div>

> **复习提纲**　用递推、散列与平衡树的小例子复习复杂度，再练习 FFT 卷积和贪心交换证明。 按陈雪班期中复习材料选题，重新编写推导和例题。班级标注仅说明课程背景。

<div class="exam-body" v-pre>
<p>按陈雪班期中复习材料的主题重新编写。下文的对数底数在渐近记号内可以省略。涉及具体树高、分组位数时写出底数。</p>
</div>

## 一、先辨别增长率，再拆递推式

<div class="exam-body" v-pre>
<p>若 <span class="tex-math">f,g</span> 最终非负且 <span class="tex-math">g</span> 最终为正，<span class="tex-math">f=O(g)</span> 表示能找到常数 <span class="tex-math">C&gt;0</span>，使充分大的 <span class="tex-math">n</span> 都满足 <span class="tex-math">f(n)\le Cg(n)</span>。反向的下界记作 <span class="tex-math">\Omega</span>，上下界同阶记作 <span class="tex-math">\Theta</span>。把上界的“存在常数”改成“对任意正常数”并用严格不等式，就得到 <span class="tex-math">f=o(g)</span>。下界对应 <span class="tex-math">\omega</span>。例如 <span class="tex-math">n\log n=o(n^{1.1})</span>，而 <span class="tex-math">3n^2+7n=\Theta(n^2)</span>。</p>
</div>

### 主定理的三个常用情形

<div class="exam-body" v-pre>
<p>考虑 <span class="tex-math">T(n)=aT(n/b)+f(n)</span>，其中 <span class="tex-math">a\ge 1,b&gt;1</span> 为常数，<span class="tex-math">T(1)=\Theta(1)</span>，<span class="tex-math">f</span> 最终非负。记 <span class="tex-math">p=\log_b a</span>，先估算叶子数 <span class="tex-math">n^p</span>。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>对某个 <span class="tex-math">\varepsilon&gt;0</span>，若 <span class="tex-math">f(n)=O(n^{p-\varepsilon})</span>，则叶子占主要开销，<span class="tex-math">T(n)=\Theta(n^p)</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>若 <span class="tex-math">f(n)=\Theta(n^p)</span>，每层代价同阶，共有 <span class="tex-math">\Theta(\log n)</span> 层，故 <span class="tex-math">T(n)=\Theta(n^p\log n)</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>对某个 <span class="tex-math">\varepsilon&gt;0</span>，若 <span class="tex-math">f(n)=\Omega(n^{p+\varepsilon})</span> 且充分大的 <span class="tex-math">n</span> 上有 <span class="tex-math">af(n/b)\le cf(n)</span>，其中 <span class="tex-math">0&lt;c&lt;1</span>，则 <span class="tex-math">T(n)=\Theta(f(n))</span>。</p>
</dd>
</dl>
<p><strong>例。</strong> 令 <span class="tex-math">T(n)=2T(n/2)+n\log_2 n</span>，<span class="tex-math">n=2^k</span>。额外的对数因子不足以满足第三种情形的多项式差距。直接求和，第 <span class="tex-math">i</span> 层的合并开销为 <span class="tex-math">n(k-i)</span>，前 <span class="tex-math">k</span> 层共 <span class="tex-math">nk(k+1)/2</span>，再加叶子得到 <span class="tex-math">\Theta(n\log^2 n)</span>。</p>
</div>

## 二、排序的代价取决于键的表示

<div class="exam-body" v-pre>
<p><strong>希尔排序。</strong> 一次步长为 <span class="tex-math">h</span> 的操作把下标按模 <span class="tex-math">h</span> 分组，对各组做插入排序。按递减步长处理，最后一步取 <span class="tex-math">1</span>。例如对 <span class="tex-math">(8,5,3,1,4,2)</span> 先取 <span class="tex-math">h=3</span>，三对分别排好得到 <span class="tex-math">(1,4,2,8,5,3)</span>，再做普通插入排序。步长取小于 <span class="tex-math">n</span> 的 <span class="tex-math">2^k-1</span> 并降序使用时，最坏时间上界为 <span class="tex-math">O(n^{3/2})</span>，换步长后需要重新分析。</p>
<p><strong>低位优先基数排序。</strong> 每一趟对一位作稳定排序。同一高位内的相对次序得以保留，因此做完 <span class="tex-math">j</span> 趟后，低 <span class="tex-math">j</span> 位组成的整数已经有序。对 <span class="tex-math">b</span> 位无符号整数每趟取 <span class="tex-math">r</span> 位，用计数排序的代价为 <span class="tex-math tex-display">\Theta\!\left(\left\lceil b/r\right\rceil(n+2^r)\right).</span> 例如 <span class="tex-math">n=2^{16}</span>，<span class="tex-math">b=32</span> 时取 <span class="tex-math">r=16</span> 需要两趟和 <span class="tex-math">2^{16}</span> 个桶。若只做一趟，桶数会增到 <span class="tex-math">2^{32}</span>。比较排序的决策树下界不直接适用于这种能按位寻址的方法。</p>
</div>

## 三、散列表的两种装载因子约束

<div class="exam-body" v-pre>
<p>设表有 <span class="tex-math">m</span> 个槽，存入 <span class="tex-math">n</span> 个键，<span class="tex-math">\alpha=n/m</span>。拉链法允许 <span class="tex-math">\alpha&gt;1</span>，在简单均匀散列假设下，查找的期望时间为 <span class="tex-math">O(1+\alpha)</span>。开放寻址把键存在槽内，下面假设 <span class="tex-math">\alpha&lt;1</span>，探查序列为均匀随机排列，且只有插入没有删除。</p>
<p>一次失败查找至少探查 <span class="tex-math">i+1</span> 次的概率至多为 <span class="tex-math">\alpha^i</span>。按尾概率求和得期望至多 <span class="tex-math">1/(1-\alpha)</span>。若已存各键被查询的概率相等，成功查找重走该键插入时的探查序列，故对 <span class="tex-math">0&lt;\alpha&lt;1</span> 有 <span class="tex-math tex-display">\mathbb E[X]\le \frac{1}{n}\sum_{i=0}^{n-1}\frac{m}{m-i}
 \le \frac{1}{\alpha}\ln\frac{1}{1-\alpha}.</span> 装满四分之三时，两种上界依次为 <span class="tex-math">4</span> 和 <span class="tex-math">\frac{4}{3}\ln 4\approx1.85</span>。实际采用线性探查时会出现聚集，不能直接套用均匀探查的概率假设。</p>
</div>

## 四、红黑树与 B 树

### 沿插入路径检查红黑树

<div class="exam-body" v-pre>
<p>把空子树视为黑色哨兵。每个结点非红即黑，根为黑色，红结点的孩子必须为黑色。从任一结点到后代哨兵的每条路径含相同数量的黑结点。黑高 <span class="tex-math">b(x)</span> 不计 <span class="tex-math">x</span> 本身，计入终点哨兵。归纳可得以 <span class="tex-math">x</span> 为根的子树至少有 <span class="tex-math">2^{b(x)}-1</span> 个内部结点。最长路径上至多隔一个结点就有一个黑结点，故 <span class="tex-math">h\le 2\log_2(n+1)</span>。</p>
<p>按二叉搜索树规则插入红结点 <span class="tex-math">z</span>。若父为黑，已经完成。若父为红且为祖父的左孩子，分三步检查，另一侧对称。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>叔叔为红时，父与叔变黑，祖父变红，令 <span class="tex-math">z</span> 指向祖父继续检查。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>叔叔为黑且 <span class="tex-math">z</span> 为右孩子时，先左旋父结点，把折线化为直线。此时把旧父当作新的 <span class="tex-math">z</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>叔叔为黑且 <span class="tex-math">z</span> 为左孩子时，父变黑，祖父变红，右旋祖父。最后保证根为黑。</p>
</dd>
</dl>
<p><strong>例。</strong> 依次插入 <span class="tex-math">10,5,8</span>。先在 <span class="tex-math">5</span> 处左旋，再将 <span class="tex-math">8</span> 染黑、<span class="tex-math">10</span> 染红并在 <span class="tex-math">10</span> 处右旋。结果根为 <span class="tex-math">8</span>，左右孩子分别为红色 <span class="tex-math">5,10</span>。左旋时将右孩子的左子树交给旧根作右子树，这一步保持中序次序。</p>
</div>

### 按最小度数估计 B 树高度

<div class="exam-body" v-pre>
<p>最小度数 <span class="tex-math">t\ge2</span>。非根结点有 <span class="tex-math">t-1</span> 至 <span class="tex-math">2t-1</span> 个键，内部结点的孩子数比键数多一。非空树的根至少一个键，所有叶子等深。令高度 <span class="tex-math">h</span> 按根到叶的边数计，则 <span class="tex-math tex-display">n\ge 1+2(t-1)\sum_{j=0}^{h-1}t^j=2t^h-1,
 \qquad h\le\log_t\frac{n+1}{2}.</span> 自顶向下插入时，在进入满孩子前先把其中位键提到父结点，两侧各留 <span class="tex-math">t-1</span> 个键。若根已满，先分裂根并产生新根。</p>
</div>

## 五、用 FFT 做线性卷积

<div class="exam-body" v-pre>
<p>取 <span class="tex-math">\omega_N=\exp(2\pi i/N)</span>，<span class="tex-math">A(x)=\sum_{j=0}^{N-1}a_jx^j</span>。离散傅里叶变换给出 <span class="tex-math">y_k=A(\omega_N^k)</span>。逆变换使用负指数并除以 <span class="tex-math">N</span>。将偶次和奇次系数分别组成 <span class="tex-math">E,O</span>，则 <span class="tex-math">A(x)=E(x^2)+xO(x^2)</span>。对二的幂 <span class="tex-math">N</span>，每对输出共享两个递归结果， <span class="tex-math tex-display">y_k=E(\omega_{N/2}^k)+\omega_N^k O(\omega_{N/2}^k),\qquad
 y_{k+N/2}=E(\omega_{N/2}^k)-\omega_N^k O(\omega_{N/2}^k)</span> 其中 <span class="tex-math">0\le k&lt;N/2</span>。递推式为 <span class="tex-math">T(N)=2T(N/2)+\Theta(N)</span>，所以总时间为 <span class="tex-math">\Theta(N\log N)</span>。</p>
<p>长度分别为 <span class="tex-math">u,v</span> 的序列做线性卷积，先补零到不小于 <span class="tex-math">u+v-1</span> 的二次幂。将两组变换结果逐点相乘，再作逆变换。例如 <span class="tex-math">(1,2,3)</span> 与 <span class="tex-math">(2,1)</span> 对应 <span class="tex-math">(1+2x+3x^2)(2+x)=2+5x+8x^2+3x^3</span>，应得 <span class="tex-math">(2,5,8,3)</span>。长度不足时，高次系数会循环叠回低次项。</p>
</div>

## 六、贪心证明中的交换步骤

<div class="exam-body" v-pre>
<p>给定一组左闭右开的正长度活动区间，求最多能安排多少个互不重叠的活动。按结束时间排序，每次选与已选活动相容且结束最早的活动 <span class="tex-math">g</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设某个最优安排按时间的第一个活动为 <span class="tex-math">a</span>。由于 <span class="tex-math">g</span> 结束不晚于 <span class="tex-math">a</span>，把 <span class="tex-math">a</span> 换成 <span class="tex-math">g</span> 后，其余活动仍能安排，数量不变。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>从 <span class="tex-math">g</span> 的结束时刻起，仅保留开始时间不早于它的区间。若最优安排的剩余部分可以改进，则原安排也可以改进，矛盾。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>对剩余活动数归纳即可。排序耗时 <span class="tex-math">O(n\log n)</span>，之后只扫描一次。</p>
</dd>
</dl>
<p><strong>自检。</strong> 若改为最大化总收益，两个短活动 <span class="tex-math">[0,1),[1,2)</span> 各值 <span class="tex-math">1</span>，长活动 <span class="tex-math">[0,2)</span> 值 <span class="tex-math">3</span>。最早结束策略只得到 <span class="tex-math">2</span>。第一步交换能保证活动数量，却无法保证总收益。</p>
</div>
