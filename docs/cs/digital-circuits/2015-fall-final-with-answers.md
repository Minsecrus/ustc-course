---
title: "2015 年秋季学期数字逻辑电路期末试卷（A 卷）及参考解答"
---

# 2015 年秋季学期数字逻辑电路期末试卷（A 卷）及参考解答

<div class="exam-links">

阅读：[试题](/cs/digital-circuits/2015-fall-final) / [答案](/cs/digital-circuits/2015-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/pdf/2015-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（100 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/digital-circuits/pdf/2015-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/latex/2015-fall-final/2015-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/raw/2015-fall-final.pdf)

</div>

## 一、填空题（每空 1 分，共 18 分）

1. 十进制数 95.73 对应的 8421BCD 码为[4cm]。

   **【解答】** 1001 0101.0111 0011

2. 逻辑函数式中的无关项是 项和 项的统称。

   **【解答】** 约束；任意。

3. 触发器按触发方式可分为 触发器、 触发器和 触发器；其中 触发器抗干扰能力最强。

   **【解答】** 电平；边沿；脉冲；边沿。

4. 函数 $F=AB+BC+AC$ 和 $G=\overline{A}\,\overline{B}+\overline{B}\,\overline{C}+\overline{A}\,\overline{C}$ 之间的逻辑关系是[4cm]。

   **【解答】** $F+G=1$。

5. 单稳态触发器的主要用途是、、。

   **【解答】** 脉冲整形；延时；定时。

6. 若 $A$ 是逻辑变量，则 $A\oplus 1=$。

   **【解答】** $A'$

7. 256K$\times$16 位的 RAM 芯片，其地址线是[2cm]条，数据线是[2cm]条。

   **【解答】** 18；16。

8. 石英晶体多谐振荡器的输出脉冲频率取决于[5cm]。

   **【解答】** 石英晶体的固有谐振频率。

9. 三态门能够输出的三种状态是、 和。

   **【解答】** 高电平；低电平；高阻态。

## 二、简答题（共 50 分）

1. （6 分）将十进制数 465.375 转换为二进制数和十六进制数。

2. （6 分）用公式化简法将函数 $F=((XY)'((X\oplus Y)Z)')'$ 化简为最简与或式。

   **【解答】** 

   $$
   \begin{aligned}
   F&=((XY)'((X\oplus Y)Z)')'\\
    &=XY+(X\oplus Y)Z\\
    &=XY+XY'Z+X'YZ\\
    &=XYZ+XYZ'+XY'Z+X'YZ\\
    &=XZ+YZ+XYZ'\\
    &=X(Z+Y)+Y(X+Z)=XY+XZ+YZ
   \end{aligned}
   $$

3. （6 分）试用卡诺图法将下列函数化简为最简与或式：

   $$
   F=A'D'+AB'C'+B'C'D+A'B'D,\qquad \text{约束条件：}AB+AC=0
   $$

   **【解答】** 卡诺图如下（$\times$ 为约束项）：

   | \diagbox{$AB$}{$CD$} | 00 | 01 | 11 | 10 |
   | --- | --- | --- | --- | --- |
   | 00 | 1 | 1 | 1 | 1 |
   | 01 | 1 | 0 | 0 | 1 |
   | 11 | $\times$ | $\times$ | $\times$ | $\times$ |
   | 10 | 1 | 1 | $\times$ | $\times$ |

   化简得 $F=B'+D'$。

4. （6 分）什么是组合逻辑电路中的竞争—冒险现象？有哪些方法可以消除竞争—冒险现象？

   **【解答】** 竞争：门电路两个输入端同时向相反的电平跳变。

   竞争—冒险：由于竞争的发生，输出端可能产生尖峰脉冲的现象。

   消除方法： 1 接入滤波电容； 2 引入选通脉冲； 3 修改逻辑设计。

5. （6 分）CMOS 电路如下图所示，试分析其功能。

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-with-answers-fig-01.svg" alt="图 1" /></div>

   **【解答】** 真值表：

   | $A$ | $B$ | $Y$ |
   | --- | --- | --- |
   | 0 | 0 | 0 |
   | 0 | 1 | 1 |
   | 1 | 0 | 1 |
   | 1 | 1 | 0 |

   故 $Y=A\oplus B$。

6. （6 分）如图所示的主从 JK 触发器电路中，已知 $CLK$ 和 $A$ 的电压波形如图所示，试画出 $Q$ 端对应的电压波形。设触发器的初始状态为 $Q=0$。

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-with-answers-fig-02.svg" alt="图 2" /></div>

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-with-answers-fig-03.svg" alt="图 3" /></div>

   **【解答】** $Q^*=JQ'+K'Q=AQ'$，又 $R'=(CLK\cdot Q)'$，故 $Q^*=(CLK\cdot Q)'(AQ')$。$Q$ 端波形如下：

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-with-answers-fig-04.svg" alt="图 4" /></div>

7. （8 分）用置数法将两片 74160（同步 10 进制计数器）接成 37 进制计数器。74160 的功能表如下表所示，74160 的框图如下图所示。

   | $CLK$ | $R_D'$ | $LD'$ | $EP$ | $ET$ | 工作状态 |
   | --- | --- | --- | --- | --- | --- |
   | $\times$ | 0 | $\times$ | $\times$ | $\times$ | 置零 |
   | $\uparrow$ | 1 | 0 | $\times$ | $\times$ | 预置数 |
   | $\times$ | 1 | 1 | 0 | 1 | 保持 |
   | $\times$ | 1 | 1 | $\times$ | 0 | 保持（但 $C=0$） |
   | $\uparrow$ | 1 | 1 | 1 | 1 | 计数 |

   74160 功能表

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-with-answers-fig-05.svg" alt="图 5" /></div>

   **【解答】** 左片为低位片，右片为高位片。两片 $D_3D_2D_1D_0$ 均接 0，$R_D'$ 均接 1；低位片 $EP=ET=1$，其进位 $C$ 接高位片的 $EP$、$ET$；两片共用 $CLK$。计到 36（高位片 0011、低位片 0110）时，由低位片 $Q_2$、$Q_1$ 与高位片 $Q_1$、$Q_0$ 经与非门产生 $LD'=0$，下一个 $CLK$ 上升沿置入 0，计数循环为 0～36 共 37 个状态。

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-with-answers-fig-06.svg" alt="图 6" /></div>

8. （6 分）如下图所示为用 555 定时器接成的电路，$v_{CO}$ 为输入，$v_O$ 为输出，试分析该电路功能。

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-with-answers-fig-07.svg" alt="图 7" /></div>

   **【解答】** $v_O$ 为低电平时，$C$ 通过 $R_2$ 放电；当 $v_C=v_2=v_6<\frac12V_{CO}$ 时，$Q=1$，$Q'=0$，$v_O=1$，$T_D$ 截止，$V_{CC}$ 通过 $R_1$、$R_2$ 向 $C$ 充电；当 $v_C=v_2=v_6>V_{CO}$ 时，$Q=0$，$Q'=1$，$v_O=0$，$C$ 放电。

   $$
   \text{放电：}T_1=R_2C\ln\frac{0-V_{CO} }{0-\frac12V_{CO} },\qquad
   \text{充电：}T_2=(R_1+R_2)C\ln\frac{V_{CC}-\frac12V_{CO} }{V_{CC}-V_{CO} },
   $$

   $f=\dfrac{1}{T_1+T_2}$，该电路为压控多谐振荡器。

## 三、设计题（共 32 分）

1. （14 分）设 A、B、C 为保密锁的 3 个按键，当 A 键单独按下时，锁既不打开也不报警；只有当 A、B、C 或者 A、B 或者 A、C 分别同时按下时，锁才能被打开，当不符合上述组合状态时，将发出报警信息，请设计此保密锁的逻辑电路。

   （1）求该逻辑电路的最简与或式；（2）用与非门实现该电路；（3）用 4 选 1 的数据选择器实现该电路。4 选 1 数据选择器的框图如下图所示，在 $S'=0$ 时输出的逻辑函数式为：$Y=A_1'A_0'D_0+A_1'A_0D_1+A_1A_0'D_2+A_1A_0D_3$。

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-with-answers-fig-08.svg" alt="图 8" /></div>

   **【解答】** 设 $A$、$B$、$C$ 为 1 表示按下、为 0 表示不按；$X_1=1$ 表示打开，$X_1=0$ 表示不打开；$X_2=1$ 表示报警，$X_2=0$ 表示不报警。真值表：

   | $A$ | $B$ | $C$ | $X_1$ | $X_2$ |
   | --- | --- | --- | --- | --- |
   | 0 | 0 | 0 | 0 | 0 |
   | 0 | 0 | 1 | 0 | 1 |
   | 0 | 1 | 0 | 0 | 1 |
   | 0 | 1 | 1 | 0 | 1 |
   | 1 | 0 | 0 | 0 | 0 |
   | 1 | 0 | 1 | 1 | 0 |
   | 1 | 1 | 0 | 1 | 0 |
   | 1 | 1 | 1 | 1 | 0 |

   （1）$X_1=A(B+C)=AB+AC$，$X_2=A'(B+C)=A'B+A'C$。

   （2）$X_1=((AB+AC)')'=((AB)'(AC)')'$，$X_2=((A'B)'(A'C)')'$。用与非门实现如下：

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-with-answers-fig-09.svg" alt="图 9" /></div>

   （3）$X_1=ABC+ABC'+AB'C+0\cdot B'C'$，$X_2=A'BC+A'BC'+A'B'C+0\cdot B'C'$。对比 $Y=D_3A_1A_0+D_2A_1A_0'+D_1A_1'A_0+D_0A_1'A_0'$，令 $A_1=B$，$A_0=C$：对 $X_1$，$D_3=D_2=D_1=A$，$D_0=0$；对 $X_2$，$D_3=D_2=D_1=A'$，$D_0=0$。

2. （18 分）某计数器的输出波形如下图所示。（1）试确定该计数器的计数循环中有几个状态？（2）列出状态转换表、画出状态转换图。（3）若使用 D 触发器实现该计数器，写出驱动方程。（4）画出计数器电路图。

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-with-answers-fig-10.svg" alt="图 10" /></div>

   **【解答】** （1）计数循环中共有 7 个状态。

   （2）状态转换表（表中为次态 $Q_3^*Q_2^*Q_1^*$）：

   | \diagbox{$Q_3$}{$Q_2Q_1$} | 00 | 01 | 11 | 10 |
   | --- | --- | --- | --- | --- |
   | 0 | $\times\times\times$（取 011） | 011 | 111 | 101 |
   | 1 | 010 | 001 | 110 | 100 |

   状态转换图（$Q_3Q_2Q_1$）：

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-with-answers-fig-11.svg" alt="图 11" /></div>

   （3）由状态转换表得

   $$
   Q_3^*=Q_2,\qquad Q_2^*=Q_2'Q_1'+Q_3'Q_2'+Q_2Q_1,\qquad Q_1^*=Q_3'+Q_2'Q_1.
   $$

   由 $Q_3^*=D_3$，$Q_2^*=D_2$，$Q_1^*=D_1$，得驱动方程

   $$
   D_3=Q_2,\qquad D_2=Q_2'Q_1'+Q_3'Q_2'+Q_2Q_1,\qquad D_1=Q_3'+Q_2'Q_1.
   $$

   （4）电路图（各 $D$ 端按上述驱动方程由门电路产生）：

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-with-answers-fig-12.svg" alt="图 12" /></div>
