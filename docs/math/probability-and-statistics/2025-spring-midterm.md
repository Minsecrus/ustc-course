---
title: "2025 年春季学期概率论与数理统计期中试卷"
---

# 2025 年春季学期概率论与数理统计期中试卷

<div class="exam-links">

[下载 PDF（74 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2025-spring-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2025-spring-midterm/2025-spring-midterm.tex)

</div>

## 一、填空题（每小题 4 分，共 40 分，答案写在试卷上）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>连续抛掷两枚均匀骰子，每颗骰子出现的点数独立，令 <span class="tex-math">X = \min\{X_1, X_2\}</span>，其中 <span class="tex-math">X_1, X_2</span> 分别表示两颗骰子的点数，则 <span class="tex-math">P(X = 2) = \underline{\hspace{2cm}}</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知 <span class="tex-math">P(A|B) = 0.6</span>，<span class="tex-math">P(B) = 0.5</span>，<span class="tex-math">P(A) = 0.4</span>，则 <span class="tex-math">P(B|A)</span> 等于 <span class="blank"></span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设随机向量 <span class="tex-math">(U, V)</span> 的分布函数为 <span class="tex-math">\Phi(u)\Phi(2v + 1)</span>，其中 <span class="tex-math">\Phi</span> 为标准正态分布函数，则 <span class="tex-math">(U, V)</span> 服从二元正态分布 <span class="tex-math">N(\underline{\hspace{2.5cm}})</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">U</span> 的密度函数为 <span class="tex-math">f(u) = A \exp(u/2)\, I(u &lt; 0)</span>，则 <span class="tex-math">A = \underline{\hspace{2cm}}</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设随机变量 <span class="tex-math">U</span> 和 <span class="tex-math">V</span> 相互独立，<span class="tex-math">U</span> 的密度函数为 <span class="tex-math">f(u) = 2u\, I(0 &lt; u &lt; 1)</span>，且 <span class="tex-math">V</span> 的概率分布为 <span class="tex-math">P(V = 0) = P(V = 2) = 0.5</span>，则 <span class="tex-math">P(U + V &lt; 2.5) = \underline{\hspace{2cm}}</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>将 <span class="tex-math">n</span> 个球随机地投入 <span class="tex-math">m</span> 个盒子中（即：每球入盒等可能且相互独立），则有球的盒子个数的数学期望为 <span class="blank"></span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>如果 <span class="tex-math">X_1, \ldots, X_n</span> 独立同分布于参数为 <span class="tex-math">\lambda = 1</span> 的泊松分布，它们与随机变量 <span class="tex-math">N</span> 也独立，且 <span class="tex-math">N</span> 服从二项分布 <span class="tex-math">B(20, 1/2)</span>。记 <span class="tex-math">Y = \sum_{k=1}^{N} X_k</span>，则 <span class="tex-math">EY^2 = \underline{\hspace{2cm}}</span>。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>随机变量 <span class="tex-math">X</span> 服从正态分布 <span class="tex-math">N(0, 4)</span>，随机变量 <span class="tex-math">Y</span> 服从参数为 <span class="tex-math">1/2</span> 的指数分布，且 <span class="tex-math">\operatorname{Cov}(X, Y) = 1/2</span>。记 <span class="tex-math">Z = X - 2Y</span>，则 <span class="tex-math">X</span> 与 <span class="tex-math">Z</span> 的相关系数为 <span class="blank"></span>。</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>设随机变量 <span class="tex-math">X</span> 服从 <span class="tex-math">[-1, b]</span> 上的均匀分布，若切比雪夫不等式有 <span class="tex-math tex-display">P(|X - 1| &lt; \varepsilon) \ge \frac{2}{3},</span> 则 <span class="tex-math">b = \underline{\hspace{2cm}}</span>；<span class="tex-math">\varepsilon = \underline{\hspace{2cm}}</span>。</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>假设 <span class="tex-math">\{X_i\}_{i \ge 1}</span> 是独立同分布随机变量序列，且 <span class="tex-math">E(X_1) = \operatorname{Var}(X_1) = 1</span>，如果 <span class="tex-math tex-display">Y_n = c \sum_{i=1}^{n} \frac{X_{2i} - X_{2i-1}}{\sqrt{n}},</span> 则当常数 <span class="tex-math">c = \underline{\hspace{2cm}}</span> 时，由中心极限定理，<span class="tex-math">n</span> 充分大时 <span class="tex-math">Y_n</span> 近似服从标准正态分布。</p>
</dd>
</dl>
</div>

## 二、（15 分）

<div class="exam-body" v-pre>
<p>一台服务器每天使用一条通信信道与外界通信。该通信信道有三种状态：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>正常（<span class="tex-math">S_1</span>）：当天无任何故障，概率为 <span class="tex-math">P(S_1) = 0.8</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>部分故障（<span class="tex-math">S_2</span>）：存在部分损伤但仍能通信，概率为 <span class="tex-math">P(S_2) = 0.15</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>完全故障（<span class="tex-math">S_3</span>）：当天彻底失效，概率为 <span class="tex-math">P(S_3) = 0.05</span>。</p>
</dd>
</dl>
<p>每天运行结束后，通过一套自动诊断程序进行检测，诊断结果有两类：1. 测试通过（<span class="tex-math">T</span>）；2. 测试未通过（<span class="tex-math">F</span>）。诊断系统的特性为： <span class="tex-math tex-display">\begin{align*}
P(T|S_1) &amp;= 0.99, &amp; P(F|S_1) &amp;= 0.01, \\
P(T|S_2) &amp;= 0.80, &amp; P(F|S_2) &amp;= 0.20, \\
P(T|S_3) &amp;= 0.10, &amp; P(F|S_3) &amp;= 0.90.
\end{align*}</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求一次检测结果为测试通过的概率 <span class="tex-math">P(T)</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>若检测结果为测试通过，求当天信道实际上为正常（<span class="tex-math">S_1</span>）状态的条件概率。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>若两天连续检测均未通过，求至少有一天的信道为完全故障（<span class="tex-math">S_3</span>）状态的条件概率（假设每天的检测独立，每天信道的状态也独立）。</p>
</dd>
</dl>
</div>

## 三、（15 分）

<div class="exam-body" v-pre>
<p>一生产线生产的产品成箱包装，每箱的重量是随机的，假设每箱平均重 <span class="tex-math">50</span> 千克，标准差为 <span class="tex-math">5</span> 千克，若用最大载重量为 <span class="tex-math">5</span> 吨的汽车承运，试利用中心极限定理说明每辆车最多可以装多少箱，才能保证不超载的概率大于 <span class="tex-math">0.977</span>。（<span class="tex-math">\Phi(2) = 0.977</span>，其中 <span class="tex-math">\Phi(x)</span> 是标准正态分布函数）</p>
</div>

## 四、（15 分）

<div class="exam-body" v-pre>
<p>设二维随机变量 <span class="tex-math">(X, Y)</span> 的概率密度为 <span class="tex-math tex-display">f(x, y) = \begin{cases}
24y(1 - x), &amp; 0 \le x \le 1,\; 0 \le y \le x; \\
0, &amp; \text{其他}.
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>分别求 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 的边缘密度，并判断 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 是否相互独立。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求条件概率密度 <span class="tex-math">f_{Y|X}(y|x)</span> 和 <span class="tex-math">f_{X|Y}(x|y)</span>。</p>
</dd>
</dl>
</div>

## 五、（15 分）

<div class="exam-body" v-pre>
<p>设随机变量 <span class="tex-math">X, Y</span> 独立同分布于正态分布 <span class="tex-math">N(0, 1/2)</span>，试求：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">E(|X - Y|)</span> 和 <span class="tex-math">\operatorname{Var}(|X - Y|)</span>；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">E[\max(X, Y)]</span> 和 <span class="tex-math">E[\min(X, Y)]</span>。</p>
</dd>
</dl>
<p><strong>附录</strong>分位数：<span class="tex-math">u_{0.0167} = 2.13</span>，<span class="tex-math">u_{0.025} = 1.960</span>，<span class="tex-math">u_{0.05} = 1.645</span>。</p>
</div>
