---
pageClass: material-page
title: "群的自同构群"
---

# 群的自同构群

<div class="exam-links">

[全部资料](/materials/) · [近世代数（含 H）](/math/abstract-algebra/) · [下载 PDF（122 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/math-topics/pdf/automorphism-groups.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/math-topics/automorphism-groups.tex)

</div>

> **课程笔记**　从生成元的像计算循环群、二面体群、四元数群及对称群与交错群的自同构，详解六个字母的例外。 据匿名同学英文笔记译写，重排群表与共轭类表，补充证明和勘误。

<div class="exam-body" v-pre>
<p>据匿名同学英文笔记整理。记 <span class="tex-math">C_n</span> 为 <span class="tex-math">n</span> 阶循环群，<span class="tex-math">D_n</span> 为 <span class="tex-math">2n</span> 阶二面体群。复合从右向左读。重要的两个同态是共轭作用 <span class="tex-math">g\mapsto c_g</span> 和自同构在特征子群上的限制。前者的核为中心，故 <span class="tex-math tex-display">\operatorname{Inn}(G)\cong G/Z(G),\qquad
\operatorname{Out}(G)=\operatorname{Aut}(G)/\operatorname{Inn}(G).</span></p>
</div>

## 一、从生成元的像计算小群

<div class="exam-body" v-pre>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: left;"><span class="tex-math">G</span></th>
<th style="text-align: left;"><span class="tex-math">\operatorname{Aut}(G)</span></th>
<th style="text-align: left;">计算依据</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><span class="tex-math">C_n</span></td>
<td style="text-align: left;"><span class="tex-math">(\mathbb{Z}/n\mathbb{Z})^\times</span></td>
<td style="text-align: left;">生成元须映到生成元</td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">C_p^d</span>，<span class="tex-math">p</span> 素</td>
<td style="text-align: left;"><span class="tex-math">\operatorname{GL}_d(\mathbb F_p)</span></td>
<td style="text-align: left;">加法同态自动线性</td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">C_2^2</span></td>
<td style="text-align: left;"><span class="tex-math">S_3</span></td>
<td style="text-align: left;">任选不同的两个非零向量作基</td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">C_8</span></td>
<td style="text-align: left;"><span class="tex-math">C_2^2</span></td>
<td style="text-align: left;">模八的单位由 <span class="tex-math">3,5</span> 生成</td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">C_9</span></td>
<td style="text-align: left;"><span class="tex-math">C_6</span></td>
<td style="text-align: left;"><span class="tex-math">2</span> 在模九下的阶为六</td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">C_2\times C_4</span></td>
<td style="text-align: left;"><span class="tex-math">D_4</span></td>
<td style="text-align: left;">见下表</td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">D_n</span>，<span class="tex-math">n\ge3</span></td>
<td style="text-align: left;"><span class="tex-math">C_n\rtimes(\mathbb{Z}/n\mathbb{Z})^\times</span></td>
<td style="text-align: left;">旋转与反射分别处理</td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">Q_8</span></td>
<td style="text-align: left;"><span class="tex-math">S_4</span></td>
<td style="text-align: left;">立方体的四条体对角线</td>
</tr>
</tbody>
</table>
</div>
<p><span class="exam-errata">（勘误：原笔记的素数阶特例漏了乘法群符号。<span class="tex-math">\operatorname{Aut}(C_p)\cong\mathbb F_p^\times</span>，阶为 <span class="tex-math">p-1</span>。）</span></p>
</div>

### 直积与分块写法

<div class="exam-body" v-pre>
<p>对有限阿贝尔群的直和 <span class="tex-math">\bigoplus_j G_j</span>，取第 <span class="tex-math">j</span> 个分量的嵌入和第 <span class="tex-math">i</span> 个分量的投影，就把自同态写成矩阵 <span class="tex-math">(f_{ij})</span>，其中 <span class="tex-math">f_{ij}\in\operatorname{Hom}(G_j,G_i)</span>。可逆矩阵给出全体自同构。若两个分量阶互素，则交叉项必为零。</p>
<p>原笔记还列出有限群直积的分块公式。设 <span class="tex-math">G,H</span> 没有同构的非平凡直因子，则自同构可写成 <span class="tex-math tex-display">(g,h)\longmapsto\bigl(\alpha(g)\beta(h),\gamma(g)\delta(h)\bigr),</span> 其中 <span class="tex-math">\alpha,\delta</span> 分别是 <span class="tex-math">G,H</span> 的自同构，<span class="tex-math">\beta:H\to Z(G)</span>、<span class="tex-math">\gamma:G\to Z(H)</span> 为同态。这里直因子条件很重要，例如 <span class="tex-math">G=H</span> 时，交换两分量的自同构对角项均平凡。以下具体计算可以直接从生成元完成。</p>
<h3 class="unnumbered" id="例子-c_2times-c_4">例子 <span class="tex-math">C_2\times C_4</span></h3>
<p>取加法生成元 <span class="tex-math">a,b</span>，阶分别是二和四。<span class="tex-math">2b</span> 是所有四阶元的二倍，故自同构固定 <span class="tex-math">2b</span>。<span class="tex-math">a</span> 的像只能为 <span class="tex-math">a</span> 或 <span class="tex-math">a+2b</span>，<span class="tex-math">b</span> 的像可取任一四阶元。每种搭配都生成全群，恰有八种。</p>
<div class="center">
<table>
<tbody>
<tr>
<td style="text-align: left;"><span class="tex-math">a</span> 的像</td>
<td style="text-align: center;"><span class="tex-math">a</span></td>
<td style="text-align: center;"><span class="tex-math">a</span></td>
<td style="text-align: center;"><span class="tex-math">a</span></td>
<td style="text-align: center;"><span class="tex-math">a</span></td>
<td style="text-align: center;"><span class="tex-math">a+2b</span></td>
<td style="text-align: center;"><span class="tex-math">a+2b</span></td>
<td style="text-align: center;"><span class="tex-math">a+2b</span></td>
<td style="text-align: center;"><span class="tex-math">a+2b</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">b</span> 的像</td>
<td style="text-align: center;"><span class="tex-math">b</span></td>
<td style="text-align: center;"><span class="tex-math">a+b</span></td>
<td style="text-align: center;"><span class="tex-math">a+3b</span></td>
<td style="text-align: center;"><span class="tex-math">3b</span></td>
<td style="text-align: center;"><span class="tex-math">b</span></td>
<td style="text-align: center;"><span class="tex-math">a+b</span></td>
<td style="text-align: center;"><span class="tex-math">a+3b</span></td>
<td style="text-align: center;"><span class="tex-math">3b</span></td>
</tr>
<tr>
<td style="text-align: left;">自同构的阶</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">2</td>
<td style="text-align: center;">2</td>
<td style="text-align: center;">2</td>
<td style="text-align: center;">2</td>
<td style="text-align: center;">4</td>
<td style="text-align: center;">4</td>
<td style="text-align: center;">2</td>
</tr>
</tbody>
</table>
</div>
<p>取 <span class="tex-math">\rho(a)=a+2b,\ \rho(b)=a+b</span>，<span class="tex-math">\psi(a)=a,\ \psi(b)=a+b</span>。直接计算得 <span class="tex-math">\rho^2(a)=a,\ \rho^2(b)=3b</span>，且 <span class="tex-math">\psi^2=1,\ \psi\rho\psi=\rho^{-1}</span>。因 <span class="tex-math">\psi\notin\langle\rho\rangle</span>，两者生成八阶群，故为 <span class="tex-math">D_4</span>。</p>
</div>

## 二、有限和无限二面体群

<div class="exam-body" v-pre>
<p>当 <span class="tex-math">n\ge3</span> 时，<span class="tex-math">D_n=\langle a,b\mid a^n=b^2=1,\ bab=a^{-1}\rangle</span>。旋转子群外全是二阶元，故 <span class="tex-math">a</span> 必须映到 <span class="tex-math">a^r</span>，其中 <span class="tex-math">\gcd(r,n)=1</span>。为生成全群，<span class="tex-math">b</span> 的像必须形如 <span class="tex-math">a^s b</span>。反之这些选取保持所有关系，且生成全群，所以都给出自同构 <span class="tex-math">\psi_{r,s}</span>。复合律为 <span class="tex-math tex-display">\psi_{r,s}\psi_{u,v}=\psi_{ru,s+rv}.</span> 这正是仿射映射 <span class="tex-math">t\mapsto rt+s</span> 的复合律，故 <span class="tex-math tex-display">\operatorname{Aut}(D_n)\cong C_n\rtimes(\mathbb{Z}/n\mathbb{Z})^\times .</span> <span class="tex-math">n=3,4,6</span> 时单位群只有 <span class="tex-math">\pm1</span>，于是自同构群就是 <span class="tex-math">D_n</span>。<span class="tex-math">D_2\cong C_2^2</span> 需单列，其自同构群为 <span class="tex-math">S_3</span>。</p>
<p>无限二面体群 <span class="tex-math">D_\infty=C_2*C_2=\langle u,v\mid u^2=v^2=1\rangle</span> 中令 <span class="tex-math">a=uv,b=v</span>，则 <span class="tex-math">bab=a^{-1}</span>。除单位元外，<span class="tex-math">\langle a\rangle</span> 中所有元素均为无限阶，外面全为二阶，故 <span class="tex-math">\langle a\rangle</span> 是特征子群。上面的公式仍然适用，此时 <span class="tex-math">s\in\mathbb{Z},\ r=\pm1</span>，所以 <span class="tex-math">\operatorname{Aut}(D_\infty)\cong\mathbb{Z}\rtimes C_2\cong D_\infty</span>。</p>
</div>

## 三、四元数群与立方体

<div class="exam-body" v-pre>
<p>在 <span class="tex-math">Q_8=\{\pm1,\pm i,\pm j,\pm k\}</span> 中有 <span class="tex-math">i^2=j^2=k^2=ijk=-1</span>。自同构固定 <span class="tex-math">1,-1</span>，可以把 <span class="tex-math">i</span> 映到六个四阶元之一，再把 <span class="tex-math">j</span> 映到与 <span class="tex-math">i</span> 的像不在同一循环子群中的四个元素之一，<span class="tex-math">k</span> 的像随之确定。每种选择都保持关系。故自同构群阶为 <span class="tex-math">6\cdot4=24</span>。</p>
</div>

### 几何解释

<div class="exam-body" v-pre>
<p>将六个面心对应于三维空间中沿坐标轴的六个单位向量，分别标作 <span class="tex-math">\pm i,\pm j,\pm k</span>，并用 <span class="tex-math">ij=k</span> 选定定向。选 <span class="tex-math">i,j</span> 的像就是选一对有序的垂直面法向，第三个方向由右手法则确定。由此恰得立方体的全部保向旋转。</p>
<p>旋转置换四条体对角线。若一个旋转把每条对角线都映到自身，它在各对角线方向上的特征值是 <span class="tex-math">\pm1</span>。不同对角线不垂直，保持内积迫使符号相同。旋转的行列式为正，故只能是恒等。这给出到 <span class="tex-math">S_4</span> 的单射，两边同为二十四阶，所以同构。</p>
</div>

### 代数解释

<div class="exam-body" v-pre>
<p>自同构置换 <span class="tex-math">\langle i\rangle,\langle j\rangle,\langle k\rangle</span> 三个子群，得满同态到 <span class="tex-math">S_3</span>，核是四种符号变化 <span class="tex-math tex-display">i\mapsto\epsilon i,\quad j\mapsto\delta j,\quad
k\mapsto\epsilon\delta k,\qquad \epsilon,\delta\in\{1,-1\}.</span> 核同构于 <span class="tex-math">V=C_2^2</span>。对每个三轴置换 <span class="tex-math">\pi</span>，令 <span class="tex-math">e_1=i,e_2=j,e_3=k</span>，取提升 <span class="tex-math">e_l\mapsto\operatorname{sgn}(\pi)e_{\pi(l)}</span>。这样保持乘法，且提升与复合相容，得到补群 <span class="tex-math">S_3</span>。它忠实地轮换核的三个非单位元。这与 <span class="tex-math">S_4</span> 中一个点的稳定子对三个双对换的共轭作用相同，故 <span class="tex-math">\operatorname{Aut}(Q_8)\cong V\rtimes S_3\cong S_4</span>。 <span class="exam-errata">（勘误：原笔记把映满 <span class="tex-math">S_3</span> 的补群写成三阶群。上面的带符号置换给出六阶补群。）</span></p>
</div>

## 四、对称群的自同构

### 保持对换的自同构都是内自同构

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">n\ge3</span>。<span class="tex-math">(1\,i)</span>，<span class="tex-math">2\le i\le n</span>，生成 <span class="tex-math">S_n</span>。若它们的像仍为对换，由于其中任意两个的乘积阶为三，相应的两条边必有公共端点。两两相交的边族若没有公共端点，只能组成一个三角形。三角形的三个对换只能生成三个字母上的对称群，不能作为 <span class="tex-math">n\ge4</span> 时全群的生成元。<span class="tex-math">n=3</span> 时两条边本就有公共端点。于是这些像可以统一写成 <span class="tex-math">(a_1\,a_i)</span>。取 <span class="tex-math">\sigma(i)=a_i</span>，在生成元上比较便知该自同构等于 <span class="tex-math">c_\sigma</span>。</p>
</div>

### 何时必须保持对换

<div class="exam-body" v-pre>
<p><span class="tex-math">k</span> 个互不相交的对换的乘积组成一个共轭类，大小为 <span class="tex-math tex-display">\frac{n!}{2^k k!(n-2k)!}.</span> 自同构保持元素的阶和共轭类大小，故对换若映到这种乘积，则 <span class="tex-math tex-display">\frac{(n-2)!}{(n-2k)!}=2^{k-1}k! .</span> 对 <span class="tex-math">k\ge2</span>，左端随 <span class="tex-math">n</span> 严格增加。<span class="tex-math">k=2</span> 时要求 <span class="tex-math">(n-2)(n-3)=4</span>，无整数解。<span class="tex-math">k=3</span> 时恰有 <span class="tex-math">n=6</span>。<span class="tex-math">k\ge4</span> 时，取最小的 <span class="tex-math">n=2k</span> 已有 <span class="tex-math">(2k-2)!&gt;2^{k-1}k!</span>，可从 <span class="tex-math">k=4</span> 起归纳。故 <span class="tex-math">n\ge3,\ n\ne6</span> 时 <span class="tex-math">\operatorname{Aut}(S_n)=\operatorname{Inn}(S_n)\cong S_n</span>。<span class="tex-math">S_1,S_2</span> 的自同构群均平凡。</p>
</div>

## 五、交错群的自同构

### 保持三轮换的自同构

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">n\ge4</span>。<span class="tex-math">u_i=(1\,2\,i)</span>，<span class="tex-math">3\le i\le n</span>，生成 <span class="tex-math">A_n</span>。事实上共轭这些生成元可得含 <span class="tex-math">1</span> 或 <span class="tex-math">2</span> 的其他三轮换，再用 <span class="tex-math">(1\,a\,b)(1\,b\,c)=(a\,b\,c)</span> 即可。设 <span class="tex-math">v_i</span> 为它们的像，且均为三轮换。对 <span class="tex-math">i\ne j</span>，<span class="tex-math">u_i u_j=(1\,i)(2\,j)</span> 的阶为二，故 <span class="tex-math">v_i,v_j</span> 的支集恰好交于两点，并在公共边上给出相同的方向。</p>
<p>写 <span class="tex-math">v_3=(a\,b\,c)</span>，<span class="tex-math">v_4=(a\,b\,d)</span>。若另一个 <span class="tex-math">v_i</span> 不含 <span class="tex-math">a</span>，则它必须包含 <span class="tex-math">b,c,d</span>，而在两条公共边上都要从 <span class="tex-math">b</span> 出发，这是不可能的。不含 <span class="tex-math">b</span> 时同理。故所有 <span class="tex-math">v_i</span> 都有形式 <span class="tex-math">(a\,b\,a_i)</span>。令 <span class="tex-math">\sigma(1)=a,\ \sigma(2)=b,\ \sigma(i)=a_i</span>，原自同构就是 <span class="tex-math">c_\sigma</span> 在 <span class="tex-math">A_n</span> 上的限制。置换若与所有三轮换交换，便保持每个三元子集，从而固定各点。因此这个 <span class="tex-math">\sigma</span> 唯一。</p>
</div>

### 三轮换共轭类的大小

<div class="exam-body" v-pre>
<p><span class="tex-math">k</span> 个互不相交的三轮换的乘积在 <span class="tex-math">S_n</span> 中的共轭类大小为 <span class="tex-math tex-display">\frac{n!}{3^k k!(n-3k)!}.</span> 若中心化子含奇置换，则这一共轭类在 <span class="tex-math">A_n</span> 中仍是一个类。<span class="tex-math">k=1,n\ge5</span> 时，可交换两个不动点。<span class="tex-math">k\ge2</span> 时，轮换 <span class="tex-math">(a\,b\,c),(d\,e\,f)</span> 可由奇置换 <span class="tex-math">(a\,d)(b\,e)(c\,f)</span> 互换且保持乘积。</p>
<p>比较上述大小与单个三轮换的类大小，得到 <span class="tex-math">(n-3)!/(n-3k)!=3^{k-1}k!</span>。当 <span class="tex-math">k=2</span> 时只有 <span class="tex-math">n=6</span>，<span class="tex-math">k\ge3</span> 时最小左端 <span class="tex-math">(3k-3)!</span> 已超过右端。<span class="tex-math">n=4</span> 时所有三阶元本来都是三轮换。于是 <span class="tex-math tex-display">\operatorname{Aut}(A_n)\cong S_n\quad(n\ge4,\ n\ne6).</span> 另有 <span class="tex-math">\operatorname{Aut}(A_1)=\operatorname{Aut}(A_2)=1</span>，<span class="tex-math">\operatorname{Aut}(A_3)\cong C_2</span>。</p>
</div>

## 六、六个字母的例外

### 构造外自同构

<div class="exam-body" v-pre>
<p>先在 <span class="tex-math">S_6</span> 中找一个六点上传递的 <span class="tex-math">120</span> 阶子群 <span class="tex-math">H</span>。原笔记给出两个办法。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">S_5</span> 的二十四个五轮换分属六个 Sylow <span class="tex-math">5</span> 子群。共轭作用传递，核是 <span class="tex-math">S_5</span> 的正规子群。若核非平凡，则包含 <span class="tex-math">A_5</span>，像阶至多二，不可能传递。因此得到所求的 <span class="tex-math">H\cong S_5</span>。这六点中每点的稳定子阶为 <span class="tex-math">120/6=20</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>射影直线 <span class="tex-math">\mathbb P^1(\mathbb F_5)=\mathbb F_5\cup\{\infty\}</span> 有六点。可逆矩阵按分式线性变换 <span class="tex-math">z\mapsto(az+b)/(cz+d)</span> 作用其上，核为标量矩阵。所得群 <span class="tex-math">\operatorname{PGL}_2(\mathbb F_5)</span> 作用传递，阶为 <span class="tex-math">(25-1)(25-5)/4=120</span>。</p>
</dd>
</dl>
<p><span class="tex-math">S_6</span> 作用于六个左陪集 <span class="tex-math">S_6/H</span>。核是包含在 <span class="tex-math">H</span> 内的正规子群，只能平凡。给陪集编号就得到一个自同构 <span class="tex-math">\theta</span>。<span class="tex-math">\theta(H)</span> 是一个点的稳定子，原来的 <span class="tex-math">H</span> 却传递，二者不共轭，故 <span class="tex-math">\theta</span> 是外自同构。 <span class="exam-errata">（勘误：原笔记一处把 <span class="tex-math">H</span> 写成正规子群。这里 <span class="tex-math">H</span> 是指数六的子群，所有共轭的交平凡。）</span></p>
</div>

### 外自同构怎样置换共轭类

<div class="exam-body" v-pre>
<p>由第四节，外自同构必须把对换和三个互不相交对换的乘积互换。两种外自同构之差保持对换，所以外自同构仅有一个陪集。用第一种构造，<span class="tex-math">H</span> 的三阶元不可能固定原六点中的任一点，因为点稳定子阶为二十。因此 <span class="tex-math">H</span> 不含单个三轮换，单个三轮换在陪集上无不动点。再看六阶元的立方，就能区分两个六阶类。<span class="tex-math">A_6</span> 是导群，因而自同构保持奇偶性。</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: left;">代表元</th>
<th style="text-align: right;">阶</th>
<th style="text-align: right;">类大小</th>
<th style="text-align: center;">符号</th>
<th style="text-align: left;">外自同构作用后的类型</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><span class="tex-math">(1\,2\,3\,4\,5\,6)</span></td>
<td style="text-align: right;">6</td>
<td style="text-align: right;">120</td>
<td style="text-align: center;"><span class="tex-math">-</span></td>
<td style="text-align: left;"><span class="tex-math">(1\,2\,3)(4\,5)</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">(1\,2\,3)(4\,5)</span></td>
<td style="text-align: right;">6</td>
<td style="text-align: right;">120</td>
<td style="text-align: center;"><span class="tex-math">-</span></td>
<td style="text-align: left;"><span class="tex-math">(1\,2\,3\,4\,5\,6)</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">(1\,2\,3\,4\,5)</span></td>
<td style="text-align: right;">5</td>
<td style="text-align: right;">144</td>
<td style="text-align: center;"><span class="tex-math">+</span></td>
<td style="text-align: left;">保持</td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">(1\,2\,3\,4)</span></td>
<td style="text-align: right;">4</td>
<td style="text-align: right;">90</td>
<td style="text-align: center;"><span class="tex-math">-</span></td>
<td style="text-align: left;">保持</td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">(1\,2\,3\,4)(5\,6)</span></td>
<td style="text-align: right;">4</td>
<td style="text-align: right;">90</td>
<td style="text-align: center;"><span class="tex-math">+</span></td>
<td style="text-align: left;">保持</td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">(1\,2\,3)</span></td>
<td style="text-align: right;">3</td>
<td style="text-align: right;">40</td>
<td style="text-align: center;"><span class="tex-math">+</span></td>
<td style="text-align: left;"><span class="tex-math">(1\,2\,3)(4\,5\,6)</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">(1\,2\,3)(4\,5\,6)</span></td>
<td style="text-align: right;">3</td>
<td style="text-align: right;">40</td>
<td style="text-align: center;"><span class="tex-math">+</span></td>
<td style="text-align: left;"><span class="tex-math">(1\,2\,3)</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">(1\,2)</span></td>
<td style="text-align: right;">2</td>
<td style="text-align: right;">15</td>
<td style="text-align: center;"><span class="tex-math">-</span></td>
<td style="text-align: left;"><span class="tex-math">(1\,2)(3\,4)(5\,6)</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">(1\,2)(3\,4)(5\,6)</span></td>
<td style="text-align: right;">2</td>
<td style="text-align: right;">15</td>
<td style="text-align: center;"><span class="tex-math">-</span></td>
<td style="text-align: left;"><span class="tex-math">(1\,2)</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">(1\,2)(3\,4)</span></td>
<td style="text-align: right;">2</td>
<td style="text-align: right;">45</td>
<td style="text-align: center;"><span class="tex-math">+</span></td>
<td style="text-align: left;">保持</td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">1</span></td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">1</td>
<td style="text-align: center;"><span class="tex-math">+</span></td>
<td style="text-align: left;">保持</td>
</tr>
</tbody>
</table>
</div>
</div>

### 一个二阶的外自同构

<div class="exam-body" v-pre>
<p>原笔记给出的具体选取为 <span class="tex-math tex-display">\begin{aligned}
\psi(1\,2)&amp;=(1\,5)(2\,3)(4\,6),&amp;
\psi(1\,3)&amp;=(1\,4)(2\,6)(3\,5),\\
\psi(1\,4)&amp;=(1\,3)(2\,4)(5\,6),&amp;
\psi(1\,5)&amp;=(1\,2)(3\,6)(4\,5),\\
\psi(1\,6)&amp;=(1\,6)(2\,5)(3\,4).
\end{aligned}</span> 验证时可先用 <span class="tex-math">(i\,j)=(1\,i)(1\,j)(1\,i)</span> 求相邻对换的像。依次得到 <span class="tex-math tex-display">\begin{aligned}
t_1&amp;=(1\,5)(2\,3)(4\,6),&amp;
t_2&amp;=(1\,2)(3\,4)(5\,6),\\
t_3&amp;=(1\,6)(2\,3)(4\,5),&amp;
t_4&amp;=(1\,5)(2\,6)(3\,4),\\
t_5&amp;=(1\,4)(2\,3)(5\,6).
\end{aligned}</span> 直接相乘可验 <span class="tex-math">t_i^2=1</span>，<span class="tex-math">(t_it_{i+1})^3=1</span>，<span class="tex-math">|i-j|\ge2</span> 时 <span class="tex-math">t_it_j=t_jt_i</span>，所以由相邻对换的表示确实给出同态。将上面五个三重对换再代入，依次回到 <span class="tex-math">(1\,i)</span>，故 <span class="tex-math">\psi^2=1</span>。从而 <span class="tex-math tex-display">\operatorname{Aut}(S_6)\cong S_6\rtimes C_2,\qquad
\operatorname{Out}(S_6)\cong C_2 .</span> 若一个自同构 <span class="tex-math">\alpha</span> 与所有内自同构交换，则 <span class="tex-math">c_{\alpha(g)}=\alpha c_g\alpha^{-1}=c_g</span>。<span class="tex-math">S_6</span> 中心平凡，故 <span class="tex-math">\alpha=1</span>。于是自同构群中心平凡，排除了直积 <span class="tex-math">S_6\times C_2</span>。</p>
<h3 class="unnumbered" id="限制到-a_6-与两个不同的扩张">限制到 <span class="tex-math">A_6</span> 与两个不同的扩张</h3>
<p>限制同态 <span class="tex-math">\operatorname{Aut}(S_6)\to\operatorname{Aut}(A_6)</span> 是单射。事实上，若 <span class="tex-math">\alpha</span> 在 <span class="tex-math">A_6</span> 上恒等，则对任意 <span class="tex-math">g\in S_6</span> 和 <span class="tex-math">a\in A_6</span>， <span class="tex-math">\alpha(g)a\alpha(g)^{-1}=gag^{-1}</span>。故 <span class="tex-math">g^{-1}\alpha(g)</span> 中心化 <span class="tex-math">A_6</span>，只能是单位元。第五节说明保持单个三轮换的自同构至多有 <span class="tex-math">720</span> 个，另一个可能的三阶类也只有一个，故 <span class="tex-math">\operatorname{Aut}(A_6)</span> 阶至多 <span class="tex-math">1440</span>。单射两端阶相等，因而是同构。</p>
<p>商去 <span class="tex-math">\operatorname{Inn}(A_6)</span> 后，奇置换的共轭和 <span class="tex-math">\psi</span> 的限制给出两个不同的二阶元。商群阶为四，故 <span class="tex-math">\operatorname{Out}(A_6)\cong C_2\times C_2</span>。但下面的正合列不分裂。 <span class="tex-math tex-display">1\longrightarrow A_6\longrightarrow\operatorname{Aut}(A_6)
\longrightarrow C_2\times C_2\longrightarrow1 .</span> 否则存在四元补群。经上述同构把补群看成 <span class="tex-math">\operatorname{Aut}(S_6)</span> 的子群，它包含一个由奇置换 <span class="tex-math">\gamma</span> 诱导的二阶元 <span class="tex-math">c_\gamma</span>，还包含一个与之交换的外自同构 <span class="tex-math">\rho</span>。中心平凡给出 <span class="tex-math">\gamma^2=1</span> 和 <span class="tex-math">\rho(\gamma)=\gamma</span>。奇的二阶置换只能是对换或三重对换，而 <span class="tex-math">\rho</span> 互换这两个共轭类，矛盾。</p>
</div>
