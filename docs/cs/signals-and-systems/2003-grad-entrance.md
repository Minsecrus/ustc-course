---
title: "2003 年硕士研究生入学考试信号与系统试卷"
---

# 2003 年硕士研究生入学考试信号与系统试卷

<div class="exam-links">

阅读：**试题** / [答案](/cs/signals-and-systems/2003-grad-entrance-answers) / [试题+答案](/cs/signals-and-systems/2003-grad-entrance-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2003-grad-entrance.pdf) · [⬇️ 下载 PDF（96 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2003-grad-entrance.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2003-grad-entrance/2003-grad-entrance.tex) · [🗂️ 原合集（第 19-29 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-grad-entrance-collection-1997-2006.pdf)

</div>

## 一、试求下列 5 个小题（每小题 15 分，共 75 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>已知差分方程 <span class="tex-math">y[n]-0.5y[n-1]-0.5y[n-2]=x[n]-x[n-3]</span> 和非零起始条件 <span class="tex-math">y[-1]=2</span>，<span class="tex-math">y[-2]=-2</span> 表示的起始不松弛的离散时间因果系统，试用<strong>递推算法</strong>分别计算出在 <span class="tex-math">\delta[n]</span> 输入时，系统的输出 <span class="tex-math">y[n]</span> 中的零输入响应 <span class="tex-math">y_{zi}[n]</span>，<span class="tex-math">n\ge 0</span>，和零状态响应 <span class="tex-math">y_{zs}[n]</span>。<strong>（至少需分别递推计算出 <span class="tex-math">\bm{y_{zi}[n]}</span> 和 <span class="tex-math">\bm{y_{zs}[n]}</span> 的头 4 个序列值）</strong>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知连续时间 LTI 系统的单位冲激响应 <span class="tex-math">h(t)=\begin{cases}\bigl|\sin(\pi t/T)\bigr|, &amp; |t|\le T\\ 0, &amp; |t|&gt;T\end{cases}</span>，概画出它的波形，求出系统频率响应 <span class="tex-math">H(\omega)</span>，<strong>概画出它的幅频响应 <span class="tex-math">\bm{|H(\omega)|}</span> 和相频响应 <span class="tex-math">\bm{\varphi(\omega)}</span></strong>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>某数字滤波器的方框图如下图<strong>左图</strong>所示，试求它的系统函数 <span class="tex-math">H(z)</span> 及其收敛域，写出系统零、极点，并回答它是 <strong>IIR</strong>、还是 <strong>FIR</strong> 滤波器？进一步，求出它对下图<strong>右图所示的周期输入信号</strong> <span class="tex-math">\tilde{x}[n]</span> 的响应或输出 <span class="tex-math">y[n]</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2003-grad-entrance-fig-01.svg" alt="图 1" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2003-grad-entrance-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>试求下图所示序列 <span class="tex-math">x[n]</span> 的 <strong>Z</strong> 变换 <span class="tex-math">X(z)</span>，并概画出 <span class="tex-math">X(z)</span> 的零、极点分布和收敛域。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2003-grad-entrance-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>可以运用<strong>一个</strong> <span class="tex-math">N</span> 点 <strong>FFT</strong> 程序同时计算两个 <span class="tex-math">N</span> 点的<strong>不同实序列</strong> <span class="tex-math">x_1[n]</span> 和 <span class="tex-math">x_2[n]</span> 的 <strong>DFT</strong> <span class="tex-math">X_1(k)</span> 和 <span class="tex-math">X_2(k)</span>，试简述这一<strong>计算方法和计算框图</strong>，并推导相应的运算公式。</p>
</dd>
</dl>
</div>

## 二、（共 20 分）

<div class="exam-body" v-pre>
<p>某个稳定的连续时间 LTI 系统的系统函数为 <span class="tex-math">H(s)=\dfrac{3s-0.5}{(s^2+0.5s-1.5)\mathrm{e}^{2s}}</span>，</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>试确定其收敛域和零、极点分布，并求出该系统的单位冲激响应 <span class="tex-math">h(t)</span>；（10 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>该系统<strong>因果（或能实现）</strong>吗？若不能实现，请设计一个与它的幅度频率特性完全相同的连续时间因果稳定滤波器，画出其用连续时间相加器、数乘器和积分器的并联实现结构的方框图或信号流图，并写出其微分方程表示。（10 分）</p>
</dd>
</dl>
</div>

## 三、试求下列两小题（共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>某连续时间系统的输入输出信号变换关系为 <span class="tex-math">y(t)=\displaystyle\int_0^1x(t-\tau)\,\mathrm{d}\tau</span>，试确定该系统是否线性？是否时不变？是否因果？是否稳定？若是线性时不变系统，试求出它的单位冲激响应 <span class="tex-math">h(t)</span>，并概画出 <span class="tex-math">h(t)</span> 的波形。（9 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>现已知该系统的输入为 <span class="tex-math">x(t)=\displaystyle\sum_{n=0}^{\infty}(-1)^nx_0(t-2n)</span>，其中 <span class="tex-math">x_0(t)=\begin{cases}\sin\pi t, &amp; 0\le t\le 1\\ 0, &amp; t&lt;0,\ t&gt;1\end{cases}</span>，试用<strong>时域卷积的方法</strong>求出系统的输出 <span class="tex-math">y(t)</span>，并概画出 <span class="tex-math">x(t)</span> 和 <span class="tex-math">y(t)</span> 的波形。（11 分）</p>
</dd>
</dl>
</div>

## 四、（共 35 分）

<div class="exam-body" v-pre>
<p>两个连续时间<strong>实能量受限</strong>信号 <span class="tex-math">x_1(t)</span> 和 <span class="tex-math">x_2(t)</span>，已知 <span class="tex-math">x_1(t)</span> 的最高频率分量为 2000 Hz，<span class="tex-math">x_2(t)</span> 的最高频率分量为 1000 Hz。对于如下 <span class="tex-math">y_i(t)</span>，<span class="tex-math">i=1,2,3,4</span>，试求：</p>
<p>a)  <span class="tex-math">y_1(t)=x_1(t)x_2(t)</span>b)  <span class="tex-math">y_2(t)=x_1(t)+x_2(t)\cos(6000\pi t)</span></p>
<p>c)  <span class="tex-math">y_3(t)=R_{x_1x_2}(t)</span>，即 <span class="tex-math">y_3(t)</span> 是 <span class="tex-math">x_1(t)</span> 和 <span class="tex-math">x_2(t)</span> 的互相关函数</p>
<p>d)  <span class="tex-math">y_4(t)=[x_1(t)*h_0(t)]\cos(8000\pi t)+x_2(t)\sin(8000\pi t)</span>，其中 <span class="tex-math">h(t)=\begin{cases}4000, &amp; |t|&lt;0.125\,\mathrm{ms}\\ 0, &amp; |t|&gt;0.125\,\mathrm{ms}\end{cases}</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>若 <span class="tex-math">y_i(t)</span>，<span class="tex-math">i=1,2,3,4</span>，分别用周期冲激串抽样，试确定为确保它们不产生混叠（即临界抽样），各自的<strong>最大抽样间隔</strong> <span class="tex-math">T_{i\max}</span>，<span class="tex-math">i=1,2,3,4</span>，是多少 ms。（18 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>若对 <span class="tex-math">y_i(t)</span>，<span class="tex-math">i=1,2,3</span>，分别用上述各自求得的 <span class="tex-math">T_{i\max}</span> 进行周期冲激串抽样，得到各自的已抽样信号 <span class="tex-math">y_{1\mathrm{P}}(t)</span>、<span class="tex-math">y_{2\mathrm{P}}(t)</span> 和 <span class="tex-math">y_{3\mathrm{P}}(t)</span>。试问：你能从 <span class="tex-math">y_{i\mathrm{P}}(t)</span>，<span class="tex-math">i=1,2,3</span> 中，分别<strong>同时无失真地恢复出</strong> <span class="tex-math">x_1(t)</span> 和 <span class="tex-math">x_2(t)</span> 吗？对于能无失真恢复的 <span class="tex-math">y_{i\mathrm{P}}(t)</span>，试画出由它们分别恢复出 <span class="tex-math">x_1(t)</span> 和 <span class="tex-math">x_2(t)</span> 的<strong>无失真变种</strong>的系统框图。（9 分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>若对 <span class="tex-math">y_4(t)</span> 用 1. 小题确定的 <span class="tex-math">T_{4\max}</span> 进行周期冲激串抽样，得到的已抽样信号 <span class="tex-math">y_{4\mathrm{P}}(t)</span> 会出现什么情况？试从<strong>时域</strong>（即 <span class="tex-math">y_{4\mathrm{P}}(t)</span> 的波形或表达式），或者从<strong>频域</strong>（即 <span class="tex-math">y_{4\mathrm{P}}(t)</span> 的频谱 <span class="tex-math">Y_{4\mathrm{P}}(\omega)</span>），说明其原因。为避免出现这样的问题（即为了在对 <span class="tex-math">y_4(t)</span> 抽样的同时，必须在其已抽样信号中<strong>同时无失真地保存</strong> <span class="tex-math">x_1(t)</span> 和 <span class="tex-math">x_2(t)</span> 的信息），请说明你可用什么方法来避免这一问题。（8 分）</p>
</dd>
</dl>
</div>
