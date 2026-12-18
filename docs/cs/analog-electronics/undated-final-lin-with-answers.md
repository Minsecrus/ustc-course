---
title: "线性电子线路期末试卷（年份不详）及参考解答"
---

# 线性电子线路期末试卷（年份不详）及参考解答

<div class="exam-links">

阅读：[试题](/cs/analog-electronics/undated-final-lin) / [答案](/cs/analog-electronics/undated-final-lin-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/pdf/undated-final-lin-with-answers.pdf) · [⬇️ 下载 PDF（106 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/analog-electronics/pdf/undated-final-lin-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/latex/undated-final-lin/undated-final-lin.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/raw/undated-final-lin.pdf)

</div>

## 一、填空（每小题 3 分，共 21 分）

<div class="exam-body" v-pre>
<p>（答案全部写在答题纸上）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>某放大器的电压增益函数为 <span class="tex-math">A_V(S) = \dfrac{10^{15} S(S+15)}{(S+150)(S+200)(S+10^6)^2}</span>，该放大器的中频增益 <span class="tex-math">A_V</span> 为<span class="blank"></span>，低频截止频率 <span class="tex-math">\omega_l</span> 为<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">1000</span> 或 <span class="tex-math">60\,\mathrm{dB}</span>；<span class="tex-math">250\,\mathrm{rad/s}</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>室温下，实际二极管加正向偏置电压 <span class="tex-math">0.65\,\mathrm{V}</span> 时，流过二极管的直流电流为 <span class="tex-math">1\,\mathrm{mA}</span>，若正向偏置电压增加到 <span class="tex-math">0.71\,\mathrm{V}</span> 时，此时流过二极管的直流电流为<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">10\,\mathrm{mA}</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>在三极管共发放大器中，如果输出电流 <span class="tex-math">I_C</span> 波形只有正半周产生了失真，则该管的直流工作点偏向了<span class="blank"></span>区，而 <span class="tex-math">I_C</span> 波形只有负半周失真则工作点偏向了<span class="blank"></span>区。</p>
<p><strong>【解答】</strong> 饱和；截止。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>在三极管放大器中，测得三个电极的对地电压分别为 <span class="tex-math">-2\,\mathrm{V}</span>、<span class="tex-math">-2.6\,\mathrm{V}</span> 和 <span class="tex-math">-5\,\mathrm{V}</span>，则该三极管电压为 <span class="tex-math">-5\,\mathrm{V}</span> 的电极为<span class="blank"></span>极，该管为<span class="blank"></span>管（PNP 或 NPN）。</p>
<p><strong>【解答】</strong> 集电；PNP。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>增强型 MOSFET 的开启电压 <span class="tex-math">V_T</span> 为 <span class="tex-math">2\,\mathrm{V}</span>，耗尽型 MOSFET 的夹断电压 <span class="tex-math">V_{PG}</span> 也为 <span class="tex-math">2\,\mathrm{V}</span>，两种管子均工作在饱和电流区，增强型 MOSFET 管 <span class="tex-math">V_{GS}</span> 的取值范围为<span class="blank"></span>，耗尽型为<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">V_{GS} &gt; 2\,\mathrm{V}</span>；<span class="tex-math">V_{GS} &gt; -2\,\mathrm{V}</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设计电流源电路时，除了考虑合适的输出电流大小外，还需要考虑的主要设计指标有<br />
<span class="blank"></span>（至少回答 2 个指标）。</p>
<p><strong>【解答】</strong> 输出电流的稳定性、提升等效输出交流阻抗。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>电压并联负反馈放大器中，闭环增益 <span class="tex-math">A_{rf}</span> 为 <span class="tex-math">20\,k\Omega</span>，反馈系数 <span class="tex-math">F_g</span> 为电阻网络，当放大器开环增益 <span class="tex-math">A_r</span> 变为原来的 2 倍时，<span class="tex-math">A_{rf}</span> 增大到 <span class="tex-math">22\,k\Omega</span>，则反馈系数 <span class="tex-math">F_g</span> 的值为<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">0.041\,\mathrm{mS}</span>。</p>
</dd>
</dl>
</div>

## 二、（10 分）

<div class="exam-body" v-pre>
<p>电路如图 1 所示，已知 <span class="tex-math">D_1</span> 和 <span class="tex-math">D_2</span> 为理想二极管，画出 <span class="tex-math">0 \le V_i \le 10\,\mathrm{V}</span> 时，<span class="tex-math">V_o</span> 关于 <span class="tex-math">V_i</span> 的电压传输特性曲线。</p>
<p>（原文件未附图 1）</p>
<p><strong>【解答】</strong> 四个点（<span class="tex-math">0\,\mathrm{V}</span>，<span class="tex-math">6\,\mathrm{V}</span>）2 分，（<span class="tex-math">4\,\mathrm{V}</span>，<span class="tex-math">6\,\mathrm{V}</span>）3 分，（<span class="tex-math">8\,\mathrm{V}</span>，<span class="tex-math">8\,\mathrm{V}</span>）3 分，（<span class="tex-math">10\,\mathrm{V}</span>，<span class="tex-math">8\,\mathrm{V}</span>）2 分。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-lin-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</div>

## 三、（14 分）

<div class="exam-body" v-pre>
<p>结型场效应管构成的放大电路如图 2 所示，所有电容均可认为交流短路。已知管子参数：<span class="tex-math">I_{DSS} = 5\,mA</span>，<span class="tex-math">V_{P0} = 2.5\,V</span>，<span class="tex-math">r_{ds} = \infty</span>。电路中 <span class="tex-math">R_D = R_L = 8.2\,k\Omega</span>，<span class="tex-math">R_1 = 0.1\,k\Omega</span>，<span class="tex-math">R_2 = 0.9\,k\Omega</span>。</p>
<p>（原文件未附图 2）</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>求静态时的电压 <span class="tex-math">V_{DS}</span> 和该直流工作点处的跨导 <span class="tex-math">g_m</span>；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>求交流电压增益 <span class="tex-math">A_V</span>、输入阻抗 <span class="tex-math">R_i</span> 和输出阻抗 <span class="tex-math">R_o</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{cases}
I_D = I_{DSS}\left(1 + \dfrac{V_{GS}}{V_{P0}}\right)^2 \\[2mm]
V_{GS} = V_G - V_S = -V_S = -I_D(R_1 + R_2)
\end{cases}</span> 可解得，<span class="tex-math">V_{GS} = -1.25\,V</span> 或 <span class="tex-math">-5\,V</span>。根据 JFET 转移特性，<span class="tex-math">V_{GS} &gt; -V_{P0} = -2.5\,V</span>，因此，取 <span class="tex-math">V_{GS} = -1.25\,V</span>，<span class="tex-math">I_D = 1.25\,mA</span> <span class="tex-math tex-display">V_{DS} = V_D - V_S = 18 - 8.2 I_D + V_{GS} = 6.5\,V \qquad \text{（4 分）}</span> <span class="tex-math tex-display">g_m = \frac{2}{V_{P0}}\sqrt{I_{DSS} I_D} = 2\,mS \qquad \text{（2 分）}</span> （2） <span class="tex-math tex-display">A_V = \frac{-g_m (R_D /\!/ R_L)}{1 + g_m R_1} = -6.83 \qquad \text{（4 分）}</span> <span class="tex-math tex-display">R_i = 2\,M\Omega, \quad R_o = R_D = 8.2\,k\Omega \qquad \text{（4 分）}</span></p>
</div>

## 四、（12 分）

<div class="exam-body" v-pre>
<p>差分放大电路如图 3 所示，晶体管的参数相同为 <span class="tex-math">V_{BE} = 0.7\,V</span>，<span class="tex-math">\beta = 50</span>，<span class="tex-math">r_b = 115\,\Omega</span>。</p>
<p>（原文件未附图 3）</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>若 <span class="tex-math">V_i = 0\,V</span>，求输出电压 <span class="tex-math">V_o</span>；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>若 <span class="tex-math">V_i = -20\,mV</span>，求输出电压 <span class="tex-math">V_o</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="tex-math">I_{E1} = I_{E2} = 1.5\,(mA)</span>，<span class="tex-math">V_o = 3.75\,(V)</span> （4 分）</p>
<p><span class="tex-math">h_{ie} = r_b + (1+\beta) r_e = 115 + 51 \times \dfrac{26}{1.5} = 1\,k\Omega</span>，</p>
<p><span class="tex-math">A_d = \dfrac{-50 \times 1.5}{1} = -75</span>， （3 分）</p>
<p><span class="tex-math">A_c = 0</span> （2 分）</p>
<p><span class="tex-math">V_o = 3.75 + (0.01) * (-75) = 3\,(V)</span> （3 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-lin-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
</div>

## 五、（12 分）

<div class="exam-body" v-pre>
<p>晶体三极管组成的电路如图 4 所示，所有三极管均工作于线性区。</p>
<p>（原文件未附图 4）</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>若 <span class="tex-math">R_f</span> 构成的反馈是负反馈，判断开关 K 是连接 <span class="tex-math">\mathrm{K_1}</span> 点还是连接 <span class="tex-math">\mathrm{K_2}</span>，并用瞬时极性法简要说明。</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>满足负反馈条件开关 K 和 <span class="tex-math">\mathrm{K_1}</span> 或 <span class="tex-math">\mathrm{K_2}</span> 连接后，判断由 <span class="tex-math">R_f</span> 和其他电阻构成的反馈是四种反馈类型中的哪一种？若该反馈满足深度负反馈条件，求出电路的电压增益。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>K 接 <span class="tex-math">\mathbf{K_2}</span></strong></p>
<p>接 K2 满足负反馈，2 分，</p>
<p>瞬时极性法，2 分</p>
<p>为电压采样电压相加型，或电压串联负反馈，满足基本反馈方程式的函数为 <span class="tex-math">A_v</span>、<span class="tex-math">F_v</span>。（2 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-lin-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
<p><span class="tex-math">F_v = \dfrac{R_6}{R_f + R_6}</span>，3 分</p>
<p><span class="tex-math">A_{vf} = 1 + \dfrac{R_f}{R_6}</span>。（3 分）</p>
</div>

## 六、（16 分）

<div class="exam-body" v-pre>
<p>理想运放组成的电路如图 5 所示，运放工作于线性区，已知 <span class="tex-math">D_1</span> 和 <span class="tex-math">D_2</span> 为理想二极管，试分别推导出图 5（a）和图 5（b）中 <span class="tex-math">V_o</span> 和 <span class="tex-math">V_i</span> 的关系式。</p>
<p>（原文件未附图 5）</p>
<p><strong>【解答】</strong> （1）（8 分）</p>
<p><span class="tex-math">V_- = V_+ = 0</span>，<span class="tex-math">I_- = I_+ = 0</span>， <span class="tex-math tex-display">V_{o1} = \left(1 + \frac{R_2}{R_1}\right) V_{i1}</span> <span class="tex-math tex-display">V_o = \left(1 + \frac{R_4}{R_3}\right) V_{i2} - \frac{R_4}{R_3}\left(1 + \frac{R_2}{R_1}\right) V_{i1}</span></p>
<p>（2）（8 分）</p>
<p><strong>当 Vi 为正时，D2 导通，D1 截止，</strong> <span class="tex-math tex-display">V_o = -V_i * (-2) - V_i = V_i</span></p>
<p><strong>当 Vi 为负时，D1 导通 D2 截止，A1 输出为 0</strong> <span class="tex-math tex-display">V_o = -V_i</span></p>
<p>所以 <span class="tex-math">V_o = |V_i|</span></p>
</div>

## 七、（15 分）

<div class="exam-body" v-pre>
<p>已知运放内部电路共有三个极点，转角频率分别为为（原文如此）<span class="tex-math">f_1 = 0.5\,\mathrm{MHz}</span>、<span class="tex-math">f_2 = 10\,\mathrm{MHz}</span> 和 <span class="tex-math">f_3 = 100\,\mathrm{MHz}</span>，其中 <span class="tex-math">f_1</span> 由运放内部 R、C 电路确定，<span class="tex-math">R = 30\,k\Omega</span>。有频率补偿端。运放的中频开环电压增益为 <span class="tex-math">80\,\mathrm{dB}</span>。</p>
<div class="minipage">
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>写出该运放的电压传递函数 <span class="tex-math">A_V(jf)</span> 的表达式；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>运放加纯阻反馈网络，求相位裕量为 <span class="tex-math">45^\circ</span> 时的反馈系数；</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>运放接成右图所示电路，该电路是否可以稳定工作？若要求电路仍有 <span class="tex-math">45^\circ</span> 的相位裕量，问此时补偿电容为多大？</p>
</dd>
</dl>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-lin-with-answers-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> （1） <span class="tex-math tex-display">A_V(jf) = \frac{10^4}{\left(1 + \dfrac{jf}{0.5 \times 10^6}\right)\left(1 + \dfrac{jf}{10^7}\right)\left(1 + \dfrac{jf}{10^8}\right)} \qquad \text{（2 分）}</span></p>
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
