---
title: "2023 年秋季学期拓扑学（H）期中试卷及参考解答"
---

# 2023 年秋季学期拓扑学（H）期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/topology/2023-fall-midterm-h) / [答案](/math/topology/2023-fall-midterm-h-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/pdf/2023-fall-midterm-h-with-answers.pdf) · [⬇️ 下载 PDF（94 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/topology/pdf/2023-fall-midterm-h-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/latex/2023-fall-midterm-h/2023-fall-midterm-h.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/raw/2023-fall-midterm-h.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>Problem 1.1.</span></dt>
<dd>
<p>（每题 5 分）请判断下列陈述是否正确。</p>
<p><strong>【解答】</strong> （以下解答为 W.Yang 考后自行撰写。）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>一条带子，转两圈后粘起来，得到的带子和直接粘起来得到的带子是同胚的；</p>
<p><strong>【解答】</strong> 正确。它们都是 <span class="tikz-fig"><img src="/assets/math/topology/2023-fall-midterm-h-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span> 。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>立方体的表面和球面同胚；</p>
<p><strong>【解答】</strong> 正确。可以构造一个连续双射 <span class="tex-math">f</span>：正方体表面 <span class="tex-math">\to</span> 球面，其中 <span class="tex-math">x\mapsto\frac{x}{\|x\|}</span>，而正方体表面是紧集而球面是 Hausdorff 的，因此这是同胚映射。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>我们用 <span class="tex-math">\mathit{Int}(A)</span> 表示 <span class="tex-math">A</span> 的内部，那么 <span class="tex-math">\mathit{Int}(A)\cup\mathit{Int}(B)=\mathit{Int}(A\cup B)</span> 一定成立；</p>
<p><strong>【解答】</strong> 错误。不妨取 <span class="tex-math">X=\mathbb{R}</span>，赋予通常拓扑，考虑 <span class="tex-math">A=\mathbb{Q}</span> 与 <span class="tex-math">B=\mathbb{R}-\mathbb{Q}</span> 即可。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>如果 <span class="tex-math">f:X\to Y</span> 是可逆映射，而且对于任意的 <span class="tex-math">A\subset X</span>，<span class="tex-math">f(\overline{A})=\overline{f(A)}</span>，那么 <span class="tex-math">f</span> 一定是同胚；</p>
<p><strong>【解答】</strong> 正确。容易验证这是一个连续闭映射。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>存在从 <span class="tex-math">[0,1]</span> 到 <span class="tex-math">[0,1]\times[0,1]</span> 的连续满射；</p>
<p><strong>【解答】</strong> 正确。Peano 空间填充曲线是这样一个例子。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>假设 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 是拓扑空间，<span class="tex-math">A\subset X</span> 和 <span class="tex-math">B\subset Y</span> 为子集，<span class="tex-math">x</span> 为 <span class="tex-math">A</span> 在 <span class="tex-math">X</span> 中的极限点，<span class="tex-math">y\in\overline{B}</span>，那么 <span class="tex-math">(x,y)</span> 一定是 <span class="tex-math">A\times B</span> 在 <span class="tex-math">X\times Y</span> 中的极限点；</p>
<p><strong>【解答】</strong> 正确。只需验证任意一个包含 <span class="tex-math">(x,y)</span> 的开集基 <span class="tex-math">U\times V</span> 一定包含一个不同于 <span class="tex-math">(x,y)</span> 且位于 <span class="tex-math">U\times V</span> 之内的点，由于 <span class="tex-math">x\in U</span> 且为极限点那么 <span class="tex-math">\exists x'\neq x</span> 使得 <span class="tex-math">x'\in U</span>，且 <span class="tex-math">y\in\overline{B}</span> 意味着 <span class="tex-math">V\cap B\neq\emptyset</span>，那么如果 <span class="tex-math">y'\in V\cap B</span> 那么 <span class="tex-math">(x',y')</span> 符合要求。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>道路连通子集的闭包一定是连通的；</p>
<p><strong>【解答】</strong> 正确。事实上连通集的闭包就是连通的。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>从紧空间到 Hausdorff 空间的连续映射一定是粘合映射(identification map)。</p>
<p><strong>【解答】</strong> 错误。需要满射条件。</p>
</dd>
</dl>
</dd>
<dt><span>Problem 1.2.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（10 分）对于任意的 <span class="tex-math">i,j,k=1,2,\cdots,7</span>，我们按照某种规律（这个规律比较复杂且和本题无关，故省略）定义 <span class="tex-math">\varphi_{ijk}</span> 为 <span class="tex-math">0</span> 或 <span class="tex-math">\pm1</span>，定义 <span class="tex-math tex-display">G=\Big\{A\in\mathbf{GL}(7,\mathbb{R})\ \Big|\ \sum_{a,b,c=1}^{7}A_{ia}A_{jb}A_{kc}\varphi_{abc}=\varphi_{ijk},\ \forall i,j,k=1,2,\cdots,7\Big\}</span> 证明 <span class="tex-math">G</span> 是拓扑群。<a href="#fn1" class="footnote-ref" id="fnref1" role="doc-noteref"><sup>1</sup></a></p>
<p><strong>【解答】</strong> 首先验证这是一个群。我们先来验证乘法封闭性。设 <span class="tex-math">A,B\in G</span>。 <span class="tex-math tex-display">\begin{align*}
&amp;\sum_{a,b,c=1}^{7}(AB)_{ia}(AB)_{jb}(AB)_{kc}\varphi_{abc}\\
={}&amp;\sum_{a,b,c=1}^{7}\sum_{s,t,u=1}^{7}A_{is}B_{sa}A_{jt}B_{tb}A_{ku}B_{uc}\varphi_{abc}\\
\overset{\text{交换求和次序}}{=}{}&amp;\sum_{s,t,u=1}^{7}A_{is}A_{jt}A_{ku}\varphi_{stu}\\
={}&amp;\varphi_{ijk}
\end{align*}</span> 单位元就可以取 <span class="tex-math">\mathbf{I}_7</span>。</p>
<p>只需在乘法封闭性的验证中用 <span class="tex-math">A^{-1}</span> 替换 <span class="tex-math">A</span> 的位置，用 <span class="tex-math">A</span> 替换 <span class="tex-math">B</span> 的位置便能类似证得逆元存在性且就是通常乘法逆元。 <span class="tex-math tex-display">\begin{align*}
&amp;\varphi_{ijk}\\
={}&amp;\sum_{a,b,c=1}^{7}(A^{-1}A)_{ia}(A^{-1}A)_{jb}(A^{-1}A)_{kc}\varphi_{abc}\\
={}&amp;\sum_{a,b,c=1}^{7}\sum_{s,t,u=1}^{7}A^{-1}_{is}A_{sa}A^{-1}_{jt}A_{tb}A^{-1}_{ku}A_{uc}\varphi_{abc}\\
\overset{\text{交换求和次序}}{=}{}&amp;\sum_{s,t,u=1}^{7}A^{-1}_{is}A^{-1}_{jt}A^{-1}_{ku}\varphi_{stu}
\end{align*}</span> 再证明这是拓扑群。注意到 <span class="tex-math">(AB)_{ij}=\sum_{s=1}^{7}A_{is}B_{sj}</span> 为多项式函数自然连续，同时 <span class="tex-math">A^{-1}=\dfrac{A^*}{\det A}</span>，而 <span class="tex-math">A^*</span> 与 <span class="tex-math">\det A</span> 也都可以表示为 <span class="tex-math">A_{ij}</span> 的多项式函数，故也连续。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（5 分）假设 <span class="tex-math">G</span> 是 <span class="tex-math">\mathbf{O}(7)</span> 的子集，证明 <span class="tex-math">G</span> 是紧的拓扑群。</p>
<p><strong>【解答】</strong> <span class="tex-math">\mathbf{O}(7)</span> 自然是紧的，我们只要证明 <span class="tex-math">G</span> 是闭的。</p>
<p>我们首先作连续映射 <span class="tex-math">f:\mathbf{GL}(7,\mathbb{R})\to\mathbb{R}^{7^3}</span>，其中 <span class="tex-math tex-display">f_{ijk}=\sum_{a,b,c=1}^{7}(AB)_{ia}(AB)_{jb}(AB)_{kc}\varphi_{abc}</span> 为 <span class="tex-math">f</span> 到 <span class="tex-math">ijk</span> 分量上的投影。</p>
<p>因此我们知道 <span class="tex-math">G</span> 可以视为 <span class="tex-math">f</span> 中 <span class="tex-math">(\varphi_{ijk})</span> 的原像。这是一个闭集，所以它的原像也是闭的。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（10 分）更进一步假设 <span class="tex-math">G</span> 在 <span class="tex-math">\mathbf{S}^6</span> 上的作用是可迁的，以及存在一个点 <span class="tex-math">p\in\mathbf{S}^6</span> 使得 <span class="tex-math tex-display">G_p=\{g\in G\mid g(p)=p\}</span> 和 <span class="tex-math">\mathbf{SU}(3)</span> 作为拓扑群同构，证明 <span class="tex-math">G</span> 是连通的。</p>
<p><strong>【解答】</strong> 我们首先注意到紧子群 <span class="tex-math">G</span> 可迁作用在 <span class="tex-math">\mathbf{S}^6</span> 上，<span class="tex-math">\mathbf{S}^6</span> 是 Hausdorff 的，那么 <span class="tex-math">G/G_p\cong\mathbf{S}^6</span>。而 <span class="tex-math">G_p\cong\mathbf{SU}(3)</span> 是连通的，且 <span class="tex-math">\mathbf{S}^6</span> 是连通的，那么 <span class="tex-math">G</span> 也连通。</p>
</dd>
</dl>
</dd>
<dt><span>Problem 1.3.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（5 分）证明在 <span class="tex-math">\mathbb{R}</span> 上，<span class="tex-math">\{(-\infty,a)\mid a\in\mathbb{R}\}</span> 可以成为一组拓扑基。我们把具有该拓扑的 <span class="tex-math">\mathbb{R}</span> 记作 <span class="tex-math">X</span>。</p>
<p><strong>【解答】</strong> 不难验证 <span class="tex-math">\bigcup_{a\in\mathbb{R}}(-\infty,a)=X</span>，且对任意 <span class="tex-math">a,b\in\mathbb{R}</span> 我们都有 <span class="tex-math tex-display">(-\infty,a)\cap(-\infty,b)=(-\infty,\min(a,b))</span> 也是一个基中的元素，这就验证了基公理。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（10 分）证明 <span class="tex-math">A</span> 为 <span class="tex-math">X</span> 中的开集当且仅当 <span class="tex-math">A=\emptyset</span>，<span class="tex-math">A=\mathbb{R}</span>，或 <span class="tex-math">A=(-\infty,a)</span>，其中 <span class="tex-math">a\in\mathbb{R}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">X</span> 中开集为基元素之并，即 <span class="tex-math tex-display">A=\bigcup_{a\in I,\,I\subset\mathbb{R}}(-\infty,a),</span> 那么以下分几种情况。</p>
<p>若 <span class="tex-math">I=\emptyset</span> 则 <span class="tex-math">A=\emptyset</span>。</p>
<p>而若 <span class="tex-math">I\neq\emptyset</span>，记 <span class="tex-math">\sup I=a</span>。</p>
<p>显然 <span class="tex-math">a=\infty</span> 时我们有 <span class="tex-math">A=X</span>。</p>
<p>而若 <span class="tex-math">a\in\mathbb{R}</span> 则 <span class="tex-math">A=(-\infty,a)</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（10 分）证明如果 <span class="tex-math">A</span> 是 <span class="tex-math">X</span> 的紧子集，那么 <span class="tex-math">\sup A&lt;\infty</span>，而且 <span class="tex-math">\sup A\in A</span>。</p>
<p><strong>【解答】</strong> 先用反证法证明 <span class="tex-math">\sup A&lt;\infty</span>，如果 <span class="tex-math">\sup A=\infty</span> 考虑 <span class="tex-math">\bigcup_{n=1}^{\infty}(-\infty,n)</span>，这是 <span class="tex-math">X</span> 开覆盖自然也是 <span class="tex-math">A</span> 的开覆盖。但显然无法找出一个有限子覆盖来。</p>
<p>再用反证法证明 <span class="tex-math">\sup A\in A</span>。不然的话设 <span class="tex-math">\sup A=a</span> 考虑 <span class="tex-math">\bigcup_{n=1}^{\infty}(-\infty,a-\frac{1}{n!})</span>，这显然是 <span class="tex-math">A</span> 的开覆盖，但无法找出有限子覆盖。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（5 分）如果 <span class="tex-math">Y</span> 是紧拓扑空间，<span class="tex-math">f:Y\to X</span> 是连续映射，证明存在 <span class="tex-math">x\in Y</span> 使得 <span class="tex-math tex-display">f(x)=\sup_{y\in Y}f(y).</span></p>
<p><strong>【解答】</strong> 由于紧集在连续映射下的像是紧的，那么 <span class="tex-math">f(Y)</span> 也是紧集，故由上一问的结论显然。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（5 分）如果 <span class="tex-math">A</span> 是 <span class="tex-math">X</span> 的子集，<span class="tex-math">\sup A&lt;\infty</span>，而且 <span class="tex-math">\sup A\in A</span>，证明 <span class="tex-math">A</span> 是 <span class="tex-math">X</span> 的紧子集。</p>
<p><strong>【解答】</strong> 假设 <span class="tex-math">A\subset\bigcup_{a\in I,\,I\subset\mathbb{R}}(-\infty,a)</span>，那么不妨设 <span class="tex-math">\sup A\in(-\infty,a_i)</span>，那么 <span class="tex-math">A\subset(-\infty,a_i)</span>，故 <span class="tex-math">A</span> 是紧的。</p>
</dd>
</dl>
</dd>
</dl>
<section id="footnotes" class="footnotes footnotes-end-of-document" role="doc-endnotes">
<hr />
<ol>
<li id="fn1"><p>这里卷子上本来印的是 <span class="tex-math">A_{ij}</span>，陈杲表示可能是想强调一下分量。<a href="#fnref1" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
</ol>
</section>
</div>
