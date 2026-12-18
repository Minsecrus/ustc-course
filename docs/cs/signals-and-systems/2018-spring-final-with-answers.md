---
title: "2018 年春季学期信号与系统期末试卷及参考解答"
---

# 2018 年春季学期信号与系统期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/cs/signals-and-systems/2018-spring-final) / [答案](/cs/signals-and-systems/2018-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2018-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（107 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2018-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2018-spring-final/2018-spring-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2018-spring-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2018-spring-final-2.pdf) · [🗂️ 原合集（第 5-6 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-past-papers-collection.pdf) · [🗂️ 原合集（第 13-16,28-29 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-final-review-2020.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>计算以下问题：（每小题 6 分，共 60 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求信号 <span class="tex-math">x(t)=e^{-2t}u(t)+e^{-3t+1}\delta(t)</span> 通过微分器的输出信号 <span class="tex-math">y(t)</span>。</p>
<p><strong>【解答】</strong> 由冲激函数的筛分性质，<span class="tex-math">x(t)=e^{-2t}u(t)+e\,\delta(t)</span>，故 <span class="tex-math tex-display">y(t)=x'(t)=-2e^{-2t}u(t)+\delta(t)+e\,\delta'(t).</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>对于长度为 <span class="tex-math">N</span> 的有限长序列 <span class="tex-math">x[n]</span>，<span class="tex-math">n=0,1,2,\cdots,N-1</span>，试问对 <span class="tex-math">x[n]</span> 进行 <span class="tex-math">N</span> 点 DFT 运算所得到的序列 <span class="tex-math">X(k)</span> 与 <span class="tex-math">x[n]</span> 的傅里叶频谱 <span class="tex-math">X(e^{j\Omega})</span> 有何关系？对该序列 <span class="tex-math">x[n]</span> 以周期 <span class="tex-math">N</span> 左右无限延拓构成周期序列 <span class="tex-math">\tilde{x}[n]</span>，试问 <span class="tex-math">\tilde{x}[n]</span> 的傅里叶级数系数 <span class="tex-math">F_k</span> 与 <span class="tex-math">X(k)</span> 有何关系？</p>
<p><strong>【解答】</strong> 参考教材 P181（第五章，DFT 与 DFS 和 DTFT 的关系）： <span class="tex-math tex-display">X(k)=X(e^{j\Omega})\Big|_{\Omega=k\frac{2\pi}{N}},\qquad X(k)=NF_k</span> （习题课讲解中第二式写作 <span class="tex-math">X[k]=NF_k\,r_N[k]</span>。）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<div class="minipage">
<p>试求图 1.3 所示的半波正弦脉冲信号 <span class="tex-math">x(t)</span> 的拉普拉斯变换和傅里叶变换。</p>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2018-spring-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
<p>图 1.3</p>
</div>
<p><strong>【解答】</strong> <span class="tex-math tex-display">x(t)=\sin(\pi t)u(t)-\sin(\pi t)u(t-1)=\sin(\pi t)u(t)*[\delta(t)+\delta(t-1)]</span> <span class="tex-math tex-display">\mathscr{L}\{x(t)\}=\frac{\pi}{s^2+\pi^2}\left(1+e^{-s}\right),\qquad
\mathscr{F}\{x(t)\}=\frac{\pi}{\pi^2-\omega^2}\left(1+e^{-j\omega}\right).</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>对信号 <span class="tex-math">x(t)=[\sin(5\pi t)/(\pi t)]^2</span> 进行采样的奈奎斯特频率 <span class="tex-math">\omega_s</span> 和奈奎斯特间隔 <span class="tex-math">T_s</span> 分别是多少？</p>
<p><strong>【解答】</strong> 法 ①： <span class="tex-math tex-display">x(t)=\frac{1-\cos(10\pi t)}{2\pi^2t^2}\ \Rightarrow\ \omega_M=10\pi\ \Rightarrow\ \omega_s=2\omega_M=20\pi,\quad T_s=\frac{2\pi}{20\pi}=\frac{1}{10}.</span> 法 ②：<span class="tex-math">x(t)=\left[\dfrac{5\pi}{\pi}\operatorname{Sa}(5\pi t)\right]^2</span>。记 <span class="tex-math">F(\omega)=\mathscr{F}\left\{\dfrac{5\pi}{\pi}\operatorname{Sa}(5\pi t)\right\}=u(\omega+5\pi)-u(\omega-5\pi)</span>，则 <span class="tex-math tex-display">\begin{aligned}
X(\omega)=\frac{1}{2\pi}F(\omega)*F(\omega)=\frac{1}{2\pi}\big\{&amp;(\omega+10\pi)[u(\omega+10\pi)-u(\omega)]\\
&amp;+(-\omega+10\pi)[u(\omega)-u(\omega-10\pi)]\big\}
\end{aligned}</span></p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2018-spring-final-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2018-spring-final-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
<p><span class="tex-math">\omega_M=10\pi\Rightarrow\omega_s</span>，<span class="tex-math">T_s</span> 易求。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>试求升余弦脉冲信号 <span class="tex-math">x(t)=\begin{cases}\dfrac{1}{2\tau}\left[1+\cos\left(\dfrac{\pi}{\tau}t\right)\right], &amp; |t|&lt;\tau\\[2mm] 0, &amp; |t|&gt;\tau\end{cases}</span> 的频谱。</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">R_{2\tau}(t)=\begin{cases}1, &amp; |t|&lt;\tau\\ 0, &amp; |t|&gt;\tau\end{cases}</span>，则 <span class="tex-math">x(t)=\dfrac{1}{2\tau}\left[1+\cos\left(\dfrac{\pi}{\tau}t\right)\right]\cdot R_{2\tau}(t)</span>。 <span class="tex-math tex-display">\mathscr{F}\left\{\frac{1}{2\tau}\left[1+\cos\left(\frac{\pi}{\tau}t\right)\right]\right\}=\frac{1}{2\tau}\left[2\pi\delta(\omega)+\pi\delta\left(\omega-\frac{\pi}{\tau}\right)+\pi\delta\left(\omega+\frac{\pi}{\tau}\right)\right],</span> <span class="tex-math tex-display">\mathscr{F}\{R_{2\tau}(t)\}=2\tau\operatorname{Sa}(\omega\tau)</span> <span class="tex-math tex-display">\begin{aligned}
X(\omega)&amp;=\frac{1}{2\pi}\,2\tau\operatorname{Sa}(\omega\tau)*\frac{1}{2\tau}\left[2\pi\delta(\omega)+\pi\delta\left(\omega-\frac{\pi}{\tau}\right)+\pi\delta\left(\omega+\frac{\pi}{\tau}\right)\right]\\
&amp;=\operatorname{Sa}(\omega\tau)+\frac12\operatorname{Sa}\left(\left(\omega-\frac{\pi}{\tau}\right)\tau\right)+\frac12\operatorname{Sa}\left(\left(\omega+\frac{\pi}{\tau}\right)\tau\right)\\
&amp;=\frac{\sin\omega\tau}{\omega\tau}+\frac12\cdot\frac{\sin(\omega\tau-\pi)}{\omega\tau-\pi}+\frac12\cdot\frac{\sin(\omega\tau+\pi)}{\omega\tau+\pi}
=-\frac{\pi^2\sin\omega\tau}{\omega\tau(\omega^2\tau^2-\pi^2)}\\
&amp;=\frac{\operatorname{Sa}(\omega\tau)}{1-(\omega\tau/\pi)^2}.
\end{aligned}</span> （参考教材 P231。）</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>对于系统函数为 <span class="tex-math">H(s)=\dfrac{s+2}{s^2+7s+12}</span>，<span class="tex-math">-4&lt;\operatorname{Re}\{s\}&lt;-3</span> 的某一个连续时间 LTI 系统，求它的单位冲激响应 <span class="tex-math">h(t)</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">H(s)=\frac{2}{s+4}-\frac{1}{s+3},\qquad h(t)=2e^{-4t}u(t)+e^{-3t}u(-t).</span> （习题课讲解中此处结果写作 <span class="tex-math">h(t)=2e^{-4t}u(t)-e^{-3t}u(-t)</span>，第二项符号与上式相反。）</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>试分别求如下拉普拉斯变换和 <span class="tex-math">Z</span> 变换的反变换 <span class="tex-math">f(t)</span> 和 <span class="tex-math">f[n]</span>， <span class="tex-math tex-display">F(s)=\ln(1+as^{-1}),\ a&gt;0,\ \operatorname{Re}\{s\}&gt;0\quad\text{和}\quad F(z)=\ln(1+az^{-1}),\ |z|&gt;|a|</span></p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">F'(s)=\frac{1}{1+as^{-1}}\cdot\frac{-a}{s^2}=-\frac1s+\frac{1}{s+a}\ \Rightarrow\ -tf(t)=-u(t)+e^{-at}u(t)\ \Rightarrow\ f(t)=\frac{(1-e^{-at})u(t)}{t}</span> <span class="tex-math tex-display">F(z)=\sum_{n=1}^{+\infty}\frac{(-1)^{n+1}a^n}{n}z^{-n}\ \Rightarrow\ f[n]=\frac{(-1)^{n+1}}{n}a^nu[n-1]</span> （参考教材 P207 例 5.22。习题课讲解中 <span class="tex-math">f(t)</span> 写作 <span class="tex-math">\dfrac1t\left(e^{-at}-1\right)u(t)</span>，符号与上式相反；<span class="tex-math">f[n]</span> 写作 <span class="tex-math">\dfrac{-(-a)^n}{n}u[n-1]</span>，与上式一致。）</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>已知 <span class="tex-math">H(z)</span> 为一个稳定的因果系统的系统函数，<span class="tex-math">h[n]</span> 为其单位冲激响应。试证明 <span class="tex-math">\lim\limits_{n\to\infty}h[n]=\lim\limits_{z\to1}(z-1)H(z)</span>，给出推导过程。</p>
<p><strong>【解答】</strong> （证明过程见教材 P292，<span class="tex-math">Z</span> 变换终值定理。） <span class="tex-math tex-display">(z-1)F(z)=\sum_{n=-1}^{\infty}(f[n+1]-f[n])z^{-n}=f[0]z+\sum_{n=0}^{\infty}(f[n+1]-f[n])z^{-n}</span> <span class="tex-math tex-display">\lim_{z\to1}(z-1)F(z)=f[0]+\sum_{n=0}^{\infty}\big(f[n+1]-f[n]\big)=\lim_{n\to\infty}f[n]</span></p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>微分方程 <span class="tex-math">y'(t)+3y(t)=2x(t)</span> 描述一个起始松弛的连续时间系统，试求当输入信号 <span class="tex-math">x(t)=e^{2t}</span>，<span class="tex-math">-\infty&lt;t&lt;\infty</span> 时系统的输出 <span class="tex-math">y(t)</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">H(s)=\frac{2}{s+3},\quad H(2)=\frac25\ \Rightarrow\ y(t)=\frac25e^{2t}.</span></p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>已知系统的频率响应 <span class="tex-math">H(j\omega)=\dfrac{\omega e^{-j(\omega-3\pi/2)}}{10-\omega^2+6j\omega}</span>，求它的单位冲激响应 <span class="tex-math">h(t)</span>。</p>
<p><strong>【解答】</strong> 时移、频移性质的综合运用。 <span class="tex-math tex-display">H(s)=\frac{-se^{-s}}{s^2+6s+10}=\frac{-(s+3)+3}{(s+3)^2+1}\cdot e^{-s}</span> <span class="tex-math">\mathscr{L}\{\cos(t)u(t)\}=\dfrac{s}{s^2+1}\Rightarrow\mathscr{L}\{e^{-3t}\cos(t)u(t)\}=\dfrac{s+3}{(s+3)^2+1}</span>；同理，<span class="tex-math">\mathscr{L}\{e^{-3t}\sin(t)u(t)\}=\dfrac{1}{(s+3)^2+1}</span>。故 <span class="tex-math tex-display">h(t)=e^{-3(t-1)}\left[-\cos(t-1)+3\sin(t-1)\right]u(t-1).</span> （习题课讲解中此处结果写作 <span class="tex-math">h(t)=-3e^{-3(t-1)}\sin(t-1)u(t-1)+e^{-3(t-1)}\cos(t-1)u(t-1)</span>，符号与上式相反。）</p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>实序列 <span class="tex-math">x[n]</span> 的离散时间傅里叶变换为 <span class="tex-math">X(e^{j\Omega})</span>，试确定满足下列 4 个条件的序列 <span class="tex-math">x[n]</span>：（1）<span class="tex-math">x[n]</span> 在 <span class="tex-math">n&gt;0</span> 时等于 0；（2）在 <span class="tex-math">n=0</span> 时 <span class="tex-math">x[0]&gt;0</span>；（3）<span class="tex-math">\displaystyle\int_0^{2\pi}\left|X(e^{j\Omega})\right|^2\,\mathrm{d}\Omega=12\pi</span>；（4）<span class="tex-math">X(e^{j\Omega})=\operatorname{Re}[X(e^{j\Omega})]+j\operatorname{Im}[X(e^{j\Omega})]</span>，其中 <span class="tex-math">\operatorname{Im}[X(e^{j\Omega})]=\sin\Omega-\sin(2\Omega)</span>。（10 分）</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">j\cdot\operatorname{Im}[X(e^{j\Omega})]=\frac12\left[e^{j\Omega}-e^{-j\Omega}-e^{2j\Omega}+e^{-2j\Omega}\right]\Rightarrow x_{\mathrm{odd}}[n]=\frac12\big(\delta[n+1]-\delta[n-1]-\delta[n+2]+\delta[n-2]\big)</span> <span class="tex-math">x[n]</span> 在 <span class="tex-math">n&gt;0</span> 时等于 0 <span class="tex-math">\Rightarrow x_{\mathrm{even}}[1]=\frac12</span>，<span class="tex-math">x_{\mathrm{even}}[2]=-\frac12\Rightarrow x_{\mathrm{even}}[-1]=\frac12</span>，<span class="tex-math">x_{\mathrm{even}}[-2]=-\frac12</span> <span class="tex-math tex-display">\Rightarrow x[-1]=\frac12+\frac12=1,\quad x[-2]=-\frac12-\frac12=-1</span> <span class="tex-math tex-display">\sum_{n=-\infty}^{+\infty}|x[n]|^2=x^2[0]+x^2[-1]+x^2[-2]=x^2[0]+1^2+(-1)^2=\frac{1}{2\pi}\int_0^{2\pi}\left|X(e^{j\Omega})\right|^2\,\mathrm{d}\Omega=\frac{12\pi}{2\pi}=6</span> <span class="tex-math">\Rightarrow x^2[0]=4</span>，又因为 <span class="tex-math">x[0]&gt;0</span>，故 <span class="tex-math">x[0]=2</span>。 <span class="tex-math tex-display">\therefore\ x[n]=2\delta[n]+\delta[n+1]-\delta[n+2].</span></p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>由差分方程 <span class="tex-math">y[n]+0.75y[n-1]+0.125y[n-2]=x[n]+3x[n-1]</span> 表示的因果系统，已知其附加条件为 <span class="tex-math">y[0]=1</span>，<span class="tex-math">y[-1]=-6</span>。（15 分）</p>
<p><strong>【解答】</strong> （计算过程参考教材 P372 例 8.14；另一份答案注：本题参考 2021–2022 学年的期末。）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求系统函数 <span class="tex-math">H(z)</span>，画出 <span class="tex-math">H(z)</span> 在 z 平面上零极点分布和收敛域；（5 分）</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">H(z)=\frac{1+3z^{-1}}{1+0.75z^{-1}+0.125z^{-2}}=\frac{1+3z^{-1}}{\left(1+\frac14z^{-1}\right)\left(1+\frac12z^{-1}\right)},\qquad |z|&gt;\frac12</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>试画出用最少数目的三种离散时间基本单元（离散时间数乘器、相加器和单位延时器）实现该系统的规范型实现结构；（4 分）</p>
<p><strong>【解答】</strong>  <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2018-spring-final-with-answers-fig-04.svg" alt="图 4" loading="lazy" /></span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>当输入 <span class="tex-math">x[n]=(0.5)^nu[n]</span> 时，求该系统的零状态响应 <span class="tex-math">y_{zs}[n]</span> 和零输入响应 <span class="tex-math">y_{zi}[n]</span>。（6 分）</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">X(z)=\frac{1}{1-\frac12z^{-1}},\qquad y[-2]=36,</span> <span class="tex-math tex-display">\begin{aligned}
Y(z)&amp;=H(z)X(z)-\frac{0.75y[-1]+0.125y[-2]+0.125y[-1]z^{-1}}{1+0.75z^{-1}+0.125z^{-2}}\\
&amp;=\frac{11/3}{1+\frac14z^{-1}}+\frac{-5}{1+\frac12z^{-1}}+\frac{7/3}{1-\frac12z^{-1}}+\frac{3}{1+\frac14z^{-1}}-\frac{3}{1+0.5z^{-1}}
\end{aligned}</span></p>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>在图 4 所示的离散时间系统中，子系统 <span class="tex-math">H_1(e^{j\Omega})</span> 的单位冲激响应为 <span class="tex-math tex-display">h_1[n]=[\sin(\pi n/3)\sin(\pi n/6)]/(\pi n^2)\text{。}</span> （共 15 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2018-spring-final-with-answers-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
<p>图 4</p>
</div>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求整个系统的单位冲激响应 <span class="tex-math">h[n]</span>；（4 分）</p>
<p><strong>【解答】</strong> <span class="tex-math">x[n]=\delta[n]</span> 时，<span class="tex-math">(-1)^nx[n]=\delta[n]</span>，<span class="tex-math">\delta[n]*h_1[n]=h_1[n]</span>， <span class="tex-math tex-display">h[n]=(-1)^nh_1[n]=(-1)^n\frac{\sin\frac{n\pi}{3}\sin\frac{n\pi}{6}}{\pi n^2}.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>画出整个系统频率响应 <span class="tex-math">H(e^{j\Omega})</span> 的频率响应特性曲线，并判断它是什么类型（低通、高通、带通等）的滤波器；（5 分）</p>
<p><strong>【解答】</strong> <span class="tex-math">h_1[n]=\pi\cdot\dfrac{\sin(n\pi/3)}{\pi n}\cdot\dfrac{\sin(n\pi/6)}{\pi n}</span>，记 <span class="tex-math">\tilde{F}_1(\Omega)=\mathscr{F}\left\{\dfrac{\sin(n\pi/3)}{\pi n}\right\}</span>，<span class="tex-math">\tilde{F}_2(\Omega)=\mathscr{F}\left\{\dfrac{\sin(n\pi/6)}{\pi n}\right\}</span>，则 <span class="tex-math tex-display">\tilde{H}_1(\Omega)=\frac{\pi}{2\pi}\tilde{F}_1(\Omega)\circledast\tilde{F}_2(\Omega)</span></p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2018-spring-final-with-answers-fig-06.svg" alt="图 6" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2018-spring-final-with-answers-fig-07.svg" alt="图 7" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2018-spring-final-with-answers-fig-08.svg" alt="图 8" loading="lazy" /></span></div>
</div>
<p><span class="tex-math tex-display">(-1)^n=\cos(n\pi)=\frac{e^{jn\pi}+e^{-jn\pi}}{2},</span> <span class="tex-math tex-display">\begin{aligned}
\mathscr{F}\{\cos(n\pi)\}&amp;=2\pi\sum_{m=-\infty}^{+\infty}\frac12\big[\delta(\Omega-\pi-2m\pi)+\delta(\Omega+\pi-2m\pi)\big]\\
&amp;=2\pi\sum_{m=-\infty}^{+\infty}\delta(\Omega+\pi-2m\pi)
\end{aligned}</span> <span class="tex-math tex-display">\tilde{H}(\Omega)=\frac{1}{2\pi}\tilde{H}_1(\Omega)\circledast2\pi\sum_{m=-\infty}^{+\infty}\delta(\Omega+\pi-2m\pi)=\tilde{H}_1(\Omega)\circledast\sum_{m=-\infty}^{+\infty}\delta(\Omega+\pi-2m\pi)</span></p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2018-spring-final-with-answers-fig-09.svg" alt="图 9" loading="lazy" /></span></div>
</div>
<p>该系统为高通滤波器。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>当系统的输入 <span class="tex-math">x[n]=\displaystyle\sum_{k=-\infty}^{\infty}\delta[n-2k]e^{jk\pi}+\sum_{k=0}^{2}2^{-k}\cos(\pi kn/3)+\sin\left(\frac{(31n-1)\pi}{12}\right)</span> 时，求系统的输出 <span class="tex-math">y[n]</span>。（6 分）</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">x[n]=\cos\left(\frac{\pi n}{2}\right)+1+\frac12\cos\left(\frac{\pi n}{3}\right)+\frac14\cos\left(\frac{2\pi n}{3}\right)+\sin\left(\frac{7\pi n}{12}-\frac{1}{12}\pi\right)</span> <span class="tex-math tex-display">\begin{aligned}
y[n]&amp;=\frac14\cos\left(\frac{2\pi n}{3}\right)\times\frac12\times\frac{\pi}{6}+\sin\left(\frac{7\pi n}{12}-\frac{1}{12}\pi\right)\times\frac14\times\frac{\pi}{6}\\
&amp;=\frac{\pi}{48}\cos\left(\frac{2\pi n}{3}\right)+\frac{\pi}{24}\sin\left(\frac{7\pi n}{12}-\frac{1}{12}\pi\right)
\end{aligned}</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
