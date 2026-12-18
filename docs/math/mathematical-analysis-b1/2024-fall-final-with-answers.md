---
title: "2024 年秋季学期数学分析 B1 期末试卷（A 卷）及参考解答"
---

# 2024 年秋季学期数学分析 B1 期末试卷（A 卷）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2024-fall-final) / [答案](/math/mathematical-analysis-b1/2024-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2024-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（103 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2024-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2024-fall-final/2024-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2024-fall-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2024-fall-final-2.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（16 分，每小题 8 分）求极限：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to0^+}\frac{1}{\sqrt x\sin^2x}\int_0^{\sqrt x}\tan t^4\,\mathrm{d}t</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\lim_{x\to0^+}\frac{1}{\sqrt x\sin^2x}\int_0^{\sqrt x}\tan t^4\,\mathrm{d}t
&amp;=\lim_{x\to0^+}\frac{1}{x^{5/2}}\int_0^{\sqrt x}\tan t^4\,\mathrm{d}t\\
&amp;=\lim_{x\to0^+}\frac{\frac{1}{2\sqrt x}\tan x^2}{\frac52x^{3/2}}=\frac15.
\end{align*}</span> （计算中方法正确，只是一个笔误导致答案错误可得 6 分。）</p>
<p><strong>点评：</strong>本题没有什么技巧，就是用 L’Hospital 法则求函数极限，只不过分子是变上限积分与 <span class="tex-math">\sqrt x</span> 的复合函数。过程中若能采用无穷小替换，则可简化求极限过程。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to\infty}\sum_{k=1}^n\frac{k}{n^2}\ln\left(1+\frac{k^2}{n^2}\right)</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\lim_{n\to\infty}\sum_{k=1}^n\frac{k}{n^2}\ln\left(1+\frac{k^2}{n^2}\right)
&amp;=\lim_{n\to\infty}\frac1n\sum_{k=1}^n\frac kn\ln\left(1+\frac{k^2}{n^2}\right)\\
&amp;=\int_0^1x\ln(1+x^2)\,\mathrm{d}x&amp;&amp;\text{（5 分）}\\
&amp;=\ln2-\frac12.&amp;&amp;\text{（3 分）}
\end{align*}</span> <strong>点评：</strong>本题核心是看出求和是 <span class="tex-math">x\ln(1+x^2)</span> 的 Riemann 和，因此极限就是该函数的积分。</p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（24 分，每小题 6 分）计算积分</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^{+\infty}\mathrm{e}^{-x}\sin x\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> 分部积分 <span class="tex-math tex-display">\begin{align*}
\int_0^{+\infty}\mathrm{e}^{-x}\sin x\,\mathrm{d}x&amp;=-\mathrm{e}^{-x}\sin x\Big|_0^{+\infty}+\int_0^{+\infty}\mathrm{e}^{-x}\cos x\,\mathrm{d}x\\
&amp;=-\mathrm{e}^{-x}\cos x\Big|_0^{+\infty}-\int_0^{+\infty}\mathrm{e}^{-x}\sin x\,\mathrm{d}x,
\end{align*}</span> <span class="tex-math tex-display">\int_0^{+\infty}\mathrm{e}^{-x}\sin x\,\mathrm{d}x=\frac12.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_{-\infty}^{+\infty}\frac{\,\mathrm{d}x}{(1+x^2)^2}</span>；</p>
<p><strong>【解答】</strong> 考虑对称性并作变换 <span class="tex-math">x=\tan t</span>： <span class="tex-math tex-display">\begin{align*}
\int_{-\infty}^{+\infty}\frac{\,\mathrm{d}x}{(1+x^2)^2}&amp;=2\int_0^{+\infty}\frac{\,\mathrm{d}x}{(1+x^2)^2}=2\int_0^{\frac\pi2}\cos^2t\,\mathrm{d}t\\
&amp;=\int_0^{\frac\pi2}(1+\cos2t)\,\mathrm{d}t=\frac\pi2.
\end{align*}</span> <strong>点评：</strong>本题首先利用对称性，再作积分变换。大凡积分时首先观察对称性、奇偶性以简化积分。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_{-\frac\pi2}^{\frac\pi2}\frac{\mathrm{e}^x\cos x}{\mathrm{e}^x+1}\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> 利用对称性 <span class="tex-math tex-display">\int_{-\frac\pi2}^{\frac\pi2}\frac{\mathrm{e}^x\cos x}{\mathrm{e}^x+1}\,\mathrm{d}x=\int_0^{\frac\pi2}\frac{\mathrm{e}^x\cos x}{\mathrm{e}^x+1}\,\mathrm{d}x+\int_0^{\frac\pi2}\frac{\mathrm{e}^{-x}\cos x}{\mathrm{e}^{-x}+1}\,\mathrm{d}x=\int_0^{\frac\pi2}\cos x\,\mathrm{d}x=1.</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^{+\infty}\frac{\,\mathrm{d}x}{(1+x^2)(1+x^{2025})}</span>。</p>
<p><strong>【解答】</strong> 将 <span class="tex-math">[0,+\infty)</span> 分解为 <span class="tex-math">[0,1]</span> 和 <span class="tex-math">[1,+\infty)</span> 并对在 <span class="tex-math">[1,+\infty)</span> 上积分换元 <span class="tex-math">x=\dfrac1t</span>： <span class="tex-math tex-display">\begin{align*}
\int_0^{+\infty}\frac{\,\mathrm{d}x}{(1+x^2)(1+x^{2025})}
&amp;=\int_0^1\frac{\,\mathrm{d}x}{(1+x^2)(1+x^{2025})}+\int_1^{+\infty}\frac{\,\mathrm{d}x}{(1+x^2)(1+x^{2025})}\\
&amp;=\int_0^1\frac{\,\mathrm{d}x}{(1+x^2)(1+x^{2025})}+\int_0^1\frac{t^{2025}}{(1+t^2)(1+t^{2025})}\,\mathrm{d}t\\
&amp;=\int_0^1\frac{\,\mathrm{d}x}{1+x^2}=\arctan x\Big|_0^1=\frac\pi4.
\end{align*}</span> <strong>点评：</strong>本题首先将积分区间分开，对其中一个做变换，使得两个积分区间一致，虽然是广义积分，但是积分的性质与常义积分是一样的，只要广义积分收敛。利用分拆区间，分别作变换或分别作积分是一种常规方法。</p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（10 分）求解方程 <span class="tex-math">y''-2y'-3y=-10\cos x</span> 满足初值条件 <span class="tex-math">y(0)=0</span>，<span class="tex-math">y'(0)=1</span> 的特解。</p>
<p><strong>【解答】</strong> 齐次方程 <span class="tex-math">y''-2y'-3y=0</span> 的特征方程为 <span class="tex-math">\lambda^2-2\lambda-3=0</span>，因此齐次方程基本解组为 <span class="tex-math">\mathrm{e}^{3x}</span>，<span class="tex-math">\mathrm{e}^{-x}</span>。（3分）</p>
<p>为求方程特解，令 <span class="tex-math">y_0(x)=a\sin x+b\cos x</span>，其中 <span class="tex-math">a,b</span> 待定。代入方程并比较 <span class="tex-math">\sin x,\cos x</span> 前系数得 <span class="tex-math">a=1</span>，<span class="tex-math">b=2</span>。（4分）</p>
<p>因此方程的通解为 <span class="tex-math tex-display">y(x)=\sin x+2\cos x+C_1\mathrm{e}^{3x}+C_2\mathrm{e}^{-x},</span> 由 <span class="tex-math tex-display">y(0)=2+C_1+C_2=0,\quad y'(0)=1+3C_1-C_2=1</span> 解得 <span class="tex-math">C_1=-\dfrac12</span>，<span class="tex-math">C_2=-\dfrac32</span>，所以满足初始条件的解为 <span class="tex-math tex-display">y(x)=\sin x+2\cos x-\frac12\mathrm{e}^{3x}-\frac32\mathrm{e}^{-x}.</span>（3分）</p>
<p><strong>点评：</strong>本题的关键是求非齐次的特解，求该特解的方法是待定系数法。最后写出非齐次通解，代入初始条件，确定通解中的常数。</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">f(x)=\ln^2(1+x)</span>，求 <span class="tex-math">f^{(n)}(0)</span> <span class="tex-math">(n\ge0)</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">f'(x)=2\dfrac{\ln(1+x)}{1+x}</span>，分别将 <span class="tex-math">\ln(1+x)</span>，<span class="tex-math">\dfrac{1}{1+x}</span> 在 <span class="tex-math">x=0</span> 展开并相乘得 <span class="tex-math tex-display">f'(x)=2\sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{n}x^n\sum_{n=0}^{\infty}(-1)^nx^n=\sum_{n=1}^{\infty}c_nx^n,\qquad
f(x)=\sum_{n=1}^{\infty}\frac{c_n}{n+1}x^{n+1},</span> 其中 <span class="tex-math tex-display">c_n=2\sum_{k=1}^n\frac{(-1)^{k-1}}{k}(-1)^{n-k}=2(-1)^{n-1}\sum_{k=1}^n\frac1k.</span> 因此 <span class="tex-math">f(0)=0</span>，<span class="tex-math">f'(0)=0</span>，（2分） <span class="tex-math tex-display">f^{(n)}(0)=(n-1)!\,c_{n-1}=2(n-1)!(-1)^n\sum_{k=1}^{n-1}\frac1k,\quad(n&gt;1).</span>（8分）</p>
<p><strong>点评：</strong>也可以对 <span class="tex-math">(1+x)f'(x)=2\ln(1+x)</span> 继续求导，令 <span class="tex-math">x=0</span>，给出 <span class="tex-math">f^{(n)}(0)</span> 的递推关系式。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（10 分）求 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{n(2n-1)}x^{2n}</span> 的收敛区域以及和函数。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\left|\frac{(-1)^n}{(n+1)(2n+1)}x^{2n+2}\right|\bigg/\left|\frac{(-1)^{n-1}}{n(2n-1)}x^{2n}\right|=\frac{n(2n-1)}{(n+1)(2n+1)}x^2\to x^2,</span> 因此收敛半径 <span class="tex-math">R=1</span>，当 <span class="tex-math">x=\pm1</span> 时，显然绝对收敛，因此收敛区域为 <span class="tex-math">[-1,1]</span>。（4分）</p>
<p>记 <span class="tex-math">S(x)=\displaystyle\sum_{n=1}^{+\infty}\frac{(-1)^{n-1}}{n(2n-1)}x^{2n}</span>，则 <span class="tex-math">S'(x)=2\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{2n-1}x^{2n-1}=2\arctan x</span>，如果看不出来，也可继续求导 <span class="tex-math tex-display">S''(x)=2\sum_{n=1}^{+\infty}(-1)^{n-1}x^{2n-2}=2\sum_{n=1}^{+\infty}(-x^2)^{n-1}=\frac{2}{1+x^2},</span> 在 <span class="tex-math">[0,x]</span> <span class="tex-math">(|x|\le1)</span> 上积分并注意到 <span class="tex-math">S(0)=0</span>，<span class="tex-math">S'(0)=0</span>，因此 <span class="tex-math tex-display">S'(x)=2\int_0^x\frac{\,\mathrm{d}t}{1+t^2}=2\arctan x,</span> <span class="tex-math tex-display">S(x)=\int_0^x2\arctan t\,\mathrm{d}t=2x\arctan x-2\int_0^x\frac{t}{1+t^2}\,\mathrm{d}t=2x\arctan x-\ln(1+x^2).</span> 因和函数在 <span class="tex-math">[-1,1]</span> 上连续，所以 <span class="tex-math tex-display">\sum_{n=1}^{+\infty}\frac{(-1)^{n-1}}{n(2n-1)}x^{2n}=2x\arctan x-\ln(1+x^2),\quad x\in[-1,1].</span>（6分）</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（10 分）讨论级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\ln\left(1+\frac{1}{1+n^2x}\right)</span> 在 <span class="tex-math">(0,1)</span> 上的收敛性、一致收敛性及和函数的连续性。</p>
<p><strong>【解答】</strong> （注：评分版参考解答中本题标为 8 分，下列评分标记按 8 分计。）</p>
<p>这是正项级数。因为 <span class="tex-math">\ln\left(1+\frac{1}{1+n^2x}\right)&lt;\frac{1}{1+n^2x}&lt;\frac{1}{n^2x}</span> <span class="tex-math">(x&gt;0)</span>，故，由 <span class="tex-math">\sum\limits_{n=1}^{\infty}\dfrac{1}{n^2}</span> 收敛，可知原级数在 <span class="tex-math">(0,1)</span> 收敛。（3分）</p>
<p>因为 <span class="tex-math tex-display">\sup_{0&lt;x&lt;1}\ln\left(1+\frac{1}{1+n^2x}\right)=\ln2\not\to0\ (n\to\infty),</span> 所以原级数在 <span class="tex-math">(0,1)</span> 上不一致收敛。（3分）</p>
<p>对任意 <span class="tex-math">\delta\in(0,1)</span>， <span class="tex-math tex-display">\ln\left(1+\frac{1}{1+n^2x}\right)&lt;\frac{1}{1+n^2\delta}&lt;\frac{1}{n^2\delta}\quad(x\in[\delta,1)).</span> 由 Weierstrass 判别法可知，原级数在 <span class="tex-math">[\delta,1)</span> 上一致收敛。级数的通项在该区间上连续，故，原级数的和函数在该区间上也连续。于是，原级数的和函数在 <span class="tex-math">(0,1)</span> 上连续。（2分）</p>
<p><strong>点评版解答：</strong>对 <span class="tex-math">x\in(0,1)</span>，<span class="tex-math">\ln\left(1+\dfrac{1}{1+n^2x}\right)\sim\dfrac{1}{1+n^2x}\sim\dfrac{1}{n^2x}</span>，因此收敛。对任意的 <span class="tex-math">\delta&gt;0</span>，当 <span class="tex-math">x\in[\delta,1)</span> 时，<span class="tex-math">0&lt;\ln\left(1+\dfrac{1}{1+n^2x}\right)&lt;\dfrac{1}{1+n^2x}&lt;\dfrac{1}{n^2\delta}</span>，因此内闭一致收敛，因此在 <span class="tex-math">(0,1)</span> 上连续。</p>
<p><strong>点评：</strong>本题关键是证明内闭一致收敛性。证明内闭一致收敛时，采用 Weierstrass 方法。</p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>（12 分，每小题 6 分）设 <span class="tex-math">\displaystyle u_n=\int_0^1\frac{\,\mathrm{d}x}{(1+\sin x)^n}</span> <span class="tex-math">(n\ge1)</span>，</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明数列 <span class="tex-math">\{u_n\}</span> 收敛，并求极限 <span class="tex-math">\lim\limits_{n\to\infty}u_n</span>。</p>
<p><strong>【解答】</strong> （注：评分版参考解答中本题标为“10 分，每小题 5 分”，小题编号为 (i)(ii)。）</p>
<p>由 <span class="tex-math">\frac2\pi x\leqslant\sin x</span> <span class="tex-math">\left(0\leqslant x\leqslant\frac\pi2\right)</span>，可知 <span class="tex-math">n\geqslant2</span> 时， <span class="tex-math tex-display">0\leqslant u_n=\int_0^1\frac{1}{(1+\sin x)^n}\,\mathrm{d}x\leqslant\int_0^1\frac{1}{(1+\frac2\pi x)^n}\,\mathrm{d}x=\frac{1}{n-1}\cdot\frac\pi2.</span> 故，<span class="tex-math">\lim\limits_{n\to\infty}u_n=0</span>。</p>
<p><strong>点评版解答：</strong>对任意的 <span class="tex-math">1&gt;\varepsilon&gt;0</span>，取 <span class="tex-math">a=\dfrac\varepsilon2</span>，则 <span class="tex-math tex-display">u_n=\int_0^a\frac{\,\mathrm{d}x}{(1+\sin x)^n}+\int_a^1\frac{\,\mathrm{d}x}{(1+\sin x)^n},</span> 其中 <span class="tex-math tex-display">\int_0^a\frac{\,\mathrm{d}x}{(1+\sin x)^n}&lt;a=\frac\varepsilon2\ (n\ge1),</span> 当 <span class="tex-math">x\in[a,1]</span> 时 <span class="tex-math">1+\sin x\ge1+\sin a</span>，所以 <span class="tex-math tex-display">0&lt;\int_a^1\frac{\,\mathrm{d}x}{(1+\sin x)^n}\le\int_a^1\frac{\,\mathrm{d}x}{(1+\sin a)^n}=\frac{1-a}{(1+\sin a)^n}\to0\ (n\to\infty),</span> 所以存在 <span class="tex-math">N&gt;0</span>，当 <span class="tex-math">n&gt;N</span> 时 <span class="tex-math tex-display">0&lt;\int_a^1\frac{\,\mathrm{d}x}{(1+\sin x)^n}\le\frac\varepsilon2,</span> 即当 <span class="tex-math">n&gt;N</span> 时 <span class="tex-math">0&lt;u_n&lt;\varepsilon</span>，<span class="tex-math">\lim\limits_{n\to\infty}u_n=0</span>。也可直接利用不等式 <span class="tex-math">\sin x\ge\dfrac2\pi x</span>，因此 <span class="tex-math tex-display">0&lt;u_n=\int_0^1\frac{\,\mathrm{d}x}{(1+\sin x)^n}\le\int_0^1\frac{\,\mathrm{d}x}{(1+\frac2\pi x)^n}=\frac{1}{n-1}\frac\pi2\to0.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}(-1)^nu_n</span> 条件收敛。</p>
<p><strong>【解答】</strong> 显然 <span class="tex-math">\{u_n\}</span> 是单调递减的，因此由 Lebniz（原文如此）定理知 <span class="tex-math">\sum\limits_{n=1}^{\infty}(-1)^{n-1}u_n</span> 收敛。再根据 <span class="tex-math">\sin x\leqslant x</span> <span class="tex-math">\left(0\leqslant x\leqslant\frac\pi2\right)</span>，得 <span class="tex-math tex-display">u_n=\int_0^1\frac{1}{(1+\sin x)^n}\,\mathrm{d}x\geqslant\int_0^1\frac{1}{(1+x)^n}\,\mathrm{d}x=\frac{1}{n-1}\left(1-\frac{1}{2^{n-1}}\right).</span> 由 <span class="tex-math">\sum\limits_{n=1}^{\infty}\dfrac{1}{(n-1)2^{n-1}}</span> 收敛，<span class="tex-math">\sum\limits_{n=1}^{\infty}\dfrac{1}{n-1}</span> 发散，可得 <span class="tex-math">\sum\limits_{n=1}^{\infty}u_n</span> 发散。故，级数 <span class="tex-math">\sum\limits_{n=1}^{\infty}(-1)^{n-1}u_n</span> 条件收敛。</p>
<p><strong>点评版解答：</strong>对 <span class="tex-math">x\in[0,1]</span>，<span class="tex-math">(1+\sin x)^n&lt;(1+\sin x)^{n+1}</span>，因此 <span class="tex-math">u_n</span> 递减，级数 <span class="tex-math">\sum\limits_{n=1}^{\infty}(-1)^nu_n</span> 收敛。再由 <span class="tex-math">1+\sin x\le1+x</span> <span class="tex-math">(x\in[0,1])</span>，所以 <span class="tex-math tex-display">u_n\ge\int_0^1\frac{\,\mathrm{d}x}{(1+x)^n}=\frac{1}{n-1}\left(1-\frac{1}{2^{n-1}}\right),</span> 其中 <span class="tex-math">\sum\limits_{n=2}^{\infty}\dfrac{1}{n-1}</span> 发散，<span class="tex-math">\sum\limits_{n=2}^{\infty}\dfrac{1}{(n-1)2^{n-1}}</span> 收敛，所以 <span class="tex-math">\sum\limits_{n=2}^{\infty}\dfrac{1}{n-1}\left(1-\dfrac{1}{2^{n-1}}\right)</span> 发散，推出 <span class="tex-math">\sum\limits_{n=1}^{\infty}u_n</span> 发散，因此 <span class="tex-math">\sum\limits_{n=1}^{\infty}(-1)^nu_n</span> 条件收敛。</p>
<p><strong>点评：</strong>要证明级数条件收敛，就是要证明技术（原文如此，应为“级数”）本身收敛，但通项取绝对值后发散。所以难点在证明 <span class="tex-math">\sum\limits_{n=1}^{\infty}|(-1)^nu_n|=\sum\limits_{n=1}^{\infty}u_n</span> 发散。</p>
</dd>
</dl>
</dd>
<dt><span>八、</span></dt>
<dd>
<p>（8 分，每小题 4 分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">0&lt;\alpha&lt;1</span>，<span class="tex-math">f(x)</span> 在 <span class="tex-math">[1,+\infty)</span> 上非负、连续，且 <span class="tex-math tex-display">f(x)\le\alpha+\int_1^x\left(\frac{f(t)}{t}\right)^2\,\mathrm{d}t\quad(x\ge1),</span> 求证：<span class="tex-math">f(x)\le\dfrac{\alpha}{1-\alpha}</span> <span class="tex-math">(x\ge1)</span>。</p>
<p><strong>【解答】</strong> （注：评分版参考解答中本题标为“12 分，每小题 6 分”，下列评分标记按每小题 6 分计。）</p>
<p>设 <span class="tex-math">F(x)=\alpha+\displaystyle\int_1^x\left(\frac{f(t)}{t}\right)^2\,\mathrm{d}t</span>，则 <span class="tex-math">F(x)</span> 可导，<span class="tex-math">F(1)=\alpha</span>，<span class="tex-math">f(x)\le F(x)</span> <span class="tex-math">(x\ge1)</span>， <span class="tex-math tex-display">F'(x)=\left(\frac{f(x)}{x}\right)^2\le\left(\frac{F(x)}{x}\right)^2.</span>（2分） <span class="tex-math tex-display">\frac{F'(x)}{F^2(x)}\le\frac{1}{x^2}\Longrightarrow\frac1\alpha-\frac{1}{F(x)}\le1-\frac1x,</span> <span class="tex-math tex-display">\Longrightarrow f(x)\le F(x)&lt;\frac{1}{\frac1\alpha-1+\frac1x}&lt;\frac{\alpha}{1-\alpha}\quad(x\ge1).</span>（4分）</p>
<p><strong>点评：</strong>虽然 <span class="tex-math">f(x)</span> 并不一定可导，但是连续，所以右边记为 <span class="tex-math">F(x)</span> 是可导的（连续函数的变上限积分），因此重点放在 <span class="tex-math">F(x)</span> 上，通过解方程给出 <span class="tex-math tex-display">f(x)\le F(x)&lt;\frac{\alpha}{1-\alpha}\quad(x\ge1).</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">\alpha&gt;0</span>，<span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 上单调增。求证 <span class="tex-math tex-display">\int_0^1(1-x)^\alpha f(x)\,\mathrm{d}x\le\alpha\int_0^1(1-x)^{\alpha-1}xf(x)\,\mathrm{d}x.</span></p>
<p><strong>【解答】</strong> <strong>证法 1</strong> <span class="tex-math tex-display">\begin{align*}
&amp;\int_0^1(1-x)^\alpha f(x)\,\mathrm{d}x-\alpha\int_0^1(1-x)^{\alpha-1}xf(x)\,\mathrm{d}x\\
={}&amp;\int_0^1(1-x)^{\alpha-1}[1-(\alpha+1)x]f(x)\,\mathrm{d}x\\
={}&amp;\int_0^{\frac{1}{1+\alpha}}(1-x)^{\alpha-1}[1-(\alpha+1)x]f(x)\,\mathrm{d}x+\int_{\frac{1}{1+\alpha}}^1(1-x)^{\alpha-1}[1-(\alpha+1)x]f(x)\,\mathrm{d}x\\
\le{}&amp;\int_0^{\frac{1}{1+\alpha}}(1-x)^{\alpha-1}[1-(\alpha+1)x]f\left(\frac{1}{1+\alpha}\right)\,\mathrm{d}x+\int_{\frac{1}{1+\alpha}}^1(1-x)^{\alpha-1}[1-(\alpha+1)x]f\left(\frac{1}{1+\alpha}\right)\,\mathrm{d}x\\
={}&amp;f\left(\frac{1}{1+\alpha}\right)\int_0^1(1-x)^{\alpha-1}[1-(\alpha+1)x]\,\mathrm{d}x\\
={}&amp;f\left(\frac{1}{1+\alpha}\right)\int_0^1\bigl(x(1-x)^\alpha\bigr)'\,\mathrm{d}x=0.
\end{align*}</span></p>
<p><strong>点评：</strong>本题左边减右边，出现一个因子 <span class="tex-math">1-(\alpha+1)x</span>，因此将积分分为两个区间 <span class="tex-math">\left[0,\frac{1}{1+\alpha}\right]</span> 和 <span class="tex-math">\left[\frac{1}{1+\alpha},1\right]</span>。在 <span class="tex-math">\left[0,\frac{1}{1+\alpha}\right]</span> 上，<span class="tex-math">1-(\alpha+1)x&gt;0</span>，<span class="tex-math">f(x)&lt;f\left(\frac{1}{1+\alpha}\right)</span>，在 <span class="tex-math">\left[\frac{1}{1+\alpha},1\right]</span> 上，<span class="tex-math">1-(\alpha+1)x&lt;0</span>，<span class="tex-math">f(x)&gt;f\left(\frac{1}{1+\alpha}\right)</span>。因此就可推出结果。</p>
<p><strong>证法 2</strong>结论推广为：</p>
<p>设 <span class="tex-math">\varphi(x)</span> 在 <span class="tex-math">[a,b]</span> 上连续可导，<span class="tex-math">\varphi'(x)\leqslant0</span>，<span class="tex-math">\varphi(b)=0</span>。又设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,b]</span> 单调递增。求证： <span class="tex-math tex-display">\begin{equation}
\int_a^b\varphi(x)f(x)\,\mathrm{d}x\leqslant\int_a^b(a-x)\varphi'(x)f(x)\,\mathrm{d}x.\tag{1}
\end{equation}</span></p>
<p><strong>证明</strong>(i) 先证当 <span class="tex-math">f</span> 是单调递增的连续函数时，(1) 式成立。此时 <span class="tex-math">\int_a^xf(t)\,\mathrm{d}t</span> 是 <span class="tex-math">f</span> 的原函数，且 <span class="tex-math">\int_a^xf(t)\,\mathrm{d}t\leqslant(x-a)f(x)</span>。由分部积分法 <span class="tex-math tex-display">\begin{align*}
\int_a^b\varphi(x)f(x)\,\mathrm{d}x&amp;=\varphi(x)\int_a^xf(t)\,\mathrm{d}t\bigg|_a^b-\int_a^b\varphi'(x)\left(\int_a^xf(t)\,\mathrm{d}t\right)\,\mathrm{d}x\\
&amp;=-\int_a^b\varphi'(x)\left(\int_a^xf(t)\,\mathrm{d}t\right)\,\mathrm{d}x\leqslant-\int_a^b(x-a)\varphi'(x)f(x)\,\mathrm{d}x.
\end{align*}</span>（3分）</p>
<p>(ii) 再证当 <span class="tex-math">f</span> 是一般的单调递增函数时，(1) 也成立。若 (1) 不成立，则 <span class="tex-math tex-display">\varepsilon:=\int_a^b\varphi(x)f(x)\,\mathrm{d}x+\int_a^b(x-a)\varphi'(x)f(x)\,\mathrm{d}x=\int_a^b[(x-a)\varphi(x)]'f(x)\,\mathrm{d}x&gt;0.</span> 取 <span class="tex-math">M&gt;0</span> 使得 <span class="tex-math">\bigl|[(x-a)\varphi(x)]'\bigr|\leqslant M</span>。因为 <span class="tex-math">f</span> 在 <span class="tex-math">[a,b]</span> 上可积且递增，所以存在 <span class="tex-math">[a,b]</span> 上单调递增的连续函数 <span class="tex-math">g(x)</span> 使得 <span class="tex-math tex-display">\int_a^b|f(x)-g(x)|\,\mathrm{d}x&lt;\frac{\varepsilon}{M}.</span> 由 (i) 中所证 (1) 式对单调递增的连续函数 <span class="tex-math">f</span> 成立。故，有 <span class="tex-math tex-display">\int_a^b[(x-a)\varphi(x)]'g(x)\,\mathrm{d}x\leqslant0.</span> 因而 <span class="tex-math tex-display">\begin{align*}
\varepsilon&amp;\leqslant\int_a^b[(x-a)\varphi(x)]'f(x)\,\mathrm{d}x-\int_a^b[(x-a)\varphi(x)]'g(x)\,\mathrm{d}x\\
&amp;=\int_a^b[(x-a)\varphi(x)]'(f(x)-g(x))\,\mathrm{d}x\\
&amp;\leqslant M\int_a^b|f(x)-g(x)|\,\mathrm{d}x\\
&amp;&lt;M\cdot\frac{\varepsilon}{M}=\varepsilon.
\end{align*}</span> 这是矛盾！于是，结论得证。（3分）</p>
<p>（注：取 <span class="tex-math">a=0</span>，<span class="tex-math">b=1</span>，<span class="tex-math">\varphi(x)=(1-x)^\alpha</span> 即得原题；当 <span class="tex-math">0&lt;\alpha&lt;1</span> 时 <span class="tex-math">\varphi</span> 在 <span class="tex-math">x=1</span> 处不可导，可先对 <span class="tex-math">\varphi_\eta(x)=(1-x+\eta)^\alpha-\eta^\alpha</span> <span class="tex-math">(\eta&gt;0)</span> 应用上述结论，再令 <span class="tex-math">\eta\to0^+</span> 取极限。）</p>
</dd>
</dl>
</dd>
</dl>
</div>
