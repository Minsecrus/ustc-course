---
title: "2026 年秋季学期数学分析 A3 期中试卷（回忆版）及参考解答"
---

# 2026 年秋季学期数学分析 A3 期中试卷（回忆版）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a3/2026-fall-midterm) / [答案](/math/mathematical-analysis-a3/2026-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/pdf/2026-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（106 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a3/pdf/2026-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/latex/2026-fall-midterm/2026-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/raw/2026-fall-midterm.pdf)

</div>

## T1正项级数与相邻项几何平均数

<div class="exam-body" v-pre>
<p>设数列 <span class="tex-math">\{a_n\}</span> 满足 <span class="tex-math">a_n&gt;0</span>（<span class="tex-math">n\ge 1</span>），且正项级数 <span class="tex-math">\sum_{n=1}^{\infty}a_n</span> 收敛。证明级数 <span class="tex-math tex-display">\sum_{n=1}^{\infty}\sqrt{a_na_{n+1}}</span> 也收敛。并说明反向命题不成立，即 <span class="tex-math">\sum\sqrt{a_na_{n+1}}</span> 收敛不能推出 <span class="tex-math">\sum a_n</span> 收敛。</p>
<p><strong>【解答】</strong> <strong>证明.</strong> 由算术–几何平均不等式，对每个 <span class="tex-math">n\ge 1</span>， <span class="tex-math tex-display">\sqrt{a_na_{n+1}}\le\frac{a_n+a_{n+1}}{2}.</span> 因此，对任意 <span class="tex-math">N\ge 1</span>， <span class="tex-math tex-display">\begin{aligned}
\sum_{n=1}^{N}\sqrt{a_na_{n+1}}&amp;\le\frac12\sum_{n=1}^{N}(a_n+a_{n+1})\\
&amp;=\frac{a_1+a_{N+1}}{2}+\sum_{n=2}^{N}a_n.
\end{aligned}</span> 右端不超过 <span class="tex-math">\sum_{n=1}^{\infty}a_n</span>。故左端部分和单调递增且有上界，从而 <span class="tex-math tex-display">\sum_{n=1}^{\infty}\sqrt{a_na_{n+1}}</span> 收敛。</p>
<p>反向命题不成立。取 <span class="tex-math tex-display">a_{2k-1}=\frac{1}{k^3},\qquad a_{2k}=\frac1k\quad(k\ge 1).</span> 则 <span class="tex-math tex-display">\sum_{n=1}^{\infty}a_n\ge\sum_{k=1}^{\infty}a_{2k}=\sum_{k=1}^{\infty}\frac1k=+\infty.</span> 另一方面， <span class="tex-math tex-display">\sqrt{a_{2k-1}a_{2k}}=\frac{1}{k^2},\qquad
\sqrt{a_{2k}a_{2k+1}}=\frac{1}{\sqrt{k}\,(k+1)^{3/2}}\le\frac{1}{k^2}.</span> 故 <span class="tex-math tex-display">\sum_{n=1}^{\infty}\sqrt{a_na_{n+1}}\le 2\sum_{k=1}^{\infty}\frac{1}{k^2}&lt;\infty.</span> 反向命题不成立。</p>
</div>

## T2交错级数的敛散性

<div class="exam-body" v-pre>
<p>对参数 <span class="tex-math">\alpha&gt;0</span>，讨论级数 <span class="tex-math tex-display">\sum_{n=1}^{\infty}(-1)^n\bigl(\sqrt[n]{n}-1\bigr)^{\alpha}</span> 的敛散性，并判断它何时绝对收敛、何时条件收敛。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math tex-display">b_n=(n^{1/n}-1)^{\alpha}.</span> 由 <span class="tex-math tex-display">n^{1/n}=\exp\Bigl(\frac{\ln n}{n}\Bigr),\qquad e^t-1\sim t\quad(t\to 0),</span> 可得 <span class="tex-math tex-display">n^{1/n}-1\sim\frac{\ln n}{n},</span> 从而 <span class="tex-math tex-display">b_n\sim\frac{(\ln n)^{\alpha}}{n^{\alpha}}.</span> 因此 <span class="tex-math">b_n\to 0</span>。</p>
<p>又因为函数 <span class="tex-math tex-display">x\mapsto\frac{\ln x}{x}</span> 在 <span class="tex-math">x&gt;e</span> 时严格递减，所以 <span class="tex-math">n^{1/n}</span>，进而 <span class="tex-math">b_n</span>，从充分大的 <span class="tex-math">n</span> 起递减。</p>
<p>由莱布尼茨判别法，原交错级数对每个 <span class="tex-math">\alpha&gt;0</span> 均收敛。</p>
<p>再考察绝对值级数。由渐近等价， <span class="tex-math tex-display">\sum b_n\quad\text{与}\quad\sum_{n=2}^{\infty}\frac{(\ln n)^{\alpha}}{n^{\alpha}}</span> 具有相同的敛散性。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>若 <span class="tex-math">\alpha&gt;1</span>，由积分判别法， <span class="tex-math tex-display">\int_2^{\infty}\frac{(\ln x)^{\alpha}}{x^{\alpha}}\,dx</span> 收敛，故绝对值级数收敛。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>若 <span class="tex-math">\alpha=1</span>，则 <span class="tex-math tex-display">\int_2^{\infty}\frac{\ln x}{x}\,dx=+\infty,</span> 故绝对值级数发散。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>若 <span class="tex-math">0&lt;\alpha&lt;1</span>，当 <span class="tex-math">n</span> 充分大时 <span class="tex-math">(\ln n)^{\alpha}\ge 1</span>，于是 <span class="tex-math tex-display">\frac{(\ln n)^{\alpha}}{n^{\alpha}}\ge\frac{1}{n^{\alpha}}.</span> 由于 <span class="tex-math">\sum 1/n^{\alpha}</span> 发散，绝对值级数也发散。</p>
</dd>
</dl>
<p>综上， <span class="tex-math tex-display">\boxed{\begin{cases}
\alpha&gt;1, &amp; \text{绝对收敛},\\
0&lt;\alpha\le 1, &amp; \text{条件收敛}.
\end{cases}}</span></p>
</div>

## T3反正切复合函数的幂级数展开

<div class="exam-body" v-pre>
<p>设 <span class="tex-math tex-display">f(x)=\arctan\frac{2x}{1-x^2},\qquad -1&lt;x&lt;1,</span> 其中 <span class="tex-math">\arctan</span> 取主值。求 <span class="tex-math">f(x)</span> 在 <span class="tex-math">x=0</span> 处的麦克劳林展开。</p>
<p><strong>【解答】</strong> （整理说明：根据补充要求，本题只讨论 <span class="tex-math">|x|&lt;1</span>。）</p>
<p>令 <span class="tex-math tex-display">\theta=\arctan x.</span> 当 <span class="tex-math">|x|&lt;1</span> 时， <span class="tex-math tex-display">-\frac{\pi}{4}&lt;\theta&lt;\frac{\pi}{4},</span> 所以 <span class="tex-math tex-display">-\frac{\pi}{2}&lt;2\theta&lt;\frac{\pi}{2}.</span> 由正切二倍角公式， <span class="tex-math tex-display">\tan(2\theta)=\frac{2\tan\theta}{1-\tan^2\theta}=\frac{2x}{1-x^2}.</span> 由于 <span class="tex-math">2\theta</span> 位于主值反正切的值域内，故 <span class="tex-math tex-display">f(x)=2\arctan x.</span> 利用反正切的麦克劳林展开，得到 <span class="tex-math tex-display">\boxed{\begin{aligned}
f(x)&amp;=2\sum_{k=0}^{\infty}\frac{(-1)^k}{2k+1}x^{2k+1}\\
&amp;=2x-\frac{2x^3}{3}+\frac{2x^5}{5}-\cdots,\qquad |x|&lt;1.
\end{aligned}}</span></p>
</div>

## T4幂级数的收敛区间与和函数

<div class="exam-body" v-pre>
<p>求幂级数 <span class="tex-math tex-display">\sum_{n=1}^{\infty}\frac{(-1)^n}{n(2n-1)}x^{2n}</span> 的收敛区间，并求其和函数。</p>
<p><strong>【解答】</strong> 系数满足 <span class="tex-math tex-display">\lim_{n\to\infty}\left(\frac{1}{n(2n-1)}\right)^{1/(2n)}=1,</span> 故幂级数关于 <span class="tex-math">x</span> 的收敛半径为 <span class="tex-math">R=1</span>。</p>
<p>当 <span class="tex-math">|x|\le 1</span> 时， <span class="tex-math tex-display">\sum_{n=1}^{\infty}\frac{|x|^{2n}}{n(2n-1)}\le\sum_{n=1}^{\infty}\frac{1}{n(2n-1)}&lt;\infty.</span> 所以两个端点也绝对收敛，收敛区间为 <span class="tex-math tex-display">[-1,1].</span> 下面求和函数。部分分式分解得 <span class="tex-math tex-display">\frac{1}{n(2n-1)}=-\frac1n+\frac{2}{2n-1}.</span> 当 <span class="tex-math">|x|&lt;1</span> 时， <span class="tex-math tex-display">\begin{aligned}
S(x)&amp;=-\sum_{n=1}^{\infty}\frac{(-1)^nx^{2n}}{n}+2\sum_{n=1}^{\infty}\frac{(-1)^nx^{2n}}{2n-1}\\
&amp;=\ln(1+x^2)-2x\arctan x.
\end{aligned}</span> 由于原级数在 <span class="tex-math">x=\pm1</span> 处也绝对收敛，且右端函数在 <span class="tex-math">[-1,1]</span> 上连续，同一表达式可延拓到端点。因此 <span class="tex-math tex-display">\boxed{S(x)=\ln(1+x^2)-2x\arctan x,\quad -1\le x\le 1.}</span> 特别地， <span class="tex-math tex-display">S(1)=S(-1)=\ln 2-\frac{\pi}{2}.</span></p>
</div>

## T5非一致收敛级数的逐项积分

<div class="exam-body" v-pre>
<p>对 <span class="tex-math">0&lt;x&lt;1</span>，定义 <span class="tex-math tex-display">S_1(x)=\sum_{n=1}^{\infty}x^{2n}\ln x.</span></p>
<p>（1）证明该级数在 <span class="tex-math">(0,1)</span> 上逐点收敛但不一致收敛；</p>
<p>（2）计算广义积分 <span class="tex-math tex-display">\int_0^1 S_1(x)\,dx,</span> 并通过计算各项的原函数、证明所得函数项级数一致收敛，说明逐项积分的合法性。</p>
<p><strong>【解答】</strong> （整理说明：根据补充要求，本题通过计算各项的原函数并证明所得函数项级数一致收敛，说明逐项积分的合法性。）</p>
<p><strong>（1）逐点收敛但不一致收敛</strong></p>
<p>固定 <span class="tex-math">x\in(0,1)</span>，由几何级数可知 <span class="tex-math tex-display">\begin{aligned}
S_1(x)&amp;=\ln x\sum_{n=1}^{\infty}x^{2n}\\
&amp;=\frac{x^2\ln x}{1-x^2}.
\end{aligned}</span> 其部分和余项为 <span class="tex-math tex-display">\begin{aligned}
R_N(x)&amp;=\sum_{n=N+1}^{\infty}x^{2n}\ln x\\
&amp;=\frac{x^{2N+2}\ln x}{1-x^2}.
\end{aligned}</span> 对任意固定的 <span class="tex-math">N</span>， <span class="tex-math tex-display">\lim_{x\to1^-}|R_N(x)|=\frac12.</span> 因此 <span class="tex-math tex-display">\sup_{0&lt;x&lt;1}|R_N(x)|\ge\frac12,</span> 余项不可能一致趋于零，故原级数不一致收敛。</p>
<p><strong>（2）逐项积分及积分值</strong></p>
<p>对每个 <span class="tex-math">n\ge 1</span>，先计算 <span class="tex-math tex-display">\begin{aligned}
F_n(x)&amp;=\int_0^x t^{2n}\ln t\,dt\\
&amp;=\frac{x^{2n+1}\ln x}{2n+1}-\frac{x^{2n+1}}{(2n+1)^2},\qquad 0&lt;x\le 1.
\end{aligned}</span> 并定义 <span class="tex-math tex-display">F_n(0)=0.</span> 由于 <span class="tex-math">t^{2n}\ln t\le 0</span>，对所有 <span class="tex-math">x\in[0,1]</span> 有 <span class="tex-math tex-display">\begin{aligned}
|F_n(x)|&amp;=\int_0^x t^{2n}(-\ln t)\,dt\\
&amp;\le\int_0^1 t^{2n}(-\ln t)\,dt\\
&amp;=\frac{1}{(2n+1)^2}.
\end{aligned}</span> 而 <span class="tex-math tex-display">\sum_{n=1}^{\infty}\frac{1}{(2n+1)^2}&lt;\infty.</span> 由 Weierstrass 判别法，函数项级数 <span class="tex-math tex-display">\boxed{\sum_{n=1}^{\infty}F_n(x)=\sum_{n=1}^{\infty}\int_0^x t^{2n}\ln t\,dt}</span> 在 <span class="tex-math">[0,1]</span> 上一致收敛。</p>
<p>特别地，在 <span class="tex-math">x=1</span> 处，逐项积分所得级数收敛。</p>
<p>为严格说明该极限确实等于原函数项级数之和的积分，记 <span class="tex-math tex-display">S_N(x)=\sum_{n=1}^{N}x^{2n}\ln x.</span> 对 <span class="tex-math">0&lt;x&lt;1</span>，有 <span class="tex-math tex-display">|S_N(x)|\le\frac{-x^2\ln x}{1-x^2}=:G(x).</span> 其中 <span class="tex-math">G</span> 在 <span class="tex-math">(0,1)</span> 上可积。事实上， <span class="tex-math tex-display">\lim_{x\to0^+}G(x)=0,\qquad\lim_{x\to1^-}G(x)=\frac12,</span> 故可在端点连续延拓。</p>
<p>又 <span class="tex-math tex-display">S_N(x)\longrightarrow S_1(x)</span> 对每个 <span class="tex-math">x\in(0,1)</span> 成立。</p>
<p>由控制收敛定理， <span class="tex-math tex-display">\begin{aligned}
\int_0^1 S_1(x)\,dx&amp;=\lim_{N\to\infty}\int_0^1 S_N(x)\,dx\\
&amp;=\lim_{N\to\infty}\sum_{n=1}^{N}\int_0^1 x^{2n}\ln x\,dx\\
&amp;=\sum_{n=1}^{\infty}F_n(1).
\end{aligned}</span> 因此逐项积分成立。</p>
<p>最后， <span class="tex-math tex-display">F_n(1)=-\frac{1}{(2n+1)^2},</span> 从而 <span class="tex-math tex-display">\begin{aligned}
\int_0^1 S_1(x)\,dx&amp;=-\sum_{n=1}^{\infty}\frac{1}{(2n+1)^2}\\
&amp;=-\left(\sum_{k=0}^{\infty}\frac{1}{(2k+1)^2}-1\right)\\
&amp;=-\left(\frac{\pi^2}{8}-1\right).
\end{aligned}</span> 故 <span class="tex-math tex-display">\boxed{\int_0^1 S_1(x)\,dx=1-\frac{\pi^2}{8}.}</span></p>
</div>

## T6函数列的一致有界性与连续函数复合

<div class="exam-body" v-pre>
<p>设函数列 <span class="tex-math">\{f_n\}</span> 中每个 <span class="tex-math">f_n</span> 都在紧区间 <span class="tex-math">[-a,a]</span> 上连续，并且 <span class="tex-math tex-display">f_n\longrightarrow f</span> 在 <span class="tex-math">[-a,a]</span> 上一致收敛。</p>
<p>（1）证明函数列 <span class="tex-math">\{f_n\}</span> 一致有界，即存在常数 <span class="tex-math">M&gt;0</span>，使得对任意 <span class="tex-math">n\ge 1</span> 及 <span class="tex-math">x\in[-a,a]</span>，均有 <span class="tex-math tex-display">|f_n(x)|\le M.</span></p>
<p>（2）设 <span class="tex-math">g</span> 在包含所有 <span class="tex-math">f_n(x)</span> 和 <span class="tex-math">f(x)</span> 取值的某个闭有界区间 <span class="tex-math">[-M,M]</span> 上连续。证明 <span class="tex-math tex-display">g(f_n(x))\longrightarrow g(f(x))</span> 在 <span class="tex-math">[-a,a]</span> 上一致收敛。</p>
<p><strong>【解答】</strong> （整理说明：根据补充要求，本题第一问改为函数列的一致有界性；题面为整理后的严谨表述。）</p>
<p><strong>（1）函数列的一致有界性</strong></p>
<p>因为 <span class="tex-math">f_n\to f</span> 一致收敛，且每个 <span class="tex-math">f_n</span> 连续，所以极限函数 <span class="tex-math">f</span> 连续。</p>
<p>由闭区间 <span class="tex-math">[-a,a]</span> 的紧致性，存在常数 <span class="tex-math">C&gt;0</span>，使得 <span class="tex-math tex-display">|f(x)|\le C,\qquad x\in[-a,a].</span> 由一致收敛，存在 <span class="tex-math">N</span>，使得当 <span class="tex-math">n\ge N</span> 时，对所有 <span class="tex-math">x\in[-a,a]</span> 都有 <span class="tex-math tex-display">|f_n(x)-f(x)|&lt;1.</span> 于是当 <span class="tex-math">n\ge N</span> 时， <span class="tex-math tex-display">\begin{aligned}
|f_n(x)|&amp;\le|f_n(x)-f(x)|+|f(x)|\\
&amp;&lt;C+1.
\end{aligned}</span> 另一方面，<span class="tex-math">f_1,\dots,f_{N-1}</span> 均在紧区间上连续，因而各自有界。</p>
<p>取一个常数 <span class="tex-math">M</span>，使其同时大于 <span class="tex-math">C+1</span> 以及这有限多个函数的上界，即得 <span class="tex-math tex-display">\boxed{|f_n(x)|\le M,\qquad\forall n\ge 1,\ x\in[-a,a].}</span> 这说明函数列一致有界。</p>
<p>并且令 <span class="tex-math">n\to\infty</span>，也有 <span class="tex-math tex-display">|f(x)|\le M.</span></p>
<p><strong>（2）连续函数复合后仍一致收敛</strong></p>
<p>因为 <span class="tex-math">g</span> 在紧区间 <span class="tex-math">[-M,M]</span> 上连续，所以 <span class="tex-math">g</span> 在该区间上一致连续。</p>
<p>给定任意 <span class="tex-math">\varepsilon&gt;0</span>，存在 <span class="tex-math">\delta&gt;0</span>，使得对任意 <span class="tex-math">u,v\in[-M,M]</span>， <span class="tex-math tex-display">|u-v|&lt;\delta\quad\Longrightarrow\quad|g(u)-g(v)|&lt;\varepsilon.</span> 又由 <span class="tex-math">f_n\to f</span> 一致收敛，存在 <span class="tex-math">N_1</span>，使得当 <span class="tex-math">n\ge N_1</span> 时，对所有 <span class="tex-math">x\in[-a,a]</span>， <span class="tex-math tex-display">|f_n(x)-f(x)|&lt;\delta.</span> 因此对所有 <span class="tex-math">n\ge N_1</span> 及 <span class="tex-math">x\in[-a,a]</span>， <span class="tex-math tex-display">|g(f_n(x))-g(f(x))|&lt;\varepsilon.</span> 故 <span class="tex-math tex-display">\boxed{\sup_{x\in[-a,a]}|g(f_n(x))-g(f(x))|\longrightarrow 0.}</span> 即 <span class="tex-math">g\circ f_n</span> 一致收敛于 <span class="tex-math">g\circ f</span>。</p>
</div>

## T7递增数列有界性与级数收敛的等价关系

<div class="exam-body" v-pre>
<p>设数列 <span class="tex-math">\{a_n\}</span> 严格递增且 <span class="tex-math">a_1&gt;1</span>。证明 <span class="tex-math tex-display">\{a_n\}\text{ 有界}\quad\Longleftrightarrow\quad\sum_{n=1}^{\infty}\frac{a_{n+1}-a_n}{a_n\ln a_{n+1}}\text{ 收敛}.</span></p>
<p><strong>【解答】</strong> （整理说明：根据补充要求，本题按指定的积分放缩不等式证明。）</p>
<p><strong>证明.</strong> 记 <span class="tex-math tex-display">u_n=\frac{a_{n+1}-a_n}{a_n\ln a_{n+1}}&gt;0.</span></p>
<p><strong>充分性：数列有界推出级数收敛</strong></p>
<p>若 <span class="tex-math">\{a_n\}</span> 有界，设 <span class="tex-math">a_n\le A</span>。由于 <span class="tex-math">a_n\ge a_1&gt;1</span>， <span class="tex-math tex-display">0&lt;u_n\le\frac{a_{n+1}-a_n}{a_1\ln a_1}.</span> 于是 <span class="tex-math tex-display">\begin{aligned}
\sum_{n=1}^{N}u_n&amp;\le\frac{1}{a_1\ln a_1}\sum_{n=1}^{N}(a_{n+1}-a_n)\\
&amp;=\frac{a_{N+1}-a_1}{a_1\ln a_1}\\
&amp;\le\frac{A-a_1}{a_1\ln a_1}.
\end{aligned}</span> 部分和单调递增且有上界，故级数收敛。</p>
<p><strong>必要性：数列无界推出级数发散</strong></p>
<p>反设 <span class="tex-math">\{a_n\}</span> 无界。由于 <span class="tex-math">a_n</span> 严格递增，必有 <span class="tex-math tex-display">a_n\to+\infty.</span> 利用积分放缩， <span class="tex-math tex-display">\begin{aligned}
\ln a_{n+1}-\ln a_n&amp;=\int_{a_n}^{a_{n+1}}\frac1x\,dx\\
&amp;&lt;\frac{a_{n+1}-a_n}{a_n},
\end{aligned}</span> 因为在积分区间内 <span class="tex-math tex-display">\frac1x\le\frac{1}{a_n},</span> 且除左端点外严格小于 <span class="tex-math">\frac{1}{a_n}</span>。</p>
<p>两边除以正数 <span class="tex-math">\ln a_{n+1}</span>，得到 <span class="tex-math tex-display">\boxed{\begin{aligned}
\frac{a_{n+1}-a_n}{a_n\ln a_{n+1}}&amp;&gt;\frac{\ln a_{n+1}-\ln a_n}{\ln a_{n+1}}\\
&amp;=1-\frac{\ln a_n}{\ln a_{n+1}}.
\end{aligned}}</span> 令 <span class="tex-math tex-display">b_n=\ln a_n,</span> 则 <span class="tex-math">b_n&gt;0</span> 严格递增且 <span class="tex-math tex-display">b_n\to+\infty.</span> 记 <span class="tex-math tex-display">q_n=1-\frac{b_n}{b_{n+1}},\qquad 0&lt;q_n&lt;1.</span> 下面证明 <span class="tex-math tex-display">\sum_{n=1}^{\infty}q_n</span> 发散。</p>
<p>若反设 <span class="tex-math">\sum q_n</span> 收敛，则 <span class="tex-math tex-display">q_n\to 0.</span> 故存在 <span class="tex-math">n_0</span>，使得当 <span class="tex-math">n\ge n_0</span> 时， <span class="tex-math tex-display">0&lt;q_n\le\frac12.</span> 利用不等式 <span class="tex-math tex-display">-\ln(1-t)\le 2t,\qquad 0\le t\le\frac12,</span> 可得对任意 <span class="tex-math">N\ge n_0</span>， <span class="tex-math tex-display">\begin{aligned}
\ln\frac{b_{N+1}}{b_{n_0}}&amp;=\sum_{n=n_0}^{N}\ln\frac{b_{n+1}}{b_n}\\
&amp;=\sum_{n=n_0}^{N}-\ln(1-q_n)\\
&amp;\le 2\sum_{n=n_0}^{N}q_n\\
&amp;\le 2\sum_{n=n_0}^{\infty}q_n\\
&amp;&lt;\infty.
\end{aligned}</span> 右端与 <span class="tex-math">N</span> 无关，而左端因 <span class="tex-math tex-display">b_{N+1}\to+\infty</span> 而趋于 <span class="tex-math">+\infty</span>，矛盾。因此 <span class="tex-math tex-display">\sum_{n=1}^{\infty}q_n</span> 发散。</p>
<p>又由前面的积分放缩有 <span class="tex-math tex-display">u_n&gt;q_n,</span> 比较判别法推出 <span class="tex-math tex-display">\sum_{n=1}^{\infty}u_n</span> 发散。</p>
<p>综上， <span class="tex-math tex-display">\boxed{\{a_n\}\text{ 有界}\quad\Longleftrightarrow\quad\sum_{n=1}^{\infty}\frac{a_{n+1}-a_n}{a_n\ln a_{n+1}}\text{ 收敛}.}</span></p>
</div>
