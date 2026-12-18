---
title: "2016 年春季学期信号与系统期末试卷参考解答"
---

# 2016 年春季学期信号与系统期末试卷参考解答

<div class="exam-links">

阅读：[试题](/cs/signals-and-systems/2016-spring-final) / **答案** / [试题+答案](/cs/signals-and-systems/2016-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2016-spring-final-answers.pdf) · [⬇️ 下载 PDF（89 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2016-spring-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2016-spring-final/2016-spring-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2016-spring-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2016-spring-final-2.pdf) · [🗂️ 原合集（第 1-2 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-past-papers-collection.pdf) · [🗂️ 原合集（第 2-7,20-24 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-final-review-2020.pdf)

</div>

## 一、计算下列各小题（每小题 6 分、共 48 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">x(t)=u(t+0.5)+u(t+0.25)-u(t-0.25)-u(t-0.5)</span> <span class="tex-math tex-display">\mathrm{F}\{x(t)\}=\frac{1}{2}\,\mathrm{sa}\Big(\frac{\omega}{4}\Big)+\mathrm{sa}\Big(\frac{\omega}{2}\Big)
\tag*{（6 分）}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math tex-display">x[n]=\sum_{k=0}^{\infty}u[n+1-4k]
\tag*{（2 分）}</span> <span class="tex-math tex-display">Z\{x[n]\}=\sum_{k=0}^{\infty}\frac{z^{1-4k}}{1-z^{-1}}=\frac{z}{(1-z^{-1})(1-z^{-4})}
\tag*{（3 分）}</span> <span class="tex-math">|z|&gt;1</span>（1 分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math tex-display">x[n]=e^{j\frac{2\pi}{N}n}+\frac{j}{2}e^{-j\frac{4\pi}{N}n}-\frac{j}{2}e^{j\frac{4\pi}{N}n}</span> <span class="tex-math tex-display">DFT\{x[n]\}=\sum_{k=0}^{N-1}x[n]e^{-j\frac{2k\pi}{N}n}
\tag*{（2 分）}</span> 根据等比数列性质，显然在 <span class="tex-math">k=1</span> 时，其值为 <span class="tex-math">N</span>，（1 分）</p>
<p><span class="tex-math">k=2</span> 时，其值为 <span class="tex-math">-\dfrac{j}{2}\times N=-\dfrac{N}{2}j</span>，（1 分）</p>
<p><span class="tex-math">k=N-2</span> 时，其值为 <span class="tex-math">\dfrac{j}{2}\times N=\dfrac{N}{2}j</span>，（1 分）</p>
<p>其它所有 <span class="tex-math">k</span> 从 <span class="tex-math">0,\dots,N-1</span> 上的值都是 <span class="tex-math">0</span>（1 分）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math tex-display">\frac{\mathrm{e}^{s}}{s(1+\mathrm{e}^{-s})}=\frac{e^{s}}{s}\sum_{k=0}^{\infty}(-1)^k(e)^{-ks}=\frac{1}{s}\sum_{k=0}^{\infty}(-1)^k(e)^{(1-k)s}
\tag*{（2 分）}</span> <span class="tex-math tex-display">L^{-1}\Big\{\frac{1}{s}\Big\}=u(t)
\tag*{（2 分）}</span> <span class="tex-math tex-display">L^{-1}\{X(s)\}=\sum_{k=0}^{\infty}(-1)^k u(t+1-k)
\tag*{（2 分）}</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math tex-display">\lim_{t\to0^+}x(t)=\lim_{s\to\infty}sx(s)=\frac{s(2s-3)}{s^2+5s+6}=2
\tag*{（3 分）}</span> <span class="tex-math tex-display">\lim_{t\to\infty}x(t)=\lim_{s\to0}sx(s)=\frac{s(2s-3)}{s^2+5s+6}=0
\tag*{（3 分）}</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><span class="tex-math">\mathrm{F}\{x(t)\}=-j\pi\,\mathrm{Sgn}(\omega)</span>（2 分）</p>
<p><span class="tex-math">Y(\omega)=-\pi^2</span>（2 分）</p>
<p><span class="tex-math">y(t)=-\pi^2\delta(t)</span>（2 分）</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（注：答案原文复述的题干为 <span class="tex-math">y[n]+\frac{1}{6}y[n-1]-\frac{1}{3}y[n-2]=x[n]-\frac{1}{2}x[n-1]-3x[n-2]</span>，并要求“写出系统函数”，其中 <span class="tex-math">y[n-1]</span> 项的符号与试卷不同；以下按答案原文转录。） <span class="tex-math tex-display">H(z)=\frac{1-\frac{1}{2}z^{-1}-3z^{-2}}{1+\frac{1}{6}z^{-1}-\frac{1}{3}z^{-2}}
=\frac{(1-2z^{-1})(1+\frac{3}{2}z^{-1})}{(1-\frac{1}{2}z^{-1})(1+\frac{2}{3}z^{-1})}
\tag*{（2 分）}</span> <span class="tex-math tex-display">H(z)=\frac{(1-2z^{-1})(1+\frac{3}{2}z^{-1})}{(1-\frac{1}{2}z^{-1})(1+\frac{2}{3}z^{-1})}</span> 第一项是一个全通系统，具体用 <span class="tex-math">z=1</span>，也就是 <span class="tex-math">\Omega=0</span> 时带入，可得幅频响应为 <span class="tex-math">2</span>（1 分）</p>
<p>第二项是一个高通系统，在 <span class="tex-math">\Omega=0</span>，可得幅频响应为 <span class="tex-math">5</span>，在 <span class="tex-math">\Omega=\pi</span>，可得幅频响应为 <span class="tex-math">1/5</span>（1 分）；</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2016-spring-final-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>画图（1 分），该题直接画出类似的图形都对，注意两个关键点，<span class="tex-math">\Omega=0</span> 和 <span class="tex-math">\Omega=\pi</span>，幅度值要标对，走势大体反应这种走势，其他都不要太关注。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>对左边求傅里叶变换，得： <span class="tex-math tex-display">\begin{aligned}
F\{[x(t)*y(t)]@[x(t)*y(t)]\}&amp;=F\{[x(t)*y(t)]\}\bullet F\{[x(t)*y(t)]\}^{*}\\
&amp;=X(\omega)Y(\omega)X^{*}(\omega)Y^{*}(\omega)\\
&amp;=|X(\omega)|^2|Y(\omega)|^2
\end{aligned}
\tag*{（3 分）}</span> 同理： <span class="tex-math tex-display">F\{[x(t)@x(t)]*[y(t)@y(t)]\}=|X(\omega)|^2|Y(\omega)|^2
\tag*{（3 分）}</span> 由于傅里叶变化的一一对应的特性，显然左边 <span class="tex-math">=</span> 右边。</p>
<p>本题直接在时域做出来也可以。</p>
</dd>
</dl>
<dl class="exam-list">
<dt><span>二、</span></dt>
<dd>
<p>(1) <span class="tex-math tex-display">H(z)=\frac{1+3z^{-1}}{1+0.75z^{-1}+0.125z^{-2}}=\frac{1+3z^{-1}}{(1+0.5z^{-1})(1+0.25z^{-1})}
\tag*{（2 分）}</span> <span class="tex-math">|z|&gt;0.5</span>（1 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2016-spring-final-answers-fig-02.svg" alt="图 2" loading="lazy" /></span> （2 分）
</div>
<p>(2) 对方程的两边分别取单边 Z 变换，并用单边 Z 变换的时移性质（见 (7.2.27) 和 (7.2.28) 式），则有 <span class="tex-math tex-display">Y_u(z)+\frac{3}{4}\big(Y_u(z)z^{-1}+y[-1]\big)+\frac{1}{8}\big(Y_u(z)z^{-2}+y[-1]z^{-1}+y[-2]\big)=X_u(z)+3X_u(z)z^{-1}
\tag*{（2 分）}</span> 整理后得到 <span class="tex-math tex-display">Y_u(z)=\frac{1+3z^{-1}}{1+\frac{3}{4}z^{-1}+\frac{1}{8}z^{-2}}X_u(z)-\frac{\frac{3}{4}y[-1]+\frac{1}{8}y[-2]+\frac{1}{8}y[-1]z^{-1}}{1+\frac{3}{4}z^{-1}+\frac{1}{8}z^{-2}}
\tag*{（2 分）}</span> 上式的第二项需知道 <span class="tex-math">y[-1]</span> 和 <span class="tex-math">y[-2]</span>，而本题已知的是 <span class="tex-math">y[0]</span> 和 <span class="tex-math">y[-1]</span>，为求得 <span class="tex-math">y[-2]</span>，可以用 4.3.3 节介绍的前推方程求得，它为 <span class="tex-math tex-display">y[-2]=8\big(x[0]+3x[-1]-y[0]-(3/4)y[-1]\big)=36</span> 现在用 <span class="tex-math">y[-1]=-6</span>，<span class="tex-math">y[-2]=36</span>，以及 <span class="tex-math">X_u(z)=Z_u\{x[n]\}=1/\big(1-(1/2)z^{-1}\big)</span> 代入 (7.2.61) 式，得到零状态响应和零输入响应的单边 Z 变换为 <span class="tex-math tex-display">Y_{uzs}(s)=\frac{1+3z^{-1}}{1+(3/4)z^{-1}+(1/8)z^{-2}}\cdot\frac{1}{1-(1/2)z^{-1}}
=\frac{1+3z^{-1}}{[1+(1/2)z^{-1}][1+(1/4)z^{-1}][1-(1/2)z^{-1}]}
\tag*{（1 分）}</span> 和 <span class="tex-math tex-display">Y_{uzi}(s)=\frac{-(3/4)(-6)+(1/8)\cdot36+(1/8)(-6)}{1+(3/4)z^{-1}+(1/8)z^{-2}}
=\frac{(3/4)z^{-1}}{[1+(1/2)z^{-1}][1+(1/4)z^{-1}][1-(1/2)z^{-1}]}
\tag*{（1 分）}</span> 分别对它们部分分式展开，得到 <span class="tex-math tex-display">Y_{uzs}(s)=\frac{7/3}{1-\frac{1}{2}z^{-1}}-\frac{5}{1+\frac{1}{2}z^{-1}}+\frac{11/3}{1+\frac{1}{4}z^{-1}}
\tag*{（1 分）}</span> 和 <span class="tex-math tex-display">Y_{uzi}(s)=\frac{3}{1+\frac{1}{4}z^{-1}}-\frac{3}{1+\frac{1}{2}z^{-1}}
\tag*{（1 分）}</span> 分别求单边拉氏反变换，得到零状态响应 <span class="tex-math">y_{zs}[n]</span> 和零输入响应 <span class="tex-math">y_{zi}[n]</span> 如下： <span class="tex-math tex-display">y_{zs}[n]=\frac{7}{3}\Big(\frac{1}{2}\Big)^n u[n]-5\Big(-\frac{1}{2}\Big)^n u[n]+\frac{11}{3}\Big(-\frac{1}{4}\Big)^n u[n]
\tag*{（1 分）}</span> 和 <span class="tex-math tex-display">y_{zi}[n]=3\Big(-\frac{1}{4}\Big)^n-3\Big(-\frac{1}{2}\Big)^n,\quad n\ge0
\tag*{（1 分）}</span></p></div>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>(1) <span class="tex-math tex-display">\begin{align*}
H_1(s)\frac{2}{s+3}&amp;=Y_1(s) \qquad\text{(1)}\\
H_1(s)\frac{2s}{s+3}&amp;=-3Y_1(s)+\frac{1}{s+2} \qquad\text{(2)}\\
H_1(s)&amp;=\frac{1/3}{s+2} \qquad\text{(3)\qquad（3 分）}
\end{align*}</span> <span class="tex-math tex-display">h_1(t)=\frac{1}{3}e^{-2t}u(t)
\tag*{（2 分）}</span> (2) <span class="tex-math tex-display">\tilde{H}(s)=H_1(s)H_2(s)=\frac{k/3}{(s+2)(s-1)}</span> <span class="tex-math tex-display">[X(s)-Y(s)]\frac{k/3}{(s+2)(s-1)}=Y(s)
\tag*{（3 分）}</span> <span class="tex-math tex-display">H(s)=\frac{Y(s)}{X(s)}=\frac{k/3}{s^2+s-2+k/3}
\tag*{（2 分）}</span> (3) 要求所有极点都位于左半平面 <span class="tex-math tex-display">-2+k/3&gt;0</span> <span class="tex-math tex-display">k&gt;6
\tag*{（2 分）}</span></p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>(1) <span class="tex-math tex-display">H(z)=H_0\frac{z^{-2}}{(1+0.5z^{-1})(1-0.5z^{-1})}
\tag*{（2 分）}</span> <span class="tex-math">|z|&gt;0.5</span>（1 分） <span class="tex-math tex-display">H_0\frac{(-1)^{-2}}{(1+0.5(-1)^{-1})(1-0.5(-1)^{-1})}=1
\tag*{（2 分）}</span> <span class="tex-math tex-display">H_0=3/4</span> <span class="tex-math tex-display">H(z)=\frac{3}{4}\,\frac{z^{-2}}{(1+0.5z^{-1})(1-0.5z^{-1})}
\tag*{（1 分）}</span> (2) <span class="tex-math tex-display">y[n]-0.25y[n-2]=3/4\,x[n-2]
\tag*{（2 分）}</span> (3) 有多种组合可能，只要合理，都对</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2016-spring-final-answers-fig-03.svg" alt="图 3" loading="lazy" /></span> （2 分）
</div>
<div class="center">
<p><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2016-spring-final-answers-fig-04.svg" alt="图 4" loading="lazy" /></span> 分</p>
</div>
<p>(4) <span class="tex-math tex-display">h[n]=-3\delta[n]+1.5\Big(\frac{1}{2}\Big)^n u[n]+1.5\Big(-\frac{1}{2}\Big)^n u[n]
\tag*{（3 分）}</span></p></div>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>(1) <span class="tex-math tex-display">F\{\delta(t+k\pi)\}=e^{jk\pi\omega}</span> <span class="tex-math tex-display">f(t)=\sum_{k=-\infty}^{\infty}\delta(t-k\pi)
\tag*{（2 分）}</span> <span class="tex-math">f(t)</span> 就是 <span class="tex-math">T_s=\pi</span> 的冲激串，也就是 <span class="tex-math">\omega_s=2</span></p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2016-spring-final-answers-fig-05.svg" alt="图 5" loading="lazy" /></span> （1 分）
</div>
<p><span class="tex-math tex-display">F(\omega)=\omega_s\sum_{k=-\infty}^{\infty}\delta(\omega-k\omega_s)
\tag*{（1 分）}</span></p></div>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2016-spring-final-answers-fig-06.svg" alt="图 6" loading="lazy" /></span> （1 分）
</div>
<p>注：只要全部画图正确也给分，但是要标记出 <span class="tex-math">T_s=\pi</span>，<span class="tex-math">\omega_s=2</span></p></div>
<p>(2) <span class="tex-math">\omega_M\le1</span>，只写小于也对（2 分）</p>
<p>(3)</p>
<div class="center">
<p><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2016-spring-final-answers-fig-07.svg" alt="图 7" loading="lazy" /></span> （3 分）</p>
</div>
</dd>
</dl>
</div>
