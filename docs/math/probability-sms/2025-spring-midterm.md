---
title: "2025 年春季学期概率论期中试卷"
---

# 2025 年春季学期概率论期中试卷

<div class="exam-links">

[下载 PDF（61 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-sms/pdf/2025-spring-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-sms/latex/2025-spring-midterm/2025-spring-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>(15分)</strong> 在正整数集合上建立一个概率模型，满足条件：任取一整数其为偶数的概率为 <span class="tex-math">1/2</span>。详细指出概率空间的三要素。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>(15分)</strong> 设 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 分别服从参数为 <span class="tex-math">\lambda_1</span> 和 <span class="tex-math">\lambda_2</span> 的泊松分布，且相互独立，求条件密度 <span class="tex-math">f_{X|X+Y}(x|x+y)</span> 和条件期望 <span class="tex-math">\mathbb{E}[X|X+Y]</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>(20分)</strong> 对 <span class="tex-math">0 &lt; q &lt; 1</span>，设随机向量 <span class="tex-math">(X,Y)</span> 有联合分布函数 <span class="tex-math tex-display">F(x,y) = \begin{cases}
      0,  &amp; x &lt; 0\ \text{或}\ y &lt; 0; \\
      qx, &amp; x &lt; 0,\ 0 \le x,y &lt; 1; \\
      x,  &amp; 0 \le x &lt; 1,\ y \ge 1; \\
      q,  &amp; 0 \le y &lt; 1,\ x \ge 1; \\
      1,  &amp; x,y \ge 1.
    \end{cases}</span> 分别求 <span class="tex-math">X</span> 与 <span class="tex-math">Y</span> 的分布函数。试问 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 是否独立？<span class="tex-math">(X,Y)</span> 是联合连续型或联合离散型吗？</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>(15分)</strong> 随机图模型 <span class="tex-math">G(n,p)</span> 指 <span class="tex-math">n</span> 个顶点 <span class="tex-math">V = \{1,2,\dots,n\}</span> 的图，两个顶点以概率 <span class="tex-math">p</span> 连边，且每两个顶点是否连边相互独立。顶点 <span class="tex-math">i</span> 的度 <span class="tex-math">D_i</span> 定义为与 <span class="tex-math">i</span> 相连的边数。回答</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>求 <span class="tex-math">D_i</span> 的分布列与期望 <span class="tex-math">\mathbb{E}[D_i]</span>。</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>若 <span class="tex-math">X</span> 表示 <span class="tex-math">G(n,p)</span> 中“三边形”个数，试求“三边形”期望 <span class="tex-math">\mathbb{E}[X]</span>。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>(15分)</strong> 概率论与线性代数的结合可能催生有趣的数学问题与方法，且看一例。令 <span class="tex-math">X_n = (X_{ij})</span> 为 <span class="tex-math">n \times n</span> 矩阵，<span class="tex-math">n^2</span> 个矩阵元 <span class="tex-math">\{X_{ij}\}</span> 为相互独立且同分布的对称伯努利随机变量，即 <span class="tex-math tex-display">\mathbb{P}(X_{ij}=0) = \mathbb{P}(X_{ij}=1) = \frac{1}{2},</span> 定义 <span class="tex-math">p_n = \mathbb{P}(\det(X_n)\text{为奇数})</span>。试回答 <strong>(i)</strong> 计算 <span class="tex-math">p_2, p_3</span>；<strong>(ii)</strong> 猜测 <span class="tex-math">p_n</span> 的一般公式并证明之。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><strong>(20分)</strong> 假设非常值的随机变量 <span class="tex-math">X_n</span> 取值于 <span class="tex-math">\{0,1,\dots,2n\}</span>，其母函数 <span class="tex-math">G(z) = \mathbb{E}[z^{X_n}]</span> 为 <span class="tex-math">2n</span> 次多项式且满足李-杨（李政道-杨振宁）性质：</p>
<div class="center">
<p>复变量 <span class="tex-math">z</span> 的多项式方程 <span class="tex-math">G(z)=0</span> 的所有根均在单位圆周上。</p>
</div>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>写出一个随机变量，其母函数具有李-杨性质。</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>证明对所有非负整数 <span class="tex-math">m</span>，<span class="tex-math">\mathbb{E}\big[(X_n - n)^{2m+1}\big] = 0</span>。</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>令 <span class="tex-math tex-display">X_n^* := \frac{X_n - \mathbb{E}[X_n]}{\sqrt{\mathrm{Var}(X_n)}},</span> 试证明 <span class="tex-math tex-display">1 \le \mathbb{E}\big[(X_n^*)^4\big] &lt; 3.</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
