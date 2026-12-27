---
pageClass: material-page
title: "复变函数 B · 期末复习讲义"
---

# 复变函数 B · 期末复习讲义

<div class="exam-links">

[全部资料](/materials/) · [复变函数（A/B）](/math/complex-functions/) · [下载 PDF（172 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/math-review/pdf/complex-analysis-b-review.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/math-review/complex-analysis-b-review.tex)

</div>

> **复习提纲**　按复数与点集、复变函数、积分、级数、留数、拉普拉斯变换六节整理公式、例题与易错点。 据舒文炫 2022 年 11 月 10 日《复变函数 B》复习讲义第二版节编，略去当年考情预测。

<div class="exam-body" v-pre>
<p><span class="exam-note">（注：据舒文炫 2022 年 11 月 10 日《复变函数 B》复习讲义第二版节编，略去当年考情预测。）</span></p>
<p><strong>编排说明</strong>原讲义面向 2022 年班内复习，作者按课件与课本梳理重点，并在第二版修订错误、增补例子。下面保留六节提要、例 1 至例 10 和文末 9 道练习，补写若干推导与适用条件。当年对往年卷的分析只作历史背景，不作为当前考试范围。</p>
</div>

## 一、复数与平面点集

### 共轭、模与运算

<div class="exam-body" v-pre>
<p>令 <span class="tex-math">z=x+\mathrm{i}y</span>，<span class="tex-math">x,y\in\mathbb{R}</span>，<span class="tex-math">\mathrm{i}^2=-1</span>。<span class="tex-math">\mathbb{C}</span> 是域，不能赋予与域运算相容的全序。共轭 <span class="tex-math">\bar z=x-\mathrm{i}y</span>，模 <span class="tex-math">|z|=\sqrt{x^2+y^2}</span>。计算时常可保留复数形式， <span class="tex-math tex-display">\operatorname{Re}z=\frac{z+\bar z}{2},\quad\operatorname{Im}z=\frac{z-\bar z}{2\mathrm{i}},\quad
z\bar z=|z|^2,\quad \overline{zw}=\bar z\bar w,\quad \overline{z+w}=\bar z+\bar w.</span> <span class="tex-math">|z/w|=|z|/|w|</span>（<span class="tex-math">w\ne0</span>），<span class="tex-math">\big||z|-|w|\big|\le |z\pm w|\le|z|+|w|</span>。</p>
<p><strong>例 1</strong>若 <span class="tex-math">|z_1|=\lambda|z_2|</span>，<span class="tex-math">\lambda\ge0</span>，证明 <span class="tex-math">|z_1-\lambda^2z_2|=\lambda|z_1-z_2|</span>。</p>
<p>将两边平方后相减，交叉项抵消，差为 <span class="tex-math">(1-\lambda^2)(|z_1|^2-\lambda^2|z_2|^2)=0</span>。两边非负，即得结论。</p>
</div>

### 辐角与几何解释

<div class="exam-body" v-pre>
<p>对 <span class="tex-math">z\ne0</span>，以 <span class="tex-math">-\pi&lt;\arg z\le\pi</span> 表示辐角主值，全部辐角为 <span class="tex-math">\arg z+2k\pi,\ k\in\mathbb{Z}</span>。写 <span class="tex-math">z=r\mathrm{e}^{\mathrm{i}\theta}=r(\cos\theta+\mathrm{i}\sin\theta)</span>，则复数相乘对应模相乘、辐角相加。乘 <span class="tex-math">\mathrm{i}</span> 使向量逆时针旋转 <span class="tex-math">\pi/2</span>，<span class="tex-math">z/w</span> 的辐角给出从 <span class="tex-math">w</span> 到 <span class="tex-math">z</span> 的有向角。开 <span class="tex-math">n</span> 次方时先补上 <span class="tex-math">2k\pi</span>，再将辐角除以 <span class="tex-math">n</span>。</p>
<p><strong>例 2</strong>对 <span class="tex-math">n\ge2</span>，证明 <span class="tex-math">\displaystyle\prod_{k=1}^{n-1}\sin\frac{k\pi}n=\frac{n}{2^{n-1}}</span>。</p>
<p>多项式 <span class="tex-math">((1+z)^n-1)/z</span> 首一，常数项为 <span class="tex-math">n</span>，根为 <span class="tex-math">z_k=\mathrm{e}^{2\pi\mathrm{i}k/n}-1,\ 1\le k&lt;n</span>。比较常数项的模，再用 <span class="tex-math">|z_k|=2\sin(k\pi/n)</span> 即得。</p>
<p><strong>例 3</strong>若 <span class="tex-math">z_1,\ldots,z_n</span> 严格位于某条过原点直线的同一侧，证明 <span class="tex-math">\sum z_j\ne0</span> 且 <span class="tex-math">\sum 1/z_j\ne0</span>。</p>
<p>取单位法向量 <span class="tex-math">\nu</span> 使 <span class="tex-math">\operatorname{Re}(\bar\nu z_j)&gt;0</span>，则和向量在此方向上的投影为正。再用 <span class="tex-math">1/z_j=\bar z_j/|z_j|^2</span>，可知倒数在共轭方向 <span class="tex-math">\bar\nu</span> 上的投影均为正。</p>
</div>

### 点集与曲线

<div class="exam-body" v-pre>
<p><span class="tex-math">z_n\to z_0</span> 指任给 <span class="tex-math">\varepsilon&gt;0</span>，当 <span class="tex-math">n</span> 充分大时 <span class="tex-math">|z_n-z_0|&lt;\varepsilon</span>。这等价于实部、虚部分别收敛到相应分量。复数列同样满足 Cauchy 收敛准则。</p>
<p>点的某邻域包含在集合内，则为内点；包含在补集内，则为外点；每个邻域都同时碰到集合与补集，则为边界点。区域是非空的连通开集。连续曲线写为 <span class="tex-math">z(t)=x(t)+\mathrm{i}y(t)</span>，<span class="tex-math">a\le t\le b</span>。除两个端点可重合外无自交的曲线是简单曲线。Jordan 定理说明简单闭曲线把平面分成有界的内部与无界的外部。区域内每条简单闭曲线的内部仍包含在该区域中时，称其单连通。把无穷远点并入复平面得到扩充复平面，可用 Riemann 球面表示。</p>
</div>

## 二、复变函数

### 映射、连续与复可微

<div class="exam-body" v-pre>
<p>分式线性变换 <span class="tex-math">T(z)=(az+b)/(cz+d)</span> 要求 <span class="tex-math">ad-bc\ne0</span>。它在扩充复平面上将广义圆（圆或补上无穷远点的直线）变成广义圆。非恒等的此类变换至多有两个不动点。例子 <span class="tex-math">T(z)=(z-a)/(1-\bar a z)</span> 在 <span class="tex-math">|a|&lt;1</span> 时将单位圆盘映到自身。</p>
<p><span class="tex-math">f=u+\mathrm{i}v</span> 连续等价于 <span class="tex-math">u,v</span> 分别连续。沿两条路径趋向同一点得到不同极限足以否定极限存在；只检查若干条直线不能证明极限存在。复导数为 <span class="tex-math tex-display">f'(z_0)=\lim_{h\to0}\frac{f(z_0+h)-f(z_0)}{h}.</span> 复可微等价于 <span class="tex-math">u,v</span> 在相应点实可微，且满足 Cauchy–Riemann 方程 <span class="tex-math">u_x=v_y,\ u_y=-v_x</span>。于是 <span class="tex-math">f'=u_x+\mathrm{i}v_x=v_y-\mathrm{i}u_y</span>。在开集内处处复可微称为全纯或解析。若 <span class="tex-math">f'(z_0)\ne0</span>，局部伸缩率为 <span class="tex-math">|f'(z_0)|</span>，切向量转角为 <span class="tex-math">\arg f'(z_0)</span>，故保持相交曲线的有向角。</p>
</div>

### 调和函数与共轭调和函数

<div class="exam-body" v-pre>
<p><span class="tex-math tex-display">\partial_z=\tfrac12(\partial_x-\mathrm{i}\partial_y),\qquad
\partial_{\bar z}=\tfrac12(\partial_x+\mathrm{i}\partial_y),\qquad
\Delta=\partial_x^2+\partial_y^2=4\partial_z\partial_{\bar z}.</span> 实可微时，复可微等价于 <span class="tex-math">\partial_{\bar z}f=0</span>，且 <span class="tex-math">f'=\partial_zf</span>。全纯函数的实部、虚部均调和。由已知实部 <span class="tex-math">u</span> 求 <span class="tex-math">v</span>，先验 <span class="tex-math">\Delta u=0</span>，再积分 <span class="tex-math">\,\mathrm{d}v=-u_y\,\mathrm{d}x+u_x\,\mathrm{d}y</span>。在单连通区域上可得全局共轭调和函数，相差一个实常数。多连通域还需检查绕孔积分是否为零。</p>
<p>例如 <span class="tex-math">u=x^2-y^2</span>，有 <span class="tex-math">v_x=2y,\ v_y=2x</span>，得 <span class="tex-math">v=2xy+C</span>，故 <span class="tex-math">f=z^2+\mathrm{i}C</span>。若沿实轴先写出表达式再把实变量换为 <span class="tex-math">z</span>，要确认所得式解析，且实轴上相等的点在区域内有聚点。</p>
</div>

### 初等函数与分支

<div class="exam-body" v-pre>
<p><span class="tex-math">\mathrm{e}^z=\mathrm{e}^x(\cos y+\mathrm{i}\sin y)</span>，<span class="tex-math">\cos z=(\mathrm{e}^{\mathrm{i}z}+\mathrm{e}^{-\mathrm{i}z})/2</span>，<span class="tex-math">\sin z=(\mathrm{e}^{\mathrm{i}z}-\mathrm{e}^{-\mathrm{i}z})/(2\mathrm{i})</span>。复正弦、余弦并不有界，例如 <span class="tex-math">\sin(\mathrm{i}y)=\mathrm{i}\sinh y</span>。对数的全部值为 <span class="tex-math">\ln|z|+\mathrm{i}(\arg z+2k\pi)</span>，一般幂写作 <span class="tex-math">\exp(\alpha\log z)</span>。使用涉及对数、根式的积分公式时先选解析分支，并确认所用区域避开支点和割线。</p>
<p><strong>练习</strong><span class="tex-math">h&gt;0</span> 时，将从上半平面中去掉线段 <span class="tex-math">\{a+\mathrm{i}y\mid0&lt;y\le h\}</span> 的区域映到上半平面。可先平移，再考察 <span class="tex-math">\sqrt{(z-a)^2+h^2}</span> 的适当分支。</p>
</div>

## 三、解析函数的积分表示

### 参数化、估计和路径无关

<div class="exam-body" v-pre>
<p>对分段光滑曲线 <span class="tex-math">C:z=z(t),\ a\le t\le b</span>，若 <span class="tex-math">f=u+\mathrm{i}v</span> 在曲线上连续，则 <span class="tex-math tex-display">\int_C f(z)\,\mathrm{d}z=\int_a^b f(z(t))z'(t)\,\mathrm{d}t
=\int_C(u\,\mathrm{d}x-v\,\mathrm{d}y)+\mathrm{i}\int_C(v\,\mathrm{d}x+u\,\mathrm{d}y).</span> 圆周宜用 <span class="tex-math">z=a+R\mathrm{e}^{\mathrm{i}\theta}</span> 参数化。以弧长估计得 <span class="tex-math">\left|\int_C f\,\mathrm{d}z\right|\le\int_C |f|\,\mathrm{d}s\le\max_C|f|\cdot L(C)</span>。估计大圆弧或小圆弧时，分别算清函数大小和弧长的数量级。</p>
<p>若 <span class="tex-math">f</span> 在简单闭曲线及其内部解析，Cauchy 积分定理给出 <span class="tex-math">\oint_C f\,\mathrm{d}z=0</span>。多连通域中，若外边界与各孔边界都取逆时针方向，则 <span class="tex-math">\oint_{C_0}f\,\mathrm{d}z=\sum_j\oint_{C_j}f\,\mathrm{d}z</span>。若按区域的正向边界定向，内圈改为顺时针，全部边界积分之和为零。</p>
<p>连续函数在域内沿每条闭路积分为零时，<span class="tex-math">F(z)=\int_{z_0}^z f(\zeta)\,\mathrm{d}\zeta</span> 与路径无关，且 <span class="tex-math">F'=f</span>。单连通域上的全纯函数具备这一性质。反例是 <span class="tex-math">\mathbb{C}\setminus\{0\}</span> 上的 <span class="tex-math">1/z</span>，其沿单位圆正向积分等于 <span class="tex-math">2\pi\mathrm{i}</span>。</p>
</div>

### Cauchy 公式及推论

<div class="exam-body" v-pre>
<p>若 <span class="tex-math">f</span> 在正向简单闭曲线 <span class="tex-math">\gamma</span> 及其内部解析，<span class="tex-math">z</span> 为内部点，挖去以 <span class="tex-math">z</span> 为中心的小圆并取极限可得 <span class="tex-math tex-display">f^{(n)}(z)=\frac{n!}{2\pi\mathrm{i}}\oint_\gamma\frac{f(\zeta)}{(\zeta-z)^{n+1}}\,\mathrm{d}\zeta,\quad n=0,1,\ldots.</span> 特别地，若 <span class="tex-math">M_R=\max_{|\zeta-a|=R}|f(\zeta)|</span>，则 <span class="tex-math">|f^{(n)}(a)|\le n!M_R/R^n</span>。取 <span class="tex-math">n=0</span> 并用圆周参数，有平均值公式 <span class="tex-math tex-display">f(a)=\frac{1}{2\pi}\int_0^{2\pi}f(a+R\mathrm{e}^{\mathrm{i}\theta})\,\mathrm{d}\theta
=\frac{1}{2\pi R}\oint_{|z-a|=R}f(z)\,\mathrm{d}s.</span></p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>有界整函数为常数。若全局有界于 <span class="tex-math">M</span>，则 <span class="tex-math">|f'(a)|\le M/R</span>，令 <span class="tex-math">R\to\infty</span> 即知 <span class="tex-math">f'=0</span>。这就是 Liouville 定理。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>非常数复多项式 <span class="tex-math">P</span> 在 <span class="tex-math">\mathbb{C}</span> 中有零点。否则 <span class="tex-math">1/P</span> 是整函数，在无穷远处趋于零，因而有界，与上一条矛盾。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>最大模原理指出非常数全纯函数不能在域内取到模的局部最大值。若 <span class="tex-math">f</span> 在有界域的闭包上连续，则模的最大值在边界上取得。</p>
</dd>
</dl>
<p><strong>例 4</strong>若 <span class="tex-math">f</span> 在有界域 <span class="tex-math">D</span> 内解析、非常数、无零点，在闭包上连续，令 <span class="tex-math">m=\inf_{\partial D}|f|,\ M=\sup_{\partial D}|f|</span>。证明对 <span class="tex-math">z\in D</span> 有 <span class="tex-math">m&lt;|f(z)|&lt;M</span>。</p>
<p>上界直接用最大模原理。若 <span class="tex-math">m&gt;0</span>，对 <span class="tex-math">1/f</span> 用同一原理即得下界。若 <span class="tex-math">m=0</span>，下界来自域内无零点。</p>
</div>

## 四、解析函数的级数表示

### 收敛与 Taylor 展开

<div class="exam-body" v-pre>
<p>复级数收敛等价于实部与虚部级数分别收敛。<span class="tex-math">\sum|z_n|&lt;\infty</span> 蕴含绝对收敛。全纯函数项的级数若在域内每个紧集上一致收敛，则和函数全纯，可逐项求导并沿域内分段光滑曲线逐项积分。</p>
<p>幂级数 <span class="tex-math">\sum_{n\ge0}a_n(z-a)^n</span> 的收敛半径满足 <span class="tex-math">1/R=\limsup_{n\to\infty}\sqrt[n]{|a_n|}</span>，圆内绝对收敛，圆外发散，圆周逐点判断。若 <span class="tex-math">f</span> 在 <span class="tex-math">|z-a|&lt;R</span> 全纯，则其中唯一展开为 <span class="tex-math tex-display">f(z)=\sum_{n=0}^\infty\frac{f^{(n)}(a)}{n!}(z-a)^n.</span> 展开时先标明区域，再选择几何级数、指数、三角函数等已知展开。例如 <span class="tex-math">1/(1-z)</span> 在 <span class="tex-math">|z|&lt;1</span> 展开为 <span class="tex-math">\sum_{k\ge0}z^k</span>，在 <span class="tex-math">|z|&gt;1</span> 则是 <span class="tex-math">-\sum_{k\ge1}z^{-k}</span>。</p>
<p>若 <span class="tex-math">f(a)=\cdots=f^{(m-1)}(a)=0</span> 而 <span class="tex-math">f^{(m)}(a)\ne0</span>，称 <span class="tex-math">a</span> 为 <span class="tex-math">m</span> 阶零点。等价地，邻域内 <span class="tex-math">f(z)=(z-a)^mg(z)</span>，其中 <span class="tex-math">g</span> 全纯且 <span class="tex-math">g(a)\ne0</span>。不恒为零的全纯函数在区域内零点孤立，因此两全纯函数若在有域内聚点的点集上相同，则在全域相同。</p>
</div>

### Laurent 展开与孤立奇点

<div class="exam-body" v-pre>
<p>若 <span class="tex-math">f</span> 在圆环 <span class="tex-math">r&lt;|z-a|&lt;R</span> 内全纯，则有唯一展开 <span class="tex-math tex-display">f(z)=\sum_{n=-\infty}^{\infty}a_n(z-a)^n,\qquad
 a_n=\frac1{2\pi\mathrm{i}}\oint_{|\zeta-a|=\rho}\frac{f(\zeta)}{(\zeta-a)^{n+1}}\,\mathrm{d}\zeta,\quad r&lt;\rho&lt;R.</span> 负幂项构成主要部分。对孤立奇点 <span class="tex-math">a</span>，在去心圆盘内展开后可按下列情形判定。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>无负幂项，当且仅当邻近有界，等价于极限有限，此时可去。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>最低非零幂为 <span class="tex-math">-m</span>，即 <span class="tex-math">a</span> 为 <span class="tex-math">m</span> 阶极点，亦即 <span class="tex-math">1/f</span> 延拓后在 <span class="tex-math">a</span> 有 <span class="tex-math">m</span> 阶零点。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>负幂项有无限多项时为本性奇点。在其任意去心邻域内，函数值在复平面稠密；Picard 大定理还说明至多例外一个复值，其余复值均取到无限多次。</p>
</dd>
</dl>
<p>只有在某个 <span class="tex-math">|z|&gt;R</span> 上解析时才把无穷远点作为孤立点来讨论。令 <span class="tex-math">w=1/z</span>，在 <span class="tex-math">w=0</span> 检查 <span class="tex-math">f(1/w)</span> 即可。例如 <span class="tex-math">\mathrm{e}^z</span> 在无穷远点为本性奇点，而 <span class="tex-math">1/\sin z</span> 有无穷多个极点趋向无穷远点，不能这样分类。</p>
<p><strong>例 5</strong>原题设解析函数 <span class="tex-math">f</span> 在含 0 的区域 <span class="tex-math">D</span> 内不为零且 <span class="tex-math">|f(z)/z|\ge1</span>，欲证 <span class="tex-math">f(z)=c/z</span>，<span class="tex-math">|c|\ge1</span>。</p>
<p><span class="exam-errata">（勘误：原条件与结论不符，<span class="tex-math">D=\{|z|&lt;1\}</span>、<span class="tex-math">f=1</span> 即为反例。原稿证明使用的是 <span class="tex-math">|1/f(z)|\le|z|</span>，并需要在任意大圆上估计。）</span></p>
<p>按原证明所需条件，设 <span class="tex-math">f</span> 在 <span class="tex-math">\mathbb{C}\setminus\{0\}</span> 全纯且无零点，<span class="tex-math">|zf(z)|\ge1</span>。则 <span class="tex-math">1/(zf(z))</span> 有界，补上 0 后为有界整函数，故是非零常数 <span class="tex-math">1/c</span>，得到 <span class="tex-math">f=c/z</span>，<span class="tex-math">|c|\ge1</span>。</p>
<p><strong>例 6</strong>设 <span class="tex-math">f</span> 在 <span class="tex-math">\mathbb{C}\setminus\{2\}</span> 解析，2 为二阶极点，<span class="tex-math">|z|&gt;2015</span> 时 <span class="tex-math">|f(z)|&lt;M</span>，且 <span class="tex-math">f(0)=1,\ f(1)=2,\ f(3)=0</span>。求 <span class="tex-math">f</span>。</p>
<p>减去主要部分，剩下的整函数在大圆外有界，故为常数。设 <span class="tex-math">f=A/(z-2)^2+B/(z-2)+C</span>，由三点数据得到 <span class="tex-math">A=2/3,\ B=-1,\ C=1/3</span>。</p>
</div>

## 五、留数及其应用

### 从系数到围道积分

<div class="exam-body" v-pre>
<p><span class="tex-math">\operatorname{Res}(f,a)</span> 是 <span class="tex-math">f</span> 在 <span class="tex-math">a</span> 处 Laurent 展开的 <span class="tex-math">-1</span> 次幂项系数。若 <span class="tex-math">f</span> 在正向简单闭路 <span class="tex-math">C</span> 及其内部除有限个孤立奇点 <span class="tex-math">a_k</span> 外解析，且奇点均在曲线内部，则 <span class="tex-math tex-display">\oint_C f(z)\,\mathrm{d}z=2\pi\mathrm{i}\sum_k\operatorname{Res}(f,a_k).</span> 直接展开取系数最通用。若 <span class="tex-math">a</span> 是 <span class="tex-math">m</span> 阶极点，可用 <span class="tex-math tex-display">\operatorname{Res}(f,a)=
\frac1{(m-1)!}\lim_{z\to a}\frac{\mathrm d^{m-1}}{\mathrm dz^{m-1}}\big[(z-a)^mf(z)\big].</span> 若 <span class="tex-math">P,Q</span> 在 <span class="tex-math">a</span> 解析，<span class="tex-math">Q(a)=0,\ Q'(a)\ne0</span>，则 <span class="tex-math">\operatorname{Res}(P/Q,a)=P(a)/Q'(a)</span>。无穷远点留数为外环展开中 <span class="tex-math">z^{-1}</span> 的系数取负，即 <span class="tex-math tex-display">\operatorname{Res}(f,\infty)=-\frac1{2\pi\mathrm{i}}\oint_{|z|=R}f(z)\,\mathrm{d}z
=-\operatorname{Res}\left(\frac{f(1/w)}{w^2},0\right).</span> 此处 <span class="tex-math">R</span> 足够大。扩充平面上只有有限个孤立奇点时，包括无穷远点在内的全部留数之和为零。</p>
<p><strong>例 7</strong>求 <span class="tex-math">\displaystyle\oint_{|z|=3}\frac{z^{2021}}{z^{2022}-1}\,\mathrm{d}z</span>。在 <span class="tex-math">|z|&gt;1</span> 展开为 <span class="tex-math">z^{-1}(1-z^{-2022})^{-1}</span>，<span class="tex-math">z^{-1}</span> 的系数为 1，故积分为 <span class="tex-math">2\pi\mathrm{i}</span>。</p>
<p><strong>例 8</strong>求 <span class="tex-math">\displaystyle\oint_{|z|=2}\frac{\,\mathrm{d}z}{z^3(z^{10}-2)}</span>。所有有限极点均在圆内，外环上被积函数为 <span class="tex-math">z^{-13}(1-2z^{-10})^{-1}</span>，没有 <span class="tex-math">z^{-1}</span> 项，故积分为 0。</p>
</div>

### 单位圆代换与高阶极点

<div class="exam-body" v-pre>
<p>遇到三角函数的周期积分，可令 <span class="tex-math">z=\mathrm{e}^{\mathrm{i}\theta}</span>，用 <span class="tex-math">\cos\theta=(z+z^{-1})/2</span>、<span class="tex-math">\sin\theta=(z-z^{-1})/(2\mathrm{i})</span>、<span class="tex-math">\,\mathrm{d}\theta=\,\mathrm{d}z/(\mathrm{i}z)</span>。在 <span class="tex-math">|z|=R</span> 上，<span class="tex-math">\bar z=R^2/z</span>，沿逆时针方向有 <span class="tex-math">|\,\mathrm{d}z|=R\,\mathrm{d}\theta</span>。计算实轴广义积分时，先交代如何封闭围道，再逐段估计附加弧段。</p>
<p><strong>例 9（1）</strong>求 <span class="tex-math">\displaystyle\oint_{|z|=2}\frac{\mathrm{e}^{\bar z}|\,\mathrm{d}z|}{4z-\bar z+15}</span>。 令 <span class="tex-math">w=\bar z/2</span>，则 <span class="tex-math">z=2/w</span>。原圆取逆时针方向时 <span class="tex-math">w</span> 顺时针绕行，换回正向得 <span class="tex-math tex-display">\frac2{\mathrm{i}}\oint_{|w|=1}\frac{\mathrm{e}^{2w}}{8+15w-2w^2}\,\mathrm{d}w
 =\frac{4\pi\mathrm{e}^{-1}}{17}.</span> 分母的两个根为 <span class="tex-math">-1/2,8</span>，只有前者在单位圆内。</p>
<p><strong>例 9（2）</strong>求 <span class="tex-math">\displaystyle\oint_{|z|=1}\frac{z^{2020}}{(\sin z)^{2023}}\,\mathrm{d}z</span>。 圆内只有 <span class="tex-math">0</span> 一个三阶极点。由 <span class="tex-math">\sin z=z(1-z^2/6+O(z^4))</span>，被积函数为 <span class="tex-math">z^{-3}(1+2023z^2/6+O(z^4))</span>，故积分为 <span class="tex-math">2\pi\mathrm{i}\cdot2023/6</span>。</p>
</div>

### 辐角原理与 Rouché 定理

<div class="exam-body" v-pre>
<p>若 <span class="tex-math">f</span> 在正向简单闭路 <span class="tex-math">C</span> 及其内部亚纯，在 <span class="tex-math">C</span> 上没有零点和极点，则 <span class="tex-math tex-display">\frac1{2\pi\mathrm{i}}\oint_C\frac{f'(z)}{f(z)}\,\mathrm{d}z=N-P,</span> 其中 <span class="tex-math">N,P</span> 分别为内部零点和极点个数，均计重数。左侧是像曲线绕原点的圈数。若 <span class="tex-math">f,g</span> 在 <span class="tex-math">C</span> 及其内部全纯，且 <span class="tex-math">C</span> 上 <span class="tex-math">|g|&lt;|f|</span>，则 <span class="tex-math">f+g</span> 与 <span class="tex-math">f</span> 在内部的零点数相同，因为 <span class="tex-math">1+g/f</span> 在边界上的像不绕原点。</p>
<p><strong>例 10</strong>设 <span class="tex-math">\lambda&gt;1</span>。证明 <span class="tex-math">\lambda-z-\mathrm{e}^{-z}=0</span> 在右半平面恰有一个根，且为实根。</p>
<p>取半径 <span class="tex-math">R&gt;\lambda+1</span> 的右半圆及其直径。在圆弧上 <span class="tex-math">|\lambda-z|\ge R-\lambda&gt;1\ge|\mathrm{e}^{-z}|</span>，在虚轴上 <span class="tex-math">|\lambda-\mathrm{i}y|\ge\lambda&gt;1</span>。由 Rouché 定理，右半圆内零点数与 <span class="tex-math">\lambda-z</span> 相同，均为 1。可令 <span class="tex-math">R</span> 任意大。实函数 <span class="tex-math">\lambda-x-\mathrm{e}^{-x}</span> 在 <span class="tex-math">0</span> 处为正，在 <span class="tex-math">\lambda</span> 处为负，故唯一的根在 <span class="tex-math">(0,\lambda)</span>。</p>
</div>

## 六、拉普拉斯变换

### 定义与常用变换对

<div class="exam-body" v-pre>
<p>令 <span class="tex-math">h(t)</span> 为单位阶跃函数，<span class="tex-math">t&gt;0</span> 时为 1，<span class="tex-math">t&lt;0</span> 时为 0。以下讨论单边变换，原函数在负半轴上按零延拓。记 <span class="tex-math">p=\sigma+\mathrm{i}s</span>， <span class="tex-math tex-display">F(p)=\mathcal L[f](p)=\int_0^\infty f(t)\mathrm{e}^{-pt}\,\mathrm{d}t.</span> 若 <span class="tex-math">f</span> 在每个有限区间上分段光滑，且 <span class="tex-math">t\ge0</span> 时 <span class="tex-math">|f(t)|\le K\mathrm{e}^{ct}</span>，则 <span class="tex-math">F</span> 在 <span class="tex-math">\operatorname{Re}p&gt;c</span> 上存在并解析。在适用的反演条件下，取 <span class="tex-math">\sigma&gt;c</span>，于 <span class="tex-math">t&gt;0</span> 的连续点有 <span class="tex-math tex-display">f(t)=\frac1{2\pi\mathrm{i}}\int_{\sigma-\mathrm{i}\infty}^{\sigma+\mathrm{i}\infty}F(p)\mathrm{e}^{pt}\,\mathrm{d}p .</span> 在各自的收敛半平面内，下列对应式从左往右读是正变换，从右往左读是逆变换。 <span class="tex-math tex-display">\begin{align*}
1&amp;\longleftrightarrow\frac1p,&amp;
\mathrm{e}^{at}&amp;\longleftrightarrow\frac1{p-a},\\
\sin\omega t&amp;\longleftrightarrow\frac{\omega}{p^2+\omega^2},&amp;
\cos\omega t&amp;\longleftrightarrow\frac{p}{p^2+\omega^2},\\
\sinh\omega t&amp;\longleftrightarrow\frac{\omega}{p^2-\omega^2},&amp;
\cosh\omega t&amp;\longleftrightarrow\frac{p}{p^2-\omega^2}.
\end{align*}</span></p>
</div>

### 计算规则与初值问题

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\mathcal L[f]=F,\ \mathcal L[g]=G</span>。在变换及相应导数、积分存在的范围内， <span class="tex-math tex-display">\begin{align*}
\mathcal L[af+bg]&amp;=aF+bG,&amp;
\mathcal L[f(\alpha t)]&amp;=\alpha^{-1}F(p/\alpha)\quad(\alpha&gt;0),\\
\mathcal L[\mathrm{e}^{\lambda t}f(t)]&amp;=F(p-\lambda),&amp;
\mathcal L[(-t)^nf(t)]&amp;=F^{(n)}(p),\\
\mathcal L[f']&amp;=pF(p)-f(0+),&amp;
\mathcal L\left[\int_0^t f(s)\,\mathrm{d}s\right]&amp;=F(p)/p,\\
\mathcal L[f(t-\tau)h(t-\tau)]&amp;=\mathrm{e}^{-p\tau}F(p)\quad(\tau&gt;0),&amp;
\mathcal L[f*g]&amp;=FG.
\end{align*}</span> 其中 <span class="tex-math">(f*g)(t)=\int_0^t f(s)g(t-s)\,\mathrm{d}s</span>。若 <span class="tex-math">F</span> 为严格真有理函数，反演直线在全部极点 <span class="tex-math">p_k</span> 右侧，则 <span class="tex-math">t&gt;0</span> 时可用 <span class="tex-math">\sum_k\operatorname{Res}(F(p)\mathrm{e}^{pt},p_k)</span> 求逆变换。</p>
<p>求解常微分方程初值问题时，先对方程两边作变换并代入初值，解出 <span class="tex-math">Y(p)</span>，再分解、查变换对或用留数反演。最后检查原方程和初值。例如 <span class="tex-math">y''+4y=0,\ y(0)=1,\ y'(0)=2</span> 给出 <span class="tex-math">(p^2+4)Y=p+2</span>，故 <span class="tex-math">y(t)=\cos 2t+\sin 2t</span>。</p>
</div>

## 附录　原讲义综合练习

<div class="exam-body" v-pre>
<p>原稿将以下练习附在往年卷分析之后。题号沿用原稿，有些命题需要补充条件，已在相应位置标明。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">f</span> 是区域 <span class="tex-math">D</span> 上的非常数全纯函数且无零点。证明 <span class="tex-math">\log|f|</span> 在 <span class="tex-math">D</span> 上调和，而 <span class="tex-math">p&gt;0</span> 时 <span class="tex-math">|f|^p</span> 不调和，并证明 <span class="tex-math">\Delta|f|^p=p^2|f|^{p-2}|f'|^2</span>。</p>
<p><strong>提示</strong>用 <span class="tex-math">|f|^2=f\bar f</span> 和 <span class="tex-math">\Delta=4\partial_z\partial_{\bar z}</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">|a_k|&lt;1,\ k=1,\ldots,n</span>，令 <span class="tex-math tex-display">f(z)=\prod_{k=1}^n\frac{a_k-z}{1-\overline{a_k}z}.</span> 证明 <span class="tex-math">|b|&lt;1</span> 时 <span class="tex-math">f(z)=b</span> 在 <span class="tex-math">|z|&lt;1</span> 内恰有 <span class="tex-math">n</span> 个根；<span class="tex-math">|b|&gt;1</span> 时在单位圆外恰有 <span class="tex-math">n</span> 个根。</p>
<p><strong>提示</strong>在单位圆上逐因子取模，使用 Rouché 定理。外部情形再用 <span class="tex-math">z\mapsto1/\bar z</span>。</p>
<p><span class="exam-note">（注：计重数，第二问需把无穷远点计入外域。如 <span class="tex-math">n=1,\ a_1=1/2,\ b=2</span>，唯一原像在无穷远点。）</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">f</span> 在闭圆盘 <span class="tex-math">|z|\le R</span> 的邻域内全纯，边界没有零点，内部零点数为 <span class="tex-math">N</span>（计重数）。证明 <span class="tex-math">\displaystyle\max_{|z|=R}\operatorname{Re}\left(z\frac{f'(z)}{f(z)}\right)\ge N</span>。</p>
<p><strong>提示</strong>辐角原理中令 <span class="tex-math">z=R\mathrm{e}^{\mathrm{i}\theta}</span>，对实部取平均值。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>给定 <span class="tex-math">0&lt;r&lt;1</span>。证明 <span class="tex-math">n</span> 充分大时，多项式 <span class="tex-math">1+2z+3z^2+\cdots+nz^{n-1}</span> 在 <span class="tex-math">|z|&lt;r</span> 内没有根。</p>
<p><span class="exam-errata">（勘误：原稿第三项误排为 <span class="tex-math">3z</span>。在 <span class="tex-math">|z|\le r</span> 上级数一致收敛至 <span class="tex-math">(1-z)^{-2}</span>，可用 Rouché 定理。）</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">f</span> 在 <span class="tex-math">|z|&gt;R</span> 上全纯。若无穷远点可去，证明 <span class="tex-math">\operatorname{Res}(f,\infty)=\lim_{z\to\infty}z^2 f'(z)</span>。若无穷远点为 <span class="tex-math">m</span> 阶极点，证明 <span class="tex-math tex-display">\operatorname{Res}(f,\infty)=\frac{(-1)^m}{(m+1)!}\lim_{z\to\infty}z^{m+2}f^{(m+1)}(z).</span> <strong>提示</strong>对外环上的 Laurent 展开逐项求导，辨认 <span class="tex-math">z^{-1}</span> 项的贡献。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>已知 <span class="tex-math">n&lt;R^3&lt;n+1,\ n\in\mathbb{N}</span>。计算 <span class="tex-math tex-display">\oint_{|z|=R}\frac{z^2}{\mathrm{e}^{2\pi\mathrm{i}z^3}-1}\,\mathrm{d}z .</span> <span class="exam-errata">（勘误：原提示给出 <span class="tex-math">n+1</span>。实际令 <span class="tex-math">w=z^3</span>，像圆被绕三次，与微分中的 <span class="tex-math">1/3</span> 抵消。<span class="tex-math">|w|&lt;R^3</span> 内有 <span class="tex-math">-n,\ldots,n</span> 共 <span class="tex-math">2n+1</span> 个极点，各留数为 <span class="tex-math">1/(2\pi\mathrm{i})</span>，故积分为 <span class="tex-math">2n+1</span>。）</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>若 <span class="tex-math">f</span> 在 <span class="tex-math">D=\{|z|&lt;1\}</span> 上全纯，证明 <span class="tex-math">2|f'(0)|\le\sup_{z,w\in D}|f(z)-f(w)|</span>，并证明等号成立当且仅当 <span class="tex-math">f(z)=a_0+a_1z</span>。</p>
<p><strong>提示</strong>用 Cauchy 公式，并注意对 <span class="tex-math">0&lt;r&lt;1</span> 有 <span class="tex-math tex-display">\int_0^{2\pi}\mathrm{e}^{-\mathrm{i}\theta}f(r\mathrm{e}^{\mathrm{i}\theta})\,\mathrm{d}\theta
=-\int_0^{2\pi}\mathrm{e}^{-\mathrm{i}\theta}f(-r\mathrm{e}^{\mathrm{i}\theta})\,\mathrm{d}\theta.</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p><span class="tex-math">f</span> 在扩充复平面上除极点 <span class="tex-math">1,2,\infty</span> 外全纯，三处 Laurent 展开的主要部分分别为 <span class="tex-math">\displaystyle \frac1{z-1},\ \frac1{z-2}+\frac1{(z-2)^2},\ z+z^2</span>。若 <span class="tex-math">f(0)=0</span>，求 <span class="tex-math">f(z)</span>。</p>
<p><strong>提示</strong>减去全部主要部分后，余下函数在扩充复平面上全纯，因而为常数。</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>设 <span class="tex-math">0&lt;a_0&lt;a_1&lt;\cdots&lt;a_n</span>，证明三角多项式 <span class="tex-math">a_0+a_1\cos\theta+\cdots+a_n\cos n\theta</span> 在 <span class="tex-math">(0,2\pi)</span> 中有 <span class="tex-math">2n</span> 个不同的零点。</p>
</dd>
</dl>
</div>
