---
title: "2022 年春季学期电路基本理论期末试卷"
---

# 2022 年春季学期电路基本理论期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/circuit-theory/pdf/2022-spring-final.pdf) · [⬇️ 下载 PDF（71 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/circuit-theory/pdf/2022-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/circuit-theory/latex/2022-spring-final/2022-spring-final.tex) · [🗂️ 原合集（第 15-20 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/circuit-theory/raw/circuit-theory-collection-2018-2025.pdf)

</div>

## 一、填空题（每空 3 分，共 24 分）

1. 电路如图 1-1 所示，已知电压 $u_1=30\,\mathrm{V}$，则电阻 $R_1=$。

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2022-spring-final-fig-01.svg" alt="图 1" /></div>

   图 1-1

2. 电路如图 1-2 所示，网络 $N$ 为线性含源电阻网络，已知 $u_S=10\,\mathrm{V}$ 时，$u=3\,\mathrm{V}$；$u_S=20\,\mathrm{V}$ 时，$u=4\,\mathrm{V}$。求当 $u_S=40\,\mathrm{V}$ 时，$u=$。

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2022-spring-final-fig-02.svg" alt="图 2" /></div>

   图 1-2

3. 电路如图 1-3 所示，已知自感 $L_1=L_2=1.5\,\mathrm{mH}$，互感 $M=0.5\,\mathrm{mH}$。则端口等效电感 $L_{ab}=$，互感元件的耦合系数 $k=$。

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2022-spring-final-fig-03.svg" alt="图 3" /></div>

   图 1-3

4. 电路如图 1-4 所示，列出理想变压器时域形式的端口电压电流方程：

   [8cm]

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2022-spring-final-fig-04.svg" alt="图 4" /></div>

   图 1-4

5. 电路如图 1-5 所示，已知一阶 $RC$ 电路的零输入响应 $u=8e^{-t/\tau}\,\mathrm{V},\ t\geq 0$；$i=20e^{-t/\tau}\,\mu\mathrm{A},\ t>0$；电容的初始储能为 $16\,\mu\mathrm{J}$。则该电路的时间常数 $\tau=$。

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2022-spring-final-fig-05.svg" alt="图 5" /></div>

   图 1-5

6. 电路如图 1-6 所示，已知电压源 $u_S(t)=10\sqrt{2}\cos 1000t\,\mathrm{V}$，若改变电阻 $R_L$ 时，电流 $i$ 不变，则电容 $C=$，电流 $i=$[4cm]。

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2022-spring-final-fig-06.svg" alt="图 6" /></div>

   图 1-6

## 二、计算题（共 76 分）

1. （12 分）电路如图 2-1 所示，求各独立电源发出的功率。

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2022-spring-final-fig-07.svg" alt="图 7" /></div>

   图 2-1

2. （12 分）电路如图 2-2 所示，已知电压源有效值相量 $\dot U_S=4\angle 0^\circ\,\mathrm{V}$。求电压源发出的有功功率。

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2022-spring-final-fig-08.svg" alt="图 8" /></div>

   图 2-2

3. （12 分）电路如图 2-3 所示，（1）画出电路的相量模型；（2）求网络函数 $H(\mathrm{j}\omega)=\dot U_2/\dot U_1$；（3）若 $u_1(t)=10\sqrt{2}\cos 2t\,\mathrm{V}$，求正弦稳态响应 $u_2(t)$。

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2022-spring-final-fig-09.svg" alt="图 9" /></div>

   图 2-3

4. （15 分）电路如图 2-4 所示，（1）求图(a)一端口网络的戴维南等效电路；（2）若将图(a)与图(b)接在一起，已知 $C=0.1\,\mathrm{F}$，$L=1\,\mathrm{H}$，求电容、电感在直流稳态时各自储存的能量。

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2022-spring-final-fig-10.svg" alt="图 10" /></div>

   图 2-4

5. （15 分）图 2-5 所示电路为零状态，已知 $i_S(t)=3\delta(t)\,\mathrm{A}$。（1）画出电路的复频域模型；（2）求冲激响应 $u_C(t)$ 和 $i_L(t)$。

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2022-spring-final-fig-11.svg" alt="图 11" /></div>

   图 2-5

6. （10 分）电路如图 2-6 所示，图(a)电路中，二端口网络 $N$ 内仅含线性电阻。已知输入电阻 $R_i=\left(8-\dfrac{64}{R_L+10}\right)\Omega$，$R_L$ 为任意电阻。（1）求二端口网络的 $A$ 参数；（2）若将此二端口网络接成图(b)电路，已知 $i_L(0_-)=0$，$t=0$ 时断开开关 $S$，求换路后电流 $i_L(t)$ 的变化规律。

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2022-spring-final-fig-12.svg" alt="图 12" /></div>

   图 2-6
