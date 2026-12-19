---
title: "2020 年秋季学期代数学基础期末试卷"
---

# 2020 年秋季学期代数学基础期末试卷

<div class="exam-links">

[下载 PDF（69 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/basic-algebra/pdf/2020-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/basic-algebra/latex/2020-fall-final/2020-fall-final.tex)

</div>

## 一、（15 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">2021^{2021}</span> 的末三位数字。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对 <span class="tex-math">2021</span> 的每个素因子 <span class="tex-math">p</span> 找出一个模 <span class="tex-math">p</span> 原根。</p>
</dd>
</dl>
</div>

## 二、（10 分）

<div class="exam-body" v-pre>
<p>令 <span class="tex-math">F_n = 2^{2^n} + 1,\ n \ge 1</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 <span class="tex-math">(F_i, F_j) = 1,\ \forall\, i \ne j</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>利用 (1) 证明素数有无穷多个。</p>
</dd>
</dl>
</div>

## 三、（15 分）

<div class="exam-body" v-pre>
<p>若正整数 <span class="tex-math">n</span> 满足 <span class="tex-math">\sum_{1 \le d \mid n} d = 2n</span>，则称 <span class="tex-math">n</span> 为完全数。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明偶完全数具有形式 <span class="tex-math">2^{p-1}(2^p - 1)</span>，其中 <span class="tex-math">p</span> 和 <span class="tex-math">2^p - 1</span> 均为素数。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>试找出 <span class="tex-math">100</span> 以内的所有完全数。</p>
</dd>
</dl>
</div>

## 四、（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">n &gt; 1</span> 为正整数。令 <span class="tex-math">\zeta_n = e^{\frac{2\pi i}{n}}</span> 为 <span class="tex-math">n</span> 次复单位根，其中 <span class="tex-math">i = \sqrt{-1}</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">0 \le k \le n</span> 为整数。<span class="exam-errata">（勘误：原文为 <span class="tex-math">0 \le k \le n</span>；当 <span class="tex-math">k=n</span> 时乘积含 <span class="tex-math">i=0</span> 项 <span class="tex-math">\zeta_n^n - \zeta_n^0 = 0</span>，通常应为 <span class="tex-math">0 \le k \le n-1</span>）</span>试计算 <span class="tex-math tex-display">\prod_{0 \le i \le n-1,\, i \ne k} (\zeta_n^k - \zeta_n^i).</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>利用 (1) 中结论，计算 <span class="tex-math">\sin 1^\circ \sin 2^\circ \sin 3^\circ \cdots \sin 90^\circ</span>。</p>
</dd>
</dl>
</div>

## 五、（10 分）

<div class="exam-body" v-pre>
<p>求所有素数 <span class="tex-math">p</span> 使得 <span class="tex-math">x^2 - 10</span> 在 <span class="tex-math">\mathbb{F}_p[x]</span> 中可约，其中 <span class="tex-math">\mathbb{F}_p</span> 为 <span class="tex-math">p</span>-元域。</p>
</div>

## 六、（10 分）

<div class="exam-body" v-pre>
<p>对有理数 <span class="tex-math">x</span>，令 <span class="tex-math">[x]</span> 表示不超过 <span class="tex-math">x</span> 的最大整数。<span class="exam-note">（注：原卷 (1)、(2) 省略“证明”二字）</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对任意素数 <span class="tex-math">p</span>，<span class="tex-math">p</span> 在 <span class="tex-math">n!</span> 中出现的指数恰为 <span class="tex-math">\left[\dfrac{n}{p}\right] + \left[\dfrac{n}{p^2}\right] + \left[\dfrac{n}{p^3}\right] + \cdots</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对任意 <span class="tex-math">n = m_1 + m_2 + \cdots + m_k,\ k \ge 1,\ m_i \ge 1</span>，<span class="tex-math">\dfrac{n!}{m_1! m_2! \cdots m_k!}</span> 为整数。</p>
</dd>
</dl>
</div>

## 七、（35 分）

<div class="exam-body" v-pre>
<p>令 <span class="tex-math">\mathcal{A} = \{f \mid f : \mathbb{Z}_+ \to \mathbb{Q}\}</span> 为取值在有理数域的数论函数全体。记 <span class="tex-math">\epsilon</span> 为由 <span class="tex-math">\epsilon(1) = 1,\ \epsilon(n) = 0,\ \forall\, n \ge 2</span> 给出的函数。考察 <span class="tex-math">\mathcal{A}</span> 上运算： <span class="tex-math tex-display">(f + g)(n) = f(n) + g(n),\quad (fg)(n) = f(n)g(n),\quad (f * g)(n) = \sum_{1 \le d \mid n} f(d)g\!\left(\frac{n}{d}\right).</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 <span class="tex-math">(\mathcal{A}, +, *)</span> 形成一个含幺交换环，其幺元恰为 <span class="tex-math">\epsilon</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明 <span class="tex-math">f(g * h) = (fg) * h + g * (fh),\ \forall\, f, g, h \in \mathcal{A}</span>；<span class="exam-errata">（勘误：原文漏写 <span class="tex-math">f</span> 为完全加性函数的条件，即 <span class="tex-math">f(mn) = f(m) + f(n),\ \forall\, m, n \in \mathbb{Z}_+</span>；对一般 <span class="tex-math">f \in \mathcal{A}</span> 不成立，如 <span class="tex-math">f = g = h = \mathbf{1}</span>、<span class="tex-math">n = 1</span> 时左端为 <span class="tex-math">1</span>，右端为 <span class="tex-math">2</span>）</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>证明 <span class="tex-math">f \in \mathcal{A}</span> 在运算 <span class="tex-math">*</span> 下可逆当且仅当 <span class="tex-math">f(1) \ne 0</span>；记 <span class="tex-math">f</span> 的逆为 <span class="tex-math">f^{-1}</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>证明 <span class="tex-math">\mu * \mathbf{1} = \epsilon</span>，其中 <span class="tex-math">\mu</span> 为莫比乌斯函数，即 <span class="tex-math">\mu(1) = 1</span>，<span class="tex-math">\mu(n) = (-1)^s</span> 若 <span class="tex-math">n</span> 为 <span class="tex-math">s</span> 个互不相同的素数的乘积，否则 <span class="tex-math">\mu(n) = 0</span>，<span class="tex-math">\mathbf{1}</span> 为值等于 <span class="tex-math">1</span> 的常值函数。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>证明所有非 <span class="tex-math">0</span> 的积性函数（即 <span class="tex-math">f(mn) = f(m)f(n),\ \forall\, (m, n) = 1</span>）在 <span class="tex-math">*</span> 下形成一个群。</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>设 <span class="tex-math">f \in \mathcal{A}</span> 为非 <span class="tex-math">0</span> 积性函数。试求 <span class="tex-math">f^{-1}</span>。</p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p>试找出 <span class="tex-math">(\mathcal{A}, *)</span> 中有限阶元。</p>
</dd>
</dl>
</div>
