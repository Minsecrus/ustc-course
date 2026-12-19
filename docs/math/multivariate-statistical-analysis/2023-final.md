---
title: "2023 年多元统计分析（A）期末试卷"
---

# 2023 年多元统计分析（A）期末试卷

<div class="exam-links">

**试题** / [答案](/math/multivariate-statistical-analysis/2023-final-answers) / [试题+答案](/math/multivariate-statistical-analysis/2023-final-with-answers) · [下载 PDF（108 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/multivariate-statistical-analysis/pdf/2023-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/multivariate-statistical-analysis/latex/2023-final/2023-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>法国 Decastar 巡回赛是世界上最大的国际田联十项全能（decathlon）赛事，比赛次序如下：</p>
<blockquote>
<p>第一天：100 米，跳远，铅球，跳高，400 米；<br />
第二天：100 米栏，铁饼，撑杆跳，标枪，1500 米。</p>
</blockquote>
<p>其中径赛跑步类以时间度量成绩（单位：秒，时间值越小越好），田赛包括跳跃和投掷项目，以高度或距离度量成绩（单位：米，值越大越好）。对 2004 年该赛事前 13 名运动员 10 项成绩的<strong>相关系数</strong>矩阵做主成分分析，前两个主成分 PC1 和 PC2 的载荷（即主成分方向）如下表所示</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: left;"></th>
<th style="text-align: right;">100 米</th>
<th style="text-align: right;">跳远</th>
<th style="text-align: right;">铅球</th>
<th style="text-align: right;">跳高</th>
<th style="text-align: right;">400 米</th>
<th style="text-align: right;">100 米栏</th>
<th style="text-align: right;">铁饼</th>
<th style="text-align: right;">撑杆跳</th>
<th style="text-align: right;">标枪</th>
<th style="text-align: right;">1500 米</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">PC1</td>
<td style="text-align: right;"><span class="tex-math">0.48</span></td>
<td style="text-align: right;"><span class="tex-math">-0.37</span></td>
<td style="text-align: right;"><span class="tex-math">-0.20</span></td>
<td style="text-align: right;"><span class="tex-math">-0.19</span></td>
<td style="text-align: right;"><span class="tex-math">0.34</span></td>
<td style="text-align: right;"><span class="tex-math">0.50</span></td>
<td style="text-align: right;"><span class="tex-math">-0.31</span></td>
<td style="text-align: right;"><span class="tex-math">0.03</span></td>
<td style="text-align: right;"><span class="tex-math">-0.01</span></td>
<td style="text-align: right;"><span class="tex-math">-0.31</span></td>
</tr>
<tr>
<td style="text-align: left;">PC2</td>
<td style="text-align: right;"><span class="tex-math">0.03</span></td>
<td style="text-align: right;"><span class="tex-math">0.00</span></td>
<td style="text-align: right;"><span class="tex-math">-0.43</span></td>
<td style="text-align: right;"><span class="tex-math">0.27</span></td>
<td style="text-align: right;"><span class="tex-math">-0.33</span></td>
<td style="text-align: right;"><span class="tex-math">-0.20</span></td>
<td style="text-align: right;"><span class="tex-math">-0.19</span></td>
<td style="text-align: right;"><span class="tex-math">-0.53</span></td>
<td style="text-align: right;"><span class="tex-math">-0.33</span></td>
<td style="text-align: right;"><span class="tex-math">-0.40</span></td>
</tr>
</tbody>
</table>
</div>
<p>请回答如下问题：</p>
<div class="minipage">
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>根据上述载荷，解释第一主成分 PC1 的含义。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>已知前两个主成分 PC1 和 PC2 的标准差分别为 <span class="tex-math">1.76, 1.42</span>，计算它们的累计方差贡献率。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>分析运动员的 PC 散点图（右图，数字代表运动员，大小代表名次），第一名（数字 1）的投掷类成绩如何（好、中、差）？他的 4 个径赛项目表现各如何（好、中、差）？最后一名（数字 13）有什么特点？</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p>跳高和撑杆跳是正相关还是负相关？图中跳远和 100 米方向相反说明了什么？1500 米作为径赛项目与其它径赛项目类似吗？简单解释原因。</p>
</dd>
</dl>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/multivariate-statistical-analysis/2023-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>国际天文学联合会于 2006 年将冥王星（Pluto）移除了太阳系九大行星之列，这主要是因为此前冥王星的质量被错误地高估了。冥王星所属的柯伊伯带（Kuiper）在太阳系的外围，聚集了大量小行星和彗星，有观点认为即使在该区域内冥王星在若干指标上也不是很突出，冥王星的降级在某种意义上说明了星体类型的定义不是一件容易的事情。一项研究收集了柯伊伯带 10 个较大行星（包含冥王星）的 5 个指标：</p>
<blockquote>
<p>Brightness：校正距离后的亮度；Albedo：光反射率；Distance：轨道与太阳之间最远的距离；Diameter：星体直径；Year：发现年份（年份越早代表越容易被发现。冥王星被发现于 1930 年，其它行星在 2003 年左右被发现）。</p>
</blockquote>
<p>假设两因子模型，基于<strong>相关系数</strong>矩阵得到因子载荷的极大似然估计如下：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">变量</th>
<th style="text-align: right;">Brightness</th>
<th style="text-align: right;">Albedo</th>
<th style="text-align: right;">Diameter</th>
<th style="text-align: right;">Distance</th>
<th style="text-align: right;">Year</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">因子 <span class="tex-math">F_1</span></td>
<td style="text-align: right;"><span class="tex-math">0.99</span></td>
<td style="text-align: right;"><span class="tex-math">0.97</span></td>
<td style="text-align: right;"><span class="tex-math">0.81</span></td>
<td style="text-align: right;"><span class="tex-math">0.12</span></td>
<td style="text-align: right;"><span class="tex-math">-0.39</span></td>
</tr>
<tr>
<td style="text-align: center;">因子 <span class="tex-math">F_2</span></td>
<td style="text-align: right;"><span class="tex-math">0.00</span></td>
<td style="text-align: right;"><span class="tex-math">0.12</span></td>
<td style="text-align: right;"><span class="tex-math">-0.58</span></td>
<td style="text-align: right;"><span class="tex-math">0.42</span></td>
<td style="text-align: right;"><span class="tex-math">0.87</span></td>
</tr>
</tbody>
</table>
</div>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>请解释两个因子的含义。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>试计算各个变量的特殊方差。两因子模型对哪个或哪些变量拟合较差？</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>总方差等于多少？试计算因子 <span class="tex-math">F_1, F_2</span> 分别解释总方差的比例及两者的累计方差解释比例。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>聚合层次聚类方法在初始步骤将每个物件看作一个类，然后不断合并距离最小的类，其中两个类的单连结距离（single-linkage）定义为两个类元素之间距离的最小值。现假设 5 个物件 <span class="tex-math">a</span>–<span class="tex-math">e</span> 的距离矩阵如下 <span class="tex-math tex-display">D = \begin{array}{c|ccccc}
&amp; a &amp; b &amp; c &amp; d &amp; e \\
\hline
a &amp; 0 &amp; 1 &amp; 3 &amp; 4 &amp; 4 \\
b &amp; 1 &amp; 0 &amp; 2 &amp; 3 &amp; 5 \\
c &amp; 3 &amp; 2 &amp; 0 &amp; 3 &amp; 5 \\
d &amp; 4 &amp; 3 &amp; 3 &amp; 0 &amp; 2 \\
e &amp; 4 &amp; 5 &amp; 5 &amp; 2 &amp; 0 \\
\end{array}</span> 试应用单连结聚合层次聚类方法进行聚类，画出树图。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>假设 <span class="tex-math">X</span> 是 <span class="tex-math">n \times p</span> 矩阵（行为样本，列为变量），假设 <span class="tex-math">\mathbf{u} \in \mathbb{R}^n</span> 为 <span class="tex-math">n</span> 个样本的某种重要性计分，<span class="tex-math">\mathbf{v} \in \mathbb{R}^p</span> 为 <span class="tex-math">p</span> 个变量的重要性计分，<span class="tex-math">\|\mathbf{u}\| = \|\mathbf{v}\| = 1</span>。假设存在非 <span class="tex-math">0</span> 常数 <span class="tex-math">c_1, c_2</span> 使得 <span class="tex-math tex-display">X\mathbf{v} = c_1 \mathbf{u}, \qquad X^\top \mathbf{u} = c_2 \mathbf{v},</span> 证明 <span class="tex-math">c_1 = c_2</span>，其最大值为 <span class="tex-math">X</span> 的最大奇异值，并说明何时达到最大。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>假设 <span class="tex-math">W = (w_{ij})</span> 是元素非负的 <span class="tex-math">n \times p</span> 矩阵，<span class="tex-math">m = n + p</span>，<span class="tex-math">r = \operatorname{rank}(W)</span>。构造对称矩阵 <span class="tex-math">A</span> 如下 <span class="tex-math tex-display">A_{m \times m} = \begin{pmatrix} 0 &amp; W \\ W^\top &amp; 0 \end{pmatrix}.</span></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>假设 <span class="tex-math">W</span> 有奇异值分解 <span class="tex-math">W = U\Gamma V^\top</span>，其中 <span class="tex-math">\Gamma = \operatorname{diag}(\gamma_1, \dots, \gamma_r)</span> 是 <span class="tex-math">r \times r</span> 对角矩阵，<span class="tex-math">\gamma_1 \ge \dots \ge \gamma_r &gt; 0</span> 为 <span class="tex-math">W</span> 的奇异值，<span class="tex-math">U, V</span> 分别是 <span class="tex-math">n \times r</span> 和 <span class="tex-math">p \times r</span> 矩阵，满足 <span class="tex-math">U^\top U = V^\top V = I_r</span>。证明 <span class="tex-math">A</span> 的所有非零特征根为 <span class="tex-math">\gamma_1 \ge \dots \ge \gamma_r &gt; 0 &gt; -\gamma_r \ge \dots \ge -\gamma_1</span>，且 <span class="tex-math">\begin{pmatrix} U \\ V \end{pmatrix}</span> 和 <span class="tex-math">\begin{pmatrix} U \\ -V \end{pmatrix}</span> 的各列分别为正特征根和负特征根对应的特征向量。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>记 <span class="tex-math">\mathds{1}_m = (1, \dots, 1)^\top \in \mathbb{R}^m</span>，度数向量 <span class="tex-math">\mathbf{d} = A\mathds{1}_m</span>，度数对角矩阵 <span class="tex-math">D = \operatorname{diag}(\mathbf{d}) &gt; 0</span>。令拉普拉斯矩阵 <span class="tex-math">L = D - A</span>。对任何 <span class="tex-math">\mathbf{x} = (\mathbf{u}^\top, \mathbf{v}^\top)^\top \in \mathbb{R}^m</span>，其中 <span class="tex-math">\mathbf{u} = (u_1, \dots, u_n)^\top \in \mathbb{R}^n, \mathbf{v} = (v_1, \dots, v_p)^\top \in \mathbb{R}^p</span>，证明 <span class="tex-math tex-display">\mathbf{x}^\top L \mathbf{x} = \frac{1}{2} \sum_{i=1}^n \sum_{j=1}^p w_{ij}(u_i - v_j)^2,</span> <span class="exam-errata">（勘误：此处多出系数 <span class="tex-math">\frac{1}{2}</span>，正确式为 <span class="tex-math">\sum_{i=1}^n \sum_{j=1}^p w_{ij}(u_i - v_j)^2</span>。）</span> 由此说明 <span class="tex-math">L</span> 是非负定矩阵，且最小特征根为 <span class="tex-math">0</span>，<span class="tex-math">\mathds{1}_m</span> 是对应的特征向量。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>记号同 (b)，令无符号拉普拉斯矩阵 <span class="tex-math">Q = D + A</span>，证明 <span class="tex-math">Q</span> 是非负定矩阵，最小特征根为 <span class="tex-math">0</span>，特征向量为 <span class="tex-math">(\mathds{1}_n^\top, -\mathds{1}_p^\top)^\top</span>。</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>假设 <span class="tex-math">W_{p \times p} \sim W_p(n)</span>, <span class="tex-math">n \ge p</span>, <span class="tex-math">\mathbf{x}_{p \times 1} \sim N_p(\mathbf{0}, I_p)</span>，且 <span class="tex-math">W</span> 与 <span class="tex-math">\mathbf{x}</span> 独立。试证明 <span class="tex-math tex-display">\frac{|W|}{|W + \mathbf{x}\mathbf{x}^\top|} \sim \operatorname{Beta}\!\left(\frac{n - p + 1}{2}, \frac{p}{2}\right),</span> 其中 <span class="tex-math">|A|</span> 表示方阵 <span class="tex-math">A</span> 的行列式，<span class="tex-math">\operatorname{Beta}(\alpha, \beta)</span> 代表参数为 <span class="tex-math">\alpha &gt; 0, \beta &gt; 0</span> 的 beta 分布。</p>
</dd>
</dl>
</div>
