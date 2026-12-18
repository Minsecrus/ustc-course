---
title: "2023 年秋季学期数学分析 A3 期中试卷及参考解答"
---

# 2023 年秋季学期数学分析 A3 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a3/2023-fall-midterm) / [答案](/math/mathematical-analysis-a3/2023-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/pdf/2023-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（96 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a3/pdf/2023-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/latex/2023-fall-midterm/2023-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/raw/2023-fall-midterm.pdf)

</div>

## 一、（每题 6 分，共计 24 分）

<div class="exam-body" v-pre>
<p>讨论级数或无穷乘积的敛散性。</p>
<p><strong>【解答】</strong> <strong>评分标准.</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>每道小题，结论错误（扣6分）；使用判别法的条件没写全（或未经证明给出一个断言，断言本身很难证），且那题根本不能用该判别法做（扣6分）；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>每道小题，使用判别法的条件没写全，但那题可以用该判别法做（扣3分），使用课后习题的结论（扣3分），证明过程出现核心步骤有错误（扣3分）；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>每道小题，某些计算出错（扣2分），如第(1)问计算 <span class="tex-math">\displaystyle\lim_{n\to\infty}\left(1-\frac1n\right)^n=\frac1e</span> 出错，第(4)问计算 <span class="tex-math">\cos\frac1n</span> 的二阶展开出错；</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>第(4)问没有判断保号，或者过程中没有能够得到保号的式子（扣3分）。</p>
</dd>
</dl>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=1}^\infty\left(1-\frac1n\right)^n</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math">n=1</span> 时通项为零。对 <span class="tex-math">n\ge2</span>， <span class="tex-math tex-display">n\ln(1-1/n)=-1+O(1/n),
\quad (1-1/n)^n\longrightarrow e^{-1}\ne0.</span> 通项不趋零，故级数发散。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=1}^\infty(-1)^n\frac{\cos n!}{n(n+1)}</span>；</p>
<p><strong>【解答】</strong> 因为 <span class="tex-math tex-display">\left|(-1)^n\frac{\cos(n!)}{n(n+1)}\right|
\le\frac1{n(n+1)},
\qquad
\sum_{n=1}^N\frac1{n(n+1)}
=1-\frac1{N+1}\longrightarrow1,</span> 由比较判别法原级数绝对收敛。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=3}^\infty\frac1{(\ln n)^{\ln n}}</span>；</p>
<p><strong>【解答】</strong> 对 <span class="tex-math">n\ge3</span>， <span class="tex-math tex-display">\frac1{(\ln n)^{\ln n}}=n^{-\ln\ln n}.</span> 因 <span class="tex-math">\ln\ln n\to\infty</span>，充分大时 <span class="tex-math">\ln\ln n\ge2</span>，故通项不超过 <span class="tex-math">n^{-2}</span>。与收敛的 <span class="tex-math">p</span> 级数比较，原级数收敛。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\prod_{n=1}^\infty\cos\frac1n</span>。</p>
<p><strong>【解答】</strong> 每个因子 <span class="tex-math">\cos(1/n)</span> 均严格为正，且 <span class="tex-math">\log\cos(1/n)=-1/(2n^2)+O(n^{-4})</span>。故对数级数绝对收敛，原乘积收敛到严格正的实数。</p>
</dd>
</dl>
</div>

## 二、（12 分）

<div class="exam-body" v-pre>
<p>讨论级数 <span class="tex-math">\displaystyle\sum_{n=2}^\infty(-1)^n\frac{\cos2n}{n^p}</span> 的敛散性和绝对收敛性，其中 <span class="tex-math">p\in\mathbb R</span>。</p>
<p><strong>【解答】</strong> 有 <span class="tex-math tex-display">(-1)^n\cos(2n)=\tfrac12\{\cos(n(\pi+2))+\cos(n(\pi-2))\}.</span> 对 <span class="tex-math">\theta\notin2\pi\mathbb Z</span>，几何和保证 <span class="tex-math">\left|\sum_{n=2}^Ne^{in\theta}\right|\le2/|1-e^{i\theta}|</span>。 这里 <span class="tex-math">\pi\pm2</span> 均非 <span class="tex-math">2\pi</span> 整数倍，故当 <span class="tex-math">p&gt;0</span> 时，由 <span class="tex-math">n^{-p}</span> 单调趋零及 Dirichlet 判别法，原级数收敛。 若 <span class="tex-math">p\le0</span> 且通项趋零，则因 <span class="tex-math">n^{-p}\ge1</span> 必有 <span class="tex-math">\cos(2n)\to0</span>；于是 <span class="tex-math">\cos(4n)</span> 作为子列趋零，但由倍角式又趋于 <span class="tex-math">-1</span>，矛盾。 当 <span class="tex-math">p&gt;1</span> 时，绝对值项不超过 <span class="tex-math">n^{-p}</span>，所以绝对收敛。 当 <span class="tex-math">0&lt;p\le1</span> 时， <span class="tex-math tex-display">\frac{|\cos(2n)|}{n^p}
\ge\frac{\cos^2(2n)}{n^p}
=\frac1{2n^p}+\frac{\cos(4n)}{2n^p}.</span> 右边第一部分的部分和趋于无穷，第二部分由 Dirichlet 判别法收敛，因此绝对值级数发散。 综上：<span class="tex-math">p&gt;1</span> 绝对收敛，<span class="tex-math">0&lt;p\le1</span> 条件收敛，<span class="tex-math">p\le0</span> 发散。</p>
</div>

## 三、（10 分）

<div class="exam-body" v-pre>
<p>计算 <span class="tex-math">\displaystyle\int_{\ln2}^{\ln5}f(x)\,\mathrm{d}x</span>，其中 <span class="tex-math">\displaystyle f(x)=\sum_{n=1}^\infty ne^{-nx}</span>。</p>
<p><strong>【解答】</strong> <strong>评分标准.</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明级数一致收敛（6分）；计算积分（4分）；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明一致收敛部分：写出一致收敛结论（2分），但一致收敛的范围写错（写了 <span class="tex-math">(0,+\infty)</span> 一致收敛）不得分；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>证明一致收敛部分：用了正确的方法，但重要步骤出现错误（扣2分）；对通项用上确界判别法证一致收敛的不得分；直接写出 <span class="tex-math">f(x)</span> 表达式，没有计算过程的（扣2分）；没写一致收敛的范围，或者没有任何地方写出讨论一致收敛性的 <span class="tex-math">x</span> 的范围（扣1分）；</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>计算部分：结果错误（扣2分），结果错误的会视计算步骤适当给分。</p>
</dd>
</dl>
<p><strong>注.</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>这里之所以强调要写一致收敛范围，或限制 <span class="tex-math">x</span> 的范围来讨论一致收敛性，是因为本题的级数在 <span class="tex-math">(0,+\infty)</span> 不一致收敛；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>选择直接计算 <span class="tex-math">f(x)</span> 表达式来做这题的同学，如果计算出现严重错误，丢分会很严重，所以涉及计算的题目大家一定要细心再细心！</p>
</dd>
</dl>
<p><strong>参考解答.</strong> <span class="tex-math">x\in[\ln2,\ln5]</span> 时 <span class="tex-math">0\le ne^{-nx}\le n2^{-n}</span>，后者可和，故可逐项积分： <span class="tex-math tex-display">\int_{\ln2}^{\ln5}f(x)\,\mathrm{d}x
=\sum_{n=1}^\infty(2^{-n}-5^{-n})=1-\tfrac14=\tfrac34 .</span> 在全正半轴上 <span class="tex-math">\sup_{x&gt;0} ne^{-nx}=n</span>，通项不一致趋零。</p>
</div>

## 四、（10 分）

<div class="exam-body" v-pre>
<p>求级数 <span class="tex-math">\displaystyle\sum_{n=1}^\infty\frac n{2^n}</span> 的和。</p>
<p><strong>【解答】</strong> 在 <span class="tex-math">|x|&lt;1</span> 内，对 <span class="tex-math">\sum_{n=0}^\infty x^n=(1-x)^{-1}</span> 逐项求导再乘 <span class="tex-math">x</span>，得 <span class="tex-math tex-display">\sum_{n=1}^\infty nx^n=\frac{x}{(1-x)^2}.</span> 令 <span class="tex-math">x=1/2</span>，得到 <span class="tex-math">\sum_{n=1}^\infty n/2^n=2</span>。</p>
</div>

## 五、（20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>研究函数列 <span class="tex-math">\{f_n(x)=e^{-(x-n)^2}\}</span> 在下列区间上的一致收敛性： <span class="tex-math tex-display">(a)\ (-1,1),\qquad (b)\ (-\infty,+\infty);</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>研究函数项级数 <span class="tex-math">\displaystyle\sum_{n=1}^\infty2^n\sin\frac1{3^nx}</span> 在 <span class="tex-math">(0,+\infty)</span> 上的收敛性和一致收敛性。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>评分标准.</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>每个部分各占5分；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>结论错误（扣5分）；每有一个结论正确（2分）（共4个结论，全写对可以拿8分）；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>第(1)问的(a)，使用上确界判别法计算 <span class="tex-math">\beta_n=e^{-(n-1)^2}</span> 出错（扣2分）；其他计算，如(b)中 <span class="tex-math">\beta_n</span> 的值算错，第(2)问取点代入计算函数值验证通项不一致趋于0算错（扣1分）。</p>
</dd>
</dl>
<p><strong>参考解答.</strong></p>
<p>(1) 对每个固定实数 <span class="tex-math">x</span>，<span class="tex-math">(x-n)^2\to\infty</span>，故 <span class="tex-math">f_n(x)\to0</span>。</p>
<p>(a) 在 <span class="tex-math">(-1,1)</span> 上，<span class="tex-math">n&gt;1</span> 时 <span class="tex-math tex-display">0&lt;f_n(x)\le e^{-(n-1)^2}\longrightarrow0,</span> 界与 <span class="tex-math">x</span> 无关，因此一致收敛于零。</p>
<p>(b) 在 <span class="tex-math">\mathbb R</span> 上，<span class="tex-math">f_n(n)=1</span> 且 <span class="tex-math">f_n(x)\le1</span>，故 <span class="tex-math">\sup_{x\in\mathbb R}|f_n(x)|=1</span>，不一致收敛。</p>
<p>(2) 固定 <span class="tex-math">x&gt;0</span>，由 <span class="tex-math">|2^n\sin(1/(3^nx))|\le(2/3)^n/x</span> 知绝对收敛。但取 <span class="tex-math">x_n=2/(\pi3^n)</span> 时第 <span class="tex-math">n</span> 项为 <span class="tex-math">2^n</span>，故通项不一致趋零，级数在 <span class="tex-math">(0,+\infty)</span> 上不一致收敛。</p>
</div>

## 六、（8 分）

<div class="exam-body" v-pre>
<p>设正数列 <span class="tex-math">\{a_n\}</span> 单调递减，且 <span class="tex-math">\displaystyle\sum_{n=1}^\infty(-1)^na_n</span> 发散，试问 <span class="tex-math">\displaystyle\sum_{n=1}^\infty\left(\frac1{1+a_n}\right)^n</span> 是否收敛？并说明理由。</p>
<p><strong>【解答】</strong> 正数列 <span class="tex-math">a_n</span> 单调递减，故有有限极限 <span class="tex-math">a\ge0</span>。若 <span class="tex-math">a=0</span>，Leibniz 判别法将给出 <span class="tex-math">\sum(-1)^na_n</span> 收敛，与题设矛盾。因此 <span class="tex-math">a&gt;0</span>，且 <span class="tex-math">a_n\ge a</span>。 令 <span class="tex-math">q=(1+a)^{-1}&lt;1</span>，则 <span class="tex-math tex-display">0&lt;\left(\frac1{1+a_n}\right)^n\le q^n.</span> 右边为收敛几何级数，所以所求级数收敛。</p>
</div>

## 七、（8 分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 上有任意阶导数且 <span class="tex-math">f(0)=0</span>。若存在 <span class="tex-math">\alpha\in(0,1)</span> 使得 <span class="tex-math">f'(x)=f(\alpha x),x\in[0,1]</span>，则 <span class="tex-math">f(x)=0</span>。</p>
<p><strong>【解答】</strong> <strong>评分标准.</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对比较多见的做法而言，证明 <span class="tex-math">f^{(n)}(x)</span> 的某个表达式（3分），证明 <span class="tex-math">f(x)</span> 可以在 <span class="tex-math">x=0</span> 附近做幂级数展开（3分），推导 <span class="tex-math">f(x)=0</span>（2分）；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>没有证明直接说 <span class="tex-math">f(x)</span> 可以做幂级数展开（扣2分）；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>写出了 <span class="tex-math">f^{(n)}(x)</span> 表达式的（中间没有做任何的放缩），<span class="tex-math">f^{(n)}(x)=\alpha^{\frac{n(n-1)}2}f(\alpha^nx)</span>，系数和括号内系数各1分。</p>
</dd>
</dl>
<p><strong>参考解答.</strong> <span class="tex-math">f</span> 连续，且 <span class="tex-math">f'(x)=f(\alpha x)</span> 连续，所以基本定理给出 <span class="tex-math tex-display">f(x)=\int_0^x f(\alpha t)\,\mathrm{d}t.</span> 令 <span class="tex-math">M=\max_{[0,1]}|f|</span>。归纳证明对每个整数 <span class="tex-math">k\ge0</span>， <span class="tex-math">|f(x)|\le Mx^k/k!</span>（<span class="tex-math">0\le x\le1</span>）。 <span class="tex-math">k=0</span> 显然；若对 <span class="tex-math">k</span> 成立，则 <span class="tex-math tex-display">|f(x)|\le\int_0^x\frac{M(\alpha t)^k}{k!}\,\mathrm{d}t
=\frac{M\alpha^k x^{k+1}}{(k+1)!}
\le\frac{Mx^{k+1}}{(k+1)!}.</span> 归纳完成。令 <span class="tex-math">k\to\infty</span>，右边趋零，故对所有 <span class="tex-math">x\in[0,1]</span> 有 <span class="tex-math">f(x)=0</span>。</p>
</div>

## 八、（8 分）

<div class="exam-body" v-pre>
<p>设对每个 <span class="tex-math">n\ge1</span>，函数 <span class="tex-math">f_n:[0,1]\to[0,1]</span> 为单调增函数，若 <span class="tex-math">f_n(x)</span> 在 <span class="tex-math">[0,1]</span> 中收敛于连续函数 <span class="tex-math">f(x)</span>，证明 <span class="tex-math">f_n(x)</span> 在 <span class="tex-math">[0,1]</span> 中一致收敛于 <span class="tex-math">f(x)</span>。（注意 <span class="tex-math">f_n</span> 不一定是连续函数）</p>
<p><strong>【解答】</strong> 每个 <span class="tex-math">f_n:[0,1]\to[0,1]</span> 关于自变量单调递增，且逐点收敛于连续函数 <span class="tex-math">f</span>，则收敛一致。逐点取极限知 <span class="tex-math">f</span> 也单调递增。给定 <span class="tex-math">\varepsilon&gt;0</span>，由 <span class="tex-math">f</span> 在紧区间上一致连续，取分点 <span class="tex-math">0=t_0&lt;\cdots&lt;t_m=1</span>，使 <span class="tex-math">f(t_{i+1})-f(t_i)&lt;\varepsilon/3</span>。分点有限，可取同一 <span class="tex-math">N</span>，使 <span class="tex-math">n\ge N</span> 时所有分点都有 <span class="tex-math">|f_n(t_i)-f(t_i)|&lt;\varepsilon/3</span>。对 <span class="tex-math">x\in[t_i,t_{i+1}]</span>，用 <span class="tex-math">f_n(t_i)\le f_n(x)\le f_n(t_{i+1})</span> 及 <span class="tex-math">f(t_i)\le f(x)\le f(t_{i+1})</span>，得 <span class="tex-math">|f_n(x)-f(x)|&lt;2\varepsilon/3</span>。故 <span class="tex-math">\sup_{x\in[0,1]}|f_n(x)-f(x)|\le 2\varepsilon/3&lt;\varepsilon</span>。证明无须各 <span class="tex-math">f_n</span> 连续，也无须关于指标 <span class="tex-math">n</span> 单调。</p>
</div>
