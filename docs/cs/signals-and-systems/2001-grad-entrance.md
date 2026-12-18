---
title: "2001 年硕士研究生入学考试信号与系统试卷"
---

# 2001 年硕士研究生入学考试信号与系统试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2001-grad-entrance.pdf) · [⬇️ 下载 PDF（85 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2001-grad-entrance.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2001-grad-entrance/2001-grad-entrance.tex) · [🗂️ 原合集（第 12-14 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-grad-entrance-collection-1997-2006.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>本题包含五个小题，共 36 分。</p>
<dl class="exam-list">
<dt><span>1）</span></dt>
<dd>
<p>某离散时间序列 <span class="tex-math">x[n]</span> 通过单位冲激响应 <span class="tex-math">h[n]=a^n u[n]</span> 的离散时间 LTI 系统，输出为 <span class="tex-math tex-display">y[n]=\frac{u[n]-u[n-N]-a^{n+1}\bigl(u[n]-a^{-N}u[n-N]\bigr)}{1-a},</span> 试求 <span class="tex-math">x[n]</span>，画出其序列图。（8 分）</p>
</dd>
<dt><span>2）</span></dt>
<dd>
<p>已知一个 4 点 DFT 系数依次为 0、0、4、0，试求它的 IDFT。（4 分）</p>
</dd>
<dt><span>3）</span></dt>
<dd>
<p>某连续时间 LTI 系统的频率响应 <span class="tex-math">H(\omega)</span> 为 <span class="tex-math tex-display">H(\omega)=\begin{cases}
|\sin(\pi\omega/\omega_M)|\,\mathrm{e}^{-\mathrm{j}(\pi\omega/\omega_M)}, &amp; |\omega|\le\omega_M\\[2pt]
0, &amp; |\omega|&gt;\omega_M
\end{cases}</span> 试求该系统的单位冲激响应 <span class="tex-math">h(t)</span>。（8 分）</p>
</dd>
<dt><span>4）</span></dt>
<dd>
<p><span class="tex-math">2N+1</span> 点的 FIR 滤波器的单位冲激响应 <span class="tex-math">h[n]</span> 为如下的二项式序列： <span class="tex-math tex-display">h[n]=\begin{cases}
\dfrac{(-1)^n}{2^{2N}}\,\dfrac{(2N)!}{(2N-n)!\,n!}, &amp; 0\le n\le 2N\\[8pt]
0, &amp; n&lt;0,\ n&gt;2N
\end{cases}</span> 试求该滤波器的系统函数 <span class="tex-math">H(z)</span> 及其收敛域、频率响应 <span class="tex-math">\widetilde{H}(\varOmega)</span>（或 <span class="tex-math">H(\mathrm{e}^{\mathrm{j}\varOmega})</span>），并概画出 <span class="tex-math">N=2</span> 时的滤波器幅频特性 <span class="tex-math">\bigl|\widetilde{H}(\varOmega)\bigr|</span>（或 <span class="tex-math">\bigl|H(\mathrm{e}^{\mathrm{j}\varOmega})\bigr|</span>）和相频特性 <span class="tex-math">\tilde{\varphi}(\varOmega)</span>。（8 分）</p>
</dd>
<dt><span>5）</span></dt>
<dd>
<p>某连续时间信号 <span class="tex-math">x(t)</span> 的波形如图 1 所示，试求其拉普拉斯变换 <span class="tex-math">X(s)</span>，并概画出它的零、极点分布和收敛域。（8 分）</p>
<div class="center">
<p><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2001-grad-entrance-fig-01.svg" alt="图 1" loading="lazy" /></span><br />
图 1</p>
</div>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<div class="minipage">
<p>某离散时间因果 LTI 系统如图 2 所示，图中的系统 1 是一个频率响应为 <span class="tex-math">H_1(\mathrm{e}^{\mathrm{j}\varOmega})</span> 的 LTI 系统，且已知 <span class="tex-math">H_1(\mathrm{e}^{\mathrm{j}\varOmega})=\mathrm{e}^{-\mathrm{j}\varOmega}\cos^2(\varOmega/2)</span>，试求：（本题共 20 分）</p>
</div>
<div class="minipage">
<p><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2001-grad-entrance-fig-02.svg" alt="图 2" loading="lazy" /></span><br />
图 2</p>
</div>
<dl class="exam-list">
<dt><span>1）</span></dt>
<dd>
<p>系统 1 的单位冲激响应 <span class="tex-math">h_1[n]</span>，并概画出它的幅频特性和相频特性；（6 分）</p>
</dd>
<dt><span>2）</span></dt>
<dd>
<p>整个系统的系统函数 <span class="tex-math">H(z)</span>，并概画出它的单零、极点分布和收敛域；（4 分）</p>
</dd>
<dt><span>3）</span></dt>
<dd>
<p>系统 1 和整个系统分别是什么类型的滤波器（低通、高通、带通，和 FIR 或 IIR 等滤波器）？（4 分）</p>
</dd>
<dt><span>4）</span></dt>
<dd>
<p>对图 2 的整个系统，试画出用相加器、数乘器和单位延时构成的滤波器结构或信号流图，要求其中的数乘器为实数数乘器。（6 分）</p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>如下方程和非零起始条件表示的连续时间因果 LTI 系统， <span class="tex-math tex-display">\begin{cases}
\dfrac{\mathrm{d}^2y(t)}{\mathrm{d}t^2}+3\dfrac{\mathrm{d}y(t)}{\mathrm{d}t}+2y(t)=\displaystyle\int_{-\infty}^{t}x(\tau)\,\mathrm{d}\tau+x(t)\\[10pt]
y(0_-)=2,\quad y'(0_-)=-3
\end{cases}</span> 试求当 <span class="tex-math">x(t)=\mathrm{e}^{-t}u(t)</span> 时，系统的零状态响应 <span class="tex-math">y_{zs}(t)</span> 和零输入响应 <span class="tex-math">y_{z}(t)</span>，<span class="tex-math">t\ge0</span>，以及系统的全响应 <span class="tex-math">y(t)</span>，<span class="tex-math">t\ge0</span>。（12 分）</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>某连续时间 LTI 系统如图 3 所示，且已知：<span class="tex-math">h_1(t)=\dfrac{\sin\omega_M t}{\pi t}=\dfrac{\omega_M}{\pi}\mathrm{Sa}(\omega_M t)</span>；<span class="tex-math">H_2(s)=s^{-1}</span>；系统 3 为微分方程 <span class="tex-math tex-display">\frac{\mathrm{d}y(t)}{\mathrm{d}t}+\omega_M y(t)=-x(t)</span> 表示的因果 LTI 系统；<span class="tex-math">H_4(\omega)=\mathrm{e}^{-\mathrm{j}\omega T}</span>，<span class="tex-math">T=\dfrac{2\pi}{\omega_M}</span>；<span class="tex-math">H_5(\omega)=\mathrm{j}\omega</span>，<span class="tex-math">0&lt;\alpha&lt;1</span>。</p>
<div class="center">
<p><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2001-grad-entrance-fig-03.svg" alt="图 3" loading="lazy" /></span><br />
图 3</p>
</div>
<p>试求：（本题共 20 分）</p>
<dl class="exam-list">
<dt><span>1）</span></dt>
<dd>
<p>该系统的频率响应 <span class="tex-math">H(\omega)</span>，概画出其幅频特性 <span class="tex-math">|H(\omega)|</span> 和相频特性 <span class="tex-math">\varphi(\omega)</span>，请注意在图 3 中，<span class="tex-math">0&lt;\alpha&lt;1</span>。并写出系统的输入输出信号变换关系。（10 分）</p>
</dd>
<dt><span>2）</span></dt>
<dd>
<p>若输入 <span class="tex-math">x(t)</span> 是带限于 <span class="tex-math">\omega_M</span> 的带限信号，现以不产生混叠的最大抽样间隔 <span class="tex-math">T_{s\max}</span>，对系统的输出信号 <span class="tex-math">y(t)</span> 进行抽样，获得样本序列 <span class="tex-math">y[n]=y(nT_{s\max})</span>，试问 <span class="tex-math">y[n]</span> 通过什么离散时间滤波器，能获得 <span class="tex-math">x(t)</span> 以同样间隔抽样得到的样本序列 <span class="tex-math">x[n]=x(nT_{s\max})</span>？试求出这个离散时间滤波器的差分方程表示，并画出用三种离散时间基本单元构成的滤波器实现结构（10 分）</p>
</dd>
</dl>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>若你要用 <span class="tex-math">N</span> 点的 FFT 程序计算一个 <span class="tex-math">2N</span> 点的实序列 <span class="tex-math">x[n]</span>，<span class="tex-math">n=0,1,2\cdots2N-1</span>，的 DFT，一种可行的办法是把 <span class="tex-math">x[n]</span> 构成一个 <span class="tex-math">N</span> 点的复序列 <span class="tex-math">y[n]</span>，即 <span class="tex-math tex-display">y[n]=a[n]+\mathrm{j}b[n],\quad n=0,1,2\cdots N-1</span> 其中，<span class="tex-math">a[n]</span> 是 <span class="tex-math">x[n]</span> 的偶数点序列（即 <span class="tex-math">a[n]=x[2n]</span>，<span class="tex-math">n=0,1,2\cdots N-1</span>），<span class="tex-math">b[n]</span> 是 <span class="tex-math">x[n]</span> 的奇数点序列（即 <span class="tex-math">b[n]=x[2n+1]</span>，<span class="tex-math">n=0,1,2\cdots N-1</span>）。试写出用 <span class="tex-math">y[n]</span> 的 <span class="tex-math">N</span> 点 DFT 系数 <span class="tex-math">Y(k)</span> 计算 <span class="tex-math">x[n]</span> 的 <span class="tex-math">2N</span> 点 DFT 系数 <span class="tex-math">X(k)</span> 的表达式。（12 分）</p>
</dd>
</dl>
<p>说明：请看清题意和题中要求，特别是要求画图的必须概画出波形或函数图形，并注明座标尺度。</p>
</div>
