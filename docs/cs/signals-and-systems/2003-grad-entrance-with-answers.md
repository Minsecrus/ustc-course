---
title: "2003 年硕士研究生入学考试信号与系统试卷及参考解答"
---

# 2003 年硕士研究生入学考试信号与系统试卷及参考解答

<div class="exam-links">

阅读：[试题](/cs/signals-and-systems/2003-grad-entrance) / [答案](/cs/signals-and-systems/2003-grad-entrance-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2003-grad-entrance-with-answers.pdf) · [⬇️ 下载 PDF（199 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2003-grad-entrance-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2003-grad-entrance/2003-grad-entrance.tex) · [🗂️ 原合集（第 19-29 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-grad-entrance-collection-1997-2006.pdf)

</div>

## 一、试求下列 5 个小题（每小题 15 分，共 75 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>已知差分方程 <span class="tex-math">y[n]-0.5y[n-1]-0.5y[n-2]=x[n]-x[n-3]</span> 和非零起始条件 <span class="tex-math">y[-1]=2</span>，<span class="tex-math">y[-2]=-2</span> 表示的起始不松弛的离散时间因果系统，试用<strong>递推算法</strong>分别计算出在 <span class="tex-math">\delta[n]</span> 输入时，系统的输出 <span class="tex-math">y[n]</span> 中的零输入响应 <span class="tex-math">y_{zi}[n]</span>，<span class="tex-math">n\ge 0</span>，和零状态响应 <span class="tex-math">y_{zs}[n]</span>。<strong>（至少需分别递推计算出 <span class="tex-math">\bm{y_{zi}[n]}</span> 和 <span class="tex-math">\bm{y_{zs}[n]}</span> 的头 4 个序列值）</strong>。</p>
<p><strong>【解答】</strong> 先求零输入响应 <span class="tex-math">y_{zi}[n]</span>，<span class="tex-math">n\ge 0</span>，它是在当前输入 <span class="tex-math">x[n]=0</span> 时，仅有非零起始条件造成的那部分输出，它应满足齐次方程 <span class="tex-math">y_{zi}[n]-0.5y_{zi}[n-1]-0.5y_{zi}[n-2]=0</span>，它的后推方程为 <span class="tex-math tex-display">y_{zi}[n]=0.5\bigl(y_{zi}[n-1]+y_{zi}[n-2]\bigr)\tag*{(1.1-1)\qquad（到此得 3 分）}</span> 由于系统是因果系统，仅有当前输入 <span class="tex-math">x[n]=\delta[n]</span> 造成的零状态响应 <span class="tex-math">y_{zs}[n]=0</span>，<span class="tex-math">n&lt;0</span>，故 <span class="tex-math">y_{zi}[-1]=y[-1]=2</span>，<span class="tex-math">y_{zi}[-2]=y[-2]=-2</span>。用它们并按照后推方程 (1.1-1)，可以逐个递推出 <span class="tex-math">y_{zi}[n]</span>，<span class="tex-math">n\ge 0</span>，按此计算出 <span class="tex-math">y_{zi}[n]</span> 的头 4 个序列值如下：（这一段得 1 分） <span class="tex-math tex-display">\begin{align*}
y_{zi}[0]&amp;=0.5(y_{zi}[-1]+y_{zi}[-2])=0.5(2-2)=0 \tag*{（该值和以下 3 个序列值每个得 1 分）}\\
y_{zi}[1]&amp;=0.5(y_{zi}[0]+y_{zi}[-1])=0.5(0+2)=1\\
y_{zi}[2]&amp;=0.5(y_{zi}[1]+y_{zi}[0])=0.5(1+0)=0.5\\
y_{zi}[3]&amp;=0.5(y_{zi}[2]+y_{zi}[1])=0.5(0.5+1)=0.75\text{，依此类推，计算出 } y_{zi}[4]\text{、}y_{zi}[5]\ \cdots
\end{align*}</span> 再求当前输入 <span class="tex-math">x[n]=\delta[n]</span> 造成的零状态响应 <span class="tex-math">y_{zs}[n]</span>，它就是原差分方程表示的因果 LTI 系统的单位冲激响应，且 <span class="tex-math">y_{zs}[n]=0</span>，<span class="tex-math">n&lt;0</span>，只要用如下后推方程，逐个递推出 <span class="tex-math">y_{zs}[n]</span>，<span class="tex-math">n\ge 0</span>。 <span class="tex-math tex-display">y_{zs}[n]=\delta[n]-\delta[n-2]+0.5\bigl(y_{zs}[n-1]+y_{zs}[n-2]\bigr)\tag*{(1.1-2)\qquad（这一段得 3 分）}</span> （原文如此：题设差分方程右边为 <span class="tex-math">x[n]-x[n-3]</span>。）</p>
<p>由此递推出 <span class="tex-math">y_{zs}[n]</span> 的头 4 个序列值如下：（以下 4 个序列值每个得 1 分） <span class="tex-math tex-display">\begin{align*}
y_{zs}[0]&amp;=\delta[0]-\delta[-2]+0.5(y_{zs}[-1]+y_{zs}[-2])=1-0+0.5(0+0)=1\\
y_{zs}[1]&amp;=\delta[1]-\delta[-1]+0.5(y_{zs}[0]+y_{zs}[-1])=0-0+0.5(1+0)=0.5\\
y_{zs}[2]&amp;=\delta[2]-\delta[0]+0.5(y_{zs}[1]+y_{zs}[0])=0-1+0.5(0.5+1)=-0.25\\
y_{zs}[3]&amp;=\delta[3]-\delta[1]+0.5(y_{zs}[2]+y_{zs}[1])=0-0+0.5(-0.25+0.5)=0.125
\end{align*}</span> 依此类推，计算出 <span class="tex-math">y_{zs}[4]</span>、<span class="tex-math">y_{zs}[5]</span> <span class="tex-math">\cdots</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知连续时间 LTI 系统的单位冲激响应 <span class="tex-math">h(t)=\begin{cases}\bigl|\sin(\pi t/T)\bigr|, &amp; |t|\le T\\ 0, &amp; |t|&gt;T\end{cases}</span>，概画出它的波形，求出系统频率响应 <span class="tex-math">H(\omega)</span>，<strong>概画出它的幅频响应 <span class="tex-math">\bm{|H(\omega)|}</span> 和相频响应 <span class="tex-math">\bm{\varphi(\omega)}</span></strong>。</p>
<p><strong>【解答】</strong> <span class="tex-math">h(t)=\begin{cases}\bigl|\sin(\pi t/T)\bigr|, &amp; |t|\le T\\ 0, &amp; |t|&gt;T\end{cases}</span> 的波形如图 1.1-1 所示，（画对 <span class="tex-math">h(t)</span> 的波形得 2 分）</p>
<p>系统的频率响应 <span class="tex-math">H(\omega)</span>（即 <span class="tex-math">h(t)</span> 的傅里叶变换）可以用多种方法求，这里举出两种方法的求解：</p>
<p>方法 1：对图 1.2-1 所示的 <span class="tex-math">h(t)</span> 波形求它的一次微分 <span class="tex-math">h'(t)</span> 和二次微分 <span class="tex-math">h''(t)</span>，得到 <span class="tex-math">h'(t)</span> 和 <span class="tex-math">h''(t)</span> 的波形分别如图 1.2-2 和图 1.2-3 所示。（画对 <span class="tex-math">h'(t)</span> 和 <span class="tex-math">h''(t)</span> 的波形共得 4 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2003-grad-entrance-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2003-grad-entrance-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2003-grad-entrance-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
<p>由图 1.1-3 可以写出 <span class="tex-math">h''(t)</span> 的表达式如下： <span class="tex-math tex-display">h''(t)=(\pi/T)[\delta(t+T)+2\delta(t)+\delta(t-T)]-(\pi^2/T^2)h(t)\tag*{(1.2-1)\qquad（得 2 分）}</span> 对上式等号两边取傅里叶变换，并利用傅里叶变换的微分性质，则有 <span class="tex-math tex-display">(\mathrm{j}\omega)^2H(\omega)=(\pi/T)[\mathrm{e}^{\mathrm{j}\omega T}+2+\mathrm{e}^{-\mathrm{j}\omega T}]-(\pi^2/T^2)H(\omega)\tag*{(1.2-2)\qquad（得 3 分）}</span> 由上式，进一步可得到 <span class="tex-math tex-display">\begin{align*}
H(\omega)&amp;=\frac{(\pi/T)[\mathrm{e}^{\mathrm{j}\omega T}+2+\mathrm{e}^{-\mathrm{j}\omega T}]}{(\pi/T)^2-\omega^2}
=\frac{(\pi/T)\bigl(\mathrm{e}^{\mathrm{j}\frac{\omega T}{2}}+\mathrm{e}^{-\mathrm{j}\frac{\omega T}{2}}\bigr)^2}{(\pi/T)^2-\omega^2}
=\frac{(\pi/T)\cos^2(\omega T/2)}{(\pi/T)^2-\omega^2}\\
&amp;=\frac{(\pi/T)[1+\cos(\omega T)]}{(\pi/T)^2-\omega^2}\tag*{(1.2-3)\qquad（得 2 分）}
\end{align*}</span></p>
<p>方法 2：<span class="tex-math">h(t)</span> 可以写成如下表达式： <span class="tex-math tex-display">h(t)=\sin\Bigl[\frac{\pi}{T}(t+T)\Bigr]+2\sin\Bigl[\frac{\pi}{T}t\Bigr]+\sin\Bigl[\frac{\pi}{T}(t-T)\Bigr]\tag*{(1.2-4)（写出本式得 2 分）}</span> 由于 <span class="tex-math">\sin(\omega_0t)u(t)\ \xleftrightarrow{\ \ \mathrm{L}\ \ }\ \dfrac{\omega_0}{s^2+\omega_0^2}</span>，<span class="tex-math">\operatorname{Re}\{s\}&gt;0</span>，（写出本式得 3 分）</p>
<p>利用拉氏变换的时移性质，(1.1-4) 式表示的 <span class="tex-math">h(t)</span> 的拉氏变换像函数 <span class="tex-math">H(s)</span> 如下，且 <span class="tex-math">h(t)</span> 是有限持续期的时间函数，<span class="tex-math">H(s)</span> 的收敛域至少是有限 S 平面，即有 <span class="tex-math tex-display">H(s)=\frac{(\pi/T)(\mathrm{e}^{sT}+2+\mathrm{e}^{-sT})}{s^2+(\pi/T)^2}\text{，}\quad s\in\text{有限 S 平面}\tag*{(1.2-5)\qquad（得 3 分）}</span> <span class="tex-math">H(s)</span> 的收敛域包含虚轴，故 <span class="tex-math">h(t)</span> 的傅里叶变换 <span class="tex-math">H(\omega)</span> 为 <span class="tex-math tex-display">\begin{align*}
H(\omega)&amp;=H(s)\Big|_{s=\mathrm{j}\omega}=\frac{(\pi/T)(\mathrm{e}^{\mathrm{j}\omega T}+2+\mathrm{e}^{-\mathrm{j}\omega})}{(\mathrm{j}\omega)^2+(\pi/T)^2}
=\frac{(\pi/T)\cos^2(\omega T/2)}{(\pi/T)^2-\omega^2}\\
&amp;=\frac{(\pi/T)[1+\cos(\omega T)]}{(\pi/T)^2-\omega^2}\tag*{(1.2-6)\qquad（得 3 分）}
\end{align*}</span> 上式的结果与 (1.2-3) 式的结果相同。</p>
<p>说明：还可以用其他方法求 <span class="tex-math">H(\omega)</span>，如果用傅里叶正变换公式，通过积分运算，或者利用傅里叶变换其他性质，只要正确求得与 (1.2-3) 式同样结果，都可得到 10 分。</p>
<p>进一步，由 (1.2-3) 式可以概画出系统的幅频响应 <span class="tex-math">|H(\omega)|</span> 和相频响应 <span class="tex-math">\varphi(\omega)</span> 如下：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2003-grad-entrance-with-answers-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2003-grad-entrance-with-answers-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
<p>（画对 <span class="tex-math">|H(\omega)|</span> 和 <span class="tex-math">\varphi(\omega)</span> 得 2 分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>某数字滤波器的方框图如下图<strong>左图</strong>所示，试求它的系统函数 <span class="tex-math">H(z)</span> 及其收敛域，写出系统零、极点，并回答它是 <strong>IIR</strong>、还是 <strong>FIR</strong> 滤波器？进一步，求出它对下图<strong>右图所示的周期输入信号</strong> <span class="tex-math">\tilde{x}[n]</span> 的响应或输出 <span class="tex-math">y[n]</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2003-grad-entrance-with-answers-fig-06.svg" alt="图 6" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2003-grad-entrance-with-answers-fig-07.svg" alt="图 7" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> 由于离散时间单位延时的系统函数为 <span class="tex-math">z^{-1}</span>，因此，本小题滤波器的系统函数为 <span class="tex-math tex-display">H(z)=1-z^{-1}+z^{-2}-z^{-3}=(1-z^{-1})(1+z^{-2})\text{，}\quad |z|&gt;0\tag*{(1.3-1)}</span> （以上求对得 4 分）</p>
<p>本系统有三个零点，即 <span class="tex-math">z_{1,2}=\pm\mathrm{j}</span> 或 <span class="tex-math">z_{1,2}=\mathrm{e}^{\pm\mathrm{j}\pi/2}</span>，只有一个三阶极点，即 <span class="tex-math">p=0</span>。零、极点分布见图 1.3-1。（零、极点写对或画对得 2 分）</p>
<p>该滤波器是 FIR 滤波器（回答正确得 1 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2003-grad-entrance-with-answers-fig-08.svg" alt="图 8" loading="lazy" /></span></div>
</div>
<p>可以用变换域方法、或者时域方法求解在题图所示 <span class="tex-math">\tilde{x}[n]</span> 输入时的滤波器输出 <span class="tex-math">y[n]</span>。</p>
<p><strong>变换域方法：</strong><span class="tex-math">\tilde{x}[n]</span> 是周期 <span class="tex-math">N=4</span> 的周期序列，它可以如下展开成离散傅里叶级数 <span class="tex-math tex-display">\tilde{x}[n]=1+\cos(\pi n/2)=1+\mathrm{e}^{\mathrm{j}\pi n/2}+\mathrm{e}^{-\mathrm{j}\pi n/2}</span> 由于离散时间 LTI 系统对复指数序列 <span class="tex-math">\mathrm{e}^{\mathrm{j}\Omega_0n}</span> 输入的响应为 <span class="tex-math">\tilde{H}(\Omega_0)\mathrm{e}^{\mathrm{j}\Omega_0n}</span> 或 <span class="tex-math">H(\mathrm{e}^{\mathrm{j}\Omega_0})\mathrm{e}^{\mathrm{j}\Omega_0n}</span>，其中 <span class="tex-math">\tilde{H}(\Omega_0)=H(\mathrm{e}^{\mathrm{j}\Omega_0})</span> 是系统的频率响应，即 Z 平面单位圆上的系统函数，（得 2 分）</p>
<p>由 (1.3-1) 式表示的系统函数及其零、极点可知 <span class="tex-math">H(\mathrm{e}^{\mathrm{j}0})=H(\mathrm{e}^{\pm\mathrm{j}\pi/2})=0</span>，（得 2 分）</p>
<p>因此，滤波器在 <span class="tex-math">\tilde{x}[n]</span> 输入时的输出 <span class="tex-math">y[n]</span> 为 <span class="tex-math tex-display">y[n]=1\times H(\mathrm{e}^{\mathrm{j}0})+0.5\times H(\mathrm{e}^{\mathrm{j}\pi/2})+0.5\times H(\mathrm{e}^{-\mathrm{j}\pi/2})=0\tag*{（得 4 分）}</span></p>
<p><strong>时域方法：</strong>由题图所示的数字滤波器结构或 (1.3-1) 式表示的系统函数，可以求得滤波器的单位冲激响应 <span class="tex-math tex-display">h[n]=\delta[n]-\delta[n-1]+\delta[n-2]-\delta[n-3]\tag*{(1.3-2)\qquad（得 2 分）}</span> 该滤波器在 <span class="tex-math">\tilde{x}[n]</span> 输入时的输出为 <span class="tex-math">y[n]=\tilde{x}[n]*h[n]</span>，它是一个与 <span class="tex-math">\tilde{x}[n]</span> 相同周期的周期序列，可以用列表计算 <span class="tex-math">y[n]=\tilde{x}[n]*h[n]</span>，计算表如下：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">h[n]</span> / <span class="tex-math">\tilde{x}[n]</span></th>
<th style="text-align: center;"><span class="tex-math">\cdots</span></th>
<th style="text-align: center;">0</th>
<th style="text-align: center;">1</th>
<th style="text-align: center;">2</th>
<th style="text-align: center;">1</th>
<th style="text-align: center;">0</th>
<th style="text-align: center;">1</th>
<th style="text-align: center;">2</th>
<th style="text-align: center;">1</th>
<th style="text-align: center;">0</th>
<th style="text-align: center;">1</th>
<th style="text-align: center;">2</th>
<th style="text-align: center;">1</th>
<th style="text-align: center;"><span class="tex-math">\cdots</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">1</span></td>
<td style="text-align: center;"></td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">2</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">2</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">2</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">-1</span></td>
<td style="text-align: center;"></td>
<td style="text-align: center;">0</td>
<td style="text-align: center;"><span class="tex-math">-1</span></td>
<td style="text-align: center;"><span class="tex-math">-2</span></td>
<td style="text-align: center;"><span class="tex-math">-1</span></td>
<td style="text-align: center;">0</td>
<td style="text-align: center;"><span class="tex-math">-1</span></td>
<td style="text-align: center;"><span class="tex-math">-2</span></td>
<td style="text-align: center;"><span class="tex-math">-1</span></td>
<td style="text-align: center;">0</td>
<td style="text-align: center;"><span class="tex-math">-1</span></td>
<td style="text-align: center;"><span class="tex-math">-2</span></td>
<td style="text-align: center;"><span class="tex-math">-1</span></td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">1</span></td>
<td style="text-align: center;"></td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">2</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">2</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">2</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">-1</span></td>
<td style="text-align: center;"></td>
<td style="text-align: center;">0</td>
<td style="text-align: center;"><span class="tex-math">-1</span></td>
<td style="text-align: center;"><span class="tex-math">-2</span></td>
<td style="text-align: center;"><span class="tex-math">-1</span></td>
<td style="text-align: center;">0</td>
<td style="text-align: center;"><span class="tex-math">-1</span></td>
<td style="text-align: center;"><span class="tex-math">-2</span></td>
<td style="text-align: center;"><span class="tex-math">-1</span></td>
<td style="text-align: center;">0</td>
<td style="text-align: center;"><span class="tex-math">-1</span></td>
<td style="text-align: center;"><span class="tex-math">-2</span></td>
<td style="text-align: center;"><span class="tex-math">-1</span></td>
<td style="text-align: center;"></td>
</tr>
</tbody>
</table>
</div>
<p>上表白色表格中每个反对角线行的数值相加就是 <span class="tex-math">y[n]</span> 的响应序列值，由上表至少可以得到 <span class="tex-math">y[n]</span> 的连续 9 个序列值都是零值，而 <span class="tex-math">y[n]</span> 也是周期为 4 的周期序列，故所求的 <span class="tex-math">y[n]=0</span>，<span class="tex-math">-\infty&lt;n&lt;\infty</span>。这一结果与变换域方法求得的结果相同。（得 6 分）</p>
<p>另外，还可以用其他的时域卷积方法，</p>
<p>例如，先得到 (1.3-2) 式，即 <span class="tex-math">h[n]=\delta[n]-\delta[n-1]+\delta[n-2]-\delta[n-3]</span>（得 2 分）</p>
<p>再由题图所示的 <span class="tex-math">\tilde{x}[n]</span> 波形，可写出 <span class="tex-math">\tilde{x}[n]</span> 的表达式为 <span class="tex-math tex-display">\tilde{x}[n]=\sum_{k=-\infty}^{\infty}\bigl(2\delta[n-4k]+\delta[n-4k-1]+\delta[n-4k-3]\bigr)\tag*{(1.3-3)\qquad（得 2 分）}</span> 计算 <span class="tex-math">\tilde{x}[n]</span> 与 <span class="tex-math">h[n]</span> 地卷积，得到 <span class="tex-math">y[n]=\tilde{x}[n]*h[n]=0</span>（得 4 分）</p>
<p>或者，利用卷积和运算的图解法，正确画出必要的有关图形，也可以求得 <span class="tex-math">y[n]=\tilde{x}[n]*h[n]=0</span>（得 8 分）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>试求下图所示序列 <span class="tex-math">x[n]</span> 的 <strong>Z</strong> 变换 <span class="tex-math">X(z)</span>，并概画出 <span class="tex-math">X(z)</span> 的零、极点分布和收敛域。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2003-grad-entrance-with-answers-fig-09.svg" alt="图 9" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> <span class="tex-math">x[n]</span> 可以写成为 <span class="tex-math">x[n]=\displaystyle\sum_{k=0}^{\infty}(-1)^ku[n-4k]</span>（得 3 分）</p>
<p>因为 <span class="tex-math">u[n]\ \xleftrightarrow{\ \ Z\ \ }\ \dfrac{1}{1-z^{-1}}</span>，<span class="tex-math">|z|&gt;1</span>，（得 2 分）</p>
<p>利用 Z 变换的线性性质和时移性质，<span class="tex-math">x[n]</span> 的 Z 变换为 <span class="tex-math tex-display">\begin{align*}
X(z)&amp;=\sum_{k=0}^{\infty}(-1)^k\frac{z^{-4k}}{1-z^{-1}}=\frac{1}{1-z^{-1}}\sum_{k=0}^{\infty}(-z^{-4})^k\\
&amp;=\frac{1}{(1-z^{-1})(1+z^{-4})}\text{，}\quad |z|&gt;1\tag*{(1.4-1)\qquad（得 5 分）}
\end{align*}</span> <span class="tex-math">X(z)</span> 有 4 个一阶复极点 <span class="tex-math">p_i=\mathrm{e}^{\mathrm{j}\frac{(2i-1)}{4}\pi}</span>，<span class="tex-math">i=1,2,3,4</span>，一个一阶实极点 <span class="tex-math">p_5=1</span>；只有一个 5 阶零点 <span class="tex-math">z=0</span>。<span class="tex-math">X(z)</span> 在 Z 平面上的零、极点分布如图 1.4-1 所示。（写对或画对零、极点得 5 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2003-grad-entrance-with-answers-fig-10.svg" alt="图 10" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>可以运用<strong>一个</strong> <span class="tex-math">N</span> 点 <strong>FFT</strong> 程序同时计算两个 <span class="tex-math">N</span> 点的<strong>不同实序列</strong> <span class="tex-math">x_1[n]</span> 和 <span class="tex-math">x_2[n]</span> 的 <strong>DFT</strong> <span class="tex-math">X_1(k)</span> 和 <span class="tex-math">X_2(k)</span>，试简述这一<strong>计算方法和计算框图</strong>，并推导相应的运算公式。</p>
<p><strong>【解答】</strong> 由于 <span class="tex-math">N</span> 点的 FFT 程序可以计算一个 <span class="tex-math">N</span> 点复序列 <span class="tex-math">x[n]</span> 的 DFT 系数 <span class="tex-math">X(k)</span>，因此，用一个 <span class="tex-math">N</span> 点 FFT 程序同时计算两个 <span class="tex-math">N</span> 点实序列 <span class="tex-math">x_1[n]</span> 和 <span class="tex-math">x_2[n]</span> 的 DFT 的方法如下：首先令： <span class="tex-math tex-display">x_1[n]\ \xleftrightarrow{\ \ \mathrm{DFT}\ \ }\ X_1(k)\text{ 和 }x_2[n]\ \xleftrightarrow{\ \ \mathrm{DFT}\ \ }\ X_2(k)\text{，及 }x[n]\ \xleftrightarrow{\ \ \mathrm{DFT}\ \ }\ X(k)</span> ，把两个 <span class="tex-math">N</span> 点实序列 <span class="tex-math">x_1[n]</span> 和 <span class="tex-math">x_2[n]</span> 分别作为实部和虚部，构成一个 <span class="tex-math">N</span> 点复序列 <span class="tex-math">x[n]</span>，即 <span class="tex-math tex-display">x[n]=x_1[n]+\mathrm{j}x_2[n]\tag*{(1.5-1)\qquad（得 1 分）}</span> 根据 DFT 的线性性质，则有 <span class="tex-math tex-display">\begin{align*}
x[n]=x_1[n]+\mathrm{j}x_2[n]\ \xleftrightarrow{\ \ \mathrm{DFT}\ \ }\ X(k)&amp;=\mathrm{DFT}\{x_1[n]\}+\mathrm{j}\times\mathrm{DFT}\{x_2[n]\}\\
&amp;=X_1(k)+\mathrm{j}X_2(k)\tag*{(1.5-2)\qquad（得 2 分）}
\end{align*}</span> 又上式右边可以看出：<span class="tex-math">X_1(k)</span> 是 <span class="tex-math">X(k)</span> 的实部序列，<span class="tex-math">X_2(k)</span> 是 <span class="tex-math">X(k)</span> 的实部序列（原文如此），并根据 DFT 的有关对称性质，可以得到 <span class="tex-math tex-display">\begin{align*}
&amp;X_1(k)=\operatorname{Re}\{X(k)\}=0.5\{X(k)+X^*(N-k)\}\qquad k=0,1,2\cdots N-1\qquad\text{(1.5-3)\qquad（得 4 分）}\\
\text{和}\quad&amp;X_2(k)=\operatorname{Im}\{X(k)\}=-0.5\mathrm{j}\{X(k)-X^*(N-k)\}\qquad k=0,1,2\cdots N-1\qquad\text{(1.5-4)\qquad（得 4 分）}
\end{align*}</span> 上面两式中的上标 <span class="tex-math">*</span> 表示取共轭运算（下同）。</p>
<p>用一个 <span class="tex-math">N</span> 点 FFT 程序同时计算两个 <span class="tex-math">N</span> 点实序列 <span class="tex-math">x_1[n]</span>、<span class="tex-math">x_2[n]</span> 的 DFT <span class="tex-math">X_1(k)</span>、<span class="tex-math">X_2(k)</span> 的计算框图如图 1.5-1 所示。（画对得 4 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2003-grad-entrance-with-answers-fig-11.svg" alt="图 11" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</div>

## 二、（共 20 分）

<div class="exam-body" v-pre>
<p>某个稳定的连续时间 LTI 系统的系统函数为 <span class="tex-math">H(s)=\dfrac{3s-0.5}{(s^2+0.5s-1.5)\mathrm{e}^{2s}}</span>，</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>试确定其收敛域和零、极点分布，并求出该系统的单位冲激响应 <span class="tex-math">h(t)</span>；（10 分）</p>
<p><strong>【解答】</strong> 该稳定 LTI 系统的系统函数为 <span class="tex-math">H(s)=\dfrac{3s-0.5}{(s-1)(s+1.5)}\mathrm{e}^{-2s}</span>，它的零、极点如图 2.1-1 所示，由于系统稳定，系统函数的收敛域必须包含虚轴，故 <span class="tex-math">H(s)</span> 的收敛域 <span class="tex-math">R_h</span> 为图 2.1-1 中灰色区域，即 <span class="tex-math">-1.5&lt;\operatorname{Re}\{s\}&lt;1</span>。（到此得 3 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2003-grad-entrance-with-answers-fig-12.svg" alt="图 12" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2003-grad-entrance-with-answers-fig-13.svg" alt="图 13" loading="lazy" /></span></div>
</div>
<p>系统的单位冲激响应 <span class="tex-math">h(t)</span> 是 <span class="tex-math">\{H(s),\ R_h\}</span> 的反拉氏变换可以写成 <span class="tex-math tex-display">H(s)=H_0(s)\mathrm{e}^{-2s}\text{，}\ -1.5&lt;\operatorname{Re}\{s\}&lt;1\text{ 其中，}\mathrm{e}^{-2s}\text{ 的反拉氏变换是 }\delta(t-2)\text{，}\tag*{（得 1 分）}</span> <span class="tex-math">H_0(s)=\dfrac{3s-0.5}{(s-1)(s+1.5)}</span>，<span class="tex-math">-1.5&lt;\operatorname{Re}\{s\}&lt;1</span> 的反拉氏变换 <span class="tex-math">h_0(t)</span> 可以用部分分式展开法求， <span class="tex-math tex-display">\begin{align*}
H_0(s)&amp;=\Bigl\{\frac{3s-0.5}{(s-1)(s+1.5)},\quad -1.5&lt;\operatorname{Re}\{s\}&lt;1\Bigr\}\\
&amp;=\Bigl\{\frac{1}{s-1}+\frac{2}{s-1.5},\quad -1.5&lt;\operatorname{Re}\{s\}&lt;1\Bigr\}\quad\text{（原文如此）}\\
&amp;=\Bigl\{\frac{1}{s-1},\quad \operatorname{Re}\{s\}&lt;1\Bigr\}+\Bigl\{\frac{2}{s+1.5},\quad 1.5&lt;\operatorname{Re}\{s\}\Bigr\}\tag*{（得 3 分）}
\end{align*}</span> 利用拉氏变换对： <span class="tex-math tex-display">\mathrm{e}^{-at}u(t)\ \xleftrightarrow{\ \ \mathrm{L}\ \ }\ \frac{1}{s+a},\quad \operatorname{Re}\{s\}&gt;-a
\qquad\text{和}\qquad
-\mathrm{e}^{-at}u(-t)\ \xleftrightarrow{\ \ \mathrm{L}\ \ }\ \frac{1}{s+a},\quad \operatorname{Re}\{s\}&lt;-a</span> 可以求得 <span class="tex-math">h_0(t)=2\mathrm{e}^{-1.5t}u(t)-\mathrm{e}^{t}u(-t)</span>（得 2 分）</p>
<p>再利用拉氏变换的时域卷积性质，求得 <span class="tex-math tex-display">h(t)=h_0(t)*\delta(t-2)=2\mathrm{e}^{-1.5(t-2)}u(t-2)-\mathrm{e}^{t-2}u(-t+2)\tag*{(2.1-1)\qquad（得 1 分）}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>该系统<strong>因果（或能实现）</strong>吗？若不能实现，请设计一个与它的幅度频率特性完全相同的连续时间因果稳定滤波器，画出其用连续时间相加器、数乘器和积分器的并联实现结构的方框图或信号流图，并写出其微分方程表示。（10 分）</p>
<p><strong>【解答】</strong> 由 (2.1-1) 式可知，<span class="tex-math">h(t)\ne 0</span>，<span class="tex-math">t&lt;0</span>，故这个连续时间 LTI 系统非因果，也就不可能用三种连续时间基本单元（相加器、数乘器和积分器）来实现。（得 1 分）</p>
<p>只要把图 2.1-1 中的 <span class="tex-math">s=1</span> 的一阶极点移到 <span class="tex-math">s=-1</span>，收敛域改成 <span class="tex-math">\operatorname{Re}\{s\}&gt;1</span>，如图 2.1-2 所示，就设计出与原系统幅频特性完全相同、且既因果又稳定，这个因果稳定滤波器的系统函数为 <span class="tex-math tex-display">H_1(s)=\frac{3s-0.5}{(s+1)(s+1.5)}\text{，}\quad \operatorname{Re}\{s\}&gt;1\tag*{(2.1-2)\qquad（得 3 分）}</span> 为了要把 <span class="tex-math">H_1(s)</span> 用并联结构实现，需将上式的 <span class="tex-math">H_1(s)</span> 部分分式展开成 <span class="tex-math tex-display">H_1(s)=\frac{10}{s+1.5}-\frac{7}{s+1}\tag*{(2.1-3)\qquad（得 2 分）}</span> 按照上式，本小题所要求的滤波器用连续时间数乘器、相加器和经济区（原文如此）组成的并联结构实现的，方框图或信号流图分别如图 2.2-1 或图 2.2-2 所示，（只要画对其中一个得 4 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2003-grad-entrance-with-answers-fig-14.svg" alt="图 14" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2003-grad-entrance-with-answers-fig-15.svg" alt="图 15" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</div>

## 三、试求下列两小题（共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>某连续时间系统的输入输出信号变换关系为 <span class="tex-math">y(t)=\displaystyle\int_0^1x(t-\tau)\,\mathrm{d}\tau</span>，试确定该系统是否线性？是否时不变？是否因果？是否稳定？若是线性时不变系统，试求出它的单位冲激响应 <span class="tex-math">h(t)</span>，并概画出 <span class="tex-math">h(t)</span> 的波形。（9 分）</p>
<p><strong>【解答】</strong> 系统输入输出关系可写为 <span class="tex-math tex-display">y(t)=\int_0^1x(t-\tau)\,\mathrm{d}\tau=\int_{-\infty}^{\infty}[u(\tau)-u(\tau-1)]x(t-\tau)\,\mathrm{d}\tau=x(t)*[u(t)-u(t-1)]\tag*{（得 3 分）}</span> 因此，它是一个 LTI 系统，即既满足线性，又满足时不变性，（得 2 分）</p>
<p>且这个 LTI 系统的单位冲激响应 <span class="tex-math">h(t)=u(t)-u(t-1)</span>，（得 1 分）</p>
<p>其波形如图 3.1-1 所示，（波形画对得 1 分）</p>
<p>由于 <span class="tex-math">h(t)=0</span>，<span class="tex-math">t&lt;0</span>，故它是因果的 LTI 系统。（得 1 分）</p>
<p>由图 3.1-1 可知，<span class="tex-math">h(t)</span> 绝对可积，故它是稳定的 LTI 系统。（得 1 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2003-grad-entrance-with-answers-fig-16.svg" alt="图 16" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>现已知该系统的输入为 <span class="tex-math">x(t)=\displaystyle\sum_{n=0}^{\infty}(-1)^nx_0(t-2n)</span>，其中 <span class="tex-math">x_0(t)=\begin{cases}\sin\pi t, &amp; 0\le t\le 1\\ 0, &amp; t&lt;0,\ t&gt;1\end{cases}</span>，试用<strong>时域卷积的方法</strong>求出系统的输出 <span class="tex-math">y(t)</span>，并概画出 <span class="tex-math">x(t)</span> 和 <span class="tex-math">y(t)</span> 的波形。（11 分）</p>
<p><strong>【解答】</strong> 已知系统的输入 <span class="tex-math">x(t)</span> 为 <span class="tex-math tex-display">x(t)=\sum_{n=0}^{\infty}(-1)^nx_0(t-2n)\text{，其中 }x_0(t)=\begin{cases}\sin\pi t, &amp; 0\le t\le 1\\ 0, &amp; t&lt;0,\ t&gt;1\end{cases}</span> 它的波形如图 3.2-1 所示。（波形画对得 2 分）<span class="tex-math">x(t)</span> 通过该系统的输出为 <span class="tex-math tex-display">y(t)=x(t)*h(t)=x(t)*[u(t)-u(t-1)]=x(t)*u(t)-x(t)*u(t-1)\tag*{(3.2-1)\qquad（得 2 分）}</span> 令：<span class="tex-math">y_0(t)=x(t)*u(t)=\displaystyle\int_{-\infty}^{t}x(\tau)\,\mathrm{d}\tau</span>（上式得 1 分）</p>
<p>它的波形如图 3.2-2 所示（波形画对得 1 分）</p>
<p>且有，<span class="tex-math">x(t)*u(t-1)=y_0(t-1)</span>（上式得 1 分）</p>
<p>因此，系统输出 <span class="tex-math">y(t)</span> 可表示为 <span class="tex-math">y(t)=y_0(t)-y_0(t-1)</span>，<span class="tex-math">y(t)</span> 的波形如图 3.2-3 所示（波形画对得 2 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2003-grad-entrance-with-answers-fig-17.svg" alt="图 17" loading="lazy" /></span></div>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2003-grad-entrance-with-answers-fig-18.svg" alt="图 18" loading="lazy" /></span></div>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2003-grad-entrance-with-answers-fig-19.svg" alt="图 19" loading="lazy" /></span></div>
</div>
<p><span class="tex-math">y(t)</span> 可写成 <span class="tex-math">y(t)=\dfrac{1}{\pi}\displaystyle\sum_{k=0}^{\infty}(-1)^k(1-\cos\pi t)\bigl[u(t-2k)-u(t-2k-2)\bigr]</span>（得 2 分）</p>
</dd>
</dl>
</div>

## 四、（共 35 分）

<div class="exam-body" v-pre>
<p>两个连续时间<strong>实能量受限</strong>信号 <span class="tex-math">x_1(t)</span> 和 <span class="tex-math">x_2(t)</span>，已知 <span class="tex-math">x_1(t)</span> 的最高频率分量为 2000 Hz，<span class="tex-math">x_2(t)</span> 的最高频率分量为 1000 Hz。对于如下 <span class="tex-math">y_i(t)</span>，<span class="tex-math">i=1,2,3,4</span>，试求：</p>
<p>a)  <span class="tex-math">y_1(t)=x_1(t)x_2(t)</span>b)  <span class="tex-math">y_2(t)=x_1(t)+x_2(t)\cos(6000\pi t)</span></p>
<p>c)  <span class="tex-math">y_3(t)=R_{x_1x_2}(t)</span>，即 <span class="tex-math">y_3(t)</span> 是 <span class="tex-math">x_1(t)</span> 和 <span class="tex-math">x_2(t)</span> 的互相关函数</p>
<p>d)  <span class="tex-math">y_4(t)=[x_1(t)*h_0(t)]\cos(8000\pi t)+x_2(t)\sin(8000\pi t)</span>，其中 <span class="tex-math">h(t)=\begin{cases}4000, &amp; |t|&lt;0.125\,\mathrm{ms}\\ 0, &amp; |t|&gt;0.125\,\mathrm{ms}\end{cases}</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>若 <span class="tex-math">y_i(t)</span>，<span class="tex-math">i=1,2,3,4</span>，分别用周期冲激串抽样，试确定为确保它们不产生混叠（即临界抽样），各自的<strong>最大抽样间隔</strong> <span class="tex-math">T_{i\max}</span>，<span class="tex-math">i=1,2,3,4</span>，是多少 ms。（18 分）</p>
<p><strong>【解答】</strong> 令：<span class="tex-math">x_1(t)</span> 和 <span class="tex-math">x_2(t)</span> 的带限频谱分别为 <span class="tex-math">X_1(\omega)</span> 和 <span class="tex-math">X_2(\omega)</span>，且有 <span class="tex-math">X_1(\omega)=0</span>，<span class="tex-math">|\omega|&gt;2\pi f_{M1}</span>，和 <span class="tex-math">X_2(\omega)=0</span>，<span class="tex-math">|\omega|&gt;2\pi f_{M2}</span>，其中，<span class="tex-math">f_{M1}=2000</span> Hz，和 <span class="tex-math">f_{M2}=1000</span> Hz，</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2003-grad-entrance-with-answers-fig-20.svg" alt="图 20" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2003-grad-entrance-with-answers-fig-21.svg" alt="图 21" loading="lazy" /></span></div>
</div>
<p>在本题下面的解题中，假设 <span class="tex-math">X_1(\omega)</span> 和 <span class="tex-math">X_2(\omega)</span> 分别具有图 4.1-1 所示的三角和半圆形频谱。</p>
<p>a) 对于 <span class="tex-math">y_1(t)=x_1(t)x_2(t)</span>，根据傅里叶变换的频域卷积性质，它的频谱 <span class="tex-math">Y_1(\omega)</span> 也是带限频谱， <span class="tex-math tex-display">Y_1(\omega)=(1/2\pi)X_1(\omega)*X_2(\omega)=0\text{，}\ |\omega|&gt;2\pi(f_{M1}+f_{M2})=6000\pi\tag*{(4.1-1)\qquad（得 2 分）}</span> 因此，对 <span class="tex-math">y_1(t)</span> 抽样不产生混叠的最大抽样间隔 <span class="tex-math">T_{1\max}=1/(2\times 3000)=1/6</span> ms（得 1 分）</p>
<p>b) 对于 <span class="tex-math">y_2(t)=x_1(t)+x_2(t)\cos(6000\pi t)</span>，它的傅里叶变换 <span class="tex-math">Y_2(\omega)</span> 为 <span class="tex-math tex-display">Y_2(\omega)=X_1(\omega)+0.5[X_2(\omega+6000\pi)+X_2(\omega-6000\pi)]\tag*{(4.1-2)\qquad（得 1 分）}</span> 它的频谱 <span class="tex-math">Y_2(\omega)</span> 也是带限的，如图 4.1-2 所示。（<span class="tex-math">Y_2(\omega)</span> 画对得 1 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2003-grad-entrance-with-answers-fig-22.svg" alt="图 22" loading="lazy" /></span></div>
</div>
<p>并有 <span class="tex-math tex-display">Y_2(\omega)=0\text{，}\ |\omega|&gt;2\pi(3000+f_{M2})=8000\pi\tag*{(4.1-3)\qquad（得 1 分）}</span> 因此，对 <span class="tex-math">y_2(t)</span> 抽样不产生混叠的最大抽样间隔 <span class="tex-math">T_{2\max}=1/(2\times 4000)=0.125</span> ms（得 1 分）</p>
<p>c) 对于 <span class="tex-math">y_3(t)=R_{x_1x_2}(t)</span>，它的傅里叶变换 <span class="tex-math">Y_3(\omega)</span> 为 <span class="tex-math tex-display">Y_3(\omega)=X_1(\omega)X_2^*(\omega)\tag*{(4.1-4)\qquad（得 2 分）}</span> 由于 <span class="tex-math">X_2^*(\omega)</span> 不改变频谱的宽度，且两个相互重叠的带限频谱相乘，由窄的宽度决定，故 <span class="tex-math tex-display">Y_3(\omega)=0\text{，}\ |\omega|&gt;2\pi f_{M2}=2000\pi\tag*{(4.1-5)\qquad（得 1 分）}</span> 因此，对 <span class="tex-math">y_3(t)</span> 抽样不产生混叠的最大抽样间隔 <span class="tex-math">T_{3\max}=1/(2\times 1000)=0.5</span> ms（得 1 分）</p>
<p>d) 对于 <span class="tex-math">y_4(t)=[x_1(t)*h_0(t)]\cos(8000\pi t)+x_2(t)\sin(8000\pi t)</span>，</p>
<p>其中，令：<span class="tex-math">x_0(t)=x_1(t)*h(t)</span>，根据傅里叶变换的时域卷积性质，<span class="tex-math">x_0(t)</span> 的频谱为</p>
<p><span class="tex-math">X_0(\omega)=X_1(\omega)H(\omega)</span>，其中 <span class="tex-math">H(\omega)=\mathrm{Sa}(0.25\times 10^{-3}\omega)</span> 是 <span class="tex-math">h(t)</span> 的傅里叶变换，（得 1 分）</p>
<p><span class="tex-math">H(\omega)</span> 和 <span class="tex-math">X_0(\omega)</span> 分别如图 4.1-3 和图 4.1-4 所示。（<span class="tex-math">H(\omega)</span> 和 <span class="tex-math">X_0(\omega)</span> 画对得 1 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2003-grad-entrance-with-answers-fig-23.svg" alt="图 23" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2003-grad-entrance-with-answers-fig-24.svg" alt="图 24" loading="lazy" /></span></div>
</div>
<p>由此，并根据傅里叶变换的调制性质，<span class="tex-math">y_4(t)</span> 的 <span class="tex-math">Y_4(\omega)</span> 为（下式写对得 2 分） <span class="tex-math tex-display">Y_4(\omega)=0.5[X_0(\omega+8000\pi)+X_0(\omega-8000\pi)]+\mathrm{j}[X_2(\omega+8000\pi)-X_2(\omega+8000\pi)]\tag*{(4.1-6)}</span> 上式中的实部和虚部分别如图 4.1-5 和图 4.1-6 所示，（画对得 1 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2003-grad-entrance-with-answers-fig-25.svg" alt="图 25" loading="lazy" /></span></div>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2003-grad-entrance-with-answers-fig-26.svg" alt="图 26" loading="lazy" /></span></div>
</div>
<p>它们都是带限的带通频谱。因此，<span class="tex-math">y_4(t)</span> 是一个带限的带通调制信号，在 2000 Hz 到 6000 Hz 之外没有谱分量，即 <span class="tex-math tex-display">Y_4(\omega)=0\text{，}\ |\omega|&lt;4000\pi\text{ 和 }|\omega|&gt;12000\pi\tag*{(4.1-7)\qquad（得 1 分）}</span> 根据带通抽样定理，对 <span class="tex-math">y_4(t)</span> 抽样不产生混叠的最大抽样间隔为 <span class="tex-math tex-display">T_{4\max}=\pi/8000\pi=0.125\ \mathrm{ms}\tag*{(4.1-8)\qquad（得 1 分）}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>若对 <span class="tex-math">y_i(t)</span>，<span class="tex-math">i=1,2,3</span>，分别用上述各自求得的 <span class="tex-math">T_{i\max}</span> 进行周期冲激串抽样，得到各自的已抽样信号 <span class="tex-math">y_{1\mathrm{P}}(t)</span>、<span class="tex-math">y_{2\mathrm{P}}(t)</span> 和 <span class="tex-math">y_{3\mathrm{P}}(t)</span>。试问：你能从 <span class="tex-math">y_{i\mathrm{P}}(t)</span>，<span class="tex-math">i=1,2,3</span> 中，分别<strong>同时无失真地恢复出</strong> <span class="tex-math">x_1(t)</span> 和 <span class="tex-math">x_2(t)</span> 吗？对于能无失真恢复的 <span class="tex-math">y_{i\mathrm{P}}(t)</span>，试画出由它们分别恢复出 <span class="tex-math">x_1(t)</span> 和 <span class="tex-math">x_2(t)</span> 的<strong>无失真变种</strong>的系统框图。（9 分）</p>
<p><strong>【解答】</strong> 对 <span class="tex-math">y_i(t)</span> 进行临界抽样，得到 <span class="tex-math">y_{i\mathrm{P}}(t)</span> 和它们的频谱 <span class="tex-math">Y_{i\mathrm{P}}(\omega)</span>，<span class="tex-math">i=1,2,3</span>，如下： <span class="tex-math tex-display">y_{i\mathrm{P}}(t)=y_i(t)\sum_{n=-\infty}^{\infty}\delta(t-nT_{i\max})\quad\text{和}\quad Y_{i\mathrm{P}}(t)=\frac{1}{T_{i\max}}\sum_{k=-\infty}^{\infty}Y_i\Bigl\{\omega-k\frac{2\pi}{T_{i\max}}\Bigr\}\tag*{(4.2-1)\quad（得 1 分）}</span> 因此，都能用理想低通滤波器，从 <span class="tex-math">y_{i\mathrm{P}}(t)</span> 中无失真地恢复出 <span class="tex-math">y_i(t)</span>，<span class="tex-math">i=1,2,3</span>，（得 1 分）</p>
<p>a) 对于由 <span class="tex-math">y_{1\mathrm{P}}(t)</span> 恢复出的 <span class="tex-math">y_1(t)</span>，由于 <span class="tex-math">y_1(t)=x_1(t)x_2(t)</span> 和 <span class="tex-math">Y_1(\omega)=(1/2\pi)X_1(\omega)*X_2(\omega)</span>，无论从时域或从频域上看，都无法从 <span class="tex-math">y_1(t)</span> 恢复出 <span class="tex-math">x_1(t)</span> 和 <span class="tex-math">x_2(t)</span> 或它们的无失真变种，因此，不能从 <span class="tex-math">y_{1\mathrm{P}}(t)</span> 中分别无失真地恢复出 <span class="tex-math">x_1(t)</span> 和 <span class="tex-math">x_2(t)</span>。（得 1 分）</p>
<p>b) 对于由 <span class="tex-math">y_{2\mathrm{P}}(t)</span> 恢复出的 <span class="tex-math">y_2(t)</span>，由图 4.1-2 中 <span class="tex-math">y_2(t)</span> 的频谱 <span class="tex-math">Y_2(\omega)</span> 看出，可以从 <span class="tex-math">y_2(t)</span> 中分别恢复出 <span class="tex-math">x_1(t)</span> 和 <span class="tex-math">x_2(t)</span>，因此能从 <span class="tex-math">y_{2\mathrm{P}}(t)</span> 中分别无失真地恢复出 <span class="tex-math">x_1(t)</span> 和 <span class="tex-math">x_2(t)</span>。（得 1 分）</p>
<p>采用的方法如图 4.2-1 所示。</p>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2003-grad-entrance-with-answers-fig-27.svg" alt="图 27" loading="lazy" /></span></div>
</div>
<div class="minipage">
<p>在图 4.2-1 中： <span class="tex-math tex-display">\begin{gather*}
H_{L0}(\omega)=\begin{cases}T_{2\max} &amp; |\omega|&lt;8000\pi\\ 0 &amp; |\omega|&gt;8000\pi\end{cases}\\
H_{L0}(\omega)=\begin{cases}1 &amp; |\omega|&lt;4000\pi\\ 0 &amp; |\omega|&gt;4000\pi\end{cases}\\
H_{L0}(\omega)=\begin{cases}2 &amp; |\omega|&lt;2000\pi\\ 0 &amp; |\omega|&gt;2000\pi\end{cases}
\end{gather*}</span></p>
</div>
<div class="center">
<p>（图 4.2-1 画对和右边三式写对得 4 分）</p>
</div>
<p>c) 对于由 <span class="tex-math">y_{3\mathrm{P}}(t)</span> 恢复出的 <span class="tex-math">y_3(t)</span>，由于 <span class="tex-math">y_3(t)=R_{x_1x_2}(t)</span>，或者 <span class="tex-math">Y_3(\omega)=X_1(\omega)X_2^*(\omega)</span>，无论从时域或从频域上看，都无法从 <span class="tex-math">y_3(t)</span> 恢复出 <span class="tex-math">x_1(t)</span> 和 <span class="tex-math">x_2(t)</span> 或它们的无失真变种，因此，也不能从 <span class="tex-math">y_{3\mathrm{P}}(t)</span> 中分别无失真地恢复出 <span class="tex-math">x_1(t)</span> 和 <span class="tex-math">x_2(t)</span>。（得 1 分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>若对 <span class="tex-math">y_4(t)</span> 用 1. 小题确定的 <span class="tex-math">T_{4\max}</span> 进行周期冲激串抽样，得到的已抽样信号 <span class="tex-math">y_{4\mathrm{P}}(t)</span> 会出现什么情况？试从<strong>时域</strong>（即 <span class="tex-math">y_{4\mathrm{P}}(t)</span> 的波形或表达式），或者从<strong>频域</strong>（即 <span class="tex-math">y_{4\mathrm{P}}(t)</span> 的频谱 <span class="tex-math">Y_{4\mathrm{P}}(\omega)</span>），说明其原因。为避免出现这样的问题（即为了在对 <span class="tex-math">y_4(t)</span> 抽样的同时，必须在其已抽样信号中<strong>同时无失真地保存</strong> <span class="tex-math">x_1(t)</span> 和 <span class="tex-math">x_2(t)</span> 的信息），请说明你可用什么方法来避免这一问题。（8 分）</p>
<p><strong>【解答】</strong> 对于 <span class="tex-math">y_4(t)=[x_1(t)*h_0(t)]\cos(8000\pi t)+x_2(t)\sin(8000\pi t)</span>，采用 (4.1-8) 式 <span class="tex-math">T_{4\max}=0.125</span> ms 抽样不会发生抽样可能产生的混叠现象，但是，按照 (4.1-8) 式，无论从 <span class="tex-math">y_{4\mathrm{P}}(t)</span> 或其频谱 <span class="tex-math">Y_{4\mathrm{P}}(\omega)</span> 上看，已抽样信号 <span class="tex-math">y_{4\mathrm{P}}(t)</span> 中只包含了 <span class="tex-math">x_1(t)</span> 的全部信息，而 <span class="tex-math">x_2(t)</span> 的信息全部丢失了。（得 2 分）</p>
<p>从时域得出上述结论的理由为：<span class="tex-math">y_{4\mathrm{P}}(t)</span> 可写成 <span class="tex-math tex-display">\begin{align*}
y_{4\mathrm{P}}(t)&amp;=\{[x_1(t)*h_0(t)]\cos(8000\pi t)+x_2(t)\sin(8000\pi t)\}\sum_{n=-\infty}^{\infty}\delta(t-nT_{4\max})\\
&amp;=[x_1(t)*h_0(t)]\cos(8000\pi t)\sum_{n=-\infty}^{\infty}\delta(t-nT_{4\max})+x_2(t)\sin(8000\pi t)\sum_{n=-\infty}^{\infty}\delta(t-nT_{4\max})\\
&amp;=[x_1(t)*h_0(t)]\cos(8000\pi t)\sum_{n=-\infty}^{\infty}\delta(t-nT_{i\max})\tag*{(4.2-2)\qquad（得 2 分）}
\end{align*}</span> 因为，当 <span class="tex-math">T_{4\max}=0.125</span> ms 时，<span class="tex-math">\sin(8000\pi t)\displaystyle\sum_{n=-\infty}^{\infty}\delta(t-nT_{4\max})=0</span></p>
<p><strong>或从频域上</strong>，按照 (4.1-8) 式，利用上面图 4.1-5 和图 4.1-6 中画出的 <span class="tex-math">Y_4(\omega)</span> 的实部和虚部，可以画出 <span class="tex-math">Y_{4\mathrm{P}}(\omega)</span>，<span class="tex-math">Y_4(\omega)</span> 的实部经抽样后如图 4.2-2 所示，而 <span class="tex-math">Y_4(\omega)</span> 的虚部经抽样后全部抵消成为零。因此，图 4.2-2 所示的计算 <span class="tex-math">Y_{4\mathrm{P}}(\omega)</span>，其中只包含 <span class="tex-math">x_1(t)</span> 的信息，而 <span class="tex-math">x_2(t)</span> 没有了。（或得 2 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2003-grad-entrance-with-answers-fig-28.svg" alt="图 28" loading="lazy" /></span></div>
</div>
<p>为了避免出现这样的问题，即为使 <span class="tex-math">y_4(t)</span> 的已抽样信号中同时包含 <span class="tex-math">x_1(t)</span> 和 <span class="tex-math">x_2(t)</span>，可以采用把抽样率提高一倍的方法，即让 <span class="tex-math">T_{4\max}=62.5\,\mu\mathrm{s}</span>，此时，<span class="tex-math">y_{4\mathrm{P}}(t)</span> 可写成 <span class="tex-math tex-display">y_{4\mathrm{P}}(t)=\{[x_1(t)*h_0(t)]\cos(8000\pi t)+x_2(t)\sin(8000\pi t)\}\sum_{n=-\infty}^{\infty}\delta(t-n\times 62.5\,\mu\mathrm{s})\tag*{(4.2-2)}</span> 由于 <span class="tex-math tex-display">\begin{align*}
&amp;\cos(8000\pi t)\sum_{n=-\infty}^{\infty}\delta(t-n\times 62.5\,\mu\mathrm{s})=\cos(8000\pi t)\sum_{n=-\infty}^{\infty}\delta(t-n\times 125\,\mu\mathrm{s})\\
\text{和}\quad&amp;\sin(8000\pi t)\sum_{n=-\infty}^{\infty}\delta(t-n\times 62.5\,\mu\mathrm{s})=\sin(8000\pi t)\sum_{n=-\infty}^{\infty}\delta(t-n\times 125\,\mu\mathrm{s}-62.5\,\mu\mathrm{s})
\end{align*}</span> 因此，分别对于 <span class="tex-math">y_4(t)</span> 中的 <span class="tex-math">[x_1(t)*h_0(t)]\cos(8000\pi t)</span> 和 <span class="tex-math">x_2(t)\sin(8000\pi t)</span> 来说，抽样率并没有提高，只是 <span class="tex-math">[x_1(t)*h_0(t)]\cos(8000\pi t)</span> 用到周期冲激串 <span class="tex-math">\sum\limits_{n=-\infty}^{\infty}\delta(t-n\times 125\,\mu\mathrm{s})</span> 中 <span class="tex-math">n</span> 等于偶数的冲激，<span class="tex-math">x_2(t)\sin(8000\pi t)</span> 用到周期冲激串 <span class="tex-math">\sum\limits_{n=-\infty}^{\infty}\delta(t-n\times 125\,\mu\mathrm{s})</span> 中 <span class="tex-math">n</span> 等于奇数的冲激，这样就可 <span class="tex-math">y_{4\mathrm{P}}(t)</span> 中同时变换 <span class="tex-math">x_1(t)</span> 和 <span class="tex-math">x_2(t)</span> 的信息，也可从 <span class="tex-math">y_{4\mathrm{P}}(t)</span> 中完全恢复出 <span class="tex-math">x_1(t)</span> 和 <span class="tex-math">x_2(t)</span>。（得 4 分）</p>
</dd>
</dl>
</div>
