---
title: "2015 年秋季学期数学分析 A1 期末试卷（回忆版）参考解答"
---

# 2015 年秋季学期数学分析 A1 期末试卷（回忆版）参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a1/2015-fall-final) / **答案** / [试题+答案](/math/mathematical-analysis-a1/2015-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/pdf/2015-fall-final-answers.pdf) · [⬇️ 下载 PDF（63 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a1/pdf/2015-fall-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/latex/2015-fall-final/2015-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/raw/2015-fall-final.pdf)

</div>

### 一、求极限

- (1)
- (2)

### 二

- (1)
- (2) 令 $u=\sin x=x-\frac{x^3}{6}+O(x^5)$。于是

  $$
  u^2=x^2-\frac{x^4}{3}+O(x^6),\qquad u^3=x^3+O(x^5),\qquad u^4=x^4+O(x^6).
  $$

  在零点邻域 $1+\sin x>0$。将上述各式代入
  $\ln(1+u)=u-\frac12u^2+\frac13u^3-\frac14u^4+o(u^4)$，并利用 $u/x\to1$，得到

  $$
  \boxed{\ln(1+\sin x)=x-\frac{x^2}{2}+\frac{x^3}{6}-\frac{x^4}{12}+o(x^4)}.
  $$

### 三、求积分

- (1)
- (2) 直接求导得

  $$
  \frac{\mathrm d}{\mathrm dx}\left[\frac{e^x}{2}(\sin x+\cos x)\right]
  =\frac{e^x}{2}\bigl((\sin x+\cos x)+(\cos x-\sin x)\bigr)=e^x\cos x.
  $$

  故 $\displaystyle\int e^x\cos x\,\mathrm dx=\frac{e^x}{2}(\sin x+\cos x)+C$。

### 四

- (1) 曲线关于两坐标轴对称。第一象限弧可由
  $x=\cos^3t,\ y=\sin^3t,\ 0\le t\le\pi/2$ 一次参数化；该参数曲线为 $C^1$，速度为

  $$
  \sqrt{(-3\cos^2t\sin t)^2+(3\sin^2t\cos t)^2}=3\sin t\cos t.
  $$

  四个象限弧仅在端点相交，故总弧长

  $$
  \boxed{L=4\int_0^{\pi/2}3\sin t\cos t\,\,\mathrm{d} t=6.}
  $$

- (2)

### 五

给定 $\varepsilon>0$，由一致连续性取 $0<\delta<b-a$，使得当 $x,y\in(a,b)$ 且 $|x-y|<\delta$ 时，$|f(x)-f(y)|<\varepsilon$。若 $x,y\in(a,a+\delta)$，则这个不等式成立，所以 $f$ 满足趋向 $a^+$ 的 Cauchy 收敛准则，因而 $f(a^+)$ 存在且有限。在 $(b-\delta,b)$ 内同理，得 $f(b^-)$ 存在且有限。若 $b=+\infty$，例如 $f(x)=\sin x$ 在 $(0,+\infty)$ 上满足 $|\sin x-\sin y|\le |x-y|$，因而一致连续，但在 $+\infty$ 处没有极限。

### 六

取 $f$ 的一个正周期 $T$，记 $m=T^{-1}\int_0^T f(t)\,\,\mathrm{d} t$。
由于 $f$ 连续，函数 $H(x)=\int_x^{x+T}f(t)\,\,\mathrm{d} t$ 可导，且
$H'(x)=f(x+T)-f(x)=0$，所以 $H(x)=H(0)=mT$。
于是 $F(x+T)-F(x)=mT$。令 $P(x)=F(x)-mx$，则
$P(x+T)-P(x)=0$，从而

$$
\boxed{F(x)=mx+P(x),\qquad P(x+T)=P(x).}
$$

这正是线性函数与周期函数之和。

### 七

- (1) 由连续性和 $f(a)>0>f(b)$，介值定理给出 $(a,b)$ 内至少一个零点。由 $f''>0$，$f$ 严格凸。若 $u<v$ 均为零点，则 $a<u<v<b$，严格凸性给出

  $$
  0=\frac{f(v)-f(u)}{v-u}<\frac{f(b)-f(v)}{b-v}=\frac{f(b)}{b-v},
  $$

  与 $f(b)<0$ 矛盾。故零点唯一。

- (2)

### 八

给定 $\lambda,\varepsilon>0$。由黎曼可积性，取分割 $0=t_0<\cdots<t_N=1$，使 $\sum_{i=1}^N\Omega_i(t_i-t_{i-1})<\lambda\varepsilon/2$，其中 $\Omega_i$ 是 $f$ 在 $[t_{i-1},t_i]$ 上的振幅。若 $x\in D_\lambda(f)$ 且不是分点，则其所在小区间内可取 $x$ 的充分小邻域，故该区间的振幅 $\Omega_i\ge\lambda$。于是

$$
\sum_{\Omega_i\ge\lambda}(t_i-t_{i-1})
\le \lambda^{-1}\sum_{i=1}^N\Omega_i(t_i-t_{i-1})
<\varepsilon/2.
$$

用这些小区间的开内部覆盖 $D_\lambda(f)$ 的非分点，再以有限个总长度小于 $\varepsilon/2$ 的开区间覆盖所有分点，包括两端。两组区间共同覆盖 $D_\lambda(f)$，总长度严格小于 $\varepsilon$。
