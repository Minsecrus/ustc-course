---
title: "2025 年秋季学期数学分析 A3 期中试卷及参考解答"
---

# 2025 年秋季学期数学分析 A3 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a3/2025-fall-midterm) / [答案](/math/mathematical-analysis-a3/2025-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/pdf/2025-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（91 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a3/pdf/2025-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/latex/2025-fall-midterm/2025-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/raw/2025-fall-midterm.pdf)

</div>

## 一、判别下列级数的敛散性（28 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>判别级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}n^2\sin\frac\pi{2^n}</span> 的敛散性。</p>
<p><strong>【解答】</strong> <strong>（本大题）给分建议：没有说明原因直接给出正确答案至多得3分。</strong></p>
<p>记 <span class="tex-math">a_n=n^2\sin\dfrac\pi{2^n}</span>，由比值判别法有： <span class="tex-math tex-display">\lim_{n\to\infty}\frac{a_{n+1}}{a_n}=\lim_{n\to\infty}\left[\frac{(n+1)^2}{n^2}\cdot\frac{\sin(\pi/2^{n+1})}{\sin(\pi/2^n)}\right]=\frac12&lt;1,</span> 因此级数收敛。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>判别级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\left(e-\left(1+\frac1n\right)^n\right)</span> 的敛散性。</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">a_n=e-(1+\frac1n)^n&gt;0</span>。由 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac1n</span> 发散和 <span class="tex-math tex-display">\lim_{n\to\infty}\frac{a_n}{1/n}=\frac e2,</span> 因此由比较判别法知级数发散。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>判别级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{\cos n}{n+\sqrt n}</span> 的敛散性。</p>
<p><strong>【解答】</strong> 由 Dirichlet 判别法知：<span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{\cos n}n</span> 收敛，注意到 <span class="tex-math tex-display">\frac{\cos n}{n+\sqrt n}=\frac{\cos n}n\cdot\frac1{1+1/\sqrt n},</span> 和 <span class="tex-math">\dfrac1{1+1/\sqrt n}</span> 单调递增收敛于1，因此利用 Abel 判别法知收敛。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>判别无穷乘积 <span class="tex-math">\displaystyle\prod_{n=2}^{\infty}\frac{n^3-1}{n^3+1}</span> 的敛散性。</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">\displaystyle a_n=\frac{n^3-1}{n^3+1}=1-\frac2{n^3+1}</span>。</p>
<p>法1. 直接计算其值为 <span class="tex-math">\dfrac23</span>。</p>
<p>法2. 考虑 <span class="tex-math tex-display">\ln a_n=\ln\left(1-\frac2{n^3+1}\right)\sim-\frac2{n^3}\qquad(n\to\infty).</span> 因为 <span class="tex-math">\displaystyle\sum_{n=2}^{\infty}\frac1{n^3}</span> 收敛，所以 <span class="tex-math">\displaystyle\sum_{n=2}^{\infty}\ln a_n</span> 绝对收敛，因此无穷乘积收敛（且收敛到非零值）。</p>
</dd>
</dl>
</div>

## 二、（12 分）

<div class="exam-body" v-pre>
<p>设数列 <span class="tex-math">\{a_n\}</span> 满足 <span class="tex-math">a_n\ne0</span> 且 <span class="tex-math">\displaystyle\lim_{n\to\infty}\frac n{a_n}=1</span>，讨论级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}(-1)^{n+1}\frac{a_n+a_{n+1}}{a_na_{n+1}}</span> 的绝对收敛性与条件收敛性。</p>
<p><strong>【解答】</strong> 注意到 <span class="tex-math">S_n=\dfrac1{a_1}+(-1)^{n+1}\dfrac1{a_{n+1}}</span>，利用题目条件可得：<span class="tex-math">\displaystyle\lim_{n\to\infty}S_n=\frac1{a_1}</span>，因此级数收敛。（6分）</p>
<p>不妨设 <span class="tex-math">a_n&gt;0</span>，注意到 <span class="tex-math tex-display">\lim_{n\to\infty}\frac{\dfrac{a_n+a_{n+1}}{a_na_{n+1}}}{1/n}=2,</span> 因此可知级数是条件收敛的。（6分）</p>
</div>

## 三、（16 分）

<div class="exam-body" v-pre>
<p>求下列幂级数的收敛域及和函数（其中 <span class="tex-math">H_n=1+\frac12+\cdots+\frac1n</span>）： <span class="tex-math tex-display">\sum_{n=1}^{\infty}\frac{x^n}n,\qquad \sum_{n=1}^{\infty}H_nx^n.</span></p>
<p><strong>【解答】</strong> 1. 第一个幂级数 <span class="tex-math tex-display">S_1(x)=\sum_{n=1}^{\infty}\frac{x^n}n.</span> 收敛半径用根值判别法或比值判别法： <span class="tex-math tex-display">\lim_{n\to\infty}\left|\frac{a_{n+1}}{a_n}\right|=\lim_{n\to\infty}\frac n{n+1}=1,</span> 所以收敛半径 <span class="tex-math">R=1</span>。当 <span class="tex-math">x=1</span> 时，级数为 <span class="tex-math">\sum\frac1n</span> 调和级数，发散。当 <span class="tex-math">x=-1</span> 时，级数为 <span class="tex-math">\sum\frac{(-1)^n}n</span> 交错调和级数，收敛。因此收敛域为：<span class="tex-math">[-1,1)</span>。（4分）</p>
<p>已知公式（对 <span class="tex-math">|x|&lt;1</span>）：<span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{x^n}n=-\ln(1-x)</span>。</p>
<p>在 <span class="tex-math">x=-1</span> 时也成立（Abel 定理）：<span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^n}n=-\ln2</span>。</p>
<p>所以：（4分）<span class="tex-math">\displaystyle S_1(x)=-\ln(1-x),\quad x\in[-1,1)</span>。</p>
<p>2. 第二个幂级数 <span class="tex-math tex-display">S_2(x)=\sum_{n=1}^{\infty}H_nx^n,\qquad H_n=1+\frac12+\cdots+\frac1n.</span> 注意到 <span class="tex-math">\displaystyle\limsup_{n\to\infty}\sqrt[n]{H_n}=1</span>，因此收敛半径 <span class="tex-math">R=1</span>。当 <span class="tex-math">x=1</span> 时，<span class="tex-math">H_n\to\infty</span> 时，一般项不趋于0，发散。当 <span class="tex-math">x=-1</span> 时，<span class="tex-math">H_n</span> 递增趋于 <span class="tex-math">+\infty</span>，<span class="tex-math">(-1)^nH_n</span> 不趋于0（因 <span class="tex-math">H_n</span> 不趋于0），所以发散。因此收敛域为：<span class="tex-math">(-1,1)</span>。（4分）</p>
<p>注意到 <span class="tex-math tex-display">\begin{aligned}
\sum_{n=1}^{\infty}H_nx^n
&amp;=\sum_{n=1}^{\infty}\sum_{k=1}^n\frac1k x^n
=\sum_{k=1}^{\infty}\frac1k\sum_{n=k}^{\infty}x^n\\
&amp;=\sum_{k=1}^{\infty}\frac1k\cdot\frac{x^k}{1-x}
=\frac1{1-x}\sum_{k=1}^{\infty}\frac{x^k}k.
\end{aligned}</span> 所以：（4分）<span class="tex-math">\displaystyle S_2(x)=\frac{-\ln(1-x)}{1-x},\quad |x|&lt;1</span>。</p>
</div>

## 四、（12 分）

<div class="exam-body" v-pre>
<p>设函数列 <span class="tex-math">f_n(x)=n^\alpha xe^{-nx}</span>（<span class="tex-math">n=1,2,\cdots</span>，<span class="tex-math">\alpha\in\mathbb R</span>），讨论 <span class="tex-math">\{f_n(x)\}</span> 在区间 <span class="tex-math">[0,1]</span> 上的一致收敛性。</p>
<p><strong>【解答】</strong> 注意到当 <span class="tex-math">x=0</span> 时，<span class="tex-math">f_n(0)=0</span>。当 <span class="tex-math">x&gt;0</span> 时，<span class="tex-math">e^{-nx}\to0</span> 的速度快于 <span class="tex-math">n^\alpha</span> 的增长，因此 <span class="tex-math tex-display">\lim_{n\to\infty}f_n(x)=0,\qquad\forall x\in[0,1].</span> 故极限函数为（4分）<span class="tex-math">f(x)\equiv0,\ x\in[0,1]</span>。</p>
<p>定义（2分） <span class="tex-math tex-display">M_n=\sup_{x\in[0,1]}|f_n(x)-f(x)|=\sup_{x\in[0,1]}n^\alpha xe^{-nx}.</span> 令 <span class="tex-math">g(x)=xe^{-nx}</span>，求导： <span class="tex-math tex-display">g'(x)=e^{-nx}-nxe^{-nx}=e^{-nx}(1-nx).</span> 令 <span class="tex-math">g'(x)=0</span>，得 <span class="tex-math">x=1/n</span>（当 <span class="tex-math">n\ge2</span> 时该点在区间内）。计算： <span class="tex-math tex-display">g\left(\frac1n\right)=\frac1n e^{-1}.</span> 因此 <span class="tex-math">\displaystyle M_n=n^\alpha\cdot\frac1n e^{-1}=\frac1e n^{\alpha-1}</span>。</p>
<p>其一致收敛等价于 <span class="tex-math">\lim_{n\to\infty}M_n=0</span>，因此函数列 <span class="tex-math">\{f_n(x)\}</span> 在 <span class="tex-math">[0,1]</span> 上当且仅当 <span class="tex-math">\alpha&lt;1</span> 时一致收敛于极限函数 <span class="tex-math">f(x)\equiv0</span>。（6分）</p>
</div>

## 五、（10 分）

<div class="exam-body" v-pre>
<p>设单调递减数列 <span class="tex-math">\{a_n\}</span> 满足 <span class="tex-math">\displaystyle\lim_{n\to\infty}a_n=0</span> 且 <span class="tex-math">\displaystyle\left\{\sum_{k=1}^n(a_k-a_n)\right\}</span> 有界，证明级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}a_n</span> 收敛。</p>
<p><strong>【解答】</strong> 证明：由题目条件知，存在 <span class="tex-math">M&gt;0</span> 使得 <span class="tex-math">0\le S_n-na_n\le M</span>。对于任意的 <span class="tex-math">m\le n</span>，有 <span class="tex-math tex-display">M\ge\sum_{k=1}^m(a_k-a_n)+\sum_{k=m+1}^n(a_k-a_n)\ge\sum_{k=1}^m(a_k-a_n)=S_m-ma_n,\qquad(4)</span> 令 <span class="tex-math">n\to\infty</span> 可得 <span class="tex-math">S_m\le M</span>。由于 <span class="tex-math">a_n\ge0</span>，因此级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}a_n</span> 收敛。（6分）</p>
</div>

## 六、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\{f_n(x)\}</span> 是 <span class="tex-math">[a,b]</span> 上的连续函数列，且对每个 <span class="tex-math">x\in[a,b]</span>，数列 <span class="tex-math">\{f_n(x)\}</span> 单调增加收敛于 <span class="tex-math">f(x)</span>，证明函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,b]</span> 上必有最小值。</p>
<p><strong>【解答】</strong> 证明：<strong>先证：<span class="tex-math">f(x)</span> 有下界且下确界有限。</strong> 由题目中的单调收敛的条件知，对所有 <span class="tex-math">x</span>，<span class="tex-math">f(x)\ge f_1(x)</span>。而 <span class="tex-math">f_1(x)</span> 连续，在 <span class="tex-math">[a,b]</span> 上有最小值 <span class="tex-math">m_1</span>，于是 <span class="tex-math tex-display">f(x)\ge m_1&gt;-\infty,</span> 这表明 <span class="tex-math">f(x)</span> 有下界且下确界 <span class="tex-math">m=\inf_{x\in[a,b]}f(x)&gt;-\infty</span>。（3分）</p>
<p><strong>问题转化为证明：存在 <span class="tex-math">x^*\in[a,b]</span> 使得 <span class="tex-math">f(x^*)=m</span> 即可。证明正确（7分）</strong></p>
<p><strong>方法一、</strong> 由下确界定义知，存在序列 <span class="tex-math">\{y_k\}\subset[a,b]</span> 使得 <span class="tex-math">\displaystyle\lim_{k\to\infty}f(y_k)=m</span>。假设 <span class="tex-math">f(x)&gt;m</span> 对所有 <span class="tex-math">x</span> 成立，那么对每个 <span class="tex-math">x</span>，存在自然数 <span class="tex-math">n_x</span> 使得 <span class="tex-math tex-display">f_{n_x}(x)&gt;m.</span> 因为 <span class="tex-math">f_{n_x}</span> 连续，存在开邻域 <span class="tex-math">U_x</span> 使得 <span class="tex-math tex-display">f_{n_x}(y)&gt;m\qquad\forall y\in U_x\cap[a,b].</span> 由 <span class="tex-math">f_n(y)</span> 单调增，当 <span class="tex-math">n\ge n_x</span> 时，<span class="tex-math">f_n(y)\ge f_{n_x}(y)&gt;m</span>，所以 <span class="tex-math tex-display">f(y)=\lim_{n\to\infty}f_n(y)\ge f_{n_x}(y)&gt;m.</span> 由于 <span class="tex-math">[a,b]</span> 被这些 <span class="tex-math">U_x</span> 覆盖，存在有限子覆盖 <span class="tex-math">U_{x_1},\ldots,U_{x_r}</span>。令 <span class="tex-math tex-display">N=\max\{n_{x_1},\ldots,n_{x_r}\}.</span> 则对任意 <span class="tex-math">y\in[a,b]</span>，<span class="tex-math">y</span> 属于某个 <span class="tex-math">U_{x_j}</span>，于是 <span class="tex-math tex-display">f_N(y)\ge f_{n_{x_j}}(y)&gt;m.</span> 由于 <span class="tex-math">f_N</span> 连续，在紧集 <span class="tex-math">[a,b]</span> 上有最小值 <span class="tex-math">\mu_N=\min_{[a,b]}f_N</span>，那么 <span class="tex-math">\mu_N&gt;m</span>。</p>
<p>由 <span class="tex-math">f_n\uparrow f</span>，有 <span class="tex-math">f(y)\ge f_N(y)\ge\mu_N&gt;m</span> 对所有 <span class="tex-math">y</span> 成立。于是 <span class="tex-math">\inf_{[a,b]}f\ge\mu_N&gt;m</span>，这与 <span class="tex-math">m=\inf f</span> 矛盾。矛盾说明假设“<span class="tex-math">f(x)&gt;m</span> 对所有 <span class="tex-math">x</span>”错误，因此存在 <span class="tex-math">x^*\in[a,b]</span> 使得 <span class="tex-math">f(x^*)=m</span>，即 <span class="tex-math">f</span> 在 <span class="tex-math">[a,b]</span> 上取得最小值。</p>
<p><strong>方法二、</strong> 由下确界定义知，存在序列 <span class="tex-math">\{y_k\}\subset[a,b]</span> 使得 <span class="tex-math">\lim_{k\to\infty}f(y_k)=m</span>。由于 <span class="tex-math">\{y_k\}\subset[a,b]</span>，因此存在收敛子列 <span class="tex-math">\{y_{k_j}\}</span> 使得 <span class="tex-math">\lim_{j\to\infty}y_{k_j}=x^*\in[a,b]</span>。断言：<span class="tex-math">f(x^*)=m</span>。</p>
<p>由 <span class="tex-math">m</span> 的定义显然知：<span class="tex-math">f(x^*)\ge m</span>。由于 <span class="tex-math">\lim_{n\to\infty}f_n(x^*)=f(x^*)</span>，于是 <span class="tex-math">\forall\epsilon&gt;0,\ \exists N\in\mathbb N^*</span> 使得当 <span class="tex-math">n\ge N</span> 时，有 <span class="tex-math tex-display">f(x^*)-f_n(x^*)&lt;\frac\epsilon2.</span> 特别地，<span class="tex-math">f_N(x^*)&gt;f(x^*)-\epsilon/2</span>。又函数 <span class="tex-math">f_N(x)</span> 连续，因此 <span class="tex-math">\exists\delta&gt;0</span> 使得当 <span class="tex-math">|x-x^*|&lt;\delta</span> 时有 <span class="tex-math tex-display">f_N(x)&gt;f_N(x^*)-\frac\epsilon2&gt;f(x^*)-\epsilon.</span> 从而有：<span class="tex-math">f(x)\ge f_N(x)&gt;f_N(x^*)-\epsilon/2&gt;f(x^*)-\epsilon</span>。</p>
<p>特别地有，<span class="tex-math">f(y_{k_j})\ge f(x^*)-\epsilon</span>，和 <span class="tex-math">m\ge f(x^*)-\epsilon</span>，由 <span class="tex-math">\epsilon</span> 的任意性可知成立。</p>
</div>

## 七、（12 分）

<div class="exam-body" v-pre>
<p>设定义在 <span class="tex-math">\mathbb R</span> 上的函数 <span class="tex-math">f(x)</span> 满足：1. <span class="tex-math">f(x)</span> 在 <span class="tex-math">x=0</span> 处连续；2. <span class="tex-math">g(x)=f(2x)-f(x)</span> 在 <span class="tex-math">\mathbb R</span> 上连续可导。</p>
<p>证明 <span class="tex-math">f(x)</span> 在 <span class="tex-math">\mathbb R</span> 上连续可导。</p>
<p><strong>【解答】</strong> 证明：注意到：（3分） <span class="tex-math tex-display">S(x)=\sum_{n=1}^{\infty}g\left(\frac x{2^n}\right)=\sum_{n=1}^{\infty}\left[f\left(\frac x{2^{n-1}}\right)-f\left(\frac x{2^n}\right)\right]=f(x)-f(0).</span> <span class="tex-math">\forall a&gt;0</span>，考察区间 <span class="tex-math">[-a,a]</span>，则 <span class="tex-math">g(x)\in C^1([-a,a])</span>。从而存在常数 <span class="tex-math">M&gt;0</span> 使得 <span class="tex-math">|g'(x)|\le M,\ x\in[-a,a]</span> 上成立。进一步注意到 <span class="tex-math">g(0)=0</span>，并利用微分中值定理得 <span class="tex-math tex-display">\left|g\left(\frac x{2^n}\right)\right|=\left|g\left(\frac x{2^n}\right)-g(0)\right|=\left|g'(\xi)\cdot\frac x{2^n}\right|\le M\left|\frac x{2^n}\right|\le M\frac a{2^n},\quad x\in[-a,a].</span> 由 Weierstrass M-判别法，<span class="tex-math">\sum_{n=1}^{\infty}g(x/2^n)</span> 在 <span class="tex-math">[-a,a]</span> 上一致收敛。（3分）</p>
<p>考虑导数项： <span class="tex-math tex-display">\frac{\mathrm d}{\mathrm dx}\left[g\left(\frac x{2^n}\right)\right]=\frac1{2^n}g'\left(\frac x{2^n}\right),</span> 并且 <span class="tex-math">\left|\frac1{2^n}g'(x/2^n)\right|\le M/2^n</span>，所以 <span class="tex-math">\sum_{n=1}^{\infty}\frac1{2^n}g'(x/2^n)</span> 在 <span class="tex-math">[-a,a]</span> 上一致收敛。（3分）</p>
<p>从而有 <span class="tex-math">S(x)=f(x)-f(0)</span> 在 <span class="tex-math">[-a,a]</span> 上连续可微。由 <span class="tex-math">a</span> 的任意性可知，<span class="tex-math">f(x)</span> 在 <span class="tex-math">\mathbb R</span> 上连续可微。（3分）</p>
</div>
