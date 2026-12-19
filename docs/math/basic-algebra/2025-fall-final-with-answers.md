---
title: "2025 年秋季学期代数学基础期末试卷（A 卷）及参考解答"
---

# 2025 年秋季学期代数学基础期末试卷（A 卷）及参考解答

<div class="exam-links">

[试题](/math/basic-algebra/2025-fall-final) / [答案](/math/basic-algebra/2025-fall-final-answers) / **试题+答案** · [下载 PDF（104 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/basic-algebra/pdf/2025-fall-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/basic-algebra/latex/2025-fall-final/2025-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<p>本考试不允许使用电子计算工具。如果某一问不会做，可利用该问结果进行后续的推导。</p>
</div>

## 一、（10分）

<div class="exam-body" v-pre>
<p>求整数 <span class="tex-math">1274</span> 和 <span class="tex-math">546</span> 的最大公因子，并求出二元一次不定方程 <span class="tex-math tex-display">1274x+546y=(1274,546)</span> 的所有整数解。</p>
<p><strong>【解答】</strong> 使用欧几里得算法： <span class="tex-math tex-display">\begin{aligned}
1274&amp;=2\times 546+182\\
546&amp;=3\times 182+0
\end{aligned}</span> 所以 <span class="tex-math">(1274,546)=182</span>。</p>
<p>回代： <span class="tex-math tex-display">182=1274-2\times 546</span> 所以 <span class="tex-math">x=1</span>，<span class="tex-math">y=-2</span>。因此，二元一次不定方程 <span class="tex-math tex-display">1274x+546y=(1274,546)</span> 的所有整数解为 <span class="tex-math tex-display">\begin{cases}
x=1+3t\\
y=-2-7t
\end{cases}</span> 其中 <span class="tex-math">t\in\mathbb{Z}</span> 为任意整数。</p>
</div>

## 二、判断题（20分）

<div class="exam-body" v-pre>
<p>判断正误，并简要说明理由。</p>
<dl class="exam-list">
<dt><span>1).</span></dt>
<dd>
<p>整系数多项式 <span class="tex-math">f(x)=x^4+4</span> 在有理数域上不可约。</p>
<p><strong>【解答】</strong> <strong>错误</strong>。理由：<span class="tex-math">x^4+4=(x^2+2x+2)(x^2-2x+2)</span>，因此在有理数域上可约。</p>
</dd>
<dt><span>2).</span></dt>
<dd>
<p>设 <span class="tex-math">p</span> 为素数，<span class="tex-math">n</span> 为正整数，则模 <span class="tex-math">p^n</span> 存在原根。</p>
<p><strong>【解答】</strong> <strong>错误</strong>。理由：当 <span class="tex-math">p=2</span>，<span class="tex-math">n\ge 3</span> 为正整数，则模 <span class="tex-math">2^n</span> 不存在原根。不妨取 <span class="tex-math">n=3</span>，模 <span class="tex-math">8</span> 的缩系为 <span class="tex-math">\{1,3,5,7\}</span>，其元素的阶分别为 <span class="tex-math">1,2,2,2</span>，因此模 <span class="tex-math">2^3</span> 不存在原根。</p>
</dd>
<dt><span>3).</span></dt>
<dd>
<p>若 <span class="tex-math">p</span> 为素数且同余方程 <span class="tex-math">x^2\equiv 2\pmod{p}</span> 有解，则 <span class="tex-math">p\equiv\pm 1\pmod{8}</span>。</p>
<p><strong>【解答】</strong> <strong>错误</strong>。理由：由二次互反律，<span class="tex-math">\bigl(\tfrac{2}{p}\bigr)=(-1)^{\frac{p^2-1}{8}}</span>，当 <span class="tex-math">p\equiv\pm1\pmod{8}</span> 时，<span class="tex-math">\frac{p^2-1}{8}</span> 为偶数，故 <span class="tex-math">\bigl(\tfrac{2}{p}\bigr)=1</span>。但是不完整，当 <span class="tex-math">p=2</span> 时同余方程 <span class="tex-math">x^2\equiv 2\pmod{p}</span> 有解。</p>
</dd>
<dt><span>4).</span></dt>
<dd>
<p>设素数 <span class="tex-math">p\equiv 17\pmod{24}</span>，则 <span class="tex-math">p</span> 不能写成 <span class="tex-math">x^2+6y^2</span> 的形式和，其中 <span class="tex-math">x,y</span> 为整数。</p>
<p><strong>【解答】</strong> <strong>正确</strong>。理由：反证，假设素数 <span class="tex-math">p=x^2+6y^2</span>，易知 <span class="tex-math">x,y</span> 不能被 <span class="tex-math">p</span> 整除，由二次互反律可得 <span class="tex-math tex-display">\begin{aligned}
1&amp;=\left(\frac{x^2}{p}\right)=\left(\frac{-6y^2}{p}\right)=\left(\frac{-6}{p}\right)=\left(\frac{2}{p}\right)\left(\frac{-1}{p}\right)\left(\frac{3}{p}\right)\\
&amp;=\left(\frac{2}{p}\right)\left(\frac{-1}{p}\right)\left(\frac{p}{3}\right)\cdot(-1)^{\frac{3-1}{2}\times\frac{p-1}{2}}=\left(\frac{2}{p}\right)\left(\frac{p}{3}\right).
\end{aligned}</span> 当 <span class="tex-math">p\equiv 17\pmod{24}</span>，则有 <span class="tex-math">p\equiv 1\pmod{8}</span> 和 <span class="tex-math">p\equiv 2\pmod{3}</span>。因此， <span class="tex-math tex-display">\left(\frac{2}{p}\right)\left(\frac{p}{3}\right)=1\times(-1)=-1.</span> 矛盾！</p>
</dd>
</dl>
</div>

## 三、（15分）

<div class="exam-body" v-pre>
<p>求解一次同余方程组： <span class="tex-math tex-display">\begin{cases}
x\equiv 2 &amp; \pmod{5}\\
3x\equiv 1 &amp; \pmod{7}\\
2x\equiv 3 &amp; \pmod{11}
\end{cases}</span></p>
<p><strong>【解答】</strong> 化简方程组： <span class="tex-math tex-display">\begin{cases}
x\equiv 2\pmod{5}\\
3x\equiv 1\pmod{7}\Rightarrow x\equiv 5\pmod{7}\\
2x\equiv 3\pmod{11}\Rightarrow x\equiv 7\pmod{11}
\end{cases}</span></p>
<p>解前两个方程：<span class="tex-math">x=2+5t\equiv 5\pmod{7}</span>，<br />
<span class="tex-math">2+5t\equiv 5\pmod{7}\Rightarrow 5t\equiv 3\pmod{7}\Rightarrow t\equiv 2\pmod{7}</span>，<br />
所以 <span class="tex-math">t=2+7s</span>，<span class="tex-math">x=2+5(2+7s)=12+35s</span>。</p>
<p>再与第三个方程联立：<span class="tex-math">12+35s\equiv 7\pmod{11}</span>，<br />
<span class="tex-math">1+2s\equiv 7\pmod{11}\Rightarrow 2s\equiv 6\pmod{11}\Rightarrow s\equiv 3\pmod{11}</span>，<br />
所以 <span class="tex-math">s=3+11k</span>，<span class="tex-math">x=12+35(3+11k)=117+385k</span>。</p>
<p>解为：<span class="tex-math">x\equiv 117\pmod{385}</span>。</p>
</div>

## 四、（15分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)=x^4+x^3+x^2+x+1</span> 是整系数多项式，</p>
<dl class="exam-list">
<dt><span>1).</span></dt>
<dd>
<p>证明 <span class="tex-math">f(x)</span> 为 <span class="tex-math">\mathbb{Z}[x]</span> 中不可约多项式。</p>
<p><strong>【解答】</strong> 考虑 <span class="tex-math">f(x+1)=\frac{(x+1)^5-1}{(x+1)-1}=x^4+5x^3+10x^2+10x+5</span>，对 <span class="tex-math">p=5</span> 利用艾森斯坦判别法知 <span class="tex-math">f(x+1)</span> 在 <span class="tex-math">\mathbb{Z}[x]</span> 中不可约，因此 <span class="tex-math">f(x)</span> 在 <span class="tex-math">\mathbb{Z}[x]</span> 中不可约。</p>
</dd>
<dt><span>2).</span></dt>
<dd>
<p><span class="tex-math">f(x)</span> 的模 <span class="tex-math">3</span> 约化多项式在 <span class="tex-math">\mathbb{F}_3[x]</span> 中可约吗？为什么？（<span class="tex-math">\mathbb{F}_3=\mathbb{Z}_3</span> 三元有限域）</p>
<p><strong>【解答】</strong> <span class="tex-math">f(x)</span> 的模 <span class="tex-math">3</span> 约化多项式在 <span class="tex-math">\bar f(x)\in\mathbb{F}_3[x]</span> 中不可约。因为 <span class="tex-math">\bar f(\bar 0)=\bar 1</span>，<span class="tex-math">\bar f(\bar 1)=\bar 2</span>，<span class="tex-math">\bar f(\bar 2)=\bar 1</span>，所以 <span class="tex-math">\bar f(x)</span> 没有一次不可约因子。<span class="tex-math">\mathbb{F}_3[x]</span> 中二次不可约多项式有 <span class="tex-math tex-display">x^2+\bar 1,\quad x^2+x+\bar 2,\quad x^2+2x+\bar 2.</span> 由带余除法，可得 <span class="tex-math tex-display">\begin{aligned}
\bar f(x)&amp;=(x^2+\bar 1)(x^2+x)+\bar 1,\\
\bar f(x)&amp;=(x^2+x+\bar 2)(x^2+\bar 2)+\bar 2x,\\
\bar f(x)&amp;=(x^2+2x+\bar 2)(x^2+\bar 2x+\bar 1)+(x+\bar 2).
\end{aligned}</span> 因此，<span class="tex-math">\mathbb{F}_3[x]</span> 无二次不可约因子。</p>
</dd>
<dt><span>3).</span></dt>
<dd>
<p><span class="tex-math">81</span> 元有限域是否存在，或者说恰好含 <span class="tex-math">81</span> 个元素的整环是否存在？存在的话请构造一个，不存在的话请说明理由。</p>
<p><strong>【解答】</strong> <span class="tex-math">81</span> 元有限域存在，可取为 <span class="tex-math tex-display">\mathbb{F}_3[x]/(\bar f(x))\mathbb{F}_3[x]=\{a_0+a_1x+a_2x^2+a_3x^3+(\bar f(x))\mathbb{F}_3[x]:a_0,a_1,a_2,a_3\in\mathbb{F}_3\}.</span></p>
</dd>
</dl>
</div>

## 五、（10分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">m,n</span> 为正整数，求复系数多项式 <span class="tex-math">x^m-1,\,x^n-1\in\mathbb{C}[x]</span> 的最大公因子 <span class="tex-math">(x^m-1,x^n-1)</span>。</p>
<p><strong>【解答】</strong> 不妨设 <span class="tex-math">n\ge m</span>，由带余除法存在整数 <span class="tex-math">q,r</span> 使得 <span class="tex-math">n=mq+r</span>，其中 <span class="tex-math">0\le r&lt;d</span><span class="exam-errata">（勘误：此处 <span class="tex-math">d</span> 应为 <span class="tex-math">m</span>）</span>，则 <span class="tex-math tex-display">x^n-1=x^{mq+r}-1=x^r[(x^m)^q-1]+(x^r-1).</span> 因此，<span class="tex-math">(x^m-1,x^n-1)=(x^n-1,x^r-1)</span><span class="exam-errata">（勘误：右端应为 <span class="tex-math">(x^m-1,x^r-1)</span>）</span>。利用欧几里得算法或辗转相除法，可得 <span class="tex-math tex-display">(x^m-1,x^n-1)=x^{(m,n)}-1.</span></p>
</div>

## 六、多项式中的平方和问题（10分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1).</span></dt>
<dd>
<p>设 <span class="tex-math">f(x)\in\mathbb{R}[x]</span> 为实系数多项式。证明：对任意 <span class="tex-math">c\in\mathbb{R}</span> 有 <span class="tex-math">f(c)\ge 0</span> 当且仅当存在实系数多项式 <span class="tex-math">g(x)</span> 和 <span class="tex-math">h(x)</span> 使得 <span class="tex-math tex-display">f(x)=(g(x))^2+(h(x))^2.</span></p>
<p><strong>【解答】</strong> 考虑 <span class="tex-math">f(x)</span> 的标准分解式： <span class="tex-math tex-display">f(x)=a\varphi(x)\psi(x),</span> 其中 <span class="tex-math">a\in\mathbb{R}</span>，而 <span class="tex-math tex-display">\begin{gathered}
\varphi(x)=(x-a_1)^{k_1}(x-a_2)^{k_2}\cdots(x-a_s)^{k_s},\\
\psi(x)=\prod_{j=1}^{t}(x^2+p_jx+q_j)^{r_j},
\end{gathered}</span> 这里，<span class="tex-math">k_1,k_2,\cdots,k_s,r_1,r_2,\cdots,r_t</span> 是正整数，而 <span class="tex-math">p_j^2-4q_j&lt;0</span>，<span class="tex-math">1\le j\le t</span>。由于 <span class="tex-math">\psi(x)</span> 没有实根，而实系数多项式的复根必成对出现，所以存在多项式 <span class="tex-math">\psi_1(x),\psi_2(x)\in\mathbb{R}[x]</span>，使得 <span class="tex-math tex-display">\psi(x)=[\psi_1(x)+i\psi_2(x)][\psi_1(x)-i\psi_2(x)]=[\psi_1(x)]^2+[\psi_2(x)]^2.</span> 对于 <span class="tex-math">\varphi(x)</span>，不妨设 <span class="tex-math">a_1&lt;a_2&lt;\cdots&lt;a_s</span>，下证 <span class="tex-math">k_1,k_2,\cdots,k_s</span> 均为偶数。假设某个 <span class="tex-math">k_i</span> 是奇数，则 <span class="tex-math">x</span> 在 <span class="tex-math">a_i</span> 的附近变化时 <span class="tex-math">f(x)</span> 变号，但 <span class="tex-math">f(c)\ge 0</span> 对一切 <span class="tex-math">c\in\mathbb{R}</span> 成立，矛盾。于是 <span class="tex-math">\varphi(x)=[\varphi_1(x)]^2</span>，其中 <span class="tex-math tex-display">\varphi_1(x)=(x-a_1)^{\frac{k_1}{2}}(x-a_2)^{\frac{k_2}{2}}\cdots(x-a_s)^{\frac{k_s}{2}}\in\mathbb{R}[x].</span> 再由题设条件，<span class="tex-math">f(c)\ge 0</span> 对一切 <span class="tex-math">c\in\mathbb{R}</span> 成立，可知 <span class="tex-math">a\ge 0</span>。因此，有 <span class="tex-math tex-display">f(x)=(g(x))^2+(h(x))^2,</span> 其中 <span class="tex-math tex-display">g(x)=\sqrt{a}\,\varphi_1(x)\psi_1(x),\qquad h(x)=\sqrt{a}\,\varphi_1(x)\psi_2(x)\in\mathbb{R}[x].</span></p>
</dd>
<dt><span>2).</span></dt>
<dd>
<p>复数中没有大小概念，上述结论无法表面推广。然而请证明：在复系数多项式环 <span class="tex-math">\mathbb{C}[x]</span> 中，任意多项式 <span class="tex-math">f(x)</span> 均可表示为两个复系数多项式的平方和。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">f(x)\in\mathbb{C}[x]</span> 是任意多项式。定义： <span class="tex-math tex-display">g(x)=\frac{1+f(x)}{2},\qquad h(x)=\frac{1-f(x)}{2i}</span> 则 <span class="tex-math">g(x)</span> 和 <span class="tex-math">h(x)</span> 都是复系数多项式，且直接计算可得： <span class="tex-math tex-display">\begin{aligned}
g(x)^2+h(x)^2&amp;=\left(\frac{1+f(x)}{2}\right)^2+\left(\frac{1-f(x)}{2i}\right)^2\\
&amp;=\frac{(1+f(x))^2}{4}+\frac{(1-f(x))^2}{-4}\qquad(\text{因为 } i^2=-1)\\
&amp;=\frac{(1+f(x))^2-(1-f(x))^2}{4}\\
&amp;=\frac{4f(x)}{4}=f(x)
\end{aligned}</span> 因此，<span class="tex-math">f(x)=g(x)^2+h(x)^2</span>。</p>
</dd>
</dl>
<h2 class="unnumbered" id="七模-pq-的二次剩余20分">七、模 <span class="tex-math">pq</span> 的二次剩余（20分）</h2>
<p>设 <span class="tex-math">p,q</span> 为不同的奇素数，<span class="tex-math">n=pq</span>，引入雅可比符号 <span class="tex-math tex-display">\left(\frac{a}{n}\right):=\left(\frac{a}{p}\right)\left(\frac{a}{q}\right),</span> 其中右侧的 <span class="tex-math">\bigl(\tfrac{a}{p}\bigr)</span> 和 <span class="tex-math">\bigl(\tfrac{a}{q}\bigr)</span> 为勒让德符号。</p>
<dl class="exam-list">
<dt><span>1).</span></dt>
<dd>
<p>证明：若 <span class="tex-math">\bigl(\tfrac{a}{n}\bigr)=-1</span>，则 <span class="tex-math">a</span> 不是模 <span class="tex-math">n</span> 的二次剩余。</p>
<p><strong>【解答】</strong> 若 <span class="tex-math">\bigl(\tfrac{a}{n}\bigr)=-1</span>，则 <span class="tex-math">\bigl(\tfrac{a}{p}\bigr)</span> 与 <span class="tex-math">\bigl(\tfrac{a}{q}\bigr)</span> 中至少有一个为 <span class="tex-math">-1</span>。</p>
<p>若 <span class="tex-math">\bigl(\tfrac{a}{p}\bigr)=-1</span>，则 <span class="tex-math">a</span> 在模 <span class="tex-math">p</span> 下不是二次剩余；若 <span class="tex-math">\bigl(\tfrac{a}{q}\bigr)=-1</span>，则 <span class="tex-math">a</span> 在模 <span class="tex-math">q</span> 下不是二次剩余。</p>
<p>因此 <span class="tex-math">a</span> 在模 <span class="tex-math">p</span> 或模 <span class="tex-math">q</span> 下不是二次剩余，从而不可能是模 <span class="tex-math">n</span> 的二次剩余。</p>
</dd>
<dt><span>2).</span></dt>
<dd>
<p>举例说明：存在整数 <span class="tex-math">a</span> 满足 <span class="tex-math">\bigl(\tfrac{a}{n}\bigr)=1</span>，但 <span class="tex-math">a</span> 不是模 <span class="tex-math">n</span> 的二次剩余。</p>
<p><strong>【解答】</strong> 取 <span class="tex-math">p=3</span>，<span class="tex-math">q=5</span>，<span class="tex-math">n=15</span>。考虑 <span class="tex-math">a=2</span>：</p>
<p>计算勒让德符号： <span class="tex-math tex-display">\left(\frac{2}{3}\right)=-1,\qquad\left(\frac{2}{5}\right)=-1</span> 因此雅可比符号： <span class="tex-math tex-display">\left(\frac{2}{15}\right)=\left(\frac{2}{3}\right)\left(\frac{2}{5}\right)=(-1)\times(-1)=1</span> 但 <span class="tex-math">2</span> 不是模 <span class="tex-math">15</span> 的二次剩余，因为：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>模 <span class="tex-math">3</span> 的二次剩余为 <span class="tex-math">\{1\}</span>，<span class="tex-math">2\not\equiv 1\pmod{3}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>模 <span class="tex-math">5</span> 的二次剩余为 <span class="tex-math">\{1,4\}</span>，<span class="tex-math">2\not\equiv 1,4\pmod{5}</span></p>
</dd>
</dl>
<p>所以 <span class="tex-math">2</span> 在模 <span class="tex-math">3</span> 和模 <span class="tex-math">5</span> 下都不是二次剩余，从而不可能是模 <span class="tex-math">15</span> 的二次剩余。</p>
</dd>
<dt><span>3).</span></dt>
<dd>
<p>上一问说明雅可比符号并不是判别合数模二次剩余的正确符号。请写出 <span class="tex-math">a</span> 为模 <span class="tex-math">n</span> 二次剩余的判别准则（充要条件），并给出证明。</p>
<p><strong>【解答】</strong> <span class="tex-math">a</span> 是模 <span class="tex-math">n=pq</span> 的二次剩余当且仅当 <span class="tex-math">\bigl(\tfrac{a}{p}\bigr)=\bigl(\tfrac{a}{p}\bigr)=1</span><span class="exam-errata">（勘误：应为 <span class="tex-math">\bigl(\tfrac{a}{p}\bigr)=\bigl(\tfrac{a}{q}\bigr)=1</span>（默认 <span class="tex-math">p,q</span> 为不同奇素数））</span>。</p>
<p>若 <span class="tex-math">a</span> 是模 <span class="tex-math">n</span> 的二次剩余，则存在 <span class="tex-math">x</span> 使得 <span class="tex-math tex-display">x^2\equiv a\pmod{n}</span> 由于 <span class="tex-math">p\mid n</span>，有 <span class="tex-math">x^2\equiv a\pmod{p}</span>，所以 <span class="tex-math">\bigl(\tfrac{a}{p}\bigr)=1</span>。同理 <span class="tex-math">\bigl(\tfrac{a}{q}\bigr)=1</span>。</p>
<p>若 <span class="tex-math">\bigl(\tfrac{a}{p}\bigr)=1</span> 且 <span class="tex-math">\bigl(\tfrac{a}{q}\bigr)=1</span>，则存在 <span class="tex-math">u,v</span> 使得 <span class="tex-math tex-display">u^2\equiv a\pmod{p},\qquad v^2\equiv a\pmod{q}</span> 由中国剩余定理，存在 <span class="tex-math">x</span> 同时满足 <span class="tex-math tex-display">x\equiv u\pmod{p},\qquad x\equiv v\pmod{q}</span> 则 <span class="tex-math">x^2\equiv a\pmod{p}</span> 且 <span class="tex-math">x^2\equiv a\pmod{q}</span>，从而 <span class="tex-math">x^2\equiv a\pmod{n}</span>。</p>
<p>因此 <span class="tex-math">a</span> 是模 <span class="tex-math">n</span> 的二次剩余。</p>
</dd>
<dt><span>4).</span></dt>
<dd>
<p>证明 <span class="tex-math tex-display">\left(\frac{-1}{n}\right)=(-1)^{\frac{n-1}{2}},\qquad\left(\frac{2}{n}\right)=(-1)^{\frac{n^2-1}{8}}.</span></p>
<p><strong>【解答】</strong> 由 <span class="tex-math">n=pq</span> 可知 <span class="tex-math">n-1=(p-1)+(q-1)+(p-1)(q-1)</span>，从而 <span class="tex-math tex-display">\frac{n-1}{2}\equiv\frac{p-1}{2}+\frac{q-1}{2}\pmod{2},\qquad
\frac{n^2-1}{8}\equiv\frac{p^2-1}{8}+\frac{q^2-1}{8}\pmod{8}.</span> 因此，有 <span class="tex-math tex-display">\left(\frac{-1}{n}\right)=\left(\frac{-1}{p}\right)\left(\frac{-1}{q}\right)=(-1)^{\frac{p-1}{2}}(-1)^{\frac{q-1}{2}}=(-1)^{\frac{n-1}{2}}</span> 以及 <span class="tex-math tex-display">\left(\frac{2}{n}\right)=(-1)^{\frac{p^2-1}{8}}(-1)^{\frac{q^2-1}{8}}=(-1)^{\frac{n^2-1}{8}}.</span></p>
</dd>
<dt><span>5).</span></dt>
<dd>
<p>设 <span class="tex-math">P=p_1p_2\cdots p_s</span>，推广雅可比符号 <span class="tex-math tex-display">\left(\frac{a}{P}\right):=\left(\frac{a}{p_1}\right)\left(\frac{a}{p_2}\right)\cdots\left(\frac{a}{p_s}\right).</span> 设奇数 <span class="tex-math">P\ge 3</span> 和奇数 <span class="tex-math">Q\ge 3</span>，且 <span class="tex-math">(P,Q)=1</span>，则有以下互反律成立 <span class="tex-math tex-display">\left(\frac{Q}{P}\right)\left(\frac{P}{Q}\right)=(-1)^{(P-1)/2\cdot(Q-1)/2}.</span></p>
<p><strong>【解答】</strong> 令 <span class="tex-math">Q=q_1q_2\cdots q_r</span>。由雅可比符号的定义及二次剩余勒让德符号的二次互反律知 <span class="tex-math tex-display">\begin{aligned}
\left(\frac{Q}{P}\right)&amp;=\prod_{j=1}^{s}\left(\frac{Q}{p_j}\right)=\prod_{j=1}^{s}\prod_{i=1}^{r}\left(\frac{q_i}{p_j}\right)\\
&amp;=\prod_{j=1}^{s}\prod_{i=1}^{r}\left(\frac{p_j}{q_i}\right)(-1)^{\frac{p_j-1}{2}\cdot\frac{q_i-1}{2}}\\
&amp;=\left(\frac{P}{Q}\right)\prod_{j=1}^{s}\prod_{i=1}^{r}(-1)^{\frac{p_j-1}{2}\cdot\frac{q_i-1}{2}}\\
&amp;=\left(\frac{P}{Q}\right)\prod_{j=1}^{s}(-1)^{\frac{p_j-1}{2}\cdot\sum_{i=1}^{r}\frac{q_i-1}{2}}.
\end{aligned}</span> 由 (4) 及数学归纳法知 <span class="tex-math tex-display">\sum_{i=1}^{r}\frac{q_i-1}{2}\equiv\frac{Q-1}{2}\pmod{2}.</span> 因此， <span class="tex-math tex-display">\begin{aligned}
\left(\frac{Q}{P}\right)&amp;=\left(\frac{P}{Q}\right)\prod_{j=1}^{s}(-1)^{\frac{p_j-1}{2}\cdot\frac{Q-1}{2}}.\\
&amp;=\left(\frac{P}{Q}\right)(-1)^{\sum_{j=1}^{s}\frac{p_j-1}{2}\cdot\frac{Q-1}{2}}\\
&amp;=\left(\frac{P}{Q}\right)(-1)^{\frac{P-1}{2}\cdot\frac{Q-1}{2}}
\end{aligned}</span> 由 <span class="tex-math">P,Q</span> 互素，知 <span class="tex-math">\bigl(\tfrac{Q}{P}\bigr)=\pm1</span>。因此， <span class="tex-math tex-display">\left(\frac{Q}{P}\right)\left(\frac{P}{Q}\right)=(-1)^{(P-1)/2\cdot(Q-1)/2}.</span></p>
</dd>
</dl>
</div>
