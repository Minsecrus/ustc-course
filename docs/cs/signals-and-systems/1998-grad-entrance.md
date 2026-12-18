---
title: "1998 年硕士研究生入学考试信号与系统试卷"
---

# 1998 年硕士研究生入学考试信号与系统试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/1998-grad-entrance.pdf) · [⬇️ 下载 PDF（63 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/1998-grad-entrance.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/1998-grad-entrance/1998-grad-entrance.tex) · [🗂️ 原合集（第 4-6 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-grad-entrance-collection-1997-2006.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>试求下列各小题：（每小题 8 分）</p>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p><span class="tex-math">x(t)=\dfrac{t}{t^{2}+1}</span> 的频谱 <span class="tex-math">X(\omega)</span>，并概画出 <span class="tex-math">X(\omega)</span> 的图形；</p>
</dd>
<dt><span>2、</span></dt>
<dd>
<p><span class="tex-math">X(s)=\dfrac{-se^{-s}}{s^{2}+4s+5}</span>，<span class="tex-math">R_e\{s\}&gt;-2</span>，试求其反拉氏变换 <span class="tex-math">x(t)</span>；</p>
</dd>
<dt><span>3、</span></dt>
<dd>
<p><span class="tex-math">h[n]=\sum\limits_{k=0}^{M}\dfrac{M!}{(M-K)!\,K!}\delta[n-k]</span>，<span class="tex-math">M</span> 为偶数，试求频率响应 <span class="tex-math">\tilde{H}(\Omega)</span>，并概画出 <span class="tex-math">M=4</span> 时的 <span class="tex-math">\tilde{H}(\Omega)</span> 图形；</p>
</dd>
<dt><span>4、</span></dt>
<dd>
<p><span class="tex-math">\overline{X}(z)=\dfrac{1}{z-1-z^{-N+1}+z^{-N}}</span>，<span class="tex-math">|z|&gt;1</span>；试求反 Z 变换 <span class="tex-math">x[n]</span>。</p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>由如下差分方程描述的离散时间因果系统 <span class="tex-math tex-display">y[n]-\frac{1}{3}y[n-1]=x[n]-\left(\frac{1}{2}\right)^{n}\sum_{k=-\infty}^{n-1}x[k]\left(\frac{1}{2}\right)^{-k}</span> 已知 <span class="tex-math">y=[-1]=-3</span>（原文如此），试求当输入 <span class="tex-math">x[n]=u[n]</span> 时系统的输出 <span class="tex-math">y[n]</span>，并写出其中的零输入响应和零状态响应分量。（12 分）</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>下图所示的连续时间 LTI 系统</p>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/1998-grad-entrance-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/1998-grad-entrance-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/1998-grad-entrance-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
<p>已知：<span class="tex-math">h_1(t)=\dfrac{\sin t}{\pi t}</span>，<span class="tex-math">H_2(\omega)=\begin{cases}e^{-j\omega}, &amp; |\omega|\le 1\\ 0, &amp; |\omega|&gt;1\end{cases}</span>，<span class="tex-math">H_3(s)=\dfrac{1}{s}</span>；系统 4 为一个因果 LTI 系统，其零、极点图如右上图所示，且其直流增益等于 1。</p>
<p>试求：</p>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>当 <span class="tex-math">x(t)=\sum\limits_{n=-\infty}^{\infty}x_0(t-4n)</span>，<span class="tex-math">x_0(t)</span> 的波形如右下图所示，试求输出 <span class="tex-math">y(t)</span>；（6 分）</p>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>该 LTI 系统的单位冲激响应 <span class="tex-math">h(t)</span>。（10 分）</p>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>如下图所示的连续时间 LTI 系统，试求或写、画出该系统的：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/1998-grad-entrance-fig-04.svg" alt="图 4" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/1998-grad-entrance-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>系统函数 <span class="tex-math">H(s)</span> 和收敛域；</p>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>频率响应 <span class="tex-math">H(\omega)</span>，并概画出 <span class="tex-math">|H(\omega)|</span>；</p>
</dd>
<dt><span>3、</span></dt>
<dd>
<p>单位冲激响应 <span class="tex-math">h(t)</span>，并概画出其波形；</p>
</dd>
<dt><span>4、</span></dt>
<dd>
<p>微分方程表示；</p>
</dd>
<dt><span>5、</span></dt>
<dd>
<p>用相加器、数乘器、积分器和连续时间延时系统实现它的方框图。</p>
</dd>
</dl>
<p>（每小题 4 分，共 20 分）</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>如下图所示的离散时间系统，其中：系统 1 为差分方程 <span class="tex-math">v[n]-\dfrac{1}{2}v[n-1]=x[n]</span> 表示的因果 LTI 系统；图中符号“<span class="tex-math">\rightarrow</span>D<span class="tex-math">\rightarrow</span>”为单位延时， 为 2:1 抽取，即 <span class="tex-math">y[n]=x[2n]</span>，而 为 2:1 内插零，即 <span class="tex-math tex-display">y(n)=x_{(2)}[n]=\begin{cases}x\left[\dfrac{n}{2}\right], &amp; n \text{ 为偶数}\\[2mm] 0, &amp; n \text{ 为奇数}\end{cases}</span></p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/1998-grad-entrance-fig-06.svg" alt="图 6" loading="lazy" /></span></div>
</div>
<p>试求：</p>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>该系统的差分方程表示（8 分）</p>
<p>提示：先考虑从 <span class="tex-math">v[n]\rightarrow y[n]</span> 的系统可等价为一个因果 LTI 系统</p>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>该系统的系统函数 <span class="tex-math">H(z)</span>，并概画出零、极点和收敛域图形（3 分）</p>
</dd>
<dt><span>3、</span></dt>
<dd>
<p>该系统的频率响应 <span class="tex-math">\tilde{H}(\Omega)</span>，并概画出其幅频响应 <span class="tex-math">|\tilde{H}(\Omega)|</span>（3 分）</p>
</dd>
<dt><span>4、</span></dt>
<dd>
<p>该系统的单位冲激响应 <span class="tex-math">h[n]</span>（3 分）</p>
</dd>
<dt><span>5、</span></dt>
<dd>
<p>用离散时间三种基本单元实现的方框图，要求最经济的实现。（3 分）</p>
</dd>
</dl>
</dd>
</dl>
</div>
