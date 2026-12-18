---
title: "2023 年秋季学期量子力学（A）期中试卷（杨焕雄班）参考解答"
---

# 2023 年秋季学期量子力学（A）期中试卷（杨焕雄班）参考解答

<div class="exam-links">

阅读：[试题](/physics/quantum-mechanics/2023-fall-midterm) / **答案** / [试题+答案](/physics/quantum-mechanics/2023-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2023-fall-midterm-answers.pdf) · [⬇️ 下载 PDF（82 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2023-fall-midterm-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2023-fall-midterm/2023-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2023-fall-midterm.html)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>哈密顿算符必须是厄米算符，<span class="tex-math">H=H^\dagger</span>. 因此必须有： <span class="tex-math tex-display">\eta=H_{12}=(H_{21})^*=(\eta)^*=\eta^*</span> 显然矩阵元 <span class="tex-math">\eta</span> 必须取实数.</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>设 <span class="tex-math">H</span> 的本征值为 <span class="tex-math">\lambda</span>，本征矢量为 <span class="tex-math">|\lambda\rangle=\begin{pmatrix}a\\b\end{pmatrix}</span>，则 <span class="tex-math">H</span> 的本征值方程可表为： <span class="tex-math tex-display">\begin{pmatrix}E_0-\lambda &amp; \eta\\ \eta &amp; E_0-\lambda\end{pmatrix}\begin{pmatrix}a\\b\end{pmatrix}=0
\qquad\rightsquigarrow\qquad
\begin{vmatrix}E_0-\lambda &amp; \eta\\ \eta &amp; E_0-\lambda\end{vmatrix}=0</span> 亦即 <span class="tex-math">\lambda^2-2E_0\lambda+E_0^2-\eta^2=0</span>. 因此 <span class="tex-math">\lambda=E_0\pm|\eta|</span>. 不妨设 <span class="tex-math">\eta&gt;0</span>. 故体系的基态能量是 <span class="tex-math">\lambda_1=E_0-\eta</span>，而激发态能量是 <span class="tex-math">\lambda_2=E_0+\eta</span>. 属于这两个能量本征值的归一化能量本征矢量分别是： <span class="tex-math tex-display">\begin{aligned}
|\lambda_1\rangle&amp;=\frac{1}{\sqrt{2}}\begin{pmatrix}1\\-1\end{pmatrix}=\frac{1}{\sqrt{2}}\Big[\,|1\rangle-|2\rangle\Big]\\
|\lambda_2\rangle&amp;=\frac{1}{\sqrt{2}}\begin{pmatrix}1\\1\end{pmatrix}=\frac{1}{\sqrt{2}}\Big[\,|1\rangle+|2\rangle\Big]
\end{aligned}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>反解上式可知： <span class="tex-math tex-display">|1\rangle=\frac{1}{\sqrt{2}}\Big[\,|\lambda_1\rangle+|\lambda_2\rangle\Big],\qquad
|2\rangle=\frac{1}{\sqrt{2}}\Big[-|\lambda_1\rangle+|\lambda_2\rangle\Big]</span> 所以题设体系初态可重新表为： <span class="tex-math tex-display">\begin{aligned}
|\psi(0)\rangle&amp;=\frac{1}{\sqrt{2}}\Big[\,|1\rangle+i\,|2\rangle\Big]\\
&amp;=\frac{1}{2}(1-i)\,|\lambda_1\rangle+\frac{1}{2}(1+i)\,|\lambda_2\rangle
\end{aligned}</span> 体系自然演化到 <span class="tex-math">t</span> 时刻，其态矢量是： <span class="tex-math tex-display">\begin{aligned}
|\psi(t)\rangle&amp;=\mathscr{U}(t,0)\,|\psi(0)\rangle\\
&amp;=\frac{1}{2}(1-i)e^{-i\lambda_1t/\hbar}\,|\lambda_1\rangle+\frac{1}{2}(1+i)e^{-i\lambda_2t/\hbar}\,|\lambda_2\rangle\\
&amp;=\frac{1}{2\sqrt{2}}\Big[(1-i)e^{-i\lambda_1t/\hbar}+(1+i)e^{-i\lambda_2t/\hbar}\Big]\,|1\rangle\\
&amp;\qquad+\frac{1}{2\sqrt{2}}\Big[-(1-i)e^{-i\lambda_1t/\hbar}+(1+i)e^{-i\lambda_2t/\hbar}\Big]\,|2\rangle\\
&amp;=\frac{e^{-iE_0t/\hbar}}{\sqrt{2}}\big[\cos(\eta t/\hbar)+\sin(\eta t/\hbar)\big]\,|1\rangle\\
&amp;\qquad+i\frac{e^{-iE_0t/\hbar}}{\sqrt{2}}\big[\cos(\eta t/\hbar)-\sin(\eta t/\hbar)\big]\,|2\rangle
\end{aligned}</span> 所以，<span class="tex-math">|\psi(t)\rangle</span> 坍塌到 <span class="tex-math">|1\rangle</span> 与 <span class="tex-math">|2\rangle</span> 的概率分别为： <span class="tex-math tex-display">\begin{aligned}
P_1(t)&amp;=\left|\frac{e^{-iE_0t/\hbar}}{\sqrt{2}}\big[\cos(\eta t/\hbar)+\sin(\eta t/\hbar)\big]\right|^2=\frac{1}{2}\Big[1+\sin(2\eta t/\hbar)\Big]\\
P_2(t)&amp;=\left|i\frac{e^{-iE_0t/\hbar}}{\sqrt{2}}\big[\cos(\eta t/\hbar)-\sin(\eta t/\hbar)\big]\right|^2=\frac{1}{2}\Big[1-\sin(2\eta t/\hbar)\Big]
\end{aligned}</span> 恰如预期的，我们有 <span class="tex-math">P_1(t)+P_2(t)=1</span>.</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>体系处在 <span class="tex-math">|\psi_1\rangle</span> 态.</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>测量力学量 <span class="tex-math">B</span>，可能的测量值是 <span class="tex-math">\{b_1,\ b_2\}</span>. <span class="tex-math">b_1</span> 出现的概率是 <span class="tex-math">P_1=|3/5|^2=0.36</span>，<span class="tex-math">b_2</span> 出现的概率是 <span class="tex-math">P_2=|4/5|^2=0.64</span>.</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>注意到： <span class="tex-math tex-display">|\phi_1\rangle=\frac{1}{5}\Big[3\,|\psi_1\rangle+4\,|\psi_2\rangle\Big],\qquad
|\phi_2\rangle=\frac{1}{5}\Big[4\,|\psi_1\rangle-3\,|\psi_2\rangle\Big]</span> 倘若第二步测量 <span class="tex-math">B</span> 完成后体系坍塌在 <span class="tex-math">|\phi_1\rangle</span>，重新测量 <span class="tex-math">A</span> 获得测量值 <span class="tex-math">a_1</span> 的概率是： <span class="tex-math tex-display">P_1=\left|\frac{3}{5}\right|^2=0.36</span> 倘若第二步测量 <span class="tex-math">B</span> 完成后体系坍塌在 <span class="tex-math">|\phi_2\rangle</span>，重新测量 <span class="tex-math">A</span> 获得测量值 <span class="tex-math">a_1</span> 的概率是： <span class="tex-math tex-display">P_1'=\left|\frac{4}{5}\right|^2=0.64</span></p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>根据 Hint，简谐振子归一化的第一激发态和第二激发态的能量本征函数分别为： <span class="tex-math tex-display">\begin{aligned}
\psi_1(x)&amp;=\hat{a}^\dagger\psi_0(x)\\
&amp;=\Big(\frac{m\omega}{\pi\hbar}\Big)^{\frac14}\left[\sqrt{\frac{m\omega}{2\hbar}}\,x-\sqrt{\frac{\hbar}{2m\omega}}\,\frac{\mathrm{d}}{\mathrm{d}x}\right]\exp\Big[-\frac{m\omega}{2\hbar}x^2\Big]\\
&amp;=\Big(\frac{m\omega}{\pi\hbar}\Big)^{\frac14}\sqrt{\frac{2m\omega}{\hbar}}\,x\exp\Big[-\frac{m\omega}{2\hbar}x^2\Big]
\end{aligned}</span> <span class="tex-math tex-display">\begin{aligned}
\psi_2(x)&amp;=\frac{1}{\sqrt{2}}\hat{a}^\dagger\psi_1(x)\\
&amp;=\Big(\frac{m\omega}{\pi\hbar}\Big)^{\frac14}\sqrt{\frac{m\omega}{\hbar}}\left[\sqrt{\frac{m\omega}{2\hbar}}\,x-\sqrt{\frac{\hbar}{2m\omega}}\,\frac{\mathrm{d}}{\mathrm{d}x}\right]x\exp\Big[-\frac{m\omega}{2\hbar}x^2\Big]\\
&amp;=\Big(\frac{m\omega}{\pi\hbar}\Big)^{\frac14}\frac{1}{\sqrt{2}}\Big(\frac{2m\omega}{\hbar}x^2-1\Big)\exp\Big[-\frac{m\omega}{2\hbar}x^2\Big]
\end{aligned}</span> 如此，谐振子在 <span class="tex-math">t=0</span> 时刻的初始波函数可表为： <span class="tex-math tex-display">\begin{aligned}
\Psi(x,0)&amp;=A\left(1-4\sqrt{\frac{m\omega}{\hbar}}\,x+\frac{4m\omega}{\hbar}x^2\right)\exp\Big[-\frac{m\omega}{2\hbar}x^2\Big]\\
&amp;=A\Big(\frac{\pi\hbar}{m\omega}\Big)^{\frac14}\Big[2\sqrt{2}\,\psi_2(x)-2\sqrt{2}\,\psi_1(x)+3\psi_0(x)\Big]
\end{aligned}</span> 根据能量本征函数系的正交归一条件 <span class="tex-math tex-display">\int_{-\infty}^{\infty}\mathrm{d}x\ \psi_m^*(x)\psi_n(x)=\delta_{mn}</span> 可知： <span class="tex-math tex-display">\int_{-\infty}^{\infty}\mathrm{d}x\ \big|\Psi(x,0)\big|^2=|A|^2\sqrt{\frac{\pi\hbar}{m\omega}}\Big[2\big(2\sqrt{2}\,\big)^2+9\Big]=25|A|^2\sqrt{\frac{\pi\hbar}{m\omega}}</span> 所以，<span class="tex-math">\Psi(x,0)</span> 的归一化意味着可以把系数 <span class="tex-math">A</span> 选取为： <span class="tex-math tex-display">\begin{aligned}
A&amp;=\frac{1}{5}\Big(\frac{m\omega}{\pi\hbar}\Big)^{\frac14}\\
\Psi(x,0)&amp;=\frac{1}{5}\Big[2\sqrt{2}\,\psi_2(x)-2\sqrt{2}\,\psi_1(x)+3\psi_0(x)\Big]
\end{aligned}</span> 谐振子在 <span class="tex-math">\Psi(x,0)</span> 态下的能量平均值是： <span class="tex-math tex-display">\begin{aligned}
\langle E\rangle_\Psi&amp;=\int_{-\infty}^{\infty}\mathrm{d}x\ \Psi^*(x,0)\hat{H}\Psi(x,0)\\
&amp;=\frac{1}{5}\int_{-\infty}^{\infty}\mathrm{d}x\ \Psi^*(x,0)\Big[2\sqrt{2}E_2\psi_2(x)-2\sqrt{2}E_1\psi_1(x)+3E_0\psi_0(x)\Big]\\
&amp;=\frac{1}{25}\Big[\big(2\sqrt{2}\big)^2E_2+\big(2\sqrt{2}\big)^2E_1+9E_0\Big]\\
&amp;=\frac{1}{25}\Big[8\Big(\frac{5}{2}+\frac{3}{2}\Big)+9\cdot\frac{1}{2}\Big]\hbar\omega\\
&amp;=\frac{73}{50}\hbar\omega
\end{aligned}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>当谐振子自然演化到 <span class="tex-math">t</span> 时刻，体系的量子态变为： <span class="tex-math tex-display">\begin{aligned}
\Psi(x,t)&amp;=\hat{\mathscr{U}}(t,0)\Psi(x,0)\\
&amp;=\frac{1}{5}\Big[2\sqrt{2}\,\psi_2(x)e^{-iE_2t/\hbar}-2\sqrt{2}\,\psi_1(x)e^{-iE_1t/\hbar}+3\psi_0(x)e^{-iE_0t/\hbar}\Big]\\
&amp;=\frac{1}{5}e^{-i\omega t/2}\Big[2\sqrt{2}\,\psi_2(x)e^{-i2\omega t}-2\sqrt{2}\,\psi_1(x)e^{-i\omega t}+3\psi_0(x)\Big]
\end{aligned}</span> 题设的状态波函数 <span class="tex-math">\Psi(x,t)</span> 意味着 <span class="tex-math">e^{-i\omega t}=-1</span>. 所以，<span class="tex-math">t</span> 的最小值是： <span class="tex-math tex-display">t_{min}=\frac{\pi}{\omega}</span></p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>定态薛定谔方程是： <span class="tex-math tex-display">-\frac{\hbar^2}{2m}\frac{\mathrm{d}^2\psi(x)}{\mathrm{d}x^2}+V_0\theta(x)\psi(x)=E\psi(x)</span> 换言之， <span class="tex-math tex-display">\begin{aligned}
&amp;\psi_I''(x)+k^2\psi_I(x)=0,\qquad k=\sqrt{\frac{2mE}{\hbar^2}}&gt;0,\qquad(-\infty&lt;x&lt;0)\\
&amp;\psi_{II}''(x)-\kappa^2\psi_{II}(x)=0,\quad \kappa=\sqrt{\frac{2m(V_0-E)}{\hbar^2}}&gt;0,\qquad(0&lt;x&lt;+\infty)
\end{aligned}</span> 其满足题设条件的通解是： <span class="tex-math tex-display">\psi_I(x)=e^{ikx}+Re^{-ikx},\qquad \psi_{II}(x)=Te^{-\kappa x}</span> 显然，在 <span class="tex-math">x&gt;0</span> 的 <span class="tex-math">II</span> 区粒子处于束缚态（暗示透射系数为零）. 根据 <span class="tex-math">x=0</span> 处波函数及其一阶空间导数的连续性， <span class="tex-math tex-display">1+R=T,\quad ik(1-R)=-\kappa T\qquad\rightsquigarrow\quad R=-\frac{\kappa+ik}{\kappa-ik},\quad T=-\frac{2ik}{\kappa-ik}</span> 所以，左右两区间中的定态波函数的分布是： <span class="tex-math tex-display">\psi(x)=\theta(-x)\left[e^{ikx}-\Big(\frac{\kappa+ik}{\kappa-ik}\Big)e^{-ikx}\right]-\theta(x)\frac{2ik}{\kappa-ik}e^{-\kappa x}</span> 势垒对粒子的反射系数和透射系数分别为： <span class="tex-math tex-display">\mathscr{R}=\big|R\big|^2=1,\qquad \mathscr{T}=0</span> 切记 <span class="tex-math">\mathscr{T}\neq\big|T\big|^2</span>. 这是因为波函数 <span class="tex-math">\psi_{II}(x)</span> 描写的不是行波. 反射系数和透射系数本质上描写的是概率的迁移. 注意到左右两区间中概率流分别为： <span class="tex-math tex-display">\begin{aligned}
j_I(x)&amp;=-\frac{i\hbar}{2m}\left[\psi_I^*\frac{\mathrm{d}\psi_I}{\mathrm{d}x}-\frac{\mathrm{d}\psi_I^*}{\mathrm{d}x}\psi_I\right]\\
&amp;=\frac{k\hbar}{2m}\Big[(e^{-ikx}+R^*e^{ikx})(e^{ikx}-Re^{-ikx})+(e^{ikx}+Re^{-ikx})(e^{-ikx}-R^*e^{ikx})\Big]\\
&amp;=\frac{k\hbar}{m}\Big[1-\big|R\big|^2\Big]\\
j_{II}(x)&amp;=-\frac{i\hbar}{2m}\left[\psi_{II}^*\frac{\mathrm{d}\psi_{II}}{\mathrm{d}x}-\frac{\mathrm{d}\psi_{II}^*}{\mathrm{d}x}\psi_{II}\right]=0
\end{aligned}</span> 我们看到 <span class="tex-math">x&gt;0</span> 区间中并不存在概率迁移，<span class="tex-math">j_{II}(x)=0\ \rightsquigarrow\ \mathscr{T}=0</span>. 根据概率守恒定律，<span class="tex-math">j_I(x)=j_{II}(x)</span>. 我们又一次看到反射系数 <span class="tex-math">\mathscr{R}=|R|^2=1</span>.</p>
</dd>
</dl>
</div>
