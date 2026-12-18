---
title: "2020 年秋季学期数字逻辑电路期末模拟试卷"
---

# 2020 年秋季学期数字逻辑电路期末模拟试卷

<div class="exam-links">

阅读：**试题** / [答案](/cs/digital-circuits/2020-fall-mock-answers) / [试题+答案](/cs/digital-circuits/2020-fall-mock-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/pdf/2020-fall-mock.pdf) · [⬇️ 下载 PDF（86 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/digital-circuits/pdf/2020-fall-mock.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/latex/2020-fall-mock/2020-fall-mock.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/raw/2020-fall-mock.pdf)

</div>

## 一、简答题

1. （4 分）用二进制补码列算式计算

   1. $20+17$
   2. $20-17$
   3. $-20+17$
   4. $-20-17$

2. （4 分）用公式法将

   $$
   Y=AC+B'C+BD'+CD'+A(B+C')+A'BCD'+AB'DE
   $$

   化简为最简与或式.

3. （4 分）将具有约束条件 $AB+AC=0$ 的逻辑函数

   $$
   Y=A'B'D+A'BC+B'C'D
   $$

   化简为最简与或式.

4. （4 分）将下列逻辑函数转换为指定形式，并画出全部由相应门电路构成的电路图.

   1)（与非——与非式）  $Y=A(BC)'+\bigl((AB')'+A'B'+BC\bigr)'$

   2)（或非——或非式）  $Y=\bigl((CD')'\,(BC)'(ABC)'D'\bigr)'$

5. （6 分）CMOS 电路如图所示. 试分析其功能，并用逻辑图表示.

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2020-fall-mock-fig-01.svg" alt="图 1" /></div>

6. （8 分）用 ROM 设计组合逻辑电路，产生下列一组逻辑函数

   $$
   \begin{cases}
   Y_1=A'B'C'D'+A'BC'D+AB'CD'+ABCD\\
   Y_2=A'B'CD'+A'BCD+AB'C'D'+ABC'D\\
   Y_3=A'BD+B'CD'\\
   Y_4=BD+B'D'
   \end{cases}
   $$

   将所有逻辑函数写成最小项之和形式. 列出 ROM 数据表，并画出存储矩阵的点阵图.

- **6.** （7 分）如图所示的主从结构 JK 触发器电路中，已知 CLK 和 A 的电压波形如图所示. 试画出 Q 端的波形.

  <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2020-fall-mock-fig-02.svg" alt="图 2" /></div>

  <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2020-fall-mock-fig-03.svg" alt="图 3" /></div>

- **7.** （8 分）请使用 74LS161 设计一个可控进制计数器. 当输入控制变量 $M=\mathbf{0}$ 时工作在五进制，当 $M=\mathbf{1}$ 时工作在十五进制. 标出进位输出端. 功能表如下.

  | $CLK$ | $R_D'$ | $LD'$ | $EP$ | $ET$ | \multicolumn{1}{c|}{工作状态} |
  | --- | --- | --- | --- | --- | --- |
  | $\times$ | 0 | $\times$ | $\times$ | $\times$ | 置零 |
  | $\uparrow$ | 1 | 0 | $\times$ | $\times$ | 预置数 |
  | $\times$ | 1 | 1 | 0 | 1 | 保持 |
  | $\times$ | 1 | 1 | $\times$ | 0 | 保持（但 $C=0$） |
  | $\uparrow$ | 1 | 1 | 1 | 1 | 计数 |

  <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2020-fall-mock-fig-04.svg" alt="图 4" /></div>

## 二、分析题

1. （15 分）如图所示为一种算术运算电路，请说明控制端 $Z$ 的作用，并分析 $Z=0$ 时，如图所示电路实现的逻辑功能.

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2020-fall-mock-fig-05.svg" alt="图 5" /></div>

2. （15 分）分析如图所示时序逻辑电路. 判断这一时序逻辑电路是 Mealy 型电路还是 Moore 型电路并说明理由. 写出电路的驱动方程和状态方程，列出状态转换表，画出状态转换图，检查电路能否自启动，说明电路的功能.

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2020-fall-mock-fig-06.svg" alt="图 6" /></div>

## 三、设计题

1. （10 分）试用 4 位并行加法器 74LS283 设计一个加/减运算电路. 当控制信号 $M=\mathbf{0}$ 时它将两个输入的 4 位二进制数相加，而 $M=\mathbf{1}$ 时它将两个输入的 4 位二进制数相减. 两数相加的绝对值不大于 15. 允许附加必要的门电路.

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2020-fall-mock-fig-07.svg" alt="图 7" /></div>

2. （15 分）三相六拍步进电机电动机. 绕组 $A$、$B$、$C$ 导通用 $\mathbf{1}$ 表示，截止用 $\mathbf{0}$ 表示. 方向控制信号 $M=\mathbf{1}$ 时电机正转，$M=\mathbf{0}$ 时，电机反转. 正转的时候三相绕组导通顺序为：$A\to AB\to B\to BC\to C\to CA\to A$. 根据题意，请列出状态转换表，并采用 D 触发器设计三相六拍步进电动机控制电路.
