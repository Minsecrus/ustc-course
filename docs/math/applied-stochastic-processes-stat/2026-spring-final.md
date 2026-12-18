---
title: "2026 年春季学期实用随机过程期末试卷"
---

# 2026 年春季学期实用随机过程期末试卷

<div class="exam-links">

**试题** / [答案](/math/applied-stochastic-processes-stat/2026-spring-final-answers) / [试题+答案](/math/applied-stochastic-processes-stat/2026-spring-final-with-answers) · [下载 PDF（68 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/applied-stochastic-processes-stat/pdf/2026-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/applied-stochastic-processes-stat/latex/2026-spring-final/2026-spring-final.tex)

</div>

## 一、（12 分）

<div class="exam-body" v-pre>
<p>设一列随机变量 <span class="tex-math">\{X_n, n \ge 0\}</span> 满足 <span class="tex-math">X_0 = 1</span>，且对任意 <span class="tex-math">n \ge 1</span>，在给定 <span class="tex-math">X_{n-1}</span> 时，<span class="tex-math">X_n</span> 服从 <span class="tex-math">\{X_{n-1}, X_{n-1}+1, \dots, N\}</span> 上的均匀分布，其中 <span class="tex-math">N \ge 2</span> 为一个给定的正整数。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>简要说明该随机变量序列为一离散时间 Markov 链，并写出一步转移概率矩阵 <span class="tex-math">\bm{P}</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>指出该 Markov 链包含多少个等价类，请写出常返类所包含的状态。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>记 <span class="tex-math">T = \min\{n \ge 0 : X_n = N\}</span>，求期望 <span class="tex-math">\mathbf{E}T</span>。</p>
</dd>
</dl>
</div>

## 二、（14 分）

<div class="exam-body" v-pre>
<p>设离散时间 Markov 链 <span class="tex-math">\{X_n, n \ge 0\}</span> 满足 <span class="tex-math">X_0 = 0</span>，且一步转移概率为 <span class="tex-math tex-display">P_{ij} =
\begin{cases}
\dfrac{1}{(i+1)(i+2)}, &amp; \text{若}\; 0 \le j \le i, \\[8pt]
\dfrac{i+1}{i+2}, &amp; \text{若}\; j = i+1, \\[4pt]
0, &amp; \text{其他.}
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">X_n</span> 的分布，这里 <span class="tex-math">n</span> 为任一给定的正整数。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对任一状态 <span class="tex-math">i \in \{0, 1, 2, \dots\}</span>，它是否常返？是否正常返？证明你的结论。</p>
</dd>
</dl>
</div>

## 三、（12 分）

<div class="exam-body" v-pre>
<p>已知在某个单一红细胞培养试验中，它经单位时间后以如下方式分裂成一对新细胞：以 <span class="tex-math">1/4</span> 的概率产生两个红细胞，以 <span class="tex-math">2/3</span> 的概率产生一个红细胞和一个白细胞，以 <span class="tex-math">1/12</span> 的概率产生两个白细胞。设每个新产生的红细胞经单位时间后又以上述同样方式分裂，而每个白细胞经单位时间后死亡。试求该培养试验最终无法继续的概率。</p>
</div>

## 四、（24 分）

<div class="exam-body" v-pre>
<p>设某金工车间有 <span class="tex-math">M \ge 2</span> 台工业机器人，且它们独立地间歇性工作，即每工作参数为 <span class="tex-math">\mu</span> 的指数时间后休息参数为 <span class="tex-math">\lambda</span> 的指数时间。记 <span class="tex-math">X(t)</span> 表示时刻 <span class="tex-math">t</span> 正在工作的工业机器人台数，则 <span class="tex-math">\{X(t), t \ge 0\}</span> 为一个连续时间 Markov 链。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>该 Markov 链是否为一个生灭过程？简单说明理由。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>写出该 Markov 链的 <span class="tex-math">Q</span> 矩阵及其对应嵌入链的一步转移概率矩阵 <span class="tex-math">\bm{P}</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>当 <span class="tex-math">t \to \infty</span> 时，证明 <span class="tex-math">X(t)</span> 的极限分布为二项分布，并指出其参数。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>该 Markov 链是否时间可逆？证明你的结论。</p>
</dd>
</dl>
</div>

## 五、（18 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\{X_n, n \ge 0\}</span> 为一离散时间 Markov 链，且其一步转移概率为 <span class="tex-math tex-display">P_{ij} = \frac{1}{\mathrm{e}(j-i)!}, \quad i = 0, 1, \dots;\; j = i, i+1, \dots.</span> 判断下列三个过程是否为鞅，并证明你的结论。</p>
<p>(1) <span class="tex-math">U_n = X_n - n</span>，(2) <span class="tex-math">V_n = U_n^2 - n</span>，(3) <span class="tex-math">W_n = \exp\{X_n - n(\mathrm{e}- 1)\}</span>。</p>
</div>

## 六、（20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\{X(t), t \ge 0\}</span> 为标准 Brown 运动，且记 <span class="tex-math tex-display">M(t) = \max_{0 \le s \le t} X(s), \quad Y(t) = M(t) - X(t).</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对任意实数 <span class="tex-math">m \ge 0, x \le m</span>，证明：<span class="tex-math">\mathbf{P}(M(t) \ge m, X(t) \le x) = \mathbf{P}(X(t) \ge 2m - x)</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对任意 <span class="tex-math">t &gt; 0</span>，利用上小问结论求 <span class="tex-math">M(t)</span> 和 <span class="tex-math">X(t)</span> 的联合密度函数。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>证明：<span class="tex-math">Y(t)</span> 与 <span class="tex-math">|X(t)|</span> 同分布。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>在 <span class="tex-math">Y(t) = 0</span> 的条件下，求 <span class="tex-math">M(t)</span> 的条件密度函数。</p>
</dd>
</dl>
</div>

## 七、（附加题，10 分）

<div class="exam-body" v-pre>
<p>设状态空间为非负整值的离散时间 Markov 链 <span class="tex-math">\{X_n, n \ge 0\}</span> 不可约，且对任意状态 <span class="tex-math">j \ge 0</span>，有 <span class="tex-math">\sum_{i=0}^{\infty} P_{ij} = 1</span>。证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对任意状态 <span class="tex-math">j \ge 0</span> 和正整数 <span class="tex-math">n</span>，有 <span class="tex-math">\sum_{i=0}^{\infty} P_{ij}^n = 1</span>，这里 <span class="tex-math">P_{ij}^n</span> 表示 <span class="tex-math">n</span> 步转移概率。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若该 Markov 非周期，则它不可能含有正常返状态。</p>
</dd>
</dl>
</div>
