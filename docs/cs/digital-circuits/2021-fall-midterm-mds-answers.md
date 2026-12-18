---
title: "2021 年秋季学期模拟与数字电路期中试卷参考解答"
---

# 2021 年秋季学期模拟与数字电路期中试卷参考解答

<div class="exam-links">

阅读：[试题](/cs/digital-circuits/2021-fall-midterm-mds) / **答案** / [试题+答案](/cs/digital-circuits/2021-fall-midterm-mds-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/pdf/2021-fall-midterm-mds-answers.pdf) · [⬇️ 下载 PDF（106 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/digital-circuits/pdf/2021-fall-midterm-mds-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/latex/2021-fall-midterm-mds/2021-fall-midterm-mds.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/raw/2021-fall-midterm-mds-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/raw/2021-fall-midterm-mds-2.docx) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/raw/2021-fall-midterm-mds-3.pdf)

</div>

1. （答案说明：本答案是同学们考后通过抄在手上等方法共同记忆下来的，或为当中该题满分者的答案，难免有偏差，仅供参考。）

   二进制：11001010.0，八进制：321.1，十六进制：CA.2。

2. $X=(0101)_{\text{补} }$，$Y=(0111)_{\text{补} }$，$X+Y=(1101)_{\text{补} }=3$，溢出；$X-Y=(1110)_{\text{补} }=-2$，不溢出。

3. 1）真值表略。

   2）$L=\sum m(2,4,5,6)=\prod M(0,1,3,7)$。

   3）$\overline{L}=(\overline{A}+B)(\overline{B}+C)$，注意是求 $L$ **反函数**的最简**或与**式。

4. $A\overline{B}C+B\overline{C}$。

5. 略。

6. 电路为摩尔（Moore）型。画真值表有 3 分。注意两个触发器的 CP 端。

7. 

   $$
   \begin{aligned}
   Q_1^{n+1}&=\overline{X}\,\overline{Q_1^n}\,Q_0^n+XQ_1^n\overline{Q_0^n},\\
   Q_0^{n+1}&=\overline{X}\,\overline{Q_1^n}\,\overline{Q_0^n}+XQ_1^n\overline{Q_0^n},\\
   Y&=XQ_1^nQ_0^n.
   \end{aligned}
   $$

8. 

   | $a_3$ | $b_3$ | $e$ | $e_3$ | $f$ | $y_3$ | $y_2\sim y_0$ | $s$ | $m_3$ | $n_3$ | $v$ |
   | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
   | 0 | 0 | \multirow{2}{*}{$|a|+|b|$} | \multirow{2}{*}{x} | \multirow{6}{*}{\shortstack{$+1$ |  |  |  |  |  |  |
   | $|c|$} } | 0 | $e_2\sim e_0$ | 0 | 0 | x | \multirow{2}{*}{$e_3$} |  |  |  |  |
   | 1 | 1 |  |  |  | 1 | $e_2\sim e_0$ | 0 | 1 | x |  |
   | \multirow{2}{*}{0} | \multirow{2}{*}{1} | \multirow{4}{*}{\shortstack{$+2$ |  |  |  |  |  |  |  |  |
   | $|a|-|b|$} } | 0 |  | 0 | $e_2\sim e_0$ | 0 | 0 | x | \multirow{4}{*}{0} |  |  |
   |  |  |  | 1 |  | 1 | $f_2\sim f_0$ | 1 | x | 1 |  |
   | \multirow{2}{*}{1} | \multirow{2}{*}{0} |  | 0 |  | 1 | $e_2\sim e_0$ | 0 | 1 | x |  |
   |  |  |  | 1 |  | 0 | $f_2\sim f_0$ | 1 | x | 0 |  |

   卡诺图化简略，$s$、$m_3$、$n_3$、$v$ 各 1 分。参考电路如下：

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-midterm-mds-answers-fig-01.svg" alt="图 1" /></div>

   **附：最后一题讲解**

   给定两个加法器（普通 4 位二进制加法器）和一个 4 位二选一选择器，设计电路，实现 4 位原码的加法器（尽可能少的门电路）。设两个输入分别为 $x_3x_2x_1x_0$ 和 $y_3y_2y_1y_0$。

   **方法一：**

   思路：第一个加法器 ADD(1) 计算 $|x|-|y|$，那么我们就可以根据第一个加法器的计算结果判断出 $|x|$ 和 $|y|$ 谁大谁小。经过第一个加法器后，我们掌握的信息仅仅是 $|x|-|y|$ 计算结果的补码形式，我们还需要解决的问题有两个：

   1. **如何将 $|x|-|y|$ 的补码形式转化为原码形式；**
   2. **如何计算 $|x|+|y|$（因为本质上来讲计算 $|x|-|y|$ 是为了解决异号的情况，而计算 $|x|+|y|$ 是为了解决同号的情况）。**

   由于我们已经运用了一个加法器 ADD(1) 了，上述问题**“只能通过”**一个加法器 ADD(2) 来实现。

   首先我们考虑面临的问题结构（**本质上来讲，我们所面临的问题是由两个分支问题构成的**）：如果“为了解决 $|x|-|y|$ 的补码形式转化为原码形式”这个分支问题，我们应该对 ADD(2) 的输入有一种设置方式；如果“为了解决计算 $|x|+|y|$”这个分支问题，我们应该对 ADD(2) 的输入有另外一种设置方式。或者说，它如果用 C 语言来表示的话，会是这样子的形式：

   blue!60!black
   if(x 和 y 异号)  //此时我们需要的信息是 $|x|-|y|$  

   #伪代码：解决 $|x|-|y|$ 的补码形式转化为原码形式;  

   else if(x 和 y 同号)  //此时我们需要的信息是 $|x|+|y|$  

   #伪代码：解决计算 $|x|+|y|$;

   面对将一个数字电路设置成类似如上 C 程序的分支情形，是不需要紧张的。利用如下语句：

   **一个变量 $z$（可以是 $n$ 位二进制数），在某个条件 control 成立时，$z$ 等于 $x$；在这个条件 control 不成立时，$z$ 等于 $y$，则可以把 $z$ 写成如下形式**

   $$
   z=\mathit{control}\,x+\overline{\mathit{control} }\,y
   $$

   进一步，我们把变量 $z$ 理解成我们对第二个加法器的输入设置方式，$x$ 是针对“解决 $|x|-|y|$ 的补码形式转化为原码形式”的设置方式，$y$ 是针对“解决计算 $|x|+|y|$”的设置方式，条件 control 自然就是“$x$ 和 $y$ 同号”。

   m{3} 什么时候为 0？“$x_3==0$ 且 $\mf{3}==0$”或“$x_3==1$ 且 $\mf{3}==1$”。怎么改写成布尔表达式呢？

   **&& 改写成 $\cdot$，|| 改写成 $+$，$A==1$ 改写成 $A$，$A==0$ 改写成 $\overline{A}$。**

   于是 $\Rightarrow \Iv{m}{3}=\overline{x_3}\,\overline{\mf{3} }+x_3\,\mf{3}$。

   $\mathit{control}=x_3y_3+\overline{x_3}\,\overline{y_3}$，当且仅当 $x$ 和 $y$ 同号时为 1。电路如下：

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-midterm-mds-answers-fig-02.svg" alt="图 2" /></div>

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-midterm-mds-answers-fig-03.svg" alt="图 3" /></div>

   **方法二：**

   思路：**第一个加法器 ADD(1) 处理同号的情况，第二个加法器 ADD(2) 处理异号的情况。**请大家结合“**if-else 分支语句在数字电路中实现的思想**”自己尝试一下。
