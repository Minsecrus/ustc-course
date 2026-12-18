---
title: "2023 年春季学期信号与系统期中试卷及参考解答"
---

# 2023 年春季学期信号与系统期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/cs/signals-and-systems/2023-spring-midterm) / [答案](/cs/signals-and-systems/2023-spring-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2023-spring-midterm-with-answers.pdf) · [⬇️ 下载 PDF（96 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2023-spring-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2023-spring-midterm/2023-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2023-spring-midterm.pdf)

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
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2023-spring-midterm-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2023-spring-midterm-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> 1. <span class="tex-math">x(t)=u(t+1)-u(t)+2u(t)-2u(t-1)+u(t-1)-u(t-2)=u(t+1)+u(t)-u(t-1)-u(t-2)</span>；</p>
<p><span class="tex-math">x[n]=u[n+2]+u[n+1]+u[n]-u[n-3]-u[n-4]-u[n-5]</span>。</p>
<p>2. <span class="tex-math">\dfrac{\mathrm d}{\mathrm dt}x(t)=\delta(t+1)+\delta(t)-\delta(t-1)-\delta(t-2)</span>； <span class="tex-math tex-display">\begin{aligned}
\int_{-\infty}^{t}x(\tau)\,\mathrm d\tau&amp;=x(t)*u(t)=u(t)*u(t)*[\delta(t+1)+\delta(t)-\delta(t-1)-\delta(t-2)]\\
&amp;=tu(t)*[\delta(t+1)+\delta(t)-\delta(t-1)-\delta(t-2)]\\
&amp;=(t+1)u(t+1)+tu(t)-(t-1)u(t-1)-(t-2)u(t-2).
\end{aligned}</span></p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2023-spring-midterm-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2023-spring-midterm-with-answers-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
<p>3. <span class="tex-math">\sum_{k=-\infty}^{n}x[k]</span>：<span class="tex-math">n=-2,-1,0,1,2,3</span> 时依次为 <span class="tex-math">1,3,6,9,12,14</span>，<span class="tex-math">n\geqslant 4</span> 时恒为 <span class="tex-math">15</span>，<span class="tex-math">n&lt;-2</span> 时为 <span class="tex-math">0</span>；</p>
<p><span class="tex-math">\Delta x[n]=x[n]-x[n-1]</span>：<span class="tex-math">n=-2,-1,0</span> 时为 <span class="tex-math">1</span>，<span class="tex-math">n=3,4,5</span> 时为 <span class="tex-math">-1</span>，其余为 <span class="tex-math">0</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2023-spring-midterm-with-answers-fig-05.svg" alt="图 5" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2023-spring-midterm-with-answers-fig-06.svg" alt="图 6" loading="lazy" /></span></div>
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
<p><strong>【解答】</strong> （<span class="tex-math">\checkmark</span> 表示具有该性质，<span class="tex-math">\times</span> 表示不具有；“记忆性 <span class="tex-math">\checkmark</span>”即为记忆系统。）</p>
<p>(1) 记忆性 <span class="tex-math">\checkmark</span>，因果性 <span class="tex-math">\checkmark</span>，稳定性 <span class="tex-math">\checkmark</span>，线性 <span class="tex-math">\checkmark</span>，时不变性 <span class="tex-math">\times</span>。</p>
<p>(2) 记忆性 <span class="tex-math">\checkmark</span>，因果性 <span class="tex-math">\checkmark</span>，稳定性 <span class="tex-math">\checkmark</span>，线性 <span class="tex-math">\checkmark</span>，时不变性 <span class="tex-math">\checkmark</span>。</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>试求下列小题：<strong>（每小题 10 分，共 20 分）</strong></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>已知周期信号 <span class="tex-math">x(t)</span> 的图形如下，请问该信号是能量信号还是功率信号，如果是能量信号，求出信号的能量，如果是功率信号，求出其功率。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2023-spring-midterm-with-answers-fig-07.svg" alt="图 7" loading="lazy" /></span></div>
<p>图 3.1</p>
</div>
<p><strong>【解答】</strong> 功率信号。由于信号具有对称性，只需取半个周期区间计算： <span class="tex-math tex-display">P=\frac{1}{0.5-(-0.5)}\int_{-0.5}^{0.5}(2t)^2\,\mathrm dt=\frac13 .</span></p>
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
<p><strong>【解答】</strong> 记 <span class="tex-math">x_3[n]=x_2^*[-n]</span>，则 <span class="tex-math">R_{x_1x_2}[n]=x_1[n]*x_2^*[-n]=x_1[n]*x_3[n]</span>，其中 <span class="tex-math">x_3[n]</span> 在 <span class="tex-math">n=-4,-3,-2,-1,0</span> 处依次为 <span class="tex-math">1,1,1,-1,1</span>。作卷积得</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">n</span></th>
<th style="text-align: center;"><span class="tex-math">-5</span></th>
<th style="text-align: center;"><span class="tex-math">-4</span></th>
<th style="text-align: center;"><span class="tex-math">-3</span></th>
<th style="text-align: center;"><span class="tex-math">-2</span></th>
<th style="text-align: center;"><span class="tex-math">-1</span></th>
<th style="text-align: center;"><span class="tex-math">0</span></th>
<th style="text-align: center;"><span class="tex-math">1</span></th>
<th style="text-align: center;"><span class="tex-math">2</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">R_{x_1x_2}[n]</span></td>
<td style="text-align: center;"><span class="tex-math">3</span></td>
<td style="text-align: center;"><span class="tex-math">2</span></td>
<td style="text-align: center;"><span class="tex-math">2</span></td>
<td style="text-align: center;"><span class="tex-math">-3</span></td>
<td style="text-align: center;"><span class="tex-math">5</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"><span class="tex-math">-1</span></td>
<td style="text-align: center;"><span class="tex-math">1</span></td>
</tr>
</tbody>
</table>
</div>
<p><span class="tex-math">n</span> 为其他值时 <span class="tex-math">R_{x_1x_2}[n]=0</span>。</p>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>某连续时间 LTI 系统单位冲激响应 <span class="tex-math">h(t)</span> 和输入 <span class="tex-math">\tilde x(t)</span> 如下图所示，试求其输出 <span class="tex-math">y(t)</span>，并概画出它的波形。<strong>（12 分）</strong></p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2023-spring-midterm-with-answers-fig-08.svg" alt="图 8" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2023-spring-midterm-with-answers-fig-09.svg" alt="图 9" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> <span class="tex-math">h'(t)=\dfrac1T[u(t)-u(t-T)]-\dfrac1T[u(t-T)-u(t-2T)]</span>， <span class="tex-math">h''(t)=\dfrac1T\delta(t)-\dfrac2T\delta(t-T)+\dfrac1T\delta(t-2T)</span>。</p>
<p>由于 <span class="tex-math">\tilde x(t)</span> 以 <span class="tex-math">T</span> 为周期， <span class="tex-math tex-display">\tilde x(t)*h''(t)=\frac1T\bigl[\tilde x(t)-2\tilde x(t-T)+\tilde x(t-2T)\bigr]=0
\ \Rightarrow\ \tilde x(t)*h'(t)\equiv\text{const}.</span> 又 <span class="tex-math">\tilde x(t)*h'(t)\big|_{t=0}=\int_{-\infty}^{\infty}\tilde x(\tau)h'(-\tau)\,\mathrm d\tau=0</span>（<span class="tex-math">h'(-\tau)</span> 在 <span class="tex-math">(-T,0)</span> 与 <span class="tex-math">(-2T,-T)</span> 上分别为常数，<span class="tex-math">\tilde x</span> 在一个周期上积分为零），故 <span class="tex-math">\tilde x(t)*h'(t)\equiv 0</span>，从而 <span class="tex-math">\tilde x(t)*h(t)\equiv\text{const}</span>。</p>
<p>再由 <span class="tex-math">\tilde x(t)*h(t)\big|_{t=0}=\int_{-\infty}^{\infty}\tilde x(\tau)h(-\tau)\,\mathrm d\tau=0</span>（对照 <span class="tex-math">\tilde x(\tau)</span> 与 <span class="tex-math">h(-\tau)</span> 的图形可直接看出），得 <span class="tex-math tex-display">y(t)=\tilde x(t)*h(t)\equiv 0,</span> 其波形为与 <span class="tex-math">t</span> 轴重合的直线。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>若已知一个离散时间因果稳定 LTI 系统的单位冲激响应为 <span class="tex-math">h[n]=\sum_{k=0}^{N}h_k\delta[n-k]</span>，<span class="tex-math">0\leqslant N&lt;\infty</span>，且它的逆系统也是因果稳定的 LTI 系统，其单位冲激响应可表示成 <span class="tex-math">h_{\mathrm I}[n]=\sum_{k=0}^{N}g_k\delta[n-k]</span>，试确定 <span class="tex-math">g_k</span> 满足的代数方程，并找出计算它的递推算法。<strong>（12 分）</strong></p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">h[n]*h_{\mathrm I}[n]=\delta[n]=\sum_{k=-\infty}^{+\infty}h[k]h_{\mathrm I}[n-k]=\sum_{k=-\infty}^{+\infty}h_kg_{n-k}=\Bigl(\sum_{k=0}^{n}h_kg_{n-k}\Bigr)u[n].</span> 即 <span class="tex-math">g_k</span> 满足的方程为 <span class="tex-math tex-display">\sum_{k=0}^{n}g_kh_{n-k}=\begin{cases}1,&amp;n=0,\\0,&amp;n&gt;0.\end{cases}</span> <span class="tex-math">n=0</span> 时，<span class="tex-math">\delta[0]=1=h_0g_0\Rightarrow g_0=\dfrac{1}{h_0}</span>； ①</p>
<p><span class="tex-math">n\neq0</span> 时，<span class="tex-math">\delta[n]=0=\sum_{k=0}^{n}g_kh_{n-k}\Rightarrow g_n=-\dfrac{1}{h_0}\sum_{k=0}^{n-1}g_kh_{n-k}</span>。 ②</p>
<p>由式 ①② 即可递推求出 <span class="tex-math">g_n</span>。</p>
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
<p><strong>【解答】</strong> 零输入响应：<span class="tex-math">y_{zi}[n]=\frac32y_{zi}[n-1]-\frac12y_{zi}[n-2]</span>，<span class="tex-math">y_{zi}[-1]=1</span>，<span class="tex-math">y_{zi}[-2]=0.25</span>。 <span class="tex-math tex-display">\begin{aligned}
y_{zi}[0]&amp;=\tfrac32\times1-\tfrac12\times0.25=\tfrac{11}{8}, &amp;
y_{zi}[1]&amp;=\tfrac32\times\tfrac{11}{8}-\tfrac12\times1=\tfrac{25}{16},\\
y_{zi}[2]&amp;=\tfrac32\times\tfrac{25}{16}-\tfrac12\times\tfrac{11}{8}=\tfrac{53}{32}, &amp;
y_{zi}[3]&amp;=\tfrac32\times\tfrac{53}{32}-\tfrac12\times\tfrac{25}{16}=\tfrac{109}{64}.
\end{aligned}</span> 零状态响应：<span class="tex-math">x[n]=u[n]</span> 时，<span class="tex-math">y_{zs}[n]=\frac32y_{zs}[n-1]-\frac12y_{zs}[n-2]+(n+2)</span>（<span class="tex-math">n\geqslant0</span>），<span class="tex-math">y_{zs}[-1]=y_{zs}[-2]=0</span>。 <span class="tex-math tex-display">\begin{aligned}
y_{zs}[0]&amp;=0+2=2, &amp; y_{zs}[1]&amp;=\tfrac32\times2+(1+2)=6,\\
y_{zs}[2]&amp;=\tfrac32\times6-\tfrac12\times2+(2+2)=12, &amp; y_{zs}[3]&amp;=\tfrac32\times12-\tfrac12\times6+(3+2)=20.
\end{aligned}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>对于用同样方程表示的离散时间因果 LTI 系统，试用<strong>最少数目</strong>的三种离散时间基本单元（离散时间数乘器、相加器和单位延时）实现该系统的直接实现结构。<strong>（5 分）</strong></p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{aligned}
&amp;y[n]-1.5y[n-1]+0.5y[n-2]=x[n]+\textstyle\sum_{k=-\infty}^{n}x[k] &amp;&amp;\text{\textcircled{1}}\\
&amp;y[n-1]-1.5y[n-2]+0.5y[n-3]=x[n-1]+\textstyle\sum_{k=-\infty}^{n-1}x[k] &amp;&amp;\text{\textcircled{2}}
\end{aligned}</span> ① <span class="tex-math">-</span> ② 得 <span class="tex-math tex-display">y[n]-2.5y[n-1]+2y[n-2]-0.5y[n-3]=2x[n]-x[n-1].</span> 直接 II 型实现（3 个单位延时）：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2023-spring-midterm-with-answers-fig-10.svg" alt="图 10" loading="lazy" /></span></div>
</div>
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
<p><strong>【解答】</strong> 零输入响应：特征方程 <span class="tex-math">\lambda^2+3\lambda+2=0\Rightarrow\lambda_1=-1,\ \lambda_2=-2</span>，设 <span class="tex-math">y_{zi}(t)=A\mathrm e^{-t}+B\mathrm e^{-2t}</span>（<span class="tex-math">t\geqslant0</span>）， <span class="tex-math tex-display">\begin{cases}y_{zi}(0)=A+B=3\\ y_{zi}'(0)=-A-2B=4\end{cases}\Rightarrow A=10,\ B=-7,
\qquad y_{zi}(t)=(10\mathrm e^{-t}-7\mathrm e^{-2t})u(t).</span> 零状态响应：单位冲激响应满足 <span class="tex-math">h''(t)+3h'(t)+2h(t)=0</span>（<span class="tex-math">t&gt;0</span>），<span class="tex-math">h'(0^+)=1</span>，<span class="tex-math">h(0^+)=0</span>。设 <span class="tex-math">h(t)=C\mathrm e^{-t}+D\mathrm e^{-2t}</span>（<span class="tex-math">t&gt;0</span>）， <span class="tex-math tex-display">\begin{cases}h'(0^+)=-C-2D=1\\ h(0^+)=C+D=0\end{cases}\Rightarrow C=1,\ D=-1,\qquad h(t)=(\mathrm e^{-t}-\mathrm e^{-2t})u(t).</span> <span class="tex-math tex-display">y_{zs}(t)=x(t)*h(t)=\Bigl(4\cdot\frac{\mathrm e^{-t}-\mathrm e^{-3t}}{3-1}-4\cdot\frac{\mathrm e^{-2t}-\mathrm e^{-3t}}{3-2}\Bigr)u(t)
=(2\mathrm e^{-t}+2\mathrm e^{-3t}-4\mathrm e^{-2t})u(t).</span> 所以 <span class="tex-math tex-display">y(t)=y_{zs}(t)+y_{zi}(t)=(12\mathrm e^{-t}-11\mathrm e^{-2t}+2\mathrm e^{-3t})u(t).</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>对于用同样方程表示的连续时间因果 LTI 系统，试用<strong>最少数目</strong>的三种连续时间基本单元（连续时间数乘器、相加器和积分器）实现该系统的直接实现结构。（5 分）</p>
<p><strong>【解答】</strong> </p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2023-spring-midterm-with-answers-fig-11.svg" alt="图 11" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</dd>
</dl>
</div>
