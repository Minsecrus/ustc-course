---
title: "2023 年春季学期近世代数期末试卷（B 卷）及参考解答"
---

# 2023 年春季学期近世代数期末试卷（B 卷）及参考解答

<div class="exam-links">

[试题](/math/abstract-algebra/2023-spring-final) / [答案](/math/abstract-algebra/2023-spring-final-answers) / **试题+答案** · [下载 PDF（111 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/abstract-algebra/pdf/2023-spring-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/abstract-algebra/latex/2023-spring-final/2023-spring-final.tex)

</div>

## 1. 判断题(30分) 如果结论正确请写“Y”，否则请写“N”.

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>在一个群中两个正规子群的乘积是一个正规子群.（）</p>
<p><strong>【解答】</strong> Y</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>循环群的商群还是循环群.（）</p>
<p><strong>【解答】</strong> Y</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>如果一个群由有限个元素生成，而且这些生成元都是有限阶的，那么这个群一定是有限群.（）</p>
<p><strong>【解答】</strong> N</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>正交群<span class="tex-math">O(n,\mathbb{R})</span>(实数域上<span class="tex-math">n</span>阶正交矩阵集合)是一般线性群<span class="tex-math">GL(n,\mathbb{R})</span>(实数域上<span class="tex-math">n</span>阶可逆矩阵集合)的正规子群.（）</p>
<p><strong>【解答】</strong> N</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>12阶群一定是交换群.（）</p>
<p><strong>【解答】</strong> N</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>设<span class="tex-math">R</span>是区间<span class="tex-math">(0,1)</span>上的连续可积函数集合，这个集合在函数的乘法和加法运算下构成一个环.（）</p>
<p><strong>【解答】</strong> Y <span style="color: redpen">or N.</span> <span><span style="color: redpen">（原件红笔批注：于“连续可积”处引出箭头并注“Riemann, Lesbegue..”，答案旁添注“or N.”。）</span></span></p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p>在一个环中两个理想的交是一个理想.（）</p>
<p><strong>【解答】</strong> Y</p>
</dd>
<dt><span>(8)</span></dt>
<dd>
<p>设<span class="tex-math">L/K</span>是一个域扩张，<span class="tex-math">\alpha \in L</span>是<span class="tex-math">K</span>上的代数元，<span class="tex-math">f(x) \in K[x]</span>，那么<span class="tex-math">f(\alpha)</span>是<span class="tex-math">K</span>上的代数元.（）</p>
<p><strong>【解答】</strong> Y</p>
</dd>
<dt><span>(9)</span></dt>
<dd>
<p>包含无穷多个元素的域特征为0.（）</p>
<p><strong>【解答】</strong> N</p>
</dd>
<dt><span>(10)</span></dt>
<dd>
<p>域的代数扩张一定是有限扩张.（）</p>
<p><strong>【解答】</strong> N</p>
</dd>
</dl>
</div>

## 2. (30分) 简答题.

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设<span class="tex-math">R</span>是唯一因式分解整环，陈述判定<span class="tex-math">R[x]</span>中一个本原多项式不可约的Eisentein(爱森斯坦因)判别法.<a href="#fn1" class="footnote-ref" id="fnref1" role="doc-noteref"><sup>1</sup></a></p>
<p><strong>【解答】</strong> 设 <span class="tex-math">f = x^n + a_1 x^{n-1} + \cdots + a_n \in R[x]</span>. 若存在 <span class="tex-math">p \in R</span> 为素元，且 <span class="tex-math tex-display">\begin{cases}
    p \mid a_i, &amp; 1 \le i \le n, \\
    p^2 \nmid a_n,
  \end{cases}</span> 则 <span class="tex-math">f</span> 不可约.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>构造有理数域<span class="tex-math">\mathbb{Q}</span>的一个5次扩域，并简要解释其为什么符合要求.</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">K = \mathbb{Q}[x]/(x^5-2)</span>.<br />
由 Eisenstein 判别法，<span class="tex-math">x^5 - 2</span> 在 <span class="tex-math">\mathbb{Q}</span> 上不可约.（及 Gauss 引理）<br />
进而 <span class="tex-math">K</span> 为 <span class="tex-math">\mathbb{Q}</span> 的 <span class="tex-math">5</span> 次扩域（<span class="tex-math">\bar{1}, \bar{x}, \bar{x}^2, \bar{x}^3, \bar{x}^4</span> 为基）.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>写出<span class="tex-math">S_5</span>中两个6阶子群，一个是交换的，一个是非交换的.</p>
<p><strong>【解答】</strong> 交换的：<span class="tex-math">\langle (12), (345) \rangle</span><br />
非交换的：<span class="tex-math">\{\sigma \in S_5,\ \sigma(4)=4,\ \sigma(5)=5\} \cong S_3</span>.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>写出<span class="tex-math">\sqrt{2}+\sqrt{3}</span>分别在域<span class="tex-math">\mathbb{Q}</span>上和域<span class="tex-math">\mathbb{Q}[\sqrt{6}]</span>上的极小多项式.</p>
<p><strong>【解答】</strong> <span class="tex-math">\mathbb{Q}</span> 上：<span class="tex-math">x^4 - 10x^2 + 1 = 0</span><br />
<span class="tex-math">\mathbb{Q}[\sqrt{6}]</span> 上：<span class="tex-math">x^2 - 5 - 2\sqrt{6} = 0</span></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>求正整数<span class="tex-math">k &lt; 17</span>使得<span class="tex-math">20^{17} \equiv k \pmod{17}</span>，并用群的观点简要解释.</p>
<p><strong>【解答】</strong> <span class="tex-math">k = 3</span>. <span class="tex-math">(\mathbb{F}_{17})^\times</span> 是 <span class="tex-math">16</span> 阶循环群，故 <span class="tex-math">\overline{20}^{17} = \overline{20} = \overline{3}</span>.</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>设<span class="tex-math">K</span>是域，<span class="tex-math">x</span>是一个未定元，视<span class="tex-math">K(x^2+x+1)</span>为<span class="tex-math">K(x)</span>的子域. 请问<span class="tex-math">K(x)/K(x^2+x+1)</span>是否是代数扩张？如果是，请问扩张次数次数为多少.（原文如此）</p>
<p><strong>【解答】</strong> 注意到 <span class="tex-math">x</span> 满足方程 <span class="tex-math">T^2 + T - (x^2+x) = 0</span>. <span style="color: redpen">（红笔于方程旁注：需证不可约）</span><br />
而后者在 <span class="tex-math">K(x^2+x+1)</span> 上无根进而不可约（计算次数即可），故 <span class="tex-math">K(x)/K(x^2+x+1)</span> 是 <span class="tex-math">2</span> 次代数扩张.</p>
<p><em>（原件向下引出补充证明）</em>：设 <span class="tex-math">\dfrac{P(x^2+x+1)}{Q(x^2+x+1)}</span> 满足方程，<span class="tex-math">P, Q \in K[T]</span> 互素. 则 <span class="tex-math">\dfrac{P(Y)}{Q(Y)}</span> 满足 <span class="tex-math">T^2 + T - (Y-1) = 0</span>. <span class="tex-math tex-display">\Rightarrow Q(Y) \mid 1,\quad P(Y) \mid Y - 1
  \;\Rightarrow\; \frac{P(x^2+x+1)}{Q(x^2+x+1)} \in K[x^2+x+1].</span> 故 <span class="tex-math">\left(\dfrac{P}{Q}\right)^2 + \left(\dfrac{P}{Q}\right)</span> 至少为 <span class="tex-math">4</span> 次（或 <span class="tex-math">0</span> 次），不能等于 <span class="tex-math">x^2 + x</span>. <span class="tex-math">\square</span></p>
<p><span><strong>【红笔批注】</strong></span><span style="color: redpen">方法二：只需证明 <span class="tex-math">x \notin K(x^2+x+1)</span>. 若 <span class="tex-math">x = \dfrac{P(x^2+x+1)}{Q(x^2+x+1)}</span>，比较次数得到矛盾.</span></p>
</dd>
</dl>
</div>

## 3. (20分)

<div class="exam-body" v-pre>
<p>设<span class="tex-math">\mathbb{F}_3 = \mathbb{Z}/3\mathbb{Z}</span>为3元域，<span class="tex-math">\mathbb{F}_3^n</span>为取值<span class="tex-math">\mathbb{F}_3</span>的<span class="tex-math">n</span>元列向量. 考虑一般线性群<span class="tex-math">GL(2,\mathbb{F}_3)</span>(2阶可逆矩阵集合)和特殊线性群<span class="tex-math">SL(2,\mathbb{F}_3)</span>(行列式为1的矩阵集合)在<span class="tex-math">\mathbb{F}_3^2</span>上的左乘作用.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>列举<span class="tex-math">GL(2,\mathbb{F}_3)</span>在<span class="tex-math">\mathbb{F}_3^2</span>上作用的轨道以及轨道长度.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>列举<span class="tex-math">SL(2,\mathbb{F}_3)</span>在<span class="tex-math">\mathbb{F}_3^2</span>上作用的轨道以及轨道长度，计算向量<span class="tex-math">(1,0)^T</span>在<span class="tex-math">SL(2,\mathbb{F}_3)</span>作用下的固定子群以及阶数.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>计算<span class="tex-math">SL(2,\mathbb{F}_3)</span>的阶数.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>可以用上面的思想归纳计算<span class="tex-math">SL(n,\mathbb{F}_3)</span>的阶数以及<span class="tex-math">GL(n,\mathbb{F}_3)</span>的阶数，写一个递推公式(不需要过程).</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>轨道：<span class="tex-math">\{0\},\ \mathbb{F}_3^2 \setminus \{0\}</span><br />
长度：<span class="tex-math">1,\ 3^2 - 1 = 8</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>同上. <span class="tex-math">\mathrm{Stab}_{SL(2,\mathbb{F}_3)}((1,0)^T) = \left\{\begin{pmatrix} 1 &amp; * \\ 0 &amp; 1 \end{pmatrix}\right\}</span>.<br />
阶数为 <span class="tex-math">3</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">|SL(2,\mathbb{F}_3)| = |\mathrm{Stab}_{SL(2,\mathbb{F}_3)}((1,0)^T)| \times 8 = 24</span>.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\dfrac{|GL(n,\mathbb{F}_3)|}{|GL(n-1,\mathbb{F}_3)| \cdot 3^{n-1}} = 3^n - 1</span>.</p>
</dd>
</dl>
<p><span><strong>【红笔批注（第(4)问推导）】</strong></span><span style="color: redpen"> <span class="tex-math">GL(n,\mathbb{F}_3)</span> 在 <span class="tex-math">\mathbb{F}_3^n \setminus \{0\}</span> 上作用传递. <span class="tex-math">\left(\begin{smallmatrix} 1 \\ 0 \\ \vdots \\ 0 \end{smallmatrix}\right)</span> 的固定子群 <span class="tex-math tex-display">H = \left\{
    \left(\begin{array}{c|c}
      1 &amp; a_2 \cdots a_n \\ \hline
      \begin{matrix} 0 \\ \vdots \\ 0 \end{matrix} &amp; \boxed{B}
    \end{array}\right)
    \;\middle|\; B \in GL(n-1,\mathbb{F}_3)
  \right\},
  \qquad |H| = |GL(n-1,\mathbb{F}_3)| \cdot 3^{n-1}.</span> <span class="tex-math">+</span> <span class="tex-math">\Rightarrow</span> <span class="tex-math">3^n - 1 = \dfrac{|GL(n,\mathbb{F}_3)|}{|GL(n-1,\mathbb{F}_3)| \cdot 3^{n-1}}</span>.</span></p>
</div>

## 4. (25分)

<div class="exam-body" v-pre>
<p>设<span class="tex-math">R = \mathbb{Z}[\sqrt{2}i] = \{a + b\sqrt{2}i \mid a,b \in \mathbb{Z}\}</span>复数域<span class="tex-math">\mathbb{C}</span>的子环，并视<span class="tex-math">\mathbb{Z}</span>为<span class="tex-math">R</span>的子环，以下设<span class="tex-math">p</span>是一个素数，记有限域<span class="tex-math">\mathbb{F}_p = \mathbb{Z}/p\mathbb{Z}</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明环同构<span class="tex-math">R \cong \mathbb{Z}[x]/(x^2+2)</span>和 <span class="tex-math tex-display">R/(p) \cong \mathbb{Z}[x]/(p, x^2+2) \cong \mathbb{F}_p[x]/(x^2+\bar{2}).</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明<span class="tex-math">R</span>为欧氏整环.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>列举<span class="tex-math">\mathbb{Z}[\sqrt{2}i]</span>中的单位，判断9和7是否是可约的(需要说明理由)，如果可约对其做一个不可约分解(只需结果即可).</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>在环<span class="tex-math">x \in \mathbb{Z}[\sqrt{2}i]</span>中，判断同余方程<span class="tex-math">x \equiv \sqrt{2}i \pmod{9}</span>, <span class="tex-math">x \equiv 1 \pmod{7}</span>是否可解，如果可解请列举所有满足上述同余方程的解.</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>证明存在整数<span class="tex-math">a,b</span>使得<span class="tex-math">p = a^2 + 2b^2</span>当且仅当在环<span class="tex-math">\mathbb{F}_p[x]</span>中多项式<span class="tex-math">x^2+\bar{2}</span>可约.</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>由前面的结论已知理想<span class="tex-math">(7)</span>是<span class="tex-math">R = \mathbb{Z}[\sqrt{2}i]</span>的极大理想. 记商域<span class="tex-math">L = R/(7)</span>，视<span class="tex-math">K = \mathbb{F}_7</span>为<span class="tex-math">L</span>的子域.</p>
<dl class="exam-list">
<dt><span>(6.1)</span></dt>
<dd>
<p>求元素<span class="tex-math">2\overline{\sqrt{2}i}</span>在<span class="tex-math">K</span>上的极小多项式.</p>
</dd>
<dt><span>(6.2)</span></dt>
<dd>
<p>证明<span class="tex-math">K[x]</span>上的一个三次不可约多项式<span class="tex-math">f(x)</span>在<span class="tex-math">L[x]</span>上也是不可约的.</p>
</dd>
</dl>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>易知 <span class="tex-math">x^2+2</span> 是 <span class="tex-math">\sqrt{2}i</span> 的零化多项式，且在 <span class="tex-math">\mathbb{Q}</span> 上不可约（Eisenstein）.<br />
故 <span class="tex-math">\varphi: \mathbb{Z}[x] \to R</span>（<span class="tex-math">x \mapsto \sqrt{2}i</span>）的 <span class="tex-math">\mathrm{Kernel}</span> 为 <span class="tex-math">(x^2+2)</span>. 易知 <span class="tex-math">\varphi</span> 满，由同态基本定理知 <span class="tex-math">R \cong \mathbb{Z}[x]/(x^2+2)</span>. <span class="tex-math tex-display">R/(p) = \frac{\mathbb{Z}[x]/(x^2+2)}{(p, x^2+2)/(x^2+2)} \cong \mathbb{Z}[x]/(p, x^2+2) \cong \mathbb{F}_p[x]/(x^2+2). \tag*{$\square$}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>只需证明 <span class="tex-math">N: a + b\sqrt{2}i \mapsto a^2 + 2b^2</span> 是欧氏赋值.<br />
易知 <span class="tex-math">\forall \gamma \in \mathbb{C},\ \exists s \in R</span> 使得 <span class="tex-math">|\gamma - s| &lt; 1</span>.<br />
进而 <span class="tex-math">\forall \alpha, \beta \in R</span>（<span class="tex-math">\beta \ne 0</span>），取 <span class="tex-math">s \in R</span> 使得 <span class="tex-math">\left|\dfrac{\alpha}{\beta} - s\right| &lt; 1</span>，令 <span class="tex-math">t = \alpha - s\beta</span>，则 <span class="tex-math tex-display">|t| = |\beta| \cdot \left|\frac{\alpha}{\beta} - s\right| &lt; |\beta|. \tag*{$\square$}</span> 进而 <span class="tex-math">N(\cdot) = |\cdot|^2</span> 是欧氏赋值.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">a + b\sqrt{2}i \in R^\times \Leftrightarrow N(a+b\sqrt{2}i) = 1 \Leftrightarrow a^2 + 2b^2 = 1 \Leftrightarrow a + b\sqrt{2}i = \pm 1</span>.<br />
易得 <span class="tex-math">9 = (1+\sqrt{2}i)^2(1-\sqrt{2}i)^2</span> 从而可约.<br />
而 <span class="tex-math">R/(7) \overset{(1)}{\cong} \mathbb{F}_7[x]/(x^2+2)</span>. 由于 <span class="tex-math tex-display">\left(\frac{-2}{7}\right) = \left(\frac{-1}{7}\right) \cdot \left(\frac{2}{7}\right) = -1 \cdot 1 = -1,</span> 后者为整环，故 <span class="tex-math">7 \in R</span> 不可约. <span class="tex-math">\square</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>易得 <span class="tex-math tex-display">\begin{cases} 28 \equiv 1\ [9], \\ 28 \equiv 0\ [7], \end{cases}
    \qquad
    \begin{cases} 36 \equiv 0\ [9], \\ 36 \equiv 1\ [7]. \end{cases}</span> 故 <span class="tex-math">\alpha = 28\sqrt{2}i + 36</span> 为一解. 若 <span class="tex-math">\beta \in R</span> 也为解 <span class="tex-math tex-display">\begin{align*}
    &amp;\Leftrightarrow \alpha - \beta \equiv 0\ [9],\ [7] \\
    &amp;\xLeftrightarrow[\text{$R$中$9$和$7$互素}]{(3)} \alpha - \beta \equiv 0\ [63] \\
    &amp;\Leftrightarrow \beta = \alpha + 63\gamma,\quad \gamma \in R. \tag*{$\square$}
\end{align*}</span></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>存在 <span class="tex-math">a, b \in \mathbb{Z}</span> 使 <span class="tex-math">p = a^2 + 2b^2</span> <span class="tex-math tex-display">\begin{align*}
    &amp;\Leftrightarrow p \text{ 在 } R \text{ 中可约} \\
    &amp;\quad\text{（“$\Rightarrow$”：显然；“$\Leftarrow$”：若 $p = \alpha \cdot \beta,\ \alpha, \beta \notin R^\times$，则 $p^2 = N(\alpha)N(\beta)$} \\
    &amp;\quad\text{$\Rightarrow N(\alpha) = p = N(\beta) \xrightarrow{\alpha = a+b\sqrt{2}i} p = a^2 + 2b^2$）} \\
    &amp;\Leftrightarrow R/(p) \text{ 不是整环} \\
    &amp;\xLeftrightarrow{(1)} \mathbb{F}_p[x]/(x^2+2) \text{ 不是整环} \\
    &amp;\Leftrightarrow x^2 + 2 \text{ 在 } \mathbb{F}_p \text{ 上可约.} \tag*{$\square$}
\end{align*}</span></p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>(6.1) 由 <span class="tex-math">\overline{\sqrt{2}i}</span> 极小多项式为 <span class="tex-math">x^2 + 2</span>，故 <span class="tex-math">2\overline{\sqrt{2}i}</span> 极小多项式为 <span class="tex-math">x^2 + 1</span>.</p>
<p>(6.2) 假设 <span class="tex-math">f</span> 在 <span class="tex-math">L</span> 上可约，取 <span class="tex-math">f</span> 的不可约因子 <span class="tex-math">f_0 \in L[x]</span>，则</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/abstract-algebra/2023-spring-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
</dl>
<p><span><strong>【红笔批注（第(6.2)问另解）】</strong></span><span style="color: redpen">(6.2)也可反证：若 <span class="tex-math">f</span> 在 <span class="tex-math">L</span> 上可约，则有根 <span class="tex-math">u \in L</span>. <span class="tex-math">u</span> 在 <span class="tex-math">K</span> 上三次，矛盾.</span></p>
<section id="footnotes" class="footnotes footnotes-end-of-document" role="doc-endnotes">
<hr />
<ol>
<li id="fn1"><p>原件印作 Eisentein，手写于此处补“s”作 Eisenstein。<a href="#fnref1" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
</ol>
</section>
</div>
