---
title: "2019 年秋季学期模拟与数字电路期末试卷（回忆版）"
---

# 2019 年秋季学期模拟与数字电路期末试卷（回忆版）

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/pdf/2019-fall-final-mds.pdf) · [⬇️ 下载 PDF（57 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/digital-circuits/pdf/2019-fall-final-mds.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/latex/2019-fall-final-mds/2019-fall-final-mds.tex) · [🗂️ 原合集（第 3 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/raw/analog-digital-circuits-recall-2017-2022.pdf)

</div>

1. 给出一计数器的状态转换图与计数器引脚功能定义，画出计数器的外围电路。（复位和置数都是异步的）

   （据回忆者补充：即利用给定的二进制计数芯片设计一个模 6 的计数器，题中给出了状态转换图，其中状态并不是依次递增 1 的。）

2. Verilog 代码阅读（FSM 的 Verilog 描述）。

   - (1) c 和 s 分别有什么用（回忆原文：c 下降沿触发时钟信号，r 上升沿触发复位信号）；
   - (2) 画出 FSM 状态转换图；
   - (3) FSM 运行到 S3 时 n 中的值为多少（input d[7] 中 1 的个数）。

   （据回忆者补充：题中代码有一个线网 z 没有定义。）

3. 用 D 触发器、2-4 线译码器实现一个可编程寄存器，用于逐次比较型 ADC 的计数器。

4. 考察积分电路 + 传输门 + T 触发器。

   （据回忆者补充：一个触发器 + 传输门 + 运放的电路，涉及积分电路、虚短和传输门的工作原理，题目要求画出输出波形。）

5. 实现一个 FSM（一共六个状态，已不能化简），根据状态转移图画出状态表，写出 FSM 三个输出端口的激励方程（$Q_2$ 要求使用 T 触发器，$Q_1Q_0$ 使用 D 触发器），并画出门级电路图。

6. 根据 MOS 管电路图写出电路的功能，输入限制。（回忆原文：两个与非门 $C=\overline{AD}$，$D=\overline{BC}$，功能为低电平有效 SR 锁存器，限制为 $A$、$B$ 不同时为 0）

7. 等压降模型二极管，根据 $v_i$ 画出 $v_o$。

8. 三极管放大电路，画出交流、直流电路，分析静态工作点，计算 $R_i$、$R_o$、$A_v$，写出电容的作用。（和书上的不太一样）

9. 理想运放，分析电路功能，画出电压特性曲线（考察迟滞比较器，加了一个稳压二极管用于输出端限幅）。
