---
title: "2014 年春季学期数学分析 B2 第四次测试试卷参考解答"
---

# 2014 年春季学期数学分析 B2 第四次测试试卷参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2014-spring-test4) / **答案** / [试题+答案](/math/mathematical-analysis-b2/2014-spring-test4-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2014-spring-test4-answers.pdf) · [⬇️ 下载 PDF（79 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2014-spring-test4-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2014-spring-test4/2014-spring-test4.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>命题成立。对每个 <span class="tex-math">x</span> 都有 <span class="tex-math tex-display">0\le |f(x)|\le \frac{1+f(x)^2}{2},</span> 因为 <span class="tex-math">(|f(x)|-1)^2\ge0</span>。若题中积分是普通黎曼积分，<span class="tex-math">f</span> 黎曼可积即保证 <span class="tex-math">|f|</span> 黎曼可积，以上不等式还给出 <span class="tex-math tex-display">\int_a^b |f(x)|\,\,\mathrm{d}x
\le\frac{b-a}{2}+\frac12\int_a^b f(x)^2\,\,\mathrm{d}x.</span> 若含反常积分，在避开瑕点的各闭子区间上同样有上述比较，而右侧的常数项和平方项在原区间上的积分均有限。非负函数的反常积分比较判别法于是保证 <span class="tex-math">\int_a^b|f(x)|\,\,\mathrm{d}x&lt;\infty</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><strong>收敛域：</strong>在 <span class="tex-math">n&lt;x&lt;n+1</span> 上定义周期延拓 <span class="tex-math">F(x)=(x-n+1)^3</span>，<span class="tex-math">n\in\mathbb Z</span>；整数点可任意选定一个有限值。其整数点左、右极限为 <span class="tex-math">8,1</span>，其余各点光滑。由Dirichlet定理，Fourier级数在全部 <span class="tex-math">\mathbb R</span> 上收敛，非整数点的和为 <span class="tex-math">F(x)</span>，整数点的和为 <span class="tex-math">9/2</span>。</p>
<p><strong>一致收敛性：</strong>Fourier部分和均连续，而和函数在每个整数处左、右极限分别为 <span class="tex-math">8,1</span>，不连续。若在 <span class="tex-math">\mathbb R</span> 上一致收敛，其和函数必连续，矛盾。所以不一致收敛。</p>
<p><strong><span class="tex-math">x=0</span> 处的值：</strong>在 <span class="tex-math">0</span> 点，左极限对应 <span class="tex-math">x^3</span> 在 <span class="tex-math">2</span> 左侧的值 <span class="tex-math">8</span>，右极限对应 <span class="tex-math">1</span> 右侧的值 <span class="tex-math">1</span>。故级数的和为 <span class="tex-math">(8+1)/2=9/2</span>。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>定义 <span class="tex-math tex-display">F(x)=|x-2k\pi|,\qquad (2k-1)\pi\le x\le(2k+1)\pi,\quad k\in\mathbb Z.</span> 相邻区间端点的两个定义均为 <span class="tex-math">\pi</span>，所以定义良好、处处连续，且有周期 <span class="tex-math">2\pi</span>，在 <span class="tex-math">[-\pi,\pi]</span> 上等于 <span class="tex-math">|x|</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>由偶性，<span class="tex-math">b_n=0</span>，且 <span class="tex-math tex-display">a_0=\frac2\pi\int_0^\pi x\,\mathrm dx=\pi,\qquad
 a_n=\frac2\pi\left[\frac{x\sin nx}{n}+\frac{\cos nx}{n^2}\right]_0^\pi
 =\frac{2((-1)^n-1)}{\pi n^2}.</span> 故Fourier级数为 <span class="tex-math tex-display">\frac\pi2-\frac4\pi\sum_{k=1}^{\infty}
 \frac{\cos((2k-1)x)}{(2k-1)^2}.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><strong>收敛性：</strong>周期延拓 <span class="tex-math">F</span> 连续且分段光滑，故Dirichlet定理保证级数处处收敛于 <span class="tex-math">F</span>。此外 <span class="tex-math tex-display">\left|\frac4\pi\frac{\cos((2k-1)x)}{(2k-1)^2}\right|
 \le\frac4{\pi(2k-1)^2},</span> 右侧级数收敛。由Weierstrass判别法，级数在 <span class="tex-math">\mathbb R</span> 上绝对且一致收敛。</p>
<p><strong>极限：</strong>极限为 <span class="tex-math">F(x)</span>，即 <span class="tex-math tex-display">\frac\pi2-\frac4\pi\sum_{j=1}^\infty\frac{\cos((2j-1)x)}{(2j-1)^2}
 =|x-2k\pi|,\quad x\in[(2k-1)\pi,(2k+1)\pi].</span> 这由周期延拓连续、分段光滑和Fourier逐点收敛定理得到；特别在 <span class="tex-math">[-\pi,\pi]</span> 上极限为 <span class="tex-math">|x|</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>在 <span class="tex-math">x=0</span> 处级数收敛于零，故 <span class="tex-math tex-display">0=\frac\pi2-\frac4\pi\sum_{n=1}^\infty\frac1{(2n-1)^2},
 \qquad \sum_{n=1}^\infty\frac1{(2n-1)^2}=\frac{\pi^2}{8}.</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>Parseval等式给出 <span class="tex-math tex-display">\frac1\pi\int_{-\pi}^{\pi}x^2\,\mathrm dx
 =\frac{\pi^2}{2}+\frac{16}{\pi^2}
 \sum_{n=1}^\infty\frac1{(2n-1)^4}.</span> 左侧为 <span class="tex-math">2\pi^2/3</span>，解得 <span class="tex-math">\sum_{n=1}^\infty(2n-1)^{-4}=\pi^4/96</span>。</p>
</dd>
</dl>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">f'</span> 的Fourier系数为 <span class="tex-math tex-display">\alpha_n=\frac1\pi\int_{-\pi}^{\pi}f'(x)\cos nx\,\mathrm dx,\quad
 \beta_n=\frac1\pi\int_{-\pi}^{\pi}f'(x)\sin nx\,\mathrm dx.</span> 因 <span class="tex-math">f'</span> 可积，分部积分适用。<span class="tex-math">\sin(\pm n\pi)=0</span> 且 <span class="tex-math">f(-\pi)=f(\pi)</span>，故 <span class="tex-math tex-display">na_n=-\beta_n,\qquad nb_n=\alpha_n.</span> 由平方可积及Bessel不等式， <span class="tex-math tex-display">\sum_{n=1}^{\infty}(\alpha_n^2+\beta_n^2)
 \le\frac1\pi\int_{-\pi}^{\pi}|f'(x)|^2\,\mathrm dx&lt;\infty.</span> 所以 <span class="tex-math">\alpha_n,\beta_n\to0</span>，从而 <span class="tex-math">na_n,nb_n\to0</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>由归纳，<span class="tex-math">N_m</span> 非负有界且支撑在 <span class="tex-math">[0,m]</span>，故可积。按卷积定义， <span class="tex-math tex-display">N_m(x)=\int_{\mathbb R}N_{m-1}(x-t)N_1(t)\,\mathrm dt
 =(N_{m-1}*N_1)(x).</span> 从 <span class="tex-math">m=1</span> 出发归纳，并用可积函数卷积结合律，即得 <span class="tex-math">N_m=N_1^{*m}</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>采用 <span class="tex-math">\widehat h(\lambda)=\int_{\mathbb R}h(x)e^{-i\lambda x}\,\mathrm dx</span>。则 <span class="tex-math tex-display">\widehat N_1(\lambda)=\frac{1-e^{-i\lambda}}{i\lambda}\quad(\lambda\ne0),
 \qquad \widehat N_1(0)=1.</span> 由卷积定理， <span class="tex-math tex-display">\widehat N_m(\lambda)=e^{-im\lambda/2}
 \left(\frac{\sin(\lambda/2)}{\lambda/2}\right)^m,</span> 零点按连续延拓取 <span class="tex-math">1</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>反演取 <span class="tex-math tex-display">\lim_{R\to\infty}\frac1{2\pi}\int_{-R}^R
 \widehat N_m(\lambda)e^{i\lambda x}\,\mathrm d\lambda.</span> 当 <span class="tex-math">m\ge2</span>，<span class="tex-math">N_2</span> 为连续三角形函数，由递推式及支配收敛可知所有 <span class="tex-math">N_m</span> 连续；又 <span class="tex-math tex-display">|\widehat N_m(\lambda)|\le\min(1,(2/|\lambda|)^m),</span> 故频域函数绝对可积，反演处处等于 <span class="tex-math">N_m(x)</span>。 当 <span class="tex-math">m=1</span>，<span class="tex-math">N_1</span> 可积且分段光滑，Fourier反演给出 <span class="tex-math tex-display">\begin{cases}
 1,&amp;0&lt;x&lt;1,\\
 \frac12,&amp;x=0\text{ 或 }1,\\
 0,&amp;x&lt;0\text{ 或 }x&gt;1.
 \end{cases}</span> 特别是跳点取左右极限平均值；这里使用对称截断，不能在跳点声称两端分别的广义积分都收敛。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若定义 <span class="tex-math">F_s(\lambda)=\int_0^\infty f(x)\sin(\lambda x)\,\mathrm dx</span>，则 <span class="tex-math tex-display">\int_0^\infty e^{-(\beta-i\lambda)x}\,\mathrm dx
 =\frac1{\beta-i\lambda}.</span> 取虚部得 <span class="tex-math tex-display">F_s(\lambda)=\frac{\lambda}{\beta^2+\lambda^2}.</span> 若使用对称规范 <span class="tex-math">\mathcal F_s=\sqrt{2/\pi}\int_0^\infty f(x)\sin(\lambda x)\,\mathrm dx</span>，则答案相应为 <span class="tex-math">\sqrt{2/\pi}\lambda/(\beta^2+\lambda^2)</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>把 <span class="tex-math">e^{-\alpha t}</span> 在正半轴的定义作奇延拓，该延拓可积且分段光滑，在每个 <span class="tex-math">t&gt;0</span> 连续。正弦反演定理给出 <span class="tex-math tex-display">e^{-\alpha t}=\frac2\pi\int_0^\infty
 \frac{\lambda\sin(\lambda t)}{\alpha^2+\lambda^2}\,\mathrm d\lambda.</span> 积分在零点附近正常，在无穷远处由Dirichlet判别法收敛，因为 <span class="tex-math">\lambda/(\alpha^2+\lambda^2)</span> 最终单调趋零，而 <span class="tex-math">\sin(\lambda t)</span> 的原函数有界。令 <span class="tex-math">t=\beta&gt;0</span>，得 <span class="tex-math tex-display">\int_0^\infty\frac{x\sin(\beta x)}{\alpha^2+x^2}\,\mathrm dx
 =\frac\pi2e^{-\alpha\beta}.</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
