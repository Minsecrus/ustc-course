---
title: "2018 年秋季学期复变函数（B）期末试卷"
---

# 2018 年秋季学期复变函数（B）期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/complex-functions/pdf/2018-fall-final-b.pdf) · [⬇️ 下载 PDF（54 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/complex-functions/pdf/2018-fall-final-b.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/complex-functions/latex/2018-fall-final-b/2018-fall-final-b.tex)

</div>

## 一、基础知识（共 36 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求以下各值： <span class="tex-math tex-display">(1)\ (2018+i)(1+i),\qquad (2)\ 3+\ln i</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知解析函数 <span class="tex-math">f(z)</span> 的实部为 <span class="tex-math">x^2-y^2+4x+y</span> 且 <span class="tex-math">f(0)=i</span>，求虚部 <span class="tex-math">v(x,y)</span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>计算积分 <span class="tex-math tex-display">\int_{-i}^{i}(2z+|z|)\,dz</span> 积分路径为：1) 沿直线段，) 沿圆周 <span class="tex-math">|z|=1</span> 的左半圆。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>已知 <span class="tex-math">f_1(z)=\dfrac{1}{1-2z}+e^z</span>，把 <span class="tex-math">f_1(z)</span> 在 <span class="tex-math">z=0</span> 展为幂级数，并指出其收敛半径。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>已知 <span class="tex-math">f_2(z)=\dfrac{1}{z(z^2-2z+5)}</span>，把 <span class="tex-math">f_2(z)</span> 在区域 <span class="tex-math">2&lt;|z-1|&lt;+\infty</span> 展开成洛朗级数.</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>求方程 <span class="tex-math">z^8+7z+1=0</span> 在圆环 <span class="tex-math">1&lt;|z|&lt;2</span> 中根的个数，并说明理由。</p>
</dd>
</dl>
</div>

## 二、计算复积分（共 27 分，其中 (4)(5) 每小题 6 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\oint_{|z|=5}\frac{e^{7z}}{z-3}\,dz</span>，</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\oint_{|z|=3}\frac{\sin2z}{(z-1)(z+8)}\,dz</span>，</p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\oint_{|z-2|=3}\frac{dz}{(z-\pi)\sin z}</span>，</p>
</dd>
<dt><span>4)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\oint_{|z|=4}\frac{z^3}{2+z}e^{\frac1z}\,dz</span>，</p>
</dd>
<dt><span>5)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\oint_{|z|=\frac12}\frac{1}{z^5\cos2z}\,dz</span>.</p>
</dd>
</dl>
</div>

## 三、计算定积分（14 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^\pi\frac{d\theta}{(1+2\cos^2\theta)^2}</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_{-\infty}^{+\infty}\frac{\cos x}{x^2-2x+5}\,dx</span>.</p>
</dd>
</dl>
</div>

## 四、利用拉氏变换解微分方程（10 分）

<div class="exam-body" v-pre>
<p><span class="tex-math tex-display">\begin{cases}
y''(t)-2y'(t)=te^{2t}\\
y(0)=0,\ y'(0)=0.
\end{cases}</span></p>
</div>

## 五、（8 分）

<div class="exam-body" v-pre>
<p>已知 <span class="tex-math">f(z)</span> 在复平面上除了二级极点 <span class="tex-math">z_1=0</span> 和一级级点（原文如此）<span class="tex-math">z_2=2</span> 外都解析，并且有 <span class="tex-math tex-display">\lim_{z\to+\infty}\frac{f(z)}{z+3}=1,\quad f(1)=8,\ f(3)=-\frac49,\ f(-1)=-\frac23,\ f(-2)=-\frac74</span> 求 <span class="tex-math">f(z)</span> 的表示式。</p>
</div>

## 六、（5 分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(z)</span> 在 <span class="tex-math">|z|&lt;1</span> 内解析，且 <span class="tex-math">f(0)=0</span>，定义函数 <span class="tex-math tex-display">\varphi(z)=
\begin{cases}
\dfrac{f(z)}{z}, &amp; \text{当 } z\ne0\\[2mm]
f'(0). &amp; \text{当 } z=0
\end{cases}</span> 求证：<span class="tex-math">\varphi(z)</span> 在 <span class="tex-math">|z|&lt;1</span> 内解析.</p>
</div>
