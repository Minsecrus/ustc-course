---
title: "2017 年春季学期信号与系统期中试卷"
---

# 2017 年春季学期信号与系统期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/cs/signals-and-systems/2017-spring-midterm-answers) / [试题+答案](/cs/signals-and-systems/2017-spring-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2017-spring-midterm.pdf) · [⬇️ 下载 PDF（67 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2017-spring-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2017-spring-midterm/2017-spring-midterm.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2017-spring-midterm-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2017-spring-midterm-2.pdf) · [🗂️ 原合集](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-midterm-answers.md)

</div>

## 一、计算以下问题：（每小题 6 分，共 60 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>连续时间信号 <span class="tex-math">x(t)=u(t)-u(t-3)</span>，试画出 <span class="tex-math">\displaystyle\int_{-\infty}^{t/2}x(\tau)d\tau</span> 的波形。</p>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>对于序列 <span class="tex-math">x[n]=\left(\dfrac{1}{2}\right)^n u[n]</span>，计算 <span class="tex-math">y_1[n]=\displaystyle\sum_{k=-\infty}^{n}x[k]</span> 和 <span class="tex-math">y_2[n]=\Delta x[n]</span>，然后分别画出 <span class="tex-math">y_1[n]</span> 和 <span class="tex-math">y_2[n]</span> 的波形。</p>
</dd>
<dt><span>3、</span></dt>
<dd>
<p>对于以输入输出关系 <span class="tex-math">y(t)=e^{-2t}\displaystyle\int_{t-2}^{t}(e^{\tau})^2x(\tau)d\tau</span> 描述的系统，判断系统的记忆性、线性、时不变性、因果性、稳定性以及可逆性，如果系统是可逆的，试求它的逆系统的单位冲激响应。</p>
</dd>
<dt><span>4、</span></dt>
<dd>
<p>对于图 1.4 中虚线框内的系统，判断系统的有记忆性，线性，时不变性，因果性和稳定性，如果它是 LTI 系统，试写出它的单位冲激响应 <span class="tex-math">h(t)</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2017-spring-midterm-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>5、</span></dt>
<dd>
<p>对于单位冲激响应为 <span class="tex-math">h(t)=\delta(t-T)</span> 的 LTI 系统，试证明 <span class="tex-math">\phi_1(t)=\displaystyle\sum_{k=-\infty}^{\infty}\delta(t-kT)</span> 是该系统的特征函数，并给出相应的特征值；与此类似，试找出相应的特征值为 2 的另外一个特征函数 <span class="tex-math">\phi_2(t)</span>。</p>
</dd>
<dt><span>6、</span></dt>
<dd>
<p>试写出图 1.6 所示信号的闭合表达式，分别概画出信号 <span class="tex-math">\dfrac{\mathrm{d}}{\mathrm{d}t}x(t)</span>，<span class="tex-math">\dfrac{\mathrm{d}^2}{\mathrm{d}t^2}x(t)</span> 的波形。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2017-spring-midterm-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>7、</span></dt>
<dd>
<p>已知一个离散时间 LTI 系统，它的单位冲激响应 <span class="tex-math">h[n]</span> 为著名的 Fibonacci 序列，即当 <span class="tex-math">n&lt;0</span> 时 <span class="tex-math">h[n]=0</span>，<span class="tex-math">h[0]=1</span>，<span class="tex-math">h[1]=1</span>，当 <span class="tex-math">n\geq2</span> 时 <span class="tex-math">h[n]=h[n-1]+h[n-2]</span>。请判断它是否是可逆的系统？若不是，请说明原因；若是，请找出它的逆系统的单位冲激响应。</p>
</dd>
<dt><span>8、</span></dt>
<dd>
<p>用递推算法求差分方程 <span class="tex-math">y[n]+0.5y[n-1]-0.5y[n-2]=\sum_{k=0}^{\infty}x[n-k]</span> 表示的离散时间因果 LTI 系统的单位冲激响应 <span class="tex-math">h[n]</span>，至少计算前 6 个序列值。</p>
</dd>
<dt><span>9、</span></dt>
<dd>
<p>求信号 <span class="tex-math">x(t)=u(t)-u(t-2)</span> 与 <span class="tex-math">y(t)=\cos(\pi t)[u(t)-u(t-2)]</span> 的互相关函数 <span class="tex-math">R_{xy}(t)</span>。</p>
</dd>
<dt><span>10、</span></dt>
<dd>
<p>图 1.10 所示信号 <span class="tex-math">x(t)</span> 是能量信号还是功率信号？计算它的能量或功率。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2017-spring-midterm-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</div>

## 二、（共 10 分）

<div class="exam-body" v-pre>
<p>已知连续时间 LTI 系统的单位冲激响应 <span class="tex-math">h(t)</span> 如图 2 左边所示，该系统因果吗？稳定吗？并求系统对图 2 右边所示周期输入信号 <span class="tex-math">\tilde{x}(t)</span> 下的输出信号 <span class="tex-math">y(t)</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2017-spring-midterm-fig-04.svg" alt="图 4" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2017-spring-midterm-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
<p>图 2</p>
</div>
</div>

## 三、（15 分）

<div class="exam-body" v-pre>
<p>某系统当输入 <span class="tex-math">x(t)=\begin{cases}1, &amp; 0&lt;t&lt;2\\ 0, &amp; \text{其它}\end{cases}</span> 时，输出为 <span class="tex-math">y(t)=\begin{cases}1-\cos\pi t, &amp; 0\leq t\leq2\\ 0, &amp; \text{其它}\end{cases}</span>。已知该系统是因果的连续时间 LTI 系统。试求：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>该系统的单位冲激响应 <span class="tex-math">h(t)</span>，并概画出 <span class="tex-math">h(t)</span> 的波形；（9 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>试求该系统对于输入信号为 <span class="tex-math">x_1(t)=u(t)-u(t-1)</span> 的响应 <span class="tex-math">y_1(t)</span>，并概画出 <span class="tex-math">y_1(t)</span> 的波形。（6 分）</p>
</dd>
</dl>
</div>

## 四、（共 15 分）

<div class="exam-body" v-pre>
<p>由如下微分方程和非零起始条件表示的连续时间因果系统，试求： <span class="tex-math tex-display">\begin{cases}
\dfrac{d^2y(t)}{dt^2}+4\dfrac{dy(t)}{dt}+3y(t)=\displaystyle\int_0^{\infty}x(t-\tau)d\tau\\[10pt]
 y(0_-)=1,\ y'(0_-)=5
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>该系统在 <span class="tex-math">x(t)=\delta(t)</span> 时的零状态响应 <span class="tex-math">y_{zs}(t)</span> 和零输入响应 <span class="tex-math">y_{zi}(t)</span>；（10 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>如何用<strong>最少</strong>的基本单元（积分器、相加器、数乘器）实现上述方程描述的连续时间因果 LTI 系统。（5 分）</p>
</dd>
</dl>
</div>
