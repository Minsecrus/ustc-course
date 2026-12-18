---
title: "2023 年春季学期电路基本理论期末试卷"
---

# 2023 年春季学期电路基本理论期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/circuit-theory/pdf/2023-spring-final.pdf) · [⬇️ 下载 PDF（74 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/circuit-theory/pdf/2023-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/circuit-theory/latex/2023-spring-final/2023-spring-final.tex) · [🗂️ 原合集（第 21-26 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/circuit-theory/raw/circuit-theory-collection-2018-2025.pdf)

</div>

## 一、填空题（每空 3 分，共 24 分）

1. 电路如图 1-1 所示，已知 $I_1=2\,\mathrm{A}$，$I_2=1\,\mathrm{A}$。则电阻 $R=$；电压源 $U_S=$

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2023-spring-final-fig-01.svg" alt="图 1" /></div>

2. 电路如图 1-2 所示，端口等效电感 $L_{eq}=$

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2023-spring-final-fig-02.svg" alt="图 2" /></div>

3. 电路如图 1-3 所示，已知电压源振幅相量 $\dot U_{\mathrm{mS} }=10\angle 0^\circ\,\mathrm{V}$，则电流表 A 的读数为

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2023-spring-final-fig-03.svg" alt="图 3" /></div>

4. 电路如图 1-4 所示，已知 $u_S(t)=10\sqrt{2}\cos(2500t+15^\circ)\,\mathrm{V}$，当 $C=8\,\si{\micro F}$ 时，电阻 $R$ 消耗的功率达到最大，其值为 $P_{\max}=100\,\mathrm{W}$，此时电感 $L=$；电路的品质因数 $Q=$

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2023-spring-final-fig-04.svg" alt="图 4" /></div>

5. 电路如图 1-5 所示，已知 $i_L(0)=0$，电压源 $u_S(t)=10e^{-100t}\varepsilon(t)\,\mathrm{V}$。则 $t=0.01\,\mathrm{s}$ 时电感储存的磁场能量是

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2023-spring-final-fig-05.svg" alt="图 5" /></div>

6. 电路如图 1-6 所示，已知网络 $N$ 内仅含线性电阻，在图(a)中开路电压 $U_1=6\,\mathrm{V}$，$U_2=2\,\mathrm{V}$；则在图(b)中电压 $U_3=$

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2023-spring-final-fig-06.svg" alt="图 6" /></div>

## 二、计算题（共 76 分）

1. （10 分）电路如图 2-1 所示，求电压 $u_1$ 和 $u_2$。

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2023-spring-final-fig-07.svg" alt="图 7" /></div>

2. （10 分）电路如图 2-2 所示，已知电压源有效值相量 $\dot U_S=6\angle 0^\circ\,\mathrm{V}$，电流源有效值相量 $\dot I_S=(4+\mathrm{j}2)\,\mathrm{A}$。求电流 $\dot I_1$、$\dot I_2$ 和 $\dot I_3$。

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2023-spring-final-fig-08.svg" alt="图 8" /></div>

3. （12 分）电路如图 2-3 所示，求二端口网络的 $Z$ 参数和 $Y$ 参数方程。

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2023-spring-final-fig-09.svg" alt="图 9" /></div>

4. （12 分）电路如图 2-4 所示，电路原处于稳态，$t=0$ 时开关 $S$ 由位置 1 合向位置 2，求换路后电容电压 $u_C$ 和电流 $i_1$ 的变化规律。

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2023-spring-final-fig-10.svg" alt="图 10" /></div>

5. （16 分）正弦稳态电路如图 2-5 所示，已知 $i_S(t)=5\sqrt{2}\cos(2\times 10^6t)\,\mathrm{mA}$。求 $R$、$L$ 为何值时电阻 $R$ 可获得最大功率，求出此最大功率。

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2023-spring-final-fig-11.svg" alt="图 11" /></div>

6. （16 分）电路如图 2-6 所示，网络 $N$ 是线性无独立源网络。在图(a)电路中，以电压 $u$ 为输入，电流 $i$ 为输出时，它的单位冲激响应 $i(t)=(3e^{-5t}+4e^{-4t})\varepsilon(t)\,\mathrm{A}$。今在网络 $N$ 的 a,b 端接上 $R$ 和 $C$，如图（b）所示。

   - (1) 规定 $i_1$ 为输入，$u_1$ 为输出，若 $i_1(t)=20\sqrt{2}\cos t\,\mathrm{A}$，求正弦稳态响应 $u_1(t)$；
   - (2) 规定 $u_1$ 为输入，$i_1$ 为输出，若 $u_1=10\,\mathrm{V}$，求直流稳态响应 $i_1$。

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2023-spring-final-fig-12.svg" alt="图 12" /></div>
