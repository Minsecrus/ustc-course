---
title: "2021 年秋季学期电子技术基础期末试卷及参考解答"
---

# 2021 年秋季学期电子技术基础期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/cs/analog-electronics/2021-fall-final) / [答案](/cs/analog-electronics/2021-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/pdf/2021-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（136 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/analog-electronics/pdf/2021-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/latex/2021-fall-final/2021-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/raw/2021-fall-final.pdf)

</div>

1. **（8 分）**求下图所示电路的电流 $I$ 和电压 $U$。

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-with-answers-fig-01.svg" alt="图 1" /></div>

   **【解答】** （原卷为手写解答，标注“仅供参考”。）中间节点电位记为 $U_1$（以下方节点为参考点）：

   $$
   \begin{cases}
   2I+3U+U_1=0\\
   U_1=U+6\\
   I+2=\dfrac{U}{2}
   \end{cases}
   \quad\Longrightarrow\quad
   \begin{cases}
   U=-0.4\,\mathrm{V}\\
   I=-2.2\,\mathrm{A}
   \end{cases}
   $$

2. **（8 分）**在下图所示电路中，开关接在位置“1”时已达稳态，在 $t=0$ 时开关转到“2”的位置，试用三要素法求 $t>0$ 时的电容电压 $u_{\mathrm C}$ 及 $i$。

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-with-answers-fig-02.svg" alt="图 2" /></div>

   **【解答】** 

   $$
   u_{\mathrm C}(0^+)=u_{\mathrm C}(0^-)=4\,\mathrm{V},\qquad
   u_{\mathrm C}(+\infty)=-2\,\mathrm{V},
   $$

   $$
   R_{eq}=2\,\Omega/\!/4\,\Omega=\frac43\,\Omega,\qquad
   \tau=R_{eq}C=\frac43\,\mathrm{s},
   $$

   $$
   u_{\mathrm C}(t)=\left(-2+6\mathrm{e}^{-\frac34 t}\right)\mathrm{V},\qquad
   i(t)=\left(-0.5-3\mathrm{e}^{-\frac34 t}\right)\mathrm{A}.
   $$

3. **（8 分）**已知 $u_{\mathrm{S1} }=8\sqrt2\sin(4t)\,\mathrm{V}$，$u_{\mathrm{S2} }=3\sqrt2\sin(4t)\,\mathrm{V}$，试用戴维南定理求下图中的电流 $i$。

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-with-answers-fig-03.svg" alt="图 3" /></div>

   **【解答】** $\dot U_{\mathrm{S1} }=8\,\mathrm{V}$，$\dot U_{\mathrm{S2} }=3\,\mathrm{V}$。戴维南等效（原卷手绘示意图）：

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-with-answers-fig-04.svg" alt="图 4" /></div>

   $$
   R_{eq}=\left(5+\mathrm j\times4\times0.5\right)/\!/\left(5+\frac{1}{\mathrm j\times4\times\frac18}\right)\Omega=2.9\,\Omega
   $$

   由叠加定理

   $$
   \dot U_{oc}=\dot U_{\mathrm{S1} }\times\frac{5-2\mathrm j}{5+2\mathrm j+5-2\mathrm j}+\dot U_{\mathrm{S2} }\times\frac{5+2\mathrm j}{5+2\mathrm j+5-2\mathrm j}=(5.5-\mathrm j)\,\mathrm V
   $$

   $$
   \dot I=\frac{\dot U_{oc} }{R_{eq}+(4+2\mathrm j)\,\Omega}=0.778\angle{-26.5^\circ}\,\mathrm A,
   \qquad
   i=0.778\sqrt2\sin(4t-26.5^\circ)\,\mathrm A .
   $$

4. **（8 分）**下图中 A 为理想运放，求解电路的运算关系式。

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-with-answers-fig-05.svg" alt="图 5" /></div>

   **【解答】** 两输入端电位均记为 $U_x$：

   $$
   \begin{cases}
   \dfrac{U_1-U_x}{R_2}=\dfrac{U_x-U_2}{R_1}\\[3mm]
   \dfrac{U_o-U_x}{R_2}=\dfrac{U_x-0}{R_1}
   \end{cases}
   \quad\Longrightarrow\quad
   U_x=\frac{R_1U_1+R_2U_2}{R_1+R_2},\qquad
   U_o=\frac{R_1U_1+R_2U_2}{R_1}.
   $$

5. **（10 分）**电路如下图(a)所示。设所有电容对交流均视为短路，$V_{\mathrm{BEQ} }=0.7\,\mathrm V$，$\beta=50$。（1）估算该电路的静态工作点 $Q$；（2）若 $u_{\mathrm o}$ 出现如下图（b）所示的失真现象，请问是截止失真还是饱和失真？为消除此失真，应该调整电路中哪个元件，如何调整？

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-with-answers-fig-06.svg" alt="图 6" /></div>

[2pt]
   (a)

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-with-answers-fig-07.svg" alt="图 7" /></div>

[2pt]
   (b)

   **【解答】** （1）

   $$
   U_{\mathrm{BQ} }=0.7\,\mathrm V,\qquad
   I_{\mathrm{BQ} }=\frac{12\,\mathrm V-0.7\,\mathrm V}{300\,\mathrm{k}\Omega}=0.0377\,\mathrm{mA},
   $$

   $$
   I_{\mathrm{CQ} }=\beta I_{\mathrm{BQ} }=1.88\,\mathrm{mA},\qquad
   U_{\mathrm{CQ} }=12\,\mathrm V-3\,\mathrm{k}\Omega\times1.88\,\mathrm{mA}=6.36\,\mathrm V.
   $$

   （2）截止失真；减小 $R_{\mathrm{b1} }$。

   $$
   U_{\mathrm{CC} }=R_{\mathrm{b1} }i_{\mathrm B}+U_{\mathrm{BE} }\ \Longrightarrow\ i_{\mathrm B}=\frac{-U_{\mathrm{BE} }+U_{\mathrm{CC} } }{R_{\mathrm{b1} } }
   $$

   （原卷示意图如下。）

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-with-answers-fig-08.svg" alt="图 8" /></div>

6. **（12 分）**下图所示场效应管工作于放大状态，$r_{\mathrm{ds} }$ 为无穷大，电容对交流视为短路。互导为 $g_{\mathrm m}=1\,\mathrm{mS}$。（1）画出电路的小信号等效电路；（2）求小信号电压增益 $A_v$ 和源电压增益 $A_{vs}$；（3）求输入电阻 $R_{\mathrm i}$ 和输出电阻 $R_{\mathrm o}$；（4）图中源极电阻有何作用？

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-with-answers-fig-09.svg" alt="图 9" /></div>

   **【解答】** （1）小信号等效电路：

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-with-answers-fig-10.svg" alt="图 10" /></div>

   （2）（3）

   $$
   R_{\mathrm i}=(R_{\mathrm{g1} }/\!/R_{\mathrm{g2} })+R_{\mathrm{g3} }=2075\,\mathrm{k}\Omega,\qquad
   R_{\mathrm o}=R_{\mathrm d}=10\,\mathrm{k}\Omega,
   $$

   $$
   A_v=-\frac{g_{\mathrm m}R_{\mathrm d} }{1+g_{\mathrm m}R_1}=-\frac{10}{3},\qquad
   A_{vs}=\frac{R_{\mathrm i} }{R_{\mathrm i}+R_{\mathrm S} }\cdot A_v\approx-\frac{10}{3}.
   $$

   （4）稳定静态工作点。

7. **（12 分）**电路如下图(a)所示，（1）求 $Z$ 的最简与或式；（2）用与非门实现该电路；（3）用 4 选 1 的数据选择器实现该电路。4 选 1 数据选择器的框图和功能表见图(b)、图(c)。（注：要求 $A_1=A$，$A_0=B$）

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-with-answers-fig-11.svg" alt="图 11" /></div>

[2pt]
   (a)

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-with-answers-fig-12.svg" alt="图 12" /></div>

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

   **【解答】** （1）$Z=AB+BC+AC$

   （2）$Z=\big((AB)'(BC)'(AC)'\big)'$，图略。

   （3）

   $$
   \begin{aligned}
   Y&=A_1'A_0'D_0+A_1'A_0D_1+A_1A_0'D_2+A_1A_0D_3,\\
   Z&=A'B'\cdot0+A'B\cdot C+AB'\cdot C+AB\cdot1 .
   \end{aligned}
   $$

   $\therefore$ 令 $Y=Z$，$D_0=0$，$D_1=D_2=C$，$D_3=1$。接法如下（原卷标注于图 (b)）：

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-with-answers-fig-13.svg" alt="图 13" /></div>

8. **（8 分）**电路如下图(a)(b)所示，图中均为 CMOS 门电路，写出 $X$、$Y$ 的表达式。

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-with-answers-fig-14.svg" alt="图 14" /></div>

[2pt]
   (a)

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-with-answers-fig-15.svg" alt="图 15" /></div>

[2pt]
   (b)

   **【解答】** 

   $$
   \begin{aligned}
   X&=\big((A'C'+B'C)+0\big)'\\
   &=AB+AC'+BC\\
   &=AC'+BC
   \end{aligned}
   \qquad\qquad
   \begin{aligned}
   Y&=\big(A(AB)'\big)'\big(B(AB)'\big)'\\
   &=A\odot B
   \end{aligned}
   $$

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

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-with-answers-fig-16.svg" alt="图 16" /></div>

   **【解答】** 原卷解答为手绘电路图，重绘如下：

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-with-answers-fig-17.svg" alt="图 17" /></div>

10. **（16 分）**用下降沿触发的 D 触发器和门电路设计一个 6 进制计数器，$Y$ 是进位输出端。状态转换图如图所示。要求电路能自启动。（1）列出电路的状态方程、驱动方程和输出方程；（2）画出电路图。

    <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-with-answers-fig-18.svg" alt="图 18" /></div>

    **【解答】** （1）状态方程

    $$
    \begin{cases}
    Q_2^*=Q_2Q_1'+Q_1Q_0\\
    Q_1^*=Q_1'Q_0+Q_2'Q_0'\\
    Q_0^*=Q_1Q_0'+Q_2Q_0'
    \end{cases}
    $$

    驱动方程

    $$
    \begin{cases}
    D_2=Q_2Q_1'+Q_1Q_0\\
    D_1=Q_1'Q_0+Q_2'Q_0'\\
    D_0=Q_1Q_0'+Q_2Q_0'=(Q_2+Q_1)Q_0'
    \end{cases}
    $$

    输出方程 $Y=Q_2Q_1$。

    原卷在状态转换图上补充标注了无效状态的转移：$000\to010$，$111\to100$。

    <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-with-answers-fig-19.svg" alt="图 19" /></div>

    （2）图略，记得画 $\mathit{CLK}$ 和输出 $Y$。
