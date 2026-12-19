---
title: "2024 年秋季学期概率论期中试卷及参考解答"
---

# 2024 年秋季学期概率论期中试卷及参考解答

<div class="exam-links">

[试题](/math/probability-sms/2024-fall-midterm) / [答案](/math/probability-sms/2024-fall-midterm-answers) / **试题+答案** · [下载 PDF（132 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-sms/pdf/2024-fall-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-sms/latex/2024-fall-midterm/2024-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>（15 分）</strong> 掷两枚均匀硬币，详细写出概率空间三要素，并说明其上存在两个独立的随机变量。</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">H</span> 为硬币正面向上，<span class="tex-math">T</span> 为硬币反面向上。 <span class="tex-math tex-display">\begin{align*}
\Omega &amp;= \{HH, HT, TH, TT\} \\
\mathcal{F} &amp;= 2^{\Omega} = \{\Omega \text{ 的全体子集}\} \\
\mathbb{P} &amp;\text{ 为 } \Omega \text{ 上均匀分布，即 } \forall A \in \mathcal{F},\ \mathbb{P}(A) = \frac{|A|}{|\Omega|} = \frac{|A|}{4}.
\end{align*}</span> 设随机变量 <span class="tex-math">X_1</span>： <span class="tex-math tex-display">X_1 : \Omega \to \mathbb{R}.\quad X_1(HH) = X_1(HT) = 1,\ X_1(TH) = X_1(TT) = 0.</span> 即 <span class="tex-math">X_1</span> 取值由第一枚硬币决定。</p>
<p>随机变量 <span class="tex-math">X_2</span>： <span class="tex-math tex-display">X_2 : \Omega \to \mathbb{R}.\quad X_2(HH) = X_2(TH) = 1,\ X_2(TT) = X_2(HT) = 0.</span> 即 <span class="tex-math">X_2</span> 取值由第二枚硬币决定。注意到，<span class="tex-math">\forall i, j = 0/1</span>， <span class="tex-math tex-display">\mathbb{P}(X_1 = i) = \frac{1}{2},\quad \mathbb{P}(X_2 = j) = \frac{1}{2}.</span> <span class="tex-math tex-display">\mathbb{P}(X_1 = i, X_2 = j) = \frac{1}{4} = \mathbb{P}(X_1 = i)\mathbb{P}(X_2 = j).</span> 从而 <span class="tex-math">X_1, X_2</span> 独立。</p>
<p><span class="exam-note">（注：评分细则：概率空间三要素，<span class="tex-math">4+4+4</span>；构造随机变量 <span class="tex-math">3</span> 分。）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>（15 分）</strong> 2024 年 8 月 4 日，在巴黎奥运会乒乓球男单决赛中，樊振东以 <span class="tex-math">4{:}1</span> 击败瑞典选手莫雷高德，夺得个人首枚奥运男单金牌。回答下面问题：</p>
<p>已知对决中樊振东的胜率高于莫雷高德，试问“3 局 2 胜制”和“5 局 3 胜制”哪一种竞赛规则对樊振东更有利？说明理由。</p>
<p><strong>【解答】</strong> 记樊振东的胜率为 <span class="tex-math">p</span>，<span class="tex-math">p &gt; \frac{1}{2}</span>。三局两胜下，樊振东胜率为， <span class="tex-math tex-display">p^2 + 2p^2(1-p).</span> 五局三胜下，樊振东胜率为， <span class="tex-math tex-display">p^3 + 3p^3(1-p) + 6p^3(1-p)^2.</span> <span class="tex-math tex-display">\begin{align*}
p^3 + 3p^3(1-p) + 6p^3(1-p)^2 &amp;\vee p^2 + 2p^2(1-p) \\
p + 3p(1-p) + 6p(1-p)^2 &amp;\vee 1 + 2(1-p) \\
6p^3 - 15p^2 + 12p - 3 &amp;\vee 0 \\
2p^3 - 5p^2 + 4p - 1 &amp;\vee 0
\end{align*}</span> 记 <span class="tex-math">f(p) = 2p^3 - 5p^2 + 4p - 1</span>。 <span class="tex-math tex-display">f'(p) = 6p^2 - 10p + 4.</span> <span class="tex-math">f'(p)</span> 有零点 <span class="tex-math">\frac{2}{3}</span> 与 <span class="tex-math">1</span>。</p>
<p>从而 <span class="tex-math">f(p)</span> 在 <span class="tex-math">\left[\frac{1}{2}, \frac{2}{3}\right]</span> 上单调递增，在 <span class="tex-math">\left[\frac{2}{3}, 1\right]</span> 上单调递减。<span class="tex-math">f(p) \ge \min\!\left\{f\!\left(\frac{1}{2}\right), f(1)\right\} = 0</span>。从而五局三胜更有利。</p>
<p><span class="exam-note">（注：评分细则：答案 <span class="tex-math">4</span> 分，两个概率各 <span class="tex-math">3</span> 分，比大小理由 <span class="tex-math">5</span> 分。）</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>（15 分）</strong> 若随机向量 <span class="tex-math">(X, Y)</span> 在单位圆盘 <span class="tex-math">D = \{(x, y) \mid x^2 + y^2 \le 1\}</span> 内均匀分布，求 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 的概率密度函数。<span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 相互独立吗？</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">f_{X,Y}(x, y) = \frac{1}{\pi} \quad (x^2 + y^2 \le 1)</span> <span class="tex-math tex-display">f_Y(y) = \int_{-\sqrt{1-y^2}}^{\sqrt{1-y^2}} \frac{1}{\pi} \,\mathrm{d}x = \frac{2\sqrt{1-y^2}}{\pi} \quad (-1 \le y \le 1).</span> 同理，<span class="tex-math">f_X(x) = \dfrac{2\sqrt{1-x^2}}{\pi} \quad (-1 \le x \le 1)</span>。</p>
<p>不独立，注意到， <span class="tex-math tex-display">\mathbb{P}(X &gt; 0.9, Y &gt; 0.9) = 0,\quad \mathbb{P}(X &gt; 0.9) &gt; 0,\quad \mathbb{P}(Y &gt; 0.9) &gt; 0.</span> 从而，<span class="tex-math">\mathbb{P}(X &gt; 0.9, Y &gt; 0.9) \ne \mathbb{P}(X &gt; 0.9)\mathbb{P}(Y &gt; 0.9)</span>，不独立。</p>
<p><span class="exam-note">（注：评分细则：<span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 概率密度各五分，求的是联合概率密度 <span class="tex-math">-5</span> 分，求分布函数 <span class="tex-math">-8</span> 分；第二问不独立给 <span class="tex-math">1</span> 分，理由 <span class="tex-math">4</span> 分。）</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>（10 分）</strong> 设 <span class="tex-math">G_1, G_2</span> 是概率母函数，证明 <span class="tex-math">G_1 G_2</span> 和 <span class="tex-math">\alpha G_1 + (1-\alpha)G_2</span>（<span class="tex-math">0 \le \alpha \le 1</span>）也是概率母函数。</p>
<p><strong>【解答】</strong> 幂级数 <span class="tex-math">A(x) = \sum_{n=0}^{\infty} a_n x^n</span> 是概率母函数 <span class="tex-math">\Leftrightarrow a_n \ge 0,\ \sum_{n=0}^{\infty} a_n = 1</span>。</p>
<p>记 <span class="tex-math">G_1(s) = \sum_{n=0}^{\infty} a_n s^n</span>，<span class="tex-math">G_2(s) = \sum_{n=0}^{\infty} b_n s^n</span>。记 <span class="tex-math tex-display">G_1(s)G_2(s) = \sum_{n=0}^{\infty} c_n s^n.</span> 其中 <span class="tex-math">c_n = \sum_{i=0}^{n} a_i b_{n-i}</span>。容易验证， <span class="tex-math tex-display">c_n \ge 0,\quad \sum_{n=0}^{\infty} c_n = \sum_{n=0}^{\infty} a_n \sum_{n=0}^{\infty} b_n = 1.</span> <span class="tex-math">G_1(s)G_2(s)</span> 是概率母函数。 <span class="tex-math tex-display">\alpha G_1(s) + (1-\alpha)G_2(s) = \sum_{n=0}^{\infty} (\alpha a_n + (1-\alpha)b_n) s^n.</span> 容易验证， <span class="tex-math tex-display">\alpha a_n + (1-\alpha)b_n \ge 0,\quad \sum_{n=0}^{\infty} (\alpha a_n + (1-\alpha)b_n) = \alpha + (1-\alpha) = 1.</span> <span class="tex-math">\alpha G_1(s) + (1-\alpha)G_2(s)</span> 是概率母函数。</p>
<p><span class="exam-note">（注：评分细则：两个概率母函数各五分，需要验证（点出即可）各项系数非负，以及 <span class="tex-math">s=1</span> 处值为 <span class="tex-math">1</span>。）</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>（15 分）</strong> 只有两个候选人的选举中，每次投票只投给一位候选人且不能弃票，投票结果显示 T 有 <span class="tex-math">\alpha</span> 张选票，H 有 <span class="tex-math">\beta</span> 张选票，<span class="tex-math">\alpha \ge \beta</span>，求计票过程中 T 至多落后 H 一票的概率。</p>
<p><strong>【解答】</strong> 将投票的情况化为 <span class="tex-math">\mathbb{R}^2</span> 中的折线图，若第 <span class="tex-math">i</span> 票是投给 <span class="tex-math">A</span> 的，则折线往右上画一个单位长度，若第 <span class="tex-math">i</span> 票是投给 <span class="tex-math">B</span> 的，则折线往右下画一个单位长度。折线终点为 <span class="tex-math">(\alpha+\beta, \alpha-\beta)</span>。共 <span class="tex-math">C_{\alpha+\beta}^{\alpha}</span> 种可能情况。</p>
<p>考虑所有甲比乙落后的票数超过一票的情况，此时折线图与 <span class="tex-math">y = -2</span> 至少有一个交点，将第一个交点右侧的折线图关于 <span class="tex-math">y = -2</span> 对称，得到新的折线图 <span class="tex-math">\Gamma'</span>。<span class="exam-note">（注：原解答将候选人 T、H 分别改记为 <span class="tex-math">A</span>、<span class="tex-math">B</span> 及甲、乙。）</span></p>
<p>由反射原理，<span class="tex-math">\Gamma'</span> 全体恰为终点为 <span class="tex-math">(\alpha+\beta, -(\alpha-\beta+4))</span> 的折线全体。从而所求即， <span class="tex-math tex-display">1 - \frac{C_{\alpha+\beta}^{\alpha+2}}{C_{\alpha+\beta}^{\alpha}} = 1 - \frac{\beta(\beta-1)}{(\alpha+1)(\alpha+2)}.</span> <span class="exam-note">（注：由题目叙述可知任意一个投票的情况（即折线图）是等概率出现的。若用随机游走模型，则可以看作求 <span class="tex-math">\mathbb{P}(\dots \mid S_{\alpha+\beta} = \alpha-\beta)</span> 为条件概率！）</span></p>
<p><span class="exam-note">（注：评分细则：构造相应模型 <span class="tex-math">3</span> 分，使用反射原理 <span class="tex-math">7</span> 分，最终答案 <span class="tex-math">5</span> 分。）</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><strong>（15 分）</strong> 2024 年诺贝尔物理学奖授予 Hopfield 和 Hinton，表彰他们利用人工神经网络进行机器学习的基础性发现和发明。Hinton 辛顿在 Hopfield 网络想法基础上引入了玻尔兹曼机：给定连接两点间权重 <span class="tex-math">w_{ij} = w_{ji},\ w_{ii} = 0\ (\forall i \ne j)</span>，<span class="exam-errata">（勘误：括号条件“<span class="tex-math">\forall i \ne j</span>”应修饰 <span class="tex-math">w_{ij} = w_{ji}</span>，而非 <span class="tex-math">w_{ii} = 0</span>。）</span>定义取值于 <span class="tex-math">\{0, 1\}^n</span> 的 <span class="tex-math">n</span> 维随机向量 <span class="tex-math">\mathbf{X} = (X_1, \dots, X_n)</span> 的联合概率 <span class="tex-math tex-display">\mathbb{P}(\mathbf{X} = \mathbf{x}) = \frac{1}{Z_n} \exp\left\{\sum_{1 \le i &lt; j \le n} w_{ij} x_i x_j + \sum_{1 \le i \le n} b_i x_i\right\},</span> 这里配分函数为 <span class="tex-math tex-display">Z_n = \sum_{\mathbf{x} \in \{0, 1\}^n} \exp\left\{\sum_{1 \le i &lt; j \le n} w_{ij} x_i x_j + \sum_{1 \le i \le n} b_i x_i\right\}.</span> <span class="tex-math">\mathbf{X}^{(k)}</span> 表示 <span class="tex-math">\mathbf{X}</span> 去掉第 <span class="tex-math">k</span> 个分量后的向量，试证明条件期望 <span class="tex-math tex-display">\mathbb{E}(X_k \mid \mathbf{X}^{(k)}) = \frac{e^{b_k + \sum_{i:i \ne k} w_{ki} \mathbf{X}_i}}{1 + e^{b_k + \sum_{i:i \ne k} w_{ki} \mathbf{X}_i}}.</span></p>
<p><strong>【解答】</strong> 注意到， <span class="tex-math tex-display">\mathbb{P}(X_k = 0 \mid \mathbf{X}^{(k)}) + \mathbb{P}(X_k = 1 \mid \mathbf{X}^{(k)}) = 1.</span> <span class="tex-math tex-display">\begin{align*}
\frac{\mathbb{P}(X_k = 0 \mid \mathbf{X}^{(k)})}{\mathbb{P}(X_k = 1 \mid \mathbf{X}^{(k)})}
&amp;= \frac{\mathbb{P}(X_k = 0, \mathbf{X}^{(k)})}{\mathbb{P}(X_k = 1, \mathbf{X}^{(k)})}
\end{align*}</span> 除与 <span class="tex-math">x_k</span> 有关的项外取值都相同，消去。 <span class="tex-math tex-display">\begin{align*}
&amp;= \frac{e^{0+0}}{e^{\sum_{i:i \ne k} w_{ki} 1 \cdot \mathbf{X}_i + b_k \cdot 1}} \\
&amp;= e^{-\sum_{i:i \ne k} w_{ki} \mathbf{X}_i + b_k}
\end{align*}</span> <span class="exam-errata">（勘误：此处指数漏括号，应为 <span class="tex-math">e^{-\left(\sum_{i:i \ne k} w_{ki} \mathbf{X}_i + b_k\right)}</span>。）</span> 从而， <span class="tex-math tex-display">\mathbb{E}(X_k \mid \mathbf{X}^{(k)}) = \mathbb{P}(X_k = 1 \mid \mathbf{X}^{(k)}) = \frac{e^{b_k + \sum_{i:i \ne k} w_{ki} \mathbf{X}_i}}{1 + e^{b_k + \sum_{i:i \ne k} w_{ki} \mathbf{X}_i}}.</span></p>
<p><span class="exam-note">（注：评分细则：写出条件分布的值 <span class="tex-math">8</span> 分，写出期望 <span class="tex-math">7</span> 分，写出条件期望定义等酌情给分。）</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p><strong>（15 分）</strong> 设 <span class="tex-math">X_1, X_2, \dots, X_n</span> 相互独立且均服从参数为 <span class="tex-math">p</span> 的 Bernoulli 分布，记 <span class="tex-math">\mathbf{X} = (X_1, X_2, \dots, X_n)</span>。若当 <span class="tex-math">x \le y</span>（对所有分量 <span class="tex-math">x_i \le y_i</span>）时总有 <span class="tex-math">f(x) \le f(y)</span>，则称 <span class="tex-math">f : \{0, 1\}^n \to \mathbb{R}</span> 为递增函数。对递增函数 <span class="tex-math">f</span> 和 <span class="tex-math">g</span>，试证明</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>当 <span class="tex-math">n = 1</span> 时 <span class="tex-math">\mathrm{Cov}(f(X_1), g(X_1)) \ge 0</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>当 <span class="tex-math">n \ge 2</span> 时仍有 <span class="tex-math">\mathrm{Cov}(f(\mathbf{X}), g(\mathbf{X})) \ge 0</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) <span class="tex-math tex-display">\begin{align*}
&amp;\mathrm{Cov}(f(X_1), g(X_1)) \ge 0 \\
\Leftrightarrow\ &amp; \mathbb{E}[f(X_1)g(X_1)] \ge \mathbb{E}[f(X_1)]\mathbb{E}[g(X_1)] \\
\Leftrightarrow\ &amp; pf(1)g(1) + (1-p)f(0)g(0) \ge (pf(1) + (1-p)f(0)) \cdot (pg(1) + (1-p)g(0)) \\
\Leftrightarrow\ &amp; (p - p^2)(f(1)g(1) + f(0)g(0)) \ge p(1-p)(f(1)g(0) + f(0)g(1)) \\
\Leftrightarrow\ &amp; (p - p^2)(f(1) - f(0))(g(1) - g(0)) \ge 0
\end{align*}</span> 最后一项由 <span class="tex-math">f, g</span> 性质知成立。</p>
<p>(2) <strong>法一</strong>：使用归纳假设。记 <span class="tex-math">\mathbf{X}^n</span> 为删去最后一个变量的 <span class="tex-math">\mathbf{X}</span><span class="exam-note">（注：此处以 <span class="tex-math">n \to n+1</span> 作归纳，<span class="tex-math">\mathbf{X}</span> 表示 <span class="tex-math">n+1</span> 维向量，<span class="tex-math">\mathbf{X}^n = (X_1, \dots, X_n)</span>；下式 <span class="tex-math">f^*(x), g^*(x)</span> 代入第 <span class="tex-math">n+1</span> 个分量 <span class="tex-math">X_{n+1}</span> 取期望，并需用到 <span class="tex-math">X_{n+1}</span> 与 <span class="tex-math">\mathbf{X}^n</span> 独立。）</span> <span class="tex-math tex-display">\mathbb{E}[f(\mathbf{X})g(\mathbf{X})] = \mathbb{E}[\mathbb{E}[f(\mathbf{X})g(\mathbf{X}) \mid \mathbf{X}^n]].</span> 注意，<span class="tex-math">\forall \mathbf{X}^n</span>，<span class="tex-math">f^*(x) := f(\mathbf{X}^n, x)</span> 为递增函数。由 <span class="tex-math">n = 1</span> 的情况： <span class="tex-math tex-display">\mathbb{E}[f^*(x)g^*(x)] \ge \mathbb{E}[f^*(x)]\mathbb{E}[g^*(x)].</span> 由于上式对任意 <span class="tex-math">\mathbf{X}^n</span> 均成立，故 <span class="tex-math tex-display">\mathbb{E}[f(\mathbf{X})g(\mathbf{X}) \mid \mathbf{X}^n] \ge \mathbb{E}[f(\mathbf{X}) \mid \mathbf{X}^n]\mathbb{E}[g(\mathbf{X}) \mid \mathbf{X}^n].</span> <span class="tex-math">\mathbb{E}[f(\mathbf{X}) \mid \mathbf{X}^n]</span> 是关于 <span class="tex-math">\mathbf{X}^n</span> 的函数，记为 <span class="tex-math">F(\mathbf{X}^n)</span>，注意到它也是递增函数。从而由归纳假设， <span class="tex-math tex-display">\mathbb{E}[F(\mathbf{X}^n)G(\mathbf{X}^n)] \ge \mathbb{E}[F(\mathbf{X}^n)]\mathbb{E}[G(\mathbf{X}^n)].</span> 然而根据条件期望性质， <span class="tex-math tex-display">\mathbb{E}[F(\mathbf{X}^n)] = \mathbb{E}[\mathbb{E}[f(\mathbf{X}) \mid \mathbf{X}^n]] = \mathbb{E}[f(\mathbf{X})].</span> 综上，证毕。</p>
<p><strong>法二</strong>：（优先看法一）即证明， <span class="tex-math tex-display">\mathbb{E}[f(\mathbf{X})g(\mathbf{X})] \ge \mathbb{E}[f(\mathbf{X})]\mathbb{E}[g(\mathbf{X})]</span> 记 <span class="tex-math">\mathbf{X} = (\mathbf{Y}, X_n)</span>，使用数学归纳法。 <span class="tex-math tex-display">\begin{align*}
&amp;\mathbb{E}[f(\mathbf{X})g(\mathbf{X})] \\
=\ &amp; \mathbb{E}[\mathbb{E}[f(\mathbf{X})g(\mathbf{X}) \mid \mathbf{Y}]] \\
=\ &amp; \mathbb{E}[p(f(\mathbf{Y}, 1)g(\mathbf{Y}, 1)) + (1-p)(f(\mathbf{Y}, 0)g(\mathbf{Y}, 0))] \\
=\ &amp; p\mathbb{E}[f(\mathbf{Y}, 1)g(\mathbf{Y}, 1)] + (1-p)\mathbb{E}[f(\mathbf{Y}, 0)g(\mathbf{Y}, 0)].
\end{align*}</span> 我们观察 <span class="tex-math">f(\mathbf{Y}, 1)</span> 与 <span class="tex-math">g(\mathbf{Y}, 1)</span> 这两个函数，它们是 <span class="tex-math">\{0, 1\}^{n-1} \to \mathbb{R}</span> 的递增函数，由归纳假设， <span class="tex-math tex-display">\mathbb{E}[f(\mathbf{Y}, 1)g(\mathbf{Y}, 1)] \ge \mathbb{E}[f(\mathbf{Y}, 1)]\mathbb{E}[g(\mathbf{Y}, 1)].</span> <span class="tex-math">f(\mathbf{Y}, 0)</span> 与 <span class="tex-math">g(\mathbf{Y}, 0)</span> 同理。从而， <span class="tex-math tex-display">\begin{align*}
&amp;p\mathbb{E}[f(\mathbf{Y}, 1)g(\mathbf{Y}, 1)] + (1-p)\mathbb{E}[f(\mathbf{Y}, 0)g(\mathbf{Y}, 0)] \\
\ge\ &amp; p\mathbb{E}[f(\mathbf{Y}, 1)]\mathbb{E}[g(\mathbf{Y}, 1)] + (1-p)\mathbb{E}[f(\mathbf{Y}, 0)]\mathbb{E}[g(\mathbf{Y}, 0)]
\end{align*}</span> 为了方便，记 <span class="tex-math">h(1) = \mathbb{E}[f(\mathbf{Y}, 1)]</span>，<span class="tex-math">h(0) = \mathbb{E}[f(\mathbf{Y}, 0)]</span>。</p>
<p>记 <span class="tex-math">k(1) = \mathbb{E}[g(\mathbf{Y}, 1)]</span>，<span class="tex-math">k(0) = \mathbb{E}[g(\mathbf{Y}, 0)]</span>。 <span class="tex-math tex-display">\begin{align*}
&amp;p\mathbb{E}[f(\mathbf{Y}, 1)]\mathbb{E}[g(\mathbf{Y}, 1)] + (1-p)\mathbb{E}[f(\mathbf{Y}, 0)]\mathbb{E}[g(\mathbf{Y}, 0)] \\
=\ &amp; ph(1)k(1) + (1-p)k(0)h(0). \qquad (1)
\end{align*}</span> 同理利用条件期望， <span class="tex-math tex-display">\begin{align*}
&amp;\mathbb{E}[f(\mathbf{X})]\mathbb{E}[g(\mathbf{X})] \\
=\ &amp; p^2 h(1)g(1) + p(1-p)h(1)g(0) + p(1-p)h(0)g(1) + (1-p)^2 h(0)g(0). \qquad (2)
\end{align*}</span> <span class="exam-errata">（勘误：式 (2) 中四处 <span class="tex-math">g(1), g(0)</span> 均误写，应为 <span class="tex-math">k(1), k(0)</span>。）</span> 将 (1) 式与 (2) 式做差， <span class="tex-math tex-display">\begin{align*}
&amp;(1) - (2) \\
=\ &amp; p(1-p)(h(1) - h(0))(k(1) - k(0)).
\end{align*}</span> 由定义，<span class="tex-math">\forall \mathbf{Y}</span>，<span class="tex-math">f(\mathbf{Y}, 1) \ge f(\mathbf{Y}, 0)</span>，那么当然有 <span class="tex-math">\mathbb{E}[f(\mathbf{Y}, 1)] \ge \mathbb{E}[f(\mathbf{Y}, 0)]</span>，即 <span class="tex-math">h(1) \ge h(0)</span>，同理，<span class="tex-math">k(1) \ge k(0)</span>，从而， <span class="tex-math tex-display">p(1-p)(h(1) - h(0))(k(1) - k(0)) \ge 0.</span> 证毕。</p>
<p><span class="exam-note">（注：法二相比法一，区别在于把 <span class="tex-math">n = 1</span> 的情况重新再写了一遍。）</span></p>
<p><span class="exam-note">（注：评分细则：第一问 <span class="tex-math">5</span> 分，第二问 <span class="tex-math">10</span> 分。）</span></p>
</dd>
</dl>
</div>
