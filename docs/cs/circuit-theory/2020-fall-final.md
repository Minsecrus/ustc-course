---
title: "2020 年秋季学期电路基本理论期末试卷"
---

# 2020 年秋季学期电路基本理论期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/circuit-theory/pdf/2020-fall-final.pdf) · [⬇️ 下载 PDF（66 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/circuit-theory/pdf/2020-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/circuit-theory/latex/2020-fall-final/2020-fall-final.tex) · [🗂️ 原合集（第 9-14 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/circuit-theory/raw/circuit-theory-collection-2018-2025.pdf)

</div>

## 一、填空题（每空 3 分，共 24 分）

1. 电路如图 1-1 所示，图中电压 $U=$，电流 $I=$。

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2020-fall-final-fig-01.svg" alt="图 1" /></div>

2. 电路如图 1-2 所示，已知耦合电感的耦合系数 $k=0.75$，则耦合电感的储能为。

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2020-fall-final-fig-02.svg" alt="图 2" /></div>

3. 电路如图 1-3 所示，已知电路的谐振角频率 $\omega_0=10^4\,\mathrm{rad/s}$，品质因数 $Q=10$，  
则电阻 $R=$，电感 $L=$。

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2020-fall-final-fig-03.svg" alt="图 3" /></div>

4. 电路如图 1-4 所示，当电压源 $u_S=\delta(t)\,\mathrm{V}$ 时，冲激响应 $u=$。

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2020-fall-final-fig-04.svg" alt="图 4" /></div>

5. 电路如图 1-5 所示，在工频条件下测得端口电压、电流和功率分别为 $100\,\mathrm{V}$、$5\,\mathrm{A}$ 和 $400\,\mathrm{W}$，则电阻 $R=$，电容 $C=$。

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2020-fall-final-fig-05.svg" alt="图 5" /></div>

## 二、计算题（共 76 分）

1. （12 分）电路如图 2-1 所示，求各独立电源发出的功率。

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2020-fall-final-fig-06.svg" alt="图 6" /></div>

2. （12 分）电路如图 2-2 所示，电路原处于稳态，$t=0$ 时开关 $S$ 闭合，求换路后电容电压 $u_C$ 的变化规律。

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2020-fall-final-fig-07.svg" alt="图 7" /></div>

3. （12 分）正弦稳态电路如图 2-3 所示，已知电压源 $u_S(t)=25\sqrt{2}\cos 5t\,\mathrm{V}$。（1）画出电路的相量模型；（2）求电流 $i_L(t)$。

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2020-fall-final-fig-08.svg" alt="图 8" /></div>

4. （15 分）电路如图 2-4 所示，已知二端口网络 $N$ 的阻抗参数矩阵 $Z=\begin{bmatrix}6 & 4\\ 5 & 8\end{bmatrix}\Omega$，$U_S=18\,\mathrm{V}$，$R_S=4\Omega$。（1）求负载电阻 $R_L$ 为何值时可获得最大功率，求出此最大功率；（2）若 $R_L=12\Omega$，求此时电压源 $U_S$ 发出的功率。

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2020-fall-final-fig-09.svg" alt="图 9" /></div>

5. （15 分）电路如图 2-5 所示，定义网络函数 $H(s)=U(s)/U_S(s)$。（1）画出电路的复频域模型，求网络函数 $H(s)$；（2）若电压源 $u_S(t)=50\sqrt{2}\cos 2t\,\mathrm{V}$，求正弦稳态响应 $u(t)$。

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2020-fall-final-fig-10.svg" alt="图 10" /></div>

6. （10 分）电路如图 2-6 所示，网络 $N$ 内仅含线性电阻元件，已知 $I_{S1}=2\,\mathrm{A}$，$I_{S2}=3\,\mathrm{A}$。当 $I_{S1}$ 单独作用时，网络 $N$ 吸收的功率为 $28\,\mathrm{W}$，且此时 $U_2=8\,\mathrm{V}$；当 $I_{S2}$ 单独作用时，网络 $N$ 吸收的功率为 $54\,\mathrm{W}$。求：

   （1）两个电源同时作用时，每个电源各自发出的功率是多少？

   （2）如果把 $I_{S1}$ 换成 $8\Omega$ 电阻，保留 $I_{S2}$，则 $8\Omega$ 电阻中电流是多少？

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2020-fall-final-fig-11.svg" alt="图 11" /></div>
