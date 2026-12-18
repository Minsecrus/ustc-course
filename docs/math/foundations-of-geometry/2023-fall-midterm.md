---
title: "2023 年秋季学期几何学基础期中试卷（A 卷）"
---

# 2023 年秋季学期几何学基础期中试卷（A 卷）

<div class="exam-links">

阅读：**试题** / [答案](/math/foundations-of-geometry/2023-fall-midterm-answers) / [试题+答案](/math/foundations-of-geometry/2023-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/foundations-of-geometry/pdf/2023-fall-midterm.pdf) · [⬇️ 下载 PDF（59 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/foundations-of-geometry/pdf/2023-fall-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/foundations-of-geometry/latex/2023-fall-midterm/2023-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/foundations-of-geometry/raw/2023-fall-midterm.pdf)

</div>

## 一、（20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>举例说明 <span class="tex-math">\mathbb{R}^3</span> 中向量外积不满足结合律，即 <span class="tex-math">(u \times v) \times w \neq u \times (v \times w)</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>证明对于非零向量 <span class="tex-math">u, v, w</span>，<span class="tex-math">(u \times v) \times w = u \times (v \times w)</span> 当且仅当下面条件之一成立：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">u \perp v</span> 且 <span class="tex-math">v \perp w</span>；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">u \cdot v \neq 0</span>，且 <span class="tex-math">w = \dfrac{v \cdot w}{u \cdot v} u</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>

## 二、（20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\mathbb{R}^3</span> 中过点 <span class="tex-math">(3, -2, 2)</span>，<span class="tex-math">(1, 1, 1)</span>，<span class="tex-math">(0, 5, -1)</span> 的平面为 <span class="tex-math">S</span>，求平面 <span class="tex-math">S</span> 的方程以及点 <span class="tex-math">(5, 4, 6)</span> 到平面 <span class="tex-math">S</span> 的距离。</p>
</div>

## 三、（20 分）

<div class="exam-body" v-pre>
<p>给定直角坐标系 <span class="tex-math">Oxyz</span> 中，点 <span class="tex-math">P</span> 不在坐标平面上，从点 <span class="tex-math">P</span> 到 <span class="tex-math">Ozx</span> 平面，<span class="tex-math">Oxy</span> 平面分别作垂线，垂足为 <span class="tex-math">M</span> 和 <span class="tex-math">N</span>。设直线 <span class="tex-math">OP</span> 与平面 <span class="tex-math">OMN</span>、<span class="tex-math">Oxy</span>、<span class="tex-math">Oyz</span>、<span class="tex-math">Ozx</span> 所成的角分别为 <span class="tex-math">\theta</span>、<span class="tex-math">\alpha</span>、<span class="tex-math">\beta</span>、<span class="tex-math">\gamma</span>，证明： <span class="tex-math tex-display">\frac{1}{\sin^2(\theta)} = \frac{1}{\sin^2(\alpha)} + \frac{1}{\sin^2(\beta)} + \frac{1}{\sin^2(\gamma)}.</span></p>
</div>

## 四、（15 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">x_1, x_2, x_3 \in \mathbb{R}^2</span> 为不共线的三点。<span class="tex-math">T \colon \mathbb{R}^2 \to \mathbb{R}^2</span> 是一个满足 <span class="tex-math">T(x_i) = x_i</span>，<span class="tex-math">i = 1, 2, 3</span> 的等距变换。求证：<span class="tex-math">T</span> 是恒等变换（即 <span class="tex-math">T(x) = x</span>，<span class="tex-math">\forall x \in \mathbb{R}^2</span>）。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{R}^2</span> 中三角形 <span class="tex-math">\triangle ABC</span> 与 <span class="tex-math">\triangle A'B'C'</span> 全等。证明：存在唯一的等距变换将 <span class="tex-math">\triangle ABC</span> 变为 <span class="tex-math">\triangle A'B'C'</span>。</p>
</dd>
</dl>
</div>

## 五、（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\|-\|</span> 是 <span class="tex-math">\mathbb{R}^n</span> 上的某个范数。设 <span class="tex-math">E \subset \mathbb{R}^n</span> 是一非空有界子集（即 <span class="tex-math">\{\|\mathbf{x}\| \mid \mathbf{x} \in E\}</span> 有上界）。固定非零向量 <span class="tex-math">\mathbf{c} \in \mathbb{R}^n</span>。我们给出下述论断：存在一常数 <span class="tex-math">\delta &gt; 0</span>，使得对任意 <span class="tex-math">\mathbf{x}, \mathbf{y} \in E</span>，均存在 <span class="tex-math">\mathbf{x}', \mathbf{y}' \in E</span> 使得 <span class="tex-math">\|\mathbf{x}' - \mathbf{y}' + c\| \ge \|\mathbf{x} - \mathbf{y}\| + \delta</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>当 <span class="tex-math">n = 2</span> 且 <span class="tex-math">\|-\|</span> 由标准欧式内积诱导时，证明上述论断。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>对一般的 <span class="tex-math">n</span>，假设 <span class="tex-math">\|-\|</span> 由某个内积诱导，请证明上述论断。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>上述论断对一般范数 <span class="tex-math">\|-\|</span> 是否正确？给出判断并说明理由（如正确给出证明，如错误给出反例）。</p>
</dd>
</dl>
</div>

## 六、（10+5 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">X \subset \mathbb{R}^2</span> 是方程 <span class="tex-math">ax^2 + bxy + cy^2 + dx + ey + f = 0</span> 定义的零点集。其中 <span class="tex-math">a, b, c, d, e, f \in \mathbb{R}</span> 且 <span class="tex-math">abc \neq 0</span>。假设 <span class="tex-math">X</span> 非空也非单点集。证明：<span class="tex-math">X</span> 存在有理参数方程当且仅当 <span class="tex-math">X</span> 不是两条直线的并。</p>
<p>注：所谓有理参数方程指不全为常值的有理函数（多项式的商）<span class="tex-math">\varphi(t), \psi(t)</span> 使得 <span class="tex-math">(\varphi(t), \psi(t)) \in X</span> 对任意有定义的 <span class="tex-math">t \in \mathbb{R}</span> 成立。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>附加题：证明方程 <span class="tex-math">4z^2 = 3x^2 - 26xy + 16y^2</span> 存在无穷多整数解。（原卷印作 <span class="tex-math">5z^2</span>，考场手写更正为 <span class="tex-math">4z^2</span>。）</p>
</dd>
</dl>
</div>
