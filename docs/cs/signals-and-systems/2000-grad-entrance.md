---
title: "2000 年硕士研究生入学考试信号与系统试卷"
---

# 2000 年硕士研究生入学考试信号与系统试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2000-grad-entrance.pdf) · [⬇️ 下载 PDF（79 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2000-grad-entrance.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2000-grad-entrance/2000-grad-entrance.tex) · [🗂️ 原合集（第 10-11 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-grad-entrance-collection-1997-2006.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<div class="minipage">
<p>已知某连续时间 LTI 系统的单位冲激响应 <span class="tex-math">h(t)</span> 见右图，试用两种方法：1）时域卷积方法；2）傅里叶变换方法，求当输入为周期信号 <span class="tex-math">\tilde{x}(t)=0.5[1+\cos(\pi t/2)]</span> 时，系统的输出 <span class="tex-math">y(t)</span>。（卷积方法 6 分，变换方法 8 分）</p>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2000-grad-entrance-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>试求下列各小题：（共 32 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<div class="minipage">
<p>已知信号 <span class="tex-math">x(t)</span> 的频谱 <span class="tex-math">X(\omega)</span> 如右图所示，试求出信号 <span class="tex-math">x(t)</span>，并概画出其波形。（8 分）</p>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2000-grad-entrance-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知一个 4 点序列 <span class="tex-math">x[n]</span>，其中 <span class="tex-math">x[0]=2</span>，<span class="tex-math">x[1]=1</span>，<span class="tex-math">x[2]=1</span>，<span class="tex-math">x[3]=2</span>。试计算它的离散傅里叶变换 <span class="tex-math">X(k)</span>，<span class="tex-math">k=0,1,2,3</span>。（8 分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知某连续时间 LTI 系统的单位冲激响应 <span class="tex-math">h(t)=\int_1^t \tau\mathrm{e}^{-(\tau-1)}\,\mathrm{d}\tau</span>，试求其系统函数 <span class="tex-math">H(s)</span>，并概画出像函数的收敛域和零、极点图，以及系统的幅频响应 <span class="tex-math">|H(\omega)|</span>。（8 分）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>已知一离散时间因果序列为：<span class="tex-math">x[n]=0</span>，<span class="tex-math">n&lt;0</span>；<span class="tex-math">x[n]=k</span>，<span class="tex-math">5(k-1)\le n&lt;5k</span>，其中，<span class="tex-math">k=1,2,\cdots</span>。试求其 Z 变换 <span class="tex-math">X(z)</span>，并概画出像函数的收敛域和零、极点图。（8 分）</p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>已知某连续时间因果 LTI 系统对某个输入 <span class="tex-math">p(t)</span> 的响应为 <span class="tex-math">q(t)</span>，<span class="tex-math">p(t)</span> 和 <span class="tex-math">q(t)</span> 的波形见下图。试求：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>当输入改为右下图所示的 <span class="tex-math">x(t)</span> 时，该下图的输出 <span class="tex-math">y(t)</span>，并概画出其波形。（8 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>概画出该连续时间 LTI 系统的幅频特性 <span class="tex-math">|H(\omega)|</span> 和相频特性 <span class="tex-math">\varphi(\omega)</span>。（6 分）</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2000-grad-entrance-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2000-grad-entrance-fig-04.svg" alt="图 4" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2000-grad-entrance-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>对于由如下线性常系数差分方程和非零起始条件描述的离散时间因果系统，试求： <span class="tex-math tex-display">\begin{cases}
y[n]-1.5y[n-1]+0.5y[n-2]=4x[n]-x[n-2]\\
y[-1]=1,\quad y[-2]=1
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>当输入为 <span class="tex-math">x[n]=(1/3)^n u[n]</span> 时，系统的输出 <span class="tex-math">y[n]</span>，<span class="tex-math">n\ge 0</span>。（10 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>分别写出 <span class="tex-math">y[n]</span> 中的零输入响应和零状态响应、暂态响应和稳态响应各分量。（4 分）</p>
</dd>
</dl>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>某个离散时间因果 LTI 系统的差分方程表示如下： <span class="tex-math tex-display">2y[n]-y[n-2]=x[n]-2x[n-2]</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>试画出用三种离散时间基本单元（相加器、数乘器和单位延时），构成该系统的直接 II 型实现和并联实现的方框图（或信号流图），要求其中的数乘器系数是实系数。（10 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>该系统属于什么离散时间系统？例如，是 FIR 系统还是 IIR 系统？是全通系统还是最小相移系统？它属于什么类型（低通、高通、带通、带阻或全通）的滤波器？（3 分）</p>
</dd>
</dl>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>已知一个连续时间因果 LTI 系统（例如测量装置）的微分方程表示为 <span class="tex-math tex-display">\frac{\mathrm{d}}{\mathrm{d}t}y_c(t)+ay_c(t)=x_c(t),\qquad \text{实数}\ a&gt;0</span> 为获得对带限于 <span class="tex-math">\omega_M</span> 的带限信号 <span class="tex-math">x_c(t)</span>（即其频谱 <span class="tex-math">X_c(\omega)=0</span>，<span class="tex-math">|\omega|&gt;\omega_M</span>）的瞬时（或即时）测量，亦即假设 <span class="tex-math">x_c(t)=u(t)</span>，能测量出 <span class="tex-math">u(t)</span>，可以用两种方法来实现。第一种方法是在该系统输出级联一个补偿系统，如图 6.1 所示；第二种方法是用离散时间处理的方法，具体如图 6.2 所示，即先对测量系统输出 <span class="tex-math">y_c(t)</span> 进行抽样，并转换为离散时间信号 <span class="tex-math">y[n]</span>，再用一个单位冲激响应为 <span class="tex-math">h_d[n]</span> 的离散时间因果 LTI 系统进行处理，使其输出 <span class="tex-math">v[n]</span> 就是被测带限信号 <span class="tex-math">x_c(t)</span> 的样本值序列，即 <span class="tex-math">v[n]=x_c(nT)</span>，其中 <span class="tex-math">T</span> 为抽样间隔。</p>
<div class="center">
<p><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2000-grad-entrance-fig-06.svg" alt="图 6" loading="lazy" /></span><br />
图 6.1</p>
<p><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2000-grad-entrance-fig-07.svg" alt="图 7" loading="lazy" /></span><br />
图 6.2</p>
</div>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>若用第一种方法，补偿系统必须是一个可实现的系统，即必须是因果稳定的连续时间 LTI 系统，试概画出这个补偿系统的幅频特性 <span class="tex-math">|A(\omega)|</span> 和相频特性 <span class="tex-math">\theta(\omega)</span>。（5 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>若用第二种方法，试求：1）可用的最大抽样间隔 <span class="tex-math">T_{\max}</span> 是多少？（2 分）2）所采用的离散时间 LTI 系统的单位冲激响应 <span class="tex-math">h_d[n]</span>，并画出它的方框图或信号流图。（8 分）</p>
</dd>
</dl>
</dd>
</dl>
<p>说明：请看清每题和每小题的要求，并按要求做题，要求概画波形或还是图形的，必须标注明坐标尺度和特殊点的值。</p>
</div>
