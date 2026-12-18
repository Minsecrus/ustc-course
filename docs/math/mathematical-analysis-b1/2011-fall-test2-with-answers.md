---
title: "2011 年秋季学期数学分析 B1 第二次测试试卷及参考解答"
---

# 2011 年秋季学期数学分析 B1 第二次测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2011-fall-test2) / [答案](/math/mathematical-analysis-b1/2011-fall-test2-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2011-fall-test2-with-answers.pdf) · [⬇️ 下载 PDF（86 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2011-fall-test2-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2011-fall-test2/2011-fall-test2.tex) · [🗂️ 原合集（第 10 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b-past-exams-collection-2025.pdf) · [🗂️ 原合集（第 2 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（50 分）计算题。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求函数 <span class="tex-math">f(x)=x\mathrm{e}^{-x^2}</span> 在 <span class="tex-math">\mathbb{R}</span> 上的最大值，最小值和凸凹区间。</p>
<p><strong>【解答】</strong> <span class="tex-math">f'(x)=\mathrm{e}^{-x^2}-2x^2\mathrm{e}^{-x^2}=\mathrm{e}^{-x^2}(1-2x^2)</span>。 令 <span class="tex-math">f'(x)=0\Longrightarrow x=\pm\dfrac1{\sqrt2}</span>。 <span class="tex-math tex-display">\begin{align*}
f''(x)&amp;=-2x\mathrm{e}^{-x^2}(1-2x^2)+\mathrm{e}^{-x^2}(-4x)\\
&amp;=2x\mathrm{e}^{-x^2}(2x^2-3).
\end{align*}</span> 令 <span class="tex-math">f''(x)=0\Longrightarrow x=0,\pm\sqrt{\dfrac32}</span>。 <span class="tex-math tex-display">f\left(\frac1{\sqrt2}\right)=\frac1{\sqrt{2\mathrm{e}}},\qquad f\left(-\frac1{\sqrt2}\right)=-\frac1{\sqrt{2\mathrm{e}}},\qquad
\lim_{x\to+\infty}f(x)=0,\qquad\lim_{x\to-\infty}f(x)=0.</span> 因此 <span class="tex-math">f(x)_{\max}=\dfrac1{\sqrt{2\mathrm{e}}}</span>，<span class="tex-math">f(x)_{\min}=-\dfrac1{\sqrt{2\mathrm{e}}}</span>。</p>
<p>凹（<span class="tex-math">f''&lt;0</span>）：<span class="tex-math">\left(-\infty,-\sqrt{\dfrac32}\right)</span>，<span class="tex-math">\left(0,\sqrt{\dfrac32}\right)</span>；</p>
<p>凸（<span class="tex-math">f''&gt;0</span>）：<span class="tex-math">\left(-\sqrt{\dfrac32},0\right)</span>，<span class="tex-math">\left(\sqrt{\dfrac32},+\infty\right)</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>计算极限 <span class="tex-math">\displaystyle\lim_{x\to+\infty}\left(1+\frac1x\right)^{x^2}\mathrm{e}^{-x}</span>。</p>
<p><strong>【解答】</strong> 当 <span class="tex-math">x&gt;0</span> 时取对数。由 <span class="tex-math">\ln(1+t)=t-\frac12t^2+O(t^3)</span>（<span class="tex-math">t\to0</span>），得 <span class="tex-math tex-display">\ln\left[\left(1+\frac1x\right)^{x^2}\mathrm{e}^{-x}\right]=x^2\ln\left(1+\frac1x\right)-x=-\frac12+O\left(\frac1x\right).</span> 取指数得极限为 <span class="tex-math">\mathrm{e}^{-1/2}</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>计算极限 <span class="tex-math">\displaystyle\lim_{x\to0}\frac{2\cos x-\sqrt{1+6x}-\mathrm{e}^{-3x}}{\ln(1-x^2)}</span>。</p>
<p><strong>【解答】</strong> 原式 <span class="tex-math tex-display">=\lim_{x\to0}\frac{2\left(1-\frac{x^2}2\right)-\left(1+3x-\frac92x^2\right)-\left(1-3x+\frac{9x^2}2\right)}{-x^2}=\lim_{x\to0}\frac{-x^2}{-x^2}=1.</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>计算 <span class="tex-math">\sqrt[4]2</span>，精确到 <span class="tex-math">10^{-3}</span>（注意：要求给出计算过程，不允许使用计算器）。</p>
<p><strong>【解答】</strong> 手算平方得 <span class="tex-math tex-display">1.189^2=1.413721&lt;1.414,\qquad 1.414^2=1.999396&lt;2,</span> 以及 <span class="tex-math tex-display">1.1895^2=1.41491025&gt;1.4143,\qquad 1.4143^2=2.00024449&gt;2.</span> 故 <span class="tex-math">1.189^4&lt;2&lt;1.1895^4</span>。由于正半轴上四次方严格递增，<span class="tex-math">1.189&lt;\sqrt[4]{2}&lt;1.1895</span>。四舍五入到千分位得 <span class="tex-math">\sqrt[4]2\approx\boxed{1.189}</span>，误差小于 <span class="tex-math">5\times10^{-4}</span>。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>水果公司在对其最新电子产品 iDayDream 售前市场调研发现，如以 3000 元的价格出售 iDayDream，会有一百万顾客有购买意向，此时每台 iDayDream 会有 1000 元的利润；而每当价格提升或降低 100 元，潜在顾客会在原来基础上降低或增加 <span class="tex-math">5\,\%</span>。试求对水果公司而言 iDayDream 的最佳定价以及此时的利润。（在计算中，你可以使用：当 <span class="tex-math">x</span> 靠近 0 时，<span class="tex-math">\ln(1+x)\approx x</span>）</p>
<p><strong>【解答】</strong> 设单价 <span class="tex-math">p</span>，<span class="tex-math">k=(p-3000)/100</span>，单位成本为 <span class="tex-math">2000</span> 元。最优解取决于对“在原来基础上”的理解。</p>
<p><strong>理解一</strong>：每次变动的是初始顾客数的 <span class="tex-math">5\%</span>。总利润为 <span class="tex-math">10^6(1000+100k)(1-0.05k)</span>，此二次函数在 <span class="tex-math">k=5</span> 取最大值，故定价 <span class="tex-math">3500</span> 元，利润 <span class="tex-math">11.25</span> 亿元。</p>
<p><strong>理解二</strong>：每涨 <span class="tex-math">100</span> 元都使当时的顾客数减少 <span class="tex-math">5\%</span>。连续化模型的利润为 <span class="tex-math">P(k)=10^6(1000+100k)\cdot0.95^k</span>（<span class="tex-math">k\ge0</span>）。由 <span class="tex-math tex-display">(\ln P)'=\frac1{10+k}+\ln0.95=0</span> 得 <span class="tex-math tex-display">k_*=-\frac1{\ln0.95}-10,\qquad p_*=2000-\frac{100}{\ln0.95}\approx3949.57\ \text{元},</span> 利润为 <span class="tex-math">10^6(1000+100k_*)\cdot0.95^{k_*}</span> 元（按题给近似 <span class="tex-math">\ln0.95\approx-0.05</span>，则 <span class="tex-math">k_*\approx10</span>，定价约 <span class="tex-math">4000</span> 元）。若价格只取整百元，<span class="tex-math">P(k+1)/P(k)=0.95(k+11)/(k+10)</span>，故 <span class="tex-math">k=9,10</span> 并列最优，即定价 <span class="tex-math">3900</span> 元或 <span class="tex-math">4000</span> 元，利润同为 <span class="tex-math">10^6\cdot1900\cdot0.95^9</span> 元。</p>
<p>每降 <span class="tex-math">100</span> 元使当前顾客数增加 <span class="tex-math">5\%</span> 的情形在非负毛利范围内不优于原价：第 <span class="tex-math">j</span> 次降价后的利润为 <span class="tex-math">10^6(1000-100j)\cdot1.05^j</span>，随 <span class="tex-math">j\ge0</span> 递减。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（10 分）设多项式 <span class="tex-math">\displaystyle f(x)=\prod_{i=1}^k(x-x_i)^{n_i}</span>，其中 <span class="tex-math">k\ge2</span>，<span class="tex-math">n_1,\cdots,n_k</span> 为正整数，且 <span class="tex-math">\displaystyle\sum_{i=1}^k n_i=n</span>，<span class="tex-math">x_1&lt;x_2&lt;\cdots&lt;x_k</span>。证明：对于 <span class="tex-math">1\le i\le k-1</span>，存在 <span class="tex-math">x_i&lt;\xi_i&lt;x_{i+1}</span>，使得 <span class="tex-math tex-display">f'(x)=n\prod_{i=1}^k(x-x_i)^{n_i-1}\prod_{i=1}^{k-1}(x-\xi_i).</span></p>
<p><strong>【解答】</strong> 用乘积法则得 <span class="tex-math tex-display">f'(x)=\prod_{i=1}^k(x-x_i)^{n_i-1}g(x),\qquad
g(x)=\sum_{i=1}^k n_i\prod_{j\ne i}(x-x_j).</span> 多项式 <span class="tex-math">g</span> 的次数为 <span class="tex-math">k-1</span>，首项系数为 <span class="tex-math">\sum_i n_i=n</span>。因 <span class="tex-math">f(x_i)=f(x_{i+1})=0</span>，由 Rolle 定理，存在 <span class="tex-math">\xi_i\in(x_i,x_{i+1})</span> 使 <span class="tex-math">f'(\xi_i)=0</span>；各 <span class="tex-math">\xi_i</span> 互异且均不同于任一 <span class="tex-math">x_j</span>，故都是 <span class="tex-math">g</span> 的根。由次数及首项系数得 <span class="tex-math">g(x)=n\prod_{i=1}^{k-1}(x-\xi_i)</span>，所求即得。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">p,q</span> 为正实数且 <span class="tex-math">\dfrac1p+\dfrac1q=1</span>。求证：对于 <span class="tex-math">x_1,x_2&gt;0</span>，<span class="tex-math">\displaystyle x_1x_2\le\frac{x_1^p}p+\frac{x_2^q}q</span>。</p>
<p><strong>【解答】</strong> 因为 <span class="tex-math">y=\ln x</span> 是凹函数（<span class="tex-math">y''&lt;0</span>），故 <span class="tex-math tex-display">\ln\left(\frac{x_1^p}p+\frac{x_2^q}q\right)\ge\frac1p\ln(x_1^p)+\frac1q\ln(x_2^q)=\ln(x_1x_2).</span> 所以 <span class="tex-math">\displaystyle x_1x_2\le\frac{x_1^p}p+\frac{x_2^q}q</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（10 分）设函数 <span class="tex-math">f(x)</span> 在区间 <span class="tex-math">[-A,A]</span>（<span class="tex-math">A</span> 为正常数）上满足 <span class="tex-math">f''=-f</span>。证明： <span class="tex-math tex-display">f(x)=f(0)\cos x+f'(0)\sin x.</span></p>
<p><strong>【解答】</strong> 记右边为 <span class="tex-math">h(x)</span>，令 <span class="tex-math">g=f-h</span>，则 <span class="tex-math">g''=-g</span> 且 <span class="tex-math">g(0)=g'(0)=0</span>。在 <span class="tex-math">(-A,A)</span> 内有 <span class="tex-math tex-display">\bigl(g^2+(g')^2\bigr)'=2g'(g+g'')=0.</span> 由中值定理，<span class="tex-math">g^2+(g')^2</span> 在 <span class="tex-math">(-A,A)</span> 内恒等于其在 <span class="tex-math">0</span> 处的值 <span class="tex-math">0</span>，故 <span class="tex-math">g\equiv0</span>。由 <span class="tex-math">f,h</span> 在端点连续，结论延及闭区间 <span class="tex-math">[-A,A]</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,b]</span> 上一阶可导，在 <span class="tex-math">(a,b)</span> 内二阶可导，且 <span class="tex-math">f(a)=f(b)=0</span>，<span class="tex-math">f'(a)f'(b)&gt;0</span>。证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>存在 <span class="tex-math">\xi\in(a,b)</span>，<span class="tex-math">f(\xi)=0</span>；</p>
<p><strong>【解答】</strong> （端点导数按单侧导数理解。）在 <span class="tex-math">a</span> 右侧充分近处，差商 <span class="tex-math">f(x)/(x-a)</span> 与 <span class="tex-math">f'(a)</span> 同号，故 <span class="tex-math">f(x)</span> 与 <span class="tex-math">f'(a)</span> 同号；在 <span class="tex-math">b</span> 左侧充分近处，<span class="tex-math">f(x)/(x-b)</span> 与 <span class="tex-math">f'(b)</span> 同号，故 <span class="tex-math">f(x)</span> 与 <span class="tex-math">f'(b)</span> 反号。两个端点导数同号，故存在 <span class="tex-math">a&lt;x'&lt;x''&lt;b</span> 使 <span class="tex-math">f(x')f(x'')&lt;0</span>，由零点定理，存在 <span class="tex-math">\xi\in(x',x'')</span> 使 <span class="tex-math">f(\xi)=0</span>。（本小问只用到一阶可导。）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>存在 <span class="tex-math">a&lt;\xi_1&lt;\xi_2&lt;b</span>，<span class="tex-math">f'(\xi_1)=f(\xi_1)</span>，<span class="tex-math">f'(\xi_2)=f(\xi_2)</span>；</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">g(x)\overset{\triangle}=f(x)\mathrm{e}^{-x}</span>，则 <span class="tex-math">g'(x)=[f'(x)-f(x)]\mathrm{e}^{-x}</span>，且 <span class="tex-math">g(a)=g(b)=g(\xi)=0</span>。由 Rolle 定理， <span class="tex-math">\exists\xi_1\in(a,\xi)</span>，<span class="tex-math">\xi_2\in(\xi,b)</span>，使 <span class="tex-math">g'(\xi_1)=g'(\xi_2)=0</span>，即 <span class="tex-math">f'(\xi_1)=f(\xi_1)</span>，<span class="tex-math">f'(\xi_2)=f(\xi_2)</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>存在 <span class="tex-math">\eta\in(a,b)</span>，<span class="tex-math">f''(\eta)=f(\eta)</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">h(x)\overset{\triangle}=[f(x)-f'(x)]\mathrm{e}^x</span>，则 <span class="tex-math">h'(x)=[f(x)-f''(x)]\mathrm{e}^x</span>。 由 (2) 知 <span class="tex-math">h(\xi_1)=h(\xi_2)=0</span>，于是 <span class="tex-math">\exists\eta\in(\xi_1,\xi_2)</span>，<span class="tex-math">h'(\eta)=0</span>，即 <span class="tex-math">f''(\eta)=f(\eta)</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>
