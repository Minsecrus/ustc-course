---
title: "2019 年秋季学期数学分析 A1 期中试卷及参考解答"
---

# 2019 年秋季学期数学分析 A1 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a1/2019-fall-midterm) / [答案](/math/mathematical-analysis-a1/2019-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/pdf/2019-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（88 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a1/pdf/2019-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/latex/2019-fall-midterm/2019-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/raw/2019-fall-midterm.pdf)

</div>

### 一、（10分）

<div class="exam-body" v-pre>
<p>设实数 <span class="tex-math">q</span> 属于开区间 <span class="tex-math">(-1,1)</span>。请用 <span class="tex-math">\epsilon</span>–<span class="tex-math">N</span> 语言证明 <span class="tex-math">\lim_{n\to\infty}q^n=0</span>。</p>
<p><strong>【解答】</strong> 若 <span class="tex-math">q=0</span>，可取 <span class="tex-math">N=1</span>。若 <span class="tex-math">0&lt;|q|&lt;1</span>，令 <span class="tex-math">h=1/|q|-1&gt;0</span>。由 Bernoulli 不等式，<span class="tex-math">(1+h)^n\ge1+nh&gt;nh</span>。给定 <span class="tex-math">\varepsilon&gt;0</span>，取正整数 <span class="tex-math">N&gt;1/(h\varepsilon)</span>。任意 <span class="tex-math">n\ge N</span> 时， <span class="tex-math tex-display">|q^n|=(1+h)^{-n}&lt;\frac1{nh}\le\frac1{Nh}&lt;\varepsilon.</span> 故按定义 <span class="tex-math">q^n\to0</span>。</p>
</div>

### 二、（10分）

<div class="exam-body" v-pre>
<p>请用 <span class="tex-math">\epsilon</span>–<span class="tex-math">\delta</span> 语言证明 <span class="tex-math">\lim_{x\to3}(x^2+4x)=21</span>。</p>
<p><strong>【解答】</strong> 给定 <span class="tex-math">\varepsilon&gt;0</span>，取 <span class="tex-math">\delta=\min\{1,\varepsilon/11\}</span>。若 <span class="tex-math">0&lt;|x-3|&lt;\delta</span>，则 <span class="tex-math">|x+7|&lt;11</span>，所以 <span class="tex-math tex-display">|x^2+4x-21|=|x-3||x+7|&lt;11\delta\le\varepsilon.</span> 故按定义，极限为21。</p>
</div>

### 三、（10分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\mu</span> 为正常数，请问函数 <span class="tex-math tex-display">f(x)=\begin{cases}|x|^{1+\mu}\cos\dfrac1x,&amp;x\ne0,\\0,&amp;x=0,\end{cases}</span> 是否在 <span class="tex-math">x=0</span> 处可导？并说明理由。</p>
<p><strong>【解答】</strong> 可导。由题设 <span class="tex-math">\mu&gt;0</span>，对 <span class="tex-math">x\ne0</span>， <span class="tex-math tex-display">\left|\frac{f(x)-f(0)}x\right|
=|x|^\mu|\cos(1/x)|\le |x|^\mu\longrightarrow0.</span> 双侧差商均趋0，故 <span class="tex-math">\boxed{f'(0)=0}</span>。</p>
</div>

### 四、（共30分，每题6分）要求完整解答过程。

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求函数极限 <span class="tex-math">\displaystyle\lim_{x\to+\infty}\left(\frac{2^{1/x}+8^{1/x}}2\right)^x</span>；</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">t=1/x</span>，则 <span class="tex-math">t\to0^+</span>。设 <span class="tex-math">g(t)=\ln((2^t+8^t)/2)</span>，有 <span class="tex-math">g(0)=0</span> 且 <span class="tex-math tex-display">g'(0)=\frac{\ln2+\ln8}{2}=\ln4.</span> 故原式的对数 <span class="tex-math">g(t)/t</span> 趋于 <span class="tex-math">\ln4</span>。由指数函数连续，原极限为 <span class="tex-math">4</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设函数 <span class="tex-math">f(x)&gt;0</span> 且在定义域内二阶可导，求函数 <span class="tex-math">\ln(f(x))</span> 的二阶导数；</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">f(x)&gt;0</span> 及二阶可导性， <span class="tex-math tex-display">(\ln f)'=\frac{f'}f,\qquad
\boxed{(\ln f)''=\frac{ff''-(f')^2}{f^2}}.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求数列极限 <span class="tex-math">\displaystyle\lim_{n\to\infty}\left(1-\frac1{2^2}\right)\left(1-\frac1{3^2}\right)\cdots\left(1-\frac1{n^2}\right)</span>；</p>
<p><strong>【解答】</strong> 对 <span class="tex-math">n\ge2</span>， <span class="tex-math tex-display">\prod_{k=2}^n\left(1-\frac1{k^2}\right)
=\frac{\prod_{k=2}^n(k-1)\prod_{k=2}^n(k+1)}{(\prod_{k=2}^nk)^2}
=\frac{(n-1)!(n+1)!}{2(n!)^2}=\frac{n+1}{2n}.</span> 因此极限为 <span class="tex-math">\boxed{1/2}</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>求数列极限 <span class="tex-math">\displaystyle\lim_{n\to\infty}\left(\cos\frac\theta2\cos\frac\theta{2^2}\cdots\cos\frac\theta{2^n}\right)</span>；</p>
<p><strong>【解答】</strong> 迭代倍角公式得 <span class="tex-math tex-display">\sin\theta=2^n\sin(\theta/2^n)\prod_{k=1}^n\cos(\theta/2^k).</span> 若 <span class="tex-math">\theta\ne0</span>，取 <span class="tex-math">n</span> 充分大使 <span class="tex-math">0&lt;|\theta|/2^n&lt;\pi</span>，即可除以非零的 <span class="tex-math">\sin(\theta/2^n)</span>，得到 <span class="tex-math tex-display">\prod_{k=1}^n\cos(\theta/2^k)
=\frac{\sin\theta}{\theta}\frac{\theta/2^n}{\sin(\theta/2^n)}
\longrightarrow\frac{\sin\theta}{\theta}.</span> 若 <span class="tex-math">\theta=0</span>，乘积恒为1。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>求函数极限 <span class="tex-math">\displaystyle\lim_{x\to0}\frac{\cos(\sin x)-\cos x}{x^4}</span>。</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">\sin x=x-x^3/6+O(x^5)</span>， <span class="tex-math">\sin^2x=x^2-x^4/3+O(x^6)</span>、<span class="tex-math">\sin^4x=x^4+O(x^6)</span>。因此 <span class="tex-math tex-display">\cos(\sin x)=1-\frac{\sin^2x}{2}+\frac{\sin^4x}{24}+O(x^6)
=1-\frac{x^2}{2}+\frac{5x^4}{24}+O(x^6).</span> 减去 <span class="tex-math">\cos x=1-x^2/2+x^4/24+O(x^6)</span> 并除以 <span class="tex-math">x^4</span>，得极限 <span class="tex-math">\boxed{1/6}</span>。</p>
</dd>
</dl>
</div>

### 五、（8分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,b]</span> 上连续，对于任意的 <span class="tex-math">x_1,x_2\in[a,b]</span> 满足 <span class="tex-math tex-display">|f(x_1)-f(x_2)|\le(x_1-x_2)^2.</span> 证明：<span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,b]</span> 上是常值函数。</p>
<p><strong>【解答】</strong> 对任意 <span class="tex-math">x&lt;y</span> 于 <span class="tex-math">[a,b]</span>，把 <span class="tex-math">[x,y]</span> 等分为 <span class="tex-math">n</span> 段。逐段应用题设，再用三角不等式，得到 <span class="tex-math tex-display">|f(y)-f(x)|\le n\bigl((y-x)/n\bigr)^2=\frac{(y-x)^2}{n}.</span> 令 <span class="tex-math">n\to\infty</span> 得 <span class="tex-math">f(x)=f(y)</span>。故 <span class="tex-math">f</span> 在 <span class="tex-math">[a,b]</span> 上为常函数。</p>
</div>

### 六、（8分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 内连续，<span class="tex-math">(0,1)</span> 上可导，且 <span class="tex-math">f(1)=2f(0)</span>。证明：存在 <span class="tex-math">\xi\in(0,1)</span> 使得 <span class="tex-math">(1+\xi)f'(\xi)=f(\xi)</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">g(x)=f(x)/(1+x)</span>。则 <span class="tex-math">g\in C[0,1]</span>，且在 <span class="tex-math">(0,1)</span> 可导， <span class="tex-math">g(1)=f(1)/2=f(0)=g(0)</span>。由Rolle定理，存在 <span class="tex-math">\xi\in(0,1)</span> 使 <span class="tex-math tex-display">0=g'(\xi)=\frac{(1+\xi)f'(\xi)-f(\xi)}{(1+\xi)^2}.</span> 故 <span class="tex-math">(1+\xi)f'(\xi)=f(\xi)</span>。</p>
</div>

### 七、（8分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f</span> 在 <span class="tex-math">(0,1)</span> 上连续，证明：<span class="tex-math">f</span> 在 <span class="tex-math">(0,1)</span> 上一致连续当且仅当 <span class="tex-math">f(0^+)</span> 与 <span class="tex-math">f(1^-)</span> 都存在且有限。</p>
<p><strong>【解答】</strong> 若 <span class="tex-math">f</span> 在 <span class="tex-math">(0,1)</span> 上一致连续，则给定 <span class="tex-math">\varepsilon&gt;0</span>，存在 <span class="tex-math">\delta\in(0,1)</span>，使得对任意 <span class="tex-math">x,y\in(0,\delta)</span> 均有 <span class="tex-math">|f(x)-f(y)|&lt;\varepsilon</span>。所以由 Cauchy 准则，<span class="tex-math">f(0^+)</span> 存在且有限。同理可得 <span class="tex-math">f(1^-)</span> 存在且有限。反之，若这两个极限存在且有限，把 <span class="tex-math">f</span> 在 <span class="tex-math">0,1</span> 处分别定义为相应极限。题设的内部连续性和两端极限保证延拓函数在 <span class="tex-math">[0,1]</span> 上连续，因而一致连续，其限制 <span class="tex-math">f</span> 也一致连续。</p>
</div>

### 八、（8分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">(a,b)</span> 上二阶可导，且存在 <span class="tex-math">\xi\in(a,b)</span> 使得 <span class="tex-math">f''(\xi)\ne0</span>。证明：在区间 <span class="tex-math">(a,b)</span> 中可以找出两个值 <span class="tex-math">x_1</span> 和 <span class="tex-math">x_2</span> 满足 <span class="tex-math tex-display">\frac{f(x_2)-f(x_1)}{x_2-x_1}=f'(\xi).</span></p>
<p><strong>【解答】</strong> 令 <span class="tex-math">g(x)=f(x)-f'(\xi)x</span>。则 <span class="tex-math">g'(\xi)=0</span>，<span class="tex-math">g''(\xi)\ne0</span>。由二阶导数定义，<span class="tex-math">g'(\xi+h)=g''(\xi)h+o(h)</span>。若 <span class="tex-math">g''(\xi)&gt;0</span>，则 <span class="tex-math">g'</span> 在 <span class="tex-math">\xi</span> 的充分小左、右去心邻域分别为负、为正，所以 <span class="tex-math">g</span> 在 <span class="tex-math">\xi</span> 有严格局部最小值；若 <span class="tex-math">g''(\xi)&lt;0</span>，同理为严格局部最大值。取极值两侧各一个充分接近的点。由介值定理，两侧各能取到严格介于极值与两个侧点函数值之间的同一水平，故存在 <span class="tex-math">x_1&lt;\xi&lt;x_2</span> 使 <span class="tex-math">g(x_1)=g(x_2)</span>。代入 <span class="tex-math">g</span> 即得所求割线等式。</p>
</div>

### 九、（8分）

<div class="exam-body" v-pre>
<p>称形如 <span class="tex-math">g(x)=ax+b</span>（其中 <span class="tex-math">a,b</span> 为常数）的函数为一次函数。证明：定义在区间 <span class="tex-math">I</span> 上的函数 <span class="tex-math">f</span> 为凸函数的充分必要条件是：对于任意 <span class="tex-math">I</span> 的内部的点 <span class="tex-math">x_0</span>，存在一次函数 <span class="tex-math">g</span> 使得在 <span class="tex-math">I</span> 上 <span class="tex-math">g\le f</span> 恒成立并且 <span class="tex-math">f(x_0)=g(x_0)</span>。</p>
<p><strong>【解答】</strong> 教材所用的凸性为 <span class="tex-math tex-display">f((1-t)x+ty)\le (1-t)f(x)+tf(y),\qquad 0&lt;t&lt;1.</span> 先设 <span class="tex-math">f</span> 为凸函数。对任意内点 <span class="tex-math">x_0</span> 及 <span class="tex-math">u&lt;x_0&lt;v</span>（<span class="tex-math">u,v\in I</span>），将 <span class="tex-math">x_0</span> 写作 <span class="tex-math">u,v</span> 的凸组合，由定义得到 <span class="tex-math tex-display">\frac{f(x_0)-f(u)}{x_0-u}\le
\frac{f(v)-f(x_0)}{v-x_0}.</span> 左侧所有割线斜率的集合非空，且由任一固定的右侧斜率所界。取其上确界 <span class="tex-math">m</span>，则对每个 <span class="tex-math">u&lt;x_0</span> 和 <span class="tex-math">v&gt;x_0</span>，左侧斜率不超过 <span class="tex-math">m</span>，右侧斜率不小于 <span class="tex-math">m</span>。移项得 <span class="tex-math">f(x)\ge f(x_0)+m(x-x_0)</span> 对一切 <span class="tex-math">x\in I</span> 成立。所求函数可取 <span class="tex-math">g(x)=f(x_0)+m(x-x_0)</span>。</p>
<p>反之，对 <span class="tex-math">x&lt;y</span> 和 <span class="tex-math">0&lt;t&lt;1</span>，点 <span class="tex-math">z=(1-t)x+ty</span> 是 <span class="tex-math">I</span> 的内点。取题设给出的 <span class="tex-math">g</span>，则 <span class="tex-math tex-display">f(z)=g(z)=(1-t)g(x)+tg(y)\le (1-t)f(x)+tf(y).</span> 相同两点或端点权重的情形直接取等号，故 <span class="tex-math">f</span> 为凸函数。</p>
</div>

### 附加题、（12分）

<div class="exam-body" v-pre>
<p>称实数 <span class="tex-math">x</span> 为函数 <span class="tex-math">f:\mathbb R\to\mathbb R</span> 的可去不连续点，是指 <span class="tex-math">f</span> 在 <span class="tex-math">x</span> 处的极限存在有限但不等于 <span class="tex-math">f(x)</span>。称 <span class="tex-math">|f(x)-\lim_{y\to x}f(y)|</span> 为 <span class="tex-math">f</span> 的可去不连续点 <span class="tex-math">x</span> 的跳跃。</p>
<dl class="exam-list">
<dt><span>A1.</span></dt>
<dd>
<p>设 <span class="tex-math">x</span> 为 <span class="tex-math">f</span> 的可去不连续点，且其跳跃大于等于某个正数 <span class="tex-math">\delta</span>。证明：存在 <span class="tex-math">x</span> 的邻域 <span class="tex-math">U_x</span> 使得对于任意 <span class="tex-math">y,z\in U_x-\{x\}</span> 都有 <span class="tex-math tex-display">|f(y)-f(z)|&lt;\delta/8,\qquad|f(y)-f(x)|&gt;\delta/2.</span></p>
<p><strong>【解答】</strong> 记 <span class="tex-math">L=\lim_{y\to x}f(y)</span>，则 <span class="tex-math">|f(x)-L|\ge\delta</span>。由极限定义选开邻域 <span class="tex-math">U_x</span>，使 <span class="tex-math">y\in U_x\setminus\{x\}</span> 时 <span class="tex-math">|f(y)-L|&lt;\delta/16</span>。于是 <span class="tex-math tex-display">|f(y)-f(z)|&lt;\delta/8,\qquad
|f(y)-f(x)|\ge|f(x)-L|-|f(y)-L|&gt;15\delta/16&gt;\delta/2.</span></p>
</dd>
<dt><span>A2.</span></dt>
<dd>
<p>在A1的设定下，证明：除了 <span class="tex-math">x</span> 之外，在 <span class="tex-math">U_x</span> 中不存在其他跳跃 <span class="tex-math">\ge\delta</span> 的可去不连续点。</p>
<p><strong>【解答】</strong> 若 <span class="tex-math">y\in U_x\setminus\{x\}</span> 是可去不连续点，在 <span class="tex-math">U_x\setminus\{x,y\}</span> 内取 <span class="tex-math">z_n\to y</span>。由 A1，有 <span class="tex-math">|f(y)-f(z_n)|&lt;\delta/8</span>，故取极限得 <span class="tex-math">|f(y)-\lim_{z\to y}f(z)|\le\delta/8&lt;\delta</span>。</p>
</dd>
<dt><span>A3.</span></dt>
<dd>
<p>证明 <span class="tex-math">f</span> 的可去不连续点全体为至多可数集合。</p>
<p><strong>【解答】</strong> 对 <span class="tex-math">\delta&gt;0</span>，令 <span class="tex-math">D_\delta</span> 为跳跃至少 <span class="tex-math">\delta</span> 的可去不连续点集。由前问结论，每个 <span class="tex-math">x\in D_\delta</span> 有开邻域 <span class="tex-math">U_x</span> 满足 <span class="tex-math">U_x\cap D_\delta=\{x\}</span>。枚举全部有理端点开区间，并为 <span class="tex-math">x</span> 选第一个满足 <span class="tex-math">x\in(p_x,q_x)\subset U_x</span> 的区间。两个不同点不可能选同一区间，故 <span class="tex-math">D_\delta</span> 单射到可数集 <span class="tex-math">\mathbb Q^2</span>，从而至多可数。每个可去不连续点的跳跃严格为正，所以其全体正是 <span class="tex-math">\bigcup_{n\ge1}D_{1/n}</span>，亦至多可数。</p>
</dd>
</dl>
</div>
