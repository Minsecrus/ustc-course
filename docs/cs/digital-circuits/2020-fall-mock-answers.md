---
title: "2020 年秋季学期数字逻辑电路期末模拟试卷参考解答"
---

# 2020 年秋季学期数字逻辑电路期末模拟试卷参考解答

<div class="exam-links">

阅读：[试题](/cs/digital-circuits/2020-fall-mock) / **答案** / [试题+答案](/cs/digital-circuits/2020-fall-mock-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/pdf/2020-fall-mock-answers.pdf) · [⬇️ 下载 PDF（83 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/digital-circuits/pdf/2020-fall-mock-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/latex/2020-fall-mock/2020-fall-mock.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/raw/2020-fall-mock.pdf)

</div>

## 一、简答题

1. 考点：二进制补码计算（重点考察易错点——补码长度的选择）。

   答案略。

2. 考点：公式法化简（注意逻辑函数化简题目是否有指定方法）。

   $$
   Y=A+B'C+BD'
   $$

3. 考点：含无关项的逻辑函数化简（使用卡诺图法，注意无关项在逻辑函数化简中的应用）。

   $$
   Y=B'D+BC
   $$

4. 考点：逻辑函数式不同表达形式之间的转换（这类题目可能直接考察，也可能在组合逻辑电路设计问题中出现）。

   1) $Y=\bigl((A(BC)')'\bigr)'$

   2) $Y=\bigl((C+D)'\bigr)'$

   图略。

5. 考点：CMOS 门电路电路图识图（考察分块分析，其中还考察了传输门结构）。

   $$
   Y=A\oplus B
   $$

6. 考点：存储器实现逻辑函数、存储器数据表、存储器矩阵点阵图。

   数据表：

   | \multicolumn{4}{c|}{地址} | \multicolumn{4}{c||}{数据} | \multicolumn{4}{c|}{地址} | \multicolumn{4}{c}{数据} |  |  |  |  |  |  |  |  |  |  |  |  |
   | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
   | $A_3$ | $A_2$ | $A_1$ | $A_0$ | $D_3$ | $D_2$ | $D_1$ | $D_0$ | $A_3$ | $A_2$ | $A_1$ | $A_0$ | $D_3$ | $D_2$ | $D_1$ | $D_0$ |
   | $(A$ | $B$ | $C$ | $D)$ | $(Y_1$ | $Y_2$ | $Y_3$ | $Y_4)$ | $(A$ | $B$ | $C$ | $D)$ | $(Y_1$ | $Y_2$ | $Y_3$ | $Y_4)$ |
   | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 1 |
   | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
   | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 0 | 1 | 0 | 1 | 1 |
   | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 |
   | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
   | 0 | 1 | 0 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 0 | 1 | 0 | 1 |
   | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
   | 0 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 1 |

   点阵图：

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2020-fall-mock-answers-fig-01.svg" alt="图 1" /></div>

- **6.** 考点：触发器电路波形图绘制（主要考察：触发器识别、触发器逻辑功能、触发器触发方式）。

  <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2020-fall-mock-answers-fig-02.svg" alt="图 2" /></div>

- **7.** 考点：任意进制计数器构造（可控进制实现、进位输出如何获得）。

  <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2020-fall-mock-answers-fig-03.svg" alt="图 3" /></div>

## 二、分析题

1. 考点：组合逻辑电路分析、逻辑功能描述。

   控制端 $Z=0$ 电路工作，$Z=1$ 电路不工作.

   $Z=0$（工作）时逻辑功能：$\mathit{COMP}=0$ 输出原码，$\mathit{COMP}=1$ 输出对十进制数 9 取补码.

2. 考点：时序逻辑电路分析、Mealy 型电路和 Moore 型电路的概念、自启动分析、逻辑功能描述。

   Mealy 型电路. 因为输出不仅取决于存储电路，也取决于输入.

   状态转换表（表中为 $Q_1^*Q_2^*Q_3^*/Y$）：

   | \diagbox[width=6em]{$A$}{$Q_1Q_2Q_3$} | 000 | 001 | 010 | 011 | 100 | 101 | 110 | 111 |
   | --- | --- | --- | --- | --- | --- | --- | --- | --- |
   | 0 | 001/0 | 010/0 | 011/0 | 000/1 | 000/0 | 010/0 | 010/0 | 000/1 |
   | 1 | 001/0 | 010/0 | 011/0 | 100/0 | 000/1 | 010/1 | 010/1 | 100/1 |

   状态转换图：

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2020-fall-mock-answers-fig-04.svg" alt="图 4" /></div>

   逻辑功能描述：$A=0$ 是四进制计数器，$A=1$ 是五进制计数器.

## 三、设计题

1. 考点：基于中规模逻辑器件的组合逻辑电路设计、补码的概念。

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2020-fall-mock-answers-fig-05.svg" alt="图 5" /></div>

2. 考点：时序逻辑电路设计，逻辑抽象——对题目的理解。

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2020-fall-mock-answers-fig-06.svg" alt="图 6" /></div>
