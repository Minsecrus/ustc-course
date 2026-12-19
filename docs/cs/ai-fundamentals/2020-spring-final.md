---
title: "2020 年春季学期人工智能基础期末试卷（A 卷）"
---

# 2020 年春季学期人工智能基础期末试卷（A 卷）

<div class="exam-links">

**试题** / [答案](/cs/ai-fundamentals/2020-spring-final-answers) / [试题+答案](/cs/ai-fundamentals/2020-spring-final-with-answers) · [下载 PDF（119 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/ai-fundamentals/pdf/2020-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/ai-fundamentals/latex/2020-spring-final/2020-spring-final.tex)

</div>

## 一、（10 分）是非题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>广度优先搜索是代价一致搜索的特例。（）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>深度优先搜索扩展的结点个数不会少于使用可采纳启发式的 A* 搜索算法。（）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>在命题逻辑中，以下关系成立：<span class="tex-math">A\Leftrightarrow B\models \neg A\vee B</span>。（）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>越复杂的模型越能有效的发现数据中的规律。（）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>主元分析（PCA）可以起到去噪的作用。（）</p>
</dd>
</dl>
</div>

## 二、（10 分）单项选择题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>如果问题存在最优解，并且搜索的单步耗散相同，则下面几种搜索算法中，（）必然可以得到该最优解。</p>
<dl class="exam-list">
<dt><span>A.</span></dt>
<dd>
<p>深度优先搜索</p>
</dd>
<dt><span>B.</span></dt>
<dd>
<p>深度有限搜索</p>
</dd>
<dt><span>C.</span></dt>
<dd>
<p>迭代深入深度优先搜索</p>
</dd>
<dt><span>D.</span></dt>
<dd>
<p>遗传算法</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>以下哪个一阶逻辑语句语法和语义上正确的表达了“每一个孩子都爱自己的母亲或父亲”：（）</p>
<dl class="exam-list">
<dt><span>A.</span></dt>
<dd>
<p><span class="tex-math">\forall x\ \mathit{Child}(x)\Rightarrow \mathit{Loves}(x,\mathit{Mother}(x)\vee \mathit{Father}(x))</span></p>
</dd>
<dt><span>B.</span></dt>
<dd>
<p><span class="tex-math">\forall x\ \neg\mathit{Child}(x)\vee \mathit{Loves}(x,\mathit{Mother}(x))\vee \mathit{Loves}(x,\mathit{Father}(x))</span></p>
</dd>
<dt><span>C.</span></dt>
<dd>
<p><span class="tex-math">\forall x\ \mathit{Child}(x)\wedge(\mathit{Loves}(x,\mathit{Mother}(x))\vee \mathit{Loves}(x,\mathit{Father}(x)))</span></p>
</dd>
<dt><span>D.</span></dt>
<dd>
<p><span class="tex-math">\forall x\ \mathit{Child}(x)\Rightarrow \mathit{Loves}(x,\mathit{Mother}(x))\wedge \mathit{Loves}(x,\mathit{Father}(x))</span></p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>搜索下列公式集，其中不可合一的是（）</p>
<dl class="exam-list">
<dt><span>A.</span></dt>
<dd>
<p><span class="tex-math">\{\,p(f(x),z),\ p(y,f(a))\,\}</span></p>
</dd>
<dt><span>B.</span></dt>
<dd>
<p><span class="tex-math">\{\,p(f(a),f(x)),\ p(y,y)\,\}</span></p>
</dd>
<dt><span>C.</span></dt>
<dd>
<p><span class="tex-math">\{\,p(x,x),\ p(y,f(y))\,\}</span></p>
</dd>
<dt><span>D.</span></dt>
<dd>
<p><span class="tex-math">\{\,p(a,x,h(g(z))),\ p(z,h(y),h(y))\,\}</span></p>
</dd>
</dl>
<p>注：其中 <span class="tex-math">x,y,z</span> 为变量，<span class="tex-math">a</span> 为常量，<span class="tex-math">f,h,g</span> 为函数，<span class="tex-math">p</span> 为谓词。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>搜索引擎会观察用户在返回的搜索结果中点击了哪一个网页，通过这样的方式学习更好的搜索排序规则。如果说机器学习是针对某个任务 T，随着经验 E 的累积提高性能标准 P，那么在搜索引擎的例子中，任务 T 是什么？（）</p>
<dl class="exam-list">
<dt><span>A.</span></dt>
<dd>
<p>对用户的查询返回一个有序的网页列表</p>
</dd>
<dt><span>B.</span></dt>
<dd>
<p>观察用户在返回的搜索结果中点击了哪一个网页</p>
</dd>
<dt><span>C.</span></dt>
<dd>
<p>搜索引擎返回的结果的准确度</p>
</dd>
<dt><span>D.</span></dt>
<dd>
<p>以上皆不是</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>考虑一个在三维空间当中以 <span class="tex-math">\mathbf{w}^{\mathrm{T}}\mathbf{x}+b=0</span> 为分类超平面的支持向量机，其中 <span class="tex-math">\mathbf{w}=(1,2,3)^{\mathrm{T}}</span>，<span class="tex-math">b=4</span>。以下哪些正例点（即 <span class="tex-math">y=+1</span>）将被正确分类？（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A. <span class="tex-math">\mathbf{x}=(-2,-3,4)^{\mathrm{T}}</span></td>
<td style="text-align: left;">B. <span class="tex-math">\mathbf{x}=(-1,-3,0)^{\mathrm{T}}</span></td>
</tr>
<tr>
<td style="text-align: left;">C. <span class="tex-math">\mathbf{x}=(-4,-5,3)^{\mathrm{T}}</span></td>
<td style="text-align: left;">D. <span class="tex-math">\mathbf{x}=(-4,-3,1)^{\mathrm{T}}</span></td>
</tr>
</tbody>
</table>
</dd>
</dl>
</div>

## 三、（16 分）

<div class="exam-body" v-pre>
<p>求解一个问题，这个问题涉及从 100 到 999 的自然数。已知两个数 S 和 G，以及一个名为 <em>bad</em> 的数字集合。一个数可以在某一位加一或减一“移动”至另一个数，例如 678 可移动至 679，234 可移动至 134。数之间的移动需要满足以下约束：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>不可对为“9”的数位加一，不可对为“0”的数位减一。即不允许进位，所有的数位都在 0 到 9 之间取值。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>不可将当前的数移动到 <em>bad</em> 集合中的某个数。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>在两个连续的移动中不可对同一位进行操作。</p>
</dd>
</dl>
<p>由于每一个数只有三位，在开始状态最多只有 6 个可能的移动。而第一步之后的移动都不能改变在上一步变化过的数位，因此至多只有 4 种可能的选择。你的任务是使用 A* 搜索来寻找由 S 到 G 的路径，要求移动的次数尽可能的小。（16 分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>请列出要使用 A* 搜索求解问题状态描述中（非节点描述）需要包括的信息。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>为 A* 搜索设计一个启发函数，要求是可采纳的，并且不需要大量的数学计算，在可采纳的同时使其尽可能的好。解释该启发函数是可采纳的原因。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>与本特定问题无关，解释在 A* 搜索中 <span class="tex-math">f,g,h</span> 函数分别的定义是什么。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>当 <span class="tex-math">S=567</span>，<span class="tex-math">G=777</span>，<span class="tex-math">\mathit{bad}=\{666,667\}</span> 时，使用你的启发函数利用 A* 搜索来找到一个由 S 到 G 的解。画出相应的搜索树，在搜索树中的每一个节点需要标出对应的状态（包括用于区分不同状态的所有信息），以及这个节点的 <span class="tex-math">f,g,h</span> 函数值。在扩展一个节点时，需要标出相应的扩展顺序（搜索树的初始节点标为 1，下一个要扩展的节点标为 2，以此类推）。此外，在扩展一个节点时，需要给出所有合法的后继节点。</p>
<p><strong>注意：</strong>如果节点的 <span class="tex-math">f</span> 值相同，可考虑节点的深度，优先选择 <span class="tex-math">g</span> 函数值较大的节点扩展；如果 <span class="tex-math">g</span> 函数值也相同，则可随机选择。</p>
</dd>
</dl>
</div>

## 四、（12 分）

<div class="exam-body" v-pre>
<p>给定如下的博弈树，图中数字表明了该节点的效用值：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/ai-fundamentals/2020-spring-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>如果搜索深度是 3，则 Max 在第一次行动时候应该选择 left 还是 right 作为后继？此时 Max 节点的 minmax 值是多少？（注意第四层节点中的数字为在无法获取整棵博弈树信息的情况下对该层的极小极大值的估计。）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>如果搜索深度是 4，则 Max 在第一次行动时应该选择 left 还是 right 作为后继？此时 Max 节点的 minmax 值是多少？不论此次选择与 (1) 中是否相同，请说明原因。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>使用整个博弈树的信息，按从左到右的顺序进行 <span class="tex-math">\alpha</span>-<span class="tex-math">\beta</span> 剪枝搜索，试标明各生成节点的倒推值，并指出何处发生剪枝。</p>
</dd>
</dl>
</div>

## 五、（10 分）

<div class="exam-body" v-pre>
<p>在某个城市，60% 的成年人是男性，40% 的成年人是女性。其中 9.5% 的男性成年人抽烟，而 1.7% 的女性成年人抽烟。假设在一个调查中遇到了一个抽烟的个体，那么这个个体为男性的概率是多少？</p>
</div>

## 六、（16 分）

<div class="exam-body" v-pre>
<p>考虑下图所示的贝叶斯网络，其中包括五个布尔随机变量 <span class="tex-math">I=\mathit{Intelligent}</span>（聪明），<span class="tex-math">H=\mathit{Honest}</span>（诚实），<span class="tex-math">P=\mathit{Popular}</span>（受欢迎），<span class="tex-math">L=\mathit{LotsOfCampaignFunds}</span>（有大量竞选资金），<span class="tex-math">E=\mathit{Elected}</span>（当选）。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/ai-fundamentals/2020-spring-final-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>单选：以下关于该贝叶斯网络结构的那个等式哪一个是<u>不正确</u>的（先不考虑 CPT）？（）</p>
<dl class="exam-list">
<dt><span>A.</span></dt>
<dd>
<p><span class="tex-math">\mathbf{P}(I,L)=\mathbf{P}(I)\mathbf{P}(L)</span></p>
</dd>
<dt><span>B.</span></dt>
<dd>
<p><span class="tex-math">\mathbf{P}(E\mid P,L)=\mathbf{P}(E\mid P,L,H)</span></p>
</dd>
<dt><span>C.</span></dt>
<dd>
<p><span class="tex-math">\mathbf{P}(P\mid I,H)=\mathbf{P}(P\mid I,H,L)</span></p>
</dd>
</dl>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>计算 <span class="tex-math">P(i,h,\neg l,p,\neg e)</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>计算一个人在他是诚实的，拥有的竞选资金很少，当选成功等前提下，他是聪明的概率有多大。</p>
</dd>
</dl>
</div>

## 七、（14 分）

<div class="exam-body" v-pre>
<p>考虑在一个数据集中每一个数据点 <span class="tex-math">\mathbf{x}_i</span> 都有一个非负的权值 <span class="tex-math">r_i</span>，相应的，加权后的最小二乘分类问题为（此处已忽略 <span class="tex-math">b</span>） <span class="tex-math tex-display">\min_{\mathbf{w}}\sum_i r_i\bigl(y_i-\mathbf{w}^{\mathrm{T}}\mathbf{x}_i\bigr)^2</span> 请对该优化问题进行求解。</p>
<p>注：关于向量求导规则如下 <span class="tex-math tex-display">\begin{aligned}
\mathrm{d}(\mathbf{A}\mathbf{x}+\mathbf{b})^{\mathrm{T}}\mathbf{C}(\mathbf{D}\mathbf{x}+\mathbf{e})&amp;=\bigl((\mathbf{A}\mathbf{x}+\mathbf{b})^{\mathrm{T}}\mathbf{C}\mathbf{D}+(\mathbf{D}\mathbf{x}+\mathbf{e})^{\mathrm{T}}\mathbf{C}^{\mathrm{T}}\mathbf{A}\bigr)\,\mathrm{d}\mathbf{x}\\
\mathrm{d}(\mathbf{A}\mathbf{x}+\mathbf{b})^{\mathrm{T}}(\mathbf{A}\mathbf{x}+\mathbf{b})&amp;=\bigl(2(\mathbf{A}\mathbf{x}+\mathbf{b})^{\mathrm{T}}\mathbf{A}\bigr)\,\mathrm{d}\mathbf{x}
\end{aligned}</span></p>
</div>

## 八、（12 分）

<div class="exam-body" v-pre>
<p>K-means 聚类算法的终止条件就是收敛，请证明 K-means 可以保证收敛性。</p>
</div>
