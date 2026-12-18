---
title: "2018 年秋季学期数学分析 A1 期末试卷及参考解答"
---

# 2018 年秋季学期数学分析 A1 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a1/2018-fall-final) / [答案](/math/mathematical-analysis-a1/2018-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/pdf/2018-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（123 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a1/pdf/2018-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/latex/2018-fall-final/2018-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/raw/2018-fall-final.pdf)

</div>

### 一、（每小题8分）叙述和计算题（给出必要的计算步骤）。

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>叙述带积分余项的 Taylor 展开公式。</p>
<p><strong>【解答】</strong> 设函数 <span class="tex-math">f(x)\in C^{n+1}((a,b))</span>，则对固定的 <span class="tex-math">x_0\in(a,b)</span>，有 （1.5分） <span class="tex-math tex-display">f(x)=f(x_0)+f'(x_0)(x-x_0)+\cdots+\frac1{n!}f^{(n)}(x_0)(x-x_0)^n+R_n(x),\tag*{（2.5分）}</span> 其中 <span class="tex-math tex-display">R_n(x)=\frac1{n!}
\underbrace{\int_{x_0}^{x}}_{\color{#c00}1.5\text{分}}\,
\underbrace{\vphantom{\int_{x_0}^{x}}(x-t)^n}_{\color{#c00}\substack{1.5\text{分}\\[2pt]\mathclap{\text{写成 }x_0-t\text{、}t-x\text{、}t-x_0}}}\,
\underbrace{\vphantom{\int_{x_0}^{x}}f^{(n+1)}(t)}_{\color{#c00}1.5\text{分}}\,\mathrm{d}t,\qquad x\in(a,b).\tag*{（4分）}</span></p>
<p>注：由 wiki，将条件加强至 <span class="tex-math">f(x)\in C^n((a,b))</span> 且 <span class="tex-math">f^{(n+1)}(x)\in R[a,b]</span> 也正确。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求极限 <span class="tex-math">\displaystyle\lim_{x\to+\infty}\left(x\sin\frac1x\right)^{x^2}</span>。</p>
<p><strong>【解答】</strong> 评分：（算错至少<span class="tex-math">-3</span>）。 <span class="tex-math tex-display">\begin{aligned}
\text{原式}&amp;=\lim_{x\to+\infty}\exp\left\{x^2\ln\left(x\sin\frac1x\right)\right\}\\
&amp;=\lim_{x\to+\infty}\exp\left\{x^2\ln\left(x\left(\frac1x-\frac1{6x^3}+o\left(\frac1{x^3}\right)\right)\right)\right\}\\
&amp;=\lim_{x\to+\infty}\exp\left\{x^2\ln\left(1-\frac1{6x^2}+o\left(\frac1{x^3}\right)\right)\right\}\\
&amp;=\lim_{x\to+\infty}\exp\left(-\frac16\right)=e^{-1/6}.
\end{aligned}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求极限 <span class="tex-math">\displaystyle\lim_{n\to+\infty}\sum_{k=1}^n\frac{n+\sin n}{n^2+k^2}</span>。</p>
<p><strong>【解答】</strong> 评分：（算错至少<span class="tex-math">-3</span>）。 <span class="tex-math tex-display">\begin{aligned}
\text{原式}&amp;=\lim_{n\to+\infty}\frac1n\sum_{k=1}^n\frac{1+\frac{\sin n}n}{1+(\frac kn)^2}\\
&amp;=\lim_{n\to+\infty}\left(1+\frac{\sin n}n\right)\left(\frac1n\sum_{k=1}^n\frac1{1+(\frac kn)^2}\right)\\
&amp;=\int_0^1\frac1{1+x^2}\,\mathrm{d}x=\left.\arctan x\right|_0^1=\arctan1=\frac\pi4.
\end{aligned}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>计算无穷积分 <span class="tex-math">\displaystyle\int_2^{+\infty}\frac{x\ln x}{(x^2-1)^2}\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 评分：（算错至少扣3分）。 <span class="tex-math tex-display">\begin{aligned}
\text{原式}&amp;=\frac12\int_2^{+\infty}\frac{\ln x}{(x^2-1)^2}\mathrm d(x^2-1)
=-\frac12\int_2^{+\infty}\ln x\,\mathrm d\left(\frac1{x^2-1}\right)\\
&amp;=-\frac12\left(\left.\ln x\frac1{x^2-1}\right|_2^{+\infty}-\int_2^{+\infty}\frac1{x^2-1}\frac1x\,\mathrm{d}x\right)\\
&amp;=\frac16\ln2+\frac12\int_2^{+\infty}\left(\frac1{2(x-1)}+\frac1{2(x+1)}-\frac1x\right)\,\mathrm{d}x\\
&amp;=\frac16\ln2+\frac12\left.\ln\frac{\sqrt{x^2-1}}x\right|_2^{+\infty}\\
&amp;=\frac16\ln2+\frac12\left(0-\ln\frac{\sqrt3}2\right)
=\frac16\ln2-\frac12\ln\frac{\sqrt3}2
=\frac23\ln2-\frac14\ln3.
\end{aligned}</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>求方程 <span class="tex-math">\displaystyle\begin{cases}x=\dfrac{c^2}a\cos^3t,\\y=\dfrac{c^2}b\sin^3t\end{cases}</span>（<span class="tex-math">a&gt;b&gt;0,c^2=a^2-b^2,0\le t\le2\pi</span>）所表示曲线的弧长。</p>
<p><strong>【解答】</strong> （微分几何入门） <span class="tex-math tex-display">\mathrm dx=-3\frac{c^2}a\cos^2t\sin t\,\mathrm{d}t,\qquad\mathrm dy=3\frac{c^2}b\sin^2t\cos t\,\mathrm{d}t.</span> 两行各标1分。 以下在第一象限 <span class="tex-math">0\le t\le\pi/2</span> 计算： <span class="tex-math tex-display">\mathrm ds=\sqrt{(\mathrm dx)^2+(\mathrm dy)^2}=3c^2\sin t\cos t\sqrt{\frac{\sin^2t}{b^2}+\frac{\cos^2t}{a^2}}\,\mathrm{d}t.</span> 此两步各标1分。</p>
<p><span class="tex-math">1/4</span>弧长：<span class="tex-math">l=\int_0^{\pi/2}\mathrm ds(t)</span>（对称性，半分）。 <span class="tex-math tex-display">\begin{aligned}
l&amp;=\int_0^{\pi/2}3c^2\sin t\cos t\sqrt{\frac{\sin^2t}{b^2}+\frac{\cos^2t}{a^2}}\,\mathrm{d}t\qquad\text{（1分）}\\
&amp;\overset{u=\sin^2t}=\frac32c^2\int_0^1\sqrt{\frac u{b^2}+\frac{1-u}{a^2}}\,\mathrm{d}u\qquad\text{（1分）}\\
&amp;=\frac{\frac32c^2}{\frac1{b^2}-\frac1{a^2}}\int_0^1\sqrt{\left(\frac1{b^2}-\frac1{a^2}\right)u+\frac1{a^2}}\,
\mathrm d\left[\left(\frac1{b^2}-\frac1{a^2}\right)u+\frac1{a^2}\right]\\
&amp;=\frac{3c^2}{2(b^{-2}-a^{-2})}\int_{1/a^2}^{1/b^2}\sqrt t\,\mathrm{d}t
=\left.\frac{c^2}{b^{-2}-a^{-2}}t^{3/2}\right|_{1/a^2}^{1/b^2}\\
&amp;=\frac{c^2}{b^{-2}-a^{-2}}\left(\frac1{b^3}-\frac1{a^3}\right)
=\frac{c^2(a^3-b^3)}{ab(a^2-b^2)}=\frac{a^3-b^3}{ab}.
\end{aligned}</span> 故总弧长 <span class="tex-math">\gamma=4(a^3-b^3)/(ab)</span>（1分）。</p>
</dd>
</dl>
</div>

### 二、（10分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">[0,1]\cap\mathbb Q=\{r_1,r_2,\ldots,r_n,\ldots\}</span>，其中 <span class="tex-math">\mathbb Q</span> 表示有理数集，<span class="tex-math">f_n(x)=\chi_{\{r_1,r_2,\ldots,r_n\}}(x)</span>，其中 <span class="tex-math">\displaystyle\chi_A(x)=\begin{cases}1,&amp;x\in A,\\0,&amp;x\notin A,\end{cases}</span> 问下式是否成立（需说明理由）： <span class="tex-math tex-display">\lim_{n\to+\infty}\int_0^1 f_n(x)\,\mathrm{d}x=\int_0^1\lim_{n\to+\infty}f_n(x)\,\mathrm{d}x\ ?</span> （注：此处的积分是普通的黎曼积分。）</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">x\in[0,1]</span>，<span class="tex-math">\lim_{n\to+\infty}f_n(x)=\chi_{\mathbb Q}(x)</span> 为 Dirichlet 函数。（4分）</p>
<p><span class="tex-math">\chi_{\mathbb Q}(x)</span> 不可积。（3分）</p>
<p>故右边式子不存在，自然不成立。（4分）（原文如此）</p>
<p>注：写成立的至多4分（一般1–2分）（与前面的评分标准无关）；Dirichlet 写错扣0.5分（写成 D 函数也行啊……）；称左边式子不存在的，倒扣5分。</p>
</div>

### 三、（10分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\alpha,\beta\in\mathbb R</span>，其中 <span class="tex-math">\mathbb R</span> 表示实数集，<span class="tex-math">\displaystyle f(x)=\begin{cases}x^\alpha\sin\dfrac1{x^\beta},&amp;x\in(0,1],\\0,&amp;x=0.\end{cases}</span></p>
<p><strong>【解答】</strong> 分值：(1) 7分；(2) 3分。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>问当且仅当 <span class="tex-math">\alpha,\beta</span> 取何值时，<span class="tex-math">f(x)</span> 在区间 <span class="tex-math">[0,1]</span> 上黎曼可积（需说明理由）？（注：此处的黎曼可积是普通的黎曼可积，不包含广义黎曼可积。）</p>
<p><strong>【解答】</strong> <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 上 Riemann 可积 <span class="tex-math">\Longleftrightarrow</span> <span class="tex-math">f(x)</span> 有界且 <span class="tex-math">f(x)</span> 的不连续点集为零测集（3分）。</p>
<p>而 <span class="tex-math">f(x)</span> 在 <span class="tex-math">(0,1]</span> 上连续（1分），故 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 上 Riemann 可积 <span class="tex-math">\Longleftrightarrow f(x)</span> 有界。</p>
<p>当 <span class="tex-math">\alpha\ge0</span> 时，<span class="tex-math">\forall x\in[0,1]</span>，<span class="tex-math">|f(x)|\le1</span>，有界（1分）；</p>
<p>当 <span class="tex-math">\alpha&lt;0</span> 时：<span class="tex-math">\beta\ge0</span> 时，<span class="tex-math">f(x)</span> 无界（1分）；<span class="tex-math">\beta&lt;0</span> 时，<span class="tex-math">\alpha-\beta\ge0</span> 有界，<span class="tex-math">\alpha-\beta&lt;0</span> 无界（1分）。</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">\beta</span> / <span class="tex-math">\alpha</span></th>
<th style="text-align: center;"><span class="tex-math">&gt;0</span>: </th>
<th style="text-align: center;"><span class="tex-math">=0</span>: </th>
<th colspan="2" style="text-align: center;"><span class="tex-math">&lt;0</span>: </th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">&gt;0</span>: </td>
<td style="text-align: center;">有界 <span><span class="tex-math">\checkmark</span></span></td>
<td style="text-align: center;">有界</td>
<td colspan="2" style="text-align: center;">无界</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">=0</span>: </td>
<td style="text-align: center;">有界 <span><span class="tex-math">\checkmark</span></span></td>
<td style="text-align: center;">有界 <span><span class="tex-math">\times</span></span></td>
<td colspan="2" style="text-align: center;">无界 <span><span class="tex-math">\times</span></span></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">&lt;0</span>: <sup><span class="tex-math">-\beta</span></sup></td>
<td style="text-align: center;">有界 <span><span class="tex-math">\checkmark</span></span></td>
<td style="text-align: center;">有界 <span><span class="tex-math">\checkmark</span></span></td>
<td style="text-align: center;"><table>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">\alpha-\beta\ge0</span></td>
</tr>
<tr>
<td style="text-align: center;">有界 <span><span class="tex-math">\checkmark</span></span></td>
</tr>
</tbody>
</table></td>
<td style="text-align: center;"><table>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">\alpha-\beta&lt;0</span></td>
</tr>
<tr>
<td style="text-align: center;">无界 <span><span class="tex-math">\times</span></span></td>
</tr>
</tbody>
</table></td>
</tr>
<tr>
<td colspan="3" style="text-align: center;"></td>
<td style="text-align: center;"><span class="tex-math">\alpha-\beta&gt;0</span></td>
<td style="text-align: center;"><span class="tex-math">\alpha-\beta\le0</span></td>
</tr>
</tbody>
</table>
</div>
<p>（表中红色 <span class="tex-math">\checkmark/\times</span> 为原卷批注。）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>问当且仅当 <span class="tex-math">\alpha,\beta</span> 取何值时，<span class="tex-math">f(x)</span> 在区间 <span class="tex-math">[0,1]</span> 上有原函数（需说明理由）？</p>
<p><strong>【解答】</strong> <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 上有原函数，则 <span class="tex-math">\exists F(x)</span> 在 <span class="tex-math">[0,1]</span> 上可导（1分），且 <span class="tex-math">F'(x)=f(x)</span>，故 <span class="tex-math">f(x)</span> 具有介值性。<span>（不满足：<span class="tex-math">\times</span>）</span></p>
<p>而若 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 上连续，则 <span class="tex-math">f</span> 必有原函数<span>（<span class="tex-math">\checkmark</span>）</span>（1分）。故上述 <span class="tex-math">\beta\le0</span> 的情况已全部被确定（1分）。</p>
<p>当 <span class="tex-math">\beta&gt;0,\ \alpha\le0</span> 时，令 <span class="tex-math tex-display">G(x)=\begin{cases}-\displaystyle\int_x^1f(t)\,\mathrm{d}t,&amp;0&lt;x\le1,\\[8pt]-\displaystyle\lim_{y\to0^+}\int_y^1f(t)\,\mathrm{d}t,&amp;x=0.\end{cases}</span> 只需说明：① <span class="tex-math">G(0)</span> 存在？② 当 <span class="tex-math">\beta&gt;0,\ \alpha\le0</span> 时，<span class="tex-math">G'_+(0)</span> 是否为 <span class="tex-math">0</span>，i.e. 是否有 <span class="tex-math tex-display">\begin{aligned}
&amp;\lim_{x\to0^+}\frac{G(x)-G(0)}x=0\\
\Longleftrightarrow{}&amp;\lim_{x\to0^+}-\frac1x\left(\lim_{y\to0^+}\int_y^1f(t)\,\mathrm{d}t-\int_x^1f(t)\,\mathrm{d}t\right)\\
={}&amp;\lim_{x\to0^+}\frac1x\left(\lim_{y\to0^+}\int_y^xf(t)\,\mathrm{d}t\right)=0\text{？}
\end{aligned}</span></p>
<p>对于 ①，存在两种方法：</p>
<div class="minipage">
<p>Method 1. 使用反常积分的敛散性判别法。</p>
<p>Method 2. 记 <span class="tex-math">x_0=1</span>，将 <span class="tex-math">f(x)</span> 的零点从大至小排列（思考：为什么可以这样做？），记为 <span class="tex-math">\{x_1,x_2,\cdots,x_n,\cdots\}</span>。</p>
<p>记 <span class="tex-math">A_i=\displaystyle\int_{x_i}^{x_{i-1}}f(x)\,\mathrm{d}x</span>，则 <span class="tex-math tex-display">\begin{aligned}
\int_y^1f(t)\,\mathrm{d}t\text{ 收敛}&amp;\xLeftrightarrow[\text{思考}]{(*)}\lim_{n\to+\infty}\int_{x_n}^{x_0}f(x)\,\mathrm{d}x\text{ 存在}\\
&amp;\Longleftrightarrow\text{级数}\sum_{i=1}^\infty A_i\text{ 收敛}\ \Bigl(\lim_{n\to+\infty}\sum_{i=1}^nA_i\text{ 存在}\Bigr).
\end{aligned}</span></p>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/mathematical-analysis-a1/2018-fall-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>当 <span class="tex-math">\sum_{i=1}^\infty A_i</span> 收敛时，必有 <span class="tex-math">\lim_{n\to+\infty}A_n=0</span>，此时的 <span class="tex-math">\alpha,\beta</span> 满足 <span class="tex-math">\cdots</span></p>
<p>若 <span class="tex-math">\{|A_n|\}</span> 单调递减，则可以由 Dirichlet 判别法（闭区间套定理）得知 <span class="tex-math">\sum_{i=1}^\infty A_i</span> 收敛。而 <span class="tex-math">\alpha,\beta</span> 满足 <span class="tex-math">\cdots</span> 时 <span class="tex-math">\{|A_n|\}</span> 单调递减，剩下的情况 <span class="tex-math">\cdots</span></p>
<p>对于 ②，可以尝试 Method 2 的思路。</p>
<p><strong>补充解答。</strong>充要条件为 <span class="tex-math">\alpha+|\beta|&gt;0</span>，端点 <span class="tex-math">0</span> 取右导数。先看 <span class="tex-math">\beta\le0</span>。<span class="tex-math">\beta&lt;0</span> 时 <span class="tex-math">f(x)\sim x^{\alpha-\beta}</span>；<span class="tex-math">\beta=0</span> 时 <span class="tex-math">f(x)=(\sin1)x^\alpha</span>。指数为正时 <span class="tex-math">f</span> 连续，积分即给出原函数；指数不正时，<span class="tex-math">f(x)\ge c&gt;0</span> 在充分小的正邻域成立，若有原函数，由中值定理 <span class="tex-math">[F(x)-F(0)]/x\ge c</span>，与 <span class="tex-math">F'_+(0)=0</span> 矛盾。</p>
<p>设 <span class="tex-math">\beta&gt;0</span>。若 <span class="tex-math">\alpha+\beta&gt;0</span>，令 <span class="tex-math">s=(\alpha+\beta+1)/\beta&gt;0</span>。分部积分并以 <span class="tex-math">\int_U^\infty t^{-s-1}\,\mathrm dt</span> 估计，得 <span class="tex-math">\int_U^\infty t^{-s}\sin t\,\mathrm dt=O(U^{-s})</span>。故 <span class="tex-math tex-display">F(x)=\frac1\beta\int_{x^{-\beta}}^\infty t^{-s}\sin t\,\mathrm dt=O(x^{\alpha+\beta+1})</span> 在 <span class="tex-math">x&gt;0</span> 满足 <span class="tex-math">F'=f</span>，取 <span class="tex-math">F(0)=0</span> 即有 <span class="tex-math">F'_+(0)=0</span>。反之，若有原函数，减常数可设 <span class="tex-math">F(0)=0</span>，于是 <span class="tex-math">F(x)=o(x)</span>。取 <span class="tex-math">u_k=2k\pi+\pi/6,\ v_k=2k\pi+5\pi/6</span>，则 <span class="tex-math tex-display">F(u_k^{-1/\beta})-F(v_k^{-1/\beta})=\frac1\beta\int_{u_k}^{v_k}t^{-s}\sin t\,\mathrm dt\ge c_\beta' u_k^{-s}</span> （因 <span class="tex-math">v_k/u_k\to1</span> 且 <span class="tex-math">\sin t\ge1/2</span>，常数可依赖 <span class="tex-math">\alpha,\beta</span>）。左边却为 <span class="tex-math">o(u_k^{-1/\beta})</span>，必有 <span class="tex-math">s&gt;1/\beta</span>，即 <span class="tex-math">\alpha+\beta&gt;0</span>。</p>
</dd>
</dl>
</div>

### 四、（10分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">(0,+\infty)</span> 上连续，无穷积分 <span class="tex-math">\displaystyle\int_1^{+\infty}f(x)\,\mathrm{d}x</span> 收敛，且 <span class="tex-math">\displaystyle\lim_{x\to+\infty}f(x)=a</span>，证明：<span class="tex-math">a=0</span>。</p>
<p><strong>【解答】</strong> 若 <span class="tex-math">a&gt;0</span>，取 <span class="tex-math">M\ge1</span>，使 <span class="tex-math">x\ge M</span> 时 <span class="tex-math">f(x)&gt;a/2</span>。则对 <span class="tex-math">R&gt;M</span>， <span class="tex-math">\int_M^R f(x)\,\,\mathrm{d}x\ge(a/2)(R-M)\to+\infty</span>，与反常积分收敛矛盾。 若 <span class="tex-math">a&lt;0</span>，对 <span class="tex-math">-f</span> 用同样论证也产生矛盾。故 <span class="tex-math">\boxed{a=0}</span>。</p>
</div>

### 五、（10分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">(0,+\infty)</span> 上连续，且满足 <span class="tex-math">\int_0^x f(t)\,\mathrm{d}t=\frac12xf(x)\ (\forall x&gt;0)</span>。证明：<span class="tex-math">f(x)=cx</span>（<span class="tex-math">c</span> 是常数）。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">F(x)=\int_0^xf(t)\,\mathrm dt</span>。题设给出该积分存在，且 <span class="tex-math">f</span> 在正半轴连续，因此对每个 <span class="tex-math">x&gt;0</span> 有 <span class="tex-math">F'(x)=f(x)</span>。由 <span class="tex-math">f(x)=2F(x)/x</span> 可知 <span class="tex-math">f</span> 在正半轴可导。对 <span class="tex-math">2F=xf</span> 求导得 <span class="tex-math">xf'(x)=f(x)</span>，于是 <span class="tex-math tex-display">\left(\frac{f(x)}x\right)'=\frac{xf'(x)-f(x)}{x^2}=0.</span> 故 <span class="tex-math">f(x)=cx</span>，其中 <span class="tex-math">c\in\mathbb R</span>。代回原等式验证每个 <span class="tex-math">c</span> 均可。</p>
</div>

### 六、（10分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[-1,1]</span> 上连续，证明：<span class="tex-math">\displaystyle\lim_{h\to0^+}\int_{-1}^1\frac h{h^2+x^2}f(x)\,\mathrm{d}x=\pi f(0)</span>。</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">M=\max_{[-1,1]}|f|</span>。当 <span class="tex-math">h&gt;0</span> 时， <span class="tex-math">K_h(x)=h/(h^2+x^2)\ge0</span>，且 <span class="tex-math">\int_{-1}^1K_h(x)\,\,\mathrm{d}x=2\arctan(1/h)\to\pi</span>。 给定 <span class="tex-math">\varepsilon&gt;0</span>，由零点连续性选 <span class="tex-math">0&lt;\delta&lt;1</span>，使 <span class="tex-math">|x|\le\delta</span> 时 <span class="tex-math">|f(x)-f(0)|&lt;\varepsilon</span>。则 <span class="tex-math tex-display">\left|\int_{-1}^1K_h(x)(f(x)-f(0))\,\,\mathrm{d}x\right|
\le\pi\varepsilon+\frac{4Mh}{\delta^2}.</span> 令 <span class="tex-math">h\to0^+</span> 后令 <span class="tex-math">\varepsilon\to0</span>，误差趋零，故所求极限为 <span class="tex-math">\boxed{\pi f(0)}</span>。</p>
</div>

### 七、（10分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 上具有连续的导函数，且 <span class="tex-math">f(0)=f(1)=f(\frac12)=0</span>，满足 <span class="tex-math tex-display">\left(\int_0^1f(x)\,\mathrm{d}x\right)^2=\frac1{12}\int_0^1(f'(x))^2\,\mathrm{d}x.</span> 证明：<span class="tex-math">f(x)\equiv0</span>。</p>
<p><strong>【解答】</strong> 由两端为零及分部积分， <span class="tex-math tex-display">\int_0^1 f(x)\,dx=\int_0^1(1/2-x)f'(x)\,dx.</span> 因为 <span class="tex-math">\int_0^1(1/2-x)^2\,dx=1/12</span>，题设等式恰是 Cauchy–Schwarz 取等号。故存在常数 <span class="tex-math">c</span>，使 <span class="tex-math">f'(x)=c(1/2-x)</span> 几乎处处成立，连续性将其延至全区间。由 <span class="tex-math">f(0)=0</span>，得 <span class="tex-math">f(x)=c(x-x^2)/2</span>。代入 <span class="tex-math">f(1/2)=0</span> 得 <span class="tex-math">c=0</span>。零函数满足题设全部条件。</p>
</div>
