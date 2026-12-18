---
title: "2022 年秋季学期数学分析 A1 期末试卷及参考解答"
---

# 2022 年秋季学期数学分析 A1 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a1/2022-fall-final) / [答案](/math/mathematical-analysis-a1/2022-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/pdf/2022-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（77 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a1/pdf/2022-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/latex/2022-fall-final/2022-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/raw/2022-fall-final.pdf)

</div>

### 一、（10分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">(-\infty,+\infty)</span> 上有连续的导数且有反函数 <span class="tex-math">f^{-1}(x)</span>，已知 <span class="tex-math">f(x)</span> 有原函数 <span class="tex-math">F(x)</span>，求 <span class="tex-math">\displaystyle\int f^{-1}(x)\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">J=f(\mathbb R)</span>、<span class="tex-math">g=f^{-1}:J\to\mathbb R</span>。连续单射 <span class="tex-math">f</span> 严格单调，故 <span class="tex-math">g</span> 连续。固定 <span class="tex-math">y_0</span>，记 <span class="tex-math">x_0=f(y_0)</span>。对 <span class="tex-math">x=f(y)\in J</span>，由定积分换元和分部积分， <span class="tex-math tex-display">\begin{aligned}
\int_{x_0}^{x}g(t)\,\mathrm dt
&amp;=\int_{y_0}^{y}g(f(s))f'(s)\,\mathrm ds
=\int_{y_0}^{y}s f'(s)\,\mathrm ds\\
&amp;=y f(y)-F(y)-\bigl(y_0f(y_0)-F(y_0)\bigr).
\end{aligned}</span> 因 <span class="tex-math">g</span> 连续，左端关于 <span class="tex-math">x</span> 的导数就是 <span class="tex-math">g(x)</span>。因此在 <span class="tex-math">J</span> 上 <span class="tex-math tex-display">\boxed{\int f^{-1}(x)\,\mathrm dx=xf^{-1}(x)-F(f^{-1}(x))+C}.</span> 此论证不要求逆函数可导，且递减的 <span class="tex-math">f</span> 也适用定积分的定向换元。</p>
</div>

### 二、（10分）

<div class="exam-body" v-pre>
<p>设多项式 <span class="tex-math">f(x)=a_nx^n+a_{n-1}x^{n-1}+\cdots+a_0</span>，且满足 <span class="tex-math">a_0\ne0</span>，<span class="tex-math">f^{(k)}(x_0)\ge0</span>（<span class="tex-math">k=0,1,2,\ldots,n</span>），证明：<span class="tex-math">f(x)</span> 在 <span class="tex-math">(x_0,+\infty)</span> 上无零点。</p>
<p><strong>【解答】</strong> 多项式满足精确恒等式 <span class="tex-math tex-display">f(x)=\sum_{k=0}^{n}\frac{f^{(k)}(x_0)}{k!}(x-x_0)^k.</span> 由 <span class="tex-math">a_0\ne0</span>，<span class="tex-math">f</span> 不是零多项式，故这些 Taylor 系数不全为零；又它们均非负，至少一个严格为正。对 <span class="tex-math">x&gt;x_0</span>，每个 <span class="tex-math">(x-x_0)^k&gt;0</span>，所以 <span class="tex-math">f(x)&gt;0</span>，从而该区间无零点。</p>
</div>

### 三、（10分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,+\infty)</span> 上连续，并且 <span class="tex-math">f\ge0</span>，如果 <span class="tex-math">\displaystyle\int_0^{+\infty}f(x)\,\mathrm{d}x=0</span>，证明：<span class="tex-math">f(x)\equiv0</span>。</p>
<p><strong>【解答】</strong> 若某 <span class="tex-math">x_0\ge0</span> 满足 <span class="tex-math">f(x_0)&gt;0</span>，由连续性可取非退化闭区间 <span class="tex-math">[u,v]\subset[0,\infty)</span>，使 <span class="tex-math">f(x)\ge f(x_0)/2</span> 于其上（<span class="tex-math">x_0=0</span> 时取右邻域）。由 <span class="tex-math">f\ge0</span>， <span class="tex-math tex-display">0=\int_0^\infty f(x)\,\mathrm dx\ge\int_u^v f(x)\,\mathrm dx
\ge\tfrac12 f(x_0)(v-u)&gt;0,</span> 矛盾。因此 <span class="tex-math">f\equiv0</span>。</p>
</div>

### 四、（10分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,+\infty)</span> 上连续，并恒取正值。证明： <span class="tex-math tex-display">\varphi(x)=\frac{\int_0^xtf(t)\,\mathrm{d}t}{\int_0^xf(t)\,\mathrm{d}t}</span> 是 <span class="tex-math">(0,+\infty)</span> 上的严格递增函数。</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">A(x)=\int_0^x f(t)\,\mathrm dt&gt;0</span>。由微积分基本定理及商的求导公式， <span class="tex-math tex-display">\varphi'(x)=\frac{f(x)}{A(x)^2}
\left[xA(x)-\int_0^xtf(t)\,\mathrm dt\right]
=\frac{f(x)}{A(x)^2}\int_0^x(x-t)f(t)\,\mathrm dt&gt;0.</span> 这里 <span class="tex-math">x&gt;0</span>，且被积函数在 <span class="tex-math">0\le t&lt;x</span> 严格正。由中值定理，<span class="tex-math">\varphi</span> 在 <span class="tex-math">(0,\infty)</span> 严格递增。</p>
</div>

### 五、（10分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,b]</span> 上连续，在 <span class="tex-math">(a,b)</span> 上有二阶导数，如果 <span class="tex-math">|f''|</span> 在 <span class="tex-math">(a,b)</span> 上的上界为 <span class="tex-math">M</span>，证明：对任意 <span class="tex-math">x,y\in[a,b]</span>，有 <span class="tex-math tex-display">\left|f\left(\frac{x+y}2\right)-\frac{f(x)+f(y)}2\right|\le\frac M8(x-y)^2.</span></p>
<p><strong>【解答】</strong> 当 <span class="tex-math">x=y</span> 时显然。否则不妨 <span class="tex-math">x&lt;y</span>，令 <span class="tex-math">m=(x+y)/2,\ h=(y-x)/2</span>。Taylor 公式给出 <span class="tex-math">\xi_-\in(x,m)</span>、<span class="tex-math">\xi_+\in(m,y)</span>，使 <span class="tex-math tex-display">f(x)=f(m)-hf'(m)+\tfrac12h^2f''(\xi_-),\quad
f(y)=f(m)+hf'(m)+\tfrac12h^2f''(\xi_+).</span> 相加并使用 <span class="tex-math">|f''|\le M</span>， <span class="tex-math tex-display">\left|f(m)-\frac{f(x)+f(y)}2\right|
\le\frac{h^2}{4}\bigl(|f''(\xi_-)|+|f''(\xi_+)|\bigr)
\le\frac{Mh^2}{2}=\frac{M}{8}(x-y)^2.</span></p>
</div>

### 六、（10分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,b]</span> 上连续，并且对任一满足 <span class="tex-math">\int_a^bg(x)\,\mathrm{d}x=0</span> 的连续函数 <span class="tex-math">g(x)</span>，都有 <span class="tex-math">\int_a^bf(x)g(x)\,\mathrm{d}x=0</span>，证明：<span class="tex-math">f(x)</span> 是常值函数。</p>
<p><strong>【解答】</strong> 若 <span class="tex-math">a=b</span>，结论显然；以下设 <span class="tex-math">a&lt;b</span>。令 <span class="tex-math">c=(b-a)^{-1}\int_a^bf(x)\,\mathrm dx</span>，<span class="tex-math">g=f-c</span>。则 <span class="tex-math">g</span> 连续且 <span class="tex-math">\int_a^bg=0</span>。由题设 <span class="tex-math">\int_a^bfg=0</span>，从而 <span class="tex-math tex-display">\int_a^b g(x)^2\,\mathrm dx=\int_a^b(f(x)-c)g(x)\,\mathrm dx=0.</span> 连续非负函数 <span class="tex-math">g^2</span> 若在某点为正，则在一个单侧或双侧邻域上有正下界，导致积分为正。因此 <span class="tex-math">g\equiv0</span>，即 <span class="tex-math">f\equiv c</span>。</p>
</div>

### 七、（20分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,b]</span> 上单调且有连续的导数，令 <span class="tex-math">\displaystyle S(t)=\int_a^b|f(x)-f(t)|\,\mathrm{d}x</span>，求 <span class="tex-math">S(t)</span> 在 <span class="tex-math">[a,b]</span> 上的最小值点和最小值。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">m=(a+b)/2</span>。对非减、非增分别取 <span class="tex-math">\sigma=1,-1</span>。有 <span class="tex-math tex-display">S(t)=\sigma\left[(2t-a-b)f(t)+\int_t^b f(x)\,dx-\int_a^t f(x)\,dx\right],\qquad
S'(t)=2(t-m)\sigma f'(t).</span> 因 <span class="tex-math">\sigma f'\ge0</span>，<span class="tex-math">S</span> 在 <span class="tex-math">[a,m]</span> 非增，在 <span class="tex-math">[m,b]</span> 非减。<span class="tex-math">t&gt;m</span> 时 <span class="tex-math">S(t)-S(m)=\int_m^t 2(s-m)\sigma f'(s)\,ds</span>。<span class="tex-math">t&lt;m</span> 时改为 <span class="tex-math">\int_t^m 2(m-s)\sigma f'(s)\,ds</span>。由被积函数连续非负且权在开区间内严格正，积分为零恰当 <span class="tex-math">f</span> 在 <span class="tex-math">t,m</span> 之间为常值，由单调性等价于 <span class="tex-math">f(t)=f(m)</span>。因此全部最小值点是 <span class="tex-math">\{t:f(t)=f(m)\}</span>，最小值为 <span class="tex-math tex-display">\left|\int_m^b f(x)\,dx-\int_a^m f(x)\,dx\right|.</span> 常值函数时全区间取最小值零。退化区间 <span class="tex-math">a=b</span> 时同一公式成立。</p>
</div>

### 八、（20分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,b]</span> 上有连续的导数，且 <span class="tex-math">f(a)=0</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">\displaystyle\int_a^bf^2(x)\,\mathrm{d}x\le\frac{(b-a)^2}2\int_a^b(f'(x))^2\,\mathrm{d}x</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：<span class="tex-math">\displaystyle\int_a^bf^2(x)\,\mathrm{d}x\le\frac12\int_a^b(b+x-2a)(b-x)(f'(x))^2\,\mathrm{d}x</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 由 <span class="tex-math">f(a)=0</span>， <span class="tex-math tex-display">f(x)=\int_a^x f'(t)\,\mathrm dt,\qquad
f(x)^2\le(x-a)\int_a^x f'(t)^2\,\mathrm dt
\le(x-a)\int_a^b f'(t)^2\,\mathrm dt.</span> 在 <span class="tex-math">x\in[a,b]</span> 上积分，得 <span class="tex-math tex-display">\int_a^b f(x)^2\,\mathrm dx
\le\frac{(b-a)^2}{2}\int_a^b f'(x)^2\,\mathrm dx.</span></p>
<p>(2) 由 <span class="tex-math">f(a)=0</span> 与 Cauchy–Schwarz 不等式，对 <span class="tex-math">a\le x\le b</span> 有 <span class="tex-math tex-display">f(x)^2=\left(\int_a^xf'(t)\,\mathrm dt\right)^2
\le(x-a)\int_a^x f'(t)^2\,\mathrm dt.</span> 积分并交换三角域内的积分次序，得到 <span class="tex-math tex-display">\begin{aligned}
\int_a^b f(x)^2\,\mathrm dx
&amp;\le\int_a^b f'(t)^2\int_t^b(x-a)\,\mathrm dx\,\mathrm dt\\
&amp;=\frac12\int_a^b\bigl((b-a)^2-(t-a)^2\bigr)f'(t)^2\,\mathrm dt\\
&amp;=\frac12\int_a^b(b+t-2a)(b-t)f'(t)^2\,\mathrm dt.
\end{aligned}</span> 这就是所求不等式。</p>
<p><strong>原卷第 (2) 小问下的手写片段：</strong> <span class="tex-math tex-display">(b+x-2a)(b-x)=\bigl((b-a)+(x-a)\bigr)\bigl((b-a)-(x-a)\bigr),</span> <span class="tex-math tex-display">\begin{aligned}
&amp;\int_a^b\left(\int_a^x(f'(t))^2dt\right)\left(\int_a^x1\,dt\right)dx\\
={}&amp;\int_a^b(x-a)\int_a^x(f'(t))^2\,dt\,dx\\
={}&amp;\frac12(x-a)^2\Big|_{x=a}^{x=b}-\int_a^b\frac12(x-a)^2(f'(x))^2\,dx\quad\#
\end{aligned}</span> （原卷中第一个式子写在题中 <span class="tex-math">(b+x-2a)(b-x)</span> 之下，以竖写的等号与之相连；其后的计算以竖写的等号连在题中 <span class="tex-math">\int_a^bf^2(x)dx</span> 之下。最后一行边界项中省略了因子 <span class="tex-math">\int_a^x(f'(t))^2dt</span>，原文如此。）</p>
</div>
