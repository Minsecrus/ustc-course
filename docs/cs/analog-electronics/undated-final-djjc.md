---
title: "电子技术基础期末试卷（年份不详）"
---

# 电子技术基础期末试卷（年份不详）

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/pdf/undated-final-djjc.pdf) · [⬇️ 下载 PDF（76 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/analog-electronics/pdf/undated-final-djjc.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/latex/undated-final-djjc/undated-final-djjc.tex) · [🗂️ 原合集（第 13-14 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/raw/electronics-fundamentals-1-collection-2007-2013.pdf)

</div>

1. **简答：**（每小题 4 分，共 24 分）

   1. PN 结的最基本特性是什么？
   2. BJT 的三个工作区分别是什么？
   3. BJT 在放大电路中的三种组态，带负载能力最强的为什么组态？$V_o$ 与 $V_i$ 的相位关系为反相的是什么组态？
   4. 差分放大电路的共模抑制比 $K_{\mathrm{CMR} }$ 如何定义？
   5. 什么叫负反馈？
   6. 集成运算放大器中“虚短”的概念是什么？

2. 电路如图 1 所示，二极管的导通电压 $U_D = 0.7\,\mathrm{V}$，则图 1 中 $\mathrm{D}1$ 和 $\mathrm{D}2$ 的工作状态是导通还是截止？并求出输出电压值 $U_o$。（10分）

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-djjc-fig-01.svg" alt="图 1" /></div>

   图 1

3. BJT 放大电路中，测得三个电极 A、B、C 对地电位分别为 $12\,\mathrm{V}$、$12.7\,\mathrm{V}$、$15\,\mathrm{V}$，试分析 A、B、C 中哪个是基极、发射极、集电极，并说明此 BJT 是 NPN 管还是 PNP 管？（10分）

4. 电路如图 2（a）所示，该电路的交、直流负载线绘于图 2（b）中，试求：（1）电源电压 $V_{CC}$，静态电流 $I_{BQ}$、$I_{CQ}$ 和管压降 $V_{CEQ}$ 的值，（2）电阻 $R_c$ 的值。（10分）

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-djjc-fig-02.svg" alt="图 2" /></div>

   （a）

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-djjc-fig-03.svg" alt="图 3" /></div>

   （b）

   图 2

5. 图 3 中所示的电路是能稳定静态工作点的射极偏置电路，若已知：$V_{CC} = 12\,\mathrm{V}$，$R_{b2} = 3\,\mathrm{k}\Omega$，$R_c = 2\,\mathrm{k}\Omega$，$R_e = 1\,\mathrm{k}\Omega$，三极管为硅管，$\beta = 50$，欲使 $V_{CE} = 6\,\mathrm{V}$，问基极上偏流电阻 $R_{b1}$ 应取多大？此时的 $I_B$ 和 $I_C$ 各为多少？（15分）

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-djjc-fig-04.svg" alt="图 4" /></div>

   图 3

6. 电路如图 4 所示，所有晶体管均为硅管，$\beta$ 均为 $100$，$r_{bb'} = 200\,\Omega$，静态时 $|U_{BEQ}| \approx 0.6\,\mathrm{V}$。试求：

   - (1) 静态 $T_1$ 管、$T_2$ 管和 $T_3$ 管的集电极电流 $I_{C1}$、$I_{C2}$、$I_{C3}$；
   - (2) 若静态时 $U_o = 0$，求电路的输入电阻 $R_i$、输出电阻 $R_o$ 和电压增益 $\dot{A}_u = \dot{U}_o / \dot{U}_i$。（15分）

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-djjc-fig-05.svg" alt="图 5" /></div>

   图 4
**（注：原试卷图 4 中未标注各元器件标号及参数值。）**
7. 请用运算放大器分别设计一个同相放大器和一个反相放大器，要求（1）同相放大器 $U_o = 5 U_i$，反馈电阻 $R_f$ 选取 $20\,\mathrm{k}\Omega$。（2）反相放大器 $U_o = -10 U_i$，反馈电阻 $R_f$ 选取 $20\,\mathrm{k}\Omega$。试按要求画出电路图并求出相关电阻的阻值。（16分）
