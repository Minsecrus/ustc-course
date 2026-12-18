---
title: "2016 年春季学期信号与系统期中试卷"
---

# 2016 年春季学期信号与系统期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/cs/signals-and-systems/2016-spring-midterm-answers) / [试题+答案](/cs/signals-and-systems/2016-spring-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2016-spring-midterm.pdf) · [⬇️ 下载 PDF（63 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2016-spring-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2016-spring-midterm/2016-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2016-spring-midterm.pdf) · [🗂️ 原合集](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-midterm-answers.md)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>对以下系统的有记忆性、线性性、时不变性、因果性、稳定性、可逆性进行简要判断（每小题 5 分、共 10 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>以输入输出关系 <span class="tex-math">y[n]=\displaystyle\sum_{k=-\infty}^{n-2}(1/2)^{n-k}x[k]</span> 描述的系统；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>以输入输出关系 <span class="tex-math">y(t)=e^{-2t}\displaystyle\int_{t-2}^{t}(e^{\tau})^2x(\tau+2)d\tau</span> 描述的系统。</p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>计算以下问题：（每小题 8 分，共 40 分）</p>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>某个单位冲激响应为 <span class="tex-math">h[n]=u[n]-u[n-6]</span> 的离散时间 LTI 系统，当输入为 <span class="tex-math">x[n]=(-1)^nu[n]</span> 时，试求系统的输出 <span class="tex-math">y[n]</span>。</p>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>求信号 <span class="tex-math">x(t)=u(t)-u(t-2)</span> 与 <span class="tex-math">y(t)=\cos(\pi t)[u(t)-u(t-2)]</span> 的互相关函数 <span class="tex-math">R_{xy}(t)</span>。</p>
</dd>
<dt><span>3、</span></dt>
<dd>
<p>对方程 <span class="tex-math">y[n]-0.25y[n-2]=x[n]-x[n-1]</span> 和起始条件 <span class="tex-math">y[-1]=8,\ y[-2]=-4</span> 表示的离散时间因果系统，用递推方法计算输入 <span class="tex-math">x[n]=\cos(\pi n/2)u[n]</span> 时系统的零状态响应 <span class="tex-math">y_{zs}[n]</span> 和零输入响应 <span class="tex-math">y_{zi}[n]</span>，分别计算前 4 个序列值。</p>
</dd>
<dt><span>4、</span></dt>
<dd>
<p>图 2.4 所示信号 <span class="tex-math">x(t)</span> 是能量信号还是功率信号？计算它的能量或功率。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2016-spring-midterm-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
<p>图 2.4</p>
</div>
</dd>
<dt><span>5、</span></dt>
<dd>
<p>已知离散时间因果稳定的 LTI 系统单位冲激响应为 <span class="tex-math">h[n]=\sum_{k=0}^{\infty}h_k\delta[n-k]</span>，它的逆系统是因果稳定 LTI 系统，其单位冲激响应为 <span class="tex-math">h_{inv}[n]=\sum_{k=0}^{\infty}g_k\delta[n-k]</span>。试确定 <span class="tex-math">g_k</span> 满足的代数方程并找出计算的递推算法。</p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>某连续时间信号 <span class="tex-math">x(t)</span> 通过单位冲激响应为 <span class="tex-math">h(t)=e^{-t}u(t)</span> 的连续时间 LTI 系统，输出为 <span class="tex-math">y(t)=(1-e^{-t})u(t)-(1-e^{-t+1})u(t-1)</span>，试求：（共 10 分）</p>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>输入信号 <span class="tex-math">x(t)</span>，并画出其波形。（6 分）</p>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>该系统是否可逆？若可逆，试求它的逆系统的单位冲激响应 <span class="tex-math">h_{inv}(t)</span>。（4 分）</p>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>连续时间 LTI 系统的单位冲激响应 <span class="tex-math">h(t)</span> 和输入的周期方波信号 <span class="tex-math">\tilde{x}(t)</span> 如图 4 所示，试用卷积积分方法求该系统的输出 <span class="tex-math">y(t)</span>，并概画出它的波形；（10 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2016-spring-midterm-fig-02.svg" alt="图 2" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2016-spring-midterm-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
<p>图 4</p>
</div>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>已知当输入信号为 <span class="tex-math">x(t)</span> 时，某连续时间因 LTI 系统的输出信号为 <span class="tex-math">y(t)</span>，<span class="tex-math">x(t)</span> 和 <span class="tex-math">y(t)</span> 的波形如图 5.1 所示。试用时域方法求：（共 15 分）</p>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>该系统的单位阶跃响应 <span class="tex-math">s(t)</span>，并概画出 <span class="tex-math">s(t)</span> 的波形；（7 分）</p>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>在系统输入为图 5.2 所示的 <span class="tex-math">x_1(t)</span> 时的输出信号 <span class="tex-math">y_1(t)</span>，并概画出 <span class="tex-math">y_1(t)</span> 的波形。（8 分）</p>
</dd>
</dl>
<div class="center">
<table>
<tbody>
<tr>
<td style="text-align: center;"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2016-spring-midterm-fig-04.svg" alt="图 4" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2016-spring-midterm-fig-05.svg" alt="图 5" loading="lazy" /></span></td>
<td style="text-align: center;"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2016-spring-midterm-fig-06.svg" alt="图 6" loading="lazy" /></span></td>
</tr>
<tr>
<td style="text-align: center;">图 5.1</td>
<td style="text-align: center;">图 5.2</td>
</tr>
</tbody>
</table>
</div>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>由常系数微分方程 <span class="tex-math">y''(t)+2y'(t)+y(t)=\int_0^{\infty}x(t-\tau)d\tau</span> 表示的连续时间因果系统，已知 <span class="tex-math">y(0_-)=1,\ y'(0_-)=0</span>，试求：（共 15 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>该系统在 <span class="tex-math">x(t)=\delta(t)</span> 时的零状态响应 <span class="tex-math">y_{zs}(t)</span> 和零输入响应 <span class="tex-math">y_{zi}(t)</span>；（10 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>如何用<strong>最少数目</strong>的基本单元（积分器、相加器、数乘器）实现上述方程描述的连续<strong>时间因果 LTI 系统</strong>。（5 分）</p>
</dd>
</dl>
</dd>
</dl>
</div>
