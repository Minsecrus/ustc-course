---
title: "2019 年秋季学期数学分析 B1 期中试卷及参考解答"
---

# 2019 年秋季学期数学分析 B1 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2019-fall-midterm) / [答案](/math/mathematical-analysis-b1/2019-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2019-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（121 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2019-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2019-fall-midterm/2019-fall-midterm.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2019-fall-midterm-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2019-fall-midterm-2.pdf) · [🗂️ 原合集（第 8-9 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf)

</div>

## 一、（本题 36 分，每小题 6 分）计算题（给出必要的计算步骤）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设数列 <span class="tex-math">\{a_n\}</span> 为正的有界数列，求 <span class="tex-math">\displaystyle\lim_{n\to\infty}\frac{a_n}{a_1+a_2+\cdots+a_n}</span>。</p>
<p><strong>【解答】</strong> <strong>提示</strong>考虑如下几个数列： (1) <span class="tex-math">a_n=1</span>；(2) <span class="tex-math">a_n=\begin{cases}0^+,&amp;n=2k,\\1,&amp;n=2k-1;\end{cases}</span> (3) <span class="tex-math">a_n=\dfrac1n</span>；(4) <span class="tex-math">a_n=\dfrac1{n(n+1)}</span>；(5) <span class="tex-math">a_n=\dfrac1{n^2}</span>。</p>
<p><strong>解</strong>记 <span class="tex-math">S_n=a_1+a_2+\cdots+a_n</span>，则 <span class="tex-math">\{S_n\}</span> 单调递增。</p>
<p>① 若 <span class="tex-math">\{S_n\}</span> 无界，则 <span class="tex-math">S_n\to+\infty</span> <span class="tex-math">(n\to\infty)</span>，又 <span class="tex-math">\exists M&gt;0</span>，<span class="tex-math">|a_n|&lt;M</span>，故 <span class="tex-math tex-display">0&lt;\frac{a_n}{a_1+a_2+\cdots+a_n}&lt;\frac M{S_n}.</span> 由 <span class="tex-math">\displaystyle\lim_{n\to\infty}\frac M{S_n}=0</span> 及两边夹法则知， <span class="tex-math tex-display">\lim_{n\to\infty}\frac{a_n}{a_1+a_2+\cdots+a_n}=0.</span> ② 若 <span class="tex-math">\{S_n\}</span> 有界，则 <span class="tex-math">\{S_n\}</span> 收敛，记为 <span class="tex-math">S_n\to S</span> <span class="tex-math">(n\to\infty)</span>。则 <span class="tex-math tex-display">\lim_{n\to\infty}a_n=\lim_{n\to\infty}(S_n-S_{n-1})=S-S=0.</span> 综上， <span class="tex-math tex-display">\lim_{n\to\infty}\frac{a_n}{a_1+a_2+\cdots+a_n}=0.</span></p>
<p><strong>错解</strong>直接用夹逼定理，写出诸如 <span class="tex-math">\inf a_n&gt;0</span> 的式子，这显然是错误的（<span class="tex-math">\inf a_n\ge0</span>）。</p>
<p><strong>手写解答（孙旭磊）：</strong>设 <span class="tex-math">0&lt;a_n&lt;M</span>，<span class="tex-math">\forall\varepsilon&gt;0</span>，</p>
<p>① 若 <span class="tex-math">\exists\delta&gt;0</span>，有无穷多项 <span class="tex-math">a_k&gt;\delta</span>，则 <span class="tex-math">\exists n_0</span>，使 <span class="tex-math">a_i</span> <span class="tex-math">(i=1,\cdots,n_0)</span> 中有 <span class="tex-math">\left[\dfrac M{\varepsilon\delta}\right]+1</span> 项 <span class="tex-math">&gt;\delta</span>，则 <span class="tex-math">\forall n&gt;n_0</span>， <span class="tex-math tex-display">\frac{a_n}{a_1+a_2+\cdots+a_n}&lt;\frac M{\left(\left[\frac M{\varepsilon\delta}\right]+1\right)\delta}\le\varepsilon,</span> <span class="tex-math">\therefore\displaystyle\lim_{n\to\infty}\frac{a_n}{a_1+a_2+\cdots+a_n}=0</span>。</p>
<p>② 若 <span class="tex-math">\forall\delta&gt;0</span>，仅有有限项 <span class="tex-math">a_k&gt;\delta</span>，则 <span class="tex-math">\exists n_0</span>，使 <span class="tex-math">\forall n&gt;n_0</span>，有 <span class="tex-math">a_n\le\delta</span>。取 <span class="tex-math">\delta=\varepsilon a_1</span>，则 <span class="tex-math tex-display">\frac{a_n}{a_1+a_2+\cdots+a_n}&lt;\frac{\varepsilon a_1}{a_1}=\varepsilon,</span> <span class="tex-math">\therefore\displaystyle\lim_{n\to\infty}\frac{a_n}{a_1+a_2+\cdots+a_n}=0</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>若 <span class="tex-math">\displaystyle\lim_{x\to+\infty}\left(\sqrt{x^2+3x+2}+ax+b\right)=0</span>，求 <span class="tex-math">a,b</span> 的值。</p>
<p><strong>【解答】</strong> <strong>解 (1)</strong>显然 <span class="tex-math">a&lt;0</span>，否则 <span class="tex-math tex-display">\lim_{x\to+\infty}\left(\sqrt{x^2+3x+2}+ax+b\right)\ge\lim_{x\to+\infty}\sqrt{x^2+3x+2}=+\infty.</span> <span class="tex-math tex-display">\begin{align*}
\lim_{x\to+\infty}\left(\sqrt{x^2+3x+2}+ax+b\right)
&amp;=\lim_{x\to+\infty}\frac{(x^2+3x+2)-(ax+b)^2}{\sqrt{x^2+3x+2}-(ax+b)}\\
&amp;=\lim_{x\to+\infty}\frac{(1-a^2)x^2+(3-2ab)x+2-b^2}{\sqrt{x^2+3x+2}-(ax+b)}\cdots(*)\\
&amp;=\lim_{x\to+\infty}\frac{(1-a^2)+\dfrac{3-2ab}x+\dfrac{2-b^2}{x^2}}{\dfrac{\sqrt{x^2+3x+2}}{x^2}-\dfrac{ax+b}{x^2}}=0.
\end{align*}</span> 因为 <span class="tex-math tex-display">\begin{gather*}
\lim_{x\to+\infty}\left(\frac{\sqrt{x^2+3x+2}}{x^2}-\frac{ax+b}{x^2}\right)=0\\
\Rightarrow\lim_{x\to+\infty}\left((1-a^2)+\frac{3-2ab}x+\frac{2-b^2}{x^2}\right)=1-a^2=0\Rightarrow a=-1.
\end{gather*}</span> 其中已用到 <span class="tex-math">a&lt;0</span>。将 <span class="tex-math">a=-1</span> 代入式 <span class="tex-math">(*)</span>，得： <span class="tex-math tex-display">(*)=\lim_{x\to+\infty}\frac{(3+2b)+\dfrac{2-b^2}x}{\dfrac{\sqrt{x^2+3x+2}}x-\dfrac{-x+b}x}=\frac{3+2b}2=0\Rightarrow3+2b=0\Rightarrow b=-\frac32.</span> 经检验，<span class="tex-math">a=-1</span>，<span class="tex-math">b=-\dfrac32</span> 时，原式成立，故 <span class="tex-math">a=-1</span>，<span class="tex-math">b=-\dfrac32</span>。</p>
<p><strong>解 (2)</strong> <span class="tex-math tex-display">\lim_{x\to+\infty}\left(\sqrt{x^2+3x+2}+ax+b\right)=\lim_{x\to+\infty}\left[\left(\sqrt{x^2+3x+2}-x-\frac32\right)+\left((a+1)x+b+\frac32\right)\right]=0.</span> 注意到， <span class="tex-math tex-display">\lim_{x\to+\infty}\left(\sqrt{x^2+3x+2}-x-\frac32\right)=\lim_{x\to+\infty}\frac{-\frac14}{\sqrt{x^2+3x+2}+x+\frac32}=0.</span> 从而， <span class="tex-math tex-display">\lim_{x\to+\infty}\left((a+1)x+b+\frac32\right)=0\Rightarrow\begin{cases}a+1=0,\\b+\dfrac32=0\end{cases}\Rightarrow\begin{cases}a=-1,\\b=-\dfrac32.\end{cases}</span> 故 <span class="tex-math">a=-1</span>，<span class="tex-math">b=-\dfrac32</span>。</p>
<p><strong>解 (3)</strong>由带 Peano 余项的 Taylor 定理， <span class="tex-math tex-display">\sqrt{x^2+3x+2}=x\sqrt{1+\frac3x+\frac2{x^2}}=x\left(1+\frac12\left(\frac3x+\frac2{x^2}\right)+o\left(\frac3x+\frac2{x^2}\right)\right)=x+\frac32+o(1)\quad(x\to+\infty)</span> <span class="tex-math tex-display">\Rightarrow\lim_{x\to+\infty}\left(\sqrt{x^2+3x+2}+ax+b\right)=\lim_{x\to+\infty}\left(x+\frac32+ax+b\right)=0\Rightarrow\begin{cases}a=-1,\\b=-\dfrac32.\end{cases}</span></p>
<p><strong>说明</strong>进行分子有理化后，应当对分母进行讨论，这是非常重要的。另，式 <span class="tex-math">(*)</span> 分母趋于无穷，无法直接推出分子趋于 <span class="tex-math">0</span>，例如，<span class="tex-math">\displaystyle\lim_{x\to+\infty}\frac x{x^2}=0</span>，但分子趋于无穷。</p>
<p><strong>手写解答（孙旭磊）：</strong> <span class="tex-math tex-display">\begin{align*}
\text{原式}&amp;=\lim_{x\to+\infty}\left(x\sqrt{1+\frac3x+\frac2{x^2}}+ax+b\right)
=\lim_{x\to+\infty}\left(x\left(1+\frac3{2x}\right)+ax+b\right)\\
&amp;=\lim_{x\to+\infty}\left[(1+a)x+\left(\frac32+b\right)\right]=0\Rightarrow a=-1,\ b=-\frac32.
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">x_0</span> 处二阶可导，且 <span class="tex-math">f'(x_0)\ne0</span>，求 <span class="tex-math">\displaystyle\lim_{x\to x_0}\left[\frac1{f(x)-f(x_0)}-\frac1{(x-x_0)f'(x_0)}\right]</span>。</p>
<p><strong>【解答】</strong> <strong>解 (1)</strong>由带 Peano 余项的 Taylor 定理， <span class="tex-math tex-display">f(x)-f(x_0)=f'(x_0)(x-x_0)+\frac{f''(x_0)}2(x-x_0)^2+o((x-x_0)^2)\quad(x\to x_0),</span> <span class="tex-math tex-display">\frac1{f(x)-f(x_0)}-\frac1{(x-x_0)f'(x_0)}
=\frac{-\dfrac{f''(x_0)}2(x-x_0)^2+o((x-x_0)^2)}{(f'(x_0))^2(x-x_0)^2+o((x-x_0)^2)}
=\frac{-\dfrac{f''(x_0)}2+o(1)}{(f'(x_0))^2+o(1)}\quad(x\to x_0)</span> <span class="tex-math tex-display">\Rightarrow\lim_{x\to x_0}\left[\frac1{f(x)-f(x_0)}-\frac1{(x-x_0)f'(x_0)}\right]=-\frac{f''(x_0)}{2(f'(x_0))^2}.</span></p>
<p><strong>解 (2)</strong>由 L’Hospital 法则， <span class="tex-math tex-display">\begin{align*}
\lim_{x\to x_0}\left[\frac1{f(x)-f(x_0)}-\frac1{(x-x_0)f'(x_0)}\right]
&amp;=\lim_{x\to x_0}\frac{(x-x_0)f'(x_0)-(f(x)-f(x_0))}{(f(x)-f(x_0))(x-x_0)f'(x_0)}\\
&amp;=\lim_{x\to x_0}\frac{f'(x_0)-f'(x)}{f'(x_0)\bigl((f(x)-f(x_0))+(x-x_0)f'(x_0)\bigr)}\cdots(1)\\
&amp;=\lim_{x\to x_0}\frac{-\dfrac{f'(x)-f'(x_0)}{x-x_0}}{f'(x_0)\left(\dfrac{f(x)-f(x_0)}{x-x_0}+f'(x_0)\right)}\\
&amp;=-\frac{f''(x_0)}{2(f'(x_0))^2}\cdots(2)
\end{align*}</span> （原文如此：按 L’Hospital 法则，(1) 式及下一式分母中的 <span class="tex-math">(x-x_0)f'(x_0)</span>、<span class="tex-math">f'(x_0)</span> 应为 <span class="tex-math">(x-x_0)f'(x)</span>、<span class="tex-math">f'(x)</span>；因 <span class="tex-math">f'</span> 在 <span class="tex-math">x_0</span> 连续，不影响结果。）</p>
<p><strong>说明</strong>上式 (1) 用到 L’Hospital 法则，(2) 运用的是导数的定义。</p>
<p><strong>错解</strong>(1) 运用带 Lagrange 余项的 Taylor 定理；(2) 直接运用两次 L’Hospital 法则。出现上述错误的原因是，<span class="tex-math">f(x)</span> 在 <span class="tex-math">x_0</span> 处二阶可导只能说明 <span class="tex-math">f(x)</span> 在 <span class="tex-math">x_0</span> 附近存在一阶导数，但在 <span class="tex-math">x_0</span> 附近不一定存在二阶导数。</p>
<p><strong>手写解答（孙旭磊）：</strong> <span class="tex-math tex-display">\text{原式}=\lim_{x\to x_0}\frac{(x-x_0)f'(x_0)-[f(x)-f(x_0)]}{[f(x)-f(x_0)](x-x_0)f'(x_0)}
=\lim_{x\to x_0}\frac{[f'(x_0)x-f(x)]-[f'(x_0)x_0-f(x_0)]}{[f(x)-f(x_0)](x-x_0)f'(x_0)},</span> 以下同前（手稿注“同第 6 套 T3”）。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设由参数方程 <span class="tex-math">\begin{cases}x=\arctan t,\\y=\ln(1+t^2)\end{cases}</span> 确定 <span class="tex-math">y</span> 是 <span class="tex-math">x</span> 的函数，求 <span class="tex-math">\dfrac{\mathrm dy}{\mathrm dx}</span>，<span class="tex-math">\dfrac{\mathrm d^2y}{\mathrm dx^2}</span>。</p>
<p><strong>【解答】</strong> <strong>解</strong>由题意得， <span class="tex-math tex-display">\frac{\mathrm dx}{\mathrm dt}=\frac1{1+t^2},\qquad\frac{\mathrm dy}{\mathrm dt}=\frac{2t}{1+t^2}.</span> 故 <span class="tex-math tex-display">\frac{\mathrm dy}{\mathrm dx}=\frac{\mathrm dy}{\mathrm dt}\cdot\frac{\mathrm dt}{\mathrm dx}=\frac{2t}{1+t^2}\cdot(1+t^2)=2t,\qquad
\frac{\mathrm d^2y}{\mathrm dx^2}=\frac{\mathrm d}{\mathrm dt}\left(\frac{\mathrm dy}{\mathrm dx}\right)\cdot\frac{\mathrm dt}{\mathrm dx}=2(1+t^2).</span> （手写解答同：<span class="tex-math">\dfrac{\mathrm dy}{\mathrm dx}=\dfrac{\frac{2t}{1+t^2}}{\frac1{1+t^2}}=2t</span>，<span class="tex-math">\dfrac{\mathrm d^2y}{\mathrm dx^2}=2(1+t^2)</span>。）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设函数 <span class="tex-math">f(x)=x^2\ln(1-x^2)</span>，求当 <span class="tex-math">n&gt;2</span> 时，<span class="tex-math">f^{(n)}(0)</span> 的值。</p>
<p><strong>【解答】</strong> <strong>提示</strong>运用 Leibniz 公式。</p>
<p><strong>解</strong>由 Leibniz 公式， <span class="tex-math tex-display">(fg)^{(n)}=\sum_{k=0}^n\binom nkf^{(k)}g^{(n-k)},</span> <span class="tex-math tex-display">\bigl(\ln(1-x^2)\bigr)^{(n)}=\bigl(\ln(1+x)+\ln(1-x)\bigr)^{(n)}=(-1)^{n-1}(n-1)!(1+x)^{-n}-(n-1)!(1-x)^{-n},</span> <span class="tex-math tex-display">\begin{align*}
f^{(n)}(0)&amp;=\left.\left[x^2\bigl(\ln(1-x^2)\bigr)^{(n)}+\binom n12x\bigl(\ln(1-x^2)\bigr)^{(n-1)}+\binom n22\bigl(\ln(1-x^2)\bigr)^{(n-2)}\right]\right|_{x=0}\\
&amp;=n(n-1)(n-3)!\bigl((-1)^{n-3}-1\bigr)\\
&amp;=\begin{cases}\dfrac{2n!}{2-n},&amp;n=2k+2,\\0,&amp;n=2k+1\end{cases}\quad(k\in\mathbb N^*).
\end{align*}</span></p>
<p><strong>注意</strong>运用 Leibniz 公式时，不要遗漏二项式系数。</p>
<p><strong>手写解答（孙旭磊）：</strong> <span class="tex-math tex-display">f^{(n)}(0)=2\bigl[\ln(1-x^2)\bigr]^{(n-2)}_{x=0}=2\left[\frac{-2x}{1-x^2}\right]^{(n-3)}_{x=0}.</span> 设 <span class="tex-math">g(x)=\dfrac{2x}{x^2-1}</span>，则 <span class="tex-math">(x^2-1)g(x)=2x</span>， <span class="tex-math tex-display">(x^2-1)g^{(k)}(x)+k\cdot2xg^{(k-1)}(x)+k(k-1)g^{(k-2)}(x)=0,\quad k\ge2\text{ 时}.</span> 令 <span class="tex-math">x=0</span>，得 <span class="tex-math">g^{(k)}(0)=k(k-1)g^{(k-2)}(0)</span>。又 <span class="tex-math">\because g(0)=0</span>，<span class="tex-math">g'(0)=-2</span>， <span class="tex-math tex-display">\therefore g^{(k)}(0)=\begin{cases}0,&amp;k\text{ 为偶},\\-2\cdot k!,&amp;k\text{ 为奇},\end{cases}\qquad
\therefore f^{(n)}(0)=\begin{cases}0,&amp;n\text{ 为奇},\\-4\cdot(n-3)!,&amp;n\text{ 为偶}.\end{cases}</span> （原文如此：手稿第一步漏掉了二项式系数，<span class="tex-math">x^2</span> 的二阶导数项应为 <span class="tex-math">\binom n2\cdot2=n(n-1)</span>，故偶数 <span class="tex-math">n</span> 时应为 <span class="tex-math">-2n(n-1)(n-3)!=\dfrac{2n!}{2-n}</span>，与上面的解答一致。）</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>求极限 <span class="tex-math">\displaystyle\lim_{x\to0}\frac{\cos(\sin x)-\cos x}{x^4}</span>。</p>
<p><strong>【解答】</strong> <strong>解 (1)</strong>由带 Peano 余项的 Taylor 定理， <span class="tex-math tex-display">\begin{gather*}
\sin x=x-\frac1{3!}x^3+o(x^3)\quad(x\to0),\qquad
\cos x=1-\frac1{2!}x^2+\frac1{4!}x^4+o(x^4)\quad(x\to0),\\
\begin{aligned}
\cos(\sin x)&amp;=1-\frac1{2!}\left(x-\frac1{3!}x^3+o(x^3)\right)^2+\frac1{4!}(x+o(x))^4+o(x^4)\\
&amp;=1-\frac12x^2+\left(\frac16+\frac1{4!}\right)x^4+o(x^4)\quad(x\to0).
\end{aligned}
\end{gather*}</span> 故 <span class="tex-math tex-display">\lim_{x\to0}\frac{\cos(\sin x)-\cos x}{x^4}=\lim_{x\to0}\frac{\frac16x^4+o(x^4)}{x^4}=\frac16.</span></p>
<p><strong>解 (2)</strong>由题意得： <span class="tex-math tex-display">\begin{align*}
\lim_{x\to0}\frac{\cos(\sin x)-\cos x}{x^4}
&amp;=\lim_{x\to0}\frac{-2\sin\dfrac{\sin x+x}2\sin\dfrac{\sin x-x}2}{x^4}
=\lim_{x\to0}\frac{-2\left(\dfrac{\sin x+x}2\right)\left(\dfrac{\sin x-x}2\right)}{x^4}\\
&amp;=\lim_{x\to0}\frac{-(\sin^2x-x^2)}{2x^4}
=\lim_{x\to0}\frac{-\left(\left(x-\frac1{3!}x^3+o(x^3)\right)^2-x^2\right)}{2x^4}
=\lim_{x\to0}\frac{x^4}{6x^4}=\frac16.
\end{align*}</span></p>
<p><strong>说明</strong>(1) 运用四次 L’Hospital 法则，其中 75% 的同学算错了，25% 的同学得到了正确的答案；(2) 运用 Taylor 定理，其中 50% 的同学在展开时错了，一部分同学算得 <span class="tex-math">\dfrac1{3!}</span> 后算错了。</p>
<p><strong>手写解答（孙旭磊）：</strong> <span class="tex-math tex-display">\begin{align*}
\text{原式}&amp;=\lim_{x\to0}\frac{\left(1-\frac12\sin^2x+\frac1{24}\sin^4x\right)-\left(1-\frac12x^2+\frac1{24}x^4\right)}{x^4}\\
&amp;=\lim_{x\to0}\frac1{x^4}\left[-\frac12\left(x-\frac16x^3\right)^2+\frac1{24}x^4+\frac12x^2-\frac1{24}x^4\right]
=\lim_{x\to0}\frac1{x^4}\cdot\frac16x^4=\frac16.
\end{align*}</span></p>
</dd>
</dl>
</div>

## 二、（本题 12 分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">x=0</span> 处二阶可导，满足 <span class="tex-math">f(0)=0</span>，<span class="tex-math">f'(0)=1</span>，并且 <span class="tex-math">f(x)</span> 有反函数 <span class="tex-math">g(x)</span>，求 <span class="tex-math">f(x^2)</span> 和 <span class="tex-math">g(x^2)</span> 在 <span class="tex-math">x=0</span> 处的关于 <span class="tex-math">x</span> 的二阶导数的值。</p>
<p><strong>【解答】</strong> <strong>解</strong>由题意得， <span class="tex-math tex-display">\frac{\mathrm df(x^2)}{\mathrm dx}=2xf'(x^2),\qquad\frac{\mathrm d^2f(x^2)}{\mathrm dx^2}=2f'(x^2)+4x^2f''(x^2)\Rightarrow\left.\frac{\mathrm d^2f(x^2)}{\mathrm dx^2}\right|_{x=0}=2f'(0)=2.</span> 由于 <span class="tex-math">g(x)</span> 是 <span class="tex-math">f(x)</span> 的反函数，<span class="tex-math">g(0)=0</span>，<span class="tex-math">g'(0)=\dfrac1{f'(0)}=1</span>，故 <span class="tex-math tex-display">\frac{\mathrm d^2g(x^2)}{\mathrm dx^2}=2g'(x^2)+4x^2g''(x^2)\Rightarrow\left.\frac{\mathrm d^2g(x^2)}{\mathrm dx^2}\right|_{x=0}=2g'(0)=2.</span></p>
<p><strong>说明</strong>注意反函数的求导法则：<span class="tex-math">\dfrac{\mathrm df^{-1}(x)}{\mathrm dx}=\dfrac1{f'(f^{-1}(x))}</span> 而不是 <span class="tex-math">\dfrac1{f'(x)}</span>。</p>
</div>

## 三、（本题 18 分，每小题 6 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\alpha</span> 为实数，函数 <span class="tex-math">f(x)=\begin{cases}x^\alpha\sin\dfrac1x,&amp;x\ne0,\\0,&amp;x=0.\end{cases}</span> 解答下列问题：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>问当且仅当 <span class="tex-math">\alpha</span> 取何值时，<span class="tex-math">f(x)</span> 在 <span class="tex-math">x=0</span> 处连续，但不可导（需说明理由）？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>问当且仅当 <span class="tex-math">\alpha</span> 取何值时，<span class="tex-math">f(x)</span> 在 <span class="tex-math">x=0</span> 处可导，但导函数 <span class="tex-math">f'(x)</span> 在 <span class="tex-math">x=0</span> 处不连续（需说明理由）？</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>问当且仅当 <span class="tex-math">\alpha</span> 取何值时，<span class="tex-math">f(x)</span> 在 <span class="tex-math">x=0</span> 处可导，且导函数 <span class="tex-math">f'(x)</span> 在 <span class="tex-math">x=0</span> 处连续（需说明理由）？</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>解</strong>① <span class="tex-math">\alpha\le0</span> 时，<span class="tex-math">\displaystyle\lim_{x\to0}f(x)=\lim_{x\to0}x^\alpha\sin\frac1x</span> 不存在。</p>
<p>② <span class="tex-math">\alpha&gt;0</span> 时，<span class="tex-math">\displaystyle\lim_{x\to0}f(x)=\lim_{x\to0}x^\alpha\sin\frac1x=0</span>，<span class="tex-math">f(x)</span> 在 <span class="tex-math">x=0</span> 处连续。</p>
<p>③ <span class="tex-math">\alpha\le1</span> 时，<span class="tex-math">\displaystyle f'(0)=\lim_{x\to0}\frac{f(x)-f(0)}{x-0}=\lim_{x\to0}x^{\alpha-1}\sin\frac1x</span> 不存在，<span class="tex-math">f(x)</span> 在 <span class="tex-math">x=0</span> 处不可导。</p>
<p>④ <span class="tex-math">\alpha&gt;1</span> 时，<span class="tex-math">\displaystyle f'(0)=\lim_{x\to0}x^{\alpha-1}\sin\frac1x=0</span>，<span class="tex-math">f(x)</span> 在 <span class="tex-math">x=0</span> 处可导。 <span class="tex-math tex-display">f'(x)=\begin{cases}x^{\alpha-2}\left(\alpha x\sin\dfrac1x-\cos\dfrac1x\right),&amp;x\ne0,\\0,&amp;x=0.\end{cases}</span></p>
<p>⑤ <span class="tex-math">\alpha\le2</span> 时，<span class="tex-math">\displaystyle\lim_{x\to0}f'(x)=\lim_{x\to0}x^{\alpha-2}\left(\alpha x\sin\frac1x-\cos\frac1x\right)</span> 不存在，<span class="tex-math">f'(x)</span> 在 <span class="tex-math">x=0</span> 处不连续。</p>
<p>⑥ <span class="tex-math">\alpha&gt;2</span> 时，<span class="tex-math">\displaystyle\lim_{x\to0}f'(x)=\lim_{x\to0}x^{\alpha-2}\left(\alpha x\sin\frac1x-\cos\frac1x\right)=0=f'(0)</span>，<span class="tex-math">f'(x)</span> 在 <span class="tex-math">x=0</span> 处连续。</p>
<p>综上，</p>
<p>(1) 当且仅当 <span class="tex-math">\alpha\in(0,1]</span> 时，<span class="tex-math">f(x)</span> 在 <span class="tex-math">x=0</span> 处连续，但不可导；</p>
<p>(2) 当且仅当 <span class="tex-math">\alpha\in(1,2]</span> 时，<span class="tex-math">f(x)</span> 在 <span class="tex-math">x=0</span> 处可导，但导函数 <span class="tex-math">f'(x)</span> 在 <span class="tex-math">x=0</span> 处不连续；</p>
<p>(3) 当且仅当 <span class="tex-math">\alpha\in(2,+\infty)</span> 时，<span class="tex-math">f(x)</span> 在 <span class="tex-math">x=0</span> 处可导，且导函数 <span class="tex-math">f'(x)</span> 在 <span class="tex-math">x=0</span> 处连续。</p>
<p><strong>说明</strong>本题可能存在 <span class="tex-math">\alpha</span> 取非整数时，<span class="tex-math">x^\alpha</span> 存在性的问题。但我们一般认为，考察连续性是在其定义域内考虑。</p>
<p><strong>手写解答（孙旭磊）：</strong><span class="tex-math">\displaystyle f'(0)=\lim_{x\to0}\frac{f(x)}x=x^{\alpha-1}\sin\frac1x</span>。</p>
<p>(1) <span class="tex-math">\alpha\le1</span>。</p>
<p>(2) <span class="tex-math">x\ne0</span> 时，<span class="tex-math">f'(x)=\alpha x^{\alpha-1}\sin\dfrac1x+x^\alpha\cos\dfrac1x\cdot\left(-\dfrac1{x^2}\right)=x^{\alpha-1}\left(\alpha\sin\dfrac1x-\dfrac1x\cos\dfrac1x\right)</span>， <span class="tex-math">\displaystyle\lim_{x\to0}f'(x)\ne f'(0)=0\Rightarrow1&lt;\alpha\le2</span>。</p>
<p>(3) <span class="tex-math">\alpha&gt;2</span>。</p>
</div>

## 四、（本题 10 分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,b]</span> 上连续，<span class="tex-math">\{x_n\}</span> 是区间 <span class="tex-math">[a,b]</span> 上的点列，且 <span class="tex-math">\displaystyle\lim_{n\to\infty}f(x_n)=A</span>，证明：存在 <span class="tex-math">x_0\in[a,b]</span>，使得 <span class="tex-math">f(x_0)=A</span>。</p>
<p><strong>【解答】</strong> <strong>提示 (1)</strong>运用 Bolzano–Weierstrass 定理。</p>
<p><strong>证明 (1)</strong>由题意知，<span class="tex-math">a\le x_n\le b</span> <span class="tex-math">(n=1,2,\cdots)</span>，数列 <span class="tex-math">\{x_n\}</span> 有界。由 Bolzano–Weierstrass 定理得：<span class="tex-math">\{x_n\}</span> 存在收敛子列 <span class="tex-math">\{x_{n_k}\}</span>，记为 <span class="tex-math">x_{n_k}\to x_0</span> <span class="tex-math">(k\to\infty)</span>。又 <span class="tex-math">x_{n_k}\in[a,b]\Rightarrow x_0\in[a,b]</span>。由 <span class="tex-math">f(x)</span> 的连续性可知， <span class="tex-math tex-display">f(x_0)=f\left(\lim_{k\to\infty}x_{n_k}\right)=\lim_{k\to\infty}f(x_{n_k})=A.</span></p>
<p><strong>提示 (2)</strong>运用连续函数的介值定理。</p>
<p><strong>证明 (2)</strong>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,b]</span> 上的最大值和最小值分别为 <span class="tex-math">M,m</span>。则 <span class="tex-math">m\le f(x_n)\le M\Rightarrow m\le\displaystyle\lim_{n\to\infty}f(x_n)=A\le M</span>。由 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,b]</span> 上连续及介值定理知，<span class="tex-math">\exists x_0\in[a,b]</span>，使得 <span class="tex-math">f(x_0)=A</span>。</p>
<p><strong>证明 (3)</strong>用反证法。假设 <span class="tex-math">\forall x\in[a,b]</span>，<span class="tex-math">f(x)\ne A</span>，由 <span class="tex-math">f(x)</span> 的连续性及介值定理知，<span class="tex-math">f(x)&lt;A</span> 或 <span class="tex-math">f(x)&gt;A</span>，<span class="tex-math">\forall x\in[a,b]</span>。不妨设 <span class="tex-math">f(x)&lt;A</span>，<span class="tex-math">\forall x\in[a,b]</span>。则 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,b]</span> 上的最大值 <span class="tex-math">M&lt;A</span>，从而， <span class="tex-math tex-display">f(x_n)\le M\Rightarrow\lim_{n\to\infty}f(x_n)=A\le M,</span> 矛盾！故假设不成立，即，<span class="tex-math">\exists x_0\in[a,b]</span>，<span class="tex-math">f(x_0)=A</span>。</p>
<p><strong>手写解答（孙旭磊）：</strong>若 <span class="tex-math">\exists x_1,x_2\in[a,b]</span>，<span class="tex-math">(f(x_1)-A)(f(x_2)-A)&lt;0</span>，则 <span class="tex-math">\exists x_0</span> 介于 <span class="tex-math">x_1,x_2</span> 之间，<span class="tex-math">f(x_0)=A</span>。否则，不妨设 <span class="tex-math">f(x)\ge A</span>。<span class="tex-math">\because\forall\varepsilon&gt;0</span>，<span class="tex-math">\exists n_0&gt;0</span>，<span class="tex-math">\forall n&gt;n_0</span>，<span class="tex-math">|f(x_n)-A|&lt;\varepsilon\Rightarrow A\le f(x_n)&lt;A+\varepsilon</span>，<span class="tex-math">\therefore\inf\{f(x_n)\}=A</span>（否则，设 <span class="tex-math">\inf\{f(x_n)\}=m&gt;A</span>，取 <span class="tex-math">\varepsilon=m-A</span>，则 <span class="tex-math">\forall n</span>，<span class="tex-math">f(x_n)\ge A+\varepsilon</span>，矛盾）。取收敛子列 <span class="tex-math">\{x_{n_k}\}</span>， <span class="tex-math tex-display">f\Bigl(x_0=\lim_{k\to\infty}x_{n_k}\Bigr)=\lim_{k\to\infty}f(x_{n_k})=\lim_{n\to\infty}f(x_n)=A.</span></p>
</div>

## 五、（本题 12 分，每小题 6 分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(x)</span> 在区间 <span class="tex-math">[a,+\infty)</span> <span class="tex-math">(a&gt;0)</span> 上有有界的导函数，证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,+\infty)</span> 上一致连续；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>函数 <span class="tex-math">\dfrac{f(x)}x</span> 在 <span class="tex-math">[a,+\infty)</span> 上一致连续。</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) <strong>证明</strong>由 <span class="tex-math">f'(x)</span> 有界知，<span class="tex-math">\exists M_1&gt;0</span>，使得 <span class="tex-math">|f'(x)|\le M_1</span>。</p>
<p>对 <span class="tex-math">\forall\varepsilon&gt;0</span>，取 <span class="tex-math">\delta=\dfrac\varepsilon{M_1}</span>，对 <span class="tex-math">\forall x_1,x_2\in[a,+\infty)</span>，<span class="tex-math">|x_1-x_2|&lt;\delta</span>，不妨 <span class="tex-math">0\le x_2-x_1&lt;\delta</span>。由 Lagrange 中值定理知，<span class="tex-math">\exists\xi\in(x_1,x_2)</span>，使得 <span class="tex-math tex-display">|f(x_1)-f(x_2)|=|f'(\xi)|\cdot|x_1-x_2|&lt;M_1\cdot\frac\varepsilon{M_1}=\varepsilon.</span> 故 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,+\infty)</span> 上一致连续。</p>
<p>(2) <strong>提示 (1)</strong>运用一致连续的定义。</p>
<p><strong>证明 (1)</strong>一、先证 <span class="tex-math">\dfrac{f(x)}x</span> <span class="tex-math">(x\ge a)</span> 有界。 <span class="tex-math tex-display">\left|\frac{f(x)}x\right|=\left|\frac{f(x)-f(a)}{x-a}\cdot\frac{x-a}x+\frac{f(a)}x\right|\le\left|\frac{f(x)-f(a)}{x-a}\right|+\left|\frac{f(a)}x\right|=|f'(\xi)|+\left|\frac{f(a)}x\right|,</span> 其中由 Lagrange 中值定理，<span class="tex-math">\xi\in(a,x)</span> 使得 <span class="tex-math">f(x)-f(a)=f'(\xi)(x-a)</span>。由于 <span class="tex-math">\left|\dfrac{f(a)}x\right|</span> 随 <span class="tex-math">x</span> 单调递减，故有界，从而 <span class="tex-math">\exists M_2&gt;0</span>，使得 <span class="tex-math">\left|\dfrac{f(x)}x\right|\le M_2</span>，<span class="tex-math">\forall x\in[a,+\infty)</span>。</p>
<p>二、再证 <span class="tex-math">\dfrac{f(x)}x</span> 在 <span class="tex-math">[a,+\infty)</span> 上一致连续。</p>
<p>对 <span class="tex-math">\forall\varepsilon&gt;0</span>，取 <span class="tex-math">\varepsilon_1=\dfrac\varepsilon2\cdot a</span>，由 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,+\infty)</span> 上一致连续知，<span class="tex-math">\exists\delta_1&gt;0</span>，使得 <span class="tex-math">\forall x_1,x_2\in[a,+\infty)</span>，<span class="tex-math">|x_1-x_2|&lt;\delta_1</span>，均有 <span class="tex-math">|f(x_1)-f(x_2)|&lt;\varepsilon_1</span>。再取 <span class="tex-math">\delta_2=\dfrac\varepsilon2\cdot\dfrac a{M_2}</span>，<span class="tex-math">\delta=\min\{\delta_1,\delta_2\}</span>，则 <span class="tex-math">\forall x_1,x_2\in[a,+\infty)</span>，<span class="tex-math">|x_1-x_2|&lt;\delta</span>， <span class="tex-math tex-display">\begin{align*}
\left|\frac{f(x_1)}{x_1}-\frac{f(x_2)}{x_2}\right|
&amp;=\left|\frac{x_2f(x_1)-x_1f(x_2)}{x_1x_2}\right|=\left|\frac{(x_1+x_2-x_1)f(x_1)-x_1f(x_2)}{x_1x_2}\right|\\
&amp;=\left|\frac{x_1(f(x_1)-f(x_2))}{x_1x_2}+\frac{(x_2-x_1)f(x_1)}{x_1x_2}\right|
\le\left|\frac{f(x_1)-f(x_2)}{x_2}\right|+\left|\frac{f(x_1)}{x_1}\cdot\frac{x_2-x_1}{x_2}\right|\\
&amp;&lt;\frac{\varepsilon_1}a+M_2\cdot\frac{\delta_2}a=\frac{\frac\varepsilon2\cdot a}a+M_2\cdot\frac{\frac\varepsilon2\cdot\frac a{M_2}}a=\varepsilon.
\end{align*}</span> 故 <span class="tex-math">\dfrac{f(x)}x</span> 在 <span class="tex-math">[a,+\infty)</span> 上一致连续。</p>
<p><strong>提示 (2)</strong>运用 (1) 中导函数有界与一致连续的关系。</p>
<p><strong>证明 (2)</strong>一、先证 <span class="tex-math">\dfrac{f(x)}x</span> <span class="tex-math">(x\ge a)</span> 有界（同上），从而 <span class="tex-math">\exists M_2&gt;0</span>，使得 <span class="tex-math">\left|\dfrac{f(x)}x\right|\le M_2</span>，<span class="tex-math">\forall x\in[a,+\infty)</span>。</p>
<p>二、再证 <span class="tex-math">\left(\dfrac{f(x)}x\right)'</span> <span class="tex-math">(x\ge a)</span> 有界。 <span class="tex-math tex-display">\left|\left(\frac{f(x)}x\right)'\right|=\left|\frac{f'(x)\cdot x-f(x)}{x^2}\right|=\frac1x\cdot\left|f'(x)-\frac{f(x)}x\right|\le\frac1a\left(|f'(x)|+\left|\frac{f(x)}x\right|\right).</span> 由 <span class="tex-math">|f'(x)|\le M_1</span>，<span class="tex-math">\left|\dfrac{f(x)}x\right|\le M_2</span> 知，<span class="tex-math">\exists M_3&gt;0</span>，使得 <span class="tex-math">\left|\left(\dfrac{f(x)}x\right)'\right|\le M_3</span>。</p>
<p>三、最后证 <span class="tex-math">\dfrac{f(x)}x</span> 一致连续。由 <span class="tex-math">\left(\dfrac{f(x)}x\right)'</span> 有界及 (1) 的结论（将 (1) 的结论作用于 <span class="tex-math">\dfrac{f(x)}x</span>）知，<span class="tex-math">\dfrac{f(x)}x</span> <span class="tex-math">(x\ge a)</span> 一致连续。</p>
<p><strong>说明</strong>(二) 中“<span class="tex-math">\left|\dfrac{f(x)}{x^2}\right|</span> 有界”可通过 <span class="tex-math">\displaystyle\lim_{x\to+\infty}\frac{f(x)}{x^2}=\lim_{x\to+\infty}\frac{f'(x)}x=0</span> 来证明。</p>
<p><strong>错解 (1)</strong> <span class="tex-math tex-display">\begin{gather*}
\lim_{x\to x_0}\left|\frac{f(x)-f(x_0)}{x-x_0}\right|=|f'(x_0)|\le M\\
\Rightarrow\forall\varepsilon&gt;0,\ \delta=\frac\varepsilon{M+1},\ \forall|x-x_0|&lt;\delta,\ |f(x)-f(x_0)|&lt;(M+1)\delta=\varepsilon.
\end{gather*}</span> 故 <span class="tex-math">f(x)</span> 一致连续。</p>
<p><strong>分析</strong>此处固定了 <span class="tex-math">x_0</span>，忽略了一致连续中 <span class="tex-math">x_1,x_2</span> 两者均具有任意性。</p>
<p><strong>手写解答（孙旭磊）：</strong>(1) <span class="tex-math">\forall\varepsilon&gt;0</span>，记 <span class="tex-math">\delta=\max\{|f'(x)|\}</span>，<span class="tex-math">\forall x_1,x_2\ge a</span> 且 <span class="tex-math">|x_1-x_2|&lt;\dfrac\varepsilon\delta</span>，有 <span class="tex-math tex-display">|f(x_1)-f(x_2)|=|f'(\xi)(x_1-x_2)|=|f'(\xi)|\cdot|x_1-x_2|&lt;\varepsilon.</span> (2) <span class="tex-math">\dfrac{|f(x)|}x\le\dfrac{|f'(\xi)|(x-a)+|f(a)|}x\le|f'(\xi)|+\dfrac{|f(a)|}a&lt;K</span>（有界）， <span class="tex-math tex-display">\begin{align*}
\left|\frac{f(x_1)}{x_1}-\frac{f(x_2)}{x_2}\right|
&amp;=\frac{|x_2f(x_1)-x_1f(x_2)|}{x_1x_2}=\frac{|(x_2-x_1)(f(x_1)-f(x_2))+(x_2f(x_2)-x_1f(x_1))|}{x_1x_2}\\
&amp;\le\frac{(x_1-x_2)^2|f'(\xi_1)|}{x_1x_2}+\frac{|f(\xi_2)+\xi_2f'(\xi_2)|\cdot|x_1-x_2|}{x_1x_2}\\
&amp;\le|x_1-x_2|\cdot\left(\frac{|x_1-x_2|\cdot M}{a^2}+\frac{|f(\xi_2)|+\xi_2|f'(\xi_2)|}{a\xi_2}\right)\\
&amp;&lt;\frac{\delta^2M}{a^2}+\frac{\delta K}a+\frac{\delta M}a&lt;\varepsilon\quad(\exists\delta).
\end{align*}</span></p>
</div>

## 六、（本题 12 分，每小题 6 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,+\infty)</span> 上一阶可导，<span class="tex-math">f(0)=1</span>，<span class="tex-math">f'(x)&lt;f(x)</span>，证明：当 <span class="tex-math">x&gt;0</span> 时，<span class="tex-math">f(x)&lt;e^x</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,+\infty)</span> 上二阶可导，<span class="tex-math">f(0)=1</span>，<span class="tex-math">f'(0)\le1</span>，<span class="tex-math">f''(x)&lt;f(x)</span>，证明：当 <span class="tex-math">x&gt;0</span> 时，<span class="tex-math">f(x)&lt;e^x</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>证明 (1)</strong>. 设 <span class="tex-math">g(x)=e^{-x}f(x)</span>，则有 <span class="tex-math">g(0)=1</span>，<span class="tex-math">g'(x)=e^{-x}(f'(x)-f(x))&lt;0</span>，故 <span class="tex-math">x&gt;0</span> 时，有 <span class="tex-math tex-display">g(x)&lt;g(0)=1\Rightarrow e^{-x}f(x)&lt;1\Rightarrow f(x)&lt;e^x.</span> 2. 设 <span class="tex-math">h(x)=e^x(f'(x)-f(x))</span>，则有 <span class="tex-math">h(0)=f'(0)-f(0)\le0</span>，<span class="tex-math">h'(x)=e^x(f''(x)-f(x))&lt;0</span>，故 <span class="tex-math">x&gt;0</span> 时，有 <span class="tex-math tex-display">\begin{gather*}
h(x)&lt;h(0)\le0\Rightarrow e^x(f'(x)-f(x))&lt;0\\
\Rightarrow g'(x)=e^{-x}(f'(x)-f(x))&lt;0\Rightarrow g(x)&lt;g(0)=1\Rightarrow f(x)&lt;e^x.
\end{gather*}</span></p>
<p><strong>证明 (2)</strong>. 设 <span class="tex-math">g(x)=f(x)-e^x</span>，则有 <span class="tex-math">g(0)=0</span>，<span class="tex-math">g'(x)=f'(x)-e^x&lt;f(x)-e^x=g(x)\Rightarrow g'(0)&lt;0</span>。故 <span class="tex-math">\exists\delta&gt;0</span>，使得 <span class="tex-math">\forall x\in(0,\delta)</span>，<span class="tex-math">g(x)&lt;0</span>。</p>
<p>用反证法。假设 <span class="tex-math">\exists x'&gt;0</span>，使得 <span class="tex-math">f(x')\ge e^{x'}</span>，取其中最小的记作 <span class="tex-math">x_0(&gt;0)</span>，<span class="tex-math">g(x_0)=0</span>。则在 <span class="tex-math">(0,x_0)</span> 上，有 <span class="tex-math">g'(x)&lt;g(x)&lt;0</span>，而 <span class="tex-math">g(0)=g(x_0)=0</span>，由 Rolle 定理知，<span class="tex-math">\exists\xi\in(0,x_0)</span>，使得 <span class="tex-math">g'(\xi)=0</span>，矛盾！</p>
<p>2. <span class="tex-math">g(0)=0</span>，<span class="tex-math">g'(0)\le0</span>，<span class="tex-math">g''(0)=f''(0)-1&lt;f(0)-1=0</span>，故 <span class="tex-math">\exists\delta&gt;0</span>，使得 <span class="tex-math">\forall x\in(0,\delta)</span>，<span class="tex-math">g(x)&lt;0</span>。</p>
<p>用反证法。假设 <span class="tex-math">\exists x'&gt;0</span>，使得 <span class="tex-math">f(x')\ge e^{x'}</span>，取其中最小的记作 <span class="tex-math">x_0(&gt;0)</span>，<span class="tex-math">g(x_0)=0</span>。则在 <span class="tex-math">(0,x_0)</span> 上，有 <span class="tex-math">g''(x)&lt;g(x)&lt;0\Rightarrow g'(x)&lt;g'(0)\le0</span>，而 <span class="tex-math">g(0)=g(x_0)=0</span>，由 Rolle 定理知，<span class="tex-math">\exists\xi\in(0,x_0)</span>，使得 <span class="tex-math">g'(\xi)=0</span>，矛盾！</p>
<p><strong>证明 (3)</strong>只对第 2 问作出解答。</p>
<p>设 <span class="tex-math">g(x)=e^{-x}(f'(x)+f(x))</span>，则有 <span class="tex-math">g(0)\le2</span>，<span class="tex-math">g'(x)=e^{-x}(f''(x)-f(x))&lt;0</span>，故 <span class="tex-math">x&gt;0</span> 时，有 <span class="tex-math tex-display">g(x)&lt;g(0)\le2\Rightarrow f'(x)+f(x)&lt;2e^x.</span> 设 <span class="tex-math">h(x)=e^xf(x)-e^{2x}</span>，则有 <span class="tex-math">h(0)=0</span>，<span class="tex-math">h'(x)=e^x(f(x)+f'(x)-2e^x)&lt;0</span>，故 <span class="tex-math">x&gt;0</span> 时，有 <span class="tex-math tex-display">h(x)&lt;h(0)=0\Rightarrow f(x)&lt;e^x.</span></p>
<p><strong>错解</strong>设 <span class="tex-math">g(x)=\dfrac{e^x}{f(x)}</span>，<span class="tex-math">g(0)=1</span>，<span class="tex-math">g'(x)=\dfrac{e^x(f(x)-f'(x))}{f^2(x)}&gt;0\Rightarrow g(x)&gt;g(0)=1\Rightarrow f(x)&lt;e^x</span>。</p>
<p><strong>分析</strong><span class="tex-math">f(x)</span> 出现在分母上，但其是否会取零值是不确定的。</p>
<p><strong>手写解答（孙旭磊）：</strong>(1) <span class="tex-math">g(x)=e^{-x}f(x)</span>，<span class="tex-math">g'(x)=-e^{-x}(f(x)-f'(x))&lt;0</span>，<span class="tex-math">g(x)\downarrow</span>，<span class="tex-math">g(x)&lt;g(0)=1\Rightarrow f(x)&lt;e^x</span>。</p>
<p>(2) <span class="tex-math">g(x)=e^{-x}(f(x)+f'(x))</span>，<span class="tex-math">g'(x)=-e^{-x}(f(x)-f''(x))&lt;0</span>，<span class="tex-math">g(x)&lt;g(0)\le2\Rightarrow f(x)+f'(x)\le2e^x</span>，<span class="tex-math">h(x)=e^x(f(x)-e^x)&lt;h(0)=0</span>，<span class="tex-math">\therefore f(x)&lt;e^x</span>。</p>
</div>
