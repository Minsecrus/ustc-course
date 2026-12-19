---
title: "2022 年春季学期实用随机过程期末试卷"
---

# 2022 年春季学期实用随机过程期末试卷

<div class="exam-links">

**试题** / [答案](/math/applied-stochastic-processes-stat/2022-spring-final-answers) / [试题+答案](/math/applied-stochastic-processes-stat/2022-spring-final-with-answers) · [下载 PDF（77 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/applied-stochastic-processes-stat/pdf/2022-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/applied-stochastic-processes-stat/latex/2022-spring-final/2022-spring-final.tex)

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
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">\{B(t), t \ge 0\}</span> 是一个标准布朗运动，定义随机变量序列 <span class="tex-math">Z_n = \sum_{k=1}^{n} B(k)</span>，<span class="tex-math">n \ge 1</span>，求 <span class="tex-math">Z_n</span> 的分布。</p>
</dd>
</dl>
</div>
