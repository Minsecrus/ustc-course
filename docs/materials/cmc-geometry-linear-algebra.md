---
pageClass: material-page
title: "全国大学生数学竞赛 · 解析几何与线性代数"
---

# 全国大学生数学竞赛 · 解析几何与线性代数

<div class="exam-links">

[全部资料](/materials/) · [全国大学生数学竞赛](/math/cmc/) · [线性代数 B1](/math/linear-algebra-b1/) · [下载 PDF（174 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/math-review/pdf/cmc-geometry-linear-algebra.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/math-review/cmc-geometry-linear-algebra.tex)

</div>

> **专题练习**　含解析几何 27 题、线性代数 58 题，分列常用结论与部分提示。 据《全国大学生数学竞赛辅导讲座》相关专题重排，未见署名与讲座日期。

<div class="exam-body" v-pre>
<p><span class="exam-note">（注：据《全国大学生数学竞赛辅导讲座》相关专题重排，未见署名与讲座日期。）</span></p>
<p>讲座先列十组线性代数结论，再给出解析几何 27 题、线性代数 58 题。以下按原顺序保留题号和提示，统一符号与矩阵写法。提示不等于完整解答。部分原题未写明届次。</p>
</div>

## 一、常用知识点

### 1　行列式与逆矩阵

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A[I,J]</span> 表示取行集 <span class="tex-math">I</span>、列集 <span class="tex-math">J</span> 得到的子矩阵，各指标递增，冒号表示取全体。记 <span class="tex-math">\tau(\sigma)</span> 为逆序数。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>完全展开式为 <span class="tex-math">\det A=\sum_{\sigma\in S_n}(-1)^{\tau(\sigma)}\prod_i a_{i,\sigma(i)}</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>Binet–Cauchy 公式。<span class="tex-math">A,B</span> 依次为 <span class="tex-math">m\times n,n\times m</span> 矩阵时， <span class="tex-math">\det(AB)=\sum_{|J|=m}\det A[:,J]\det B[J,:]</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>Laplace 展开。固定 <span class="tex-math">k</span> 个行指标 <span class="tex-math">I</span>，则 <span class="tex-math tex-display">\det A=\sum_{|J|=k}(-1)^{\sum_{i\in I}i+\sum_{j\in J}j}\det A[I,J]\det A[I^c,J^c].</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>Schur 补。若 <span class="tex-math">A</span> 可逆，有 <span class="tex-math tex-display">\begin{pmatrix}A&amp;B\\ C&amp;D\end{pmatrix}
=\begin{pmatrix}I&amp;0\\ CA^{-1}&amp;I\end{pmatrix}
\begin{pmatrix}A&amp;0\\0&amp;D-CA^{-1}B\end{pmatrix}
\begin{pmatrix}I&amp;A^{-1}B\\0&amp;I\end{pmatrix}.</span> <span class="exam-errata">（勘误：原稿左因子左下角写成 <span class="tex-math">A^{-1}C</span>，按分块乘法应为 <span class="tex-math">CA^{-1}</span>。）</span></p>
</dd>
</dl>
</div>

### 2　相抵与合同标准形

<div class="exam-body" v-pre>
<p>域 <span class="tex-math">\mathbb F</span> 上秩为 <span class="tex-math">r</span> 的矩阵经可逆行列变换化为仅左上角有 <span class="tex-math">I_r</span> 的矩阵。对称矩阵合同于 <span class="tex-math">\operatorname{diag}(Q,0)</span>，其中 <span class="tex-math">Q</span> 可逆。零对角的反对称矩阵合同于 <span class="tex-math">\begin{pmatrix}0&amp;I\\-I&amp;0\end{pmatrix}\oplus0</span>。多项式矩阵可经幺模行列变换化为 Smith 标准形，非零对角元满足 <span class="tex-math">d_i\mid d_{i+1}</span>。</p>
</div>

### 3　矩阵秩不等式

<div class="exam-body" v-pre>
<p><span class="tex-math tex-display">\begin{align*}
\operatorname{rank}(AB)&amp;\le\min\{\operatorname{rank}A,\operatorname{rank}B\},\\
\operatorname{rank}A&amp;\le\operatorname{rank}(A\ B)\le\operatorname{rank}A+\operatorname{rank}B,\\
\operatorname{rank}\operatorname{diag}(A,B)&amp;=\operatorname{rank}A+\operatorname{rank}B\le\operatorname{rank}\begin{pmatrix}A&amp;C\\0&amp;B\end{pmatrix},\\
\operatorname{rank}(AB)+\operatorname{rank}(BC)&amp;\le\operatorname{rank}B+\operatorname{rank}(ABC).
\end{align*}</span> <strong>思考</strong>各不等式取等的充要条件是什么？</p>
</div>

### 4　线性方程组与广义逆

<div class="exam-body" v-pre>
<p><span class="tex-math">Ax=b</span> 有解当且仅当 <span class="tex-math">\operatorname{rank}(A\ b)=\operatorname{rank}A</span>。若 <span class="tex-math">ABA=A,\ BAB=B</span>，则 <span class="tex-math">B</span> 是这里采用的自反广义逆，此时有解当且仅当 <span class="tex-math">ABb=b</span>。复数域上若还满足 <span class="tex-math">(AB)^H=AB,\ (BA)^H=BA</span>，则 <span class="tex-math">B</span> 为 Moore–Penrose 逆，<span class="tex-math">Bb</span> 是最小范数的最小二乘解。<span class="tex-math">H</span> 表示共轭转置。</p>
</div>

### 5　相似标准形

<div class="exam-body" v-pre>
<p>记 <span class="tex-math">\varphi_A,d_A</span> 分别为特征多项式和最小多项式。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>当 <span class="tex-math">\varphi_A</span> 在基域上分裂时，<span class="tex-math">A</span> 可三角化。可对角化等价于有 <span class="tex-math">n</span> 个线性无关特征向量，等价于每个特征值的几何重数等于代数重数，也等价于 <span class="tex-math">d_A</span> 无重根。<span class="tex-math">f(A)</span> 的特征值为 <span class="tex-math">f(\lambda_i)</span>。Cayley–Hamilton 定理给出 <span class="tex-math">\varphi_A(A)=0</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>方程 <span class="tex-math">AX-XB=C</span> 有唯一解当且仅当 <span class="tex-math">\gcd(\varphi_A,\varphi_B)=1</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>在分裂域中，<span class="tex-math">\varphi_A=\prod_i(x-\lambda_i)^{n_i}</span>，其中 <span class="tex-math">\lambda_i</span> 各异。Jordan 形由 <span class="tex-math">\operatorname{rank}(A-\lambda_i I)^j</span>（<span class="tex-math">1\le j\le n_i</span>）唯一确定。特征零时，若 <span class="tex-math">\lambda\ne0,\ m\ge1</span>，则 <span class="tex-math">J_n(\lambda)^m</span> 相似于 <span class="tex-math">J_n(\lambda^m)</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>若 <span class="tex-math">\varphi_A=\prod_i p_i^{n_i}</span>，<span class="tex-math">p_i</span> 为互异首一不可约多项式，则可分解成特征多项式分别为 <span class="tex-math">p_i^{n_i}</span> 的对角块。<span class="tex-math">A</span> 相似于单个友矩阵当且仅当 <span class="tex-math">d_A=\varphi_A</span>。<span class="tex-math">A,B</span> 相似当且仅当 <span class="tex-math">xI-A,xI-B</span> 幺模相抵。<span class="tex-math">xI-A</span> 的最后一个不变因子是 <span class="tex-math">d_A</span>。</p>
</dd>
</dl>
</div>

### 6　可交换矩阵

<div class="exam-body" v-pre>
<p>与所有矩阵交换的只能是纯量矩阵。记 <span class="tex-math">Z(A)=\{B\mid AB=BA\}</span>，则 <span class="tex-math tex-display">\dim Z(A)=n^2-\operatorname{rank}(I\otimes A-A^T\otimes I).</span> <strong>思考</strong>如何借助 Jordan 分块计算右边的秩？当 <span class="tex-math">d_A=\varphi_A</span> 时 <span class="tex-math">Z(A)=\mathbb F[A]</span>。一般地，若 <span class="tex-math">B</span> 与 <span class="tex-math">Z(A)</span> 中每个元素都交换，则 <span class="tex-math">B\in\mathbb F[A]</span>。</p>
<p>两两可交换的复方阵有公共特征向量，可同时三角化。在一般域上可考虑公共不变子空间与分块上三角形。两两可交换的正规复方阵可同时酉对角化，实正规情形可同时正交化为准对角形。若矩阵子空间 <span class="tex-math">V</span> 中任意两元交换，则 <span class="tex-math">\dim V\le n^2/4+1</span>。</p>
</div>

### 7　正规矩阵与分解

<div class="exam-body" v-pre>
<p>酉矩阵的特征值模为 1，Hermite 矩阵的特征值为实数。任意复方阵 <span class="tex-math">A</span> 的特征值的实部落在 <span class="tex-math">(A+A^H)/2</span> 的最小、最大特征值之间，虚部则对应 <span class="tex-math">(A-A^H)/(2\mathrm{i})</span>。实、复矩阵均有 QR 分解与奇异值分解 <span class="tex-math">A=U\Sigma V^H</span>，<span class="tex-math">\Sigma</span> 的非零奇异值按降序排列。</p>
<p>复方阵正规当且仅当 <span class="tex-math">A^H</span> 是 <span class="tex-math">A</span> 的多项式，等价于可酉对角化。实正规矩阵的转置是它的实系数多项式，可正交相似成实标量块与 <span class="tex-math">\begin{pmatrix}a&amp;b\\-b&amp;a\end{pmatrix}</span>（<span class="tex-math">b\ne0</span>）的直和。正规矩阵可写成 <span class="tex-math">A=PS=SP</span>，其中 <span class="tex-math">P</span> 酉，<span class="tex-math">S</span> 为半正定 Hermite 矩阵；实情形分别为正交矩阵和实对称半正定矩阵。</p>
</div>

### 8　正定与半正定

<div class="exam-body" v-pre>
<p>Hermite 矩阵 <span class="tex-math">A</span> 正定等价于特征值全正、所有主子式全正、各阶主子式之和均正、顺序主子式全正，或 <span class="tex-math">A=P^HP</span> 且 <span class="tex-math">P</span> 列满秩。半正定对应非负特征值、所有主子式非负、各阶主子式之和非负，或 <span class="tex-math">A=P^HP</span>。仅检验顺序主子式非负不够。</p>
<p>若 <span class="tex-math">A,B</span> 均为 Hermite 矩阵，其中一个半正定，则 <span class="tex-math">AB</span> 特征值均实；两者均半正定则乘积的特征值非负且二者可同时合同对角化；两者均正定则乘积的特征值全正。</p>
</div>

### 9　线性空间与线性变换

<div class="exam-body" v-pre>
<p>子空间之和为直和当且仅当表示唯一，即 <span class="tex-math">U_i\cap\sum_{j\ne i}U_j=\{0\}</span> 对每个 <span class="tex-math">i</span> 成立。有限维、有限个子空间时还等价于和空间维数是各维数之和。<span class="tex-math">U</span> 在 <span class="tex-math">V</span> 中的补空间同构于 <span class="tex-math">V/U</span>，有限维时 <span class="tex-math">V^*\cong V</span>。对线性映射 <span class="tex-math">A:U\to V</span> 有 <span class="tex-math">\operatorname{im}A\cong U/\ker A</span>。</p>
<p>对变换 <span class="tex-math">A:V\to V</span>，<span class="tex-math">\ker f(A),\operatorname{im}f(A)</span> 均为 <span class="tex-math">A</span> 不变子空间，不变子空间的交与和也不变。记 <span class="tex-math">F_i=f_i(A)</span>，<span class="tex-math">g=\gcd(f_1,f_2)</span>，<span class="tex-math">h=\operatorname{lcm}(f_1,f_2)</span>，则 <span class="tex-math tex-display">\begin{align*}
\ker F_1\cap\ker F_2&amp;=\ker g(A),&amp;\operatorname{im}F_1+\operatorname{im}F_2&amp;=\operatorname{im}g(A),\\
\ker F_1+\ker F_2&amp;=\ker h(A),&amp;\operatorname{im}F_1\cap\operatorname{im}F_2&amp;=\operatorname{im}h(A).
\end{align*}</span> 若 <span class="tex-math">d_A=\prod_i f_i</span> 且各因子两两互素，则 <span class="tex-math">V=\bigoplus_i\ker f_i(A)</span>。向量 <span class="tex-math">\alpha</span> 的首一最小零化多项式 <span class="tex-math">d_{A,\alpha}=\prod_i f_i</span> 有同类分解时，可写 <span class="tex-math">\alpha=\sum_i\alpha_i</span>，使 <span class="tex-math">d_{A,\alpha_i}=f_i</span> 且 <span class="tex-math">\mathbb F[A]\alpha=\bigoplus_i\mathbb F[A]\alpha_i</span>。有限维空间可分解成循环子空间的直和。</p>
</div>

### 10　实、复内积空间

<div class="exam-body" v-pre>
<p>有限维内积空间有标准正交基，线性变换有伴随 <span class="tex-math">A^*</span>。有限维子空间 <span class="tex-math">U</span> 满足 <span class="tex-math">V=U\oplus U^\perp</span>。对标准正交向量组有 <span class="tex-math">\|\alpha\|^2\ge\sum_i|(\alpha,e_i)|^2</span>，若为标准正交基，则 <span class="tex-math">(\alpha,\beta)=\sum_i(\alpha,e_i)(e_i,\beta)</span>。若 <span class="tex-math">U</span> 对 <span class="tex-math">A</span> 不变，<span class="tex-math">U^\perp</span> 对 <span class="tex-math">A^*</span> 不变。另有 <span class="tex-math tex-display">\ker A^*A=\ker A=(\operatorname{im}A^*)^\perp=(\operatorname{im}A^*A)^\perp.</span> 交换 <span class="tex-math">A,A^*</span> 仍成立。正规性等价于对所有 <span class="tex-math">\alpha</span> 有 <span class="tex-math">\|A\alpha\|=\|A^*\alpha\|</span>，也等价于对任意 <span class="tex-math">\alpha,\beta</span> 有 <span class="tex-math">(A\alpha,A\beta)=(A^*\alpha,A^*\beta)</span>。</p>
</div>

## 二、解析几何往年题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求经过三条平行直线 <span class="tex-math">L_1:x=y=z</span>，<span class="tex-math">L_2:x-1=y=z+1</span>，<span class="tex-math">L_3:x=y+1=z-1</span> 的圆柱面方程。</p>
<p><strong>提示</strong>可先求对称轴上一点和半径，或作坐标变换。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知 <span class="tex-math">L:x=y=z</span>，<span class="tex-math">L':x=y/a=z-b</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>参数 <span class="tex-math">a,b</span> 满足什么条件时，两直线异面？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>两直线不重合时，求 <span class="tex-math">L'</span> 绕 <span class="tex-math">L</span> 旋转所得曲面 <span class="tex-math">\pi</span> 的方程并指出类型。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>非退化二次曲面 <span class="tex-math">\Sigma</span> 过以下九点。问它是哪一类曲面？ <span class="tex-math tex-display">\begin{array}{lll}
 A(1,0,0),&amp; B(1,1,2),&amp; C(1,-1,-2),\\
 D(3,0,0),&amp; E(3,1,2),&amp; F(3,-2,-4),\\
 G(0,1,4),&amp; H(3,-1,-2),&amp; I(5,2\sqrt2,8).
\end{array}</span> <strong>原提示</strong><span class="tex-math">A,B,C</span> 共线，<span class="tex-math">D,E,F</span> 共线。考虑单叶双曲面或柱面，原稿注明有无穷多个解。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>求过原点且与椭球面 <span class="tex-math">4x^2+5y^2+6z^2=1</span> 的交线为圆周的所有平面。</p>
<p><strong>提示</strong>交线上各点满足 <span class="tex-math">x^2+y^2+z^2=r^2</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>求过 <span class="tex-math">(1,2,7),(4,3,3),(5,-1,6),(\sqrt7,\sqrt7,0)</span> 的球面方程。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>已知 <span class="tex-math">A(1,0,1),B(1,1,2),C(1,-1,-2),D(3,1,0),E(3,1,2)</span>。求与平面 <span class="tex-math">ABC</span> 平行、与直线 <span class="tex-math">AD</span> 垂直且过 <span class="tex-math">E</span> 的直线方程。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>从原点作椭圆抛物面 <span class="tex-math">\Gamma:z=3x^2+4y^2+1</span> 的切锥面，求其方程。</p>
<p><strong>提示</strong>切平面过原点。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p><span class="tex-math">\Gamma</span> 是抛物线，<span class="tex-math">P</span> 是与焦点位于抛物线同侧的一点。过 <span class="tex-math">P</span> 的直线 <span class="tex-math">L</span> 与 <span class="tex-math">\Gamma</span> 围成的有界区域面积记为 <span class="tex-math">A(L)</span>。证明 <span class="tex-math">A(L)</span> 取最小值当且仅当 <span class="tex-math">P</span> 恰为 <span class="tex-math">L</span> 被 <span class="tex-math">\Gamma</span> 所截线段的中点。</p>
<p><strong>提示</strong>取 <span class="tex-math">P</span> 横坐标 <span class="tex-math">x_0</span>、两交点横坐标 <span class="tex-math">x_1,x_2</span> 和直线斜率 <span class="tex-math">k</span>，考察 <span class="tex-math">\displaystyle\frac{\,\mathrm{d}A}{\,\mathrm{d}k}=\int_{x_1}^{x_2}(x-x_0)\,\mathrm{d}x</span>。</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 为正常数，直线 <span class="tex-math">l</span> 与双曲线 <span class="tex-math">\Gamma:x^2-y^2=2\ (x&gt;0)</span> 围成的有限部分面积为 <span class="tex-math">A</span>。证明各弦中点的轨迹为双曲线，且 <span class="tex-math">l</span> 总是该轨迹的切线。</p>
<p><strong>提示</strong>换坐标使 <span class="tex-math">\Gamma</span> 满足 <span class="tex-math">xy=1</span>，注意取相应分支。</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>平面上半径均为 <span class="tex-math">r</span> 的两圆 <span class="tex-math">C_1,C_2</span> 外切于 <span class="tex-math">P</span>。<span class="tex-math">C_2</span> 沿 <span class="tex-math">C_1</span> 圆周无滑动滚动一周，原切点 <span class="tex-math">P</span> 随 <span class="tex-math">C_2</span> 运动的轨迹为 <span class="tex-math">\Gamma</span>。映射 <span class="tex-math">\gamma</span> 将 <span class="tex-math">Q</span> 映至射线 <span class="tex-math">PQ</span> 上的 <span class="tex-math">Q'</span>，满足 <span class="tex-math">\overrightarrow{PQ}\cdot\overrightarrow{PQ'}=R^2</span>（正常数），并在扩充平面上交换 <span class="tex-math">P</span> 与无穷远点。证明 <span class="tex-math">\gamma(\Gamma)</span> 在有限平面内为抛物线。</p>
<p><strong>提示</strong>用复数表示平面，令 <span class="tex-math">P=0</span>，两圆初始圆心分别为 <span class="tex-math">-r,r</span>。</p>
</dd>
<dt><span>11.</span></dt>
<dd>
<p>抛物面 <span class="tex-math">S:z=\frac12(x^2+y^2)</span> 外有定点 <span class="tex-math">P=(a,b,c)</span>，<span class="tex-math">a^2+b^2&gt;2c</span>。过 <span class="tex-math">P</span> 作 <span class="tex-math">S</span> 的所有切线，证明这些切线的切点共面。</p>
</dd>
<dt><span>12.</span></dt>
<dd>
<p>已知两条直线 <span class="tex-math tex-display">l_1:\frac{x-4}{1}=\frac{y-4}{-2}=\frac{z-8}{1},\qquad
l_2:\frac{x+1}{7}=\frac{y+1}{-6}=\frac{z+1}{1}.</span> 证明两直线异面；求公垂线的标准方程；求连接两线上任意两点（各取一点）的线段中点轨迹的一般方程。</p>
</dd>
<dt><span>13.</span></dt>
<dd>
<p>定点 <span class="tex-math">P</span> 到定直线 <span class="tex-math">l</span> 的距离为 <span class="tex-math">p</span>。一族球面均过 <span class="tex-math">P</span>，且截 <span class="tex-math">l</span> 所得弦长都是定值 <span class="tex-math">a</span>。求球心的轨迹。</p>
</dd>
<dt><span>14.</span></dt>
<dd>
<p>异面直线 <span class="tex-math">L_1,L_2</span> 分别过位置向量为 <span class="tex-math">a,b</span> 的点，单位方向向量分别为 <span class="tex-math">v,w</span>。证明存在唯一点对 <span class="tex-math">P\in L_1,Q\in L_2</span>，使 <span class="tex-math">PQ</span> 同时垂直于两条直线。用 <span class="tex-math">a,b,v,w</span> 表示 <span class="tex-math">P,Q</span> 的坐标。</p>
</dd>
<dt><span>15.</span></dt>
<dd>
<p>椭圆柱面 <span class="tex-math">S:x^2+2y^2=1</span> 与平面 <span class="tex-math">\sigma</span> 的交集为圆。求所有这样的平面 <span class="tex-math">\sigma</span> 的法向量。</p>
</dd>
<dt><span>16.</span></dt>
<dd>
<p>方向为常向量 <span class="tex-math">v</span> 的平行光照射椭球面 <span class="tex-math">S</span>，相切的光线在 <span class="tex-math">S</span> 上的切点形成曲线 <span class="tex-math">\Gamma</span>。证明 <span class="tex-math">\Gamma</span> 在一个过椭球中心的平面上。</p>
</dd>
<dt><span>17.</span></dt>
<dd>
<p>平面 <span class="tex-math">P</span> 交旋转抛物面 <span class="tex-math">\Gamma:z=\frac12(x^2+y^2)</span> 于曲线 <span class="tex-math">C</span>。判断 <span class="tex-math">C</span> 的类型并证明。</p>
</dd>
<dt><span>18.</span></dt>
<dd>
<p>平面 <span class="tex-math">P</span> 交单叶双曲面 <span class="tex-math">\Gamma:x^2+y^2-z^2=1</span> 于抛物线 <span class="tex-math">C</span>。求 <span class="tex-math">P</span> 的法线与 <span class="tex-math">z</span> 轴的夹角。</p>
</dd>
<dt><span>19.</span></dt>
<dd>
<p>椭球面 <span class="tex-math">S:x^2/a^2+y^2/b^2+z^2/c^2=1</span>（<span class="tex-math">a,b,c&gt;0</span>）外有点 <span class="tex-math">A(x_0,y_0,z_0)</span>。过 <span class="tex-math">A</span> 且与 <span class="tex-math">S</span> 相切的所有直线构成锥面 <span class="tex-math">\Sigma</span>。证明存在平面 <span class="tex-math">\Pi</span>，使 <span class="tex-math">S\cap\Sigma=S\cap\Pi</span>，并求 <span class="tex-math">\Pi</span> 的方程。</p>
</dd>
<dt><span>20.</span></dt>
<dd>
<p>给定马鞍面 <span class="tex-math">S:x^2-y^2=2z</span> 和平面 <span class="tex-math">\sigma:z=\alpha x+\beta y+\gamma</span>。求 <span class="tex-math">S</span> 上的点 <span class="tex-math">P</span>，使过 <span class="tex-math">P</span> 且落在 <span class="tex-math">S</span> 上的直线都平行于 <span class="tex-math">\sigma</span>。</p>
<p><strong>提示</strong>回忆马鞍面和单叶双曲面上的直线族方程。</p>
</dd>
<dt><span>21.</span></dt>
<dd>
<p><span class="tex-math">l_1</span> 为 <span class="tex-math">z</span> 轴，<span class="tex-math">l_2</span> 过 <span class="tex-math">(-1,0,0)</span> 和 <span class="tex-math">(0,1,1)</span>。动直线 <span class="tex-math">l</span> 分别与 <span class="tex-math">l_1,l_2</span> 共面，且与平面 <span class="tex-math">z=0</span> 平行。求动直线全体构成的曲面 <span class="tex-math">S</span> 的方程，并确定曲面类型。</p>
</dd>
<dt><span>22.</span></dt>
<dd>
<p>球面 <span class="tex-math">B_2</span> 在球面 <span class="tex-math">B_1</span> 所围球体的内部，两球面之间的闭区域为 <span class="tex-math">D</span>。圆球 <span class="tex-math">B</span> 含在 <span class="tex-math">D</span> 内且与 <span class="tex-math">B_1,B_2</span> 均相切。球 <span class="tex-math">B</span> 的球心轨迹所成曲面 <span class="tex-math">S</span> 是何种曲面？<span class="tex-math">B_1,B_2</span> 的球心是 <span class="tex-math">S</span> 的何种点？证明你的判断。</p>
</dd>
<dt><span>23.</span></dt>
<dd>
<p>设 <span class="tex-math">L_1,L_2</span> 是两条不垂直的异面直线，<span class="tex-math">B</span> 是其公垂线段中点。点 <span class="tex-math">A_i</span> 在 <span class="tex-math">L_i</span> 上滑动（<span class="tex-math">i=1,2</span>），满足 <span class="tex-math">A_1B\perp A_2B</span>。证明直线 <span class="tex-math">A_1A_2</span> 的轨迹是单叶双曲面。</p>
</dd>
<dt><span>24.</span></dt>
<dd>
<p>判断二次曲面 <span class="tex-math">2x^2+y^2+z^2+2xy-2xz=1</span> 的类型。</p>
</dd>
<dt><span>25.</span></dt>
<dd>
<p>考虑单叶双曲面 <span class="tex-math">S:x^2-y^2+z^2=1</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 <span class="tex-math">S</span> 上同一族中任意两条不同的直母线都是异面直线。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>同一族中两条不同的直母线分别过 <span class="tex-math">M_1(1,1,1),M_2(2,2,1)</span>。求它们的公垂线方程和两线间距离。</p>
</dd>
</dl>
</dd>
<dt><span>26.</span></dt>
<dd>
<p>设 <span class="tex-math">N(0,0,1)</span> 为单位球面 <span class="tex-math">S</span> 的北极，<span class="tex-math">A(a_1,a_2,0),B(b_1,b_2,0),C(c_1,c_2,0)</span> 为 <span class="tex-math">xOy</span> 平面上不同的三点。直线 <span class="tex-math">NA,NB,NC</span> 与 <span class="tex-math">S</span> 的另一交点依次为 <span class="tex-math">A_1,B_1,C_1</span>。求直线 <span class="tex-math">NA</span> 的方程及 <span class="tex-math">A_1,B_1,C_1</span> 的坐标。当 <span class="tex-math">A(1,-1,0),B(-1,1,0),C(1,1,0)</span> 时，求四面体 <span class="tex-math">NA_1B_1C_1</span> 的体积。</p>
</dd>
<dt><span>27.</span></dt>
<dd>
<p><span class="tex-math">yOz</span> 平面上的圆 <span class="tex-math">C</span> 由 <span class="tex-math">y=\sqrt3+\cos\theta,\ z=1+\sin\theta,\ 0\le\theta\le2\pi</span> 给出。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">C</span> 绕 <span class="tex-math">z</span> 轴旋转所得环面 <span class="tex-math">S</span> 的隐式方程。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">z_0\ge0</span>，以 <span class="tex-math">M(0,0,z_0)</span> 为顶点的两锥面 <span class="tex-math">S_1,S_2</span> 的半顶角之差为 <span class="tex-math">\pi/3</span>，且都与环面 <span class="tex-math">S</span> 相切（每条母线均与环面相切）。求 <span class="tex-math">z_0</span> 和 <span class="tex-math">S_1,S_2</span> 的隐式方程。</p>
</dd>
</dl>
</dd>
</dl>
</div>

## 三、线性代数往年题

<div class="exam-body" v-pre>
<p>以下 <span class="tex-math">I</span> 表示单位矩阵或恒等变换，<span class="tex-math">O</span> 表示零矩阵，<span class="tex-math">E_{ij}</span> 为矩阵单位。题中 <span class="tex-math">A^*</span> 若称为伴随矩阵，则指代数余子式矩阵的转置。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">F\in\mathbb{C}^{n\times n}</span> 的前 <span class="tex-math">n-1</span> 列依次为标准列向量 <span class="tex-math">e_2,\ldots,e_n</span>，末列为 <span class="tex-math">(f_1,\ldots,f_n)^T</span>。设 <span class="tex-math">A=(a_{ij})\in\mathbb{C}^{n\times n}</span> 满足 <span class="tex-math">AF=FA</span>，证明 <span class="tex-math">A=\sum_{i=1}^n a_{i1}F^{i-1}</span>。求子空间 <span class="tex-math">\{X\in\mathbb{C}^{n\times n}\mid FX=XF\}</span> 的维数。</p>
<p><strong>提示</strong><span class="tex-math">d_F=\varphi_F</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">V</span> 是 <span class="tex-math">n&gt;0</span> 维复线性空间，线性变换 <span class="tex-math">f,g</span> 满足 <span class="tex-math">fg-gf=f</span>。证明 <span class="tex-math">f</span> 的特征值都是 0，且 <span class="tex-math">f,g</span> 有公共特征向量。</p>
<p><strong>提示</strong><span class="tex-math">\ker f</span> 对 <span class="tex-math">g</span> 不变，考察 <span class="tex-math">f^mg</span>。<span class="exam-errata">（勘误：原提示为 <span class="tex-math">f^mg=(I+mg)f^m</span>，由给定关系归纳应为 <span class="tex-math">f^mg=(g+mI)f^m</span>。）</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">A,B</span> 是 <span class="tex-math">n</span> 阶半正定实对称矩阵，且 <span class="tex-math">n-1\le\operatorname{rank}A\le n</span>。证明存在可逆实矩阵 <span class="tex-math">C</span> 使 <span class="tex-math">C^TAC,C^TBC</span> 均为对角矩阵。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">V</span> 为 <span class="tex-math">n</span> 维复线性空间，非零线性函数 <span class="tex-math">f_1,f_2:V\to\mathbb{C}</span> 线性无关。证明任意 <span class="tex-math">\alpha\in V</span> 可写为 <span class="tex-math">\alpha=\alpha_1+\alpha_2</span>，使 <span class="tex-math">f_1(\alpha)=f_1(\alpha_2)</span>，<span class="tex-math">f_2(\alpha)=f_2(\alpha_1)</span>。</p>
<p><strong>提示</strong><span class="tex-math">V=\ker f_1+\ker f_2</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">B=\begin{pmatrix}0&amp;10&amp;30\\0&amp;0&amp;210\\0&amp;0&amp;0\end{pmatrix}</span>。证明 <span class="tex-math">X^2=B</span> 无解 <span class="tex-math">X\in\mathbb{C}^{3\times3}</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 是 <span class="tex-math">n</span> 阶实矩阵，未必对称。对任意实向量 <span class="tex-math">\alpha</span> 有 <span class="tex-math">\alpha^TA\alpha\ge0</span>，存在 <span class="tex-math">\beta</span> 使 <span class="tex-math">\beta^TA\beta=0</span>。对任意实向量 <span class="tex-math">x,y</span>，若 <span class="tex-math">x^TAy\ne0</span> 则 <span class="tex-math">x^TAy+y^TAx\ne0</span>。证明对任意实向量 <span class="tex-math">v</span> 有 <span class="tex-math">v^TA\beta=0</span>。</p>
<p><strong>提示</strong>考虑 <span class="tex-math">(v+\lambda\beta)^TA(v+\lambda\beta)</span>，<span class="tex-math">\lambda\in\mathbb{R}</span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>在 <span class="tex-math">\mathbb{C}^{n\times n}</span> 上定义 <span class="tex-math">\sigma_A(X)=AX-XA</span>。证明若 <span class="tex-math">A</span> 可相似对角化，则 <span class="tex-math">\sigma_A</span> 也可相似对角化。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>非零线性映射 <span class="tex-math">\varphi:\mathbb{R}^{n\times n}\to\mathbb{R}</span> 对任意 <span class="tex-math">X,Y</span> 满足 <span class="tex-math">\varphi(XY)=\varphi(YX)</span>。定义双线性型 <span class="tex-math">(X,Y)=\varphi(XY)</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明若对任意 <span class="tex-math">Y</span> 都有 <span class="tex-math">(X,Y)=0</span>，则 <span class="tex-math">X=O</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">A_1,\ldots,A_{n^2}</span> 是矩阵空间的一组基，<span class="tex-math">B_1,\ldots,B_{n^2}</span> 是相应的对偶基，即 <span class="tex-math">(A_i,B_j)=\delta_{ij}</span>。证明 <span class="tex-math">\sum_i A_iB_i</span> 为数量矩阵。</p>
</dd>
</dl>
<p><strong>提示</strong><span class="tex-math">\varphi(E_{ij})=\lambda\delta_{ij}</span>，<span class="tex-math">\lambda</span> 为常数。设 <span class="tex-math">E_{ij}^*</span> 为相应对偶基，考察 <span class="tex-math">\sum_iA_iB_i=\sum_{i,j}E_{ij}E_{ij}^*=(n/\lambda)I</span>。</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>数域 <span class="tex-math">\mathbb F</span> 上的列空间 <span class="tex-math">\mathbb F^n</span> 上有线性变换 <span class="tex-math">\sigma</span>，对任意 <span class="tex-math">A\in\mathbb F^{n\times n}</span> 和 <span class="tex-math">\alpha\in\mathbb F^n</span> 满足 <span class="tex-math">\sigma(A\alpha)=A\sigma(\alpha)</span>。证明 <span class="tex-math">\sigma=\lambda I</span>，其中 <span class="tex-math">\lambda\in\mathbb F</span>。</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 为数域 <span class="tex-math">\mathbb F</span> 上的 <span class="tex-math">n</span> 阶方阵。证明 <span class="tex-math">A</span> 相似于 <span class="tex-math">\operatorname{diag}(B,C)</span>，其中 <span class="tex-math">B</span> 可逆，<span class="tex-math">C</span> 幂零。</p>
<p><strong>提示</strong>若 <span class="tex-math">\varphi_A(x)=x^mf(x)</span> 且 <span class="tex-math">f(0)\ne0</span>，则 <span class="tex-math">\mathbb F^n=\ker A^m\oplus\ker f(A)</span>。</p>
</dd>
<dt><span>11.</span></dt>
<dd>
<p><span class="tex-math">A,B</span> 分别为 <span class="tex-math">3\times2,2\times3</span> 实矩阵，若 <span class="tex-math">AB=\begin{pmatrix}8&amp;0&amp;-4\\-1.5&amp;9&amp;-6\\-2&amp;0&amp;1\end{pmatrix}</span>，求 <span class="tex-math">BA</span>。</p>
</dd>
<dt><span>12.</span></dt>
<dd>
<p>两个矩阵族 <span class="tex-math">\{A_i\}_{i\in I},\{B_i\}_{i\in I}</span> 在数域 <span class="tex-math">\mathbb F</span> 上相似，是指存在与 <span class="tex-math">i</span> 无关的可逆矩阵 <span class="tex-math">P</span>，使 <span class="tex-math">P^{-1}A_iP=B_i</span> 对所有 <span class="tex-math">i</span> 成立。证明若两个有理矩阵族在 <span class="tex-math">\mathbb{R}</span> 上相似，则它们在 <span class="tex-math">\mathbb{Q}</span> 上也相似。</p>
</dd>
<dt><span>13.</span></dt>
<dd>
<p><span class="tex-math">A,B,C</span> 均为 <span class="tex-math">n</span> 阶正定矩阵，<span class="tex-math">\lambda</span> 是 <span class="tex-math">f(t)=\det(At^2+Bt+C)</span> 的根。证明 <span class="tex-math">\operatorname{Re}\lambda&lt;0</span>。</p>
</dd>
<dt><span>14.</span></dt>
<dd>
<p>已知实矩阵 <span class="tex-math">A=\begin{pmatrix}2&amp;2\\2&amp;a\end{pmatrix}</span>，<span class="tex-math">B=\begin{pmatrix}4&amp;b\\3&amp;1\end{pmatrix}</span>。证明下列三个充要条件。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">AX=B</span> 有解但 <span class="tex-math">BY=A</span> 无解，当且仅当 <span class="tex-math">a\ne2,\ b=4/3</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">A</span> 与 <span class="tex-math">B</span> 相似，当且仅当 <span class="tex-math">a=3,\ b=2/3</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">A</span> 与 <span class="tex-math">B</span> 合同，当且仅当 <span class="tex-math">a&lt;2,\ b=3</span>。</p>
</dd>
</dl>
</dd>
<dt><span>15.</span></dt>
<dd>
<p><span class="tex-math">n\ge3</span> 阶实方阵 <span class="tex-math">A</span> 的每个元素绝对值均为 2。证明 <span class="tex-math">|\det A|\le\frac13 2^{n+1}n!</span>。</p>
<p><strong>提示</strong>记 <span class="tex-math">\Delta_n</span> 为行列式绝对值的最大值，则 <span class="tex-math">\Delta_{n+1}\le(2n+2)\Delta_n</span>，<span class="tex-math">\Delta_3\le32</span>。</p>
</dd>
<dt><span>16.</span></dt>
<dd>
<p>设三阶实对称矩阵 <span class="tex-math">A=(a_{ij})</span> 满足 <span class="tex-math">\det A=-12</span>，<span class="tex-math">\operatorname{Tr}A=1</span>，<span class="tex-math">(A^*-4I)(1,0,-2)^T=0</span>，其中 <span class="tex-math">A^*</span> 为伴随矩阵。给出正交变换 <span class="tex-math">x=Qy</span>，将下列二次型化为标准形。 <span class="tex-math tex-display">f(x_1,x_2,x_3,x_4)=
 \begin{vmatrix}x_1^2&amp;x_2&amp;x_3&amp;x_4\\-x_2&amp;a_{11}&amp;a_{12}&amp;a_{13}\\-x_3&amp;a_{21}&amp;a_{22}&amp;a_{23}\\-x_4&amp;a_{31}&amp;a_{32}&amp;a_{33}\end{vmatrix}.</span> <strong>提示</strong><span class="tex-math">f(x)=-12x^T\operatorname{diag}(1,A^{-1})x</span>。</p>
</dd>
<dt><span>17.</span></dt>
<dd>
<p><span class="tex-math">A(t)\in\mathbb{R}[t]^{n\times n},\ b(t)\in\mathbb{R}[t]^{n\times1}</span>。记 <span class="tex-math">d(t)=\det A(t)</span>，<span class="tex-math">d_j(t)</span> 为将 <span class="tex-math">A(t)</span> 第 <span class="tex-math">j</span> 列换成 <span class="tex-math">b(t)</span> 后的行列式。若 <span class="tex-math">d(t)</span> 有实根 <span class="tex-math">t_0</span> 使 <span class="tex-math">A(t_0)X=b(t_0)</span> 有解，证明 <span class="tex-math">d,d_1,\ldots,d_n</span> 有次数至少为 1 的公因式。</p>
<p><strong>提示</strong><span class="tex-math">(d_1,\ldots,d_n)^T=A^*(t)b(t)</span>，其中 <span class="tex-math">A^*</span> 为伴随矩阵。</p>
</dd>
<dt><span>18.</span></dt>
<dd>
<p>记 <span class="tex-math">\Gamma_r</span> 为秩 <span class="tex-math">r</span> 的 <span class="tex-math">n</span> 阶实方阵全体。映射 <span class="tex-math">\phi:\mathbb{R}^{n\times n}\to\mathbb{R}^{n\times n}</span> 对所有 <span class="tex-math">A,B</span> 满足 <span class="tex-math">\phi(AB)=\phi(A)\phi(B)</span>。证明以下两点。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对 <span class="tex-math">A,B\in\Gamma_r</span>，有 <span class="tex-math">\operatorname{rank}\phi(A)=\operatorname{rank}\phi(B)</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">\phi(O)=O</span> 且存在 <span class="tex-math">W\in\Gamma_1</span> 使 <span class="tex-math">\phi(W)\ne O</span>，则存在可逆方阵 <span class="tex-math">P</span> 使 <span class="tex-math">\phi(E_{ij})=PE_{ij}P^{-1}</span> 对所有 <span class="tex-math">1\le i,j\le n</span> 成立。</p>
</dd>
</dl>
</dd>
<dt><span>19.</span></dt>
<dd>
<p>设实二次型 <span class="tex-math">f(x)=x^TAx</span>，<span class="tex-math">x=(x_1,x_2,x_3,x_4)^T</span>，其中 <span class="tex-math tex-display">A=\begin{pmatrix}2&amp;a_0&amp;2&amp;-2\\a&amp;0&amp;b&amp;c\\d&amp;e&amp;0&amp;f\\g&amp;h&amp;k&amp;4\end{pmatrix}.</span> 已知 <span class="tex-math">\lambda_1=2</span> 是 <span class="tex-math">A</span> 的一个几何重数为 3 的特征值。<span class="tex-math">A</span> 能否相似于对角矩阵？若能，给出证明；若不能，举例说明。当 <span class="tex-math">a_0=2</span> 时，求 <span class="tex-math">f(x)</span> 在正交变换下的标准形。</p>
</dd>
<dt><span>20.</span></dt>
<dd>
<p><span class="tex-math">n</span> 阶实矩阵 <span class="tex-math">A</span> 满足 <span class="tex-math">A_{ij}=0\ (j&gt;i+1)</span>，<span class="tex-math">A_{ii}=a_i</span>，<span class="tex-math">A_{i,i+1}=b_i\ne0</span>，主对角线下方任意。已知 <span class="tex-math">A</span> 有 <span class="tex-math">n</span> 个线性无关特征向量。证明 <span class="tex-math">W=\{X\in\mathbb{R}^{n\times n}\mid XA=AX\}</span> 是实向量空间，且 <span class="tex-math">I,A,\ldots,A^{n-1}</span> 是其一组基。</p>
<p><strong>提示</strong><span class="tex-math">d_A=\varphi_A</span>。</p>
</dd>
<dt><span>21.</span></dt>
<dd>
<p>设 <span class="tex-math">V</span> 为闭区间 <span class="tex-math">[0,1]</span> 上全体实函数构成的实向量空间，<span class="tex-math">f_1,\ldots,f_n\in V</span>。证明这些函数线性无关当且仅当存在 <span class="tex-math">a_1,\ldots,a_n\in[0,1]</span> 使 <span class="tex-math">\det(f_i(a_j))\ne0</span>。</p>
<p><strong>提示</strong>考虑 <span class="tex-math">g(a_1,\ldots,a_n)=\operatorname{rank}(f_i(a_j))</span>。</p>
</dd>
<dt><span>22.</span></dt>
<dd>
<p>给定正整数 <span class="tex-math">m</span>。证明对任意正整数 <span class="tex-math">n,\ell</span>，存在 <span class="tex-math">m</span> 阶方阵 <span class="tex-math">X</span> 使 <span class="tex-math tex-display">X^n+X^\ell=I+\begin{pmatrix}
1&amp;0&amp;\cdots&amp;0\\2&amp;1&amp;\ddots&amp;\vdots\\\vdots&amp;\ddots&amp;\ddots&amp;0\\m&amp;\cdots&amp;2&amp;1
\end{pmatrix}.</span> <strong>提示</strong>取 <span class="tex-math">X=PJ_m(1)P^{-1}</span>。</p>
</dd>
<dt><span>23.</span></dt>
<dd>
<p>求实二次型 <span class="tex-math">2x_1x_2-x_1x_3+5x_2x_3</span> 的规范形。</p>
</dd>
<dt><span>24.</span></dt>
<dd>
<p>设 <span class="tex-math">A=(a_{ij})</span> 是 <span class="tex-math">n&gt;1</span> 阶实对称矩阵，每行元素之和为 0。若 <span class="tex-math">2,3,\ldots,n</span> 为 <span class="tex-math">A</span> 的全部非零特征值，求 <span class="tex-math">a_{11}</span> 对应的代数余子式 <span class="tex-math">A_{11}</span>。</p>
</dd>
<dt><span>25.</span></dt>
<dd>
<p>设 <span class="tex-math">\Gamma=\left\{\begin{pmatrix}z_1&amp;z_2\\-\overline z_2&amp;\overline z_1\end{pmatrix}\ \middle|\ z_1,z_2\in\mathbb{C}\right\}</span>。证明对任意 <span class="tex-math">A\in\Gamma</span>，其 Jordan 标准形 <span class="tex-math">J_A\in\Gamma</span>。进一步，证明存在可逆矩阵 <span class="tex-math">P\in\Gamma</span> 使 <span class="tex-math">P^{-1}AP=J_A</span>。</p>
</dd>
<dt><span>26.</span></dt>
<dd>
<p>考虑求解 <span class="tex-math">A\bm x=\bm b</span> 的迭代格式 <span class="tex-math tex-display">(\alpha D-C)\bm x^{(k+1)}=((\alpha-1)D+C^T)\bm x^{(k)}+\bm b.</span> 其中 <span class="tex-math">D</span> 实对称正定，实矩阵 <span class="tex-math">C</span> 满足 <span class="tex-math">C+C^T=D-A</span>，<span class="tex-math">\alpha\in\mathbb{R}</span>。证明若 <span class="tex-math">A</span> 实对称正定，<span class="tex-math">\alpha D-C</span> 可逆，<span class="tex-math">\alpha&gt;1/2</span>，则对任意初始向量 <span class="tex-math">\bm x^{(0)}</span> 迭代收敛。</p>
</dd>
<dt><span>27.</span></dt>
<dd>
<p>四阶复矩阵 <span class="tex-math">A</span> 满足 <span class="tex-math">\operatorname{Tr}(A^i)=i,\ i=1,2,3,4</span>。求 <span class="tex-math">\det A</span>。</p>
</dd>
<dt><span>28.</span></dt>
<dd>
<p><span class="tex-math">n</span> 阶实方阵 <span class="tex-math">A</span> 的 <span class="tex-math">n</span> 个特征值均为偶数。证明矩阵方程 <span class="tex-math">X+AX-XA^2=O</span> 只有零解。</p>
<p><strong>提示</strong><span class="tex-math">I+A</span> 与 <span class="tex-math">A^2</span> 无公共特征值。</p>
</dd>
<dt><span>29.</span></dt>
<dd>
<p><span class="tex-math">\Gamma</span> 为 2016 阶置换矩阵全体，求 <span class="tex-math">\sum_{A\in\Gamma}\det A</span>。</p>
</dd>
<dt><span>30.</span></dt>
<dd>
<p>求满足 <span class="tex-math">A^{2016}=I_2</span> 的所有上三角实矩阵 <span class="tex-math">A</span>。</p>
</dd>
<dt><span>31.</span></dt>
<dd>
<p><span class="tex-math">A,B</span> 为 <span class="tex-math">n</span> 阶实对称矩阵。证明 <span class="tex-math">\operatorname{Tr}((AB)^2)\le\operatorname{Tr}(A^2B^2)</span>。</p>
<p><span class="exam-note">（注：原式左侧排作 <span class="tex-math">\operatorname{Tr}(AB)^2</span>，这里按乘积平方再取迹理解。若先取迹再平方，取 <span class="tex-math">A=B=I_2</span> 即不成立。）</span></p>
</dd>
<dt><span>32.</span></dt>
<dd>
<p>设 <span class="tex-math">n</span> 为奇数，<span class="tex-math">A,B</span> 为 <span class="tex-math">n</span> 阶实方阵，<span class="tex-math">AB=O</span>。记 <span class="tex-math">A+J_A,B+J_B</span> 的特征值集合分别为 <span class="tex-math">S_1,S_2</span>，其中 <span class="tex-math">J_A,J_B</span> 为相应 Jordan 标准形。证明 <span class="tex-math">0\in S_1\cup S_2</span>。</p>
<p><strong>提示</strong><span class="tex-math">\operatorname{rank}A+\operatorname{rank}B\le n</span>。</p>
</dd>
<dt><span>33.</span></dt>
<dd>
<p>设 <span class="tex-math">A_1,\ldots,A_{2017}</span> 是 2016 阶实方阵。证明 <span class="tex-math">\det(x_1A_1+\cdots+x_{2017}A_{2017})=0</span> 至少有一组非零实数解。</p>
</dd>
<dt><span>34.</span></dt>
<dd>
<p>设 <span class="tex-math">x^4+3x^2+2x+1=0</span> 的四根为 <span class="tex-math">\alpha_1,\alpha_2,\alpha_3,\alpha_4</span>。求 <span class="tex-math tex-display">\begin{vmatrix}
\alpha_1&amp;\alpha_2&amp;\alpha_3&amp;\alpha_4\\
\alpha_2&amp;\alpha_3&amp;\alpha_4&amp;\alpha_1\\
\alpha_3&amp;\alpha_4&amp;\alpha_1&amp;\alpha_2\\
\alpha_4&amp;\alpha_1&amp;\alpha_2&amp;\alpha_3
\end{vmatrix}.</span> <strong>提示</strong><span class="tex-math">\alpha_1+\alpha_2+\alpha_3+\alpha_4=0</span>。</p>
</dd>
<dt><span>35.</span></dt>
<dd>
<p>记特征值为 1、2 的二阶实对称矩阵全体为 <span class="tex-math">\Gamma</span>。求集合 <span class="tex-math">\{a_{21}\mid(a_{ij})\in\Gamma\}</span> 的最小元。</p>
</dd>
<dt><span>36.</span></dt>
<dd>
<p><span class="tex-math">n</span> 阶方阵 <span class="tex-math">A,B</span> 满足 <span class="tex-math">\operatorname{rank}(ABA)=\operatorname{rank}B</span>。证明 <span class="tex-math">AB</span> 与 <span class="tex-math">BA</span> 相似。</p>
</dd>
<dt><span>37.</span></dt>
<dd>
<p>设 <span class="tex-math">\Gamma=\{W_1,\ldots,W_r\}</span> 由 <span class="tex-math">r</span> 个互不相同的可逆 <span class="tex-math">n</span> 阶复方阵组成，且关于矩阵乘法封闭。证明 <span class="tex-math">\sum_{i=1}^r W_i=O</span> 当且仅当 <span class="tex-math">\sum_{i=1}^r\operatorname{Tr}(W_i)=0</span>。</p>
<p><strong>提示</strong>令 <span class="tex-math">S=\sum_i W_i</span>，则 <span class="tex-math">S^2=rS</span>。</p>
</dd>
<dt><span>38.</span></dt>
<dd>
<p>给定非零实数 <span class="tex-math">a</span> 和 <span class="tex-math">n</span> 阶反对称实矩阵 <span class="tex-math">A</span>，记 <span class="tex-math tex-display">T=\{(X,Y)\mid X,Y\in\mathbb{R}^{n\times n},\ XY=aI+A\}.</span> 证明对 <span class="tex-math">T</span> 中任意两元 <span class="tex-math">(X,Y),(M,N)</span>，必有 <span class="tex-math">XN+Y^TM^T\ne O</span>。</p>
</dd>
<dt><span>39.</span></dt>
<dd>
<p>定义实矩阵 <span class="tex-math">H_1=\begin{pmatrix}0&amp;1\\1&amp;0\end{pmatrix}</span>，<span class="tex-math">H_{n+1}=\begin{pmatrix}H_n&amp;I\\I&amp;H_n\end{pmatrix}\ (n\ge1)</span>。求 <span class="tex-math">\operatorname{rank}H_4</span>。</p>
</dd>
<dt><span>40.</span></dt>
<dd>
<p>设二次型 <span class="tex-math">f(x)=x^TAx</span> 的矩阵 <span class="tex-math">A</span> 是 <span class="tex-math">n\ge1</span> 阶实矩阵，对角元全为 1，其余元素均为 <span class="tex-math">a\in\mathbb{R}</span>。求 <span class="tex-math">f</span> 在正交变换下的标准形。</p>
</dd>
<dt><span>41.</span></dt>
<dd>
<p><span class="tex-math">n</span> 阶复方阵 <span class="tex-math">A,B,C</span> 满足 <span class="tex-math">AB-BA=C,\ AC=CA,\ BC=CB</span>。证明 <span class="tex-math">C</span> 幂零，且 <span class="tex-math">A,B,C</span> 可同时相似于上三角矩阵。若 <span class="tex-math">C\ne O</span>，求 <span class="tex-math">n</span> 的最小值。</p>
<p><strong>提示</strong><span class="tex-math">C</span> 的特征子空间对 <span class="tex-math">A,B</span> 均不变。</p>
</dd>
<dt><span>42.</span></dt>
<dd>
<p>实矩阵 <span class="tex-math">A=(a_{ij})_{n\times n}</span> 的对角元均为 <span class="tex-math">a&gt;0</span>，且对所有 <span class="tex-math">i</span> 有 <span class="tex-math">\sum_{j=1}^n(|a_{ij}|+|a_{ji}|)&lt;4a</span>。求 <span class="tex-math">f(x)=x^TAx</span> 的规范形。</p>
<p><strong>提示</strong><span class="tex-math">A+A^T</span> 严格对角占优且对角元为正，因而正定。</p>
</dd>
<dt><span>43.</span></dt>
<dd>
<p>元素均为整数的矩阵称为整矩阵。令 <span class="tex-math">A,B</span> 为 <span class="tex-math">n</span> 阶整矩阵。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 <span class="tex-math">A</span> 可逆且 <span class="tex-math">A^{-1}</span> 仍为整矩阵，当且仅当 <span class="tex-math">|\det A|=1</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">A-2kB\ (k=0,1,\ldots,2n)</span> 均可逆，且其逆矩阵都为整矩阵，证明 <span class="tex-math">A+B</span> 可逆。</p>
</dd>
</dl>
</dd>
<dt><span>44.</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 为实对称矩阵，<span class="tex-math">(1,0,1)</span> 和 <span class="tex-math">(1,2,0)</span> 构成其行向量的一个极大线性无关组，求 <span class="tex-math">A</span>。</p>
<p><span class="exam-note">（注：原题未指定两个向量分别在第几行，需考虑所有与对称性相容的排法。）</span></p>
</dd>
<dt><span>45.</span></dt>
<dd>
<p><span class="tex-math">U</span> 为八阶实正交矩阵，元素全为 <span class="tex-math">1/(2\sqrt2)</span> 的 <span class="tex-math">3\times3</span> 子矩阵的个数记为 <span class="tex-math">t</span>。求 <span class="tex-math">t</span> 的最大值。</p>
</dd>
<dt><span>46.</span></dt>
<dd>
<p>证明任意 <span class="tex-math">n</span> 阶实方阵 <span class="tex-math">A</span> 可以分解为 <span class="tex-math">A=A_0+A_1+A_2</span>，其中 <span class="tex-math">A_0=aI_n</span>，<span class="tex-math">a\in\mathbb{R}</span>，<span class="tex-math">A_1,A_2</span> 都是幂零方阵。</p>
</dd>
<dt><span>47.</span></dt>
<dd>
<p><span class="tex-math">A</span> 是 <span class="tex-math">n</span> 阶复矩阵，<span class="tex-math">p(x)</span> 为 <span class="tex-math">I-\overline A A</span> 的特征多项式。证明 <span class="tex-math">p(x)</span> 是实系数多项式。</p>
</dd>
<dt><span>48.</span></dt>
<dd>
<p>已知 <span class="tex-math">f_1</span> 为 <span class="tex-math">n</span> 元正定实二次型。令 <span class="tex-math tex-display">V=\{n\text{ 元实二次型 } f\mid \text{对任意实数 }k,\ kf+f_1\text{ 是恒号二次型}\}.</span> 这里恒号二次型是零二次型、正定二次型及负定二次型的总称。证明 <span class="tex-math">V</span> 按通常的二次型加法和数乘构成实向量空间，并求其维数。</p>
</dd>
<dt><span>49.</span></dt>
<dd>
<p>设 <span class="tex-math">\epsilon_1,\ldots,\epsilon_n</span> 为 <span class="tex-math">n</span> 维实线性空间 <span class="tex-math">V</span> 的一组基，令 <span class="tex-math">\epsilon_1+\cdots+\epsilon_n+\epsilon_{n+1}=0</span>。证明以下命题。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对 <span class="tex-math">i=1,\ldots,n+1</span>，从这 <span class="tex-math">n+1</span> 个向量中去掉 <span class="tex-math">\epsilon_i</span>，其余向量构成 <span class="tex-math">V</span> 的基。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对任意 <span class="tex-math">\alpha\in V</span>，在上述 <span class="tex-math">n+1</span> 组基中有一组使 <span class="tex-math">\alpha</span> 的坐标分量都非负。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>若 <span class="tex-math">\alpha=\sum_{i=1}^n a_i\epsilon_i</span>，且 <span class="tex-math">|a_1|,\ldots,|a_n|</span> 互不相同，则上述基中满足非负坐标表示的基唯一。</p>
</dd>
</dl>
<p><span class="exam-errata">（勘误：第 3 问按原条件可能不唯一。如 <span class="tex-math">n=2,\ \alpha=\epsilon_2</span>，两个系数为 <span class="tex-math">0,1</span>，删去 <span class="tex-math">\epsilon_1</span> 或 <span class="tex-math">\epsilon_3</span> 都可。若再要求所有 <span class="tex-math">a_i\ne0</span>，则 <span class="tex-math">a_1,\ldots,a_n,0</span> 的最小值只出现一次。）</span></p>
</dd>
<dt><span>50.</span></dt>
<dd>
<p>数域 <span class="tex-math">\mathbb F</span> 上 <span class="tex-math">n</span> 阶方阵 <span class="tex-math">A</span> 若满足 <span class="tex-math">A^2=I</span>，称为对合矩阵。证明以下结论。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\operatorname{rank}(I+A)+\operatorname{rank}(I-A)=n</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">A</span> 可以相似对角化为 <span class="tex-math">\operatorname{diag}(I_r,-I_{n-r})</span>，其中 <span class="tex-math">r=\operatorname{rank}(I+A)</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>若 <span class="tex-math">A,B</span> 均为对合矩阵且 <span class="tex-math">AB=BA</span>，则存在可逆矩阵 <span class="tex-math">P</span> 使 <span class="tex-math">P^{-1}AP,P^{-1}BP</span> 同时为对角矩阵。</p>
</dd>
</dl>
</dd>
<dt><span>51.</span></dt>
<dd>
<p>在矩阵 <span class="tex-math">A=\begin{pmatrix}1&amp;-2&amp;0\\1&amp;0&amp;1\\0&amp;2&amp;1\end{pmatrix}</span> 的奇异值分解 <span class="tex-math">A=U\Lambda V</span> 中，求 <span class="tex-math">\Lambda</span>。</p>
</dd>
<dt><span>52.</span></dt>
<dd>
<p>设 <span class="tex-math">V</span> 为有限维欧氏空间，<span class="tex-math">V_1,V_2</span> 是非平凡子空间，<span class="tex-math">V=V_1\oplus V_2</span>。<span class="tex-math">p_1,p_2</span> 分别是 <span class="tex-math">V</span> 到 <span class="tex-math">V_1,V_2</span> 的正交投影，令 <span class="tex-math">\varphi=p_1+p_2</span>。证明 <span class="tex-math">0&lt;\det\varphi\le1</span>，且 <span class="tex-math">\det\varphi=1</span> 当且仅当 <span class="tex-math">V_1</span> 与 <span class="tex-math">V_2</span> 正交。</p>
</dd>
<dt><span>53.</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 为具有正对角元的非奇异实对称矩阵。证明若求解 <span class="tex-math">Ax=b</span> 的 Gauss–Seidel 迭代法对任意初始值都收敛，则 <span class="tex-math">A</span> 为正定矩阵。</p>
</dd>
<dt><span>54.</span></dt>
<dd>
<p><span class="tex-math">A,B</span> 均为 2020 阶正交矩阵，齐次线性方程组 <span class="tex-math">Ax=Bx</span> 的解空间维数为 3。<span class="tex-math">A,B</span> 是否可能相似？证明结论。</p>
</dd>
<dt><span>55.</span></dt>
<dd>
<p>称非常值一元 <span class="tex-math">n</span> 次多项式的 <span class="tex-math">n-1</span> 次项为第二项。求所有 2020 次复系数首一多项式 <span class="tex-math">f(x)</span>，满足对 <span class="tex-math">f</span> 的每个复根 <span class="tex-math">x_k</span> 都存在非常值复系数首一多项式 <span class="tex-math">g_k(x),h_k(x)</span>，使 <span class="tex-math">f(x)=(x-x_k)g_k(x)h_k(x)</span>，且 <span class="tex-math">g_k,h_k</span> 的第二项系数相等。</p>
</dd>
<dt><span>56.</span></dt>
<dd>
<p>求下列矩阵的 Jordan 标准形。 <span class="tex-math tex-display">\begin{pmatrix}
1&amp;0&amp;1&amp;0&amp;0\\0&amp;1&amp;0&amp;1&amp;0\\0&amp;0&amp;1&amp;0&amp;1\\0&amp;0&amp;0&amp;1&amp;0\\0&amp;0&amp;0&amp;0&amp;1
\end{pmatrix}</span></p>
</dd>
<dt><span>57.</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 为 2021 阶对称矩阵，<span class="tex-math">A</span> 的每一行都是 <span class="tex-math">1,2,\ldots,2021</span> 的一个排列。求 <span class="tex-math">\operatorname{Tr}A</span>。</p>
</dd>
<dt><span>58.</span></dt>
<dd>
<p>设 <span class="tex-math">n</span> 阶复方阵 <span class="tex-math">A_1,\ldots,A_{2n}</span> 均相似于对角矩阵。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 <span class="tex-math">\mathbb{C}^n=\ker A_k\oplus\operatorname{im}A_k,\ k=1,\ldots,2n</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若对所有 <span class="tex-math">1\le k&lt;j\le2n</span> 均有 <span class="tex-math">A_kA_j=O</span>，证明 <span class="tex-math">A_1,\ldots,A_{2n}</span> 中至少有 <span class="tex-math">n</span> 个零矩阵。</p>
</dd>
</dl>
</dd>
</dl>
</div>
