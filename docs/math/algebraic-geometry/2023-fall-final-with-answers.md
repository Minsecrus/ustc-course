---
title: "2023 年秋季学期代数几何初步期末试卷及参考解答"
---

# 2023 年秋季学期代数几何初步期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/algebraic-geometry/2023-fall-final) / [答案](/math/algebraic-geometry/2023-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/algebraic-geometry/pdf/2023-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（81 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/algebraic-geometry/pdf/2023-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/algebraic-geometry/latex/2023-fall-final/2023-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>本试卷中作如下约定：</strong></p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>“代数簇”指复数域上的拟射影簇。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>如需使用课堂中的定理，可使用“<strong>由课上定理知</strong>”作提示词。定理有专有名称的，也可使用专有名称作提示词。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>如需使用作业中的结论，可使用“<strong>由作业结论知</strong>”作提示词。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>除去课堂以及作业中的结果，使用其它书中的定理时，需给出定理的详细证明。</p>
</dd>
</dl>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（30 分，每小题 6 分）下面的说法是否正确？无需证明。</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>集合 <span class="tex-math">\{(X,Y,Z)\in\mathbb{C}^3: XYe^Z=0\}</span> 是一个仿射代数集。</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>设 <span class="tex-math">X=V(I)</span> 和 <span class="tex-math">Y=V(J)</span> 是 <span class="tex-math">\mathbb{C}^n</span> 中的两个闭代数子集，其中 <span class="tex-math">I,J</span> 是 <span class="tex-math">n</span> 元多项式环 <span class="tex-math">\mathbb{C}[X_1,\cdots,X_n]</span> 中的两个理想。若 <span class="tex-math">X\subset Y</span>，则 <span class="tex-math">I\supset J</span>。</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>设 <span class="tex-math">X</span> 是一个代数簇，<span class="tex-math">Y</span> 是 <span class="tex-math">X</span> 的真子簇，则 <span class="tex-math">\dim Y&lt;\dim X</span>。</p>
</dd>
<dt><span>(iv)</span></dt>
<dd>
<p>设 <span class="tex-math">X,Y</span> 是两个仿射簇，<span class="tex-math">\phi: X\to Y</span> 是一个态射。若 <span class="tex-math">\phi^*:\Gamma(Y)\to\Gamma(X)</span> 是双射，则 <span class="tex-math">\phi</span> 是一个同构。</p>
</dd>
<dt><span>(v)</span></dt>
<dd>
<p>设 <span class="tex-math">X,Y</span> 是两个 1 维射影簇，<span class="tex-math">\phi: X\to Y</span> 是一个非常值态射，则 <span class="tex-math">\phi</span> 是一个有限态射。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>正确。此集合就是 <span class="tex-math">V(XY)\subset\mathbb{C}^3</span>，因为 <span class="tex-math">e^Z</span> 恒不为 <span class="tex-math">0</span>。</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>错误。比如 <span class="tex-math">I=(X_1^2)</span>，<span class="tex-math">J=(X_1)</span>，则 <span class="tex-math">X=Y</span>，但 <span class="tex-math">I\not\supset J</span>。</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>错误。如果 <span class="tex-math">Y</span> 是 <span class="tex-math">X</span> 中的非空开集，则 <span class="tex-math">\dim Y=\dim X</span>。如果 <span class="tex-math">Y</span> 是 <span class="tex-math">X</span> 中的真闭子簇，则 <span class="tex-math">\dim Y&lt;\dim X</span>。</p>
</dd>
<dt><span>(iv)</span></dt>
<dd>
<p>正确。这是作业题。</p>
</dd>
<dt><span>(v)</span></dt>
<dd>
<p>正确。因为 <span class="tex-math">\phi</span> 是非常值的，它的每一根纤维都是 <span class="tex-math">X</span> 的真闭子集，而 <span class="tex-math">X</span> 是 1 维的，从而，每一根纤维都是有限点集。</p>
</dd>
</dl>
<p>评分标准：每小题 6 分，答案正确的得 6 分，不正确的得 0 分。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">X,Y</span> 是 <span class="tex-math">\mathbb{C}^2</span> 中的两条曲线， <span class="tex-math tex-display">X=V(y-x^2),\qquad Y=V(xy-1),</span> 其中 <span class="tex-math">x,y</span> 是 <span class="tex-math">\mathbb{C}^2</span> 上的仿射坐标。证明：<span class="tex-math">X</span> 与 <span class="tex-math">Y</span> 不同构。</p>
<p><strong>【解答】</strong> 证明：<span class="tex-math">X,Y</span> 都是仿射簇，它们的坐标环为 <span class="tex-math tex-display">\Gamma(X)=\mathbb{C}[x,y]/(y-x^2)\cong\mathbb{C}[x],\qquad \Gamma(Y)=\mathbb{C}[x,y]/(xy-1)\cong\mathbb{C}[x,x^{-1}].</span> <span class="tex-math">X</span> 与 <span class="tex-math">Y</span> 同构 <span class="tex-math">\Longleftrightarrow</span> <span class="tex-math">\Gamma(X)</span> 与 <span class="tex-math">\Gamma(Y)</span> 作为 <span class="tex-math">\mathbb{C}</span>-代数同构。</p>
<p>但 <span class="tex-math">\mathbb{C}[x]</span> 与 <span class="tex-math">\mathbb{C}[x,x^{-1}]</span> 不可能 <span class="tex-math">\mathbb{C}</span>-代数同构。这是因为 <span class="tex-math">\mathbb{C}[x]</span> 的单位元集合为 <span class="tex-math">\mathbb{C}</span>，而 <span class="tex-math">\mathbb{C}[x,x^{-1}]</span> 的单位元集合为 <span class="tex-math">\mathbb{C}\cup\{x^n: n\in\mathbb{Z}\}</span>。</p>
<p>另外，还可以使用其它方法证明，比如：证明 <span class="tex-math">X</span> 与 <span class="tex-math">\mathbb{C}</span> 同构，<span class="tex-math">Y</span> 与 <span class="tex-math">\mathbb{C}^*</span> 同构，然后说明 <span class="tex-math">\mathbb{C}</span> 与 <span class="tex-math">\mathbb{C}^*</span> 不同构。</p>
<p>如何证明 <span class="tex-math">\mathbb{C}</span> 与 <span class="tex-math">\mathbb{C}^*</span> 不同构？可以像上面那样使用坐标环论证，也可以使用拓扑方法：如果 <span class="tex-math">\mathbb{C}</span> 与 <span class="tex-math">\mathbb{C}^*</span> 同构，那么它们在经典拓扑下应是同胚的，然而，在经典拓扑下 <span class="tex-math">\mathbb{C}</span> 是单连通的，而 <span class="tex-math">\mathbb{C}^*</span> 不是单连通的，从而 <span class="tex-math">\mathbb{C}</span> 与 <span class="tex-math">\mathbb{C}^*</span> 不同胚。</p>
<p>评分标准：能够把问题约化为 <span class="tex-math">\Gamma(X)</span> 与 <span class="tex-math">\Gamma(Y)</span> 或者 <span class="tex-math">\mathbb{C}</span> 与 <span class="tex-math">\mathbb{C}^*</span> 不同构的问题，得 8 分。能具体证明 <span class="tex-math">\Gamma(X)</span> 与 <span class="tex-math">\Gamma(Y)</span> 或者 <span class="tex-math">\mathbb{C}</span> 与 <span class="tex-math">\mathbb{C}^*</span> 不同构的，过程正确的再得 2 分，过程不正确的再得 1 分。只说明 <span class="tex-math">\Gamma(X)</span> 与 <span class="tex-math">\Gamma(Y)</span> 或者 <span class="tex-math">\mathbb{C}</span> 与 <span class="tex-math">\mathbb{C}^*</span> 不同构，但未作具体论证的，总分得 8 分。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">X=V(x^2-yz,\ xz-xw)</span> 是 <span class="tex-math">\mathbb{P}^3</span> 中的射影集，其中 <span class="tex-math">[x:y:z:w]</span> 是 <span class="tex-math">\mathbb{P}^3</span> 上的齐次坐标。</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>（15 分）求 <span class="tex-math">X</span> 的不可约分解。</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>（5 分）求 <span class="tex-math">\dim X</span>。</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>（10 分）求 <span class="tex-math">\operatorname{Sing}(X)</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 解：按定义，我们有 <span class="tex-math tex-display">\begin{align*}
X&amp;=V(x^2-yz,\ xz-xw)\\
&amp;=V(x^2-yz,\ x(z-w))\\
&amp;=V(x^2-yz,\ x)\cup V(x^2-yz,\ z-w)\\
&amp;=V(yz,\ x)\cup V(x^2-yz,\ z-w)\\
&amp;=V(x,y)\cup V(x,z)\cup V(x^2-yz,\ z-w).
\end{align*}</span> 记 <span class="tex-math tex-display">X_1=V(x,y)\cong\mathbb{P}^1,\qquad X_1=V(x,z)\cong\mathbb{P}^1\text{（原文如此）},\qquad X_3=V(x^2-yz,\ z-w).</span> 显然 <span class="tex-math">X_1,X_2</span> 都是不可约的且是光滑的。下面证明 <span class="tex-math">X_3\cong\mathbb{P}^1</span>，从而 <span class="tex-math">X_3</span> 也是光滑不可约的。</p>
<p>实际上，考虑 <span class="tex-math">X_3'=V(x^2-yz)\subset\mathbb{P}^2</span>，以及态射 <span class="tex-math tex-display">\phi': X_3'\to X_3,\qquad [x,y,z]\mapsto[x,y,z,z].</span> 则 <span class="tex-math">\phi'</span> 是同构，其逆态射为 <span class="tex-math tex-display">(\phi')^{-1}: X_3\to X_3',\qquad [x,y,z,w]\to[x,y,z].</span> 再考虑态射 <span class="tex-math tex-display">\phi'': \mathbb{P}^1\to X_3',\qquad [s,t]\mapsto[st,s^2,t^2].</span> 则 <span class="tex-math">\phi''</span> 也是同构，其逆态射为 <span class="tex-math tex-display">(\phi'')^{-1}: X_3'\to\mathbb{P}^1,\qquad
(\phi'')^{-1}([x,y,z])=\begin{cases}[y,x], &amp; \text{若 } y\ne 0;\\ [x,z], &amp; \text{若 } z\ne 0.\end{cases}</span> 显然，<span class="tex-math">X_1,X_2,X_3</span> 两两互不包含。因此，有</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p><span class="tex-math">X</span> 的不可约分解为 <span class="tex-math tex-display">X=V(x,y)\cup V(x,z)\cup V(x^2-yz,\ z-w).</span></p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p><span class="tex-math">\dim X=1</span>。</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>由于 <span class="tex-math">X_1,X_2,X_3</span> 都是光滑的，所以， <span class="tex-math tex-display">\begin{align*}
\operatorname{Sing}(X)&amp;=(X_1\cap X_2)\cup(X_1\cap X_3)\cup(X_2\cap X_3)\\
&amp;=\{[0,0,0,1]\}\cup\{[0,0,1,1]\}\cup\{[0,1,0,0]\}\\
&amp;=\{[0,0,0,1],[0,0,1,1],[0,1,0,0]\}.
\end{align*}</span></p>
</dd>
</dl>
<p>评分标准：</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>3 个不可约分支，每个 5 分。对每个不可约分支，能给出关键细节，结果正确的得 5 分；结果正确，但细节有明显错误的，得 3-4 分；只给出正确结果，没有细节的，得 2 分。</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>此题 5 分。结果正确得得（原文如此）5 分，结果错误的得 0 分。但结果正确过程特别荒谬的，得 2 分。</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>能指出 <span class="tex-math">\operatorname{Sing}(X)</span> 是不同连通分支交集之并的，得 5 分。<span class="tex-math">\operatorname{Sing}(X)</span> 的具体结果占 5 分，结果完全正确的得 5 分，结果不完全正确的（包括：只有一个点正确的，两个点正确的；给出三个正确的点，但还给出其它点的）得 2 分；结果完全正确，但过程有明显错误的，得 4 分。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">X</span> 是一个代数簇，<span class="tex-math">U,V</span> 是 <span class="tex-math">X</span> 中的两个非空开集。</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>（10 分）证明：<span class="tex-math">U\cap V</span> 是 <span class="tex-math">X</span> 中的非空开集。</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">i_U: U\cap V\to U</span>，<span class="tex-math">i_V: U\cap V\to V</span> 是两个自然嵌入。证明：<span class="tex-math">i=(i_U,i_V): U\cap V\to U\times V</span> 是一个闭嵌入。</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>（10 分）证明：若 <span class="tex-math">U,V</span> 都是 <span class="tex-math">X</span> 中的仿射开集，则 <span class="tex-math">U\cap V</span> 也是 <span class="tex-math">X</span> 中的仿射开集。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 证明：</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>首先，<span class="tex-math">U\cap V</span> 是 <span class="tex-math">X</span> 中的开集；</p>
<p>其次，<span class="tex-math">U\cap V\ne\emptyset</span>。实际上，若 <span class="tex-math">U\cap V=\emptyset</span>，则 <span class="tex-math">X=(X\setminus U)\cup(X\setminus V)</span>。由于 <span class="tex-math">U,V</span> 都是非空开集，<span class="tex-math">X\setminus U, X\setminus V</span> 都是 <span class="tex-math">X</span> 的真闭子集。这与 <span class="tex-math">X</span> 的不可约性相矛盾！</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>设 <span class="tex-math">\Delta_X\subset X\times X</span> 是 <span class="tex-math">X\times X</span> 中的对角线，即 <span class="tex-math tex-display">\Delta_X=\{(x,x)\in X\times X: x\in X\}.</span> 则课堂结论知，<span class="tex-math">\Delta_X</span> 是 <span class="tex-math">X\times X</span> 中的闭集，并且 <span class="tex-math">i(U\cap V)=(U\times V)\cap\Delta_X</span>。</p>
<p>令 <span class="tex-math">W=i(U\cap V)</span>，则 <span class="tex-math">W</span> 是 <span class="tex-math">U\times V</span> 中的闭集。</p>
<p>令 <span class="tex-math">p_1: U\times V\to U</span> 是关于第一个分量的投影。则 <span class="tex-math">p_1(W)=U\cap V</span>。由于 <span class="tex-math">i,p</span> 都是态射，<span class="tex-math">i: U\cap V\to W</span> 是一个同胚。</p>
<p>由（i）知，<span class="tex-math">U\cap V</span> 是 <span class="tex-math">X</span> 中的非空开集，从而，它是不可约的，故 <span class="tex-math">W</span> 是 <span class="tex-math">U\cap V</span> 中的闭子簇，并且 <span class="tex-math">i: U\cap V\to W</span> 以及 <span class="tex-math">p_1: W\to U\cap V</span> 是互逆的态射。</p>
<p>于是，<span class="tex-math">i: U\cap V\to U\times V</span> 是 <span class="tex-math">U\cap V</span> 到 <span class="tex-math">U\times V</span> 的闭子簇上的嵌入，从而，<span class="tex-math">i</span> 是一个闭嵌入。</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>首先，由（i）知，<span class="tex-math">U\cap V</span> 是 <span class="tex-math">X</span> 中的非空开集，只需证明 <span class="tex-math">U\cap V</span> 同构于一个仿射簇。</p>
<p>注意到，如果 <span class="tex-math">U,V</span> 都是仿射簇，由课堂结果知，<span class="tex-math">U\times V</span> 也是一个仿射簇。由（ii）以及 <span class="tex-math">U\cap V</span> 的不可约性知，<span class="tex-math">U\cap V</span> 同构于 <span class="tex-math">U\times V</span> 中的一个闭子簇，从而，<span class="tex-math">U\cap V</span> 同构于一个仿射簇。</p>
</dd>
</dl>
<p>评分标准：</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>核心点在于 <span class="tex-math">X</span> 的不可约性。答案中有此核心点且过程无重大缺陷的，得 10 分；无此核心点的，得 0-4 分。有此核心点，但缺少关键细节的，得 9 分。</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>核心点在于 <span class="tex-math">U\cap V=(U\times V)\cap\Delta_X</span>。答案中有此核心点且过程无重大缺陷的，得 10 分；无此核心点的，得 0-4 分。证明 <span class="tex-math">i</span> 是闭态射的，至多得 5 分。证明 <span class="tex-math">i</span> 是嵌入+闭态射的，至多得 5 分。</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>核心点在于 <span class="tex-math">U\cap V</span> 同构于一个仿射簇。答案中有此核心点且过程无重大缺陷的，得 10 分；无此核心点的，得 0-4 分。证明 <span class="tex-math">U\cap V</span> 上有仿射坐标的，至多得 2 分。</p>
</dd>
</dl>
</dd>
</dl>
</div>
