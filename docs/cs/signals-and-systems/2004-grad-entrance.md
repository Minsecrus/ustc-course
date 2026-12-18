---
title: "2004 年硕士研究生入学考试信号与系统试卷"
---

# 2004 年硕士研究生入学考试信号与系统试卷

<div class="exam-links">

阅读：**试题** / [答案](/cs/signals-and-systems/2004-grad-entrance-answers) / [试题+答案](/cs/signals-and-systems/2004-grad-entrance-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2004-grad-entrance.pdf) · [⬇️ 下载 PDF（94 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2004-grad-entrance.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2004-grad-entrance/2004-grad-entrance.tex) · [🗂️ 原合集（第 30-40 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-grad-entrance-collection-1997-2006.pdf)

</div>

## 一、试求下列两小题：（共 25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>已知单位<strong>阶跃</strong>响应为 <span class="tex-math">s(t)=tu(t)-2(t-T)u(t-T)+(t-2T)u(t-2T)</span> 的连续时间 LTI 系统，试求并<strong>概画</strong>出输入为 <span class="tex-math">x(t)=(\pi/T)\sin(2\pi t/T)u(t)</span> 的输出 <span class="tex-math">y(t)</span>。（15 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>用<strong>递推算法</strong>求如下差分方程表示的离散时间因果 LTI 系统的单位冲激响应 <span class="tex-math">h[n]</span>，<strong>至少计算前 4 个序列值</strong>。（10 分） <span class="tex-math tex-display">y[n]+\frac{1}{2}y[n-1]-\frac{1}{2}y[n-1]=\sum_{k=0}^{\infty}x[n-k]\quad\text{（原文如此）}</span></p>
</dd>
</dl>
</div>

## 二、试求下列各小题：（每小题 15 分，共 45 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>已知单位冲激响应为 <span class="tex-math">h(t)=\dfrac{\sin[\omega_0(t-1)]\sin[2\omega_0(t-1)]}{\pi^2(t-1)^2}</span> 的连续时间 LTI 系统，试求它的频率响应 <span class="tex-math">H(\omega)</span>，并<strong>概画</strong>出幅频响应 <span class="tex-math">|H(\omega)|</span> 和相频响应 <span class="tex-math">\varphi(\omega)</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知<strong>单位阶跃响应</strong>的拉氏变换为 <span class="tex-math">S(s)=\dfrac{2}{(s^2+2s+10)(\mathrm{e}^{4s}-1)}</span>，<span class="tex-math">\mathrm{Re}\{s\}&gt;0</span> 的连续时间 LTI 系统，试求其<strong>单位冲激响应</strong> <span class="tex-math">h(t)</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>一个长度为 <span class="tex-math">M</span> 点的<strong>数字信号</strong> <span class="tex-math">x[n]</span> <strong>分别通过</strong>两个均为 <span class="tex-math">L</span> 点的 FIR <strong>数字滤波器</strong>（它们的单位冲激响应分别为 <span class="tex-math">h_1[n]</span> 和 <span class="tex-math">h_2[n]</span>）的输出分别是 <span class="tex-math">y_1[n]</span> 和 <span class="tex-math">y_2[n]</span>，现有一个 <span class="tex-math">N</span> 点 FFT 程序（<span class="tex-math">N\ge M+L-1</span>）。试画出<strong>仅用这个 <span class="tex-math">\bm{N}</span> 点 FFT 程序</strong>，高效快速地同时分别计算出 <span class="tex-math">y_1[n]</span> 和 <span class="tex-math">y_2[n]</span> 的<strong>算法框图</strong>，并加以<strong>必要的说明</strong>。（<strong>提示：</strong>数字信号 <span class="tex-math">x[n]</span>，以及 <span class="tex-math">h_1[n]</span> 和 <span class="tex-math">h_2[n]</span> 都属于<strong>实序列</strong>）</p>
</dd>
</dl>
</div>

## 三、（共 25 分）

<div class="exam-body" v-pre>
<p>已知单位冲激响应为 <span class="tex-math">h(t)=\dfrac{1}{2T}\Big\{\mathrm{Sa}\Big(\dfrac{\pi t}{T}\Big)+2\,\mathrm{Sa}\Big(\dfrac{\pi t}{T}-\dfrac{\pi}{2}\Big)+\mathrm{Sa}\Big(\dfrac{\pi t}{T}-\pi\Big)\Big\}</span> 的连续时间 LTI 系统，其中的函数 <span class="tex-math">\mathrm{Sa}(x)=\dfrac{\sin x}{x}</span>，试求：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>该系统的频率响应 <span class="tex-math">H(\omega)</span>，<strong>并概画出它的幅频响应 <span class="tex-math">\bm{|H(\omega)|}</span> 和相频响应</strong> <span class="tex-math">\varphi(\omega)</span>，它是什么类型（低通、高通、带通、全通、线性相位等）滤波器？（15 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>当系统的输入为 <span class="tex-math">x(t)=\dfrac{\sin(\pi t/2T)}{\pi t}\sin\Big(\dfrac{2\pi t}{T}\Big)+\displaystyle\sum_{k=0}^{\infty}2^{-k}\cos\Big[k\Big(\frac{\pi}{2T}t+\frac{\pi}{4}\Big)\Big]</span> 时，试求统（原文如此）的输出 <span class="tex-math">y(t)</span>。（10 分）</p>
</dd>
</dl>
</div>

## 四、（共 35 分）

<div class="exam-body" v-pre>
<p>某数字滤波器在 Z 平面上只有一个 <span class="tex-math">2N</span> 阶极点 <span class="tex-math">z=0</span> 和一个 <span class="tex-math">2N</span> 阶零点 <span class="tex-math">z=-1</span>，并已知该滤波器对常数序列输入具有单位增益。试求：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>数字滤波器的系统函数 <span class="tex-math">H(z)</span>（应确定常数 <span class="tex-math">H_0</span>）及其收敛域；（5 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>数字滤波器的频率响应 <span class="tex-math">\tilde H(\Omega)</span>（或 <span class="tex-math">H(\mathrm{e}^{\mathrm{j}\Omega})</span>），并仍以 <span class="tex-math">N=2</span> 为例，<strong>概画出幅频响应</strong> <span class="tex-math">|\tilde H(\Omega)|</span> 和相频响应 <span class="tex-math">\tilde\varphi(\Omega)</span>，它是什么类型（低通、高通、带通、全通、线性相位等）滤波器？（7 分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>数字滤波器的单位冲激响应 <span class="tex-math">h[n]</span>，它是 FIR 还是 IIR 滤波器？并以 <span class="tex-math">N=2</span> 为例，概画出 <span class="tex-math">h[n]</span> 的序列图形。（6 分）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>仍以 <span class="tex-math">N=2</span> 为例，试分别画出基于<strong>系统函数</strong> <span class="tex-math">H(z)</span> 和<strong>单位冲激响应</strong> <span class="tex-math">h[n]</span> 的、该滤波器的<strong>两种</strong>实现结构（或信号流图）；（10 分）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>为了设计频率响应 <span class="tex-math">\tilde H_1(\Omega)=\tilde H(\Omega-\pi)</span> 的<strong>新的</strong>数字滤波器，它又是什么类型（低通、高通、带通、全通、线性相位、FIR 和 IIR 等）滤波器？并仍以 <span class="tex-math">N=2</span> 为例，画出<strong>新滤波器的两种相应的结构</strong>（或信号流图）。（7 分）</p>
</dd>
</dl>
</div>

## 五、（本题共 20 分）

<div class="exam-body" v-pre>
<p>长途电信网中由于传输线两端负载不匹配，会产生反射现象，若发射信号为 <span class="tex-math">x_c(t)</span>，经两端多次反射到接收端的信号 <span class="tex-math">y_c(t)</span> 可以表示如下，其中，<span class="tex-math">\alpha</span> 为信号来回反射一次的衰减，<span class="tex-math">T_0</span> 为来回一次的传输延时。 <span class="tex-math tex-display">y_c(t)=\sum_{l=0}^{\infty}\alpha^l x_c(t-lT_0)</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>试问从 <span class="tex-math">x_c(t)</span> 到 <span class="tex-math">y_c(t)</span> 的系统是否是的 LTI 系统，并写出它的 <span class="tex-math">h(t)</span>，什么条件下系统稳定？然后，求出它的<strong>逆系统</strong>的单位冲激响应 <span class="tex-math">h_I(t)</span>，此逆系统因果、稳定吗？并画出用连续时间相加器、数乘器和纯延时器构成 <span class="tex-math">h_I(t)</span> 的方框图。（8 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>如果 <span class="tex-math">x_c(t)</span> 是带限于 <span class="tex-math">\omega_M</span> 的<strong>带限信号</strong>，即其频谱 <span class="tex-math">X(\omega)=0</span>，<span class="tex-math">|\omega|&gt;\omega_M</span>，可以用离散时间（数字）信号处理的方法，从 <span class="tex-math">y_c(t)</span> 中恢复出 <span class="tex-math">x_c(t)</span>，处理的方框图如下：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2004-grad-entrance-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>又已知反射延时 <span class="tex-math">T_0</span> 满足 <span class="tex-math">\pi/\omega_M&lt;T_0&lt;\pi/2\omega_M</span>（原文如此），若取抽样间隔 <span class="tex-math">T=T_0/2</span>，会产生混叠吗？。并试求在 <span class="tex-math">T=T_0/2</span> 时，上图中数字滤波器的单位冲激响应 <span class="tex-math">h_d[n]</span>，写出其差分方程表示，画出它用三种离散时间基本单元构成的系统方框图（或信号流图）。（12 分）</p>
</dd>
</dl>
</div>
