---
title: "2023 年秋季学期计算机控制基础期末试卷（A 卷）"
---

# 2023 年秋季学期计算机控制基础期末试卷（A 卷）

<div class="exam-links">

[下载 PDF（117 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/computer-control/pdf/2023-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/computer-control/latex/2023-fall-final/2023-fall-final.tex)

</div>

## 一、（10 分）判断题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>[] 1.</span></dt>
<dd>
<p>传递函数不仅取决于系统的结构和参数，还与系统的输入有关。</p>
</dd>
<dt><span>[] 2.</span></dt>
<dd>
<p>状态空间模型把系统的输入、输出和状态联系起来，进而建立内部状态变量和外部输入、输出的联系。</p>
</dd>
<dt><span>[] 3.</span></dt>
<dd>
<p>A/D 转换是将数字信号转化成连续时间信号的过程。</p>
</dd>
<dt><span>[] 4.</span></dt>
<dd>
<p>考虑一阶系统 <span class="tex-math">G(s)=\dfrac{1}{Ts+1}</span>，<span class="tex-math">T&gt;0</span>。如果 <span class="tex-math">T</span> 越小，则调节时间越短。</p>
</dd>
<dt><span>[] 5.</span></dt>
<dd>
<p>等效离散化后系统的 <span class="tex-math">Z</span> 传递函数与采样周期有关。如果采样周期越大，则系统的稳定性越高。</p>
</dd>
<dt><span>[] 6.</span></dt>
<dd>
<p>对数幅值增益曲线的渐近线在高频段斜率负的越大，系统稳态性能越好。</p>
</dd>
<dt><span>[] 7.</span></dt>
<dd>
<p>开环控制可以降低外部扰动对系统输出的影响。</p>
</dd>
<dt><span>[] 8.</span></dt>
<dd>
<p>对参考输入的系统型数是由闭环传递函数位于原点处极点个数定义。</p>
</dd>
<dt><span>[] 9.</span></dt>
<dd>
<p>单独采用比例控制一般难以同时满足系统的动态和稳态性能要求。</p>
</dd>
<dt><span>[] 10.</span></dt>
<dd>
<p>如果 <span class="tex-math">Z</span> 传递函数所有极点都在左半平面，则该离散线性系统是稳定的。</p>
</dd>
</dl>
</div>

## 二、（10 分）选择题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>下列哪种措施对改善系统的稳态性能没有效果？（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A. 增加积分环节</td>
<td style="text-align: left;">B. 增大比例积分控制</td>
</tr>
<tr>
<td style="text-align: left;">C. 增加比例微分环节</td>
<td style="text-align: left;">D. 增加滞后补偿</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>考虑二阶系统 <span class="tex-math">G(s)=\dfrac{\omega_n^2}{s^2+2\varsigma\omega_n s+\omega_n^2}</span>，<span class="tex-math">0&lt;\varsigma&lt;1</span>。若保持阻尼比 <span class="tex-math">\varsigma</span> 不变，增大无阻尼固有频率 <span class="tex-math">\omega_n</span>，则可以（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A. 增加调节时间</td>
<td style="text-align: left;">B. 减少调节时间</td>
</tr>
<tr>
<td style="text-align: left;">C. 增加超调量</td>
<td style="text-align: left;">D. 减小超调量</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>若系统的特征方程为 <span class="tex-math">D(s)=s^3+2s^2+2s+8=0</span>，则该系统是（）</p>
<p>A. 稳定的B. 不稳定的C. 不能判断</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>若某补偿器的传递函数为 <span class="tex-math">\dfrac{10s+10}{10s+1}</span>，则该补偿器属于（）</p>
<p>A. 超前补偿B. 滞后补偿C. 不能判断</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>若某系统具有如图 1 所示的伯德图，则该系统的传递函数为（）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/computer-control/2023-fall-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
<p><strong>图 1题二、5 系统的伯德图</strong></p>
</div>
<table>
<tbody>
<tr>
<td style="text-align: left;">A. <span class="tex-math">\dfrac{1}{s}</span></td>
<td style="text-align: left;">B. <span class="tex-math">\dfrac{1}{s+1}</span></td>
<td style="text-align: left;">C. <span class="tex-math">\dfrac{1}{10s+1}</span></td>
<td style="text-align: left;">D. <span class="tex-math">\dfrac{1}{0.1s+1}</span></td>
</tr>
</tbody>
</table>
</dd>
</dl>
</div>

## 三、（20 分）简答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（3 分）描述系统的数学模型有哪些？</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（4 分）写出连续时间 PID 控制器的传递函数及其时域表达式。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（3 分）通常采取何种措施可以应对微分环节对噪声的放大作用？</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（6 分）简述在计算机控制系统软件实现时控制器的算法实现方式及其特点。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（4 分）简述直接数字设计法设计数字控制器的基本原则。</p>
</dd>
</dl>
</div>

## 四、（15 分）

<div class="exam-body" v-pre>
<p>考虑如图 2 所示计算机控制系统，其中采样周期 <span class="tex-math">T=1</span> 秒。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/computer-control/2023-fall-final-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
<p><strong>图 2题四系统</strong></p>
</div>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求系统的闭环 <span class="tex-math">Z</span> 传递函数；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>判断闭环系统的稳定性；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>当 <span class="tex-math">r(t)=1(t)</span> 时，求闭环系统在采样点 <span class="tex-math">kT</span> 的输出序列 <span class="tex-math">y(kT)</span>。</p>
</dd>
</dl>
</div>

## 五、（20 分）

<div class="exam-body" v-pre>
<p>考虑如下系统 <span class="tex-math tex-display">\dot x=\begin{bmatrix}0&amp;1\\-6&amp;-5\end{bmatrix}x+\begin{bmatrix}0\\1\end{bmatrix}u,\quad y=\begin{bmatrix}1&amp;0\end{bmatrix}x</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>判断系统的能控性和能观性；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设计连续时间状态反馈控制器 <span class="tex-math">u=Kx+K_r r</span> 使得闭环系统的极点在 <span class="tex-math">-1\pm j\sqrt3</span>，且对单位阶跃输入的稳态误差为零；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>若采用数字控制器控制该系统，求该被控对象的等效离散化状态空间表达式（采样周期 <span class="tex-math">T=1</span> 秒），及其 <span class="tex-math">Z</span> 传递函数 <span class="tex-math">G(z)</span>。</p>
</dd>
</dl>
</div>

## 六、（25 分）

<div class="exam-body" v-pre>
<p>考虑如图 3 所示的单位负反馈控制系统。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/computer-control/2023-fall-final-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
<p><strong>图 3题六系统</strong></p>
</div>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>当 <span class="tex-math">D(s)=1</span> 时，如果期望闭环系统对于单位斜坡输入的稳态误差 <span class="tex-math">\leq 0.05</span>，确定被控对象中参数 <span class="tex-math">K</span> 的取值范围；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>任取满足题 1 稳态误差要求的 <span class="tex-math">K</span> 值，计算闭环系统的超调量和调节时间；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>取题 2 中的 <span class="tex-math">K</span> 值时，计算闭环系统的增益穿越频率和相角裕度；</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设计超前补偿器 <span class="tex-math">D(s)</span> 使得闭环系统的相角裕度 <span class="tex-math">\geq 45^\circ</span>；</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>用双线性变换法计算题 4 补偿器的离散等效数字控制器（采样周期 <span class="tex-math">T=0.1</span> 秒）。</p>
</dd>
</dl>
</div>

## 附：公式表

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>典型信号拉普拉斯变换和 <span class="tex-math">Z</span> 变换 <span class="tex-math tex-display">
\begin{array}{|c|c|c|}
\hline
f(t) &amp; F(s) &amp; F(z)\\ \hline
\delta(t) &amp; 1 &amp; 1\\ \hline
\mathbf{1}(t) &amp; \frac{1}{s} &amp; \frac{z}{z-1}\\ \hline
t &amp; \frac{1}{s^2} &amp; \frac{Tz}{(z-1)^2}\\ \hline
t^2 &amp; \frac{2}{s^3} &amp; \frac{T^2z(z+1)}{(z-1)^3}\\ \hline
\mathrm{e}^{-at} &amp; \frac{1}{s+a} &amp; \frac{z}{z-\mathrm{e}^{-aT}}\\ \hline
\sin(\omega t) &amp; \frac{\omega}{s^2+\omega^2} &amp; \frac{z\sin(\omega T)}{z^2-2z\cos(\omega T)+1}\\ \hline
\cos(\omega t) &amp; \frac{s}{s^2+\omega^2} &amp; \frac{z^2-z\cos(\omega T)}{z^2-2z\cos(\omega T)+1}\\ \hline
\end{array}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>矩阵指数 <span class="tex-math tex-display">\mathrm{e}^{At}=\sum_{k=0}^{\infty}\frac{1}{k!}A^kt^k=Q\mathrm{e}^{\Lambda t}Q^{-1}\quad(\Lambda=Q^{-1}AQ)\quad=L^{-1}[(sI-A)^{-1}]</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>连续状态空间模型 <span class="tex-math">(A,B,C,D)</span> 与传递函数 <span class="tex-math">G(s)</span> 的关系为 <span class="tex-math tex-display">G(s)=C(sI-A)^{-1}B+D=\frac{C\cdot\operatorname{adj}(sI-A)\cdot B+D\det(sI-A)}{\det(sI-A)}</span> 离散状态空间模型 <span class="tex-math">(F,G,C,D)</span> 与 <span class="tex-math">Z</span> 传递函数 <span class="tex-math">G(z)</span> 的关系为 <span class="tex-math tex-display">G(s)=C(zI-F)^{-1}G+D=\frac{C\cdot\operatorname{adj}(zI-F)\cdot G+D\det(zI-F)}{\det(zI-F)}</span> <span class="exam-errata">（勘误：等式左端原文作 <span class="tex-math">G(s)</span>，疑为 <span class="tex-math">G(z)</span>）</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>连续时间状态空间方程的解为 <span class="tex-math tex-display">x(t)=\mathrm{e}^{At}x(0)+\int_0^t\mathrm{e}^{A(t-\tau)}Bu(\tau)\,\mathrm{d}\tau</span> 离散时间状态空间方程的解为 <span class="tex-math tex-display">x(k)=F^kx(0)+\sum_{i=0}^{k-1}F^{k-i-1}Gu(i)</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>连续状态空间系统的等效离散化前后矩阵之间的关系 <span class="tex-math tex-display">F=\mathrm{e}^{AT},\quad G=\int_0^T\mathrm{e}^{At}\,\mathrm{d}t\,B</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>欠阻尼二阶系统的动态性能指标 <span class="tex-math tex-display">t_r=\frac{\pi-\beta}{\omega_n\sqrt{1-\zeta^2}},\quad t_s=\frac{4}{\zeta\omega_n},\quad M_p=\mathrm{e}^{-\frac{\pi\zeta}{\sqrt{1-\zeta^2}}}</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>误差常数 <span class="tex-math tex-display">K_p=\lim_{s\to0}G_o(s),\quad K_v=\lim_{s\to0}sG_o(s),\quad K_a=\lim_{s\to0}s^2G_o(s)</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>双线性变换 <span class="tex-math tex-display">s=\frac{z-1}{z+1}\quad\text{或}\quad s=\frac{2}{T}\,\frac{z-1}{z+1}</span></p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>相角裕度与阻尼比的关系 <span class="tex-math tex-display">PM\approx100\zeta,\quad \zeta\leq0.7</span></p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>能控性与能观性矩阵 <span class="tex-math tex-display">\mathcal{C}=[B,AB,A^2B,\cdots,A^{n-1}B],\quad
\mathcal{O}=\begin{bmatrix}C\\CA\\\cdots\\CA^{n-1}\end{bmatrix}</span></p>
</dd>
<dt><span>11.</span></dt>
<dd>
<p>超前补偿环节最大超前相角以及对应频率 <span class="tex-math tex-display">\omega_{\max}=\frac{1}{T_{\text{lead}}\sqrt{\beta}},\quad \sin(\phi_{\max})=\frac{1-\beta}{1+\beta}</span></p>
</dd>
<dt><span>12.</span></dt>
<dd>
<p>阿克曼公式 <span class="tex-math tex-display">K=[0,\cdots,0,1]\mathcal{C}^{-1}\alpha_c(A),\quad L=\alpha_e(A)\mathcal{O}^{-1}[0,\cdots,0,1]^T</span></p>
</dd>
<dt><span>13.</span></dt>
<dd>
<p>参考输入增益矩阵 <span class="tex-math tex-display">K_r=-\frac{1}{C(A-BK)^{-1}B}</span></p>
</dd>
<dt><span>14.</span></dt>
<dd>
<p>后向差分与双线性变换法 <span class="tex-math tex-display">D(z)=D(s)\big|_{s=\frac{1}{T}\frac{z-1}{z}},\qquad D(z)=D(s)\big|_{s=\frac{2}{T}\frac{z-1}{z+1}}</span></p>
</dd>
</dl>
</div>
