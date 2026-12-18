---
title: "2022 年春季学期信号与系统期末试卷"
---

# 2022 年春季学期信号与系统期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/cs/signals-and-systems/2022-spring-final-answers) / [试题+答案](/cs/signals-and-systems/2022-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2022-spring-final.pdf) · [⬇️ 下载 PDF（67 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2022-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2022-spring-final/2022-spring-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2022-spring-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2022-spring-final-2.pdf)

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
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求 <span class="tex-math">\dfrac{1}{2}[1+(-1)^n]u[n]</span> 的 <span class="tex-math">Z</span> 变换</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知一个 4 点序列 <span class="tex-math">x[n]</span> 的值分别为 1，0，2，<span class="tex-math">-2</span>，试求其 4 点的 DFT 系数 <span class="tex-math">X[k]</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>求信号 <span class="tex-math">x(t)=\sin(\pi t)\sin(2\pi t)\big/(\pi t)^2</span> 的频谱密度函数 <span class="tex-math">X(\omega)</span> 表达式并画出图形，再给出对信号 <span class="tex-math">x(t)</span> 进行采样时不发生频谱混叠的最低采样频率 <span class="tex-math">\omega_s</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>试求 <span class="tex-math">F(z)=\dfrac{1}{(1+az^{-1})^2}</span>， <span class="tex-math">|z|&gt;|a|</span> <span class="tex-math">Z</span> 变换的反变换</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>因果连续时间信号 <span class="tex-math">x(t)</span> 的拉普拉斯变换的像函数为 <span class="tex-math">X(s)=(s+6)\big/(s^2+7s+10)</span>，试求信号 <span class="tex-math">x(t)</span> 的初值 <span class="tex-math">\lim\limits_{t\to 0^+}x(t)</span> 和终值 <span class="tex-math">\lim\limits_{t\to\infty}x(t)</span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>已知 <span class="tex-math">x(t)=\begin{cases}1/t, &amp; t\neq 0\\ 0, &amp; t=0\end{cases}</span>，求 <span class="tex-math">y(t)=x(t)*x(t)</span>，其中 <span class="tex-math">*</span> 表示卷积运算。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>已知 <span class="tex-math">y[n]+\dfrac16y[n-1]-\dfrac13y[n-2]=x[n]-\dfrac12x[n-1]-3x[n-2]</span> 表示的因果 LTI 系统，请概画出该系统的幅频响应。</p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>假设某连续时间周期信号 <span class="tex-math">\tilde{x}(t)</span> 的傅里叶级数表示和一个 LTI 系统的频率响应 <span class="tex-math">H(\omega)</span> 分别为 <span class="tex-math tex-display">\tilde{x}(t)=\sum_{k=-\infty}^{\infty}\alpha^{|k|}e^{jk(2\pi/T)t},\quad 0&lt;\alpha&lt;1\qquad\text{和}\qquad
H(\omega)=\begin{cases}1, &amp; |\omega|&lt;W\\ 0, &amp; |\omega|&gt;W\end{cases}</span> 如果让 <span class="tex-math">\tilde{x}(t)</span> 通过该连续时间 LTI 系统，试确定 <span class="tex-math">W</span> 值应取多大时，才能确保系统输出 <span class="tex-math">\tilde{y}(t)</span> 的平均功率至少是 <span class="tex-math">\tilde{x}(t)</span> 平均功率的 90%。（12 分）</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>由差分方程 <span class="tex-math">y[n]+0.75y[n-1]+0.125y[n-2]=x[n]+3x[n-1]</span> 表示的因果系统。（共 20 分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对于其描述的 LTI 系统，求系统函数 <span class="tex-math">H(z)</span>，画出 <span class="tex-math">H(z)</span> 在 z 平面上零极点分布和收敛域；（4 分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对于差分方程描述的系统，用并联型和级联型结构实现结构，要求延时单元不多于 2 个。（6 分）</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>已知其附加条件为 <span class="tex-math">y[0]=1,\ y[-1]=-6</span>，当输入 <span class="tex-math">x[n]=(0.5)^nu[n]</span> 时，求系统的零状态响应 <span class="tex-math">y_{zs}[n]</span> 和零输入响应 <span class="tex-math">y_{zi}[n]</span>。（10 分）</p>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>已知实的离散时间因果 LTI 系统的零、极点如图 1 所示，且它在输入为 <span class="tex-math">x[n]=\cos(\pi n)</span> 时的输出为 <span class="tex-math">y[n]=(-1)^n</span>。{提示：在有限 z 平面上没有零点}（共 10 分）</p>
<div class="center">
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2022-spring-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
<p>图 1</p>
</div>
</div>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>写出它的系统函数 <span class="tex-math">H(z)</span> 和收敛域。（5 分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>写出系统的差分方程表示。（3 分）</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求其单位冲激响应。（2 分）</p>
</dd>
</dl>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>对于如图 2 所示的一起始静止的电路，（10 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2022-spring-final-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
<p>图 2</p>
</div>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求系统的系统函数（6 分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求在输入是 <span class="tex-math">x(t)=\sin(2t)u(t)</span> 时的输出（4 分）</p>
</dd>
</dl>
</dd>
</dl>
</div>
