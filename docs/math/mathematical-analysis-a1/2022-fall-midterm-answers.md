---
title: "2022 年秋季学期数学分析 A1 期中试卷参考解答"
---

# 2022 年秋季学期数学分析 A1 期中试卷参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a1/2022-fall-midterm) / **答案** / [试题+答案](/math/mathematical-analysis-a1/2022-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/pdf/2022-fall-midterm-answers.pdf) · [⬇️ 下载 PDF（70 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a1/pdf/2022-fall-midterm-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/latex/2022-fall-midterm/2022-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/raw/2022-fall-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>沿 <span class="tex-math">x_n=2n\pi,\ y_n=2n\pi+\pi,\ z_n=2n\pi+\pi/2</span> 分别取极限，得 <span class="tex-math">b=c,\ -b=c,\ a=c</span>。故 <span class="tex-math">a=b=c=0</span>；反之这三个零值显然满足条件。</p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>对 <span class="tex-math">n\ge2</span> 有 <span class="tex-math">a_n\ge0</span>，又 <span class="tex-math">0\le a_2\le2a_1</span>，故 <span class="tex-math">a_1\ge0</span>。于是 <span class="tex-math">A=\inf_{n\ge1}a_n/n</span> 为有限非负数。固定正整数 <span class="tex-math">m</span>，定义 <span class="tex-math tex-display">C_m=\max\bigl(\{0\}\cup\{a_r:1\le r&lt;m\}\bigr).</span> 对 <span class="tex-math">n\ge m</span> 写成 <span class="tex-math">n=qm+r</span>，<span class="tex-math">0\le r&lt;m</span>。反复用次可加性：<span class="tex-math">r=0</span> 时 <span class="tex-math">a_n\le qa_m</span>；<span class="tex-math">r&gt;0</span> 时 <span class="tex-math">a_n\le qa_m+a_r</span>。故统一有 <span class="tex-math tex-display">A\le\frac{a_n}{n}\le\frac{qm}{n}\frac{a_m}{m}+\frac{C_m}{n}.</span> 令 <span class="tex-math">n\to\infty</span> 得 <span class="tex-math">\limsup a_n/n\le a_m/m</span>。再对 <span class="tex-math">m</span> 取下确界，并结合 <span class="tex-math">\liminf a_n/n\ge A</span>，得所求极限等于 <span class="tex-math">A</span>。</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>令 <span class="tex-math">g(x)=\sqrt{x}\ln x</span>。对 <span class="tex-math">x\ge1</span>， <span class="tex-math tex-display">g'(x)=\frac{\ln x+2}{2\sqrt{x}},\qquad
g''(x)=-\frac{\ln x}{4x^{3/2}}\le0.</span> 于是 <span class="tex-math">0&lt;g'(x)\le g'(1)=1</span>。由中值定理，<span class="tex-math">|g(x)-g(y)|\le|x-y|</span>，故 <span class="tex-math">g</span> 在 <span class="tex-math">[1,+\infty)</span> 上一致连续。</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>设 <span class="tex-math">L=\limsup_{x\to+\infty}f(x)\in\mathbb R</span>。由上极限定义，存在 <span class="tex-math">X&gt;a</span> 使 <span class="tex-math">\sup_{x\ge X}f(x)&lt;L+1</span>。连续函数 <span class="tex-math">f</span> 在 <span class="tex-math">[a,X]</span> 上有最大值 <span class="tex-math">K</span>。所以对所有 <span class="tex-math">x\ge a</span>，<span class="tex-math">f(x)\le\max(K,L+1)</span>，即有上界。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p><span class="tex-math">f(\mathbb Q)</span> 可数，且 <span class="tex-math">f(\mathbb R\setminus\mathbb Q)\subset\mathbb Q</span> 可数，故 <span class="tex-math">f(\mathbb R)</span> 可数。若 <span class="tex-math">f</span> 连续且不恒定，取 <span class="tex-math">u&lt;v</span> 使 <span class="tex-math">f(u)\ne f(v)</span>，介值定理说明 <span class="tex-math">f([u,v])</span> 包含非退化区间，因而不可数，矛盾。因此若连续就必须恒定。但同一常值在有理自变量处必须无理，在无理自变量处又必须有理，也矛盾。故 <span class="tex-math">f</span> 不可能在整个实轴连续。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>在接合点二阶可导首先要求连续，故 <span class="tex-math">c=f(x_0)</span>；再由一阶左右差商相等得 <span class="tex-math">b=f'(x_0)</span>。在这两条件下， <span class="tex-math tex-display">g'(x)=\begin{cases}f'(x),&amp;x\le x_0,\\2a(x-x_0)+b,&amp;x&gt;x_0.\end{cases}</span> 其在 <span class="tex-math">x_0</span> 的左差商极限为 <span class="tex-math">f''(x_0)</span>，右差商极限为 <span class="tex-math">2a</span>，故二阶可导当且仅当 <span class="tex-math">2a=f''(x_0)</span>。因此 <span class="tex-math tex-display">\boxed{a=\tfrac12 f''(x_0),\quad b=f'(x_0),\quad c=f(x_0)}.</span> 其他点的二阶可导性由题设和多项式性质直接保证；无须假设二阶导数连续。</p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>函数 <span class="tex-math">y=\cos(\beta\arcsin x)</span> 在零附近光滑且偶。令 <span class="tex-math">\theta=\arcsin x</span>，由链式法则， <span class="tex-math tex-display">y'=-\frac{\beta\sin(\beta\theta)}{\sqrt{1-x^2}},\qquad
y''=-\frac{\beta^2\cos(\beta\theta)}{1-x^2}
-\frac{\beta x\sin(\beta\theta)}{(1-x^2)^{3/2}}.</span> 故 <span class="tex-math">(1-x^2)y''-xy'+\beta^2y=0</span>。对该式求 <span class="tex-math">n</span> 阶导并令 <span class="tex-math">x=0</span>，由 Leibniz 公式，<span class="tex-math">x^2y''</span> 和 <span class="tex-math">xy'</span> 两项分别贡献 <span class="tex-math">n(n-1)y^{(n)}(0)</span> 和 <span class="tex-math">ny^{(n)}(0)</span>。因此 <span class="tex-math tex-display">y^{(n+2)}(0)=(n^2-\beta^2)y^{(n)}(0),\qquad n\ge0.</span> 由 <span class="tex-math">y(0)=1</span>、<span class="tex-math">y'(0)=0</span>，得奇阶导数均为零，且 <span class="tex-math">y^{(2k)}(0)=\prod_{j=0}^{k-1}(4j^2-\beta^2)</span>（<span class="tex-math">k\ge1</span>）。</p>
</dd>
<dt><span>八、</span></dt>
<dd>
<p>(1) 由 <span class="tex-math">0\le a&lt;b/2</span> 知 <span class="tex-math">b&gt;0</span>。令 <span class="tex-math">H(x)=f(x)+x-b</span>，则 <span class="tex-math">H</span> 连续，<span class="tex-math">H(a)=2a-b&lt;0</span>，<span class="tex-math">H(b)=b&gt;0</span>。由介值定理，存在 <span class="tex-math">\xi\in(a,b)</span> 使 <span class="tex-math">H(\xi)=0</span>，即 <span class="tex-math">f(\xi)=b-\xi</span>。</p>
<p>(2) 令 <span class="tex-math">h=f-x</span>，则 <span class="tex-math">h(a)=h(b)=0</span>。若 <span class="tex-math">f'\equiv1</span>，任取两个不同内点即可。否则 <span class="tex-math">h'</span> 既非处处非负，也非处处非正，因为任一情况都会由单调性及两端值相等推出 <span class="tex-math">h\equiv0</span>。故有 <span class="tex-math">u,v\in(a,b)</span> 使 <span class="tex-math">A=f'(u)&lt;1&lt;B=f'(v)</span>。取 <span class="tex-math tex-display">\max\{A,1/B\}&lt;p&lt;1.</span> 于是 <span class="tex-math">0&lt;p&lt;1&lt;1/p&lt;B</span> 且 <span class="tex-math">A&lt;p</span>。由导数的 Darboux 性质，在 <span class="tex-math">u,v</span> 之间分别有点 <span class="tex-math">\alpha,\beta</span> 使 <span class="tex-math">f'(\alpha)=p,\ f'(\beta)=1/p</span>。两导数值不同，故 <span class="tex-math">\alpha\ne\beta</span>，且乘积为 <span class="tex-math">1</span>。</p>
</dd>
<dt><span>九、</span></dt>
<dd>
<p>(1) 当 <span class="tex-math">n=0</span> 时，由 <span class="tex-math">f(0)=0</span> 及连续性即得结论。当 <span class="tex-math">n\ge1</span>，零点处的 <span class="tex-math">n</span> 阶 Taylor–Peano 公式给出 <span class="tex-math tex-display">f(x)=\sum_{k=0}^{n}\frac{f^{(k)}(0)}{k!}x^k+o(x^n)=o(x^n)\qquad(x\to0^+).</span> 所以对任意自然数 <span class="tex-math">n</span>，<span class="tex-math">\lim_{x\to0^+}f(x)/x^n=0</span>。</p>
<p>(2) 对 <span class="tex-math">0&lt;x&lt;1</span>，令 <span class="tex-math">g(x)=x^{-2C} f(x)^2</span>。有 <span class="tex-math tex-display">g'(x)=2x^{-2C-1}\bigl(x f(x)f'(x)-C f(x)^2\bigr)\le0 .</span> 取整数 <span class="tex-math">m&gt;C</span>，由（1）知 <span class="tex-math">f(x)=o(x^m)</span>，故 <span class="tex-math">g(0^+)=0</span>。非负且非增的 <span class="tex-math">g</span> 必恒为零，连续性再给出端点的结论。</p>
</dd>
</dl>
</div>
