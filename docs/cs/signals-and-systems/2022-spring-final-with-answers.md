---
title: "2022 年春季学期信号与系统期末试卷及参考解答"
---

# 2022 年春季学期信号与系统期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/cs/signals-and-systems/2022-spring-final) / [答案](/cs/signals-and-systems/2022-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2022-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（99 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2022-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2022-spring-final/2022-spring-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2022-spring-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2022-spring-final-2.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>计算下列各小题：（每小题 6 分、共 48 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>已知连续时间函数 <span class="tex-math">x(t)=1</span>，离散时间序列 <span class="tex-math">x[n]=1</span>，试分别求其傅里叶变换的像函数。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">x(t)=1\longleftrightarrow 2\pi\delta(\omega),\qquad
x[n]=1\longleftrightarrow 2\pi\sum_{l=-\infty}^{\infty}\delta(\Omega-2\pi l)</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求 <span class="tex-math">\dfrac{1}{2}[1+(-1)^n]u[n]</span> 的 <span class="tex-math">Z</span> 变换</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">x[n]=\frac12[1+(-1)^n]u[n]=\begin{cases}0, &amp; n=1,3,5,\cdots\\ 1, &amp; n=0,2,4,\cdots\\ 0, &amp; n\leq -1\end{cases}</span> <span class="tex-math tex-display">\therefore\ X(z)=\sum_{n=-\infty}^{+\infty}x[n]z^{-n}=z^0+z^{-2}+z^{-4}+\cdots=\frac{1}{1-z^{-2}},\quad |z|&gt;1</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知一个 4 点序列 <span class="tex-math">x[n]</span> 的值分别为 1，0，2，<span class="tex-math">-2</span>，试求其 4 点的 DFT 系数 <span class="tex-math">X[k]</span></p>
<p><strong>【解答】</strong> <span class="tex-math">M=4</span>，<span class="tex-math">\Omega_0=\dfrac{\pi}{2}</span>，由 <span class="tex-math">X[k]=\displaystyle\sum_{n=0}^{3}x[n]e^{-jkn\Omega_0}</span> <span class="tex-math tex-display">\Rightarrow\
\begin{aligned}
X[0]&amp;=\sum_{n=0}^{3}x[n]=1\\
X[1]&amp;=1-2-2j=-1-2j\\
X[2]&amp;=1+2+2=5\\
X[3]&amp;=1-2+2j=-1+2j
\end{aligned}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>求信号 <span class="tex-math">x(t)=\sin(\pi t)\sin(2\pi t)\big/(\pi t)^2</span> 的频谱密度函数 <span class="tex-math">X(\omega)</span> 表达式并画出图形，再给出对信号 <span class="tex-math">x(t)</span> 进行采样时不发生频谱混叠的最低采样频率 <span class="tex-math">\omega_s</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\frac{\sin\pi t\sin 2\pi t}{(\pi t)^2}=\frac{\sin\pi t}{\pi t}\cdot\frac{\sin 2\pi t}{\pi t}</span> <span class="tex-math tex-display">\frac{1}{2\pi}\int_{-2\pi}^{2\pi}e^{j\omega t}\,\mathrm{d}\omega=\frac{1}{2\pi}\left.\frac{e^{j\omega t}}{jt}\right|_{-2\pi}^{2\pi}=\frac{2j\sin 2\pi t}{2\pi jt}=\frac{\sin 2\pi t}{\pi t}</span> <span class="tex-math tex-display">\frac{1}{2\pi}\int_{-\pi}^{\pi}e^{j\omega t}\,\mathrm{d}\omega=\frac{1}{2\pi}\left.\frac{e^{j\omega t}}{jt}\right|_{-\pi}^{\pi}=\frac{2j\sin \pi t}{2\pi jt}=\frac{\sin \pi t}{\pi t}</span> <span class="tex-math tex-display">\therefore\ X(\omega)=\frac{1}{2\pi}[u(\omega+2\pi)-u(\omega-2\pi)]*[u(\omega+\pi)-u(\omega-\pi)]</span></p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2022-spring-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><span class="tex-math">\omega_s=6\pi</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>试求 <span class="tex-math">F(z)=\dfrac{1}{(1+az^{-1})^2}</span>， <span class="tex-math">|z|&gt;|a|</span> <span class="tex-math">Z</span> 变换的反变换</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">(-a)^nu[n]\longleftrightarrow\dfrac{1}{1+az^{-1}}</span>，<span class="tex-math">|z|&gt;|-a|=|a|</span></p>
<p>法一： <span class="tex-math tex-display">f[n]=(-a)^nu[n]*(-a)^nu[n]=(-a)^n(n+1)u[n]</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>因果连续时间信号 <span class="tex-math">x(t)</span> 的拉普拉斯变换的像函数为 <span class="tex-math">X(s)=(s+6)\big/(s^2+7s+10)</span>，试求信号 <span class="tex-math">x(t)</span> 的初值 <span class="tex-math">\lim\limits_{t\to 0^+}x(t)</span> 和终值 <span class="tex-math">\lim\limits_{t\to\infty}x(t)</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\lim_{t\to 0^+}x(t)=\lim_{s\to\infty}sX(s)=1,\qquad \lim_{t\to\infty}x(t)=\lim_{s\to 0}sX(s)=0</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>已知 <span class="tex-math">x(t)=\begin{cases}1/t, &amp; t\neq 0\\ 0, &amp; t=0\end{cases}</span>，求 <span class="tex-math">y(t)=x(t)*x(t)</span>，其中 <span class="tex-math">*</span> 表示卷积运算。</p>
<p><strong>【解答】</strong> 由 <span class="tex-math tex-display">x(t)=\begin{cases}\dfrac1t, &amp; t\neq 0\\ 0, &amp; t=0\end{cases}\ \xleftrightarrow{\ \mathcal{F}\ }\ -j\pi\operatorname{sgn}\omega</span> <span class="tex-math tex-display">\Rightarrow\ y(t)\xleftrightarrow{\ \mathcal{F}\ }(-j\pi\operatorname{sgn}\omega)^2=-\pi^2
\qquad\Rightarrow\ y(t)=-\pi^2\delta(t)</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>已知 <span class="tex-math">y[n]+\dfrac16y[n-1]-\dfrac13y[n-2]=x[n]-\dfrac12x[n-1]-3x[n-2]</span> 表示的因果 LTI 系统，请概画出该系统的幅频响应。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">Y(z)+\frac16z^{-1}Y(z)-\frac13z^{-2}Y(z)=X(z)-\frac12z^{-1}X(z)-3z^{-2}X(z)</span> <span class="tex-math tex-display">\therefore\ H(z)=\frac{1-\frac12z^{-1}-3z^{-2}}{1+\frac16z^{-1}-\frac13z^{-2}}
=\frac{z^2-\frac12z-3}{z^2+\frac16z-\frac13}
=\frac{(z-2)(z+\frac32)}{(z-\frac12)(z+\frac23)}</span> 零极点图与幅频响应（<span class="tex-math">z=e^{j\Omega}</span>）如下，为全通系统：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2022-spring-final-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2022-spring-final-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>假设某连续时间周期信号 <span class="tex-math">\tilde{x}(t)</span> 的傅里叶级数表示和一个 LTI 系统的频率响应 <span class="tex-math">H(\omega)</span> 分别为 <span class="tex-math tex-display">\tilde{x}(t)=\sum_{k=-\infty}^{\infty}\alpha^{|k|}e^{jk(2\pi/T)t},\quad 0&lt;\alpha&lt;1\qquad\text{和}\qquad
H(\omega)=\begin{cases}1, &amp; |\omega|&lt;W\\ 0, &amp; |\omega|&gt;W\end{cases}</span> 如果让 <span class="tex-math">\tilde{x}(t)</span> 通过该连续时间 LTI 系统，试确定 <span class="tex-math">W</span> 值应取多大时，才能确保系统输出 <span class="tex-math">\tilde{y}(t)</span> 的平均功率至少是 <span class="tex-math">\tilde{x}(t)</span> 平均功率的 90%。（12 分）</p>
<p><strong>【解答】</strong> 对于 <span class="tex-math">\tilde{x}(t)</span>，<span class="tex-math">\omega_0=\dfrac{2\pi}{T}</span>。 <span class="tex-math tex-display">P_x=\frac1T\int_0^T\tilde{x}(t)\tilde{x}^*(t)\,\mathrm{d}t=\sum_{k=-\infty}^{+\infty}\alpha^{2|k|}=\frac{1+\alpha^2}{1-\alpha^2}</span> <span class="tex-math tex-display">\tilde{y}(t)=\sum_{k=-\infty}^{+\infty}\alpha^{|k|}H(k\omega_0)e^{jk\omega_0t}</span> 假设 <span class="tex-math">N\omega_0=W</span>，则 <span class="tex-math tex-display">\tilde{y}(t)=\sum_{k=-N}^{N}\alpha^{|k|}e^{jk\omega_0t}</span> <span class="tex-math tex-display">P_y=\frac1T\int_0^T\tilde{y}(t)\tilde{y}^*(t)\,\mathrm{d}t=\sum_{k=-N}^{N}\alpha^{2|k|}=\frac{1+\alpha^2-2\alpha^{2(N+1)}}{1-\alpha^2}</span> <span class="tex-math">P_y\geq 0.9P_x</span>，则 <span class="tex-math">N\geq\dfrac12\log_\alpha\dfrac{1+\alpha^2}{20}-1</span>，则 <span class="tex-math">W</span> 至少为 <span class="tex-math">\dfrac{2\pi}{T}\left\lceil\dfrac12\log_\alpha\dfrac{1+\alpha^2}{20}-1\right\rceil</span>。 （原解答照片右侧截断，末尾“<span class="tex-math">-1\rceil</span>”按上一式补全。）</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>由差分方程 <span class="tex-math">y[n]+0.75y[n-1]+0.125y[n-2]=x[n]+3x[n-1]</span> 表示的因果系统。（共 20 分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对于其描述的 LTI 系统，求系统函数 <span class="tex-math">H(z)</span>，画出 <span class="tex-math">H(z)</span> 在 z 平面上零极点分布和收敛域；（4 分）</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">Y(z)\left(1+\frac34z^{-1}+\frac18z^{-2}\right)=X(z)(1+3z^{-1})</span> <span class="tex-math tex-display">\Rightarrow\ H(z)=\frac{1+3z^{-1}}{1+\frac34z^{-1}+\frac18z^{-2}}=\frac{1+3z^{-1}}{(1+\frac12z^{-1})(1+\frac14z^{-1})}</span> 零点 <span class="tex-math">z=-3</span>；极点 <span class="tex-math">p_1=-\dfrac12</span>，<span class="tex-math">p_2=-\dfrac14</span>；<span class="tex-math">\mathrm{ROC}=\left\{|z|&gt;\dfrac12\right\}</span>（阴影部分）。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2022-spring-final-with-answers-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对于差分方程描述的系统，用并联型和级联型结构实现结构，要求延时单元不多于 2 个。（6 分）</p>
<p><strong>【解答】</strong> ① 并联型： <span class="tex-math tex-display">H(z)=\frac{-10}{1+\frac12z^{-1}}+\frac{11}{1+\frac14z^{-1}}</span></p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2022-spring-final-with-answers-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
<p>② 级联型： <span class="tex-math tex-display">H(z)=\frac{1+3z^{-1}}{1+\frac12z^{-1}}\cdot\frac{1}{1+\frac14z^{-1}}</span></p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2022-spring-final-with-answers-fig-06.svg" alt="图 6" loading="lazy" /></span></div>
</div>
<p>（不唯一）</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>已知其附加条件为 <span class="tex-math">y[0]=1,\ y[-1]=-6</span>，当输入 <span class="tex-math">x[n]=(0.5)^nu[n]</span> 时，求系统的零状态响应 <span class="tex-math">y_{zs}[n]</span> 和零输入响应 <span class="tex-math">y_{zi}[n]</span>。（10 分）</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">y[0]+0.75y[-1]+0.125y[-2]=x[0]+3x[-1]\ \Rightarrow\ y[-2]=36</span>。</p>
<p>又由 <span class="tex-math tex-display">Y_u(z)+0.75[z^{-1}Y_u(z)+y[-1]]+0.125[z^{-2}Y_u(z)+y[-1]z^{-1}+y[-2]]=X(z)+3z^{-1}X(z)</span> <span class="tex-math tex-display">\Rightarrow\ Y_u(z)=X(z)\cdot\frac{1+3z^{-1}}{1+0.75z^{-1}+0.125z^{-2}}+\frac{\frac34z^{-1}}{1+0.75z^{-1}+0.125z^{-2}}</span> <span class="tex-math tex-display">\Rightarrow\
\begin{cases}
\dfrac{\frac34z^{-1}}{1+0.75z^{-1}+0.125z^{-2}}=\dfrac{-3}{1+\frac12z^{-1}}+\dfrac{3}{1+\frac14z^{-1}}\\[3ex]
\qquad\Rightarrow\ y_{zi}[n]=\left[-3\left(-\frac12\right)^n+3\left(-\frac14\right)^n\right]u[n]\\[4ex]
\dfrac{1+3z^{-1}}{(1+0.75z^{-1}+0.125z^{-2})(1-0.5z^{-1})}=\dfrac{-5}{1+\frac12z^{-1}}+\dfrac{11/3}{1+\frac14z^{-1}}+\dfrac{7/3}{1-\frac12z^{-1}}\\[3ex]
\qquad\Rightarrow\ y_{zs}[n]=\left[-5\left(-\frac12\right)^n+\frac{11}{3}\left(-\frac14\right)^n+\frac73\left(\frac12\right)^n\right]u[n]
\end{cases}</span></p>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>已知实的离散时间因果 LTI 系统的零、极点如图 1 所示，且它在输入为 <span class="tex-math">x[n]=\cos(\pi n)</span> 时的输出为 <span class="tex-math">y[n]=(-1)^n</span>。{提示：在有限 z 平面上没有零点}（共 10 分）</p>
<div class="center">
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2022-spring-final-with-answers-fig-07.svg" alt="图 7" loading="lazy" /></span></div>
<p>图 1</p>
</div>
</div>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>写出它的系统函数 <span class="tex-math">H(z)</span> 和收敛域。（5 分）</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">H(z)=\frac{H_0}{(z-\frac12)(z+\frac12)}</span> <span class="tex-math tex-display">x[n]=\cos(\pi n)=\frac12\left(e^{j\pi n}+e^{-j\pi n}\right)=\frac12e^{j\pi n}+\frac12e^{-j\pi n}</span> <span class="tex-math tex-display">\therefore\ y[n]=\frac12e^{j\pi n}H(\Omega)\Big|_{\Omega=\pi}+\frac12e^{-j\pi n}H(\Omega)\Big|_{\Omega=-\pi},\qquad
H(\Omega)=\frac{H_0}{(e^{j\Omega}-\frac12)(e^{j\Omega}+\frac12)}</span> <span class="tex-math tex-display">\therefore\ H(\pi)=\frac43H_0,\quad H(-\pi)=\frac43H_0</span> <span class="tex-math tex-display">\therefore\ y[n]=\frac23H_0\left(e^{j\pi n}+e^{-j\pi n}\right)=\frac43H_0\cos\pi n=\frac43H_0(-1)^n=(-1)^n</span> <span class="tex-math tex-display">\therefore\ H_0=\frac34,\qquad \therefore\ H(z)=\frac34\cdot\frac{1}{(z-\frac12)(z+\frac12)},\quad |z|&gt;\frac12</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>写出系统的差分方程表示。（3 分）</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">H(z)=\frac34\cdot\frac{1}{z^2-\frac14}=\frac{Y(z)}{X(z)}</span> <span class="tex-math">\therefore\ z^2Y(z)-\frac14Y(z)=\frac34X(z)</span>，则 <span class="tex-math">y[n+2]-\frac14y[n]=\frac34x[n]</span>，</p>
<p>即 <span class="tex-math">y[n]-\frac14y[n-2]=\frac34x[n-2]</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求其单位冲激响应。（2 分）</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{aligned}
H(z)&amp;=\frac34\cdot\frac{1}{(z-\frac12)(z+\frac12)}=\frac34\left(\frac{1}{z-\frac12}-\frac{1}{z+\frac12}\right),\quad|z|&gt;\frac12\\
&amp;=\frac34\left(\frac{z^{-1}}{1-\frac12z^{-1}}-\frac{z^{-1}}{1+\frac12z^{-1}}\right),\quad|z|&gt;\frac12\\
h[n]&amp;=\frac34\left(\frac12\right)^nu[n]*\delta[n-1]-\frac34\left(-\frac12\right)^nu[n]*\delta[n-1]\\
&amp;=\frac34\left(\frac12\right)^{n-1}u[n-1]-\frac34\left(-\frac12\right)^{n-1}u[n-1]\\
&amp;=\frac34\left[\left(\frac12\right)^{n-1}-\left(-\frac12\right)^{n-1}\right]u[n-1]
\end{aligned}</span></p>
</dd>
</dl>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>对于如图 2 所示的一起始静止的电路，（10 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2022-spring-final-with-answers-fig-08.svg" alt="图 8" loading="lazy" /></span></div>
<p>图 2</p>
</div>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求系统的系统函数（6 分）</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">Z(s)=R_1+\frac{\frac{1}{sC_1}\left(R_2+\frac{1}{sC_2}\right)}{\frac{1}{sC_1}+R_2+\frac{1}{sC_2}}=1+\frac{2+\frac6s}{s+5}=\frac{s^2+7s+6}{s^2+5s}</span> <span class="tex-math tex-display">I_1(s)=\frac{X(s)}{Z(s)},\quad I_2(s)=\frac{2/s}{R_2+\frac2s+\frac3s}I_1(s)=\frac{2}{s+5}I_1(s),\quad Y(s)=\frac{1}{sC_2}I_2(s)</span> <span class="tex-math tex-display">\Rightarrow\ H(s)=\frac{6}{s^2+7s+6}</span> 或 <span class="tex-math tex-display">H(s)=\frac{\dfrac{\frac{1}{sC_1}\left(R_2+\frac{1}{sC_2}\right)}{\frac{1}{sC_1}+R_2+\frac{1}{sC_2}}}{\dfrac{\frac{1}{sC_1}\left(R_2+\frac{1}{sC_2}\right)}{\frac{1}{sC_1}+R_2+\frac{1}{sC_2}}+R_1}\cdot\frac{\frac{1}{sC_2}}{R_2+\frac{1}{sC_2}}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求在输入是 <span class="tex-math">x(t)=\sin(2t)u(t)</span> 时的输出（4 分）</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">X(s)=\frac{2}{s^2+4}</span> <span class="tex-math tex-display">\begin{aligned}
\Rightarrow\ Y(s)&amp;=\frac{12}{(s^2+7s+6)(s^2+4)}=\frac{12}{(s^2+4)(s+1)(s+6)}\\
&amp;=\frac{12}{25}\cdot\frac{1}{s+1}-\frac{3}{50}\cdot\frac{1}{s+6}+\frac{3(-14-j2)}{200}\cdot\frac{1}{s-j2}+\frac{3(-14+j2)}{200}\cdot\frac{1}{s+j2}
\end{aligned}</span> <span class="tex-math tex-display">\Rightarrow\ y(t)=\left(\frac{12}{25}e^{-t}-\frac{3}{50}e^{-6t}+\frac{3}{50}\sin 2t-\frac{21}{50}\cos 2t\right)u(t)</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
