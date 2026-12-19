---
title: "2020 年春季学期人工智能基础期末试卷（A 卷）及参考解答"
---

# 2020 年春季学期人工智能基础期末试卷（A 卷）及参考解答

<div class="exam-links">

[试题](/cs/ai-fundamentals/2020-spring-final) / [答案](/cs/ai-fundamentals/2020-spring-final-answers) / **试题+答案** · [下载 PDF（150 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/ai-fundamentals/pdf/2020-spring-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/ai-fundamentals/latex/2020-spring-final/2020-spring-final.tex)

</div>

## 一、（10 分）是非题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>广度优先搜索是代价一致搜索的特例。（）</p>
<p><strong>【解答】</strong> <span class="exam-note">（注：本卷参考答案为学生整理，不一定正确，仅供参考。）</span></p>
<p>对。广度优先搜索可以被看作是代价一致搜索的一种特例，其中每一步的代价都相同，因此选择路径时只考虑节点的深度。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>深度优先搜索扩展的结点个数不会少于使用可采纳启发式的 A* 搜索算法。（）</p>
<p><strong>【解答】</strong> 错。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>在命题逻辑中，以下关系成立：<span class="tex-math">A\Leftrightarrow B\models \neg A\vee B</span>。（）</p>
<p><strong>【解答】</strong> 对。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>越复杂的模型越能有效的发现数据中的规律。（）</p>
<p><strong>【解答】</strong> 错。复杂模型可以有更强的表达能力，但过于复杂的模型可能会过拟合数据，即在训练数据上表现很好，但在测试数据上表现不好。因此，模型复杂度需要适当平衡。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>主元分析（PCA）可以起到去噪的作用。（）</p>
<p><strong>【解答】</strong> 错。主元分析通过降维保留数据中方差最大的方向，可以有效减少噪声，提高数据质量。 <span class="exam-note">（注：此处所判“错”与其后的解释（PCA 可以减少噪声）相互矛盾，仅供参考。）</span></p>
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
<p><strong>【解答】</strong> C。迭代深入深度优先搜索（Iterative Deepening Depth-First Search, IDDFS）在所有单步耗散相同的情况下，结合了深度优先搜索和广度优先搜索的优点，可以找到最优解。</p>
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
<p><strong>【解答】</strong> B。选项 B 用了经典逻辑重写技巧，使语句表达正确。</p>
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
<p><strong>【解答】</strong> C。</p>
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
<p><strong>【解答】</strong> A。任务 T 是对用户的查询返回一个有序的网页列表，这是搜索引擎的主要目标。</p>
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
<p><strong>【解答】</strong> A。判定公式为 <span class="tex-math">\mathbf{w}^{\mathrm{T}}\mathbf{x}+b&gt;0</span>，代入各点进行计算：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>A：<span class="tex-math">(1)(-2)+(2)(-3)+(3)(4)+4=-2-6+12+4=8&gt;0</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>B：<span class="tex-math">(1)(-1)+(2)(-3)+(3)(0)+4=-1-6+0+4=-3&lt;0</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>C：<span class="tex-math">(1)(-4)+(2)(-5)+(3)(3)+4=-4-10+9+4=-1&lt;0</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>D：<span class="tex-math">(1)(-4)+(2)(-3)+(3)(1)+4=-4-6+3+4=-3&lt;0</span>。</p>
</dd>
</dl>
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
<p><strong>【解答】</strong> 要使用 A* 搜索求解该问题，状态描述中需要包括以下信息：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>当前的数（当前状态）；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>当前数的上一移动改变的数位（避免两次连续移动同一位）；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>移动的步数（用于计算 <span class="tex-math">g</span> 值）。</p>
</dd>
</dl>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>为 A* 搜索设计一个启发函数，要求是可采纳的，并且不需要大量的数学计算，在可采纳的同时使其尽可能的好。解释该启发函数是可采纳的原因。</p>
<p><strong>【解答】</strong> 启发函数 <span class="tex-math">h(n)</span> 为当前数与目标数 G 的每一位的差的绝对值之和，即 <span class="tex-math">h(n)=\sum_{i=1}^{3}|S_i-G_i|</span>。</p>
<p>这是一个可采纳的启发函数，因为它低估了从当前状态到目标状态的最小代价（最小的步数）。每一位上的差的绝对值表示在最理想情况下需要的最小步数。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>与本特定问题无关，解释在 A* 搜索中 <span class="tex-math">f,g,h</span> 函数分别的定义是什么。</p>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">f(n)</span>：总代价函数，表示从初始节点 S 到目标节点 G 的总估计代价，<span class="tex-math">f(n)=g(n)+h(n)</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">g(n)</span>：从起始节点 S 到当前节点 <span class="tex-math">n</span> 的实际代价（路径代价）。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">h(n)</span>：启发函数，表示从当前节点 <span class="tex-math">n</span> 到目标节点 G 的估计代价。</p>
</dd>
</dl>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>当 <span class="tex-math">S=567</span>，<span class="tex-math">G=777</span>，<span class="tex-math">\mathit{bad}=\{666,667\}</span> 时，使用你的启发函数利用 A* 搜索来找到一个由 S 到 G 的解。画出相应的搜索树，在搜索树中的每一个节点需要标出对应的状态（包括用于区分不同状态的所有信息），以及这个节点的 <span class="tex-math">f,g,h</span> 函数值。在扩展一个节点时，需要标出相应的扩展顺序（搜索树的初始节点标为 1，下一个要扩展的节点标为 2，以此类推）。此外，在扩展一个节点时，需要给出所有合法的后继节点。</p>
<p><strong>注意：</strong>如果节点的 <span class="tex-math">f</span> 值相同，可考虑节点的深度，优先选择 <span class="tex-math">g</span> 函数值较大的节点扩展；如果 <span class="tex-math">g</span> 函数值也相同，则可随机选择。</p>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
</dl>
</div>

## 四、（12 分）

<div class="exam-body" v-pre>
<p>给定如下的博弈树，图中数字表明了该节点的效用值：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/ai-fundamentals/2020-spring-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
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
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</div>

## 五、（10 分）

<div class="exam-body" v-pre>
<p>在某个城市，60% 的成年人是男性，40% 的成年人是女性。其中 9.5% 的男性成年人抽烟，而 1.7% 的女性成年人抽烟。假设在一个调查中遇到了一个抽烟的个体，那么这个个体为男性的概率是多少？</p>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</div>

## 六、（16 分）

<div class="exam-body" v-pre>
<p>考虑下图所示的贝叶斯网络，其中包括五个布尔随机变量 <span class="tex-math">I=\mathit{Intelligent}</span>（聪明），<span class="tex-math">H=\mathit{Honest}</span>（诚实），<span class="tex-math">P=\mathit{Popular}</span>（受欢迎），<span class="tex-math">L=\mathit{LotsOfCampaignFunds}</span>（有大量竞选资金），<span class="tex-math">E=\mathit{Elected}</span>（当选）。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/ai-fundamentals/2020-spring-final-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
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
<p><strong>【解答】</strong> C。分析：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>A. <span class="tex-math">\mathbf{P}(I,L)=\mathbf{P}(I)\mathbf{P}(L)</span>：这意味着 <span class="tex-math">I</span> 和 <span class="tex-math">L</span> 是独立的。从图中可以看出，<span class="tex-math">I</span> 和 <span class="tex-math">L</span> 之间没有直接的边，因此它们是独立的。因此这条是正确的。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>B. <span class="tex-math">\mathbf{P}(E\mid P,L)=\mathbf{P}(E\mid P,L,H)</span>：节点 <span class="tex-math">E</span> 直接依赖于 <span class="tex-math">P</span>，而不依赖于 <span class="tex-math">L</span> 或 <span class="tex-math">H</span>，这意味着给定 <span class="tex-math">P</span> 时 <span class="tex-math">L</span> 和 <span class="tex-math">H</span> 不影响 <span class="tex-math">E</span>。所以这条也是正确的。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>C. <span class="tex-math">\mathbf{P}(P\mid I,H)=\mathbf{P}(P\mid I,H,L)</span>：节点 <span class="tex-math">P</span> 直接依赖于 <span class="tex-math">I</span>、<span class="tex-math">H</span> 和 <span class="tex-math">L</span>，所以给定 <span class="tex-math">I</span> 和 <span class="tex-math">H</span>，<span class="tex-math">P</span> 仍然依赖于 <span class="tex-math">L</span>。因此这条是不正确的。</p>
</dd>
</dl>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>计算 <span class="tex-math">P(i,h,\neg l,p,\neg e)</span>。</p>
<p><strong>【解答】</strong> 根据贝叶斯网络的定义， <span class="tex-math tex-display">P(i,h,\neg l,p,\neg e)=P(i)\,P(h)\,P(\neg l\mid h)\,P(p\mid i,h,\neg l)\,P(\neg e\mid p).</span> 从 CPT 表中查得 <span class="tex-math">P(i)=0.5</span>，<span class="tex-math">P(h)=0.1</span>，<span class="tex-math">P(\neg l\mid h)=0.7</span>，<span class="tex-math">P(p\mid i,h,\neg l)=0.4</span>，<span class="tex-math">P(\neg e\mid p)=0.4</span>，代入得 <span class="tex-math tex-display">P(i,h,\neg l,p,\neg e)=0.5\times0.1\times0.7\times0.4\times0.4=0.0056.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>计算一个人在他是诚实的，拥有的竞选资金很少，当选成功等前提下，他是聪明的概率有多大。</p>
<p><strong>【解答】</strong> 需要计算 <span class="tex-math">P(I=i\mid H=h,L=\neg l,E=e)</span>。由贝叶斯公式 <span class="tex-math tex-display">P(i\mid h,\neg l,e)=\frac{P(i,h,\neg l,e)}{P(h,\neg l,e)}.</span> 分子： <span class="tex-math tex-display">P(i,h,\neg l,e)=\sum_{P}P(i)\,P(h)\,P(\neg l\mid h)\,P(P\mid i,h,\neg l)\,P(e\mid P),</span> 其中 <span class="tex-math">P(i)=0.5</span>，<span class="tex-math">P(h)=0.1</span>，<span class="tex-math">P(\neg l\mid h)=0.7</span>；<span class="tex-math">P(p\mid i,h,\neg l)=0.4</span>，<span class="tex-math">P(e\mid p)=0.6</span>；<span class="tex-math">P(\neg p\mid i,h,\neg l)=0.6</span>，<span class="tex-math">P(e\mid\neg p)=0.1</span>。所以 <span class="tex-math tex-display">\begin{aligned}
P(i,h,\neg l,e)&amp;=0.5\times0.1\times0.7\times(0.4\times0.6+0.6\times0.1)\\
&amp;=0.5\times0.1\times0.7\times(0.24+0.06)=0.5\times0.1\times0.7\times0.3=0.0105.
\end{aligned}</span> 分母： <span class="tex-math tex-display">P(h,\neg l,e)=\sum_{I}P(I)\sum_{P}P(h)\,P(\neg l\mid h)\,P(P\mid I,h,\neg l)\,P(e\mid P).</span> 对于 <span class="tex-math">I=\neg i</span>，<span class="tex-math">P(\neg i)=0.5</span>，对应的概率值为 <span class="tex-math tex-display">\begin{aligned}
P(h,\neg l,e\mid \neg i)&amp;=0.5\times0.1\times0.9\times(0.8\times0.6+0.2\times0.1)\\
&amp;=0.5\times0.1\times0.9\times(0.48+0.02)=0.5\times0.1\times0.9\times0.5=0.0225.
\end{aligned}</span> <span class="exam-errata">（勘误：按 CPT 应有 <span class="tex-math">P(\neg l\mid h)=0.7</span>、<span class="tex-math">P(p\mid\neg i,h,\neg l)=0.3</span>，此项应为 <span class="tex-math">0.5\times0.1\times0.7\times(0.3\times0.6+0.7\times0.1)=0.00875</span>，从而 <span class="tex-math">P(h,\neg l,e)=0.01925</span>，所求概率约为 <span class="tex-math">0.545</span>）</span></p>
<p>所以 <span class="tex-math">P(h,\neg l,e)=0.0105+0.0225=0.033</span>，因此 <span class="tex-math tex-display">P(i\mid h,\neg l,e)=\frac{0.0105}{0.033}=0.318,</span> 即聪明的概率为 0.318。</p>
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
<p><strong>【解答】</strong> 将目标函数表示成矩阵形式。定义：<span class="tex-math">\mathbf{X}</span> 是 <span class="tex-math">n\times d</span> 的数据矩阵，其中每一行是一个数据点 <span class="tex-math">\mathbf{x}_i^{\mathrm{T}}</span>；<span class="tex-math">\mathbf{y}</span> 是 <span class="tex-math">n\times1</span> 的标签向量，其中每个元素是 <span class="tex-math">y_i</span>；<span class="tex-math">\mathbf{R}</span> 是对角权重矩阵，其对角元素是 <span class="tex-math">r_i</span>。则目标函数 <span class="tex-math tex-display">J(\mathbf{w})=\sum_i r_i(y_i-\mathbf{w}^{\mathrm{T}}\mathbf{x}_i)^2=(\mathbf{y}-\mathbf{X}\mathbf{w})^{\mathrm{T}}\mathbf{R}(\mathbf{y}-\mathbf{X}\mathbf{w}).</span> 对 <span class="tex-math">\mathbf{w}</span> 求导并令导数为零以找到最小值。由 <span class="tex-math tex-display">\nabla_{\mathbf{w}}J(\mathbf{w})=\nabla_{\mathbf{w}}\bigl[\mathbf{y}^{\mathrm{T}}\mathbf{R}\mathbf{y}-2\mathbf{y}^{\mathrm{T}}\mathbf{R}\mathbf{X}\mathbf{w}+\mathbf{w}^{\mathrm{T}}\mathbf{X}^{\mathrm{T}}\mathbf{R}\mathbf{X}\mathbf{w}\bigr],</span> 分三部分求导：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\mathbf{y}^{\mathrm{T}}\mathbf{R}\mathbf{y}</span> 不依赖于 <span class="tex-math">\mathbf{w}</span>，其导数为零；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\nabla_{\mathbf{w}}(-2\mathbf{y}^{\mathrm{T}}\mathbf{R}\mathbf{X}\mathbf{w})=-2\mathbf{X}^{\mathrm{T}}\mathbf{R}\mathbf{y}</span>；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">\nabla_{\mathbf{w}}(\mathbf{w}^{\mathrm{T}}\mathbf{X}^{\mathrm{T}}\mathbf{R}\mathbf{X}\mathbf{w})=2\mathbf{X}^{\mathrm{T}}\mathbf{R}\mathbf{X}\mathbf{w}</span>。</p>
</dd>
</dl>
<p>于是 <span class="tex-math tex-display">\nabla_{\mathbf{w}}J(\mathbf{w})=-2\mathbf{X}^{\mathrm{T}}\mathbf{R}\mathbf{y}+2\mathbf{X}^{\mathrm{T}}\mathbf{R}\mathbf{X}\mathbf{w}=0
\ \Longrightarrow\
\mathbf{X}^{\mathrm{T}}\mathbf{R}\mathbf{X}\mathbf{w}=\mathbf{X}^{\mathrm{T}}\mathbf{R}\mathbf{y}.</span> 假设 <span class="tex-math">\mathbf{X}^{\mathrm{T}}\mathbf{R}\mathbf{X}</span> 可逆，得 <span class="tex-math tex-display">\mathbf{w}=(\mathbf{X}^{\mathrm{T}}\mathbf{R}\mathbf{X})^{-1}\mathbf{X}^{\mathrm{T}}\mathbf{R}\mathbf{y}.</span></p>
</div>

## 八、（12 分）

<div class="exam-body" v-pre>
<p>K-means 聚类算法的终止条件就是收敛，请证明 K-means 可以保证收敛性。</p>
<p><strong>【解答】</strong> K-means 聚类算法在每次迭代中都会减少（或至少不增加）聚类的总内距离，因此它必然会收敛到某个状态。</p>
</div>
