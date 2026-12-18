---
title: "2021 年秋季学期电子技术基础期末试卷参考解答"
---

# 2021 年秋季学期电子技术基础期末试卷参考解答

<div class="exam-links">

阅读：[试题](/cs/analog-electronics/2021-fall-final) / **答案** / [试题+答案](/cs/analog-electronics/2021-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/pdf/2021-fall-final-answers.pdf) · [⬇️ 下载 PDF（82 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/analog-electronics/pdf/2021-fall-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/latex/2021-fall-final/2021-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/raw/2021-fall-final.pdf)

</div>

1. （原卷为手写解答，标注“仅供参考”。）中间节点电位记为 $U_1$（以下方节点为参考点）：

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

2. 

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

3. $\dot U_{\mathrm{S1} }=8\,\mathrm{V}$，$\dot U_{\mathrm{S2} }=3\,\mathrm{V}$。戴维南等效（原卷手绘示意图）：

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-answers-fig-01.svg" alt="图 1" /></div>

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

4. 两输入端电位均记为 $U_x$：

   $$
   \begin{cases}
   \dfrac{U_1-U_x}{R_2}=\dfrac{U_x-U_2}{R_1}\\[3mm]
   \dfrac{U_o-U_x}{R_2}=\dfrac{U_x-0}{R_1}
   \end{cases}
   \quad\Longrightarrow\quad
   U_x=\frac{R_1U_1+R_2U_2}{R_1+R_2},\qquad
   U_o=\frac{R_1U_1+R_2U_2}{R_1}.
   $$

5. （1）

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

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-answers-fig-02.svg" alt="图 2" /></div>

6. （1）小信号等效电路：

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-answers-fig-03.svg" alt="图 3" /></div>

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

7. （1）$Z=AB+BC+AC$

   （2）$Z=\big((AB)'(BC)'(AC)'\big)'$，图略。

   （3）

   $$
   \begin{aligned}
   Y&=A_1'A_0'D_0+A_1'A_0D_1+A_1A_0'D_2+A_1A_0D_3,\\
   Z&=A'B'\cdot0+A'B\cdot C+AB'\cdot C+AB\cdot1 .
   \end{aligned}
   $$

   $\therefore$ 令 $Y=Z$，$D_0=0$，$D_1=D_2=C$，$D_3=1$。接法如下（原卷标注于图 (b)）：

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-answers-fig-04.svg" alt="图 4" /></div>

8. 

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

9. 原卷解答为手绘电路图，重绘如下：

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-answers-fig-05.svg" alt="图 5" /></div>

10. （1）状态方程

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

    <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-answers-fig-06.svg" alt="图 6" /></div>

    （2）图略，记得画 $\mathit{CLK}$ 和输出 $Y$。
