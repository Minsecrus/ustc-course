---
title: "2014 年春季学期电子技术基础（2）期末试卷及参考解答"
---

# 2014 年春季学期电子技术基础（2）期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/cs/analog-electronics/2014-spring-final) / [答案](/cs/analog-electronics/2014-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/pdf/2014-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（101 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/analog-electronics/pdf/2014-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/latex/2014-spring-final/2014-spring-final.tex) · [🗂️ 原合集（第 3-11 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/raw/electronics-fundamentals-2-collection-2009-2014.pdf)

</div>

## 一、简答题（共 7 题，每题 4 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>什么是 PN 结的单向导电性？</p>
<p><strong>【解答】</strong> 外加正向电压时，有电流通过，表现为一个很小的电阻；外加反向电压时，几乎没有电流，表现为一个很大的电阻，这就是单向导电性。</p>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>BJT 的集电极与发射极能反过来用吗？为何？</p>
<p><strong>【解答】</strong> 不能，因为 BJT 的发射极掺杂浓度高，集电极面积比较大，其结构是不对称的，不能反过来用。</p>
</dd>
<dt><span>3、</span></dt>
<dd>
<p>BJT 放大电路有哪三种组态？何种组态的输出电压与输入电压反相？</p>
<p><strong>【解答】</strong> 共发射极、共集电极、共基极；<br />
共发射极的输出电压与输入电压反相。</p>
</dd>
<dt><span>4、</span></dt>
<dd>
<p>什么是场效应管的夹断电压？</p>
<p><strong>【解答】</strong> 场效应管的导电沟道被耗尽层完全覆盖，沟道被夹断时，耗尽层两边的电位差。</p>
</dd>
<dt><span>5、</span></dt>
<dd>
<p>差分放大电路的共模抑制比是如何定义的？</p>
<p><strong>【解答】</strong> 共模抑制比为：差分放大电路对差模信号的电压增益与对共模信号的电压增益之比的绝对值。</p>
</dd>
<dt><span>6、</span></dt>
<dd>
<p>什么是反馈？负反馈放大电路有哪几种组态？如果要增大放大电路的输入阻抗，减小其输出阻抗，应该引入何种负反馈？</p>
<p><strong>【解答】</strong> 把输出回路的电压或电流馈送到输入回路，称反馈。<br />
四种负反馈组态：电压并联、电压串联、电流并联、电流串联。<br />
要增大输入阻抗，应引入串联反馈；要减小输出阻抗，应引入电压反馈，综合来看，应该引入电压串联负发聩（原文如此）。</p>
</dd>
<dt><span>7、</span></dt>
<dd>
<p>产生自激振荡的幅值条件和相位条件是什么？</p>
<p><strong>【解答】</strong> 幅值条件：<span class="tex-math">|AF| = 1</span>；<br />
相位条件：<span class="tex-math">\varphi_a + \varphi_F = (2n+1) \times 180^\circ</span>，<span class="tex-math">n</span> 为整数。</p>
</dd>
</dl>
</div>

## 二、（10 分）

<div class="exam-body" v-pre>
<p>理想二极管组成电路如下图 a 所示，已知输入 <span class="tex-math">u_1</span>、<span class="tex-math">u_2</span> 的波形如图 b，试在图中画出输出 <span class="tex-math">u_o</span> 的波形。（10 分）</p>
<div class="center">
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-spring-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
<p><span>(a)</span></p>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-spring-final-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
<p><span>(b)</span></p>
</div>
</div>
<p><strong>【解答】</strong> 这是一个与门电路，或者也可以看作求两个信号最小值的电路 <span class="tex-math">\operatorname{Min}(u_1, u_2)</span>。输出如图中所示：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-spring-final-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
<p>只画了图，没有过程，不扣分。</p>
</div>

## 三、（10 分）

<div class="exam-body" v-pre>
<p>微分电路如下图（a）所示，输入电压 <span class="tex-math">v_i</span> 如图（b）所示，设电路 <span class="tex-math">R = 10\,\mathrm{k}\Omega</span>，<span class="tex-math">C = 100\,\mu\mathrm{F}</span>，且运放是理想的，试画出输出电压 <span class="tex-math">v_o</span> 的波形，并标出幅度值。（10 分）</p>
<div class="center">
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-spring-final-with-answers-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
<p><span>(a)</span></p>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-spring-final-with-answers-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
<p><span>(b)</span></p>
</div>
</div>
<p><strong>【解答】</strong> <span class="tex-math tex-display">u_o(t) = -RC\frac{\mathrm{d}u_i(t)}{\mathrm{d}t}, \qquad RC = 1\,\mathrm{s}</span> <span class="tex-math tex-display">\frac{\mathrm{d}u_i(t)}{\mathrm{d}t}
\begin{cases}
= 0.1\,\mathrm{V/s}, &amp; 0 &lt; t &lt; 10\,\mathrm{s}; \\
= 0, &amp; 10 &lt; t &lt; 30; \\
= -0.1\,\mathrm{V/s}, &amp; 30 &lt; t &lt; 40
\end{cases}</span> 则： <span class="tex-math tex-display">u_o
\begin{cases}
= -0.1\,\mathrm{V}, &amp; 0 &lt; t &lt; 10\,\mathrm{s}; \\
= 0, &amp; 10 &lt; t &lt; 30; \\
= 0.1\,\mathrm{V}, &amp; 30 &lt; t &lt; 40
\end{cases}</span> <span class="tex-math">u_o</span> 的波形图可按照上面的值来画。</p>
</div>

## 四、（16 分）

<div class="exam-body" v-pre>
<p>电路如图所示，晶体管的 <span class="tex-math">\beta = 100</span>，<span class="tex-math">r_{bb'} = 100\,\Omega</span>。（16 分）</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>求电路的 <span class="tex-math">Q</span> 点、<span class="tex-math">\dot{A}_u</span>、<span class="tex-math">R_i</span> 和 <span class="tex-math">R_o</span>；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>若电容 <span class="tex-math">C_e</span> 开路，则将引起电路的哪些动态参数发生变化？如何变化？</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-spring-final-with-answers-fig-06.svg" alt="图 6" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> （1）静态分析： <span class="tex-math tex-display">\begin{align*}
U_{BQ} &amp;\approx \frac{R_{b1}}{R_{b1} + R_{b2}} \cdot V_{CC} = 2\,\mathrm{V} \\
I_{EQ} &amp;= \frac{U_{BQ} - U_{BEQ}}{R_f + R_e} \approx 1\,\mathrm{mA} \\
I_{BQ} &amp;= \frac{I_{EQ}}{1 + \beta} \approx 10\,\mu\mathrm{A} \\
U_{CEQ} &amp;\approx V_{CC} - I_{EQ}(R_c + R_f + R_e) = 5.7\,\mathrm{V}
\end{align*}</span> 动态分析： <span class="tex-math tex-display">\begin{align*}
r_{be} &amp;= r_{bb'} + (1 + \beta)\frac{26\,\mathrm{mV}}{I_{EQ}} \approx 2.73\,\mathrm{k}\Omega \\
\dot{A}_u &amp;= -\frac{\beta(R_c /\!/ R_L)}{r_{be} + (1 + \beta)R_f} \approx -7.7 \\
R_i &amp;= R_{b1} /\!/ R_{b2} /\!/ [r_{be} + (1 + \beta)R_f] \approx 3.7\,\mathrm{k}\Omega \\
R_o &amp;= R_c = 5\,\mathrm{k}\Omega
\end{align*}</span></p>
<p>（2）<span class="tex-math">R_i</span> 增大，<span class="tex-math">R_i \approx 4.1\,\mathrm{k}\Omega</span>；<span class="tex-math">|\dot{A}_u|</span> 减小，<span class="tex-math">\dot{A}_u \approx -\dfrac{R_L'}{R_f + R_e} \approx -1.92</span>。</p>
</div>

## 五、（10 分）

<div class="exam-body" v-pre>
<p>电路如图所示，分析其反馈组态，并计算出该电路的电压增益 <span class="tex-math">A_{VF} = u_o / u_i</span>。（10 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-spring-final-with-answers-fig-07.svg" alt="图 7" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> 该反馈为电流并联负反馈。 <span class="tex-math tex-display">\begin{align*}
&amp;u_n = u_p = 0 \\
&amp;\frac{u_i - u_n}{R_{f1}} = \frac{u_n - u_A}{R_{f2}} = i_{R_{f2}}, \qquad \therefore\ u_A = -\frac{R_{f2}}{R_{f1}} \cdot u_i \\
&amp;i_{R_{f2}} + i_{R_{e1}} = i_{R_{e2}}, \qquad i_{R_{e1}} = \frac{u_o}{R_L} \\
&amp;i_{R_{e2}} = \frac{u_A}{R_{e2}} \\
\text{即：}\quad &amp;\frac{u_i}{R_{f1}} + \frac{u_o}{R_L} = \frac{u_A}{R_{e2}} = -\frac{R_{f2}}{R_{f1} R_{e2}} \cdot u_i \\
\therefore\quad &amp;A_{VF} = \frac{u_o}{u_i} = -\frac{R_L}{R_{f1}} \cdot \frac{R_{f2} + R_{e2}}{R_{e2}}
\end{align*}</span></p>
</div>

## 六、（10 分）

<div class="exam-body" v-pre>
<p>电路如下图所示，<span class="tex-math">\mathrm{T_1}</span>、<span class="tex-math">\mathrm{T_2}</span>、<span class="tex-math">\mathrm{T_3}</span> 的特性完全相同，试求：（10 分）</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p><span class="tex-math">I_1</span>、<span class="tex-math">I_2</span> 的值；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>若 <span class="tex-math">I_3 = 0.2\,\mathrm{mA}</span>，则 <span class="tex-math">R_3</span> 应取何值？</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-spring-final-with-answers-fig-08.svg" alt="图 8" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> <span class="tex-math">\mathrm{T_1}</span> 的发射极电位为 <span class="tex-math">3\,\mathrm{V}</span>，则 <span class="tex-math">\mathrm{T_1}</span> 及其他所有三极管的基极电位均为 <span class="tex-math">2.3\,\mathrm{V}</span>，对应的，所有三极管的发射极电位均为 <span class="tex-math">3\,\mathrm{V}</span>，则集电极电流 <span class="tex-math">\approx</span> 发射极电流 <span class="tex-math">I_e = (5\,\mathrm{V} - 3\,\mathrm{V})/\text{发射极电阻}</span>。</p>
<p>（1）<span class="tex-math">I_1 = 1\,\mathrm{mA}</span>，<span class="tex-math">I_2 = 0.4\,\mathrm{mA}</span>；</p>
<p>（2）<span class="tex-math">R_3 = 10\,\mathrm{k}\Omega</span>。</p>
</div>

## 七、（16 分）

<div class="exam-body" v-pre>
<p>试设计一减法器，用一个理想运放完成如下运算：<span class="tex-math">u_o = 5u_{i1} - 4u_{i2}</span>，反馈电阻 <span class="tex-math">R_f</span> 选为 <span class="tex-math">20\,\mathrm{k}\Omega</span>，请画出电路图并求出所用电阻的阻值。（16 分）</p>
<p><strong>【解答】</strong> 如下图：</p>
<div class="center">
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-spring-final-with-answers-fig-09.svg" alt="图 9" loading="lazy" /></span></div>
</div>
<div class="minipage">
<p><span class="tex-math tex-display">u_o = \left(1 + \frac{R_3}{R_1}\right)\left(\frac{R_1}{R_2 + R_4}\right) u_{i1} - \frac{R_3}{R_1} u_{i2}</span> （原文如此，第二个括号内分子按推导应为 <span class="tex-math">R_4</span>。）</p>
</div>
</div>
<p>已知反馈电阻 <span class="tex-math">R_3 = R_f = 20\,\mathrm{k}\Omega</span>，则 <span class="tex-math">R_1 = 5\,\mathrm{k}\Omega</span>，<span class="tex-math">R_2 = 0</span>，<span class="tex-math">R_4</span> 可取任意电阻值。</p>
</div>
