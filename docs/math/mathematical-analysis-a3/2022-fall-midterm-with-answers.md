---
title: "2022 年秋季学期数学分析 A3 期中试卷（回忆版）及参考解答"
---

# 2022 年秋季学期数学分析 A3 期中试卷（回忆版）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a3/2022-fall-midterm) / [答案](/math/mathematical-analysis-a3/2022-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/pdf/2022-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（92 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a3/pdf/2022-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/latex/2022-fall-midterm/2022-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/raw/2022-fall-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>讨论级数或无穷乘积敛散性。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\cos(n)</span>。</p>
<p><strong>【解答】</strong> 若 <span class="tex-math">\cos n\to0</span>，则其偶数指标子列也应有 <span class="tex-math">\cos(2n)\to0</span>；但倍角公式给出 <span class="tex-math">\cos(2n)=2\cos^2n-1\to-1</span>，矛盾。因此通项不趋零，原级数发散。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\prod_{n=2}^{\infty}\left(1-\frac2{n(n+1)}\right)</span>。</p>
<p><strong>【解答】</strong> 对 <span class="tex-math">n\ge2</span>， <span class="tex-math tex-display">1-\frac2{n(n+1)}=\frac{(n-1)(n+2)}{n(n+1)}&gt;0.</span> 所以 <span class="tex-math tex-display">\prod_{n=2}^N\left(1-\frac2{n(n+1)}\right)
=\left(\prod_{n=2}^N\frac{n-1}{n}\right)
\left(\prod_{n=2}^N\frac{n+2}{n+1}\right)
=\frac{N+2}{3N}\longrightarrow\frac13&gt;0.</span> 无穷乘积收敛，值为 <span class="tex-math">1/3</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{n^2}{3^n}</span>。</p>
<p><strong>【解答】</strong> 通项为正，且 <span class="tex-math tex-display">\frac{(n+1)^2/3^{n+1}}{n^2/3^n}
=\frac13(1+1/n)^2\longrightarrow\frac13&lt;1.</span> 因此原级数收敛，亦绝对收敛。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{\sin(n)}{\sqrt{n(n+1)}}</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">b_n=1/\sqrt{n(n+1)}</span>，则 <span class="tex-math">b_n</span> 单调递减趋于零。由几何和公式， <span class="tex-math tex-display">\left|\sum_{n=1}^N\sin n\right|
\le\left|\sum_{n=1}^Ne^{in}\right|
\le\frac2{|1-e^i|}=\frac1{\sin(1/2)}.</span> 因此正弦部分和有界，Dirichlet 判别法保证 <span class="tex-math">\sum b_n\sin n</span> 收敛。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\left[e-\left(1+\frac1n\right)^n\right]^p</span>。</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">\ln(1+t)&lt;t</span>（<span class="tex-math">t&gt;0</span>），括号内的数严格为正。Taylor 展开给出 <span class="tex-math tex-display">n\ln(1+1/n)=1-\frac1{2n}+O(n^{-2}),
\quad
e-(1+1/n)^n=\frac e{2n}+O(n^{-2}).</span> 故对每个实数 <span class="tex-math">p</span>， <span class="tex-math tex-display">\bigl[e-(1+1/n)^n\bigr]^p
\sim(e/2)^p n^{-p}.</span> 由正项极限比较判别法，级数恰在 <span class="tex-math">p&gt;1</span> 时收敛，在 <span class="tex-math">p\le1</span> 时发散。</p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>判断级数的收敛性和绝对收敛性： <span class="tex-math tex-display">\sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{n^{p+\frac1n}}.</span></p>
<p><strong>【解答】</strong> <strong>收敛性.</strong> 令 <span class="tex-math">b_n=n^{-p}e^{-(\ln n)/n}</span>。<span class="tex-math">p=0</span> 时 <span class="tex-math">b_n\to1</span>，<span class="tex-math">p&lt;0</span> 时 <span class="tex-math">b_n\to+\infty</span>，故均发散。 <span class="tex-math">p&gt;0</span> 时 <span class="tex-math">b_n\to0</span>，并且 <span class="tex-math tex-display">h(x)=(p+1/x)\ln x,\qquad
h'(x)=\frac{px+1-\ln x}{x^2}&gt;0</span> 对充分大 <span class="tex-math">x</span> 成立。因此 <span class="tex-math">b_n=e^{-h(n)}</span> 最终递减，Leibniz 判别法给出收敛。收敛当且仅当 <span class="tex-math">p&gt;0</span>。</p>
<p><strong>绝对收敛性.</strong> 因 <span class="tex-math">b_n/n^{-p}=n^{-1/n}\to1</span>，绝对级数与 <span class="tex-math">\sum n^{-p}</span> 同敛散。因此 <span class="tex-math">p&gt;1</span> 绝对收敛，<span class="tex-math">0&lt;p\le1</span> 条件收敛，<span class="tex-math">p\le0</span> 发散。</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>讨论函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,+\infty)</span> 的连续性和可微性。 <span class="tex-math tex-display">f(x)=\sum_{n=1}^{\infty}\frac1{2^n+x}.</span></p>
<p><strong>【解答】</strong> <strong>连续性.</strong> 对 <span class="tex-math">x\ge0</span>， <span class="tex-math">0&lt;(2^n+x)^{-1}\le2^{-n}</span>，且 <span class="tex-math">\sum_{n=1}^\infty2^{-n}&lt;\infty</span>。 Weierstrass 判别法给出级数在 <span class="tex-math">[0,\infty)</span> 上一致收敛。每项连续，因此和函数 <span class="tex-math">f</span> 在该半轴上连续。</p>
<p><strong>可微性.</strong> 对每个固定整数 <span class="tex-math">k\ge0</span>， <span class="tex-math tex-display">\left|\frac{\mathrm d^k}{\mathrm dx^k}\frac1{2^n+x}\right|
=\frac{k!}{(2^n+x)^{k+1}}
\le\frac{k!}{2^{n(k+1)}}\qquad(x\ge0).</span> 右侧对 <span class="tex-math">n</span> 可和，故各阶导数级数一致收敛。逐项求导定理给出 <span class="tex-math tex-display">f^{(k)}(x)=(-1)^k k!\sum_{n=1}^\infty(2^n+x)^{-k-1}.</span> 这些导数连续，零端按右导数解释。特别地 <span class="tex-math">f'(x)=-\sum_{n=1}^\infty(2^n+x)^{-2}</span>，<span class="tex-math">f'_+(0)=-1/3</span>。</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>求幂级数的收敛区间和在其内的和函数。<span style="color: red">注意收敛区间的定义！！很多在这里扣分</span> <span class="tex-math tex-display">\sum_{n=2}^{\infty}\frac{x^n}{n(n-1)}.</span></p>
<p><strong>【解答】</strong> <strong>收敛区间.</strong> 设 <span class="tex-math">u_n(x)=x^n/[n(n-1)]</span>。当 <span class="tex-math">x\ne0</span> 时有 <span class="tex-math tex-display">\left|\frac{u_{n+1}(x)}{u_n(x)}\right|
=|x|\frac{n-1}{n+1}\longrightarrow |x|.</span> 由比值判别法，<span class="tex-math">|x|&lt;1</span> 时绝对收敛（<span class="tex-math">x=0</span> 时显然），<span class="tex-math">|x|&gt;1</span> 时发散，故收敛半径为 <span class="tex-math">1</span>。按教材的术语，<strong>收敛区间</strong>是 <span class="tex-math">(-1,1)</span>。</p>
<p>在两个端点 <span class="tex-math">x=\pm1</span>，绝对值级数均为 <span class="tex-math tex-display">\sum_{n=2}^{\infty}\frac1{n(n-1)}
=\sum_{n=2}^{\infty}\left(\frac1{n-1}-\frac1n\right)=1.</span> 因此两个端点都绝对收敛，<strong>实际收敛点集</strong>为 <span class="tex-math">[-1,1]</span>。</p>
<p><strong>和函数.</strong> 对 <span class="tex-math">|x|&lt;1</span>，由 <span class="tex-math">\sum_{n=1}^\infty x^n/n=-\ln(1-x)</span>， <span class="tex-math tex-display">\begin{aligned}
S(x)&amp;=\sum_{n=2}^\infty\left(\frac1{n-1}-\frac1n\right)x^n\\
&amp;=-x\ln(1-x)+\ln(1-x)+x
=x+(1-x)\ln(1-x).
\end{aligned}</span> 因 <span class="tex-math">|x^n/[n(n-1)]|\le1/[n(n-1)]</span> 对 <span class="tex-math">x\in[-1,1]</span> 成立，原级数在该闭区间一致收敛，和函数连续。因此 <span class="tex-math tex-display">S(x)=x+(1-x)\ln(1-x)\quad(-1\le x&lt;1),\qquad S(1)=1.</span> 特别地 <span class="tex-math">S(-1)=2\ln2-1</span>。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>求函数在 <span class="tex-math">x=0</span> 处的 Taylor 展开式。 <span class="tex-math tex-display">f(x)=\begin{cases}1,&amp;x=0,\\[1mm]\dfrac1x\displaystyle\int_0^x\frac{\sin^2(t)}{t^2}\,\mathrm{d}t,&amp;x\ne0.\end{cases}</span></p>
<p><strong>【解答】</strong> 由余弦幂级数， <span class="tex-math tex-display">\frac{\sin^2t}{t^2}
=\sum_{k=1}^\infty
\frac{(-1)^{k+1}2^{2k-1}}{(2k)!}t^{2k-2},</span> 其中 <span class="tex-math">t=0</span> 补值为 <span class="tex-math">1</span>。该级数在任意有限区间一致收敛，故可从 <span class="tex-math">0</span> 逐项积分。对 <span class="tex-math">x\ne0</span> 再除以 <span class="tex-math">x</span>，并在 <span class="tex-math">x=0</span> 按给定值连续延拓，得到 <span class="tex-math tex-display">f(x)=\sum_{m=0}^\infty
\frac{(-1)^m2^{2m+1}}{(2m+1)(2m+2)!}x^{2m}
=1-\frac{x^2}{9}+\frac{2x^4}{225}-\frac{x^6}{2205}+\cdots .</span> 系数的阶乘衰减保证收敛半径为无穷，此幂级数即 <span class="tex-math">f</span> 在零点的 Taylor 展开。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>设数项级数 <span class="tex-math">\sum_{n=1}^{\infty}a_n</span> 收敛，试证：函数项级数 <span class="tex-math tex-display">\sum_{n=1}^{\infty}\frac{a_n}{n!}\int_0^xt^ne^{-t}\,\mathrm{d}t</span> 在 <span class="tex-math">[0,+\infty)</span> 一致收敛。</p>
<p>（原卷此处印作 <span class="tex-math">e^{t}</span>，整理者注：应为 <span class="tex-math">e^{-t}</span>。）</p>
<p><strong>【解答】</strong> 令 <span class="tex-math tex-display">b_n(x)=\frac1{n!}\int_0^x t^ne^{-t}\,\mathrm{d}t.</span> 由分部积分递推及 <span class="tex-math">\int_0^\infty e^{-t}\,\mathrm{d}t=1</span>，有 <span class="tex-math">\int_0^\infty t^ne^{-t}\,\mathrm{d}t=n!</span>，故 <span class="tex-math">0\le b_n(x)\le1</span>。 又 <span class="tex-math tex-display">b_{n+1}(x)=b_n(x)-\frac{x^{n+1}e^{-x}}{(n+1)!}\le b_n(x).</span> 任给 <span class="tex-math">\varepsilon&gt;0</span>，由 <span class="tex-math">\sum a_n</span> 的 Cauchy 条件取 <span class="tex-math">M_0</span>，使 <span class="tex-math">N\ge M\ge M_0</span> 时 <span class="tex-math">|A_j|&lt;\varepsilon</span> 对所有 <span class="tex-math">M\le j\le N</span> 成立，其中 <span class="tex-math">A_j=\sum_{n=M}^j a_n</span>。 Abel 求和给出 <span class="tex-math tex-display">\sum_{n=M}^N a_nb_n(x)
=A_Nb_N(x)+\sum_{n=M}^{N-1}A_n(b_n(x)-b_{n+1}(x)).</span> 其绝对值不超过 <span class="tex-math">\varepsilon[b_N+\sum_{n=M}^{N-1}(b_n-b_{n+1})]
=\varepsilon b_M\le\varepsilon</span>，与 <span class="tex-math">x\ge0</span> 无关。故所给级数在全半轴一致收敛。</p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 上连续，且 <span class="tex-math">f(0)=0</span>，试证：存在奇数次多项式（非常数项的次数为奇数）列 <span class="tex-math">\{P_n(x)\}</span> 在 <span class="tex-math">[0,1]</span> 上一致逼近于 <span class="tex-math">f(x)</span>。</p>
<p><strong>【解答】</strong> 定义 <span class="tex-math">F(x)=f(x)</span>（<span class="tex-math">0\le x\le1</span>），<span class="tex-math">F(x)=-f(-x)</span>（<span class="tex-math">-1\le x&lt;0</span>）。由 <span class="tex-math">f(0)=0</span>，<span class="tex-math">F</span> 在 <span class="tex-math">[-1,1]</span> 连续且为奇函数。 由 Weierstrass 定理，对每个 <span class="tex-math">n</span> 取多项式 <span class="tex-math">Q_n</span> 使 <span class="tex-math">\|Q_n-F\|_{\infty,[-1,1]}&lt;1/n</span>，令 <span class="tex-math tex-display">P_n(x)=\frac{Q_n(x)-Q_n(-x)}2.</span> 其偶次项和常数项全部消去，故只含奇次幂。利用 <span class="tex-math">F(-x)=-F(x)</span>， <span class="tex-math tex-display">|P_n(x)-F(x)|
\le\frac12|Q_n(x)-F(x)|
+\frac12|Q_n(-x)-F(-x)|&lt;1/n.</span> 限制于 <span class="tex-math">[0,1]</span>，即得所求一致逼近。</p>
</dd>
<dt><span>八、</span></dt>
<dd>
<p>给出如下假设：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>每个给定的 <span class="tex-math">n\in\mathbb N</span>，<span class="tex-math">\{f_n(x)\}_{n=1}^{\infty}</span> 在 <span class="tex-math">[a,b]</span> 连续；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>每个给定的 <span class="tex-math">x\in[a,b]</span>，<span class="tex-math">\{f_n(x)\}_{n=1}^{\infty}</span> 有界。</p>
</dd>
</dl>
<p>证明存在 <span class="tex-math">[a,b]</span> 中的一个小区间，使函数列 <span class="tex-math">\{f_n(x)\}_{n=1}^{\infty}</span> 在此小区间上一致有界。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math tex-display">E_M=\bigcap_{n=1}^\infty\{x\in[a,b]:|f_n(x)|\le M\}
\qquad(M=1,2,\ldots).</span> 连续性保证各 <span class="tex-math">E_M</span> 在 <span class="tex-math">[a,b]</span> 中闭。逐点有界性给出 <span class="tex-math">[a,b]=\bigcup_{M=1}^\infty E_M</span>。 完备度量空间 <span class="tex-math">[a,b]</span> 的 Baire 纲定理说明，某个 <span class="tex-math">E_{M_0}</span> 有非空相对内部。按区间 <span class="tex-math">a&lt;b</span> 的通常约定，该相对开集含有一个非退化闭子区间 <span class="tex-math">J</span>。于是 <span class="tex-math tex-display">|f_n(x)|\le M_0\qquad(x\in J,\ n\ge1),</span> 即函数列在 <span class="tex-math">J</span> 上一致有界。</p>
</dd>
</dl>
</div>
