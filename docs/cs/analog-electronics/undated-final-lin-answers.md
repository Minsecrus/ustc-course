---
title: "线性电子线路期末试卷（年份不详）参考解答"
---

# 线性电子线路期末试卷（年份不详）参考解答

<div class="exam-links">

阅读：[试题](/cs/analog-electronics/undated-final-lin) / **答案** / [试题+答案](/cs/analog-electronics/undated-final-lin-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/pdf/undated-final-lin-answers.pdf) · [⬇️ 下载 PDF（70 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/analog-electronics/pdf/undated-final-lin-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/latex/undated-final-lin/undated-final-lin.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/raw/undated-final-lin.pdf)

</div>

## 一、填空（每小题 3 分，共 21 分）

（答案全部写在答题纸上）

1. $1000$ 或 $60\,\mathrm{dB}$；$250\,\mathrm{rad/s}$。

2. $10\,\mathrm{mA}$。

3. 饱和；截止。

4. 集电；PNP。

5. $V_{GS} > 2\,\mathrm{V}$；$V_{GS} > -2\,\mathrm{V}$。

6. 输出电流的稳定性、提升等效输出交流阻抗。

7. $0.041\,\mathrm{mS}$。

## 二、（10 分）

四个点（$0\,\mathrm{V}$，$6\,\mathrm{V}$）2 分，（$4\,\mathrm{V}$，$6\,\mathrm{V}$）3 分，（$8\,\mathrm{V}$，$8\,\mathrm{V}$）3 分，（$10\,\mathrm{V}$，$8\,\mathrm{V}$）2 分。

<div class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-lin-answers-fig-01.svg" alt="图 1" /></div>

## 三、（14 分）

$$
\begin{cases}
I_D = I_{DSS}\left(1 + \dfrac{V_{GS} }{V_{P0} }\right)^2 \\[2mm]
V_{GS} = V_G - V_S = -V_S = -I_D(R_1 + R_2)
\end{cases}
$$

可解得，$V_{GS} = -1.25\,V$ 或 $-5\,V$。根据 JFET 转移特性，$V_{GS} > -V_{P0} = -2.5\,V$，因此，取 $V_{GS} = -1.25\,V$，$I_D = 1.25\,mA$

$$
V_{DS} = V_D - V_S = 18 - 8.2 I_D + V_{GS} = 6.5\,V \qquad \text{（4 分）}
$$

$$
g_m = \frac{2}{V_{P0} }\sqrt{I_{DSS} I_D} = 2\,mS \qquad \text{（2 分）}
$$

（2）

$$
A_V = \frac{-g_m (R_D /\!/ R_L)}{1 + g_m R_1} = -6.83 \qquad \text{（4 分）}
$$

$$
R_i = 2\,M\Omega, \quad R_o = R_D = 8.2\,k\Omega \qquad \text{（4 分）}
$$

## 四、（12 分）

$I_{E1} = I_{E2} = 1.5\,(mA)$，$V_o = 3.75\,(V)$ （4 分）

$h_{ie} = r_b + (1+\beta) r_e = 115 + 51 \times \dfrac{26}{1.5} = 1\,k\Omega$，

$A_d = \dfrac{-50 \times 1.5}{1} = -75$，（3 分）

$A_c = 0$ （2 分）

$V_o = 3.75 + (0.01) * (-75) = 3\,(V)$ （3 分）

<div class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-lin-answers-fig-02.svg" alt="图 2" /></div>

## 五、（12 分）

**K 接 $\mathbf{K_2}$**

接 K2 满足负反馈，2 分，

瞬时极性法，2 分

为电压采样电压相加型，或电压串联负反馈，满足基本反馈方程式的函数为 $A_v$、$F_v$。（2 分）

<div class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-lin-answers-fig-03.svg" alt="图 3" /></div>

$F_v = \dfrac{R_6}{R_f + R_6}$，3 分

$A_{vf} = 1 + \dfrac{R_f}{R_6}$。（3 分）

## 六、（16 分）

（1）（8 分）

$V_- = V_+ = 0$，$I_- = I_+ = 0$，

$$
V_{o1} = \left(1 + \frac{R_2}{R_1}\right) V_{i1}
$$

$$
V_o = \left(1 + \frac{R_4}{R_3}\right) V_{i2} - \frac{R_4}{R_3}\left(1 + \frac{R_2}{R_1}\right) V_{i1}
$$

（2）（8 分）

**当 Vi 为正时，D2 导通，D1 截止，**

$$
V_o = -V_i * (-2) - V_i = V_i
$$

**当 Vi 为负时，D1 导通 D2 截止，A1 输出为 0**

$$
V_o = -V_i
$$

所以 $V_o = |V_i|$

## 七、（15 分）

（1）

$$
A_V(jf) = \frac{10^4}{\left(1 + \dfrac{jf}{0.5 \times 10^6}\right)\left(1 + \dfrac{jf}{10^7}\right)\left(1 + \dfrac{jf}{10^8}\right)} \qquad \text{（2 分）}
$$

（2）若相位裕量为 $45^\circ$，则附加相移为 $135^\circ$。

$f_g = 10\,\mathrm{MHz}$， （2 分）

$A_V(jf_g) = 80 - 20\lg\dfrac{10}{0.5} - 3 = 51\,(\mathrm{dB})$ 或 $54\,\mathrm{dB}$

$F_0 = 0.00282$ 或 $0.002$  （3 分）

（3）此为电压串联型负反馈，满足基本反馈方程式的函数为 $A_V$ 和 $F_V$，

$F_V = \dfrac{R_1}{R_1 + R_f} = \dfrac{10}{10 + 90} = 0.1$，

令 $A_V(jf_{g2}) F_V = 1$ 得 $f_{g2} = 22.36\,\mathrm{MHz}$，（2 分）

$$
\phi_{AF}(jf_{g2}) = -90 - 45\lg\frac{22.36}{1} - 45\lg\frac{22.36}{10} = -90 - 60.7 - 15.7 = -166.4 > -180 \text{ 电路稳定}
$$

（2 分）

若相位裕量仍为 $45^\circ$ 则 $f_g = 10\,\mathrm{MHz}$，设加补偿后第一个极点变为 $f_1'$，

令 $A_V(jw_g) = 80 - 20\lg\dfrac{10}{f_1'} - 3 = 20$ 或 $17$ 得 $f_1' = 0.01\,\mathrm{MHz}$ 或 $0.014\,\mathrm{MHz}$，（2 分）

由 $f_1' = \dfrac{1}{2\pi R (C_1 + C_p)} = 0.01 \times 10^6$ 或 $0.014 \times 10^6$ 和 $f_1 = \dfrac{1}{2\pi R C_1} = 0.5 \times 10^6\,\mathrm{Hz}$ 得 $C_p = 520\,pF$ 或 $368\,pF$。（2 分）
