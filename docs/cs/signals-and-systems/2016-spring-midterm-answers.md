---
title: "2016 年春季学期信号与系统期中试卷参考解答"
---

# 2016 年春季学期信号与系统期中试卷参考解答

<div class="exam-links">

阅读：[试题](/cs/signals-and-systems/2016-spring-midterm) / **答案** / [试题+答案](/cs/signals-and-systems/2016-spring-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2016-spring-midterm-answers.pdf) · [⬇️ 下载 PDF（43 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2016-spring-midterm-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2016-spring-midterm/2016-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2016-spring-midterm.pdf) · [🗂️ 原合集](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-midterm-answers.md)

</div>

1. 对以下系统的有记忆性、线性性、时不变性、因果性、稳定性、可逆性进行简要判断（每小题 5 分、共 10 分）

   1. 

   | 记忆 | 线性 | 时不变 | 因果 | 稳定 | 可逆 |
   | --- | --- | --- | --- | --- | --- |
   | $\checkmark$ | $\checkmark$ | $\checkmark$ | $\checkmark$ | $\checkmark$ | $\checkmark$ |

      可逆性相关内容：$2y[n]-y[n-1]=\frac{1}{2}x[n-2]$。

   2. 

   | 记忆 | 线性 | 时不变 | 因果 | 稳定 | 可逆 |
   | --- | --- | --- | --- | --- | --- |
   | $\checkmark$ | $\checkmark$ | $\checkmark$ | $\times$ | $\checkmark$ | $\checkmark$ |

      可逆性相关内容：$y(t)=e^{-2t}[u(t)-u(t-2)]*x(t+2)$，参考 2016--2017 学年期中试卷一、3。

2. 计算以下问题：（每小题 8 分，共 40 分）

   1. 

   $$
   y[n]=\frac{1+(-1)^n}{2}(u[n]-u[n-6])
   $$

   2. 

   $$
   \begin{aligned}
   R_{xy}(t)&=x(t)*y(-t)\\
   &=\{u(t)*[\delta(t)-\delta(t-2)]\}*\{\cos(\pi t)u(t)*[\delta(t+2)-\delta(t)]\}\\
   &=\cos(\pi t)u(t)*u(t)*[\delta(t)-\delta(t-2)]*[\delta(t+2)-\delta(t)]\\
   &=\frac{\sin(\pi t)}{\pi}[u(t-2)-2u(t)+u(t+2)]
   \end{aligned}
   $$

   3. 

   | $n$ | 0 | 1 | 2 | 3 |
   | --- | --- | --- | --- | --- |
   | $y_{zi}[n]$ | $-1$ | $2$ | $-0.25$ | $0.5$ |
   | $y_{zs}[n]$ | $1$ | $-1$ | $-0.75$ | $0.75$ |

   4. 功率 $=1/3$

   5. 参考 2017--2018 学年期中试卷一、5。

3. 1.

   $$
   \begin{aligned}
   &y(t)=h(t)*u(t)*[\delta(t)-\delta(t-1)]=h(t)*x(t)\\
   \Rightarrow\ & x(t)=u(t)-u(t-1)
   \end{aligned}
   $$

   2.

   $$
   \begin{aligned}
   &h(t)+h'(t)=\delta(t)\\
   \Rightarrow\ & h_{inv}(t)=\delta(t)+\delta'(t)
   \end{aligned}
   $$

4. 

   $$
   \begin{aligned}
   &x(t)*h''(t)=0\Rightarrow x(t)*h'(t)\equiv \mathrm{const}\\
   &x(t)*h'(t)|_{t=0}=0\Rightarrow x(t)*h'(t)\equiv 0 \Rightarrow x(t)*h(t)\equiv \mathrm{const}\\
   &x(t)*h(t)|_{t=0}=0.5\Rightarrow y(t)\equiv 0.5
   \end{aligned}
   $$

5. 1.

   $$
   \begin{aligned}
   s(t)&=\sum_{k=0}^{+\infty}y(t-2k)\\
   &=[u(t)-u(t-1)]t+u(t-1)\\
   &=tu(t)-(t-1)u(t-1)
   \end{aligned}
   $$

   2.

   $$
   \begin{aligned}
   &h(t)=s'(t)=u(t)-u(t-1)\\
   &h'(t)=\delta(t)-\delta(t-1)\\
   &h'(t)*x_1(t)=\sin(\pi t)[u(t)-u(t-2)]\\
   &y_1(t)=\int_{-\infty}^{t}h'(t)*x_1(t)\, dt=\frac{1-\cos(\pi t)}{\pi}[u(t)-u(t-2)]
   \end{aligned}
   $$

6. 1.

   $$
   \begin{aligned}
   &y_{zi}(t)=(t+1)e^{-t}u(t)\\
   &\int_{0}^{\infty}x(t-\tau)d\tau=x(t)*u(t)\Rightarrow h_1(t)=u(t)\\
   &h_2(t)=te^{-t}u(t)\\
   &y_{zs}(t)=h_1(t)*h_2(t)*x(t)=[1-(1+t)e^{-t}]u(t)
   \end{aligned}
   $$
