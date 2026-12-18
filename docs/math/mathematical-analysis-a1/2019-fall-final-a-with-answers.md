---
title: "2019 年秋季学期数学分析 A1 期末试卷（A 卷）及参考解答"
---

# 2019 年秋季学期数学分析 A1 期末试卷（A 卷）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a1/2019-fall-final-a) / [答案](/math/mathematical-analysis-a1/2019-fall-final-a-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/pdf/2019-fall-final-a-with-answers.pdf) · [⬇️ 下载 PDF（115 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a1/pdf/2019-fall-final-a-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/latex/2019-fall-final-a/2019-fall-final-a.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/raw/2019-fall-final-a.pdf)

</div>

<div class="exam-body" v-pre>
<p><span class="tex-math">\bullet</span> <span class="tex-math">\mathbb R</span> 表示全体实数集合，<span class="tex-math">\mathbb N</span> 表示全体非负整数集合，<span class="tex-math">\mathbb N^*</span> 表示全体正整数集合。</p>
</div>

### 一、（20分）

<div class="exam-body" v-pre>
<p>直接写出如下各类积分的答案，不要中间过程。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int\sin^3x\cos x\,\mathrm{d}x</span>；</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^1x^{2020}\,\mathrm{d}x</span>；</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^1\frac{\mathrm dx}{\sqrt x}</span>；</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_{-\infty}^{+\infty}\frac{\mathrm dx}{1+x^2}</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 每问5分。答案依次为 <span class="tex-math tex-display">\frac{\sin^4x}{4}+C,\qquad\frac1{2021},\qquad2,\qquad\pi.</span></p>
</div>

### 二、（15分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>设 <span class="tex-math">f</span> 是有限闭区间 <span class="tex-math">[a,b]</span> 上的有界函数。叙述 <span class="tex-math">f</span> 在 <span class="tex-math">[a,b]</span> 上黎曼可积的定义，以及 <span class="tex-math">f</span> 在 <span class="tex-math">[a,b]</span> 上的黎曼积分 <span class="tex-math">\int_a^bf(x)\,\mathrm{d}x</span> 的定义。</p>
<p><strong>【解答】</strong> 评分：写出黎曼可积的定义得5分，写出黎曼积分的定义得1分。</p>
<p>有界函数 <span class="tex-math">f</span> 在 <span class="tex-math">[a,b]</span> 上黎曼可积，是指存在 <span class="tex-math">I\in\mathbb R</span>，使对任意 <span class="tex-math">\varepsilon&gt;0</span>，存在 <span class="tex-math">\delta&gt;0</span>，对任意分割 <span class="tex-math">P:a=x_0&lt;\cdots&lt;x_n=b</span> 及任意标记点 <span class="tex-math">\xi_i\in[x_{i-1},x_i]</span>，只要 <span class="tex-math">\|P\|=\max_i(x_i-x_{i-1})&lt;\delta</span>，便有 <span class="tex-math tex-display">\left|\sum_{i=1}^nf(\xi_i)(x_i-x_{i-1})-I\right|&lt;\varepsilon.</span> 此 <span class="tex-math">I</span> 唯一，定义为 <span class="tex-math">\int_a^bf(x)\,\,\mathrm{d}x</span>。唯一性可对两个候选值取同一足够细的标记分割，再用三角不等式证明。 等价地，令 <span class="tex-math">L(f,P)</span>、<span class="tex-math">U(f,P)</span> 为各小区间下确界、上确界乘区间长度之和，可积当且仅当 <span class="tex-math">\sup_PL(f,P)=\inf_PU(f,P)</span>，公共值即积分。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>叙述一个刻画有限闭区间 <span class="tex-math">[a,b]</span> 上函数 <span class="tex-math">f</span> 黎曼可积的充分必要条件，并由之推导出 <span class="tex-math">[a,b]</span> 上的单调函数一定黎曼可积。</p>
<p><strong>【解答】</strong> 评分：写出 Lebesgue 定理得5分。由于 <span class="tex-math">[a,b]</span> 上的单调函数有界（2分），并且只有至多可数个间断点（2分），由 Lebesgue 定理得到可积性质。</p>
<p>另一种写法：有界函数 <span class="tex-math">f</span> 黎曼可积的充要条件是：任给 <span class="tex-math">\varepsilon&gt;0</span>，存在分割 <span class="tex-math">P</span> 使 <span class="tex-math">U(f,P)-L(f,P)&lt;\varepsilon</span>。 若 <span class="tex-math">f</span> 单调不减，则 <span class="tex-math">f(a)\le f(x)\le f(b)</span>，故有界。把区间 <span class="tex-math">n</span> 等分，得 <span class="tex-math tex-display">U(f,P_n)-L(f,P_n)=\frac{b-a}{n}\sum_{i=1}^n(f(x_i)-f(x_{i-1}))
=\frac{(b-a)(f(b)-f(a))}{n}.</span> 取 <span class="tex-math">n&gt;(b-a)(f(b)-f(a))/\varepsilon</span> 即得判据。单调不增时对 <span class="tex-math">-f</span> 应用同一论证，故闭区间上的单调函数均黎曼可积。</p>
</dd>
</dl>
</div>

### 三、（15分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>设 <span class="tex-math">n</span> 为正整数，设 <span class="tex-math">f</span> 在 <span class="tex-math">\mathbb R</span> 上有 <span class="tex-math">(n+1)</span> 阶导函数，写出 <span class="tex-math">f</span> 的带 Lagrange 余项的 <span class="tex-math">n</span> 次 Maclaurin 展开式。</p>
<p><strong>【解答】</strong> 评分：5分。</p>
<p>对 <span class="tex-math">x\ne0</span>，有 <span class="tex-math">\xi</span> 严格位于 <span class="tex-math">0,x</span> 之间，使 <span class="tex-math tex-display">f(x)=\sum_{k=0}^{n}\frac{f^{(k)}(0)}{k!}x^k+
\frac{f^{(n+1)}(\xi)}{(n+1)!}x^{n+1}.</span> 当 <span class="tex-math">x=0</span> 时等式直接为 <span class="tex-math">f(0)=f(0)</span>，余项为零。验证时令 <span class="tex-math">P_n</span> 为上述多项式，<span class="tex-math">c=[f(x)-P_n(x)]/x^{n+1}</span>，并令 <span class="tex-math">G(t)=f(t)-P_n(t)-ct^{n+1}</span>。<span class="tex-math">G(x)=0</span> 且 <span class="tex-math">G^{(k)}(0)=0</span> 对 <span class="tex-math">0\le k\le n</span> 成立。逐次应用 Rolle 定理得区间内部某 <span class="tex-math">\xi</span> 满足 <span class="tex-math">G^{(n+1)}(\xi)=0</span>，推出公式。这里只需 <span class="tex-math">f^{(n+1)}</span> 存在。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>称级数 <span class="tex-math">\sum_{k=1}^{\infty}a_k</span> 收敛，是指部分和数列 <span class="tex-math">\{S_n\}</span> 收敛，其中 <span class="tex-math">S_n=a_1+\cdots+a_n</span>。证明：对于任意实数 <span class="tex-math">x</span>，如下两个级数 <span class="tex-math tex-display">\sum_{k=1}^{\infty}\frac{x^k}{k!},\qquad\sum_{k=1}^{\infty}(-1)^k\frac{x^{2k}}{(2k)!}</span> 分别收敛于 <span class="tex-math">e^x-1</span>，<span class="tex-math">\cos x-1</span>。</p>
<p><strong>【解答】</strong> 评分：两小问各5分，写出两个函数的带 Lagrange 或者 Cauchy 余项的 Maclaurin 展开式各得3分，固定 <span class="tex-math">x</span>，当展开式阶数趋于无穷时，余项趋于零（2分）。</p>
<p>固定 <span class="tex-math">x\in\mathbb R</span>。若 <span class="tex-math">x=0</span> 结论直接成立。令 <span class="tex-math">a_m=|x|^m/m!</span>，则 <span class="tex-math">a_{m+1}/a_m=|x|/(m+1)\to0</span>，故 <span class="tex-math">a_m\to0</span>。 Taylor公式给出 <span class="tex-math tex-display">e^x=\sum_{k=0}^n\frac{x^k}{k!}+R_n,\qquad |R_n|\le e^{|x|}\frac{|x|^{n+1}}{(n+1)!}\to0.</span> 因此从第1项开始的有限部分和趋于 <span class="tex-math">e^x-1</span>。 同理，把 <span class="tex-math">\cos x</span> 展开到 <span class="tex-math">2n+1</span> 阶，奇数阶零点导数为0，且余项绝对值不超过 <span class="tex-math">|x|^{2n+2}/(2n+2)!\to0</span>。故 <span class="tex-math tex-display">\boxed{\sum_{k=1}^{\infty}\frac{x^k}{k!}=e^x-1,\qquad
\sum_{k=1}^{\infty}(-1)^k\frac{x^{2k}}{(2k)!}=\cos x-1.}</span></p>
</dd>
</dl>
</div>

### 四、（共18分）

<div class="exam-body" v-pre>
<p>计算题，要求完整解答过程。</p>
<p><strong>【解答】</strong> 评分：(1–3)各6分，过程正确但结果错误扣两分。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求不定积分 <span class="tex-math">\displaystyle\int\frac{\sqrt[3]{1+\sqrt[4]x}}{\sqrt x}\,\mathrm{d}x</span>，<span class="tex-math">x&gt;0</span>。</p>
<p><strong>【解答】</strong> 答案为 <span class="tex-math tex-display">\frac{12}7(1+\sqrt[4]x)^{7/3}-3(1+\sqrt[4]x)^{4/3}+C.</span> 令 <span class="tex-math">t=x^{1/4}&gt;0</span>，则 <span class="tex-math">x=t^4</span>，<span class="tex-math">\mathrm dx=4t^3\,\mathrm dt</span>，<span class="tex-math">\sqrt{x}=t^2</span>。再令 <span class="tex-math">u=1+t</span>，可得 <span class="tex-math tex-display">\int \frac{(1+x^{1/4})^{1/3}}{\sqrt{x}}\,\mathrm dx
=4\int t(1+t)^{1/3}\,\mathrm dt
=4\int(u^{4/3}-u^{1/3})\,\mathrm du
=\frac{12}7u^{7/3}-3u^{4/3}+C.</span> 代回 <span class="tex-math">u=1+x^{1/4}</span>，即得所求原函数。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>计算 <span class="tex-math">\displaystyle\int_0^{\pi/2}\cos^{100}x\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 答案为 <span class="tex-math">\dfrac{(99)!!}{(100)!!}\dfrac\pi2</span>。</p>
<p>记 <span class="tex-math">I_m=\int_0^{\pi/2}\cos^m x\,\mathrm dx</span>。对 <span class="tex-math">m\ge2</span>，分部积分得到 <span class="tex-math">I_m=(m-1)\int_0^{\pi/2}\cos^{m-2}x\sin^2x\,\mathrm dx=(m-1)(I_{m-2}-I_m)</span>，即 <span class="tex-math">I_m=\frac{m-1}{m}I_{m-2}</span>。由 <span class="tex-math">I_0=\pi/2</span>， <span class="tex-math tex-display">I_{100}=\frac{99!!}{100!!}\frac{\pi}{2}=\frac{\pi}{2^{101}}\binom{100}{50}.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求使无穷积分 <span class="tex-math">\displaystyle\int_2^{\infty}e^{ax}x^b(\ln x)^c\,\mathrm{d}x</span> 收敛的所有实数三元组 <span class="tex-math">(a,b,c)</span>。</p>
<p><strong>【解答】</strong> 所求的三元数组 <span class="tex-math">(a,b,c)</span> 全体构成如下集合 <span class="tex-math tex-display">\mathbb R_{&lt;0}\times\mathbb R^2\ \cup\ \{0\}\times\mathbb R_{&lt;-1}\times\mathbb R\ \cup\ \{(0,-1)\}\times\mathbb R_{&lt;-1}.</span></p>
<p>被积函数在 <span class="tex-math">[2,\infty)</span> 连续且正。由于 <span class="tex-math">b\ln x+c\ln\ln x=o(x)</span>，当 <span class="tex-math">a&gt;0</span> 时被积函数趋于 <span class="tex-math">+\infty</span>，最终大于1，故积分发散；当 <span class="tex-math">a&lt;0</span> 时，最终有 <span class="tex-math">e^{ax}x^b(\ln x)^c\le e^{ax/2}</span>，故积分收敛。 当 <span class="tex-math">a=0</span>，对任意 <span class="tex-math">\eta&gt;0</span>，有 <span class="tex-math">(\ln x)^c=o(x^\eta)</span> 及 <span class="tex-math">x^{-\eta}=o((\ln x)^c)</span>。 若 <span class="tex-math">b&lt;-1</span>，选 <span class="tex-math">p\in(b,-1)</span>，被积函数为 <span class="tex-math">o(x^p)</span>，故收敛；若 <span class="tex-math">b&gt;-1</span>，选 <span class="tex-math">p\in(-1,b)</span>，被积函数与 <span class="tex-math">x^p</span> 的比趋于 <span class="tex-math">+\infty</span>，故发散。 若 <span class="tex-math">b=-1</span>，令 <span class="tex-math">u=\ln x</span>，积分化为 <span class="tex-math">\int_{\ln2}^\infty u^c\,\,\mathrm{d}u</span>，当且仅当 <span class="tex-math">c&lt;-1</span> 收敛。 因此全部参数为 <span class="tex-math tex-display">\boxed{\{a&lt;0\}\ \cup\ \{a=0,\ b&lt;-1\}\ \cup\ \{a=0,\ b=-1,\ c&lt;-1\},}</span> 各集合中未限制的参数均可取任意实数。</p>
</dd>
</dl>
</div>

### 五、（10分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">x\in[1,+\infty)</span>，设 <span class="tex-math">n\in\mathbb N^*</span>。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>证明如下恒等式 <span class="tex-math tex-display">\begin{aligned}
\int_x^{+\infty}t^{-1}e^{x-t}\,\mathrm{d}t
&amp;=\frac1x-\frac1{x^2}+\frac{2!}{x^3}-\cdots+\frac{(-1)^{n-1}(n-1)!}{x^n}\\
&amp;\quad+(-1)^nn!\int_x^{+\infty}\frac{e^{x-t}}{t^{n+1}}\,\mathrm{d}t.
\end{aligned}</span></p>
<p><strong>【解答】</strong> 利用分部积分以及归纳法或者递推得证（4分）。</p>
<p>具体地，固定 <span class="tex-math">x\ge1</span>，令 <span class="tex-math">I_k=\int_x^\infty e^{x-t}t^{-k}\,\,\mathrm{d}t</span>。因 <span class="tex-math">0\le I_k\le x^{-k}</span>，各积分收敛。先在 <span class="tex-math">[x,R]</span> 分部积分，再令 <span class="tex-math">R\to\infty</span>，边界 <span class="tex-math">e^{x-R}R^{-k}\to0</span>，得 <span class="tex-math tex-display">I_k=x^{-k}-kI_{k+1}.</span> 由此式对 <span class="tex-math">n</span> 归纳可得 <span class="tex-math tex-display">I_1=\sum_{k=1}^{n}\frac{(-1)^{k-1}(k-1)!}{x^k}+(-1)^nn!I_{n+1}.</span> 将 <span class="tex-math">I_1,I_{n+1}</span> 的定义代回，正是题设恒等式。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>设 <span class="tex-math">u_{n-1}(x)=\dfrac{(-1)^{n-1}(n-1)!}{x^n}</span>。证明级数 <span class="tex-math">\sum_{m=0}^{\infty}u_m(x)</span> 不收敛。</p>
<p><strong>【解答】</strong> 由于 <span class="tex-math">\lim_{n\to\infty}|u_{n-1}(x)|=+\infty</span>，则级数发散（2分）。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>当 <span class="tex-math">x</span> 充分大时，请问能适当取部分和 <span class="tex-math">S_n(x)=\sum_{m=0}^nu_m(x)</span> 来近似 <span class="tex-math">\int_x^{+\infty}t^{-1}e^{x-t}\,\mathrm{d}t</span> 吗？说明理由。</p>
<p><strong>【解答】</strong> 分析合理即可得4分。记 <span class="tex-math">f(x)=\int_x^{\infty}t^{-1}e^{x-t}\,\mathrm{d}t</span>。那么当 <span class="tex-math">x\ge2n</span> 时，我们有 <span class="tex-math tex-display">\begin{aligned}
|f(x)-S_n(x)|&amp;=(n+1)!\int_x^{\infty}\frac{e^{x-t}\,\mathrm{d}t}{t^{n+2}}\\
&amp;\le(n+1)!\int_x^{\infty}\frac{\mathrm dt}{t^{n+2}}=\frac{n!}{x^{n+1}}\le\frac1{2^{n+1}n^2}.
\end{aligned}</span> 所以当 <span class="tex-math">x\gg1</span> 时，取 <span class="tex-math">n=[x/2]</span>，那么 <span class="tex-math">S_n(x)</span> 可以很好地近似 <span class="tex-math">f(x)</span>。</p>
</dd>
</dl>
<h3 class="unnumbered" id="六star8分">六<span class="tex-math">^\star</span>、（8分）</h3>
<p>设 <span class="tex-math">\mathbb R</span> 上的函数 <span class="tex-math">f</span> 有任意阶导数，并且对于任意 <span class="tex-math">k\in\mathbb N</span>，存在 <span class="tex-math">C_k&gt;0</span> 使得 <span class="tex-math tex-display">\sup_{x\in\mathbb R}\bigl(|x|^k|f(x)|+|f^{(k)}(x)|\bigr)\le C_k.</span> 证明：对于任意 <span class="tex-math">k,\ell\in\mathbb N</span>，存在 <span class="tex-math">C_{k,\ell}&gt;0</span> 使得 <span class="tex-math tex-display">\sup_{x\in\mathbb R}|x|^k|f^{(\ell)}(x)|\le C_{k,\ell}.</span></p>
<p><strong>【解答】</strong> 观察到，可以约化为证明：对于任意 <span class="tex-math">k\in\mathbb N^*</span>，存在 <span class="tex-math">D_k&gt;0</span>，对于任意绝对值大于2的数 <span class="tex-math">x\in\mathbb R</span>，成立 <span class="tex-math tex-display">|x|^k|f'(x)|\le D_k.\qquad(\star)\tag{1}</span> (4分) 任给 <span class="tex-math">\epsilon&gt;0</span>，由 Taylor 定理，存在 <span class="tex-math">\theta\in(0,1)</span>，使得 <span class="tex-math tex-display">f(x+\epsilon)-f(x)=f'(x)\epsilon+\frac12 f''(x+\theta\epsilon)\epsilon^2.</span> 于是，我们有 <span class="tex-math tex-display">|f'(x)|\le\frac{|f(x+\epsilon)|+|f(x)|}\epsilon+\frac12|f''(x+\theta\epsilon)|\epsilon.</span> 将 <span class="tex-math">\epsilon=1/|x|^k</span> 代入上式，并利用已知条件，得到 <span class="tex-math tex-display">\begin{aligned}
|f'(x)|&amp;\le\frac{C_2}2|x|^{-k}+|x|^{-k}\cdot|x|^{2k}\bigl(|f(x)|+|f(x+|x|^{-k})|\bigr)\\
&amp;\le\frac{C_2}2|x|^{-k}+C_{2k}|x|^{-k}\\
&amp;\quad+|x|^{-k}\cdot\bigl(2|x+|x|^{-k}|\bigr)^{2k}|f(x+|x|^{-k})|\\
&amp;\le\bigl(C_2/2+(2^{2k}+1)C_{2k}\bigr)|x|^{-k}.
\end{aligned}</span> 取 <span class="tex-math">D_k=C_2/2+(2^{2k}+1)C_{2k}</span>，即证(<span class="tex-math">\star</span>)。（4分）</p>
<h3 class="unnumbered" id="七star14分">七<span class="tex-math">^\star</span>、（14分）</h3>
<p>设 <span class="tex-math">u,v</span> 为 <span class="tex-math">\mathbb R</span> 上的有界函数，并且它们都只有有限个间断点，再设 <span class="tex-math">u,v</span> 其中之一在一个有限区间外恒为零，定义 <span class="tex-math">u</span> 与 <span class="tex-math">v</span> 的卷积为 <span class="tex-math tex-display">u*v(x)=\int_{-\infty}^{\infty}u(x-y)v(y)\,\mathrm{d}y.</span></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>证明：<span class="tex-math">u*v</span> 在 <span class="tex-math">\mathbb R</span> 上一致连续。</p>
<p><strong>【解答】</strong> 一共6分，可以分三个步骤证明。</p>
<p>(a1) 由于 <span class="tex-math">u*v=v*u</span>，所以可不妨设 <span class="tex-math">u</span> 在一个有限区间外等于零，设 <span class="tex-math">M=\sup_{x\in\mathbb R}(|v|+1)</span>。（2分）</p>
<p>(a2) 设 <span class="tex-math">u</span> 连续，那么 <span class="tex-math">u</span> 在 <span class="tex-math">\mathbb R</span> 上一致连续。由之以及 <span class="tex-math">v</span> 有界，可以证明 <span class="tex-math">u*v</span> 一致连续。事实上，任取 <span class="tex-math">x,y</span>，我们有 <span class="tex-math tex-display">\begin{aligned}
|u*v(x)-u*v(y)|&amp;=\left|\int\bigl(u(x-t)-u(y-t)\bigr)v(t)\,\mathrm{d}t\right|\\
&amp;\le M\int|u(x-t)-u(y-t)|\,\mathrm{d}t.
\end{aligned}</span> 再由 <span class="tex-math">u</span> 一致连续并且在一个有限区间外为零，即证 <span class="tex-math">u*v</span> 一致连续。</p>
<p>(a3) 任取 <span class="tex-math">\epsilon&gt;0</span>，设 <span class="tex-math">M=\sup_{x\in\mathbb R}(|v|+1)</span>。模仿习题6.5.2的证明，可以取得 <span class="tex-math">\tilde u\in C_0^0(\mathbb R)</span>： <span class="tex-math tex-display">\int|u-\tilde u|&lt;\frac\epsilon{4M}.</span> 再由三角不等式，得到 <span class="tex-math tex-display">\begin{aligned}
|u*v(x)-u*v(y)|
&amp;\le|(u-\tilde u)*v(x)|+|\tilde u*v(x)-\tilde u*v(y)|\\
&amp;\quad+|(\tilde u-u)*v(y)|\\
&amp;\le2M\int_{-\infty}^{\infty}|u-\tilde u|+|\tilde u*v(x)-\tilde u*v(y)|.
\end{aligned}</span> 再由(a1)以及上面的不等式即证 <span class="tex-math">u*v</span> 一致连续。（2分）</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>设 <span class="tex-math">a&gt;0</span>，如下定义 <span class="tex-math">\mathbb R</span> 上的函数 <span class="tex-math">H_a(x)</span>：当 <span class="tex-math">0&lt;x&lt;a</span> 时 <span class="tex-math">H_a(x)=1/a</span>，在其他地方 <span class="tex-math">H_a(x)</span> 恒为0。设 <span class="tex-math">k</span> 为大于1的整数，设 <span class="tex-math">a_0\ge a_1\ge\cdots\ge a_k</span> 为正数。证明： <span class="tex-math tex-display">u_k(x):=H_{a_0}*H_{a_1}*\cdots*H_{a_k}(x)</span> 具有 <span class="tex-math">(k-1)</span> 阶连续导数，并且任给 <span class="tex-math">1\le j\le k-1</span>，成立估计 <span class="tex-math tex-display">\sup_{x\in\mathbb R}\left|u_k^{(j)}(x)\right|\le\frac{2^j}{a_0a_1\cdots a_j}.</span></p>
<p><strong>【解答】</strong> 一共8分，可以分如下四个步骤证明。</p>
<p>(b1) 设 <span class="tex-math">u\in C^0(\mathbb R)</span>，那么 <span class="tex-math tex-display">u*H_a(x)=a^{-1}\int_0^au(x-t)\,\mathrm{d}t=a^{-1}\int_{x-a}^xu(t)\,\mathrm{d}t</span> 属于 <span class="tex-math">C^1</span>，其导函数为 <span class="tex-math">(u(x)-u(x-a))/a</span>。因此若 <span class="tex-math">u\in C^k</span>，那么 <span class="tex-math">u*H_a\in C^{k+1}</span>。（2分）</p>
<p>(b2) 直接计算知道 <span class="tex-math">H_{a_0}*H_{a_1}(x)</span> 在区间 <span class="tex-math">[0,a_0+a_1]</span> 之外等于零，并且在 <span class="tex-math">[0,a_1]</span> 的斜率为 <span class="tex-math">1/(a_0a_1)</span>，在 <span class="tex-math">[a_1,a_0]</span> 为常数，在 <span class="tex-math">[a_0,a_0+a_1]</span> 线性单调下降到零。从而 <span class="tex-math">H_{a_0}*H_{a_1}</span> 连续且在一个有限区间之外等于零。由(b1)以及递推得到 <span class="tex-math tex-display">u_k(x):=H_{a_0}*\cdots*H_{a_{k-2}}*(H_{a_{k-1}}*H_{a_k})(x)\in C^{k-1}.</span> （2分）</p>
<p>(b3) 任给 <span class="tex-math">a&gt;0</span>，定义将函数映成函数的平移算子 <span class="tex-math">\tau_a</span> 为 <span class="tex-math">(\tau_au)(x)=u(x-a)</span>。那么由(b1)，如果 <span class="tex-math">u\in C^0(\mathbb R)</span>，那么 <span class="tex-math">(u*H_a)'=\frac{1-\tau_a}{a}(u)</span>，其中“1”表示恒等算子。于是我们得到当 <span class="tex-math">j\le k-1</span> 时， <span class="tex-math tex-display">u_k^{(j)}=\left(\prod_{i=0}^{j-1}\frac{1-\tau_{a_i}}{a_i}\right)(H_{a_j}*\cdots*H_{a_k}).</span> 上式中的乘积符号 <span class="tex-math">\prod</span> 表示算子们 <span class="tex-math">\frac{1-\tau_{a_i}}{a_i}</span> 的复合，由于 <span class="tex-math">\tau_a\tau_b=\tau_b\tau_a</span>，我们不必在意它们的先后次序。（2分）</p>
<p>(b4) 设 <span class="tex-math">u,v</span> 满足(a)的条件，并且 <span class="tex-math">u,v</span> 都在一个有限区间外等于零，<span class="tex-math">w\in C^0(\mathbb R)</span>，那么成立 <span class="tex-math">(u*v)*w=u*(v*w)</span>。令 <span class="tex-math">w=1</span> 得 <span class="tex-math tex-display">\int u*v=\int u\cdot\int v.</span> 由以上两式，我们得到 <span class="tex-math tex-display">\begin{aligned}
|u_k^{(j)}(x)|&amp;\le\frac{2^j}{a_0\cdots a_{j-1}}\sup|H_{a_j}*\cdots*H_{a_k}|\\
&amp;\le\frac{2^j}{a_0\cdots a_{j-1}a_j}\int H_{a_{j+1}}*\cdots*H_{a_k}
=\frac{2^j}{a_0\cdots a_j}.
\end{aligned}</span> （2分）</p>
</dd>
</dl>
</div>
