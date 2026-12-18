---
title: "2023 年秋季学期几何学基础期中试卷（A 卷）及参考解答"
---

# 2023 年秋季学期几何学基础期中试卷（A 卷）及参考解答

<div class="exam-links">

阅读：[试题](/math/foundations-of-geometry/2023-fall-midterm) / [答案](/math/foundations-of-geometry/2023-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/foundations-of-geometry/pdf/2023-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（87 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/foundations-of-geometry/pdf/2023-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/foundations-of-geometry/latex/2023-fall-midterm/2023-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/foundations-of-geometry/raw/2023-fall-midterm.pdf)

</div>

## 一、（20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>举例说明 <span class="tex-math">\mathbb{R}^3</span> 中向量外积不满足结合律，即 <span class="tex-math">(u \times v) \times w \neq u \times (v \times w)</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">e_x, e_y, e_z</span> 分别为笛卡尔坐标系 <span class="tex-math">Oxyz</span> 的坐标单位向量，则 <span class="tex-math tex-display">(e_x \times e_x) \times e_y = 0 \quad \text{但} \quad e_x \times (e_x \times e_y) = e_x \times e_z = -e_y \neq 0. \tag*{（10 分）}</span></p>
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
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
  (u \times v) \times w &amp;= (w \cdot u)v - (w \cdot v)u, \\
  u \times (v \times w) &amp;= (u \cdot w)v - (u \cdot v)w, \\
  \Rightarrow (u \times v) \times w - u \times (v \times w) &amp;= (u \cdot v)w - (w \cdot v)u. \tag*{（5 分）}
\end{align*}</span> <span class="tex-math tex-display">(u \cdot v)w = (w \cdot v)u \iff
  \begin{cases}
    u \perp v \;\text{且}\; v \perp w, \\[4pt]
    u \cdot v \neq 0 \;\text{且}\; w = \dfrac{v \cdot w}{u \cdot v} u.
  \end{cases} \tag*{（5 分）}</span></p>
</dd>
</dl>
</div>

## 二、（20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\mathbb{R}^3</span> 中过点 <span class="tex-math">(3, -2, 2)</span>，<span class="tex-math">(1, 1, 1)</span>，<span class="tex-math">(0, 5, -1)</span> 的平面为 <span class="tex-math">S</span>，求平面 <span class="tex-math">S</span> 的方程以及点 <span class="tex-math">(5, 4, 6)</span> 到平面 <span class="tex-math">S</span> 的距离。</p>
<p><strong>【解答】</strong> 平面方程：<span class="tex-math">2x + 3y + 5z = 10</span>。（10分）</p>
<p>距离 <span class="tex-math">= \dfrac{|2 \times 5 + 3 \times 4 + 5 \times 6 - 10|}{\sqrt{2^2 + 3^2 + 5^2}} = \dfrac{42}{\sqrt{38}}</span>。（10分）</p>
</div>

## 三、（20 分）

<div class="exam-body" v-pre>
<p>给定直角坐标系 <span class="tex-math">Oxyz</span> 中，点 <span class="tex-math">P</span> 不在坐标平面上，从点 <span class="tex-math">P</span> 到 <span class="tex-math">Ozx</span> 平面，<span class="tex-math">Oxy</span> 平面分别作垂线，垂足为 <span class="tex-math">M</span> 和 <span class="tex-math">N</span>。设直线 <span class="tex-math">OP</span> 与平面 <span class="tex-math">OMN</span>、<span class="tex-math">Oxy</span>、<span class="tex-math">Oyz</span>、<span class="tex-math">Ozx</span> 所成的角分别为 <span class="tex-math">\theta</span>、<span class="tex-math">\alpha</span>、<span class="tex-math">\beta</span>、<span class="tex-math">\gamma</span>，证明： <span class="tex-math tex-display">\frac{1}{\sin^2(\theta)} = \frac{1}{\sin^2(\alpha)} + \frac{1}{\sin^2(\beta)} + \frac{1}{\sin^2(\gamma)}.</span></p>
<p><strong>【解答】</strong> 设 <span class="tex-math">P = (x, y, z)</span>，则 <span class="tex-math">M = (x, 0, z)</span>，<span class="tex-math">N = (x, y, 0)</span>。</p>
<p>平面 <span class="tex-math">OMN</span> 的法向量为 <span class="tex-math">\overrightarrow{OM} \times \overrightarrow{ON} = (-yz, xz, xy)</span>。</p>
<p>于是 <span class="tex-math tex-display">\begin{align*}
  |\sin(\theta)| &amp;= |\cos\langle \overrightarrow{OP}, \overrightarrow{OM} \times \overrightarrow{ON} \rangle|
  = \frac{|\overrightarrow{OP} \cdot (\overrightarrow{OM} \times \overrightarrow{ON})|}{|\overrightarrow{OP}|\,|\overrightarrow{OM} \times \overrightarrow{ON}|}
  = \frac{|xyz|}{|\overrightarrow{OP}|\sqrt{y^2 z^2 + x^2 z^2 + x^2 y^2}}, \\[4pt]
  |\sin(\alpha)| &amp;= |\cos\langle \overrightarrow{OP}, e_3 \rangle| = \frac{|z|}{|\overrightarrow{OP}|}, \\[4pt]
  |\sin(\beta)| &amp;= |\cos\langle \overrightarrow{OP}, e_1 \rangle| = \frac{|x|}{|\overrightarrow{OP}|}, \\[4pt]
  |\sin(\gamma)| &amp;= |\cos\langle \overrightarrow{OP}, e_2 \rangle| = \frac{|y|}{|\overrightarrow{OP}|}.
\end{align*}</span> 综合上式得 <span class="tex-math tex-display">\frac{1}{\sin^2(\theta)} = \frac{1}{\sin^2(\alpha)} + \frac{1}{\sin^2(\beta)} + \frac{1}{\sin^2(\gamma)}. \tag*{$\square$}</span></p>
</div>

## 四、（15 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">x_1, x_2, x_3 \in \mathbb{R}^2</span> 为不共线的三点。<span class="tex-math">T \colon \mathbb{R}^2 \to \mathbb{R}^2</span> 是一个满足 <span class="tex-math">T(x_i) = x_i</span>，<span class="tex-math">i = 1, 2, 3</span> 的等距变换。求证：<span class="tex-math">T</span> 是恒等变换（即 <span class="tex-math">T(x) = x</span>，<span class="tex-math">\forall x \in \mathbb{R}^2</span>）。</p>
<p><strong>【解答】</strong> （证 1）：由于 <span class="tex-math">x_1, x_2, x_3</span> 不共线，<span class="tex-math">\overrightarrow{x_1 x_2}, \overrightarrow{x_1 x_3}</span> 不共线。</p>
<p>引理（需证明！）：对任意点 <span class="tex-math">x \in \mathbb{R}^2</span>，存在 <span class="tex-math">\lambda, \mu \in \mathbb{R}</span> 使 <span class="tex-math">\overrightarrow{x_1 x} = \lambda \overrightarrow{x_1 x_2} + \mu \overrightarrow{x_1 x_3}</span>。</p>
<p>由此，<span class="tex-math">T</span> 等距且 <span class="tex-math">T(x_1) = x_1</span>，故 <span class="tex-math">T</span> 线性，故 <span class="tex-math tex-display">\begin{align*}
  T(\overrightarrow{x_1 x}) &amp;= T(\lambda \overrightarrow{x_1 x_2} + \mu \overrightarrow{x_1 x_3}) \\
  &amp;= \lambda T(\overrightarrow{x_1 x_2}) + \mu T(\overrightarrow{x_1 x_3}) \\
  &amp;= \lambda \overrightarrow{x_1 x_2} + \mu \overrightarrow{x_1 x_3} \qquad \text{（由于 $T(x_2) = x_2$，$T(x_3) = x_3$）} \\
  &amp;= \overrightarrow{x_1 x}, \qquad \forall x \in \mathbb{R}^2.
\end{align*}</span> 故 <span class="tex-math">T(x) = x</span>，<span class="tex-math">\forall x \in \mathbb{R}^2</span>。</p>
<p>（证 2）引理：设 <span class="tex-math">T \colon \mathbb{R}^2 \to \mathbb{R}^2</span> 等距且 <span class="tex-math">T(P_1) = P_1</span>，<span class="tex-math">T(P_2) = P_2</span>，其中 <span class="tex-math">P_1 \neq P_2 \in \mathbb{R}^2</span>。则对任意在直线 <span class="tex-math">P_1 P_2</span> 上的点 <span class="tex-math">Q</span>，有 <span class="tex-math">T(Q) = Q</span>。</p>
<p>证：取 <span class="tex-math">\lambda \in \mathbb{R}</span> 使得 <span class="tex-math">\overrightarrow{OQ} = \lambda \overrightarrow{OP_1} + (1 - \lambda)\overrightarrow{OP_2}</span>，则由于 <span class="tex-math">T</span> 仿射，有 <span class="tex-math tex-display">\begin{align*}
  T(\overrightarrow{OQ}) = T(\lambda \overrightarrow{OP_1} + (1 - \lambda)\overrightarrow{OP_2})
  &amp;= \lambda T(\overrightarrow{OP_1}) + (1 - \lambda) T(\overrightarrow{OP_2}) \\
  &amp;= \lambda \overrightarrow{OP_1} + (1 - \lambda)\overrightarrow{OP_2} \\
  &amp;= \overrightarrow{OQ}. \tag*{$\square$}
\end{align*}</span></p>
<div class="minipage">
<p>由引理，<span class="tex-math">T</span> 在直线 <span class="tex-math">\overleftrightarrow{x_1 x_2}</span>、<span class="tex-math">\overleftrightarrow{x_1 x_3}</span>、<span class="tex-math">\overleftrightarrow{x_2 x_3}</span> 上均为恒等映射。</p>
<p>对任意不在这三条直线上的点 <span class="tex-math">x \in \mathbb{R}^2</span>，取直线 <span class="tex-math">l</span> 过 <span class="tex-math">x</span> 点，<span class="tex-math">l</span> 至少与 <span class="tex-math">\overleftrightarrow{x_1 x_2}</span>、<span class="tex-math">\overleftrightarrow{x_1 x_3}</span>、<span class="tex-math">\overleftrightarrow{x_2 x_3}</span> 中的两条有交点（设为 <span class="tex-math">P, Q</span>），则 <span class="tex-math">T(P) = P</span>，<span class="tex-math">T(Q) = Q</span>，再由引理得 <span class="tex-math">T</span> 在 <span class="tex-math">l = \overleftrightarrow{PQ}</span> 上为恒等映射，特别地 <span class="tex-math">T(x) = x</span>。 <span class="tex-math">\square</span></p>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/foundations-of-geometry/2023-fall-midterm-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{R}^2</span> 中三角形 <span class="tex-math">\triangle ABC</span> 与 <span class="tex-math">\triangle A'B'C'</span> 全等。证明：存在唯一的等距变换将 <span class="tex-math">\triangle ABC</span> 变为 <span class="tex-math">\triangle A'B'C'</span>。</p>
<p><strong>【解答】</strong> 存在性（略：先平移，再旋转（<span class="tex-math">+</span> 反射））。</p>
<p>唯一性：若 <span class="tex-math">T_1, T_2 \colon \mathbb{R}^2 \to \mathbb{R}^2</span> 均满足条件，则 <span class="tex-math">T_2^{-1} \circ T_1 \colon \mathbb{R}^2 \to \mathbb{R}^2</span> 将 <span class="tex-math">A</span>（<span class="tex-math">B, C</span>）映成 <span class="tex-math">A</span>（<span class="tex-math">B, C</span>）。故由题 1 知 <span class="tex-math">T_2^{-1} \circ T_1 = \mathrm{Id}</span>，故 <span class="tex-math">T_1 = T_2</span>。 <span class="tex-math">\square</span></p>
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
<p><strong>【解答】</strong> 2. <span class="tex-math tex-display">\begin{gather*}
  \|x - y + c\|^2 + \|y - x + c\|^2 = 2\|x - y\|^2 + 2\|c\|^2 \Longleftarrow \|\cdot\| \text{ 由内积诱导} \\
  \Downarrow \\
  \max\{\|x - y + c\|, \|y - x + c\|\} \ge \sqrt{\|x - y\|^2 + \|c\|^2} \qquad (\forall x, y \in E).
\end{gather*}</span> 令 <span class="tex-math">d = \sup\{\|x\| \mid x \in E\} &lt; +\infty</span>，则对任意 <span class="tex-math">x, y \in E</span> 有 <span class="tex-math">\|x - y\| \le \|x\| + \|y\| \le 2d</span>。 <span class="tex-math tex-display">\sqrt{\|x - y\|^2 + \|c\|^2} - \|x - y\|
  = \frac{c^2}{\sqrt{\|x - y\|^2 + \|c\|^2} + \|x - y\|}
  \ge \frac{c^2}{\sqrt{4d^2 + c^2} + 2d} \quad (\triangleq \delta).</span></p>
<p>3. 反例：</p>
<p><span class="tex-math">\|(x_1, x_2)\|_1 \triangleq |x_1| + |x_2|</span>，<span class="tex-math">E = \{(0, 0), (1, 1)\}</span>，<span class="tex-math">c = (-1, 1)</span>。</p>
<p><span class="tex-math">\|(x_1, x_2)\|_\infty \triangleq \max\{|x_1|, |x_2|\}</span>，<span class="tex-math">E = \{(0, 0), (1, 0)\}</span>，<span class="tex-math">c = \left(0, \dfrac{1}{2}\right)</span>。</p>
</div>

## 六、（10+5 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">X \subset \mathbb{R}^2</span> 是方程 <span class="tex-math">ax^2 + bxy + cy^2 + dx + ey + f = 0</span> 定义的零点集。其中 <span class="tex-math">a, b, c, d, e, f \in \mathbb{R}</span> 且 <span class="tex-math">abc \neq 0</span>。假设 <span class="tex-math">X</span> 非空也非单点集。证明：<span class="tex-math">X</span> 存在有理参数方程当且仅当 <span class="tex-math">X</span> 不是两条直线的并。</p>
<p>注：所谓有理参数方程指不全为常值的有理函数（多项式的商）<span class="tex-math">\varphi(t), \psi(t)</span> 使得 <span class="tex-math">(\varphi(t), \psi(t)) \in X</span> 对任意有定义的 <span class="tex-math">t \in \mathbb{R}</span> 成立。</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">F(x, y) = ax^2 + bxy + cy^2 + dx + ey + f</span>。存在刚体变换 <span class="tex-math">T \colon \mathbb{R}^2 \to \mathbb{R}^2</span> 使得 <span class="tex-math">F \circ T(x, y) = 0</span> 为以下型式：</p>
<table>
<tbody>
<tr>
<td style="text-align: left;"><span class="tex-math">\dfrac{x^2}{\alpha^2} + \dfrac{y^2}{\beta^2} = 1,\ \alpha, \beta \in \mathbb{R}</span></td>
<td style="text-align: left;">参数方程：<span class="tex-math">x(t) = \alpha \dfrac{t^2 - 1}{t^2 + 1},\ y(t) = \beta \dfrac{2t}{t^2 + 1},\ t \in \mathbb{R}</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">\dfrac{x^2}{\alpha^2} - \dfrac{y^2}{\beta^2} = 1,\ \alpha, \beta \in \mathbb{R}</span></td>
<td style="text-align: left;">参数方程：<span class="tex-math">x(t) = \alpha \dfrac{t^2 + 1}{t^2 - 1},\ y(t) = \beta \dfrac{2t}{t^2 - 1},\ t \in \mathbb{R}</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">\{y = kx\} \cup \{y = -kx\},\ 0 &lt; k \le 1</span></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">y = kx^2,\ k &gt; 0</span></td>
<td style="text-align: left;">参数方程：<span class="tex-math">x(t) = t,\ y(t) = kt^2,\ t \in \mathbb{R}</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">x^2 = 0</span></td>
<td style="text-align: left;">参数方程：<span class="tex-math">x(t) = 0,\ y(t) = t,\ t \in \mathbb{R}</span></td>
</tr>
</tbody>
</table>
<p>在类 、、、 中，<span class="tex-math">F \circ T\begin{pmatrix} x(t) \\ y(t) \end{pmatrix} = 0</span>，故 <span class="tex-math">T(x(t), y(t))</span> 是 <span class="tex-math">X</span> 的参数方程。</p>
<p>设 <span class="tex-math">T \colon \mathbb{R}^2 \to \mathbb{R}^2</span> 的矩阵表示为 <span class="tex-math">T\begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} a &amp; b \\ c &amp; d \end{pmatrix}\begin{pmatrix} x \\ y \end{pmatrix}</span>，则 <span class="tex-math tex-display">T(x(t), y(t)) = \begin{pmatrix} a &amp; b \\ c &amp; d \end{pmatrix}\begin{pmatrix} x(t) \\ y(t) \end{pmatrix} = \begin{pmatrix} a x(t) + b y(t) \\ c x(t) + d y(t) \end{pmatrix}</span> 是有理函数向量，故 <span class="tex-math">T(x(t), y(t))</span> 是 、、、 情形 <span class="tex-math">X</span> 的有理参数方程。</p>
<p>下证  情形不存在参数方程。不然，<span class="tex-math">\{y = kx\} \cup \{y = -kx\}</span> 存在有理参数方程 <span class="tex-math">x(t), y(t)</span>。由参数方程定义，存在无穷多 <span class="tex-math">t</span> 使得 <span class="tex-math">y(t) = kx(t)</span>，故（由于 <span class="tex-math">y(t), x(t)</span> 均为有理函数）<span class="tex-math">y(t) = kx(t)</span>，<span class="tex-math">\forall t \in \mathbb{R}</span>。同理 <span class="tex-math">y(t) = -kx(t)</span>，<span class="tex-math">\forall t \in \mathbb{R}</span>。矛盾！故  不存在参数方程。 <span class="tex-math">\square</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>附加题：证明方程 <span class="tex-math">4z^2 = 3x^2 - 26xy + 16y^2</span> 存在无穷多整数解。（原卷印作 <span class="tex-math">5z^2</span>，考场手写更正为 <span class="tex-math">4z^2</span>。）</p>
<p><strong>【解答】</strong> 方程 <span class="tex-math">\iff \left(2\dfrac{x}{z} - 5\dfrac{y}{z}\right)^2 - \left(\dfrac{x}{z} + 3\dfrac{y}{z}\right)^2 = 4</span>，利用参数化。</p>
</dd>
</dl>
</div>
