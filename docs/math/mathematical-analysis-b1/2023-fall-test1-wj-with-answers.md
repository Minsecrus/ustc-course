---
title: "2023 年秋季学期数学分析 B1 第一次单元测试试卷（吴健班）及参考解答"
---

# 2023 年秋季学期数学分析 B1 第一次单元测试试卷（吴健班）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2023-fall-test1-wj) / [答案](/math/mathematical-analysis-b1/2023-fall-test1-wj-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2023-fall-test1-wj-with-answers.pdf) · [⬇️ 下载 PDF（54 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2023-fall-test1-wj-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2023-fall-test1-wj/2023-fall-test1-wj.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2023-fall-test1-wj.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（20 分）数列 <span class="tex-math">\{x_n\}</span> 满足 <span class="tex-math">x_1=1</span>，<span class="tex-math">x_{n+1}=\sqrt{2x_n}</span>，求证：<span class="tex-math">\{x_n\}</span> 收敛，并计算 <span class="tex-math">\lim\limits_{n\to\infty}x_n</span>。</p>
<p><strong>【解答】</strong> <strong>收敛性：</strong>初值 <span class="tex-math">x_1=1\in(0,2)</span>；若 <span class="tex-math">0&lt;x_n&lt;2</span>，则 <span class="tex-math">0&lt;x_{n+1}=\sqrt{2x_n}&lt;2</span>。故归纳得到全部项有定义且在 <span class="tex-math">(0,2)</span> 内。又 <span class="tex-math">x_n^2&lt;2x_n=x_{n+1}^2</span>，由正性知 <span class="tex-math">x_n&lt;x_{n+1}</span>。因此数列递增且上有界，由单调有界定理收敛。</p>
<p><strong>求极限：</strong>设极限为 <span class="tex-math">L</span>。由 <span class="tex-math">1\le x_n&lt;2</span> 得 <span class="tex-math">1\le L\le2</span>。递推式取极限得 <span class="tex-math">L=\sqrt{2L}</span>，所以 <span class="tex-math">L(L-2)=0</span>。由 <span class="tex-math">L\ge1</span>，得 <span class="tex-math">\boxed{L=2}</span>。</p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（20 分）计算极限：<span class="tex-math">\displaystyle\lim_{x\to0}\frac{1}{\sin^3x}\left(\left(\frac{2+\cos x}{3}\right)^x-1\right)</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">u=(\cos x-1)/3</span>，则 <span class="tex-math">u\sim-x^2/6</span>，且 <span class="tex-math">1+u&gt;0</span>。于是 <span class="tex-math tex-display">x\ln(1+u)\sim xu\sim-\frac{x^3}{6}\to0,</span> 从而 <span class="tex-math tex-display">(1+u)^x-1=\mathrm{e}^{x\ln(1+u)}-1\sim-\frac{x^3}{6}.</span> 又 <span class="tex-math">\sin^3x\sim x^3</span>，故所求双侧极限为 <span class="tex-math">\boxed{-1/6}</span>。</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">f(x)=\dfrac{1+\tan x}{\sin x}-\dfrac{1}{\tan x}</span>，计算 <span class="tex-math">\lim\limits_{x\to0}f(x)</span>。</p>
<p><strong>【解答】</strong> 对充分接近零的非零 <span class="tex-math">x</span>，原式化为 <span class="tex-math tex-display">\sec x+\frac{1-\cos x}{\sin x}=\sec x+\tan(x/2).</span> 两侧趋近均给出 <span class="tex-math">1</span>，即 <span class="tex-math">\lim\limits_{x\to0}f(x)=1</span>。</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">f(x)</span> 在为一个（原文如此）<span class="tex-math">[a,b]</span> <span class="tex-math">(a&gt;0)</span> 上单调递增且恒取正值的连续函数，证明：<span class="tex-math">\exists\,\xi\in(a,b):a^2f(b)+b^2f(a)=2\xi^2f(\xi)</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">G(x)=2x^2f(x)</span>、<span class="tex-math">C=a^2f(b)+b^2f(a)</span>。由 <span class="tex-math">f(b)\ge f(a)&gt;0</span> 和 <span class="tex-math">b&gt;a&gt;0</span>， <span class="tex-math tex-display">C-G(a)=a^2(f(b)-f(a))+(b^2-a^2)f(a)&gt;0,</span> <span class="tex-math tex-display">G(b)-C=(b^2-a^2)f(b)+b^2(f(b)-f(a))&gt;0.</span> <span class="tex-math">G</span> 连续，故由介值定理存在 <span class="tex-math">\xi\in(a,b)</span>，使 <span class="tex-math">\boxed{2\xi^2f(\xi)=a^2f(b)+b^2f(a)}</span>。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">x=1</span> 处可导，且 <span class="tex-math">\displaystyle\lim_{x\to0}\frac{f(\mathrm{e}^{x^2})-3f(1+\sin^2x)}{x^2}=2</span>。求 <span class="tex-math">f'(1)</span>。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">A=f(1)</span>、<span class="tex-math">B=f'(1)</span>。可导性给出 <span class="tex-math">f(1+h)=A+Bh+o(h)</span>。由于 <span class="tex-math">\mathrm{e}^{x^2}-1=x^2+o(x^2)</span>、<span class="tex-math">\sin^2x=x^2+o(x^2)</span>， <span class="tex-math tex-display">\frac{f(\mathrm{e}^{x^2})-3f(1+\sin^2x)}{x^2}
=-\frac{2A}{x^2}-2B+o(1).</span> 极限有限迫使 <span class="tex-math">A=0</span>；随后极限等于 <span class="tex-math">-2B=2</span>，故 <span class="tex-math">\boxed{f'(1)=-1}</span>。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">a,b</span> 满足 <span class="tex-math">\mathrm{e}&lt;a&lt;b&lt;\mathrm{e}^2</span>。求证：<span class="tex-math">\ln^2b-\ln^2a&gt;\dfrac{4}{\mathrm{e}^2}(b-a)</span>。</p>
<p><strong>【解答】</strong> 对 <span class="tex-math">g(x)=\ln^2x</span> 用中值定理，存在 <span class="tex-math">c\in(a,b)</span>，使 <span class="tex-math tex-display">\ln^2b-\ln^2a=\frac{2\ln c}{c}(b-a).</span> 函数 <span class="tex-math">h(x)=\ln x/x</span> 在 <span class="tex-math">x&gt;\mathrm{e}</span> 时有 <span class="tex-math">h'(x)=(1-\ln x)/x^2&lt;0</span>。由 <span class="tex-math">\mathrm{e}&lt;c&lt;\mathrm{e}^2</span>， <span class="tex-math">2h(c)&gt;2h(\mathrm{e}^2)=4/\mathrm{e}^2</span>。因 <span class="tex-math">b-a&gt;0</span>，得所求严格不等式。</p>
</dd>
</dl>
</div>
