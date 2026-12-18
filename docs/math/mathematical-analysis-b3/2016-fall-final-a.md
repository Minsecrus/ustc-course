---
title: "2016 年秋季学期数学分析 B3 期末试卷（A 卷）"
---

# 2016 年秋季学期数学分析 B3 期末试卷（A 卷）

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-b3/2016-fall-final-a-answers) / [试题+答案](/math/mathematical-analysis-b3/2016-fall-final-a-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2016-fall-final-a.pdf) · [⬇️ 下载 PDF（81 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2016-fall-final-a.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2016-fall-final-a/2016-fall-final-a.tex) · [🗂️ 原合集（第 1-4 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/mathematical-analysis-b3-2016-fall-final-ab.pdf)

</div>

<div class="exam-body" v-pre>
<p>注意：<span class="tex-math">\mathbb Q,\mathbb R</span> 与 <span class="tex-math">\mathbb R^d</span> 分别指全体有理数集合、全体实数集合与 <span class="tex-math">d</span> 维欧氏空间。除问题一、二之外，其他问题的解答要有完整过程。</p>
<dl class="exam-list">
<dt><span>问题一</span></dt>
<dd>
<p>（15分）判断如下命题的正误，答案直接写在试卷上，不要写出解答过程。</p>
<p><strong>1A</strong> <span class="blank"></span> 有理数 Cauchy 列的全体构成可数集合。</p>
<p><strong>1B</strong> <span class="blank"></span> 设 <span class="tex-math">\mathbb R</span> 上的实值函数 <span class="tex-math">f</span> 在原点 <span class="tex-math">x=0</span> 处存在有限的极限 <span class="tex-math">A</span>。那么对于任意 <span class="tex-math">\epsilon&gt;0</span>，存在 <span class="tex-math">\delta&gt;0</span>，使得对任意实数 <span class="tex-math">x</span>，只要 <span class="tex-math">|x|&lt;\delta</span>，就有 <span class="tex-math">|f(x)-A|&lt;\epsilon</span>。</p>
<p><strong>1C</strong> <span class="blank"></span> 设 <span class="tex-math">D</span> 是 <span class="tex-math">\mathbb R</span> 的无限子集。那么存在一个单调减函数 <span class="tex-math">g:\mathbb R\to\mathbb R</span>，它的不连续点集合恰好是 <span class="tex-math">D</span>。</p>
<p><strong>1D</strong> <span class="blank"></span> 设 <span class="tex-math">h</span> 是定义在开区间 <span class="tex-math">(0,1)</span> 上的一致连续实值函数。那么存在闭区间 <span class="tex-math">[0,1]</span> 上的连续实值函数 <span class="tex-math">H</span>，对于任意 <span class="tex-math">x\in(0,1)</span>，都有 <span class="tex-math">h(x)=H(x)</span>。</p>
<p><strong>1E</strong> <span class="blank"></span> 设 <span class="tex-math">G(x)</span> 是闭区间 <span class="tex-math">[0,1]</span> 上的 <span class="tex-math">C^1</span> 实值函数。那么存在一列多项式 <span class="tex-math">P_n(x)</span> 具有如下性质：任给 <span class="tex-math">\epsilon&gt;0</span>，存在正整数 <span class="tex-math">N</span>，任给 <span class="tex-math">n&gt;N</span>，任给 <span class="tex-math">x\in[0,1]</span>，都有 <span class="tex-math tex-display">|G(x)-P_n(x)|&lt;\epsilon,\qquad|G'(x)-P_n'(x)|&lt;\epsilon.</span></p>
</dd>
<dt><span>问题二</span></dt>
<dd>
<p>（20分）分别写出欧氏平面 <span class="tex-math">\mathbb R^2</span> 的子集 <span class="tex-math">A</span> 和 <span class="tex-math">B</span> 的极限点集合、内部、闭包、边界和一个可数稠密子集，不要解答过程，这里 <span class="tex-math tex-display">A=(0,1)\times[0,1]=\{(x,y)\in\mathbb R^2:\ 0&lt;x&lt;1,\ 0\le y\le1\},</span> <span class="tex-math tex-display">B=\mathbb R^2\setminus\mathbb Q\times\mathbb Q=\{(x,y)\in\mathbb R^2:\ \text{either}\ \ x\notin\mathbb Q\ \ \text{or}\ \ y\notin\mathbb Q\}.</span></p>
</dd>
<dt><span>问题三</span></dt>
<dd>
<p>（8分）写出使得幂级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{(x-1)^n}n</span> 绝对收敛的所有实数构成的集合，并说明理由。</p>
</dd>
<dt><span>问题四</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">f</span> 为 <span class="tex-math">\mathbb R</span> 上有界实值函数，它的周期为 <span class="tex-math">2\pi</span>，并且 <span class="tex-math">f</span> 在闭区间 <span class="tex-math">[0,2\pi]</span> 上黎曼可积且在 <span class="tex-math">a\in[0,2\pi]</span> 处连续。证明 <span class="tex-math">\lim_{N\to\infty}(\sigma_Nf)(a)=f(a)</span>，其中 <span class="tex-math tex-display">(\sigma_Nf)(x):=\frac1{2\pi(N+1)}\int_{-\pi}^{\pi}f(x-y)\left(\frac{\sin\frac{(N+1)y}2}{\sin\frac y2}\right)^2\,\mathrm{d}y.</span></p>
</dd>
<dt><span>问题五</span></dt>
<dd>
<p>（10分）将 <span class="tex-math">n</span> 阶实方阵全体等同于欧氏空间 <span class="tex-math">\mathbb R^{n\times n}=\mathbb R^{n^2}</span>。证明：对每个与 <span class="tex-math">n</span> 阶单位矩阵 <span class="tex-math">I_n</span> 很靠近的 <span class="tex-math">n</span> 阶实方阵 <span class="tex-math">M</span>，都存在平方根 <span class="tex-math">A</span>（方程 <span class="tex-math">A^2=M</span> 的解）；并且若 <span class="tex-math">A</span> 与 <span class="tex-math">I_n</span> 很靠近，那么方程 <span class="tex-math">A^2=M</span> 的解是唯一的。</p>
</dd>
<dt><span>问题六</span></dt>
<dd>
<p><strong>6A</strong>（6分）证明 <span class="tex-math">n\ge2</span> 维欧氏空间 <span class="tex-math">\mathbb R^n</span> 的子集 <span class="tex-math tex-display">M=\{x=(x_1,\cdots,x_n)\in\mathbb R^n:\ x_1x_2\cdots x_n=1\}</span> 是 <span class="tex-math">(n-1)</span> 维 <span class="tex-math">C^\infty</span> 曲面，具体写出 <span class="tex-math">M</span> 的函数图像表示，并求 <span class="tex-math">M</span> 在点 <span class="tex-math">(\underbrace{1,1,\cdots,1}_n)</span> 处的切空间。</p>
<p><strong>6B</strong>（6分）设 <span class="tex-math">f</span> 为 <span class="tex-math">\mathbb R^n</span> 上具有紧致支集的实值连续函数。证明：对于任意 <span class="tex-math">t&gt;0</span> 成立 <span class="tex-math tex-display">\int_{\mathbb R^n}f(tx)\,\mathrm{d}x=t^{-n}\int_{\mathbb R^n}f(x)\,\mathrm{d}x,</span> 其中 <span class="tex-math">tx=(tx_1,\cdots,tx_n)</span>。</p>
</dd>
<dt><span>问题七</span></dt>
<dd>
<p><strong>（10分）请在 7A 与 7B 中仅选一道进行解答。如果都作答，则根据 7A 判分。</strong></p>
<p><strong>7A</strong>（10分）设 <span class="tex-math">f</span> 是定义在闭区间 <span class="tex-math">[0,1]</span> 上黎曼可积的有界实值函数。证明 <span class="tex-math">f</span> 的函数图像 <span class="tex-math tex-display">G(f):=\{(x,f(x))\in\mathbb R^2:\ x\in[0,1]\}</span> 在 <span class="tex-math">\mathbb R^2</span> 中的 Jordan 测度等于零。</p>
<p><strong>7B</strong>（10分）判断欧氏平面 <span class="tex-math">\mathbb R^2</span> 的子集 <span class="tex-math">B=\mathbb R^2\setminus\mathbb Q\times\mathbb Q</span> 是否连通并说明理由。</p>
</dd>
<dt><span>问题八<span class="tex-math">^*</span></span></dt>
<dd>
<p>设 <span class="tex-math">f:\mathbb R^n\to\mathbb R^n</span> 为 <span class="tex-math">C^1</span> 映射。对于给定实数 <span class="tex-math">t</span>，定义映射 <span class="tex-math tex-display">\Phi_t:\mathbb R^n\to\mathbb R^n,\qquad\Phi_t(x)=x-t\,f(x).</span></p>
<p><strong>8A</strong>（5分）证明：对于任意紧致子集 <span class="tex-math">K\subset\mathbb R^n</span>，当 <span class="tex-math">|t|</span> 充分小时，<span class="tex-math">\Phi_t:K\to\mathbb R^n</span> 为单射。</p>
<p>以下还假设 <span class="tex-math">f</span> 满足如下条件：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\langle f(x),x\rangle=0</span>，其中 <span class="tex-math">\langle\cdot,\cdot\rangle</span> 为 <span class="tex-math">\mathbb R^n</span> 上的欧氏内积；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">|f(x)|=|x|</span> if <span class="tex-math">|x|=1</span>，其中 <span class="tex-math">|x|</span> 为 <span class="tex-math">x\in\mathbb R^n</span> 的欧氏范数，即 <span class="tex-math">|x|=\sqrt{\langle x,x\rangle}</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">f(rx)=r\,f(x)</span> for all <span class="tex-math">x\in\mathbb R^n</span> and <span class="tex-math">r\ge0</span>。</p>
</dd>
</dl>
<p>对于 <span class="tex-math">r&gt;0</span>，用 <span class="tex-math">S(r)=\{x\in\mathbb R^n:|x|=r\}</span> 表示 <span class="tex-math">\mathbb R^n</span> 中以原点为心，以 <span class="tex-math">r</span> 为半径的球面。</p>
<p><strong>8B</strong>（5分）证明：对于任意 <span class="tex-math">r&gt;0</span>，当 <span class="tex-math">|t|</span> 充分小时，<span class="tex-math">\Phi_t</span> 是从 <span class="tex-math">S(r)</span> 到 <span class="tex-math">S\bigl(r\sqrt{1+t^2}\bigr)</span> 的满射。</p>
<p><strong>8C</strong>（5分）证明：对于任意 <span class="tex-math">0&lt;a&lt;b</span>，当 <span class="tex-math">|t|</span> 充分小时， <span class="tex-math tex-display">\Phi_t:A=\{x\in\mathbb R^n:\ a&lt;|x|&lt;b\}\to\sqrt{1+t^2}\,A=\left\{x\in\mathbb R^n:\ a\sqrt{1+t^2}&lt;|x|&lt;b\sqrt{1+t^2}\right\}</span> 是同胚。</p>
<p><strong>提示：</strong>8B 可以使用压缩映照原理证明。8C 的证明可以使用 8A 与 8B 的结论。8A，8B 与 8C 单独判分。</p>
</dd>
</dl>
</div>
