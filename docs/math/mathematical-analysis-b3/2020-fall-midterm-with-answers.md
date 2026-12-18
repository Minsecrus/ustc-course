---
title: "2020 年秋季学期数学分析 B3 期中试卷及参考解答"
---

# 2020 年秋季学期数学分析 B3 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b3/2020-fall-midterm) / [答案](/math/mathematical-analysis-b3/2020-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2020-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（84 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2020-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2020-fall-midterm/2020-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/2020-fall-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">\{\lambda_n\}</span> 是一个正数列，<span class="tex-math">\sum_{n=1}^{\infty}\lambda_n=+\infty</span>，数列 <span class="tex-math">\{x_n\}</span> 收敛到实数 <span class="tex-math">a</span>。求如下数列的极限： <span class="tex-math tex-display">y_n=\frac{\lambda_1x_1+\lambda_2x_2+\cdots+\lambda_nx_n}{\lambda_1+\lambda_2+\cdots+\lambda_n}.</span></p>
<p><strong>【解答】</strong> 令 <span class="tex-math">L_n=\sum_{j=1}^n\lambda_j\to\infty</span>。给定 <span class="tex-math">\varepsilon&gt;0</span>，取 <span class="tex-math">N</span> 使 <span class="tex-math">j&gt;N</span> 时 <span class="tex-math">|x_j-a|&lt;\varepsilon</span>，则 <span class="tex-math tex-display">|y_n-a|\le\frac{\sum_{j=1}^N\lambda_j|x_j-a|}{L_n}
+\frac{\sum_{j=N+1}^n\lambda_j\varepsilon}{L_n}
\le\frac{C_N}{L_n}+\varepsilon.</span> 先令 <span class="tex-math">n\to\infty</span>，再令 <span class="tex-math">\varepsilon\downarrow0</span>，得 <span class="tex-math">\boxed{y_n\to a}</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（15 分）设函数 <span class="tex-math">f</span> 是 <span class="tex-math">2\pi</span> 周期的 <span class="tex-math">k</span> 阶连续可微函数（<span class="tex-math">k\ge1</span>），<span class="tex-math">a_n</span>（<span class="tex-math">n\ge0</span>）、<span class="tex-math">b_n</span>（<span class="tex-math">n\ge1</span>）是 <span class="tex-math">f</span> 的 Fourier 系数。证明 <span class="tex-math tex-display">a_n=o\left(\frac1{n^k}\right),\qquad b_n=o\left(\frac1{n^k}\right).</span></p>
<p><strong>【解答】</strong> <strong>关于 <span class="tex-math">a_n</span>。</strong>对 <span class="tex-math">n\ge1</span>，取 <span class="tex-math">a_n=\pi^{-1}\int_{-\pi}^{\pi}f(x)\cos nx\,\mathrm dx</span>。若 <span class="tex-math">g</span> 为 <span class="tex-math">2\pi</span> 周期的 <span class="tex-math">C^1</span> 函数，则分部积分给出 <span class="tex-math tex-display">\int_{-\pi}^{\pi}g\cos nx=-\frac1n\int_{-\pi}^{\pi}g'\sin nx,\qquad
\int_{-\pi}^{\pi}g\sin nx=\frac1n\int_{-\pi}^{\pi}g'\cos nx.</span> 边界项因正弦端点为零及 <span class="tex-math">g(\pi)=g(-\pi)</span> 消失。<span class="tex-math">f^{(j)}</span> 对 <span class="tex-math">0\le j\le k</span> 均连续且周期，迭代 <span class="tex-math">k</span> 次可得 <span class="tex-math tex-display">n^ka_n=\frac{\pm1}{\pi}\int_{-\pi}^{\pi}f^{(k)}(x)\,\theta_k(nx)\,\mathrm dx,</span> 其中 <span class="tex-math">k</span> 偶时 <span class="tex-math">\theta_k=\cos</span>，奇时 <span class="tex-math">\theta_k=\sin</span>。由 Riemann–Lebesgue 引理，右端趋于零，故 <span class="tex-math">a_n=o(n^{-k})</span>。</p>
<p><strong>关于 <span class="tex-math">b_n</span>。</strong>取 <span class="tex-math">b_n=\pi^{-1}\int_{-\pi}^{\pi}f(x)\sin nx\,\mathrm dx</span>。同样利用周期性反复分部积分 <span class="tex-math">k</span> 次，得 <span class="tex-math tex-display">n^kb_n=\frac{\pm1}{\pi}\int_{-\pi}^{\pi}f^{(k)}(x)\,\eta_k(nx)\,\mathrm dx,</span> 其中 <span class="tex-math">k</span> 偶时 <span class="tex-math">\eta_k=\sin</span>，奇时 <span class="tex-math">\eta_k=\cos</span>。例如第一步为 <span class="tex-math">b_n=(\pi n)^{-1}\int f'\cos nx</span>。<span class="tex-math">f^{(k)}</span> 连续可积，Riemann–Lebesgue 引理给出右端趋于零，故 <span class="tex-math">b_n=o(n^{-k})</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">f</span> 是有界闭区间 <span class="tex-math">[a,b]</span> 上的连续函数且 <span class="tex-math">f(a)=f(b)=1</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 <span class="tex-math">f^{-1}(1)=\{x\in[a,b]\mid f(x)=1\}</span> 是闭集；</p>
<p><strong>【解答】</strong> <span class="tex-math">\{1\}</span> 为 <span class="tex-math">\mathbb R</span> 中闭集，<span class="tex-math">f</span> 连续，所以 <span class="tex-math">f^{-1}(\{1\})</span> 在 <span class="tex-math">[a,b]</span> 中相对闭；又 <span class="tex-math">[a,b]</span> 在 <span class="tex-math">\mathbb R</span> 中闭，故该原像在 <span class="tex-math">\mathbb R</span> 中也闭。 具体地，若 <span class="tex-math">x_j</span> 属于该原像且 <span class="tex-math">x_j\to x\in\mathbb R</span>，则 <span class="tex-math">x\in[a,b]</span>，且 <span class="tex-math">f(x)=\lim_jf(x_j)=1</span>，所以 <span class="tex-math">x</span> 仍在原像中。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明集合 <span class="tex-math">D=[a,b]\setminus f^{-1}(1)</span> 是一个开集；</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">f(a)=f(b)=1</span>，有 <span class="tex-math">D\subset(a,b)</span>。任取 <span class="tex-math">x\in D</span>，令 <span class="tex-math">\eta=|f(x)-1|&gt;0</span>。由连续性，存在 <span class="tex-math">\delta_0&gt;0</span>，使 <span class="tex-math">y\in[a,b]</span> 且 <span class="tex-math">|y-x|&lt;\delta_0</span> 时 <span class="tex-math">|f(y)-f(x)|&lt;\eta/2</span>。取 <span class="tex-math tex-display">0&lt;\delta\le\min\{\delta_0,(x-a)/2,(b-x)/2\}.</span> 则 <span class="tex-math">|y-x|&lt;\delta</span> 时 <span class="tex-math">y\in[a,b]</span> 且 <span class="tex-math">|f(y)-1|&gt;\eta/2</span>，故 <span class="tex-math">(x-\delta,x+\delta)\subset D</span>。因此 <span class="tex-math">D</span> 在 <span class="tex-math">\mathbb R</span> 中开。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">D</span> 分解为一列两两无交的开区间（有限或者可数）<span class="tex-math">\{(a_n,b_n)\mid n=1,2,\ldots\}</span> 的并集。证明：数集 <span class="tex-math">E=\{b_n-a_n\mid n=1,2,\ldots\}</span> 有最大元。</p>
<p><strong>【解答】</strong> 对题设分解中的非空区间，记 <span class="tex-math">\ell_n=b_n-a_n&gt;0</span>。因各区间不交且含于 <span class="tex-math">[a,b]</span>，任意有限个区间的长度之和至多为 <span class="tex-math">b-a</span>。取任一区间的长度 <span class="tex-math">\ell_*&gt;0</span>，则长度至少为 <span class="tex-math">\ell_*</span> 的区间数至多为 <span class="tex-math">(b-a)/\ell_*</span>。这个非空有限集里最大的长度就是全部长度的最大值。若允许空族，即 <span class="tex-math">f\equiv1</span>，则 <span class="tex-math">E=\varnothing</span>，没有最大元；以上结论在有区间的题设下成立。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">f</span> 是区间 <span class="tex-math">[0,1]</span> 上的黎曼可积函数，且 <span class="tex-math">f</span> 在 <span class="tex-math">x=0</span> 连续。定义函数列 <span class="tex-math">f_n</span> 如下： <span class="tex-math tex-display">f_n(x)=\int_0^x f(t^n)\,\mathrm{d}t,\qquad x\in[0,1],\ n=1,2,\ldots.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求函数列 <span class="tex-math">\{f_n\}</span> 的极限（不需要证明）；</p>
<p><strong>【解答】</strong> 所求极限为 <span class="tex-math">xf(0)</span>（<span class="tex-math">0\le x\le1</span>）。事实上，固定 <span class="tex-math">n</span> 时 <span class="tex-math">f(t^n)</span> 黎曼可积：在 <span class="tex-math">[a,1]</span>（<span class="tex-math">a&gt;0</span>）上，从 <span class="tex-math">[a^n,1]</span> 拉回分割，因逆函数 <span class="tex-math">s^{1/n}</span> 在该区间 Lipschitz，所得 Darboux 上下和之差不超过常数倍的原差；<span class="tex-math">[0,a]</span> 可用有界性控制。令 <span class="tex-math">M=\sup_{[0,1]}|f|</span>。对任意 <span class="tex-math">\varepsilon&gt;0</span>，取 <span class="tex-math">0&lt;\eta&lt;1</span> 使 <span class="tex-math">0\le u\le\eta</span> 时 <span class="tex-math">|f(u)-f(0)|&lt;\varepsilon</span>。对所有 <span class="tex-math">x\in[0,1]</span>， <span class="tex-math tex-display">|f_n(x)-xf(0)|\le\int_0^x|f(t^n)-f(0)|\,\mathrm dt
\le\varepsilon+2M(1-\eta^{1/n}).</span> 令 <span class="tex-math">n\to\infty</span>，再令 <span class="tex-math">\varepsilon\downarrow0</span>，得到所求极限。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明函数列 <span class="tex-math">\{f_n\}</span> 一致收敛。</p>
<p><strong>【解答】</strong> <span class="tex-math">f</span> 黎曼可积，故有界，设 <span class="tex-math">|f|\le M</span>。每个 <span class="tex-math">t\mapsto f(t^n)</span> 在 <span class="tex-math">[0,1]</span> 上仍黎曼可积：在任意 <span class="tex-math">[\rho,1]</span>（<span class="tex-math">\rho&gt;0</span>）上，换元 <span class="tex-math">s=t^n</span> 的逆映射导数有界，将 <span class="tex-math">f</span> 的零测不连续点集拉回仍是零测集；在 0 点，由 <span class="tex-math">f</span> 在 0 连续，复合函数也连续。因此积分有定义。 给定 <span class="tex-math">\varepsilon&gt;0</span>，取 <span class="tex-math">0&lt;\delta&lt;1</span> 使 <span class="tex-math">0\le s&lt;\delta</span> 时 <span class="tex-math">|f(s)-f(0)|&lt;\varepsilon</span>。令 <span class="tex-math">c_n=\delta^{1/n}\to1</span>。对一切 <span class="tex-math">x\in[0,1]</span>， <span class="tex-math tex-display">|f_n(x)-f(0)x|
\le\int_0^1|f(t^n)-f(0)|\,\mathrm dt
\le\varepsilon c_n+2M(1-c_n)
\le\varepsilon+2M(1-c_n).</span> 分割端点的单点值不影响积分。右端与 <span class="tex-math">x</span> 无关，先令 <span class="tex-math">n\to\infty</span> 再令 <span class="tex-math">\varepsilon\downarrow0</span>，得到 <span class="tex-math">f_n\to f(0)x</span> 一致。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">\{x_n\}</span> 是一个有界数列，<span class="tex-math">E</span> 是它的极限点集。若 <span class="tex-math">\lim\limits_{n\to\infty}(x_{n+1}-x_n)=0</span>，证明 <span class="tex-math">E</span> 是一个闭区间（包含独点集的情形）。</p>
<p><strong>【解答】</strong> 有界性保证极限点集 <span class="tex-math">E</span> 非空且有界。若 <span class="tex-math">y_j\in E</span> 且 <span class="tex-math">y_j\to y</span>，可递归取 <span class="tex-math">n_j&gt;n_{j-1}</span> 使 <span class="tex-math">|x_{n_j}-y_j|&lt;1/j</span>，故 <span class="tex-math">x_{n_j}\to y</span>，即 <span class="tex-math">E</span> 闭。因此 <span class="tex-math">E</span> 为非空紧集，设 <span class="tex-math">\alpha=\min E</span>、<span class="tex-math">\beta=\max E</span>。</p>
<p>任取 <span class="tex-math">\alpha&lt;c&lt;\beta</span>。对每个 <span class="tex-math">\varepsilon&gt;0</span>，充分大的 <span class="tex-math">j</span> 均有 <span class="tex-math">|x_{j+1}-x_j|&lt;\varepsilon</span>。由于 <span class="tex-math">\alpha,\beta</span> 都是子列极限，在任意大的指标后可先取 <span class="tex-math">x_p&lt;c</span>，再取 <span class="tex-math">x_q&gt;c</span>，其中 <span class="tex-math">q&gt;p</span>。令 <span class="tex-math">m</span> 是从 <span class="tex-math">p</span> 之后首次满足 <span class="tex-math">x_m\ge c</span> 的指标，则 <span class="tex-math tex-display">x_{m-1}&lt;c\le x_m,\qquad 0\le x_m-c&lt;|x_m-x_{m-1}|&lt;\varepsilon.</span> 依次取 <span class="tex-math">\varepsilon=1/k</span>，并让每次起点晚于上一次所取指标，得到趋于 <span class="tex-math">c</span> 的子列。因此 <span class="tex-math">(\alpha,\beta)\subset E</span>，结合端点及最大最小性，<span class="tex-math">E=[\alpha,\beta]</span>；<span class="tex-math">\alpha=\beta</span> 时为独点集。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（15 分）设幂级数 <span class="tex-math">\sum_{n=1}^{\infty}a_nx^n</span> 的收敛半径是 <span class="tex-math">1</span>，且 <span class="tex-math">na_n\to0</span>（<span class="tex-math">n\to\infty</span>）。记 <span class="tex-math">f(x)=\sum_{n=1}^{\infty}a_nx^n</span>，证明：若 <span class="tex-math">\lim\limits_{x\to1^-}f(x)=A</span>，则 <span class="tex-math">\sum_{n=1}^{\infty}a_n=A</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">S_N=\sum_{n=1}^N a_n</span>，<span class="tex-math">r_N=1-1/N</span>（<span class="tex-math">N\ge2</span>）。收敛半径为 1 保证 <span class="tex-math">f(r_N)</span> 绝对收敛，可写 <span class="tex-math tex-display">S_N-f(r_N)=\sum_{n=1}^Na_n(1-r_N^n)-\sum_{n&gt;N}a_nr_N^n.</span> 利用 <span class="tex-math">1-r_N^n\le n/N</span>，第一项绝对值至多 <span class="tex-math">\frac1N\sum_{n=1}^N|na_n|\to0</span>，这是趋零数列的 Cesàro 平均。 令 <span class="tex-math">\eta_N=\sup_{n&gt;N}|na_n|\to0</span>，第二项绝对值至多 <span class="tex-math tex-display">\eta_N\sum_{n&gt;N}\frac{r_N^n}{n}
\le\frac{\eta_N}{N+1}\frac{r_N^{N+1}}{1-r_N}
\le\eta_N\longrightarrow0.</span> 因此 <span class="tex-math">S_N-f(r_N)\to0</span>，再由 <span class="tex-math">r_N\to1^-</span> 和题设 <span class="tex-math">f(r_N)\to A</span>，得 <span class="tex-math">S_N\to A</span>，即 <span class="tex-math">\sum_{n=1}^\infty a_n=A</span>。</p>
</dd>
</dl>
</div>
