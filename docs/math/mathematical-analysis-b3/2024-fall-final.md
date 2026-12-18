---
title: "2024 年秋季学期数学分析 B3 期末试卷（A 卷）"
---

# 2024 年秋季学期数学分析 B3 期末试卷（A 卷）

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-b3/2024-fall-final-answers) / [试题+答案](/math/mathematical-analysis-b3/2024-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2024-fall-final.pdf) · [⬇️ 下载 PDF（64 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2024-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2024-fall-final/2024-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/2024-fall-final.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>【30 分】填空题与判断题。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb R^3</span> 到自身的映射将 <span class="tex-math">(x,y,z)</span> 映为 <span class="tex-math">(2x^2-y^2,y^2+z^2,x^2)</span>，则它在 <span class="tex-math">(0,0,0)</span> 处的微分将 <span class="tex-math">(2023,2024,2025)</span> 映成<span class="blank"></span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">3</span> 阶实对称方阵 <span class="tex-math">\bm A</span> 的特征值为 <span class="tex-math">-1,0,1</span>，且 <span class="tex-math">(1,1,1)\bm A=(-1,-1,-1)</span>。那么函数 <span class="tex-math">x\bm Ax^{\mathrm T}+x_1+x_2+x_3</span> 在约束条件 <span class="tex-math">x_1^2+x_2^2+x_3^2=27</span> 下的最小值为<span class="blank"></span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\mathbb R^2</span> 的子集 <span class="tex-math">\{(x,y)\mid 0\le x,y\le1,\ x\in\mathbb Q,\ y\notin\mathbb Q\}</span> 有面积。<br />
判断正误：<span class="blank"></span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\mathbb R^n</span> 中的凸集一定连通。<br />
判断正误：<span class="blank"></span></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>对实向量空间 <span class="tex-math">\mathbb R^n</span> 赋予 <span class="tex-math">\|\cdot\|_p</span> 范数得到的度量空间不完备。<br />
判断正误：<span class="blank"></span></p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p><span class="tex-math">\mathbb R^2</span> 的有界连通开集的面积有限。<br />
判断正误：<span class="blank"></span></p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>【16 分】设 <span class="tex-math">M</span> 是 <span class="tex-math">n</span> 维欧氏空间 <span class="tex-math">\bigl(\mathbb R^n,\langle\cdot,\cdot\rangle\bigr)</span> 中的闭子集，且是 <span class="tex-math">m</span> 维 <span class="tex-math">C^1</span> 曲面。取定 <span class="tex-math">x\in\mathbb R^n</span>，定义它到 <span class="tex-math">M</span> 的距离为 <span class="tex-math tex-display">d(x,M):=\inf_{y\in M}\sqrt{\langle x-y,x-y\rangle}=\inf_{y\in M}|x-y|.</span> 证明如下两个结论：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>存在 <span class="tex-math">x_0\in M</span>，使得 <span class="tex-math">d(x,M)=|x-x_0|</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>任取 <span class="tex-math">v\in T_{x_0}M</span>，成立 <span class="tex-math">\langle x-x_0,v\rangle=0</span>。</p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>【12 分】设 <span class="tex-math">n</span> 为正整数、<span class="tex-math">p</span> 为实数，计算如下 <span class="tex-math">n</span> 重积分 <span class="tex-math tex-display">\int_{1\le x_1^2+\cdots+x_n^2\le R^2}\frac{\mathrm dx_1\cdots\mathrm dx_n}{(x_1^2+\cdots+x_n^2)^{\frac p2}}
=\int_{\substack{(x_1,\ldots,x_n)\in\mathbb R^n\\1\le x_1^2+\cdots+x_n^2\le R^2}}\frac{\mathrm dx_1\cdots\mathrm dx_n}{(x_1^2+\cdots+x_n^2)^{\frac p2}},</span> 当 <span class="tex-math">R\to+\infty</span> 的极限，要有详细过程。</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>【12 分】设 <span class="tex-math">\mathbb M_n</span> 为 <span class="tex-math">n</span> 阶实方阵的全体，将它等同于 <span class="tex-math">\mathbb R^{n^2}</span>。设 <span class="tex-math">\mathbb S_n</span> 为 <span class="tex-math">n</span> 阶实对称方阵的全体，将它等同于 <span class="tex-math">\mathbb R^{\frac{n(n+1)}2}</span>。定义映射 <span class="tex-math">F:\mathbb M_n\to\mathbb S_n</span> 为 <span class="tex-math">F(X)=XX^{\mathrm T}</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>任给 <span class="tex-math">X,H\in\mathbb M_n</span>，求 <span class="tex-math">F</span> 在 <span class="tex-math">X</span> 处的微分下 <span class="tex-math">H</span> 的像 <span class="tex-math">\mathrm dF_X(H)</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>任给 <span class="tex-math">n</span> 阶正交阵 <span class="tex-math">A</span>，证明 <span class="tex-math">F</span> 在其处的微分 <span class="tex-math">\mathrm dF_A:\mathbb R^{n^2}\to\mathbb R^{\frac{n(n+1)}2}</span> 为满射。</p>
</dd>
</dl>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>【18 分】将 <span class="tex-math">2</span> 阶实方阵的全体 <span class="tex-math">\mathbb M_2</span> 等同于四维欧氏空间 <span class="tex-math">\mathbb R^4</span>，设 <span class="tex-math">S=\{X\in\mathbb M_2:|\det X|=1\}</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 <span class="tex-math">S</span> 不连通。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>讨论 <span class="tex-math">\mathbb M_2</span> 上的函数 <span class="tex-math">f(A)=\operatorname{trace}\bigl(AA^T\bigr)</span> 在约束 <span class="tex-math">\det A=1</span> 下的极值问题。</p>
</dd>
</dl>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>【12 分】设 <span class="tex-math">U\subset\mathbb R^n</span> 是开集，设 <span class="tex-math">\varphi:U\to\mathbb R^m</span> 是 <span class="tex-math">C^1</span> 映射。设 <span class="tex-math">\mathbb R^m</span> 上的连续实值函数 <span class="tex-math">f</span> 满足：<span class="tex-math">f\circ\varphi\equiv0</span>，且 <span class="tex-math">f^{-1}(0)\subset\mathbb R^m</span> 无内点。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">\varphi</span> 在任意 <span class="tex-math">x\in U</span> 处的微分的秩都小于 <span class="tex-math">m</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：<span class="tex-math">\varphi(U)\subset\mathbb R^m</span> 是 Lebesgue 零测集。</p>
</dd>
</dl>
</dd>
</dl>
</div>
