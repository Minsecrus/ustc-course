---
title: "2022 年春季学期实用随机过程期末试卷及参考解答"
---

# 2022 年春季学期实用随机过程期末试卷及参考解答

<div class="exam-links">

[试题](/math/applied-stochastic-processes-stat/2022-spring-final) / [答案](/math/applied-stochastic-processes-stat/2022-spring-final-answers) / **试题+答案** · [下载 PDF（138 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/applied-stochastic-processes-stat/pdf/2022-spring-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/applied-stochastic-processes-stat/latex/2022-spring-final/2022-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（每小题 3 分，总 18 分）判断题</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>一个时间可逆的连续时间马氏链的嵌入链也是时间可逆的。（）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">i \leftrightarrow j</span>，<span class="tex-math">j</span> 的周期为 <span class="tex-math">d &gt; 1</span>，则 <span class="tex-math">\lim_{n \to \infty} P_{ij}^{nd} = d/\mu_{jj}</span>，其中 <span class="tex-math">\mu_{jj}</span> 是马氏链相邻两次访问状态 <span class="tex-math">j</span> 的期望间隔时间。（）</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">S</span> 和 <span class="tex-math">T</span> 是一个随机变量序列的停时，则 <span class="tex-math">\min\{S, T\}</span> 也是一个停时。（）</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>半马氏过程是一类特殊的连续时间马氏过程。（）</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>设 <span class="tex-math">\{Z_n, n \ge 1\}</span> 为二阶矩存在有限的鞅，定义 <span class="tex-math">X_k = Z_k - Z_{k-1}</span>，<span class="tex-math">k \ge 1</span>，且约定 <span class="tex-math">Z_0 = 0</span>，则 <span class="tex-math">\mathsf{Var}(Z_n) = \sum_{k=1}^{n} \mathsf{Var}(X_k)</span>。（）</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>在布朗运动中，从 <span class="tex-math">0</span> 状态到达其它任一状态的平均时间皆为正无穷。（）</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) <strong>正确</strong>。但是嵌入链可逆不一定可以推出连续时间 Markov 链可逆。</p>
<p>(2) <strong>错误</strong>。反例：考虑一个离散时间（原文误作“连续”）Markov 链，其只有两个状态 <span class="tex-math">1, 2</span>，且状态 <span class="tex-math">1</span> 只能转移到 <span class="tex-math">2</span>，<span class="tex-math">2</span> 只能转移到 <span class="tex-math">1</span>，则这两个状态的周期为 <span class="tex-math">2</span>，但是 <span class="tex-math">\lim_{n \to \infty} P_{12}^{nd} = 0</span>。成立的结论应该是：若 <span class="tex-math">j</span> 的周期为 <span class="tex-math">d &gt; 1</span>，则 <span class="tex-math">\lim_{n \to \infty} P_{jj}^{nd} = d/\mu_{jj}</span>，其中 <span class="tex-math">\mu_{jj}</span> 是马氏链相邻两次访问状态 <span class="tex-math">j</span> 的期望间隔时间。</p>
<p>(3) <strong>正确</strong>。<span class="tex-math">S, T</span> 均由随机变量序列 <span class="tex-math">Z_1, \dots, Z_n</span> 决定（即 <span class="tex-math">\{S = n\}</span>、<span class="tex-math">\{T = n\}</span> 仅依赖 <span class="tex-math">Z_1, \dots, Z_n</span>）且 <span class="tex-math">\mathsf{P}(S &lt; \infty) = 1</span>、<span class="tex-math">\mathsf{P}(T &lt; \infty) = 1</span>，那么 <span class="tex-math">\min\{S, T\}</span> 也由 <span class="tex-math">Z_1, \dots, Z_n</span> 决定且 <span class="tex-math">\mathsf{P}(\min\{S, T\} &lt; \infty) = 1</span>，这就说明其为停时。</p>
<p>(4) <strong>错误</strong>。连续时间马氏过程是一类特殊的半马氏过程。</p>
<p>(5) <strong>正确</strong>。 <span class="tex-math tex-display">\mathsf{Var}(Z_n) = \mathsf{Var}\!\left(\sum_{i=1}^{n} X_i\right) = \sum_{i=1}^{n} \mathsf{Var}(X_i) + 2\sum_{1 \le i &lt; j \le n} \mathrm{Cov}(X_i, X_j),</span> 所以只需要证明对任意 <span class="tex-math">1 \le i &lt; j \le n</span> 有 <span class="tex-math">\mathrm{Cov}(X_i, X_j) = 0</span> 即可。先证明引理：<span class="tex-math">\mathsf{E}[Z_n \mid Z_1, \dots, Z_k] = Z_k</span>（<span class="tex-math">1 \le k \le n</span>）。由双重条件期望公式 <span class="tex-math">\mathsf{E}[X \mid U] = \mathsf{E}[\mathsf{E}[X \mid U, V] \mid U]</span>， <span class="tex-math tex-display">\mathsf{E}[Z_n \mid Z_1, \dots, Z_k]
  = \mathsf{E}\bigl[\mathsf{E}[Z_n \mid Z_1, \dots, Z_{n-1}] \mid Z_1, \dots, Z_k\bigr]
  = \mathsf{E}[Z_{n-1} \mid Z_1, \dots, Z_k]
  = \cdots
  = Z_k.</span> 事实上，对任意 <span class="tex-math">1 \le i &lt; j \le n</span>，由于 <span class="tex-math">j \ge 2</span>，由引理知 <span class="tex-math">\mathsf{E}[X_j] = \mathsf{E}[Z_j] - \mathsf{E}[Z_{j-1}] = 0</span>，从而 <span class="tex-math tex-display">\begin{align*}
  \mathrm{Cov}(X_i, X_j)
    &amp;= \mathsf{E}[X_i X_j] - \mathsf{E}[X_i]\mathsf{E}[X_j] = \mathsf{E}[X_i X_j] \\
    &amp;= \mathsf{E}\bigl[(Z_i - Z_{i-1})(Z_j - Z_{j-1})\bigr] \\
    &amp;= \mathsf{E}\bigl[\mathsf{E}[(Z_i - Z_{i-1})(Z_j - Z_{j-1}) \mid Z_1, \dots, Z_i]\bigr] \\
    &amp;= \mathsf{E}\bigl[(Z_i - Z_{i-1})\,\mathsf{E}[Z_j - Z_{j-1} \mid Z_1, \dots, Z_i]\bigr] \\
    &amp;= \mathsf{E}\bigl[(Z_i - Z_{i-1})(Z_i - Z_i)\bigr] = 0.
\end{align*}</span> <span class="exam-note">（注：参考解答中写作 <span class="tex-math">\mathsf{E}[X_i] = 0</span>，当 <span class="tex-math">i = 1</span> 时虽未必有 <span class="tex-math">\mathsf{E}[Z_1] = 0</span>，但因 <span class="tex-math">j \ge 2</span> 时 <span class="tex-math">\mathsf{E}[X_j] = 0</span>，故 <span class="tex-math">\mathrm{Cov}(X_1, X_j) = \mathsf{E}[X_1 X_j] = 0</span> 仍然成立。）</span></p>
<p>(6) <strong>正确</strong>。从 <span class="tex-math">0</span> 状态到达其他任意状态的平均时间为正无穷，但是到达其他状态的概率是 <span class="tex-math">1</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（总 21 分，其中附加题 5 分）现有一个粒子在一个圆周上做随机游动，圆周上有 <span class="tex-math">12</span> 个状态，按顺时针方向分别编号为 <span class="tex-math">1, 2, \dots, 12</span>。设 <span class="tex-math">X_n</span> 表示粒子在时刻 <span class="tex-math">n</span>（即第 <span class="tex-math">n</span> 步跳以后）所处的状态，且假设粒子的每一步跳都会等概率地往顺时针或逆时针方向跳一步。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（8 分）该过程长时间运行下去，求粒子处在状态 <span class="tex-math">k</span> 的概率；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（8 分）求粒子从状态 <span class="tex-math">12</span> 出发重新回到 <span class="tex-math">12</span> 状态平均需要跳的步数；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>【附加题，5 分】粒子从状态 <span class="tex-math">12</span> 出发，再次回到状态 <span class="tex-math">12</span> 之前访问过其它所有的 <span class="tex-math">11</span> 个状态的概率有多大？</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 转移概率矩阵为 <span class="tex-math tex-display">\mathbf{P} = \begin{pmatrix}
    0 &amp; \frac{1}{2} &amp; 0 &amp; \cdots &amp; 0 &amp; \frac{1}{2} \\
    \frac{1}{2} &amp; 0 &amp; \frac{1}{2} &amp; \cdots &amp; 0 &amp; 0 \\
    0 &amp; \frac{1}{2} &amp; 0 &amp; \ddots &amp; &amp; \vdots \\
    \vdots &amp; &amp; \ddots &amp; \ddots &amp; \frac{1}{2} &amp; 0 \\
    0 &amp; 0 &amp; \cdots &amp; \frac{1}{2} &amp; 0 &amp; \frac{1}{2} \\
    \frac{1}{2} &amp; 0 &amp; \cdots &amp; 0 &amp; \frac{1}{2} &amp; 0
  \end{pmatrix}_{12 \times 12}.</span> 这是一个双随机 Markov 链（见注），因此对所有 <span class="tex-math">i</span>，平稳概率为 <span class="tex-math">\pi_i = \frac{1}{12}</span>。</p>
<p>(2) <span class="tex-math">\mu_{12,12} = \dfrac{1}{\pi_{12}} = 12</span>。</p>
<p>(3) 对第一次转移的状态取条件： <span class="tex-math tex-display">\begin{align*}
  &amp;\mathsf{P}(\text{从状态 } 12 \text{ 出发，再次回到状态 } 12 \text{ 之前访问过其它所有的 } 11 \text{ 个状态}) \\
  &amp;\quad = \frac{1}{2}\mathsf{P}(\text{回到 } 12 \text{ 前访问所有其他状态} \mid \text{第一步转移到 } 1) \\
  &amp;\qquad + \frac{1}{2}\mathsf{P}(\text{回到 } 12 \text{ 前访问所有其他状态} \mid \text{第一步转移到 } 11).
\end{align*}</span> 由于转移概率均为 <span class="tex-math">\frac{1}{2}</span>，只需计算 <span class="tex-math">\mathsf{P}(\text{回到 } 12 \text{ 前访问所有其他状态} \mid \text{第一步转移到 } 1)</span>。由赌徒破产模型，这就相当于从财富 <span class="tex-math">1</span> 开始，赌徒先赢到 <span class="tex-math">11</span> 而不输光（回到 <span class="tex-math">0</span>，即状态 <span class="tex-math">12</span>）的概率，即 <span class="tex-math">\frac{1}{11}</span>。由对称性，所求概率为 <span class="tex-math">\frac{1}{11}</span>。</p>
<p><strong>注</strong>：双随机 Markov 链指的是转移概率矩阵的每一列（以及每一行）之和均为 <span class="tex-math">1</span> 的 Markov 链；有 <span class="tex-math">M</span> 个状态 <span class="tex-math">1, 2, \dots, M</span> 的此类链有平稳概率 <span class="tex-math">\pi_i = \frac{1}{M}</span>（<span class="tex-math">i = 1, \dots, M</span>），可直接代入平稳方程 <span class="tex-math">\pi_i = \sum_j \pi_j P_{ji}</span> 验证。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（每小题 6 分，总 24 分）假设一个加油站有 <span class="tex-math">3</span> 个加油停车位和 <span class="tex-math">2</span> 个加油工，来到加油站的汽车按一个 Poisson 过程到达，平均每 <span class="tex-math">10</span> 分钟到达一辆。如果驾驶员发现加油车位已经被占用，则自行离开。假设每辆车加油所需时间服从均值为 <span class="tex-math">20</span> 分钟的指数分布。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求到达加油站没有加油直接离开的车辆的平均占比；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求稳态情形下在加油站等待或正在加油的平均车辆个数；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求稳态情形下相邻两个忙期开始的平均间隔时间；</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>求稳态情形下一个忙期之内平均加油的车辆数。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 构建连续时间马氏链 <span class="tex-math">X(t)</span> 表示时刻 <span class="tex-math">t</span> 加油站停靠车辆数，则 <span class="tex-math">X(t) \in \{0, 1, 2, 3\}</span>。该马氏链可视为生灭过程，其出生率为 <span class="tex-math">\lambda_0 = \lambda_1 = \lambda_2 = \frac{1}{10}</span>，死亡率为 <span class="tex-math">\mu_1 = \frac{1}{20}</span>，<span class="tex-math">\mu_2 = \mu_3 = \frac{1}{10}</span>。求解平稳方程 <span class="tex-math tex-display">\begin{cases}
    \lambda_0 P_0 = \mu_1 P_1, \\
    \lambda_1 P_1 + \mu_1 P_1 = \mu_2 P_2 + \lambda_0 P_0, \\
    \lambda_2 P_2 + \mu_2 P_2 = \mu_3 P_3 + \lambda_1 P_1, \\
    \lambda_2 P_2 = \mu_3 P_3,
  \end{cases}</span> 并结合 <span class="tex-math">\sum_{i=0}^{3} P_i = 1</span>，解得平稳概率为 <span class="tex-math">P_0 = \frac{1}{7}</span>，<span class="tex-math">P_1 = P_2 = P_3 = \frac{2}{7}</span>。</p>
<p>(1) 即求解加油站有三辆车的时间的平均占比，长程状态下该事件占比即为 <span class="tex-math">P_3 = \frac{2}{7}</span>。</p>
<p>(2) 平均车辆数为 <span class="tex-math">P_1 + 2P_2 + 3P_3 = \frac{12}{7}</span>。</p>
<p>(3) 当加油站内没有汽车时为闲期，当加油站内有汽车时为忙期。稳态下两个忙期开始的平均时间间隔即为一个忙期加一个闲期的平均时间，与两个闲期开始的平均时间间隔一致。把闲期开始当作一次更新，一个更新区间包含一个闲期和一个忙期，可视作交替更新过程，因此 <span class="tex-math tex-display">P_0 = \frac{\mathsf{E}[\text{一个闲期的长度}]}{\mathsf{E}[\text{一个闲期的长度}] + \mathsf{E}[\text{一个忙期的长度}]}.</span> 由于闲期长度期望为 <span class="tex-math">\frac{1}{\lambda_0} = 10</span>，于是所求 <span class="tex-math">\mathsf{E}[\text{一个闲期的长度}] + \mathsf{E}[\text{一个忙期的长度}] = 70</span>（分钟）。</p>
<p><em>另一种方法</em>：由于一个忙期开始时加油站内汽车数必然为 <span class="tex-math">1</span>，忙期持续时间即为状态 <span class="tex-math">1</span> 首次到达状态 <span class="tex-math">0</span> 所需时间。设状态 <span class="tex-math">i</span> 首次到达状态 <span class="tex-math">0</span> 所需时间为 <span class="tex-math">T_i</span>，则由全概率公式 <span class="tex-math tex-display">\begin{align*}
  \mathsf{E}[T_1] &amp;= \frac{1}{3}\cdot\frac{1}{\lambda_1 + \mu_1} + \frac{2}{3}\left(\mathsf{E}[T_2] + \frac{1}{\lambda_1 + \mu_1}\right), \\
  \mathsf{E}[T_2] &amp;= \frac{1}{2}\left(\frac{1}{\lambda_2 + \mu_2} + \mathsf{E}[T_1]\right) + \frac{1}{2}\left(\frac{1}{\lambda_2 + \mu_2} + \mathsf{E}[T_3]\right), \\
  \mathsf{E}[T_3] &amp;= \frac{1}{\mu_3} + \mathsf{E}[T_2].
\end{align*}</span> 解得 <span class="tex-math">\mathsf{E}[T_1] = 60</span>，表明忙期平均时间为 <span class="tex-math">60</span>，从而 <span class="tex-math">\mathsf{E}[\text{一个闲期的长度}] + \mathsf{E}[\text{一个忙期的长度}] = 10 + 60 = 70</span>。</p>
<p>(4) 同上，将进入闲期当作一次更新，把加油车辆数看作报酬，由更新报酬过程知 <span class="tex-math tex-display">\lim_{t \to \infty} \frac{\mathsf{E}[\text{在 } (0, t) \text{ 加油车辆总数}]}{t}
  = \frac{\mathsf{E}[\text{一个忙期内加油车辆总数}]}{\mathsf{E}[\text{一个闲期的长度}] + \mathsf{E}[\text{一个忙期的长度}]}.</span> 另一方面，在稳态情况下， <span class="tex-math tex-display">\lim_{t \to \infty} \frac{\mathsf{E}[\text{在 } (0, t) \text{ 加油车辆总数}]}{t}
  = \text{实际进入加油车辆比例} \times \text{车辆到来速率}
  = \frac{5}{7} \times \frac{1}{10} = \frac{1}{14}.</span> 于是可得一个忙期内平均加油车辆数为 <span class="tex-math">\frac{1}{14} \times 70 = 5</span>。</p>
<p><strong>注</strong>：(1) 对于连续时间 Markov 链，利用交替更新过程，把回到状态 <span class="tex-math">i</span> 记录为一次更新、停留在 <span class="tex-math">i</span> 记为系统处于“开”状态，则两次回到状态 <span class="tex-math">i</span> 的平均时间与极限概率满足 <span class="tex-math">\mu_{ii} = \frac{1}{v_i P_i}</span>，其中 <span class="tex-math">v_i</span> 是离开状态 <span class="tex-math">i</span> 的总速率。(2) 对于 <span class="tex-math">M/M/s</span> 排队系统（到达率 <span class="tex-math">\lambda</span>，单台服务率 <span class="tex-math">\mu</span>，流量强度 <span class="tex-math">\rho = \frac{\lambda}{s\mu}</span>），生灭过程极限概率为 <span class="tex-math tex-display">P_0 = \left[1 + \sum_{n=1}^{s} \frac{1}{n!}\left(\frac{\lambda}{\mu}\right)^n + \frac{1}{s!}\frac{\rho}{1 - \rho}\left(\frac{\lambda}{\mu}\right)^s\right]^{-1},
  \qquad
  P_n = \begin{cases}
    \dfrac{1}{n!}\left(\dfrac{\lambda}{\mu}\right)^n P_0, &amp; n \le s, \\[6pt]
    \rho^{n-s}\dfrac{1}{s!}\left(\dfrac{\lambda}{\mu}\right)^s P_0, &amp; n &gt; s,
  \end{cases}</span> 系统内平均总顾客数为 <span class="tex-math">L = \sum_{n=0}^{\infty} n P_n = \frac{\lambda}{\mu} + \frac{1}{s!}\left(\frac{\lambda}{\mu}\right)^s \frac{\rho}{(1 - \rho)^2} P_0</span>，忙期期望为 <span class="tex-math">\mathsf{E}[B] = \frac{1}{v_0 P_0} - \frac{1}{\lambda} = \frac{1}{\lambda P_0} - \frac{1}{\lambda}</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="exam-note">（注：原扫描件中缺少第 4 题，本题据参考解答合集补全。）</span></p>
<p>（第 1 小题 10 分，第 2 小题 6 分，总 16 分）考虑分别具有参数 <span class="tex-math">\lambda_i, \mu_i</span> 的两个 <span class="tex-math">M/M/1</span> 系统，其中 <span class="tex-math">\lambda_i</span> 为顾客到达率，<span class="tex-math">\mu_i</span> 为服务率，<span class="tex-math">\lambda_i &lt; \mu_i</span>，<span class="tex-math">i = 1, 2</span>。假设它们共享同一个有限容量 <span class="tex-math">N</span> 的等待室，即当等待室满员时，所有潜在的到达者不管到哪一个队列都离开而消失。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>计算有 <span class="tex-math">n</span> 个人在第一个队列（当 <span class="tex-math">n &gt; 0</span> 时，一人在接受服务，其他 <span class="tex-math">n - 1</span> 个人在等待室）且有 <span class="tex-math">m</span> 个人在第二个队列的极限概率；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>该过程在平稳态下是时间可逆的吗？</p>
</dd>
</dl>
<p><strong>【解答】</strong> 设 <span class="tex-math">N_i(t)</span> 表示时刻 <span class="tex-math">t</span> 第 <span class="tex-math">i</span> 个排队系统中的顾客数，则向量过程 <span class="tex-math">\{(N_1(t), N_2(t)), t \ge 0\}</span> 是一个连续时间的马氏链，状态空间为 <span class="tex-math tex-display">\mathcal{A} = \{(n, 0) : n \le N + 1\} \cup \{(0, m) : m \le N + 1\} \cup \{(n, m) : n, m &gt; 0,\ n + m \le N + 2\}</span> （即等待人数 <span class="tex-math">\max(n - 1, 0) + \max(m - 1, 0) \le N</span>）。先考虑等待室能容纳无穷多人的情况，此时 <span class="tex-math">N_1(t), N_2(t)</span> 相互独立且分别时间可逆，那么向量过程 <span class="tex-math">(N_1(t), N_2(t))</span> 是时间可逆的（见下定理 1）。</p>
<p>(2) 有有限等待室的链是无限制链 <span class="tex-math">(N_1(t), N_2(t))</span> 在状态集合 <span class="tex-math">\mathcal{A}</span> 上的截止（且保持不可约），因此是时间可逆的（见下定理 2）。</p>
<p>(1) 由截止链的性质，截止链的极限概率是完整链在截止状态空间 <span class="tex-math">\mathcal{A}</span> 上的归一化限制。记截止链的极限概率为 <span class="tex-math">\widetilde{P}_{n,m}</span>，完整链的极限概率为 <span class="tex-math">P_{i,j}</span>，则 <span class="tex-math tex-display">\widetilde{P}_{n,m} = \frac{P_{n,m}}{\sum_{(i,j) \in \mathcal{A}} P_{i,j}} = \frac{\rho_1^n \rho_2^m}{\sum_{(i,j) \in \mathcal{A}} \rho_1^i \rho_2^j}, \qquad (n, m) \in \mathcal{A},</span> 其中 <span class="tex-math">\rho_k = \lambda_k / \mu_k</span>（<span class="tex-math">k = 1, 2</span>），且完整链的极限概率为 <span class="tex-math">P_{i,j} = (1 - \rho_1)\rho_1^i (1 - \rho_2)\rho_2^j</span>。</p>
<p><strong>注</strong>：以下是上述两个定理的证明。</p>
<p><strong>定理 1</strong>：如果 <span class="tex-math">\{X(t)\}</span> 和 <span class="tex-math">\{Y(t)\}</span> 是独立的连续时间马尔可夫链，两者都是时间可逆的，则 <span class="tex-math">\{(X(t), Y(t))\}</span> 也是一个时间可逆的连续时间马尔可夫链。</p>
<p><em>证</em>：以 <span class="tex-math">P_{ij}^x, v_i^x</span> 记 <span class="tex-math">X(t)</span> 的参数，<span class="tex-math">P_{lk}^y, v_l^y</span> 记 <span class="tex-math">Y(t)</span> 的参数，极限分布分别为 <span class="tex-math">P_i^x, P_l^y</span>。由独立性，<span class="tex-math">\{(X(t), Y(t))\}</span> 是连续时间马尔可夫链，其参数为 <span class="tex-math tex-display">v_{(i,l)} = v_i^x + v_l^y, \qquad
  P_{(i,l)(j,l)} = \frac{v_i^x}{v_i^x + v_l^y} P_{ij}^x, \qquad
  P_{(i,l)(i,k)} = \frac{v_l^y}{v_i^x + v_l^y} P_{lk}^y,</span> 且 <span class="tex-math">\lim_{t \to \infty} \mathsf{P}\{(X(t), Y(t)) = (i, l)\} = P_i^x P_l^y</span>。因此需要证明 <span class="tex-math tex-display">P_i^x P_l^y v_i^x P_{ij}^x = P_j^x P_l^y v_j^x P_{ji}^x</span> （即从 <span class="tex-math">(i, l)</span> 到 <span class="tex-math">(j, l)</span> 的概率流速率等于从 <span class="tex-math">(j, l)</span> 到 <span class="tex-math">(i, l)</span> 的速率），这由 <span class="tex-math">X(t)</span> 的时间可逆性 <span class="tex-math">P_i^x v_i^x P_{ij}^x = P_j^x v_j^x P_{ji}^x</span> 直接得出。对 <span class="tex-math">(i, l)</span> 和 <span class="tex-math">(i, k)</span> 的分析类似。</p>
<p><strong>定理 2</strong>：一个具有极限概率 <span class="tex-math">P_j</span>（<span class="tex-math">j \in S</span>）的时间可逆连续链，其截止在集合 <span class="tex-math">A \subset S</span> 而保持不可约的连续链也是时间可逆的，且具有极限概率 <span class="tex-math tex-display">P_j^A = \frac{P_j}{\sum_{i \in A} P_i}, \qquad j \in A.</span></p>
<p><em>证</em>：对给定的 <span class="tex-math">P_j^A</span>，需要证明 <span class="tex-math">P_i^A q_{ij} = P_j^A q_{ji}</span>（<span class="tex-math">i, j \in A</span>），这等价于 <span class="tex-math">P_i q_{ij} = P_j q_{ji}</span>（<span class="tex-math">i, j \in A</span>），而该式因原链时间可逆而成立。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（每小题 8 分，总 16 分）考虑一个简单随机游动，其中质点每次向右移动一个单位的概率为 <span class="tex-math">p \in (0, 1)</span>，往左移动一个单位的概率为 <span class="tex-math">q = 1 - p</span>。令 <span class="tex-math">S_n</span> 为质点时刻 <span class="tex-math">n</span>（即第 <span class="tex-math">n</span> 次跳之后）所处的位置，且假设 <span class="tex-math">S_0 = 0</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 <span class="tex-math">\{Z_n, n \ge 0\}</span> 为一个鞅，其中 <span class="tex-math tex-display">Z_n = \frac{1}{[4p(1-p)]^{n/2}} \left(\frac{1-p}{p}\right)^{S_n/2}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：对任意 <span class="tex-math">n \ge 1</span> 和 <span class="tex-math">a &gt; 1</span>， <span class="tex-math tex-display">\mathsf{P}\big(\max\{Z_1, \dots, Z_n\} &gt; a\big) \le \frac{1}{a}.</span></p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 设 <span class="tex-math">X_k</span> 为第 <span class="tex-math">k</span> 步的位移（<span class="tex-math">\mathsf{P}(X_k = 1) = p</span>，<span class="tex-math">\mathsf{P}(X_k = -1) = 1 - p</span>），则 <span class="tex-math">S_{n+1} = S_n + X_{n+1}</span>，且 <span class="tex-math">X_{n+1}</span> 与 <span class="tex-math">Z_1, \dots, Z_n</span> 独立。故 <span class="tex-math tex-display">\begin{align*}
  \mathsf{E}[Z_{n+1} \mid Z_1, \dots, Z_n]
    &amp;= \mathsf{E}\!\left[\frac{1}{[4p(1 - p)]^{(n+1)/2}} \left(\frac{1 - p}{p}\right)^{S_n/2} \left(\frac{1 - p}{p}\right)^{X_{n+1}/2} \;\middle|\; Z_1, \dots, Z_n\right] \\
    &amp;= \frac{1}{[4p(1 - p)]^{(n+1)/2}} \left(\frac{1 - p}{p}\right)^{S_n/2} \mathsf{E}\!\left[\left(\frac{1 - p}{p}\right)^{X_{n+1}/2}\right].
\end{align*}</span> 其中 <span class="tex-math tex-display">\mathsf{E}\!\left[\left(\frac{1 - p}{p}\right)^{X_{n+1}/2}\right]
  = p\left(\frac{1 - p}{p}\right)^{1/2} + (1 - p)\left(\frac{p}{1 - p}\right)^{1/2}
  = 2\sqrt{p(1 - p)}.</span> 代入即得 <span class="tex-math">\mathsf{E}[Z_{n+1} \mid Z_1, \dots, Z_n] = Z_n</span>。另外注意到 <span class="tex-math">Z_n</span> 恒正（且 <span class="tex-math">Z_0 = 1</span>），那么 <span class="tex-math">\mathsf{E}[|Z_n|] = \mathsf{E}[Z_n] = \mathsf{E}[Z_1] = 1 &lt; \infty</span>。故 <span class="tex-math">\{Z_n, n \ge 0\}</span> 为一个鞅。</p>
<p>(2) 因为 <span class="tex-math">\{Z_n\}</span> 为非负鞅（也是非负下鞅），由下鞅的 Kolmogorov（Doob）极大值不等式得 <span class="tex-math tex-display">\mathsf{P}\bigl(\max\{Z_1, \dots, Z_n\} &gt; a\bigr) \le \frac{\mathsf{E}[Z_n]}{a} = \frac{\mathsf{E}[Z_1]}{a} = \frac{1}{a}.</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">\{B(t), t \ge 0\}</span> 是一个标准布朗运动，定义随机变量序列 <span class="tex-math">Z_n = \sum_{k=1}^{n} B(k)</span>，<span class="tex-math">n \ge 1</span>，求 <span class="tex-math">Z_n</span> 的分布。</p>
<p><strong>【解答】</strong> 利用布朗运动的独立增量性和平稳增量性， <span class="tex-math tex-display">Z_n = \sum_{k=1}^{n} B(k) = nB(1) + (n - 1)\bigl(B(2) - B(1)\bigr) + \cdots + \bigl(B(n) - B(n - 1)\bigr).</span> 其中增量 <span class="tex-math">B(k) - B(k - 1) \sim N(0, 1)</span>（<span class="tex-math">B(0) = 0</span>），且对不同的 <span class="tex-math">k</span> 相互独立。因此 <span class="tex-math tex-display">Z_n = \sum_{k=1}^{n} B(k) \sim N\!\left(0, \sum_{k=1}^{n} k^2\right) = N\!\left(0, \frac{n(n + 1)(2n + 1)}{6}\right).</span></p>
</dd>
</dl>
</div>
