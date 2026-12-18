---
title: "2021 年春季学期人工智能基础期末试卷参考解答"
---

# 2021 年春季学期人工智能基础期末试卷参考解答

<div class="exam-links">

阅读：[试题](/cs/ai-fundamentals/2021-spring-final) / **答案** / [试题+答案](/cs/ai-fundamentals/2021-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/ai-fundamentals/pdf/2021-spring-final-answers.pdf) · [⬇️ 下载 PDF（121 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/ai-fundamentals/pdf/2021-spring-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/ai-fundamentals/latex/2021-spring-final/2021-spring-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/ai-fundamentals/raw/2021-spring-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/ai-fundamentals/raw/2021-spring-final-2.md)

</div>

## 一、判断题（10 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（本卷解答取自学生 sxl 所作参考答案，原注“不一定对”，仅供参考，以下照录。）</p>
<p><strong>正确</strong>。在 A* 算法中，启发式函数越接近实际成本，算法的效率越高。<span class="tex-math">h_3(n)=\max(h_1(n),h_2(n))</span> 总是大于或等于 <span class="tex-math">h_4(n)=\min(h_1(n),h_2(n))</span> 且依然是可采纳的，因此 <span class="tex-math">h_3</span> 能更紧密地逼近实际成本，导致更少的节点扩展和更高的效率。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>错误</strong>。根节点的分裂信息增益未必是整个树中最高的。根节点的信息增益仅代表它在所有特征中选择最佳特征的结果，但在树的下层节点可以根据不同的局部数据子集找到更高的信息增益。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>错误</strong>。随着 <span class="tex-math">k</span> 值从 1 增加到 <span class="tex-math">n</span>，最终每个点的最近邻都包括整个训练集，导致每个点被分配到多数类，从而分类精度不会持续增加，反而可能在某些 <span class="tex-math">k</span> 值下减少。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>正确</strong>。K-Means 聚类算法在每次迭代中都会减少（或至少不增加）聚类的总内距离，因此它必然会收敛到某个状态。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>正确</strong>。quadratic kernel <span class="tex-math">K(x,y)=(1+x^{T}\cdot y)^{2}</span> 可以将数据映射到一个更高维度的空间，在该空间中，这个数据集是线性可分的，因此 SVM 可以正确分类。</p>
</dd>
</dl>
</div>

## 二、单项选择题（10 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>(C)</strong> 迭代加深的深度优先搜索（Iterative-Deepening Search）。</p>
<p>解释：在所有边代价相等且没有启发式函数的情况下，广度优先搜索（BFS）可以保证找到最优解，但其空间复杂度较高。深度优先搜索（DFS）虽然节省空间，但不能保证找到最优解。迭代加深的深度优先搜索（IDS）结合了两者的优点，既能节省空间又能保证找到最优解。虽然一致代价搜索（UCS）也能找到最优解，但在所有边代价相等的情况下，它相当于 BFS，仍然会遇到空间复杂度问题。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>(B)</strong> <span class="tex-math">P(C\mid A,B)P(A)P(B)</span>（原文如此）。</p>
<p>解释：<span class="tex-math">P(A,B,C)</span> 可以用联合概率的链式规则表示，即 <span class="tex-math">P(A,B,C)=P(A)P(B\mid A)P(C\mid A,B)</span>。选项 (B) 是最接近这种形式的表示，其中 <span class="tex-math">P(A)P(B)</span> 表示顺序上的 <span class="tex-math">P(A)</span> 和 <span class="tex-math">P(B\mid A)</span>，而 <span class="tex-math">P(C\mid A,B)</span> 则是最后一步的条件概率。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>(B)</strong> 给定输出标签，所有属性都是条件独立的。</p>
<p>解释：Naive Bayes 分类器假设在给定类别标签的情况下，各个属性之间是条件独立的。这意味着每个属性对分类结果的贡献是独立的，不受其他属性的影响。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>(A)</strong> 在第三个杆上的盘子数目。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>(A)</strong> C1: <span class="tex-math">(3,3)</span>，C2: <span class="tex-math">(4,4)</span>，C3: <span class="tex-math">(6,6)</span>。</p>
<p>解释：K-Means 聚类的中心点应该是簇内点的均值。对于 C1 中心应为 <span class="tex-math">\big((0+6)/2,(6+0)/2\big)=(3,3)</span>；对于 C2 中心应为 <span class="tex-math">\big((2+4+6)/3,(2+4+6)/3\big)=(4,4)</span>；对于 C3 中心应为 <span class="tex-math">\big((5+7)/2,(5+7)/2\big)=(6,6)</span>。</p>
</dd>
</dl>
</div>

## 三、填空题（10 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>Decision Tree Classifier（决策树分类器）：决策树分类器通过递归地对数据进行分割来进行分类，因此其决策边界通常是非线性的，并且可以处理复杂的形状。图 (A) 显示了一个复杂的决策边界，这种边界通常由决策树分类器生成。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>Linear Classifier（线性分类器）：线性分类器使用一条直线或一个超平面来将数据分开，因此其决策边界总是线性的。图 (B) 显示了一条直线的决策边界，这种边界通常由线性分类器生成。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>Nearest Neighbor Classifier（最近邻分类器）：最近邻分类器基于数据点之间的距离进行分类，通常会产生多个分段的决策边界，这些边界是基于数据点的位置生成的。图 (C) 显示了分段的决策边界，这种边界通常由最近邻分类器生成。</p>
</dd>
</dl>
<p>因此，正确的匹配应该是：(1) Decision Tree Classifier：(A)；(2) Linear Classifier：(B)；(3) Nearest Neighbor Classifier：(C)。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>(1) 过拟合：C；(2) 欠拟合：A；(3) 理想模型复杂性：B。（原答案写作“C A B”。）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>为了判断逻辑公式是否可以归结，我们首先要将给定的公式转换为子句形式（Clausal Form）。以下是两个公式：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\forall x\,\forall y\,(P(x)\wedge Q(y))\rightarrow (R(x)\vee S(g(x),y))</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\forall u\,\forall v\, S(g(u),h(u,v))\rightarrow R(h(v,u))</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">\forall x\,\forall y\,(P(x)\wedge Q(y))\rightarrow (R(x)\vee S(g(x),y))</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">\forall w\,\forall z\,(P(h(w,z))\wedge Q(h(z,w)))\rightarrow R(w)</span></p>
</dd>
</dl>
<p>我们需要将这些公式转换为子句形式：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\forall x\,\forall y\,(\neg(P(x)\wedge Q(y))\vee R(x)\vee S(g(x),y))</span>；进一步转换：<span class="tex-math">\forall x\,\forall y\,(\neg P(x)\vee\neg Q(y)\vee R(x)\vee S(g(x),y))</span>；子句形式：<span class="tex-math">\{\neg P(x),\neg Q(y),R(x),S(g(x),y)\}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\forall u\,\forall v\,(\neg S(g(u),h(u,v))\vee R(h(v,u)))</span>；子句形式：<span class="tex-math">\{\neg S(g(u),h(u,v)),R(h(v,u))\}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">\forall w\,\forall z\,(\neg(P(h(w,z))\wedge Q(h(z,w)))\vee R(w))</span>；进一步转换：<span class="tex-math">\forall w\,\forall z\,(\neg P(h(w,z))\vee\neg Q(h(z,w))\vee R(w))</span>；子句形式：<span class="tex-math">\{\neg P(h(w,z)),\neg Q(h(z,w)),R(w)\}</span></p>
</dd>
</dl>
<p><strong>(1) 和 (2) 的归结：</strong></p>
<p>我们用以下子句来进行归结：<br />
1. <span class="tex-math">\{\neg P(x),\neg Q(y),R(x),S(g(x),y)\}</span>；<br />
2. <span class="tex-math">\{\neg S(g(u),h(u,v)),R(h(v,u))\}</span>。</p>
<p>为了归结，我们需要一个统一的置换，使得某些子句项可以匹配。我们选择 <span class="tex-math">S(g(x),y)</span> 和 <span class="tex-math">\neg S(g(u),h(u,v))</span> 来归结。为了统一 <span class="tex-math">S(g(x),y)</span> 和 <span class="tex-math">\neg S(g(u),h(u,v))</span>，我们需要：<span class="tex-math">g(x)=g(u)\Rightarrow x=u</span>；<span class="tex-math">y=h(u,v)</span>。</p>
<p>统一置换 <span class="tex-math">\theta=\{x/u,\ y/h(u,v)\}</span>。</p>
<p>将置换应用到子句中，我们得到：<br />
1. <span class="tex-math">\{\neg P(u),\neg Q(h(u,v)),R(u),S(g(u),h(u,v))\}</span>；<br />
2. <span class="tex-math">\{\neg S(g(u),h(u,v)),R(h(v,u))\}</span>。</p>
<p>应用归结：<span class="tex-math">R(u)</span> 与 <span class="tex-math">\neg S(g(u),h(u,v))</span> 可以消去，剩下的子句： <span class="tex-math tex-display">\{\neg P(u),\neg Q(h(u,v)),R(u),R(h(v,u))\}</span> 归结结果： <span class="tex-math tex-display">\{\neg P(u),\neg Q(h(u,v)),R(u),R(h(v,u))\}</span></p>
<p><strong>(2) 和 (4) 的归结：</strong></p>
<p>我们用以下子句来进行归结：<br />
1. <span class="tex-math">\{\neg P(x),\neg Q(y),R(x),S(g(x),y)\}</span>；<br />
2. <span class="tex-math">\{\neg P(h(w,z)),\neg Q(h(z,w)),R(w)\}</span>。</p>
<p>为了归结，我们需要统一以下项：<span class="tex-math">\neg P(x)</span> 和 <span class="tex-math">\neg P(h(w,z))</span> 需要统一：<span class="tex-math">x=h(w,z)</span>。</p>
<p>统一置换 <span class="tex-math">\theta=\{x/h(w,z)\}</span>。</p>
<p>将置换应用到子句中，我们得到：<br />
1. <span class="tex-math">\{\neg P(h(w,z)),\neg Q(y),R(h(w,z)),S(g(h(w,z)),y)\}</span>；<br />
2. <span class="tex-math">\{\neg P(h(w,z)),\neg Q(h(z,w)),R(w)\}</span>。</p>
<p>应用归结：<span class="tex-math">\neg P(h(w,z))</span> 与 <span class="tex-math">\neg P(h(w,z))</span> 可以消去，剩下的子句： <span class="tex-math tex-display">\{\neg Q(y),R(h(w,z)),S(g(h(w,z)),y),\neg Q(h(z,w)),R(w)\}</span> 归结结果： <span class="tex-math tex-display">\{\neg Q(y),R(h(w,z)),S(g(h(w,z)),y),\neg Q(h(z,w)),R(w)\}</span></p>
</dd>
</dl>
</div>

## 四、（12 分）

## 五、（12 分）

## 六、（14 分）

<div class="exam-body" v-pre>
<p><strong>1. 用一阶逻辑公式表达：</strong></p>
<p>谓词：<span class="tex-math">\text{Robot}(x)</span>：<span class="tex-math">x</span> 是机器人；<span class="tex-math">\text{Smart}(x)</span>：<span class="tex-math">x</span> 是聪明的；<span class="tex-math">\text{Friendly}(x,y)</span>：<span class="tex-math">x</span> 对 <span class="tex-math">y</span> 友好；<span class="tex-math">\text{Owner}(x,y)</span>：<span class="tex-math">x</span> 是 <span class="tex-math">y</span> 的主人。</p>
<p>语句：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\forall x\,(\text{Robot}(x)\rightarrow\text{Smart}(x))</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\exists x\,(\text{Robot}(x)\wedge\text{Smart}(x))</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\text{Robot}(\text{Robbie})</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\forall x\,\forall y\,(\text{Robot}(x)\wedge\text{Owner}(y,x)\rightarrow\text{Friendly}(x,y))</span></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p><span class="tex-math">\text{Owner}(\text{Bob},\text{Robbie})</span></p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p><span class="tex-math">\exists x\,\exists y\,(\text{Robot}(x)\wedge\text{Owner}(y,x)\wedge\text{Smart}(y))</span></p>
</dd>
</dl>
<p><strong>2. 证明“Robbie 对 Bob 友好”：</strong></p>
<p>目标子句：<span class="tex-math">\text{Friendly}(\text{Robbie},\text{Bob})</span>。</p>
<p>步骤：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>否定目标子句：<span class="tex-math">\neg\text{Friendly}(\text{Robbie},\text{Bob})</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>将所有前提和否定目标子句转换为子句集：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>C1: <span class="tex-math">\{\neg\text{Robot}(x),\ \text{Smart}(x)\}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>C2: <span class="tex-math">\{\text{Robot}(a),\ \text{Smart}(a)\}</span>（<span class="tex-math">a</span> 为 Skolem 常量）</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>C3: <span class="tex-math">\{\text{Robot}(\text{Robbie})\}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>C4: <span class="tex-math">\{\neg\text{Robot}(x),\ \neg\text{Owner}(y,x),\ \text{Friendly}(x,y)\}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>C5: <span class="tex-math">\{\text{Owner}(\text{Bob},\text{Robbie})\}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>C6: <span class="tex-math">\{\text{Robot}(b),\ \text{Owner}(c,b),\ \text{Smart}(c)\}</span>（<span class="tex-math">b</span>, <span class="tex-math">c</span> 为 Skolem 常量）</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>C7: <span class="tex-math">\{\neg\text{Friendly}(\text{Robbie},\text{Bob})\}</span></p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>应用归结规则：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>C8: <span class="tex-math">\{\neg\text{Owner}(\text{Bob},\text{Robbie})\}</span>（C4 和 C7 归结，合一置换：<span class="tex-math">\{x/\text{Robbie},\ y/\text{Bob}\}</span>）</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>C9: <span class="tex-math">\{\}</span>（C5 和 C8 归结）</p>
</dd>
</dl>
</dd>
</dl>
<p>结论：推导出空子句 <span class="tex-math">\{\}</span>，因此“Robbie 对 Bob 友好”得证。</p>
<p><strong>3. 证明“Bob 是聪明的”：</strong></p>
<p>目标子句：<span class="tex-math">\text{Smart}(\text{Bob})</span>。</p>
<p>分析：无法从已知知识库中直接或间接推导出 <span class="tex-math">\text{Smart}(\text{Bob})</span>。知识库只包含关于机器人聪明和友好的信息，以及 Bob 是 Robbie 主人的信息。没有信息表明拥有机器人的人是否一定是聪明的，即使有些拥有机器人的人是聪明的。</p>
<p>结论：无法基于以上知识库证明“Bob 是聪明的”。</p>
</div>

## 七、（16 分）

## 八、（16 分）

<div class="exam-body" v-pre>
<p><strong>1. 求解硬间隔 SVM：</strong></p>
<p>目标：找到一个最大间隔分离超平面 <span class="tex-math">w^{T}x+b=0</span>，并给出分类决策函数。</p>
<p>步骤：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>绘制样本点：将正例点 <span class="tex-math">x_1=(2,3)^{T}</span>，<span class="tex-math">x_2=(3,3)^{T}</span> 和负例点 <span class="tex-math">x_3=(1,1)^{T}</span> 绘制在二维坐标系中。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>寻找支持向量：通过观察，可以发现 <span class="tex-math">x_1</span> 和 <span class="tex-math">x_3</span> 是距离决策边界最近的点，因此它们是支持向量。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>计算间隔：支持向量到决策边界的距离为 <span class="tex-math">1/\|w\|</span>，最大间隔为 <span class="tex-math">2/\|w\|</span>。为了方便计算，我们可以将间隔固定为 1，此时支持向量到决策边界的距离为 <span class="tex-math">1/2</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>确定约束条件：根据支持向量到决策边界的距离，可以得到以下约束条件：<span class="tex-math">w^{T}x_1+b=1</span>，<span class="tex-math">w^{T}x_3+b=-1</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>求解 <span class="tex-math">w</span> 和 <span class="tex-math">b</span>：将 <span class="tex-math">x_1</span>, <span class="tex-math">x_2</span>（原文如此）代入约束条件，得到：<span class="tex-math">2w_1+3w_2+b=1</span>，<span class="tex-math">w_1+w_2+b=-1</span>。解方程组，得到 <span class="tex-math">w_1=2</span>, <span class="tex-math">w_2=-2</span>, <span class="tex-math">b=-3</span>（原文如此）。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>得到分离超平面：<span class="tex-math">2x_1-2x_2-3=0</span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>分类决策函数：<span class="tex-math">f(x)=\operatorname{sign}(w^{T}x+b)=\operatorname{sign}(2x_1-2x_2-3)</span>。</p>
</dd>
</dl>
<p><strong>2. 远离决策边界的正确分类点：</strong></p>
<p>结论：不会影响决策边界。</p>
<p>原因：SVM 的决策边界只由支持向量决定。远离决策边界的点对间隔没有影响，因此不会改变支持向量，也不会改变决策边界。</p>
<p><strong>3. 远离决策边界的错误分类点：</strong></p>
<p>结论：会影响决策边界。</p>
<p>原因：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>硬间隔 SVM 无法处理线性不可分的情况：硬间隔 SVM 要求所有样本点都被正确分类，无法处理存在错误分类点的情况。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>软间隔 SVM 允许一定的误差：软间隔 SVM 通过引入松弛变量，允许一些样本点不满足约束条件，从而可以处理线性不可分的情况。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>新的错误分类点会影响松弛变量的取值：为了最小化分类误差，软间隔 SVM 会调整决策边界，使得新的错误分类点的影响最小化。这可能会导致决策边界发生改变，以及新的支持向量的出现。</p>
</dd>
</dl>
<p>总结：硬间隔 SVM 对噪声和异常点非常敏感，只适用于线性可分的情况。软间隔 SVM 更 robust，可以处理线性不可分的情况，并且对噪声和异常点有一定的容忍度。</p>
</div>
