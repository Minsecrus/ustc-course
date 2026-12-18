---
title: "2024 年秋季学期数学分析 A1 期中试卷及参考解答"
---

# 2024 年秋季学期数学分析 A1 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a1/2024-fall-midterm) / [答案](/math/mathematical-analysis-a1/2024-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/pdf/2024-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（73 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a1/pdf/2024-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/latex/2024-fall-midterm/2024-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/raw/2024-fall-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<p>本试卷满分100分，前两题每题15分，后七题每题10分。</p>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>令 <span class="tex-math">f(x)=nx(1-x)^n</span>，<span class="tex-math">x\in[0,1]</span>，记 <span class="tex-math">M(n)</span> 为 <span class="tex-math">f(x)</span> 的最大值，求 <span class="tex-math">\displaystyle\lim_{n\to\infty}M(n)</span>。</p>
<p><strong>【解答】</strong> 对正整数 <span class="tex-math">n</span>， <span class="tex-math tex-display">f'(x)=n(1-x)^n-n^2x(1-x)^{n-1}
=n(1-x)^{n-1}[1-(n+1)x].</span> 因此在 <span class="tex-math">[0,1]</span> 上最大值取于 <span class="tex-math">x=1/(n+1)</span>， <span class="tex-math tex-display">M(n)=\frac{n}{n+1}\left(\frac{n}{n+1}\right)^n
=(1+1/n)^{-(n+1)}\to\boxed{e^{-1}}.</span></p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>令 <span class="tex-math">\displaystyle f(x)=\begin{cases}x\left[\dfrac1x\right],&amp;x\ne0,\\1,&amp;x=0.\end{cases}</span> 讨论 <span class="tex-math">f(x)</span> 的连续点和间断点，并指出间断点的类型。</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">[t]=\lfloor t\rfloor</span>。当 <span class="tex-math">x\ne0</span>， <span class="tex-math tex-display">|f(x)-1|=|x|\left|\lfloor1/x\rfloor-1/x\right|\le|x|,</span> 故 <span class="tex-math">f</span> 在 <span class="tex-math">0</span> 连续。若 <span class="tex-math">x_0\ne0</span> 且 <span class="tex-math">1/x_0</span> 不是整数，连续性保证某邻域内 <span class="tex-math">\lfloor1/x\rfloor</span> 恒等于同一整数，故 <span class="tex-math">f</span> 在该邻域是线性函数。若 <span class="tex-math">x_0=1/n</span>，<span class="tex-math">n\in\mathbb Z\setminus\{0\}</span>，因 <span class="tex-math">1/x</span> 在不穿过零点的小邻域严格递减，左、右侧的取整值分别为 <span class="tex-math">n,n-1</span>，所以 <span class="tex-math tex-display">f(x_0-)=1,\qquad f(x_0+)=(n-1)/n\ne1.</span> 因此连续点恰为 <span class="tex-math">\boxed{\mathbb R\setminus\{1/n:n\in\mathbb Z,\ n\ne0\}}</span>。</p>
<p>间断点类型：对每个非零整数 <span class="tex-math">n</span>，在 <span class="tex-math">x_0=1/n</span> 有 <span class="tex-math tex-display">f(x_0)=f(x_0-)=1,\qquad f(x_0+)=(n-1)/n.</span> 两侧极限有限而不等，所以均为第一类跳跃间断点。右极限减左极限为 <span class="tex-math">-1/n</span>，其绝对大小为 <span class="tex-math">1/|n|</span>。零点连续，其他点也连续，故没有可去间断点或第二类间断点。</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>若函数 <span class="tex-math">f(x)=x^\alpha\cos(x^{-\beta})</span> 在 <span class="tex-math">x=0</span> 处的二阶导数存在，求实数 <span class="tex-math">\alpha,\beta</span> 的取值范围。</p>
<p><strong>【解答】</strong> （原参考解答未给出本题解答。）</p>
<p>注：本题表达式 <span class="tex-math">x^\alpha\cos(x^{-\beta})</span> 对一般实参数未给出零点定义和负半轴的实值约定。例如 <span class="tex-math">\alpha=4,\beta=1</span> 时，零点延拓为 <span class="tex-math">0</span> 可有二阶导数，延拓为 <span class="tex-math">1</span> 则不连续。须先规定定义域和零点赋值。</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>令 <span class="tex-math">\displaystyle f(x)=\begin{cases}e^x(\sin x+\cos x),&amp;x\ge0,\\ax^2+bx+c,&amp;x&lt;0.\end{cases}</span> 求实数 <span class="tex-math">a,b,c</span> 使得 <span class="tex-math">f''(x)</span> 在 <span class="tex-math">\mathbb R</span> 上是连续的。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">g(x)=e^x(\sin x+\cos x)</span>，则 <span class="tex-math tex-display">g'(x)=2e^x\cos x,\qquad g''(x)=2e^x(\cos x-\sin x),</span> 故 <span class="tex-math">g(0)=1,\ g'(0)=2,\ g''(0)=2</span>。左侧多项式对应值为 <span class="tex-math">c,b,2a</span>。逐阶接合要求 <span class="tex-math">c=1,b=2,2a=2</span>。反之取 <span class="tex-math tex-display">\boxed{a=1,\quad b=2,\quad c=1},</span> 零点处二阶导数存在，左右二阶导数均趋于 <span class="tex-math">2</span>；其余点光滑，故 <span class="tex-math">f''</span> 在整个实轴连续。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>非负数列 <span class="tex-math">\{a_n\}</span> 满足 <span class="tex-math">0\le a_{m+n}\le a_m+a_n</span> 对任意正整数 <span class="tex-math">m,n</span> 成立，证明：<span class="tex-math">\displaystyle\lim_{n\to\infty}\sqrt[n]{a_n}</span> 存在。</p>
<p><strong>【解答】</strong> 原命题不成立。取偶数项 <span class="tex-math">a_{2k}=0</span>，奇数项 <span class="tex-math">a_{2k-1}=1</span>。若 <span class="tex-math">m+n</span> 为偶数，则 <span class="tex-math">a_{m+n}=0</span>；若为奇数，则 <span class="tex-math">a_{m+n}=1=a_m+a_n</span>，满足全部条件。但根式的偶数子列为零，奇数子列为一。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>证明：连续函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,b]</span> 内有零点的充要条件是对任意 <span class="tex-math">\lambda\in(0,1)</span> 和任意 <span class="tex-math">x_1\in[a,b]</span> 都存在 <span class="tex-math">x_2\in[a,b]</span> 使得 <span class="tex-math">f(x_2)=\lambda f(x_1)</span>。</p>
<p><strong>【解答】</strong> 若 <span class="tex-math">f(z)=0</span> 且 <span class="tex-math">z\in[a,b]</span>，则对任意 <span class="tex-math">x_1\in[a,b]</span> 及 <span class="tex-math">0&lt;\lambda&lt;1</span>，数 <span class="tex-math">\lambda f(x_1)</span> 介于 <span class="tex-math">f(x_1)</span> 与 <span class="tex-math">f(z)=0</span> 之间。由介值定理，在以 <span class="tex-math">x_1,z</span> 为端点的闭区间内可取 <span class="tex-math">x_2</span>，使 <span class="tex-math">f(x_2)=\lambda f(x_1)</span>。</p>
<p>反之，设题中的等式条件成立。连续函数 <span class="tex-math">|f|</span> 在 <span class="tex-math">[a,b]</span> 上达到最小值，设最小值为 <span class="tex-math">m=|f(x_1)|</span>。取 <span class="tex-math">\lambda=1/2</span>，由条件可得 <span class="tex-math">x_2</span> 使 <span class="tex-math">|f(x_2)|=m/2</span>。最小值的定义给 <span class="tex-math">m\le m/2</span>，而 <span class="tex-math">m\ge0</span>，故 <span class="tex-math">m=0</span>，即 <span class="tex-math">f</span> 在 <span class="tex-math">[a,b]</span> 上有零点。零点可以是端点。</p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>设函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,+\infty)</span> 上二阶可导（<span class="tex-math">a\in\mathbb R</span>），且有渐近线 <span class="tex-math">y=bx+c</span>，（<span class="tex-math">b,c\in\mathbb R</span>）。证明：<span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,+\infty)</span> 上一致连续。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">h(x)=f(x)-bx-c</span>，则 <span class="tex-math">h</span> 连续且 <span class="tex-math">h(x)\to0</span>。任给 <span class="tex-math">\varepsilon&gt;0</span>，取 <span class="tex-math">X&gt;a</span> 使 <span class="tex-math">t\ge X</span> 时 <span class="tex-math">|h(t)|&lt;\varepsilon/4</span>。由 <span class="tex-math">h</span> 在 <span class="tex-math">[a,X+1]</span> 一致连续，取 <span class="tex-math">\delta_0&gt;0</span> 使该区间内距离小于 <span class="tex-math">\delta_0</span> 的点对满足 <span class="tex-math">|h(x)-h(y)|&lt;\varepsilon/2</span>。令 <span class="tex-math tex-display">\delta=\min\{\delta_0,1/2,\varepsilon/[2(|b|+1)]\}.</span> 若 <span class="tex-math">x,y\ge a</span> 且 <span class="tex-math">|x-y|&lt;\delta</span>，当二者均不小于 <span class="tex-math">X</span>，尾段估计给出 <span class="tex-math">|h(x)-h(y)|&lt;\varepsilon/2</span>；否则两者都在 <span class="tex-math">[a,X+1]</span>，也有同一估计。故 <span class="tex-math tex-display">|f(x)-f(y)|\le|h(x)-h(y)|+|b||x-y|&lt;\varepsilon.</span> 所以 <span class="tex-math">f</span> 一致连续。</p>
</dd>
<dt><span>八、</span></dt>
<dd>
<p>设 <span class="tex-math">f(x)</span> 是 <span class="tex-math">[a,b]</span> 上的连续函数，且存在 <span class="tex-math">c\in[a,b]</span> 使得 <span class="tex-math">f(a)=f(c)=f(b)</span>。证明：<span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,b]</span> 上不可能是凸函数。</p>
<p><strong>【解答】</strong> 原命题不成立。例如 <span class="tex-math">f\equiv0</span> 满足所列三点等值且在闭区间上为凸函数。即使要求非常值，取 <span class="tex-math">[-1,1]</span>、<span class="tex-math">c=-1</span>、<span class="tex-math">f(x)=x^2</span>，仍满足等值条件且严格凸。</p>
</dd>
<dt><span>九、</span></dt>
<dd>
<p>设 <span class="tex-math">f\in C^2(\mathbb R)</span> 满足 <span class="tex-math">\displaystyle\lim_{|x|\to\infty}e^{-|x|}f(x)=0</span> 且 <span class="tex-math">f(x)\le f''(x)</span>。证明：<span class="tex-math">f(x)</span> 在 <span class="tex-math">\mathbb R</span> 上不可能取正值。</p>
<p><strong>【解答】</strong> 对任意 <span class="tex-math">\varepsilon&gt;0</span>，令 <span class="tex-math">g(x)=f(x)-\varepsilon\cosh x</span>。由题设， <span class="tex-math tex-display">e^{-|x|}g(x)\longrightarrow-\varepsilon/2 \quad (|x|\to\infty),</span> 故 <span class="tex-math">g(x)\to-\infty</span> 于两端，并在某个有限点取得全局最大值。又 <span class="tex-math">g''\ge g</span>。若该最大值为正，在最大点有 <span class="tex-math">0\ge g''\ge g&gt;0</span>，矛盾。故 <span class="tex-math">f(x)\le\varepsilon\cosh x</span> 对每个 <span class="tex-math">x</span> 成立。固定 <span class="tex-math">x</span> 并令 <span class="tex-math">\varepsilon\downarrow0</span>，得 <span class="tex-math">f(x)\le0</span>。</p>
</dd>
</dl>
</div>
