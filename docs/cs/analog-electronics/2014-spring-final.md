---
title: "2014 年春季学期电子技术基础（2）期末试卷"
---

# 2014 年春季学期电子技术基础（2）期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/cs/analog-electronics/2014-spring-final-answers) / [试题+答案](/cs/analog-electronics/2014-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/pdf/2014-spring-final.pdf) · [⬇️ 下载 PDF（71 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/analog-electronics/pdf/2014-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/latex/2014-spring-final/2014-spring-final.tex) · [🗂️ 原合集（第 3-11 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/raw/electronics-fundamentals-2-collection-2009-2014.pdf)

</div>

## 一、简答题（共 7 题，每题 4 分）

1. 什么是 PN 结的单向导电性？

2. BJT 的集电极与发射极能反过来用吗？为何？

3. BJT 放大电路有哪三种组态？何种组态的输出电压与输入电压反相？

4. 什么是场效应管的夹断电压？

5. 差分放大电路的共模抑制比是如何定义的？

6. 什么是反馈？负反馈放大电路有哪几种组态？如果要增大放大电路的输入阻抗，减小其输出阻抗，应该引入何种负反馈？

7. 产生自激振荡的幅值条件和相位条件是什么？

## 二、（10 分）

理想二极管组成电路如下图 a 所示，已知输入 $u_1$、$u_2$ 的波形如图 b，试在图中画出输出 $u_o$ 的波形。（10 分）

<div class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-spring-final-fig-01.svg" alt="图 1" /></div>

**(a)**

<div class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-spring-final-fig-02.svg" alt="图 2" /></div>

**(b)**
## 三、（10 分）

微分电路如下图（a）所示，输入电压 $v_i$ 如图（b）所示，设电路 $R = 10\,\mathrm{k}\Omega$，$C = 100\,\mu\mathrm{F}$，且运放是理想的，试画出输出电压 $v_o$ 的波形，并标出幅度值。（10 分）

<div class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-spring-final-fig-03.svg" alt="图 3" /></div>

**(a)**

<div class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-spring-final-fig-04.svg" alt="图 4" /></div>

**(b)**
## 四、（16 分）

电路如图所示，晶体管的 $\beta = 100$，$r_{bb'} = 100\,\Omega$。（16 分）

- (1) 求电路的 $Q$ 点、$\dot{A}_u$、$R_i$ 和 $R_o$；
- (2) 若电容 $C_e$ 开路，则将引起电路的哪些动态参数发生变化？如何变化？

<div class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-spring-final-fig-05.svg" alt="图 5" /></div>

## 五、（10 分）

电路如图所示，分析其反馈组态，并计算出该电路的电压增益 $A_{VF} = u_o / u_i$。（10 分）

<div class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-spring-final-fig-06.svg" alt="图 6" /></div>

## 六、（10 分）

电路如下图所示，$\mathrm{T_1}$、$\mathrm{T_2}$、$\mathrm{T_3}$ 的特性完全相同，试求：（10 分）

- (1) $I_1$、$I_2$ 的值；
- (2) 若 $I_3 = 0.2\,\mathrm{mA}$，则 $R_3$ 应取何值？

<div class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-spring-final-fig-07.svg" alt="图 7" /></div>

## 七、（16 分）

试设计一减法器，用一个理想运放完成如下运算：$u_o = 5u_{i1} - 4u_{i2}$，反馈电阻 $R_f$ 选为 $20\,\mathrm{k}\Omega$，请画出电路图并求出所用电阻的阻值。（16 分）
