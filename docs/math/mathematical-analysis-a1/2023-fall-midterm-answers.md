---
title: "2023 年秋季学期数学分析 A1 期中试卷参考解答"
---

# 2023 年秋季学期数学分析 A1 期中试卷参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a1/2023-fall-midterm) / **答案** / [试题+答案](/math/mathematical-analysis-a1/2023-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/pdf/2023-fall-midterm-answers.pdf) · [⬇️ 下载 PDF（68 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a1/pdf/2023-fall-midterm-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/latex/2023-fall-midterm/2023-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/raw/2023-fall-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>令 <span class="tex-math">u(x)=x+f(x)/x</span>。按实数幂的正底数定义，由题设取对数得 <span class="tex-math tex-display">\frac{\ln(1+u(x))}{x}\to2.</span> 所以 <span class="tex-math">\ln(1+u(x))\to0</span>，进而 <span class="tex-math">u(x)\to0</span>；再由 <span class="tex-math">\ln(1+u)\sim u</span> 得 <span class="tex-math">u(x)/x\to2</span>。因此 <span class="tex-math tex-display">f(x)=x(u(x)-x)=x^2+o(x^2).</span> 由连续性 <span class="tex-math">f(0)=0</span>，由导数定义 <span class="tex-math">f'(0)=\lim f(x)/x=0</span>。与二阶 Taylor 展开 <span class="tex-math">f(x)=\tfrac12f''(0)x^2+o(x^2)</span> 比较，得 <span class="tex-math tex-display">\boxed{f(0)=0,\quad f'(0)=0,\quad f''(0)=2}.</span></p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>因 <span class="tex-math">f</span> 在 <span class="tex-math">1</span> 可导，先令 <span class="tex-math">x\to0</span> 得 <span class="tex-math">-2f(1)=0</span>，故 <span class="tex-math">f(1)=0</span>。记 <span class="tex-math">p=f'(1)</span>，则 <span class="tex-math tex-display">f(1+\sin x)=p\sin x+o(x),\qquad f(1-\sin x)=-p\sin x+o(x).</span> 代入并除以 <span class="tex-math">x\ne0</span>，由 <span class="tex-math">\sin x/x\to1</span> 得 <span class="tex-math">4p=8</span>。所以切线为 <span class="tex-math">\boxed{y=2(x-1)}</span>。</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>写 <span class="tex-math">t=1-x\ge0</span>，利用 <span class="tex-math">\arccos(1-t)=2\arcsin\sqrt{t/2}=\sqrt t\,A(t)</span>，其中 <span class="tex-math">A(t)</span> 在零点附近为实解析函数（由 <span class="tex-math">\arcsin s</span> 在零点的奇次幂级数得到）。则 <span class="tex-math tex-display">y(1-t)=(-1)^n t^n(4-t)^n(\pi/2-\sqrt t\,A(t))^2
=(-1)^n t^n\bigl(B(t)+\sqrt t\,C(t)\bigr)</span> 其中 <span class="tex-math">B,C</span> 在零点附近解析，<span class="tex-math">B(0)=4^n\pi^2/4</span>。<span class="tex-math">t^{n+1/2}C(t)</span> 的前 <span class="tex-math">n</span> 阶右导数在零点都为零：由乘积求导，其第 <span class="tex-math">k</span> 阶在正半轴为 <span class="tex-math">O(t^{n+1/2-k})</span>，以差商逐阶延至 <span class="tex-math">0</span> 即得。因此左侧 <span class="tex-math">n</span> 阶导数为 <span class="tex-math tex-display">y^{(n)}(1)=n!\,4^{n-1}\pi^2.</span></p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>反设 <span class="tex-math">c_n=\cos(n+a)</span> 收敛于 <span class="tex-math">L</span>。由 <span class="tex-math">c_{n+2}+c_n=2c_{n+1}\cos1</span>，取极限得 <span class="tex-math">2L=2L\cos1</span>，故 <span class="tex-math">L=0</span>。再由 <span class="tex-math tex-display">c_{n+1}=c_n\cos1-\sin(n+a)\sin1</span> 和 <span class="tex-math">\sin1\ne0</span>，可知 <span class="tex-math">\sin(n+a)\to0</span>。这与 <span class="tex-math">c_n^2+\sin^2(n+a)=1</span> 矛盾，故数列发散。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>必要性：任给 <span class="tex-math">\varepsilon&gt;0</span>，一致连续性给出统一的 <span class="tex-math">\delta&gt;0</span>。若 <span class="tex-math">x_n-y_n\to0</span>，则充分大的 <span class="tex-math">n</span> 满足 <span class="tex-math">|x_n-y_n|&lt;\delta</span>，因而 <span class="tex-math">|f(x_n)-f(y_n)|&lt;\varepsilon</span>，即所需极限为零。</p>
<p>充分性：若不一致连续，则存在 <span class="tex-math">\varepsilon_0&gt;0</span>，对每个 <span class="tex-math">n</span> 可取 <span class="tex-math">x_n,y_n\in I</span>，使 <span class="tex-math tex-display">|x_n-y_n|&lt;1/n,\qquad |f(x_n)-f(y_n)|\ge\varepsilon_0.</span> 这与题设点列条件矛盾，故 <span class="tex-math">f</span> 一致连续。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>因 <span class="tex-math">F(0)=f(0)</span>，对 <span class="tex-math">x\ne0</span>， <span class="tex-math tex-display">\frac{F(x)-F(0)}x=\frac{f(x)-f(0)}x+f(x)\frac{|\sin x|}{x}.</span> <span class="tex-math">f</span> 在零点可导故连续，且 <span class="tex-math">|\sin x|/x</span> 的左右极限分别为 <span class="tex-math">-1</span>、<span class="tex-math">1</span>。因此 <span class="tex-math">F'_-(0)=f'(0)-f(0)</span>，<span class="tex-math">F'_+(0)=f'(0)+f(0)</span>。两者相等当且仅当 <span class="tex-math">\boxed{f(0)=0}</span>；此时 <span class="tex-math">F'(0)=f'(0)</span>。</p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>(1) 反设无界，取 <span class="tex-math">x_n\in[a,b]</span> 使 <span class="tex-math">|f(x_n)|&gt;n</span>。由闭区间列紧性，存在子列 <span class="tex-math">x_{n_k}\to x_0\in[a,b]</span>。因 <span class="tex-math">f(x_0)</span> 有限，当 <span class="tex-math">n_k&gt;|f(x_0)|</span> 时必有 <span class="tex-math">x_{n_k}\ne x_0</span>。题设的有限极限（端点取相应单侧）便给出 <span class="tex-math tex-display">f(x_{n_k})\to\lim_{x\to x_0}f(x)\in\mathbb R,</span> 与 <span class="tex-math">|f(x_{n_k})|&gt;n_k\to\infty</span> 矛盾。因此 <span class="tex-math">f</span> 有界。</p>
<p>(2) 令 <span class="tex-math">M=\sup_{[a,b]}f</span>，由上一问它有限。取 <span class="tex-math">x_n</span> 使 <span class="tex-math">M-1/n&lt;f(x_n)\le M</span>，再取子列 <span class="tex-math">x_{n_k}\to x_0\in[a,b]</span>。若无穷多项等于 <span class="tex-math">x_0</span>，沿这些项即得 <span class="tex-math">f(x_0)=M</span>。否则删去有限项后均不等于 <span class="tex-math">x_0</span>，由题设 <span class="tex-math tex-display">M=\lim_k f(x_{n_k})=\lim_{x\to x_0}f(x)\le f(x_0)\le M.</span> 故仍有 <span class="tex-math">f(x_0)=M</span>，最大值取得。</p>
</dd>
<dt><span>八、</span></dt>
<dd>
<p>若这样的 <span class="tex-math">f</span> 存在，则 <span class="tex-math">f'=f\circ f&gt;0</span>，故 <span class="tex-math">f</span> 严格递增。令 <span class="tex-math">c=f(0)&gt;0</span>。由于 <span class="tex-math">f(x)&gt;0</span>，有 <span class="tex-math">f'(x)=f(f(x))&gt;c</span>。对于 <span class="tex-math">x&lt;0</span>，由中值定理，<span class="tex-math">f(x)-f(0)=xf'(\xi)&lt;cx</span>，其中 <span class="tex-math">\xi\in(x,0)</span>。取 <span class="tex-math">x&lt;-1</span> 得 <span class="tex-math">f(x)&lt;0</span>，矛盾。故不存在。</p>
</dd>
<dt><span>九、</span></dt>
<dd>
<p>令 <span class="tex-math">m=\min_{[-1,1]}f''</span>、<span class="tex-math">M=\max_{[-1,1]}f''</span>。由 <span class="tex-math">f(0)=0</span> 及 Taylor 公式，对 <span class="tex-math">x\in[-1,1]</span>， <span class="tex-math tex-display">\frac m2x^2\le f(x)-xf'(0)\le\frac M2x^2.</span> 积分消去奇函数 <span class="tex-math">xf'(0)</span>，得到 <span class="tex-math">m\le3\int_{-1}^1f(x)\,\mathrm dx\le M</span>，由 <span class="tex-math">f''</span> 连续，存在 <span class="tex-math">\xi\in[-1,1]</span> 使 <span class="tex-math">f''(\xi)=3\int_{-1}^1 f(x)\,\mathrm dx</span>。再对 <span class="tex-math">G(x)=\int_{-1}^xf(t)\,\mathrm dt</span> 在 <span class="tex-math">[-1,1]</span> 应用中值定理，存在 <span class="tex-math">\eta\in(-1,1)</span> 使 <span class="tex-math">2f(\eta)=G(1)-G(-1)=\int_{-1}^1f(x)\,\mathrm dx</span>。所以 <span class="tex-math">f''(\xi)=6f(\eta)</span>。</p>
</dd>
</dl>
</div>
