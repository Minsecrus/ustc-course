---
title: "2020 年春季学期复分析期末试卷"
---

# 2020 年春季学期复分析期末试卷

<div class="exam-links">

[下载 PDF（66 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/complex-analysis/pdf/2020-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/complex-analysis/latex/2020-spring-final/2020-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>一、（40分）计算题：</strong></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求下列复数的模和辐角： <span class="tex-math tex-display">1 + i \qquad\qquad\qquad i^i.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>计算积分 <span class="tex-math tex-display">I = \int_{|z|=1} \frac{dz}{z(3z + 1)}.</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求下列函数在 <span class="tex-math">\{z \in \mathbb{C} \mid 0 &lt; |z| &lt; 1\}</span> 和 <span class="tex-math">\{z \in \mathbb{C} \mid 1 &lt; |z| &lt; \infty\}</span> 中的 Laurent 展式： <span class="tex-math tex-display">f(z) = \frac{1}{z(z - 1)}.</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">f_1(z) = \dfrac{1}{1 + z^2}</span>，<span class="tex-math">f_2(z) = \dfrac{1}{(1 + z^2)^2}</span>，求 <span class="tex-math">f_1(z)</span> 和 <span class="tex-math">f_2(z)</span> 在 <span class="tex-math">z = i</span> 点留数.</p>
</dd>
</dl>
<p><strong>二、（10分）</strong>求分式线性变换 <span class="tex-math">w = L(z)</span>，使其将单位圆盘映为单位圆盘，且满足条件 <span class="tex-math">L\!\left(\frac{i}{2}\right) = 0</span>，<span class="tex-math">L'\!\left(\frac{i}{2}\right) &gt; 0</span>.</p>
<p><strong>三、（10分）</strong>设 <span class="tex-math">f(z)</span> 和 <span class="tex-math">g(z)</span> 是整函数，且满足 <span class="tex-math">|f(z)| \ge 10|g(z)|</span>，<span class="tex-math">\forall z \in \mathbb{C}</span>. 是否存在常数 <span class="tex-math">\lambda \in \mathbb{C}</span> 使得下式成立？ <span class="tex-math tex-display">f(z) = \lambda g(z), \quad \forall \lambda \in \mathbb{C}.</span> 判断并说明理由。</p>
<p><strong>四、（10分）</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 Jordan 引理：若函数 <span class="tex-math">f(z)</span> 在 <span class="tex-math">R_0 \le |z| &lt; +\infty</span>，<span class="tex-math">\operatorname{Im} z \ge 0</span> 上连续，且 <span class="tex-math">\displaystyle\lim_{\substack{z \to \infty, \\ \operatorname{Im} z \ge 0}} f(z) = 0</span>. 则有 <span class="tex-math">\displaystyle\lim_{R \to +\infty} \int_{\gamma_R} e^{iaz} f(z)\,dz = 0</span>，其中 <span class="tex-math">a</span> 是正常数，<span class="tex-math">\gamma_R : z = Re^{i\theta}</span>，<span class="tex-math">0 \le \theta \le \pi</span>，<span class="tex-math">R &gt; R_0</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>利用 Jordan 引理和留数定理计算积分 <span class="tex-math">I = \displaystyle\int_{0}^{\infty} \frac{\sin x}{x}\,dx</span>.</p>
</dd>
</dl>
<p><strong>五、（10分）</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>叙述 Rouché 定理；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求方程 <span class="tex-math">kz^4 = \sin z</span> (<span class="tex-math">k &gt; 2</span>) 在 <span class="tex-math">|z| &lt; 1</span> 内根的个数（计算重数在内）.</p>
</dd>
</dl>
<p><strong>六、（10分）求证：</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设区域 <span class="tex-math">D</span> 位于虚轴的一侧，其边界包含虚轴上的开线段 <span class="tex-math">S</span>，<span class="tex-math">D'</span> 是 <span class="tex-math">D</span> 关于虚轴的对称区域。若函数 <span class="tex-math">f(z)</span> 在 <span class="tex-math">D</span> 内全纯，在 <span class="tex-math">D \cup S</span> 上连续，且在 <span class="tex-math">S</span> 上取值纯虚数（即 <span class="tex-math">f(S) \subset i\mathbb{R}</span>）。求证：存在函数 <span class="tex-math">F(z)</span> 在区域 <span class="tex-math">\Omega = D \cup S \cup D'</span> 上全纯，且在 <span class="tex-math">D</span> 内满足 <span class="tex-math">F(z) = f(z)</span>，并写出 <span class="tex-math">F(z)</span> 的具体表达式。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">f(z)</span> 是一个整函数，若 <span class="tex-math">w = f(z)</span> 定义的变换将实轴映为实轴，将虚轴映为虚轴，则 <span class="tex-math">f(z)</span> 是一个奇函数.</p>
</dd>
</dl>
<p><strong>七、（10分）</strong>设 <span class="tex-math">\mathbb{D} = \{z \in \mathbb{C} \mid |z| &lt; 1\}</span> 且 <span class="tex-math">R &gt; 0</span>. 设 <span class="tex-math">f : \overline{\mathbb{D}} \to \mathbb{C}</span> 是满足如下性质的连续复值函数：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">f(z)</span> 在 <span class="tex-math">\mathbb{D}</span> 上全纯；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">f(0) = 0, f'(0) = 1</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sup_{\overline{\mathbb{D}}} |f(z)| \le R</span>.</p>
</dd>
</dl>
<p>由于 <span class="tex-math">f'(0) = 1</span>，易知存在 <span class="tex-math">\delta &gt; 0</span> 使得 <span class="tex-math">f(z)</span> 将 <span class="tex-math">\mathbb{D}_\delta = \{z \in \mathbb{C} \mid |z| &lt; \delta\}</span> 共形映为 <span class="tex-math">f(\mathbb{D}_\delta)</span>. 求证：</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>关于 <span class="tex-math">\delta</span> 的方程 <span class="tex-math">2R\delta = (1 - \delta)^3</span> 在闭区间 <span class="tex-math">[0, 1]</span> 上存在唯一解；</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>设 <span class="tex-math">\delta^*</span> 是上述唯一解，若 <span class="tex-math">0 &lt; r &lt; \delta^*</span>，则 <span class="tex-math">f(z)</span> 是 <span class="tex-math">\mathbb{D}_r</span> 到 <span class="tex-math">f(\mathbb{D}_r)</span> 的共形映射.</p>
</dd>
</dl>
</div>
