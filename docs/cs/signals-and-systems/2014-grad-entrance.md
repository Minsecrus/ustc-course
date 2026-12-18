---
title: "2014 年硕士研究生入学考试信号与系统试卷"
---

# 2014 年硕士研究生入学考试信号与系统试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2014-grad-entrance.pdf) · [⬇️ 下载 PDF（81 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2014-grad-entrance.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2014-grad-entrance/2014-grad-entrance.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2014-grad-entrance.pdf)

</div>

## 一、计算题（1～5 题每题 6 分，6～10 题每题 10 分，共 80 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>计算 <span class="tex-math">[1+(-1)^n]u[n]</span> 的 Z 变换。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>一个离散时间 LTI 系统，当输入 <span class="tex-math">x[n]</span> 为因果序列时系统响应 <span class="tex-math">y[n]=\displaystyle\sum_{m=0}^{n}\sum_{k=0}^{m}x[k]</span>，求该系统的单位冲激响应 <span class="tex-math">h[n]</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知一离散时间 LTI 系统的频率响应为 <span class="tex-math">H(e^{j\Omega})=\sin^2[(\Omega-\pi)/2]</span>，试求该系统的单位冲激响应 <span class="tex-math">h[n]</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">x_1[n]</span> 和 <span class="tex-math">x_2[n]</span> 均为稳定的因果序列，<span class="tex-math">X_1(e^{j\Omega})</span> 和 <span class="tex-math">X_2(e^{j\Omega})</span> 分别为 <span class="tex-math">x_1[n]</span> 和 <span class="tex-math">x_2[n]</span> 的 DTFT，求证： <span class="tex-math tex-display">\int_{-\pi}^{\pi}X_1(e^{j\Omega})X_2(e^{j\Omega})\,d\Omega=\frac{1}{2\pi}\int_{-\pi}^{\pi}X_1(e^{j\Omega})\,d\Omega\int_{-\pi}^{\pi}X_2(e^{j\Omega})\,d\Omega</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>对于单位冲激响应为 <span class="tex-math">h(t)=\delta(t-T)</span> 的 LTI 系统，试证明 <span class="tex-math">\phi_1(t)=\displaystyle\sum_{k=-\infty}^{\infty}\delta(t-kT)</span> 是该系统的特征函数，并给出相应的特征值；与此类似，试找出相应的特征值为 2 的另外一个特征函数 <span class="tex-math">\phi_2(t)</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>已知 <span class="tex-math">x(t)=tu(t)-2(t-1)u(t-1)+(t-2)u(t-2</span>（原文如此），试画出 <span class="tex-math">y(t)=x\Bigl(\dfrac{t-1}{2}\Bigr)</span> 的波形图，并计算 <span class="tex-math">y(t)</span> 的傅里叶变换。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>某 LTI 系统的频率响应 <span class="tex-math">H(\omega)=\begin{cases}1, &amp; |\omega|&lt;W\\ 0, &amp; |\omega|&gt;W\end{cases}</span>。周期信号 <span class="tex-math">x(t)=\displaystyle\sum_{k=-\infty}^{\infty}\alpha^{|k|}e^{jk(2\pi/T)t}</span>，<span class="tex-math">0&lt;\alpha&lt;1</span>。如果该周期信号 <span class="tex-math">x(t)</span> 通过这个 LTI 系统，试确定 <span class="tex-math">W</span> 值取多大时，才能确保系统输出 <span class="tex-math">y(t)</span> 的平均功率至少是 <span class="tex-math">x(t)</span> 平均功率的 80%。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>已知一个周期为 <span class="tex-math">N=6</span> 的周期序列 <span class="tex-math">x[n]</span>，当 <span class="tex-math">0\le n&lt;6</span> 的序列值依次为 <span class="tex-math">1,-1,0,2,-0,</span>（原文如此），计算 <span class="tex-math">x[n]</span> 的 6 点 DFT 系数 <span class="tex-math">X[k]</span> 以及 <span class="tex-math">x[n]</span> 的 DFS 系数 <span class="tex-math">F_k</span>，<span class="tex-math">k\in Z</span>。</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>由差分方程 <span class="tex-math">y[n]-\dfrac{1}{2}y[n-1]=\displaystyle\sum_{k=0}^{3}\bigl(x[n-k]-2x[n-k-1]\bigr)</span> 和起始条件 <span class="tex-math">y[-1]=-2</span> 表示的离散时间因果系统，当系统输入 <span class="tex-math">x[n]=\delta[n]</span> 时，试用递推算法求系统的零状态响应 <span class="tex-math">y_{\mathrm{zs}}[n]</span> 和零输入响应 <span class="tex-math">y_{\mathrm{zi}}[n]</span>（各计算出前 5 个序列值）。</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>已知 <span class="tex-math">x[n]=\sin(\pi n/2)/(\pi n)</span>，<span class="tex-math">y[n]=x^2[n]</span>，求 <span class="tex-math">x[n]</span> 与 <span class="tex-math">y[n]</span> 的互相关函数 <span class="tex-math">R_{xy}[n]</span>。</p>
</dd>
</dl>
<dl class="exam-list">
<dt><span>二、</span></dt>
<dd>
<p>以 20.48 kHz 的采样频率对一模拟时域信号进行 DFT 频谱分析，取样点数为 1024。（12 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求其频谱分辨率，分别以模拟域频率 <span class="tex-math">\Delta f</span> 和数字域频率 <span class="tex-math">\Delta\omega</span> 表示；（6 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求谱线 <span class="tex-math">X(127)</span> 所对应的频率，分别以模拟域频率 <span class="tex-math">f_k</span> 和数字域频率 <span class="tex-math">\omega_k</span> 表示。（6 分）</p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>某系统当输入 <span class="tex-math">x(t)=\begin{cases}1, &amp; 0&lt;t&lt;2\\ 0, &amp; \text{其它}\end{cases}</span> 时，输出为 <span class="tex-math">y(t)=\begin{cases}1-\cos\pi t, &amp; 0\le t\le 2\\ 0, &amp; \text{其它}\end{cases}</span>。已知该系统是因果的连续时间 LTI 系统。试求：（15 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>该系统的单位冲激响应 <span class="tex-math">h(t)</span>，并概画出 <span class="tex-math">h(t)</span> 的波形；（9 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>试求该系统对于输入信号为 <span class="tex-math">x_1(t)=u(t)-u(t-1)</span> 的响应 <span class="tex-math">y_1(t)</span>，并概画出 <span class="tex-math">y_1(t)</span> 的波形。（6 分）</p>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>已知一因果的连续时间系统，在 <span class="tex-math">s</span> 平面上的零极点分布如图 4 所示，已知该系统的单位冲激响应 <span class="tex-math">h(t)</span> 的终值 <span class="tex-math">\lim\limits_{t\to\infty}h(t)=1</span>，系统的初始条件为 <span class="tex-math">y(0_-)=1</span>，<span class="tex-math">y'(0_-)=-1</span>，<span class="tex-math">y''(0_-)=3</span>。（28 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2014-grad-entrance-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>试求该系统的系统函数 <span class="tex-math">H(s)</span> 及其收敛域，并给出该系统的微分方程表示；（6 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>给出该系统使用积分器等实现的并联型、级联型实现结构；（8 分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>当输入 <span class="tex-math">x(t)=e^{-t}u(t)</span> 时，试求系统的零输入响应 <span class="tex-math">y_{zi}(t)</span>，<span class="tex-math">t\ge0</span>、零状态响应 <span class="tex-math">y_{zs}(t)</span>，<span class="tex-math">t\ge0</span>，自由响应 <span class="tex-math">y_{fr}(t)</span>，<span class="tex-math">t\ge0</span>、强迫响应 <span class="tex-math">y_{fo}(t)</span>，<span class="tex-math">t\ge0</span>，稳态响应 <span class="tex-math">y_{st}(t)</span>，<span class="tex-math">t\ge0</span> 和暂态响应 <span class="tex-math">y_{te}(t)</span>，<span class="tex-math">t\ge0</span>。（14 分）</p>
</dd>
</dl>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>对于如图 5(a) 所示的正交多路复用系统和图 5(b) 所示的解复用系统，两路输入信号 <span class="tex-math">x_1(t)</span>、<span class="tex-math">x_2(t)</span> 都是带限于 <span class="tex-math">\omega_M</span> 的信号，即当 <span class="tex-math">|\omega|&gt;\omega_M</span>，<span class="tex-math">X_1(\omega)=X_2(\omega)=0</span>，其中 <span class="tex-math">X_1(\omega)</span>、<span class="tex-math">X_2(\omega)</span> 分别是 <span class="tex-math">x_1(t)</span>、<span class="tex-math">x_2(t)</span> 的傅里叶频谱。设载波频率 <span class="tex-math">\omega_c</span> 远大于 <span class="tex-math">\omega_M</span>。试证明：</p>
<p><span class="tex-math">y_1(t)=x_1(t)</span>，<span class="tex-math">y_2(t)=x_2(t)</span>。（15 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2014-grad-entrance-fig-02.svg" alt="图 2" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2014-grad-entrance-fig-03.svg" alt="图 3" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2014-grad-entrance-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</div>
