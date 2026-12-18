---
title: "2022 年春季学期信号与系统期中试卷"
---

# 2022 年春季学期信号与系统期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/cs/signals-and-systems/2022-spring-midterm-answers) / [试题+答案](/cs/signals-and-systems/2022-spring-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2022-spring-midterm.pdf) · [⬇️ 下载 PDF（74 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2022-spring-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2022-spring-midterm/2022-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2022-spring-midterm.pdf) · [🗂️ 原合集](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-midterm-answers.md)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>对下列连续或离散时间 LTI 系统的 <span class="tex-math">h(t)</span> 或 <span class="tex-math">h[n]</span> 和 <span class="tex-math">x(t)</span> 或 <span class="tex-math">x[n]</span>，分别试求：<strong>（共 20 分）</strong></p>
<dl class="exam-list">
<dt><span>a)</span></dt>
<dd>
<p><span class="tex-math">h(t)=[\sin\pi t]u(t-1)</span>，<span class="tex-math">x(t)=u(t)-u(t-2)</span></p>
</dd>
<dt><span>b)</span></dt>
<dd>
<p><span class="tex-math">h[n]=\delta[n]+a^nu[n-1]</span>，<span class="tex-math">x[n]=u[n+2]-u[n-3]</span></p>
</dd>
</dl>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>概画出 <span class="tex-math">h(t)</span> 或 <span class="tex-math">h[n]</span> 和 <span class="tex-math">x(t)</span> 或 <span class="tex-math">x[n]</span> 的波形或序列图形；（8 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>该连续或离散时间系统的输出 <span class="tex-math">y(t)</span> 或 <span class="tex-math">y[n]</span>，并概画出它们的波形或序列图形；（8 分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>写出该连续或离散时间 LTI 系统的单位阶跃响应 <span class="tex-math">s(t)</span> 或 <span class="tex-math">s[n]</span>。（4 分）</p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>对下列连续或离散时间系统，写出关系并判断性质。<strong>（共 20 分）</strong></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>由图 2.1 和图 2.2 所示的连续和离散时间系统，试写出它们的输入输出信号变换关系（8 分）</p>
<p>（右图离散时间系统中基本单元分别为以 2 为单位的抽取及内插零）</p>
<div class="center">
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2022-spring-midterm-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
<p>图 2.1</p>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2022-spring-midterm-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
<p>图 2.2</p>
</div>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>在 1. 小题的基础上判断系统的四个性质，即<strong>a)线性，b)时不变性，c)因果性，d)稳定性 e)记忆性 f)可逆性</strong>。不要求严格证明，但需说明作出判断的主要理由。<strong>（12 分）</strong></p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>试求下列小题： <strong>（每小题 10 分，共 20 分）</strong></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>已知周期信号 <span class="tex-math">\tilde{x}(t)</span> 的图形如下，请问该信号是能量信号还是功率信号，如果是能量信号，求出信号的能量，如果是功率信号，求出其功率。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2022-spring-midterm-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
<p>图 3.1</p>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>对于下图所示的连续时间信号 <span class="tex-math">x_1(t)</span> 和 <span class="tex-math">x_2(t)</span>，试求它们的互相关函数 <span class="tex-math">R_{x_1x_2}(t)</span>，并概画出其波形。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2022-spring-midterm-fig-04.svg" alt="图 4" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2022-spring-midterm-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>某连续时间 LTI 系统单位冲激响应 <span class="tex-math">h(t)</span> 和输入 <span class="tex-math">x(t)</span> 如下图所示，<span class="tex-math">x(t)</span> 中的每一段曲线均为<strong>半个周期的余弦曲线，且</strong> <span class="tex-math">x(t)=0;\ t&lt;0</span>。试求其输出 <span class="tex-math">y(t)</span>，并概画出它的波形。（10 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2022-spring-midterm-fig-06.svg" alt="图 6" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2022-spring-midterm-fig-07.svg" alt="图 7" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>由如下方程和非零起始条件表征的离散时间<strong>因果</strong>系统：<strong>（15 分）</strong> <span class="tex-math tex-display">\begin{cases}
y[n]-1.5y[n-1]+0.5y[n-2]=x[n]+\displaystyle\sum_{k=1}^{\infty}x[n-k]\\[2ex]
y[-1]=3,\quad y[-2]=1
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>试用差分方程的<strong>递推算法</strong>，计算该系统在输入 <span class="tex-math">x[n]=\delta[n]</span> 时的零输入响应 <span class="tex-math">y_{zi}[n]</span> 和零状态响应 <span class="tex-math">y_{zs}[n]</span>，至少分别计算出前 4 个序列值。（10 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>对于用同样方程表示的离散时间<strong>因果 LTI 系统</strong>，试用<strong>最少数目的</strong>三种离散时间基本单元（离散时间数乘器、相加器和单位延时）实现该系统的直接实现结构。（5 分）</p>
</dd>
</dl>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>由如下微分方程和起始条件表征的连续时间因果系统，试分别求：<strong>（15 分）</strong> <span class="tex-math tex-display">y''(t)+2y'(t)+y(t)=x'(t)\ ;\qquad y(0_-)=1\ ,\quad y'(0_-)=2</span></p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p><span class="tex-math">x(t)=\mathrm{e}^{-3t}u(t)</span> 时的系统输出 <span class="tex-math">y(t)</span>，<span class="tex-math">t\geq 0</span>。并指出其零输入响应和零状态响应。（10 分）</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>对于用同样方程表示的连续时间<strong>因果 LTI 系统</strong>，试用<strong>最少数目的</strong>三种连续时间基本单元（连续时间数乘器、相加器和积分器）实现该系统的直接实现结构。（5 分）</p>
</dd>
</dl>
</dd>
</dl>
</div>
