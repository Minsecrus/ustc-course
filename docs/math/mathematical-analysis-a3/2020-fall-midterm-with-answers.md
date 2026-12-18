---
title: "2020 年秋季学期数学分析 A3 期中试卷及参考解答"
---

# 2020 年秋季学期数学分析 A3 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a3/2020-fall-midterm) / [答案](/math/mathematical-analysis-a3/2020-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/pdf/2020-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（100 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a3/pdf/2020-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/latex/2020-fall-midterm/2020-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/raw/2020-fall-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<p><span class="tex-math">\mathbb R</span> 为实直线，<span class="tex-math">\mathbb R^n</span> 为 <span class="tex-math">n</span> 维欧氏空间。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（18分）判断如下三个级数是否收敛： <span class="tex-math tex-display">\sum_{n=0}^{\infty}\frac{(-2)^n+3^n}{4^n},\qquad\sum_{n=1}^{\infty}\frac1{n(n+3)},\qquad\sum_{n=2}^{\infty}\frac1{n\sqrt{\ln n}}.</span> 并对其中收敛的级数求和。</p>
<p><strong>【解答】</strong> <strong>第一个级数.</strong> 两公比分别为 <span class="tex-math">-1/2</span>、<span class="tex-math">3/4</span>，绝对值均小于 <span class="tex-math">1</span>，因此两几何级数绝对收敛且可相加： <span class="tex-math tex-display">\sum_{n=0}^\infty\frac{(-2)^n+3^n}{4^n}
=\frac1{1+1/2}+\frac1{1-3/4}=\frac{14}{3}.</span></p>
<p><strong>第二个级数.</strong> 因为 <span class="tex-math">\frac1{n(n+3)}=\frac13(\frac1n-\frac1{n+3})</span>，所以 <span class="tex-math tex-display">S_N=\frac13\left(1+\frac12+\frac13-\frac1{N+1}-\frac1{N+2}-\frac1{N+3}\right)
\longrightarrow\frac{11}{18}.</span> 原级数为正项级数，故亦绝对收敛。</p>
<p><strong>第三个级数.</strong> <span class="tex-math">h(x)=1/(x\sqrt{\ln x})</span> 在 <span class="tex-math">x\ge2</span> 连续、为正且单调递减，而 <span class="tex-math tex-display">\int_2^A h(x)\,\mathrm{d}x=2\sqrt{\ln A}-2\sqrt{\ln2}\longrightarrow+\infty.</span> 由积分判别法，原正项级数发散。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（8分）设 <span class="tex-math">\alpha&gt;0</span>。讨论无穷乘积 <span class="tex-math">\displaystyle\prod_{n=1}^{\infty}\left(1+\frac1{n^\alpha}\right)</span> 的收敛性。</p>
<p><strong>【解答】</strong> 因 <span class="tex-math">\alpha&gt;0</span>，有 <span class="tex-math">\ln(1+n^{-\alpha})\sim n^{-\alpha}</span>，故对数级数与 <span class="tex-math">p</span> 级数 <span class="tex-math">\sum n^{-\alpha}</span> 同敛散。部分乘积为该对数部分和的指数：当 <span class="tex-math">\alpha&gt;1</span> 时趋于有限正数；当 <span class="tex-math">0&lt;\alpha\le1</span> 时趋于 <span class="tex-math">+\infty</span>。因此乘积收敛当且仅当 <span class="tex-math">\alpha&gt;1</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（12分）设 <span class="tex-math">(a,b)\in\mathbb R^2</span>，写出满足下面条件的 <span class="tex-math">(a,b)</span> 所构成的集合，并说明理由。</p>
<dl class="exam-list">
<dt><span>(3A).</span></dt>
<dd>
<p>级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}a^n/n^b</span> 绝对收敛。</p>
<p><strong>【解答】</strong> <span class="tex-math">a=0</span> 时所有项为零。若 <span class="tex-math">0&lt;|a|&lt;1</span>，绝对项的相邻比值为 <span class="tex-math">|a|(n/(n+1))^b\to|a|&lt;1</span>，故对所有实数 <span class="tex-math">b</span> 绝对收敛。 当 <span class="tex-math">|a|=1</span> 时，绝对级数为 <span class="tex-math">\sum n^{-b}</span>，恰在 <span class="tex-math">b&gt;1</span> 时收敛。 当 <span class="tex-math">|a|&gt;1</span> 时，<span class="tex-math">n\ln|a|-b\ln n\to+\infty</span>，通项绝对值不趋于零。 故所求集合为 <span class="tex-math tex-display">\{(a,b):|a|&lt;1,\ b\in\mathbb R\}
\cup\{(a,b):|a|=1,\ b&gt;1\}.</span></p>
</dd>
<dt><span>(3B).</span></dt>
<dd>
<p>级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}a^n/n^b</span> 条件收敛。</p>
<p><strong>【解答】</strong> <span class="tex-math">|a|&lt;1</span> 时绝对收敛，<span class="tex-math">|a|&gt;1</span> 时发散；<span class="tex-math">a=1</span> 时为正项级数，不可能条件收敛。 当 <span class="tex-math">a=-1</span> 时，<span class="tex-math">b&gt;0</span> 保证 <span class="tex-math">n^{-b}</span> 单调趋零，Leibniz 判别法给出收敛；<span class="tex-math">b\le0</span> 时通项不趋零。其绝对级数恰在 <span class="tex-math">b&gt;1</span> 收敛。因此条件收敛集合为 <span class="tex-math">\{(-1,b):0&lt;b\le1\}</span>。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（18分）写出幂级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{x^n}n</span> 在 <span class="tex-math">\mathbb R</span> 上的收敛点集 <span class="tex-math">D</span>，在每个 <span class="tex-math">D</span> 中的点处判断其绝对收敛性，讨论该级数在 <span class="tex-math">D</span> 上的一致收敛性。均需说明理由。</p>
<p><strong>【解答】</strong> <strong>收敛点集.</strong> 系数满足 <span class="tex-math">\lim_{n\to\infty}(1/n)^{1/n}=1</span>，故收敛半径为 <span class="tex-math">1</span>。 <span class="tex-math">|x|&lt;1</span> 时绝对收敛，<span class="tex-math">|x|&gt;1</span> 时通项不趋零。 <span class="tex-math">x=1</span> 时为发散的调和级数；<span class="tex-math">x=-1</span> 时为收敛的交错调和级数。因此 <span class="tex-math">D=[-1,1)</span>。</p>
<p><strong>绝对收敛性.</strong> 当 <span class="tex-math">|x|&lt;1</span> 时比较几何级数得绝对收敛；<span class="tex-math">x=-1</span> 时为交错调和级数，仅条件收敛。</p>
<p><strong>一致收敛性.</strong> 在 <span class="tex-math">0&lt;x&lt;1</span>，令 <span class="tex-math">x\uparrow1</span> 可得 <span class="tex-math tex-display">\sup_{x\in D}\left|\sum_{n=N+1}^{2N}\frac{x^n}{n}\right|
\ge\sum_{n=N+1}^{2N}\frac1n\ge\tfrac12 .</span> 由一致 Cauchy 准则，级数在 <span class="tex-math">D</span> 上不一致收敛。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">f</span> 为 <span class="tex-math">\mathbb R</span> 上的实值连续函数，且 <span class="tex-math">|f(x)|\le1/(1+x^2)</span>。证明函数 <span class="tex-math tex-display">g(x):=\sum_{n=-\infty}^{\infty}f(x+n)</span> 为 <span class="tex-math">\mathbb R</span> 上周期 <span class="tex-math">1</span> 的连续函数。此处，称级数 <span class="tex-math">\displaystyle\sum_{n=-\infty}^{\infty}c_n</span> 收敛，是指存在实数 <span class="tex-math">S</span>，对于任意 <span class="tex-math">\epsilon&gt;0</span>，存在正整数 <span class="tex-math">N</span>，对于任意 <span class="tex-math">k,\ell&gt;N</span> 成立 <span class="tex-math tex-display">\left|\sum_{n=-k}^{\ell}c_n-S\right|&lt;\epsilon.</span></p>
<p><strong>【解答】</strong> 固定 <span class="tex-math">M&gt;0</span>。对 <span class="tex-math">|x|\le M</span>、<span class="tex-math">|n|\ge\max(1,2M)</span>， <span class="tex-math tex-display">|x+n|\ge|n|/2,\qquad |f(x+n)|\le4/n^2.</span> 正负两侧的控制级数均收敛。因此 <span class="tex-math">\sum_{n\in\mathbb Z}f(x+n)</span> 绝对收敛，并且两端尾部在 <span class="tex-math">[-M,M]</span> 上分别一致趋零。这正保证按题给的独立截断 <span class="tex-math">k,\ell\to\infty</span> 定义一致收敛。有限部分和连续，故 <span class="tex-math">g</span> 在该区间连续；<span class="tex-math">M</span> 任意，所以 <span class="tex-math">g\in C(\mathbb R)</span>。 最后， <span class="tex-math tex-display">\sum_{n=-k}^{\ell}f(x+1+n)
=\sum_{m=-k+1}^{\ell+1}f(x+m).</span> 让 <span class="tex-math">k,\ell</span> 独立趋于无穷，两边分别趋于 <span class="tex-math">g(x+1)</span> 和 <span class="tex-math">g(x)</span>，故 <span class="tex-math">g(x+1)=g(x)</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（8分）设 <span class="tex-math">p\in\mathbb R</span>，判断级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^n}{n^{p+\frac1n}}</span> 的敛散性。若级数收敛，还要判断其绝对收敛性质。</p>
<p><strong>【解答】</strong> <strong>敛散性.</strong> 令 <span class="tex-math">b_n=n^{-p}e^{-(\ln n)/n}</span>。若 <span class="tex-math">p=0</span>，则 <span class="tex-math">b_n\to1</span>；若 <span class="tex-math">p&lt;0</span>，则 <span class="tex-math">b_n\to+\infty</span>，所以均发散。若 <span class="tex-math">p&gt;0</span>，<span class="tex-math">b_n\to0</span>，且 <span class="tex-math tex-display">h(x)=(p+1/x)\ln x,\qquad
h'(x)=\frac{px+1-\ln x}{x^2}&gt;0</span> 对充分大的 <span class="tex-math">x</span> 成立。故 <span class="tex-math">b_n=e^{-h(n)}</span> 最终单调递减，Leibniz 判别法给出收敛。收敛当且仅当 <span class="tex-math">p&gt;0</span>。</p>
<p><strong>绝对收敛性.</strong> 因 <span class="tex-math">b_n/n^{-p}=e^{-(\ln n)/n}\to1</span>，绝对级数与 <span class="tex-math">\sum n^{-p}</span> 同敛散。综上：<span class="tex-math">p&gt;1</span> 绝对收敛，<span class="tex-math">0&lt;p\le1</span> 条件收敛，<span class="tex-math">p\le0</span> 发散。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（16分）设 <span class="tex-math">f</span> 是 <span class="tex-math">[0,1]</span> 上的有界实值函数并且黎曼可积。</p>
<dl class="exam-list">
<dt><span>7A.</span></dt>
<dd>
<p>证明 <span class="tex-math">|f|</span> 亦在 <span class="tex-math">[0,1]</span> 上 Riemann 可积。在此引进记号，<span class="tex-math">\displaystyle[f]=\int_0^1|f(x)|\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 任意子区间 <span class="tex-math">J</span> 上，由 <span class="tex-math">||f(x)|-|f(y)||\le|f(x)-f(y)|</span> 得 <span class="tex-math">\operatorname{osc}_J|f|\le\operatorname{osc}_J f</span>。故每个分割 <span class="tex-math">\mathcal D</span> 都有 <span class="tex-math tex-display">U(|f|,\mathcal D)-L(|f|,\mathcal D)
\le U(f,\mathcal D)-L(f,\mathcal D).</span> 由 <span class="tex-math">f</span> 黎曼可积，右边可任意小；<span class="tex-math">|f|</span> 有界，所以 Darboux 判据保证其黎曼可积。</p>
</dd>
<dt><span>7B.</span></dt>
<dd>
<p>证明：任给 <span class="tex-math">\epsilon&gt;0</span>，存在 <span class="tex-math">[0,1]</span> 上的连续函数 <span class="tex-math">g</span>，使得 <span class="tex-math">[f-g]&lt;\epsilon</span>。</p>
<p><strong>【解答】</strong> 取 <span class="tex-math">M\ge1</span> 使 <span class="tex-math">|f|\le M</span>。由 Darboux 判据选分割 <span class="tex-math">0=x_0&lt;\cdots&lt;x_m=1</span>，使上下和之差小于 <span class="tex-math">\varepsilon/2</span>。在每个开子区间上，令阶梯函数 <span class="tex-math">s</span> 等于该闭子区间内 <span class="tex-math">f</span> 的下确界；分点赋任意有界值，不影响积分。则 <span class="tex-math tex-display">\int_0^1|f-s|\,\mathrm{d}x\le U(f)-L(f)&lt;\varepsilon/2.</span> 在各内分点附近选互不相交的小闭区间，总长度 <span class="tex-math">L&lt;\varepsilon/(4M)</span>。在这些区间内，用直线连接 <span class="tex-math">s</span> 的左右常值；其余位置令 <span class="tex-math">g=s</span>，端点取相邻常值。所得 <span class="tex-math">g</span> 连续且 <span class="tex-math">|g|\le M</span>，因此 <span class="tex-math tex-display">\int_0^1|s-g|\,\mathrm{d}x\le2ML&lt;\varepsilon/2.</span> 由三角不等式，<span class="tex-math">[f-g]&lt;\varepsilon</span>。以上绝对值函数的可积性由 7A 保证。</p>
</dd>
<dt><span>7C.</span></dt>
<dd>
<p>证明：任给 <span class="tex-math">\epsilon&gt;0</span>，存在 <span class="tex-math">[0,1]</span> 上的多项式 <span class="tex-math">P</span>，使得 <span class="tex-math">[f-P]&lt;\epsilon</span>。</p>
<p><strong>【解答】</strong> 由 7B 取连续 <span class="tex-math">g</span> 使 <span class="tex-math">[f-g]&lt;\varepsilon/2</span>。Weierstrass 逼近定理给出多项式 <span class="tex-math">P</span>，满足 <span class="tex-math">\|g-P\|_{\infty,[0,1]}&lt;\varepsilon/2</span>。故 <span class="tex-math tex-display">[f-P]\le[f-g]+\int_0^1|g-P|\,\mathrm{d}x
\le[f-g]+\|g-P\|_\infty&lt;\varepsilon.</span></p>
</dd>
<dt><span>7D.</span></dt>
<dd>
<p>证明：存在由 <span class="tex-math">[0,1]</span> 区间上的某些多项式构成的可数集合 <span class="tex-math">\mathcal P</span>，对于任意 <span class="tex-math">[0,1]</span> 上实值 Riemann 可积函数 <span class="tex-math">g</span> 和任意 <span class="tex-math">\epsilon&gt;0</span>，存在 <span class="tex-math">Q\in\mathcal P</span> 使得 <span class="tex-math">[g-Q]&lt;\epsilon</span>。</p>
<p><strong>【解答】</strong> 取 <span class="tex-math">\mathcal P</span> 为所有有理系数多项式在 <span class="tex-math">[0,1]</span> 上的限制。每个有限次数的有理系数组成可数集，而次数集合也可数，故 <span class="tex-math">\mathcal P</span> 可数。 给定黎曼可积的 <span class="tex-math">g</span> 及 <span class="tex-math">\varepsilon&gt;0</span>，由 7C 选实多项式 <span class="tex-math">P(x)=\sum_{j=0}^d c_jx^j</span>，使 <span class="tex-math">[g-P]&lt;\varepsilon/2</span>。 取有理数 <span class="tex-math">q_j</span> 满足 <span class="tex-math">|q_j-c_j|&lt;\varepsilon/[2(d+1)]</span>。令 <span class="tex-math">Q(x)=\sum_{j=0}^d q_jx^j</span>，则 <span class="tex-math tex-display">\|P-Q\|_{\infty,[0,1]}
\le\sum_{j=0}^d|c_j-q_j|&lt;\varepsilon/2,
\qquad [g-Q]&lt;\varepsilon.</span> 且 <span class="tex-math">Q\in\mathcal P</span>，得证。</p>
</dd>
</dl>
<p><strong>注意：</strong>可以使用前面的结论证明后面小问的，每问独立评分。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>（10分）证明：函数项级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{\sin nx}{3^n-2^n}</span> 在 <span class="tex-math">\mathbb R</span> 上一致收敛于一光滑函数，将后者记作 <span class="tex-math">S(x)</span>。判断 <span class="tex-math">S(x)</span> 在原点附近能否展开成它的 Maclaurin 级数并说明理由。</p>
<p><strong>【解答】</strong> <strong>光滑性.</strong> 由 <span class="tex-math">3^n-2^n\ge3^{n-1}</span>，对每个整数 <span class="tex-math">k\ge0</span>， <span class="tex-math tex-display">\left|\frac{\mathrm d^k}{\mathrm dx^k}\frac{\sin(nx)}{3^n-2^n}\right|
\le\frac{3n^k}{3^n}\qquad(x\in\mathbb R).</span> 对固定 <span class="tex-math">k</span>，右侧数值级数由比值判别法收敛。因此原级数和每阶形式导数级数均在 <span class="tex-math">\mathbb R</span> 上一致收敛。逐次应用逐项求导定理，得到 <span class="tex-math">S\in C^\infty(\mathbb R)</span>。</p>
<p><strong>原点的展开.</strong> 可以。固定 <span class="tex-math">0&lt;r&lt;\ln3</span>，当 <span class="tex-math">|x|\le r</span> 时，把每个 <span class="tex-math">\sin(nx)</span> 展为 Maclaurin 级数，所有展开项的绝对值之和不超过 <span class="tex-math tex-display">\sum_{n=1}^\infty\frac{e^{nr}}{3^n-2^n}
\le3\sum_{n=1}^\infty(e^r/3)^n&lt;\infty .</span> 因此可按 <span class="tex-math">x</span> 的幂重新求和，得到在 <span class="tex-math">|x|&lt;\ln3</span> 表示 <span class="tex-math">S(x)</span> 的幂级数。由幂级数逐项求导，其系数为 <span class="tex-math">S^{(j)}(0)/j!</span>，即该幂级数就是 <span class="tex-math">S</span> 的 Maclaurin 级数。</p>
</dd>
</dl>
</div>
