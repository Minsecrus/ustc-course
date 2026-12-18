---
title: "2024 年秋季学期数学分析 A3 期末试卷"
---

# 2024 年秋季学期数学分析 A3 期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-a3/2024-fall-final-answers) / [试题+答案](/math/mathematical-analysis-a3/2024-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/pdf/2024-fall-final.pdf) · [⬇️ 下载 PDF（46 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a3/pdf/2024-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/latex/2024-fall-final/2024-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/raw/2024-fall-final.pdf)

</div>

## 一、（24 分）计算题。

- (1) 设 $\displaystyle\varphi(u)=\int_u^{u^2}\frac{\sin(ux)}x\,\mathrm{d} x$，试求 $\varphi'(u)$。

- (2) $\displaystyle\lim_{\lambda\to0}\int_0^1\left[e^{\lambda x^2}+\ln x\cos^2\frac x\lambda\right]\,\mathrm{d} x$。

- (3) $\displaystyle\lim_{n\to+\infty}\int_0^1\frac1{\sqrt[n]{1-x^n} }\,\mathrm{d} x$。

## 二、（10 分）

设 $f(x)$ 在 $[1,+\infty)$ 上可微，且 $\displaystyle\int_1^{+\infty}f(x)\,\mathrm{d} x$ 和 $\displaystyle\int_1^{+\infty}f'(x)\,\mathrm{d} x$ 都收敛，则 $\displaystyle\lim_{x\to+\infty}f(x)=0$。

## 三、（15 分）

将函数 $\displaystyle f(x)=\begin{cases}1,&|x|<1,\\0,&1\le|x|\le\pi\end{cases}$ 在 $[-\pi,\pi]$ 上展开成 Fourier 级数，并由此求级数 $\displaystyle\sum_{n=1}^{\infty}\frac{\sin n}n$ 与 $\displaystyle\sum_{n=1}^{\infty}\frac{\sin^2n}{n^2}$ 的和。

## 四、（15 分）

分别讨论广义积分

$$
\int_1^{+\infty}\frac{e^{\sin x}\cos x}{x^p}\,\mathrm{d} x,\quad p>0
$$

绝对收敛和条件收敛时参数 $p$ 的取值范围。

## 五、（20 分）

试证：反常积分

$$
\int_0^{+\infty}\frac{\ln(1+2024x^2)}{1+x^2}\,\mathrm{d} x
$$

收敛，并求其值。

## 六、（8 分）

设 $f(x)$ 在 $(-\infty,+\infty)$ 上可微，若

$$
f(x)=f(x+2)=f(x+\sqrt2),\quad\forall x\in\mathbb R
$$

均成立，试证：$f(x)=\text{常数}$。

## 七、（8 分）

设 $f(x)$ 在 $[0,1]$ 上有界，试证：

$$
\varphi(u)=\int_0^1\frac{f(x)}{\sqrt{|x-u|} }\,\mathrm{d} x
$$

在 $(0,1)$ 上连续。【类似地，可以证明在整个实轴上都连续】
