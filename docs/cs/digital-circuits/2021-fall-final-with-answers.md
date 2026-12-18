---
title: "2021 年秋季学期数字逻辑电路期末试卷（A 卷）及参考解答"
---

# 2021 年秋季学期数字逻辑电路期末试卷（A 卷）及参考解答

<div class="exam-links">

阅读：[试题](/cs/digital-circuits/2021-fall-final) / [答案](/cs/digital-circuits/2021-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/pdf/2021-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（119 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/digital-circuits/pdf/2021-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/latex/2021-fall-final/2021-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/raw/2021-fall-final.pdf)

</div>

## 一、逻辑函数化简与变换（本题 12 分）

已知四变量函数 $Y_1$ 和 $Y_2$：

$$
\begin{aligned}
Y_1(A,B,C,D) &= \sum m(2,3,4,6,8,10,12,14)\text{；}\\
Y_2(A,B,C,D) &= \sum m(0,1,2,5,7,8,12,14)+d(3,9,10)
\end{aligned}
$$

（1）求 $Y_1$ 的最简“与或非”式；（2）求 $Y_2$ 的最简“与或”式；

（3）求复合函数 $Y_1\oplus Y_2$ 最小项之和的形式。

**【解答】** （1）（2）卡诺图如下（左为 $Y_1'$，右为 $Y_2$）：

<div class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-with-answers-fig-01.svg" alt="图 1" /></div>

<div class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-with-answers-fig-02.svg" alt="图 2" /></div>

（1）$Y_1'=A'B'C'+BD+AD$，故

$$
Y_1=(A'B'C'+BD+AD)'.
$$

（2）$Y_2=A'B'+AD'+A'D$.

（3）$Y_1\oplus Y_2=\sum m(0,1,4,5,6,7)+d(3,9,10)$ （$Y_1'$ 与 $Y_2$ 相同项）。

## 二、组合电路分析与设计（每题 10 分，共 20 分）

1. 分析图 1 所示的组合逻辑电路。（1）写出输出逻辑函数式；（2）画出波形图，说明电路功能。

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-with-answers-fig-03.svg" alt="图 3" /></div>

   图 1

   **【解答】** （1）

   $$
   \begin{aligned}
   Y &= \big((A+B+C)\cdot(ABC)'\big)'\\
     &= ABC+(A+B+C)'\\
     &= ABC+A'B'C'.
   \end{aligned}
   $$

   （2）波形图原卷仅草绘、未画完整（略）。电路功能：检验 $A$、$B$、$C$ 输入是否一致，一致则 $Y=1$。

2. 设计一组合电路，该电路有三个输入端 $A,B,C$ 和一个输出端 $Z$。当 $A\oplus B=(BC)'$ 时，$Z=1$。（1）列出真值表；（2）用 4 选 1 的数据选择器实现该电路，4 选 1 数据选择器的功能表和框图见表 1 和图 2。（注：要求 $A_1A_0=AB$）

   | $S'$ | $A_1$ | $A_0$ | $Y$ |
   | --- | --- | --- | --- |
   | 1 | $\times$ | $\times$ | 0 |
   | 0 | 0 | 0 | $D_0$ |
   | 0 | 0 | 1 | $D_1$ |
   | 0 | 1 | 0 | $D_2$ |
   | 0 | 1 | 1 | $D_3$ |

   表 1  数据选择器功能表

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-with-answers-fig-04.svg" alt="图 4" /></div>

   图 2

   **【解答】** （1）真值表：

   | $A$ | $B$ | $C$ | $Z$ |  |
   | --- | --- | --- | --- | --- |
   | 0 | 0 | 0 | 0 | \multirow{2}{*}{$Z=0$} |
   | 0 | 0 | 1 | 0 |  |
   | 0 | 1 | 0 | 1 | \multirow{2}{*}{$Z=C'$} |
   | 0 | 1 | 1 | 0 |  |
   | 1 | 0 | 0 | 1 | \multirow{2}{*}{$Z=1$} |
   | 1 | 0 | 1 | 1 |  |
   | 1 | 1 | 0 | 0 | \multirow{2}{*}{$Z=C$} |
   | 1 | 1 | 1 | 1 |  |

   （2）如图：$D_0=0$，$D_1=C'$，$D_2=1$，$D_3=C$，$S'=0$（接地），$A_1=A$，$A_0=B$，输出 $Y=Z$。

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-with-answers-fig-05.svg" alt="图 5" /></div>

## 三、时序电路分析与设计（每题 14 分，共 28 分）

1. 时序逻辑电路如图 3 所示，写出电路的驱动方程、状态方程和输出方程，列出状态转换表，画出状态转换图，检查电路能否自启动。

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-with-answers-fig-06.svg" alt="图 6" /></div>

   图 3

   **【解答】** 

   $$
   \begin{cases}
   Q_0^*=D=Q_0'\\[2pt]
   Q_1^*=T\oplus Q_1=(Q_0\cdot Q_2')\oplus Q_1\\[2pt]
   Q_2^*=JQ_2'+K'Q_2=Q_0\cdot Q_1\cdot Q_2'+Q_0'Q_2
   \end{cases}
   \qquad C=Q_0\cdot Q_2
   $$

   状态转换表（原卷表左侧以虚线箭头标出 $101\to000$、$111\to010$）与状态转换图（$Q_2Q_1Q_0/C$）：

   | $Q_2$ | $Q_1$ | $Q_0$ | $C$ |
   | --- | --- | --- | --- |
   | 0 | 0 | 0 | 0 |
   | 0 | 0 | 1 | 0 |
   | 0 | 1 | 0 | 0 |
   | 0 | 1 | 1 | 0 |
   | 1 | 0 | 0 | 0 |
   | 1 | 0 | 1 | 1 |
   | 1 | 1 | 0 | 0 |
   | 1 | 1 | 1 | 1 |

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-with-answers-fig-07.svg" alt="图 7" /></div>

   无效状态 110、111 均能进入有效循环，电路可自启动。

2. 用下降沿触发的 $D$ 触发器和逻辑门设计一个同步时序逻辑电路，该电路的状态转换图如图 4 所示。（1）列出状态转换表；（2）求电路的状态方程、输出方程和驱动方程；（3）画出逻辑图。（注：状态变量用 $Q_1Q_0$ 表示）

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-with-answers-fig-08.svg" alt="图 8" /></div>

   图 4

   **【解答】** （1）状态转换表：

   | $A$ | $Q_1Q_0$ | $Q_1^*Q_0^*$ | $Y$ |
   | --- | --- | --- | --- |
   | 0 | 00 | 00 | 0 |
   | 0 | 01 | 01 | 0 |
   | 0 | 10 | 10 | 0 |
   | 0 | 11 | 11 | 0 |
   | 1 | 00 | 01 | 0 |
   | 1 | 01 | 10 | 0 |
   | 1 | 10 | 00 | 1 |
   | 1 | 11 | 01 | 1 |

   （2）由 $Q_1^*Q_0^*/Y$ 的卡诺图（原卷记为 $Q_1^*Q_0^*/C$）：

   | \diagbox{$A$}{$Q_1Q_0$} | 00 | 01 | 11 | 10 |
   | --- | --- | --- | --- | --- |
   | 0 | 00/0 | 01/0 | 11/0 | 10/0 |
   | 1 | 01/0 | 10/0 | 01/1 | 00/1 |

   $$
   \begin{cases}
   Q_1^*=D_1=A'Q_1+AQ_1'Q_0\\[2pt]
   Q_0^*=D_0=A'Q_0+Q_1Q_0+AQ_1'Q_0'
   \end{cases}
   \qquad Y=AQ_1
   $$

   （3）逻辑图（略）。原卷仅画出两个下降沿触发的 $D$ 触发器框架（时钟端均接 $CLK$，第一个触发器输出的下标原卷涂改）：

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-with-answers-fig-09.svg" alt="图 9" /></div>

## 四、简答题（每题 8 分，共 24 分）

1. 将同步十六进制计数器 74163 接成 2421 码十进制计数器，标出进位输出端。2421 码的编码规则如表 2，74163 的功能表如表 3，74163 的框图如图 5 所示。

   4.5pt

   | 十进制数 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
   | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
   | 2421 码 | 0000 | 0001 | 0010 | 0011 | 0100 | 1011 | 1100 | 1101 | 1110 | 1111 |

   表 2  2421 码的编码表

   | $CLK$ | $R_D'$ | $LD'$ | $EP$ | $ET$ | 工作状态 |
   | --- | --- | --- | --- | --- | --- |
   | $\uparrow$ | 0 | $\times$ | $\times$ | $\times$ | 置零 |
   | $\uparrow$ | 1 | 0 | $\times$ | $\times$ | 预置数 |
   | $\times$ | 1 | 1 | 0 | 1 | 保持 |
   | $\times$ | 1 | 1 | $\times$ | 0 | 保持（但 $C=0$） |
   | $\uparrow$ | 1 | 1 | 1 | 1 | 计数 |

   表 3  74163 功能表

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-with-answers-fig-10.svg" alt="图 10" /></div>

   图 5

   **【解答】** 如图：$EP$、$ET$ 及 $D_0$、$D_1$、$D_3$ 接 1，$D_2$ 接 0，$R_D'$ 接 1；$Q_3$ 经非门后与 $Q_2$ 一起接入与非门，其输出接 $LD'$（即 $LD'=(Q_3'Q_2)'$）；$C$ 端为进位信号输出端。

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-with-answers-fig-11.svg" alt="图 11" /></div>

2. 图 6 中门电路均为 CMOS 逻辑门，求输出 $Y_1$ 和 $Y_2$ 的逻辑函数式。

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-with-answers-fig-12.svg" alt="图 12" /></div>

   图 6（a）

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-with-answers-fig-13.svg" alt="图 13" /></div>

   图 6（b）

   **【解答】** （记图 6（a）中或非门输出为 $X$，三个 MOS 管自上而下为 $T_1$、$T_2$、$T_3$；图 6（b）中 TG 输出端为 $X$。）

   （a）$T_1$、$T_2$ 串联，$X=(A+B)'=A'B'$。

   - $A=0,B=0$：$X=1$；$T_3$ 导通，$Y_1=0$；
   - $A=0,B=1$：$X=0$；$T_1$、$T_2$ 导通，$Y_1=1$；
   - $A=1,B=0$：$X=0$；$T_1$、$T_3$ 截止，$Y_1$ 高阻态；
   - $A=1,B=1$：$X=0$；$T_1$、$T_3$ 截止，$Y_1$ 高阻态。

   故 $A=0$ 时 $Y_1=B$；$A=1$ 时 $Y_1$ 为高阻态。

   （b）$C=1$ 时 TG 导通，$X=A$；$C=0$ 时 TG 截止，$X=1$。故 $C=1$ 时 $Y_2=A\oplus B$；$C=0$ 时 $Y_2=1\oplus B=B'$。

   $$
   \Rightarrow\ Y_2=(A\oplus B)C+B'C'.
   $$

3. 电路如图 7(a) 所示。试对应图 7(b) 所示时钟信号 $CLK$ 和输入 $A$ 的波形，画出输出 $Q_1$ 和 $Q_2$ 的波形，设触发器的初始状态均为 0。

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-with-answers-fig-14.svg" alt="图 14" /></div>

   图 7（a）

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-with-answers-fig-15.svg" alt="图 15" /></div>

   图 7（b）

   **【解答】** 

   $$
   \begin{cases}
   Q_1^*=AQ_1'+1'Q_1=AQ_1', & R_D'=Q_2'\\[2pt]
   Q_2^*=Q_1Q_2'+1'Q_2=Q_1Q_2', & R_D'=A
   \end{cases}
   $$

   （$CLK$ 下降沿触发。）波形如下：

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-with-answers-fig-16.svg" alt="图 16" /></div>

## 五、综合题（本题 16 分）

图 8 是用 10 位的 D/A 转换器 AD7520、ROM、移位寄存器 74HC194A 和多谐振荡电路组成的波形发生器。表 4 是移位寄存器的功能表；表 5 是 ROM 的数据表。

（1）多谐振荡电路中，$G_1$ 和 $G_2$ 是 CMOS 反相器，输出电阻可忽略不计，阈值电压 $V_{TH}=0.5V_{DD}$。已知 $R_P=100\,\mathrm{k}\Omega$，$R_F=9.1\,\mathrm{k}\Omega$，$C=0.01\,\mu\mathrm{F}$。定性画出 $v_{I1},v_{O1},v_{O2}$ 各点的电压波形（标出关键点）；计算电压 $v_{O2}$ 的振荡频率。

（2）已知 74HC194A 的初态是 $Q_0Q_1Q_2Q_3=0000$，列出 74HC194A 的状态转换表。

（3）画出 $v_{O3}$ 的波形，计算波形上各点电压的幅值，并求电压 $v_{O3}$ 的周期。

<div class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-with-answers-fig-17.svg" alt="图 17" /></div>

图 8

| $R_D'$ | $S_1$ | $S_0$ | 工作状态 |
| --- | --- | --- | --- |
| 0 | X | X | 置零 |
| 1 | 0 | 0 | 保持 |
| 1 | 0 | 1 | 右移 |
| 1 | 1 | 0 | 左移 |
| 1 | 1 | 1 | 并行输入 |

表 4  移位寄存器 74HC194A 功能表

| \multicolumn{4}{c|}{地\quad 址} | \multicolumn{4}{c||}{数\quad 据} | \multicolumn{4}{c|}{地\quad 址} | \multicolumn{4}{c}{数\quad 据} |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $A_3$ | $A_2$ | $A_1$ | $A_0$ | $D_3$ | $D_2$ | $D_1$ | $D_0$ | $A_3$ | $A_2$ | $A_1$ | $A_0$ | $D_3$ | $D_2$ | $D_1$ | $D_0$ |
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| 0 | 0 | 0 | 1 | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 1 | 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 0 | 1 | 0 | 1 | 0 |
| 0 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 1 | 1 | 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 0 | 0 |

表 5  ROM 数据表

**【解答】** （1）$v_{I1}$、$v_{O1}$、$v_{O2}$ 波形如下：

<div class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-with-answers-fig-18.svg" alt="图 18" /></div>

$$
\begin{gathered}
T_1 = T_2 = R_F C \ln 3 = 99.97\,\mu\mathrm{s} \approx 100\,\mu\mathrm{s}, \qquad T = T_1 + T_2 = 200\,\mu\mathrm{s} \\
    V_{\mathrm{TH} } = 0.5\,V_{\mathrm{DD} }, \qquad f = \frac{1}{T} = 5\,\mathrm{kHz}
\end{gathered}
$$

（2）右移。

$$
\renewcommand{\arraystretch}{0.95}
\setlength{\arraycolsep}{6pt}
\begin{array}{cccc|cccc}
    \hline
    Q_0 & Q_1 & Q_2 & Q_3 & Q_0^* & Q_1^* & Q_2^* & Q_3^* \\
    \hline
    0 & 0 & 0 & 0 & 1 & 0 & 0 & 0 \\
    1 & 0 & 0 & 0 & 1 & 1 & 0 & 0 \\
    1 & 1 & 0 & 0 & 1 & 1 & 1 & 0 \\
    1 & 1 & 1 & 0 & 1 & 1 & 1 & 1 \\
    1 & 1 & 1 & 1 & 0 & 1 & 1 & 1 \\
    0 & 1 & 1 & 1 & 0 & 0 & 1 & 1 \\
    0 & 0 & 1 & 1 & 0 & 0 & 0 & 1 \\
    0 & 0 & 0 & 1 & 0 & 0 & 0 & 0 \\
    \hline
\end{array}
$$

（3）

<div class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-with-answers-fig-19.svg" alt="图 19" /></div>

$$
T_{\text{总} } = 8T = 1.6\,\mathrm{ms}
$$
