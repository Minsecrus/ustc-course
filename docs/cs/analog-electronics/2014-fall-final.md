---
title: "2014 年秋季学期线性电子线路期末试卷（A 卷）"
---

# 2014 年秋季学期线性电子线路期末试卷（A 卷）

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/pdf/2014-fall-final.pdf) · [⬇️ 下载 PDF（96 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/analog-electronics/pdf/2014-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/latex/2014-fall-final/2014-fall-final.tex) · [🗂️ 原合集（第 1-2 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/raw/linear-electronics-collection-2014-2016.pdf)

</div>

## 一、填空题（每空 1 分，共 14 分）

1. 已知某线性电路的系统函数为 $A(s) = \dfrac{10s}{(s+10)(s+500)}$，则该电路的中频增益为 ______ ，其 $3\,\mathrm{dB}$ 下截止频率为 ______ $\mathrm{rad/s}$。

2. 用砷原子（元素周期表中第 V 族元素）对硅材料掺杂，可形成 ______ 型半导体，该材料中多数载流子为 ______ 。

3. 某放大电路选用的晶体管参数为 $\beta_0 = 50$，$C_c = 0.2\,\mathrm{pF}$，$f_T = 200\,\mathrm{MHz}$，在室温下测得该管的发射极静态电流 $I_{EQ} = 2\,\mathrm{mA}$，则 $f_\beta =$ ______ $\mathrm{MHz}$，电容 $C_\pi =$ ______ $\mathrm{pF}$。

4. N 沟道耗尽型 MOSFET 的参数为 $V_{PG} = 2\,\mathrm{V}$，$K_n = 1.5\,\mathrm{mA/V^2}$，若测得当 $V_{GS} = 0$ 时 $V_{DS} = 3.6\,\mathrm{V}$，则该晶体管偏置在 ______ 区，此时漏极电流 $I_D =$ ______ $\mathrm{mA}$。

5. 具有 $20\,\mathrm{dB}$ 共模抑制比的某射级耦合差分放大器，已知 $A_d = -200$，输入 $V_1 = 20\,\mathrm{mV}$，$V_2 = 10\,\mathrm{mV}$，则等效共模输入电压为 ______ $\mathrm{mV}$，反相端输出电压 $V_o =$ ______ $\mathrm{mV}$。

6. 由电流串联负反馈放大器驱动一纯阻负载 $R_L = 2\,\mathrm{K}\Omega$，已知其闭环电压增益 $A_{Vf} = 120$，若放大器开环增益 $A_g = 2000\,\mathrm{mS}$，则反馈函数 $F_r =$ ______ $\Omega$，反馈深度为 ______ 。

7. 某反相运放基本电路的电压增益为 $-50$，所用运放的输入失调电压为 $2.5\,\mathrm{mV}$，其他参数均为理想值，若使输出电压为零，则输入信号应为 ______ $\mathrm{mV}$，而当输入 $20\,\mathrm{mV}$ 电压信号时，输出电压为 ______ $\mathrm{mV}$。

## 二、计算题（86 分）

1. （10 分）图 1 所示电路用来为汽车收音机提供 $V_Z = 9\,\mathrm{V}$ 的稳定电压，已知汽车电池的电压 $V_{DD}$ 在 $11\sim 13.6\,\mathrm{V}$ 之间波动，收音机中的电流可变范围为 $0\sim 100\,\mathrm{mA}$，且稳压二极管 $\mathrm{D_Z}$ 允许的最大额定电流与最小额定电流之间满足 $I_{Z\max} = 0.1 I_{Z\min}$。试分别计算 $\mathrm{D_Z}$ 上和限流电阻 R 上允许消耗的最大功率。

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-fall-final-fig-01.svg" alt="图 1" /></div>

**图 1**
2. （12 分）观察图 2 所示电路，已知晶体管 T 的参数 $\beta = 100$，发射结导通电压 $V_{BEON} = 0.7\,\mathrm{V}$，饱和压降 $V_{CES} = 0.3\,\mathrm{V}$，$r_b = 0$，$r_c' = \infty$，其它参数如图所示。测得电路中的静态电流 $I_{CQ} = 0.25\,\mathrm{mA}$，$V_{CEQ} = 3\,\mathrm{V}$。

   - (1) 试判断晶体管工作状态，并计算电阻 $R_C$ 和 $R_E$；
   - (2) 画出中频交流等效电路，分析该电路的中频电压增益 $A_V$。

   [0.8]
**图 2**
3. （14 分）图 3 所示电路中，$\mathrm{A_1}$ 和 $\mathrm{A_2}$ 均为理想运算放大器。

   - (1) 请推导该电路输出电压 $V_o$ 与输入电压 $V_1$ 和 $V_2$ 之间的关系；
   - (2) 试分析该电路的共模抑制比，并指出使共模抑制比无穷大的条件。

   [0.8]
**图 3**
4. （16 分）图 4 为恒流源偏置的场效应管放大电路，已知 $I_{DQ} = 1\,\mathrm{mA}$，$R_G = 500\,\mathrm{K}\Omega$，绝缘栅型场效应管 T 的参数为 $V_T = 2\,\mathrm{V}$，$I_{D0} = 1\,\mathrm{mA}$，$r_{ds} = 100\,\mathrm{K}\Omega$。

   - (1) 请计算静态工作点 $I_{DQ}$ 和 $V_{DSQ}$；
   - (2) 试求输出阻抗 $R_o$；
   - (3) 若要求产生的中频电压增益为负载开路时的一半，计算所需的负载阻值。

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-fall-final-fig-02.svg" alt="图 2" /></div>

**图 4**
5. （16 分）室温下，由电流源偏置的差动放大电路如图 5 所示，已知晶体管 $\mathrm{T_1}$ 与 $\mathrm{T_2}$ 参数完全相同：$\beta = 60$，$r_b = 100\,\Omega$，$r_c' = \infty$。电流源交流内阻为 $r_o$，$R = 1\,\mathrm{K}\Omega$，$R_C = 5\,\mathrm{K}\Omega$。

   - (1) 若该电流源的交流内阻 $r_o = 20\,\mathrm{K}\Omega$，请分别计算该电路的差模增益和共模增益；
   - (2) 若为理想电流源（$r_o = \infty$），试求当 $V_1 = 15\,\mathrm{mV}$，$V_2 = -5\,\mathrm{mV}$ 时电路的输出电压 $V_o$。

   [0.8]
**图 5**
6. （18 分）某放大器 A 的开环增益函数 $A(s) = \dfrac{10^{23} }{(s+10^5)(s+10^6)(s+10^7)}$，由其构成的深度负反馈电路如图 6 所示。

   - (1) 请画出反馈网络，并判断该电路的反馈类型；
   - (2) 若 $R_2 = 100\,\Omega$，试求该电路的闭环中频电压增益 $A_{Vf}$；
   - (3) 若 $R_2$ 阻值可调，求使该电路稳定工作的最小 $R_2$。

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-fall-final-fig-03.svg" alt="图 3" /></div>

**图 6**
