---
title: "2020 年秋季学期代数学期中试卷"
---

# 2020 年秋季学期代数学期中试卷

<div class="exam-links">

[下载 PDF（62 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/algebra/pdf/2020-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/algebra/latex/2020-fall-midterm/2020-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<div class="center">
<p>（本试卷中 <span class="tex-math">R</span> 表示含幺交换环）<br />
<span class="exam-note">（注：授课教师：刘永强；整理：周佳诺）</span></p>
</div>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求出 PID 上的所有有限生成投射模、内射模和平坦模并证明。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">R = \mathbb{Z}_6</span>，<span class="tex-math">R</span> 的理想 <span class="tex-math">I = (3)</span> 作为 <span class="tex-math">R</span>-模是投射、内射、平坦的吗？证明你的结论。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设有 <span class="tex-math">R</span>-模组成的交换图： <span class="tex-math tex-display"><span class="tikz-fig"><img src="/assets/math/algebra/2020-fall-midterm-fig-01.svg" alt="图 1" loading="lazy" /></span></span> 其中每行每列都正合。证明 <span class="tex-math">A'' \to B''</span> 为单射。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">R</span> 为 PID，<span class="tex-math">M</span> 为有限生成 <span class="tex-math">R</span>-模，证明对于任意素理想 <span class="tex-math">P</span><span class="exam-errata">（勘误：此处 <span class="tex-math">P</span> 应为非零素理想；若 <span class="tex-math">P=(0)</span>，则 <span class="tex-math">P^n M=0</span> 且 <span class="tex-math">R/P</span> 未必为域）</span>有 <span class="tex-math tex-display">\operatorname{rank}(M) = \lim_{n \to \infty} \mathrm{d}_P(P^n M)</span> （注：<span class="tex-math">\mathrm{d}_P(M) = \dim_{R/P}(M/PM)</span>）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathsf{C}</span> 为范畴，<span class="tex-math">f, g \colon X \to Y</span> 为两个态射。称态射 <span class="tex-math">h \colon H \to X</span> 为 <span class="tex-math">f</span> 和 <span class="tex-math">g</span> 的 equalizer，如果 <span class="tex-math">fh = gh</span> 且对任意满足 <span class="tex-math">fu = gu</span> 的态射 <span class="tex-math">u \colon U \to X</span>，唯一存在态射 <span class="tex-math">s \colon U \to H</span> 使得 <span class="tex-math">u = hs</span>。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>证明如果 equalizer 存在则在相差一个同构的意义下唯一。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>证明 equalizer 必为单射。</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">R = k[x, y]</span>，其中 <span class="tex-math">k</span> 为交换环。设有 <span class="tex-math">R</span>-模 <span class="tex-math">M_1 = k[x, y, y^{-1}]/k[x, y]</span> 和 <span class="tex-math">M_2 = k[x, y, x^{-1}]/k[x, y]</span>。设 <span class="tex-math">M = M_1 \oplus M_2</span>，证明 <span class="tex-math tex-display">M \otimes_R M \otimes_R M = 0.</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>设 <span class="tex-math">A = \{(1, n), (n, 1), (n, n)\} \subset \mathbb{Z}^2</span>，<span class="tex-math">M</span> 为 <span class="tex-math">A</span> 生成的 <span class="tex-math">\mathbb{Z}^2</span> 的子 <span class="tex-math">\mathbb{Z}</span>-模。证明 <span class="tex-math">M</span> 是自由 <span class="tex-math">\mathbb{Z}</span>-模，<span class="tex-math">\mathbb{Z}^2/M = \mathbb{Z}_{n-1}</span>，且不能在 <span class="tex-math">A</span> 中选取 <span class="tex-math">M</span> 的一组基。<span class="exam-errata">（勘误：原文未注明整数 <span class="tex-math">n</span> 的范围；如 <span class="tex-math">n=0</span> 或 <span class="tex-math">n=\pm 1</span> 时可在 <span class="tex-math">A</span> 中选取 <span class="tex-math">M</span> 的一组基，应限定 <span class="tex-math">n \ge 2</span> 等）</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>设 <span class="tex-math">M</span> 是有限生成 <span class="tex-math">R</span>-模，<span class="tex-math">f \colon R^m \to M</span> 为满射。证明 <span class="tex-math">\ker(f)</span> 是有限生成 <span class="tex-math">R</span>-模。<span class="exam-errata">（勘误：原卷将第一处“有限生成”划去并手写批注为 finitely-presented（即有限表示：<span class="tex-math">R^n \to R^m \to M \to 0</span>）；一般非 Noether 环下仅假设有限生成时结论不成立）</span></p>
</dd>
</dl>
</div>
