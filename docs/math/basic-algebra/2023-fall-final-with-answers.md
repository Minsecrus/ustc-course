---
title: "2023 年秋季学期代数学基础期末试卷及参考解答"
---

# 2023 年秋季学期代数学基础期末试卷及参考解答

<div class="exam-links">

[试题](/math/basic-algebra/2023-fall-final) / [答案](/math/basic-algebra/2023-fall-final-answers) / **试题+答案** · [下载 PDF（119 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/basic-algebra/pdf/2023-fall-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/basic-algebra/latex/2023-fall-final/2023-fall-final.tex)

</div>

## 一、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x) = x^7 - x^5 + x^4 + x^2 + 1 \in \mathbb{F}_3[x]</span>，<span class="tex-math">g(x) = x^6 - x^3 - x^2 + 1 \in \mathbb{F}_3[x]</span>，求 <span class="tex-math">(f(x), g(x))</span>。<span class="exam-note">（注：考试时卷面原另有一问要求出 Bézout 定理中的系数，后通知免做，故未录入。）</span></p>
<p><strong>【解答】</strong> 通过 Euclid 算法（或者你发明的任何有趣的算法）可以得到是 <span class="tex-math">(x - 1)</span>。</p>
</div>

## 二、（15 分）

<div class="exam-body" v-pre>
<p>判断下面的说法是否正确，并简述理由或给出反例。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>对于素数 <span class="tex-math">p</span> 和正整数 <span class="tex-math">m</span>，<span class="tex-math">(\mathbb{Z}/p^m\mathbb{Z})^*</span> 是循环群。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>对于素数 <span class="tex-math">p</span>，分圆多项式 <span class="tex-math">\Phi_p(x) = (x^p - 1)/(x - 1)</span> 在 <span class="tex-math">\mathbb{Z}[x]</span> 上不可约。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>设 <span class="tex-math">R</span> 为含幺交换环，<span class="tex-math">f(x) \in R[x]</span>，且 <span class="tex-math">\deg(f(x)) = n</span> 为正整数，则 <span class="tex-math">f(x)</span> 在 <span class="tex-math">R</span> 上的零点个数小于等于 <span class="tex-math">n</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>错误，取 <span class="tex-math">p = 2</span>，<span class="tex-math">m = 3</span>，即考虑 <span class="tex-math">(\mathbb{Z}/8\mathbb{Z})^*</span>，这是一个 Abel 群且含有四个元素 <span class="tex-math">\overline{1}, \overline{3}, \overline{5}, \overline{7}</span>。它们之间有乘法 <span class="tex-math tex-display">\overline{1}^2 = \overline{3}^2 = \overline{5}^2 = \overline{7}^2 = \overline{1},</span> <span class="tex-math tex-display">\overline{3} \cdot \overline{5} = \overline{7},\quad \overline{3} \cdot \overline{7} = \overline{5},\quad \overline{5} \cdot \overline{7} = \overline{3},</span> 于是同构于 Klein 四元群 <span class="tex-math">C_2^2</span>。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>正确。令 <span class="tex-math">x = y + 1</span>，得到 <span class="tex-math tex-display">\Phi_p(y + 1) = y^{p-1} + \binom{p}{1} y^{p-2} + \cdots + \binom{p}{p-2} y + \binom{p}{p-1}.</span> 最后一项的系数就是 <span class="tex-math">p</span>，中间除了首项之外的所有系数被 <span class="tex-math">p</span> 整除，由 Eisenstein 判别法可得到结论。</p>
<p>能使用 Eisenstein 判别法是因为质数 <span class="tex-math">p</span> 在 <span class="tex-math">\mathbb{Z}[\zeta]</span> 中完全分歧，其中 <span class="tex-math">\zeta^p = 1</span><span class="exam-errata">（勘误：此处 <span class="tex-math">\zeta</span> 应为本原 <span class="tex-math">p</span> 次单位根（即 <span class="tex-math">\zeta \neq 1</span>））</span>。我们有 <span class="tex-math">p</span> 在 <span class="tex-math">\mathbb{Z}[\zeta]</span> 中分解为 <span class="tex-math">(1 - \zeta)^{p-1} u</span>，其中 <span class="tex-math">u</span> 是一个单位元。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>错误。我们需要整环条件，当这个条件失效的时候我们给出两个反例。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>反例 1：就选取 <span class="tex-math">R = \mathbb{Z}/8\mathbb{Z}</span>，<span class="tex-math">f(x) = x^2 - 1</span>，根据第一小问我们知道 <span class="tex-math">\overline{1}, \overline{3}, \overline{5}, \overline{7}</span> 均为零点。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>反例 2：我们给出一个极为精彩的反例。选取 <span class="tex-math">R = \widehat{\mathbb{Z}_{(10)}}</span>，即整数环 <span class="tex-math">\mathbb{Z}</span> 在理想 <span class="tex-math">(10)</span> 处的完备化<span class="exam-note">（注：通常记为 <span class="tex-math">\widehat{\mathbb{Z}}_{(10)}</span> 或 <span class="tex-math">\mathbb{Z}_{10} = \varprojlim_n \mathbb{Z}/10^n\mathbb{Z}\cong \mathbb{Z}_2 \times \mathbb{Z}_5</span>）</span>。考虑 <span class="tex-math">f(x) = x^2 - x</span>。我们知道 <span class="tex-math">0</span> 和 <span class="tex-math">1</span> 是零点，但还有两个非平凡的零点分别是 <span class="tex-math">\cdots 109376</span> 和 <span class="tex-math">\cdots 980625</span><span class="exam-errata">（勘误：应为 <span class="tex-math">\cdots 890625</span>（因 <span class="tex-math">109376 + 890625 = 10^6 + 1</span> 且 <span class="tex-math">890625^2 \equiv 890625 \pmod{10^6}</span>，而 <span class="tex-math">980625^2 \equiv 390625 \pmod{10^6}</span>））</span>。这就解释了我们为什么经常看到 <span class="tex-math">625</span> 的平方还是以 <span class="tex-math">625</span> 结尾。比如 <span class="tex-math">0625^2 = 390625</span>。</p>
<p>关于这个反例值得一提的是，注意到这里问题出在我们相当于想在这个环里面做类似开平方根的操作，但是这里面 <span class="tex-math">2</span> 是 <span class="tex-math">10</span> 的因子，所以我们会得到一些不太好的结果。我们也知道如果特征为 <span class="tex-math">p</span> 那么通常开 <span class="tex-math">p</span> 次方根不是一个好主意。</p>
</dd>
</dl>
</dd>
</dl>
</div>

## 三、（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\sigma_1 = (137)(2465) \in S_7</span>，<span class="tex-math">\sigma_2 = (145)(2736) \in S_7</span>。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>求 <span class="tex-math">\sigma = \sigma_1 \sigma_2</span> 的不相交轮换表示，并求 <span class="tex-math">\sigma</span> 的交错数。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>求 <span class="tex-math">\sigma_2, \sigma</span> 的阶。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p><span class="tex-math">\sigma_1, \sigma_2</span> 是否共轭？为什么？</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">(1642)(35)</span>。写开来不难得到逆序数是 <span class="tex-math">8</span>。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><span class="tex-math">12</span>，<span class="tex-math">4</span>。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>共轭。因为 <span class="tex-math">S_n</span> 中两个元素共轭当且仅当它们的不相交轮换表示拥有同样的型。</p>
</dd>
</dl>
</div>

## 四、（10 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>求模 <span class="tex-math">121</span> 的最小原根。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>模 <span class="tex-math">121</span> 意义下有多少个两两互不同余的原根？</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">2</span>，因为 <span class="tex-math tex-display">2^{10} = 1024 \equiv 56 \pmod{121}.</span> <span class="exam-note">（注：同时需确认 <span class="tex-math">2</span> 是模 <span class="tex-math">11</span> 的原根（<span class="tex-math">2^2 \equiv 4,\ 2^5 \equiv -1 \pmod{11}</span>），再由 <span class="tex-math">2^{10} \not\equiv 1 \pmod{121}</span> 可知 <span class="tex-math">2</span> 是模 <span class="tex-math">121 = 11^2</span> 的原根。）</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>因为 <span class="tex-math">(\mathbb{Z}/121\mathbb{Z})^* \simeq \mathbb{Z}/110\mathbb{Z}</span>，故原根数量为 <span class="tex-math">\varphi(110) = \varphi(11)\varphi(5)\varphi(2) = 40</span>。</p>
</dd>
</dl>
</div>

## 五、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x) = x^4 - x^3 - x^2 + 2x - 1</span>。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>在 <span class="tex-math">\mathbb{Z}[x]</span> 中对 <span class="tex-math">f(x)</span> 作因式分解。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>设 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3, \alpha_4</span> 为 <span class="tex-math">f(x)</span> 的四个根，求 <span class="tex-math">\displaystyle\sum_{i=1}^{4} \alpha_i^2</span> 和 <span class="tex-math">\displaystyle\sum_{i=1}^{4} \alpha_i^{-1}</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">f(x) = (x - 1)(x^3 - x + 1)</span>。我们只需要证明 <span class="tex-math">x^3 - x + 1</span> 不可约。而这个方程是三次的，故没有有理根即没有一次因式就不可约。它的有理根只可能是 <span class="tex-math">\pm 1</span>，代入后发现均不是。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>直接取 <span class="tex-math">\alpha_4 = 1</span>。</p>
<p>根据 Vieta 定理，我们知道 <span class="tex-math">\alpha_1 + \alpha_2 + \alpha_3 = 0</span>，<span class="tex-math">\alpha_1 \cdot \alpha_2 + \alpha_2 \cdot \alpha_3 + \alpha_1 \cdot \alpha_3 = -1</span>，<span class="tex-math">\alpha_1 \cdot \alpha_2 \cdot \alpha_3 = -1</span>。于是 <span class="tex-math tex-display">\begin{align*}
\alpha_1^2 + \alpha_2^2 + \alpha_3^2 + \alpha_4^2
&amp;= (\alpha_1 + \alpha_2 + \alpha_3)^2 - 2 \cdot (\alpha_1 \cdot \alpha_2 + \alpha_2 \cdot \alpha_3 + \alpha_1 \cdot \alpha_3) + 1 = 0 + 2 + 1 = 3, \\
\alpha_1^{-1} + \alpha_2^{-1} + \alpha_3^{-1} + \alpha_4^{-1}
&amp;= \frac{\alpha_1 \cdot \alpha_2 + \alpha_2 \cdot \alpha_3 + \alpha_1 \cdot \alpha_3}{\alpha_1 \cdot \alpha_2 \cdot \alpha_3} + 1 = 2.
\end{align*}</span></p>
</dd>
</dl>
</div>

## 六、（10 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>证明：<span class="tex-math">x^4 + x^3 + 1</span> 在 <span class="tex-math">\mathbb{Z}[x]</span> 中不可约。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>是否存在 <span class="tex-math">16</span> 元有限域？若存在，给出一个构造。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>模 <span class="tex-math">2</span> 约化，证明其在 <span class="tex-math">\mathbb{F}_2[x]</span> 上的不可约性（我们省略 <span class="tex-math">\mathbb{F}_2</span> 中上划线）。我们知道这个四次方程要可约要么其有一次因式，要么为两个二次不可约因式之积。但 <span class="tex-math">f(0) = f(1) = 1 \in \mathbb{F}_2</span>，且 <span class="tex-math">\mathbb{F}_2[x]</span> 中唯一的二次不可约多项式为 <span class="tex-math">x^2 + x + 1</span>，而其平方为 <span class="tex-math">x^4 + x^2 + 1 \neq x^4 + x^3 + 1</span>，故得证。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>存在，就取 <span class="tex-math">\mathbb{F}_{16} = \mathbb{F}_2[x]/(x^4 + x^3 + 1)</span>。</p>
<p>当然我们也可以用 Artin–Schreier 多项式 <span class="tex-math">x^4 + x + 1</span><span class="exam-errata">（勘误：严格来说特征 <span class="tex-math">p</span> 域上的 Artin–Schreier 多项式形如 <span class="tex-math">x^p - x - a</span>；此处 <span class="tex-math">x^4 + x + 1</span> 在 <span class="tex-math">\mathbb{F}_2[x]</span> 中确实不可约，故商环仍为 <span class="tex-math">16</span> 元域）</span>（这个多项式还跟 Hilbert 90 和一些特征 <span class="tex-math">p</span> 理论有关），取 <span class="tex-math">\mathbb{F}_{16} = \mathbb{F}_2[y]/(y^4 + y + 1)</span>。</p>
<p>这样得到的两个域（不典范地）同构。</p>
<p>为什么得到的是域呢？因为 <span class="tex-math">\mathbb{F}_2[x]</span> 是 PID，所以其中的不可约多项式生成的理想均为极大的，商掉之后得到的就是一个域，并且是一个 <span class="tex-math">4</span> 维的 <span class="tex-math">\mathbb{F}_2</span>-线性空间，故是一个 <span class="tex-math">16</span> 元域。</p>
</dd>
</dl>
</div>

## 七、（15 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>计算勒让德记号 <span class="tex-math">\left(\dfrac{-654}{1823}\right)</span>。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>求所有素数 <span class="tex-math">p</span>，使得 <span class="tex-math">x^2 + 15</span> 在 <span class="tex-math">\mathbb{F}_p[x]</span> 中不可约。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>设素数 <span class="tex-math">p</span> 满足 <span class="tex-math">p \equiv 3 \pmod 4</span>。证明：<span class="tex-math">2p + 1</span> 是素数当且仅当 <span class="tex-math">2^p \equiv 1 \pmod{2p + 1}</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>给出两种做法。</p>
<p>(1) 使用二次互反律。 <span class="tex-math tex-display">\begin{align*}
\left(\frac{-654}{1823}\right)
&amp;= \left(\frac{-1}{1823}\right)\left(\frac{2}{1823}\right)\left(\frac{327}{1823}\right)
 = \left(\frac{2150}{1823}\right)\left(\frac{-1}{1823}\right)\left(\frac{2}{1823}\right) \\
&amp;= \left(\frac{5}{1823}\right)^2\left(\frac{2}{1823}\right)^2(-1)\left(\frac{43}{1823}\right)
 = \left(\frac{17}{43}\right) = \left(\frac{60}{43}\right) \\
&amp;= \left(\frac{2}{43}\right)^2\left(\frac{3}{43}\right)\left(\frac{5}{43}\right)
 = \left(\frac{43}{5}\right)\left(\frac{43}{3}\right)(-1)
 = \left(\frac{3}{5}\right)(-1) = 1.
\end{align*}</span></p>
<p>(2) 使用广义二次互反律（Jacobi 符号），避免大数分解的麻烦。 <span class="tex-math tex-display">\begin{align*}
\left(\frac{-654}{1823}\right)
&amp;= \left(\frac{-1}{1823}\right)\left(\frac{2}{1823}\right)\left(\frac{327}{1823}\right)
 = \left(\frac{1823}{327}\right) = \left(\frac{188}{327}\right) \\
&amp;= \left(\frac{2}{327}\right)^2\left(\frac{47}{327}\right)
 = \left(\frac{327}{47}\right)(-1)
 = \left(\frac{-1}{47}\right)\left(\frac{2}{47}\right)(-1) = 1.
\end{align*}</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>首先排除 <span class="tex-math">p = 2, 3, 5</span> 的情形，下面假设 <span class="tex-math">p \ge 7</span>。于是只需要 <span class="tex-math">-15</span> 不是二次剩余。即 <span class="tex-math">\left(\frac{-1}{p}\right)\left(\frac{3}{p}\right)\left(\frac{5}{p}\right) = -1</span>。然后进行恶心的分类讨论。</p>
<p>若 <span class="tex-math">p \equiv 1 \pmod 4</span>，则 <span class="tex-math">\left(\frac{-1}{p}\right)\left(\frac{3}{p}\right)\left(\frac{5}{p}\right) = \left(\frac{p}{3}\right)\left(\frac{p}{5}\right)</span>。若 <span class="tex-math">p \equiv 3 \pmod 4</span>，则 <span class="tex-math">\left(\frac{-1}{p}\right)\left(\frac{3}{p}\right)\left(\frac{5}{p}\right) = \left(\frac{p}{3}\right)\left(\frac{p}{5}\right)</span>。二者没有区别。</p>
<p>若 <span class="tex-math">p \equiv 1, 4 \pmod 5</span>，那么 <span class="tex-math">\left(\frac{p}{5}\right) = 1</span>。若 <span class="tex-math">p \equiv 2, 3 \pmod 5</span>，那么 <span class="tex-math">\left(\frac{p}{5}\right) = -1</span>。若 <span class="tex-math">p \equiv 1 \pmod 3</span>，那么 <span class="tex-math">\left(\frac{p}{3}\right) = 1</span>。若 <span class="tex-math">p \equiv 2 \pmod 3</span>，那么 <span class="tex-math">\left(\frac{p}{3}\right) = -1</span>。</p>
<p>最后使用中国剩余定理化简更为恶心，作者在此略去留给读者。<span class="exam-note">（注：原解答未写出中国剩余定理合并后的最终结论。合并后为所有满足 <span class="tex-math">p \equiv 7, 11, 13, 14 \pmod{15}</span> 的素数 <span class="tex-math">p</span>；<span class="tex-math">p = 2, 3, 5</span> 时 <span class="tex-math">x^2 + 15</span> 在 <span class="tex-math">\mathbb{F}_p[x]</span> 中均可约。）</span></p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>若 <span class="tex-math">2p + 1</span> 为素数，由 Euler 准则与二次互反律，并且 <span class="tex-math">2p + 1 \equiv 7 \pmod 8</span>， <span class="tex-math tex-display">2^p \equiv \left(\frac{2}{2p + 1}\right) = 1 \pmod{2p + 1}.</span></p>
<p>反过来，若 <span class="tex-math">2p + 1</span> 不为素数，则存在奇素数 <span class="tex-math">q</span> 整除 <span class="tex-math">2p + 1</span> 且 <span class="tex-math">q</span> 小于 <span class="tex-math">2p + 1</span>，于是 <span class="tex-math">q &lt; p</span>。</p>
<p>由 Fermat 小定理我们知道 <span class="tex-math">2^{q-1} \equiv 1 \pmod q</span>，而 <span class="tex-math">2^p \equiv 1 \pmod q</span>，故 <span class="tex-math">2^{(q-1, p)} \equiv 1 \pmod q</span>，然而 <span class="tex-math">p</span> 为奇素数，所以 <span class="tex-math">(q - 1, p)</span> 或者为 <span class="tex-math">1</span> 或者为 <span class="tex-math">p</span>。而这不能是 <span class="tex-math">p</span> 否则与 <span class="tex-math">q &lt; p</span> 矛盾。故为 <span class="tex-math">1</span>，即 <span class="tex-math">2 \equiv 1 \pmod q</span>，矛盾。故 <span class="tex-math">2p + 1</span> 为素数。</p>
<p>或者注意到 <span class="tex-math">2</span> 的阶一定要整除 <span class="tex-math">\varphi(2p + 1)</span> 和 <span class="tex-math">p</span>，因此必须是 <span class="tex-math">p</span>，因为 <span class="tex-math">\varphi(2p + 1)</span> 必须是偶数且小于等于 <span class="tex-math">2p</span>，所以只能是 <span class="tex-math">2p</span>，这就意味着 <span class="tex-math">2p + 1</span> 为素数。</p>
</dd>
</dl>
</div>

## 八、（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">R</span> 为含幺交换环，<span class="tex-math">P \neq R</span> 为一个真理想。称 <span class="tex-math">P</span> 为一个素理想，当且仅当对于任意的 <span class="tex-math">a, b</span>，若 <span class="tex-math">ab \in P</span>，则有 <span class="tex-math">a \in P</span> 或 <span class="tex-math">b \in P</span>。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>证明：<span class="tex-math">P</span> 是 <span class="tex-math">R</span> 的素理想当且仅当 <span class="tex-math">R/P</span> 是整环。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathbb{Z}</span> 的所有素理想。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>设 <span class="tex-math">p</span> 为一个奇素数，是否 <span class="tex-math">(x, p)</span> 总是 <span class="tex-math">\mathbb{Z}[x]</span> 中的一个素理想？</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">\mathfrak{p}</span> 是 <span class="tex-math">R</span> 的素理想 <span class="tex-math">\Leftrightarrow (xy \notin \mathfrak{p} \Rightarrow x \notin \mathfrak{p},\ y \notin \mathfrak{p}) \Leftrightarrow (\overline{xy} \neq 0 \in R/\mathfrak{p} \Rightarrow \overline{x} \neq 0 \in R/\mathfrak{p},\ \overline{y} \neq 0 \in R/\mathfrak{p}) \Leftrightarrow R/\mathfrak{p}</span> 是整环。<span class="exam-note">（注：本解答中用 <span class="tex-math">\mathfrak{p}</span> 表示题干中的理想 <span class="tex-math">P</span>。）</span><span class="exam-errata">（勘误：此处蕴含方向写反：因理想具有吸收性，<span class="tex-math">xy \notin \mathfrak{p} \Rightarrow x \notin \mathfrak{p},\ y \notin \mathfrak{p}</span> 对任意理想均成立；素理想的等价条件应为 <span class="tex-math">x \notin \mathfrak{p},\ y \notin \mathfrak{p} \Rightarrow xy \notin \mathfrak{p}</span>（即 <span class="tex-math">\overline{x} \neq 0,\ \overline{y} \neq 0 \Rightarrow \overline{xy} \neq 0</span>），同时由 <span class="tex-math">\mathfrak{p} \neq R</span> 保证 <span class="tex-math">R/\mathfrak{p}</span> 为非零环。）</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>由于 <span class="tex-math">\mathbb{Z}</span> 为 PID，且 <span class="tex-math">\pm 1</span> 为单位，所有理想形如 <span class="tex-math">(n)</span>，<span class="tex-math">n \in \mathbb{Z}_{\ge 0}</span>。</p>
<p><span class="tex-math">n = 0</span> 时，<span class="tex-math">\mathbb{Z}/(0) = \mathbb{Z}</span> 为整环，故为素理想。</p>
<p><span class="tex-math">n = 1</span> 时，<span class="tex-math">(1)</span> 为单位理想为整个环，舍去。</p>
<p><span class="tex-math">n \ge 2</span> 时，若 <span class="tex-math">n = pq</span> 为非平凡分解，则 <span class="tex-math">\overline{p} \cdot \overline{q} = \overline{0}</span> 意味着 <span class="tex-math">\mathbb{Z}/n\mathbb{Z}</span> 不是整环。若 <span class="tex-math">n</span> 为素数 <span class="tex-math">p</span>，那么 <span class="tex-math">\mathbb{Z}/p\mathbb{Z}= \mathbb{F}_p</span> 为域自然也是整环，实际上这些是极大理想。</p>
<p>综上，全部素理想为 <span class="tex-math">(0), (p)</span>，其中 <span class="tex-math">p</span> 为 <span class="tex-math">\mathbb{Z}</span> 中的素数。（这也被称为环的素谱空间）</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>事实上这甚至是一个极大理想。 <span class="tex-math tex-display">\frac{\mathbb{Z}[x]}{(x, p)} = \frac{\mathbb{Z}}{(p)} = \mathbb{F}_p.</span> 我们用到了第二同构定理，商两次可以分开进行。<span class="exam-note">（注：部分教材称 <span class="tex-math">(R/I)/(J/I) \cong R/J</span> 为第三同构定理，另有教材称第二同构定理：<span class="tex-math">\mathbb{Z}[x]/(x, p) \cong (\mathbb{Z}[x]/(x))/((x, p)/(x)) \cong \mathbb{Z}/(p) \cong \mathbb{F}_p</span>；因 <span class="tex-math">\mathbb{F}_p</span> 为域，故 <span class="tex-math">(x, p)</span> 是极大理想，从而也是素理想。）</span></p>
</dd>
</dl>
</div>
