---
title: "2014 年新生入学考试（数学）试卷及参考解答"
---

# 2014 年新生入学考试（数学）试卷及参考解答

<div class="exam-links">

阅读：[试题](/entrance/math-entrance/2014-entrance) / [答案](/entrance/math-entrance/2014-entrance-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/entrance/math-entrance/pdf/2014-entrance-with-answers.pdf) · [⬇️ 下载 PDF（71 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/entrance/math-entrance/pdf/2014-entrance-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/entrance/math-entrance/latex/2014-entrance/2014-entrance.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/entrance/math-entrance/raw/2014-entrance-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/entrance/math-entrance/raw/2014-entrance-2.pdf)

</div>

## 一、填空题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">y = \cos(\pi x),\, x \in (2013, 2014]</span> 的原函数是？</p>
<p><strong>【解答】</strong> <span class="tex-math">y = \dfrac{1}{\pi}\sin(\pi x) + C\ (x \in (2013, 2014])</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>某空间几何体展开如下，问有多少条棱？</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/entrance/math-entrance/2014-entrance-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
<p><span>第2题图，来自贴吧</span></p>
</div>
<p><strong>【解答】</strong> <span class="tex-math">36</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>除去 <span class="tex-math">x = 1</span> 之外，问圆 <span class="tex-math">x^2 + y^2 = 1</span>，<span class="tex-math">(x - 2)^2 + (y - 3)^2 = 1</span> 的公切线方程是？</p>
<p><strong>【解答】</strong> <span class="tex-math">y = \dfrac{3}{2}x \pm \dfrac{\sqrt{13}}{2},\quad y = \dfrac{5}{12}x + \dfrac{13}{12}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>今有三个样本点：<span class="tex-math">x = 1.0, y = 0.9;\ x = 2.0, y = 1,9</span>（原文如此）；<span class="tex-math">x = 3.0, y = 3.2</span>，问它们的回归直线方程是？</p>
<p><strong>【解答】</strong> <span class="tex-math">y = 1.15x - 0.3</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">y = \sin(wx + \phi),\ y = \sin\left(2x + \dfrac{\pi}{3}\right)</span> 图像关于 <span class="tex-math">x = -1</span> 对称，问所有可能的 <span class="tex-math">\phi \in (0, 2\pi)</span> 是？</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{7\pi}{3} - 4</span> 或 <span class="tex-math">4 + \dfrac{2\pi}{3}</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>向量 <span class="tex-math">v = (1, 2)</span> 绕点 <span class="tex-math">(1, 1)</span> 顺时针旋转 <span class="tex-math">45</span> 度所得向量是？</p>
<p><strong>【解答】</strong> 向量 <span class="tex-math">\left(\dfrac{3\sqrt{2}}{2}, \dfrac{\sqrt{2}}{2}\right)</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>不等式 <span class="tex-math">|2x - y| + |x - 2y| \le 3</span> 表示的平面区域面积是？</p>
<p><strong>【解答】</strong> <span class="tex-math">6</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>设离散型随机变量 <span class="tex-math">\zeta</span> 满足数学期望 <span class="tex-math">\mathbb{E}(\zeta) = 1</span>，方差 <span class="tex-math">D(\zeta) = 2</span>，问 <span class="tex-math">\mathbb{E}(\zeta^2) = ?</span></p>
<p><strong>【解答】</strong> <span class="tex-math">3</span></p>
</dd>
</dl>
</div>

## 二、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>9.</span></dt>
<dd>
<p>设圆 <span class="tex-math">C : x^2 - 2x + y^2 - 2y + 1 = 0</span> 内位于直线 <span class="tex-math">L : y = x\tan\theta</span> 下方的面积是 <span class="tex-math">S(\theta),\ \theta \in \left(0, \dfrac{\pi}{2}\right)</span>。求 <span class="tex-math">S(\theta)</span> 的解析式，说明 <span class="tex-math">S(\theta),\, S'(\theta)</span> 的单调性，作 <span class="tex-math">S(\theta)</span> 草图。</p>
<p><strong>【解答】</strong> 【答案很可能有误】 <span class="tex-math tex-display">\begin{align*}
S(\theta) &amp;= \arccos\sqrt{2}\sin\left(\frac{\pi}{4} - \theta\right) - \sqrt{2}\sin\left(\frac{\pi}{4} - \theta\right)\sqrt{\sin 2\theta} \\
S'(\theta) &amp;= \frac{\sin\theta + \cos\theta + \cos 2\theta(\sin\theta - \cos\theta)}{\sqrt{\sin 2\theta}} + \sqrt{\sin 2\theta}(\cos\theta + \sin\theta)
\end{align*}</span> 画图：我放弃</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>证明椭圆的光学性质，即从一个焦点发出的光线，经椭圆边界反射之后，必然通过另一个焦点。</p>
<p><strong>【解答】</strong> 由于光总沿着最短路传播，且椭圆上任意一点 <span class="tex-math">P</span> 满足 <span class="tex-math">\overline{PF_1} + \overline{PF_2} = 2a</span>，所以每个点都有成为候选点的能力。</p>
<p>一个候选点可以成为真正的反射点，当且仅当把 <span class="tex-math">F_1P</span> 与 <span class="tex-math">PF_2</span> 当成入射光线和出射光线，构成的反射面（线）是椭圆的切线。</p>
<p>由于椭圆的切线上的点 <span class="tex-math">Q</span> 满足 <span class="tex-math">F_1Q + F_2Q &gt; 2a</span>，所以均不可能成为候选点；若构成的反射面（线）不是椭圆的切线，则存在点 <span class="tex-math">Q</span> 满足 <span class="tex-math">F_1Q + F_2Q &lt; 2a</span>，矛盾。</p>
</dd>
<dt><span>11.</span></dt>
<dd>
<p>初始时，甲盒子里有 <span class="tex-math">5</span> 个红球，乙盒子里面有 <span class="tex-math">5</span> 个白球。每次操作从甲乙两盒中同时分别取出一个球，并放入另一个盒子。<span class="tex-math">n</span> 次操作后，设甲中有 <span class="tex-math">X_n</span> 个红球，问 <span class="tex-math">X_1,\, X_2,\, \lim_{n \to +\infty} X_n</span> 分布列、数学期望。并探究 <span class="tex-math">X_n</span> 分布列、数学期望的求法。</p>
<p><strong>【解答】</strong> <span class="tex-math">E(F_1) = 4</span>（原文如此，题干记作 <span class="tex-math">X_n</span>，下同）</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">c</span></th>
<th style="text-align: center;"><span class="tex-math">0</span></th>
<th style="text-align: center;"><span class="tex-math">1</span></th>
<th style="text-align: center;"><span class="tex-math">2</span></th>
<th style="text-align: center;"><span class="tex-math">3</span></th>
<th style="text-align: center;"><span class="tex-math">4</span></th>
<th style="text-align: center;"><span class="tex-math">5</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">P(F_1 = c)</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"><span class="tex-math">1</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
</tr>
</tbody>
</table>
</div>
<div class="minipage">
<p><span class="tex-math">E(F_2) = 3.2</span></p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">c</span></th>
<th style="text-align: center;"><span class="tex-math">0</span></th>
<th style="text-align: center;"><span class="tex-math">1</span></th>
<th style="text-align: center;"><span class="tex-math">2</span></th>
<th style="text-align: center;"><span class="tex-math">3</span></th>
<th style="text-align: center;"><span class="tex-math">4</span></th>
<th style="text-align: center;"><span class="tex-math">5</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">P(F_1) = c</span>（原文如此）</td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"><span class="tex-math">0.64</span></td>
<td style="text-align: center;"><span class="tex-math">0.32</span></td>
<td style="text-align: center;"><span class="tex-math">0.04\text{oo}</span>（原文如此）</td>
</tr>
</tbody>
</table>
</div>
</div>
<div class="minipage">
<p><span class="tex-math">\lim\limits_{n \to +\infty} E(F_n) = 2.5</span></p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">c</span></th>
<th style="text-align: center;"><span class="tex-math">0</span></th>
<th style="text-align: center;"><span class="tex-math">1</span></th>
<th style="text-align: center;"><span class="tex-math">2</span></th>
<th style="text-align: center;"><span class="tex-math">3</span></th>
<th style="text-align: center;"><span class="tex-math">4</span></th>
<th style="text-align: center;"><span class="tex-math">5</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">\lim\limits_{n \to +\infty} P(F_n = c)</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"><span class="tex-math">0.5</span></td>
<td style="text-align: center;"><span class="tex-math">0.5</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
</tr>
</tbody>
</table>
</div>
</div>
<p>求法：记 <span class="tex-math">f_{n,c} = P(F_n = c)</span>，并定义 <span class="tex-math">f_{n,0} = f_{n,6} = 0</span>，则有 <span class="tex-math tex-display">f_{n,c} = \frac{(c+1)^2}{25} f_{n,c+1} + \frac{(n-(c-1))^2}{25} f_{n,c-1} + \frac{2c(n-c)}{25} f_{n,c}\quad (1 \le c \le 5)</span> （原文如此）</p>
</dd>
</dl>
</div>
