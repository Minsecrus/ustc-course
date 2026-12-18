---
title: "2016 年秋季学期数学分析 A3 期末试卷及参考解答"
---

# 2016 年秋季学期数学分析 A3 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a3/2016-fall-final) / [答案](/math/mathematical-analysis-a3/2016-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/pdf/2016-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（86 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a3/pdf/2016-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/latex/2016-fall-final/2016-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/raw/2016-fall-final.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>判断敛散性</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=1}^{\infty}n!\left(\frac{x}{n}\right)^n</span>，<span class="tex-math">x\ge0</span> 敛散性；</p>
<p><strong>【解答】</strong> <span class="tex-math">x=0</span> 时各项为零。对 <span class="tex-math">x&gt;0</span>，记 <span class="tex-math">a_n=n!(x/n)^n</span>，则 <span class="tex-math">a_{n+1}/a_n=x(1+1/n)^{-n}\to x/e</span>。因此 <span class="tex-math">0&lt;x&lt;e</span> 收敛、<span class="tex-math">x&gt;e</span> 发散。<span class="tex-math">x=e</span> 时，由 <span class="tex-math">n\ln(1+1/n)&lt;1</span> 知 <span class="tex-math">a_{n+1}/a_n&gt;1</span>，所以 <span class="tex-math">a_n</span> 不趋于零，级数发散。收敛集为 <span class="tex-math">[0,e)</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=1}^{\infty}(-1)^n\frac{\ln n}{n}</span> 的条件收敛和绝对收敛性；</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">b_n=(\ln n)/n</span>。当 <span class="tex-math">x&gt;e</span> 时，<span class="tex-math">(\ln x/x)'=(1-\ln x)/x^2&lt;0</span>，且 <span class="tex-math">b_n\to0</span>。故交错级数由 Leibniz 判别法收敛。但 <span class="tex-math">n\ge3</span> 时 <span class="tex-math">b_n\ge1/n</span>，所以绝对值级数发散。原级数条件收敛。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=1}^{\infty}x^2e^{-nx}</span>，<span class="tex-math">x\ge0</span> 的一致收敛性；</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">t=nx</span>，则 <span class="tex-math">x^2e^{-nx}=n^{-2}t^2e^{-t}</span>。在 <span class="tex-math">t\ge0</span> 上 <span class="tex-math">t^2e^{-t}</span> 的最大值为 <span class="tex-math">4e^{-2}</span>，在 <span class="tex-math">t=2</span> 取得。因 <span class="tex-math">\sum_{n\ge1}4e^{-2}/n^2</span> 收敛，由 Weierstrass 判别法知原级数在整个 <span class="tex-math">[0,\infty)</span> 上一致绝对收敛，且 <span class="tex-math">x=0</span> 时各项为零。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\prod_{n=1}^{\infty}\left(1+\frac1n\right)^{1/n}</span> 敛散性；</p>
<p><strong>【解答】</strong> 各因子为正，而 <span class="tex-math tex-display">\frac1n\ln(1+1/n)\sim\frac1{n^2}.</span> 故对数级数收敛到有限实数 <span class="tex-math">L</span>。第 <span class="tex-math">N</span> 个部分乘积等于 <span class="tex-math">\exp(\sum_{n=1}^N n^{-1}\ln(1+1/n))</span>，随 <span class="tex-math">N\to\infty</span> 趋于 <span class="tex-math">e^L&gt;0</span>。因此无穷乘积收敛。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^1\frac{\ln x}{\sqrt{1-x^2}}\,\mathrm{d}x</span> 敛散性。</p>
<p><strong>【解答】</strong> 在 <span class="tex-math">0&lt;x\le1/2</span> 上， <span class="tex-math tex-display">\frac{|\ln x|}{\sqrt{1-x^2}}\le\frac2{\sqrt3}|\ln x|,
\qquad \int_0^{1/2}|\ln x|\,\,\mathrm{d}x&lt;\infty.</span> 在 <span class="tex-math">x\to1^-</span> 时， <span class="tex-math tex-display">\frac{|\ln x|}{\sqrt{1-x^2}}
=\frac{-\ln x}{1-x}\sqrt{\frac{1-x}{1+x}}\longrightarrow0.</span> 故右端点补值为零后连续，左端点的绝对值积分也收敛。因此所给广义积分绝对收敛。</p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>用幂级数计算 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^n}{1+3n}</span>。</p>
<p><strong>【解答】</strong> 对 <span class="tex-math">|x|&lt;1</span> 定义 <span class="tex-math tex-display">F(x)=\sum_{n=1}^{\infty}\frac{(-1)^nx^{3n+1}}{3n+1}.</span> 幂级数在收敛区间内可逐项求导，因此 <span class="tex-math tex-display">F'(x)=-\frac{x^3}{1+x^3},\qquad
F(x)=-x+\int_0^x\frac{\,\mathrm{d}t}{1+t^3}.</span> 目标交错级数由 Leibniz 判别法收敛，Abel 定理给出其和为 <span class="tex-math">F(1^-)</span>。分式分解及积分得 <span class="tex-math tex-display">\frac1{1+t^3}=\frac1{3(t+1)}+\frac{2-t}{3(t^2-t+1)},</span> <span class="tex-math tex-display">\int\frac{\,\mathrm{d}t}{1+t^3}
=\frac13\ln(t+1)-\frac16\ln(t^2-t+1)
+\frac1{\sqrt3}\arctan\frac{2t-1}{\sqrt3}+C.</span> 故 <span class="tex-math tex-display">\sum_{n=1}^{\infty}\frac{(-1)^n}{1+3n}
=-1+\frac{\ln2}{3}+\frac{\pi}{3\sqrt3}.</span></p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>设 <span class="tex-math">a&gt;-1</span>，计算积分 <span class="tex-math">\displaystyle\int_1^{\infty}\frac{1-e^{-ax}}{xe^x}\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 拆成两项作换元 <span class="tex-math">t=(1+a)x</span>。因 <span class="tex-math">a&gt;-1</span>，两项均在无穷处指数衰减、分别绝对可积，故 <span class="tex-math tex-display">\int_1^\infty\frac{e^{-x}-e^{-(1+a)x}}x\,\mathrm dx
=\int_1^\infty\frac{e^{-t}}t\,\mathrm dt-\int_{1+a}^\infty\frac{e^{-t}}t\,\mathrm dt
=\int_1^{1+a}\frac{e^{-t}}t\,\mathrm dt .</span> 此有向积分也适用于 <span class="tex-math">-1&lt;a&lt;0</span>。</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>求 <span class="tex-math">\displaystyle\phi(u):=\int_1^{\infty}\frac{\sin x}{x^u}\,\mathrm{d}x</span> 的定义域，并讨论其连续性。</p>
<p><strong>【解答】</strong> （按实参数 <span class="tex-math">u</span> 讨论。）对任意 <span class="tex-math">\delta&gt;0</span>、<span class="tex-math">u\ge\delta</span> 及 <span class="tex-math">B&gt;A\ge1</span>，分部积分有 <span class="tex-math tex-display">\left|\int_A^B x^{-u}\sin x\,\,\mathrm{d}x\right|
\le A^{-u}+B^{-u}+u\int_A^B x^{-u-1}\,\,\mathrm{d}x
=2A^{-u}\le 2A^{-\delta}.</span> 因此积分对 <span class="tex-math">u&gt;0</span> 收敛，且在 <span class="tex-math">[\delta,\infty)</span> 一致收敛。有限截断积分关于 <span class="tex-math">u</span> 连续，故 <span class="tex-math">\phi</span> 在整个 <span class="tex-math">(0,\infty)</span> 连续。若 <span class="tex-math">u\le0</span>，在 <span class="tex-math">[2k\pi+\pi/6,2k\pi+5\pi/6]</span> 上 <span class="tex-math">\sin x\ge1/2</span> 且 <span class="tex-math">x^{-u}\ge1</span>，相应尾积分至少为 <span class="tex-math">\pi/3</span>，违反 Cauchy 准则，故定义域恰是 <span class="tex-math">(0,\infty)</span>。另有 <span class="tex-math">u&gt;1</span> 时绝对收敛；<span class="tex-math">0&lt;u\le1</span> 时上述半波区间给出常数倍 <span class="tex-math">k^{-u}</span> 的发散下界，故条件收敛。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>在 <span class="tex-math">[-\pi,\pi]</span> 上把 <span class="tex-math">f(x)=1-2x^2</span> 展开成傅立叶级数，并计算 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{n^2}</span> 和 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac1{n^4}</span>。</p>
<p><strong>【解答】</strong> <strong>Fourier 展开.</strong> <span class="tex-math">f</span> 为偶函数，故 <span class="tex-math">b_n=0</span>，并且 <span class="tex-math tex-display">a_0=\frac2\pi\int_0^\pi(1-2x^2)\,\,\mathrm{d}x=2-\frac{4\pi^2}{3}.</span> 当 <span class="tex-math">n\ge1</span> 时，两次分部积分给出 <span class="tex-math tex-display">\int_0^\pi x^2\cos(nx)\,\,\mathrm{d}x
=\left[\frac{x^2\sin(nx)}n+\frac{2x\cos(nx)}{n^2}
-\frac{2\sin(nx)}{n^3}\right]_0^\pi
=\frac{2\pi(-1)^n}{n^2}.</span> 因此 <span class="tex-math">a_n=-8(-1)^n/n^2</span>。函数的 <span class="tex-math">2\pi</span> 周期延拓连续且分段光滑，特别是 <span class="tex-math">f(-\pi)=f(\pi)</span>，所以在整个 <span class="tex-math">[-\pi,\pi]</span> 上 <span class="tex-math tex-display">1-2x^2=1-\frac{2\pi^2}{3}
+8\sum_{n=1}^{\infty}\frac{(-1)^{n+1}}{n^2}\cos(nx).</span></p>
<p><strong>求 <span class="tex-math">\sum(-1)^{n-1}/n^2</span>.</strong> 在上述 Fourier 展开式中令 <span class="tex-math">x=0</span>，得 <span class="tex-math tex-display">1=1-\frac{2\pi^2}{3}
+8\sum_{n=1}^\infty\frac{(-1)^{n+1}}{n^2}.</span> 故 <span class="tex-math">\displaystyle\sum_{n=1}^\infty\frac{(-1)^{n-1}}{n^2}=\frac{\pi^2}{12}</span>。</p>
<p><strong>求 <span class="tex-math">\sum1/n^4</span>.</strong> 由 Parseval 等式及上述系数， <span class="tex-math tex-display">\frac1\pi\int_{-\pi}^{\pi}(1-2x^2)^2\,\,\mathrm{d}x
=\frac12\left(2-\frac{4\pi^2}{3}\right)^2
+64\sum_{n=1}^{\infty}\frac1{n^4}.</span> 左边为 <span class="tex-math">2-8\pi^2/3+8\pi^4/5</span>，右边常数部分为 <span class="tex-math">2-8\pi^2/3+8\pi^4/9</span>。相减得到 <span class="tex-math tex-display">64\sum_{n=1}^\infty\frac1{n^4}
=\frac{32\pi^4}{45},
\qquad
\sum_{n=1}^\infty\frac1{n^4}=\frac{\pi^4}{90}.</span></p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>用傅立叶积分公式证明： <span class="tex-math tex-display">\int_0^{\infty}\frac{\sin u\pi\,\sin ux}{1-u^2}\,\mathrm{d}u=
\begin{cases}\dfrac\pi2\sin x,&amp;|x|\le\pi;\\0,&amp;|x|&gt;\pi.\end{cases}</span></p>
<p><strong>【解答】</strong> 令 <span class="tex-math">F(t)=\sin t</span>（<span class="tex-math">|t|\leq\pi</span>），其余取零。<span class="tex-math">F</span> 连续、分段光滑、绝对可积且为奇函数。对 <span class="tex-math">u\ne1</span>，积化和差得 <span class="tex-math tex-display">b(u)=\int_0^\pi\sin t\sin(ut)\,\mathrm dt
=\frac12\left(\frac{\sin((u-1)\pi)}{u-1}-\frac{\sin((u+1)\pi)}{u+1}\right)
=\frac{\sin(\pi u)}{1-u^2}.</span> 在 <span class="tex-math">u=1</span> 处按连续延拓取 <span class="tex-math">b(1)=\int_0^\pi\sin^2 t\,\mathrm dt=\pi/2</span>。又 <span class="tex-math">b(u)=O(u^{-2})</span>（<span class="tex-math">u\to+\infty</span>），所以反演积分绝对收敛。傅里叶正弦积分反演给出 <span class="tex-math">F(x)=\frac2\pi\int_0^\infty b(u)\sin(ux)\,\mathrm du</span>（<span class="tex-math">x\geq0</span>），由奇性推广至 <span class="tex-math">x&lt;0</span>。所求积分即 <span class="tex-math">\pi F(x)/2</span>，在 <span class="tex-math">x=\pm\pi</span> 处为零。</p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>设 <span class="tex-math">f(x)\in C^1[0,\infty)</span> 且单调递减趋于0。证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">\displaystyle\int_0^{\infty}f(x)\,\mathrm{d}x</span> 收敛，则 <span class="tex-math">\displaystyle\lim_{x\to\infty}xf(x)=0</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求证：<span class="tex-math">\displaystyle\int_0^{\infty}f(x)\,\mathrm{d}x</span> 收敛，当且仅当 <span class="tex-math">\displaystyle\int_0^{\infty}xf'(x)\,\mathrm{d}x</span> 收敛。</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 由 <span class="tex-math">f</span> 单调递减且趋于零，知 <span class="tex-math">f(x)\ge0</span>。对 <span class="tex-math">x&gt;0</span>， <span class="tex-math tex-display">0\le\frac x2 f(x)\le\int_{x/2}^x f(t)\,\,\mathrm{d}t
\le\int_{x/2}^{\infty}f(t)\,\,\mathrm{d}t.</span> 最右边是收敛非负积分的尾部，趋于零。夹逼即得 <span class="tex-math">xf(x)\to0</span>。</p>
<p>(2) 对 <span class="tex-math">R&gt;0</span>，分部积分得 <span class="tex-math tex-display">\int_0^R xf'(x)\,\,\mathrm{d}x=Rf(R)-\int_0^R f(x)\,\,\mathrm{d}x. \tag{*}</span> 若 <span class="tex-math">\int_0^\infty f</span> 收敛，由 (1) 有 <span class="tex-math">Rf(R)\to0</span>，代入 <span class="tex-math">(*)</span> 即得另一积分收敛。 反之，若 <span class="tex-math">\int_0^\infty xf'(x)\,\,\mathrm{d}x</span> 收敛，则因 <span class="tex-math">f'\le0</span>， <span class="tex-math">\int_0^\infty x|f'(x)|\,\,\mathrm{d}x&lt;\infty</span>。由基本定理及 <span class="tex-math">f(\infty)=0</span>， <span class="tex-math tex-display">f(R)=\int_R^\infty(-f'(t))\,\,\mathrm{d}t,\qquad
0\le Rf(R)\le\int_R^\infty t|f'(t)|\,\,\mathrm{d}t\longrightarrow0.</span> 再由 <span class="tex-math">(*)</span>，<span class="tex-math">\int_0^R f</span> 有有限极限。两个积分同时收敛，且其和等于零。</p>
</dd>
<dt><span>八、</span></dt>
<dd>
<p>设 <span class="tex-math">\{f_n(x)\}</span> 是一列关于 <span class="tex-math">x\in[0,1]</span> 单调递增的函数，<span class="tex-math">\lim_{n\to\infty}f_n(x)=f(x)</span>，<span class="tex-math">x\in[0,1]</span>，且 <span class="tex-math">f(x)</span> 连续。证明上述收敛是一致收敛。</p>
<p><strong>【解答】</strong> 任给 <span class="tex-math">\varepsilon&gt;0</span>。由 <span class="tex-math">f</span> 在 <span class="tex-math">[0,1]</span> 上一致连续，可取有限分点 <span class="tex-math">0=x_0&lt;x_1&lt;\cdots&lt;x_m=1</span>，使每个小区间内 <span class="tex-math">f</span> 的任意两值相差小于 <span class="tex-math">\varepsilon/3</span>。 由这些分点处的逐点收敛，存在同一 <span class="tex-math">N</span>，使 <span class="tex-math">n\ge N</span> 时，对所有 <span class="tex-math">j</span> 都有 <span class="tex-math">|f_n(x_j)-f(x_j)|&lt;\varepsilon/3</span>。 任取 <span class="tex-math">x\in[x_j,x_{j+1}]</span>。单调性给出 <span class="tex-math">f_n(x_j)\le f_n(x)\le f_n(x_{j+1})</span>，故 <span class="tex-math tex-display">f_n(x)-f(x)
\le f_n(x_{j+1})-f(x_{j+1})+f(x_{j+1})-f(x)&lt;2\varepsilon/3,</span> <span class="tex-math tex-display">f_n(x)-f(x)
\ge f_n(x_j)-f(x_j)+f(x_j)-f(x)&gt;-2\varepsilon/3.</span> 于是 <span class="tex-math">\sup_{x\in[0,1]}|f_n(x)-f(x)|\le2\varepsilon/3&lt;\varepsilon</span>，即一致收敛。</p>
</dd>
</dl>
</div>
