---
title: "2006 年硕士研究生入学考试信号与系统试卷"
---

# 2006 年硕士研究生入学考试信号与系统试卷

<div class="exam-links">

阅读：**试题** / [答案](/cs/signals-and-systems/2006-grad-entrance-answers) / [试题+答案](/cs/signals-and-systems/2006-grad-entrance-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2006-grad-entrance.pdf) · [⬇️ 下载 PDF（88 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2006-grad-entrance.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2006-grad-entrance/2006-grad-entrance.tex) · [🗂️ 原合集（第 54-64 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-grad-entrance-collection-1997-2006.pdf)

</div>

<div class="exam-body" v-pre>
<p>说明：1. 本试卷共六大题，总共 150 分。2. 请看清每题的要求，特别注意黑体字。若结果是实函数，必须写出实函数表达式；若要求概画出图形的，必须作必要的标注。</p>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>试求解下列小题：（共 6 小题，每小题 10 分，合计 60 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>已知一个以微分方程 <span class="tex-math">\dfrac{\mathrm{d}y(t)}{\mathrm{d}t}+2y(t)=x(t)</span> 表示的连续时间因果 LTI 系统，当其输入信号为 <span class="tex-math">x(t)=u(t)-u(t-2)</span> 时，试<strong>必须用时域方法</strong>求该系统的输出 <span class="tex-math">y(t)</span>，并概画出 <span class="tex-math">x(t)</span> 和 <span class="tex-math">y(t)</span> 的波形。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>稳定</strong>的连续时间 LTI 系统的频率响为（原文如此）<span class="tex-math">H(\omega)=\dfrac{1-\mathrm{e}^{-(\mathrm{j}\omega+1)}}{\mathrm{j}\omega+1}</span>，试求其单位<strong>阶跃</strong>响应 <span class="tex-math">s(t)</span>；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知序列值为 2、1、0、1 的 <strong>4 点</strong>序列 <span class="tex-math">x[n]</span>，试计算 <strong>8 点</strong>序列 <span class="tex-math">y[n]=\begin{cases}x[n/2], &amp; n=2l\\ 0, &amp; n\neq 2l\end{cases}</span>（其中 <span class="tex-math">l</span> 为整数）离散傅里叶变换 <span class="tex-math">Y(k)</span>，<span class="tex-math">k=0</span>，1，2，3，4，5，6，7。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>概画出离散时间序列 <span class="tex-math">x[n]=\sum\limits_{k=0}^{\infty}(-1)^{k}u[n-4k]</span> 的序列图形，并求它的 Z 变换 <span class="tex-math">X(z)</span>，以及概画出 <span class="tex-math">X(z)</span> 的零极点图和收敛域。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>某个实际测量系统（LTI 系统）的单位<strong>阶跃</strong>响应 <span class="tex-math">s(t)=(1-\mathrm{e}^{-t/\tau})u(t)</span>，<span class="tex-math">\tau</span> 为系统的时间常数。显然，它不能瞬时响应被测信号的变化。试设计一个补偿系统，使得原测量系统与它级联后的输出信号，能对被测信号作出瞬时的响应，即能准确地表示被测信号。请给出你设计的补偿系统的特性（单位冲激响应或频率响应）。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>图 1.6 信号流图所示的数字滤波器，已知<strong>有始</strong>输入数字信号 <span class="tex-math">x[n]</span> 的序列值依次为 4，1，2，0，<span class="tex-math">-4</span>，2，4，<span class="tex-math">\cdots</span>，试求该数字滤波器输出 <span class="tex-math">y[n]</span> 的前 5 个序列值。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2006-grad-entrance-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>已知当输入信号为 <span class="tex-math">x(t)=u(t)-u(t-2)</span> 时，某连续时间因果 LTI 系统的输出信号为 <span class="tex-math">y(t)=\sin\pi t\,u(t)+\sin\pi(t-1)u(t-1)</span>。试求：（每小题 10 分，共 20 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>该系统的单位冲激响应 <span class="tex-math">h(t)</span>，并概画出 <span class="tex-math">h(t)</span> 的波形；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>当该系统输入为 <span class="tex-math">x_1(t)=u(t)-u(t-1)</span> 时的输出信号 <span class="tex-math">y_1(t)</span>，并概画出 <span class="tex-math">y_1(t)</span> 的波形。</p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>已知由差分方程 <span class="tex-math">y[n]+\dfrac{1}{4}y[n-1]-\dfrac{1}{8}y[n-2]=x[n]-x[n-1]-\dfrac{3}{4}\sum\limits_{k=0}^{\infty}\dfrac{1}{2^{k}}x[n-k-1]</span> 表示的因果数字滤波器（即离散时间因果 LTI 系统），试求：（共 20 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>该滤波器的系统函数 <span class="tex-math">H(z)</span>，并概画出其零极点图和收敛域；（8 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>该滤波器稳定吗？若稳定，概画出它的幅频响应 <span class="tex-math">\bigl|\tilde{H}(\Omega)\bigr|</span> 或 <span class="tex-math">\bigl|H(\mathrm{e}^{\mathrm{j}\Omega})\bigr|</span>，并指出它是什么类型的滤波器（低通、高通、带通、全通、最小相移等）；（6 分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>画出它用离散时间三种基本单元构成的<strong>级联实现结构</strong>的方框图或信号流图；（6 分）</p>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>已知一个以微分方程 <span class="tex-math">\dfrac{\mathrm{d}y(t)}{\mathrm{d}t}+2y(t)=x(t-1)</span> 和 <span class="tex-math">y(0_-)=1</span> 的起始条件表示的连续时间因果系统，试求当输入为 <span class="tex-math">x(t)=(\sin 2t)u(t)</span> 时，该系统的输出 <span class="tex-math">y(t)</span>，并写出其中的零状态响应 <span class="tex-math">y_{\mathrm{zs}}(t)</span> 和零输入响应分量 <span class="tex-math">y_{\mathrm{zi}}(t)</span>，以及暂态响应和稳态响应分量。（15 分）</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>某因果数字滤波器的零、极点如图 5(a)所示，并已知其 <span class="tex-math">\tilde{H}(\pi)=-1</span>。试求：（共 15 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2006-grad-entrance-fig-02.svg" alt="图 2" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2006-grad-entrance-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>它的系统函数 <span class="tex-math">H(z)</span> 及其收敛域，且回答它是 IIR、还是 FIR 的什么类型(低通、高通、带通、带阻或全通)滤波器？（6 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>写出图 5(b)所示周期信号 <span class="tex-math">\tilde{x}[n]</span> 的表达式，并求其离散傅里叶级数的系数；（5 分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>该滤波器对周期输入 <span class="tex-math">\tilde{x}[n]</span> 的响应 <span class="tex-math">y[n]</span>。（4 分）</p>
</dd>
</dl>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>图 6 所示的连续时间信号抽样传输系统，已知系统的输入信号 <span class="tex-math">x(t)=\dfrac{\sin^2(4\pi\times 10^3 t)}{\pi^2 t^2}</span>，抽样间隔 <span class="tex-math">T=0.1</span> ms，图 6 中的信道滤波器是一个<strong>实</strong>的升余弦滚降带通滤波器，其频率响应 <span class="tex-math">H_{\mathrm{BP}}(f)</span> 如图 6(a)所示。试求：（共 20 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">x(t)</span> 的频谱 <span class="tex-math">X(\omega)</span>，并概画出 <span class="tex-math">X(\omega)</span> 以及 <span class="tex-math">x_{\mathrm{p}}(t)</span>、<span class="tex-math">y(t)</span> 的频谱 <span class="tex-math">X_{\mathrm{p}}(\omega)</span>、<span class="tex-math">Y(\omega)</span>；（12 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>试设计由系统输出 <span class="tex-math">y(t)</span> 恢复出 <span class="tex-math">x(t)</span> 的系统，画出该恢复系统的方框图，并给出其中所用系统的系统特性（例如，滤波器的频率响应等）。（8 分）</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2006-grad-entrance-fig-04.svg" alt="图 4" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2006-grad-entrance-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</div>
