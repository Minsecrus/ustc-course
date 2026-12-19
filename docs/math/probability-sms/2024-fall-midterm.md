---
title: "2024 年秋季学期概率论期中试卷"
---

# 2024 年秋季学期概率论期中试卷

<div class="exam-links">

**试题** / [答案](/math/probability-sms/2024-fall-midterm-answers) / [试题+答案](/math/probability-sms/2024-fall-midterm-with-answers) · [下载 PDF（81 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-sms/pdf/2024-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-sms/latex/2024-fall-midterm/2024-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>（15 分）</strong> 掷两枚均匀硬币，详细写出概率空间三要素，并说明其上存在两个独立的随机变量。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>（15 分）</strong> 2024 年 8 月 4 日，在巴黎奥运会乒乓球男单决赛中，樊振东以 <span class="tex-math">4{:}1</span> 击败瑞典选手莫雷高德，夺得个人首枚奥运男单金牌。回答下面问题：</p>
<p>已知对决中樊振东的胜率高于莫雷高德，试问“3 局 2 胜制”和“5 局 3 胜制”哪一种竞赛规则对樊振东更有利？说明理由。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>（15 分）</strong> 若随机向量 <span class="tex-math">(X, Y)</span> 在单位圆盘 <span class="tex-math">D = \{(x, y) \mid x^2 + y^2 \le 1\}</span> 内均匀分布，求 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 的概率密度函数。<span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 相互独立吗？</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>（10 分）</strong> 设 <span class="tex-math">G_1, G_2</span> 是概率母函数，证明 <span class="tex-math">G_1 G_2</span> 和 <span class="tex-math">\alpha G_1 + (1-\alpha)G_2</span>（<span class="tex-math">0 \le \alpha \le 1</span>）也是概率母函数。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>（15 分）</strong> 只有两个候选人的选举中，每次投票只投给一位候选人且不能弃票，投票结果显示 T 有 <span class="tex-math">\alpha</span> 张选票，H 有 <span class="tex-math">\beta</span> 张选票，<span class="tex-math">\alpha \ge \beta</span>，求计票过程中 T 至多落后 H 一票的概率。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><strong>（15 分）</strong> 2024 年诺贝尔物理学奖授予 Hopfield 和 Hinton，表彰他们利用人工神经网络进行机器学习的基础性发现和发明。Hinton 辛顿在 Hopfield 网络想法基础上引入了玻尔兹曼机：给定连接两点间权重 <span class="tex-math">w_{ij} = w_{ji},\ w_{ii} = 0\ (\forall i \ne j)</span>，<span class="exam-errata">（勘误：括号条件“<span class="tex-math">\forall i \ne j</span>”应修饰 <span class="tex-math">w_{ij} = w_{ji}</span>，而非 <span class="tex-math">w_{ii} = 0</span>。）</span>定义取值于 <span class="tex-math">\{0, 1\}^n</span> 的 <span class="tex-math">n</span> 维随机向量 <span class="tex-math">\mathbf{X} = (X_1, \dots, X_n)</span> 的联合概率 <span class="tex-math tex-display">\mathbb{P}(\mathbf{X} = \mathbf{x}) = \frac{1}{Z_n} \exp\left\{\sum_{1 \le i &lt; j \le n} w_{ij} x_i x_j + \sum_{1 \le i \le n} b_i x_i\right\},</span> 这里配分函数为 <span class="tex-math tex-display">Z_n = \sum_{\mathbf{x} \in \{0, 1\}^n} \exp\left\{\sum_{1 \le i &lt; j \le n} w_{ij} x_i x_j + \sum_{1 \le i \le n} b_i x_i\right\}.</span> <span class="tex-math">\mathbf{X}^{(k)}</span> 表示 <span class="tex-math">\mathbf{X}</span> 去掉第 <span class="tex-math">k</span> 个分量后的向量，试证明条件期望 <span class="tex-math tex-display">\mathbb{E}(X_k \mid \mathbf{X}^{(k)}) = \frac{e^{b_k + \sum_{i:i \ne k} w_{ki} \mathbf{X}_i}}{1 + e^{b_k + \sum_{i:i \ne k} w_{ki} \mathbf{X}_i}}.</span></p>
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
</dd>
</dl>
</div>
