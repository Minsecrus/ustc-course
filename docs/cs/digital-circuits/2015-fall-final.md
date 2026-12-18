---
title: "2015 年秋季学期数字逻辑电路期末试卷（A 卷）"
---

# 2015 年秋季学期数字逻辑电路期末试卷（A 卷）

<div class="exam-links">

阅读：**试题** / [答案](/cs/digital-circuits/2015-fall-final-answers) / [试题+答案](/cs/digital-circuits/2015-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/pdf/2015-fall-final.pdf) · [⬇️ 下载 PDF（75 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/digital-circuits/pdf/2015-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/latex/2015-fall-final/2015-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/raw/2015-fall-final.pdf)

</div>

## 一、填空题（每空 1 分，共 18 分）

1. 十进制数 95.73 对应的 8421BCD 码为[4cm]。

2. 逻辑函数式中的无关项是 项和 项的统称。

3. 触发器按触发方式可分为 触发器、 触发器和 触发器；其中 触发器抗干扰能力最强。

4. 函数 $F=AB+BC+AC$ 和 $G=\overline{A}\,\overline{B}+\overline{B}\,\overline{C}+\overline{A}\,\overline{C}$ 之间的逻辑关系是[4cm]。

5. 单稳态触发器的主要用途是、、。

6. 若 $A$ 是逻辑变量，则 $A\oplus 1=$。

7. 256K$\times$16 位的 RAM 芯片，其地址线是[2cm]条，数据线是[2cm]条。

8. 石英晶体多谐振荡器的输出脉冲频率取决于[5cm]。

9. 三态门能够输出的三种状态是、 和。

## 二、简答题（共 50 分）

1. （6 分）将十进制数 465.375 转换为二进制数和十六进制数。

2. （6 分）用公式化简法将函数 $F=((XY)'((X\oplus Y)Z)')'$ 化简为最简与或式。

3. （6 分）试用卡诺图法将下列函数化简为最简与或式：

   $$
   F=A'D'+AB'C'+B'C'D+A'B'D,\qquad \text{约束条件：}AB+AC=0
   $$

4. （6 分）什么是组合逻辑电路中的竞争—冒险现象？有哪些方法可以消除竞争—冒险现象？

5. （6 分）CMOS 电路如下图所示，试分析其功能。

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-fig-01.svg" alt="图 1" /></div>

6. （6 分）如图所示的主从 JK 触发器电路中，已知 $CLK$ 和 $A$ 的电压波形如图所示，试画出 $Q$ 端对应的电压波形。设触发器的初始状态为 $Q=0$。

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-fig-02.svg" alt="图 2" /></div>

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-fig-03.svg" alt="图 3" /></div>

7. （8 分）用置数法将两片 74160（同步 10 进制计数器）接成 37 进制计数器。74160 的功能表如下表所示，74160 的框图如下图所示。

   | $CLK$ | $R_D'$ | $LD'$ | $EP$ | $ET$ | 工作状态 |
   | --- | --- | --- | --- | --- | --- |
   | $\times$ | 0 | $\times$ | $\times$ | $\times$ | 置零 |
   | $\uparrow$ | 1 | 0 | $\times$ | $\times$ | 预置数 |
   | $\times$ | 1 | 1 | 0 | 1 | 保持 |
   | $\times$ | 1 | 1 | $\times$ | 0 | 保持（但 $C=0$） |
   | $\uparrow$ | 1 | 1 | 1 | 1 | 计数 |

   74160 功能表

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-fig-04.svg" alt="图 4" /></div>

8. （6 分）如下图所示为用 555 定时器接成的电路，$v_{CO}$ 为输入，$v_O$ 为输出，试分析该电路功能。

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-fig-05.svg" alt="图 5" /></div>

## 三、设计题（共 32 分）

1. （14 分）设 A、B、C 为保密锁的 3 个按键，当 A 键单独按下时，锁既不打开也不报警；只有当 A、B、C 或者 A、B 或者 A、C 分别同时按下时，锁才能被打开，当不符合上述组合状态时，将发出报警信息，请设计此保密锁的逻辑电路。

   （1）求该逻辑电路的最简与或式；（2）用与非门实现该电路；（3）用 4 选 1 的数据选择器实现该电路。4 选 1 数据选择器的框图如下图所示，在 $S'=0$ 时输出的逻辑函数式为：$Y=A_1'A_0'D_0+A_1'A_0D_1+A_1A_0'D_2+A_1A_0D_3$。

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-fig-06.svg" alt="图 6" /></div>

2. （18 分）某计数器的输出波形如下图所示。（1）试确定该计数器的计数循环中有几个状态？（2）列出状态转换表、画出状态转换图。（3）若使用 D 触发器实现该计数器，写出驱动方程。（4）画出计数器电路图。

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-fig-07.svg" alt="图 7" /></div>
