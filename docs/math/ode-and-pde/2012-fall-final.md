---
title: "2012 年秋季学期微分方程 I 期末试卷（A 卷）"
---

# 2012 年秋季学期微分方程 I 期末试卷（A 卷）

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/ode-and-pde/pdf/2012-fall-final.pdf) · [⬇️ 下载 PDF（71 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/ode-and-pde/pdf/2012-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/ode-and-pde/latex/2012-fall-final/2012-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>整理者注：</strong></p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>这一年的主讲教师是宣本金老师和宁吴庆老师。</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>教材疑似是 Evans 的 PDE 第 2、4 章，因为内容比较契合，2、3、5 题甚至书上能找到原样的内容。</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>题目对初学者/不熟悉理论的同学可能会很难，不要丧失信心。</p>
</dd>
</dl>
</div>

## 一（本题共 20 分）

<div class="exam-body" v-pre>
<p>考察下列一阶偏微分方程的初值问题：</p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>求出初值问题 <span class="tex-math tex-display">\begin{cases}
      u_t + u_x = 0, &amp; \text{in } \mathbb{R}\times \mathbb{R}_+, \\[2pt]
      u|_{t=0} = \sin x
    \end{cases}</span> 的解 <span class="tex-math">u(x,t)</span>；</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>在同一坐标系内，画出函数 <span class="tex-math">\varphi = \sin x</span> 以及 1) 中解 <span class="tex-math">u(x,t)</span> 在 <span class="tex-math">t = 2</span> 时刻的图像；</p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p>求出初值问题 <span class="tex-math tex-display">\begin{cases}
      v_t + v_x = \sin(x+t), &amp; \text{in } \mathbb{R}\times \mathbb{R}_+, \\[2pt]
      v|_{t=0} = 0
    \end{cases}</span> 的解 <span class="tex-math">v(x,t)</span>。</p>
</dd>
</dl>
</div>

## 二（本题共 20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">U \subset \mathbb{R}^n</span> 为开集，函数 <span class="tex-math">u \in C^2(U)</span>，且在 <span class="tex-math">U</span> 内满足方程：<span class="tex-math">\Delta u = 0</span>。</p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>试证明平均值公式，即 <span class="tex-math tex-display">u(x) = \frac{1}{\alpha(n) r^{n-1}} \int_{\partial B(x,r)} u(y) \,\mathrm{d}S_y, \quad \forall\, B(x,r) \subset U,</span> 其中 <span class="tex-math">\alpha(n)</span> 为 <span class="tex-math">\mathbb{R}^n</span> 中单位球面的面积；</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>试证明强极值原理，即设 <span class="tex-math">U</span> 为连通有界开集，且存在一点 <span class="tex-math">x_0 \in U</span>，使得 <span class="tex-math">u(x_0) = \max\limits_{\overline{U}} u</span>，则 <span class="tex-math">u(x)</span> 在 <span class="tex-math">U</span> 内恒为常数；</p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p>试证明边值问题 <span class="tex-math tex-display">\begin{cases}
      -\Delta u = f, &amp; \text{in } U, \\[2pt]
      u|_{\partial U} = g
    \end{cases}</span> 解的唯一性，其中 <span class="tex-math">g \in C(\partial U)</span>，<span class="tex-math">f \in C(U)</span>。</p>
</dd>
</dl>
<p><span><strong>整理者注：</strong>Evans 第二章原文。</span></p>
</div>

## 三（本题共 20 分）

<div class="exam-body" v-pre>
<p>已知平面上拉普拉斯方程的基本解为 <span class="tex-math tex-display">\Phi(x,y) = -\frac{1}{2\pi} \ln\sqrt{x^2 + y^2}.</span></p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>求出区域 <span class="tex-math">U = \{y &gt; x\}</span> 的格林函数 <span class="tex-math">G(M_0, M_1)</span>，<span class="tex-math">M_0 = (x,y)</span>，<span class="tex-math">M_1 = (\xi, \eta) \in U</span>，<span class="tex-math">M_0 \ne M_1</span>；</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>设 <span class="tex-math">\nu</span> 为区域 <span class="tex-math">U</span> 在边界上的单位外法向量，计算 <span class="tex-math">\left.\dfrac{\partial G(M_0, M_1)}{\partial \nu}\right|_{M_1 \in \partial U}</span>；</p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p>构造出拉普拉斯方程边值问题 <span class="tex-math tex-display">\begin{cases}
      -\Delta u = 0, &amp; \text{in } U \\[2pt]
      u|_{\partial U} = g
    \end{cases}</span> 的解。</p>
</dd>
</dl>
<p><span><strong>整理者注：</strong>模仿 Evans 第二章。</span></p>
</div>

## 四（本题共 15 分）

<div class="exam-body" v-pre>
<p>考察边值问题 <span class="tex-math tex-display">\begin{cases}
    u_{tt} - u_{xx} = 0,\ (x,t) \in [0, 1] \times \mathbb{R}_+, \\[3pt]
    u|_{x=0} = u_x|_{x=1} = 0, \\[3pt]
    u|_{t=0} = \sin\dfrac{x\pi}{2},\ u_t|_{t=0} = 1.
  \end{cases}</span></p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>求出上述定解问题的解 <span class="tex-math">u(x,t)</span>；</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>求极限 <span class="tex-math">\displaystyle \lim_{t \to +\infty} \int_0^1 \bigl[u_t^2(x,t) + u_x^2(x,t)\bigr] \,\mathrm{d}x</span>。</p>
</dd>
</dl>
<p><span><strong>整理者注：</strong>第一问可以分离变量，第二问可以考虑方程两边乘以 <span class="tex-math">u_t</span> 然后分部积分。</span></p>
</div>

## 五（本题共 25 分）

<div class="exam-body" v-pre>
<p>考察热传导方程：<span class="tex-math">u_t - \Delta u = 0</span>，<span class="tex-math">\mathbb{R}^n \times \mathbb{R}_+</span>。</p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>证明：若 <span class="tex-math">u(x,t)</span> 为热传导方程的解，则对任意非零常数 <span class="tex-math">\lambda</span>，函数 <span class="tex-math">u(\lambda x, \lambda^2 t)</span> 也为热传导方程的解；</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>试求出热传导方程的所有形如 <span class="tex-math">u(x,t) = v\!\left(\dfrac{|x|^2}{t}\right)</span> 的解；</p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p>选取 2) 中的一个解 <span class="tex-math">\Phi(x,t) = u(x,t)</span>，使得对任意 <span class="tex-math">t &gt; 0</span>，都有 <span class="tex-math">\displaystyle\int_{\mathbb{R}^n} \Phi(x,t) \,\mathrm{d}x = 1</span>；</p>
</dd>
<dt><span>4)</span></dt>
<dd>
<p>构造出热传导方程初值问题 <span class="tex-math tex-display">\begin{cases}
      u_t - \Delta u = f(x,t), &amp; \text{in } \mathbb{R}^n \times \mathbb{R}_+ \\[2pt]
      u|_{t=0} = 0, &amp; \text{in } \mathbb{R}^n
    \end{cases}</span> 的解。</p>
</dd>
</dl>
<p><span><strong>整理者注：</strong>直接计算即可。</span></p>
</div>
