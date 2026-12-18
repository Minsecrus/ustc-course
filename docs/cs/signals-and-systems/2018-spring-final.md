---
title: "2018 年春季学期信号与系统期末试卷"
---

# 2018 年春季学期信号与系统期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/cs/signals-and-systems/2018-spring-final-answers) / [试题+答案](/cs/signals-and-systems/2018-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2018-spring-final.pdf) · [⬇️ 下载 PDF（73 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2018-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2018-spring-final/2018-spring-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2018-spring-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2018-spring-final-2.pdf) · [🗂️ 原合集（第 5-6 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-past-papers-collection.pdf) · [🗂️ 原合集（第 13-16,28-29 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-final-review-2020.pdf)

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
</dd>
<dt><span>2.</span></dt>
<dd>
<p>对于长度为 <span class="tex-math">N</span> 的有限长序列 <span class="tex-math">x[n]</span>，<span class="tex-math">n=0,1,2,\cdots,N-1</span>，试问对 <span class="tex-math">x[n]</span> 进行 <span class="tex-math">N</span> 点 DFT 运算所得到的序列 <span class="tex-math">X(k)</span> 与 <span class="tex-math">x[n]</span> 的傅里叶频谱 <span class="tex-math">X(e^{j\Omega})</span> 有何关系？对该序列 <span class="tex-math">x[n]</span> 以周期 <span class="tex-math">N</span> 左右无限延拓构成周期序列 <span class="tex-math">\tilde{x}[n]</span>，试问 <span class="tex-math">\tilde{x}[n]</span> 的傅里叶级数系数 <span class="tex-math">F_k</span> 与 <span class="tex-math">X(k)</span> 有何关系？</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<div class="minipage">
<p>试求图 1.3 所示的半波正弦脉冲信号 <span class="tex-math">x(t)</span> 的拉普拉斯变换和傅里叶变换。</p>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2018-spring-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
<p>图 1.3</p>
</div>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>对信号 <span class="tex-math">x(t)=[\sin(5\pi t)/(\pi t)]^2</span> 进行采样的奈奎斯特频率 <span class="tex-math">\omega_s</span> 和奈奎斯特间隔 <span class="tex-math">T_s</span> 分别是多少？</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>试求升余弦脉冲信号 <span class="tex-math">x(t)=\begin{cases}\dfrac{1}{2\tau}\left[1+\cos\left(\dfrac{\pi}{\tau}t\right)\right], &amp; |t|&lt;\tau\\[2mm] 0, &amp; |t|&gt;\tau\end{cases}</span> 的频谱。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>对于系统函数为 <span class="tex-math">H(s)=\dfrac{s+2}{s^2+7s+12}</span>，<span class="tex-math">-4&lt;\operatorname{Re}\{s\}&lt;-3</span> 的某一个连续时间 LTI 系统，求它的单位冲激响应 <span class="tex-math">h(t)</span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>试分别求如下拉普拉斯变换和 <span class="tex-math">Z</span> 变换的反变换 <span class="tex-math">f(t)</span> 和 <span class="tex-math">f[n]</span>， <span class="tex-math tex-display">F(s)=\ln(1+as^{-1}),\ a&gt;0,\ \operatorname{Re}\{s\}&gt;0\quad\text{和}\quad F(z)=\ln(1+az^{-1}),\ |z|&gt;|a|</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>已知 <span class="tex-math">H(z)</span> 为一个稳定的因果系统的系统函数，<span class="tex-math">h[n]</span> 为其单位冲激响应。试证明 <span class="tex-math">\lim\limits_{n\to\infty}h[n]=\lim\limits_{z\to1}(z-1)H(z)</span>，给出推导过程。</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>微分方程 <span class="tex-math">y'(t)+3y(t)=2x(t)</span> 描述一个起始松弛的连续时间系统，试求当输入信号 <span class="tex-math">x(t)=e^{2t}</span>，<span class="tex-math">-\infty&lt;t&lt;\infty</span> 时系统的输出 <span class="tex-math">y(t)</span>。</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>已知系统的频率响应 <span class="tex-math">H(j\omega)=\dfrac{\omega e^{-j(\omega-3\pi/2)}}{10-\omega^2+6j\omega}</span>，求它的单位冲激响应 <span class="tex-math">h(t)</span>。</p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>实序列 <span class="tex-math">x[n]</span> 的离散时间傅里叶变换为 <span class="tex-math">X(e^{j\Omega})</span>，试确定满足下列 4 个条件的序列 <span class="tex-math">x[n]</span>：（1）<span class="tex-math">x[n]</span> 在 <span class="tex-math">n&gt;0</span> 时等于 0；（2）在 <span class="tex-math">n=0</span> 时 <span class="tex-math">x[0]&gt;0</span>；（3）<span class="tex-math">\displaystyle\int_0^{2\pi}\left|X(e^{j\Omega})\right|^2\,\mathrm{d}\Omega=12\pi</span>；（4）<span class="tex-math">X(e^{j\Omega})=\operatorname{Re}[X(e^{j\Omega})]+j\operatorname{Im}[X(e^{j\Omega})]</span>，其中 <span class="tex-math">\operatorname{Im}[X(e^{j\Omega})]=\sin\Omega-\sin(2\Omega)</span>。（10 分）</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>由差分方程 <span class="tex-math">y[n]+0.75y[n-1]+0.125y[n-2]=x[n]+3x[n-1]</span> 表示的因果系统，已知其附加条件为 <span class="tex-math">y[0]=1</span>，<span class="tex-math">y[-1]=-6</span>。（15 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求系统函数 <span class="tex-math">H(z)</span>，画出 <span class="tex-math">H(z)</span> 在 z 平面上零极点分布和收敛域；（5 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>试画出用最少数目的三种离散时间基本单元（离散时间数乘器、相加器和单位延时器）实现该系统的规范型实现结构；（4 分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>当输入 <span class="tex-math">x[n]=(0.5)^nu[n]</span> 时，求该系统的零状态响应 <span class="tex-math">y_{zs}[n]</span> 和零输入响应 <span class="tex-math">y_{zi}[n]</span>。（6 分）</p>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>在图 4 所示的离散时间系统中，子系统 <span class="tex-math">H_1(e^{j\Omega})</span> 的单位冲激响应为 <span class="tex-math tex-display">h_1[n]=[\sin(\pi n/3)\sin(\pi n/6)]/(\pi n^2)\text{。}</span> （共 15 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2018-spring-final-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
<p>图 4</p>
</div>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求整个系统的单位冲激响应 <span class="tex-math">h[n]</span>；（4 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>画出整个系统频率响应 <span class="tex-math">H(e^{j\Omega})</span> 的频率响应特性曲线，并判断它是什么类型（低通、高通、带通等）的滤波器；（5 分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>当系统的输入 <span class="tex-math">x[n]=\displaystyle\sum_{k=-\infty}^{\infty}\delta[n-2k]e^{jk\pi}+\sum_{k=0}^{2}2^{-k}\cos(\pi kn/3)+\sin\left(\frac{(31n-1)\pi}{12}\right)</span> 时，求系统的输出 <span class="tex-math">y[n]</span>。（6 分）</p>
</dd>
</dl>
</dd>
</dl>
</div>
