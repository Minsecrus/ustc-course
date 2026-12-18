---
title: "2024 年秋季学期博士生资格考试几何试卷"
---

# 2024 年秋季学期博士生资格考试几何试卷

<div class="exam-links">

[下载 PDF（63 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/entrance/math-phd-qualifying/pdf/2024-fall-qual-geometry.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/entrance/math-phd-qualifying/latex/2024-fall-qual-geometry/2024-fall-qual-geometry.tex)

</div>

<div class="exam-body" v-pre>
<p><span><strong>微分流形部分</strong></span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">Q(x)=\displaystyle\sum_{i=1}^{p} x_i^2 - \sum_{i=p+1}^{n} x_i^2</span>，证明：满足 <span class="tex-math">Q(Ax)=Q(x)</span>，<span class="tex-math">\forall x\in\mathbb{R}^n</span> 的矩阵 <span class="tex-math">A\in\mathbb{M}_n(\mathbb{R})</span> 构成的集合是维数为 <span class="tex-math">\dfrac{n(n-1)}{2}</span> 的子流形．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">G</span> 为 Lie 群，<span class="tex-math">\exp:\mathfrak{g}\to G</span> 为指数映射．</p>
<dl class="exam-list">
<dt><span>.</span></dt>
<dd>
<p>证明：<span class="tex-math">\exp</span> 是 <span class="tex-math">0\in\mathfrak{g}</span> 附近的一个微分同胚．</p>
</dd>
<dt><span>.</span></dt>
<dd>
<p>设 <span class="tex-math">G</span> 连通，证明：<span class="tex-math">\exp(\mathfrak{g})</span> 生成的子群等于 <span class="tex-math">G</span>．</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>.</span></dt>
<dd>
<p>设 <span class="tex-math">0&lt;r&lt;r'&lt;\infty</span>，<span class="tex-math">p,q\in B(0,r)\subset\mathbb{R}^n</span>．证明：存在微分同胚 <span class="tex-math">\varphi:\mathbb{R}^n\to\mathbb{R}^n</span>，使得 <span class="tex-math">\varphi(p)=q</span>，且 <span class="tex-math">\varphi</span> 在 <span class="tex-math">\mathbb{R}^n\setminus\overline{B(0,r')}</span> 上为恒等映射．</p>
</dd>
<dt><span>.</span></dt>
<dd>
<p>设 <span class="tex-math">M</span> 为 <span class="tex-math">n</span> 维流形，<span class="tex-math">p\in M</span>．证明：存在 <span class="tex-math">p</span> 的开邻域 <span class="tex-math">V</span>，s.t. <span class="tex-math">\forall q\in V</span>，存在微分同胚 <span class="tex-math">f:M\to M</span>，s.t. <span class="tex-math">f(p)=q</span>．</p>
</dd>
<dt><span>.</span></dt>
<dd>
<p>设 <span class="tex-math">M</span> 连通，证明：<span class="tex-math">\operatorname{Diff}(M)</span> 在 <span class="tex-math">M</span> 上的作用齐次．</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>我们可以将 <span class="tex-math">S^1\times\mathbb{R}</span> 等同于 <span class="tex-math">\mathbb{R}^2</span> 中带定向的直线全体，<span class="tex-math">(\theta,p)</span> 对应为 <span class="tex-math tex-display">l : x\cos\theta + y\sin\theta - p = 0.</span> 这里 <span class="tex-math">p</span> 为原点到 <span class="tex-math">l</span> 的带定向距离．</p>
<dl class="exam-list">
<dt><span>.</span></dt>
<dd>
<p>证明：<span class="tex-math">\mathrm{d}\theta\wedge\mathrm{d}p</span> 在 <span class="tex-math">\mathbb{R}^2</span> 的仿射等距变换群作用下不变．</p>
</dd>
<dt><span>.</span></dt>
<dd>
<p>设 <span class="tex-math">C</span> 为 <span class="tex-math">\mathbb{R}^2</span> 中的光滑闭曲线，弧长参数化为 <span class="tex-math">r(s)\ (0\leqslant s\leqslant L)</span>，这里 <span class="tex-math">L</span> 为 <span class="tex-math">C</span> 的周长．按如下方式定义 <span class="tex-math">F:[0,\pi]\times[0,L]\to S^1\times\mathbb{R}</span>：</p>
<div class="center">
<p><span class="tex-math">(\varphi,s)\mapsto</span> 过点 <span class="tex-math">r(s)</span>，方向与 <span class="tex-math">C</span> 的切向量 <span class="tex-math">\dot{r}(s)</span> 成带定向角度 <span class="tex-math">\varphi</span> 的直线 <span class="tex-math">l_{\varphi,s}</span>．</p>
</div>
<p>证明：<span class="tex-math">F^*(\mathrm{d}\theta\wedge\mathrm{d}p)=\sin\varphi\,\mathrm{d}\varphi\wedge\mathrm{d}s</span>．</p>
</dd>
<dt><span>.</span></dt>
<dd>
<p>证明：<span class="tex-math">\operatorname{Card}(l\cap C)&lt;\infty</span> 对几乎所有的直线 <span class="tex-math">l</span> 成立，且成立 Cauchy–Crofton 公式： <span class="tex-math tex-display">\int_{\mathbb{R}\times S^1} \operatorname{Card}(l\cap C)\,\mathrm{d}p\wedge\mathrm{d}\theta = 2L.</span></p>
</dd>
</dl>
</dd>
</dl>
<p><span><strong>代拓部分</strong></span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">p:X\to Y</span> 为满的连续闭映射，且 <span class="tex-math">\forall y\in Y</span>，<span class="tex-math">p^{-1}(y)</span> 是紧的．证明：</p>
<dl class="exam-list">
<dt><span>.</span></dt>
<dd>
<p><span class="tex-math">X</span> Hausdorff <span class="tex-math">\Rightarrow</span> <span class="tex-math">Y</span> Hausdorff．</p>
</dd>
<dt><span>.</span></dt>
<dd>
<p><span class="tex-math">X</span> 正则 <span class="tex-math">\Rightarrow</span> <span class="tex-math">Y</span> 正则．</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">l_1,l_2</span> 为 <span class="tex-math">\mathbb{E}^3</span> 中两条平行直线，<span class="tex-math">l_3</span> 为与 <span class="tex-math">l_1,l_2</span> 各有一交点的直线．计算 <span class="tex-math tex-display">\pi_1\bigl(\mathbb{E}^3\setminus(l_1\cup l_2\cup l_3)\bigr).</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">f:\mathbb{R}P^2\to T^2</span> 为连续映射，证明 <span class="tex-math">f</span> 零伦．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>计算 <span class="tex-math">\mathbb{R}P^3\setminus\{x\}</span> 的各阶同调群．</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">M_3</span> 为亏格为 <span class="tex-math">3</span> 的可定向闭曲面，求其上的 <span class="tex-math">n</span> 叶覆叠空间．</p>
</dd>
</dl>
</div>
