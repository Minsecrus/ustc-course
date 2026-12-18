---
title: "模拟电子技术基础（1）期末试卷（A 卷）（年份不详）参考解答"
---

# 模拟电子技术基础（1）期末试卷（A 卷）（年份不详）参考解答

<div class="exam-links">

阅读：[试题](/cs/analog-electronics/undated-final-mndj-a) / **答案** / [试题+答案](/cs/analog-electronics/undated-final-mndj-a-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/pdf/undated-final-mndj-a-answers.pdf) · [⬇️ 下载 PDF（85 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/analog-electronics/pdf/undated-final-mndj-a-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/latex/undated-final-mndj-a/undated-final-mndj-a.tex) · [🗂️ 原合集（第 22-31 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/raw/electronics-fundamentals-1-collection-2007-2013.pdf)

</div>

## 一、填空（每空 1 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>正偏；反偏。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>直接；阻容；变压器；直接。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>差模信号；共模信号。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>交越失真；甲乙。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>阻容；共基；共集；为 <span class="tex-math">T_1</span> 管提供基极偏置。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>增大。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>小于；共射。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p><span class="tex-math">T(j\omega) = -1</span>；<span class="tex-math">|T(j\omega)| = 1</span>；<span class="tex-math">\varphi_T(\omega) = \pm\pi</span>。</p>
</dd>
</dl>
</div>

## 二、简答（共 3 小题，每小题 5 分，共 15 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（1）见图中标识（判断 NPN 管还是 PNP 管各 1 分，标出 <span class="tex-math">\mathrm{e}</span>、<span class="tex-math">\mathrm{b}</span>、<span class="tex-math">\mathrm{c}</span> 极 1 分，共 3 分）</p>
<div class="center">
<p><span> <span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></span></p>
</div>
<p>（2） <span class="tex-math tex-display">\beta = \frac{I_C}{I_B} = \frac{6}{0.1} = 60, \qquad
\alpha = \frac{\beta}{1+\beta} \approx 0.985 \qquad \text{（各 1 分，共 2 分）}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（1）应接入电压串联负反馈（1 分）；<span class="tex-math">R_f</span> 接法如图（1 分）。</p>
<p>（2）见图中标识（3 分）（共 6 空，两个 1 分）。</p>
<div class="center">
<p><span> <span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></span></p>
</div>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>直流电源主要由整流电路、滤波滤波（原文如此）、稳压电路组成，其中整流电路的作用是将交流电压转换为直流电压，滤波电路的作用是减小电压的脉动，稳压电路的作用是使输出直流电压基本不受电网电压波动和负载电阻变化的影响，从而获得足够高的稳定性。（组成部分 3 分，功能 2 分）</p>
</dd>
</dl>
</div>

## 三、分析计算题（共 5 小题，共 65 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（1）当 <span class="tex-math">-12\,\mathrm{V} &lt; v_i &lt; 10\,\mathrm{V}</span> 时，<span class="tex-math">D_1</span>、<span class="tex-math">D_2</span> 均截止，<span class="tex-math">v_o = v_i</span>（2 分）</p>
<p>当 <span class="tex-math">v_i \ge 10\,\mathrm{V}</span> 时，<span class="tex-math">D_1</span> 导通、<span class="tex-math">D_2</span> 截止（2 分） <span class="tex-math tex-display">v_o = 10 + (v_i - 10) \times \frac{R_2}{R_1 + R_2}
    = 10 + (v_i - 10) \times \frac{5}{5 + 5}
    = \frac{1}{2} v_i + 5</span></p>
<p>当 <span class="tex-math">v_i \le -12\,\mathrm{V}</span> 时，<span class="tex-math">D_1</span> 截止、<span class="tex-math">D_2</span> 导通（2 分） <span class="tex-math tex-display">v_o = (v_i + 12) \times \frac{R_3}{R_1 + R_3} - 12
    = (v_i + 12) \times \frac{10}{10 + 5} - 12
    = \frac{2}{3} v_i - 4</span></p>
<p><span class="tex-math">v_o \sim v_i</span> 波形如图（a）所示（1 分）</p>
<p>（2）<span class="tex-math">v_o</span> 波形如图（b）所示（3 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
<p>（注：原答案图（b）纵轴标为 <span class="tex-math">v_i/\mathrm{V}</span>（原文如此），所画实为 <span class="tex-math">v_o</span> 波形。）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（1）由 <span class="tex-math">(R_C + R_E) \times I_{CQ} + V_{CEQ} = 12</span>，求得 <span class="tex-math">R_C = 3.7\,\mathrm{k}\Omega</span>（2 分） <span class="tex-math tex-display">I_{BQ} = \frac{I_{CQ}}{\beta} = 0.01\,\mathrm{mA}, \qquad
\text{故 } I_1 \approx I_2 = 10 I_{BQ} = 0.1\,\mathrm{mA}</span> 由 <span class="tex-math">I_2 R_{B2} = 0.7 + R_E I_{EQ}</span>，求得 <span class="tex-math">R_{B2} = 30\,\mathrm{k}\Omega</span>（2 分）</p>
<p>由 <span class="tex-math">I_1 (R_{B1} + R_{B2}) = 12</span>，求得 <span class="tex-math">R_{B1} = 90\,\mathrm{k}\Omega</span>（2 分）</p>
<p>（2）<span class="tex-math">r_{b'e} = (1 + \beta)\dfrac{V_T}{I_{EQ}} \approx 2.63\,\mathrm{k}\Omega</span>（1 分），<span class="tex-math">A_v = \dfrac{v_o}{v_i} = -\dfrac{\beta (R_C \parallel R_L)}{r_{b'e} + r_{bb'}} \approx -67.9</span>（3 分）</p>
<p>（3）<span class="tex-math">f_{L1} = \dfrac{1}{2\pi\bigl[R_B \parallel (r_{bb'} + r_{b'e})\bigr] C_1} \approx 6\,\mathrm{Hz}</span>，其中 <span class="tex-math">R_B = R_{B1} \parallel R_{B2} = 22.5\,\mathrm{k}\Omega</span>（5 分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（1）<span class="tex-math">A_1</span> 构成反相求和电路，<span class="tex-math">v_{o1} = -R_3\left(\dfrac{v_{i1}}{R_1} + \dfrac{v_{i2}}{R_2}\right) = -5.2\,\mathrm{V}</span>（3 分）</p>
<p><span class="tex-math">A_2</span> 构成同相比例运算电路，<span class="tex-math">v_{o2} = \left(1 + \dfrac{R_5}{R_4}\right)v_{i3} = -5\,\mathrm{V}</span>（3 分）</p>
<p><span class="tex-math">A_3</span> 构成差分比例运算电路，<span class="tex-math">v_{o3} = (v_{o2} - v_{o1}) = 0.2\,\mathrm{V}</span>（3 分）</p>
<p>（2）<span class="tex-math">A_4</span> 构成积分电路，<span class="tex-math">v_o = -\dfrac{1}{R_{10} C}\displaystyle\int v_{o3}\,\mathrm{d}t</span>（2 分）</p>
<p>由题意得 <span class="tex-math">-\dfrac{1}{10^{-1}}\displaystyle\int_0^t 0.2\,\mathrm{d}t = -6</span>，解得 <span class="tex-math">t = 3\,\mathrm{s}</span>（2 分）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（1）交流通路如下图（3 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-answers-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
<p>（2）输入电阻的计算： <span class="tex-math tex-display">R_i = R_{B1} \mathbin{/\!/} \bigl[ r_{be1} + (1 + \beta_1)(R_{E1} \mathbin{/\!/} R_{i2}) \bigr]</span> 其中 <span class="tex-math">R_{i2} = R_1 \mathbin{/\!/} R_2 \mathbin{/\!/} r_{be2}</span>。代入数值计算得 <span class="tex-math tex-display">\begin{align*}
  R_{i2} &amp;= 100 \mathbin{/\!/} 50 \mathbin{/\!/} 0.9 \approx 0.9\,\mathrm{k}\Omega \qquad\text{（2 分）} \\
  R_i &amp;= 180 \mathbin{/\!/} \bigl[0.9 + (1 + 50)(2.7 \mathbin{/\!/} 0.9)\bigr] \approx 29.6\,\mathrm{k}\Omega \qquad\text{（2 分）}
\end{align*}</span></p>
<p>输出电阻的计算：<span class="tex-math">R_o = R_{C2} = 2\,\mathrm{k}\Omega</span>（2 分）</p>
<p>（3）<span class="tex-math">A_v = A_{v1} \cdot A_{v2}</span> <span class="tex-math tex-display">A_{v1} = \frac{(1+\beta_1)R_{E1}\mathbin{/\!/}R_{i2}}{r_{be1} + (1+\beta_1)R_{E1}\mathbin{/\!/}R_{i2}},
  \qquad
  A_{v2} = -\frac{\beta_2(R_{C2}\mathbin{/\!/}R_L)}{r_{be2}}</span> 代入数值计算得 <span class="tex-math tex-display">\begin{align*}
  A_{v1} &amp;= \frac{(1+50)\times(2.7\mathbin{/\!/}0.9)}{0.9 + (1+50)\times(2.7\mathbin{/\!/}0.9)} = 0.97 \qquad\text{（2 分）} \\
  A_{v2} &amp;= -\frac{50\times(2\mathbin{/\!/}8)}{0.9} = -88.9 \qquad\text{（2 分）} \\
  A_v &amp;= 0.97 \times (-88.9) = -86.2 \qquad\text{（1 分）} \\
  A_{vs} &amp;= \frac{R_i}{R_i + R_s} A_v = \frac{29.6}{29.6 + 1} \times (-86.2) = -83.4 \qquad\text{（1 分）}
\end{align*}</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（1）<span class="tex-math">A_1</span> 电路为同相过零比较器，</p>
<p>当 <span class="tex-math">v_i &lt; 0</span> 时，<span class="tex-math">v_{o1} = V_{oL} = -V_{D(\mathrm{on})} \approx -0.7\,\mathrm{V}</span>；</p>
<p>当 <span class="tex-math">v_i &gt; 0</span> 时，<span class="tex-math">v_{o1} = V_{oH} = V_Z = 6\,\mathrm{V}</span>（2 分）</p>
<p><span class="tex-math">A_2</span> 电路为反相滞回比较器，</p>
<p>当 <span class="tex-math">v_{o2} = V_{oH} = V_{D(\mathrm{on})} = 0.7\,\mathrm{V}</span> 时，<span class="tex-math">D_1</span> 截止，电路等效为反相过零比较器，即 <span class="tex-math">v_i \ge V_{th1} = 0</span> 时，<span class="tex-math">v_{o2}</span> 变为低电平；</p>
<p>当 <span class="tex-math">v_{o2} = V_{oL} = -V_Z = -6\,\mathrm{V}</span> 时，<span class="tex-math">D_1</span> 导通，电路等效为反相滞回比较器，</p>
<p>此时，<span class="tex-math">V_+ = \dfrac{R_3}{R_3 + R_4} V_{oL} = -\dfrac{1}{3} \times 6 = -2\,\mathrm{V}</span>，即 <span class="tex-math">v_i \le V_{th2} = -2\,\mathrm{V}</span> 时，<span class="tex-math">v_{o2}</span> 变为高电平，<span class="tex-math">V_{oH} = 0.7\,\mathrm{V}</span>。 （3 分）</p>
<p><span class="tex-math">v_{o1} \sim v_i</span> 和 <span class="tex-math">v_{o2} \sim v_i</span> 波形如下图所示：</p>
<div class="center">
<table>
<tbody>
<tr>
<td style="text-align: center;"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-answers-fig-05.svg" alt="图 5" loading="lazy" /></span></td>
<td style="text-align: center;"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-answers-fig-06.svg" alt="图 6" loading="lazy" /></span></td>
</tr>
<tr>
<td style="text-align: center;">（1 分）</td>
<td style="text-align: center;">（1 分）</td>
</tr>
</tbody>
</table>
</div>
<p>（2）<span class="tex-math">v_{o1}</span> 和 <span class="tex-math">v_{o2}</span> 的波形如下图所示：</p>
<div class="center">
<table>
<tbody>
<tr>
<td style="text-align: center;"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-answers-fig-07.svg" alt="图 7" loading="lazy" /></span></td>
<td style="text-align: center;"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-answers-fig-08.svg" alt="图 8" loading="lazy" /></span></td>
</tr>
<tr>
<td style="text-align: center;">（2 分）</td>
<td style="text-align: center;">（3 分）</td>
</tr>
</tbody>
</table>
</div>
</dd>
</dl>
</div>
