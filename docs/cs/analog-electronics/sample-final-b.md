---
title: "线性电子线路（B）期末样卷（A 卷）"
---

# 线性电子线路（B）期末样卷（A 卷）

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/pdf/sample-final-b.pdf) · [⬇️ 下载 PDF（86 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/analog-electronics/pdf/sample-final-b.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/latex/sample-final-b/sample-final-b.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/raw/sample-final-b.pdf)

</div>

## 一、填空题（每空 2 分，共 24 分）

1. 本征半导体受热激发成对产生 ______ 和 ______ 的过程称为本征激发，其产生的载流子数目与温度有关。

2. 由双极型晶体管构成的三种组态基本放大器中， ______ 放大器具有最低的输入阻抗， ______ 放大器又被称为射极跟随器。

3. 集成运算放大器 $\mu$A741 在其内部使用的级间耦合方式为 ______ ，且输入级常采用电路参数相互补偿的原理来抑制 ______ 。

4. 为了同时提高某放大器的输入阻抗和输出阻抗，应给该放大器引入的反馈类型为 ______ ，此时该反馈函数的类型为 ______ 传递函数。

5. 某恒流源电路由 N 沟道 JFET 构成，其参数为 $V_{P0} = 2\,\mathrm{V}$，$I_{DSS} = 8\,\mathrm{mA}$，当施加电压 $V_{GS} = -1\,\mathrm{V}$ 时测得 $V_{DS} = 2.8\,\mathrm{V}$，则此时该管被偏置在 ______ 区，消耗在该管上的功率为 ______ mW。

6. 一个 2N2222A 双极型晶体管工作于放大状态，已知该管的特征频率 $f_T = 260\,\mathrm{MHz}$，若测得该管基极电流 $I_B = 15\,\mu\mathrm{A}$，发射极电流 $I_E = 1.29\,\mathrm{mA}$，则该管的共发电流放大系数 $\beta =$ ______ ，其共发截止频率 $f_\beta$ 约为 ______ MHz。

## 二、计算题（共 76 分）

1. （10 分）两枚相同的二极管 $\mathrm{D}_1$ 和 $\mathrm{D}_2$ 构成图示电路。

   - (1) 假设 $I_S$ 已知，请写出 $V_X$ 关于 $I_X$ 的关系式；
   - (2) 若使用恒压模型替代二极管，假设 $V_{Don}$ 已知，请重新表达 $V_X$ 与 $I_X$ 的关系。

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/sample-final-b-fig-01.svg" alt="图 1" /></div>

2. （10 分）某负反馈放大器的开环增益函数

   $$
   A(s) = \frac{10^{18} }{\left(s+10^{3}\right)\left(s+5\times 10^{4}\right)\left(s+10^{6}\right)},
   $$

   其反馈网络完全由电阻构成，试分析产生 $60^{\circ}$ 相位裕量所需要的反馈系数 $F_0$，并计算该放大器的低频闭环增益。

3. （12 分）观察右图所示放大电路，已知晶体管 T 的共基电流增益 $\alpha = 0.99$，$V_{BEon} = 0.7\,\mathrm{V}$，$V_{CEsat} = 0.3\,\mathrm{V}$。电容 $C_1 = 10\,\mu\mathrm{F}$，其他参数已经在图中标出。

   - (1) 请设计电阻 $R_E$ 和 $R_C$，使得晶体管 T 的直流工作点满足 $I_{CQ} = 5\,\mathrm{mA}$，$V_{CEQ} = 5\,\mathrm{V}$；
   - (2) 忽略晶体管 T 的 $r_b$ 和 $r_c'$，请在室温下计算该电路的中频输入阻抗。

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/sample-final-b-fig-02.svg" alt="图 2" /></div>

4. （12 分）某单端输出差分放大电路如图所示，其中晶体管 $\mathrm{T}_1$ 和 $\mathrm{T}_2$ 参数均相同：$\beta = 50$，$V_{BEON} = 0.7\,\mathrm{V}$，$V_{CEsat} = 0.3\,\mathrm{V}$。已知 $R_C = 5\,\mathrm{K}\Omega$，$R_E = 1\,\mathrm{K}\Omega$，$R_S = 4.7\,\mathrm{K}\Omega$。

   - (1) 忽略各晶体管的 $r_b$ 和 $r_c'$，请在室温下下计算该电路的差模电压增益；
   - (2) 请给出该电路的共模电压增益和共模抑制比。

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/sample-final-b-fig-03.svg" alt="图 3" /></div>

5. （16 分）由理想运算放大器 A 构成的应用电路如下图所示，已知 $R_1 = 1\,\mathrm{K}\Omega$，$C_1 = 1\,\mu\mathrm{F}$，$R_2 = R_P = 200\,\Omega$，$C_2 = 0.1\,\mu\mathrm{F}$。

   - (1) 请判断反馈类型及运放的工作状态；
   - (2) 试计算电压传递函数 $A_V(s)$；
   - (3) 绘制 $A_V(s)$ 的幅频波特图；
   - (4) 求中频电压增益和 3 dB 截止频率。

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/sample-final-b-fig-04.svg" alt="图 4" /></div>

6. （16 分）观察图示两级放大器，其中增强型 MOS 管 $\mathrm{T}_1$ 和 $\mathrm{T}_2$ 的参数完全一致：$K_n = 2\,\mathrm{mA/V^2}$，$V_T = 1\,\mathrm{V}$，$r_{ds}$ 可忽略，且 $C_1$、$C_2$ 和 $C_3$ 为大电容。

   - (1) 求 $I_{DQ1}$、$I_{DQ2}$、$V_{DSQ1}$ 和 $V_{DSQ2}$；
   - (2) 求 $g_{m1}$ 和 $g_{m2}$；
   - (3) 求两级放大器的中频电压增益 $A_V = V_o/V_i$。

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/sample-final-b-fig-05.svg" alt="图 5" /></div>
