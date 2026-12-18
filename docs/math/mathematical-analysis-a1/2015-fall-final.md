---
title: "2015 年秋季学期数学分析 A1 期末试卷（回忆版）"
---

# 2015 年秋季学期数学分析 A1 期末试卷（回忆版）

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-a1/2015-fall-final-answers) / [试题+答案](/math/mathematical-analysis-a1/2015-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/pdf/2015-fall-final.pdf) · [⬇️ 下载 PDF（53 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a1/pdf/2015-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/latex/2015-fall-final/2015-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/raw/2015-fall-final.pdf)

</div>

### 一、求极限

- (1) $\displaystyle\lim_{n\to+\infty}\left(\sqrt{n+1}-\sqrt{n-b}\right)$。red{[原卷字迹不清：第二个根号内常数暂读为 $b$]}

- (2) $\displaystyle\lim_{x\to0}\left[\sin\left(\frac\pi2-x\right)\right]^{1/x^2}$。red{[原卷字迹不清：指数暂读为 $1/x^2$]}

### 二

- (1) $f(x)=x^3e^{2x}$，求 $f^{(n)}(x)$。red{[原卷字迹不清：$e$ 的指数系数（2 或 3）与求导阶数暂读]}

- (2) 将 $f(x)=\ln(1+\sin x)$ 在 $x=0$ 处展开到4阶，带 Peano 余项。

### 三、求积分

- (1) $\displaystyle\int\frac{\mathrm dx}{1+x^3}$；red{[原卷字迹不清：分母中 $x$ 的指数暂读为 3，亦可能为 4]}

- (2) $\displaystyle\int e^x\cos x\,\mathrm{d} x$。

### 四

- (1) 求封闭曲线 $x^{2/3}+y^{2/3}=1$ 长度。

- (2) 求曲线 $\displaystyle\frac{x^2}{a^2}-\frac{y^2}{b^2}=1$（$a\le x\le a+b$，$a,b>0$）绕 $x$ 轴旋转一周的旋转体体积。

### 五

$f(x)$ 在有界开区间 $(a,b)$ 上一致连续。证明：$f(a^+),f(b^-)$ 存在且有限。举例说明当 $b=+\infty$ 时，结论不一定成立。

### 六

$f\in C(\mathbb R)$ 为周期函数，$a\in\mathbb R$，$\displaystyle F(x)=\int_a^xf(t)\,\mathrm{d} t$。证明：$F(x)$ 可表示为线性函数与周期函数之和。

### 七

有界闭区间 $[a,b]$ 上，$f''(x)>0$，$f(a)>0>f(b)$。证明：

- (1) $\exists!\ c\in(a,b)$，$f(c)=0$；

- (2) 设 $x_0\in(a,b)$，$f(x_0)>0$，$\displaystyle x_{n+1}=x_n-\frac{f(x_n)}{f'(x_n)}$，则有 $\lim\limits_{n\to\infty}x_n=c$。red{[原卷字迹不清：初值下标暂读为 0，亦可能为 1]}

### 八

$f\in R[0,1]$，常数 $\lambda>0$，记

$$
D_\lambda(f)=\{x\in[0,1]\mid\omega_f(x)\ge\lambda\},
$$

$\omega_f(x)$ 为 $f$ 在 $x$ 处的振幅。证明：$\forall\varepsilon>0$，$\exists$ 有限个开区间 $I_1,\ldots,I_m$，s.t.

- (1) $\displaystyle D_\lambda(f)\subset\bigcup_{i=1}^m I_i$；
- (2) $\displaystyle\sum_{i=1}^m|I_i|<\varepsilon$。
