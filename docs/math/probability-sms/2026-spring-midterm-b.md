---
title: "2026 年春季学期概率论期中试卷（B 卷）"
---

# 2026 年春季学期概率论期中试卷（B 卷）

<div class="exam-links">

[下载 PDF（54 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-sms/pdf/2026-spring-midterm-b.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-sms/latex/2026-spring-midterm-b/2026-spring-midterm-b.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span><strong>一、</strong></span></dt>
<dd>
<p>盒子中有 <span class="tex-math">n</span> 个球，球上分别有标号 <span class="tex-math">1, 2, \dots, n</span>，有放回地摸 <span class="tex-math">m</span> 个球，求取到数字为（非严格）递减序列概率。</p>
</dd>
<dt><span><strong>二、</strong></span></dt>
<dd>
<p>工厂生产一批产品过程中，有 <span class="tex-math">A</span>、<span class="tex-math">B</span> 两种生产状态，在状态 <span class="tex-math">A</span> 下合格率为 <span class="tex-math">\dfrac{3}{4}</span>，在状态 <span class="tex-math">B</span> 下合格率为 <span class="tex-math">\dfrac{1}{4}</span>。已知 <span class="tex-math">P(A) = \theta</span>，<span class="tex-math">P(B) = 1 - \theta</span>，其中 <span class="tex-math">0 &lt; \theta &lt; 1</span>。现在有放回取两件检测，<span class="tex-math">H_1</span> 表示第 <span class="tex-math">1</span> 件合格，<span class="tex-math">H_2</span> 表示第 <span class="tex-math">2</span> 件合格，求</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">P(A \mid H_1)</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">P(H_2 \mid H_1)</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">P(A \mid H_2 \cap H_1)</span>；</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>比较 <span class="tex-math">P(A \mid H_1)</span>，<span class="tex-math">P(A \mid H_2 \cap H_1)</span>，<span class="tex-math">\theta</span> 大小；</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p><span class="tex-math">P(A \mid \text{恰有 } 1 \text{ 件合格})</span>。</p>
</dd>
</dl>
</dd>
<dt><span><strong>三、</strong></span></dt>
<dd>
<p>随机变量 <span class="tex-math">X</span>、<span class="tex-math">Y</span> 服从参数为 <span class="tex-math">\lambda</span>、<span class="tex-math">\mu</span> 的 Poisson 分布，<span class="tex-math">\lambda, \mu &gt; 0</span> 且 <span class="tex-math">X</span> 与 <span class="tex-math">Y</span> 独立。求给定 <span class="tex-math">X + Y = n</span> 时，<span class="tex-math">X</span> 的条件分布列，此处 <span class="tex-math">n \in \mathbb{N}^+</span>。</p>
</dd>
<dt><span><strong>四、</strong></span></dt>
<dd>
<p>掷一枚金色均匀硬币，直到首次出现反面，此时记总次数为 <span class="tex-math">N</span>。再掷 <span class="tex-math">N</span> 枚银色均匀硬币，记 <span class="tex-math">X</span> 为银色硬币中正面朝上个数。求 <span class="tex-math">P(X = 0)</span>，<span class="tex-math">EX</span>。</p>
</dd>
<dt><span><strong>五、</strong></span></dt>
<dd>
<p><span class="tex-math">A</span>、<span class="tex-math">B</span> 为事件，求证： <span class="tex-math tex-display">|P(A \cap B) - P(A)P(B)| \le \frac{1}{4}.</span></p>
</dd>
<dt><span><strong>六、</strong></span></dt>
<dd>
<p>盒子中 <span class="tex-math">n</span> 个相同的红球，每单位时间随机取一球，放入一个黑球。记 <span class="tex-math">T</span> 为盒中球全为黑色所需时间，求 <span class="tex-math">ET</span>，<span class="tex-math">\operatorname{Var} T</span>。</p>
</dd>
<dt><span><strong>七、</strong></span></dt>
<dd>
<p>直线上简单对称随机游走 <span class="tex-math">S_0 = 0</span>，<span class="tex-math">p = \dfrac{1}{2}</span>。令 <span class="tex-math">u_{2n} = P(S_{2n} = 0)</span>。<span class="tex-math">\tau_0 = \inf\{n \ge 1 \mid S_n = 0\}</span>，<span class="tex-math">f_{2n} = P(\tau_0 = 2n)</span>（约定 <span class="tex-math">f_0 = 0</span>）。令 <span class="tex-math tex-display">U(x) = \sum_{n=0}^{+\infty} u_{2n} x^n, \qquad F(x) = \sum_{n=0}^{+\infty} f_{2n} x^n.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">u_{2n}</span>，<span class="tex-math">U(x)</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求证：<span class="tex-math">n \ge 1</span> 时 <span class="tex-math">u_{2n} = \displaystyle\sum_{k=1}^{n} f_{2k} u_{2n-2k}</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求 <span class="tex-math">F(x)</span>；</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>求 <span class="tex-math">f_{2n}</span>，并证明 <span class="tex-math">\displaystyle\lim_{n \to \infty} P\!\left(\bigcup_{k=1}^{n} \{S_{2k} = 0\}\right) = \sum_{k=1}^{+\infty} f_{2k} = 1</span>；</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>令 <span class="tex-math">g_{2n}</span> 表示走 <span class="tex-math">2n</span> 步所有轨道返回 <span class="tex-math">0</span> 点次数总和，约定 <span class="tex-math">g_0 = 0</span>。令 <span class="tex-math">G(x) = \displaystyle\sum_{n=0}^{+\infty} g_{2n} x^n</span>。求 <span class="tex-math">G(x)</span>，<span class="tex-math">g_{2n}</span>，并证明 <span class="tex-math">\dfrac{g_{2n}}{2^{2n}} \approx \sqrt{\dfrac{2}{\pi}}\sqrt{2n}</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>
