---
title: "2021 年秋季学期数字逻辑电路期末试卷（A 卷）参考解答"
---

# 2021 年秋季学期数字逻辑电路期末试卷（A 卷）参考解答

<div class="exam-links">

阅读：[试题](/cs/digital-circuits/2021-fall-final) / **答案** / [试题+答案](/cs/digital-circuits/2021-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/pdf/2021-fall-final-answers.pdf) · [⬇️ 下载 PDF（81 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/digital-circuits/pdf/2021-fall-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/latex/2021-fall-final/2021-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/raw/2021-fall-final.pdf)

</div>

## 一、逻辑函数化简与变换（本题 12 分）

（1）（2）卡诺图如下（左为 $Y_1'$，右为 $Y_2$）：

<div class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-answers-fig-01.svg" alt="图 1" /></div>

<div class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-answers-fig-02.svg" alt="图 2" /></div>

（1）$Y_1'=A'B'C'+BD+AD$，故

$$
Y_1=(A'B'C'+BD+AD)'.
$$

（2）$Y_2=A'B'+AD'+A'D$.

（3）$Y_1\oplus Y_2=\sum m(0,1,4,5,6,7)+d(3,9,10)$ （$Y_1'$ 与 $Y_2$ 相同项）。

## 二、组合电路分析与设计（每题 10 分，共 20 分）

1. （1）

   $$
   \begin{aligned}
   Y &= \big((A+B+C)\cdot(ABC)'\big)'\\
     &= ABC+(A+B+C)'\\
     &= ABC+A'B'C'.
   \end{aligned}
   $$

   （2）波形图原卷仅草绘、未画完整（略）。电路功能：检验 $A$、$B$、$C$ 输入是否一致，一致则 $Y=1$。

2. （1）真值表：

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

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-answers-fig-03.svg" alt="图 3" /></div>

## 三、时序电路分析与设计（每题 14 分，共 28 分）

1. 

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

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-answers-fig-04.svg" alt="图 4" /></div>

   无效状态 110、111 均能进入有效循环，电路可自启动。

2. （1）状态转换表：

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

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-answers-fig-05.svg" alt="图 5" /></div>

## 四、简答题（每题 8 分，共 24 分）

1. 如图：$EP$、$ET$ 及 $D_0$、$D_1$、$D_3$ 接 1，$D_2$ 接 0，$R_D'$ 接 1；$Q_3$ 经非门后与 $Q_2$ 一起接入与非门，其输出接 $LD'$（即 $LD'=(Q_3'Q_2)'$）；$C$ 端为进位信号输出端。

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-answers-fig-06.svg" alt="图 6" /></div>

2. （记图 6（a）中或非门输出为 $X$，三个 MOS 管自上而下为 $T_1$、$T_2$、$T_3$；图 6（b）中 TG 输出端为 $X$。）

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

3. 

   $$
   \begin{cases}
   Q_1^*=AQ_1'+1'Q_1=AQ_1', & R_D'=Q_2'\\[2pt]
   Q_2^*=Q_1Q_2'+1'Q_2=Q_1Q_2', & R_D'=A
   \end{cases}
   $$

   （$CLK$ 下降沿触发。）波形如下：

   <div class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-answers-fig-07.svg" alt="图 7" /></div>

## 五、综合题（本题 16 分）

（1）$v_{I1}$、$v_{O1}$、$v_{O2}$ 波形如下：

<div class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-answers-fig-08.svg" alt="图 8" /></div>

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

<div class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-answers-fig-09.svg" alt="图 9" /></div>

$$
T_{\text{总} } = 8T = 1.6\,\mathrm{ms}
$$
