---
title: "2018 年秋季学期数学分析 B1 期末试卷及参考解答"
---

# 2018 年秋季学期数学分析 B1 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2018-fall-final) / [答案](/math/mathematical-analysis-b1/2018-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2018-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（96 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2018-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2018-fall-final/2018-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2018-fall-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2018-fall-final-2.pdf) · [🗂️ 原合集（第 28-29 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf) · [🗂️ 原合集（第 7 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-final-hard-problems-solutions.pdf)

</div>

## 一、（本题 10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)=\dfrac{e^x}{1-x}</span>。求 <span class="tex-math">f^{(n)}(0)</span>。</p>
<p><strong>【解答】</strong> <strong>解</strong><span class="tex-math">e^x</span> 的幂级数展开为 <span class="tex-math">e^x=\sum_{n=0}^\infty\frac1{n!}x^n</span>，<span class="tex-math">\frac1{1-x}</span> 的幂级数展开为 <span class="tex-math">\frac1{1-x}=\sum_{n=0}^\infty x^n</span>。根据级数的 Cauchy 乘积，有 <span class="tex-math tex-display">f(x)=\frac{e^x}{1-x}=\sum_{n=0}^\infty c_nx^n,</span> 其中 <span class="tex-math tex-display">c_n=\sum_{k=0}^n\frac1{k!}.</span> （6 分）</p>
<p>根据幂级数的知识，应有 <span class="tex-math">c_n=\frac{f^{(n)}(0)}{n!}</span>。故， <span class="tex-math tex-display">f^{(n)}(0)=n!\sum_{k=0}^n\frac1{k!}.</span> （10 分）</p>
<p><strong>解法 2</strong>显然在 <span class="tex-math">0</span> 的一个小邻域内，<span class="tex-math">f(x)</span> 有任意阶导数。对 <span class="tex-math">(1-x)f(x)=e^x</span> 两边求 <span class="tex-math">n</span> 阶导数，得 <span class="tex-math tex-display">(1-x)f^{(n)}(x)-nf^{(n-1)}(x)=e^x.</span> 特别有 <span class="tex-math tex-display">f^{(n)}(0)=1+nf^{(n-1)}(0).\tag*{（6 分）}</span> 注意到 <span class="tex-math">f(0)=1</span>，利用上式可归纳可证明 <span class="tex-math tex-display">f^{(n)}(0)=n!\sum_{k=0}^n\frac1{k!}.</span> （10 分）</p>
<p><strong>手写解答（孙旭磊）：</strong><span class="tex-math">(1-x)f(x)=e^x</span>，<span class="tex-math">f(0)=1</span>。两边求 <span class="tex-math">n</span> 次导，<span class="tex-math">(1-x)f^{(n)}(x)-nf^{(n-1)}(x)=e^x</span>，故 <span class="tex-math">f^{(n)}(0)-nf^{(n-1)}(0)=1</span>， <span class="tex-math tex-display">\begin{align*}
\therefore f^{(n)}(0)&amp;=nf^{(n-1)}(0)+1=1+n\bigl(1+(n-1)f^{(n-2)}(0)\bigr)\\
&amp;=\cdots=1+n+n(n-1)+\cdots+n(n-1)\cdots3\cdot2+n!f^{(0)}(0)
=\sum_{k=0}^n\frac{n!}{k!}.
\end{align*}</span></p>
</div>

## 二、（本题 20 分，每小题 5 分）求积分和不定积分

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int\frac1{1+e^{2x}}\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{aligned}
\int\frac1{1+e^{2x}}\,\mathrm{d}x
&amp;=\int\left(1-\frac{e^{2x}}{1+e^{2x}}\right)\,\mathrm{d}x
=x-\int\frac{e^{2x}}{1+e^{2x}}\,\mathrm{d}x\\
&amp;=x-\frac12\int\bigl(\ln(1+e^{2x})\bigr)'\,\mathrm{d}x
=x-\frac12\ln(1+e^{2x})+C.
\end{aligned}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int\frac1{x^3+x^2-x-1}\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{aligned}
\int\frac1{x^3+x^2-x-1}\,\mathrm{d}x
&amp;=\int\frac1{(x+1)^2(x-1)}\,\mathrm{d}x
=\int\left[\frac14\left(\frac1{x-1}-\frac1{x+1}\right)-\frac1{2(x+1)^2}\right]\,\mathrm{d}x\\
&amp;=\frac14\ln\frac{x-1}{x+1}+\frac12\frac1{x+1}+C.
\end{aligned}</span> （原文如此；对数内应加绝对值，即 <span class="tex-math">\frac14\ln\left|\frac{x-1}{x+1}\right|</span>。）</p>
<p><strong>注意</strong>，不写常数 <span class="tex-math">C</span> 扣 1 分。</p>
<p><strong>手写解答（孙旭磊）：</strong> <span class="tex-math tex-display">\begin{aligned}
\int\frac{\,\mathrm{d}x}{(x-1)(x+1)^2}
&amp;=\frac14\int\left(\frac1{x-1}-\frac{x+3}{(x+1)^2}\right)\,\mathrm{d}x
=\frac14\int\left(\frac1{x-1}-\frac1{x+1}-\frac2{(x+1)^2}\right)\,\mathrm{d}x\\
&amp;=\frac14\left[\ln(x-1)-\ln(x+1)+\frac2{x+1}\right]+C.
\end{aligned}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^1x\arctan x\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{aligned}
\int_0^1x\arctan x\,\mathrm{d}x
&amp;=\left.\frac12x^2\arctan x\right|_0^1-\int_0^1\frac12x^2\cdot\frac1{1+x^2}\,\mathrm{d}x
=\frac\pi8-\frac12\int_0^1\left(1-\frac1{1+x^2}\right)\,\mathrm{d}x\\
&amp;=\frac\pi8-\frac12\left(1-\frac\pi4\right)=\frac{\pi-2}4.
\end{aligned}</span></p>
<p><strong>手写解答（孙旭磊）：</strong> <span class="tex-math tex-display">\begin{aligned}
\text{原式}&amp;=\frac12\int_0^1\arctan x\,\mathrm{d}(x^2)=\left.\frac12x^2\arctan x\right|_0^1-\frac12\int_0^1\frac{x^2}{1+x^2}\,\mathrm{d}x
=\frac\pi8-\frac12\left(\int_0^1\,\mathrm{d}x-\int_0^1\frac1{1+x^2}\,\mathrm{d}x\right)\\
&amp;=\frac\pi8-\left.\frac12(x-\arctan x)\right|_0^1=\frac\pi4-\frac12.
\end{aligned}</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_1^{+\infty}\frac1{x\sqrt{x-1}}\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 作变换 <span class="tex-math">t=\sqrt{x-1}</span>，有 <span class="tex-math tex-display">\int_1^{+\infty}\frac1{x\sqrt{x-1}}\,\mathrm{d}x=\int_0^{+\infty}\frac1{(1+t^2)t}\cdot2t\,\mathrm{d}t=\left.2\arctan t\right|_0^{+\infty}=\pi.</span></p>
<p><strong>手写解答（孙旭磊）：</strong>令 <span class="tex-math">t=\sqrt{x-1}</span>，<span class="tex-math">x=t^2+1</span>， <span class="tex-math tex-display">\text{原式}=\int_0^{+\infty}\frac{2t\,\mathrm{d}t}{(t^2+1)t}=2\int_0^{+\infty}\frac{\,\mathrm{d}t}{t^2+1}=\left.2\arctan t\right|_0^{+\infty}=\pi.</span></p>
</dd>
</dl>
</div>

## 三、（本题 20 分，每小题 10 分）求解下面的微分方程

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">(1+x^2)y''+2xy'=x</span> 的通解。</p>
<p><strong>【解答】</strong> <strong>解</strong>原方程可写为 <span class="tex-math">\bigl((1+x^2)y'\bigr)'=x</span>。故， <span class="tex-math tex-display">(1+x^2)y'=\frac12x^2+C_1.</span> 因此 <span class="tex-math tex-display">y'=\frac12\cdot\frac{x^2}{1+x^2}+\frac{C_0}{1+x^2}=\frac12-\frac12\frac1{1+x^2}+\frac{C_0}{1+x^2}.</span> 故， <span class="tex-math tex-display">y=\frac12x+C_1+C_2\arctan x.</span></p>
<p><strong>手写解答（孙旭磊）：</strong> <span class="tex-math tex-display">\begin{gathered}
\bigl((1+x^2)y'\bigr)'=x,\qquad(1+x^2)y'=\frac12x^2+\frac C2,\\
y'=\frac12\cdot\frac{x^2+C}{x^2+1}=\frac12\left(1+\frac{C'}{x^2+1}\right),\qquad
y=\frac12x+C_1\arctan x+C_2.
\end{gathered}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">y''-3y'+2y=2x-3</span> 的通解。</p>
<p><strong>【解答】</strong> <strong>解</strong>相应的齐次方程 <span class="tex-math">y''-3y'+2y=0</span> 的特征方程为 <span class="tex-math">\lambda^2-3\lambda+2=0</span>，有两个实根 <span class="tex-math">\lambda_1=1</span> 和 <span class="tex-math">\lambda_2=2</span>。故，齐次方程的通解为 <span class="tex-math">y=C_1e^x+C_2e^{2x}</span>。显然 <span class="tex-math">y=x</span> 是原方程的一个特解。故，原方程的通解为 <span class="tex-math tex-display">y=C_1e^x+C_2e^{2x}+x.</span></p>
<p><strong>手写解答（孙旭磊）：</strong>令 <span class="tex-math">z\triangleq y'-y</span>，则 <span class="tex-math">z'-2z=2x-3</span>。</p>
</dd>
</dl>
</div>

## 四、（本题 10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 是 <span class="tex-math">[0,1]</span> 上连续函数。求证： <span class="tex-math tex-display">\int_0^\pi xf(|\cos x|)\,\mathrm{d}x=\pi\int_0^{\frac\pi2}f(|\cos x|)\,\mathrm{d}x.</span></p>
<p><strong>【解答】</strong> <strong>证明</strong> <span class="tex-math tex-display">\int_0^\pi xf(|\cos x|)\,\mathrm{d}x=\int_0^{\frac\pi2}xf(|\cos x|)\,\mathrm{d}x+\int_{\frac\pi2}^\pi xf(|\cos x|)\,\mathrm{d}x.</span> 对上式右边第二个积分作变换 <span class="tex-math">t=\pi-x</span>，得 <span class="tex-math tex-display">\begin{aligned}
\int_{\frac\pi2}^\pi xf(|\cos x|)\,\mathrm{d}x
&amp;=-\int_{\frac\pi2}^0(\pi-t)f(|\cos t|)\,\mathrm{d}t=\int_0^{\frac\pi2}(\pi-t)f(|\cos t|)\,\mathrm{d}t\\
&amp;=\int_0^{\frac\pi2}(\pi-x)f(|\cos x|)\,\mathrm{d}x.
\end{aligned}</span> 于是 <span class="tex-math tex-display">\int_0^\pi xf(|\cos x|)\,\mathrm{d}x=\pi\int_0^{\frac\pi2}f(|\cos x|)\,\mathrm{d}x.</span></p>
<p><strong>手写解答（孙旭磊）：</strong> <span class="tex-math tex-display">\text{LHS}=\int_0^{\frac\pi2}xf(|\cos x|)\,\mathrm{d}x+\int_{\frac\pi2}^\pi xf(|\cos x|)\,\mathrm{d}x
=\int_0^{\frac\pi2}xf(|\cos x|)\,\mathrm{d}x+\int_0^{\frac\pi2}(\pi-x)f(|\cos x|)\,\mathrm{d}x=\text{RHS}.</span></p>
</div>

## 五、（本题 10 分）

<div class="exam-body" v-pre>
<p>研究函数项级数 <span class="tex-math">\displaystyle\sum_{n=1}^\infty\frac{(x-1)^2}{n^x}</span> 在区间 <span class="tex-math">(1,+\infty)</span> 上是否一致收敛。</p>
<p><strong>【解答】</strong> <strong>解</strong>函数 <span class="tex-math">u_n(x)=\frac{(x-1)^2}{n^x}</span> 的导数为 <span class="tex-math">u_n'(x)=\frac{(x-1)(2-(x-1)\ln n)}{n^x}</span>，当 <span class="tex-math">n\ge2</span> 时，它在 <span class="tex-math">\left(1,1+\frac2{\ln n}\right)</span> 为正，在 <span class="tex-math">\left(1+\frac2{\ln n},+\infty\right)</span> 为负。因此 <span class="tex-math">u_n(x)</span> 在 <span class="tex-math">x=1+\frac2{\ln n}</span> 取最大值 <span class="tex-math tex-display">\frac4{n^{1+\frac2{\ln n}}\cdot\ln^2n}&lt;\frac4{n\ln^2n}.</span> 因为级数 <span class="tex-math">\sum_{n=2}^\infty\frac1{n\ln^2n}</span> 收敛，所以根据 Weierstrass 判别法可知 <span class="tex-math">\sum_{n=1}^\infty\frac{(x-1)^2}{n^x}</span> 在区间 <span class="tex-math">(1,+\infty)</span> 上一致收敛。</p>
<p><strong>注意</strong>，只写出一致收敛的结论而不证明，或证明完全错误都得 2 分。</p>
<p><strong>手写解答（孙旭磊）：</strong>一致收敛。令 <span class="tex-math">x=1+\alpha</span>。由微分中值定理 <span class="tex-math tex-display">\frac1{(n-1)^\alpha}-\frac1{n^\alpha}=\frac\alpha{(n-\theta)^{\alpha+1}}&gt;\frac\alpha{n^x}.</span> <span class="tex-math">\forall\varepsilon&gt;0</span>，<span class="tex-math">\exists N=\bigl[e^{\frac1\varepsilon}\bigr]+1</span>，<span class="tex-math">\forall n&gt;N</span>，<span class="tex-math">p&gt;0</span>，<span class="tex-math">x&gt;1</span>，有 <span class="tex-math tex-display">\frac{(x-1)^2}{(n+1)^x}+\frac{(x-1)^2}{(n+2)^x}+\cdots+\frac{(x-1)^2}{(n+p)^x}
&lt;\alpha\left(\frac1{n^\alpha}-\frac1{(n+p)^\alpha}\right)&lt;\frac\alpha{n^\alpha}
&lt;\frac{\frac1{\ln n}}{n^{\frac1{\ln n}}}&lt;\frac1{\ln n}&lt;\varepsilon.</span></p>
</div>

## 六、（本题 10 分）

<div class="exam-body" v-pre>
<p>求幂级数 <span class="tex-math">\displaystyle\sum_{n=1}^\infty\frac{x^n}{n(n+1)}</span> 的收敛区域以及和函数。</p>
<p><strong>【解答】</strong> <strong>解</strong>设 <span class="tex-math">a_n=\frac1{n(n+1)}</span>。则 <span class="tex-math tex-display">\frac{a_{n+1}}{a_n}=\frac n{n+2}\to1\quad(n\to\infty).</span> 故，幂级数 <span class="tex-math">\sum_{n=1}^\infty\frac{x^n}{n(n+1)}</span> 的收敛半径为 1。当 <span class="tex-math">x=1</span> 和 <span class="tex-math">x=-1</span> 时，该幂级数显然收敛。故，收敛区域为 <span class="tex-math">[-1,1]</span>。 （4 分）</p>
<p>令 <span class="tex-math">f(x)=\sum_{n=1}^\infty\frac{x^n}n</span>。则 <span class="tex-math">f'(x)=\sum_{n=1}^\infty x^{n-1}=\frac1{1-x}</span>。故，<span class="tex-math">f(x)=-\ln(1-x)</span>。于是 <span class="tex-math tex-display">\begin{aligned}
\sum_{n=1}^\infty\frac{x^n}{n(n+1)}
&amp;=\sum_{n=1}^\infty\left(\frac1n-\frac1{n+1}\right)x^n=f(x)-\sum_{n=1}^\infty\frac1{n+1}x^n\\
&amp;=f(x)-\frac1x\sum_{n=2}^\infty\frac{x^n}n=f(x)-\frac1x\bigl(f(x)-x\bigr)\\
&amp;=\left(1-\frac1x\right)f(x)+1=\frac{1-x}x\ln(1-x)+1.
\end{aligned}</span> （10 分）</p>
<p><strong>补充说明</strong>上式在 <span class="tex-math">x\ne0</span>、<span class="tex-math">x\ne1</span> 时成立。当 <span class="tex-math">x=0</span> 时，级数每一项均为零，所以 <span class="tex-math">S(0)=0</span>；当 <span class="tex-math">x=1</span> 时， <span class="tex-math tex-display">\sum_{n=1}^N\frac1{n(n+1)}=\sum_{n=1}^N\left(\frac1n-\frac1{n+1}\right)=1-\frac1{N+1}\to1,</span> 因此 <span class="tex-math">S(1)=1</span>。</p>
</div>

## 七、（本题 10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\{a_n\}</span> 是正数列，满足 <span class="tex-math tex-display">\frac{a_n}{a_{n+1}}\le1+\frac1n+\frac1{n\ln n}+\frac1{n^2},\quad(n\ge2).</span> 试证明：(1) <span class="tex-math">\dfrac{a_nn\ln n}{a_{n+1}(n+1)\ln(n+1)}&lt;1+\dfrac1{n^2}</span>；(2) 级数 <span class="tex-math">\displaystyle\sum_{n=2}^\infty a_n</span> 发散。</p>
<p><strong>【解答】</strong> <strong>证明</strong>因为 <span class="tex-math">\ln\left(1+\frac1n\right)&gt;\frac1{n+1}</span> <span class="tex-math">(n\ge2)</span>，所以根据条件，有 <span class="tex-math tex-display">\begin{aligned}
\frac{a_n}{a_{n+1}}
&amp;\le1+\frac1n+\frac{n+1}{n\ln n}\cdot\frac1{n+1}+\frac1{n^2}
&lt;1+\frac1n+\frac{n+1}{n\ln n}\cdot\ln\left(1+\frac1n\right)+\frac1{n^2}\\
&amp;=\frac{n+1}n\cdot\frac{\ln(n+1)}{\ln n}+\frac1{n^2}.
\end{aligned}</span> 令 <span class="tex-math">c_n=(n\ln n)a_n</span>，则从上式可得 <span class="tex-math tex-display">\frac{c_n}{c_{n+1}}&lt;1+\frac1{n^2}.</span> （5 分）</p>
<p>取对数，得 <span class="tex-math tex-display">\ln c_n-\ln c_{n+1}&lt;\ln\left(1+\frac1{n^2}\right)\le\frac1{n^2}.</span> 于是 <span class="tex-math tex-display">\ln c_2-\ln c_n&lt;\sum_{k=2}^{n-1}\frac1{k^2},\quad(n\ge3).</span> 由于 <span class="tex-math">\sum_{n=2}^\infty\frac1{n^2}</span> 收敛。故，由上式可知存在常数 <span class="tex-math">c</span> 使得 <span class="tex-math tex-display">c\le\ln c_n,\quad(n\ge3).</span> 即， <span class="tex-math tex-display">a_n\ge\frac{e^c}{n\ln n},\quad(n\ge3).</span> 因为级数 <span class="tex-math">\sum_{n=2}^\infty\frac1{n\ln n}</span> 发散，所以由上式可知 <span class="tex-math">\sum_{n=1}^\infty a_n</span> 发散。 （10 分）</p>
<p><strong>手写解答（孙旭磊）：</strong></p>
<p>(1) <span class="tex-math tex-display">\frac{a_n}{a_{n+1}}\le\frac{n\ln n+\ln n+1}{n\ln n}+\frac1{n^2}
&lt;\frac{(n+1)\ln(n+1)}{n\ln n}+\frac{(n+1)\ln(n+1)}{n\ln n}\cdot\frac1{n^2}.</span></p>
<p>(2) <span class="tex-math tex-display">\ln\frac{a_n}{a_{n+1}}\le\ln\left(1+\frac1n+\frac1{n\ln n}+\frac1{n^2}\right)\le\frac1n+\frac1{n\ln n}+\frac1{n^2}.</span> 累加 <span class="tex-math">\Rightarrow</span> <span class="tex-math tex-display">\ln a_3-\ln a_n\le\int_2^n\frac1x\,\mathrm{d}x+\int_2^n\frac1{x\ln x}\,\mathrm{d}x+C=\left.\ln(x\ln x)\right|_{x=2}^n+C=\ln(n\ln n)+C'</span> <span class="tex-math">\Rightarrow a_n\ge\dfrac{C''}{n\ln n}&gt;0</span>。而 <span class="tex-math">\sum_{n=2}^\infty\frac1{n\ln n}</span> 发散，故 <span class="tex-math">\sum_{n=2}^\infty a_n</span> 发散。</p>
</div>

## 八、（本题 10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f</span> 是 <span class="tex-math">\mathbb R</span> 上取值为正的可微函数，且对所有 <span class="tex-math">x,y\in\mathbb R</span>，有 <span class="tex-math tex-display">|f'(x)-f'(y)|^2\le|x-y|.</span> 求证：对所有 <span class="tex-math">x\in\mathbb R</span>，有 <span class="tex-math">|f'(x)|^3&lt;3f(x)</span>。</p>
<p><strong>【解答】</strong> <strong>证明</strong>对固定的 <span class="tex-math">x\in\mathbb R</span>，若 <span class="tex-math">f'(x)=0</span>，则 <span class="tex-math">|f'(x)|^3&lt;3f(x)</span> 成立。记 <span class="tex-math">h=(f'(x))^2</span>，并设 <span class="tex-math">h\ne0</span>。</p>
<p>若 <span class="tex-math">f'(x)&lt;0</span>，则根据 Newton–Leibniz 公式和条件，得 <span class="tex-math tex-display">\begin{aligned}
0&lt;f(x+h)
&amp;=f(x)+\int_x^{x+h}f'(t)\,\mathrm{d}t
=f(x)+\int_x^{x+h}\bigl(f'(t)-f'(x)\bigr)\,\mathrm{d}t+f'(x)h\\
&amp;\le f(x)+\int_x^{x+h}(t-x)^{\frac12}\,\mathrm{d}t+f'(x)h
=f(x)+\frac23h^{\frac32}+f'(x)h.
\end{aligned}</span> 故 <span class="tex-math tex-display">\frac23h^{\frac32}+f'(x)h+f(x)&gt;0.\tag*{（5 分）}</span> 将 <span class="tex-math">h=(f'(x))^2</span> 代入上式，即得 <span class="tex-math tex-display">|f'(x)|^3&lt;3f(x).</span></p>
<p>若 <span class="tex-math">f'(x)&gt;0</span>，则根据 Newton–Leibniz 公式和条件，得 <span class="tex-math tex-display">\begin{aligned}
0&lt;f(x-h)
&amp;=-\int_{x-h}^xf'(t)\,\mathrm{d}t+f(x)
=\int_{x-h}^x\bigl(f'(x)-f'(t)\bigr)\,\mathrm{d}t-f'(x)h+f(x)\\
&amp;\le\int_{x-h}^x(x-t)^{\frac12}\,\mathrm{d}t-f'(x)h+f(x)
=\frac23h^{\frac32}-f'(x)h+f(x).
\end{aligned}</span> 将 <span class="tex-math">h=(f'(x))^2</span> 代入上式，仍得 <span class="tex-math tex-display">|f'(x)|^3&lt;3f(x).</span> 总之，始终有 <span class="tex-math">|f'(x)|^3&lt;3f(x)</span>。证毕。 （10 分）</p>
<p><strong>手写解答（孙旭磊）：</strong>对于任意给定的 <span class="tex-math">x</span>：若 <span class="tex-math">f'(x)=0</span>，则已成立；若 <span class="tex-math">f'(x)\ne0</span>，不妨设 <span class="tex-math">f'(x)&gt;0</span>（<span class="tex-math">&lt;0</span> 同理）。取 <span class="tex-math">h=(f'(x))^{\frac1\alpha}</span>，则 <span class="tex-math tex-display">\int_{x-h}^x\bigl(f'(x)-f'(t)\bigr)\,\mathrm{d}t=-f(x)+f(x-h)+f'(x)h\ge-f(x)+(f'(x))^{\frac{\alpha+1}\alpha},</span> 而 <span class="tex-math tex-display">\int_{x-h}^x\bigl(f'(x)-f'(t)\bigr)\,\mathrm{d}t\le\int_{x-h}^x(x-t)^\alpha\,\mathrm{d}t=\int_0^hx^\alpha\,\mathrm{d}x=\left.\frac{x^{\alpha+1}}{\alpha+1}\right|_0^h=\frac{(f'(x))^{\frac{\alpha+1}\alpha}}{\alpha+1}.</span> 此题取 <span class="tex-math">\alpha=\frac12</span> 即可。</p>
</div>
