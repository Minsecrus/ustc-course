---
title: "2021 年春季学期人工智能基础期末试卷"
---

# 2021 年春季学期人工智能基础期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/cs/ai-fundamentals/2021-spring-final-answers) / [试题+答案](/cs/ai-fundamentals/2021-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/ai-fundamentals/pdf/2021-spring-final.pdf) · [⬇️ 下载 PDF（115 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/ai-fundamentals/pdf/2021-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/ai-fundamentals/latex/2021-spring-final/2021-spring-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/ai-fundamentals/raw/2021-spring-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/ai-fundamentals/raw/2021-spring-final-2.md)

</div>

## 一、判断题（10 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>如果 <span class="tex-math">h_1</span> 和 <span class="tex-math">h_2</span> 是两个可采纳（admissible）启发式函数，那在 A* 算法中，使用启发式函数 <span class="tex-math">h_3(n)=\max(h_1(n),h_2(n))</span> 一定比使用启发式函数 <span class="tex-math">h_4(n)=\min(h_1(n),h_2(n))</span> 更好。 （）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>对于任何决策树上的根节点，其信息增益（Information Gain）一定不比树中其他节点的信息增益少。 （）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>随着 <span class="tex-math">k</span>-NN 分类器中使用的 <span class="tex-math">k</span> 值从 1 逐渐增加到 <span class="tex-math">n</span>（即训练样本的总数），训练集上的分类精度将始终增加。 （）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>K-Means 聚类保证收敛（即算法会终止）。 （）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>一个使用 quadratic kernel <span class="tex-math">K(\mathbf{x},\mathbf{y})=(1+\mathbf{x}^{\mathrm{T}}\cdot\mathbf{y})^{2}</span> 的 SVM，可以正确分类这个数据集 <span class="tex-math">\{((1,1),+)</span>, <span class="tex-math">((1,-1),-)</span>, <span class="tex-math">((-1,1),-)</span>, <span class="tex-math">((-1,-1),+)\}</span>。 （）</p>
</dd>
</dl>
</div>

## 二、单项选择题（10 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>假设有一个状态空间，其中所有边（状态转移）的代价都是 1，同时我们没有启发式函数。我们想要使用节省空间的搜索算法（仅考虑边界（Fringe）在搜索期间存储的最大节点数），同时保证我们能找到最优解。在这种情况下，最好使用以下哪一种搜索方法？ （）</p>
<p>(A) 广度优先搜索（Breadth-First Search）<br />
(B) 深度优先搜索（Depth-First Search）<br />
(C) 迭代加深的深度优先搜索（Iterative-Deepening Search）<br />
(D) 一致代价搜索（Uniform-Cost Search）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>给定布尔随机变量 A、B 和 C，并且它们之间没有独立性或条件独立性假设，以下哪一项等于 <span class="tex-math">P(A,B,C)</span>？ （）</p>
<p>(A) <span class="tex-math">P(A\mid B)P(B\mid C)P(C\mid A)</span><br />
(B) <span class="tex-math">P(C\mid A,B)P(A)P(B)</span><br />
(C) <span class="tex-math">P(A,B\mid C)P(C)</span><br />
(D) <span class="tex-math">P(A\mid B)P(B\mid C)P(C)</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>Naive Bayes 分类器做了以下哪项假设？ （）</p>
<p>(A) 所有属性都是独立的。<br />
(B) 给定输出标签，所有属性都是条件独立的。<br />
(C) 所有的属性都相互依赖。<br />
(D) 部分属性相互依赖。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>给定如下图汉诺塔问题（从初始状态到目标状态，每次只能移动一个顶端的圆盘，并且任何时候大盘不能叠在小盘上面），有三个盘子重量从小到大分别是 1，2，3，每步行动的代价（cost）为盘子的重量乘以盘子移动的距离（第一个杆子与第三个杆子距离为 2，相邻杆子距离为 1）。下列定义中不是可采纳（admissible）启发式函数的是？ （）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/ai-fundamentals/2021-spring-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>(A) 在第三个杆上的盘子数目。<br />
(B) 不在第三个杆上的盘子数目。<br />
(C) 不在第三个杆上的盘子重量。<br />
(D) 不在第三个杆上的盘子重量乘以它们与第三个杆子的距离。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>使用 K-Means 聚类算法将 7 个点聚类为 3 类。假设第一次迭代后，簇 C1、C2 和 C3 包含以下二维点：C1 包含两个点 <span class="tex-math">\{(0,6),(6,0)\}</span>，C2 包含三个点 <span class="tex-math">\{(2,2),(4,4),(6,6)\}</span>，C3 包含两个点 <span class="tex-math">\{(5,5),(7,7)\}</span>。哪些中心点可以生成这三簇？ （）</p>
<p>(A) C1: <span class="tex-math">(3,3)</span>，C2: <span class="tex-math">(4,4)</span>，C3: <span class="tex-math">(6,6)</span><br />
(B) C1: <span class="tex-math">(3,3)</span>，C2: <span class="tex-math">(6,6)</span>，C3: <span class="tex-math">(12,12)</span><br />
(C) C1: <span class="tex-math">(0,0)</span>，C2: <span class="tex-math">(48,48)</span>，C3: <span class="tex-math">(35,35)</span><br />
(D) 以上都不对。</p>
</dd>
</dl>
</div>

## 三、填空题（10 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>将下面图中的决策边界与最有可能产生此类决策边界的分类器算法相匹配。每个类的均值由实心圆表示（红点是圆圈的均值、绿点是叉号的均值）。</p>
<p>(1) Decision Tree Classifier（选择 A, B, 或 C） <span class="blank"></span><br />
(2) Linear Classifier（选择 A, B, 或 C） <span class="blank"></span><br />
(3) Nearest Neighbor Classifier（选择 A, B, 或 C） <span class="blank"></span></p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/ai-fundamentals/2021-spring-final-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>考虑下图，y 轴为预测误差（y 轴），x 轴为模型复杂度（x 轴）。图中显示测试/训练数据上的误差如何随着模型复杂度的增加而变化。图中标记了 (A)、(B)、(C) 三个区域，请将其分别对应为过拟合、欠拟合或理想模型复杂性：</p>
<p>(1) 过拟合（Overfitting）（选择 A, B, 或 C） <span class="blank"></span><br />
(2) 欠拟合（Underfitting）（选择 A, B, 或 C） <span class="blank"></span><br />
(3) 理想模型复杂性（Ideal Model Complexity）（选择 A, B, 或 C） <span class="blank"></span></p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/ai-fundamentals/2021-spring-final-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>考虑下列逻辑公式是否可以归结（resolve）。如果可以，请给出归结结果和所需的合一置换；否则，回答不可归结。</p>
<p>(1) <span class="tex-math">\forall x\,\forall y\,(P(x)\wedge Q(y))\rightarrow (R(x)\vee S(g(x),y))</span> 与 <span class="tex-math">\forall u\,\forall v\, S(g(u),h(u,v))\rightarrow R(h(v,u))</span><br />
<span class="blank"></span></p>
<p>(2) <span class="tex-math">\forall x\,\forall y\,(P(x)\wedge Q(y))\rightarrow (R(x)\vee S(g(x),y))</span> 与 <span class="tex-math">\forall w\,\forall z\,(P(h(w,z))\wedge Q(h(z,w)))\rightarrow R(w)</span><br />
<span class="blank"></span></p>
</dd>
</dl>
</div>

## 四、（12 分）

<div class="exam-body" v-pre>
<p>考虑以下在扩展节点 A 和 B 后生成的搜索树，其中每个边上都标注了相应的代价（cost），每个节点标有相应的启发式函数 <span class="tex-math">h</span> 的值。对于无信息搜索（uninformed search），假设子项从左到右展开。当有多个节点并列选择时，按字母顺序选择。针对下列搜索算法给出<strong>下一个</strong>应该扩展的节点。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>深度优先搜索（Depth-First search）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>一致代价搜索（Uniform-Cost search）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>贪心最优搜索（Greedy Best-First search）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>A* search</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/ai-fundamentals/2021-spring-final-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
</div>

## 五、（12 分）

<div class="exam-body" v-pre>
<p>在下面的博弈树中，轮到 Max 决策。每个叶子结点的数值代表对相应状态的评估结果。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>执行 Mini-Max 搜索并用其值标记每个分支节点（在分支结点对应的方框中填相应的数字）。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>采用 alpha-beta 剪枝，列出所有被剪枝的叶子结点。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>Max 的最佳走法是什么（A, B, 或 C）？ <span class="blank"></span></p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/ai-fundamentals/2021-spring-final-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
</div>

## 六、（14 分）

<div class="exam-body" v-pre>
<p>将下列句子分别用一阶逻辑公式表达，并进行推理（保持不同句子中谓词一致）。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>自然语言语句：</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>所有的机器人都是聪明的。</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>有些机器人是聪明的。</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>Robbie 是一个机器人。</p>
</dd>
<dt><span>（4）</span></dt>
<dd>
<p>所有的机器人都对它的主人友好。</p>
</dd>
<dt><span>（5）</span></dt>
<dd>
<p>Bob 是 Robbie 的主人。</p>
</dd>
<dt><span>（6）</span></dt>
<dd>
<p>有些拥有机器人的人是聪明的。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>采用归结方法（Resolution）证明“Robbie 对 Bob 友好”。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>基于以上知识库，能否证明“Bob 是聪明的”？如果成立，请给出证明过程；如果不成立，请解释为什么。</p>
</dd>
</dl>
</div>

## 七、（16 分）

<div class="exam-body" v-pre>
<p>考虑如下具有 4 个布尔型随机变量的贝叶斯网络（Bayesian network）。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>计算 <span class="tex-math">P(\neg A,B,\neg C,D)</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>判断 <span class="tex-math">A</span> 与 <span class="tex-math">B</span> 在给定 <span class="tex-math">D</span> 时，是否条件独立？</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>计算 <span class="tex-math">P(A\mid B,C,D)</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>计算 <span class="tex-math">P(A\mid\neg D)</span>。</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/ai-fundamentals/2021-spring-final-fig-06.svg" alt="图 6" loading="lazy" /></span></div>
</div>
</div>

## 八、（16 分）

<div class="exam-body" v-pre>
<p>支持向量机：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>已知正例点 <span class="tex-math">x_1=(2,3)^{\mathrm{T}}</span>，<span class="tex-math">x_2=(3,3)^{\mathrm{T}}</span>，负例点 <span class="tex-math">x_3=(1,1)^{\mathrm{T}}</span>，试求硬间隔支持向量机（Hard Margin SVM）的最大间隔分离超平面和分类决策函数，并在图上画出分离超平面，指出所有的支持向量。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>现额外有一个点能被 SVM 正确分类且远离决策边界，如果将该点加入到训练集，SVM 的决策边界会受到影响吗？为什么？</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>现额外有一个点<strong>不能</strong>被当前的 SVM 正确分类且远离决策边界，如果将该点加入到训练集并将硬间隔支持向量机扩展为软间隔支持向量机（Soft Margin SVM），SVM 的决策边界会受到影响吗？为什么？</p>
</dd>
</dl>
</div>
