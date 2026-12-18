---
title: "2020 年秋季学期微分几何期中试卷"
---

# 2020 年秋季学期微分几何期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/differential-geometry/2020-fall-midterm-answers) / [试题+答案](/math/differential-geometry/2020-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/pdf/2020-fall-midterm.pdf) · [⬇️ 下载 PDF（68 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/differential-geometry/pdf/2020-fall-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/latex/2020-fall-midterm/2020-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/raw/2020-fall-midterm.pdf)

</div>

## 第一部分：基本概念和性质（25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>5 分</span></dt>
<dd>
<p>叙述三维欧氏空间 <span class="tex-math">\mathbb{E}^3</span> 中的曲线上的 Frenet 标架运动方程，即 Frenet 公式：</p>
</dd>
<dt><span>3 分</span></dt>
<dd>
<p><span class="tex-math">\mathbb{E}^3</span> 中曲率为正常数且挠率为非零常数的曲线是<span class="blank"></span>.</p>
</dd>
<dt><span>9 分</span></dt>
<dd>
<p>设 <span class="tex-math">S</span> 为 <span class="tex-math">\mathbb{E}^3</span> 中一张曲面，参数表示是 <span class="tex-math">\mathbf{r}=\mathbf{r}(u,v)</span>，<span class="tex-math">(u,v)\in D\subset\mathbb{R}^2</span>. 记 <span class="tex-math">E,F,G</span> 为曲面 <span class="tex-math">S</span> 的第一基本形式的系数，<span class="tex-math">L,M,N</span> 为第二基本形式的系数。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>请写出求曲面 <span class="tex-math">S</span> 的面积的公式<span class="blank"></span>.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>Gauss 曲率 <span class="tex-math">K=</span><span class="blank"></span>.</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>当曲面一点 <span class="tex-math">p\in S</span> 处的 Gauss 曲率 <span class="tex-math">K</span> 满足<span class="blank"></span>时，我们称该点为双曲点。</p>
</dd>
</dl>
</dd>
<dt><span>4 分</span></dt>
<dd>
<p>设 <span class="tex-math">S</span> 为 <span class="tex-math">\mathbb{E}^3</span> 中一张曲面，其第二基本形式 <span class="tex-math">II</span> 和 Weingarten 变换 <span class="tex-math">\mathcal{W}</span> 满足如下关系：对曲面上一点 <span class="tex-math">p\in S</span> 处的任意两个切向量 <span class="tex-math">\vec v,\vec w\in T_pS</span>，有<span class="blank"></span>.</p>
</dd>
<dt><span>4 分</span></dt>
<dd>
<p>曲面 <span class="tex-math">S</span> 上一点 <span class="tex-math">p</span> 沿某个单位切向量 <span class="tex-math">\vec v\in T_pS</span> 的法曲率 <span class="tex-math">\kappa_n(\vec v)</span> 可由该点处的两个主曲率 <span class="tex-math">\kappa_1,\kappa_2</span> 和 <span class="tex-math">\vec v</span> 与其中一个主方向 <span class="tex-math">e_1</span> 的夹角 <span class="tex-math">\theta</span> 唯一决定。请写出这个关系式<span class="blank"></span>.</p>
</dd>
</dl>
</div>

## 第二部分：计算和证明题（75 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>20 分</span></dt>
<dd>
<p>设 <span class="tex-math">\alpha:I\to\mathbb{E}^3</span> 是 3 维欧氏空间中的正则曲线，曲率函数 <span class="tex-math">\kappa(s)&gt;0</span>，<span class="tex-math">\forall\, s\in I</span>，<span class="tex-math">s</span> 为弧长参数。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>证明存在向量场 <span class="tex-math">\omega:I\to\mathbb{E}^3</span> 满足 <span class="tex-math tex-display">\begin{align*}
    \dot{\mathbf{t}}(s)&amp;=\omega(s)\wedge\mathbf{t}(s)\\
    \dot{\mathbf{n}}(s)&amp;=\omega(s)\wedge\mathbf{n}(s)\\
    \dot{\mathbf{b}}(s)&amp;=\omega(s)\wedge\mathbf{b}(s)
\end{align*}</span> 上式中的 <span class="tex-math">\cdot</span> 代表对 <span class="tex-math">s</span> 求导数，即 <span class="tex-math">\dot{\mathbf{t}}(s)=\frac{d}{ds}\mathbf{t}(s)</span>. 向量场 <span class="tex-math">\omega(s)</span> 称为曲线的角速度场。 [提示：将 <span class="tex-math">\omega(s)</span> 用 Frenet 标架待定系数表示出来，代入上述方程求解系数]</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>证明以 <span class="tex-math">\alpha(s)</span> 为准线，<span class="tex-math">\omega(s)</span> 为直母线的方向向量的直纹面 <span class="tex-math tex-display">\mathbf{r}(s,t)=\alpha(s)+t\omega(s)</span> 是可展曲面。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>证明 <span class="tex-math">\omega(s)\equiv\omega_0</span>，<span class="tex-math">\forall\, s\in I</span> 当且仅当曲线 <span class="tex-math">\alpha(s)</span> 是圆柱螺旋线。</p>
</dd>
</dl>
</dd>
<dt><span>20 分</span></dt>
<dd>
<p>Enneper 曲面是一个由参数表示 <span class="tex-math tex-display">r(u,v)=\left(u-\frac{u^3}{3}+uv^2,\ v-\frac{v^3}{3}+vu^2,\ u^2-v^2\right)</span> 给出的曲面。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>证明 Enneper 曲面是极小曲面；</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>求 Enneper 曲面上的曲率线（即切向量为主方向的曲线），并证明曲率线为平面曲线；</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>求 Enneper 曲面上的渐近曲线（即切向量的法曲率为零的曲线），并说明渐近曲线处处正交。</p>
</dd>
</dl>
</dd>
<dt><span>20 分</span></dt>
<dd>
<p>设 <span class="tex-math">S:r=r(u,v)</span> 为正则参数曲面且 Gauss 曲率 <span class="tex-math">K</span> 处处非零，<span class="tex-math">\mathbf{n}=\mathbf{n}(u,v)</span> 为 <span class="tex-math">S</span> 的单位法向量。定义 <span class="tex-math">S</span> 的平行曲面为 <span class="tex-math tex-display">\tilde S:\quad \tilde r(u,v)=r(u,v)+\lambda\mathbf{n}(u,v),</span> 其中 <span class="tex-math">\lambda&gt;0</span> 是充分小的数。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>证明曲面 <span class="tex-math">S</span> 和 <span class="tex-math">\tilde S</span> 在对应点的切平面平行；</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>设 <span class="tex-math">\kappa_1(p),\kappa_2(p)</span> 为 <span class="tex-math">p=r(u,v)\in S</span> 处的主曲率，对应的主方向为 <span class="tex-math">e_1,e_2\in T_pS</span>。证明 <span class="tex-math">e_1,e_2</span> 也为 <span class="tex-math">\tilde p=p+\lambda\mathbf{n}(u,v)</span> 处的主方向，对应的主曲率为 <span class="tex-math tex-display">\tilde\kappa_i(\tilde p)=\frac{\kappa_i(p)}{1-\lambda\kappa_i(p)},\quad i=1,2</span> [提示：可设 <span class="tex-math">e_1=ar_u+br_v</span>，利用 Weingarten 变换的定义 <span class="tex-math">\mathcal{W}(r_u)=-\mathbf{n}_u</span>，<span class="tex-math">\mathcal{W}(r_v)=-\mathbf{n}_v</span>，及主曲率的性质 <span class="tex-math">\mathcal{W}(e_1)=\kappa_1e_1</span>.]</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>证明曲面 <span class="tex-math">\tilde S</span> 和 <span class="tex-math">S</span> 的平均曲率和 Gauss 曲率满足如下关系： <span class="tex-math tex-display">\tilde K=\frac{K}{1-2H\lambda+K\lambda^2},\qquad \tilde H=\frac{H-\lambda K}{1-2H\lambda+K\lambda^2}</span> 并说明当曲面 <span class="tex-math">S</span> 具有常平均曲率 <span class="tex-math">H\equiv\frac{1}{2\lambda}</span> 时，曲面 <span class="tex-math">\tilde S</span> 具有常 Gauss 曲率 <span class="tex-math">\tilde K=\frac{1}{\lambda^2}</span>.</p>
</dd>
</dl>
</dd>
<dt><span>15 分</span></dt>
<dd>
<p>设 <span class="tex-math">S</span> 为 <span class="tex-math">\mathbb{E}^3</span> 中正则曲面，<span class="tex-math">\alpha(s)=r(u(s),v(s))</span> 为 <span class="tex-math">S</span> 上一条正则曲线，<span class="tex-math">p=\alpha(0)\in S</span>，<span class="tex-math">s</span> 为弧长参数。记 <span class="tex-math">\mathbf{t}=\alpha'(0)</span> 为曲线在 <span class="tex-math">p</span> 点处的切向量，<span class="tex-math">\mathbf{h}\in T_pS</span> 为曲面在 <span class="tex-math">p</span> 点处与 <span class="tex-math">\mathbf{t}</span> 正交的单位切向量，且 <span class="tex-math">\{\mathbf{t},\mathbf{h}\}</span> 与曲面的定向相同，即 <span class="tex-math">\mathbf{t}\wedge\mathbf{h}=\mathbf{n}</span>，其中 <span class="tex-math">\mathbf{n}</span> 为曲面 <span class="tex-math">S</span> 的单位法向量。定义曲线 <span class="tex-math">\alpha(s)\subset S</span> 在 <span class="tex-math">p=\alpha(0)</span> 处的测地挠率为 <span class="tex-math tex-display">\tau_g=\langle\frac{d\mathbf{n}}{ds}(0),\mathbf{h}\rangle,</span> 其中 <span class="tex-math">\mathbf{n}=\mathbf{n}(s)</span> 为曲面在 <span class="tex-math">\alpha(s)</span> 处的单位法向量。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>记 <span class="tex-math">\mathcal{W}:T_pS\to T_pS</span> 为曲面在 <span class="tex-math">p</span> 点处 Weingarten 变换，说明 <span class="tex-math tex-display">\frac{d\mathbf{n}}{ds}(0)=-\mathcal{W}(\frac{d\alpha}{ds}(0)).</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>设 <span class="tex-math">\kappa_1,\kappa_2</span> 为曲面在 <span class="tex-math">p</span> 点处的主曲率，<span class="tex-math">e_1,e_2</span> 为对应的单位正交主方向，且 <span class="tex-math">\{e_1,e_2,\mathbf{n}\}</span> 为正定向（即 <span class="tex-math">\mathbf{n}=e_1\wedge e_2</span>）。若 <span class="tex-math">e_1</span> 与 <span class="tex-math">\mathbf{t}</span> 的夹角为 <span class="tex-math">\varphi</span>，证明 <span class="tex-math tex-display">\tau_g=(\kappa_1-\kappa_2)\cos\varphi\sin\varphi.</span></p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>证明曲线 <span class="tex-math">\alpha(s)</span> 为曲面 <span class="tex-math">S</span> 上的曲率线当且仅当其测地挠率 <span class="tex-math">\tau_g</span> 恒为零。</p>
</dd>
</dl>
</dd>
</dl>
</div>
