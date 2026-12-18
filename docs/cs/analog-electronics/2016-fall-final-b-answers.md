---
title: "2016 年秋季学期线性电子线路（B）期末试卷（A 卷）参考解答"
---

# 2016 年秋季学期线性电子线路（B）期末试卷（A 卷）参考解答

<div class="exam-links">

阅读：[试题](/cs/analog-electronics/2016-fall-final-b) / **答案** / [试题+答案](/cs/analog-electronics/2016-fall-final-b-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/pdf/2016-fall-final-b-answers.pdf) · [⬇️ 下载 PDF（63 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/analog-electronics/pdf/2016-fall-final-b-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/latex/2016-fall-final-b/2016-fall-final-b.tex) · [🗂️ 原合集（第 9-12 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/raw/linear-electronics-collection-2014-2016.pdf)

</div>

## 一、选择填空（每空 2 分，共 24 分）

1. （原卷手写）增加；基本不变。

2. （原卷手写）反向截止、反向击穿；反向击穿。

3. （原卷手写）共基；共基。

4. （原卷手写）$C_e$；增加。

5. （原卷手写）$R_1 \parallel R_2$ 或 $5\,\mathrm{k} \parallel 20\,\mathrm{k}$ 或 $4\,\mathrm{k}$；消除运放输入偏置电流产生的误差。

6. （原卷手写）$V_o = 5(V_{i2} - V_{i1})$；$\mathrm{CM1} + 1$。

## 二、分析与计算

1. 原卷仅有手写批注（非完整解答）：

   - $\mathrm{A}$ 点上方手写“$9\,\mathrm{V}$”（其旁另有潦草小字）；
   - 图右侧手写计算：$9 \times \dfrac{2}{2.5} = 9 \times \dfrac{8}{10}$；
   - 图下方手写草图：两个 $3\,\mathrm{V}$ 绕组与 $\mathrm{D2}$、$\mathrm{D3}$ 构成全波整流，$\mathrm{B}$ 点波形为负极性的全波整流脉冲。

2. （原卷手写解答）

   1）原卷在图旁手写：$-V_{GS} + I_D R = 3\,\mathrm{V}$，即 $V_{GS} = -3\,\mathrm{V} + I_D R$；并画出 $I_D$--$V_{GS}$ 图解（负载线过 $(-3\,\mathrm{V},\,0)$ 与 $(0,\,3/R)$，与过 $-0.7\,\mathrm{V}$ 的转移特性曲线相交于工作点；横轴下方另有两段带箭头的区间标注，似为 $V_{GS}$、$V_{GD}$，字迹潦草）：

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2016-fall-final-b-answers-fig-01.svg" alt="图 1" /></div>

   2）由回路方程与饱和区电流公式（$I_D = I_R = 0.1\,\mathrm{mA}$）：

   $$
   \begin{cases}
       V_{GS} = -3\,\mathrm{V} + I_D R \\
       I_D = 1 \cdot (V_{GS} + 0.7)^2
     \end{cases}
     \implies \pm\sqrt{0.1} = V_{GS} + 0.7 \implies V_{GS} \approx -1\,\mathrm{V}
   $$

   代入得 $-1\,\mathrm{V} = -3\,\mathrm{V} + 0.1 \cdot R$，故

   $$
   R \approx \frac{2}{0.1\,\mathrm{mA} } = 20\,\mathrm{k}\Omega
   $$

3. 原卷仅有手写批注：在图中 $\mathrm{T2}$ 旁标“CC”，$\mathrm{T1}$ 旁标“CE”（字迹潦草）。第 (2) 问原卷无解答。

   （整理者注：原卷批注如此；按电路结构，$\mathrm{T2}$ 基极经 $C_1$ 交流接地、信号由发射极输入、集电极输出，似应为共基（CB）组态。）

4. （原卷手写标注与解答；第 1）问原卷无解答）

   2）原卷在图中标注瞬时极性：$\mathrm{T1}$ 基极 $(+)$，$\mathrm{T1}$ 集电极（即 $\mathrm{T4}$ 基极）$(-)$，$\mathrm{T4}$ 发射极旁 $(-)$，$\mathrm{T4}$ 集电极（即 $\mathrm{T5}$ 基极）$(+)$，$\mathrm{T5}$ 集电极 $(-)$；级间反馈支路为 $\mathrm{T5}$ 集电极经 $R_f$（$3\,\mathrm{k}\Omega$）至 $\mathrm{T1}$ 基极，反馈线旁标注反馈量 $I_f$。

   3）手写反馈网络草图：$I_f$ 流经 $3\,\mathrm{k}$ 电阻，与 $4\,\mathrm{k}$ 电阻（$R_{c5}$）并联分流输出电流 $I_o$；信号源 $V_s$ 串联 $1\,\mathrm{k}$。

   <div class="tikz-fig"><img src="/assets/cs/analog-electronics/2016-fall-final-b-answers-fig-02.svg" alt="图 2" /></div>

   $$
   \begin{aligned}
   F_I &= \frac{I_f}{I_o} = \frac{4}{7} \\
     A_{If} &= \frac{I_o}{I_i} = \frac{7}{4} \\
     A_{vsf} &= \frac{V_o}{V_s} = \frac{I_o \cdot (6\,\mathrm{k} \parallel 6\,\mathrm{k})}{I_i \cdot 1\,\mathrm{k}\Omega} = \frac{21}{4}
   \end{aligned}
   $$
