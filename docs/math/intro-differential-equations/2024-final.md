---
title: "2024 年微分方程概论期末试卷（回忆版）"
---

# 2024 年微分方程概论期末试卷（回忆版）

<div class="exam-links">

**试题** / [答案](/math/intro-differential-equations/2024-final-answers) / [试题+答案](/math/intro-differential-equations/2024-final-with-answers) · [下载 PDF（47 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/intro-differential-equations/pdf/2024-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/intro-differential-equations/latex/2024-final/2024-final.tex)

</div>

## 一、求解下列微分方程

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math tex-display">x\frac{\mathrm{d}y}{\mathrm{d}x} = y - x\tan\frac{y}{x}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math tex-display">y'' + 2y' + y = \mathrm{e}^{-x}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math tex-display">\sqrt{x}\frac{\mathrm{d}z}{\mathrm{d}x} + \sqrt{y}\frac{\mathrm{d}z}{\mathrm{d}y} = z</span> <span class="exam-errata">（勘误：此处为一阶线性偏微分方程，应为偏导数 <span class="tex-math">\frac{\partial z}{\partial x},\, \frac{\partial z}{\partial y}</span>）</span> 初值条件：<span class="tex-math">y = 1</span> 时，<span class="tex-math">z = \sin\pi x</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>求解 <span class="tex-math tex-display">y^3\,\mathrm{d}x + 2(x^2 - xy^2)\,\mathrm{d}y = 0.</span></p>
</dd>
</dl>
</div>

## 二、

<div class="exam-body" v-pre>
<p>求 <span class="tex-math tex-display">y = p^2 - xp + \frac{x^2}{2}, \qquad p = \frac{\mathrm{d}y}{\mathrm{d}x}</span> 的通解和特解并画出其图像。</p>
</div>

## 三、

<div class="exam-body" v-pre>
<p><span class="tex-math tex-display">A = \begin{pmatrix}
    2 &amp; -1 &amp; -1 \\
    -2 &amp; 1 &amp; 3 \\
    0 &amp; -1 &amp; 1
  \end{pmatrix}</span> 求其基解矩阵。</p>
</div>

## 四、

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>画出 <span class="tex-math">\ddot{\theta} = 5\sin\pi\theta</span> 的相图。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{cases}
    \dfrac{\mathrm{d}x}{\mathrm{d}t} = x(2y - 1), \\[8pt]
    \dfrac{\mathrm{d}y}{\mathrm{d}t} = y(3 - 4x),
  \end{cases}</span> 求此方程的一个在第一象限内的首次积分，并画出方程的相图。</p>
</dd>
</dl>
</div>

## 五、判断下列方程解的稳定性

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{cases}
    \dfrac{\mathrm{d}x}{\mathrm{d}t} = 2x - y + x^2y + 3y^2 - 5y^4, \\[8pt]
    \dfrac{\mathrm{d}y}{\mathrm{d}t} = x - y + x^2 + 2y^3.
  \end{cases}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{cases}
    \dfrac{\mathrm{d}x}{\mathrm{d}t} = -2(y^3 + x^5), \\[8pt]
    \dfrac{\mathrm{d}y}{\mathrm{d}t} = x - y^3.
  \end{cases}</span></p>
</dd>
</dl>
</div>

## 六、

<div class="exam-body" v-pre>
<p>对下列方程的任意一个解，给出它的最大存在区间： <span class="tex-math tex-display">\frac{\mathrm{d}y}{\mathrm{d}x} = (2 - y^2)\mathrm{e}^{2(x^2 + y^2)}.</span></p>
</div>

## 七、（本题 6 分）

<div class="exam-body" v-pre>
<p>方程 <span class="tex-math tex-display">\frac{\mathrm{d}y}{\mathrm{d}x} = f(x, y)</span> 满足 <span class="tex-math tex-display">f(x, y) = \begin{cases}
    1, &amp; (x, y) \neq (0, 0), \\
    0, &amp; (x, y) = (0, 0),
  \end{cases}</span> 并且有解 <span class="tex-math">y = \varphi(x)</span> 使得 <span class="tex-math tex-display">\frac{\mathrm{d}\varphi(x)}{\mathrm{d}x} = f(x, \varphi(x)),</span> 求证：初值问题 <span class="tex-math tex-display">\frac{\mathrm{d}y}{\mathrm{d}x} = f(x, y);\qquad y(0) = 0</span> 无解。</p>
</div>
