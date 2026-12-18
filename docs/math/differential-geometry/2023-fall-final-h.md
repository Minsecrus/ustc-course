---
title: "2023 年秋季学期微分几何（H）期末试卷"
---

# 2023 年秋季学期微分几何（H）期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/pdf/2023-fall-final-h.pdf) · [⬇️ 下载 PDF（66 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/differential-geometry/pdf/2023-fall-final-h.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/latex/2023-fall-final-h/2023-fall-final-h.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/raw/2023-fall-final-h.pdf)

</div>

<div class="exam-body" v-pre>
<p>说明：试题中，<span class="tex-math">\mathbb{R}^3</span> 等同于欧氏空间 <span class="tex-math">\mathbb{E}^3</span>。</p>
<dl class="exam-list">
<dt><span>20分</span></dt>
<dd>
<p>设 <span class="tex-math">r\colon(0,\ell)\to\mathbb{R}^3</span> 为一条弧长参数的正则曲线。记 <span class="tex-math">\kappa,\tau\colon(0,\ell)\to\mathbb{R}</span> 分别为其曲率和挠率，其中 <span class="tex-math">\kappa&gt;0</span>。记 <span class="tex-math tex-display">e_1(s),\,e_2(s),\,e_3(s),\quad s\in(0,\ell)</span> 为其 Frenet 标架。</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>[5分] 写出其 Frenet 标架的运动方程。</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>[5分] 证明该曲线的主法标线 <span class="tex-math">s\mapsto e_2(s)</span>，<span class="tex-math">s\in(0,\ell)</span> 是一条正则曲线。</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>[10分] 求该曲线的主法标线作为单位球面（取其上单位法向量为外法向）上曲线的测地曲率。</p>
</dd>
</dl>
</dd>
<dt><span>20分</span></dt>
<dd>
<p>设 <span class="tex-math">r\colon D\to\mathbb{R}^3</span> 为一正则曲面。记 <span class="tex-math">n</span> 为其单位法向量，<span class="tex-math">\{r_u,r_v,n\}</span> 为其自然标架。记 <span class="tex-math">E,F,G,L,M,N</span> 为其第一、第二基本形式的系数函数，<span class="tex-math">K</span> 为其高斯曲率函数。</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>[8分] 证明 <span class="tex-math tex-display">K\,|r_u\wedge r_v|\,\mathcal{R}_{\frac{\pi}{2}}(r_u)=\frac{LN-M^2}{EG-F^2}(Er_v-Fr_u),</span> 其中 <span class="tex-math">\mathcal{R}_{\frac{\pi}{2}}(r_u)</span> 为将 <span class="tex-math">r_u</span> 逆时针旋转 <span class="tex-math">\frac{\pi}{2}</span> 所得向量，也即 <span class="tex-math tex-display">\mathcal{R}_{\frac{\pi}{2}}(r_u)=|r_u|\,\frac{r_v^{\perp}}{|r_v^{\perp}|},\quad r_v^{\perp}:=r_v-\left\langle r_v,\frac{r_u}{|r_u|}\right\rangle\frac{r_u}{|r_u|}.</span></p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>[4分] 写出 Weigarten 变换 <span class="tex-math">\mathcal{W}</span> 在基 <span class="tex-math">\{r_u,r_v\}</span> 下的矩阵表示。</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>[8分] 证明 <span class="tex-math tex-display">\frac{D}{dv}\frac{D}{du}r_u-\frac{D}{du}\frac{D}{dv}r_u=K\,|r_u\wedge r_v|\,\mathcal{R}_{\frac{\pi}{2}}(r_u),</span> 其中 <span class="tex-math">\frac{D}{du},\frac{D}{dv}</span> 为协变导数。</p>
</dd>
</dl>
</dd>
<dt><span>20分</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{S}^2</span> 为三维欧氏空间中的单位球面（作为三维欧氏空间中的整体曲面）。定义集合 <span class="tex-math">\mathbb{P}^2:=\{\{p,-p\}:p\in\mathbb{S}^2\}</span>。定义映射 <span class="tex-math tex-display">f\colon\mathbb{S}^2\to\mathbb{P}^2:\ p\mapsto\{p,-p\}.</span> 定义 <span class="tex-math">\mathbb{P}^2</span> 的子集 <span class="tex-math">U</span> 为开集当且仅当 <span class="tex-math">f^{-1}(U)</span> 为 <span class="tex-math">\mathbb{S}^2</span> 的开集。易见 <span class="tex-math">\mathbb{P}^2</span> 为一抽象拓扑曲面。</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>[8分] 说明如何选取 <span class="tex-math">\mathbb{P}^2</span> 的光滑结构，使其成为一个抽象光滑曲面，且映射 <span class="tex-math">f</span> 成为光滑映射。</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>[5分] 计算上述光滑映射 <span class="tex-math">f</span> 的秩。</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>[7分] 记 <span class="tex-math">g_0</span> 为 <span class="tex-math">\mathbb{S}^2</span> 的标准度量，即由三维欧氏空间度量诱导的度量。构造 <span class="tex-math">\mathbb{P}^2</span> 上的黎曼度量使其具有常高斯曲率 <span class="tex-math">1</span>。</p>
</dd>
</dl>
</dd>
<dt><span>16分</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{S}^2</span> 为三维欧氏空间中的单位球面（作为三维欧氏空间中的整体曲面，设球心为原点）。</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>[8分] 判断 <span class="tex-math">\mathbb{S}^2</span> 上是否存在处处非零的光滑切向量场？如有请构造，如没有请说明理由。</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>[8分] 判断 <span class="tex-math">\mathbb{S}^2\setminus\{(0,0,1)\}</span> 上是否存在沿其上任何光滑曲线均平行的非零光滑切向量场？如有请构造，如没有请说明理由。</p>
</dd>
</dl>
</dd>
<dt><span>24分</span></dt>
<dd>
<p>设 <span class="tex-math">D\subset\mathbb{R}^2</span> 为一欧氏区域，<span class="tex-math">\phi\colon D\to(0,\frac{\pi}{2})</span> 为一光滑函数。定义 <span class="tex-math tex-display">\begin{gathered}
\mathrm{I}=\cos^2\phi\,du\otimes du+\sin^2\phi\,dv\otimes dv,\\
\mathrm{II}=\sin\phi\cos\phi\,(du\otimes du-dv\otimes dv).
\end{gathered}</span></p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>[4分] 设若存在正则曲面片 <span class="tex-math">r\colon D\to\mathbb{R}^3</span> 以 <span class="tex-math">\mathrm{I},\mathrm{II}</span> 为其第一、第二基本形式，证明 <span class="tex-math tex-display">e_1:=\frac{r_u}{\cos\phi},\quad e_2:=\frac{r_v}{\sin\phi}</span> 为其正交活动标架。</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>[10分] 设若存在正则曲面片 <span class="tex-math">r\colon D\to\mathbb{R}^3</span> 以 <span class="tex-math">\mathrm{I},\mathrm{II}</span> 为其第一、第二基本形式，求其在 (i) 中正交活动标架下的五个微分 <span class="tex-math">1</span> 形式： <span class="tex-math tex-display">w^1,\,w^2,\,w_1^2,\,w_1^3,\,w_2^3.</span></p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>[10分] 给出存在正则曲面片 <span class="tex-math">r\colon D\to\mathbb{R}^3</span> 以 <span class="tex-math">\mathrm{I},\mathrm{II}</span> 为其第一、第二基本形式的（<span class="tex-math">\phi</span> 应满足的）充要条件。</p>
</dd>
</dl>
</dd>
</dl>
</div>
