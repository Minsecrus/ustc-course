---
title: "2021 年秋季学期电子技术基础期末试卷"
---

# 2021 年秋季学期电子技术基础期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/cs/analog-electronics/2021-fall-final-answers) / [试题+答案](/cs/analog-electronics/2021-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/pdf/2021-fall-final.pdf) · [⬇️ 下载 PDF（99 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/analog-electronics/pdf/2021-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/latex/2021-fall-final/2021-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/raw/2021-fall-final.pdf)

</div>

1. **（8 分）**求下图所示电路的电流 $I$ 和电压 $U$。

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-fig-01.svg" alt="图 1" /></div>

2. **（8 分）**在下图所示电路中，开关接在位置“1”时已达稳态，在 $t=0$ 时开关转到“2”的位置，试用三要素法求 $t>0$ 时的电容电压 $u_{\mathrm C}$ 及 $i$。

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-fig-02.svg" alt="图 2" /></div>

3. **（8 分）**已知 $u_{\mathrm{S1} }=8\sqrt2\sin(4t)\,\mathrm{V}$，$u_{\mathrm{S2} }=3\sqrt2\sin(4t)\,\mathrm{V}$，试用戴维南定理求下图中的电流 $i$。

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-fig-03.svg" alt="图 3" /></div>

4. **（8 分）**下图中 A 为理想运放，求解电路的运算关系式。

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-fig-04.svg" alt="图 4" /></div>

5. **（10 分）**电路如下图(a)所示。设所有电容对交流均视为短路，$V_{\mathrm{BEQ} }=0.7\,\mathrm V$，$\beta=50$。（1）估算该电路的静态工作点 $Q$；（2）若 $u_{\mathrm o}$ 出现如下图（b）所示的失真现象，请问是截止失真还是饱和失真？为消除此失真，应该调整电路中哪个元件，如何调整？

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-fig-05.svg" alt="图 5" /></div>

[2pt]
   (a)

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-fig-06.svg" alt="图 6" /></div>

[2pt]
   (b)

6. **（12 分）**下图所示场效应管工作于放大状态，$r_{\mathrm{ds} }$ 为无穷大，电容对交流视为短路。互导为 $g_{\mathrm m}=1\,\mathrm{mS}$。（1）画出电路的小信号等效电路；（2）求小信号电压增益 $A_v$ 和源电压增益 $A_{vs}$；（3）求输入电阻 $R_{\mathrm i}$ 和输出电阻 $R_{\mathrm o}$；（4）图中源极电阻有何作用？

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-fig-07.svg" alt="图 7" /></div>

7. **（12 分）**电路如下图(a)所示，（1）求 $Z$ 的最简与或式；（2）用与非门实现该电路；（3）用 4 选 1 的数据选择器实现该电路。4 选 1 数据选择器的框图和功能表见图(b)、图(c)。（注：要求 $A_1=A$，$A_0=B$）

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-fig-08.svg" alt="图 8" /></div>

[2pt]
   (a)

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-fig-09.svg" alt="图 9" /></div>

[2pt]
   (b)

   | $S'$ | $A_1$ | $A_0$ | $Y$ |
   | --- | --- | --- | --- |
   | 1 | $\times$ | $\times$ | 0 |
   | 0 | 0 | 0 | $D_0$ |
   | 0 | 0 | 1 | $D_1$ |
   | 0 | 1 | 0 | $D_2$ |
   | 0 | 1 | 1 | $D_3$ |

[2pt]
   (c)

8. **（8 分）**电路如下图(a)(b)所示，图中均为 CMOS 门电路，写出 $X$、$Y$ 的表达式。

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-fig-10.svg" alt="图 10" /></div>

[2pt]
   (a)

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-fig-11.svg" alt="图 11" /></div>

[2pt]
   (b)

9. **（10 分）**试用 3 线-8 线译码器（74HC138）、同步 16 进制计数器 74HC161 以及与非门设计一个 13 节拍顺序脉冲发生器。74HC138 和 74HC161 功能表如下。

   1.15

   | \multicolumn{5}{c|}{输\quad 入} | \multicolumn{8}{c}{输\quad 出} |  |  |  |  |  |  |  |  |  |  |  |
   | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
   | $S_1$ | $S_2'+S_3'$ | $A_2$ | $A_1$ | $A_0$ | $Y_0'$ | $Y_1'$ | $Y_2'$ | $Y_3'$ | $Y_4'$ | $Y_5'$ | $Y_6'$ | $Y_7'$ |
   | 0 | x | x | x | x | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
   | x | 1 | x | x | x | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
   | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
   | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
   | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 |
   | 1 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 |
   | 1 | 0 | 1 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
   | 1 | 0 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 |
   | 1 | 0 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 |
   | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |

   | $\mathit{CLK}$ | $R_D'$ | $\mathit{LD}'$ | $\mathit{EP}$ | $\mathit{ET}$ | 工作状态 |
   | --- | --- | --- | --- | --- | --- |
   | $\times$ | 0 | $\times$ | $\times$ | $\times$ | 置零 |
   | $\uparrow$ | 1 | 0 | $\times$ | $\times$ | 预置数 |
   | $\times$ | 1 | 1 | 0 | 1 | 保持 |
   | $\times$ | 1 | 1 | $\times$ | 0 | 保持（但 $C=0$） |
   | $\uparrow$ | 1 | 1 | 1 | 1 | 计数 |

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-fig-12.svg" alt="图 12" /></div>

10. **（16 分）**用下降沿触发的 D 触发器和门电路设计一个 6 进制计数器，$Y$ 是进位输出端。状态转换图如图所示。要求电路能自启动。（1）列出电路的状态方程、驱动方程和输出方程；（2）画出电路图。

    <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-fig-13.svg" alt="图 13" /></div>
