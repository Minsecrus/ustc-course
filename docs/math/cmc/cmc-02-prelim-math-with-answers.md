---
title: "第 2 届全国大学生数学竞赛初赛（数学类）试卷及参考解答"
---

# 第 2 届全国大学生数学竞赛初赛（数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-02-prelim-math) / [答案](/math/cmc/cmc-02-prelim-math-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-02-prelim-math-with-answers.pdf) · [⬇️ 下载 PDF（94 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-02-prelim-math-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-02-prelim-math/cmc-02-prelim-math.tex) · [🗂️ 原合集（第 2 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 91-94 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、（本题共 10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\varepsilon\in(0,1)</span>，<span class="tex-math">x_0=a</span>，<span class="tex-math">x_{n+1}=a+\varepsilon\sin x_n</span>（<span class="tex-math">n=0,1,2\cdots</span>）. 证明 <span class="tex-math">\xi=\lim\limits_{n\to+\infty}x_n</span> 存在，且 <span class="tex-math">\xi</span> 为方程 <span class="tex-math">x-\varepsilon\sin x=a</span> 的唯一根.</p>
<p><strong>【解答】</strong> 【证明】注意到 <span class="tex-math">|(\sin x)'|=|\cos x|\le 1</span>，由中值定理，有 <span class="tex-math tex-display">|\sin x-\sin y|\le|x-y|,\ \forall x,y\in R</span> 所以 <span class="tex-math tex-display">|x_{n+2}-x_{n+1}|=|\varepsilon(\sin x_{n+1}-\sin x_n)|\le\varepsilon|x_{n+1}-x_n|,\ n=0,1,2,\cdots</span> 从而可得 <span class="tex-math tex-display">|x_{n+1}-x_n|\le\varepsilon^n|x_1-x_0|,\ \forall n=0,1,2,\cdots</span> 于是级数 <span class="tex-math">\sum\limits_{n=0}^{\infty}(x_{n+1}-x_n)</span> 绝对收敛，从而 <span class="tex-math">\xi=\lim\limits_{n\to+\infty}x_n</span> 极限存在.</p>
<p>对于递推式 <span class="tex-math">x_{n+1}=a+\varepsilon\sin x_n</span> 两边取极限即得 <span class="tex-math">\xi</span> 为 <span class="tex-math">x-\varepsilon\sin x=a</span> 的根.</p>
<p>进一步，设 <span class="tex-math">\eta</span> 也为 <span class="tex-math">x-\varepsilon\sin x=a</span> 的根，则 <span class="tex-math tex-display">|\xi-\eta|=\varepsilon|\sin\xi-\sin\eta|\le\varepsilon|\xi-\eta|.</span> 所以由 <span class="tex-math">\varepsilon\in(0,1)</span> 可得 <span class="tex-math">\eta=\xi</span>，即 <span class="tex-math">x-\varepsilon\sin x=a</span> 的根唯一.</p>
</div>

## 二、（本题共 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">B=\begin{pmatrix}0&amp;10&amp;30\\0&amp;0&amp;2010\\0&amp;0&amp;0\end{pmatrix}</span>. 证明 <span class="tex-math">X^2=B</span> 无解，这里 <span class="tex-math">X</span> 为三阶未知复方阵.</p>
<p><strong>【解答】</strong> 【证明】反证法. 设方程有解，即存在复矩阵 <span class="tex-math">A</span> 使得 <span class="tex-math">A^2=B</span>. 注意到 <span class="tex-math">B</span> 的特征根为 0，且其代数重根为 3.</p>
<p>设 <span class="tex-math">\lambda</span> 为 <span class="tex-math">A</span> 的一个特征根，则 <span class="tex-math">\lambda^2</span> 为 <span class="tex-math">B</span> 的特征根，所以 <span class="tex-math">\lambda=0</span>. 从而 <span class="tex-math">A</span> 的特征根为 0. 于是 <span class="tex-math">A</span> 的 Jordan 标准型只可能为 <span class="tex-math tex-display">J_1=\begin{pmatrix}0&amp;0&amp;0\\0&amp;0&amp;0\\0&amp;0&amp;0\end{pmatrix},\quad
J_2=\begin{pmatrix}0&amp;1&amp;0\\0&amp;0&amp;0\\0&amp;0&amp;0\end{pmatrix},\quad
J_3=\begin{pmatrix}0&amp;1&amp;0\\0&amp;0&amp;1\\0&amp;0&amp;0\end{pmatrix}</span> 从而 <span class="tex-math">A^2</span> 的 Jordan 标准型只能为 <span class="tex-math">J_1=J_1^2=J_2^2</span> 或 <span class="tex-math">J_2=J_3^2</span>. 因此 <span class="tex-math">A^2</span> 的秩不大于 1，与 <span class="tex-math">B=A^2</span> 的秩为 2 矛盾. 所以 <span class="tex-math">X^2=B</span> 无解.</p>
</div>

## 三、（本题共 10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">D\subset\mathbb{R}^2</span> 是凸区域，函数 <span class="tex-math">f(x,y)</span> 是凸函数. 证明或否定：<span class="tex-math">f(x,y)</span> 在 <span class="tex-math">D</span> 上连续.</p>
<p><strong>注：</strong>函数 <span class="tex-math">f(x,y)</span> 为凸函数的定义是 <span class="tex-math">\forall\alpha\in(0,1)</span> 以及 <span class="tex-math">(x_1,y_1),(x_2,y_2)\in D</span>，成立 <span class="tex-math tex-display">f(\alpha x_1+(1-\alpha)x_2,\alpha y_1+(1-\alpha)y_2)\le\alpha f(x_1,y_1)+(1-\alpha)f(x_2,y_2).</span></p>
<p><strong>【解答】</strong> 【证明】结论成立. 分两步证明结论.</p>
<p>(i) 对于 <span class="tex-math">\delta&gt;0</span> 以及 <span class="tex-math">[x_0-\delta,x_0+\delta]</span> 上的凸函数 <span class="tex-math">g(x)</span>，容易验证 <span class="tex-math">\forall x\in(x_0-\delta,x_0+\delta)</span>： <span class="tex-math tex-display">\frac{g(x_0)-g(x_0-\delta)}{\delta}\le\frac{g(x)-g(x_0)}{x-x_0}\le\frac{g(x_0+\delta)-g(x_0)}{\delta}</span> 从而 <span class="tex-math tex-display">\left|\frac{g(x)-g(x_0)}{x-x_0}\right|\le\left|\frac{g(x_0+\delta)-g(x_0)}{\delta}\right|+\left|\frac{g(x_0)-g(x_0-\delta)}{\delta}\right|,\ \forall\in(x_0-\delta,x_0+\delta).</span> 由此即得 <span class="tex-math">g(x)</span> 在 <span class="tex-math">x_0</span> 连续. 一般地，可得开区间上的一元凸函数连续.</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/cmc/cmc-02-prelim-math-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>(ii) 设 <span class="tex-math">(x_0,y_0)\in D</span>，则有 <span class="tex-math">\delta&gt;0</span> 使得 <span class="tex-math tex-display">E_\delta\equiv[x_0-\delta,x_0+\delta]\times[y_0-\delta,y_0+\delta]\subset D.</span> 注意到固定 <span class="tex-math">x</span> 或 <span class="tex-math">y</span> 时，<span class="tex-math">f(x,y)</span> 作为一元函数都是凸函数，由 (i) 的结论，<span class="tex-math">f(x,y_0),f(x,y_0+\delta),f(x,y_0-\delta)</span> 都是 <span class="tex-math">x\in[x_0-\delta,x_0+\delta]</span> 上的连续函数，从而它们有界，即存在常数 <span class="tex-math">M_\delta&gt;0</span> 使得 <span class="tex-math tex-display">\begin{gather*}
\frac{|f(x,y_0+\delta)-f(x,y_0)|}{\delta}+\frac{|f(x,y_0)-f(x,y_0-\delta)|}{\delta}+\\
\frac{|f(x_0+\delta,y_0)-f(x_0,y_0)|}{\delta}+\frac{|f(x_0,y_0)-f(x_0-\delta,y_0)|}{\delta}\le M_\delta,\\
\forall x\in[x_0-\delta,x_0+\delta]
\end{gather*}</span> 进一步，由 (i) 的结论，对于 <span class="tex-math">(x,y)\in E_\delta</span>， <span class="tex-math tex-display">\begin{align*}
|f(x,y)-f(x_0,y_0)|&amp;\le|f(x,y)-f(x,y_0)|+|f(x,y_0)-f(x_0,y_0)|\\
&amp;\le\left(\frac{|f(x,y_0+\delta)-f(x,y_0)|}{\delta}+\frac{|f(x,y_0)-f(x,y_0-\delta)|}{\delta}\right)|y-y_0|+{}\\
&amp;\phantom{\le{}}\left(\frac{|f(x_0+\delta,y_0)-f(x_0,y_0)|}{\delta}+\frac{|f(x_0,y_0)-f(x_0-\delta,y_0)|}{\delta}\right)|x-x_0|\\
&amp;\le M_\delta|y-y_0|+M_\delta|x-x_0|.
\end{align*}</span> 于是 <span class="tex-math">f(x,y)</span> 在 <span class="tex-math">(x_0,y_0)</span> 连续.</p>
</div>

## 四、（本题共 10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 上黎曼 (Riemann) 可积，在 <span class="tex-math">x=1</span> 可导，<span class="tex-math">f(1)=0</span>，<span class="tex-math">f'(1)=a</span>. 证明： <span class="tex-math tex-display">\lim_{n\to+\infty}n^2\int_0^1x^nf(x)\,\mathrm{d}x=-a.</span></p>
<p><strong>【解答】</strong> 【证明】记 <span class="tex-math">M=\sup\limits_{x\in[0,1]}|f(x)|&lt;+\infty</span>，令 <span class="tex-math tex-display">r(x)=f(x)-f(1)-f'(1)(x-1)=f(x)-a(x-1).</span> 由 Peano 型的泰勒展开式可得 <span class="tex-math">\forall\varepsilon&gt;0,\exists\delta\in(0,1)</span>，使得当 <span class="tex-math">\delta&lt;x\le1</span> 时，<span class="tex-math">|r(x)|\le\varepsilon(1-x)</span>. 于是有 <span class="tex-math tex-display">\begin{align*}
\int_0^1x^nf(x)dx&amp;=\int_0^\delta x^nf(x)\,\mathrm{d}x+\int_\delta^1ax^n(x-1)\,\mathrm{d}x+\int_\delta^1x^nr(x)\,\mathrm{d}x\\
&amp;=R_1+R_2+R_3.
\end{align*}</span> 注意到 <span class="tex-math tex-display">|R_1|\le M\int_0^\delta x^ndx=M\frac{\delta^{n+1}}{n+1},\quad R_2=-\frac{a}{(n+1)(n+2)}+a\left(\frac{\delta^{n+1}}{n+1}-\frac{\delta^{n+2}}{n+2}\right)</span> <span class="tex-math tex-display">\begin{align*}
|R_3|&amp;\le\int_\delta^1x^n|r(x)|\,\mathrm{d}x\le\varepsilon\int_\delta^1x^n(1-x)\,\mathrm{d}x\\
&amp;\le\varepsilon\int_0^1x^n(1-x)\,\mathrm{d}x=\frac{\varepsilon}{(n+1)(n+2)}.
\end{align*}</span> 有 <span class="tex-math">\lim\limits_{n\to+\infty}\left|n^2R_1\right|=0,\ \lim\limits_{n\to+\infty}\left|n^2R_2+a\right|=0,\ \varlimsup\limits_{n\to+\infty}\left|n^2R_3\right|\le\varepsilon</span>. 所以 <span class="tex-math tex-display">\varlimsup_{n\to+\infty}\left|n^2\int_0^1x^nf(x)\,\mathrm{d}x+a\right|\le\varepsilon.</span> 由上式及 <span class="tex-math">\varepsilon&gt;0</span> 的任意性即得 <span class="tex-math">\lim\limits_{n\to+\infty}n^2\displaystyle\int_0^1x^nf(x)\,\mathrm{d}x=-a</span>.</p>
</div>

## 五、（本题共 15 分）

<div class="exam-body" v-pre>
<p>已知二次曲面 <span class="tex-math">\Sigma</span>（非退化）过以下九点： <span class="tex-math tex-display">\begin{gather*}
A(1,0,0),B(1,1,2),C(1,-1,-2),D(3,0,0),E(3,1,2),\\
F(3,-2,-4),G(0,1,4),H(3,-1,-2),I(5,2\sqrt2,8).
\end{gather*}</span> 问 <span class="tex-math">\Sigma</span> 是哪一类曲面？</p>
<p><strong>【解答】</strong> 【证明】容易知道 <span class="tex-math">A,B,C</span> 共线，<span class="tex-math">D,E,F</span> 共线. 而只有两种二次曲面上可能存在共线的三点：单叶双曲面和双曲抛物面. 然后，可以看到直线 <span class="tex-math">ABC</span> 和直线 <span class="tex-math">DEF</span> 是平行的，且不是同一条直线. 这就又排除了双曲抛物面的可能（双曲抛物面的同族直母线都异面，不同族直母线都相交），所以只可能是单叶双曲面.</p>
<p>【注】曲面方程是 <span class="tex-math">(x-2)^2+y^2-\dfrac{z^2}{4}=1</span>（不要求写）.</p>
</div>

## 六、（本题共 20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A</span> 为 <span class="tex-math">n\times n</span> 实矩阵（未必对称），对任一 <span class="tex-math">n</span> 维实向量 <span class="tex-math">\alpha=(\alpha_1,\dots,\alpha_n)</span>，<span class="tex-math">\alpha A\alpha^{\mathrm{T}}\ge0</span>（这里 <span class="tex-math">\alpha^{\mathrm{T}}</span> 表示 <span class="tex-math">\alpha</span> 的转置），且存在 <span class="tex-math">n</span> 维实向量 <span class="tex-math">\beta</span> 使得 <span class="tex-math">\beta A\beta^{\mathrm{T}}=0</span>. 同时对任意 <span class="tex-math">n</span> 维实向量 <span class="tex-math">x</span> 和 <span class="tex-math">y</span>，当 <span class="tex-math">xAy^{\mathrm{T}}\ne0</span> 时有 <span class="tex-math">xAy^{\mathrm{T}}+yAx^{\mathrm{T}}\ne0</span>. 证明：对任意 <span class="tex-math">n</span> 维实向量 <span class="tex-math">v</span>，都有 <span class="tex-math">vA\beta^{\mathrm{T}}=0</span>.</p>
<p><strong>【解答】</strong> 【证明】取任意实数 <span class="tex-math">r</span>，由题设知 <span class="tex-math">(v+r\beta)A(v+r\beta)^T\ge0</span>，即 <span class="tex-math tex-display">vAv^T+rvA\beta^T+r\beta Av^T+r^2\beta A\beta^T\ge0.</span> 亦即 <span class="tex-math">vAv^T+r\left(vA\beta^T+\beta Av^T\right)+r^2\beta A\beta^T\ge0</span>.</p>
<p>若 <span class="tex-math">vA\beta^T\ne0</span>，则有 <span class="tex-math">vA\beta^T+\beta Av^T\ne0</span>，因此可取适当的实数 <span class="tex-math">r</span> 使得 <span class="tex-math tex-display">vAv^T+r\left(vA\beta^T+\beta Av^T\right)+r^2\beta A\beta^T&lt;0</span> 矛盾.</p>
</div>

## 七、（本题共 10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f</span> 在区间 <span class="tex-math">[0,1]</span> 上黎曼 (Riemann) 可积，<span class="tex-math">0\le f\le1</span>. 求证：对任何 <span class="tex-math">\varepsilon&gt;0</span>，存在只取值为 0 和 1 的分段（段数有限）常值函数 <span class="tex-math">g(x)</span>，使得 <span class="tex-math">\forall[\alpha,\beta]\subseteq[0,1]</span>， <span class="tex-math tex-display">\left|\int_\alpha^\beta\big(f(x)-g(x)\big)dx\right|&lt;\varepsilon.</span></p>
<p><strong>【解答】</strong> 【证明】取定 <span class="tex-math">n&gt;\dfrac{2}{\varepsilon}</span>，定义 <span class="tex-math tex-display">A_m=\left[\frac mn,\frac mn+\int_{\frac mn}^{\frac{m+1}{n}}f(t)dt\right),\quad
g(x)=\begin{cases}1,x\in\bigcup\limits_{m=0}^{n-1}A_m,\\[2pt] 0,x\notin\bigcup\limits_{m=0}^{n-1}A_m.\end{cases}</span> 对于 <span class="tex-math">0\le\alpha&lt;\beta\le1</span>，设非负整数 <span class="tex-math">k\le l</span> 满足 <span class="tex-math">\dfrac kn\le\alpha&lt;\dfrac{k+1}{n},\dfrac ln\le\beta&lt;\dfrac{l+1}{n}</span>，则 <span class="tex-math tex-display">\begin{align*}
\left|\int_\alpha^\beta\big(f(x)-g(x)\big)\,\mathrm{d}x\right|&amp;\le\int_\alpha^{\frac{k+1}{n}}\big|f(x)-g(x)\big|\,\mathrm{d}x\\
&amp;\quad+\left|\int_{\frac{k+1}{n}}^{\frac ln}\big(f(x)-g(x)\big)\,\mathrm{d}x\right|+\int_{\frac ln}^\beta\big|f(x)-g(x)\big|\,\mathrm{d}x\\
&amp;\le\int_\alpha^{\frac{k+1}{n}}1\,\mathrm{d}x+0+\int_{\frac ln}^\beta1\,\mathrm{d}x\le\frac2n&lt;\varepsilon.
\end{align*}</span></p>
</div>

## 八、（10 分）

<div class="exam-body" v-pre>
<p>已知 <span class="tex-math">\varphi:(0,+\infty)\to(0,+\infty)</span> 是一个严格单调下降的连续函数，满足 <span class="tex-math">\lim\limits_{t\to0^+}\varphi(t)=+\infty</span>，且 <span class="tex-math tex-display">\int_0^{+\infty}\varphi(t)\,\mathrm{d}t=\int_0^{+\infty}\varphi^{-1}(t)\,\mathrm{d}t=a&lt;+\infty,</span> 其中 <span class="tex-math">\varphi^{-1}</span> 表示 <span class="tex-math">\varphi</span> 的反函数. 求证： <span class="tex-math tex-display">\int_0^{+\infty}\left[\varphi(t)\right]^2\,\mathrm{d}t+\int_0^{+\infty}\left[\varphi^{-1}(t)\right]^2\,\mathrm{d}t\ge\frac12a^{\frac32}.</span></p>
<p><strong>【解答】</strong> 【证明】令 <span class="tex-math">P=\displaystyle\int_p^{+\infty}\varphi(t)\,\mathrm{d}t,\ Q=\int_q^{+\infty}\varphi^{-1}(t)\,\mathrm{d}t,\ I=a-P-Q</span>，其中 <span class="tex-math">pq=a</span>.</p>
<p>则 <span class="tex-math tex-display">\begin{align*}
\int_0^{+\infty}\left[\varphi^{-1}(t)\right]^2\,\mathrm{d}t&amp;\ge\int_0^q\left[\varphi^{-1}(t)\right]^2\,\mathrm{d}t\\
&amp;\ge\frac1q\left(\int_0^q\varphi^{-1}(t)\,\mathrm{d}t\right)^2=\frac1q(a-Q)^2=\frac1q(I+P)^2,
\end{align*}</span> <span class="tex-math tex-display">\int_0^{+\infty}\left[\varphi(t)\right]^2dt\ge\int_0^p\left[\varphi(t)\right]^2dt\ge\frac1p\left(\int_0^p\varphi(t)dt\right)^2=\frac1p(a-P)^2=\frac1p(I+Q)^2.</span> 因此， <span class="tex-math tex-display">\begin{align*}
&amp;\int_0^{+\infty}\left[\varphi(t)\right]^2\,\mathrm{d}t+\int_0^{+\infty}\left[\varphi^{-1}(t)\right]^2\,\mathrm{d}t\ge\frac1p(I+Q)^2+\frac1q(I+P)^2\\
\ge{}&amp;\frac{2}{\sqrt{pq}}(I+P)(I+Q)=\frac{2}{\sqrt a}(QP+aI).
\end{align*}</span> 易见，可取到适当的 <span class="tex-math">p,q</span> 满足 <span class="tex-math">P=Q=\dfrac{a-I}{2}</span>，从而 <span class="tex-math tex-display">\begin{align*}
\int_0^{+\infty}\left[\varphi(t)\right]^2\,\mathrm{d}t+\int_0^{+\infty}\left[\varphi^{-1}(t)\right]^2\,\mathrm{d}t&amp;\ge\frac1a\left[\frac{(a-I)^2}{4}I+aI\right]\\
&amp;=\frac{2}{\sqrt2}\frac{(a+I)^2}{4}\ge\frac12a^{\frac32}.
\end{align*}</span> （原文如此. 按上一步 <span class="tex-math">\frac{2}{\sqrt a}(QP+aI)</span>，此处应为 <span class="tex-math">\frac{2}{\sqrt a}\Big[\frac{(a-I)^2}{4}+aI\Big]=\frac{2}{\sqrt a}\frac{(a+I)^2}{4}</span>，原文的 <span class="tex-math">\frac1a</span>、方括号内多出的因子 <span class="tex-math">I</span> 及 <span class="tex-math">\frac{2}{\sqrt2}</span> 应为笔误.）</p>
</div>
