---
title: "1997 年硕士研究生入学考试信号与系统试卷"
---

# 1997 年硕士研究生入学考试信号与系统试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/1997-grad-entrance.pdf) · [⬇️ 下载 PDF（68 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/1997-grad-entrance.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/1997-grad-entrance/1997-grad-entrance.tex) · [🗂️ 原合集（第 1-3 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-grad-entrance-collection-1997-2006.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>已知用如下输入输出关系表示的两个线性时不变系统，一个为 <span class="tex-math tex-display">y(t)=x(t)+6\left[e^{-t}\int_0^t x(\tau)e^{\tau}\,d\tau-2\int_0^{\infty}x(t-\tau)e^{-2\tau}\,d\tau\right]</span> 表示的连续时间 LTI 系统；另一个为 <span class="tex-math tex-display">y[n]=x[n]-2x[n-1]+x[n-2]</span> 表示的离散时间 LTI 系统。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>试分别求出它们的：</p>
<dl class="exam-list">
<dt><span>a)</span></dt>
<dd>
<p>单位冲击响应 <span class="tex-math">h(t)</span> 和 <span class="tex-math">h[n]</span>；</p>
</dd>
<dt><span>b)</span></dt>
<dd>
<p>系统函数 <span class="tex-math">H(s)</span> 和 <span class="tex-math">H(z)</span>，并画出各自的收敛域和零、极点图；</p>
</dd>
<dt><span>c)</span></dt>
<dd>
<p>频率响应 <span class="tex-math">H(\omega)</span> 和 <span class="tex-math">H(e^{j\Omega})</span>，并概画出各自的幅频特性；</p>
</dd>
<dt><span>d)</span></dt>
<dd>
<p>各自的微分方程或差分方程表示；</p>
</dd>
<dt><span>e)</span></dt>
<dd>
<p>各自用三种基本单元实现的一种方框图或信号流图；</p>
</dd>
<dt><span>f)</span></dt>
<dd>
<p>系统状态变量描述的 <strong>A</strong>、<strong>B</strong>、<strong>C</strong>、<strong>D</strong> 矩阵，要求 <strong>A</strong> 为对角阵。（36 分）</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>这两个系统是否因果？是否稳定？（4 分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>它们各是什么滤波器？线性相位否？第二个系统是 FIR 还是 IIR？（5 分）</p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>已知 <span class="tex-math">x(t)\xleftrightarrow{\;F\;}X(\omega)</span>、<span class="tex-math">h(t)\xleftrightarrow{\;F\;}H(\omega)</span>，且 <span class="tex-math">x(t)</span>、<span class="tex-math">h(t)</span> 波形如右图。试求：</p>
<div class="minipage">
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_{-\infty}^{\infty}X^{*}(\omega)H(-\omega)\,d\omega</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_{-\infty}^{\infty}\omega^{2}\left|X(\omega)H^{*}(\omega)\right|^{2}d\omega</span></p>
</dd>
</dl>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/1997-grad-entrance-fig-01.svg" alt="图 1" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/1997-grad-entrance-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>已知一离散时间 LTI 系统的单位冲击响应 <span class="tex-math">h[n]</span> 及序列 <span class="tex-math">x_0[n]</span> 为： <span class="tex-math tex-display">h[n]=\begin{cases}\left(1-\dfrac{|n|}{2M+1}\right), &amp; |n|\le 2M+1\\[3mm] 0, &amp; |n|&gt;2M+1\end{cases}
\qquad\qquad
x_0[n]=\begin{cases}a^{n}, &amp; 0\le n\le M\\[3mm] 0, &amp; \text{其它 } n\end{cases}</span> 试求该系统在 <span class="tex-math">x[n]=\sum\limits_{l=-\infty}^{\infty}x_0[n-(2M+1)l]</span> 输入时的输出 <span class="tex-math">y[n]</span>。（14 分）</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>某连续 LTI 系统如下图所示，其中： 为积分器，并已知：<span class="tex-math">h_2(t)=\dfrac{\sin t}{\pi t}</span>，试求当系统在右图周期锯齿波输入时的书橱（原文如此），并概画出波形。（14 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/1997-grad-entrance-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/1997-grad-entrance-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>线性调频 Z 变换（CZT）是对一个 <span class="tex-math">N</span> 点序列的 Z 变换沿螺旋周线的等角间距取样（<span class="tex-math">z_k=AW^{-k}</span>，<span class="tex-math">k=0,1,\cdots,M-1</span>；<span class="tex-math">A</span>、<span class="tex-math">W</span> 为任意复数）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>根据以上定义，试导出 CZT 的表达式；（4 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>可用快速卷积方法实现 CZT，请给出运算步骤、相应公式和实现框图；（8 分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>若用 CZT 来计算一个 <span class="tex-math">N</span> 点 DFT（<span class="tex-math">N</span> 为素数），试分析其运算量（仅指复数乘法运算次数）。（3 分）</p>
</dd>
</dl>
</dd>
</dl>
</div>
