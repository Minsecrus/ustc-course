---
title: "2017 年春季学期信号与系统期末试卷及参考解答"
---

# 2017 年春季学期信号与系统期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/cs/signals-and-systems/2017-spring-final) / [答案](/cs/signals-and-systems/2017-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2017-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（116 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2017-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2017-spring-final/2017-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2017-spring-final.pdf) · [🗂️ 原合集（第 3-4 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-past-papers-collection.pdf) · [🗂️ 原合集（第 8-12,25-27 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-final-review-2020.pdf)

</div>

## 一、计算以下问题：（每小题 6 分，共 60 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>信号 <span class="tex-math">x(t)</span> 的傅里叶频谱为 <span class="tex-math">X(j\omega)</span>，那么信号 <span class="tex-math">x(t)</span> 的偶分量 <span class="tex-math">x_e(t)</span>、奇分量 <span class="tex-math">x_o(t)</span> 各自的频谱与 <span class="tex-math">X(j\omega)</span> 有什么关系？</p>
<p><strong>【解答】</strong> <span class="tex-math">x(t)</span> 的频谱 <span class="tex-math">X(j\omega)=R(j\omega)+jI(j\omega)</span>，则 <span class="tex-math">x(t)</span> 偶分量的频谱为 <span class="tex-math">X(j\omega)</span> 的实部 <span class="tex-math">R(j\omega)</span>，<span class="tex-math">x(t)</span> 奇分量的频谱为 <span class="tex-math">X(j\omega)</span> 的虚部 <span class="tex-math">jI(j\omega)</span>。</p>
<p>（考点：奇偶虚实性）</p>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>信号 <span class="tex-math">x(t)</span> 为实的因果信号且在 <span class="tex-math">t=0</span> 时不包含 <span class="tex-math">\delta(t)</span> 及其导数项，它的傅里叶频谱按实部虚部表示为 <span class="tex-math">X(j\omega)=R(j\omega)+jI(j\omega)</span>，请问 <span class="tex-math">R(j\omega)</span>、<span class="tex-math">I(j\omega)</span> 各自有何特性？<span class="tex-math">R(j\omega)</span> 与 <span class="tex-math">I(j\omega)</span> 有何联系？</p>
<p><strong>【解答】</strong> <span class="tex-math">R(j\omega)</span> 具有偶对称性，<span class="tex-math">I(j\omega)</span> 具有奇对称性；</p>
<p>该信号的傅里叶频谱具有实部或虚部自满性，即 <span class="tex-math">R(j\omega)</span> 与 <span class="tex-math">I(j\omega)</span> 可以表示成连续希尔伯特变换关系： <span class="tex-math tex-display">R(j\omega)=I(j\omega)*\frac{1}{\pi\omega}=\frac{1}{\pi}\int_{-\infty}^{\infty}\frac{I(j\sigma)}{\omega-\sigma}d\sigma,\qquad
I(j\omega)=-R(j\omega)*\frac{1}{\pi\omega}=-\frac{1}{\pi}\int_{-\infty}^{\infty}\frac{R(j\sigma)}{\omega-\sigma}d\sigma</span></p>
<p>（考点：奇偶虚实性，希尔伯特变换）</p>
</dd>
<dt><span>3、</span></dt>
<dd>
<p>微分方程 <span class="tex-math">y'(t)+2y(t)=x(t)</span> 描述一个起始松弛的连续时间系统，试求当输入信号 <span class="tex-math">x(t)=\cos(2t)</span>，<span class="tex-math">-\infty&lt;t&lt;\infty</span> 时系统的输出 <span class="tex-math">y(t)</span>。</p>
<p><strong>【解答】</strong> 根据微分方程得到系统函数 <span class="tex-math">H(s)=\dfrac{1}{s+2}</span>。</p>
<p>利用欧拉公式 <span class="tex-math">x(t)=\cos(2t)=0.5(e^{j2t}+e^{-j2t})</span>。</p>
<p>因为 <span class="tex-math">e^{s_0t}\xrightarrow{\ H(s)\ }H(s_0)e^{s_0t}</span>，所以 <span class="tex-math tex-display">y(t)=0.5[H(j2)e^{j2t}+H(-j2)e^{-j2t}]
=0.5\Bigl[\frac{1}{2+j2}e^{j2t}+\frac{1}{2-j2}e^{-j2t}\Bigr]
=\frac{\sqrt{2}}{4}\cos\Bigl(2t-\frac{\pi}{4}\Bigr)</span></p>
<p>（考点：LTI 系统对复指数输入的响应）</p>
</dd>
<dt><span>4、</span></dt>
<dd>
<p>信号 <span class="tex-math">x(t)</span> 的傅里叶频谱函数为 <span class="tex-math">X(j\omega)=-j\operatorname{sgn}(\omega)=\begin{cases}-j, &amp; \omega&gt;0\\ j, &amp; \omega&lt;0\end{cases}</span>，试求 <span class="tex-math">x(t)</span>。</p>
<p><strong>【解答】</strong> （6.10.2 节）利用傅里叶变换的对称性质，或者直接根据表 6.3 得到 <span class="tex-math tex-display">x(t)=\frac{1}{\pi t}</span> 根据例题 5.12， <span class="tex-math tex-display">F(\omega)=\mathcal{F}\{\operatorname{sgn}(t)\}=\int_0^{\infty}e^{-j\omega t}\mathrm{d}t-\int_{-\infty}^{0}e^{-j\omega t}\mathrm{d}t=\frac{2}{j\omega}</span> 对称性质， <span class="tex-math tex-display">f(t)\xrightarrow{\ CFT\ }F(\omega),\qquad F(t)\xrightarrow{\ CFT\ }2\pi f(-\omega)</span> 所以， <span class="tex-math tex-display">\frac{2}{jt}\xrightarrow{\ CFT\ }2\pi\operatorname{sgn}(-\omega)=-2\pi\operatorname{sgn}(\omega)</span></p>
<p>（考点：傅里叶变换的对称性质）</p>
</dd>
<dt><span>5、</span></dt>
<dd>
<p>利用傅里叶变换求 <span class="tex-math">\displaystyle\int_0^{\infty}\cos(\omega t)d\omega</span> 的积分值。</p>
<p><strong>【解答】</strong> <span class="tex-math">\delta(t)\xrightarrow{\ CFT\ }1</span>， <span class="tex-math tex-display">\therefore\ \delta(t)=\frac{1}{2\pi}\int_{-\infty}^{\infty}e^{j\omega t}d\omega=\frac{1}{2\pi}\int_{-\infty}^{\infty}[\cos\omega t+j\sin\omega t]d\omega\qquad\text{（傅里叶反变换公式）}</span> 考虑到 <span class="tex-math">\cos</span> 为偶函数，<span class="tex-math">\sin</span> 为奇函数，所以 <span class="tex-math tex-display">\int_{-\infty}^{\infty}\sin\omega t\,d\omega=0,\quad
\frac{1}{2\pi}\int_{-\infty}^{\infty}\cos\omega t\,d\omega=\delta(t)\ \Rightarrow\ \int_0^{\infty}\cos\omega t\,d\omega=\pi\delta(t)</span></p>
<p>（考点：傅里叶反变换）</p>
</dd>
<dt><span>6、</span></dt>
<dd>
<p>试画出信号 <span class="tex-math">x(t)=\dfrac{\sin(\pi t/2)}{\pi t}+\dfrac{\sin(\pi t/2-\pi)}{\pi t-2\pi}</span> 的幅度频谱曲线 <span class="tex-math">|X(\omega)|</span> 和相位频谱曲线 <span class="tex-math">\varphi(\omega)</span>，并求出对这个信号进行采样的奈奎斯特间隔 <span class="tex-math">T_s</span>。</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">x_0(t)=\dfrac{\sin(\pi t/2)}{\pi t}\xrightarrow{\ CFT\ }X_0(\omega)=u(\omega+\pi/2)-u(\omega-\pi/2)</span>，则有 <span class="tex-math tex-display">\begin{align*}
x(t)=x_0(t)+x_0(t-2)\xrightarrow{\ CFT\ }X(\omega)&amp;=X_0(\omega)+X_0(\omega)\mathrm{e}^{-j2\omega}\\
&amp;=[u(\omega+\pi/2)-u(\omega-\pi/2)](1+\mathrm{e}^{-j2\omega})\\
&amp;=[u(\omega+\pi/2)-u(\omega-\pi/2)](\mathrm{e}^{j\omega}+\mathrm{e}^{-j\omega})\mathrm{e}^{-j\omega}\\
&amp;=2\cos\omega\,\mathrm{e}^{-j\omega}[u(\omega+\pi/2)-u(\omega-\pi/2)]
\end{align*}</span> 所以，<span class="tex-math">|X(\omega)|=2\cos\omega[u(\omega+\pi/2)-u(\omega-\pi/2)]</span>，<span class="tex-math">\varphi(\omega)=e^{-j\omega}</span>（原文如此）。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2017-spring-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2017-spring-final-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p>非零频谱范围为 <span class="tex-math">[-\pi/2,\pi/2]</span>，所以奈奎斯特间隔 <span class="tex-math">T_s=\pi/\omega_M=\dfrac{\pi}{\pi/2}=2</span>。</p>
<p>（考点：时移性质、采样定理）</p>
</dd>
<dt><span>7、</span></dt>
<dd>
<p>试求频率响应为 <span class="tex-math">H(\omega)=\dfrac{\omega^2}{5-\omega^2+2\mathrm{j}\omega}</span> 的连续时间因果 LTI 系统的单位阶跃响应 <span class="tex-math">s(t)</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">H(s)=-s^2\big/\bigl(s^2+2s+5\bigr)</span>， <span class="tex-math tex-display">S(s)=\frac{H(s)}{s}=\frac{-s}{s^2+2s+5}=\frac{-(s+1)+1}{(s+1)^2+2^2}</span> 由 <span class="tex-math tex-display">\cos\omega_0t\,u(t)\xrightarrow{\ LT\ }\frac{s}{s^2+\omega_0^2},\qquad \sin\omega_0t\,u(t)\xrightarrow{\ LT\ }\frac{\omega_0}{s^2+\omega_0^2}</span> 得到 <span class="tex-math tex-display">s(t)=0.5e^{-t}\sin 2t\,u(t)-e^{-t}\cos 2t\,u(t)</span></p>
<p>（考点：单位阶跃响应）</p>
</dd>
<dt><span>8、</span></dt>
<dd>
<p>已知 <span class="tex-math">X(z)</span> 为序列 <span class="tex-math">x[n]</span> 的 Z 变换，<span class="tex-math">X(z)=Z\{x[n]\}</span>。试求以下序列的 Z 变换，要求用 <span class="tex-math">X(z)</span> 表达：1）<span class="tex-math">x[-n]</span>；2）<span class="tex-math">x^*[n]</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
Z\{x[-n]\}&amp;=\sum_{n=-\infty}^{\infty}x[-n]z^{-n}=\sum_{m=-\infty}^{\infty}x[m](z^{-1})^{-m}=X(z^{-1})\\
Z\{x^*[n]\}&amp;=\sum_{n=-\infty}^{\infty}x^*[n]z^{-n}=\Bigl\{\sum_{n=-\infty}^{\infty}x[n](z^*)^{-n}\Bigr\}^*=X^*(z^*)
\end{align*}</span></p>
<p>（考点：Z 变换的对称性质）</p>
</dd>
<dt><span>9、</span></dt>
<dd>
<p>已知序列 <span class="tex-math">x[n]=r^n\sin(\omega_0n)u[n]</span>，<span class="tex-math">-\infty&lt;n&lt;+\infty</span>。求 <span class="tex-math">x[n]</span> 的 Z 变换 <span class="tex-math">X(z)</span>，并给出相应的收敛域。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">x[n]=\frac{1}{2j}(re^{j\omega_0})^nu[n]-\frac{1}{2j}(re^{-j\omega_0})^nu[n]</span> 根据 <span class="tex-math">a^nu[n]\xrightarrow{\ Z\ }\dfrac{1}{1-az^{-1}}</span>，<span class="tex-math">|z|&gt;|a|</span>， <span class="tex-math tex-display">X(z)=\frac{1}{2j}\frac{1}{1-re^{j\omega_0}z^{-1}}-\frac{1}{2j}\frac{1}{1-re^{-j\omega_0}z^{-1}}
=\frac{r(\sin\omega_0)z^{-1}}{1-2r(\cos\omega_0)z^{-1}+r^2z^{-2}},\qquad |z|&gt;r</span></p>
<p>（考点：Z 变换；P236 例 6.11）</p>
</dd>
<dt><span>10、</span></dt>
<dd>
<p>试求信号 <span class="tex-math">x(t)=e^{-\pi t^2}</span> 的自相关函数 <span class="tex-math">R_x(t)</span>、信号 <span class="tex-math">x(t)</span> 的能量 <span class="tex-math">E_x</span> 及其能量谱密度函数 <span class="tex-math">\psi_x(\omega)</span>。可能利用的数学式：<span class="tex-math">\displaystyle\int_0^{\infty}e^{-(t/\tau)^2}dt=\sqrt{\pi}\tau/2</span></p>
<p><strong>【解答】</strong> <span class="tex-math">R_x(t)=x(t)*x^*(-t)=e^{-\pi t^2}*e^{-\pi t^2}</span>。</p>
<p>利用高斯变换对 <span class="tex-math tex-display">e^{-(t/\tau)^2}\xrightarrow{\ CFT\ }\sqrt{\pi}\tau e^{-(\omega\tau/2)^2}\xrightarrow{\ \tau=1/\sqrt{\pi}\ }e^{-\pi t^2}\xrightarrow{\ CFT\ }e^{-\omega^2/4\pi}</span> <span class="tex-math tex-display">R_x(t)=e^{-\pi t^2}*e^{-\pi t^2}\xrightarrow{\ CFT\ }e^{-\omega^2/4\pi}\times e^{-\omega^2/4\pi}=e^{-\omega^2/2\pi}=e^{-(\omega/2)^2(\sqrt{2}/\sqrt{\pi})^2}</span> 取 <span class="tex-math">\tau=\sqrt{2}\big/\sqrt{\pi}</span>，得到 <span class="tex-math tex-display">R_x(t)=\frac{1}{\sqrt{2}}e^{-(\sqrt{\pi}t/\sqrt{2})^2}=\frac{1}{\sqrt{2}}e^{-\frac{\pi}{2}t^2}</span> 能量 <span class="tex-math">E_x=R_x(0)=1\big/\sqrt{2}</span>。</p>
<p>能量谱密度 <span class="tex-math tex-display">\varPsi_x(\omega)=|X(\omega)|^2=[e^{-\omega^2/4\pi}]^2=e^{-\omega^2/2\pi}</span></p>
<p>（考点：高斯函数的傅里叶变换，相关定理，能量谱密度）</p>
</dd>
</dl>
<dl class="exam-list">
<dt><span>二、</span></dt>
<dd>
<p>信号 <span class="tex-math">x(t)=\displaystyle\sum_{k=-\infty}^{\infty}\alpha^{|k|}e^{jk(2\pi/T)t}</span>，<span class="tex-math">0&lt;\alpha&lt;1</span> 通过频率响应 <span class="tex-math">H(\omega)=\begin{cases}1, &amp; |\omega|&lt;W\\ 0, &amp; |\omega|&gt;W\end{cases}</span> 的 LTI 系统。试确定 <span class="tex-math">W</span> 值取多大时，才能确保系统输出信号 <span class="tex-math">y(t)</span> 的平均功率至少是输入信号 <span class="tex-math">x(t)</span> 平均功率的 80%。（10 分）</p>
<p><strong>【解答】</strong> <span class="tex-math">x(t)</span> 的 DFS 为 <span class="tex-math">a_k=\alpha^{|k|}</span>，则 <span class="tex-math">x(t)</span> 的功率 <span class="tex-math tex-display">P_x=\sum_{k=-\infty}^{+\infty}|a_k|^2=\sum_{k=-\infty}^{+\infty}\alpha^{2|k|}=2\sum_{k=0}^{\infty}\alpha^{2k}-1
=\frac{2}{1-\alpha^2}-1=\frac{1+\alpha^2}{1-\alpha^2},\quad 0&lt;\alpha&lt;1</span> <span class="tex-math">x(t)</span> 的频谱 <span class="tex-math">X(j\omega)=\displaystyle\sum_{k=-\infty}^{+\infty}2\pi a_k\delta\Bigl(\omega-k\frac{2\pi}{T}\Bigr)</span>。</p>
<p><span class="tex-math">x(t)</span> 通过带宽为 <span class="tex-math">(-W,W)</span> 的理想低通滤波器，则能通过的最大谐波频率为 <span class="tex-math">N&lt;W\big/\bigl(\frac{2\pi}{T}\bigr)</span>，输出 <span class="tex-math tex-display">Y(j\omega)=\sum_{k=-N}^{N}2\pi a_k\delta\Bigl(\omega-k\frac{2\pi}{T}\Bigr)</span> 对应 <span class="tex-math">y(t)</span> 的功率 <span class="tex-math tex-display">P_Y=\sum_{k=-N}^{N}|a_k|^2=\sum_{k=-N}^{N}\alpha^{2|k|}=2\sum_{k=0}^{N}\alpha^{2k}-1
=2\,\frac{1-\alpha^{2(N+1)}}{1-\alpha^2}-1=\frac{1+\alpha^2-2\alpha^{2(N+1)}}{1-\alpha^2}</span> <span class="tex-math tex-display">\therefore\ \frac{P_Y}{P_x}=\frac{1+\alpha^2-2\alpha^{2(N+1)}}{1+\alpha^2}\geqslant 0.8,\qquad
N\geqslant\frac{\log(1+\alpha^2)-2\log\alpha-1}{2\log\alpha}</span> 取 <span class="tex-math">N_0</span> 为满足条件的最小整数，则 <span class="tex-math">W&gt;2\pi N_0/T</span>。</p>
<p>（考点：帕什瓦尔定理）</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>已知 <span class="tex-math">x[n]</span> 是周期为 4 的周期序列，对序列 <span class="tex-math">x[n]</span> 在 <span class="tex-math">0\leqslant n\leqslant 7</span> 做 8 点 DFT 运算，得到 DFT 系数为：<span class="tex-math">X(0)=X(2)=X(4)=X(6)=1</span>，<span class="tex-math">X(1)=X(3)=X(5)=X(7)=0</span>。试求：（共 15 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>周期序列 <span class="tex-math">x[n]</span>，并概画出它的序列图形；（5 分）</p>
<p><strong>【解答】</strong> 首先通过 IDFT 求解 <span class="tex-math">x[n]</span>，<span class="tex-math">x[n]=IDFT\{X[k]\}=\dfrac{1}{N}\displaystyle\sum_{k=0}^{N-1}X_ke^{j\frac{2k\pi}{N}n}</span>， <span class="tex-math tex-display">\begin{align*}
x[n]&amp;=IDFT\{X[k]\}=\frac{1}{8}\sum_{k=0}^{7}X_ke^{j\frac{2k\pi}{8}n}=\frac{1}{8}[1+e^{j\pi n/2}+(-1)^n+e^{-j\pi n/2}]\\
&amp;=\frac{1}{8}\Bigl[1+(-1)^n+2\cos\frac{\pi n}{2}\Bigr]
\end{align*}</span> 计算得到，<span class="tex-math">x[n]=\begin{cases}0.5, &amp; n=0,4\\ 0, &amp; n\neq 0,4\end{cases}</span>，<span class="tex-math">0\leqslant n\leqslant 7</span>。</p>
<p>进行周期延拓，得到 <span class="tex-math">x[n]=\dfrac{1}{2}\displaystyle\sum_{l=-\infty}^{\infty}\delta[n-4l]</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2017-spring-final-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>该周期序列 <span class="tex-math">x[n]</span> 通过单位冲激响应为 <span class="tex-math">h[n]=(-1)^n\dfrac{\sin^2(\pi n/2)}{\pi^2n^2}</span> 的数字滤波器后的输出 <span class="tex-math">y[n]</span>，并概画出它的序列图形。（10 分）</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">h_1[n]=\frac{\sin(\pi n/2)}{\pi n}\xrightarrow{\ \mathrm{DTFT}\ }H_1(\Omega)=\begin{cases}1, &amp; |\Omega|&lt;\pi/2\\ 0, &amp; |\Omega|&gt;\pi/2\end{cases}</span> <span class="tex-math tex-display">h[n]=(-1)^nh_1^2[n]=e^{j\pi n}h_1[n]\times h_1[n]\xrightarrow{\ \mathrm{DTFT}\ }H(\Omega)</span> 根据卷积性质，<span class="tex-math">H(\Omega)=\dfrac{1}{2\pi}H_1(\Omega)*H_1(\Omega)*\delta(\Omega-\pi)</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2017-spring-final-with-answers-fig-04.svg" alt="图 4" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2017-spring-final-with-answers-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
<p>根据 DFS 的公式 <span class="tex-math">X_k=\dfrac{1}{N}\displaystyle\sum_{k=0}^{N-1}x[n]e^{-j\frac{2k\pi}{N}n}</span> 计算得到，<span class="tex-math">X_k=\dfrac{1}{8}</span>，<span class="tex-math">k=0,\pm1,\cdots</span></p>
<p>所以，<span class="tex-math">x[n]</span> 的 DTFT 为 <span class="tex-math">X(\Omega)=\dfrac{\pi}{4}\displaystyle\sum_{k=-\infty}^{\infty}\delta(\Omega-k\pi/2)</span>， <span class="tex-math tex-display">Y(\Omega)=X(\Omega)H(\Omega)=\frac{\pi}{16}\sum_{k=-\infty}^{\infty}\delta\Bigl[\Omega-(2k-1)\frac{\pi}{2}\Bigr]+\frac{\pi}{8}\sum_{k=-\infty}^{\infty}\delta[\Omega-(2k-1)\pi]</span> 得到 <span class="tex-math">Y_0=0</span>，<span class="tex-math">Y_1=1/32</span>，<span class="tex-math">Y_2=1/16</span>，<span class="tex-math">Y_3=1/32</span>， <span class="tex-math tex-display">y[n]=\frac{1}{4}\sum_{k=0}^{3}Y_ke^{j\frac{2k\pi}{4}n}=\frac{1}{16}e^{j\pi n}+\frac{1}{32}[e^{j\pi n/2}+e^{-j\pi n/2}]
=\frac{1}{16}\Bigl[(-1)^n+2\cos\frac{\pi n}{2}\Bigr]\quad\text{（原文如此）}</span></p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2017-spring-final-with-answers-fig-06.svg" alt="图 6" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>微分方程 <span class="tex-math">y''(t)+5y'(t)+6y(t)=x''(t)-3x'(t)+2x(t)</span> 所描述的因果连续时间系统的起始条件为 <span class="tex-math">y(0_-)=1</span>，<span class="tex-math">y'(0_-)=-1</span>。（共 15 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>试求该微分方程所描述的 LTI 系统的系统函数 <span class="tex-math">H(s)</span>，并画出 <span class="tex-math">H(s)</span> 在 <span class="tex-math">s</span> 平面的零极点分布和收敛域；（5 分）</p>
<p><strong>【解答】</strong> 系统函数 <span class="tex-math tex-display">H(s)=\frac{s^2-3s+2}{s^2+5s+6}=\frac{(s-1)(s-2)}{(s+2)(s+3)}</span> 因为系统因果，所以收敛域为 <span class="tex-math">\mathrm{Re}\{s\}&gt;2</span>（原文如此）。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2017-spring-final-with-answers-fig-07.svg" alt="图 7" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>画出该 LTI 系统的幅频响应特性曲线；（2 分）</p>
<p><strong>【解答】</strong> <span class="tex-math">H(s)=\dfrac{s-2}{s+2}\,\dfrac{s-1}{s+3}</span> 可分为两个一阶系统级联，其中 <span class="tex-math">H_1(s)=\dfrac{s-2}{s+2}</span>，<span class="tex-math">H_2(s)=\dfrac{s-1}{s+3}</span>。</p>
<p>系统 1 为全通系统，系统 2 具有高通特性。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2017-spring-final-with-answers-fig-08.svg" alt="图 8" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>当输入 <span class="tex-math">x(t)=e^{-2t}u(t)</span> 时，试求系统的零输入响应 <span class="tex-math">y_{zi}(t)</span>，<span class="tex-math">t\geqslant 0</span>、零状态响应 <span class="tex-math">y_{zs}(t)</span>，<span class="tex-math">t\geqslant 0</span>。（8 分）</p>
<p><strong>【解答】</strong> 两边作单边 Laplace 变换， <span class="tex-math tex-display">\begin{align*}
&amp;[s^2Y_u(s)-sy(0_-)-y'(0_-)]+5[sY_u(s)-y(0_-)]+6Y_u(s)\\
&amp;\quad=[s^2X_u(s)-sx(0_-)-x'(0_-)]-3[sX_u(s)-x(0_-)]+2X_u(s)
\end{align*}</span> <span class="tex-math">\because x(t)=e^{-2t}u(t)</span>，<span class="tex-math">\therefore x(0_-)=0</span>，<span class="tex-math">x'(0_-)=0</span>。</p>
<p>所以 <span class="tex-math tex-display">Y_u(s)=\frac{s^2-3s+2}{s^2+5s+6}X_u(s)+\frac{sy(0_-)+5y(0_-)+y'(0_-)}{s^2+5s+6}</span> 零输入响应 <span class="tex-math tex-display">Y_{uzi}(s)=\frac{s+4}{s^2+5s+6}=\frac{2}{s+2}+\frac{-1}{s+3},\qquad
y_{zi}(t)=(2e^{-2t}-e^{-3t})u(t)</span> <span class="tex-math">\because X(s)=\dfrac{1}{s+2}</span>，<span class="tex-math">\therefore</span> 零状态响应 <span class="tex-math tex-display">Y_{uzs}(s)=\frac{s^2-3s+2}{s^2+5s+6}\cdot\frac{1}{(s+2)}=\frac{-19}{s+2}+\frac{12}{(s+2)^2}+\frac{20}{s+3}</span> <span class="tex-math tex-display">y_{zs}(t)=(-19e^{-2t}+12te^{-2t}+20e^{-3t})u(t)</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
