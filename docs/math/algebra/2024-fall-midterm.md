---
title: "2024 年秋季学期代数学期中试卷"
---

# 2024 年秋季学期代数学期中试卷

<div class="exam-links">

[下载 PDF（64 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/algebra/pdf/2024-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/algebra/latex/2024-fall-midterm/2024-fall-midterm.tex)

</div>

## 一、

<div class="exam-body" v-pre>
<p><span class="exam-note">（注：第一题暂缺。）</span></p>
</div>

## 二、（20 分）

<div class="exam-body" v-pre>
<p>考虑 <span class="tex-math">H = \mathbb{Z}\oplus (\mathbb{Z}/4\mathbb{Z})</span>。考虑子模 <span class="tex-math">A = \{0\} \oplus (\mathbb{Z}/4\mathbb{Z})</span>，以及 <span class="tex-math">A</span> 的子模 <span class="tex-math">B = \{0\} \oplus (2\mathbb{Z}/4\mathbb{Z})</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>请叙述：<span class="tex-math">A</span> 在 <span class="tex-math">H</span> 中的补模的概念（或等价条件）。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">X \subseteq H</span> 是 <span class="tex-math">A</span> 的补。证明有同构 <span class="tex-math">H/X \simeq \mathbb{Z}</span>。<span class="exam-errata">（勘误：疑为 <span class="tex-math">H/X \simeq \mathbb{Z}/4\mathbb{Z}</span>（或 <span class="tex-math">H/A \simeq \mathbb{Z}</span>）；因 <span class="tex-math">H = A \oplus X</span>，有 <span class="tex-math">H/X \simeq A \simeq \mathbb{Z}/4\mathbb{Z}</span>）</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>对于 <span class="tex-math">A</span>，请列出其在 <span class="tex-math">H</span> 中的所有补，并给出论证。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>判断并论证：<span class="tex-math">B</span> 在 <span class="tex-math">H</span> 中是否有补？</p>
</dd>
</dl>
</div>

## 三、（30 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">R</span> 为环。考虑模同态 <span class="tex-math">f \colon X \to L</span> 和 <span class="tex-math">g \colon Y \to L</span>。设 <span class="tex-math">E = \{(x, y) \in X \oplus Y : f(x) = g(y)\}</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>证明如下的交换图表是拉回图。这里，<span class="tex-math">p_1</span> 和 <span class="tex-math">p_2</span> 表示相应的投影同态。 <span class="tex-math tex-display"><span class="tikz-fig"><img src="/assets/math/algebra/2024-fall-midterm-fig-01.svg" alt="图 1" loading="lazy" /></span></span> <span class="exam-errata">（勘误：图中右侧箭头标签原文写作 <span class="tex-math">\theta</span>，疑为 <span class="tex-math">g</span>）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>证明：<span class="tex-math">\operatorname{Ker}(p_2)</span> 同构于 <span class="tex-math">\operatorname{Ker}(f)</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>证明：<span class="tex-math">g</span> 诱导单同态 <span class="tex-math">\operatorname{coker}(p_2) \hookrightarrow \operatorname{coker}(f)</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>试举例：上述诱导单同态不一定是同构。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>具体例子：<span class="tex-math">R = \mathbb{Z}</span>，<span class="tex-math">f \colon \mathbb{Z}\to \mathbb{Z}/4\mathbb{Z}</span> 使得 <span class="tex-math">f(n) = \bar{n}</span>，<span class="tex-math">g \colon \mathbb{Z}/4\mathbb{Z}\to \mathbb{Z}/4\mathbb{Z}</span> 使得 <span class="tex-math">g(\bar{n}) = \overline{2n}</span>。如上定义 <span class="tex-math">E</span>，试计算 <span class="tex-math">E</span> 的秩和扭模。</p>
</dd>
</dl>
</div>

## 四、（20 分）

<div class="exam-body" v-pre>
<p>考虑域上二元多项式环 <span class="tex-math">R = k[x, y]</span>，其由 <span class="tex-math">x, y</span> 生成的理想 <span class="tex-math">\mathfrak{m} = (x, y)</span>，则 <span class="tex-math">\mathfrak{m}^n</span> 均为 <span class="tex-math">R</span> 的线性子空间<span class="exam-errata">（勘误：此处应指 <span class="tex-math">R</span> 的理想（亦为 <span class="tex-math">k</span>-线性子空间）；第 1、2 问中维数均指 <span class="tex-math">k</span>-维数）</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>计算线性空间 <span class="tex-math">\mathfrak{m}^n/\mathfrak{m}^{n+1}</span> 的维数。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">F</span> 为秩 <span class="tex-math">m</span> 的自由 <span class="tex-math">R</span>-模。试求线性空间 <span class="tex-math">\mathfrak{m}^n F/(\mathfrak{m}^{n+1} F)</span> 的维数。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>作为 <span class="tex-math">R</span>-模，<span class="tex-math">\mathfrak{m}</span> 不是自由模。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>作为 <span class="tex-math">R</span>-模，<span class="tex-math">\mathfrak{m}</span> 不是内射模。</p>
</dd>
</dl>
</div>

## 五、（5 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x) \in k[x]</span> 为非零多项式。考虑商环 <span class="tex-math">R = k[x]/(f(x))</span>。试证明：<span class="tex-math">R</span> 作为其自身的模是内射模。</p>
</div>

## 六、（5 分）

<div class="exam-body" v-pre>
<p>考虑 <span class="tex-math">4</span> 阶循环群 <span class="tex-math">G = \langle g : g^4 = 1 \rangle</span>，<span class="tex-math">H = \langle h : h^4 = 1 \rangle</span> 和 <span class="tex-math">2</span> 阶循环群 <span class="tex-math">A = \langle a : a^2 = 1 \rangle</span>。群同态 <span class="tex-math">f \colon A \to G</span> 和 <span class="tex-math">g \colon A \to H</span><span class="exam-errata">（勘误：原文同时用 <span class="tex-math">g</span> 表示群 <span class="tex-math">G</span> 的生成元与同态 <span class="tex-math">A \to H</span>）</span>满足 <span class="tex-math">f(a) = g^2</span> 和 <span class="tex-math">g(a) = h^2</span>。考虑群范畴 <span class="tex-math">\mathcal{GROUP}</span> 中的推出图： <span class="tex-math tex-display"><span class="tikz-fig"><img src="/assets/math/algebra/2024-fall-midterm-fig-02.svg" alt="图 2" loading="lazy" /></span></span> 试证明：群 <span class="tex-math">E</span> 是无限群。</p>
</div>
