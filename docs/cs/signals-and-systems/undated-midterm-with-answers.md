---
title: "信号与系统期中试卷（年份不详）及参考解答"
---

# 信号与系统期中试卷（年份不详）及参考解答

<div class="exam-links">

阅读：[试题](/cs/signals-and-systems/undated-midterm) / [答案](/cs/signals-and-systems/undated-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/undated-midterm-with-answers.pdf) · [⬇️ 下载 PDF（59 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/undated-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/undated-midterm/undated-midterm.tex) · [🗂️ 原合集（第 7-8 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-past-papers-collection.pdf) · [🗂️ 原合集](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-midterm-answers.md)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>试判断下列信号是否是周期信号？若是，给出其基本周期。</p>
<p>1）<span class="tex-math">x(t)=\cos(3t+\pi/4)</span>）<span class="tex-math">x[n]=\cos\!\left(\dfrac{n}{4}\right)\cos\!\left(\dfrac{\pi n}{4}\right)</span></p>
<p><strong>【解答】</strong> 1）是，<span class="tex-math">T=\dfrac{2\pi}{3}</span>；</p>
<p>2）不是。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知信号 <span class="tex-math">x(t)</span> 如图 1.2 所示，画出 <span class="tex-math">x\!\left(2-\dfrac{t}{2}\right)</span> 的波形图和 <span class="tex-math">\dfrac{d}{dt}x(t)</span> 的波形图。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/undated-midterm-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>对于以输入输出关系 <span class="tex-math">y(t)=e^{2t}\displaystyle\int_{-\infty}^{t}(e^{-\tau})^2x(\tau)d\tau</span> 描述的系统，判断系统的记忆性、线性、时不变性、因果性、稳定性以及可逆性；如果系统是可逆的，试求它的逆系统的单位冲激响应。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>对于起始松弛的离散时间 LTI 系统，当输入为 <span class="tex-math">x[n]=(0.5)^nu[n]</span> 时，系统的输出为 <span class="tex-math">y[n]=(0.5)^n\{u[n-2]-u[n-5]\}</span>，求系统的单位冲激响应 <span class="tex-math">h[n]</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">h[n]=\frac{1}{4}\delta[n-2]-\frac{1}{32}\delta[n-5]</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>已知离散时间因果稳定的 LTI 系统单位冲激响应为 <span class="tex-math">h[n]=\sum_{k=0}^{\infty}h_k\delta[n-k]</span>，它的逆系统是因果稳定 LTI 系统，其单位冲激响应为 <span class="tex-math">h_{inv}[n]=\sum_{k=0}^{\infty}g_k\delta[n-k]</span>。试确定 <span class="tex-math">g_k</span> 满足的代数方程并找出计算的递推算法。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>求信号 <span class="tex-math">x(t)=u(t)-u(t-2)</span> 与 <span class="tex-math">y(t)=\cos(\pi t)[u(t)-u(t-2)]</span> 的互相关函数 <span class="tex-math">R_{xy}(t)</span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>对方程 <span class="tex-math">y[n]-0.25y[n-2]=x[n]-x[n-1]</span> 和起始条件 <span class="tex-math">y[-1]=8,\ y[-2]=-4</span> 表示的离散时间因果系统，用递推方法计算输入 <span class="tex-math">x[n]=\cos(\pi n/2)u[n]</span> 时系统的零状态响应 <span class="tex-math">y_{zs}[n]</span> 和零输入响应 <span class="tex-math">y_{zi}[n]</span>，分别计算前 4 个序列值。</p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>某系统当输入 <span class="tex-math">x(t)=\begin{cases}1, &amp; 0&lt;t&lt;2\\ 0, &amp; \text{其它}\end{cases}</span> 时，输出为 <span class="tex-math">y(t)=\begin{cases}1-\cos\pi t, &amp; 0\le t\le 2\\ 0, &amp; \text{其它}\end{cases}</span>。已知该系统是因果的连续时间 LTI 系统。试求： （共 16 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>该系统的单位冲激响应 <span class="tex-math">h(t)</span>，并概画出 <span class="tex-math">h(t)</span> 的波形；（10 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>试求该系统对于输入信号为 <span class="tex-math">x_1(t)=u(t)-u(t-1)</span> 时系统的响应 <span class="tex-math">y_1(t)</span>，并概画出 <span class="tex-math">y_1(t)</span> 的波形。（6 分）</p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>微分方程 <span class="tex-math">y'(t)+2y(t)=x'(t)-x(t)</span> 表示因果 LTI 系统。试求： （共 16 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>该系统的单位冲激响应 <span class="tex-math">h(t)</span> 和单位阶跃响应 <span class="tex-math">s(t)</span>；（12 分）</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{aligned}
&amp;h(t)=-2e^{-2t}u(t)+\delta(t)\\
&amp;s(t)=h(t)*u(t)=e^{-2t}u(t)
\end{aligned}</span> 以上答案似乎有误，修改如下： <span class="tex-math tex-display">\begin{aligned}
&amp;h(t)=-3e^{-2t}u(t)+\delta(t)\\
&amp;s(t)=h(t)*u(t)=(1.5e^{-2t}-0.5)u(t)
\end{aligned}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>用最少的基本单元（积分器、相加器、数乘器）实现该系统。（4 分）</p>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>某系统如图 4（a）所示。试求： （共 12 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/undated-midterm-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/undated-midterm-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
<p>图 4</p>
</div>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求系统的单位阶跃响应 <span class="tex-math">s(t)</span>，并画出 <span class="tex-math">s(t)</span> 的波形；（6 分）</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{aligned}
&amp;y(t)=[x(t)-x(t-1)]*u(t)\\
&amp;s(t)=tu(t)-(t-1)u(t-1)=t[u(t)-u(t-1)]+u(t-1)
\end{aligned}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>当系统输入信号 <span class="tex-math">x(t)</span> 如图 4（b）所示，求系统的响应 <span class="tex-math">y(t)</span>，并画出 <span class="tex-math">y(t)</span> 的波形。（6 分）</p>
<p><strong>【解答】</strong> 其实可以通过画图看出来，不一定要从头算到尾。 <span class="tex-math tex-display">\begin{aligned}
h(t)&amp;=s'(t)=u(t)-u(t-1)\\
h'(t)&amp;=\delta(t)-\delta(t-1)\\
x(t)*h'(t)&amp;=u(t)-2u(t-0.5)+u(t-1)\\
y(t)&amp;=\int_{-\infty}^{t}x(\tau)*h'(\tau)d\tau\\
&amp;=x(t)*h'(t)*u(t)\\
&amp;=tu(t)-2(t-0.5)u(t-0.5)+(t-1)u(t-1)
\end{aligned}</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
