---
title: "2016 年秋季学期数学分析 B3 期末试卷（B 卷）"
---

# 2016 年秋季学期数学分析 B3 期末试卷（B 卷）

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-b3/2016-fall-final-b-answers) / [试题+答案](/math/mathematical-analysis-b3/2016-fall-final-b-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2016-fall-final-b.pdf) · [⬇️ 下载 PDF（69 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2016-fall-final-b.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2016-fall-final-b/2016-fall-final-b.tex) · [🗂️ 原合集（第 6-9 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/mathematical-analysis-b3-2016-fall-final-ab.pdf)

</div>

<div class="exam-body" v-pre>
<p>注意：<span class="tex-math">\mathbb Q,\mathbb R</span> 与 <span class="tex-math">\mathbb R^d</span> 分别指全体有理数集合、全体实数集合与 <span class="tex-math">d</span> 维欧氏空间。除问题一、二之外，其他问题的解答要有完整过程。</p>
<dl class="exam-list">
<dt><span>问题一</span></dt>
<dd>
<p>（15分）判断如下命题的正误，答案直接写在试卷上，不要写出解答过程。</p>
<p><strong>1A</strong> <span class="blank"></span> 一个有理数 Cauchy 列一定有界。</p>
<p><strong>1B</strong> <span class="blank"></span> 设 <span class="tex-math">\mathbb R</span> 上的实值函数 <span class="tex-math">f</span> 在点 <span class="tex-math">x_0</span> 处连续。那么对于任意 <span class="tex-math">\epsilon&gt;0</span>，存在 <span class="tex-math">\delta&gt;0</span>，使得对任意实数 <span class="tex-math">x</span>，只要 <span class="tex-math">|x-x_0|&lt;\delta</span>，就有 <span class="tex-math">|f(x)-f(x_0)|&lt;\epsilon</span>。</p>
<p><strong>1C</strong> <span class="blank"></span> 设 <span class="tex-math">D</span> 是 <span class="tex-math">\mathbb R</span> 的可数无限子集。那么存在一个单调增函数 <span class="tex-math">g:\mathbb R\to\mathbb R</span>，它的不连续点集合恰好是 <span class="tex-math">D</span>。</p>
<p><strong>1D</strong> <span class="blank"></span> 设 <span class="tex-math">h</span> 是定义在闭区间 <span class="tex-math">[0,1]</span> 上的黎曼可积函数。那么 <span class="tex-math">h</span> 的不连续点集合一定是有限集合。</p>
<p><strong>1E</strong> <span class="blank"></span> 闭区间 <span class="tex-math">[0,1]</span> 上一致有界的连续实值函数列一定有一致收敛子列。</p>
</dd>
<dt><span>问题二</span></dt>
<dd>
<p>（20分）分别写出欧氏平面 <span class="tex-math">\mathbb R^2</span> 的子集 <span class="tex-math">A</span> 和 <span class="tex-math">B</span> 的极限点集合、内部、闭包、边界和一个可数稠密子集，不要解答过程，这里 <span class="tex-math tex-display">A=(0,1)\times\mathbb R=\{(x,y)\in\mathbb R^2:\ 0&lt;x&lt;1\},</span> <span class="tex-math tex-display">B=\mathbb Q\times(\mathbb R\setminus\mathbb Q)=\{(x,y)\in\mathbb R^2:\ x\in\mathbb Q,\ y\notin\mathbb Q\}.</span></p>
</dd>
<dt><span>问题三</span></dt>
<dd>
<p>（8分）写出使得幂级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{(x+1)^n}{\sqrt n}</span> 绝对收敛的所有实数构成的集合，并说明理由。</p>
</dd>
<dt><span>问题四</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">f</span> 为 <span class="tex-math">\mathbb R</span> 上连续实值函数，它的周期为 <span class="tex-math">2\pi</span>，并且 <span class="tex-math">f</span> 在 <span class="tex-math">a\in[0,2\pi]</span> 处二阶连续可微。证明 <span class="tex-math">\lim_{N\to\infty}(S_Nf)(a)=f(a)</span>，其中 <span class="tex-math tex-display">(S_Nf)(x):=\frac1{2\pi}\int_{-\pi}^{\pi}f(x-y)\frac{\sin\left(N+\frac12\right)y}{\sin\frac y2}\,\mathrm{d}y.</span></p>
</dd>
<dt><span>问题五</span></dt>
<dd>
<p>（10分）将 <span class="tex-math">n</span> 阶实方阵全体等同于欧氏空间 <span class="tex-math">\mathbb R^{n\times n}=\mathbb R^{n^2}</span>。证明：对每个与 <span class="tex-math">n</span> 阶单位矩阵 <span class="tex-math">I_n</span> 很靠近的 <span class="tex-math">n</span> 阶实方阵 <span class="tex-math">M</span>，都存在 2017 次方根 <span class="tex-math">A</span>（方程 <span class="tex-math">A^{2017}=M</span> 的解）；并且若 <span class="tex-math">A</span> 与 <span class="tex-math">I_n</span> 很靠近，那么方程 <span class="tex-math">A^{2017}=M</span> 的解是唯一的。</p>
</dd>
<dt><span>问题六</span></dt>
<dd>
<p><strong>6A</strong>（6分）证明 <span class="tex-math">n\ge2</span> 维欧氏空间 <span class="tex-math">\mathbb R^n</span> 的子集 <span class="tex-math tex-display">M=\{x=(x_1,\cdots,x_n)\in\mathbb R^n:\ x_1+x_2^2+\cdots+x_n^n=n\}</span> 是 <span class="tex-math">(n-1)</span> 维 <span class="tex-math">C^\infty</span> 曲面，具体写出 <span class="tex-math">M</span> 的函数图像表示，并求 <span class="tex-math">M</span> 在点 <span class="tex-math">(\underbrace{1,1,\cdots,1}_n)</span> 处的切空间。</p>
<p><strong>6B</strong>（6分）设 <span class="tex-math">f</span> 为 <span class="tex-math">\mathbb R^n</span> 上具有紧致支集的实值连续函数。证明：对于任意 <span class="tex-math">t&gt;0</span> 成立 <span class="tex-math tex-display">\int_{\mathbb R^n}f(x/t)\,\mathrm{d}x=t^n\int_{\mathbb R^n}f(x)\,\mathrm{d}x,</span> 其中 <span class="tex-math">x/t=(x_1/t,\cdots,x_n/t)</span>。</p>
</dd>
<dt><span>问题七</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">f</span> 是正方形 <span class="tex-math">[0,1]\times[0,1]=\{(x,y)\in\mathbb R^2:\ 0\le x,y\le1\}</span> 上实值连续函数。从定义出发证明 <span class="tex-math">f</span> 在 <span class="tex-math">[0,1]\times[0,1]</span> 上黎曼可积。</p>
</dd>
<dt><span>问题八<span class="tex-math">^*</span></span></dt>
<dd>
<p>设 <span class="tex-math">F</span> 是 <span class="tex-math">\mathbb R^2</span> 的闭子集，并且 <span class="tex-math">F</span> 的内部 <span class="tex-math">\operatorname{Int}(F)</span> 与 <span class="tex-math">F</span> 的余集 <span class="tex-math">F^c:=\mathbb R^2\setminus F</span> 都非空。</p>
<p><strong>8A</strong>（5分）证明：任取 <span class="tex-math">x\in\operatorname{Int}(F)</span>，任取 <span class="tex-math">y\in F^c</span>，证明从 <span class="tex-math">x</span> 到 <span class="tex-math">y</span> 的线段 <span class="tex-math tex-display">\overline{xy}:=\{tx+(1-t)y\mid t\in[0,1]\}</span> 上必定含有 <span class="tex-math">F</span> 的边界点。</p>
<p><strong>8B</strong>（10分）证明：<span class="tex-math">F</span> 的边界集合 <span class="tex-math">\partial F</span> 是不可数集合。</p>
<p><strong>提示：</strong>8A 与 8B 独立评分，可以使用 8A 证明 8B。</p>
</dd>
</dl>
</div>
