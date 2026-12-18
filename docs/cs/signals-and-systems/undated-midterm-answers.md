---
title: "信号与系统期中试卷（年份不详）参考解答"
---

# 信号与系统期中试卷（年份不详）参考解答

<div class="exam-links">

阅读：[试题](/cs/signals-and-systems/undated-midterm) / **答案** / [试题+答案](/cs/signals-and-systems/undated-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/undated-midterm-answers.pdf) · [⬇️ 下载 PDF（30 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/undated-midterm-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/undated-midterm/undated-midterm.tex) · [🗂️ 原合集（第 7-8 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-past-papers-collection.pdf) · [🗂️ 原合集](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-midterm-answers.md)

</div>

1.

   1. 1）是，$T=\dfrac{2\pi}{3}$；

      2）不是。

   2.
   3.
   4. 

   $$
   h[n]=\frac{1}{4}\delta[n-2]-\frac{1}{32}\delta[n-5]
   $$

   5.
   6.
   7.

2.
3.

   1. 

   $$
   \begin{aligned}
   &h(t)=-2e^{-2t}u(t)+\delta(t)\\
   &s(t)=h(t)*u(t)=e^{-2t}u(t)
   \end{aligned}
   $$

      以上答案似乎有误，修改如下：

      $$
      \begin{aligned}
      &h(t)=-3e^{-2t}u(t)+\delta(t)\\
      &s(t)=h(t)*u(t)=(1.5e^{-2t}-0.5)u(t)
      \end{aligned}
      $$

   2.

4.

   1. 

   $$
   \begin{aligned}
   &y(t)=[x(t)-x(t-1)]*u(t)\\
   &s(t)=tu(t)-(t-1)u(t-1)=t[u(t)-u(t-1)]+u(t-1)
   \end{aligned}
   $$

   2. 其实可以通过画图看出来，不一定要从头算到尾。

      $$
      \begin{aligned}
      h(t)&=s'(t)=u(t)-u(t-1)\\
      h'(t)&=\delta(t)-\delta(t-1)\\
      x(t)*h'(t)&=u(t)-2u(t-0.5)+u(t-1)\\
      y(t)&=\int_{-\infty}^{t}x(\tau)*h'(\tau)d\tau\\
      &=x(t)*h'(t)*u(t)\\
      &=tu(t)-2(t-0.5)u(t-0.5)+(t-1)u(t-1)
      \end{aligned}
      $$
