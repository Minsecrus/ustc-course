---
title: "2016 年春季学期信号与系统期末试卷"
---

# 2016 年春季学期信号与系统期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/cs/signals-and-systems/2016-spring-final-answers) / [试题+答案](/cs/signals-and-systems/2016-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2016-spring-final.pdf) · [⬇️ 下载 PDF（77 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2016-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2016-spring-final/2016-spring-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2016-spring-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2016-spring-final-2.pdf) · [🗂️ 原合集（第 1-2 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-past-papers-collection.pdf) · [🗂️ 原合集（第 2-7,20-24 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-final-review-2020.pdf)

</div>

## 一、计算下列各小题（每小题 6 分、共 48 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>已知 <span class="tex-math">x(t)</span> 波形如下图 1 所示，求其傅里叶变换的像函数。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2016-spring-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知 <span class="tex-math">x[n]</span> 序列波形如图 2 所示，从 <span class="tex-math">-1</span> 点开始延续到无穷大的有规律数列，写出其闭合解析表达式，并求其 <span class="tex-math">Z</span> 变换。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2016-spring-final-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>计算一个有限长时间序列 <span class="tex-math">x[n]=e^{j\frac{2\pi}{N}n}+\sin\!\big(\frac{4\pi}{N}n\big)</span>，<span class="tex-math">0\le n&lt;N-1</span> 的 <span class="tex-math">N</span> 点 DFT</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>求 <span class="tex-math">\dfrac{\mathrm{e}^{s}}{s(1+\mathrm{e}^{-s})}</span>，<span class="tex-math">\mathrm{Re}\{s\}&gt;0</span> 的拉普拉斯反变换。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>因果连续时间信号 <span class="tex-math">x(t)</span> 的拉普拉斯变换的像函数为 <span class="tex-math">X(s)=(2s-3)/(s^2+5s+6)</span>，试求信号 <span class="tex-math">x(t)</span> 的初值 <span class="tex-math">\lim\limits_{t\to0^+}x(t)</span> 和终值 <span class="tex-math">\lim\limits_{t\to\infty}x(t)</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>已知 <span class="tex-math">x(t)=\begin{cases}1/t, &amp; t\ne0\\ 0, &amp; t=0\end{cases}</span>，求 <span class="tex-math">y(t)=x(t)*x(t)</span>，其中 <span class="tex-math">*</span> 表示卷积运算。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>已知 <span class="tex-math">y[n]-\dfrac{1}{6}y[n-1]-\dfrac{1}{3}y[n-2]=x[n]-\dfrac{1}{2}x[n-1]-3x[n-2]</span> 表示的因果 LTI 系统，请概画出该系统的幅频响应。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>如果 <span class="tex-math">*</span> 表示卷积，@ 表示相关，对于任意的满足模可积的两个函数 <span class="tex-math">x(t)</span>，<span class="tex-math">y(t)</span>，证明 <span class="tex-math">[x(t)*y(t)]@[x(t)*y(t)]</span> 与 <span class="tex-math">[x(t)@x(t)]*[y(t)@y(t)]</span> 相等</p>
</dd>
</dl>
<dl class="exam-list">
<dt><span>二、</span></dt>
<dd>
<p>由差分方程 <span class="tex-math">y[n]+0.75y[n-1]+0.125y[n-2]=x[n]+3x[n-1]</span> 表示的因果系统。（共 15 分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对于其描述的 LTI 系统，求系统函数 <span class="tex-math">H(z)</span>，画出 <span class="tex-math">H(z)</span> 在 z 平面上零极点分布和收敛域；（5 分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>已知其附加条件为 <span class="tex-math">y[0]=1</span>，<span class="tex-math">y[-1]=-6</span>，当输入 <span class="tex-math">x[n]=(0.5)^n u[n]</span> 时，求系统的零状态响应 <span class="tex-math">y_{zs}[n]</span> 和零输入响应 <span class="tex-math">y_{zi}[n]</span>。（10 分）</p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>某 LTI 系统的结构如图 3 所示，其中 <span class="tex-math">H_2(s)=\dfrac{k}{s-1}</span>，因果 LTI 子系统 <span class="tex-math">H_1(s)</span> 满足条件：当子系统 <span class="tex-math">H_1(s)</span> 的输入是 <span class="tex-math">x_1(t)=2e^{-3t}u(t)</span> 时，对应 <span class="tex-math">H_1(s)</span> 的子系统输出为 <span class="tex-math">y_1(t)</span>；而在输入为 <span class="tex-math">x_2(t)=\dfrac{dx_1(t)}{dt}</span> 时，对应 <span class="tex-math">H_1(s)</span> 的子系统输出为 <span class="tex-math">-3y_1(t)+e^{-2t}u(t)</span>；求：（共 12 分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>子系统 <span class="tex-math">H_1(s)</span> 和对应的单位冲激响应函数 <span class="tex-math">h_1(t)</span>（5 分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>描述 <span class="tex-math">x(t)</span> 和 <span class="tex-math">y(t)</span> 关系的整个系统的 <span class="tex-math">H(s)</span>（5 分）</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>若要使系统 <span class="tex-math">H(s)</span> 稳定，<span class="tex-math">k</span> 的取值范围（2 分）</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2016-spring-final-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>已知实的离散时间因果 LTI 系统的零、极点如图 5（原文如此）所示，且它在输入为 <span class="tex-math">x[n]=\cos(\pi n)</span> 时的输出为 <span class="tex-math">y[n]=(-1)^n</span>.{提示：在有限 z 平面上没有零点}（共 15 分）</p>
<div class="minipage">
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>写出它的系统函数 <span class="tex-math">H(z)</span> 和收敛域。(5 分)</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>写出系统的差分方程表示。(3 分)</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>对于差分方程描述的系统，用并联型和级联型结构实现结构，要求延时单元不多于 2 个。(4 分)</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>求其单位冲激响应。(3 分)</p>
</dd>
</dl>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2016-spring-final-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>五、</span></dt>
<dd>
<div class="minipage">
<p>对于如图 5 所示的相乘器，对信号 <span class="tex-math">f(t)</span> 的傅里叶变换得到的像函数的形式是 <span class="tex-math">F(\omega)=\sum\limits_{k=-\infty}^{\infty}e^{jk\pi\omega}</span>，<span class="tex-math">x(t)</span> 是带限于 <span class="tex-math">\omega_M</span> 的连续时间信号，求：（共 10 分）</p>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2016-spring-final-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>画出 <span class="tex-math">f(t)</span> 的时域波形和频谱图。(5 分)</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>如果希望从 <span class="tex-math">y(t)</span> 中无失真的恢复出 <span class="tex-math">x(t)</span>，<span class="tex-math">\omega_M</span> 必须满足何种条件。(2 分)</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>在 <span class="tex-math">\omega_M</span> 满足无失真恢复的条件下，请画出由 <span class="tex-math">y(t)</span> 恢复出 <span class="tex-math">x(t)</span> 的示意图。(3 分)</p>
</dd>
</dl>
</dd>
</dl>
</div>
