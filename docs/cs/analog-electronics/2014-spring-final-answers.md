---
title: "2014 年春季学期电子技术基础（2）期末试卷参考解答"
---

# 2014 年春季学期电子技术基础（2）期末试卷参考解答

<div class="exam-links">

阅读：[试题](/cs/analog-electronics/2014-spring-final) / **答案** / [试题+答案](/cs/analog-electronics/2014-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/pdf/2014-spring-final-answers.pdf) · [⬇️ 下载 PDF（77 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/analog-electronics/pdf/2014-spring-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/latex/2014-spring-final/2014-spring-final.tex) · [🗂️ 原合集（第 3-11 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/raw/electronics-fundamentals-2-collection-2009-2014.pdf)

</div>

## 一、简答题（共 7 题，每题 4 分）

1. 外加正向电压时，有电流通过，表现为一个很小的电阻；外加反向电压时，几乎没有电流，表现为一个很大的电阻，这就是单向导电性。

2. 不能，因为 BJT 的发射极掺杂浓度高，集电极面积比较大，其结构是不对称的，不能反过来用。

3. 共发射极、共集电极、共基极；  

   共发射极的输出电压与输入电压反相。

4. 场效应管的导电沟道被耗尽层完全覆盖，沟道被夹断时，耗尽层两边的电位差。

5. 共模抑制比为：差分放大电路对差模信号的电压增益与对共模信号的电压增益之比的绝对值。

6. 把输出回路的电压或电流馈送到输入回路，称反馈。  

   四种负反馈组态：电压并联、电压串联、电流并联、电流串联。  

   要增大输入阻抗，应引入串联反馈；要减小输出阻抗，应引入电压反馈，综合来看，应该引入电压串联负发聩（原文如此）。

7. 幅值条件：$|AF| = 1$；  

   相位条件：$\varphi_a + \varphi_F = (2n+1) \times 180^\circ$，$n$ 为整数。

## 二、（10 分）

这是一个与门电路，或者也可以看作求两个信号最小值的电路 $\operatorname{Min}(u_1, u_2)$。输出如图中所示：

<div class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-spring-final-answers-fig-01.svg" alt="图 1" /></div>

只画了图，没有过程，不扣分。

## 三、（10 分）

$$
u_o(t) = -RC\frac{\mathrm{d}u_i(t)}{\mathrm{d}t}, \qquad RC = 1\,\mathrm{s}
$$

$$
\frac{\mathrm{d}u_i(t)}{\mathrm{d}t}
\begin{cases}
= 0.1\,\mathrm{V/s}, & 0 < t < 10\,\mathrm{s}; \\
= 0, & 10 < t < 30; \\
= -0.1\,\mathrm{V/s}, & 30 < t < 40
\end{cases}
$$

则：

$$
u_o
\begin{cases}
= -0.1\,\mathrm{V}, & 0 < t < 10\,\mathrm{s}; \\
= 0, & 10 < t < 30; \\
= 0.1\,\mathrm{V}, & 30 < t < 40
\end{cases}
$$

$u_o$ 的波形图可按照上面的值来画。

## 四、（16 分）

（1）静态分析：

$$
\begin{aligned}
U_{BQ} &\approx \frac{R_{b1} }{R_{b1} + R_{b2} } \cdot V_{CC} = 2\,\mathrm{V} \\
I_{EQ} &= \frac{U_{BQ} - U_{BEQ} }{R_f + R_e} \approx 1\,\mathrm{mA} \\
I_{BQ} &= \frac{I_{EQ} }{1 + \beta} \approx 10\,\mu\mathrm{A} \\
U_{CEQ} &\approx V_{CC} - I_{EQ}(R_c + R_f + R_e) = 5.7\,\mathrm{V}
\end{aligned}
$$

动态分析：

$$
\begin{aligned}
r_{be} &= r_{bb'} + (1 + \beta)\frac{26\,\mathrm{mV} }{I_{EQ} } \approx 2.73\,\mathrm{k}\Omega \\
\dot{A}_u &= -\frac{\beta(R_c /\!/ R_L)}{r_{be} + (1 + \beta)R_f} \approx -7.7 \\
R_i &= R_{b1} /\!/ R_{b2} /\!/ [r_{be} + (1 + \beta)R_f] \approx 3.7\,\mathrm{k}\Omega \\
R_o &= R_c = 5\,\mathrm{k}\Omega
\end{aligned}
$$

（2）$R_i$ 增大，$R_i \approx 4.1\,\mathrm{k}\Omega$；$|\dot{A}_u|$ 减小，$\dot{A}_u \approx -\dfrac{R_L'}{R_f + R_e} \approx -1.92$。

## 五、（10 分）

该反馈为电流并联负反馈。

$$
\begin{aligned}
&u_n = u_p = 0 \\
&\frac{u_i - u_n}{R_{f1} } = \frac{u_n - u_A}{R_{f2} } = i_{R_{f2} }, \qquad \therefore\ u_A = -\frac{R_{f2} }{R_{f1} } \cdot u_i \\
&i_{R_{f2} } + i_{R_{e1} } = i_{R_{e2} }, \qquad i_{R_{e1} } = \frac{u_o}{R_L} \\
&i_{R_{e2} } = \frac{u_A}{R_{e2} } \\
\text{即：}\quad &\frac{u_i}{R_{f1} } + \frac{u_o}{R_L} = \frac{u_A}{R_{e2} } = -\frac{R_{f2} }{R_{f1} R_{e2} } \cdot u_i \\
\therefore\quad &A_{VF} = \frac{u_o}{u_i} = -\frac{R_L}{R_{f1} } \cdot \frac{R_{f2} + R_{e2} }{R_{e2} }
\end{aligned}
$$

## 六、（10 分）

$\mathrm{T_1}$ 的发射极电位为 $3\,\mathrm{V}$，则 $\mathrm{T_1}$ 及其他所有三极管的基极电位均为 $2.3\,\mathrm{V}$，对应的，所有三极管的发射极电位均为 $3\,\mathrm{V}$，则集电极电流 $\approx$ 发射极电流 $I_e = (5\,\mathrm{V} - 3\,\mathrm{V})/\text{发射极电阻}$。

（1）$I_1 = 1\,\mathrm{mA}$，$I_2 = 0.4\,\mathrm{mA}$；

（2）$R_3 = 10\,\mathrm{k}\Omega$。

## 七、（16 分）

如下图：

<div class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-spring-final-answers-fig-02.svg" alt="图 2" /></div>

$$
u_o = \left(1 + \frac{R_3}{R_1}\right)\left(\frac{R_1}{R_2 + R_4}\right) u_{i1} - \frac{R_3}{R_1} u_{i2}
$$

（原文如此，第二个括号内分子按推导应为 $R_4$。）

已知反馈电阻 $R_3 = R_f = 20\,\mathrm{k}\Omega$，则 $R_1 = 5\,\mathrm{k}\Omega$，$R_2 = 0$，$R_4$ 可取任意电阻值。
