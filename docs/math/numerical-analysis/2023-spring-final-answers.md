---
title: "2023 年春季学期数值分析期末试卷（回忆版）参考解答"
---

# 2023 年春季学期数值分析期末试卷（回忆版）参考解答

<div class="exam-links">

阅读：[试题](/math/numerical-analysis/2023-spring-final) / **答案** / [试题+答案](/math/numerical-analysis/2023-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-analysis/pdf/2023-spring-final-answers.pdf) · [⬇️ 下载 PDF（56 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-analysis/pdf/2023-spring-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-analysis/latex/2023-spring-final/2023-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-analysis/raw/2023-spring-final.pdf)

</div>

1. 课本 ppt 都有。

   **注记：**正课的最后一节课会给出一些要求背诵的定理，从这题可以看出，除了背过程，还要背定理本身内容。

2. 注意到最大误差仅可能出现在 $-3, -2, 0$ 这三个点，所以临界情况是这三个点误差相同，列方程就可以解出答案。

   **注记：**作业 ppt 课本里面都有影子，但是不明显，需要深入理解平时内容。

3. 把 $f$ 在 $2/3$ 进行带二阶余项的泰勒展开就可以证明。

   **注记：**这题比较具有技巧，看个人数学分析学的怎么样吧。我反正是花了点时间瞪眼出来的。

4. 左边视为 $F(1)$，其中 $F(x) = \int_0^x f(x)\,\mathrm{d} x$，然后在 $0$ 处泰勒展开，右边每个 $f$ 在 $0$ 处泰勒展开，对比 $f^{(k)}(0)$ 的系数。

   **注记：**ppt 有类似的影子，但是作业课本基本没涉及。

5. 第一问考虑带余项的泰勒展开，取前 $k+1$ 项作为 $v$ 即可证明；第二问可以考虑用 $\phi - \phi_h$ 代替 $\phi$ 来证明，注意我这里的 $\phi_h$ 就是所谓取带余项泰勒展开的前 $k + 1$ 项。

   **注记：**这题纯纯泛函题。

6. 前三问基本都是泰勒展开证明，记住欧拉格式的定义就可以了；第四问也比较简单，注意不要忘记初值；第五问比较开放，先用 Jordan 标准型考虑，然后自适应调整步长就好了。

   **注记：**要求理解 ODE 那一块的本质。
