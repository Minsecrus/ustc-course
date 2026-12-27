---
pageClass: material-page
title: "代数学基础 · 期中复习提纲"
---

# 代数学基础 · 期中复习提纲

<div class="exam-links">

[全部资料](/materials/) · [代数学基础](/math/basic-algebra/) · [下载 PDF（110 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/math-review/pdf/algebra-midterm-review.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/math-review/algebra-midterm-review.tex)

</div>

> **复习提纲**　从群、环、域的定义出发，梳理群论基础、整数整除、同余与解题方法。 据原神 2023 年 11 月 23 日个人提纲整理，保留当时课程范围，补充条件与例题。

<div class="exam-body" v-pre>
<p><span class="exam-note">（注：据原神 2023 年 11 月 23 日个人提纲整理，保留当时课程范围，补充条件与例题。）</span></p>
<p><strong>怎样用这份提纲</strong>原稿是作者为期中复习整理的个人笔记，略去大量证明、例子和部分课程内容。本篇按原有四章重编，附少量自测例题。建议读到结论时先遮住后文，写出证明或例子，再检查假设。课程范围以所在学期的讲义和课本为准。</p>
</div>

## 一、群、环、域的定义与判定

### 从运算检查公理

<div class="exam-body" v-pre>
<p>首先检查运算的封闭性。非空集合上的运算满足结合律，就得到半群；再有双边幺元，得到含幺半群；每个元素又有双边逆元，得到群。满足交换律的群称为阿贝尔群。群中幺元和逆元唯一，左右消去律都成立，且 <span class="tex-math">(ab)^{-1}=b^{-1}a^{-1}</span>。</p>
<p>环 <span class="tex-math">R</span> 的加法构成阿贝尔群，乘法构成含幺半群，二者满足左右分配律。这里约定环有幺元，子环与原环共用幺元。由 <span class="tex-math">a(0+0)=a0+a0</span> 得 <span class="tex-math">a0=0</span>，同理 <span class="tex-math">0a=0</span>。因此 <span class="tex-math">1=0</span> 当且仅当 <span class="tex-math">R</span> 是零环。两边的分配律反复使用给出 <span class="tex-math tex-display">\left(\sum_{i=1}^m a_i\right)\left(\sum_{j=1}^n b_j\right)=
\sum_{i=1}^m\sum_{j=1}^n a_ib_j.</span></p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>乘法交换的环称为交换环。非零交换环中，若 <span class="tex-math">ab=0</span> 必推出 <span class="tex-math">a=0</span> 或 <span class="tex-math">b=0</span>，称为整环。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>环中所有乘法可逆元构成单位群 <span class="tex-math">R^\times</span>。非零交换环中每个非零元均为单位，就得到域 <span class="tex-math">K</span>，此时 <span class="tex-math">K^\times=K\setminus\{0\}</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>对非空 <span class="tex-math">H\subseteq G</span>，<span class="tex-math">H</span> 为子群当且仅当 <span class="tex-math">a,b\in H</span> 推出 <span class="tex-math">ab^{-1}\in H</span>。依次取 <span class="tex-math">a=b</span>、<span class="tex-math">a=1</span>，再用所得的逆元检验乘法封闭。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>子环判定只需检查含 1、减法封闭、乘法封闭。域的子环若还对所有非零元的求逆封闭，就是子域。例如 <span class="tex-math">\mathbb{Z}\subseteq\mathbb{Q}</span> 是子环，但 <span class="tex-math">2^{-1}\notin\mathbb{Z}</span>。</p>
</dd>
</dl>
</div>

### 理想与整环

<div class="exam-body" v-pre>
<p>环 <span class="tex-math">R</span> 的双边理想 <span class="tex-math">I</span> 是加法子群，且 <span class="tex-math">a\in I,r\in R</span> 时 <span class="tex-math">ar,ra\in I</span>。任意两个理想的和、交、积仍是理想。注意积要允许有限项相加，即 <span class="tex-math tex-display">I+J=\{a+b\mid a\in I,b\in J\},\qquad
IJ=\left\{\sum_{k=1}^n a_kb_k\ \middle|\ a_k\in I,b_k\in J,\ n\ge1\right\}.</span> 含 <span class="tex-math">a_1,\ldots,a_n</span> 的最小理想记作 <span class="tex-math">(a_1,\ldots,a_n)</span>。在交换环里它等于 <span class="tex-math">a_1R+\cdots+a_nR</span>。由一个元素生成的叫主理想。<span class="tex-math">aR=(0)</span> 当且仅当 <span class="tex-math">a=0</span>，<span class="tex-math">aR=R</span> 当且仅当 <span class="tex-math">a</span> 是单位。</p>
<p>整环中，若非零非单位 <span class="tex-math">p</span> 的每个分解 <span class="tex-math">p=ab</span> 都有一个因子为单位，则 <span class="tex-math">p</span> 不可约。以下三条定义从分解、理想、除法三个角度描述整环。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>唯一分解整环（UFD）中每个非零非单位都是不可约元之积，分解除次序和相伴关系外唯一。相伴指相差一个单位因子。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>主理想整环（PID）的每个理想均为主理想。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>欧几里得整环（ED）带有函数 <span class="tex-math">\delta:R\setminus\{0\}\to\mathbb{Z}_{&gt;0}</span>，对 <span class="tex-math">a,b\in R,\ b\ne0</span> 可写 <span class="tex-math">a=qb+r</span>，其中 <span class="tex-math">r=0</span> 或 <span class="tex-math">\delta(r)&lt;\delta(b)</span>。</p>
</dd>
</dl>
</div>

### 同态、核与像

<div class="exam-body" v-pre>
<p>群同态满足 <span class="tex-math">f(ab)=f(a)f(b)</span>，从而 <span class="tex-math">f(1)=1</span>，<span class="tex-math">f(a^{-1})=f(a)^{-1}</span>。核 <span class="tex-math">\ker f=f^{-1}(\{1\})</span> 和像 <span class="tex-math">\operatorname{im}f=f(G)</span> 分别是定义域和值域的子群。<span class="tex-math">f</span> 单射等价于 <span class="tex-math">\ker f=\{1\}</span>，因为 <span class="tex-math">f(a)=f(b)</span> 等价于 <span class="tex-math">ab^{-1}\in\ker f</span>。</p>
<p>环同态保持加法、乘法和 1，故保持 0、负元及可逆元的逆，且在单位群上诱导群同态。其像为子环，核 <span class="tex-math">f^{-1}(\{0\})</span> 是理想；目标环非零时核不含 1。环同态单射等价于核为零理想。双射同态称为同构，其逆亦为同构。<span class="tex-math">G</span> 到自身的同构在复合下构成 <span class="tex-math">\operatorname{Aut}(G)</span>。</p>
</div>

## 二、群论基础

<div class="exam-body" v-pre>
<p>本节按原提纲复习循环群和陪集，未展开正规子群和商群。</p>
</div>

### 生成元与阶

<div class="exam-body" v-pre>
<p><span class="tex-math">\langle S\rangle</span> 是包含 <span class="tex-math">S</span> 的最小子群。若 <span class="tex-math">G=\langle S\rangle</span> 且 <span class="tex-math">S</span> 有限，称为有限生成群。单个元素 <span class="tex-math">g</span> 生成 <span class="tex-math">\langle g\rangle=\{g^j\mid j\in\mathbb{Z}\}</span>，称为循环群。使 <span class="tex-math">g^k=1</span> 的最小正整数 <span class="tex-math">k</span> 是 <span class="tex-math">g</span> 的阶；若不存在，则阶为无穷。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>若 <span class="tex-math">\operatorname{ord}(g)=k&lt;\infty</span>，则 <span class="tex-math">g^n=1\iff k\mid n</span>，<span class="tex-math">g^i=g^j\iff i\equiv j\pmod k</span>。故 <span class="tex-math">\langle g\rangle=\{1,g,\ldots,g^{k-1}\}\cong\mathbb{Z}/k\mathbb{Z}</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>若阶无穷，则各整数次幂互异，<span class="tex-math">\langle g\rangle\cong\mathbb{Z}</span>。两种情形都有 <span class="tex-math">\operatorname{ord}(g)=|\langle g\rangle|</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>对有限循环群，<span class="tex-math">g^i</span> 为生成元当且仅当 <span class="tex-math">(i,k)=1</span>，故 <span class="tex-math">\operatorname{Aut}(\langle g\rangle)\cong(\mathbb{Z}/k\mathbb{Z})^\times</span>。无穷循环群只有 <span class="tex-math">g,g^{-1}</span> 两个生成元，自同构群同构于 <span class="tex-math">\mathbb{Z}/2\mathbb{Z}</span>。</p>
</dd>
</dl>
<p><span class="tex-math">\mathbb{Z}</span> 的子群恰为 <span class="tex-math">d\mathbb{Z}</span>，<span class="tex-math">d\ge0</span>。<span class="tex-math">\mathbb{Z}/m\mathbb{Z}</span> 的子群恰为 <span class="tex-math">\langle\bar d\rangle</span>，<span class="tex-math">d&gt;0,d\mid m</span>，阶为 <span class="tex-math">m/d</span>。求多个元素生成的子群时有 <span class="tex-math tex-display">\langle a_1,\ldots,a_s\rangle=\gcd(a_1,\ldots,a_s)\mathbb{Z},\quad
\langle\bar a_1,\ldots,\bar a_s\rangle=\langle\overline{\gcd(a_1,\ldots,a_s,m)}\rangle .</span> <strong>例</strong>在 <span class="tex-math">\mathbb{Z}/18\mathbb{Z}</span> 中，<span class="tex-math">\bar6,\bar{15}</span> 生成 <span class="tex-math">\langle\bar3\rangle</span>，阶为 <span class="tex-math">18/3=6</span>。在循环群中将元素写成生成元的幂，可把乘法转为指数加法。指数比较时模数用生成元的阶。</p>
</div>

### 陪集与 Lagrange 定理

<div class="exam-body" v-pre>
<p><span class="tex-math">H\le G</span> 时，<span class="tex-math">aH=\{ah\mid h\in H\}</span> 和 <span class="tex-math">Ha</span> 分别为左、右陪集。两左陪集相等当且仅当 <span class="tex-math">b^{-1}a\in H</span>（比较 <span class="tex-math">aH,bH</span>），否则不交。每个左陪集取一个代表构成代表系 <span class="tex-math">S</span>，则 <span class="tex-math">G=\bigsqcup_{s\in S}sH</span>。右陪集同理，取逆给出两类陪集间的双射，其数目为指数 <span class="tex-math">[G:H]</span>。</p>
<p>有限群满足 <span class="tex-math">|G|=|H|[G:H]</span>。取 <span class="tex-math">H=\langle x\rangle</span>，得 <span class="tex-math">\operatorname{ord}(x)\mid |G|</span>，故 <span class="tex-math">x^{|G|}=1</span>。素数 <span class="tex-math">p</span> 阶的群必同构于 <span class="tex-math">\mathbb{Z}/p\mathbb{Z}</span> 的加法群，<span class="tex-math">p</span> 阶的域必同构于 <span class="tex-math">\mathbb F_p</span>。</p>
</div>

## 三、整数整除

### 整除与带余除法

<div class="exam-body" v-pre>
<p><span class="tex-math">b\ne0</span> 时，<span class="tex-math">b\mid a</span> 指 <span class="tex-math">a=bc</span> 对某整数 <span class="tex-math">c</span> 成立，等价于 <span class="tex-math">a\mathbb{Z}\subseteq b\mathbb{Z}</span>。两整数生成同一个主理想当且仅当它们相差一个符号。整除具有传递性，<span class="tex-math">c\ne0</span> 时可同时乘或约去 <span class="tex-math">c</span>。<span class="tex-math">d\mid a,d\mid b</span> 推出 <span class="tex-math">d\mid ax+by</span>。另有 <span class="tex-math">b\mid a,\ a\ne0</span> 推出 <span class="tex-math">|b|\le |a|</span>。</p>
<p>带余除法给出唯一的 <span class="tex-math">q,r</span> 使 <span class="tex-math">a=bq+r</span>，<span class="tex-math">0\le r&lt;|b|</span>。若 <span class="tex-math">a,b</span> 不全为零，记其正最大公因数为 <span class="tex-math">d</span>。Bézout 定理给出 <span class="tex-math tex-display">d=ax+by,\qquad d\mathbb{Z}=a\mathbb{Z}+b\mathbb{Z},\qquad \gcd(a,b)=\gcd(b,a-bq).</span> 反过来，若正公因数能写成上述线性组合，它就是最大公因数。改变参数符号、交换参数或给一方加上另一方的整数倍都不改变 <span class="tex-math">d</span>。另有 <span class="tex-math">\gcd(a,0)=|a|</span>（<span class="tex-math">a\ne0</span>），<span class="tex-math">\gcd(ma,mb)=|m|d</span>（<span class="tex-math">m\ne0</span>），<span class="tex-math">\gcd(a/d,b/d)=1</span>。</p>
<p><strong>扩展欧几里得算法示例</strong><span class="tex-math">252=2\cdot105+42</span>，<span class="tex-math">105=2\cdot42+21</span>，<span class="tex-math">42=2\cdot21</span>。从最后的非零余数回代得 <span class="tex-math">21=105-2(252-2\cdot105)=5\cdot105-2\cdot252</span>。</p>
</div>

### 素因子与最小公倍数

<div class="exam-body" v-pre>
<p>若 <span class="tex-math">c\mid ab</span> 且 <span class="tex-math">\gcd(c,b)=1</span>，将 <span class="tex-math">cx+by=1</span> 乘以 <span class="tex-math">a</span>，可得 <span class="tex-math">c\mid a</span>。特别地，素数 <span class="tex-math">p\mid ab</span> 推出 <span class="tex-math">p\mid a</span> 或 <span class="tex-math">p\mid b</span>。每个大于 1 的整数有素因子；若素数只有有限个，则它们的积加一没有其中任何一个作因子，矛盾。</p>
<p>每个非零整数唯一写作 <span class="tex-math">\operatorname{sgn}(n)\prod_p p^{v_p(n)}</span>，只有有限多个指数非零。比较指数即可检验整除。对非零 <span class="tex-math">a,b</span>，逐素数取指数的最小值、最大值分别得到 <span class="tex-math">\gcd(a,b)</span> 和最小正公倍数 <span class="tex-math">L</span>。故 <span class="tex-math tex-display">L\mathbb{Z}=a\mathbb{Z}\cap b\mathbb{Z},\qquad L\gcd(a,b)=|ab|,\qquad
\operatorname{lcm}(ma,mb)=|m|L\quad(m\ne0).</span></p>
</div>

## 四、整数同余

### 等价类与一次方程

<div class="exam-body" v-pre>
<p>对正整数 <span class="tex-math">m</span>，<span class="tex-math">a\equiv b\pmod m</span> 指 <span class="tex-math">m\mid a-b</span>。这是等价关系，类 <span class="tex-math">[a]=a+m\mathbb{Z}</span>。同余式可逐项加、减、乘，代入整系数多项式仍同余。可把模数换成它的正因子；多个模数下同时同余等价于模它们的最小公倍数同余。对 <span class="tex-math">c\ne0</span>， <span class="tex-math tex-display">a\equiv b\pmod m\iff ca\equiv cb\pmod{|c|m},\quad
ca\equiv cb\pmod m\iff a\equiv b\pmod{m/\gcd(c,m)}.</span> 解 <span class="tex-math">ax\equiv b\pmod m</span> 时先算 <span class="tex-math">d=\gcd(a,m)</span>。若 <span class="tex-math">d\nmid b</span> 则无解；否则将 <span class="tex-math">a,b,m</span> 同除以 <span class="tex-math">d</span>，求 <span class="tex-math">a/d</span> 模 <span class="tex-math">m/d</span> 的逆，得一个模 <span class="tex-math">m/d</span> 的解类，即模 <span class="tex-math">m</span> 的 <span class="tex-math">d</span> 个解类。对加法群同态 <span class="tex-math">[x]\mapsto[ax]</span>，核为 <span class="tex-math">(m/d)\mathbb{Z}/m\mathbb{Z}</span>，像为 <span class="tex-math">d\mathbb{Z}/m\mathbb{Z}</span>。</p>
<p><strong>例</strong><span class="tex-math">12x\equiv18\pmod{30}</span> 化为 <span class="tex-math">2x\equiv3\pmod5</span>，即 <span class="tex-math">x\equiv4\pmod5</span>。模 30 下有 <span class="tex-math">4,9,14,19,24,29</span> 六个代表。</p>
</div>

### 中国剩余定理与 Euler 函数

<div class="exam-body" v-pre>
<p>若 <span class="tex-math">m_i</span> 两两互素，<span class="tex-math">M=\prod_i m_i</span>，则自然映射 <span class="tex-math">\mathbb{Z}/M\mathbb{Z}\to\prod_i\mathbb{Z}/m_i\mathbb{Z}</span> 是环同构。对 <span class="tex-math">x\equiv a_i\pmod{m_i}</span>，取 <span class="tex-math">M_i=M/m_i</span>，求 <span class="tex-math">u_iM_i\equiv1\pmod{m_i}</span>，则 <span class="tex-math tex-display">x\equiv\sum_i a_i u_i M_i\pmod M.</span> <span class="tex-math">\varphi(m)=|(\mathbb{Z}/m\mathbb{Z})^\times|</span> 计算模 <span class="tex-math">m</span> 的互素剩余类数。由上述同构知 <span class="tex-math">(a,b)=1</span> 时 <span class="tex-math">\varphi(ab)=\varphi(a)\varphi(b)</span>。素数幂满足 <span class="tex-math">\varphi(p^k)=p^{k-1}(p-1)</span>。在单位群中用 Lagrange 定理即得 <span class="tex-math">(a,m)=1</span> 时 <span class="tex-math">a^{\varphi(m)}\equiv1\pmod m</span>。令 <span class="tex-math">m=p</span> 为素数并另验 <span class="tex-math">p\mid a</span> 的情形，得到 <span class="tex-math">a^p\equiv a\pmod p</span>。</p>
</div>
