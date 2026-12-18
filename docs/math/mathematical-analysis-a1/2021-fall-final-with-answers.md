---
title: "2021 年秋季学期数学分析 A1 期末试卷及参考解答"
---

# 2021 年秋季学期数学分析 A1 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a1/2021-fall-final) / [答案](/math/mathematical-analysis-a1/2021-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/pdf/2021-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（77 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a1/pdf/2021-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/latex/2021-fall-final/2021-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/raw/2021-fall-final.pdf)

</div>

### 一、（15分）

<div class="exam-body" v-pre>
<p>计算 <span class="tex-math">\displaystyle\int_0^{+\infty}\frac1{(1+x^2)(1+x^3)}\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 积分在零附近被界定，且被积函数在无穷远处为 <span class="tex-math">O(x^{-5})</span>，故收敛。令 <span class="tex-math">I</span> 为所求积分，作代换 <span class="tex-math">x=1/t</span>，得 <span class="tex-math tex-display">I=\int_0^\infty\frac{t^3}{(1+t^2)(1+t^3)}\,\mathrm dt.</span> 与原式相加，得 <span class="tex-math tex-display">2I=\int_0^\infty\frac{1+t^3}{(1+t^2)(1+t^3)}\,\mathrm dt
=\int_0^\infty\frac{\mathrm dt}{1+t^2}=\frac{\pi}{2}.</span> 故 <span class="tex-math">I=\pi/4</span>。</p>
</div>

### 二、（15分）

<div class="exam-body" v-pre>
<p>求由方程 <span class="tex-math">|\ln x|+|\ln y|=1</span> 所表示的平面曲线所围成的平面图形的面积。</p>
<p><strong>【解答】</strong> 对数要求 <span class="tex-math">x,y&gt;0</span>，围成区域由左端式不超过 <span class="tex-math">1</span> 给出。</p>
<p>对 <span class="tex-math">e^{-1}\le x\le1</span>，纵向范围是 <span class="tex-math">1/(ex)\le y\le ex</span>。对 <span class="tex-math">1\le x\le e</span>，纵向范围是 <span class="tex-math">x/e\le y\le e/x</span>。故面积为 <span class="tex-math tex-display">\begin{aligned}
&amp;\int_{1/e}^{1}\left(ex-\frac1{ex}\right)\,dx+
\int_1^e\left(\frac ex-\frac xe\right)\,dx\\
&amp;\qquad=\left(\frac e2-\frac{3}{2e}\right)+\left(\frac e2+\frac1{2e}\right)
=e-e^{-1}.
\end{aligned}</span></p>
</div>

### 三、（15分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f,g\in C^\infty(-1,1)</span>，而且满足 <span class="tex-math tex-display">|f^{(n)}(x)-g^{(n)}(x)|\le n!|x|,\quad\forall x\in(-1,1),\quad n=0,1,2,\ldots.</span> 证明：<span class="tex-math">f\equiv g</span>。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">h=f-g</span>。令 <span class="tex-math">x=0</span> 得 <span class="tex-math">h^{(k)}(0)=0</span>，<span class="tex-math">k=0,1,\ldots</span>。固定 <span class="tex-math">x\in(-1,1)\setminus\{0\}</span>，对任意整数 <span class="tex-math">n\ge1</span>，Taylor 公式给出介于 <span class="tex-math">0,x</span> 之间的 <span class="tex-math">\xi_n</span>，使 <span class="tex-math tex-display">h(x)=\frac{h^{(n)}(\xi_n)}{n!}x^n,\qquad
|h(x)|\le|\xi_n||x|^n\le|x|^{n+1}.</span> 令 <span class="tex-math">n\to\infty</span> 得 <span class="tex-math">h(x)=0</span>；零点处也成立。因此 <span class="tex-math">f\equiv g</span>。</p>
</div>

### 四、（15分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">a,b\ge1</span>。证明： <span class="tex-math tex-display">ab\le e^{a-1}+b\ln b.</span> 并讨论不等式中等号成立的条件。</p>
<p><strong>【解答】</strong> 置 <span class="tex-math">s=a-1-\ln b</span>，则 <span class="tex-math tex-display">e^{a-1}+b\ln b-ab=b(e^s-1-s)\ge0.</span> 最后一步由指数函数的凸性，或由 <span class="tex-math">e^s-1-s</span> 在 <span class="tex-math">s=0</span> 取得最小值 <span class="tex-math">0</span> 得到。故题设不等式成立。</p>
<p>等号条件：由指数函数的严格凸性，<span class="tex-math">e^s-1-s=0</span> 当且仅当 <span class="tex-math">s=0</span>。又 <span class="tex-math">b&gt;0</span>，所以原不等式取等号当且仅当 <span class="tex-math">a=1+\ln b</span>，即 <span class="tex-math">(a,b)=(1+\ln b,b)</span> 且 <span class="tex-math">b\ge1</span>。</p>
</div>

### 五、（10分）

<div class="exam-body" v-pre>
<p>举例说明存在 <span class="tex-math">f:[0,1]\to\mathbb R</span> 满足下列条件：</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p><span class="tex-math">f\in R[0,1]</span>；</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p><span class="tex-math">f\notin C[0,1]</span>；</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p><span class="tex-math">f</span> 在 <span class="tex-math">[0,1]</span> 区间存在原函数。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 定义 <span class="tex-math">F(0)=0</span>，在 <span class="tex-math">0&lt;x\le1</span> 时令 <span class="tex-math">F(x)=x^2\sin(1/x)</span>。取 <span class="tex-math">f(0)=0</span>，在 <span class="tex-math">0&lt;x\le1</span> 时令 <span class="tex-math">f(x)=2x\sin(1/x)-\cos(1/x)</span>。</p>
<p>(i) 此 <span class="tex-math">f</span> 有界，并在 <span class="tex-math">(0,1]</span> 连续；对任意 <span class="tex-math">\delta&gt;0</span>，它在 <span class="tex-math">[\delta,1]</span> 可积，而 <span class="tex-math">[0,\delta]</span> 上振幅乘区间长不超过 <span class="tex-math">2\delta\sup|f|</span>。由黎曼可积判据，<span class="tex-math">f\in R[0,1]</span>。</p>
<p>(ii) 沿 <span class="tex-math">x_n=(2\pi n)^{-1}</span>，有 <span class="tex-math">f(x_n)=-1</span>；沿 <span class="tex-math">y_n=((2n+1)\pi)^{-1}</span>，有 <span class="tex-math">f(y_n)=1</span>。两列都趋于 <span class="tex-math">0^+</span>，所以 <span class="tex-math">f</span> 在 <span class="tex-math">0</span> 处不连续，即 <span class="tex-math">f\notin C[0,1]</span>。</p>
<p>(iii) 在正点直接求导得 <span class="tex-math">F'=f</span>，其中 <span class="tex-math">x=1</span> 取左导数。在 <span class="tex-math">0</span> 处有 <span class="tex-math tex-display">F'_+(0)=\lim_{x\downarrow0}\frac{x^2\sin(1/x)}x=0=f(0).</span> 故该 <span class="tex-math">F</span> 是同一 <span class="tex-math">f</span> 在 <span class="tex-math">[0,1]</span> 上的原函数，三项同时满足。</p>
</div>

### 六、（10分）

<div class="exam-body" v-pre>
<p>假设 <span class="tex-math tex-display">\Gamma:=\left\{f\in C[0,1]:\ f(0)=0,\quad\int_0^1(f'(x))^2\,\mathrm{d}x\le1\right\}.</span> 计算 <span class="tex-math tex-display">\sup_{f(x)\in\Gamma}\int_0^1f^2(x)\,\mathrm{d}x.</span></p>
<p><strong>【解答】</strong> 按经典解释，<span class="tex-math">f</span> 在开区间可导且 <span class="tex-math">(f')^2</span> 黎曼可积（或更一般地，<span class="tex-math">f</span> 绝对连续且 <span class="tex-math">f'\in L^2</span>），答案为 <span class="tex-math">4/\pi^2</span>。经典解释下导数有界，中值定理保证 <span class="tex-math">f</span> 为 Lipschitz 函数，因而也属后一类。将 <span class="tex-math">f</span> 关于 <span class="tex-math">1</span> 偶反射到 <span class="tex-math">[0,2]</span> 得绝对连续函数 <span class="tex-math">g</span>，且 <span class="tex-math">g(0)=g(2)=0</span>。由两端零值的 Wirtinger 不等式， <span class="tex-math tex-display">2\int_0^1 f^2=\int_0^2g^2\le (2/\pi)^2\int_0^2(g')^2=(2/\pi)^2\,2\int_0^1(f')^2 .</span> 取 <span class="tex-math">f(x)=\tfrac{2\sqrt2}{\pi}\sin(\pi x/2)</span> 时导数平方积分等于 <span class="tex-math">1</span> 且取等号。</p>
<p>若只要求连续，并按几乎处处导数的 Lebesgue 积分解释约束，而不要求绝对连续，答案为 <span class="tex-math">+\infty</span>：取任意正常数乘以 Cantor 函数，零点值为零、几乎处处导数为零，但平方积分可任意大。</p>
</div>

### 七、（10分）

<div class="exam-body" v-pre>
<p>假设 <span class="tex-math">f\in C^2[0,1],\ f(0)=f(1)=0</span>，证明： <span class="tex-math tex-display">|f(x)|\le\frac14\int_0^1|f''(t)|\,\mathrm{d}t.</span></p>
<p><strong>【解答】</strong> 对 <span class="tex-math">x\in[0,1]</span>，置 <span class="tex-math tex-display">G(x,t)=\begin{cases}t(1-x),&amp;0\le t\le x,\\x(1-t),&amp;x\le t\le1.\end{cases}</span> 由分部积分及 <span class="tex-math">f(0)=f(1)=0</span>， <span class="tex-math tex-display">\begin{aligned}
-\int_0^1G(x,t)f''(t)\,\mathrm dt
&amp;=-(1-x)\bigl[xf'(x)-f(x)\bigr]
-x\bigl[-(1-x)f'(x)-f(x)\bigr]\\
&amp;=f(x).
\end{aligned}</span> 又 <span class="tex-math">0\le G(x,t)\le x(1-x)\le1/4</span>，所以 <span class="tex-math tex-display">|f(x)|\le\int_0^1G(x,t)|f''(t)|\,\mathrm dt
\le\frac14\int_0^1|f''(t)|\,\mathrm dt.</span></p>
</div>

### 八、（10分）

<div class="exam-body" v-pre>
<p>假设 <span class="tex-math">f\in C[0,1]</span>，<span class="tex-math">\displaystyle\lim_{x\to0^+}\frac{f(x)}x</span> 存在且有限，证明：对任意 <span class="tex-math">g\in C^1[0,1]</span>，有 <span class="tex-math tex-display">\lim_{n\to\infty}n\int_0^1g(x)f(x^n)\,\mathrm{d}x=g(1)\int_0^1\frac{f(x)}x\,\mathrm{d}x.</span></p>
<p><strong>【解答】</strong> 令 <span class="tex-math">h(t)=f(t)/t</span>（<span class="tex-math">t&gt;0</span>），并令 <span class="tex-math">h(0)=\lim_{t\downarrow0}f(t)/t</span>，则 <span class="tex-math">h</span> 在 <span class="tex-math">[0,1]</span> 连续有界。先在正下端点处作代换 <span class="tex-math">t=x^n</span>，再令下端点趋于 <span class="tex-math">0</span>，得到 <span class="tex-math tex-display">n\int_0^1g(x)f(x^n)\,\mathrm dx
=\int_0^1g(t^{1/n})h(t)t^{1/n}\,\mathrm dt.</span> 对任意 <span class="tex-math">0&lt;\delta&lt;1</span>，<span class="tex-math">t^{1/n}\to1</span> 在 <span class="tex-math">[\delta,1]</span> 一致成立，故该区间的被积函数一致趋于 <span class="tex-math">g(1)h(t)</span>。在 <span class="tex-math">[0,\delta]</span> 上，两个被积函数的积分差的绝对值不超过 <span class="tex-math">2\|g\|_\infty\|h\|_\infty\delta</span>。先令 <span class="tex-math">n\to\infty</span>，再令 <span class="tex-math">\delta\downarrow0</span>，即得极限 <span class="tex-math">g(1)\int_0^1 f(t)/t\,\mathrm dt</span>。</p>
</div>
