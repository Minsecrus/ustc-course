---
title: "模拟电子技术基础（1）期末试卷（A 卷）（年份不详）及参考解答"
---

# 模拟电子技术基础（1）期末试卷（A 卷）（年份不详）及参考解答

<div class="exam-links">

阅读：[试题](/cs/analog-electronics/undated-final-mndj-a) / [答案](/cs/analog-electronics/undated-final-mndj-a-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/pdf/undated-final-mndj-a-with-answers.pdf) · [⬇️ 下载 PDF（136 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/analog-electronics/pdf/undated-final-mndj-a-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/latex/undated-final-mndj-a/undated-final-mndj-a.tex) · [🗂️ 原合集（第 22-31 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/raw/electronics-fundamentals-1-collection-2007-2013.pdf)

</div>

## 一、填空（每空 1 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>双极型晶体管工作在放大区的偏置条件是发射结<span class="blank"></span>、集电结<span class="blank"></span>。</p>
<p><strong>【解答】</strong> 正偏；反偏。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>放大器级间耦合方式有三种：<span class="blank"></span>耦合；<span class="blank"></span>耦合；<span class="blank"></span>耦合；在集成电路中通常采用<span class="blank"></span>耦合。</p>
<p><strong>【解答】</strong> 直接；阻容；变压器；直接。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>差分放大器的基本特点是放大<span class="blank"></span>、抑制<span class="blank"></span>。</p>
<p><strong>【解答】</strong> 差模信号；共模信号。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>乙类推挽放大器的主要失真是<span class="blank"></span>，要消除此失真，应改用<span class="blank"></span>类推挽放大器。</p>
<p><strong>【解答】</strong> 交越失真；甲乙。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>图 1 所示两级放大电路，图中级间采用<span class="blank"></span>耦合方式，<span class="tex-math">T_1</span> 接成<span class="blank"></span>组态，<span class="tex-math">T_2</span> 接成<span class="blank"></span>组态，<span class="tex-math">R_1</span> 和 <span class="tex-math">R_2</span> 的作用是<span class="blank"></span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
<p>图 1</p>
</div>
<p><strong>【解答】</strong> 阻容；共基；共集；为 <span class="tex-math">T_1</span> 管提供基极偏置。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>在阻容耦合放大器中，若要降低下限频率，应将耦合电容的值<span class="blank"></span>。</p>
<p><strong>【解答】</strong> 增大。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>共射—共基组合电路中，由于共射电路的上限频率<span class="blank"></span>共基电路的上限频率，故此组合电路的上限频率主要取决于<span class="blank"></span>电路。</p>
<p><strong>【解答】</strong> 小于；共射。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>负反馈系统产生自激的条件是<span class="blank"></span>，相应的振幅条件是<span class="blank"></span>，相位条件是<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">T(j\omega) = -1</span>；<span class="tex-math">|T(j\omega)| = 1</span>；<span class="tex-math">\varphi_T(\omega) = \pm\pi</span>。</p>
</dd>
</dl>
</div>

## 二、简答（共 3 小题，每小题 5 分，共 15 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>测得工作在放大电路中两个晶体管的三个电极电流如图 2 所示</p>
<div class="center">
<p><span> <span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></span></p>
<p>图 2</p>
</div>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>判断它们各是 NPN 管还是 PNP 管，在图中标出 <span class="tex-math">\mathrm{e}</span>、<span class="tex-math">\mathrm{b}</span>、<span class="tex-math">\mathrm{c}</span> 极；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>估算 (b) 图晶体管的 <span class="tex-math">\beta</span> 和 <span class="tex-math">\alpha</span> 值。</p>
</dd>
</dl>
<p><strong>【解答】</strong> （1）见图中标识（判断 NPN 管还是 PNP 管各 1 分，标出 <span class="tex-math">\mathrm{e}</span>、<span class="tex-math">\mathrm{b}</span>、<span class="tex-math">\mathrm{c}</span> 极 1 分，共 3 分）</p>
<div class="center">
<p><span> <span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></span></p>
</div>
<p>（2） <span class="tex-math tex-display">\beta = \frac{I_C}{I_B} = \frac{6}{0.1} = 60, \qquad
\alpha = \frac{\beta}{1+\beta} \approx 0.985 \qquad \text{（各 1 分，共 2 分）}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>电路如图 3 所示，试回答下列问题</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>要使电路具有稳定的输出电压和高的输入电阻，应接入何种负反馈？<span class="tex-math">R_f</span> 应如何接入？（在图中连接）</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>根据前一问的反馈组态确定运放输入端的极性（在图中“<span class="tex-math">\square</span>”处标出），并根据已给定的电路输入端极性在图中各“<span class="tex-math">\bigcirc</span>”处标注极性。</p>
</dd>
</dl>
<div class="center">
<p><span> <span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-with-answers-fig-04.svg" alt="图 4" loading="lazy" /></span></span></p>
<p>图 3</p>
</div>
<p><strong>【解答】</strong> （1）应接入电压串联负反馈（1 分）；<span class="tex-math">R_f</span> 接法如图（1 分）。</p>
<p>（2）见图中标识（3 分）（共 6 空，两个 1 分）。</p>
<div class="center">
<p><span> <span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-with-answers-fig-05.svg" alt="图 5" loading="lazy" /></span></span></p>
</div>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>简述直流电源的主要组成部分及各部分功能。</p>
<p><strong>【解答】</strong> 直流电源主要由整流电路、滤波滤波（原文如此）、稳压电路组成，其中整流电路的作用是将交流电压转换为直流电压，滤波电路的作用是减小电压的脉动，稳压电路的作用是使输出直流电压基本不受电网电压波动和负载电阻变化的影响，从而获得足够高的稳定性。（组成部分 3 分，功能 2 分）</p>
</dd>
</dl>
</div>

## 三、分析计算题（共 5 小题，共 65 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>二极管电路如图 4（a）所示，设二极管为理想的。（10 分）</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>试求电路的传输特性（<span class="tex-math">v_o \sim v_i</span> 特性），画出 <span class="tex-math">v_o \sim v_i</span> 波形；（7 分）</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>假定输入电压如图 4（b）所示，试画出相应的 <span class="tex-math">v_o</span> 波形。（3 分）</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-with-answers-fig-06.svg" alt="图 6" loading="lazy" /></span></div>
<p>图 4</p>
</div>
<p><strong>【解答】</strong> （1）当 <span class="tex-math">-12\,\mathrm{V} &lt; v_i &lt; 10\,\mathrm{V}</span> 时，<span class="tex-math">D_1</span>、<span class="tex-math">D_2</span> 均截止，<span class="tex-math">v_o = v_i</span>（2 分）</p>
<p>当 <span class="tex-math">v_i \ge 10\,\mathrm{V}</span> 时，<span class="tex-math">D_1</span> 导通、<span class="tex-math">D_2</span> 截止（2 分） <span class="tex-math tex-display">v_o = 10 + (v_i - 10) \times \frac{R_2}{R_1 + R_2}
    = 10 + (v_i - 10) \times \frac{5}{5 + 5}
    = \frac{1}{2} v_i + 5</span></p>
<p>当 <span class="tex-math">v_i \le -12\,\mathrm{V}</span> 时，<span class="tex-math">D_1</span> 截止、<span class="tex-math">D_2</span> 导通（2 分） <span class="tex-math tex-display">v_o = (v_i + 12) \times \frac{R_3}{R_1 + R_3} - 12
    = (v_i + 12) \times \frac{10}{10 + 5} - 12
    = \frac{2}{3} v_i - 4</span></p>
<p><span class="tex-math">v_o \sim v_i</span> 波形如图（a）所示（1 分）</p>
<p>（2）<span class="tex-math">v_o</span> 波形如图（b）所示（3 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-with-answers-fig-07.svg" alt="图 7" loading="lazy" /></span></div>
</div>
<p>（注：原答案图（b）纵轴标为 <span class="tex-math">v_i/\mathrm{V}</span>（原文如此），所画实为 <span class="tex-math">v_o</span> 波形。）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>基本放大器如图 5 所示，已知晶体管的 <span class="tex-math">\beta = 100</span>，<span class="tex-math">V_{BE(\mathrm{on})} = 0.7\,\mathrm{V}</span>，<span class="tex-math">r_{bb'} = 300\,\Omega</span>，<span class="tex-math">r_{ce}</span> 可忽略，<span class="tex-math">R_E = 2.3\,\mathrm{k}\Omega</span>，<span class="tex-math">I_1 \approx I_2 = 10 I_{BQ}</span>，<span class="tex-math">C_1</span>、<span class="tex-math">C_2</span> 和 <span class="tex-math">C_e</span> 均可视为中频交流短路（15 分）</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>欲使 <span class="tex-math">I_{CQ} = 1\,\mathrm{mA}</span>，<span class="tex-math">V_{CEQ} = 6\,\mathrm{V}</span>，试确定 <span class="tex-math">R_{B1}</span>、<span class="tex-math">R_{B2}</span> 和 <span class="tex-math">R_C</span> 的值；（6 分）</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>设 <span class="tex-math">R_L = 4.3\,\mathrm{k}\Omega</span>，计算该放大器的中频增益 <span class="tex-math">A_v = \dfrac{v_o}{v_i} = ?</span>；（4 分）</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>试求电容 <span class="tex-math">C_1</span> 确定的下限截止频率 <span class="tex-math">f_{L1}</span>（设 <span class="tex-math">C_1 = 10\,\mu\mathrm{F}</span>）。（5 分）</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-with-answers-fig-08.svg" alt="图 8" loading="lazy" /></span></div>
<p>图 5</p>
</div>
<p><strong>【解答】</strong> （1）由 <span class="tex-math">(R_C + R_E) \times I_{CQ} + V_{CEQ} = 12</span>，求得 <span class="tex-math">R_C = 3.7\,\mathrm{k}\Omega</span>（2 分） <span class="tex-math tex-display">I_{BQ} = \frac{I_{CQ}}{\beta} = 0.01\,\mathrm{mA}, \qquad
\text{故 } I_1 \approx I_2 = 10 I_{BQ} = 0.1\,\mathrm{mA}</span> 由 <span class="tex-math">I_2 R_{B2} = 0.7 + R_E I_{EQ}</span>，求得 <span class="tex-math">R_{B2} = 30\,\mathrm{k}\Omega</span>（2 分）</p>
<p>由 <span class="tex-math">I_1 (R_{B1} + R_{B2}) = 12</span>，求得 <span class="tex-math">R_{B1} = 90\,\mathrm{k}\Omega</span>（2 分）</p>
<p>（2）<span class="tex-math">r_{b'e} = (1 + \beta)\dfrac{V_T}{I_{EQ}} \approx 2.63\,\mathrm{k}\Omega</span>（1 分），<span class="tex-math">A_v = \dfrac{v_o}{v_i} = -\dfrac{\beta (R_C \parallel R_L)}{r_{b'e} + r_{bb'}} \approx -67.9</span>（3 分）</p>
<p>（3）<span class="tex-math">f_{L1} = \dfrac{1}{2\pi\bigl[R_B \parallel (r_{bb'} + r_{b'e})\bigr] C_1} \approx 6\,\mathrm{Hz}</span>，其中 <span class="tex-math">R_B = R_{B1} \parallel R_{B2} = 22.5\,\mathrm{k}\Omega</span>（5 分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>理想运放组成的电路如图 6 所示，已知输入电压 <span class="tex-math">v_{i1} = 0.6\,\mathrm{V}</span>，<span class="tex-math">v_{i2} = 0.4\,\mathrm{V}</span>，<span class="tex-math">v_{i3} = -1\,\mathrm{V}</span>。（13 分）</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>试求 <span class="tex-math">v_{o1}</span>、<span class="tex-math">v_{o2}</span> 和 <span class="tex-math">v_{o3}</span> 的值；（9 分）</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>设电容的初始电压值为零，求使 <span class="tex-math">v_o = -6\,\mathrm{V}</span> 所需的时间 <span class="tex-math">t = ?</span>（4 分）</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-with-answers-fig-09.svg" alt="图 9" loading="lazy" /></span></div>
<p>图 6</p>
</div>
<p><strong>【解答】</strong> （1）<span class="tex-math">A_1</span> 构成反相求和电路，<span class="tex-math">v_{o1} = -R_3\left(\dfrac{v_{i1}}{R_1} + \dfrac{v_{i2}}{R_2}\right) = -5.2\,\mathrm{V}</span>（3 分）</p>
<p><span class="tex-math">A_2</span> 构成同相比例运算电路，<span class="tex-math">v_{o2} = \left(1 + \dfrac{R_5}{R_4}\right)v_{i3} = -5\,\mathrm{V}</span>（3 分）</p>
<p><span class="tex-math">A_3</span> 构成差分比例运算电路，<span class="tex-math">v_{o3} = (v_{o2} - v_{o1}) = 0.2\,\mathrm{V}</span>（3 分）</p>
<p>（2）<span class="tex-math">A_4</span> 构成积分电路，<span class="tex-math">v_o = -\dfrac{1}{R_{10} C}\displaystyle\int v_{o3}\,\mathrm{d}t</span>（2 分）</p>
<p>由题意得 <span class="tex-math">-\dfrac{1}{10^{-1}}\displaystyle\int_0^t 0.2\,\mathrm{d}t = -6</span>，解得 <span class="tex-math">t = 3\,\mathrm{s}</span>（2 分）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>两级放大电路如图 7 所示，已知 <span class="tex-math">V_{CC} = 12\,\mathrm{V}</span>，晶体管的 <span class="tex-math">\beta_1 = \beta_2 = 50</span>，<span class="tex-math">r_{be1} = r_{be2} = 900\,\Omega</span>（15 分）</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>画出放大电路的交流通路；（3 分）</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>求电路的输入电阻 <span class="tex-math">R_i</span> 和输出电阻 <span class="tex-math">R_o</span>；（6 分）</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>计算电压放大倍数 <span class="tex-math">A_v = \dfrac{v_o}{v_i} = ?</span>、<span class="tex-math">A_{vs} = \dfrac{v_o}{v_s} = ?</span>（6 分）</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-with-answers-fig-10.svg" alt="图 10" loading="lazy" /></span></div>
<p>图 7</p>
</div>
<p><strong>【解答】</strong> （1）交流通路如下图（3 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-with-answers-fig-11.svg" alt="图 11" loading="lazy" /></span></div>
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
<p>在图 8（a）所示电路中，运放和二极管 <span class="tex-math">D_1</span> 均为理想的，稳压二极管 <span class="tex-math">D_2</span> 和 <span class="tex-math">D_3</span> 的性能相同，<span class="tex-math">V_Z = 6\,\mathrm{V}</span>，<span class="tex-math">V_{D(\mathrm{on})} = 0.7\,\mathrm{V}</span>。（12 分）</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>试求 <span class="tex-math">A_1</span> 和 <span class="tex-math">A_2</span> 电路的电压传输特性，画出 <span class="tex-math">v_{o1} \sim v_i</span> 和 <span class="tex-math">v_{o2} \sim v_i</span> 波形；（7 分）</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>若 <span class="tex-math">v_i</span> 为图 8（b）所示的信号，试分别画出 <span class="tex-math">v_{o1}</span> 和 <span class="tex-math">v_{o2}</span> 的波形；（5 分）</p>
</dd>
</dl>
<div class="center">
<table>
<tbody>
<tr>
<td style="text-align: center;"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-with-answers-fig-12.svg" alt="图 12" loading="lazy" /></span></td>
<td style="text-align: center;"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-with-answers-fig-13.svg" alt="图 13" loading="lazy" /></span></td>
</tr>
<tr>
<td style="text-align: center;">(a)</td>
<td style="text-align: center;">(b)</td>
</tr>
<tr>
<td colspan="2" style="text-align: center;">图 8</td>
</tr>
</tbody>
</table>
</div>
<p><strong>【解答】</strong> （1）<span class="tex-math">A_1</span> 电路为同相过零比较器，</p>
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
<td style="text-align: center;"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-with-answers-fig-14.svg" alt="图 14" loading="lazy" /></span></td>
<td style="text-align: center;"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-with-answers-fig-15.svg" alt="图 15" loading="lazy" /></span></td>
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
<td style="text-align: center;"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-with-answers-fig-16.svg" alt="图 16" loading="lazy" /></span></td>
<td style="text-align: center;"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-mndj-a-with-answers-fig-17.svg" alt="图 17" loading="lazy" /></span></td>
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
