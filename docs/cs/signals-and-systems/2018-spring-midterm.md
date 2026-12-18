---
title: "2018 年春季学期信号与系统期中试卷"
---

# 2018 年春季学期信号与系统期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/cs/signals-and-systems/2018-spring-midterm-answers) / [试题+答案](/cs/signals-and-systems/2018-spring-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2018-spring-midterm.pdf) · [⬇️ 下载 PDF（65 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2018-spring-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2018-spring-midterm/2018-spring-midterm.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2018-spring-midterm-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2018-spring-midterm-2.pdf) · [🗂️ 原合集](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-midterm-answers.md)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>计算以下问题：（每小题 8 分，共 48 分）</p>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>对于以输入输出关系 <span class="tex-math">y(t)=e^{-2t}\displaystyle\int_{-\infty}^{t}(e^{\tau})^2x(\tau)d\tau</span> 描述的系统，判断系统的记忆性、线性、时不变性、因果性、稳定性以及可逆性，如果系统是可逆的，试求它的逆系统的单位冲激响应。</p>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>对于以输入输出关系 <span class="tex-math">y[n]=(0.5)^n\displaystyle\sum_{k=-\infty}^{n}2^kx[k]</span> 描述的系统，判断系统的记忆性、线性、时不变性、因果性、稳定性以及可逆性，如果系统是可逆的，试求它的逆系统的单位冲激响应。</p>
</dd>
<dt><span>3、</span></dt>
<dd>
<p>对于单位冲激响应为 <span class="tex-math">h(t)=\delta(t-T)</span> 的 LTI 系统，试证明 <span class="tex-math">\phi_1(t)=\displaystyle\sum_{k=-\infty}^{\infty}\delta(t-kT)</span> 是该系统的特征函数，并给出相应的特征值；与此类似，试找出相应的特征值为 2 的另外一个特征函数 <span class="tex-math">\phi_2(t)</span>。</p>
</dd>
<dt><span>4、</span></dt>
<dd>
<p>试写出图 1.4 所示信号的闭合表达式，概画信号 <span class="tex-math">\dfrac{\mathrm{d}}{\mathrm{d}t}x(t)</span> 和 <span class="tex-math">\dfrac{\mathrm{d}^2}{\mathrm{d}t^2}x(t)</span> 的波形。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2018-spring-midterm-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
<p>图 1.4</p>
</div>
</dd>
<dt><span>5、</span></dt>
<dd>
<p>已知离散时间因果稳定的 LTI 系统单位冲激响应为 <span class="tex-math">h[n]=\sum_{k=0}^{\infty}h_k\delta[n-k]</span>，它的逆系统是因果稳定 LTI 系统，其单位冲激响应为 <span class="tex-math">h_{inv}[n]=\sum_{k=0}^{\infty}g_k\delta[n-k]</span>。试确定 <span class="tex-math">g_k</span> 满足的代数方程并找出计算的递推算法。</p>
</dd>
<dt><span>6、</span></dt>
<dd>
<p>由差分方程 <span class="tex-math">y[n]-\dfrac{1}{2}y[n-1]=\displaystyle\sum_{k=0}^{2}\bigl(x[n-k]-2x[n-k-1]\bigr)</span> 和起始条件 <span class="tex-math">y[-1]=1</span> 表示的离散时间因果系统，当系统输入 <span class="tex-math">x[n]=u[n]</span> 时，试用递推算法求系统的零状态响应 <span class="tex-math">y_{zs}[n]</span> 和零输入响应 <span class="tex-math">y_{zi}[n]</span>（各计算出前 4 个序列值）。</p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>某连续时间 LTI 系统的单位冲激响应 <span class="tex-math">h(t)=tu(t)-2(t-2)u(t-2)+(t-4)u(t-4)</span>，该系统因果吗？稳定吗？并求该系统对图 2 所示周期输入信号 <span class="tex-math">x(t)</span> 下的输出信号 <span class="tex-math">y(t)</span>。（共 12 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2018-spring-midterm-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
<p>图 2</p>
</div>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>已知单位阶跃响应为 <span class="tex-math">s(t)=0.5\pi[tu(t)-(t-2)u(t-2)-(t-4)u(t-4)+(t-6)u(t-6)]</span> 的连续时间 LTI 系统，当输入信号 <span class="tex-math">x(t)=\sin\pi tu(t)-\sin\pi(t-2)u(t-2)</span>，试分别概画出 <span class="tex-math">x(t)</span> 和 <span class="tex-math">s(t)</span> 的波形，并求出该系统对输入 <span class="tex-math">x(t)</span> 的响应 <span class="tex-math">y(t)</span>，且概画出 <span class="tex-math">y(t)</span> 的波形。（共 18 分）</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>由如下微分方程和非零起始条件表示的连续时间因果系统，试求：（共 22 分） <span class="tex-math tex-display">\begin{cases}
\dfrac{d^2y(t)}{dt^2}+3\dfrac{dy(t)}{dt}+2y(t)=\dfrac{dx(t)}{dt}+x(t)\\[2mm]
\qquad\qquad y(0_-)=1,\ y'(0_-)=-3
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>该系统在 <span class="tex-math">x(t)=u(t)</span> 时的零状态响应 <span class="tex-math">y_{zs}(t)</span> 和零输入响应 <span class="tex-math">y_{zi}(t)</span>；（16 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>如何用<strong>最少</strong>的基本单元（积分器、相加器、数乘器）实现上述方程描述的连续<strong>时间因果 LTI 系统</strong>。（6 分）</p>
</dd>
</dl>
</dd>
</dl>
</div>
