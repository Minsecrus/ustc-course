---
title: "2023 年春季学期信号与系统期中试卷"
---

# 2023 年春季学期信号与系统期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/cs/signals-and-systems/2023-spring-midterm-answers) / [试题+答案](/cs/signals-and-systems/2023-spring-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2023-spring-midterm.pdf) · [⬇️ 下载 PDF（70 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2023-spring-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2023-spring-midterm/2023-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2023-spring-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<div class="center">
<p>2021 级 6 系《信号与系统》期中考试试题.18</p>
</div>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>对下图所示连续时间函数 <span class="tex-math">x(t)</span> 和离散时间序列 <span class="tex-math">x[n]</span>，分别试求：<strong>（共 16 分）</strong></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>概写出 <span class="tex-math">x(t)</span> 和 <span class="tex-math">x[n]</span> 的闭合解析表达式；（4 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>分别求 <span class="tex-math">\dfrac{\mathrm d}{\mathrm dt}x(t)</span>、<span class="tex-math">\displaystyle\int_{-\infty}^{t}x(\tau)\,\mathrm d\tau</span>，写出闭合解析表达式并画出波形。（8 分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>画出 <span class="tex-math">\displaystyle\sum_{k=-\infty}^{n}x[k]</span> 和 <span class="tex-math">\Delta x[n]</span> 的序列波形。（4 分）</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2023-spring-midterm-fig-01.svg" alt="图 1" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2023-spring-midterm-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>对于下列输入输出关系描述的每个系统，其中 <span class="tex-math">x(t)</span> 或 <span class="tex-math">x[n]</span> 表示输入，<span class="tex-math">y(t)</span> 或 <span class="tex-math">y[n]</span> 表示输出，试分别判断如下的每一个性质：<strong>（10 分）</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">y(t)=[x(t)+x(t-10)]u(t)</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">y[n]=\displaystyle\sum_{k=-\infty}^{n}(1/2)^{n-k}x[k]</span></p>
</dd>
</dl>
<p>a) 记忆性b) 因果性c) 稳定性d) 线性e) 时不变性</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>试求下列小题：<strong>（每小题 10 分，共 20 分）</strong></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>已知周期信号 <span class="tex-math">x(t)</span> 的图形如下，请问该信号是能量信号还是功率信号，如果是能量信号，求出信号的能量，如果是功率信号，求出其功率。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2023-spring-midterm-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
<p>图 3.1</p>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>对于下表所示的离散时间序列 <span class="tex-math">x_1[n]</span> 和 <span class="tex-math">x_2[n]</span>，试求它们的互相关函数 <span class="tex-math">R_{x_1x_2}[n]</span>。</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">n</span></th>
<th style="text-align: center;"><span class="tex-math">&lt;-1</span></th>
<th style="text-align: center;"><span class="tex-math">-1</span></th>
<th style="text-align: center;"><span class="tex-math">0</span></th>
<th style="text-align: center;"><span class="tex-math">1</span></th>
<th style="text-align: center;"><span class="tex-math">2</span></th>
<th style="text-align: center;"><span class="tex-math">&gt;2</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">x_1[n]</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"><span class="tex-math">3</span></td>
<td style="text-align: center;"><span class="tex-math">-1</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"><span class="tex-math">1</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
</tr>
</tbody>
</table>
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">n</span></th>
<th style="text-align: center;"><span class="tex-math">&lt;0</span></th>
<th style="text-align: center;"><span class="tex-math">0</span></th>
<th style="text-align: center;"><span class="tex-math">1</span></th>
<th style="text-align: center;"><span class="tex-math">2</span></th>
<th style="text-align: center;"><span class="tex-math">3</span></th>
<th style="text-align: center;"><span class="tex-math">4</span></th>
<th style="text-align: center;"><span class="tex-math">&gt;4</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">x_2[n]</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"><span class="tex-math">1</span></td>
<td style="text-align: center;"><span class="tex-math">-1</span></td>
<td style="text-align: center;"><span class="tex-math">1</span></td>
<td style="text-align: center;"><span class="tex-math">1</span></td>
<td style="text-align: center;"><span class="tex-math">1</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
</tr>
</tbody>
</table>
</div>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>某连续时间 LTI 系统单位冲激响应 <span class="tex-math">h(t)</span> 和输入 <span class="tex-math">\tilde x(t)</span> 如下图所示，试求其输出 <span class="tex-math">y(t)</span>，并概画出它的波形。<strong>（12 分）</strong></p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2023-spring-midterm-fig-04.svg" alt="图 4" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2023-spring-midterm-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>若已知一个离散时间因果稳定 LTI 系统的单位冲激响应为 <span class="tex-math">h[n]=\sum_{k=0}^{N}h_k\delta[n-k]</span>，<span class="tex-math">0\leqslant N&lt;\infty</span>，且它的逆系统也是因果稳定的 LTI 系统，其单位冲激响应可表示成 <span class="tex-math">h_{\mathrm I}[n]=\sum_{k=0}^{N}g_k\delta[n-k]</span>，试确定 <span class="tex-math">g_k</span> 满足的代数方程，并找出计算它的递推算法。<strong>（12 分）</strong></p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>由如下方程和非零起始条件表征的离散时间因果系统：<strong>（15 分）</strong> <span class="tex-math tex-display">\begin{cases}
y[n]-(3/2)y[n-1]+(1/2)y[n-2]=x[n]+\displaystyle\sum_{k=-\infty}^{n}x[k]\\[2pt]
y[-1]=1,\quad y[-2]=0.25,\quad y[n]=0,\ n&lt;-2
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>试用差分方程的<strong>递推算法</strong>，计算该系统在输入 <span class="tex-math">x[n]=u[n]</span> 时的零输入响应 <span class="tex-math">y_{zi}[n]</span> 和零状态响应 <span class="tex-math">y_{zs}[n]</span>，至少分别计算出前 4 个序列值。<strong>（10 分）</strong></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>对于用同样方程表示的离散时间因果 LTI 系统，试用<strong>最少数目</strong>的三种离散时间基本单元（离散时间数乘器、相加器和单位延时）实现该系统的直接实现结构。<strong>（5 分）</strong></p>
</dd>
</dl>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>由如下微分方程和起始条件表征的连续时间因果系统，试分别求：<strong>（15 分）</strong> <span class="tex-math tex-display">y''(t)+3y'(t)+2y(t)=x(t);\qquad y(0_-)=3,\quad y'(0_-)=4</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">x(t)=4\mathrm e^{-3t}u(t)</span> 时的系统输出 <span class="tex-math">y(t)</span>，<span class="tex-math">t\geqslant0</span>。并指出其零输入响应和零状态响应。（10 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>对于用同样方程表示的连续时间因果 LTI 系统，试用<strong>最少数目</strong>的三种连续时间基本单元（连续时间数乘器、相加器和积分器）实现该系统的直接实现结构。（5 分）</p>
</dd>
</dl>
</dd>
</dl>
</div>
