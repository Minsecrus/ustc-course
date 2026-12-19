---
title: "2021 年秋季学期线性代数 B2 期末试卷"
---

# 2021 年秋季学期线性代数 B2 期末试卷

<div class="exam-links">

**试题** / [答案](/math/linear-algebra-b2/2021-fall-final-answers) / [试题+答案](/math/linear-algebra-b2/2021-fall-final-with-answers) · [下载 PDF（50 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b2/pdf/2021-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b2/latex/2021-fall-final/2021-fall-final.tex)

</div>

## 一、填空题（30 分，每空 5 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设矩阵 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 0 &amp; 1 \\ 0 &amp; 1 &amp; 0 \\ 0 &amp; 0 &amp; 1 \end{pmatrix}</span>. 则 <span class="tex-math">A</span> 的 Jordan 标准形是 <span class="blank"></span>，<span class="tex-math">A</span> 的最小多项式是 <span class="blank"></span>，<span class="tex-math">A</span> 的奇异值是 <span class="blank"></span>. <span class="tex-math">\mathbb{R}^3</span> 上的线性变换 <span class="tex-math">\mathcal{A}: x \to Ax</span> 的二维不变子空间为 <span class="blank"></span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>在四维欧式空间 <span class="tex-math">\mathbb{R}^4</span> 中，<span class="tex-math">W</span> 是由 <span class="tex-math">\alpha_1 = (1, 0, 1, 0)</span> 与 <span class="tex-math">\alpha_2 = (0, 1, 0, 1)</span> 生成的子空间。向量 <span class="tex-math">\alpha = (1, 1, -1, -1)</span> 在 <span class="tex-math">W</span> 中的正交投影向量 <span class="tex-math">\beta</span>（即满足 <span class="tex-math">\alpha - \beta \in W^\perp</span> 且在 <span class="tex-math">W</span> 中的向量 <span class="tex-math">\beta</span>）是 <span class="blank"></span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>复方阵 <span class="tex-math">A = \begin{pmatrix} 0 &amp; i &amp; 1 \\ -i &amp; 0 &amp; i \\ 1 &amp; -i &amp; 0 \end{pmatrix}</span> 的酉相似标准形为 <span class="blank"></span>.</p>
</dd>
</dl>
</div>

## 二、（15 分）

<div class="exam-body" v-pre>
<p>给定数域 <span class="tex-math">\mathbb{F}</span> 上的 <span class="tex-math">n</span> 阶方阵 <span class="tex-math">A</span>，定义 <span class="tex-math">V = \mathbb{F}^{n\times n}</span> 上的线性变换 <span class="tex-math">\mathcal{A}: X \to AX - XA</span>. 如果 <span class="tex-math">A</span> 可以对角化，<span class="tex-math">\mathcal{A}</span> 是否也可以对角化？请说明理由。</p>
</div>

## 三、（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A</span> 为 <span class="tex-math">n</span> 阶复方阵，<span class="tex-math">k</span> 为正整数。用 Jordan 标准形证明： <span class="tex-math tex-display">\operatorname{rank}A^k - \operatorname{rank}A^{k+1} \ge \operatorname{rank}A^{k+1} - \operatorname{rank}A^{k+2}.</span></p>
</div>

## 四、（15 分）

<div class="exam-body" v-pre>
<p>设矩阵 <span class="tex-math">A = {\begin{pmatrix} \frac{2}{3} &amp; \frac{2}{3} &amp; -\frac{1}{3} \\ \frac{2}{3} &amp; -\frac{1}{3} &amp; \frac{2}{3} \\ \frac{1}{3} &amp; -\frac{2}{3} &amp; -\frac{2}{3} \end{pmatrix}}</span>.</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求矩阵 <span class="tex-math">A</span> 的正交相似标准形.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{R}^3</span> 上的线性变换 <span class="tex-math">\mathcal{A}: x \to Ax \in \mathbb{R}^3</span>. 证明：<span class="tex-math">\mathcal{A}</span> 是绕过原点的直线 <span class="tex-math">l</span> 的旋转变换，并求变换的轴 <span class="tex-math">l</span> 及旋转角度 <span class="tex-math">\theta</span>.</p>
</dd>
</dl>
</div>

## 五、（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\mathcal{A}</span> 是有限维欧式空间 <span class="tex-math">V</span> 上的线性变换。证明： <span class="tex-math tex-display">V = \operatorname{Im}\mathcal{A} \oplus \operatorname{Ker}\mathcal{A}.</span></p>
</div>

## 六、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A, B</span> 为同阶实对称方阵，且 <span class="tex-math">A \ge B \ge 0</span>（即 <span class="tex-math">A \ge 0,\ B \ge 0</span> 且 <span class="tex-math">B - A \ge 0</span><span class="exam-errata">（勘误：应为 <span class="tex-math">A - B \ge 0</span>）</span>）. 证明：<span class="tex-math">\sqrt{A} \ge \sqrt{B}</span>.</p>
</div>
