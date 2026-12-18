---
title: "2012 年春季学期信号与系统期末试卷"
---

# 2012 年春季学期信号与系统期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2012-spring-final.pdf) · [⬇️ 下载 PDF（77 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2012-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2012-spring-final/2012-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2012-spring-final.pdf)

</div>

## 一、简答题（不要求写过程，直接写出答案就行。共 40 分，每小题 5 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>已知一个 4 点序列 <span class="tex-math">x[n]</span> 的值分别为 1，0，2，<span class="tex-math">-2</span>，试求其 4 点的 DFT 系数 <span class="tex-math">X[k]</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求 <span class="tex-math">\dfrac{1}{2}[1+(-1)^n]u[n]</span> 的 <span class="tex-math">Z</span> 变换</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求 <span class="tex-math">\operatorname{sgn}(t^2-1)</span> 的 Fourier 变换</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">F(s)=\dfrac{1-\mathrm{e}^{-sT}}{s+1}</span>，<span class="tex-math">\mathrm{Re}\{s\}&gt;-1</span>，求其反变换</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">\dfrac{1-z^{-N}}{1-az^{-1}}</span>，<span class="tex-math">|z|&gt;|a|</span>，求其反变换</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><span class="tex-math">\dfrac{s(1+\mathrm{e}^{-s})}{s^2+\pi^2}</span>，整个 S 平面，求其反变换</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p><span class="tex-math">\dfrac{1}{z(1+z^{-N})}</span>，<span class="tex-math">|z|&gt;0</span>，求其反变换</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>下图是全通系统或者最小相移系统吗，如果不是，画出级联等效的最小相移系统和全通系统的零极点图，并写出各自的系统函数和微分方程表示</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2012-spring-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
</dl>
<dl class="exam-list">
<dt><span>二、</span></dt>
<dd>
<p>试用变换域方法求如下微分方程表示的因果系统，在 <span class="tex-math">x(t)=\mathrm{e}^{-2t}u(t)</span> 时的零输入响应、零状态响应以及全响应 <span class="tex-math">y(t)</span>，已知该系统的起始条件 <span class="tex-math">y(0_-)=1</span>，<span class="tex-math">y'(0_-)=1</span>。（10 分） <span class="tex-math tex-display">\frac{\mathrm{d}^2y(t)}{\mathrm{d}t^2}+4\frac{\mathrm{d}y(t)}{\mathrm{d}t}+3y(t)=\frac{\mathrm{d}x(t)}{\mathrm{d}t}+2x(t)</span></p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>Let <span class="tex-math">h(t)=2\operatorname{sinc}(2t)</span> be the impulse response of an LTI system.（10 分）</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>If the input <span class="tex-math">x(t)=\operatorname{sinc}^2(t)</span>, find the output <span class="tex-math">y(t)</span>.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>If <span class="tex-math">N</span> copies of such an LTI system are connected in cascade and the input <span class="tex-math">x(t)</span> to the cascaded system is still the same as in (a), find the output <span class="tex-math">y(t)</span> of the cascaded system.</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>If <span class="tex-math">N</span> copies of such an LTI system are connected in parallel and the input <span class="tex-math">x(t)</span> to the parallel system is still the same as in (a), find the output <span class="tex-math">y(t)</span> of the parallel system.</p>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>The impulse response of a discrete-time linear time-invariant system is given as follows: (10 分)</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">h(n)=0</span> for <span class="tex-math">n&lt;0</span>;</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">h(n)=1</span> for <span class="tex-math">n=0,5,10,\ldots,5k,\ldots</span>;</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">h(n)=3</span> for <span class="tex-math">n=1,6,11,\ldots,5k+1,\ldots</span>;</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">h(n)=-2</span> for <span class="tex-math">n=2,7,12,\ldots,5k+2,\ldots</span>;</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">h(n)=5</span> for <span class="tex-math">n=3,8,13,\ldots,5k+3,\ldots</span>;</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">h(n)=-1</span> for <span class="tex-math">n=4,9,14,\ldots,5k+4,\ldots</span>;</p>
</dd>
</dl>
<p>Draw the block diagram of the system using unit-delay registers, multipliers, and 2-input adders（直接 II 型实现结构）.</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>对于左下图所示的相乘器或调制器，假设输入信号 <span class="tex-math">x(t)</span> 的频谱 <span class="tex-math">X(\omega)</span> 如右下图所示。试求下列小题：（共 12 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2012-spring-final-fig-02.svg" alt="图 2" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2012-spring-final-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>当 <span class="tex-math">p(t)</span> 为下列信号时，分别概画出 <span class="tex-math">p(t)</span> 和 <span class="tex-math">y(t)</span> 的频谱图形：（9 分）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">a)</td>
<td style="text-align: left;"><span class="tex-math">p(t)=\mathrm{e}^{-\mathrm{j}2\omega_M t}</span></td>
<td style="text-align: left;">b)</td>
<td style="text-align: left;"><span class="tex-math">p(t)=\sin\omega_M t</span></td>
</tr>
<tr>
<td style="text-align: left;">c)</td>
<td colspan="3" style="text-align: left;"><span class="tex-math">p(t)=\displaystyle\sum_{n=-\infty}^{\infty}\delta(t-nT)</span>，<span class="tex-math">T=\dfrac{2\pi}{\omega_M}</span></td>
</tr>
</tbody>
</table>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>对于上述几种 <span class="tex-math">p(t)</span> 的情况，哪些能从 <span class="tex-math">y(t)</span> 中恢复或重建出原信号 <span class="tex-math">x(t)</span>？（3 分）</p>
</dd>
</dl>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>某离散时间因果 LTI 系统的零、极点图如图 6.1 所示，并已知它对常数输入时的放大倍数为 <span class="tex-math">-2/3</span>。（共 18 分）</p>
<p>试求：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>它的系统函数 <span class="tex-math">H(z)</span>（注意：应有一个实常数 <span class="tex-math">H_0</span>），系统是否稳定？它有因果稳定的逆系统吗？（5 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>画出该系统用两个一阶系统级联的实现方框图，其中有一个是一阶全通系统。（5 分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>用频率响应的几何求值法，概画出其幅频特性 <span class="tex-math">\bigl|\widetilde{H}(\Omega)\bigr|</span>，它是低通、高通还是带通滤波器？（5 分）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>试求 6.2 所示反馈系统的系统函数，图中的 <span class="tex-math">H(z)</span> 就是 1. 小题所求的系统函数。（3 分）</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2012-spring-final-fig-04.svg" alt="图 4" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2012-spring-final-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
<p>提醒：本题各小题所求结果均与 1. 小题的结果有关，务必弄清题意，正确求出 <span class="tex-math">H(z)</span>。</p>
</dd>
</dl>
</div>
