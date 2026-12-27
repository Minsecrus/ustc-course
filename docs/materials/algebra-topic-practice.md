---
pageClass: material-page
title: "代数学基础 · 往年题专题练习"
---

# 代数学基础 · 往年题专题练习

<div class="exam-links">

[全部资料](/materials/) · [代数学基础](/math/basic-algebra/) · [下载 PDF（110 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/math-review/pdf/algebra-topic-practice.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/math-review/algebra-topic-practice.tex)

</div>

> **专题练习**　按初等数论、原根与二次剩余、多项式、环与域分列 19 组往年题，无答案。 据 2025 年秋季《代数学基础往年题精选》纯试题版重排，原资料未署名。

<div class="exam-body" v-pre>
<p><span class="exam-note">（注：据 2025 年秋季《代数学基础往年题精选》纯试题版重排，原资料未署名。）</span></p>
<p><strong>选题范围</strong> 年秋季这门课从 3 学分调整为 2 学分，删去了循环群、对称群等内容。原选集按调整后的范围取题，并略去了与作业重复的题目。建议先做作业，再独立完成以下 19 组练习。原选集未附答案。</p>
</div>

## 一、初等数论

### 第 1 组　扩展 Euclid 算法

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">d=(1859,1573)</span>，求 <span class="tex-math">d</span> 及一组整数 <span class="tex-math">x,y</span> 使得 <span class="tex-math">1859x+1573y=d</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>在 <span class="tex-math">\mathbb F_3[x]</span> 中，设 <span class="tex-math">f=x^7-x^5+x^4+x^2+1</span>，<span class="tex-math">g=x^6-x^3-x^2+1</span>。求 <span class="tex-math">\gcd(f,g)</span>，并找一组多项式 <span class="tex-math">u,v\in\mathbb F_3[x]</span> 使得 <span class="tex-math">fu+gv=\gcd(f,g)</span>。</p>
</dd>
</dl>
</div>

### 第 2 组　解同余方程与方程组

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>解 <span class="tex-math">3^{2022}x\equiv6\pmod{23}</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>解同余方程组 <span class="tex-math tex-display">25x\equiv15\pmod{35},\qquad x\equiv4\pmod{11},\qquad x\equiv16\pmod{17}.</span></p>
</dd>
</dl>
</div>

### 第 3 组　完全数与约数和

<div class="exam-body" v-pre>
<p>记 <span class="tex-math">\sigma(n)=\sum_{0&lt;d\mid n}d</span> 为正整数 <span class="tex-math">n</span> 的正约数之和。若 <span class="tex-math">\sigma(n)=2n</span>，称 <span class="tex-math">n</span> 为完全数。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>若 <span class="tex-math">n=\prod_{i=1}^m p_i^{k_i}</span>，其中 <span class="tex-math">p_i</span> 为不同素数，<span class="tex-math">k_i</span> 为正整数，证明 <span class="tex-math">\displaystyle \sigma(n)=\prod_{i=1}^m\frac{p_i^{k_i+1}-1}{p_i-1}</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>证明 <span class="tex-math">\sigma</span> 是积性函数，即对互素的正整数 <span class="tex-math">m,n</span> 有 <span class="tex-math">\sigma(mn)=\sigma(m)\sigma(n)</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>证明偶完全数的形式为 <span class="tex-math">n=2^{p-1}(2^p-1)</span>，其中 <span class="tex-math">p</span> 和 <span class="tex-math">2^p-1</span> 均为素数。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>找出 100 以内的所有完全数。</p>
</dd>
</dl>
<p><span class="exam-note">（注：大于 100 的前几个完全数为 <span class="tex-math">496,8128,33550336</span>。）</span></p>
</div>

### 第 4 组　Euler 定理与 Euler 函数

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求 <span class="tex-math">2021^{2021}</span> 的末三位数字。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求 <span class="tex-math">2021^{82}</span> 的末两位数字。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>对任意正整数 <span class="tex-math">n</span>，证明 <span class="tex-math">n\mid\varphi(2^n-1)</span>。</p>
</dd>
</dl>
</div>

### 第 5 组　阶乘与多项式系数

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>对任意素数 <span class="tex-math">p</span>，证明 <span class="tex-math">p</span> 在 <span class="tex-math">n!</span> 的素因子分解中出现的次数为 <span class="tex-math">\displaystyle\sum_{k=1}^\infty\left\lfloor\frac n{p^k}\right\rfloor</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>对任意非负整数 <span class="tex-math">m_1,\ldots,m_k</span>，令 <span class="tex-math">n=m_1+\cdots+m_k</span>，证明 <span class="tex-math">\displaystyle\binom{n}{m_1,\ldots,m_k}=\frac{n!}{m_1!\cdots m_k!}</span> 为整数。</p>
</dd>
</dl>
<p><span class="exam-note">（注：多项式系数可解释为将 <span class="tex-math">n</span> 个不同元素分到 <span class="tex-math">k</span> 个有标号的子集、第 <span class="tex-math">i</span> 个子集含 <span class="tex-math">m_i</span> 个元素的分法数。）</span></p>
</div>

## 二、原根与二次剩余

### 第 6 组　Legendre 符号

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求所有满足 <span class="tex-math">\displaystyle\left(\frac{-2}{p}\right)=1</span> 的奇素数 <span class="tex-math">p</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>计算 <span class="tex-math">\displaystyle\left(\frac{-654}{1823}\right)</span> 和 <span class="tex-math">\displaystyle\left(\frac{-598}{257}\right)</span>。</p>
</dd>
</dl>
</div>

### 第 7 组　二次剩余

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求所有素数 <span class="tex-math">p</span>，使得 <span class="tex-math">x^2+2x+11</span> 在 <span class="tex-math">\mathbb F_p</span> 上不可约。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求所有使 <span class="tex-math">x^2\equiv10\pmod p</span> 有解的素数 <span class="tex-math">p</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设素数 <span class="tex-math">p\equiv7\pmod{40}</span>，证明不存在整数 <span class="tex-math">x,y</span> 使得 <span class="tex-math">p=x^2-10y^2</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>不定方程 <span class="tex-math">x^2+2y^2=2023</span> 是否有整数解？</p>
</dd>
</dl>
</div>

### 第 8 组　寻找原根

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>对 2021 的每一个素因子，找一个它的原根。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>分别求模 <span class="tex-math">23,23^2,2\times23^2</span> 的一个原根。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求模 121 意义下有多少个两两互不同余的原根。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>证明 <span class="tex-math">a</span> 是模 257 的原根当且仅当 <span class="tex-math">a</span> 是模 257 的二次非剩余。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">n</span> 为正整数，<span class="tex-math">p=2^{4n}+1</span> 是素数，证明 7 是模 <span class="tex-math">p</span> 的原根。</p>
</dd>
</dl>
</div>

## 三、多项式理论

### 第 9 组　判断与证明

<div class="exam-body" v-pre>
<p>下列说法若正确，给出证明；若错误，给出反例。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>对素数 <span class="tex-math">p</span>，分圆多项式 <span class="tex-math">\Phi_p(x)=(x^p-1)/(x-1)</span> 在 <span class="tex-math">\mathbb{Z}[x]</span> 上不可约。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">R</span> 为交换环，<span class="tex-math">f\in R[x]</span>，<span class="tex-math">\deg f=n&gt;0</span>，则 <span class="tex-math">f</span> 在 <span class="tex-math">R</span> 中至多有 <span class="tex-math">n</span> 个根。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>若 <span class="tex-math">f\in\mathbb{Q}[x]</span>，则 <span class="tex-math">\gcd(f,f')\ne1</span> 当且仅当存在不可约多项式 <span class="tex-math">q\in\mathbb{Q}[x]</span> 满足 <span class="tex-math">q^2\mid f</span>。</p>
</dd>
</dl>
</div>

### 第 10 组　因式与根

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)=x^4-x^3-x^2+2x+1</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求 <span class="tex-math">f</span> 在 <span class="tex-math">\mathbb{Z}[x]</span> 上的因式分解。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">\alpha_1,\ldots,\alpha_4\in\mathbb{C}</span> 为其 4 个根，求 <span class="tex-math">\sum_{i=1}^4\alpha_i^2</span> 及 <span class="tex-math">\sum_{i=1}^4\alpha_i^{-1}</span>。</p>
</dd>
</dl>
</div>

### 第 11 组　单位根

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">n\ge1</span> 为正整数，<span class="tex-math">\zeta_n=\mathrm{e}^{2\pi\mathrm{i}/n}</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>对整数 <span class="tex-math">0\le k\le n</span>，计算 <span class="tex-math">\displaystyle\prod_{\substack{0\le j\le n-1\\j\ne k}}(\zeta_n^k-\zeta_n^j)</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>利用上题的结论，求 <span class="tex-math">\sin1^\circ\sin2^\circ\cdots\sin90^\circ</span> 的值。</p>
</dd>
</dl>
<p><span class="exam-note">（注：原题允许 <span class="tex-math">k=n</span>，此时乘积中含 <span class="tex-math">j=0</span> 对应的零因子。）</span></p>
</div>

### 第 12 组　构造有限域

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)=x^3+x^2-2x-1</span>，其一个复根为 <span class="tex-math">\alpha</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>证明 <span class="tex-math">f</span> 在 <span class="tex-math">\mathbb{Z}[x]</span> 上不可约，且无重根。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>证明 <span class="tex-math">\alpha^2-2</span> 也是 <span class="tex-math">f</span> 的根，并求出所有根。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>考虑 <span class="tex-math">f</span> 在 <span class="tex-math">\mathbb F_2[x]</span> 上的约化多项式 <span class="tex-math">g</span>，证明 <span class="tex-math">g</span> 不可约。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>是否存在八元有限域？若存在，给出构造；若不存在，给出理由。</p>
</dd>
</dl>
</div>

### 第 13 组　有理系数因式

<div class="exam-body" v-pre>
<p>若 <span class="tex-math">f\in\mathbb{Z}[x]</span>，<span class="tex-math">g\in\mathbb{Q}[x]</span>，且 <span class="tex-math">g\mid f</span> 在 <span class="tex-math">\mathbb{Q}[x]</span> 中成立，证明 <span class="tex-math">g\in\mathbb{Z}[x]</span>。</p>
<p><span class="exam-errata">（勘误：原命题缺条件。如 <span class="tex-math">f=x,\ g=x/2</span> 即为反例。若要求 <span class="tex-math">f,g</span> 均为首一多项式，可由 Gauss 引理证明。）</span></p>
</div>

### 第 14 组　用约化多项式判断不可约性的反例

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)=x^4+1</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>证明 <span class="tex-math">f</span> 在 <span class="tex-math">\mathbb{Z}[x]</span> 中不可约。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>令 <span class="tex-math">\varphi_p:\mathbb{Z}[x]\to\mathbb F_p[x]</span> 将系数模素数 <span class="tex-math">p</span> 约化。证明对任意素数 <span class="tex-math">p</span>，<span class="tex-math">\varphi_p(f)</span> 在 <span class="tex-math">\mathbb F_p[x]</span> 中可约。</p>
</dd>
</dl>
</div>

### 第 15 组　提升同余方程的解

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)=\sum_{i=0}^n a_ix^i\in\mathbb{Z}[x]</span>，<span class="tex-math">f'(x)=\sum_{i=1}^n ia_ix^{i-1}</span>。设 <span class="tex-math">p</span> 为素数，<span class="tex-math">\ell&gt;1</span> 为整数。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>证明对任意整数 <span class="tex-math">x,y</span> 有 <span class="tex-math tex-display">f(x+p^{\ell-1}y)\equiv f(x)+p^{\ell-1}yf'(x)\pmod{p^\ell}.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">f(x)\equiv0\pmod p</span> 与 <span class="tex-math">f'(x)\equiv0\pmod p</span> 无公共解。证明若 <span class="tex-math">x_1</span> 为前式的解，则存在 <span class="tex-math">f(x)\equiv0\pmod{p^\ell}</span> 的解 <span class="tex-math">x_\ell</span> 使得 <span class="tex-math">x_\ell\equiv x_1\pmod p</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>在第 2 问假设下，证明 <span class="tex-math">f(x)\equiv0\pmod p</span> 与 <span class="tex-math">f(x)\equiv0\pmod{p^\ell}</span> 的解数相同。特别地，<span class="tex-math">x^p\equiv x\pmod{p^\ell}</span> 有 <span class="tex-math">p</span> 个解。</p>
</dd>
</dl>
</div>

## 四、环与域

### 第 16 组　赋值同态

<div class="exam-body" v-pre>
<p>对任意 <span class="tex-math">\alpha\in\mathbb{C}</span>，定义 <span class="tex-math">\varphi_\alpha:\mathbb{Q}[x]\to\mathbb{C},\ f\mapsto f(\alpha)</span>，记 <span class="tex-math">\operatorname{im}\varphi_\alpha=\mathbb{Q}[\alpha]</span>。判断 <span class="tex-math">\mathbb{Q}[\pi]</span> 是否为 <span class="tex-math">\mathbb{C}</span> 的子环、子域。</p>
</div>

### 第 17 组　有限整环

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">R</span> 为有限交换环（<span class="tex-math">1\ne0</span>）。若对任意 <span class="tex-math">a,b,c\in R</span>，从 <span class="tex-math">ab=ac</span> 且 <span class="tex-math">a\ne0</span> 能推出 <span class="tex-math">b=c</span>，称 <span class="tex-math">R</span> 满足消去律。证明 <span class="tex-math">R</span> 为整环的充要条件是 <span class="tex-math">R</span> 为域。</p>
</div>

### 第 18 组　素元和不可约元

<div class="exam-body" v-pre>
<p>在通常的复数加法和乘法下，<span class="tex-math">\mathbb{Z}[\sqrt{-5}]=\{a+b\sqrt{-5}\mid a,b\in\mathbb{Z}\}</span> 是交换环。对非零非单位元 <span class="tex-math">p</span>，若 <span class="tex-math">p=ab</span> 必有 <span class="tex-math">a,b</span> 之一是单位，称 <span class="tex-math">p</span> 为不可约元；若 <span class="tex-math">p\mid ab</span> 必有 <span class="tex-math">p\mid a</span> 或 <span class="tex-math">p\mid b</span>，称 <span class="tex-math">p</span> 为素元。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>说明 <span class="tex-math">\mathbb{Z}[\sqrt{-5}]</span> 是整环，并求其单位。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>分别判断 2 是否为 <span class="tex-math">\mathbb{Z}[\sqrt{-5}]</span> 的素元、不可约元。</p>
</dd>
</dl>
<p><span class="exam-errata">（勘误：原题给出的不可约元定义缺少分解条件，此处已补全。）</span></p>
</div>

### 第 19 组　数论函数与 Dirichlet 卷积

<div class="exam-body" v-pre>
<p>令 <span class="tex-math">A=\{f\mid f:\mathbb{Z}_{+}\to\mathbb{Q}\}</span>，<span class="tex-math">\varepsilon(1)=1</span>，<span class="tex-math">\varepsilon(n)=0\ (n\ge2)</span>。定义 <span class="tex-math tex-display">(f+g)(n)=f(n)+g(n),\qquad (fg)(n)=f(n)g(n),\qquad
(f*g)(n)=\sum_{0&lt;d\mid n}f(d)g(n/d).</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>证明 <span class="tex-math">(A,+,*)</span> 是含幺交换环，幺元是 <span class="tex-math">\varepsilon</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>证明对任意 <span class="tex-math">f,g,h\in A</span> 有 <span class="tex-math">f(g*h)=(fg)*h+g*(fh)</span>。</p>
<p><span class="exam-errata">（勘误：原式对任意 <span class="tex-math">f</span> 不成立，取 <span class="tex-math">f=g=h=\varepsilon</span> 即知。可改为要求 <span class="tex-math">f(mn)=f(m)+f(n)</span> 对所有正整数 <span class="tex-math">m,n</span> 成立。）</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>证明 <span class="tex-math">f</span> 对卷积 <span class="tex-math">*</span> 可逆当且仅当 <span class="tex-math">f(1)\ne0</span>，记其逆为 <span class="tex-math">f^{-1}</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>证明 <span class="tex-math">\mu*1=\varepsilon</span>，其中 <span class="tex-math">1</span> 是常值函数，而 Möbius 函数满足 <span class="tex-math">\mu(1)=1</span>，当 <span class="tex-math">n</span> 是 <span class="tex-math">s</span> 个互异素数的乘积时 <span class="tex-math">\mu(n)=(-1)^s</span>，其余情形 <span class="tex-math">\mu(n)=0</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>证明全体非零积性函数对 <span class="tex-math">*</span> 构成群。这里积性指 <span class="tex-math">(m,n)=1</span> 时 <span class="tex-math">f(mn)=f(m)f(n)</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">f\in A</span> 是非零积性函数，求 <span class="tex-math">f^{-1}</span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>找出 <span class="tex-math">(A,*)</span> 中的有限阶元。</p>
</dd>
</dl>
</div>
