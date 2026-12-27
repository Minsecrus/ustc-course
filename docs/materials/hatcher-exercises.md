---
pageClass: material-page
title: "Hatcher 代数拓扑部分习题解答"
---

# Hatcher 代数拓扑部分习题解答

<div class="exam-links">

[全部资料](/materials/) · [代数拓扑](/math/algebraic-topology/) · [下载 PDF（257 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/math-topics/pdf/hatcher-exercises.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/math-topics/hatcher-exercises.tex)

</div>

> **习题解答**　按教材第 0 章及 1.1、1.2、1.3、1.A、2.1、2.2 节的题号整理同伦、基本群、覆盖与同调选解。 据匿名同学英文习题笔记译写，含补充推导、图示和勘误。按节列出缺题，部分题目只有提示，非官方答案。

<div class="exam-body" v-pre>
<p>据匿名同学英文笔记整理，题号沿用原笔记所用的 Allen Hatcher《Algebraic Topology》。这是配合教材阅读的选解。图形与记号以相应习题为准，原稿只给图、提示或参考线索的地方另行说明。整理时补入了一些计算和纠错。除特别说明外，同调取整数系数，<span class="tex-math">F_r</span> 表示秩为 <span class="tex-math">r</span> 的自由群。</p>
</div>

## 第 0 章　空间与同伦

<div class="exam-body" v-pre>
<p><strong>原稿略去</strong> 1–3、9–12、14–15、17、19–22、24–29。</p>
</div>

### 4–5　形变收缩的必要条件

<div class="exam-body" v-pre>
<p><strong>4.</strong> 记包含为 <span class="tex-math">i:A\hookrightarrow X</span>，同伦终点映射视为 <span class="tex-math">r:X\to A</span>。原同伦给出 <span class="tex-math">ir\simeq1_X</span>，限制到 <span class="tex-math">A</span> 给出 <span class="tex-math">ri\simeq1_A</span>，故 <span class="tex-math">r</span> 是同伦逆。</p>
<p><strong>5.</strong> 设 <span class="tex-math">F</span> 把 <span class="tex-math">X</span> 形变收缩到 <span class="tex-math">x_0</span>，并在全过程固定 <span class="tex-math">x_0</span>。对 <span class="tex-math">x_0</span> 的任意开邻域 <span class="tex-math">U</span>，<span class="tex-math">F^{-1}(U)</span> 包含 <span class="tex-math">\{x_0\}\times I</span>。由 <span class="tex-math">I</span> 的紧性，可取 <span class="tex-math">x_0</span> 的开邻域 <span class="tex-math">V\subset U</span> 满足 <span class="tex-math">V\times I\subset F^{-1}(U)</span>。限制 <span class="tex-math">F</span> 即得包含 <span class="tex-math">V\to U</span> 到常值映射的同伦。 <span class="exam-errata">（勘误：原稿取了中间映射 <span class="tex-math">f_{t_0}</span> 的逆。一般的形变收缩中它未必可逆。）</span></p>
</div>

### 6–8　几个反例与构造

<div class="exam-body" v-pre>
<p><strong>6.</strong> 原图中的 <span class="tex-math">X</span> 可以先沿竖线压到 <span class="tex-math">[0,1]\times\{0\}</span>，再在底边上缩到一点。若候选点的每个小邻域都遇到不同的局部道路分支，第 5 题排除了固定该点的收缩。对图中的 <span class="tex-math">Y</span>，原稿提示逐段把齿形部分移向中间折线，允许折线上的点在同伦中移动。中间折线同胚于 <span class="tex-math">\mathbb{R}</span>，故得可缩性。若有固定折线的形变收缩，再把折线缩到一点便与局部障碍矛盾。</p>
<p><strong>7.</strong> 原稿给出的构造思路是把底线 <span class="tex-math">[0,1)</span> 分为 <span class="tex-math">I_n=[1-2^{-n},1-2^{-n-1}]</span>，<span class="tex-math">n\ge0</span>，在各段接上逐渐变小的 Cantor 集的锥。把 <span class="tex-math">I_{n+1}</span> 上的点移向 <span class="tex-math">I_n</span>，把首段移向 <span class="tex-math">0</span>，各锥配合同伦移到底线。对 <span class="tex-math">X\times\mathbb{R}</span> 作一点紧化时，底线乘 <span class="tex-math">\mathbb{R}</span> 对应圆盘，再沿边缘附上一个锥。边界随锥转动可得到向圆盘的弱收缩，局部障碍仍由第 5 题判断。原稿没有展开紧化点处的连续性验证。</p>
<p><strong>8.</strong> 原稿仅给三室房屋示意图。沿高度分出三间房，通道从顶或底进入各层，通道旁另接竖壁。增加层数时重复这项构造。下图只标出各通道与层的关系。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/materials/hatcher-exercises-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</div>

### 13、16、18、23　同伦的显式写法

<div class="exam-body" v-pre>
<p><strong>13.</strong> 两个到 <span class="tex-math">A</span> 的形变收缩 <span class="tex-math">r_t^0,r_t^1</span> 可通过下列两参数族相连。 <span class="tex-math tex-display">r_t^s=\begin{cases}
r_t^0\circ r^1_{2st},&amp;0\le s\le1/2,\\
r^0_{2(1-s)t}\circ r_t^1,&amp;1/2\le s\le1.
\end{cases}</span> 两式在 <span class="tex-math">s=1/2</span> 处吻合。<span class="tex-math">t=1</span> 时至少有一个因子已把全空间映入 <span class="tex-math">A</span>，两个因子都逐点固定 <span class="tex-math">A</span>。</p>
<p><strong>16.</strong> 把 <span class="tex-math">S^\infty</span> 看成只有有限个非零坐标的单位向量，令 <span class="tex-math">T(x)=(0,x_1,x_2,\ldots)</span>。线段 <span class="tex-math">(1-t)x+tTx</span> 不过原点，可检查 <span class="tex-math">x</span> 的首个非零坐标。把它归一化就得恒等映射到 <span class="tex-math">T</span> 的同伦。<span class="tex-math">Tx</span> 与 <span class="tex-math">e_1</span> 正交，再把 <span class="tex-math">(1-t)Tx+te_1</span> 归一化就得收缩。每个有限维球面上的公式连续且彼此相容。</p>
<p><strong>18.</strong> 从接合参数的中点切开，得到 <span class="tex-math tex-display">S^m*S^n\cong(S^m\times D^{n+1})\cup_{S^m\times S^n}(D^{m+1}\times S^n)
=\partial(D^{m+1}\times D^{n+1})\cong S^{m+n+1}.</span> 也可用 <span class="tex-math">[x,y,t]\mapsto(\sqrt{1-t}\,x,\sqrt t\,y)</span> 直接给出同胚。</p>
<p><strong>23.</strong> 设 <span class="tex-math">A=X\cap Y</span>，题设各空间可缩，且相应包含具有同伦延拓性质。压缩可缩子空间 <span class="tex-math">A</span> 给出同伦等价，故 <span class="tex-math">X\cup Y\simeq(X/A)\vee(Y/A)</span>。两边商空间均可缩，楔点有同伦延拓性质，于是楔和可缩。</p>
</div>

## 第 1.1 节　基本群

<div class="exam-body" v-pre>
<p><strong>原稿略去</strong> 1、4、6–8、10–15、17–20。</p>
<p><strong>2–3.</strong> 对同端点道路 <span class="tex-math">h_1,h_2:x_0\to x_1</span>，按先左后右拼接记 <span class="tex-math">\beta_h([f])=[h f\bar h]</span>。相对端点同伦的道路给出同一变基点同构。比较两个同构，差别是由环路 <span class="tex-math">h_1\bar h_2</span> 诱导的内自同构。所以变基点同构与道路选择无关，当且仅当基点处基本群交换。反向只需比较任意环路与常值道路。 <span class="exam-errata">（勘误：第 2 题原稿只写了一个双向断言。两个变基点同构相等仅能推出差环路属于中心，例如圆周上的不同绕数可给出相同的同构。）</span></p>
<p><strong>5.</strong> <span class="tex-math">f:X\to Y</span> 零伦等价于它能延拓到 <span class="tex-math">CX</span>。同伦在 <span class="tex-math">X\times\{1\}</span> 取常值，故能通过商映射 <span class="tex-math">X\times I\to CX</span> 分解。反之把延拓与商映射复合即可。取 <span class="tex-math">X=S^1</span>，利用 <span class="tex-math">CS^1\cong D^2</span>，即得环路零伦和向圆盘延拓的等价性。</p>
<p><strong>9.</strong> 对单位法向 <span class="tex-math">u\in S^2</span>，沿 <span class="tex-math">u</span> 移动平面，找平分第一份体积的截距 <span class="tex-math">t(u)</span>，再把同一侧另外两份的体积组成连续映射 <span class="tex-math">S^2\to\mathbb{R}^2</span>。由 Borsuk–Ulam 定理，某对对径点的两个值相同，故三份都平分。若中位截距不唯一，可先给第一份体积加上 <span class="tex-math">\epsilon</span> 倍的正高斯密度，使中位截距唯一并连续。令 <span class="tex-math">\epsilon\downarrow0</span> 取收敛子列，有限正体积保证截距有界，平面的三维测度为零保证极限仍平分。</p>
<p><strong>16.</strong> 若 <span class="tex-math">r</span> 是收缩，则 <span class="tex-math">r_*i_*=1</span>。原稿只列了两项。第 (c) 项中 <span class="tex-math">i_*</span> 把非零群映成零。第 (f) 项中 <span class="tex-math">i_*:\mathbb{Z}\to\mathbb{Z}</span> 是乘二，任何左逆都需把 <span class="tex-math">2</span> 送到 <span class="tex-math">1</span>，不可能。</p>
</div>

## 第 1.2 节　van Kampen 定理

<div class="exam-body" v-pre>
<p><strong>原稿略去</strong> 1、7、16–17、19、22。</p>
</div>

### 2–6　凸集、图与补空间

<div class="exam-body" v-pre>
<p><strong>2.</strong> 非空凸集沿线段可缩，有限交仍凸。将题设覆盖分步并起来，每步检查交集道路连通，再应用 van Kampen 定理。</p>
<p><strong>3、6.</strong> <span class="tex-math">n\ge3</span> 时，<span class="tex-math">\mathbb{R}^n</span> 去掉 <span class="tex-math">k</span> 个点同伦等价于 <span class="tex-math">\bigvee_k S^{n-1}</span>，基本群平凡。对于闭离散点集，可取局部有限、两两不交的小球，把穿孔球径向压到边界。再填回所有 <span class="tex-math">n</span> 胞腔不会改变基本群。若未假设点集闭，可补作如下论证。离散点集 <span class="tex-math">A\subset\mathbb{R}^n</span> 至多可数。对补空间中的环路，先在 <span class="tex-math">\mathbb{R}^n</span> 中延拓到闭圆盘。把圆盘内部逐圈剖分成可数个三角形，靠近边界时网格直径趋零。依次微扰每个顶点的像，使它与任意一个或两个已选顶点张成的仿射空间都避开 <span class="tex-math">A</span>，并使各顶点自身也避开 <span class="tex-math">A</span>。这是可行的，因为每步只须避开可数个维数至多为二的真仿射子空间。扰动量取小于顶点到边界的距离。三角形上仿射延拓就避开了 <span class="tex-math">A</span>，在边界上取原环路。由原延拓的一致连续性，新映射连续，故环路零伦。</p>
<p><strong>4.</strong> <span class="tex-math">n</span> 条过原点的不同直线在单位球面上截出 <span class="tex-math">2n</span> 点。径向投影把补空间形变收缩到去掉这些点的 <span class="tex-math">S^2</span>，立体投影后是去掉 <span class="tex-math">2n-1</span> 点的平面，故基本群为 <span class="tex-math">F_{2n-1}</span>。</p>
<p><strong>5.</strong> 在连通图中取极大树 <span class="tex-math">T</span> 并压成一点，余下每条边给出一个圆和一个自由生成元。平面图也可以沿树接到各条非树边，再沿树返回，具体写出这些环路。</p>
</div>

### 8–11　粘合与收缩

<div class="exam-body" v-pre>
<p><strong>8.</strong> 两个环面各取一对生成元，沿公共圆粘合给出 <span class="tex-math tex-display">\pi_1(X)=\langle a,b,c,d\mid [a,b]=[c,d]=1,\ a=c\rangle
\cong\mathbb{Z}\times F_2 .</span></p>
<p><strong>9.</strong> 带一个边界的定向曲面中，边界环路为 <span class="tex-math">\prod_i[a_i,b_i]</span>，交换化后为零。若有到边界的收缩，交换化后仍应满足 <span class="tex-math">r_*i_*=1</span>，矛盾。对闭曲面的分离圆，限制到一侧即可应用此论证。题图中的非分离圆则可保留第一对生成元，把其余把手压去，再将环面投影到第一因子。 <span class="exam-errata">（勘误：一般单射交换化后未必单射，这里使用的是带左逆的单射。）</span></p>
<p><strong>10.</strong> 原图中的两弧拉直后，补空间可缩至删去两点的圆盘。边界绕两个缺点各一次，在交换化 <span class="tex-math">\mathbb{Z}^2</span> 中已非零，所以不零伦。</p>
<p><strong>11.</strong> 在映射环面中令 <span class="tex-math">t</span> 为基点沿高度方向形成的环路，选其方向使 <span class="tex-math tex-display">\pi_1(T_f)=\langle \pi_1(X),t\mid t\alpha t^{-1}=f_*(\alpha),\ \alpha\in\pi_1(X)\rangle .</span> 把一条环路沿柱体移到另一端，竖直的两个边恰给出 <span class="tex-math">t,t^{-1}</span>。由 van Kampen 定理得到上述表示。当 <span class="tex-math">f_*</span> 是自同构时结果为 <span class="tex-math">\pi_1(X)\rtimes_{f_*}\mathbb{Z}</span>。 <span class="exam-errata">（勘误：一般自映射的映射环面未必是纤维丛，原稿的半直积结论需附加条件。）</span></p>
</div>

### 12–15　从附着词读出群

<div class="exam-body" v-pre>
<p><strong>12.</strong> <span class="tex-math">X\simeq S^1\vee S^1\vee S^2</span>，所以 <span class="tex-math">\pi_1(X)=F_2</span>。另一空间 <span class="tex-math">Y</span> 的两条附着关系为 <span class="tex-math">cbc^{-1}d=1</span> 和 <span class="tex-math">[a,b]d^{-1}=1</span>，消去 <span class="tex-math">d</span> 得 <span class="tex-math">\langle a,b,c\mid [a,b]cbc^{-1}=1\rangle</span>。把 <span class="tex-math">c</span> 换成 <span class="tex-math">ad</span>，在关系两端共轭并取逆，改用 <span class="tex-math">a^{-1},b,d</span> 为生成元，可把最后一个 <span class="tex-math">b</span> 换成 <span class="tex-math">b^{-1}</span>。题图中的补空间可形变收缩到 <span class="tex-math">Y</span>。</p>
<p><strong>13.</strong> 用 <span class="tex-math">+</span> 表示顺时针，<span class="tex-math">-</span> 表示逆时针，四种附着词均写作 <span class="tex-math">aba^{-1}b^u cb^v c^{-1}</span>。</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: left;">定向</th>
<th style="text-align: right;"><span class="tex-math">u</span></th>
<th style="text-align: right;"><span class="tex-math">v</span></th>
<th style="text-align: left;">交换化</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><span class="tex-math">(-,-,+)</span></td>
<td style="text-align: right;"><span class="tex-math">1</span></td>
<td style="text-align: right;"><span class="tex-math">1</span></td>
<td style="text-align: left;"><span class="tex-math">\mathbb{Z}^2\oplus\mathbb{Z}/3</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">(+,-,+)</span></td>
<td style="text-align: right;"><span class="tex-math">1</span></td>
<td style="text-align: right;"><span class="tex-math">-1</span></td>
<td style="text-align: left;"><span class="tex-math">\mathbb{Z}^2</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">(-,-,-)</span></td>
<td style="text-align: right;"><span class="tex-math">-1</span></td>
<td style="text-align: right;"><span class="tex-math">1</span></td>
<td style="text-align: left;"><span class="tex-math">\mathbb{Z}^2</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">(+,-,-)</span></td>
<td style="text-align: right;"><span class="tex-math">-1</span></td>
<td style="text-align: right;"><span class="tex-math">-1</span></td>
<td style="text-align: left;"><span class="tex-math">\mathbb{Z}^2</span></td>
</tr>
</tbody>
</table>
</div>
<p>后三个群同构。第三、四行用上题的换元，第二行取关系的逆并作循环置换后交换 <span class="tex-math">a,c</span> 即到第四行。第一行由 <span class="tex-math">b</span> 的总指数为三与它们区分。</p>
<p><strong>14.</strong> 一维骨架有两个顶点、四条边。取 <span class="tex-math">\alpha=ad,\ \beta=b^{-1}d,\ \gamma=cd</span>，三个二维面给出 <span class="tex-math tex-display">\alpha\beta^{-1}\gamma=\alpha\gamma^{-1}\beta^{-1}
=\alpha\beta\gamma^{-1}=1 .</span> 消去 <span class="tex-math">\gamma</span>，得 <span class="tex-math">\alpha\beta\alpha=\beta,\ \alpha=\beta\alpha\beta</span>，即两生成元各自共轭另一个到其逆。由此 <span class="tex-math">\alpha^2=\beta^2</span> 且 <span class="tex-math">\alpha^4=1</span>。每个词可化为 <span class="tex-math">\alpha^i\beta^j</span>，<span class="tex-math">0\le i&lt;4,\ 0\le j&lt;2</span>。取 <span class="tex-math">\alpha=i,\beta=j</span> 映满 <span class="tex-math">Q_8</span>，故群恰是 <span class="tex-math">Q_8</span>。三胞腔不改变基本群。</p>
<p><strong>15.</strong> 原稿提示把 <span class="tex-math">L(X)</span> 中各三角形视作原二胞腔的细分。沿新增边消去辅助生成元后，只剩原附着词。</p>
</div>

### 18、20–21　无限楔和与接合

<div class="exam-body" v-pre>
<p><strong>18.</strong> 对 <span class="tex-math">X=\{0,1,1/2,\ldots\}</span> 的悬挂，压去不同基点的竖线会给出不同的商空间。令 <span class="tex-math">q:SX\to\Sigma X</span> 压去极限点 <span class="tex-math">0</span> 的竖线。商空间中圆圈逐渐缩小，可以在长度趋零的时间段里依次绕第 <span class="tex-math">i</span> 个圆任意整数次，给出满同态 <span class="tex-math">\psi:\pi_1(\Sigma X)\to\prod_i\mathbb{Z}</span>。原悬挂中的环路若要完整经过某条孤立竖线，就要跨越固定的高度。由一致连续性只能有有限次这样的穿越。因此 <span class="tex-math">\psi q_*</span> 的像包含于 <span class="tex-math">\bigoplus_i\mathbb{Z}</span>。对映射锥用 van Kampen 定理， <span class="tex-math tex-display">\pi_1(C_q)=\pi_1(\Sigma X)/\langle\!\langle\operatorname{im}q_*\rangle\!\rangle
\twoheadrightarrow \left(\prod_i\mathbb{Z}\right)\big/\left(\bigoplus_i\mathbb{Z}\right).</span> 右端非零，故映射锥不单连通。</p>
<p><strong>20.</strong> 可数个圆的 CW 楔和在楔点没有可数邻域基。若 <span class="tex-math">B_i</span> 是候选基，在第 <span class="tex-math">i</span> 个圆中选严格小于 <span class="tex-math">B_i</span> 在该圆上截痕的开弧 <span class="tex-math">V_i</span>，均含楔点。各 <span class="tex-math">V_i</span> 的并是一个不包含任何 <span class="tex-math">B_i</span> 的开邻域。故该楔和不能嵌入平面。 <span class="exam-errata">（勘误：原稿按角坐标逐圈对应得到互逆双射，却没有验证逆映射连续。）</span></p>
<p>若各圈离开公共点后彼此局部隔离，且半径有正下界，可补作如下同伦等价构造。每圈取与公共点相对的半圆为闭弧，将其两侧通向公共点的弧都压到楔点，中间闭弧绕目标圆一次。此映射在公共点附近为常值，故连续。与逐圈包含复合，两边均可沿圆周参数线性插值回恒等。选择压缩区间时应使端点附近的点只向公共点移动。</p>
<p><strong>21.</strong> 当 <span class="tex-math">X,Y</span> 都道路连通时，从 <span class="tex-math">X*Y</span> 分别删掉两端得到两个开集，分别同伦等价于 <span class="tex-math">X,Y</span>，交同伦等价于 <span class="tex-math">X\times Y</span>。两个诱导同态是投影，van Kampen 定理令所有 <span class="tex-math">(a,1)</span> 和 <span class="tex-math">(1,b)</span> 对应的生成元都平凡。若只假设 <span class="tex-math">X</span> 道路连通且 <span class="tex-math">Y</span> 非空，令 <span class="tex-math">U</span> 为删去 <span class="tex-math">Y</span> 端所得开集，<span class="tex-math">V</span> 为删去 <span class="tex-math">X</span> 端所得开集。以 <span class="tex-math">X</span> 中一点为基点，将环路有限细分为交替落在 <span class="tex-math">U,V</span> 的弧段。对每条 <span class="tex-math">V</span> 中的弧，其端点在 <span class="tex-math">U\cap V</span> 中。沿弧投影到 <span class="tex-math">Y</span>，在 <span class="tex-math">X</span> 中另选道路连接两端的 <span class="tex-math">X</span> 坐标，配上在 <span class="tex-math">(0,1)</span> 内连接端点高度的函数，得到 <span class="tex-math">U\cap V</span> 中的替代弧。两弧投影到 <span class="tex-math">Y</span> 后相同，因 <span class="tex-math">V\simeq Y</span>，它们相对端点同伦。这样整条环路可移入 <span class="tex-math">U</span> 再移到 <span class="tex-math">X</span>，最后沿通向 <span class="tex-math">Y</span> 中某一点的锥收缩。</p>
</div>

## 第 1.3 节　覆盖空间

<div class="exam-body" v-pre>
<p><strong>原稿略去</strong> 1–3、5、16、22、28、33。以下用 <span class="tex-math">p:\widetilde X\to X</span> 表示覆盖，覆盖变换群记为 <span class="tex-math">\operatorname{Deck}(p)</span>。</p>
</div>

### 4、6–9　覆盖与提升

<div class="exam-body" v-pre>
<p><strong>4.</strong> 原稿只给了两幅图。把圆方向展开成直线、把环面方向展开成平面网格，在对应的各个提升位置都保留一份球面。下图用小圆代表球面，省略两端的无限重复。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/materials/hatcher-exercises-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p><strong>6.</strong> 在缩小圆圈的公共点 <span class="tex-math">x_0</span> 处，每个邻域都包含所有充分小的圆。原图先把一个圆展开，再在展开线的各格构造二层覆盖，使越来越小的圆也在某格联通两层。于是对任意 <span class="tex-math">U\ni x_0</span>，复合映射下 <span class="tex-math">U</span> 的某个原像分支包含两个 <span class="tex-math">x_0</span> 的原像，故没有均匀覆盖邻域。</p>
<p><strong>7.</strong> 记准圆中的竖线为 <span class="tex-math">L=\{0\}\times[-1,1]</span>，商映射 <span class="tex-math">f:Y\to Y/L\cong S^1</span> 把 <span class="tex-math">L</span> 送到 <span class="tex-math">1</span>。若 <span class="tex-math">f</span> 能沿 <span class="tex-math">t\mapsto e^{2\pi\mathrm{i}t}</span> 提升，连通的 <span class="tex-math">Y-L</span> 的像就在某个 <span class="tex-math">(k,k+1)</span> 内，且由满射性填满它。紧性迫使两个端点都在 <span class="tex-math">L</span> 的像中，与 <span class="tex-math">L</span> 连通、整数集离散矛盾。因此 <span class="tex-math">f</span> 非零伦，<span class="tex-math">Y</span> 不可缩。另一方面，任何道路都不能沿振荡曲线连续地走到极限竖线。取 <span class="tex-math">L</span> 的一个小邻域，该邻域的竖线分支与振荡分支道路不通。环路参数中映入竖线的紧集有一个开邻域映入前一分支，其余参数构成紧集，像避开充分靠近 <span class="tex-math">0</span> 的振荡段。故每条环路落在一个可缩的截短子空间中，<span class="tex-math">\pi_1(Y)=0</span>。</p>
<p><strong>8.</strong> 令 <span class="tex-math">f:X\rightleftarrows Y:g</span> 为同伦等价。把 <span class="tex-math">fp</span> 与 <span class="tex-math">gq</span> 分别提升到两个万有覆盖，得到 <span class="tex-math">F,G</span>。提升 <span class="tex-math">gf\simeq1_X</span> 和 <span class="tex-math">fg\simeq1_Y</span> 后，<span class="tex-math">GF</span> 与 <span class="tex-math">FG</span> 各同伦于一个覆盖变换，因而都是同伦等价。用这两个同伦逆可分别构造 <span class="tex-math">F</span> 的左、右同伦逆，两者同伦，所以 <span class="tex-math">F</span> 是同伦等价。</p>
<p><strong>9.</strong> 若 <span class="tex-math">f_*:\pi_1(X)\to\mathbb{Z}</span> 平凡，在提升判据的条件下 <span class="tex-math">f:X\to S^1</span> 可提升到 <span class="tex-math">\mathbb{R}</span>。把提升在 <span class="tex-math">\mathbb{R}</span> 中收缩后再投影，得 <span class="tex-math">f</span> 零伦。</p>
</div>

### 10–14　由置换或子群画覆盖图

<div class="exam-body" v-pre>
<p><strong>10.</strong> 原图列了双圆楔和的二层与三层连通覆盖。给每层编号，两个生成元对应一对置换 <span class="tex-math">(\sigma,\tau)</span>，它们须生成传递作用。重新编号等于同时共轭。下表可恢复原图，从每个点 <span class="tex-math">i</span> 分别画边至 <span class="tex-math">\sigma(i),\tau(i)</span> 即可。</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: left;">层数</th>
<th style="text-align: left;">置换对代表，记 <span class="tex-math">s=(1\,2),t=(2\,3),c=(1\,2\,3)</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">2</td>
<td style="text-align: left;"><span class="tex-math">(1,s),(s,1),(s,s)</span></td>
</tr>
<tr>
<td style="text-align: left;">3</td>
<td style="text-align: left;"><span class="tex-math">(1,c),(c,1),(c,c),(c,c^{-1}),(s,c),(c,s),(s,t)</span></td>
</tr>
</tbody>
</table>
</div>
<p><strong>11.</strong> 两个顶点三条边的 <span class="tex-math">\theta</span> 图和两边各挂一个圈的哑铃图均有 Euler 示性数 <span class="tex-math">-1</span>，故不能是其他有限图的非平凡有限层覆盖。两者有共同的二层覆盖，可取四边形并把一对对边各加一条平行边。对哑铃图把两组重边各投影为一个圈，对 <span class="tex-math">\theta</span> 图则用三种颜色使每个顶点恰好各遇一条边，按颜色投影。</p>
<p><strong>12.</strong> 商群 <span class="tex-math">\langle a,b\mid a^2=b^2=(ab)^4=1\rangle</span> 是 <span class="tex-math">D_4</span>。以八个群元素作顶点，沿右乘 <span class="tex-math">a,b</span> 各画一条有向边，得到交替的八边形，每条无向边上有两个反向提升。基点处闭合词恰是三个关系的正规闭包，覆盖正规。</p>
<p><strong>13.</strong> 所有立方生成的子群 <span class="tex-math">N</span> 在共轭下不变。原稿引用二生成元、指数三的自由 Burnside 群 <span class="tex-math">F_2/N=B(2,3)</span> 阶为 <span class="tex-math">27</span> 的结论，因此相应正规覆盖为二十七层。</p>
<p><strong>14.</strong> <span class="tex-math">\pi_1(\mathbb{RP}^2\vee\mathbb{RP}^2)=\langle a,b\mid a^2=b^2=1\rangle</span>。记 <span class="tex-math">r=ab</span>。万有覆盖是两种球面交替粘合的双向无限链，在每一球面上作标准二层覆盖。通过下列子群取商可恢复原稿的链图。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>平凡子群给出整条无限链。<span class="tex-math">\langle r^n\rangle</span> 对应由 <span class="tex-math">2n</span> 个球面首尾相接的项链。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\langle r^m a\rangle</span> 对应一端接射影平面的单向无限链，端点属于哪种射影平面取决于奇偶性。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\langle r^n,r^m a\rangle</span>，<span class="tex-math">n\ge1</span>，对应两端各接射影平面的有限链。用 <span class="tex-math">r</span> 的幂作平移、<span class="tex-math">r^ma</span> 作反射，取基本区间即可画图。</p>
</dd>
</dl>
<p>这些情形穷尽所有子群，因为先与无限循环子群 <span class="tex-math">\langle r\rangle</span> 求交，若还含反射，其余反射均落在同一个陪集中。</p>
</div>

### 15、17–21　正规覆盖与例子

<div class="exam-body" v-pre>
<p><strong>15.</strong> 对 <span class="tex-math">i:A\hookrightarrow X</span>，在万有覆盖中取 <span class="tex-math">p^{-1}(A)</span> 的一个道路分支 <span class="tex-math">\widetilde A</span>。<span class="tex-math">A</span> 中的环路提升为该分支中的环路，当且仅当它在 <span class="tex-math">X</span> 中零伦，故 <span class="tex-math">(p|_{\widetilde A})_*\pi_1(\widetilde A)=\ker i_*</span>。</p>
<p><strong>17.</strong> 用 <span class="tex-math">G</span> 的生成元和关系造二维表示复形 <span class="tex-math">X</span>。取对应 <span class="tex-math">N\trianglelefteq G</span> 的连通覆盖，则 <span class="tex-math">\pi_1(\widetilde X)\cong N</span>，<span class="tex-math">\operatorname{Deck}(p)\cong G/N</span>。</p>
<p><strong>18.</strong> <span class="tex-math">G=\pi_1(X)</span> 的换位子群 <span class="tex-math">G'</span> 对应万有阿贝尔覆盖。若另一个正规覆盖的变换群 <span class="tex-math">G/N</span> 交换，则 <span class="tex-math">G'\subset N</span>，由提升判据，前一个覆盖经后者分解。对 <span class="tex-math">d</span> 个圆的楔和，模型为 <span class="tex-math">\mathbb{R}^d</span> 的整数格点及连接相邻格点的边。 <span class="exam-errata">（勘误：在三维中，原稿写成至少一个坐标为整数，那会包含整张平面。格子的边要求至少两个坐标为整数。）</span></p>
<p><strong>19.</strong> 定向闭曲面 <span class="tex-math">M_g</span> 的关系 <span class="tex-math">\prod_i[a_i,b_i]=1</span> 交换化后消失，故万有阿贝尔覆盖的变换群为 <span class="tex-math">\mathbb{Z}^{2g}</span>。满射 <span class="tex-math">\mathbb{Z}^{2g}\to\mathbb{Z}^n</span> 的核给出相应中间覆盖，可能的 <span class="tex-math">n</span> 满足 <span class="tex-math">0\le n\le2g</span>。原稿对 <span class="tex-math">n=3</span> 还给了几何思路。在三维环面中取三条坐标圆之并的正则邻域，其边界为亏格三的曲面，基本群向 <span class="tex-math">\mathbb{Z}^3</span> 满射。增加局部把手可增大亏格。将该曲面沿 <span class="tex-math">\mathbb{R}^3\to T^3</span> 拉回，得到嵌入 <span class="tex-math">\mathbb{R}^3</span> 的连通周期覆盖。</p>
<p><strong>20.</strong> Klein 瓶群为 <span class="tex-math">\langle x,y\mid yxy^{-1}=x^{-1}\rangle</span>。子群 <span class="tex-math">\langle x^3,y\rangle</span> 仍为 Klein 瓶群，<span class="tex-math">xyx^{-1}=x^2y</span> 不在其中。子群 <span class="tex-math">\langle x^3,xy^2\rangle\cong\mathbb{Z}^2</span> 对应环面覆盖，<span class="tex-math">y(xy^2)y^{-1}=x^{-1}y^2</span> 不在其中。故两者都不正规。</p>
<p><strong>21.</strong> 把 Möbius 带的边界沿环面上的一个生成圈粘合，得 <span class="tex-math">\pi_1(X)=\langle a,b,c\mid [a,b]=1,\ a=c^2\rangle</span>。万有覆盖可画作三价树 <span class="tex-math">T</span> 乘 <span class="tex-math">\mathbb{R}</span>。把树中每个顶点的两条边接成直线，乘 <span class="tex-math">\mathbb{R}</span> 后得到环面的提升平面，余边乘 <span class="tex-math">\mathbb{R}</span> 给出连接平面的带。<span class="tex-math">b</span> 沿树中的直线平移，<span class="tex-math">c</span> 翻过一条连接边并在 <span class="tex-math">\mathbb{R}</span> 方向平移一个单位，故 <span class="tex-math">c^2</span> 与 <span class="tex-math">b</span> 交换。</p>
<p>若改粘到射影平面的生成圈，则群为 <span class="tex-math">\langle x,y\mid x^2=1,\ y^2=x\rangle\cong C_4</span>。取圆柱 <span class="tex-math">S^1\times[-1,1]</span>，上下边界各附两张圆盘。生成元在圆柱上作 <span class="tex-math">(z,t)\mapsto(\mathrm{i}z,-t)</span>，四张圆盘按上下交替循环，同时旋转四分之一圈。该空间单连通，取商后圆柱给出 Möbius 带，圆盘给出射影平面的二胞腔。</p>
</div>

### 23–27　群作用与纤维

<div class="exam-body" v-pre>
<p><strong>23.</strong> 设作用自由，<span class="tex-math">U</span> 与自身的平移相交只涉及有限多个 <span class="tex-math">g</span>，组成集合 <span class="tex-math">H</span>。在 Hausdorff 空间中给各 <span class="tex-math">gx</span> 选两两不交的邻域 <span class="tex-math">V_g</span>。令 <span class="tex-math">V=U\cap\bigcap_{g\in H}g^{-1}V_g</span>，则 <span class="tex-math">g\ne1</span> 时 <span class="tex-math">gV\cap V=\varnothing</span>。</p>
<p><strong>24.</strong> 对中间覆盖 <span class="tex-math">X\xrightarrow{\pi}Y\to X/G</span>，令 <span class="tex-math">H=\{g\in G:\pi g=\pi\}</span>。提升唯一性说明 <span class="tex-math">\pi</span> 的每个纤维恰是一条 <span class="tex-math">H</span> 轨道，故 <span class="tex-math">Y\cong X/H</span>。若 <span class="tex-math">H_2=gH_1g^{-1}</span>，映射 <span class="tex-math">H_1x\mapsto H_2gx</span> 给出覆盖同构。反过来，同构覆盖对应的基本群子群共轭，经满射 <span class="tex-math">\pi_1(X/G)\to G</span> 取像即得 <span class="tex-math">H_1,H_2</span> 共轭。同理，中间覆盖 <span class="tex-math">X/H\to X/G</span> 正规等价于 <span class="tex-math">H\trianglelefteq G</span>。</p>
<p><strong>25.</strong> 对穿孔平面上的伸缩 <span class="tex-math">T(x,y)=(2x,y/2)</span>，点 <span class="tex-math">(2^{-n},1)</span> 趋于 <span class="tex-math">(0,1)</span>，而同轨的 <span class="tex-math">T^n(2^{-n},1)=(1,2^{-n})</span> 趋于 <span class="tex-math">(1,0)</span>。两个极限分属不同轨道，却不能在商空间里分离。覆盖正合列的商为 <span class="tex-math">\mathbb{Z}</span>，取生成元的提升即可分裂。<span class="tex-math">T</span> 在穿孔平面上同伦于恒等，故诱导作用平凡，商空间基本群为 <span class="tex-math">\mathbb{Z}^2</span>。</p>
<p><strong>26.</strong> 环路提升给出的纤维作用，其轨道恰为各道路分支和纤维的交。两点同属一个道路分支时，连接它们的道路投影成基点环路，反向由提升立即可见。<span class="tex-math">\tilde x</span> 的稳定子正是 <span class="tex-math">p_*\pi_1(\widetilde X,\tilde x)</span>。</p>
<p><strong>27.</strong> 选万有覆盖中纤维的一点，把纤维标为 <span class="tex-math">G=\pi_1(X)</span>。覆盖变换给出左乘 <span class="tex-math">h\mapsto gh</span>。若按以给定点为终点的提升来定义左作用，环路作用为 <span class="tex-math">h\mapsto hg^{-1}</span>。后者与前者交换。二者逐点相同时，取 <span class="tex-math">h=1</span> 即得每个 <span class="tex-math">g</span> 都满足 <span class="tex-math">g^2=1</span>，反之这种群必交换，两作用相同。原稿只列了 <span class="tex-math">C_2</span> 这个例子。</p>
</div>

### 29–32　商空间、Cayley 图与骨架

<div class="exam-body" v-pre>
<p><strong>29.</strong> 设 <span class="tex-math">Y</span> 是共同的万有覆盖。商空间的同胚提升成 <span class="tex-math">Y</span> 的自同胚 <span class="tex-math">h</span>，由覆盖变换的定义有 <span class="tex-math">hG_1h^{-1}=G_2</span>。反过来，若有这样的 <span class="tex-math">h</span>，则 <span class="tex-math">G_1y\mapsto G_2h(y)</span> 是所求同胚。</p>
<p><strong>30.</strong> 原稿给出 <span class="tex-math">\langle a,b\mid b^2=1\rangle</span> 的局部 Cayley 图。每个顶点 <span class="tex-math">w</span> 有沿 <span class="tex-math">a</span> 的前后邻点 <span class="tex-math">wa,wa^{-1}</span>，另有一对方向相反的 <span class="tex-math">b</span> 边连接 <span class="tex-math">w,wb</span>。从单位元重复此规则，按约化词合并顶点即得全图。</p>
<p><strong>31.</strong> <span class="tex-math">n</span> 个圆的楔和的连通正规覆盖对应 <span class="tex-math">N\trianglelefteq F_n</span>。选定一个提升顶点，沿词 <span class="tex-math">w</span> 提升到顶点 <span class="tex-math">v_w</span>。两词终点相同当且仅当它们代表 <span class="tex-math">F_n/N</span> 中同一元素。第 <span class="tex-math">i</span> 种边把 <span class="tex-math">v_w</span> 连到 <span class="tex-math">v_{wx_i}</span>，正是商群按生成元像作出的 Cayley 图。</p>
<p><strong>32.</strong> 覆盖同构限制到一维骨架仍是覆盖同构。反向按维数归纳，每个高维特征圆盘的提升由边界上一点的像唯一决定。故骨架上的同构可沿各圆盘唯一延拓，逆映射也如此。取同一覆盖的自同构可知两层次的覆盖变换群相同。沿圆盘内道路把纤维移到低维骨架，即知变换群在纤维上的传递性也相同，故正规性等价。</p>
</div>

## 第 1.A 节　图与自由群

<div class="exam-body" v-pre>
<p><strong>原稿略去</strong> 6、11–13。其中 11、12 仅提及题意或参考线索，第 10 题只引用结论。</p>
<p><strong>1.</strong> 把每条边取为单位区间并赋予连通图路径度量。有限价顶点的弱开邻域在每条邻边上都含一小段，取有限个长度的最小值即得度量球。边内部的拓扑显然相同，故局部有限图的弱拓扑由此度量给出。</p>
<p><strong>2.</strong> 对连通子图 <span class="tex-math">Y\subset X</span>，固定 <span class="tex-math">Y</span>，将其余顶点送到 <span class="tex-math">Y</span> 中选定的一点。对每条额外的边，在 <span class="tex-math">Y</span> 中选一条连接两个端点像的道路作为该边上的映射。由弱拓扑所得映射连续，且是收缩。</p>
<p><strong>3–4.</strong> 有限树每添一个顶点同时添一条边，所以 <span class="tex-math">\chi(T)=1</span>。连通有限图取极大树后，余边数为 <span class="tex-math">1-\chi(X)</span>，即自由群的秩。若给定嵌入圆 <span class="tex-math">Y</span>，删掉一条开边后余下的树可扩成极大树，于是这条边给出的自由生成元正对应 <span class="tex-math">Y</span>。</p>
<p><strong>5.</strong> 原稿只给映射关系。单圈包含 <span class="tex-math">g:S^1\to S^1\vee S^1</span> 和压去另一圈的 <span class="tex-math">f</span> 满足 <span class="tex-math">fg=1</span>，从而在基本群上得到一个有左逆的嵌入。</p>
<p><strong>7.</strong> <span class="tex-math">F_n</span> 的非平凡有限生成正规子群 <span class="tex-math">N</span> 对应一张正规覆盖图。若 <span class="tex-math">N</span> 有限生成，极大树外只有有限条边。若指数无限，可取一点远离这些边，距离大于某个非平凡约化词 <span class="tex-math">w\in N</span> 的长度。正规性使 <span class="tex-math">w</span> 在每一点都提升成环路，但此次提升全落在树中，故投影零伦，矛盾。</p>
<p><strong>8–9.</strong> 固定生成元数与指数 <span class="tex-math">d</span>，在 <span class="tex-math">d</span> 个陪集上的作用只需给每个生成元指定一个 <span class="tex-math">S_d</span> 中的置换，故有限生成群只有有限多个指数 <span class="tex-math">d</span> 的子群。对任意指数 <span class="tex-math">d</span> 的子群 <span class="tex-math">H</span>，其共轭个数为 <span class="tex-math">[G:N_G(H)]\le d</span>。陪集作用的核为 <span class="tex-math">\bigcap_g gHg^{-1}\subset H</span>，是指数至多 <span class="tex-math">d!</span> 的正规子群。 <span class="exam-errata">（勘误：指数等于置换像的阶，只有在像为整个 <span class="tex-math">S_d</span> 时才等于 <span class="tex-math">d!</span>。）</span></p>
<p><strong>10–11.</strong> 原稿提及 Marshall Hall 定理和自由群的剩余有限性。补充一个图论构造。有限标号图浸入玫瑰图时，每个标号在每个顶点至多有一条入边和一条出边。对每个标号，缺少入边和出边的顶点数相等，把它们配对补边即可成为有限覆盖。对一个非空约化词，把读这个词的路径先画成端点不同的线段，再补成覆盖。词在纤维上的置换移动起点，故被某个有限商检测到。</p>
<p><strong>14.</strong> 原稿注明论证据 <em>Infinite combinatorics: from finite to infinite</em> 的生成树一节。由选择公理可用 Zorn 引理，树的递增链之并仍是树，极大者由连通性包含所有顶点。反过来，给非空集合族 <span class="tex-math">(A_i)</span>，先给元素加下标使各集合不交。取新顶点 <span class="tex-math">x,y_i,z_i</span>，连接 <span class="tex-math">xy_i</span>，并对每个 <span class="tex-math">a\in A_i</span> 连接 <span class="tex-math">y_i a</span> 和 <span class="tex-math">az_i</span>。任一生成树中恰有一条完整的 <span class="tex-math">y_i</span> 到 <span class="tex-math">z_i</span> 的二步路，否则不连通或有环。取这条路的中点便同时选出各 <span class="tex-math">A_i</span> 的一个元素。</p>
</div>

## 第 2.1 节　单纯同调与奇异同调

<div class="exam-body" v-pre>
<p><strong>原稿略去</strong> 10–11、13、15、21–25、28、30。第 21 题另有一句提示。记 <span class="tex-math">\Delta_k</span> 为由各个 <span class="tex-math">k</span> 单形生成的自由阿贝尔群。</p>
</div>

### 1–5　粘合与低维同调

<div class="exam-body" v-pre>
<p><strong>1.</strong> 原稿只给结论，所得空间为 Möbius 带。</p>
<p><strong>2.</strong> 在四面体 <span class="tex-math">[0123]</span> 中取 <span class="tex-math">S=[012]\cup[123]</span>，可将四面体形变收缩到 <span class="tex-math">S</span>。下列粘合只涉及 <span class="tex-math">S</span> 中的边，因而收缩下降到商空间。读出四边形 <span class="tex-math">0,1,3,2</span> 的边界词即得下表。</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: left;">第一对</th>
<th style="text-align: left;">第二对</th>
<th style="text-align: left;">收缩所得空间</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><span class="tex-math">[01]\sim[13]</span></td>
<td style="text-align: left;"><span class="tex-math">[02]\sim[23]</span></td>
<td style="text-align: left;">Klein 瓶</td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">[01]\sim[23]</span></td>
<td style="text-align: left;"><span class="tex-math">[02]\sim[13]</span></td>
<td style="text-align: left;">环面</td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">[01]\sim[02]</span></td>
<td style="text-align: left;"><span class="tex-math">[13]\sim[23]</span></td>
<td style="text-align: left;">球面</td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">[01]\sim-[23]</span></td>
<td style="text-align: left;"><span class="tex-math">[02]\sim-[13]</span></td>
<td style="text-align: left;">实射影平面</td>
</tr>
</tbody>
</table>
</div>
<p><strong>3.</strong> 原图用坐标轴构造射影空间的 <span class="tex-math">\Delta</span> 复形。在 <span class="tex-math">S^1</span> 上取坐标轴与圆的四个交点，按对径识别，得到两个顶点和两条边。在 <span class="tex-math">S^2</span> 上用正八面体边界，按对径识别得到三个顶点、六条边、四个面。一般取顶点 <span class="tex-math">\pm e_i</span> 的交叉多胞体边界，每个面中不同时出现一对相反顶点，最后把相反面配对。</p>
<p><strong>4–5.</strong> 原稿第 4 题只列 <span class="tex-math">H_0=\mathbb{Z},\ H_1=\mathbb{Z}^2</span>，其余为零。第 5 题的 Klein 瓶可用一个顶点、两条边和一个面计算。边界词 <span class="tex-math">xyxy^{-1}</span> 的指数和给出 <span class="tex-math">d_2(1)=(2,0)</span>，<span class="tex-math">d_1=0</span>，故 <span class="tex-math">H_0=\mathbb{Z},\ H_1=\mathbb{Z}\oplus\mathbb{Z}/2</span>，高维同调为零。</p>
</div>

### 6–9　从边界矩阵计算

<div class="exam-body" v-pre>
<p><strong>6.</strong> 所有边首尾重合，故 <span class="tex-math">\partial_1=0</span>。二维边界为 <span class="tex-math">\partial X_0=e_0,\ \partial X_i=2e_i-e_{i-1}</span>。依次消去 <span class="tex-math">e_0,\ldots,e_{n-1}</span>，只剩生成元 <span class="tex-math">e_n</span> 与关系 <span class="tex-math">2^ne_n=0</span>。边界矩阵行列式为 <span class="tex-math">2^n\ne0</span>，故 <span class="tex-math">H_2=0</span>，<span class="tex-math">H_1=\mathbb{Z}/2^n</span>，<span class="tex-math">H_0=\mathbb{Z}</span>。</p>
<p><strong>7.</strong> 四面体中配对 <span class="tex-math">[123]\sim[023]</span> 和 <span class="tex-math">[013]\sim[012]</span>。将 <span class="tex-math">[0123]</span> 看成边 <span class="tex-math">[01]</span> 和 <span class="tex-math">[23]</span> 的接合，配对恰将两条边各自的两个端点识别。所得为 <span class="tex-math">S^1*S^1\cong S^3</span>。按接合参数切成两半，就是沿共同环面相接的两个实心环面 <span class="tex-math">S^1\times D^2</span> 与 <span class="tex-math">D^2\times S^1</span>。</p>
<p><strong>8.</strong> 下标模 <span class="tex-math">n</span>，顶点为 <span class="tex-math">x,y</span>，一维边为 <span class="tex-math">s_1,\ldots,s_n,h,v</span>，二维面为 <span class="tex-math">W_i,R_i</span>，三维单形为 <span class="tex-math">T_i</span>。由题图定向， <span class="tex-math tex-display">\begin{aligned}
\partial s_i&amp;=y-x,\quad \partial h=\partial v=0,\\
\partial R_i&amp;=s_i-s_{i-1}+h,\quad
\partial W_i=v-s_i+s_{i+1},\\
\partial T_i&amp;=W_i-W_{i-1}+R_i-R_{i+1}.
\end{aligned}</span> 令 <span class="tex-math">D_i=W_i-R_{i+1}</span>，则 <span class="tex-math">\partial D_i=v-h</span>，<span class="tex-math">\partial T_i=D_i-D_{i-1}</span>。各 <span class="tex-math">\partial R_i</span> 线性无关，因为系数比较迫使一个线性关系的所有系数相等，再看 <span class="tex-math">h</span> 坐标即全为零。因此 <span class="tex-math">\ker\partial_2</span> 由 <span class="tex-math">D_i-D_{i-1}</span> 生成。三维核由 <span class="tex-math">\sum_iT_i</span> 生成。一维关系给出 <span class="tex-math">v=h</span> 和 <span class="tex-math">s_i-s_{i-1}=-h</span>，绕一圈即 <span class="tex-math">nh=0</span>，故 <span class="tex-math tex-display">H_0=\mathbb{Z},\quad H_1=\mathbb{Z}/n,\quad H_2=0,\quad H_3=\mathbb{Z}.</span></p>
<p><strong>9.</strong> 每维只有一个单形 <span class="tex-math">a_k</span>，故 <span class="tex-math">k&gt;0</span> 时 <span class="tex-math">\partial a_k=\sum_{i=0}^k(-1)^ia_{k-1}</span>。正偶数维的边界是恒等，奇数维是零。因此除 <span class="tex-math">H_0=\mathbb{Z}</span> 外，只在最高维 <span class="tex-math">n</span> 为奇数时还有 <span class="tex-math">H_n=\mathbb{Z}</span>。</p>
</div>

### 12、14　链同伦与短正合列

<div class="exam-body" v-pre>
<p><strong>12.</strong> 对链同伦 <span class="tex-math">\partial P+P\partial=g_\#-f_\#</span>，若 <span class="tex-math">\partial z=0</span>，则 <span class="tex-math">g_\#z-f_\#z=\partial Pz</span>，所以 <span class="tex-math">f_*=g_*</span>。</p>
<p><strong>14.</strong> 以下均在阿贝尔群中计算。设 <span class="tex-math">p</span> 是素数，考虑 <span class="tex-math">0\to\mathbb{Z}/p^m\xrightarrow{f}A\xrightarrow{\pi}\mathbb{Z}/p^n\to0</span>。 取 <span class="tex-math">x=f(1)</span> 和满足 <span class="tex-math">\pi(y)=1</span> 的 <span class="tex-math">y</span>，则 <span class="tex-math">p^ny=rx</span>。该群由 <span class="tex-math">x,y</span> 生成，关系矩阵为 <span class="tex-math tex-display">\begin{pmatrix}p^m&amp;-r\\0&amp;p^n\end{pmatrix}.</span> 矩阵的余核阶为 <span class="tex-math">p^{m+n}</span>，正好等于 <span class="tex-math">|A|</span>，故没有其他独立关系。由 Smith 标准形，记 <span class="tex-math">p^k=\gcd(p^m,p^n,r)</span>，有 <span class="tex-math tex-display">A\cong\mathbb{Z}/p^k\oplus\mathbb{Z}/p^{m+n-k},\qquad 0\le k\le\min(m,n).</span> 反向把 <span class="tex-math">1\in\mathbb{Z}/p^m</span> 送到 <span class="tex-math">(1,p^{n-k})</span>，此元素的阶为 <span class="tex-math">p^m</span>，商由第二因子生成且阶为 <span class="tex-math">p^n</span>。原稿的拉回构造就是把 <span class="tex-math">y</span> 的系数先放到 <span class="tex-math">\mathbb{Z}</span> 中，再模去上述关系。</p>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/materials/hatcher-exercises-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
<p>若将核换成 <span class="tex-math">\mathbb{Z}</span>，商换成 <span class="tex-math">\mathbb{Z}/n</span>，只剩一个关系 <span class="tex-math">ny=rx</span>，所以 <span class="tex-math">A\cong\mathbb{Z}\oplus\mathbb{Z}/d</span>，其中 <span class="tex-math">d=\gcd(r,n)</span>。任意 <span class="tex-math">d\mid n</span> 均可由嵌入 <span class="tex-math">1\mapsto(n/d,1)</span> 实现。</p>
</div>

### 16–21　相对群和悬挂

<div class="exam-body" v-pre>
<p><strong>16.</strong> 由长正合列，<span class="tex-math">H_0(X,A)=0</span> 等价于 <span class="tex-math">A</span> 与 <span class="tex-math">X</span> 的每个道路分支相交。<span class="tex-math">H_1(X,A)=0</span> 等价于 <span class="tex-math">H_1(A)\to H_1(X)</span> 满射且 <span class="tex-math">H_0(A)\to H_0(X)</span> 单射，后一条件表示 <span class="tex-math">X</span> 的每个道路分支至多包含 <span class="tex-math">A</span> 的一个道路分支。</p>
<p><strong>17.</strong> 若 <span class="tex-math">A</span> 是道路连通空间 <span class="tex-math">X</span> 中的 <span class="tex-math">k</span> 个不同点，<span class="tex-math">k\ge1</span>，则 <span class="tex-math">\ker(H_0(A)\to H_0(X))\cong\mathbb{Z}^{k-1}</span>。长正合列中相应短列因商自由而分裂，故 <span class="tex-math">H_1(X,A)\cong H_1(X)\oplus\mathbb{Z}^{k-1}</span>，更高维保持不变。于是对球面与环面分别得到 <span class="tex-math tex-display">\begin{array}{c|cc}
 &amp; H_1(X,A)&amp;H_2(X,A)\\\hline
S^2 &amp;\mathbb{Z}^{k-1}&amp;\mathbb{Z}\\
T^2 &amp;\mathbb{Z}^{k+1}&amp;\mathbb{Z}
\end{array}</span> 第 (b) 项两个商分别同伦等价于 <span class="tex-math">T^2\vee T^2</span> 和 <span class="tex-math">T^2\vee S^1</span>，故对应的 <span class="tex-math">(H_1,H_2)</span> 为 <span class="tex-math">(\mathbb{Z}^4,\mathbb{Z}^2)</span> 和 <span class="tex-math">(\mathbb{Z}^3,\mathbb{Z})</span>。</p>
<p><strong>18.</strong> <span class="tex-math">H_1(\mathbb{R},\mathbb{Q})\cong\widetilde H_0(\mathbb{Q})</span>。有理数集的每个道路分支都是单点。增广映射的核以 <span class="tex-math">[q]-[0]</span>，<span class="tex-math">q\in\mathbb{Q}-\{0\}</span>，为自由基。</p>
<p><strong>19.</strong> 原稿只记录结果，<span class="tex-math">H_0=\mathbb{Z}</span>，<span class="tex-math">H_1=\bigoplus_{i=1}^\infty\mathbb{Z}</span>，其余为零。</p>
<p><strong>20–21.</strong> 由锥的可缩性和对 <span class="tex-math">(CX,X)</span> 的长正合列， <span class="tex-math">\widetilde H_{j+1}(SX)\cong H_{j+1}(CX,X)\cong\widetilde H_j(X)</span>。把 <span class="tex-math">k</span> 个锥沿共同底面粘合，压去其中一个锥便得到 <span class="tex-math">k-1</span> 个悬挂的楔和，故结果为 <span class="tex-math">k-1</span> 份 <span class="tex-math">\widetilde H_j(X)</span> 的直和。第 21 题原稿只提示写出显式同构。对约化循环 <span class="tex-math">z</span>，用南北两顶点作锥，取 <span class="tex-math">N*z-S*z</span>，两份底面边界抵消，连接同态将它送回 <span class="tex-math">[z]</span>。</p>
</div>

### 26–27、29、31　何时不能由商或同调反推

<div class="exam-body" v-pre>
<p><strong>26.</strong> 原题的相对一维群由增广核算出，是可数份 <span class="tex-math">\mathbb{Z}</span> 的直和。压去积聚点列形成的商空间为夏威夷耳环。按第 1.2 节第 18 题逐圈绕行给出到 <span class="tex-math">\prod_i\mathbb{Z}</span> 的满同态，它通过交换化分解。因此商空间的 <span class="tex-math">H_1</span> 不可数，两者不同。</p>
<p><strong>27.</strong> 若 <span class="tex-math">f:X\to Y</span> 和限制 <span class="tex-math">f|_A:A\to B</span> 都是同伦等价，用自然性和五引理可知中间竖箭头也是同构。</p>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/materials/hatcher-exercises-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
<p>但任一对映射 <span class="tex-math">(D^n,D^n-\{0\})\to(D^n,S^{n-1})</span> 由连续性必把整个圆盘都送进闭集 <span class="tex-math">S^{n-1}</span>，故相对同调上为零。它不能成为反向包含的对同伦逆。</p>
<p><strong>29.</strong> 环面与 <span class="tex-math">S^1\vee S^1\vee S^2</span> 的 <span class="tex-math">H_0,H_1,H_2</span> 均依次为 <span class="tex-math">\mathbb{Z},\mathbb{Z}^2,\mathbb{Z}</span>，其余为零。前者万有覆盖为可缩的 <span class="tex-math">\mathbb{R}^2</span>，后者是树的每个顶点接一个 <span class="tex-math">S^2</span>，压去树后有非零的 <span class="tex-math">H_2</span>。这区分了两个万有覆盖的同伦型。</p>
<p><strong>31.</strong> 原稿给出如下反例图。两行中非零群之间的水平箭头取恒等。两行都正合，中央竖箭头 <span class="tex-math">\gamma</span> 可任意选取，所有方块仍交换。</p>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/materials/hatcher-exercises-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>

## 第 2.2 节　映射度、胞腔同调与 Mayer–Vietoris 正合列

<div class="exam-body" v-pre>
<p><strong>原稿略去</strong> 7、15–16、22、37。原稿另标第 34 题已由教材作者删去，故本选解不列该题。</p>
</div>

### 1–6、8　映射度的运用

<div class="exam-body" v-pre>
<p><strong>1.</strong> 把球面折到下半球，再在下半球上施行给定的 <span class="tex-math">f:D^n\to D^n</span>。复合的像不满球面，度为零。若它无不动点，就同伦于对径映射，其度为 <span class="tex-math">(-1)^{n+1}</span>，矛盾。不动点只能在下半球，因而给出 <span class="tex-math">f</span> 的不动点。</p>
<p><strong>2.</strong> 偶维球面上若 <span class="tex-math">f</span> 和 <span class="tex-math">-f</span> 都没有不动点，它们的度应都是 <span class="tex-math">-1</span>，但后者的度是前者的相反数。故总有 <span class="tex-math">f(x)=\pm x</span>。将 <span class="tex-math">\mathbb{RP}^{2n}</span> 的自映射与球面投影复合并提升至 <span class="tex-math">S^{2n}</span>，即得射影空间的不动点。奇维时，线性变换 <span class="tex-math">T(x_1,\ldots,x_{2n})=(-x_{2n},x_1,\ldots,x_{2n-1})</span> 满足 <span class="tex-math">T^{2n}=-I</span>，没有实特征向量，诱导的射影变换无不动点。</p>
<p><strong>3.</strong> 零度映射 <span class="tex-math">f:S^n\to S^n</span> 和 <span class="tex-math">-f</span> 各有不动点。在圆盘上给定无零点向量场 <span class="tex-math">F</span>，则 <span class="tex-math">F/\|F\|</span> 在边界上的限制经圆盘分解，度为零。代入前一句可知有边界点处向量沿外法向，也有边界点处沿内法向。</p>
<p><strong>4.</strong> 投影 <span class="tex-math">S^n\to D^n</span> 忽略最后一个坐标，再复合 <span class="tex-math">D^n\to D^n/\partial D^n\cong S^n</span>。复合满射且经可缩空间分解，故度为零。</p>
<p><strong>5.</strong> 单位法向 <span class="tex-math">v</span> 决定反射 <span class="tex-math">r_v(x)=x-2\langle x,v\rangle v</span>。在球面上取连接两个法向的道路 <span class="tex-math">\gamma</span>，<span class="tex-math">r_{\gamma(t)}(x)</span> 即给出同伦。</p>
<p><strong>6.</strong> 对 <span class="tex-math">n\ge1</span>，将 <span class="tex-math">z\mapsto z^k</span> 作 <span class="tex-math">n-1</span> 次悬挂得到度 <span class="tex-math">k</span> 的球面自映射且保留不动点 <span class="tex-math">1</span>。由度分类，每个球面自映射都同伦于有不动点的映射。另一办法是无不动点时先同伦到对径映射。奇维时再逐对旋转到恒等，偶维时把前 <span class="tex-math">n</span> 个坐标逐对旋转，只保留最后一个坐标反号，便得到固定赤道的反射。</p>
<p><strong>8.</strong> 对非常值多项式 <span class="tex-math">P</span>，在根 <span class="tex-math">z_i</span> 附近写成 <span class="tex-math">(z-z_i)^{m_i}h_i(z)</span>，其中 <span class="tex-math">h_i</span> 不为零。小圆上的绕数为 <span class="tex-math">m_i</span>，即局部度。无穷远点不映到零，所以扩张到球面后的度为 <span class="tex-math">\sum_i m_i=\deg P</span>。</p>
</div>

### 9–14　胞腔边界与商映射

<div class="exam-body" v-pre>
<p><strong>9.</strong> 四个空间均连通，三维及以上同调为零。对一个顶点的表示复形，<span class="tex-math">d_2</span> 的各坐标就是附着词中各字母的指数和。</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: left;">空间或附着词</th>
<th style="text-align: left;"><span class="tex-math">H_1</span></th>
<th style="text-align: left;"><span class="tex-math">H_2</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><span class="tex-math">S^2/(N\sim S)\simeq S^1\vee S^2</span></td>
<td style="text-align: left;"><span class="tex-math">\mathbb{Z}</span></td>
<td style="text-align: left;"><span class="tex-math">\mathbb{Z}</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">S^1\times(S^1\vee S^1)</span></td>
<td style="text-align: left;"><span class="tex-math">\mathbb{Z}^3</span></td>
<td style="text-align: left;"><span class="tex-math">\mathbb{Z}^2</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">ca^{-1}c^{-1}ba^{-1}b^{-1}a</span></td>
<td style="text-align: left;"><span class="tex-math">\mathbb{Z}^2</span></td>
<td style="text-align: left;"><span class="tex-math">0</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">a^nb^ma^{-n}b^{-m}</span></td>
<td style="text-align: left;"><span class="tex-math">\mathbb{Z}^2</span></td>
<td style="text-align: left;"><span class="tex-math">\mathbb{Z}</span></td>
</tr>
</tbody>
</table>
</div>
<p>前两行的胞腔微分均为零。第三行有 <span class="tex-math">d_2(1)=-a</span>，最后一行各指数和为零。</p>
<p><strong>10.</strong> 在赤道作对径识别后，两半球各贡献一个顶维胞腔，附着度为 <span class="tex-math">1+\deg\alpha_{n-1}=1+(-1)^n</span>。二维时 <span class="tex-math">d_2=(2,2)</span>，得到 <span class="tex-math">H_1=\mathbb{Z}/2,\ H_2=\mathbb{Z}</span>。三维时 <span class="tex-math">d_3=0,d_2=2</span>，得到 <span class="tex-math">H_1=\mathbb{Z}/2,\ H_2=0,\ H_3=\mathbb{Z}^2</span>。</p>
<p><strong>11.</strong> 第 1.2 节第 14 题中的空间取 <span class="tex-math">\alpha=a+d,\ \beta=-b+d,\ \gamma=c+d</span> 为一维循环基。按面选取定向后，二维边界分别为 <span class="tex-math">\alpha-\beta-\gamma,\ \alpha-\beta+\gamma,\ \alpha+\beta-\gamma</span>。后两列各减第一列得 <span class="tex-math">2\gamma,2\beta</span>。<span class="tex-math">d_2</span> 单射，三维面成对抵消给 <span class="tex-math">d_3=0</span>。所以 <span class="tex-math">(H_0,H_1,H_2,H_3)=(\mathbb{Z},(\mathbb{Z}/2)^2,0,\mathbb{Z})</span>。一维群也与 <span class="tex-math">Q_8</span> 的交换化一致。</p>
<p><strong>12.</strong> <span class="tex-math">T^2</span> 的一维骨架 <span class="tex-math">A=S^1\vee S^1</span> 在 <span class="tex-math">H_1</span> 上诱导同构，且 <span class="tex-math">H_2(A)=0</span>，故 <span class="tex-math">H_2(T^2)\to H_2(T^2,A)\cong\mathbb{Z}</span> 是同构。但任一 <span class="tex-math">S^2\to T^2</span> 提升到可缩的 <span class="tex-math">\mathbb{R}^2</span>，必零伦，因此不能用球面映射实现该同构的逆。</p>
<p><strong>13.</strong> 圆上按度二、三各附一张圆盘，记为 <span class="tex-math">e,f</span>。<span class="tex-math">d_2=(2,3)</span>，故 <span class="tex-math">H_1(X)=0</span>，<span class="tex-math">H_2(X)=\mathbb{Z}\langle 3e-2f\rangle</span>。附上 <span class="tex-math">e</span> 后基本群为 <span class="tex-math">\mathbb{Z}/2</span>，度三的附着圈与度一同伦。于是可先按度一填成圆盘，再将另一张圆盘沿零伦映射附上，故 <span class="tex-math">X\simeq S^2</span>。</p>
<p>只压顶点时商映射是同伦等价。压掉整个圆得到 <span class="tex-math">S^2\vee S^2</span>，二阶同调的秩发生变化。若只留下一个二胞腔，商空间虽为 <span class="tex-math">S^2</span>，但 <span class="tex-math">3e-2f</span> 映成 <span class="tex-math">3e</span> 或 <span class="tex-math">-2f</span>，在 <span class="tex-math">H_2</span> 上都不是同构。若压掉全空间则商为一点。两个只附一张圆盘的子复形分别有 <span class="tex-math">H_1=\mathbb{Z}/2,\mathbb{Z}/3</span>，高维同调为零。</p>
<p><strong>14.</strong> 偶映射 <span class="tex-math">f(-x)=f(x)</span> 满足 <span class="tex-math">\deg f=(-1)^{n+1}\deg f</span>。偶数维时只能是零。奇数维时 <span class="tex-math">f</span> 通过可定向的 <span class="tex-math">\mathbb{RP}^n</span> 分解，二层投影 <span class="tex-math">\pi</span> 的度为二，故 <span class="tex-math">\deg f</span> 为偶数。将 <span class="tex-math">\mathbb{RP}^{n-1}</span> 压成一点的商映射 <span class="tex-math">q</span> 在顶维同调上给出同构，取定向使 <span class="tex-math">\deg(q\pi)=2</span>。再复合任意度 <span class="tex-math">k</span> 的球面自映射即可实现 <span class="tex-math">2k</span>。</p>
</div>

### 17–21、23–25　自然性与 Euler 示性数

<div class="exam-body" v-pre>
<p><strong>17.</strong> 对胞腔映射 <span class="tex-math">f:X\to Y</span>，有 <span class="tex-math">d_n=j_{n-1}\partial_n</span>，其中 <span class="tex-math">\partial_n</span> 是空间对的连接同态，<span class="tex-math">j_{n-1}</span> 由绝对到相对的映射诱导。自然性给出</p>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/materials/hatcher-exercises-fig-06.svg" alt="图 6" loading="lazy" /></span></div>
<p>故诱导的胞腔映射与微分可交换。<span class="tex-math">j_n</span> 把 <span class="tex-math">H_n(X^n)</span> 同构到 <span class="tex-math">\ker d_n</span>，把 <span class="tex-math">\operatorname{im}\partial_{n+1}</span> 送到 <span class="tex-math">\operatorname{im}d_{n+1}</span>。对这两个子群取商，便得到奇异同调与胞腔同调的自然同构。</p>
<p><strong>18.</strong> 对 CW 对 <span class="tex-math">(X,A)</span>，按 <span class="tex-math">X^n\cup A</span> 过滤。相邻两层的商是 <span class="tex-math">X</span> 中不属于 <span class="tex-math">A</span> 的所有 <span class="tex-math">n</span> 胞腔各自压掉边界所得球面的楔和。因此相对链群是 <span class="tex-math">C_n^{\rm CW}(X)/C_n^{\rm CW}(A)</span>。由第 17 题的自然性，边界由原链复形的边界取商给出。</p>
<p><strong>19.</strong> 设 <span class="tex-math">0\le m&lt;n</span>。<span class="tex-math">\mathbb{RP}^n/\mathbb{RP}^m</span> 除基点外在 <span class="tex-math">m+1,\ldots,n</span> 维各有一个胞腔。最底层 <span class="tex-math">d_{m+1}=0</span>，其上偶数维微分为乘二，奇数维为零。因而正维同调恰为 <span class="tex-math tex-display">H_i=\begin{cases}
\mathbb{Z},&amp;i=n\text{ 为奇数，或 }i=m+1\text{ 为偶数},\\
\mathbb{Z}/2,&amp;m+1\le i&lt;n,\ i\text{ 为奇数},\\
0,&amp;\text{其他}.
\end{cases}</span></p>
<p><strong>20–21.</strong> 记 <span class="tex-math">c_i</span> 为各维胞腔个数。有限 CW 复形的积中 <span class="tex-math">c_k(X\times Y)=\sum_{i+j=k}c_i(X)c_j(Y)</span>，交错求和得 <span class="tex-math">\chi(X\times Y)=\chi(X)\chi(Y)</span>。若 <span class="tex-math">X=A\cup B</span> 为子复形的并，按胞腔容斥即得 <span class="tex-math">\chi(X)=\chi(A)+\chi(B)-\chi(A\cap B)</span>。 <span class="exam-errata">（勘误：原稿把这里计数用的胞腔数称为 Betti 数。逐维的 Betti 数通常不满足并集容斥。）</span></p>
<p><strong>23.</strong> 若定向闭曲面 <span class="tex-math">M_g\to M_h</span> 是 <span class="tex-math">d</span> 层覆盖，提升胞腔得 <span class="tex-math">2-2g=d(2-2h)</span>，故 <span class="tex-math">g=1+d(h-1)</span>。</p>
<p><strong>24.</strong> 若 <span class="tex-math">K_5</span> 在球面上给出胞腔分解，则有 <span class="tex-math">2-5+10=7</span> 个面。每面至少三条边，故 <span class="tex-math">21\le2E=20</span>，矛盾。<span class="tex-math">K_{3,3}</span> 类似，有五个面，二分图没有三角形，每面至少四条边，得到 <span class="tex-math">20\le18</span>，矛盾。</p>
<p><strong>25.</strong> 按题设的商空间可加性有 <span class="tex-math">\varphi(A\vee B)=\varphi(A)+\varphi(B)</span>。用 <span class="tex-math">S^k/S^{k-1}\cong S^k\vee S^k</span> 得 <span class="tex-math">\varphi(S^k)=-\varphi(S^{k-1})</span>。令 <span class="tex-math">a=\varphi(S^0)</span>，从零维骨架开始逐层取商，每个 <span class="tex-math">k</span> 胞腔贡献 <span class="tex-math">a(-1)^k</span>，故 <span class="tex-math">\varphi(X)=a(\chi(X)-1)</span>。此式反过来满足所需性质。</p>
</div>

### 26–30　映射锥、粘合与映射环面

<div class="exam-body" v-pre>
<p><strong>26.</strong> 若有收缩 <span class="tex-math">r:X\cup CA\to X</span>，则 <span class="tex-math">r([a,t])</span> 给出包含 <span class="tex-math">A\to X</span> 的零伦。反过来用此零伦定义锥上的收缩，<span class="tex-math">X</span> 上取恒等。存在收缩时同调正合列分裂，而 <span class="tex-math">(X\cup CA)/X=SA</span>，故 <span class="tex-math tex-display">H_n(X,A)\cong\widetilde H_n(X)\oplus\widetilde H_{n-1}(A)</span> 在正维成立，此处用到映射锥对相对同调的计算。</p>
<p><strong>27.</strong> 将奇异单形按像是否全部落入 <span class="tex-math">A</span> 分成两类，每一维分别有直和分解。但一个像不全在 <span class="tex-math">A</span> 的单形可能有某个面完全在 <span class="tex-math">A</span> 中，故第二类生成的子群未必在取边界下封闭。逐维分裂不足以推出链复形或同调上的分裂。例子是区间及其两个端点，连接同态把区间的相对基本类送到端点之差。</p>
<p><strong>28.</strong> 对第 1.3 节第 21 题的两个空间，沿交圈使用 Mayer–Vietoris 正合列。取定向使第一例中 <span class="tex-math">\mathbb{Z}\to\mathbb{Z}^2\oplus\mathbb{Z}</span> 将 <span class="tex-math">1</span> 送到 <span class="tex-math">(1,0,2)</span>。这是单射，余核为 <span class="tex-math">\mathbb{Z}^2</span>，所以 <span class="tex-math">H_1(X)=\mathbb{Z}^2</span>，环面的 <span class="tex-math">H_2=\mathbb{Z}</span> 保留。第二例中 <span class="tex-math">\mathbb{Z}\to\mathbb{Z}/2\oplus\mathbb{Z}</span> 将 <span class="tex-math">1</span> 送到 <span class="tex-math">(\bar 1,2)</span>，也是单射，余核为 <span class="tex-math">\mathbb{Z}/4</span>，故 <span class="tex-math">H_1(X)=\mathbb{Z}/4,\ H_2(X)=0</span>。两例均连通，三维及以上同调为零。</p>
<p><strong>29.</strong> 令 <span class="tex-math">R</span> 为亏格 <span class="tex-math">g</span> 的实心把手体，<span class="tex-math">\partial R=M_g</span>，<span class="tex-math">R\simeq\bigvee_g S^1</span>。沿边界恒等粘合两份 <span class="tex-math">R</span> 得 <span class="tex-math">X</span>。在 Mayer–Vietoris 列中 <span class="tex-math">H_3(X)\cong H_2(M_g)=\mathbb{Z}</span>。选 <span class="tex-math">a_i</span> 沿把手、<span class="tex-math">b_i</span> 为子午圈，则 <span class="tex-math tex-display">0\to H_2(X)\to\mathbb{Z}^{2g}\xrightarrow{\phi}\mathbb{Z}^g\oplus\mathbb{Z}^g\to H_1(X)\to0,\qquad
\phi(a_i)=(e_i,-e_i),\quad\phi(b_i)=0.</span> 核与余核均为 <span class="tex-math">\mathbb{Z}^g</span>。再看 <span class="tex-math">(R,M_g)</span> 的长正合列，<span class="tex-math">H_1(M_g)\to H_1(R)</span> 满射且核为 <span class="tex-math">\mathbb{Z}^g</span>，故相对群在三维为 <span class="tex-math">\mathbb{Z}</span>，二维为 <span class="tex-math">\mathbb{Z}^g</span>，其余为零。</p>
<p><strong>30.</strong> 对映射环面，记 <span class="tex-math">u_i=1-f_*:H_i(X)\to H_i(X)</span>。由正合性可抽出 <span class="tex-math tex-display">0\to\operatorname{coker}u_i\to H_i(T_f)\to\ker u_{i-1}\to0.</span> 下表中右端均自由，所以短正合列分裂。对环面，由矩阵 <span class="tex-math">A</span> 给出的映射在 <span class="tex-math">H_1</span> 上为 <span class="tex-math">A</span>，在 <span class="tex-math">H_2</span> 上为乘 <span class="tex-math">\det A</span>。各例均有 <span class="tex-math">H_0=\mathbb{Z}</span>。</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: left;">映射</th>
<th style="text-align: left;"><span class="tex-math">H_1(T_f)</span></th>
<th style="text-align: left;"><span class="tex-math">H_2(T_f)</span></th>
<th style="text-align: left;"><span class="tex-math">H_3(T_f)</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><span class="tex-math">S^2</span> 上的反射</td>
<td style="text-align: left;"><span class="tex-math">\mathbb{Z}</span></td>
<td style="text-align: left;"><span class="tex-math">\mathbb{Z}/2</span></td>
<td style="text-align: left;"><span class="tex-math">0</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">S^2</span> 上度二映射</td>
<td style="text-align: left;"><span class="tex-math">\mathbb{Z}</span></td>
<td style="text-align: left;"><span class="tex-math">0</span></td>
<td style="text-align: left;"><span class="tex-math">0</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">T^2</span> 上 <span class="tex-math">\operatorname{diag}(1,-1)</span></td>
<td style="text-align: left;"><span class="tex-math">\mathbb{Z}^2\oplus\mathbb{Z}/2</span></td>
<td style="text-align: left;"><span class="tex-math">\mathbb{Z}\oplus\mathbb{Z}/2</span></td>
<td style="text-align: left;"><span class="tex-math">0</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">T^2</span> 上 <span class="tex-math">-I</span></td>
<td style="text-align: left;"><span class="tex-math">\mathbb{Z}\oplus(\mathbb{Z}/2)^2</span></td>
<td style="text-align: left;"><span class="tex-math">\mathbb{Z}</span></td>
<td style="text-align: left;"><span class="tex-math">\mathbb{Z}</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">T^2</span> 上 <span class="tex-math">\left(\begin{smallmatrix}0&amp;1\\-1&amp;0\end{smallmatrix}\right)</span></td>
<td style="text-align: left;"><span class="tex-math">\mathbb{Z}\oplus\mathbb{Z}/2</span></td>
<td style="text-align: left;"><span class="tex-math">\mathbb{Z}</span></td>
<td style="text-align: left;"><span class="tex-math">\mathbb{Z}</span></td>
</tr>
</tbody>
</table>
</div>
<p>最后一行中 <span class="tex-math">I-A</span> 的行列式为二，所有元素的最大公因数为一，故余核正好是 <span class="tex-math">\mathbb{Z}/2</span>。</p>
</div>

### 31–33、35–36　Mayer–Vietoris 的应用

<div class="exam-body" v-pre>
<p><strong>31.</strong> 楔点分别有可形变收缩到它的邻域 <span class="tex-math">U,V</span>。在楔和中取 <span class="tex-math">A=X\cup V</span>，<span class="tex-math">B=Y\cup U</span>。交集 <span class="tex-math">U\vee V</span> 可缩，约化正合列给出 <span class="tex-math">\widetilde H_i(X\vee Y)\cong\widetilde H_i(X)\oplus\widetilde H_i(Y)</span>。</p>
<p><strong>32.</strong> 将悬挂沿赤道分成两锥并各略微加厚。二者可缩，交集同伦等价于 <span class="tex-math">X</span>，故连接同态 <span class="tex-math">\widetilde H_i(SX)\to\widetilde H_{i-1}(X)</span> 是同构。</p>
<p><strong>33.</strong> 设 <span class="tex-math">n</span> 个开集的每个非空有限交都具有零约化同调。归纳证明其并在 <span class="tex-math">i\ge n-1</span> 时有 <span class="tex-math">\widetilde H_i=0</span>。<span class="tex-math">n=1</span> 由假设成立。令 <span class="tex-math">U</span> 为前 <span class="tex-math">n-1</span> 个之并，<span class="tex-math">V</span> 为最后一个，则 <span class="tex-math">U\cap V</span> 是至多 <span class="tex-math">n-1</span> 个仍满足条件的开集之并。对 <span class="tex-math">i\ge n-1</span>，<span class="tex-math">\widetilde H_i(U),\widetilde H_i(V),\widetilde H_{i-1}(U\cap V)</span> 全为零，正合性即给出结论。取 <span class="tex-math">(n-1)</span> 单形边界，用各个面的适当开加厚覆盖，则并是 <span class="tex-math">S^{n-2}</span>，说明界限不能再降。</p>
<p><strong>35.</strong> 假设题设嵌入存在，<span class="tex-math">X</span> 的邻域 <span class="tex-math">N</span> 是由闭曲面 <span class="tex-math">M_g\to X</span> 所得的映射柱型邻域。以 <span class="tex-math">\mathbb{R}^3-X</span> 和邻域内部覆盖 <span class="tex-math">\mathbb{R}^3</span>，交集同伦等价于 <span class="tex-math">M_g</span>，邻域同伦等价于 <span class="tex-math">X</span>。于是 <span class="tex-math">\mathbb{Z}^{2g}\cong H_1(M_g)\cong H_1(\mathbb{R}^3-X)\oplus H_1(X)</span>。若 <span class="tex-math">H_1(X)</span> 有非零挠元，就得到矛盾。</p>
<p><strong>36.</strong> 乘积投影给出收缩，故 <span class="tex-math">H_i(X\times S^n)</span> 分解为 <span class="tex-math">H_i(X)</span> 和 <span class="tex-math">H_i(X\times S^n,X\times\{x_0\})</span>。用两个半球与 <span class="tex-math">X</span> 的积，取 <span class="tex-math">x_0</span> 在赤道上。每个半球对的相对同调为零，故相对 Mayer–Vietoris 列将第二项归到 <span class="tex-math">H_{i-1}(X\times S^{n-1},X\times\{x_0\})</span>。归纳至 <span class="tex-math">S^0</span> 即得 <span class="tex-math tex-display">H_i(X\times S^n)\cong H_i(X)\oplus H_{i-n}(X),</span> 其中负维群取零。</p>
</div>

### 38–39　由两行正合列拼接

<div class="exam-body" v-pre>
<p><strong>38.</strong> 将原稿的交换图写成</p>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/materials/hatcher-exercises-fig-07.svg" alt="图 7" loading="lazy" /></span></div>
<p>两行正合时可拼为 <span class="tex-math tex-display">\cdots\to E_{n+1}\xrightarrow{f_1h_1}B_n
\xrightarrow{(f_2,g_1)}C_n\oplus D_n
\xrightarrow{g_2-h_2}E_n\xrightarrow{f_3h_3}B_{n-1}\to\cdots .</span> 例如若 <span class="tex-math">g_2(c)=h_2(d)</span>，则 <span class="tex-math">c</span> 到 <span class="tex-math">A_{n-1}</span> 的像为零，故 <span class="tex-math">c=f_2(b)</span>。此时 <span class="tex-math">d-g_1(b)</span> 属于 <span class="tex-math">\ker h_2</span>，可从 <span class="tex-math">A_n</span> 提升，再用其在 <span class="tex-math">B_n</span> 的像修正 <span class="tex-math">b</span>。在 <span class="tex-math">B_n</span> 处，<span class="tex-math">f_2(b)=g_1(b)=0</span> 推出 <span class="tex-math">b=f_1(a)</span> 且 <span class="tex-math">a</span> 来自 <span class="tex-math">E_{n+1}</span>。在 <span class="tex-math">E_n</span> 处，若 <span class="tex-math">f_3h_3(e)=0</span>，先从 <span class="tex-math">C_n</span> 提升 <span class="tex-math">h_3(e)</span>，再用 <span class="tex-math">D_n</span> 的像修正差值。</p>
<p><strong>39.</strong> 令 <span class="tex-math">(X,Y)=(A\cup B,C\cup D)</span>。当 <span class="tex-math">A=B</span> 时，比较三元组 <span class="tex-math">(A,C,C\cap D)</span> 和 <span class="tex-math">(A,C\cup D,D)</span>，用切除同构 <span class="tex-math">H_i(C,C\cap D)\cong H_i(C\cup D,D)</span>。当 <span class="tex-math">C=D</span> 时比较 <span class="tex-math">(A,A\cap B,C)</span> 与 <span class="tex-math">(A\cup B,B,C)</span>，用 <span class="tex-math">H_i(A,A\cap B)\cong H_i(A\cup B,B)</span>。应用上一题，两种情形都给出相对正合列的相应特例 <span class="tex-math tex-display">\cdots\to H_i(A\cap B,C\cap D)\to H_i(A,C)\oplus H_i(B,D)
\to H_i(X,Y)\to H_{i-1}(A\cap B,C\cap D)\to\cdots .</span></p>
</div>

### 40–43　系数、群作用与链复形分解

<div class="exam-body" v-pre>
<p><strong>40.</strong> 由自由整数链群上的短正合列 <span class="tex-math">0\to C_*\xrightarrow{m}C_*\to C_*(X;\mathbb{Z}/m)\to0</span>，得到 <span class="tex-math tex-display">0\to H_i(X)/mH_i(X)\to H_i(X;\mathbb{Z}/m)
\to\{a\in H_{i-1}(X):ma=0\}\to0 .</span> 对约化同调也成立。所有模素数的约化同调均消失，当且仅当每个素数的乘法在各整数约化同调群上为同构。由素因数分解，任意正整数的乘法均可逆，定义 <span class="tex-math">(a/b)x</span> 为 <span class="tex-math">by=ax</span> 的唯一解，便得到有理向量空间结构。反向立即成立。</p>
<p><strong>41.</strong> 对有限 CW 复形，取任意域 <span class="tex-math">K</span>，令 <span class="tex-math">c_i</span> 为胞腔数。有限维链复形中边界的维数在相邻两项出现两次且符号相反，所以 <span class="tex-math tex-display">\chi(X)=\sum_i(-1)^ic_i=\sum_i(-1)^i\dim_KH_i(X;K).</span> 若只假定整数同调有限生成且只有有限多个非零项，特征零时只有自由秩有贡献。特征 <span class="tex-math">p</span> 时，记 <span class="tex-math">u_i</span> 为整数 <span class="tex-math">H_i</span> 中 <span class="tex-math">p</span> 幂阶循环直因子的个数，由泛系数定理相应维数为 <span class="tex-math">b_i+u_i+u_{i-1}</span>。交错求和时各 <span class="tex-math">u_i</span> 仍成对抵消。 <span class="exam-errata">（勘误：原稿第一行求和漏写了交错符号。）</span></p>
<p><strong>42.</strong> 原稿先讨论 <span class="tex-math">n&gt;1</span> 个圆的楔和。若有限阶自同胚在 <span class="tex-math">H_1</span> 上恒等，则它固定唯一分支点，保持每个圆及其定向。切开圆后得到区间上的递增同胚。若某点严格向右或向左移动，反复迭代便严格单调，与有限阶矛盾。因此每个圆上都是恒等。模 <span class="tex-math">m&gt;2</span> 时仍能区分两个方向，模二时反射已给出反例。 原稿对一般有限图只作简述。下面补出连通、无一价顶点、秩 <span class="tex-math">n&gt;1</span> 情形的论证。略去二价顶点后，自同胚置换有限个顶点与开边。若有一条边被反向映回自身，在唯一不动点处细分它。此时被保持的边都保向，有限阶又使它们逐点固定。设不动子图为 <span class="tex-math">F</span>。在有理胞腔链群上取交错迹，利用边界部分的迹成对抵消，得到 <span class="tex-math tex-display">\chi(F)=\operatorname{Tr}(g_*|H_0)-\operatorname{Tr}(g_*|H_1)=1-n=\chi(X).</span> 因 <span class="tex-math">n&gt;1</span>，<span class="tex-math">F</span> 非空。若遗漏了 <span class="tex-math">v&gt;0</span> 个顶点、<span class="tex-math">e</span> 条边，则遗漏顶点的总度数至少为 <span class="tex-math">2v</span>，还有至少一条遗漏边接到 <span class="tex-math">F</span>。故 <span class="tex-math">2e\ge2v+1</span>，与 <span class="tex-math">v=e</span> 矛盾。若没有遗漏顶点，自然也不能遗漏边。因此 <span class="tex-math">g</span> 恒等。模 <span class="tex-math">m&gt;2</span> 时，任一简单圈的定向边系数只可能是 <span class="tex-math">0,\pm1</span>，模 <span class="tex-math">m</span> 相等已推出整数系数相等。简单圈生成一维同调，故仍可用上述证明。若允许悬挂树枝，交换两条树枝就可能不改变一维同调。</p>
<p><strong>43.</strong> 设 <span class="tex-math">C_*</span> 是自由阿贝尔群的链复形。记 <span class="tex-math">K_n=\ker d_n,\ L_n=\operatorname{im}d_n</span>。<span class="tex-math">L_n</span> 是自由阿贝尔群的子群，故自由。每个短正合列 <span class="tex-math">0\to K_n\to C_n\to L_n\to0</span> 都分裂。选定分裂后，整个链复形分为一组两项复形 <span class="tex-math">L_{n+1}\hookrightarrow K_n</span> 的直和。</p>
<p>若各维有限生成，对这一包含作整数 Smith 标准形，便进一步分成单项 <span class="tex-math">\mathbb{Z}</span> 与两项 <span class="tex-math">\mathbb{Z}\xrightarrow{m}\mathbb{Z}</span>。将系数换成阿贝尔群 <span class="tex-math">G</span> 后，两项复形在低维贡献 <span class="tex-math">G/mG</span>，在高维贡献 <span class="tex-math">\ker(m:G\to G)</span>。与整数同调中的循环因子逐项对照，得到 <span class="tex-math tex-display">H_n(C_*;G)\cong
(H_n(C_*;\mathbb{Z})\otimes G)\oplus
\operatorname{Tor}_1^{\mathbb{Z}}(H_{n-1}(C_*;\mathbb{Z}),G).</span> 直和分解依赖于所选分裂，泛系数短正合列本身具有自然性。</p>
</div>
