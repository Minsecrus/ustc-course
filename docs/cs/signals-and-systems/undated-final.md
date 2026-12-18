---
title: "信号与系统期末试卷（年份不详，部分题目）"
---

# 信号与系统期末试卷（年份不详，部分题目）

<div class="exam-links">

阅读：**试题** / [答案](/cs/signals-and-systems/undated-final-answers) / [试题+答案](/cs/signals-and-systems/undated-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/undated-final.pdf) · [⬇️ 下载 PDF（57 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/undated-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/undated-final/undated-final.tex) · [🗂️ 原合集（第 17-19,30-31 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-final-review-2020.pdf)

</div>

*说明：本卷来源于 2020.6.4 习题课讲解幻灯片，原卷不完整，仅保留了以下几道题（一、3，一、4，一、6，一、7，四），题号沿用原卷编号。*

## 一、

- **3.** 已知信号 $x(t)$ 的傅里叶频谱 $X(j\omega)$ 如图 1.3 所示，试求 $x(t)$。

  <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/undated-final-fig-01.svg" alt="图 1" /></div>

  图 1.3

- **4.** 差分方程 $y[n]-0.5y[n-1]=x[n]$ 描述一个起始松弛的离散时间系统，试求当输入信号 $x[n]=1+(-1)^n$，$-\infty<n<\infty$ 时系统的输出 $y[n]$。

- **6.** 某一个实的连续时间因果稳定系统具有最小相移，其频率响应 $H(\omega)$ 满足关系

  $$
  |H(\omega)|^2=\frac{\omega^2+9}{\omega^4+5\omega^2+4},
  $$

  试求系统函数 $H(s)$，并概画出零极点图和收敛域。

- **7.** 已知 $x(t)=\dfrac{\sin(\pi t)}{\pi t}$，$y(t)=\Bigl[\dfrac{\sin(\pi t/2)}{\pi t}\Bigr]^2$，求 $x(t)$ 和 $y(t)$ 的互相关函数 $R_{xy}(t)$。

## 四、（20 分）

某一个稳定的 LTI 系统，已知其系统函数 $H(z)$ 的零点为 $z_1=-4$，$z_2=2$，极点为 $p_1=-0.25$，$p_2=0.5$。而且该系统对于常数序列的放大系数为 $-1$。试求：

1. 该系统所对应的差分方程，给出它由一阶系统级联实现的方框图；（4 分）

2. 概画该系统的幅频响应特性曲线和相频响应特性曲线；（6 分）

3. 当输入 $x[n]=(0.5)^{n-3}u[n]$ 时，已知 $y[0]=-4$，$y[-1]=8$，求该系统的零输入响应 $y_{zi}[n]$ 和零状态响应 $y_{zs}[n]$。（10 分）
