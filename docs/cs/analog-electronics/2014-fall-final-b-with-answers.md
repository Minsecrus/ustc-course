---
title: "2014 年秋季学期线性电子线路（B）期末试卷（A 卷）及参考解答"
---

# 2014 年秋季学期线性电子线路（B）期末试卷（A 卷）及参考解答

<div class="exam-links">

阅读：[试题](/cs/analog-electronics/2014-fall-final-b) / [答案](/cs/analog-electronics/2014-fall-final-b-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/pdf/2014-fall-final-b-with-answers.pdf) · [⬇️ 下载 PDF（127 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/analog-electronics/pdf/2014-fall-final-b-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/latex/2014-fall-final-b/2014-fall-final-b.tex) · [🗂️ 原合集（第 3-8 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/raw/linear-electronics-collection-2014-2016.pdf)

</div>

## 一、选择填空（每空 2 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>室温下，当温度升高时，P 型半导体中自由电子浓度将<span class="blank"></span>（增加，减少，基本不变）。</p>
<p><strong>【解答】</strong> 增加。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>工作在放大状态的 PNP 型晶体管，各电极电位关系为<span class="blank"></span>（<span class="tex-math">V_C &lt; V_B &lt; V_E</span>，<span class="tex-math">V_C &gt; V_B &gt; V_E</span>，<span class="tex-math">V_C &lt; V_E &lt; V_B</span>，<span class="tex-math">V_C &gt; V_E &gt; V_B</span>）。</p>
<p><strong>【解答】</strong> <span class="tex-math">V_C &lt; V_B &lt; V_E</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>当某放大电路负载变化很大时，输出电压基本不变，说明该电路<span class="blank"></span>（电压增益很大，电压增益很小，输出电阻很大，输出电阻很小）。</p>
<p><strong>【解答】</strong> 输出电阻很小。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>一个双极型晶体管构成的单极共射放大电路，若负载电阻 <span class="tex-math">R_L</span> 变大，则电压增益的大小 <span class="tex-math">|A_V|</span> 将<span class="blank"></span>（增加，减小，不变），带宽将<span class="blank"></span>（增加，减小，不变）。</p>
<p><strong>【解答】</strong> 增加；减小。</p>
<p>（原卷手写批注：<span class="tex-math">\mathrm{CE}</span>：<span class="tex-math">-\dfrac{\beta R_L'}{h_{ie}}</span>；<span class="tex-math">C_i \uparrow \to f_H \downarrow</span>。）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>P 沟道增强型 MOSFET 开启电压为 <span class="tex-math">-1\,\mathrm{V}</span>，若工作在饱和区，则要求 <span class="tex-math">V_{GS}</span> 与 <span class="tex-math">V_{DS}</span> 电压范围各为<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">V_{GS} &lt; -1\,\mathrm{V}</span> 且 <span class="tex-math">V_{DS} &lt; V_{GS} + 1\,\mathrm{V}</span>。</p>
<p>（原卷手写批注：<span class="tex-math">V_{GD} &gt; -1\,\mathrm{V}</span>，即 <span class="tex-math">V_{GS} - V_{DS} &gt; -1\,\mathrm{V}</span>。）</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>两级放大器级联，已知每级放大器 <span class="tex-math">3\,\mathrm{dB}</span> 下截止频率 <span class="tex-math">\omega_{L1} = \omega_{L2} = 100\,\mathrm{Hz}</span>，则整个放大器的 <span class="tex-math">3\,\mathrm{dB}</span> 下截止频率 <span class="tex-math">=</span><span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">156\,\mathrm{Hz}</span>。</p>
<p>（原卷手写批注：<span class="tex-math">S_n = \sqrt{2^n - 1}</span>，<span class="tex-math">100 \times \sqrt{2^2 - 1} = 156\,\mathrm{Hz}</span>。）</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>单端输出的差动放大器如图所示，当 <span class="tex-math">V_1</span> 加 <span class="tex-math">10\,\mathrm{mV}</span> 直流信号、<span class="tex-math">V_2</span> 接地时的输出为 <span class="tex-math">5\,\mathrm{V}</span>；当 <span class="tex-math">V_1</span> 接地、<span class="tex-math">V_2</span> 加 <span class="tex-math">15\,\mathrm{mV}</span> 直流信号时输出为 <span class="tex-math">-7\,\mathrm{V}</span>，则差动放大器差模电压增益 <span class="tex-math">=</span><span class="blank"></span>，共模抑制比 <span class="tex-math">=</span><span class="blank"></span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-fall-final-b-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> <span class="tex-math">967</span>；<span class="tex-math">29</span>。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>集成运算放大器第一级一般采用差分放大电路是因为<span class="blank"></span>。</p>
<p><strong>【解答】</strong> 抑制零点漂移（温度漂移）。</p>
</dd>
</dl>
</div>

## 二、（12 分）

<div class="exam-body" v-pre>
<p>观察图示电路，已知晶体管 T 的参数 <span class="tex-math">\beta = 100</span>，发射结导通电压 <span class="tex-math">V_{BE(\mathrm{on})} = 0.7\,\mathrm{V}</span>，饱和压降 <span class="tex-math">V_{CES} = 0.3\,\mathrm{V}</span>，<span class="tex-math">r_b = 0\,\Omega</span>，<span class="tex-math">r_c' = \infty</span>，其它参数如图所示。测得电路中的静态电流 <span class="tex-math">I_{CQ} = 0.25\,\mathrm{mA}</span>，<span class="tex-math">V_{CEQ} = 3\,\mathrm{V}</span>。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>试判断晶体管工作状态，并计算电阻 <span class="tex-math">R_C</span> 和 <span class="tex-math">R_E</span>；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>画出中频交流等效电路，分析该电路的中频电压增益 <span class="tex-math">A_V</span>。</p>
</dd>
</dl>
<div class="center">
</div>
<p><strong>【解答】</strong> 1）发射级正偏且 <span class="tex-math">V_{CEQ} &gt; V_{CES}</span>，故处于放大状态。 <span class="tex-math tex-display">\begin{align*}
  V_{BQ} &amp;= 0 - 100 \times \left(\frac{I_{CQ}}{\beta}\right) = -0.25\,\mathrm{V} \\
  V_{EQ} &amp;= V_{BQ} - V_{BE(\mathrm{on})} = -0.95\,\mathrm{V} \\
  V_{CQ} &amp;= V_{CEQ} + V_{EQ} = 2.05\,\mathrm{V} \\
  R_C &amp;= (5 - V_{CQ}) / I_{CQ} = 11.8\,\mathrm{k}\Omega \\
  R_E &amp;= (V_{EQ} - (-5\,\mathrm{V})) / I_{CQ} - 0.2 = 16\,\mathrm{k}\Omega
\end{align*}</span></p>
<p>2）<span class="tex-math">h_{ie} = r_b + (\beta + 1)\, 26\,\mathrm{mV}/I_{CQ} = 10.5\,\mathrm{k}\Omega</span>， <span class="tex-math tex-display">A_V = -\frac{\beta R_C}{h_{ie} + (\beta + 1) R_e} \approx -38.4</span> 中频交流等效电路（原卷手绘）：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-fall-final-b-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
</div>

## 三、（12 分）

<div class="exam-body" v-pre>
<p>由三极管和理想运放组成的反馈放大器如图所示，</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>指出其中的反馈支路，并判断反馈类型（即输出端是电压采样还是电流采样，输入端是并联反馈还是串联反馈）；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>在深度负反馈的假定下，求放大器的电压增益。</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-fall-final-b-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> 1）反馈支路是 <span class="tex-math">R_2</span> 和 <span class="tex-math">R_{b2}</span>，输出端电压采样，输入端为串联反馈。</p>
<p>2） <span class="tex-math tex-display">\begin{align*}
  F_V &amp;= \frac{R_{b2}}{R_{b2} + R_2} \\
  A_{Vf} &amp;= \frac{V_o}{V_i} = \frac{1}{F_V} = \frac{R_{b2} + R_2}{R_{b2}}
\end{align*}</span></p>
</div>

## 四、（14 分）

<div class="exam-body" v-pre>
<p>两级放大电路如图所示。已知 T1 管为 N 沟道增强型 MOS 管，其 <span class="tex-math">g_m = 1\,\mathrm{mA/V}</span>，<span class="tex-math">r_{ds} = \infty</span>；T2 管的 <span class="tex-math">h_{ie} = 1.2\,\mathrm{k}\Omega</span>，<span class="tex-math">\beta = 100</span>，<span class="tex-math">r_c' = \infty</span>；电路中 <span class="tex-math">C_1</span>、<span class="tex-math">C_2</span>、<span class="tex-math">C_3</span>、<span class="tex-math">C_4</span> 容量足够大，可视为交流短路。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>画出电路的交流小信号等效电路；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>求电路的输入电阻、输出电阻及电压增益。</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-fall-final-b-with-answers-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> （1）交流小信号等效电路（原卷手绘）：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-fall-final-b-with-answers-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
<p>（2） <span class="tex-math tex-display">\begin{align*}
  \text{输入电阻：}&amp;\quad R_i = 1\,\mathrm{M}\Omega + 200\,\mathrm{k}\Omega /\!/ 300\,\mathrm{k}\Omega = 1.12\,\mathrm{M}\Omega \\
  \text{输出电阻：}&amp;\quad R_o = 5\,\mathrm{k}\Omega \\
  \text{第一级电压增益：}&amp;\quad A_{V1} = \frac{g_m (20\mathrm{k} /\!/ 60\mathrm{k} /\!/ 40\mathrm{k} /\!/ 1.2\mathrm{k})}{1 + g_m (20\mathrm{k} /\!/ 60\mathrm{k} /\!/ 40\mathrm{k} /\!/ 1.2\mathrm{k})} = 0.52 \\
  \text{第二级电压增益：}&amp;\quad A_{V2} = -\frac{\beta (5\mathrm{k} /\!/ 20\mathrm{k})}{h_{ie}} = -333.3 \\
  \text{总电压增益：}&amp;\quad A_V = A_{V1} A_{V2} = 0.52 \times (-333.3) = -173.3
\end{align*}</span></p>
</div>

## 五、（14 分）

<div class="exam-body" v-pre>
<p>室温下，由电流源偏置的差动放大电路如下图所示，已知晶体管 T1 与 T2 参数完全相同：<span class="tex-math">\beta = 60</span>，<span class="tex-math">r_b = 100\,\Omega</span>，<span class="tex-math">r_c' = \infty</span>。电流源交流内阻为 <span class="tex-math">r_o</span>，<span class="tex-math">R = 1\,\mathrm{K}\Omega</span>，<span class="tex-math">R_c = 5\,\mathrm{K}\Omega</span>。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>若该电流源的交流内阻 <span class="tex-math">r_o = 20\,\mathrm{K}\Omega</span>，请分别计算该电路的差模增益和共模增益；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>若为理想电流源（<span class="tex-math">r_o = \infty</span>），试求当 <span class="tex-math">V_1 = 15\,\mathrm{mV}</span>，<span class="tex-math">V_2 = -5\,\mathrm{mV}</span> 时电路的输出电压 <span class="tex-math">V_o</span>。</p>
</dd>
</dl>
<div class="center">
</div>
<p><strong>【解答】</strong> 1）<span class="tex-math">h_{ie} = r_b + (\beta + 1)\dfrac{26\,\mathrm{mV}}{2\,\mathrm{mA}} = 898\,\Omega</span> <span class="tex-math tex-display">\begin{align*}
  \text{差模增益}\ A_d &amp;= V_o / V_d = \frac{\beta R_C}{h_{ie} + R} = \frac{60 \times 5}{0.898 + 1} \approx 158 \\
  \text{共模增益}\ A_c &amp;= \frac{-\beta R_C}{h_{ie} + R + 2(\beta + 1) r_o} = \frac{60 \times 5}{0.898 + 1 + 2 \times 61 \times 20} \approx -0.125 \quad\text{（原文如此）}
\end{align*}</span></p>
<p>2）T2 集电极的静态电压为 <span class="tex-math">V_{CQ} = 12 - R_c \times (I_Q / 2) = 2\,\mathrm{V}</span>。</p>
<p>因为 <span class="tex-math">r_o = \infty</span>，所以共模增益 <span class="tex-math">A_c = 0</span>， <span class="tex-math tex-display">V_o = V_{CQ} + A_d V_d = 2 + 158 \times (15 - (-5)) \times 10^{-3} / 2 = 3.59\,\mathrm{V}</span></p>
</div>

## 六、（12 分）

<div class="exam-body" v-pre>
<p>图示电路中，A1 和 A2 均为理想运算放大器。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>请推导该电路输出电压 <span class="tex-math">V_o</span> 与输入电压 <span class="tex-math">V_1</span> 和 <span class="tex-math">V_2</span> 之间的关系；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>试分析该电路的共模抑制比，并指出使共模抑制比无穷大的条件。</p>
</dd>
</dl>
<div class="center">
</div>
<p><strong>【解答】</strong> 1） <span class="tex-math tex-display">V_o = \frac{R_6 R_4}{R_5}\left(\frac{1}{R_3} V_2 - \frac{R_2}{R_1 + R_2}\frac{R_3 + R_4}{R_3 R_4} V_1\right)</span> （原卷手写推导：<span class="tex-math">V_- = \dfrac{R_2}{R_1+R_2} V_1</span>，<span class="tex-math">V_{o2} = -\dfrac{R_5}{R_6} V_o</span>，<span class="tex-math">V_+ = \dfrac{R_4 V_2}{R_3+R_4} + \dfrac{R_3}{R_3+R_4}\left(-\dfrac{R_5}{R_6}\right) V_o</span>；由 <span class="tex-math">V_- = V_+</span> 得 <span class="tex-math">\dfrac{R_2}{R_1+R_2} V_1 = \dfrac{R_4}{R_3+R_4} V_2 - \dfrac{R_5}{R_6}\dfrac{R_3}{R_3+R_4} V_o</span>。另对 <span class="tex-math">\mathrm{A_1}</span> 判断反馈极性：<span class="tex-math">V_1 \uparrow \to (V_+ - V_-) \downarrow \to V_o \downarrow \to V_{o2} \uparrow \to V_+ \uparrow</span>。）</p>
<p>2）要使电路 CMRR 无穷大，须： <span class="tex-math tex-display">\frac{1}{R_3} = \frac{R_2}{R_1 + R_2}\frac{R_3 + R_4}{R_3 R_4}</span> 可推出： <span class="tex-math tex-display">\frac{R_2}{R_1} = \frac{R_4}{R_3}</span></p>
</div>

## 七、（16 分）

<div class="exam-body" v-pre>
<p>一个三级负反馈放大电路的基本放大电路，其电压放大倍数表达式为 <span class="tex-math tex-display">A_v(f) = \frac{10^4}{\left(1 + \mathrm{j}\dfrac{f}{2 \times 10^6}\right)^3}</span></p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>试画出 <span class="tex-math">A_v(f)</span> 的幅频波特图与相频波特图；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>求电路闭环时能稳定工作的最大反馈系数 <span class="tex-math">F_{\max}</span> 值；</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>若将其中一个转折频率移到 <span class="tex-math">f_1 = 100\,\mathrm{kHz}</span>，若 <span class="tex-math">F_v</span> 仍为前面算出的最大反馈系数 <span class="tex-math">F_{\max}</span>，试求此时增益裕量为多少？</p>
</dd>
</dl>
<p><strong>【解答】</strong> 1）幅频波特图与相频波特图（原卷手绘）：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-fall-final-b-with-answers-fig-06.svg" alt="图 6" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-fall-final-b-with-answers-fig-07.svg" alt="图 7" loading="lazy" /></span></div>
</div>
<p>2）<span class="tex-math">F_{\max} = 10^{-3}</span>；</p>
<p>（原卷手写演算： <span class="tex-math tex-display">\begin{gather*}
-3\times 45^\circ \lg\frac{f_p}{2\times 10^5} = -180^\circ \ \to\ \frac{f_p}{2\times 10^5} = 10^{4/3}; \\
20\lg|A(f_p)| = 80 - \text{\textcolor{#c00}{[原卷字迹不清]}}\lg\frac{f_p}{2\times 10^6} = 80 - \text{\textcolor{#c00}{[原卷字迹不清]}}\lg\frac{2\times 10^5 \times 10^{4/3}}{2\times 10^6}
\end{gather*}</span> 手写演算至此为止。）</p>
<p>3）此时新的相频波特图易得到相位交界频率 <span class="tex-math">f_p = 2 \times 10^6</span>， <span class="tex-math tex-display">A_v(f_p) = 80 - 20\lg\left(\frac{f_p}{10^5}\right) = 80 - 26 = 54\,(\mathrm{dB})</span> 则增益裕量 <span class="tex-math">= 0\,\mathrm{dB} - (54 + 20\lg(F_{\max})) = 6\,(\mathrm{dB})</span>。</p>
<p>若考虑到 <span class="tex-math">f_p = 2 \times 10^6</span> 处的 <span class="tex-math">6\,\mathrm{dB}</span> 波特图误差，则 <span class="tex-math">A_v(f_p) = 54 - 6 = 48\,(\mathrm{dB})</span>，此时增益裕量 <span class="tex-math">= 12\,(\mathrm{dB})</span>。（以上两个答案都算正确）</p>
</div>
