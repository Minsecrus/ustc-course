---
title: "2014 年秋季学期线性电子线路（B）期末试卷（A 卷）参考解答"
---

# 2014 年秋季学期线性电子线路（B）期末试卷（A 卷）参考解答

<div class="exam-links">

阅读：[试题](/cs/analog-electronics/2014-fall-final-b) / **答案** / [试题+答案](/cs/analog-electronics/2014-fall-final-b-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/pdf/2014-fall-final-b-answers.pdf) · [⬇️ 下载 PDF（81 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/analog-electronics/pdf/2014-fall-final-b-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/latex/2014-fall-final-b/2014-fall-final-b.tex) · [🗂️ 原合集（第 3-8 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/raw/linear-electronics-collection-2014-2016.pdf)

</div>

## 一、选择填空（每空 2 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>增加。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">V_C &lt; V_B &lt; V_E</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>输出电阻很小。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>增加；减小。</p>
<p>（原卷手写批注：<span class="tex-math">\mathrm{CE}</span>：<span class="tex-math">-\dfrac{\beta R_L'}{h_{ie}}</span>；<span class="tex-math">C_i \uparrow \to f_H \downarrow</span>。）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">V_{GS} &lt; -1\,\mathrm{V}</span> 且 <span class="tex-math">V_{DS} &lt; V_{GS} + 1\,\mathrm{V}</span>。</p>
<p>（原卷手写批注：<span class="tex-math">V_{GD} &gt; -1\,\mathrm{V}</span>，即 <span class="tex-math">V_{GS} - V_{DS} &gt; -1\,\mathrm{V}</span>。）</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><span class="tex-math">156\,\mathrm{Hz}</span>。</p>
<p>（原卷手写批注：<span class="tex-math">S_n = \sqrt{2^n - 1}</span>，<span class="tex-math">100 \times \sqrt{2^2 - 1} = 156\,\mathrm{Hz}</span>。）</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p><span class="tex-math">967</span>；<span class="tex-math">29</span>。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>抑制零点漂移（温度漂移）。</p>
</dd>
</dl>
</div>

## 二、（12 分）

<div class="exam-body" v-pre>
<p>1）发射级正偏且 <span class="tex-math">V_{CEQ} &gt; V_{CES}</span>，故处于放大状态。 <span class="tex-math tex-display">\begin{align*}
  V_{BQ} &amp;= 0 - 100 \times \left(\frac{I_{CQ}}{\beta}\right) = -0.25\,\mathrm{V} \\
  V_{EQ} &amp;= V_{BQ} - V_{BE(\mathrm{on})} = -0.95\,\mathrm{V} \\
  V_{CQ} &amp;= V_{CEQ} + V_{EQ} = 2.05\,\mathrm{V} \\
  R_C &amp;= (5 - V_{CQ}) / I_{CQ} = 11.8\,\mathrm{k}\Omega \\
  R_E &amp;= (V_{EQ} - (-5\,\mathrm{V})) / I_{CQ} - 0.2 = 16\,\mathrm{k}\Omega
\end{align*}</span></p>
<p>2）<span class="tex-math">h_{ie} = r_b + (\beta + 1)\, 26\,\mathrm{mV}/I_{CQ} = 10.5\,\mathrm{k}\Omega</span>， <span class="tex-math tex-display">A_V = -\frac{\beta R_C}{h_{ie} + (\beta + 1) R_e} \approx -38.4</span> 中频交流等效电路（原卷手绘）：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-fall-final-b-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</div>

## 三、（12 分）

<div class="exam-body" v-pre>
<p>1）反馈支路是 <span class="tex-math">R_2</span> 和 <span class="tex-math">R_{b2}</span>，输出端电压采样，输入端为串联反馈。</p>
<p>2） <span class="tex-math tex-display">\begin{align*}
  F_V &amp;= \frac{R_{b2}}{R_{b2} + R_2} \\
  A_{Vf} &amp;= \frac{V_o}{V_i} = \frac{1}{F_V} = \frac{R_{b2} + R_2}{R_{b2}}
\end{align*}</span></p>
</div>

## 四、（14 分）

<div class="exam-body" v-pre>
<p>（1）交流小信号等效电路（原卷手绘）：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-fall-final-b-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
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
<p>1）<span class="tex-math">h_{ie} = r_b + (\beta + 1)\dfrac{26\,\mathrm{mV}}{2\,\mathrm{mA}} = 898\,\Omega</span> <span class="tex-math tex-display">\begin{align*}
  \text{差模增益}\ A_d &amp;= V_o / V_d = \frac{\beta R_C}{h_{ie} + R} = \frac{60 \times 5}{0.898 + 1} \approx 158 \\
  \text{共模增益}\ A_c &amp;= \frac{-\beta R_C}{h_{ie} + R + 2(\beta + 1) r_o} = \frac{60 \times 5}{0.898 + 1 + 2 \times 61 \times 20} \approx -0.125 \quad\text{（原文如此）}
\end{align*}</span></p>
<p>2）T2 集电极的静态电压为 <span class="tex-math">V_{CQ} = 12 - R_c \times (I_Q / 2) = 2\,\mathrm{V}</span>。</p>
<p>因为 <span class="tex-math">r_o = \infty</span>，所以共模增益 <span class="tex-math">A_c = 0</span>， <span class="tex-math tex-display">V_o = V_{CQ} + A_d V_d = 2 + 158 \times (15 - (-5)) \times 10^{-3} / 2 = 3.59\,\mathrm{V}</span></p>
</div>

## 六、（12 分）

<div class="exam-body" v-pre>
<p>1） <span class="tex-math tex-display">V_o = \frac{R_6 R_4}{R_5}\left(\frac{1}{R_3} V_2 - \frac{R_2}{R_1 + R_2}\frac{R_3 + R_4}{R_3 R_4} V_1\right)</span> （原卷手写推导：<span class="tex-math">V_- = \dfrac{R_2}{R_1+R_2} V_1</span>，<span class="tex-math">V_{o2} = -\dfrac{R_5}{R_6} V_o</span>，<span class="tex-math">V_+ = \dfrac{R_4 V_2}{R_3+R_4} + \dfrac{R_3}{R_3+R_4}\left(-\dfrac{R_5}{R_6}\right) V_o</span>；由 <span class="tex-math">V_- = V_+</span> 得 <span class="tex-math">\dfrac{R_2}{R_1+R_2} V_1 = \dfrac{R_4}{R_3+R_4} V_2 - \dfrac{R_5}{R_6}\dfrac{R_3}{R_3+R_4} V_o</span>。另对 <span class="tex-math">\mathrm{A_1}</span> 判断反馈极性：<span class="tex-math">V_1 \uparrow \to (V_+ - V_-) \downarrow \to V_o \downarrow \to V_{o2} \uparrow \to V_+ \uparrow</span>。）</p>
<p>2）要使电路 CMRR 无穷大，须： <span class="tex-math tex-display">\frac{1}{R_3} = \frac{R_2}{R_1 + R_2}\frac{R_3 + R_4}{R_3 R_4}</span> 可推出： <span class="tex-math tex-display">\frac{R_2}{R_1} = \frac{R_4}{R_3}</span></p>
</div>

## 七、（16 分）

<div class="exam-body" v-pre>
<p>1）幅频波特图与相频波特图（原卷手绘）：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-fall-final-b-answers-fig-03.svg" alt="图 3" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-fall-final-b-answers-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
<p>2）<span class="tex-math">F_{\max} = 10^{-3}</span>；</p>
<p>（原卷手写演算： <span class="tex-math tex-display">\begin{gather*}
-3\times 45^\circ \lg\frac{f_p}{2\times 10^5} = -180^\circ \ \to\ \frac{f_p}{2\times 10^5} = 10^{4/3}; \\
20\lg|A(f_p)| = 80 - \text{\textcolor{#c00}{[原卷字迹不清]}}\lg\frac{f_p}{2\times 10^6} = 80 - \text{\textcolor{#c00}{[原卷字迹不清]}}\lg\frac{2\times 10^5 \times 10^{4/3}}{2\times 10^6}
\end{gather*}</span> 手写演算至此为止。）</p>
<p>3）此时新的相频波特图易得到相位交界频率 <span class="tex-math">f_p = 2 \times 10^6</span>， <span class="tex-math tex-display">A_v(f_p) = 80 - 20\lg\left(\frac{f_p}{10^5}\right) = 80 - 26 = 54\,(\mathrm{dB})</span> 则增益裕量 <span class="tex-math">= 0\,\mathrm{dB} - (54 + 20\lg(F_{\max})) = 6\,(\mathrm{dB})</span>。</p>
<p>若考虑到 <span class="tex-math">f_p = 2 \times 10^6</span> 处的 <span class="tex-math">6\,\mathrm{dB}</span> 波特图误差，则 <span class="tex-math">A_v(f_p) = 54 - 6 = 48\,(\mathrm{dB})</span>，此时增益裕量 <span class="tex-math">= 12\,(\mathrm{dB})</span>。（以上两个答案都算正确）</p>
</div>
