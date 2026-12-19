---
title: "2026 年春季学期概率论期末试卷"
---

# 2026 年春季学期概率论期末试卷

<div class="exam-links">

[下载 PDF（64 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-sms/pdf/2026-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-sms/latex/2026-spring-final/2026-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">X_1, X_2, \dots, X_n</span> 独立同分布，方差有限，记 <span class="tex-math tex-display">\overline{X} = \frac{1}{n}\sum_{j=1}^{n} X_j,</span> 计算协方差 <span class="tex-math">\operatorname{Cov}(\overline{X}, X_k - \overline{X})</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（20 分）回答问题：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对正整数 <span class="tex-math">n</span>，<span class="tex-math">\left(\dfrac{\sin t}{t}\right)^n</span> 是否为特征函数？说明理由。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设随机变量 <span class="tex-math">X_n</span> 几乎处处收敛到 <span class="tex-math">X</span>，随机变量 <span class="tex-math">Y_n</span> 几乎处处收敛到 <span class="tex-math">Y</span>，对任意的 <span class="tex-math">n</span>，<span class="tex-math">X_n</span> 与 <span class="tex-math">Y_n</span> 都独立，证明 <span class="tex-math">X</span> 与 <span class="tex-math">Y</span> 独立。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（10 分）设随机变量 <span class="tex-math">X_n</span> 依分布收敛到 <span class="tex-math">X</span>，且存在常数 <span class="tex-math">M &gt; 0</span> 使得 <span class="tex-math">|X_n| \leqslant M</span> 对任意的 <span class="tex-math">n</span> 都成立，证明 <span class="tex-math">\mathbb{E}|X_n| \to \mathbb{E}|X|</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（20 分）设整数 <span class="tex-math">n \geqslant 2</span>，从单位球面 <span class="tex-math">S^{n-1} = \{x \in \mathbb{R}^n : \|x\| = 1\}</span> 上独立均匀选取两点 <span class="tex-math">X</span> 与 <span class="tex-math">Y</span>，定义两者的内积 <span class="tex-math">Z_n = X \cdot Y</span>。请回答以下问题：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>计算 <span class="tex-math">\mathbb{E}[Z_n]</span>，<span class="tex-math">\operatorname{Var}(Z_n)</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明 <span class="tex-math">Z_n</span> 的概率密度函数为 <span class="tex-math tex-display">f_{Z_n}(z) = C(1 - z^2)^{\frac{n-3}{2}}, \qquad z \in (-1, 1),</span> 这里 <span class="tex-math">C</span> 为常数（可能依赖 <span class="tex-math">n</span>，但不要求具体计算出来）。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>证明当 <span class="tex-math">n \to \infty</span> 时，<span class="tex-math">\sqrt{n} Z_n</span> 依分布收敛到 <span class="tex-math">N(0, 1)</span>。</p>
</dd>
</dl>
<p>（提示：若 <span class="tex-math">n</span> 维向量 <span class="tex-math">G</span> 分量为独立标准正态分布，则 <span class="tex-math">\dfrac{G}{\|G\|_2}</span> 服从 <span class="tex-math">S^{n-1}</span> 上的均匀分布。）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（25 分）设 <span class="tex-math">X_1, X_2, \dots</span> 独立同分布，满足 <span class="tex-math">\mathbb{E}[X_1] = 0</span>，<span class="tex-math">\operatorname{Var}(X_1) = 1</span>，<span class="tex-math">\mathbb{E}[|X_1|^3] &lt; \infty</span>。对参数 <span class="tex-math">\beta \geqslant 0</span>，定义加权和 <span class="tex-math tex-display">S_n(\beta) = \sum_{k=1}^{n} \frac{X_k}{k^\beta}, \qquad n \geqslant 1.</span> 随着 <span class="tex-math">\beta</span> 的变化，<span class="tex-math">S_n(\beta)</span> 的极限行为将发生相变。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>判断当 <span class="tex-math">n \to \infty</span> 时 <span class="tex-math">B_n(\beta) := \sqrt{\operatorname{Var}(S_n(\beta))}</span> 的极限是否为有限数？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>亚临界相：<span class="tex-math">\beta &gt; \dfrac{1}{2}</span>。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>证明对任意趋于无穷的正数列 <span class="tex-math">b_n</span>，有 <span class="tex-math">\dfrac{S_n(\beta)}{b_n} \xrightarrow{P} 0</span>。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>（附加题 5 分）假定 <span class="tex-math">\mathbb{P}(X_k = 1) = \mathbb{P}(X_k = -1) = 1/2</span>。对任意的 <span class="tex-math">\beta &gt; \dfrac{1}{2}</span>，证明 <span class="tex-math">\dfrac{S_n(\beta)}{B_n(\beta)}</span> 不可能依分布收敛到标准正态。</p>
</dd>
</dl>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>超临界相：<span class="tex-math">0 \leqslant \beta \leqslant \dfrac{1}{2}</span>。证明 <span class="tex-math">Z_n = \dfrac{S_n(\beta)}{B_n(\beta)}</span> 依分布收敛到 <span class="tex-math">N(0, 1)</span>。</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（25 分）设 <span class="tex-math">X_1, X_2, \dots</span> 为一列独立同分布的随机变量，且 <span class="tex-math">\mathbb{P}(X_i = 1) = \mathbb{P}(X_i = -1) = \dfrac{1}{2}</span>。令 <span class="tex-math">S_0 = 0</span> 且 <span class="tex-math">S_n = \sum_{i=1}^{n} X_i</span> 当 <span class="tex-math">n \geqslant 1</span> 时，证明</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对任意的 <span class="tex-math">t, x &gt; 0</span> 和 <span class="tex-math">n \geqslant 1</span>， <span class="tex-math tex-display">\mathbb{E}[\mathrm{e}^{t S_n}] \leqslant \mathrm{e}^{n t^2 / 2}, \qquad \mathbb{P}(|S_n| \geqslant x) \leqslant 2\mathrm{e}^{-x^2 / (2n)}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（附加题 5 分）对任意的 <span class="tex-math">x &gt; 0</span> 和 <span class="tex-math">n \geqslant 1</span>， <span class="tex-math tex-display">\mathbb{P}\!\left(\max_{1 \leqslant m \leqslant n} S_m \geqslant x\right) \leqslant 2\mathbb{P}(S_n \geqslant x),</span> <span class="tex-math tex-display">\mathbb{P}\!\left(\max_{1 \leqslant m \leqslant n} |S_m| \geqslant x\right) \leqslant 4\mathbb{P}(|S_n| \geqslant x).</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math tex-display">\limsup_{n \to \infty} \frac{S_n}{\sqrt{2n \log\log n}} \leqslant 1 \qquad \text{a.s.}</span></p>
</dd>
</dl>
<p>（提示：可以先承认（2）中结论。）</p>
</dd>
</dl>
</div>
