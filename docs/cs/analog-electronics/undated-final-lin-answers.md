---
title: "线性电子线路期末试卷（年份不详）参考解答"
---

# 线性电子线路期末试卷（年份不详）参考解答

<div class="exam-links">

阅读：[试题](/cs/analog-electronics/undated-final-lin) / **答案** / [试题+答案](/cs/analog-electronics/undated-final-lin-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/pdf/undated-final-lin-answers.pdf) · [⬇️ 下载 PDF（70 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/analog-electronics/pdf/undated-final-lin-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/latex/undated-final-lin/undated-final-lin.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/raw/undated-final-lin.pdf)

</div>

## 一、填空（每小题 3 分，共 21 分）

<div class="exam-body" v-pre>
<p>（答案全部写在答题纸上）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">1000</span> 或 <span class="tex-math">60\,\mathrm{dB}</span>；<span class="tex-math">250\,\mathrm{rad/s}</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">10\,\mathrm{mA}</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>饱和；截止。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>集电；PNP。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">V_{GS} &gt; 2\,\mathrm{V}</span>；<span class="tex-math">V_{GS} &gt; -2\,\mathrm{V}</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>输出电流的稳定性、提升等效输出交流阻抗。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p><span class="tex-math">0.041\,\mathrm{mS}</span>。</p>
</dd>
</dl>
</div>

## 二、（10 分）

<div class="exam-body" v-pre>
<p>四个点（<span class="tex-math">0\,\mathrm{V}</span>，<span class="tex-math">6\,\mathrm{V}</span>）2 分，（<span class="tex-math">4\,\mathrm{V}</span>，<span class="tex-math">6\,\mathrm{V}</span>）3 分，（<span class="tex-math">8\,\mathrm{V}</span>，<span class="tex-math">8\,\mathrm{V}</span>）3 分，（<span class="tex-math">10\,\mathrm{V}</span>，<span class="tex-math">8\,\mathrm{V}</span>）2 分。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-lin-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</div>

## 三、（14 分）

<div class="exam-body" v-pre>
<p><span class="tex-math tex-display">\begin{cases}
I_D = I_{DSS}\left(1 + \dfrac{V_{GS}}{V_{P0}}\right)^2 \\[2mm]
V_{GS} = V_G - V_S = -V_S = -I_D(R_1 + R_2)
\end{cases}</span> 可解得，<span class="tex-math">V_{GS} = -1.25\,V</span> 或 <span class="tex-math">-5\,V</span>。根据 JFET 转移特性，<span class="tex-math">V_{GS} &gt; -V_{P0} = -2.5\,V</span>，因此，取 <span class="tex-math">V_{GS} = -1.25\,V</span>，<span class="tex-math">I_D = 1.25\,mA</span> <span class="tex-math tex-display">V_{DS} = V_D - V_S = 18 - 8.2 I_D + V_{GS} = 6.5\,V \qquad \text{（4 分）}</span> <span class="tex-math tex-display">g_m = \frac{2}{V_{P0}}\sqrt{I_{DSS} I_D} = 2\,mS \qquad \text{（2 分）}</span> （2） <span class="tex-math tex-display">A_V = \frac{-g_m (R_D /\!/ R_L)}{1 + g_m R_1} = -6.83 \qquad \text{（4 分）}</span> <span class="tex-math tex-display">R_i = 2\,M\Omega, \quad R_o = R_D = 8.2\,k\Omega \qquad \text{（4 分）}</span></p>
</div>

## 四、（12 分）

<div class="exam-body" v-pre>
<p><span class="tex-math">I_{E1} = I_{E2} = 1.5\,(mA)</span>，<span class="tex-math">V_o = 3.75\,(V)</span> （4 分）</p>
<p><span class="tex-math">h_{ie} = r_b + (1+\beta) r_e = 115 + 51 \times \dfrac{26}{1.5} = 1\,k\Omega</span>，</p>
<p><span class="tex-math">A_d = \dfrac{-50 \times 1.5}{1} = -75</span>， （3 分）</p>
<p><span class="tex-math">A_c = 0</span> （2 分）</p>
<p><span class="tex-math">V_o = 3.75 + (0.01) * (-75) = 3\,(V)</span> （3 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-lin-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
</div>

## 五、（12 分）

<div class="exam-body" v-pre>
<p><strong>K 接 <span class="tex-math">\mathbf{K_2}</span></strong></p>
<p>接 K2 满足负反馈，2 分，</p>
<p>瞬时极性法，2 分</p>
<p>为电压采样电压相加型，或电压串联负反馈，满足基本反馈方程式的函数为 <span class="tex-math">A_v</span>、<span class="tex-math">F_v</span>。（2 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-lin-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
<p><span class="tex-math">F_v = \dfrac{R_6}{R_f + R_6}</span>，3 分</p>
<p><span class="tex-math">A_{vf} = 1 + \dfrac{R_f}{R_6}</span>。（3 分）</p>
</div>

## 六、（16 分）

<div class="exam-body" v-pre>
<p>（1）（8 分）</p>
<p><span class="tex-math">V_- = V_+ = 0</span>，<span class="tex-math">I_- = I_+ = 0</span>， <span class="tex-math tex-display">V_{o1} = \left(1 + \frac{R_2}{R_1}\right) V_{i1}</span> <span class="tex-math tex-display">V_o = \left(1 + \frac{R_4}{R_3}\right) V_{i2} - \frac{R_4}{R_3}\left(1 + \frac{R_2}{R_1}\right) V_{i1}</span></p>
<p>（2）（8 分）</p>
<p><strong>当 Vi 为正时，D2 导通，D1 截止，</strong> <span class="tex-math tex-display">V_o = -V_i * (-2) - V_i = V_i</span></p>
<p><strong>当 Vi 为负时，D1 导通 D2 截止，A1 输出为 0</strong> <span class="tex-math tex-display">V_o = -V_i</span></p>
<p>所以 <span class="tex-math">V_o = |V_i|</span></p>
</div>

## 七、（15 分）

<div class="exam-body" v-pre>
<p>（1） <span class="tex-math tex-display">A_V(jf) = \frac{10^4}{\left(1 + \dfrac{jf}{0.5 \times 10^6}\right)\left(1 + \dfrac{jf}{10^7}\right)\left(1 + \dfrac{jf}{10^8}\right)} \qquad \text{（2 分）}</span></p>
<p>（2）若相位裕量为 <span class="tex-math">45^\circ</span>，则附加相移为 <span class="tex-math">135^\circ</span>。</p>
<p><span class="tex-math">f_g = 10\,\mathrm{MHz}</span>，（2 分）</p>
<p><span class="tex-math">A_V(jf_g) = 80 - 20\lg\dfrac{10}{0.5} - 3 = 51\,(\mathrm{dB})</span> 或 <span class="tex-math">54\,\mathrm{dB}</span></p>
<p><span class="tex-math">F_0 = 0.00282</span> 或 <span class="tex-math">0.002</span> （3 分）</p>
<p>（3）此为电压串联型负反馈，满足基本反馈方程式的函数为 <span class="tex-math">A_V</span> 和 <span class="tex-math">F_V</span>，</p>
<p><span class="tex-math">F_V = \dfrac{R_1}{R_1 + R_f} = \dfrac{10}{10 + 90} = 0.1</span>，</p>
<p>令 <span class="tex-math">A_V(jf_{g2}) F_V = 1</span> 得 <span class="tex-math">f_{g2} = 22.36\,\mathrm{MHz}</span>，（2 分） <span class="tex-math tex-display">\phi_{AF}(jf_{g2}) = -90 - 45\lg\frac{22.36}{1} - 45\lg\frac{22.36}{10} = -90 - 60.7 - 15.7 = -166.4 &gt; -180 \text{ 电路稳定}</span> （2 分）</p>
<p>若相位裕量仍为 <span class="tex-math">45^\circ</span> 则 <span class="tex-math">f_g = 10\,\mathrm{MHz}</span>，设加补偿后第一个极点变为 <span class="tex-math">f_1'</span>，</p>
<p>令 <span class="tex-math">A_V(jw_g) = 80 - 20\lg\dfrac{10}{f_1'} - 3 = 20</span> 或 <span class="tex-math">17</span> 得 <span class="tex-math">f_1' = 0.01\,\mathrm{MHz}</span> 或 <span class="tex-math">0.014\,\mathrm{MHz}</span>，（2 分）</p>
<p>由 <span class="tex-math">f_1' = \dfrac{1}{2\pi R (C_1 + C_p)} = 0.01 \times 10^6</span> 或 <span class="tex-math">0.014 \times 10^6</span> 和 <span class="tex-math">f_1 = \dfrac{1}{2\pi R C_1} = 0.5 \times 10^6\,\mathrm{Hz}</span> 得 <span class="tex-math">C_p = 520\,pF</span> 或 <span class="tex-math">368\,pF</span>。（2 分）</p>
</div>
