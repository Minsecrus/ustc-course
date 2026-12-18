---
title: "2019 年春季学期线性电子线路期末试卷（回忆版）"
---

# 2019 年春季学期线性电子线路期末试卷（回忆版）

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/pdf/2019-spring-final-lin.pdf) · [⬇️ 下载 PDF（80 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/analog-electronics/pdf/2019-spring-final-lin.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/latex/2019-spring-final-lin/2019-spring-final-lin.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/raw/2019-spring-final-lin.pdf)

</div>

## 一、填空题

1. N 型半导体的多数载流子为，其中空穴浓度随温度升高而。

2. 某放大器的电压增益函数为 $A_V(S) = \dfrac{5\times 10^5}{(s+5)^2(S+100)}$，则增益为，上截止频率为，下截止频率为。

3. 室温下，在二极管两端加反向电压 0.5 V 时，测得流过二极管的电流为 $10\,\mathrm{pA}$。若在二极管上加正向电压 $0.65\,\mathrm{V}$，则流过二极管的电流大小为。

4. 两个放大电路都是由单极三级管基本组态构成。已知它们的电压增益分别为 20 倍和 0.95 倍，则可知它们的接发分别是，。

5. 放大器由性能完全相同的三级组成，各单极电压增压的下截止频率为 $100\,\mathrm{Hz}$，上截止频率为 $20\,\mathrm{kHz}$，则放大器总电压增益的下截止频率为，上截止频率为。

6. 理想运放的输入失调电流 $\mathrm{I_{os} }$ 为，输入阻抗 $\mathrm{R_i}$ 为。

7. 某放大电路负载开路时，测得期输出电压为 $4\,\mathrm{V}$，接上 $2\,\mathrm{k}\Omega$ 负载后，输出电压为 $2\,\mathrm{V}$，则该放大电路的输出电阻为。

1. 已知 BJT 的 $\beta = 80, \mathrm{V_{BE} } = 0.7\,\mathrm{V}$，饱和时 $\mathrm{V_{BC} } = 0.4\,\mathrm{V}$。试分析当开关 S 分别置于 1，2，3 个位置时，BJT 工作在哪个区域，并求出集电极电流 $\mathrm{I_C}$

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2019-spring-final-lin-fig-01.svg" alt="图 1" /></div>

2. J-FET 构成的共栅组态放大电路如图。$g_m = 2\,\mathrm{mA/V}, \mathrm{r_{ds} } = 20\,\mathrm{k}\Omega$，电路中 $\mathrm{R_D} = 2\,\mathrm{k}\Omega, \mathrm{R_S} = 500\,\Omega, \mathrm{R_L} = 2\,\mathrm{k}\Omega$。求电压增益、输入阻抗和输出阻抗。

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2019-spring-final-lin-fig-02.svg" alt="图 2" /></div>

3. 差分放大电路如图。所有 BJT 参数相同 $\mathrm{V_{BE} } = 0.7\,\mathrm{V}, \beta = 50, \mathrm{h_{ie} } = 800\,\Omega, \mathrm{r_c'} = \infty$

   - (1) 求各管集电极电流；
   - (2) 若 $V_i = 20\,\mathrm{mV}$，求输出电压 $V_o$

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2019-spring-final-lin-fig-03.svg" alt="图 3" /></div>

**（图中右下方晶体管原卷标为 $T_1$，原文如此。）**
4. 右图所示电路所有 BJT 均工作在线性区，放大器满足深度负反馈条件，判断反馈类型并求出闭环增益。

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2019-spring-final-lin-fig-04.svg" alt="图 4" /></div>

5. 已知理想运放工作与线性区，求出图 (a)，图 (b) 中 $A_V = \dfrac{V_o}{V_i}$ 的表达式

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2019-spring-final-lin-fig-05.svg" alt="图 5" /></div>

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2019-spring-final-lin-fig-06.svg" alt="图 6" /></div>

6. 已知运放内部电路共有三个极点，第一个极点的转角频率为 $\omega_1 = 10^6\,\mathrm{rad/s}$，第二、第三个极点转角频率相同为 $\omega_2 = 10^8\,\mathrm{rad/s}$，运放的中频开环电压增益为 $80\,\mathrm{dB}$

   - (1) 写出该运放的电压传递函数 $A_V(S)$
   - (2) 运放加纯电阻负反馈网络，求运放电路稳定工作时最大的反馈系数 $\mathrm{F_{0max} }$
   - (3) 运放加纯电阻负反馈网络，要求电路由 $45^\circ$ 的相位裕量，求此时的反馈系数 $\mathrm{F_0}$
