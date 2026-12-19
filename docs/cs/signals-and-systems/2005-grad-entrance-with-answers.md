---
title: "2005 年硕士研究生入学考试信号与系统试卷及参考解答"
---

# 2005 年硕士研究生入学考试信号与系统试卷及参考解答

<div class="exam-links">

[试题](/cs/signals-and-systems/2005-grad-entrance) / [答案](/cs/signals-and-systems/2005-grad-entrance-answers) / **试题+答案** · [下载 PDF（186 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2005-grad-entrance-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2005-grad-entrance/2005-grad-entrance.tex)

</div>

<div class="exam-body" v-pre>
<p>说明：1. 本试卷共七大题，总共 150 分。2. 请看清每题的要求，特别注意黑体字。若结果是实函数，必须写出实函数表达式；若要求概画出图形的，必须作必要的标注。</p>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>已知当输入信号为 <span class="tex-math">x(t)</span> 时，某连续时间因 LTI 系统的输出信号为 <span class="tex-math">y(t)</span>，<span class="tex-math">x(t)</span> 和 <span class="tex-math">y(t)</span> 的波形如图 1.1 所示。试用<strong>时域方法</strong>求：（共 26 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>该系统的单位<strong>阶跃</strong>响应 <span class="tex-math">s(t)</span>，并概画出 <span class="tex-math">s(t)</span> 的波形；（12 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>在系统输入为图 1.2 所示的 <span class="tex-math">x_1(t)</span> 时的输出信号 <span class="tex-math">y_1(t)</span>，并概画出 <span class="tex-math">y_1(t)</span> 的波形。（14 分）</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2005-grad-entrance-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> <strong>1．解：</strong>可以用多种不同时域方法求该系统的单位阶跃响应 <span class="tex-math">s(t)</span>。</p>
<p><strong>方法一：</strong>先求单位阶跃响应 <span class="tex-math">h(t)</span>，再用 <span class="tex-math">s(t)=\int_{-\infty}^{t}h(\tau)\,\mathrm{d}\tau=h(t)*u(t)</span> 求出 <span class="tex-math">s(t)</span>。</p>
<p>由图 1.1 看出：<span class="tex-math">x(t)=u(t)-u(t-2)</span>（1 分）<br />
和 <span class="tex-math tex-display">\begin{align*}
y(t)&amp;=tu(t)-(t-1)u(t-1)-(t-2)u(t-2)+(t-3)u(t-3)\\
&amp;=tu(t)*[\delta(t)-\delta(t-1)-\delta(t-2)+\delta(t-3)]\\
&amp;=u(t)*u(t)*[\delta(t)-\delta(t-1)]*[\delta(t)-\delta(t-2)]\\
&amp;=[u(t)-u(t-2)]*[u(t)-u(t-1)]=x(t)*[u(t)-u(t-1)]\quad\text{（6 分）}
\end{align*}</span> 由于该系统是 LTI 系统，<span class="tex-math">y(t)=x(t)*h(t)</span>，对比上式可得 <span class="tex-math tex-display">\begin{equation*}
h(t)=u(t)-u(t-1)\quad\text{（1 分）}\tag{2-1}
\end{equation*}</span> <span class="tex-math">h(t)</span> 的波形如图 1.3 右图所示。</p>
<p><strong>或者</strong>，直接由图 1.1 看出 <span class="tex-math">y(t)=x(t)*[u(t)-u(t-1)]</span>，即如图 1.3 所示那样</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2005-grad-entrance-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p>由此得到：<span class="tex-math">h(t)=u(t)-u(t-1)</span>（1 分）</p>
<p><strong>还可以按</strong>如下方法求 <span class="tex-math">h(t)</span>：按照卷积积分的微分性质，<span class="tex-math">y'(t)=x'(t)*h(t)</span></p>
<p>显然，<span class="tex-math">x'(t)=\delta(t)-\delta(t-2)</span>（2 分），并由 <span class="tex-math">y(t)</span> 波形微分得到 <span class="tex-math">y'(t)</span> 波形如图 1.5 所示，即 <span class="tex-math tex-display">y'(t)=u(t)-u(t-1)-u(t-2)+u(t-3)\quad\text{（5 分）}</span> 因此得到：<span class="tex-math">h(t)=u(t)-u(t-1)</span>（1 分）</p>
<p>然后， <span class="tex-math tex-display">\begin{equation*}
s(t)=h(t)*u(t)=[u(t)-u(t-1)]*u(t)=tu(t)-(t-1)u(t-1)\quad\text{（2 分）}\tag{2-2}
\end{equation*}</span> <span class="tex-math">s(t)</span> 的波形如图 1.4 所示。（2 分）</p>
<p><strong>方法二：</strong>直接求出单位阶跃响应 <span class="tex-math">s(t)</span>。</p>
<p>LTI 系统的 <span class="tex-math">s(t)</span> 是系统输入为 <span class="tex-math">u(t)</span> 时的输出，由图 1.1 中的 <span class="tex-math">x(t)</span> 的波形可知， <span class="tex-math tex-display">u(t)=x(t)+x(t-2)+x(t-4)+\cdots=\sum_{n=0}^{\infty}x(t-2n)\text{；（4 分）}</span> 根据 LTI 系统满足线性性质，系统对 <span class="tex-math">u(t)</span> 的响应 <span class="tex-math">s(t)</span> 为： <span class="tex-math tex-display">s(t)=y(t)+y(t-2)+y(t-4)+\cdots=\sum_{n=0}^{\infty}y(t-2n)=tu(t)-(t-1)u(t-1)\quad\text{（4 分）}</span> 按上式波形叠加图见图 1.6（2 分），由此得到 <span class="tex-math">s(t)</span> 的波形见上面图 1.4。（2 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2005-grad-entrance-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
<p><strong>2．解：</strong>由 1. 小题已求得：<span class="tex-math">h(t)=u(t)-u(t-1)</span>，则有，<span class="tex-math">\dfrac{\mathrm{d}}{\mathrm{d}t}h(t)=\delta(t)-\delta(t-1)</span>（1 分）</p>
<p>该 LTI 系统当输入 <span class="tex-math">x_1(t)</span> 时的输出信号 <span class="tex-math">y_1(t)</span> 为： <span class="tex-math tex-display">\begin{align*}
y_1(t)&amp;=h(t)*x_1(t)=\frac{\mathrm{d}h(t)}{\mathrm{d}t}*\int_{-\infty}^{t}x_1(\tau)\,\mathrm{d}\tau=\left[\int_{-\infty}^{t}x_1(\tau)\,\mathrm{d}\tau\right]*[\delta(t)-\delta(t-1)]\\
&amp;=y_0(t)-y_0(t-1)\qquad\text{其中，}y_0(t)=\int_{-\infty}^{t}x_1(\tau)\,\mathrm{d}\tau\text{（2 分）}\tag{2-3}
\end{align*}</span> 由图 1.2 可得到：<span class="tex-math">x_1(t)=(\sin\pi t)[u(t)-u(t-1)]=\sin\pi t\,u(t)+\sin\pi(t-1)u(t-1)</span> <span class="tex-math tex-display">\begin{align*}
y_0(t)&amp;=\int_{-\infty}^{t}\sin\pi\tau\,u(\tau)\,\mathrm{d}\tau-\int_{-\infty}^{t}\sin\pi\tau\,u(\tau-1)\,\mathrm{d}\tau\\
&amp;=\left[\int_{0}^{t}\sin\pi\tau\,\mathrm{d}\tau\right]u(t)-\left[\int_{1}^{t}\sin\pi\tau\,\mathrm{d}\tau\right]u(t-1)\\
&amp;=\frac{1}{\pi}\bigl\{(1-\cos\pi t)u(t)+[1-\cos\pi(t-1)]u(t-1)\bigr\}\quad\text{（5 分）}
\end{align*}</span> <span class="tex-math">y_0(t)</span> 的波形如图 1.7 所示。（2 分）</p>
<p>将 <span class="tex-math">y_0(t)</span> 代入 (2-3) 式，得到所求系统输出为： <span class="tex-math tex-display">\begin{equation*}
y_1(t)=\frac{1}{\pi}\bigl\{(1-\cos\pi t)u(t)-[1-\cos\pi(t-2)]u(t-2)\bigr\}\quad\text{（2 分）}\tag{2-4}
\end{equation*}</span> <span class="tex-math">y_1(t)</span> 的波形如图 1.8 所示。（2 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2005-grad-entrance-with-answers-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
<p><strong>或者</strong>，还可以直接用如下的方法求 <span class="tex-math">y_1(t)</span>： <span class="tex-math tex-display">\begin{equation*}
y_1(t)=x_1(t)*h(t)=x_1(t)*[u(t)-u(t-1)]=y_0(t)-y_0(t-1)\quad\text{（4 分）}\tag{2-5}
\end{equation*}</span> 其中，<span class="tex-math">y_0(t)=x_1(t)*u(t)=\int_{-\infty}^{t}x_1(\tau)\,\mathrm{d}\tau</span>，它可以对图 1.2 中的 <span class="tex-math">x_1(t)</span> 波形直接滑动积分得到（6 分），其波形如图 1.7 中的 <span class="tex-math">y_0(t)</span> 所示（2 分），代入 (2-5) 式，得到图 1.8 所示的 <span class="tex-math">y_1(t)</span>。（2 分）</p>
<p><strong>本题如果用拉氏变换方法求，例如按如下方法正确求出 <span class="tex-math">h(t)</span>、<span class="tex-math">s(t)</span> 和 <span class="tex-math">y_1(t)</span>，按照题意（题目要求用时域方法求），可以考虑给一半分：</strong></p>
<p>1. <span class="tex-math">x(t)=u(t)-u(t-2)\ \xleftrightarrow{\ \ \mathrm{L}\ \ }\ \left\{\dfrac{1-\mathrm{e}^{-2s}}{s},\ R_x=\text{整个 S 平面}\right\}</span>（0.5 分） <span class="tex-math tex-display">\begin{aligned}
&amp;y(t)=tu(t)-(t-1)u(t-1)-(t-2)u(t-2)+(t-3)u(t-3)\\
&amp;\qquad\xleftrightarrow{\ \ \mathrm{L}\ \ }\ \left\{\frac{1-\mathrm{e}^{-s}-\mathrm{e}^{-2s}+\mathrm{e}^{-3s}}{s^2},\ R_y=\text{整个 S 平面}\right\}\text{（1 分）}
\end{aligned}</span> 该 LTI 系统是因果的，其系统函数及其收敛域为 <span class="tex-math tex-display">H(s)=\frac{Y(s)}{X(s)}=\frac{1-\mathrm{e}^{-s}-\mathrm{e}^{-2s}+\mathrm{e}^{-3s}}{s(1-\mathrm{e}^{-2s})}=\frac{1-\mathrm{e}^{-s}}{s},\quad R_h=\text{整个 S 平面（2 分）}</span> 该系统的单位阶跃响应 <span class="tex-math">s(t)</span> 的拉氏变换为 <span class="tex-math">S(s)=\dfrac{1-\mathrm{e}^{-s}}{s^2}</span>，<span class="tex-math">R_S=\{\operatorname{Re}\{s\}&gt;0\}</span>（0.5 分）</p>
<p>对上式取反拉氏变换，得到该系统的单位阶跃响应 <span class="tex-math">s(t)</span> 为 <span class="tex-math tex-display">\begin{equation*}
s(t)=tu(t)-(t-1)u(t-1)\quad\text{（1 分）}\tag{2-6}
\end{equation*}</span> <span class="tex-math">s(t)</span> 的波形如前面图 1.4 所示。（1 分）</p>
<p>2. 令 <span class="tex-math">y_1(t)\ \xleftrightarrow{\ \ \mathrm{L}\ \ }\ \{Y_1(s),\ R_{y1}\}</span>，且有 <span class="tex-math tex-display">x_1(t)=\sin\pi t\,u(t)+\sin\pi(t-1)u(t-1)\ \xleftrightarrow{\ \ \mathrm{L}\ \ }\ \left\{\frac{\pi(1+\mathrm{e}^{-s})}{s^2+\pi^2},\ R_{x1}=\text{整个 S 平面}\right\}\text{（1 分）}</span> <span class="tex-math tex-display">Y_1(s)=X(s)H(s)=\frac{\pi}{s(s^2+\pi^2)}(1-\mathrm{e}^{-s})(1+\mathrm{e}^{-s})=\frac{\pi}{s(s^2+\pi^2)}(1-\mathrm{e}^{-2s})\quad\text{（1 分）}</span> 上式中的 <span class="tex-math">\dfrac{\pi}{s(s^2+\pi^2)}</span> 可以部分分式展开为 <span class="tex-math">\dfrac{\pi}{s(s^2+\pi^2)}=\dfrac{1}{\pi}\left[\dfrac{1}{s}-\dfrac{s}{s^2+\pi^2}\right]</span>，代入上式，则有 <span class="tex-math tex-display">\begin{equation*}
Y_1(s)=\frac{\pi}{s(s^2+\pi^2)}(1-\mathrm{e}^{-2s})=\frac{1}{\pi}\left[\frac{1}{s}-\frac{s}{s^2+\pi^2}\right](1-\mathrm{e}^{-2s})\quad\text{（2 分）}\tag{2-7}
\end{equation*}</span> 上式反拉氏变换得到 <span class="tex-math tex-display">\begin{align*}
y_1(t)&amp;=\frac{1}{\pi}[1-\cos\pi t]u(t)*[\delta(t)-\delta(t-2)]\\
&amp;=\frac{1}{\pi}\bigl\{(1-\cos\pi t)u(t)-[1-\cos\pi(t-1)]u(t-1)\bigr\}\quad\text{（2 分）}\tag{2-8}
\end{align*}</span> <span class="exam-errata">（勘误：式 (2-8) 第二项应为 <span class="tex-math">[1-\cos\pi(t-2)]u(t-2)</span>）</span> <span class="tex-math">y_1(t)</span> 的波形见前面图 1.8（1 分）</p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>由差分方程 <span class="tex-math">y[n]-0.5y[n-1]=\sum\limits_{k=0}^{4}\bigl(x[n-k]-2x[n-k-1]\bigr)</span> 和非零起始条件 <span class="tex-math">y[-1]=1</span> 表示的离散时间<strong>因果</strong>系统，当系统输入 <span class="tex-math">x[n]=\delta[n]</span> 时，<strong>试用递推算法求</strong>：（共 16 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>该系统的零状态响应 <span class="tex-math">y_{\mathrm{zs}}[n]</span>（至少计算出前 6 个序列值）；（10 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>该系统的零输入响应 <span class="tex-math">y_{\mathrm{zi}}[n]</span>（至少计算出前 4 个序列值）；（6 分）</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>1．解：</strong>零状态响应 <span class="tex-math">y_{\mathrm{zs}}[n]</span> 的方程可以化为： <span class="tex-math tex-display">y_{\mathrm{zs}}[n]-0.5y_{\mathrm{zs}}[n-1]=x[n]-x[n-1]-x[n-2]-x[n-3]-x[n-4]-2x[n-5]\text{；}</span> 即 <span class="tex-math tex-display">y_{\mathrm{zs}}[n]=0.5y_{\mathrm{zs}}[n-1]+x[n]-x[n-1]-x[n-2]-x[n-3]-x[n-4]-2x[n-5]\text{；（3 分）}</span> 且有 <span class="tex-math">y_{\mathrm{zi}}[n]=0</span>，<span class="tex-math">n&lt;0</span>（1 分）<span class="exam-errata">（勘误：此处求零状态响应，原文误作 <span class="tex-math">y_{\mathrm{zi}}[n]=0</span>，应为 <span class="tex-math">y_{\mathrm{zs}}[n]=0</span>）</span></p>
<p>当输入 <span class="tex-math">x[n]=\delta[n]</span> 时，递推计算出的零状态响应 <span class="tex-math">y_{\mathrm{zs}}[n]</span> 的前 6 个序列值分别为： <span class="tex-math tex-display">\begin{align*}
&amp;y_{\mathrm{zs}}[0]=1\text{；（1 分）}\\
&amp;y_{\mathrm{zs}}[1]=-1/2\text{；（1 分）}\\
&amp;y_{\mathrm{zs}}[2]=-5/4\text{；（1 分）}\\
&amp;y_{\mathrm{zs}}[3]=-13/8\text{；（1 分）}\\
&amp;y_{\mathrm{zs}}[4]=-29/16\text{；（1 分）}\\
&amp;y_{\mathrm{zs}}[5]=-93/32\text{。（1 分）}
\end{align*}</span></p>
<p><strong>2．解：</strong>零输入响应 <span class="tex-math">y_{\mathrm{zi}}[n]</span> 的递推方程可以化为： <span class="tex-math tex-display">y_{\mathrm{zi}}[n]=0.5y_{\mathrm{zi}}[n-1]\text{；且有 }y_{\mathrm{zi}}[-1]=y[-1]=-1\text{；（2 分）}</span> <span class="exam-errata">（勘误：题干给定 <span class="tex-math">y[-1]=1</span>，原文误作 <span class="tex-math">-1</span>（后续递推值亦据此计算））</span> 递推计算出的零状态响应 <span class="tex-math">y_{\mathrm{zi}}[n]</span> 的前 4 个序列值分别为： <span class="tex-math tex-display">\begin{align*}
&amp;y_{\mathrm{zi}}[0]=-1/2\text{；（1 分）}\\
&amp;y_{\mathrm{zi}}[1]=-1/4\text{；（1 分）}\\
&amp;y_{\mathrm{zi}}[2]=-1/8\text{；（1 分）}\\
&amp;y_{\mathrm{zi}}[3]=-1/16\text{；（1 分）}
\end{align*}</span></p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>已知连续时间信号 <span class="tex-math">x(t)=\dfrac{\sin[2\pi(10^3t-1)]}{2\pi(t-10^{-3})}\cos(2\pi\times10^6t)</span> 毫安，若它是能量信号，试求其能谱密度函数和它在单位电阻上消耗的能量；若它是功率信号，则求其功率谱密度函数和它在单位电阻上消耗的平均功率。（共 14 分）</p>
<p><strong>【解答】</strong> 令： <span class="tex-math tex-display">x_1(t)=\frac{\sin[2\pi\times10^3t]}{2\pi t}\qquad\text{和}\qquad x_2(t)=x_1(t-10^{-3})\text{；}</span> 则有 <span class="tex-math">x(t)=x_2(t)\times\cos(2\pi\times10^6t)</span></p>
<p>由于 <span class="tex-math">x_2(t)</span> 仅仅是对 <span class="tex-math">x_1(t)</span> 的时延；<span class="tex-math">x(t)</span> 是对 <span class="tex-math">x_2(t)</span> 的调制；<span class="tex-math">x_1(t)</span> 是能量信号，整个 <span class="tex-math">x(t)</span> 是能量信号。（2 分）</p>
<p>利用帕什瓦尔定理求连续时间信号 <span class="tex-math">x(t)</span> 在单位电阻上消耗的能量</p>
<p>再令：<span class="tex-math">x_i(t)\ \xleftrightarrow{\ \ \mathrm{CFT}\ \ }\ X_i(\omega)</span>，<span class="tex-math">i=1,\ 2</span>和<span class="tex-math">x(t)\ \xleftrightarrow{\ \ \mathrm{CFT}\ \ }\ X(\omega)</span></p>
<p>则有 <span class="tex-math tex-display">|X_2(\omega)|=X_1(\omega)=\begin{cases}0.5, &amp; |\omega|&lt;2\pi\times10^3\\ 0, &amp; |\omega|&gt;2\pi\times10^3\end{cases}\quad\text{（2 分）}</span> 和 <span class="tex-math tex-display">|X(\omega)|=\frac{1}{2\pi}X_1(\omega)*\pi[\delta(\omega+2\pi\times10^6)+\delta(\omega-2\pi\times10^6)]\quad\text{（4 分）}</span> <span class="tex-math">x(t)</span> 的幅度频谱 <span class="tex-math">|X(\omega)|</span> 如图 3.1 所示。（2 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2005-grad-entrance-with-answers-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
<p><span class="tex-math">x(t)</span> 在单位电阻上消耗的能量 <span class="tex-math">E_x</span> 为： <span class="tex-math tex-display">E_x=\frac{1}{2\pi}\int_{-\infty}^{\infty}|X(\omega)|^2\,\mathrm{d}\omega=10^{-3}(J)\quad\text{（4 分）}</span></p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>已知 <span class="tex-math">\tilde{x}[n]</span> 是周期为 4 的周期序列，且已知 8 点序列 <span class="tex-math">x[n]=\tilde{x}[n]</span>，<span class="tex-math">0\le n\le7</span>，的 8 点 DFT 系数为：<span class="tex-math">X(0)=X(2)=X(4)=X(6)=1</span>，<span class="tex-math">X(k)=0</span>，其它 <span class="tex-math">k</span>。试求：（共 24 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>周期序列 <span class="tex-math">\tilde{x}[n]</span>，并概画出它的序列图形；（12 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>该周期序列 <span class="tex-math">\tilde{x}[n]</span> 通过单位冲激响应为 <span class="tex-math">h[n]=(-1)^2\dfrac{\sin^2(\pi n/2)}{\pi^2n^2}</span><span class="exam-errata">（勘误：原文作 <span class="tex-math">(-1)^2</span>，参考解答按 <span class="tex-math">(-1)^n</span> 求解）</span>的数字滤波器后的输出 <span class="tex-math">y[n]</span>，并概画出它的序列图形。（12 分）</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>1．解：</strong>先利用 IDFT 求 <span class="tex-math">x[n]</span>，<span class="tex-math">0\le n\le7</span>：</p>
<p>即 <span class="tex-math tex-display">x[n]=\frac{1}{8}\sum_{k=0}^{7}X(k)e^{\mathrm{j}\frac{2\pi}{8}kn}=\frac{1}{8}\times[1+(-1)^n+(\mathrm{j})^n+(-\mathrm{j})^n]=\frac{1}{8}\left[1+(-1)^n+2\cos\frac{\pi n}{2}\right]\text{，（8 分）}</span> 计算得到： <span class="tex-math tex-display">x[n]=\begin{cases}0.5 &amp; n=0,\ 4\\ 0 &amp; n\ne0,\ 4\end{cases}\text{，}\quad 0\le n\le7\text{（2 分）}</span> <span class="tex-math">\tilde{x}[n]</span> 是 <span class="tex-math">x[n]</span> 以周期为 8 的周期延拓，它的序列图形如图 4.1 所示。（1 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2005-grad-entrance-with-answers-fig-06.svg" alt="图 6" loading="lazy" /></span></div>
</div>
<p>即 <span class="tex-math tex-display">\begin{equation*}
\tilde{x}[n]=\sum_{l=-\infty}^{\infty}x[n-8l]=\frac{1}{2}\sum_{l=-\infty}^{\infty}\delta[n-4l]\quad\text{（1 分）}\tag{4-1}
\end{equation*}</span> <strong>或者</strong>，由于 <span class="tex-math">\tilde{x}[n]</span> 是周期为 4 的周期序列，8 点序列 <span class="tex-math">x[n]=\tilde{x}[n]</span>，<span class="tex-math">0\le n\le7</span>，包含了 <span class="tex-math">\tilde{x}[n]</span> 的两个完整的周期。根据 DFT 的性质，4 点序列 <span class="tex-math">x_0[n]=\tilde{x}[n]</span>，<span class="tex-math">0\le n\le3</span>，的 4 点 DFT 系数为：<span class="tex-math">X_0(k)=0.5X(2k)=0.5</span>，<span class="tex-math">0\le k\le3</span>，其中 <span class="tex-math">X(k)</span>，<span class="tex-math">0\le k\le7</span>，就是已知的 8 点 DFT 系数（6 分）。再用 4 点 IDFT，求出 4 点序列的序列值：<span class="tex-math">x_0[0]=0.5</span>，<span class="tex-math">x_0[n]=0</span>，<span class="tex-math">1\le n\le3</span>（4 分）。<span class="tex-math">\tilde{x}[n]</span> 是 <span class="tex-math">x_0[n]</span> 以 4 的周期延拓，其序列图形如图 4.1 所示。（1 分）</p>
<p><strong>2．解：</strong>先求该离散时间 LTI 系统的频率响应 <span class="tex-math">\tilde{H}(\varOmega)</span></p>
<p>令：<span class="tex-math">h_1[n]=\dfrac{\sin(\pi n/2)}{\pi n}\ \xleftrightarrow{\ \ \mathrm{DTFT}\ \ }\ \tilde{H}_1(\varOmega)</span>和<span class="tex-math">h[n]=(-1)^nh_1^2[n]\ \xleftrightarrow{\ \ \mathrm{DTFT}\ \ }\ \tilde{H}(\varOmega)</span></p>
<p>则有 <span class="tex-math tex-display">\begin{equation*}
\tilde{H}_1(\varOmega)=\begin{cases}1, &amp; |\varOmega|&lt;\pi/2\\ 0, &amp; |\varOmega|&gt;\pi/2\end{cases}\text{，在主值区间 }(-\pi,\ \pi)\text{ 内（1 分）}\tag{4-2}
\end{equation*}</span> <span class="tex-math">\tilde{H}_1(\varOmega)</span> 图形如图 4.2 所示。（1 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2005-grad-entrance-with-answers-fig-07.svg" alt="图 7" loading="lazy" /></span></div>
</div>
<p>根据频域卷积性质和频移 <span class="tex-math">\pi</span> 的频移性质，则有 <span class="tex-math tex-display">\tilde{H}(\varOmega)=(1/2\pi)\tilde{H}_1(\varOmega)\circledast\tilde{H}_1(\varOmega)\circledast\delta(\varOmega-\pi)\text{；}</span> <span class="tex-math">\tilde{H}(\varOmega)</span> 的图形如图 4.3 所示。（3 分）</p>
<p>由 (4-1) 式或图 4.1，<span class="tex-math">\tilde{x}[n]</span> 的 DFS 系数为： <span class="tex-math tex-display">\tilde{X}_k=1/8\text{，}\quad k=0,\ \pm1,\ \pm2,\ \pm3\ \cdots\text{，谱线间隔为 }\varOmega=\pi/2\text{（2 分）}</span> 或者，<span class="tex-math">\tilde{x}[n]</span> 的 DTFT 为：<span class="tex-math">\tilde{X}(\varOmega)=\dfrac{\pi}{4}\sum\limits_{k=-\infty}^{\infty}\delta\Bigl(\varOmega-k\dfrac{\pi}{2}\Bigr)</span>（2 分）</p>
<p><span class="tex-math">\tilde{x}[n]</span> 通过 <span class="tex-math">\tilde{H}(\varOmega)</span> 后的输出 <span class="tex-math">y[n]</span> 也是周期为 4 的周期序列，它的 DFS 系数为 <span class="tex-math tex-display">\tilde{Y}_k=\begin{cases}1/32, &amp; k=\pm1,\ \pm3,\ \pm5,\ \cdots\\ 1/16, &amp; k=\pm2,\ \pm6,\ \pm10,\ \cdots\end{cases}\text{，谱线间隔为 }\varOmega=\pi/2\text{（2 分）}</span> 或者，<span class="tex-math">y[n]</span> 的 DTFT 为 <span class="tex-math tex-display">\tilde{Y}(\varOmega)=\tilde{X}(\varOmega)\tilde{H}(\varOmega)=\frac{\pi}{16}\sum_{k=-\infty}^{\infty}\delta\Bigl[\varOmega-(2k-1)\frac{\pi}{2}\Bigr]+\frac{\pi}{8}\sum_{k=-\infty}^{\infty}\delta[\varOmega-(2k-1)\pi]\quad\text{（2 分）}</span> 由 DFS 的合成公式或 DTFT 反变换，输出序列 <span class="tex-math">y[n]</span> 为 <span class="tex-math tex-display">\begin{equation*}
y[n]=\frac{1}{16}\mathrm{e}^{\mathrm{j}\pi n}+\frac{1}{32}\Bigl[\mathrm{e}^{\mathrm{j}(\pi/2)n}+\mathrm{e}^{-\mathrm{j}(\pi/2)n}\Bigr]=\frac{1}{16}\left[(-1)^n+\cos\Bigl(\frac{\pi n}{2}\Bigr)\right]\quad\text{（2 分）}\tag{4-3}
\end{equation*}</span> 它的序列图形如图 4.4 所示（1 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2005-grad-entrance-with-answers-fig-08.svg" alt="图 8" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>已知 <span class="tex-math">x(t)</span> 是最高频率为 4 kHz 的连续时间带限信号，（共 24 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>若对 <span class="tex-math">x(t)</span> 进行<strong>平顶抽样</strong>获得的已抽样信号 <span class="tex-math">x_{\mathrm{P}}(t)</span> 如图 5 所示，试求由 <span class="tex-math">x_{\mathrm{P}}(t)</span> 恢复出 <span class="tex-math">x(t)</span> 的重构滤波器的频率响应 <span class="tex-math">H_{\mathrm{L}}(\omega)</span>，并概画出其幅频响应和相频响应；（16 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2005-grad-entrance-with-answers-fig-09.svg" alt="图 9" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>你在 1 小题求得的重构滤波器为什么不可实现？为实现<strong>无失真</strong>恢复原信号，需对抽样频率和重构滤波器频率响应 <span class="tex-math">H_{\mathrm{L}}(\omega)</span> 作怎样的修改？（8 分）</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>1．解：</strong>图 5 的平顶抽样信号 <span class="tex-math">x_{\mathrm{P}}(t)</span> 可表示为 <span class="tex-math tex-display">\begin{equation*}
x_{\mathrm{P}}(t)=x(t)\sum_{n=-\infty}^{\infty}\delta(t-nT)=\left[\sum_{n=-\infty}^{\infty}x(nT)\delta(t-nT)\right]*h_0(t)\quad\text{（2 分）}\tag{5-1}
\end{equation*}</span> 其中， <span class="tex-math tex-display">\begin{equation*}
h_0(t)=\begin{cases}1, &amp; 0&lt;t&lt;T/2\\ 0, &amp; t&lt;0,\ t&gt;T/2\end{cases}\text{ 是零阶保持系统的单位冲激响应（0.5 分）}\tag{5-2}
\end{equation*}</span> <span class="tex-math">h_0(t)</span> 的波形如图 5.1 所示。（0.5 分）由于带限信号 <span class="tex-math">x(t)</span> 的最高频率为 4 kHz，抽样间隔 <span class="tex-math">T=125</span> 微秒，即抽样频率为 8 kHz，故上述抽样是临界抽样。</p>
<p>若令：<span class="tex-math">x(t)\ \xleftrightarrow{\ \ \mathrm{CFT}\ \ }\ X(\omega)=0</span>，<span class="tex-math">|\omega|&gt;8\pi\times10^3</span>（假设如图 5.1 所示）</p>
<p>和<span class="tex-math">x_{\mathrm{P}}(t)\ \xleftrightarrow{\ \ \mathrm{CFT}\ \ }\ X_{\mathrm{P}}(\omega)</span></p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2005-grad-entrance-with-answers-fig-10.svg" alt="图 10" loading="lazy" /></span></div>
</div>
<p>根据傅里叶变换的频域卷积性质和时域卷积性质，则有 <span class="tex-math tex-display">\begin{equation*}
X_{\mathrm{P}}(\omega)=\left\{\frac{1}{2\pi}X(\omega)*P(\omega)\right\}H_0(\omega)\quad\text{（2 分）}\tag{5-3}
\end{equation*}</span> 其中，<span class="tex-math">P(\omega)</span> 和 <span class="tex-math">H_0(\omega)</span> 分别是单位周期冲激串 <span class="tex-math">p(t)=\sum\limits_{n=-\infty}^{\infty}\delta(t-nT)</span> 和 (5-2) 式表示的零阶保持系统 <span class="tex-math">h_0(t)</span> 的傅里叶变换，且有 <span class="tex-math tex-display">P(\omega)=\frac{2\pi}{T}\sum_{k=-\infty}^{\infty}\delta\Bigl(\omega-k\frac{2\pi}{T}\Bigr)\qquad\text{和}\qquad H_0(\omega)=\frac{T}{2}\mathrm{Sa}\Bigl(\frac{\omega T}{4}\Bigr)\mathrm{e}^{-\mathrm{j}\frac{\omega T}{4}}\text{（2 分），}</span> 其中 <span class="tex-math">\mathrm{e}^{-\mathrm{j}\frac{\omega T}{4}}</span> 是移线性相移因子。<span class="tex-math">H_0(\omega)</span> 的实部如图 5.1 所示。（1 分）把他们代入 (5-3) 式，得到 <span class="tex-math tex-display">\begin{equation*}
X_{\mathrm{P}}(\omega)=\frac{1}{T}\left\{\sum_{k=-\infty}^{\infty}X\Bigl(\omega-k\frac{2\pi}{T}\Bigr)\right\}\frac{T}{2}\mathrm{Sa}\Bigl(\frac{\omega T}{4}\Bigr)\mathrm{e}^{-\mathrm{j}\frac{\omega T}{4}}\quad\text{（3 分）}\tag{5-4}
\end{equation*}</span> 其中，<span class="tex-math">\mathrm{e}^{-\mathrm{j}\frac{\omega T}{4}}</span> 是移线性相移因子。<span class="tex-math">X_{\mathrm{P}}(\omega)</span> 的实部如图 5.2 所示。（1 分）</p>
<p>如果要从 <span class="tex-math">x_{\mathrm{P}}(t)</span> 恢复出 <span class="tex-math">x(t)</span>，只要把 <span class="tex-math">X_{\mathrm{P}}(\omega)</span> 变成 <span class="tex-math">X(\omega)</span> 即可。由图 5.1 和图 5.2，以及 (5-4) 式可知，为了 <span class="tex-math">X(\omega)=X_{\mathrm{P}}(\omega)H_{\mathrm{L}}(\omega)</span>，重构滤波器 <span class="tex-math">H_{\mathrm{L}}(\omega)</span> 应为 <span class="tex-math tex-display">\begin{equation*}
H_{\mathrm{L}}(\omega)=\begin{cases}\dfrac{2}{\mathrm{Sa}(\omega T/4)}\mathrm{e}^{\mathrm{j}\frac{\omega T}{4}}, &amp; |\omega|&lt;\dfrac{\pi}{T}\\[3mm] 0, &amp; |\omega|&lt;\pi/T\end{cases}\text{，其中，}\frac{\pi}{T}=8\pi\times10^3\text{（3 分）}\tag{5-5}
\end{equation*}</span> <span class="exam-errata">（勘误：式 (5-5) 第二分支条件应为 <span class="tex-math">|\omega|&gt;\pi/T</span>）</span> 所求重构滤波器 <span class="tex-math">H_{\mathrm{L}}(\omega)</span> 的幅频特性 <span class="tex-math">|H_{\mathrm{L}}(\omega)|</span> 和相频特性 <span class="tex-math">\varphi_{\mathrm{L}}(\omega)</span> 如图 5.2 所示（1 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2005-grad-entrance-with-answers-fig-11.svg" alt="图 11" loading="lazy" /></span></div>
</div>
<p><strong>2．解：</strong>1. 小题求得的所求重构滤波器 <span class="tex-math">H_{\mathrm{L}}(\omega)</span> 是不可能实现的，（1 分）理由如下：</p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p><span class="tex-math">H_{\mathrm{L}}(\omega)</span> 的过渡带等于 0，其单位冲激响应 <span class="tex-math">h_{\mathrm{L}}(t)\ne0</span>，<span class="tex-math">t&lt;0</span>，即它是一个连续时间非因果滤波器；（1 分）</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>它的相频特性 <span class="tex-math">\varphi_{\mathrm{L}}(\omega)</span> 意味着超前 <span class="tex-math">T/2</span>，也无法做到。（1 分）</p>
</dd>
</dl>
<p>为了从图 5 所示的平顶抽样信号 <span class="tex-math">x_{\mathrm{P}}(t)</span> 中实现<strong>无失真</strong>恢复原信号，针对上述两点理由，需要做两个修改：</p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>采用过抽样，给重构滤波器留出保护带，比如抽样率增加到 10 KHz；（2 分）</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>重构滤波器 <span class="tex-math">H_{\mathrm{L}}(\omega)</span> 修改为 <span class="tex-math tex-display">\begin{equation*}
H_{\mathrm{L}}(\omega)=\begin{cases}\dfrac{2}{\mathrm{Sa}(\omega T/4)}, &amp; |\omega|&lt;8\pi\times10^3\\[3mm] 0, &amp; |\omega|&gt;\pi\times10^4\end{cases}\text{，}\tag{5-6}
\end{equation*}</span></p>
</dd>
</dl>
<p>在 <span class="tex-math">H_{\mathrm{L}}(\omega)</span> 的过渡带（<span class="tex-math">8\pi\times10^3&lt;|\omega|&lt;\pi\times10^4</span>）范围内，<span class="tex-math">H_{\mathrm{L}}(\omega)=</span> 任意，只要可实现就行。这样，<span class="tex-math">x_{\mathrm{P}}(t)</span> 通过 (5-6) 式的重构滤波器 <span class="tex-math">H_{\mathrm{L}}(\omega)</span> 的输出为 <span class="tex-math">x(t-T/2)</span>。（3 分）</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>如图 6 的信号流图所示的数字滤波器，试求：（共 22 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>它的系统函数 <span class="tex-math">H(z)</span> 及其收敛域，并画出它用一个一阶全通滤波器和一个 4 阶 FIR 滤波器的<strong>级联</strong>实现的方框图或信号流图；（12 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>概画出该数字滤波器的幅频响应 <span class="tex-math">\bigl|\tilde{H}(\varOmega)\bigr|</span>（或 <span class="tex-math">\bigl|H(\mathrm{e}^{\mathrm{j}\varOmega})\bigr|</span>）。（10 分）</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2005-grad-entrance-with-answers-fig-12.svg" alt="图 12" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> <strong>1．解：</strong>图 6 的信号流图表示的数字滤波器输出和输入像函数之间的关系可以写成为 <span class="tex-math tex-display">\begin{align*}
&amp;Y(z)=W(z)-W(z)z^{-1}-W(z)z^{-2}-W(z)z^{-3}-W(z)z^{-4}-2W(z)z^{-5}\quad\text{（1 分）}\\
&amp;W(z)=0.5W(z)z^{-1}+0.1X(z)\text{，（1 分）}
\end{align*}</span> 联立上述两式得到 <span class="tex-math tex-display">Y(z)=\frac{X(z)}{1-0.5z^{-1}}[1-z^{-1}-z^{-2}-z^{-3}-z^{-4}-2z^{-5}]\quad\text{（1 分）}</span> 该数字滤波器的系统函数为 <span class="tex-math tex-display">\begin{align*}
H(z)=\frac{Y(z)}{X(z)}&amp;=\frac{1-z^{-1}-z^{-2}-z^{-3}-z^{-4}-2z^{-5}}{10(1-0.5z^{-1})}\\
&amp;=\frac{0.1(1-2z^{-1})}{1-0.5z^{-1}}(1+z^{-1}+z^{-2}+z^{-3}+z^{-4})\quad\text{（3 分）}\tag{6-1}
\end{align*}</span> 其中，一阶系统函数 <span class="tex-math">\dfrac{1-2z^{-1}}{1-0.5z^{-1}}</span> 是一阶全通函数，<span class="tex-math">(1+z^{-1}+z^{-2}+z^{-3}+z^{-4})</span> 是 4 阶 FIR 滤波器的系统函数，两者相乘即为两个滤波器级联，其级联实现方框图见图 6.1。（6 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2005-grad-entrance-with-answers-fig-13.svg" alt="图 13" loading="lazy" /></span></div>
</div>
<p><strong>或者</strong>，图 6 是直接 II 型实现结构的信号流图，可以直接写出该数字滤波器的差分方程 <span class="tex-math tex-display">y[n]-0.5y[n-1]=x[n]-x[n-1]-x[n-2]-x[n-3]-x[n-4]-2x[n-5]\quad\text{（3 分）}</span> 由上述方程写出该数字滤波器的的系统函数 <span class="tex-math">H(z)</span>。（见前面 (6.1) 式）（3 分）</p>
<p><strong>2．解：</strong>由 1. 小题求得的 (6.1) 式可写成 <span class="tex-math tex-display">H(z)=H_0H_1(z)H_2(z)\qquad\text{和}\qquad\text{数字滤波器频率响应 }\tilde{H}(\varOmega)=H_0\tilde{H}_1(\varOmega)\tilde{H}_2(\varOmega)</span> 其中，<span class="tex-math">H_0=0.1</span>；<span class="tex-math">H_1(z)=\dfrac{1-2z^{-1}}{1-0.5z^{-1}}</span>，它是一阶全通系统，极点 <span class="tex-math">p=0.5</span>，零点 <span class="tex-math">z=2</span>；</p>
<p>和<span class="tex-math">H_2(z)=(1+z^{-1}+z^{-2}+z^{-3}+z^{-4})</span>，它是 FIR 滤波器。</p>
<p>该数字滤波器幅频响应为：<span class="tex-math">\bigl|\tilde{H}(\varOmega)\bigr|=|H_0|\bigl|\tilde{H}_1(\varOmega)\bigr|\bigl|\tilde{H}_2(\varOmega)\bigr|</span>（2 分）</p>
<p>其中，<span class="tex-math">|H_0|=0.1</span>；<span class="tex-math">\bigl|\tilde{H}_1(\varOmega)\bigr|=2</span>；（2 分）</p>
<p>FIR 滤波器 <span class="tex-math">H_2(z)</span> 的单位冲激响应 <span class="tex-math">h_2[n]</span> 为 <span class="tex-math tex-display">h_2[n]=\delta[n]+\delta[n-1]+\delta[n-2]+\delta[n-3]+\delta[n-4]=u[n]-u[n-5]\quad\text{（1 分）}</span> <span class="tex-math">h_2[n]</span> 序列图形见图 6.1，它的幅频响应为 <span class="tex-math">\bigl|\tilde{H}_2(\varOmega)\bigr|=\left|\dfrac{\sin(5\varOmega/2)}{\sin(\varOmega/2)}\right|</span>（见图 6.2）（3 分）</p>
<p>因此，该数字滤波器幅频响应为：<span class="tex-math">\bigl|\tilde{H}(\varOmega)\bigr|=0.2\left|\dfrac{\sin(5\varOmega/2)}{\sin(\varOmega/2)}\right|</span>（1 分）</p>
<p><span class="tex-math">\bigl|\tilde{H}(\varOmega)\bigr|</span> 的图形如图 6.3 所示（1 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2005-grad-entrance-with-answers-fig-14.svg" alt="图 14" loading="lazy" /></span></div>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2005-grad-entrance-with-answers-fig-15.svg" alt="图 15" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>某连续时间实的<strong>因果</strong> LTI 系统的零、极点见图 7，并已知 <span class="tex-math">\displaystyle\int_{0_-}^{\infty}h(t)\,\mathrm{d}t=1.5</span>，其中 <span class="tex-math">h(t)</span> 为该系统的单位冲激响应。试求：（共 24 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>它是什么类型的系统（全通或最小相移系统），并求 <span class="tex-math">h(t)</span>（应为<strong>实函数</strong>）；（14 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>写出它的线性实系数微分方程表示；（2 分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>它的<strong>逆系统</strong>的单位冲激响应 <span class="tex-math">h_{\mathrm{I}}(t)</span>，该逆系统是可以实现（即既因果又稳定）的吗？（8 分）</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>1．解：</strong>该因果系统为最小相位滤波器，由图 7 的系统零、极点分布，可写出其系统函数为 <span class="tex-math tex-display">H(s)=H_0\frac{(s+1)^2(s+3)}{[(s+1)^2+4](s+2)},\qquad\operatorname{Re}\{s\}&gt;-1\text{（4 分）}</span> 并由 <span class="tex-math">\int_{0_-}^{\infty}h(t)\,\mathrm{d}t=1.5</span> 求出其中的实常数 <span class="tex-math">H_0</span>，即 <span class="tex-math">H(0)=\int_{-\infty}^{\infty}h(t)\,\mathrm{d}t=\int_{0_-}^{\infty}h(t)\,\mathrm{d}t=1.5</span>。代入上式求得<span class="tex-math">H_0=5</span>（2 分）。最终得到该系统的系统函数及其收敛域如下 <span class="tex-math tex-display">\begin{equation*}
H(s)=\frac{5(s^3+5s^2+7s+3)}{s^3+4s^2+9s+10},\qquad\operatorname{Re}\{s\}&gt;-1\tag{7-1}
\end{equation*}</span> 将上述有理系统函数用长除法和部分分式展开为 <span class="tex-math tex-display">H(s)=5+\frac{5s^2-10s-35}{[(s+1)^2+4](s+2)}=5+\frac{1}{s+2}+\frac{4s}{(s+1)^2+2^2}-10\frac{2}{(s+1)^2+2^2}\quad\text{（4 分）}</span> 由于是因果 LTI 系统，其 <span class="tex-math">h(t)=0</span>，<span class="tex-math">t&lt;0</span>，因此，对上述部分分式反拉氏变换求得 <span class="tex-math tex-display">h(t)=5\delta(t)+\mathrm{e}^{-2t}u(t)+4\mathrm{e}^{-t}(\cos2t)u(t)-10\mathrm{e}^{-t}(\sin2t)u(t)\quad\text{（4 分）}</span></p>
<p><strong>2．解：</strong>按照 (7-1) 式的有理系统函数，可以直接写出该因果 LTI 系统的微分方程如下 <span class="tex-math tex-display">\frac{\mathrm{d}^3y(t)}{\mathrm{d}t^3}+4\frac{\mathrm{d}^2y(t)}{\mathrm{d}t^2}+9\frac{\mathrm{d}y(t)}{\mathrm{d}t}+10y(t)=5\frac{\mathrm{d}^3x(t)}{\mathrm{d}t^3}+15\frac{\mathrm{d}^2x(t)}{\mathrm{d}t^2}+35\frac{\mathrm{d}x(t)}{\mathrm{d}t}+25x(t)\quad\text{（2 分）}</span></p>
<p><strong>3．解：</strong>该系统的逆系统之系统函数 <span class="tex-math">H_{\mathrm{I}}(s)</span> 及其收敛域为 <span class="tex-math tex-display">\begin{equation*}
H_{\mathrm{I}}(s)=0.2\frac{s^3+4s^2+9s+10}{(s+1)^2(s+3)}=0.2\left[1+\frac{-s^2+2s+7}{(s+1)^2(s+3)}\right],\quad\operatorname{Re}\{s\}&gt;-1\text{（1 分）}\tag{7-2}
\end{equation*}</span> 并进一步可以部分分式展开为 <span class="tex-math tex-display">H_{\mathrm{I}}(s)=0.2+\frac{0.4}{(s+1)^2}+\frac{0.2}{s+1}-\frac{0.4}{s+3},\quad\operatorname{Re}\{s\}&gt;-1\text{（3 分）}</span> 这是一个因果稳定的系统函数，对上述部分分式进行反拉氏变换求得 <span class="tex-math tex-display">h_{\mathrm{I}}(t)=0.2\delta(t)+0.2\mathrm{e}^{-t}u(t)+0.4t\mathrm{e}^{-t}u(t)-0.4\mathrm{e}^{-3t}u(t)\quad\text{（3 分）}</span> 因此，该逆系统是既稳定，又可以因果实现。（1 分）</p>
</dd>
</dl>
</div>
