---
title: "2026 年春季学期实用随机过程期末试卷及参考解答"
---

# 2026 年春季学期实用随机过程期末试卷及参考解答

<div class="exam-links">

[试题](/math/applied-stochastic-processes-stat/2026-spring-final) / [答案](/math/applied-stochastic-processes-stat/2026-spring-final-answers) / **试题+答案** · [下载 PDF（105 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/applied-stochastic-processes-stat/pdf/2026-spring-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/applied-stochastic-processes-stat/latex/2026-spring-final/2026-spring-final.tex)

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
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>理由略。<span class="tex-math">\bm{P} = (P_{ij})_{N \times N}</span>，其中 <span class="tex-math">P_{ij} = \frac{1}{N-i+1}\mathbf{1}_{\{i \le j\}}</span>，<span class="tex-math">1 \le i, j \le N</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>共有 <span class="tex-math">N</span> 个等价类，常返类仅为 <span class="tex-math">\{N\}</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\mathbf{E}T = 1 + \sum_{k=1}^{N-1}\frac{1}{k}</span>。</p>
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
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>利用数学归纳法，可证明 <span class="tex-math">X_n</span> 服从 <span class="tex-math">\{0, 1, \dots, n\}</span> 上的均匀分布。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>常返、零常返。易知该 Markov 链是不可约的，故我们只需考虑状态 <span class="tex-math">0</span>。而由上小问可知 <span class="tex-math">n</span> 步转移概率 <span class="tex-math tex-display">P_{00}^n = \frac{1}{n+1}, \quad n = 0, 1, \dots.</span> 故由课本命题 4.2.3 可知状态 <span class="tex-math">0</span> 为常返的。再由定理 4.3.1（或定理 4.3.3）可知状态 <span class="tex-math">0</span> 为零常返的。</p>
</dd>
</dl>
</div>

## 三、（12 分）

<div class="exam-body" v-pre>
<p>已知在某个单一红细胞培养试验中，它经单位时间后以如下方式分裂成一对新细胞：以 <span class="tex-math">1/4</span> 的概率产生两个红细胞，以 <span class="tex-math">2/3</span> 的概率产生一个红细胞和一个白细胞，以 <span class="tex-math">1/12</span> 的概率产生两个白细胞。设每个新产生的红细胞经单位时间后又以上述同样方式分裂，而每个白细胞经单位时间后死亡。试求该培养试验最终无法继续的概率。</p>
<p><strong>【解答】</strong> 由题意，我们仅可考虑红细胞的数量，此时可对应一个分支过程，且其后代分布为 <span class="tex-math tex-display">\mathbf{P}(Z = 0) = \frac{1}{12}, \quad \mathbf{P}(Z = 1) = \frac{2}{3}, \quad \mathbf{P}(Z = 2) = \frac{1}{4}.</span> 该分布的概率生成函数为 <span class="tex-math tex-display">\phi(s) = \frac{1}{12} + \frac{2}{3}s + \frac{1}{4}s^2.</span> 由课本定理 4.5.1 可知所求概率为方程 <span class="tex-math">\phi(s) = s</span> 的最小正根。解之可得培养试验最终无法继续的概率为 <span class="tex-math">1/3</span>。</p>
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
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>是生灭过程。因为仅相邻状态间有转移。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（本小题可只给出矩阵非零元素的表示式。）</p>
<p>该生灭过程的生长率和死亡率分别为 <span class="tex-math tex-display">\begin{cases}
  \lambda_i = q_{i,i+1} = (M-i)\lambda, &amp; i = 0, 1, \dots, M-1; \\
  \mu_i = q_{i,i-1} = i\mu, &amp; i = 1, \dots, M.
  \end{cases}</span> 故 <span class="tex-math">q_{ii} = -(q_{i,i+1} + q_{i,i-1}) = -(M-i)\lambda - i\mu</span>，即 <span class="tex-math">Q</span> 矩阵为 <span class="tex-math">(M+1)</span> 阶方阵，且 <span class="tex-math tex-display">Q =
  \begin{pmatrix}
  -M\lambda &amp; M\lambda &amp; 0 &amp; \cdots &amp; 0 \\
  \mu &amp; -(M-1)\lambda - \mu &amp; (M-1)\lambda &amp; \cdots &amp; 0 \\
  0 &amp; 2\mu &amp; -(M-2)\lambda - 2\mu &amp; \cdots &amp; 0 \\
  \vdots &amp; \vdots &amp; \vdots &amp; \ddots &amp; \vdots \\
  0 &amp; 0 &amp; 0 &amp; \cdots &amp; -M\mu
  \end{pmatrix},</span> 对嵌入链的转移概率矩阵 <span class="tex-math">\bm{P}</span>，我们有 <span class="tex-math">P_{0,1} = 1, P_{M,M-1} = 1</span> 及 <span class="tex-math tex-display">p_{i,i+1} = \frac{\lambda_i}{\lambda_i + \mu_i} = \frac{(M-i)\lambda}{(M-i)\lambda + i\mu} = 1 - p_{i,i-1}.</span> 从而， <span class="tex-math tex-display">\bm{P} =
  \begin{pmatrix}
  0 &amp; 1 &amp; 0 &amp; \cdots &amp; 0 \\[4pt]
  \dfrac{\mu}{(M-1)\lambda + \mu} &amp; 0 &amp; \dfrac{(M-1)\lambda}{(M-1)\lambda + \mu} &amp; \cdots &amp; 0 \\[10pt]
  0 &amp; \dfrac{2\mu}{(M-2)\lambda + 2\mu} &amp; 0 &amp; \cdots &amp; 0 \\[6pt]
  \vdots &amp; \vdots &amp; \vdots &amp; \ddots &amp; \vdots \\[4pt]
  0 &amp; 0 &amp; \cdots &amp; 1 &amp; 0
  \end{pmatrix}.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>易知 <span class="tex-math">X(t)</span> 的极限分布的取值范围仍然为 <span class="tex-math">\{0, 1, \dots, M\}</span>，设对应的概率为 <span class="tex-math">P = (p_0, p_1, \dots, p_M)</span>，其中 <span class="tex-math">p_i \ge 0</span> 且 <span class="tex-math">\sum_{i=0}^{M} p_i = 1</span>。由方程 <span class="tex-math tex-display">PQ = \mathbf{0}</span> 可知 <span class="tex-math">\lambda_i p_i = \mu_{i+1} p_{i+1}, \; i = 0, 1, \dots, M-1</span>。解方程组可得， <span class="tex-math tex-display">p_i = \binom{M}{i}\left(\frac{\lambda}{\lambda+\mu}\right)^i\left(\frac{\mu}{\lambda+\mu}\right)^{M-i}, \quad i = 0, 1, \dots, M,</span> 即 <span class="tex-math">X(t)</span> 的极限分布为参数分别是 <span class="tex-math">M</span> 和 <span class="tex-math">\lambda/(\lambda+\mu)</span> 的二项分布。</p>
<p><span>【原件手写批注（生灭过程递推求解）】 <span class="tex-math tex-display">p_n = \frac{\lambda_0 \lambda_1 \cdots \lambda_{n-1}}{\mu_1 \mu_2 \cdots \mu_n} p_0
  = \frac{M(M-1)\cdots(M-n+1)\lambda^n}{n!\mu^n} p_0
  = \binom{M}{n}\left(\frac{\lambda}{\mu}\right)^n p_0,</span> 由 <span class="tex-math">1 = \sum_{i=0}^{M}\binom{M}{i}\left(\frac{\lambda}{\mu}\right)^i p_0 = p_0\left(1+\frac{\lambda}{\mu}\right)^M</span>，得 <span class="tex-math">p_0 = \frac{\mu^M}{(\mu+\lambda)^M}</span>。</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>对任意 <span class="tex-math">i, j = 0, 1, \dots, M</span>，利用上面的结论易验证 <span class="tex-math tex-display">p_i q_{ij} = p_j q_{ji}</span> 成立，故该 Markov 链具有时间可逆性。<span>（原件手写批注：或直接用生灭过程性质判定。）</span></p>
</dd>
</dl>
</div>

## 五、（18 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\{X_n, n \ge 0\}</span> 为一离散时间 Markov 链，且其一步转移概率为 <span class="tex-math tex-display">P_{ij} = \frac{1}{\mathrm{e}(j-i)!}, \quad i = 0, 1, \dots;\; j = i, i+1, \dots.</span> 判断下列三个过程是否为鞅，并证明你的结论。</p>
<p>(1) <span class="tex-math">U_n = X_n - n</span>，(2) <span class="tex-math">V_n = U_n^2 - n</span>，(3) <span class="tex-math">W_n = \exp\{X_n - n(\mathrm{e}- 1)\}</span>。</p>
<p><strong>【解答】</strong> 均为鞅。直接验证鞅的定义即可。<span>（原件手写评分标注：<span class="tex-math">3 \times 6</span> 分。）</span></p>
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
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>令 <span class="tex-math">T_m = \inf\{s \ge 0, X(s) = m\}, \; m \ge 0</span>。由事件 <span class="tex-math">\{M(t) \ge m\}</span> 与 <span class="tex-math">\{T_m \le t\}</span> 等价，故对任意实数 <span class="tex-math">m \ge 0, x \le m</span>， <span class="tex-math tex-display">\begin{align*}
  \mathbf{P}(M(t) \ge m, X(t) \le x)
  &amp;= \mathbf{P}(T_m \le t, X(t) \le x) \\
  &amp;= \mathbf{P}(X(t) \le x \mid T_m \le t)\mathbf{P}(T_m \le t) \\
  &amp;= \mathbf{P}(X(t - T_m) \ge m - x \mid T_m \le t)\mathbf{P}(T_m \le t) \\
  &amp;= \mathbf{P}(X(t - T_m) \ge m - x, T_m \le t) \\
  &amp;= \mathbf{P}(X(t) \ge 2m - x, T_m \le t) \\
  &amp;= \mathbf{P}(X(t) \ge 2m - x).
\end{align*}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">\Phi</span> 和 <span class="tex-math">\phi</span> 分别表示标准正态分布的分布函数和密度函数，则由上可知， <span class="tex-math tex-display">\mathbf{P}(M(t) \ge m, X(t) \le x) = 1 - \Phi\!\left(\frac{2m - x}{\sqrt{t}}\right).</span> 从而，<span class="tex-math">M(t)</span> 和 <span class="tex-math">Y(t)</span><span>（原件此处印作 <span class="tex-math">Y(t)</span>，实为 <span class="tex-math">X(t)</span>）</span>的联合密度函数为 <span class="tex-math tex-display">\begin{align*}
  f_{M(t),X(t)}(m,x)
  &amp;= \frac{\partial^2}{\partial m \partial x} \Phi\!\left(\frac{2m - x}{\sqrt{t}}\right) \\
  &amp;= \frac{2}{\sqrt{t}}\frac{\partial}{\partial x}\phi\!\left(\frac{2m - x}{\sqrt{t}}\right) \\
  &amp;= -\frac{2}{t}\phi'(u)\big|_{u = (2m - x)/\sqrt{t}} \\
  &amp;= \frac{2(2m - x)}{\sqrt{2\pi t^3}}\mathrm{e}^{-\frac{(2m - x)^2}{2t}}, \quad m \ge 0, \; x \le m.
\end{align*}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>由于 <span class="tex-math">Y(t) = M(t) - X(t)</span>，由上小问可知 <span class="tex-math">(M(t), Y(t))</span> 的联合密度函数为（注意此时 Jacobi 行列式的绝对值为 <span class="tex-math">1</span>） <span class="tex-math tex-display">f_{M(t),Y(t)}(m,y) = \frac{2(m+y)}{\sqrt{2\pi t^3}}\mathrm{e}^{-\frac{(m+y)^2}{2t}}, \quad m &gt; 0, \; y &gt; 0.</span> 由此可求出 <span class="tex-math">Y(t)</span> 的边缘密度为 <span class="tex-math tex-display">f_{Y(t)}(y) = \frac{2}{\sqrt{2\pi t}}\mathrm{e}^{-\frac{y^2}{2t}}, \quad y &gt; 0.</span> 从而，<span class="tex-math">Y(t)</span> 与 <span class="tex-math">|X(t)|</span> 同分布。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>由上小问可知，所求条件密度为 <span class="tex-math tex-display">f_{M(t) \mid Y(t)=0}(m) = \frac{f_{M(t),Y(t)}(m,0)}{f_{Y(t)}(0)} = \frac{m}{t}\mathrm{e}^{-\frac{m^2}{2t}}, \quad m &gt; 0.</span></p>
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
<p><strong>【解答】</strong> (1) 数学归纳法。(2) 反证法。由于是不可约链，我们可假设所有状态均正常返。而由上小问可知，对任一给定的状态 <span class="tex-math">j \ge 0</span>， <span class="tex-math tex-display">1 = \sum_{i=0}^{\infty} P_{ij}^n \ge \sum_{i=0}^{N-1} P_{ij}^n \xrightarrow{n \to \infty} \frac{N}{\mu_{jj}}</span> 对任意正整数 <span class="tex-math">N</span> 成立，其中 <span class="tex-math">\mu_{jj} &gt; 0</span> 为状态 <span class="tex-math">j</span> 的平均常返时，而上式不可能成立。</p>
</div>
