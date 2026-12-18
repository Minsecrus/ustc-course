---
title: "2014 年秋季学期线性电子线路（B）期末试卷（A 卷）参考解答"
---

# 2014 年秋季学期线性电子线路（B）期末试卷（A 卷）参考解答

<div class="exam-links">

阅读：[试题](/cs/analog-electronics/2014-fall-final-b) / **答案** / [试题+答案](/cs/analog-electronics/2014-fall-final-b-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/pdf/2014-fall-final-b-answers.pdf) · [⬇️ 下载 PDF（81 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/analog-electronics/pdf/2014-fall-final-b-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/latex/2014-fall-final-b/2014-fall-final-b.tex) · [🗂️ 原合集（第 3-8 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/raw/linear-electronics-collection-2014-2016.pdf)

</div>

## 一、选择填空（每空 2 分，共 20 分）

1. 增加。

2. $V_C < V_B < V_E$。

3. 输出电阻很小。

4. 增加；减小。

   （原卷手写批注：$\mathrm{CE}$：$-\dfrac{\beta R_L'}{h_{ie} }$；$C_i \uparrow \to f_H \downarrow$。）

5. $V_{GS} < -1\,\mathrm{V}$ 且 $V_{DS} < V_{GS} + 1\,\mathrm{V}$。

   （原卷手写批注：$V_{GD} > -1\,\mathrm{V}$，即 $V_{GS} - V_{DS} > -1\,\mathrm{V}$。）

6. $156\,\mathrm{Hz}$。

   （原卷手写批注：$S_n = \sqrt{2^n - 1}$，$100 \times \sqrt{2^2 - 1} = 156\,\mathrm{Hz}$。）

7. $967$；$29$。

8. 抑制零点漂移（温度漂移）。

## 二、（12 分）

1）发射级正偏且 $V_{CEQ} > V_{CES}$，故处于放大状态。

$$
\begin{aligned}
V_{BQ} &= 0 - 100 \times \left(\frac{I_{CQ} }{\beta}\right) = -0.25\,\mathrm{V} \\
  V_{EQ} &= V_{BQ} - V_{BE(\mathrm{on})} = -0.95\,\mathrm{V} \\
  V_{CQ} &= V_{CEQ} + V_{EQ} = 2.05\,\mathrm{V} \\
  R_C &= (5 - V_{CQ}) / I_{CQ} = 11.8\,\mathrm{k}\Omega \\
  R_E &= (V_{EQ} - (-5\,\mathrm{V})) / I_{CQ} - 0.2 = 16\,\mathrm{k}\Omega
\end{aligned}
$$

2）$h_{ie} = r_b + (\beta + 1)\, 26\,\mathrm{mV}/I_{CQ} = 10.5\,\mathrm{k}\Omega$，

$$
A_V = -\frac{\beta R_C}{h_{ie} + (\beta + 1) R_e} \approx -38.4
$$

中频交流等效电路（原卷手绘）：

<div class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-fall-final-b-answers-fig-01.svg" alt="图 1" /></div>

## 三、（12 分）

1）反馈支路是 $R_2$ 和 $R_{b2}$，输出端电压采样，输入端为串联反馈。

2）

$$
\begin{aligned}
F_V &= \frac{R_{b2} }{R_{b2} + R_2} \\
  A_{Vf} &= \frac{V_o}{V_i} = \frac{1}{F_V} = \frac{R_{b2} + R_2}{R_{b2} }
\end{aligned}
$$

## 四、（14 分）

（1）交流小信号等效电路（原卷手绘）：

<div class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-fall-final-b-answers-fig-02.svg" alt="图 2" /></div>

（2）

$$
\begin{aligned}
\text{输入电阻：}&\quad R_i = 1\,\mathrm{M}\Omega + 200\,\mathrm{k}\Omega /\!/ 300\,\mathrm{k}\Omega = 1.12\,\mathrm{M}\Omega \\
  \text{输出电阻：}&\quad R_o = 5\,\mathrm{k}\Omega \\
  \text{第一级电压增益：}&\quad A_{V1} = \frac{g_m (20\mathrm{k} /\!/ 60\mathrm{k} /\!/ 40\mathrm{k} /\!/ 1.2\mathrm{k})}{1 + g_m (20\mathrm{k} /\!/ 60\mathrm{k} /\!/ 40\mathrm{k} /\!/ 1.2\mathrm{k})} = 0.52 \\
  \text{第二级电压增益：}&\quad A_{V2} = -\frac{\beta (5\mathrm{k} /\!/ 20\mathrm{k})}{h_{ie} } = -333.3 \\
  \text{总电压增益：}&\quad A_V = A_{V1} A_{V2} = 0.52 \times (-333.3) = -173.3
\end{aligned}
$$

## 五、（14 分）

1）$h_{ie} = r_b + (\beta + 1)\dfrac{26\,\mathrm{mV} }{2\,\mathrm{mA} } = 898\,\Omega$

$$
\begin{aligned}
\text{差模增益}\ A_d &= V_o / V_d = \frac{\beta R_C}{h_{ie} + R} = \frac{60 \times 5}{0.898 + 1} \approx 158 \\
  \text{共模增益}\ A_c &= \frac{-\beta R_C}{h_{ie} + R + 2(\beta + 1) r_o} = \frac{60 \times 5}{0.898 + 1 + 2 \times 61 \times 20} \approx -0.125 \quad\text{（原文如此）}
\end{aligned}
$$

2）T2 集电极的静态电压为 $V_{CQ} = 12 - R_c \times (I_Q / 2) = 2\,\mathrm{V}$。

因为 $r_o = \infty$，所以共模增益 $A_c = 0$，

$$
V_o = V_{CQ} + A_d V_d = 2 + 158 \times (15 - (-5)) \times 10^{-3} / 2 = 3.59\,\mathrm{V}
$$

## 六、（12 分）

1）

$$
V_o = \frac{R_6 R_4}{R_5}\left(\frac{1}{R_3} V_2 - \frac{R_2}{R_1 + R_2}\frac{R_3 + R_4}{R_3 R_4} V_1\right)
$$

（原卷手写推导：$V_- = \dfrac{R_2}{R_1+R_2} V_1$，$V_{o2} = -\dfrac{R_5}{R_6} V_o$，$V_+ = \dfrac{R_4 V_2}{R_3+R_4} + \dfrac{R_3}{R_3+R_4}\left(-\dfrac{R_5}{R_6}\right) V_o$；由 $V_- = V_+$ 得 $\dfrac{R_2}{R_1+R_2} V_1 = \dfrac{R_4}{R_3+R_4} V_2 - \dfrac{R_5}{R_6}\dfrac{R_3}{R_3+R_4} V_o$。另对 $\mathrm{A_1}$ 判断反馈极性：$V_1 \uparrow \to (V_+ - V_-) \downarrow \to V_o \downarrow \to V_{o2} \uparrow \to V_+ \uparrow$。）

2）要使电路 CMRR 无穷大，须：

$$
\frac{1}{R_3} = \frac{R_2}{R_1 + R_2}\frac{R_3 + R_4}{R_3 R_4}
$$

可推出：

$$
\frac{R_2}{R_1} = \frac{R_4}{R_3}
$$

## 七、（16 分）

1）幅频波特图与相频波特图（原卷手绘）：

<div class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-fall-final-b-answers-fig-03.svg" alt="图 3" /></div>

<div class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-fall-final-b-answers-fig-04.svg" alt="图 4" /></div>

2）$F_{\max} = 10^{-3}$；

（原卷手写演算：

$$
\begin{gathered}
-3\times 45^\circ \lg\frac{f_p}{2\times 10^5} = -180^\circ \ \to\ \frac{f_p}{2\times 10^5} = 10^{4/3}; \\
20\lg|A(f_p)| = 80 - \text{\textcolor{red}{[原卷字迹不清]} }\lg\frac{f_p}{2\times 10^6} = 80 - \text{\textcolor{red}{[原卷字迹不清]} }\lg\frac{2\times 10^5 \times 10^{4/3} }{2\times 10^6}
\end{gathered}
$$

手写演算至此为止。）

3）此时新的相频波特图易得到相位交界频率 $f_p = 2 \times 10^6$，

$$
A_v(f_p) = 80 - 20\lg\left(\frac{f_p}{10^5}\right) = 80 - 26 = 54\,(\mathrm{dB})
$$

则增益裕量 $= 0\,\mathrm{dB} - (54 + 20\lg(F_{\max})) = 6\,(\mathrm{dB})$。

若考虑到 $f_p = 2 \times 10^6$ 处的 $6\,\mathrm{dB}$ 波特图误差，则 $A_v(f_p) = 54 - 6 = 48\,(\mathrm{dB})$，此时增益裕量 $= 12\,(\mathrm{dB})$。（以上两个答案都算正确）
