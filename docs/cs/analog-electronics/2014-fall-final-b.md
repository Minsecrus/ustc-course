---
title: "2014 年秋季学期线性电子线路（B）期末试卷（A 卷）"
---

# 2014 年秋季学期线性电子线路（B）期末试卷（A 卷）

<div class="exam-links">

阅读：**试题** / [答案](/cs/analog-electronics/2014-fall-final-b-answers) / [试题+答案](/cs/analog-electronics/2014-fall-final-b-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/pdf/2014-fall-final-b.pdf) · [⬇️ 下载 PDF（97 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/analog-electronics/pdf/2014-fall-final-b.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/latex/2014-fall-final-b/2014-fall-final-b.tex) · [🗂️ 原合集（第 3-8 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/raw/linear-electronics-collection-2014-2016.pdf)

</div>

## 一、选择填空（每空 2 分，共 20 分）

1. 室温下，当温度升高时，P 型半导体中自由电子浓度将 ______ （增加，减少，基本不变）。

2. 工作在放大状态的 PNP 型晶体管，各电极电位关系为 ______ （$V_C < V_B < V_E$，$V_C > V_B > V_E$，$V_C < V_E < V_B$，$V_C > V_E > V_B$）。

3. 当某放大电路负载变化很大时，输出电压基本不变，说明该电路 ______ （电压增益很大，电压增益很小，输出电阻很大，输出电阻很小）。

4. 一个双极型晶体管构成的单极共射放大电路，若负载电阻 $R_L$ 变大，则电压增益的大小 $|A_V|$ 将 ______ （增加，减小，不变），带宽将 ______ （增加，减小，不变）。

5. P 沟道增强型 MOSFET 开启电压为 $-1\,\mathrm{V}$，若工作在饱和区，则要求 $V_{GS}$ 与 $V_{DS}$ 电压范围各为 ______ 。

6. 两级放大器级联，已知每级放大器 $3\,\mathrm{dB}$ 下截止频率 $\omega_{L1} = \omega_{L2} = 100\,\mathrm{Hz}$，则整个放大器的 $3\,\mathrm{dB}$ 下截止频率 $=$ ______ 。

7. 单端输出的差动放大器如图所示，当 $V_1$ 加 $10\,\mathrm{mV}$ 直流信号、$V_2$ 接地时的输出为 $5\,\mathrm{V}$；当 $V_1$ 接地、$V_2$ 加 $15\,\mathrm{mV}$ 直流信号时输出为 $-7\,\mathrm{V}$，则差动放大器差模电压增益 $=$ ______ ，共模抑制比 $=$ ______ 。

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-fall-final-b-fig-01.svg" alt="图 1" /></div>

8. 集成运算放大器第一级一般采用差分放大电路是因为 ______ 。

## 二、（12 分）

观察图示电路，已知晶体管 T 的参数 $\beta = 100$，发射结导通电压 $V_{BE(\mathrm{on})} = 0.7\,\mathrm{V}$，饱和压降 $V_{CES} = 0.3\,\mathrm{V}$，$r_b = 0\,\Omega$，$r_c' = \infty$，其它参数如图所示。测得电路中的静态电流 $I_{CQ} = 0.25\,\mathrm{mA}$，$V_{CEQ} = 3\,\mathrm{V}$。

- (1) 试判断晶体管工作状态，并计算电阻 $R_C$ 和 $R_E$；
- (2) 画出中频交流等效电路，分析该电路的中频电压增益 $A_V$。

[0.8]

## 三、（12 分）

由三极管和理想运放组成的反馈放大器如图所示，

- (1) 指出其中的反馈支路，并判断反馈类型（即输出端是电压采样还是电流采样，输入端是并联反馈还是串联反馈）；
- (2) 在深度负反馈的假定下，求放大器的电压增益。

<div class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-fall-final-b-fig-02.svg" alt="图 2" /></div>

## 四、（14 分）

两级放大电路如图所示。已知 T1 管为 N 沟道增强型 MOS 管，其 $g_m = 1\,\mathrm{mA/V}$，$r_{ds} = \infty$；T2 管的 $h_{ie} = 1.2\,\mathrm{k}\Omega$，$\beta = 100$，$r_c' = \infty$；电路中 $C_1$、$C_2$、$C_3$、$C_4$ 容量足够大，可视为交流短路。

- (1) 画出电路的交流小信号等效电路；
- (2) 求电路的输入电阻、输出电阻及电压增益。

<div class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-fall-final-b-fig-03.svg" alt="图 3" /></div>

## 五、（14 分）

室温下，由电流源偏置的差动放大电路如下图所示，已知晶体管 T1 与 T2 参数完全相同：$\beta = 60$，$r_b = 100\,\Omega$，$r_c' = \infty$。电流源交流内阻为 $r_o$，$R = 1\,\mathrm{K}\Omega$，$R_c = 5\,\mathrm{K}\Omega$。

- (1) 若该电流源的交流内阻 $r_o = 20\,\mathrm{K}\Omega$，请分别计算该电路的差模增益和共模增益；
- (2) 若为理想电流源（$r_o = \infty$），试求当 $V_1 = 15\,\mathrm{mV}$，$V_2 = -5\,\mathrm{mV}$ 时电路的输出电压 $V_o$。

[0.8]

## 六、（12 分）

图示电路中，A1 和 A2 均为理想运算放大器。

- (1) 请推导该电路输出电压 $V_o$ 与输入电压 $V_1$ 和 $V_2$ 之间的关系；
- (2) 试分析该电路的共模抑制比，并指出使共模抑制比无穷大的条件。

[0.8]

## 七、（16 分）

一个三级负反馈放大电路的基本放大电路，其电压放大倍数表达式为

$$
A_v(f) = \frac{10^4}{\left(1 + \mathrm{j}\dfrac{f}{2 \times 10^6}\right)^3}
$$

- (1) 试画出 $A_v(f)$ 的幅频波特图与相频波特图；
- (2) 求电路闭环时能稳定工作的最大反馈系数 $F_{\max}$ 值；
- (3) 若将其中一个转折频率移到 $f_1 = 100\,\mathrm{kHz}$，若 $F_v$ 仍为前面算出的最大反馈系数 $F_{\max}$，试求此时增益裕量为多少？
