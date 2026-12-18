---
title: "2025 年春季学期概率论期末试卷"
---

# 2025 年春季学期概率论期末试卷

<div class="exam-links">

[下载 PDF（76 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-sms/pdf/2025-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-sms/latex/2025-spring-final/2025-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>符号说明：</strong><span class="tex-math">X_n \xrightarrow{D} X</span> 表示依分布收敛，<span class="tex-math">X_n \xrightarrow{a.s.} X</span> 表示几乎处处收敛。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>(25分)</strong> 经典 <span class="tex-math">d</span> 维热方程 <span class="tex-math tex-display">\frac{\partial u}{\partial t} = \frac{1}{2}\Delta u, \qquad \Delta = \sum_{i=1}^d \frac{\partial^2}{\partial x_i^2},</span> 以有界连续函数 <span class="tex-math">f(\mathbf{x})</span> 为初始条件 <span class="tex-math">u(\mathbf{x},0)=f(\mathbf{x})</span> 的解可表示为 <span class="tex-math tex-display">u(\mathbf{x},t) = \int_{\mathbb{R}^d} p_t(\mathbf{x}-\mathbf{y})f(\mathbf{y})\,d\mathbf{y}, \qquad p_t(\mathbf{x}) = \frac{1}{(\sqrt{2\pi t})^d} e^{-\frac{\|\mathbf{x}\|^2}{2t}},</span> 其中 <span class="tex-math">\|\mathbf{x}\|^2 = x_1^2 + \cdots + x_d^2</span>。</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>写出两个涉及到的概率论概念，并明确指出其在上面材料中的具体体现。</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>若 <span class="tex-math">\mathbf{X},\mathbf{Y}</span> 为两个 <span class="tex-math">d</span> 维随机向量，联合密度为 <span class="tex-math tex-display">f(\mathbf{x},\mathbf{y}) = p_s(\mathbf{x})p_{t-s}(\mathbf{y}-\mathbf{x}), \qquad \mathbf{x},\mathbf{y}\in\mathbb{R}^d,</span> 这里常量 <span class="tex-math">t&gt;s&gt;0</span>。求其内积的数学期望 <span class="tex-math">\mathbb{E}[\mathbf{X}\cdot\mathbf{Y}]</span>。</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>当维数 <span class="tex-math">d=1</span> 时计算条件期望 <span class="tex-math">\mathbb{E}[\mathbf{Y}|\mathbf{X}]</span>。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>(15分)</strong> 设 <span class="tex-math">X_1,\cdots,X_n</span> 独立同分布，记 <span class="tex-math">S_n = X_1 + \cdots + X_n</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若矩母函数 <span class="tex-math">M(t)=\mathbb{E}[e^{tX_1}]</span> 存在，证明尾概率估计 <span class="tex-math tex-display">\mathbb{P}(X_1\ge a) \le \inf_{t&gt;0}\big\{e^{-at}M(t)\big\}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">\mathbb{P}(X_1=1)=\mathbb{P}(X_1=-1)=\frac{1}{2}</span>，试证明：对任意 <span class="tex-math">a&gt;0</span> 均有 <span class="tex-math tex-display">\mathbb{P}(S_n\ge a) \le e^{-\frac{a^2}{2n}}.</span></p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>(20分)</strong> 随机变量 <span class="tex-math">X</span> 与 <span class="tex-math">Y</span> 的全变差距离定义为 <span class="tex-math tex-display">d_{TV}(X,Y) = \sup_{h:\,\|h\|_\infty \le 1}\big|\mathbb{E}[h(X)] - \mathbb{E}[h(Y)]\big|,</span> 这里上确界对所有满足 <span class="tex-math">\|h\|_\infty := \sup_{x\in\mathbb{R}}|h(x)| \le 1</span> 的可测函数。</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>证明 <span class="tex-math">d_{TV}(X_n,X)\to 0</span> 蕴含 <span class="tex-math">X_n \xrightarrow{D} X</span>。</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>取 <span class="tex-math">X_n</span> 为 <span class="tex-math">\{1/n,2/n,\dots,n/n\}</span> 上均匀分布，<span class="tex-math">X</span> 为 <span class="tex-math">(0,1]</span> 上均匀分布，证明此时 <span class="tex-math">X_n \xrightarrow{D} X</span>，但 <span class="tex-math">d_{TV}(X_n,X)\to 0</span> 不成立。</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>当 <span class="tex-math">X,Y</span> 有密度 <span class="tex-math">f,g</span> 时，证明 <span class="tex-math tex-display">d_{TV}(X,Y) = \int_{-\infty}^{\infty} |f-g|\,dx = 2\sup_{B\subset\mathbb{R}}\big|\mathbb{P}(X\in B)-\mathbb{P}(Y\in B)\big|.</span></p>
</dd>
</dl>
<p>这里上确界对所有 Borel 集。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>(20分)</strong> 非常值的随机变量 <span class="tex-math">X_n</span> 取值 <span class="tex-math">\{0,1,\dots,n\}</span>，母函数 <span class="tex-math">G(z)=\mathbb{E}[z^{X_n}]</span> 为 <span class="tex-math">n</span> 次多项式且所有零点均为负数，记 <span class="tex-math tex-display">X_n^* := \frac{X_n - \mathbb{E}[X_n]}{\sqrt{\mathrm{Var}(X_n)}}.</span></p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>若 <span class="tex-math">\lim_{n\to\infty}\mathrm{Var}(X_n)=\infty</span>，试证明 <span class="tex-math">X_n^*</span> 依分布收敛到标准正态分布。</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>若 <span class="tex-math">X_n\sim B(n,\lambda/n)</span>（二项分布，<span class="tex-math">n\ge\lambda</span>，<span class="tex-math">\lambda</span> 为固定正数），试求 <span class="tex-math">X_n^*</span> 在依分布收敛意义下的极限。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>(25分)</strong> 假设 <span class="tex-math">\{X_k\}</span> 为独立同随机变量列<a href="#fn1" class="footnote-ref" id="fnref1" role="doc-noteref"><sup>1</sup></a>，所有 <span class="tex-math">0&lt;X_k&lt;\infty</span>，<span class="tex-math">\mathbb{E}[X_k]=\mu\in(0,+\infty]</span>。记 <span class="tex-math">T_n=\sum_{k=1}^n X_k</span>（<span class="tex-math">T_n</span> 可看作某事件第 <span class="tex-math">n</span> 次发生的等待时间），令 <span class="tex-math">N_t=\sup\{n:T_n\le t\}</span>（截止到时刻 <span class="tex-math">t</span> 事件发生的次数）。试证明</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>当 <span class="tex-math">\mu=+\infty</span> 时， <span class="tex-math tex-display">\frac{1}{n}T_n \xrightarrow{a.s.} +\infty.</span></p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p><span class="tex-math tex-display">\lim_{t\to+\infty}\frac{1}{t}N_t \xrightarrow{a.s.} \frac{1}{\mu},</span></p>
</dd>
</dl>
<p>这里约定 <span class="tex-math">1/\infty=0</span>。</p>
</dd>
</dl>
<p><strong>附注：</strong>第 5 题 (ii) 含有附加 5 分。</p>
<section id="footnotes" class="footnotes footnotes-end-of-document" role="doc-endnotes">
<hr />
<ol>
<li id="fn1"><p>原卷此处印作“独立同随机变量列”，应为“独立同分布随机变量列”。<a href="#fnref1" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
</ol>
</section>
</div>
