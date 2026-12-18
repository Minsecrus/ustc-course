---
title: "2017 年秋季学期微分几何期中试卷"
---

# 2017 年秋季学期微分几何期中试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/pdf/2017-fall-midterm.pdf) · [⬇️ 下载 PDF（55 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/differential-geometry/pdf/2017-fall-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/latex/2017-fall-midterm/2017-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/raw/2017-fall-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">\bm{r}=\bm{r}(u,v)</span> 为正则曲面片 <span class="tex-math">M</span> 的一个参数表示。任意给定一点 <span class="tex-math">p\in M</span>，用 <span class="tex-math">\bm{n}</span> 和 <span class="tex-math">X</span> 分别记该点处的单位长法向量和单位长切向量。</p>
<p>(1) <span class="tex-math">X</span> 和 <span class="tex-math">\bm{n}</span> 张成一个平面，该平面与曲面 <span class="tex-math">M</span> 相截所得到的曲线记为 <span class="tex-math">C</span>. 解释曲面 <span class="tex-math">M</span> 沿方向向量 <span class="tex-math">X</span> 的法曲率 <span class="tex-math">\kappa_X</span> 的几何意义。</p>
<p>(2) 曲面 <span class="tex-math">M</span> 在 <span class="tex-math">p</span> 点处的两个主曲率记为 <span class="tex-math">\kappa_1</span> 和 <span class="tex-math">\kappa_2</span>. 叙述并计算法曲率 <span class="tex-math">\kappa_X</span> 的 Euler 公式。</p>
<p>(3) 设 <span class="tex-math">\bm{n}_\phi</span> 为 <span class="tex-math">p</span> 点处的单位长向量，使得 <span class="tex-math">\langle\bm{n}_\phi,X\rangle=0</span>，并且 <span class="tex-math">\bm{n}_\phi</span> 与 <span class="tex-math">\bm{n}</span> 的夹角为 <span class="tex-math">\phi</span>，<span class="tex-math">0&lt;\phi\leqslant\pi</span>. <span class="tex-math">X</span> 和 <span class="tex-math">\bm{n}_\phi</span> 张成一个平面 <span class="tex-math">Q</span>，该平面与曲面 <span class="tex-math">M</span> 相截所得到的曲线记为 <span class="tex-math">C_\phi</span>.</p>
<p>在平面 <span class="tex-math">Q</span> 上取定由 <span class="tex-math">\{X,\bm{n}_\phi\}</span> 给出的定向。视 <span class="tex-math">C_\phi</span> 为定向平面 <span class="tex-math">Q</span> 上的一条平面曲线，其曲率记为 <span class="tex-math">\kappa_\phi</span>.</p>
<p>证明：<span class="tex-math">\kappa_X=\kappa_\phi\cdot\cos\phi</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（20 分）如果一条曲线的切向量与一个固定的方向交成定角，则称该曲线为一般螺线。</p>
<p>(1) 证明：一条曲率处处非零的正则参数曲线是一般螺线当且仅当这条曲线的挠率与曲率的比值是常数。</p>
<p>(2) 设 <span class="tex-math">C:\bm{r}=\bm{r}(s)</span> 是一弧长参数曲线，用 <span class="tex-math">\kappa(s)</span>，<span class="tex-math">\tau(s)</span> 分别表示曲线 <span class="tex-math">C</span> 的曲率和挠率，假定 <span class="tex-math">\kappa(s)</span> 处处非零，用 <span class="tex-math">\bm{t}(s)</span>，<span class="tex-math">\bm{b}(s)</span> 分别表示曲线 <span class="tex-math">C</span> 的单位长切向量和单位长副法向量。令 <span class="tex-math">\bm{\sigma}(s)=\tau(s)\bm{t}(s)+\kappa(s)\bm{b}(s)</span>.</p>
<p>证明：曲线 <span class="tex-math">C</span> 是一般螺线当且仅当向量 <span class="tex-math">\bm{\sigma}(s)</span> 有固定的方向。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">\bm{r}=\bm{r}(u,v)</span> 为正则曲面片 <span class="tex-math">M</span> 的一个参数表示。用 <span class="tex-math">\bm{n}</span> 记 <span class="tex-math">M</span> 的单位长法向量。曲面 <span class="tex-math">M</span> 的第三基本形式定义为 <span class="tex-math">\mathrm{III}:=\langle d\bm{n},d\bm{n}\rangle</span>.</p>
<p>如果曲面 <span class="tex-math">M</span> 的高斯映射 <span class="tex-math">\bm{g}</span> 为单射，则像集合 <span class="tex-math">\bm{g}(M)</span> 为一正则曲面片。</p>
<p>证明：<span class="tex-math">\mathrm{III}</span> 给出曲面 <span class="tex-math">\bm{g}(M)</span> 的第一基本形式，<span class="tex-math">-\mathrm{III}</span> 给出曲面 <span class="tex-math">\bm{g}(M)</span> 的第二基本形式。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（15 分）(1) 分别计算下列曲面的第一基本形式和高斯曲率。</p>
<p>(i) 旋转曲面 <span class="tex-math">\bm{r}(u,v)=(u\sin v,u\cos v,\log u)</span>.</p>
<p>(ii) 正螺面 <span class="tex-math">\widetilde{\bm{r}}(u,v)=(u\cos v,u\sin v,v)</span>.</p>
<p>(2) 给定两个正则曲面片，如果它们之间存在一个可逆映射，使得任意点的高斯曲率在该映射下保持不变。</p>
<p>问：第一基本形式在该映射下是否一定保持不变，并说明理由。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（30 分）对参数曲线 <span class="tex-math">C:\bm{r}=\bm{r}(s)</span>，其中 <span class="tex-math">s</span> 为弧长参数，用 <span class="tex-math">\kappa(s)</span>，<span class="tex-math">\tau(s)</span> 分别表示曲线的曲率和挠率，假定 <span class="tex-math">\kappa(s)</span> 处处非零，用 <span class="tex-math">\bm{n}(s)</span>，<span class="tex-math">\bm{b}(s)</span> 分别表示曲线 <span class="tex-math">C</span> 的单位长主法向量和单位长副法向量。那么方程 <span class="tex-math tex-display">\bm{r}(s,\theta)=\bm{r}(s)+\lambda\left(\cos\theta\,\bm{n}(s)+\sin\theta\,\bm{b}(s)\right),\ \lambda&gt;0\text{ 充分小},</span> 给出了围绕曲线 <span class="tex-math">C</span> 的管状曲面 <span class="tex-math">S</span>.</p>
<p>(1) 求出曲面 <span class="tex-math">S</span> 的第一基本形式和第二基本形式。</p>
<p>(2) 求出曲面 <span class="tex-math">S</span> 的椭圆点、双曲点和抛物点。</p>
<p>(3) 求出曲面 <span class="tex-math">S</span> 的高斯曲率、平均曲率。</p>
<p>(4) 求出曲面 <span class="tex-math">S</span> 的主曲率以及对应的主方向。</p>
</dd>
</dl>
</div>
