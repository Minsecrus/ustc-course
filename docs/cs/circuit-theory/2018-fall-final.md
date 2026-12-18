---
title: "2018 年秋季学期电路基本理论期末试卷（A 卷）"
---

# 2018 年秋季学期电路基本理论期末试卷（A 卷）

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/circuit-theory/pdf/2018-fall-final.pdf) · [⬇️ 下载 PDF（62 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/circuit-theory/pdf/2018-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/circuit-theory/latex/2018-fall-final/2018-fall-final.tex) · [🗂️ 原合集（第 1-4 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/circuit-theory/raw/circuit-theory-collection-2018-2025.pdf)

</div>

## 一、填空题（每题 5 分，共 30 分）

1. 电路如图 1-1 所示，图中电压 $u_1=$，$u_2=$。

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2018-fall-final-fig-01.svg" alt="图 1" /></div>

[2pt]
   图 1-1

2. 电路如图 1-2 所示，当负载电阻 $R_L=$ 时可获得最大功率，最大功率为。

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2018-fall-final-fig-02.svg" alt="图 2" /></div>

[2pt]
   图 1-2

3. 电路如图 1-3 所示，该电路的谐振角频率 $\omega_0=$，品质因数 $Q=$。

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2018-fall-final-fig-03.svg" alt="图 3" /></div>

[2pt]
   图 1-3

4. 电路如图 1-4 所示，当开关 $S$ 断开时，端口等效阻抗 $Z_{eq}=$；当开关 $S$ 闭合时，端口等效阻抗 $Z_{eq}=$。

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2018-fall-final-fig-04.svg" alt="图 4" /></div>

[2pt]
   图 1-4

5. 电路如图 1-5 所示，已知 $u_S(t)=40\cos(2t+12.5^\circ)\,\mathrm{V}$。则 $RC$ 串联电路的功率因数 $\lambda=$，电压源 $u_S$ 发出的复功率 $\widetilde{S}=$。

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2018-fall-final-fig-05.svg" alt="图 5" /></div>

[2pt]
   图 1-5

6. 电路如图 1-6 所示，已知网络 $N$ 的网络函数 $H(\mathrm{j}\omega)=\dfrac{\dot U_2}{\dot U_1}=\dfrac{1}{3+\mathrm{j}\omega}$。则当 $u_1(t)=30\sqrt{2}\cos 3t\,\mathrm{V}$ 时，正弦稳态响应 $u_2(t)=$[4.5cm]；当 $u_1(t)=\delta(t)\,\mathrm{V}$ 时，单位冲激响应 $u_2(t)=$[4.5cm]。

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2018-fall-final-fig-06.svg" alt="图 6" /></div>

[2pt]
   图 1-6

## 二、计算题（每题 14 分，共 70 分）

1. 电路如图 2-1 所示，网络 $N$ 为线性含源电阻网络，已知当 $I_{S1}=1\,\mathrm{A}$，$I_{S2}=4\,\mathrm{A}$ 时，$U_1=4\,\mathrm{V}$；当 $I_{S1}=1\,\mathrm{A}$，$I_{S2}=0$ 时，$U_1=2\,\mathrm{V}$；当 $I_{S1}=0$，$I_{S2}=4\,\mathrm{A}$ 时，$U_1=1\,\mathrm{V}$。求当 $I_{S1}=2\,\mathrm{A}$，$I_{S2}=8\,\mathrm{A}$ 时电压 $U_2$ 的值。

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2018-fall-final-fig-07.svg" alt="图 7" /></div>

[2pt]
   图 2-1

2. 正弦稳态电路如图 2-2 所示，已知 $u_S(t)=8\sqrt{2}\cos 5t\,\mathrm{V}$，$i_S(t)=4\sqrt{2}\cos 5t\,\mathrm{A}$。（1）画出电路的相量模型；（2）求电流 $i_1$、$i_2$ 和 $i$。

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2018-fall-final-fig-08.svg" alt="图 8" /></div>

[2pt]
   图 2-2

3. 电路如图 2-3 所示，电路原处于稳态，$t=0$ 时开关 $S$ 闭合，求换路后电压 $u_C$。

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2018-fall-final-fig-09.svg" alt="图 9" /></div>

[2pt]
   图 2-3

4. 电路如图 2-4 所示，电路原处于稳态，$t=0$ 时开关 $S$ 闭合。（1）画出电路的复频域模型；（2）求换路后电感电流 $i_L$。

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2018-fall-final-fig-10.svg" alt="图 10" /></div>

[2pt]
   图 2-4

5. 电路如图 2-5 所示，网络 $N$ 为仅含线性电阻的二端口网络，已知当 $R\to\infty$ 时，$U_2=7.5\,\mathrm{V}$；当 $R=0$ 时，$I_1=3\,\mathrm{A}$，$I_2=-1\,\mathrm{A}$。（1）求二端口网络的传输参数矩阵；（2）若电阻 $R=3\,\Omega$，求电流 $I_1$。

   <div class="tikz-fig"><img src="/assets/cs/circuit-theory/2018-fall-final-fig-11.svg" alt="图 11" /></div>

[2pt]
   图 2-5
