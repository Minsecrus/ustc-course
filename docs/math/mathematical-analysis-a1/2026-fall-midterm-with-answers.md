---
title: "2026 年秋季学期数学分析 A1 期中试卷及参考解答"
---

# 2026 年秋季学期数学分析 A1 期中试卷及参考解答

<div class="exam-links">

[试题](/math/mathematical-analysis-a1/2026-fall-midterm) / [答案](/math/mathematical-analysis-a1/2026-fall-midterm-answers) / **试题+答案** · [下载 PDF（104 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a1/pdf/2026-fall-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/latex/2026-fall-midterm/2026-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<p>本试卷共 10 题，每题 10 分. 全卷满分 100 分.</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">A\subseteq\mathbb{R}</span>. 设 <span class="tex-math">d(x)=\inf\limits_{a\in A}|x-a|</span>.</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>（6 分）求证 <span class="tex-math">\forall x,y\in\mathbb{R}</span>，<span class="tex-math">|d(x)-d(y)|\leqslant|x-y|</span>.</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>（4 分）求证 <span class="tex-math">\forall x</span>, <span class="tex-math">d(x)=0</span> 的充要条件为存在数列 <span class="tex-math">(a_n)_n</span>, <span class="tex-math">a_n\in A</span>, <span class="tex-math">\lim\limits_{n\to\infty}a_n=x</span>.</p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="exam-note">（注：参考答案的题干中设 <span class="tex-math">A\subseteq\mathbb{R}</span> 为非空集合）</span></p>
<p><strong>第（1）问，共 6 分</strong></p>
<p><strong>（2 分）</strong>对任意 <span class="tex-math">a\in A</span>，由下确界的定义及三角不等式， <span class="tex-math tex-display">d(x)\le|x-a|\le|x-y|+|y-a|.</span></p>
<p><strong>（2 分）</strong>对右端关于 <span class="tex-math">a\in A</span> 取下确界，得 <span class="tex-math">d(x)-d(y)\le|x-y|</span>。</p>
<p><strong>（1 分）</strong>交换 <span class="tex-math">x</span> 与 <span class="tex-math">y</span>，得 <span class="tex-math">d(y)-d(x)\le|x-y|</span>。</p>
<p><strong>（1 分）</strong>合并两式，得 <span class="tex-math">|d(x)-d(y)|\le|x-y|</span>。</p>
<p><strong>第（2）问，共 4 分</strong></p>
<p><strong>（1 分）</strong>若 <span class="tex-math">d(x)=0</span>，由下确界的定义，对每个 <span class="tex-math">n\ge1</span>，可取 <span class="tex-math">a_n\in A</span> 使 <span class="tex-math">|x-a_n|&lt;1/n</span>。</p>
<p><strong>（1 分）</strong>由 <span class="tex-math">1/n\to0</span>，得 <span class="tex-math">a_n\to x</span>。</p>
<p><strong>（1 分）</strong>反之，若 <span class="tex-math">a_n\in A</span> 且 <span class="tex-math">a_n\to x</span>，则 <span class="tex-math">0\le d(x)\le|x-a_n|</span>。</p>
<p><strong>（1 分）</strong>令 <span class="tex-math">n\to\infty</span>，得 <span class="tex-math">d(x)=0</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>数列 <span class="tex-math">\{x_n\}</span> 有 <span class="tex-math">\limsup\limits_{n\to\infty}x_n=\alpha</span>, <span class="tex-math">\liminf\limits_{n\to\infty}x_n=\beta</span>. 求证：<span class="tex-math">\limsup\limits_{n\to\infty}|x_n|=\max\{\alpha,-\beta\}</span>.</p>
<p><strong>【解答】</strong> <span class="exam-note">（注：参考答案中数列记为 <span class="tex-math">(a_n)_{n\ge1}</span>，设其为有界实数列，并要求从上、下极限的定义出发证明）</span></p>
<p><strong>（2 分）</strong>对每个正整数 <span class="tex-math">N</span>，设 <span class="tex-math tex-display">S_N=\sup_{n\ge N}a_n,\qquad I_N=\inf_{n\ge N}a_n,\qquad T_N=\sup_{n\ge N}|a_n|.</span></p>
<p><strong>（2 分）</strong>对每个 <span class="tex-math">n\ge N</span>，有 <span class="tex-math">a_n\le S_N</span> 且 <span class="tex-math">-a_n\le -I_N</span>，故 <span class="tex-math">|a_n|=\max\{a_n,-a_n\}\le\max\{S_N,-I_N\}</span>。取上确界，得 <span class="tex-math">T_N\le\max\{S_N,-I_N\}</span>。</p>
<p><strong>（1 分）</strong>由 <span class="tex-math">|a_n|\ge a_n</span>，取上确界得 <span class="tex-math">T_N\ge S_N</span>。</p>
<p><strong>（1 分）</strong>由 <span class="tex-math">|a_n|\ge -a_n</span>，取上确界得 <span class="tex-math">T_N\ge\sup_{n\ge N}(-a_n)=-I_N</span>。</p>
<p><strong>（2 分）</strong>根据上、下极限的定义，<span class="tex-math">S_N\to\alpha</span>，<span class="tex-math">I_N\to\beta</span>（合计 1 分），且 <span class="tex-math">T_N\to\limsup_{n\to\infty}|a_n|</span>（1 分）。</p>
<p><strong>（2 分）</strong>由以上不等式，<span class="tex-math">T_N=\max\{S_N,-I_N\}</span>。由 <span class="tex-math">\max\{u,v\}=(u+v+|u-v|)/2</span> 可知二元最大值函数连续，因而可以令 <span class="tex-math">N\to\infty</span>（1 分），得到 <span class="tex-math">\limsup_{n\to\infty}|a_n|=\max\{\alpha,-\beta\}</span>（1 分）。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>数列 <span class="tex-math">\{x_n\}</span> 满足 <span class="tex-math">x_1=0</span>, <span class="tex-math">x_{n+1}=x_n+\dfrac{(1-x_n)^2}{2}</span>.</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>求证：<span class="tex-math">x_n</span> 收敛且单调增，收敛于 1.</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>求 <span class="tex-math">\lim\limits_{n\to\infty}n(1-x_n)</span>.</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>（2 分）</strong>令 <span class="tex-math">u_n=1-x_n</span>，则 <span class="tex-math">u_1=1</span>，且 <span class="tex-math tex-display">u_{n+1}=u_n\left(1-\frac{u_n}{2}\right).</span></p>
<p><strong>（2 分）</strong>若 <span class="tex-math">0&lt;u_n\le1</span>，则 <span class="tex-math">1/2\le1-u_n/2&lt;1</span>。因此归纳可得 <span class="tex-math">u_n&gt;0</span>（1 分）且 <span class="tex-math">u_{n+1}&lt;u_n</span>（1 分）。</p>
<p><strong>（2 分）</strong>由单调有界性，<span class="tex-math">u_n</span> 有极限 <span class="tex-math">\ell\ge0</span>（1 分）。对递推式取极限，得 <span class="tex-math">\ell=\ell(1-\ell/2)</span>，故 <span class="tex-math">\ell=0</span>，即 <span class="tex-math">x_n\uparrow1</span>（1 分）。</p>
<p><strong>（2 分）</strong>由递推式算得倒数差（1 分），再用 <span class="tex-math">u_n\to0</span> 求其极限（1 分）： <span class="tex-math tex-display">\frac{1}{u_{n+1}}-\frac{1}{u_n}=\frac{1}{2-u_n}\longrightarrow\frac{1}{2}.</span></p>
<p><strong>（1 分）</strong>对 <span class="tex-math">(1/u_n)/n</span> 应用 Stolz 定理，得 <span class="tex-math">1/(nu_n)\to1/2</span>。</p>
<p><strong>（1 分）</strong>结论分。取倒数，得 <span class="tex-math">\lim\limits_{n\to\infty}n(1-x_n)=2</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">(0,1)</span> 一致连续，求证 <span class="tex-math">f(x)</span> 在 0 处右极限和 1 处左极限都存在且有限。进而 <span class="tex-math">f</span> 在 <span class="tex-math">[0,1]</span> 有唯一连续延拓.</p>
<p><strong>【解答】</strong> <span class="exam-note">（注：参考答案中本题列为第六题）</span></p>
<p><strong>（2 分）</strong>对端点 <span class="tex-math">a=0</span>，取 <span class="tex-math">w_n=1/(n+1)</span>。对 <span class="tex-math">a=1</span>，取 <span class="tex-math">w_n=1-1/(n+1)</span>。两种情况下 <span class="tex-math">w_n\in(0,1)</span> 且 <span class="tex-math">w_n\to a</span>，所以 <span class="tex-math">(w_n)</span> 是 Cauchy 数列。一致连续性保证 <span class="tex-math">(f(w_n))</span> 也是 Cauchy 数列（两端点各 1 分）。</p>
<p><strong>（2 分）</strong>由实数完备性，<span class="tex-math">f(w_n)</span> 在两种情况下分别收敛到有限实数 <span class="tex-math">L_0</span>、<span class="tex-math">L_1</span>（各 1 分）。记相应的极限为 <span class="tex-math">L_a</span>。</p>
<p><strong>（3 分）</strong>给定 <span class="tex-math">\varepsilon&gt;0</span>，由一致连续性取 <span class="tex-math">\delta&gt;0</span>，使 <span class="tex-math">|u-v|&lt;\delta</span> 时 <span class="tex-math">|f(u)-f(v)|&lt;\varepsilon/2</span>。对 <span class="tex-math">x\in(0,1)</span> 且 <span class="tex-math">|x-a|&lt;\delta/2</span>，取充分大的 <span class="tex-math">n</span>，使 <span class="tex-math">|w_n-a|&lt;\delta/2</span> 且 <span class="tex-math">|f(w_n)-L_a|&lt;\varepsilon/2</span>。于是 <span class="tex-math">|x-w_n|&lt;\delta</span>，从而（2 分） <span class="tex-math tex-display">|f(x)-L_a|\le|f(x)-f(w_n)|+|f(w_n)-L_a|&lt;\varepsilon.</span> 这就证明 <span class="tex-math">\lim_{x\to0^+}f(x)=L_0</span>、<span class="tex-math">\lim_{x\to1^-}f(x)=L_1</span>（1 分）。</p>
<p><strong>（2 分）</strong>定义 <span class="tex-math">F</span> 在 <span class="tex-math">(0,1)</span> 上等于 <span class="tex-math">f</span>，并令 <span class="tex-math">F(0)=L_0</span>、<span class="tex-math">F(1)=L_1</span>（1 分）。由上述单侧极限及 <span class="tex-math">f</span> 在内部的连续性，<span class="tex-math">F</span> 在 <span class="tex-math">[0,1]</span> 上连续（1 分）。</p>
<p><strong>（1 分）</strong>任意连续延拓的端点值均由相应的单侧极限决定，故延拓唯一。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">f</span> 在 <span class="tex-math">[0,1]</span> 连续. 记 <span class="tex-math tex-display">M=\max_{x\in[0,1]}f(x),\quad m=\min_{x\in[0,1]}f(x).</span> 并令 <span class="tex-math">G(x)=\max\limits_{t\in[0,1]}|f(t)-f(x)|</span>.</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>证明 <span class="tex-math">G(x)</span> 连续.</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>证明 <span class="tex-math">\min\limits_{x\in[0,1]}G(x)=\dfrac{M+m}{2}</span><span class="exam-errata">（勘误：应为 <span class="tex-math">\dfrac{M-m}{2}</span>）</span>.</p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="exam-note">（注：试卷第（2）问写作 <span class="tex-math">\frac{M+m}{2}</span>，参考答案的题干与证明均为 <span class="tex-math">\frac{M-m}{2}</span>）</span></p>
<p><strong>（2 分）</strong>固定 <span class="tex-math">x\in[0,1]</span>。由 <span class="tex-math">m\le f(t)\le M</span>，得 <span class="tex-math">|f(t)-f(x)|\le\max\{M-f(x),f(x)-m\}</span>，故 <span class="tex-math">G(x)</span> 也不超过右端。</p>
<p><strong>（2 分）</strong>取 <span class="tex-math">t</span> 为 <span class="tex-math">f</span> 的最大值点，得 <span class="tex-math">G(x)\ge M-f(x)</span>（1 分）。取 <span class="tex-math">t</span> 为最小值点，得 <span class="tex-math">G(x)\ge f(x)-m</span>（1 分）。因此 <span class="tex-math tex-display">G(x)=\max\{M-f(x),f(x)-m\}.</span></p>
<p><strong>（2 分）</strong>因为两个连续函数的最大值仍连续，故 <span class="tex-math">G</span> 在 <span class="tex-math">[0,1]</span> 上连续。</p>
<p><strong>（2 分）</strong>两个候选值的和是 <span class="tex-math">M-m</span>，故 <span class="tex-math">G(x)\ge(M-m)/2</span>。</p>
<p><strong>（2 分）</strong>若 <span class="tex-math">M&gt;m</span>，对 <span class="tex-math">f</span> 的最小值点与最大值点之间的区间应用介值定理，可取 <span class="tex-math">x_0</span> 使 <span class="tex-math">f(x_0)=(M+m)/2</span>。若 <span class="tex-math">M=m</span>，任取 <span class="tex-math">x_0\in[0,1]</span> 即可（1 分）。代入得 <span class="tex-math">G(x_0)=(M-m)/2</span>，所求最小值即为 <span class="tex-math">(M-m)/2</span>（1 分）。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><span class="tex-math">f</span> 连续. 若 <span class="tex-math">\forall n\in\mathbb{N}^+</span>, <span class="tex-math tex-display">f(x)=f\left(x+\frac{1}{n}\right)\qquad\forall x\in\left[0,1-\frac{1}{n}\right].</span> 求证 <span class="tex-math">f</span> 是常函数.</p>
<p>若只对 <span class="tex-math">n=2</span> 成立上式，可以推出 <span class="tex-math">f</span> 是常函数吗？</p>
<p><strong>【解答】</strong> <span class="exam-note">（注：参考答案中本题列为第四题，其题干为：设 <span class="tex-math">f\colon[0,1]\to\mathbb{R}</span> 连续，且对每个整数 <span class="tex-math">n\ge2</span> 及每个 <span class="tex-math">x\in[0,1-1/n]</span>，均有 <span class="tex-math">f(x+1/n)=f(x)</span>；并问若只要求该等式在 <span class="tex-math">n=2</span> 时对所有 <span class="tex-math">x\in[0,\frac{1}{2}]</span> 成立，结论是否仍成立）</span></p>
<p><strong>（2 分）</strong>固定整数 <span class="tex-math">n\ge2</span>。对 <span class="tex-math">k=0,\dots,n-1</span>，有 <span class="tex-math">k/n\in[0,1-1/n]</span>，故 <span class="tex-math tex-display">f((k+1)/n)=f(k/n).</span></p>
<p><strong>（2 分）</strong>逐次应用上式，得 <span class="tex-math">f(k/n)=f(0)</span>，其中 <span class="tex-math">k=0,\dots,n</span>。</p>
<p><strong>（3 分）</strong>任取 <span class="tex-math">x\in[0,1]</span>，令 <span class="tex-math">k_n=\lfloor nx\rfloor</span>，则 <span class="tex-math">0\le k_n\le n</span> 且 <span class="tex-math">0\le x-k_n/n&lt;1/n</span>，所以 <span class="tex-math">k_n/n\to x</span>（1 分）。由连续性，<span class="tex-math">f(x)=\lim_{n\to\infty}f(k_n/n)=f(0)</span>，故 <span class="tex-math">f</span> 为常值函数（2 分）。</p>
<p><strong>（1 分）</strong>当只要求 <span class="tex-math">n=2</span> 时，取 <span class="tex-math">f(x)=\cos(4\pi x)</span>。它连续，且 <span class="tex-math">f(0)=1</span>、<span class="tex-math">f(1/4)=-1</span>，所以非常值。</p>
<p><strong>（2 分）</strong>对所有 <span class="tex-math">x\in[0,1/2]</span>，有 <span class="tex-math">f(x+1/2)=\cos(4\pi x+2\pi)=f(x)</span>（1 分）。因此该函数满足 <span class="tex-math">n=2</span> 的条件，常值结论在此情形下不成立（1 分）。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>函数 <span class="tex-math tex-display">f(x)=\begin{cases} x^2\sin\dfrac{1}{x}, &amp; x\ne0\\[4pt] 0, &amp; x=0 \end{cases}</span> 求证：<span class="tex-math">f</span> 在 <span class="tex-math">\mathbb{R}</span> 可导，但 <span class="tex-math">f'</span> 在 0 不连续.</p>
<p><strong>【解答】</strong> <strong>（3 分）</strong>当 <span class="tex-math">x\ne0</span> 时，应用乘积法则和链式法则（1 分），得（2 分） <span class="tex-math tex-display">f'(x)=2x\sin(1/x)-\cos(1/x).</span></p>
<p><strong>（3 分）</strong>当 <span class="tex-math">h\ne0</span> 时，<span class="tex-math">\bigl(f(h)-f(0)\bigr)/h=h\sin(1/h)</span>（1 分）。由 <span class="tex-math">|h\sin(1/h)|\le|h|</span>（1 分），差商趋于 0，故 <span class="tex-math">f'(0)=0</span>，从而 <span class="tex-math">f</span> 处处可导（1 分）。</p>
<p><strong>（2 分）</strong>取 <span class="tex-math">x_n=1/(2\pi n)\to0</span>（1 分），则 <span class="tex-math">\sin(1/x_n)=0</span> 且 <span class="tex-math">\cos(1/x_n)=1</span>（1 分）。</p>
<p><strong>（2 分）</strong>代入得 <span class="tex-math">f'(x_n)=-1</span>（1 分），故 <span class="tex-math">f'(x_n)</span> 不趋于 <span class="tex-math">f'(0)=0</span>，从而 <span class="tex-math">f'</span> 在 0 处不连续（1 分）。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>求 <span class="tex-math">y=\dfrac{\ln x}{x}</span> 的 <span class="tex-math">n</span> 阶导.</p>
<p><strong>【解答】</strong> <strong>（1 分）</strong>结论分。记 <span class="tex-math">H_n=\sum_{k=1}^{n}1/k</span>，则 <span class="tex-math tex-display">y^{(n)}(x)=\frac{(-1)^n n!}{x^{n+1}}(\ln x-H_n).</span></p>
<p><strong>（2 分）</strong>当 <span class="tex-math">n=1</span> 时，求得 <span class="tex-math">y'(x)=(1-\ln x)/x^2</span>（1 分）。这与 <span class="tex-math">H_1=1</span> 时的通式相符（1 分）。</p>
<p><strong>（3 分）</strong>假设通式对 <span class="tex-math">n</span> 成立（1 分）。求导得下式，两项各 1 分： <span class="tex-math tex-display">y^{(n+1)}(x)=(-1)^n n!\bigl(-(n+1)x^{-n-2}(\ln x-H_n)+x^{-n-2}\bigr).</span></p>
<p><strong>（2 分）</strong>提出公因子 <span class="tex-math">(-1)^{n+1}(n+1)!/x^{n+2}</span>（1 分），括号内新增一项 <span class="tex-math">-1/(n+1)</span>（1 分），即 <span class="tex-math tex-display">y^{(n+1)}(x)=\frac{(-1)^{n+1}(n+1)!}{x^{n+2}}\left(\ln x-H_n-\frac{1}{n+1}\right).</span></p>
<p><strong>（2 分）</strong>由 <span class="tex-math">H_{n+1}=H_n+1/(n+1)</span> 得到 <span class="tex-math">n+1</span> 阶通式（1 分）。由数学归纳法，通式对所有正整数 <span class="tex-math">n</span> 成立（1 分）。</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p><span class="tex-math">f</span> 连续且一阶可导，<span class="tex-math">f(0)=f(1)=0</span>. 求证：存在 <span class="tex-math">c\in(0,1)</span> 使得 <span class="tex-math">f'(c)+\dfrac{f(c)}{1+c}=0</span>.</p>
<p>是否存在 <span class="tex-math">d\in(0,1)</span> 使得 <span class="tex-math">f'(d)+\dfrac{f(d)}{2+d}=0</span>？</p>
<p><strong>【解答】</strong> 两问各 5 分。以下前四步对每问各计 1 分，以同一个参数完成两问的论证可同时得分。</p>
<p><strong>（2 分）</strong>对 <span class="tex-math">a\in\{1,2\}</span>，定义 <span class="tex-math">F_a(x)=(a+x)f(x)</span>。</p>
<p><strong>（2 分）</strong><span class="tex-math">F_a</span> 在 <span class="tex-math">[0,1]</span> 上连续，在 <span class="tex-math">(0,1)</span> 上可导，且 <span class="tex-math">F_a(0)=F_a(1)=0</span>。</p>
<p><strong>（2 分）</strong>由乘积法则，<span class="tex-math">F_a'(x)=(a+x)f'(x)+f(x)</span>。</p>
<p><strong>（2 分）</strong>由罗尔定理，存在 <span class="tex-math">\xi_a\in(0,1)</span> 使 <span class="tex-math">F_a'(\xi_a)=0</span>，即 <span class="tex-math tex-display">(a+\xi_a)f'(\xi_a)+f(\xi_a)=0.</span></p>
<p><strong>（1 分）</strong>取 <span class="tex-math">a=1</span>、<span class="tex-math">c=\xi_1</span>。因 <span class="tex-math">1+c&gt;0</span>，等式两边除以 <span class="tex-math">1+c</span>，即得第一问的等式。</p>
<p><strong>（1 分）</strong>取 <span class="tex-math">a=2</span>、<span class="tex-math">d=\xi_2</span>。同理，两边除以 <span class="tex-math">2+d&gt;0</span>，即得第二问的等式。因此所求的 <span class="tex-math">d</span> 一定存在。</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>对于任意的 <span class="tex-math">x\in(0,1)</span> <span class="tex-math tex-display">\lim_{y\to0}\frac{f(x+y)+f(x-y)-2f(y)}{y}</span> <span class="exam-errata">（勘误：分子中 <span class="tex-math">-2f(y)</span> 应为 <span class="tex-math">-2f(x)</span>）</span>总存在. 求证：任给 <span class="tex-math">0&lt;a&lt;b&lt;1</span>，在 <span class="tex-math">(a,b)</span> 上总有一点可导.</p>
<p><strong>【解答】</strong> <span class="exam-note">（注：试卷分子中写作 <span class="tex-math">-2f(y)</span>；参考答案的题干为：设 <span class="tex-math">f\colon(0,1)\to\mathbb{R}</span> 连续，且对每个 <span class="tex-math">x\in(0,1)</span> 都有<br />
<span class="tex-math">\lim_{y\to0}\frac{f(x+y)+f(x-y)-2f(x)}{y}=0</span>，证明对任意 <span class="tex-math">0&lt;a&lt;b&lt;1</span>，存在 <span class="tex-math">x_0\in(a,b)</span> 使得 <span class="tex-math">f</span> 在 <span class="tex-math">x_0</span> 处可微）</span></p>
<p><strong>（2 分）</strong>任取 <span class="tex-math">0&lt;a&lt;b&lt;1</span>，记端点割线为 <span class="tex-math tex-display">L(t)=f(a)+\frac{f(b)-f(a)}{b-a}(t-a).</span> 令 <span class="tex-math">g(t)=f(t)-L(t)</span>（1 分），则 <span class="tex-math">g</span> 在 <span class="tex-math">[a,b]</span> 上连续且 <span class="tex-math">g(a)=g(b)=0</span>（1 分）。</p>
<p><strong>（1 分）</strong>若 <span class="tex-math">g</span> 在 <span class="tex-math">[a,b]</span> 上恒为零，则 <span class="tex-math">f</span> 在 <span class="tex-math">(a,b)</span> 上处处可微。</p>
<p><strong>（2 分）</strong>否则，<span class="tex-math">g</span> 在 <span class="tex-math">(a,b)</span> 内某点为正或为负。由最值定理，若有正值，则 <span class="tex-math">g</span> 取得正的最大值。若有负值，则 <span class="tex-math">g</span> 取得负的最小值（1 分）。由于 <span class="tex-math">g(a)=g(b)=0</span>，相应的最值点 <span class="tex-math">x_0</span> 必在 <span class="tex-math">(a,b)</span> 内（1 分）。</p>
<p><strong>（1 分）</strong><span class="tex-math">L</span> 是一次式或常数，故 <span class="tex-math">L(x_0+y)+L(x_0-y)-2L(x_0)=0</span>。因此 <span class="tex-math">g</span> 在 <span class="tex-math">x_0</span> 处满足题设的同一极限条件。</p>
<p><strong>（2 分）</strong>对充分小的 <span class="tex-math">y\ne0</span>，有 <span class="tex-math">x_0\pm y\in[a,b]</span>。由于 <span class="tex-math">x_0</span> 是最值点，<span class="tex-math">g(x_0+y)-g(x_0)</span> 与 <span class="tex-math">g(x_0-y)-g(x_0)</span> 同号或为零（1 分），故（1 分） <span class="tex-math tex-display">\left|\frac{g(x_0+y)-g(x_0)}{y}\right|\le\left|\frac{g(x_0+y)+g(x_0-y)-2g(x_0)}{y}\right|.</span></p>
<p><strong>（1 分）</strong>右端随 <span class="tex-math">y\to0</span> 趋于 0，所以左端也趋于 0，即 <span class="tex-math">g'(x_0)=0</span>。</p>
<p><strong>（1 分）</strong>因 <span class="tex-math">f=g+L</span>，得 <span class="tex-math">f</span> 在 <span class="tex-math">x_0\in(a,b)</span> 处可微，且 <span class="tex-math">f'(x_0)=(f(b)-f(a))/(b-a)</span>。</p>
</dd>
</dl>
</div>
