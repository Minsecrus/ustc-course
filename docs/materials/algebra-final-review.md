---
pageClass: material-page
title: "代数学基础 · 期末复习提纲"
---

# 代数学基础 · 期末复习提纲

<div class="exam-links">

[全部资料](/materials/) · [代数学基础](/math/basic-algebra/) · [下载 PDF（121 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/math-review/pdf/algebra-final-review.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/math-review/algebra-final-review.tex)

</div>

> **复习提纲**　复习代数结构与数论工具，重点梳理多项式的整除、因式分解与不可约性。 据原神 2024 年 1 月 1 日个人提纲整理，保留当时课程范围，补充条件与例题。

<div class="exam-body" v-pre>
<p><span class="exam-note">（注：据原神 2024 年 1 月 1 日个人提纲整理，保留当时课程范围，补充条件与例题。）</span></p>
<p><strong>适用范围</strong>这是 2023 年秋季课程的个人复习提纲。原作者说明正文压缩较多，可能有错误和遗漏，建议配合课本、课堂讲义与习题复习。本篇依原稿的四章重组定义、定理和计算方法，补入示例。2025 年秋季的两学分版本已调整循环群、对称群等内容。</p>
</div>

## 一、群、环、域的初步认识

### 从结构到判定

<div class="exam-body" v-pre>
<p>非空集合上有结合运算得到半群，加上幺元得到含幺半群，再要求每个元素可逆得到群。若交换则称阿贝尔群。群的幺元、元素的逆元唯一，左右消去律成立。非空 <span class="tex-math">H\subseteq G</span> 是子群的判据是对任意 <span class="tex-math">a,b\in H</span> 都有 <span class="tex-math">ab^{-1}\in H</span>。若对每个 <span class="tex-math">g\in G</span> 都有 <span class="tex-math">gHg^{-1}=H</span>，则 <span class="tex-math">H</span> 为正规子群，陪集相乘 <span class="tex-math">(aH)(bH)=abH</span> 定义商群 <span class="tex-math">G/H</span>。</p>
<p>环的加法为阿贝尔群，乘法为含幺半群，两者满足左右分配律。零元、幺元和每个元素的负元唯一，<span class="tex-math">a0=0a=0</span>，<span class="tex-math">1=0</span> 当且仅当环为零环。展开有限和时要保持因子的先后顺序。环中可逆元构成单位群 <span class="tex-math">R^\times</span>。非零交换环若无零因子，称整环；若每个非零元均可逆，称域。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>子环含原环的 1，对减法、乘法封闭。域的子环还对非零元取逆封闭便是子域。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>双边理想对减法和任意环元的左右乘法封闭，且非空。<span class="tex-math">I+J,I\cap J,IJ</span> 都是理想，<span class="tex-math">IJ</span> 取有限个 <span class="tex-math">a_ib_i</span> 之和，其中 <span class="tex-math">a_i\in I,\ b_i\in J</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>交换环中 <span class="tex-math">(a_1,\ldots,a_n)=\sum_i a_iR</span> 是包含这些元素的最小理想。<span class="tex-math">aR=(0)</span> 等价于 <span class="tex-math">a=0</span>，<span class="tex-math">aR=R</span> 等价于 <span class="tex-math">a</span> 可逆。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>整环中，非零非单位 <span class="tex-math">p</span> 若只能分解为一个单位乘以一个与 <span class="tex-math">p</span> 相伴的元素，称 <span class="tex-math">p</span> 不可约。每个非零非单位都可分解为不可约元之积且除次序、单位因子外唯一，称唯一分解整环。每个理想均为主理想，称主理想整环。若有取非负整数值的欧几里得函数，使带余除法所得非零余数的函数值严格小于除数的，称欧几里得整环。</p>
</dd>
</dl>
</div>

### 同态的核与像

<div class="exam-body" v-pre>
<p>群同态 <span class="tex-math">f</span> 保乘法、幺元与逆元，核为 <span class="tex-math">\{g\mid f(g)=1\}</span>，像为目标群的子群。环同态保持加法、乘法与 1，因而保持零、负元与单位的逆元，在单位群上诱导群同态。核为 <span class="tex-math">\{a\mid f(a)=0\}</span>，是理想，目标环非零时核不含 1；像为子环。两类同态都是核平凡当且仅当单射。双射同态为同构，逆也是同构。所有自同构在复合下构成自同构群。</p>
</div>

## 二、群论基础

### 循环群与 Lagrange 定理

<div class="exam-body" v-pre>
<p><span class="tex-math">\langle S\rangle</span> 表示包含 <span class="tex-math">S</span> 的最小子群。<span class="tex-math">G=\langle g\rangle</span> 时 <span class="tex-math">G</span> 为循环群，元素 <span class="tex-math">g</span> 的阶等于 <span class="tex-math">|\langle g\rangle|</span>。若该阶为有限数 <span class="tex-math">k</span>，则 <span class="tex-math tex-display">g^i=g^j\iff k\mid i-j,\qquad
\operatorname{ord}(g^i)=\frac{k}{\gcd(i,k)},\qquad
G\cong\mathbb{Z}/k\mathbb{Z}.</span> 此时 <span class="tex-math">g^i</span> 为生成元恰当 <span class="tex-math">(i,k)=1</span>，故自同构群同构于 <span class="tex-math">(\mathbb{Z}/k\mathbb{Z})^\times</span>。若阶无穷，各幂互异，<span class="tex-math">G\cong\mathbb{Z}</span>，生成元只有 <span class="tex-math">g,g^{-1}</span>，自同构群同构于 <span class="tex-math">\mathbb{Z}/2\mathbb{Z}</span>。在指定生成元后，乘法关系可改写为关于指数的同余式，模数是生成元的阶。</p>
<p><span class="tex-math">\mathbb{Z}</span> 的子群为 <span class="tex-math">d\mathbb{Z}</span>（<span class="tex-math">d\ge0</span>），<span class="tex-math">\mathbb{Z}/m\mathbb{Z}</span> 的子群为 <span class="tex-math">\langle\bar d\rangle</span>（<span class="tex-math">d&gt;0,\ d\mid m</span>），后者的阶是 <span class="tex-math">m/d</span>。多个整数生成的子群由其最大公因数生成，在模 <span class="tex-math">m</span> 的群中求最大公因数时要把 <span class="tex-math">m</span> 也算进去。</p>
<p>对 <span class="tex-math">H\le G</span>，左陪集 <span class="tex-math">aH</span> 构成对 <span class="tex-math">G</span> 的划分，每类取一个代表得到左陪集代表系。右陪集 <span class="tex-math">Ha</span> 同理。左右陪集数相等，记作 <span class="tex-math">[G:H]</span>。有限群有 <span class="tex-math">|G|=|H|[G:H]</span>，从而 <span class="tex-math">g^{|G|}=1</span>。每个素数 <span class="tex-math">p</span> 阶群均同构于 <span class="tex-math">\mathbb{Z}/p\mathbb{Z}</span> 的加法群，每个 <span class="tex-math">p</span> 阶域均同构于 <span class="tex-math">\mathbb F_p</span>。</p>
</div>

### 原根与素数幂

<div class="exam-body" v-pre>
<p>对 <span class="tex-math">m\ge2</span>，单位群 <span class="tex-math">(\mathbb{Z}/m\mathbb{Z})^\times</span> 是循环群当且仅当 <span class="tex-math tex-display">m=2,\ 4,\ p^\alpha,\ 2p^\alpha\qquad(p\text{ 为奇素数},\ \alpha\ge1).</span> 它的生成元称为原根。检验 <span class="tex-math">g</span> 时先验证 <span class="tex-math">(g,m)=1</span>，再对 <span class="tex-math">\varphi(m)</span> 的每个不同素因子 <span class="tex-math">q</span> 检查 <span class="tex-math">g^{\varphi(m)/q}\not\equiv1\pmod m</span>。例如模 13 时，<span class="tex-math">2^6\equiv-1,\ 2^4\equiv3</span>，故 2 的阶为 12。</p>
<p>记 <span class="tex-math">p^\alpha\parallel n</span> 表示 <span class="tex-math">p^\alpha\mid n</span> 而 <span class="tex-math">p^{\alpha+1}\nmid n</span>。若 <span class="tex-math">p\nmid ab</span>，<span class="tex-math">p^\alpha\parallel a-b</span>，<span class="tex-math">\alpha\ge1</span>，且 <span class="tex-math">p</span> 为奇素数或 <span class="tex-math">\alpha\ge2</span>，则对 <span class="tex-math">k\ge0</span> 有 <span class="tex-math">p^{\alpha+k}\parallel a^{p^k}-b^{p^k}</span>。 对于 <span class="tex-math">2</span> 的幂，模 2 的单位群平凡，模 4 的单位群由 <span class="tex-math">-1</span> 生成。<span class="tex-math">\alpha\ge3</span> 时 <span class="tex-math tex-display">(\mathbb{Z}/2^\alpha\mathbb{Z})^\times=\langle-1,5\rangle\cong\mathbb{Z}/2\mathbb{Z}\times\mathbb{Z}/2^{\alpha-2}\mathbb{Z}.</span></p>
</div>

### 二次剩余

<div class="exam-body" v-pre>
<p>以下 <span class="tex-math">p</span> 为奇素数。对 <span class="tex-math">p\nmid a</span>，<span class="tex-math">x^2=a</span> 在 <span class="tex-math">\mathbb F_p</span> 中有解，等价于 <span class="tex-math">x^2-a</span> 可约，也等价于 Legendre 符号 <span class="tex-math">\left(\frac ap\right)=1</span>。无解时符号为 <span class="tex-math">-1</span>，<span class="tex-math">p\mid a</span> 时规定为 0。解的个数是 <span class="tex-math">1+\left(\frac ap\right)</span>。符号在 <span class="tex-math">\mathbb F_p^\times</span> 上为乘法同态。 <span class="tex-math tex-display">\begin{align*}
\left(\frac ap\right)&amp;\equiv a^{(p-1)/2}\pmod p,
&amp;
\left(\frac{-1}p\right)&amp;=(-1)^{(p-1)/2},\\
\left(\frac2p\right)&amp;=(-1)^{(p^2-1)/8},
&amp;
\left(\frac pq\right)\left(\frac qp\right)&amp;=(-1)^{(p-1)(q-1)/4}\quad(p\ne q).
\end{align*}</span> 最后一式中 <span class="tex-math">q</span> 也是奇素数。仅当两者都模 4 余 3 时，互换分子分母才变号。另有 Gauss 引理，令 <span class="tex-math">\mu</span> 为 <span class="tex-math">a,2a,\ldots,((p-1)/2)a</span> 的最小非负余数中大于 <span class="tex-math">p/2</span> 的个数，则 <span class="tex-math">p\nmid a</span> 时 <span class="tex-math">\left(\frac ap\right)=(-1)^\mu</span>。</p>
</div>

### 对称群与交错群

<div class="exam-body" v-pre>
<p>同样大小的有限集合具有同构的对称群。<span class="tex-math">S_n</span> 的元素可唯一分解成不相交轮换之积，忽略 1 轮换及书写次序。不相交轮换可交换，一般的置换不可随意交换。以下从右向左复合。 <span class="tex-math tex-display">(i_1\,\cdots\,i_k)^{-1}=(i_k\,\cdots\,i_1),\quad
(i_1\,\cdots\,i_k)=(i_1\,i_k)(i_1\,i_{k-1})\cdots(i_1\,i_2).</span></p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>轮换型 <span class="tex-math">1^{\lambda_1}\cdots n^{\lambda_n}</span> 记录各长度的轮换数，含不动点。两置换共轭当且仅当轮换型相同，共轭类数等于 <span class="tex-math">n</span> 的分拆数。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>当 <span class="tex-math">1&lt;i&lt;j</span> 时 <span class="tex-math">(i\,j)=(1\,i)(1\,j)(1\,i)</span>。当 <span class="tex-math">i&lt;j</span> 时，先依次写 <span class="tex-math">(i\,i+1),\ldots,(j-1\,j)</span>，再从 <span class="tex-math">(j-2\,j-1)</span> 倒写至 <span class="tex-math">(i\,i+1)</span>，所得乘积是 <span class="tex-math">(i\,j)</span>。因此所有 <span class="tex-math">(1\,j)</span> 或所有相邻对换均能生成 <span class="tex-math">S_n</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>对换个数的奇偶性与分解无关。记 <span class="tex-math">N(\sigma)</span> 为逆序数，则 <span class="tex-math">\sigma</span> 可用 <span class="tex-math">N(\sigma)</span> 个相邻对换写出，且 <span class="tex-math tex-display">\operatorname{sgn}(\sigma)=(-1)^{N(\sigma)}=(-1)^{\sum_i(i-1)\lambda_i}.</span> 对 <span class="tex-math">n\ge2</span>，这是 <span class="tex-math">S_n</span> 到 <span class="tex-math">\{1,-1\}</span> 的唯一非平凡同态。其核 <span class="tex-math">A_n</span> 是正规子群，阶为 <span class="tex-math">n!/2</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">K_4=\{1,(12)(34),(13)(24),(14)(23)\}</span> 在 <span class="tex-math">S_4</span> 和 <span class="tex-math">A_4</span> 中都正规。只含平凡正规子群和自身作为正规子群的非平凡群叫单群。<span class="tex-math">n\ge5</span> 时 <span class="tex-math">A_n</span> 为单群，<span class="tex-math">A_5</span> 是阶最小的非交换单群。</p>
</dd>
</dl>
<p><strong>例</strong><span class="tex-math">(1\,4\,2)(3\,5)\in S_5</span> 的型为 <span class="tex-math">2^13^1</span>，故符号为 <span class="tex-math">(-1)^{1+2}=-1</span>。两轮换不相交，阶为 <span class="tex-math">\operatorname{lcm}(3,2)=6</span>。</p>
</div>

## 三、整除理论与同余理论

### 整数与域上多项式的对应

<div class="exam-body" v-pre>
<p>取 <span class="tex-math">D=\mathbb{Z}</span> 或 <span class="tex-math">F[x]</span>，其中 <span class="tex-math">F</span> 是域。<span class="tex-math">a\mid b</span> 当且仅当 <span class="tex-math">b\in(a)</span>。对 <span class="tex-math">b\ne0</span>，带余除法 <span class="tex-math">a=bq+r</span> 有唯一的商与余数。在整数中要求 <span class="tex-math">0\le r&lt;|b|</span>，在多项式中要求 <span class="tex-math">r=0</span> 或 <span class="tex-math">\deg r&lt;\deg b</span>。两种环均为主理想整环，非零理想中取最小正整数或次数最小的首一多项式，再作带余除法即可证明。</p>
<p>对不同时为零的 <span class="tex-math">a,b</span>，将最大公因数 <span class="tex-math">d</span> 规范为正整数或首一多项式。扩展欧几里得算法反复用 <span class="tex-math">\gcd(a,b)=\gcd(b,a-qb)</span>，再回代得 <span class="tex-math tex-display">(d)=(a)+(b),\qquad d=ua+vb,\qquad \gcd(a/d,b/d)=1.</span> 交换顺序、乘以单位、将一方加上另一方的倍数都不改变 <span class="tex-math">d</span>。共同乘非零因子 <span class="tex-math">h</span> 时，新最大公因数为 <span class="tex-math">hd</span> 的规范化形式。若 <span class="tex-math">(c,b)=1</span> 且 <span class="tex-math">c\mid ab</span>，则 <span class="tex-math">c\mid a</span>，由此还有 <span class="tex-math">(c,ab)=(c,a)</span>。素数或不可约多项式整除乘积时必整除某一因子。非零整数可唯一写成符号乘素数幂之积，非零多项式可唯一写成首项系数乘首一不可约多项式之积，均不计顺序。</p>
</div>

### 同余、商环与可逆元

<div class="exam-body" v-pre>
<p><span class="tex-math">a\equiv b\pmod m</span> 表示 <span class="tex-math">m\mid a-b</span>。同余关系与加、减、乘兼容，因而可代入多项式。模数可换成任一因子，若有多个模数则同时同余等价于模最小公倍数同余。消去因子 <span class="tex-math">c</span> 时要调整模数， <span class="tex-math tex-display">ac\equiv bc\pmod m\iff a\equiv b\pmod{m/\gcd(c,m)}.</span> 取整数 <span class="tex-math">m\ge2</span> 或次数至少为 1 的多项式 <span class="tex-math">m</span>。<span class="tex-math">D/(m)</span> 中每个类有唯一的带余除法余数代表。<span class="tex-math">[a]</span> 可逆等价于 <span class="tex-math">(a,m)=1</span>，逆可从 Bézout 等式读出。商环为整环等价于它为域，也等价于 <span class="tex-math">m</span> 是素数或不可约多项式。</p>
<p>若 <span class="tex-math">m_i</span> 两两互素，<span class="tex-math">M=\prod_i m_i</span>，则 <span class="tex-math">D/(M)\cong\prod_iD/(m_i)</span>。解 <span class="tex-math">x\equiv a_i\pmod{m_i}</span> 时令 <span class="tex-math">M_i=M/m_i</span>，求 <span class="tex-math">M_i u_i\equiv1\pmod{m_i}</span>，解为 <span class="tex-math">x\equiv\sum_i a_iM_i u_i\pmod M</span>。例如在 <span class="tex-math">\mathbb{Q}[x]</span> 中，求 <span class="tex-math">f(1)=2,\ f(-1)=4</span> 且次数小于 2 的多项式，解 <span class="tex-math">f\equiv2\pmod{x-1},\ f\equiv4\pmod{x+1}</span> 得 <span class="tex-math">f=3-x</span>。</p>
</div>

### 整数情形的计数

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">d=\gcd(a,m)</span>，<span class="tex-math">ax\equiv b\pmod m</span> 有解当且仅当 <span class="tex-math">d\mid b</span>，有解时恰有 <span class="tex-math">d</span> 个模 <span class="tex-math">m</span> 的解类。它们合起来是模 <span class="tex-math">m/d</span> 的一个解类。乘 <span class="tex-math">a</span> 的加法群同态的核为 <span class="tex-math">(m/d)\mathbb{Z}/m\mathbb{Z}</span>，像为 <span class="tex-math">d\mathbb{Z}/m\mathbb{Z}</span>。 <span class="tex-math">\varphi(m)</span> 为单位群的阶，由中国剩余定理知它是积性函数，<span class="tex-math">\varphi(p^k)=p^{k-1}(p-1)</span>。若 <span class="tex-math">(a,m)=1</span>，则 <span class="tex-math">a^{\varphi(m)}\equiv1\pmod m</span>。若 <span class="tex-math">p</span> 为素数，则对任意整数 <span class="tex-math">a</span> 有 <span class="tex-math">a^p\equiv a\pmod p</span>。</p>
</div>

## 四、多项式

### 零点、重数与系数

<div class="exam-body" v-pre>
<p>对 <span class="tex-math">a\in F</span>，<span class="tex-math">f(x)=(x-a)q(x)+f(a)</span>，故 <span class="tex-math">f(a)=0</span> 当且仅当 <span class="tex-math">(x-a)\mid f</span>。非零 <span class="tex-math">n</span> 次多项式至多有 <span class="tex-math">n</span> 个不同根。唯一写成 <span class="tex-math">f=(x-a)^m g,\ g(a)\ne0</span> 时，<span class="tex-math">m</span> 是 <span class="tex-math">a</span> 的重数，允许为 0。若 <span class="tex-math">m\ge1</span>，则 <span class="tex-math">(x-a)^{m-1}\mid f'</span>。因此 <span class="tex-math tex-display">a\text{ 是重根}\iff f(a)=f'(a)=0\iff \gcd(f,f')(a)=0.</span> 单根满足 <span class="tex-math">f(a)=0</span> 且 <span class="tex-math">f'(a)\ne0</span>。若 <span class="tex-math">\gcd(f,f')=1</span> 则无重根。正特征下形式导数可能恒为零，如 <span class="tex-math">\mathbb F_p[x]</span> 中 <span class="tex-math">(x^p-1)'=0</span>。</p>
<p>若 <span class="tex-math">f=\sum_{j=0}^n a_jx^j=a_n\prod_{i=1}^n(x-x_i)</span>，<span class="tex-math">a_n\ne0</span>，计重数列根。Vieta 定理给出 <span class="tex-math tex-display">e_k(x_1,\ldots,x_n)=\sum_{1\le i_1&lt;\cdots&lt;i_k\le n}x_{i_1}\cdots x_{i_k}
=(-1)^k\frac{a_{n-k}}{a_n}.</span> 任意对称多项式都能唯一写成初等对称多项式 <span class="tex-math">e_1,\ldots,e_n</span> 的多项式，后者代数独立。例如 <span class="tex-math">\sum_i x_i^2=e_1^2-2e_2</span>。判别式 <span class="tex-math">a_n^{2n-2}\prod_{i&lt;j}(x_i-x_j)^2</span> 在有重根时且仅在此时为零。</p>
</div>

### 不可约性

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>次数最小的非常数因子必不可约。二、三次多项式不可约等价于没有域内零点；四次起可能没有根却有两个二次因子。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>代数学基本定理说明每个非常数复多项式都有根，因而按重数计有与次数相同个根。复数域上不可约多项式只有一次的，实数域上还有判别式小于零的二次多项式。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>在 <span class="tex-math">\mathbb{Z}[x]</span> 中除数首一时带余除法可行。系数的正最大公因数为 1 的多项式称本原多项式。每个非零有理系数多项式可唯一写成 <span class="tex-math">c f_0</span>，其中 <span class="tex-math">c\in\mathbb{Q}^\times</span>，<span class="tex-math">f_0</span> 为首项系数为正的本原整系数多项式。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>Gauss 引理说明非零整系数多项式的乘积本原当且仅当各因子均本原。本原非常数多项式在 <span class="tex-math">\mathbb{Z}[x]</span> 与 <span class="tex-math">\mathbb{Q}[x]</span> 中的不可约性相同。若 <span class="tex-math">R</span> 是唯一分解整环，则 <span class="tex-math">R[x]</span> 也是。<span class="tex-math">\mathbb{Z}[x]</span> 的单位只有 <span class="tex-math">\pm1</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>若整系数 <span class="tex-math">f</span> 有既约有理根 <span class="tex-math">p/q</span> 且 <span class="tex-math">p\ne0</span>，则 <span class="tex-math">p\mid a_0,\ q\mid a_n</span>。常数项为零时先提出 <span class="tex-math">x</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>Eisenstein 判别法要求有素数 <span class="tex-math">p</span> 满足 <span class="tex-math">p\nmid a_n</span>，<span class="tex-math">p\mid a_i\ (0\le i&lt;n)</span>，而 <span class="tex-math">p^2\nmid a_0</span>，则 <span class="tex-math">f</span> 在 <span class="tex-math">\mathbb{Q}[x]</span> 中不可约。整平移 <span class="tex-math">f(x)\mapsto f(x+h)</span> 保持不可约性。</p>
</dd>
</dl>
<p><strong>例</strong>对 <span class="tex-math">f=x^4+1</span>，平移得 <span class="tex-math">f(x+1)=x^4+4x^3+6x^2+4x+2</span>。以 <span class="tex-math">p=2</span> 应用 Eisenstein 判别法，再用平移和本原性，知 <span class="tex-math">f</span> 在 <span class="tex-math">\mathbb{Z}[x]</span> 中不可约。</p>
</div>
