---
title: "2017 年春季学期信号与系统期末试卷"
---

# 2017 年春季学期信号与系统期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/cs/signals-and-systems/2017-spring-final-answers) / [试题+答案](/cs/signals-and-systems/2017-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2017-spring-final.pdf) · [⬇️ 下载 PDF（69 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2017-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2017-spring-final/2017-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2017-spring-final.pdf) · [🗂️ 原合集（第 3-4 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-past-papers-collection.pdf) · [🗂️ 原合集（第 8-12,25-27 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-final-review-2020.pdf)

</div>

## 一、计算以下问题：（每小题 6 分，共 60 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>信号 <span class="tex-math">x(t)</span> 的傅里叶频谱为 <span class="tex-math">X(j\omega)</span>，那么信号 <span class="tex-math">x(t)</span> 的偶分量 <span class="tex-math">x_e(t)</span>、奇分量 <span class="tex-math">x_o(t)</span> 各自的频谱与 <span class="tex-math">X(j\omega)</span> 有什么关系？</p>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>信号 <span class="tex-math">x(t)</span> 为实的因果信号且在 <span class="tex-math">t=0</span> 时不包含 <span class="tex-math">\delta(t)</span> 及其导数项，它的傅里叶频谱按实部虚部表示为 <span class="tex-math">X(j\omega)=R(j\omega)+jI(j\omega)</span>，请问 <span class="tex-math">R(j\omega)</span>、<span class="tex-math">I(j\omega)</span> 各自有何特性？<span class="tex-math">R(j\omega)</span> 与 <span class="tex-math">I(j\omega)</span> 有何联系？</p>
</dd>
<dt><span>3、</span></dt>
<dd>
<p>微分方程 <span class="tex-math">y'(t)+2y(t)=x(t)</span> 描述一个起始松弛的连续时间系统，试求当输入信号 <span class="tex-math">x(t)=\cos(2t)</span>，<span class="tex-math">-\infty&lt;t&lt;\infty</span> 时系统的输出 <span class="tex-math">y(t)</span>。</p>
</dd>
<dt><span>4、</span></dt>
<dd>
<p>信号 <span class="tex-math">x(t)</span> 的傅里叶频谱函数为 <span class="tex-math">X(j\omega)=-j\operatorname{sgn}(\omega)=\begin{cases}-j, &amp; \omega&gt;0\\ j, &amp; \omega&lt;0\end{cases}</span>，试求 <span class="tex-math">x(t)</span>。</p>
</dd>
<dt><span>5、</span></dt>
<dd>
<p>利用傅里叶变换求 <span class="tex-math">\displaystyle\int_0^{\infty}\cos(\omega t)d\omega</span> 的积分值。</p>
</dd>
<dt><span>6、</span></dt>
<dd>
<p>试画出信号 <span class="tex-math">x(t)=\dfrac{\sin(\pi t/2)}{\pi t}+\dfrac{\sin(\pi t/2-\pi)}{\pi t-2\pi}</span> 的幅度频谱曲线 <span class="tex-math">|X(\omega)|</span> 和相位频谱曲线 <span class="tex-math">\varphi(\omega)</span>，并求出对这个信号进行采样的奈奎斯特间隔 <span class="tex-math">T_s</span>。</p>
</dd>
<dt><span>7、</span></dt>
<dd>
<p>试求频率响应为 <span class="tex-math">H(\omega)=\dfrac{\omega^2}{5-\omega^2+2\mathrm{j}\omega}</span> 的连续时间因果 LTI 系统的单位阶跃响应 <span class="tex-math">s(t)</span>。</p>
</dd>
<dt><span>8、</span></dt>
<dd>
<p>已知 <span class="tex-math">X(z)</span> 为序列 <span class="tex-math">x[n]</span> 的 Z 变换，<span class="tex-math">X(z)=Z\{x[n]\}</span>。试求以下序列的 Z 变换，要求用 <span class="tex-math">X(z)</span> 表达：1）<span class="tex-math">x[-n]</span>；2）<span class="tex-math">x^*[n]</span>。</p>
</dd>
<dt><span>9、</span></dt>
<dd>
<p>已知序列 <span class="tex-math">x[n]=r^n\sin(\omega_0n)u[n]</span>，<span class="tex-math">-\infty&lt;n&lt;+\infty</span>。求 <span class="tex-math">x[n]</span> 的 Z 变换 <span class="tex-math">X(z)</span>，并给出相应的收敛域。</p>
</dd>
<dt><span>10、</span></dt>
<dd>
<p>试求信号 <span class="tex-math">x(t)=e^{-\pi t^2}</span> 的自相关函数 <span class="tex-math">R_x(t)</span>、信号 <span class="tex-math">x(t)</span> 的能量 <span class="tex-math">E_x</span> 及其能量谱密度函数 <span class="tex-math">\psi_x(\omega)</span>。可能利用的数学式：<span class="tex-math">\displaystyle\int_0^{\infty}e^{-(t/\tau)^2}dt=\sqrt{\pi}\tau/2</span></p>
</dd>
</dl>
<dl class="exam-list">
<dt><span>二、</span></dt>
<dd>
<p>信号 <span class="tex-math">x(t)=\displaystyle\sum_{k=-\infty}^{\infty}\alpha^{|k|}e^{jk(2\pi/T)t}</span>，<span class="tex-math">0&lt;\alpha&lt;1</span> 通过频率响应 <span class="tex-math">H(\omega)=\begin{cases}1, &amp; |\omega|&lt;W\\ 0, &amp; |\omega|&gt;W\end{cases}</span> 的 LTI 系统。试确定 <span class="tex-math">W</span> 值取多大时，才能确保系统输出信号 <span class="tex-math">y(t)</span> 的平均功率至少是输入信号 <span class="tex-math">x(t)</span> 平均功率的 80%。（10 分）</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>已知 <span class="tex-math">x[n]</span> 是周期为 4 的周期序列，对序列 <span class="tex-math">x[n]</span> 在 <span class="tex-math">0\leqslant n\leqslant 7</span> 做 8 点 DFT 运算，得到 DFT 系数为：<span class="tex-math">X(0)=X(2)=X(4)=X(6)=1</span>，<span class="tex-math">X(1)=X(3)=X(5)=X(7)=0</span>。试求：（共 15 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>周期序列 <span class="tex-math">x[n]</span>，并概画出它的序列图形；（5 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>该周期序列 <span class="tex-math">x[n]</span> 通过单位冲激响应为 <span class="tex-math">h[n]=(-1)^n\dfrac{\sin^2(\pi n/2)}{\pi^2n^2}</span> 的数字滤波器后的输出 <span class="tex-math">y[n]</span>，并概画出它的序列图形。（10 分）</p>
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
</dd>
<dt><span>2.</span></dt>
<dd>
<p>画出该 LTI 系统的幅频响应特性曲线；（2 分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>当输入 <span class="tex-math">x(t)=e^{-2t}u(t)</span> 时，试求系统的零输入响应 <span class="tex-math">y_{zi}(t)</span>，<span class="tex-math">t\geqslant 0</span>、零状态响应 <span class="tex-math">y_{zs}(t)</span>，<span class="tex-math">t\geqslant 0</span>。（8 分）</p>
</dd>
</dl>
</dd>
</dl>
</div>
