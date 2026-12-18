---
title: "2025 年秋季学期概率论期中试卷"
---

# 2025 年秋季学期概率论期中试卷

<div class="exam-links">

[下载 PDF（59 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-sms/pdf/2025-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-sms/latex/2025-fall-midterm/2025-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>(20分)</strong> 随机变量 <span class="tex-math">X</span> 的分布函数记为 <span class="tex-math">F(x)</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 <span class="tex-math">F(x)</span> 在 <span class="tex-math">x_0</span> 处连续当且仅当 <span class="tex-math">\mathbb{P}(X=x_0)=0</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>写出两个随机变量，一个的分布函数至少有三个不连续点，另一个的则没有不连续点。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>(15分)</strong> 若 <span class="tex-math">X=(X_{ij})</span> 为 <span class="tex-math">2\times 2</span> 矩阵，<span class="tex-math">4</span> 个矩阵元 <span class="tex-math">\{X_{ij}\}</span> 为相互独立且与随机变量 <span class="tex-math">Y</span> 同分布，当 <span class="tex-math">Y</span> 分别服从 <span class="tex-math">\{-1,+1\}</span> 和 <span class="tex-math">[-1,1]</span> 上均匀分布时，求概率 <span class="tex-math">p_2=\mathbb{P}(\det(X)=0)</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>(25分)</strong> 对联合离散型随机向量 <span class="tex-math">(X,Y)</span>，<span class="tex-math">Y</span> 关于 <span class="tex-math">X</span> 的条件方差 <span class="tex-math">\mathrm{Var}(Y|X)</span> 可定义为 <span class="tex-math">Y</span> 关于 <span class="tex-math">X</span> 的条件分布的方差，即类似方差公式 <span class="tex-math">\mathrm{Var}(X)=\mathbb{E}[X^2]-\mathbb{E}[X]^2</span> 可定义为 <span class="tex-math tex-display">\mathrm{Var}(Y|X) := \mathbb{E}[Y^2|X] - (\mathbb{E}[Y|X])^2.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 <span class="tex-math tex-display">\mathrm{Var}(Y) = \mathbb{E}\big[\mathrm{Var}(Y|X)\big] + \mathrm{Var}\big(\mathbb{E}[Y|X]\big).</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>直线上简单随机游走 <span class="tex-math">S_n=\sum_{k=1}^n X_k</span>，<span class="tex-math">S_0=0</span>，这里 <span class="tex-math">P(X_i=1)=p</span>，<span class="tex-math">P(X_i=-1)=1-p</span>，<span class="tex-math">0&lt;p&lt;1</span>，对 <span class="tex-math">m\le n</span> 求协方差 <span class="tex-math">\mathrm{Cov}(S_n,S_m)</span> 与条件方差 <span class="tex-math">\mathrm{Var}(S_n|S_m)</span>。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>(15分)</strong> 令 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 为独立的离散型随机变量，且在 <span class="tex-math">\{0,1,\dots,K-1\}</span> 上均匀分布 <span class="tex-math">(K\ge 3)</span>，在取模 <span class="tex-math">K</span> 意义下试求 <span class="tex-math">Z_n = X + nY \pmod{K}</span> 的分布列 <span class="tex-math">(0\le n\le K-1)</span>，并进一步讨论 <span class="tex-math">\{Z_n\}</span> 是否两两独立？</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>(25分)</strong> 非零随机变量 <span class="tex-math">X</span> 只取有限多个非负整数值，其母函数 <span class="tex-math">G(z)=\mathbb{E}[z^X]</span>，现定义两个概念：(i) 若复变量 <span class="tex-math">z</span> 的多项式方程 <span class="tex-math">G(z)=0</span> 的所有根均在单位圆周上，则称 <span class="tex-math">X</span> 具有李-杨（李政道-杨振宁）性质；(ii) 若 <span class="tex-math">G(e^t) \le e^{t\mathbb{E}[X]+t^2\mathrm{Var}(X)/2}</span>，<span class="tex-math">\forall t\in(-\infty,\infty)</span>，则称 <span class="tex-math">X</span> 服从严格次高斯分布。试回答：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>分别写出一个具有李-杨性质和严格次高斯分布的随机变量。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明或举例说明 <span class="tex-math">X</span> 有李-杨性质与 <span class="tex-math">X</span> 服从严格次高斯分布是否相互蕴含？</p>
</dd>
</dl>
</dd>
</dl>
</div>
