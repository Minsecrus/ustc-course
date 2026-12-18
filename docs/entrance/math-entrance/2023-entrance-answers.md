---
title: "2023 年新生入学考试（数学）试卷参考解答"
---

# 2023 年新生入学考试（数学）试卷参考解答

<div class="exam-links">

阅读：[试题](/entrance/math-entrance/2023-entrance) / **答案** / [试题+答案](/entrance/math-entrance/2023-entrance-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/entrance/math-entrance/pdf/2023-entrance-answers.pdf) · [⬇️ 下载 PDF（83 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/entrance/math-entrance/pdf/2023-entrance-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/entrance/math-entrance/latex/2023-entrance/2023-entrance.tex)

</div>

### 一、填空题（每空 5 分，共 40 分．结果须化简，写在答题纸上．）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\left\{0,\, \dfrac{4}{3}\right\}</span>．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">(1, 0)</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">196</span>．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">1 + \sqrt[3]{x - 1}</span>．</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">4.42</span>．</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><span class="tex-math">1</span>．</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p><span class="tex-math">\dfrac{12}{7}</span>．</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p><span class="tex-math">\dfrac{1}{12}</span>．（原答案印作 <span class="tex-math">\cancel{\dfrac{7}{12}}</span>，已手写更正为 <span class="tex-math">\dfrac{1}{12}</span>．）</p>
</dd>
</dl>
</div>

### 二、解答题（每题 20 分，共 60 分．须写出必要的计算和证明过程．）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>9.</span></dt>
<dd>
<p>设 <span class="tex-math">P = (2\cos\theta, 2\sin\theta)</span>，则 <span class="tex-math">L : y = \dfrac{1 - 2\cos\theta}{2\sin\theta}(x - 2\cos\theta) + 2\sin\theta</span>．（6分）</p>
<p>化简得 <span class="tex-math">(x + 1)\cos\theta + y\sin\theta = \dfrac{x}{2} + 2</span>．</p>
<p>故 <span class="tex-math">(x + 1)^2 + y^2 \geqslant \left(\dfrac{x}{2} + 2\right)^2</span>，并且等号可取到．（8分）</p>
<p><span class="tex-math">L</span> 扫过的圆内区域 <span class="tex-math">\Sigma = \left\{(x, y) \;\middle|\; x^2 + y^2 \leqslant 4 \;\text{且}\; \dfrac{x^2}{4} + \dfrac{y^2}{3} \geqslant 1\right\}</span>，</p>
<p>其面积 <span class="tex-math">= (4 - 2\sqrt{3})\pi</span>．（6分）</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>(i) <span class="tex-math">\dfrac{a_{n+1}}{a_n} = \dfrac{2n + 1}{2n + 2} &lt; 1</span>．故 <span class="tex-math">\{a_n\}</span> 单调递减．（5分）</p>
<p>(ii) 熟知 <span class="tex-math">\mathrm{e}^x \geqslant 1 + x</span> 对 <span class="tex-math">x \in \mathbb{R}</span> 恒成立．（5分）</p>
<p>故 <span class="tex-math">a_n = \displaystyle\prod_{k=1}^n \dfrac{2k - 1}{2k} \leqslant \prod_{k=1}^n \mathrm{e}^{-\frac{1}{2k}} = \mathrm{e}^{-\frac{1}{2} S_n}</span>，其中 <span class="tex-math">S_n = \displaystyle\sum_{k=1}^n \dfrac{1}{k}</span>．（5分）</p>
<p>设 <span class="tex-math">n = 2^m</span>，<span class="tex-math">m \in \mathbb{N}</span>，则 <span class="tex-math">S_n \geqslant 1 + \displaystyle\sum_{k=1}^m \dfrac{2^{k-1}}{2^k} = 1 + \dfrac{m}{2}</span>．当 <span class="tex-math">m &gt; 4|\ln\varepsilon|</span> 时，<span class="tex-math">a_n &lt; \varepsilon</span>．（5分）</p>
<p><strong>笔者注</strong>（第 (ii) 问的另一证法）：设 <span class="tex-math">a_n = 4^{-n} C_{2n}^n</span>，证明：对任意 <span class="tex-math">\varepsilon&gt; 0</span>，存在正整数 <span class="tex-math">n</span>，使得 <span class="tex-math">a_n &lt; \varepsilon</span>．（实际上是证明 <span class="tex-math">\lim\limits_{n \to \infty} a_n = 0</span>）</p>
<p><strong>证明：</strong>直接计算可得 <span class="tex-math tex-display">\frac{a_n}{a_{n+1}}
  = 4 \cdot \frac{\frac{(2n)!}{n!\, n!}}{\frac{(2n+2)!}{(n+1)!\,(n+1)!}}
  = \frac{(n+1)^2}{\left(n + \frac{1}{2}\right)(n+1)}
  = \frac{n+1}{n + \frac{1}{2}}
  \geqslant \sqrt{\frac{n+2}{n+1}}.</span> 左右两边对 <span class="tex-math">n</span> 求乘积可得：<span class="tex-math">a_n \leqslant a_1 \cdot \sqrt{\dfrac{2}{n+2}} \to 0</span> as <span class="tex-math">n \to +\infty</span>．</p>
</dd>
<dt><span>11.</span></dt>
<dd>
<p>对 <span class="tex-math">n</span> 归纳证明 <span class="tex-math">f(x_1, \cdots, x_n) = \displaystyle\sum_{i,j=1}^n \bigl(|x_i + x_j| - |x_i - x_j|\bigr) \geqslant 0</span> 恒成立．</p>
<p>不妨设 <span class="tex-math">|x_1| \leqslant \cdots \leqslant |x_n|</span>．当 <span class="tex-math">n = 1</span> 时，结论显然成立．当 <span class="tex-math">n \geqslant 2</span> 时，</p>
<p><span class="tex-math">f(x_1, \cdots, x_n) = \displaystyle\sum_{i,j=1}^n 2\min(|x_i|, |x_j|)\operatorname{sgn}(x_i x_j)</span>，其中 <span class="tex-math">\operatorname{sgn}(x) = \begin{cases} -1, &amp; x &lt; 0, \\ 0, &amp; x = 0, \\ 1, &amp; x &gt; 0. \end{cases}</span>（6分）</p>
<p>若 <span class="tex-math">x_1 = 0</span>，则 <span class="tex-math">f(x_1, \cdots, x_n) = f(x_2, \cdots, x_n)</span>．根据归纳假设，结论成立．（2分）</p>
<p>若 <span class="tex-math">x_1 \neq 0</span>，令 <span class="tex-math">y_i = \begin{cases} x_i + x_1, &amp; x_i x_1 &lt; 0, \\ x_i - x_1, &amp; x_i x_1 &gt; 0, \end{cases}</span> 得 <span class="tex-math">y_1 = 0</span>，<span class="tex-math">x_i y_i \geqslant 0</span>，<span class="tex-math">|x_i| = |y_i| + |x_1|</span>．（4分）</p>
<p>则 <span class="tex-math">f(x_1, \cdots, x_n) = f(y_1, \cdots, y_n) + 2|x_1|\displaystyle\sum_{i,j=1}^n \operatorname{sgn}(x_i x_j) = f(y_2, \cdots, y_n) + 2|x_1|(p - q)^2</span>，</p>
<p>其中 <span class="tex-math">p, q</span> 分别是 <span class="tex-math">x_1, \cdots, x_n</span> 中的正数和负数个数．（6分）</p>
<p>根据归纳假设，<span class="tex-math">f(x_1, \cdots, x_n) \geqslant 0</span>．（2分）</p>
<p><strong>笔者注</strong>（另外两种证法）：</p>
<p><strong>证明 1：</strong>注意到，对实数 <span class="tex-math">a</span> 有 <span class="tex-math tex-display">|a| = \frac{1}{\pi} \int_{-\infty}^{+\infty} \frac{1 - \cos(at)}{t^2} \,\mathrm{d}t.</span> 因此， <span class="tex-math tex-display">\begin{align*}
  &amp;\sum_{i,j=1}^n \bigl(|x_i + x_j| - |x_i - x_j|\bigr) \\
  ={}&amp; \sum_{i,j=1}^n \frac{2}{\pi} \int_{0}^{+\infty} \frac{\cos\bigl((x_i - x_j)t\bigr) - \cos\bigl((x_i + x_j)t\bigr)}{t^2} \,\mathrm{d}t \\
  ={}&amp; \frac{4}{\pi} \int_{0}^{+\infty} \sum_{i,j=1}^n \frac{\sin(x_i t)\sin(x_j t)}{t^2} \,\mathrm{d}t \\
  ={}&amp; \frac{4}{\pi} \int_{0}^{+\infty} \frac{\left(\displaystyle\sum_{i=1}^n \sin(x_i t)\right)^2}{t^2} \,\mathrm{d}t \geqslant 0.
\end{align*}</span></p>
<p>此题的背景是：设 <span class="tex-math">X, Y</span> 是独立、同分布、期望有限的随机变量，则 <span class="tex-math tex-display">\mathbb{E}[|X + Y|] \geqslant \mathbb{E}[|X - Y|].</span> 此题的不等式，对应的是 <span class="tex-math">X, Y</span> 服从 <span class="tex-math">\{x_1, \cdots, x_n\}</span> 上的均匀分布．因此上述不等式取等号，当且仅当 <span class="tex-math">\forall t</span>，<span class="tex-math">\mathbb{E}[\sin(tX)] = 0</span>，即 <span class="tex-math">X</span> 的特征函数 <span class="tex-math">\varphi(t) := \mathbb{E}[\mathrm{e}^{\mathrm{i}t X}]</span> 为实值，这对应着 <span class="tex-math">X</span> 与 <span class="tex-math">-X</span> 同分布．</p>
<p>上面用到的积分引理可以作变量替换 <span class="tex-math">s = at</span> 之后用对称性证明．</p>
<p>那么，如何不利用那个积分恒等式证明呢？实际上只需要用到数学期望的积分表示（实际上是实分析里面积分的分布函数表示的一个变种）．</p>
<p>今假设 <span class="tex-math">X, Y</span> 是独立、同分布、期望有限的随机变量，服从 <span class="tex-math">\{x_1, \cdots, x_n\}</span> 上的均匀分布，令 <span class="tex-math">f(x, y) = |x + y| - |x - y|</span>．根据数学期望公式有：对随机变量 <span class="tex-math">Z</span>，成立 <span class="tex-math tex-display">\mathbb{E}[Z] = \int_0^{\infty} \bigl(\mathbb{P}(Z \geqslant a) - \mathbb{P}(Z \leqslant -a)\bigr) \,\mathrm{d}a.</span> 现在只需考虑：对给定的 <span class="tex-math">a &gt; 0</span>，何时 <span class="tex-math">f(X, Y) \geqslant a</span>，何时 <span class="tex-math">f(X, Y) \leqslant -a</span>．这可以通过画图或者解不等式直接完成．最后得到的结果应为 <span class="tex-math tex-display">\begin{align*}
  \mathbb{P}(f(X, Y) \geqslant a)
  &amp;= \mathbb{P}\!\left(X \geqslant \frac{a}{2}\right)\mathbb{P}\!\left(Y \geqslant \frac{a}{2}\right)
   + \mathbb{P}\!\left(X \leqslant -\frac{a}{2}\right)\mathbb{P}\!\left(Y \leqslant -\frac{a}{2}\right) \\
  &amp;= \mathbb{P}\!\left(X \geqslant \frac{a}{2}\right)^2 + \mathbb{P}\!\left(X \leqslant -\frac{a}{2}\right)^2, \\[4pt]
  \mathbb{P}(f(X, Y) \leqslant -a)
  &amp;= \mathbb{P}\!\left(X \geqslant \frac{a}{2}\right)\mathbb{P}\!\left(Y \leqslant -\frac{a}{2}\right)
   + \mathbb{P}\!\left(X \leqslant -\frac{a}{2}\right)\mathbb{P}\!\left(Y \geqslant \frac{a}{2}\right) \\
  &amp;= 2\mathbb{P}\!\left(X \geqslant \frac{a}{2}\right)\mathbb{P}\!\left(X \leqslant -\frac{a}{2}\right).
\end{align*}</span> 所以被积函数 <span class="tex-math tex-display">\mathbb{P}(f(X, Y) \geqslant a) - \mathbb{P}(f(X, Y) \leqslant -a)
  = \left(\mathbb{P}\!\left(X \geqslant \frac{a}{2}\right) - \mathbb{P}\!\left(X \leqslant -\frac{a}{2}\right)\right)^2 \geqslant 0.</span> 同样可以看出，取等条件即为：对任意 <span class="tex-math">a &gt; 0</span>，有 <span class="tex-math">\mathbb{P}\!\left(X \geqslant \dfrac{a}{2}\right) = \mathbb{P}\!\left(X \leqslant -\dfrac{a}{2}\right)</span>，即 <span class="tex-math">X</span> 和 <span class="tex-math">-X</span> 同分布．</p>
</dd>
</dl>
</div>
