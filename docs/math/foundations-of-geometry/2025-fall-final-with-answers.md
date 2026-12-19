---
title: "2025 年秋季学期几何学基础期末试卷及参考解答"
---

# 2025 年秋季学期几何学基础期末试卷及参考解答

<div class="exam-links">

[试题](/math/foundations-of-geometry/2025-fall-final) / [答案](/math/foundations-of-geometry/2025-fall-final-answers) / **试题+答案** · [下载 PDF（132 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/foundations-of-geometry/pdf/2025-fall-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/foundations-of-geometry/latex/2025-fall-final/2025-fall-final.tex)

</div>

## 一、（每问 4 分，满分 20 分）

<div class="exam-body" v-pre>
<p>已知空间向量 <span class="tex-math">u=(u_1,u_2,u_3)</span>，<span class="tex-math">v=(v_1,v_2,v_3)</span> 满足 <span class="tex-math tex-display">|u|=10,\quad u\cdot v=98,\quad u\times v=(26,1,15)</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求平面 <span class="tex-math">u_1x_1+u_2x_2+u_3x_3=0</span> 与 <span class="tex-math">v_1x_1+v_2x_2+v_3x_3=0</span> 的交线方程。</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{x_1}{26}=\dfrac{x_2}{1}=\dfrac{x_3}{15}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求直线 <span class="tex-math">\{tu\mid t\in\mathbb{R}\}</span> 和直线 <span class="tex-math">\{tv\mid t\in\mathbb{R}\}</span> 张成的平面的方程。</p>
<p><strong>【解答】</strong> <span class="tex-math">26x_1+x_2+15x_3=0</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathbb{RP}^2</span> 中射影直线 <span class="tex-math">\{(x_1:x_2:x_3)\mid u_1x_1+u_2x_2+u_3x_3=0\}</span> 与 <span class="tex-math">\{(x_1:x_2:x_3)\mid v_1x_1+v_2x_2+v_3x_3=0\}</span> 的交点坐标。</p>
<p><strong>【解答】</strong> <span class="tex-math">(26:1:15)</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathbb{RP}^2</span> 中过点 <span class="tex-math">(u_1:u_2:u_3)</span> 和点 <span class="tex-math">(v_1:v_2:v_3)</span> 的射影直线方程。</p>
<p><strong>【解答】</strong> <span class="tex-math">26x_1+x_2+15x_3=0</span></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>求向量 <span class="tex-math">u</span> 与 <span class="tex-math">v</span> 的夹角。</p>
<p><strong>【解答】</strong> <span class="tex-math">\arctan\Big(\dfrac{\sqrt{451}}{7}\Big)=\arccos\Big(\dfrac{7\sqrt{5}}{50}\Big)</span></p>
</dd>
</dl>
</div>

## 二、（满分 10 分）

<div class="exam-body" v-pre>
<p>判断函数 <span class="tex-math">xy=\frac{x}{\sqrt{3}}+\frac{1}{x}</span> 的图像 <span class="tex-math">\mathcal{C}</span> 是否是二次曲线？如果不是，请给出完整的证明。如果是，请完成下面问题。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>考虑平面二次曲线 <span class="tex-math">\mathcal{C}</span>：找到等距变换，使变换后曲线 <span class="tex-math">\mathcal{C}</span> 的方程为标准形式之一（需要写出该标准形式）。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>考虑射影二次曲线 <span class="tex-math">\mathcal{C}</span>：写出曲线 <span class="tex-math">\mathcal{C}</span> 方程的齐次化方程，并求曲线 <span class="tex-math">\mathcal{C}</span> 的所有无穷远点的齐次坐标。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="exam-note">（注：参考解答卷中本题题干为“判断函数 <span class="tex-math">y=\frac{x}{\sqrt{3}}+\frac{1}{x}</span> 的图像 <span class="tex-math">C</span> ……”）</span></p>
<p>证明. <strong>1. 判断是否为二次曲线</strong></p>
<p>整理得 <span class="tex-math tex-display">x^2-\sqrt{3}\,xy+\sqrt{3}=0.</span> 这是关于 <span class="tex-math">x,y</span> 的二次方程，因此 <span class="tex-math">C</span> 是二次曲线（双曲线）。</p>
<p><strong>2. (1) 等距变换化为标准形</strong></p>
<p>方程 <span class="tex-math tex-display">x^2-\sqrt{3}xy+\sqrt{3}=0.</span> 设旋转 <span class="tex-math">\theta</span>： <span class="tex-math tex-display">\begin{cases}
x=X\cos\theta-Y\sin\theta,\\
y=X\sin\theta+Y\cos\theta.
\end{cases}</span> 代入二次项 <span class="tex-math">x^2-\sqrt{3}xy</span>，令 <span class="tex-math">XY</span> 项系数为零： <span class="tex-math tex-display">-\sin2\theta-\sqrt{3}\cos2\theta=0\ \Rightarrow\ \tan2\theta=-\sqrt{3}.</span> 取 <span class="tex-math">2\theta=120^\circ</span>，<span class="tex-math">\theta=60^\circ</span>。此时 <span class="tex-math">\cos\theta=\frac12</span>，<span class="tex-math">\sin\theta=\frac{\sqrt{3}}{2}</span>。</p>
<p>计算新二次项系数：<br />
<span class="tex-math">X^2</span> 系数：<span class="tex-math">\cos^2\theta-\sqrt{3}\cos\theta\sin\theta=\frac14-\frac34=-\frac12</span>。<br />
<span class="tex-math">Y^2</span> 系数：<span class="tex-math">\sin^2\theta+\sqrt{3}\sin\theta\cos\theta=\frac34+\frac34=\frac32</span>。<br />
无 <span class="tex-math">XY</span> 项，常数项为 <span class="tex-math">\sqrt{3}</span>。</p>
<p>旋转后方程为 <span class="tex-math tex-display">-\frac12X^2+\frac32Y^2+\sqrt{3}=0.</span> 化为标准双曲线形式： <span class="tex-math tex-display">\frac{X^2}{2\sqrt{3}}-\frac{Y^2}{2\sqrt{3}/3}=1.</span> 因此等距变换为旋转 <span class="tex-math">\theta=60^\circ</span>，标准形式如上。</p>
<p><strong>3. (2) 齐次化与无穷远点</strong></p>
<p>原方程齐次化：令 <span class="tex-math">x=X/Z</span>，<span class="tex-math">y=Y/Z</span>，代入 <span class="tex-math tex-display">\frac{X^2}{Z^2}-\sqrt{3}\frac{XY}{Z^2}+\sqrt{3}=0,</span> 乘以 <span class="tex-math">Z^2</span> 得 <span class="tex-math tex-display">X^2-\sqrt{3}XY+\sqrt{3}Z^2=0.</span> 无穷远点对应 <span class="tex-math">Z=0</span>，代入得 <span class="tex-math tex-display">X^2-\sqrt{3}XY=X(X-\sqrt{3}Y)=0.</span> 得到两个无穷远点： <span class="tex-math tex-display">(0:1:0),\quad(\sqrt{3}:1:0).</span> <span class="tex-math">\square</span></p>
</div>

## 三、（满分 20 分）

<div class="exam-body" v-pre>
<p>对于任意非零向量 <span class="tex-math">(a,b,c)</span>，求 <span class="tex-math">\mathbb{R}^3</span> 中直线 <span class="tex-math">l=\{(1,1,1)+t(a,b,c)\mid t\in\mathbb{R}\}</span> 绕 <span class="tex-math">z</span> 轴旋转所得到的曲面方程，并分类判断曲面类型。</p>
<p><strong>【解答】</strong> （参考解答卷本题附有一张截图——第 13 届 CMC 初赛数学 A 类第一题的手写解答，现转录如下，图形重绘；截图之后的“证明.”未展开。）</p>
<p><strong>1. 直线绕直线旋转.</strong></p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/foundations-of-geometry/2025-fall-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<div class="center">
<p><strong>第 13 届 CMC 初赛数学 A 类（2021 年）</strong></p>
</div>
<p><span>注：第 13 届由于疫情原因共考了两场，一场正式赛，一场补赛，每一场中数学类分 A、B 卷，第十三届初赛总共有四套卷子，如下为第一套.</span></p>
<p><strong>一、</strong>（15 分）设不全为零的 <span class="tex-math">a,b,c\in\mathbb{R}</span>，求直线 <span class="tex-math">\dfrac{x-1}{a}=\dfrac{y-1}{b}=\dfrac{z-1}{c}</span> 绕 <span class="tex-math">z</span> 轴旋转所得到的旋转曲面方程.</p>
<p>解：(1) 当母线 <span class="tex-math">L_1</span> 与轴线 <span class="tex-math">L_0</span> 共面时，</p>
<p>(i) <span class="tex-math">L_1</span> 与 <span class="tex-math">L_0</span> 平行时，<span class="tex-math">a=b=0</span>，<span class="tex-math">c\neq0</span>，所得曲面为圆柱面，方程为 <span class="tex-math">x^2+y^2=2</span>.</p>
<p>(ii) <span class="tex-math">L_1</span> 与 <span class="tex-math">L_0</span> 垂直时，<span class="tex-math">a=b\neq0</span>，<span class="tex-math">c=0</span>，所得曲面是平面，方程为 <span class="tex-math">z=1</span>.</p>
<p>(iii) <span class="tex-math">L_1</span> 与 <span class="tex-math">L_0</span> 相交但不垂直时，<span class="tex-math">a=b\neq0</span>，<span class="tex-math">c\neq0</span>，所得曲面是锥面.</p>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/foundations-of-geometry/2025-fall-final-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<div class="minipage">
<p>设 <span class="tex-math">M(x,y,z)\in\Gamma</span>，顶点为 <span class="tex-math">M_0\big(0,0,1-\frac{c}{a}\big)</span>，<span class="tex-math">M_1(1,1,1)\in\Gamma</span>，<span class="tex-math">\vec{u}=(0,0,1)</span>. 则有 <span class="tex-math tex-display">\frac{|\overrightarrow{M_0M}\cdot\vec{u}|}{|\overrightarrow{M_0M}|}=\frac{|\overrightarrow{M_0M_1}\cdot\vec{u}|}{|\overrightarrow{M_0M_1}|},</span> 化简可得锥面方程，为 <span class="tex-math tex-display">\Big(z-1+\frac{c}{a}\Big)^2=\frac{c^2}{2a^2}(x^2+y^2).</span></p>
</div>
<p>(2) 当母线 <span class="tex-math">L_1</span> 与轴线 <span class="tex-math">L_0</span> 异面时，</p>
<p>(i) <span class="tex-math">L_1</span> 与 <span class="tex-math">L_0</span> 垂直时，<span class="tex-math">a\neq b</span>，<span class="tex-math">c=0</span>，所得曲面为平面去掉一个圆. <span class="tex-math tex-display">\text{方程为 } z=1\quad\Big(x,y\in\mathbb{R}^2\setminus\Big\{(x,y): x^2+y^2&lt;\frac{(a-b)^2}{a^2+b^2}\Big\}\Big).</span></p>
<p>(ii) <span class="tex-math">L_1</span> 与 <span class="tex-math">L_2</span><span class="exam-errata">（勘误：<span class="tex-math">L_2</span> 应为 <span class="tex-math">L_0</span>）</span>不垂直时，<span class="tex-math">a\neq b</span>，<span class="tex-math">c\neq0</span>，所得曲面为旋转单叶双曲面.</p>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/foundations-of-geometry/2025-fall-final-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
<div class="minipage">
<p>设 <span class="tex-math">M'(1+at,1+bt,1+ct)\in l</span>，设 <span class="tex-math">M(x,y,z)</span>，<br />
则 <span class="tex-math">\overrightarrow{M'M}=(x-at-1,\,y-bt-1,\,z-ct-1)</span>，<span class="tex-math">\vec{u}=(0,0,1)</span>.<br />
令 <span class="tex-math">\overrightarrow{M'M}\cdot\vec{u}=0\Rightarrow z-ct-1=0\Rightarrow t=\dfrac{z-1}{c}</span>，<br />
则 <span class="tex-math">M'\Big(1+\dfrac{a(z-1)}{c},\,1+\dfrac{b(z-1)}{c},\,1+\dfrac{c(z-1)}{c}\Big)</span>.</p>
</div>
<p>若 <span class="tex-math">M\in\Gamma</span>，则有 <span class="tex-math">|\overrightarrow{OM}|=|\overrightarrow{OM'}|</span>，即 <span class="tex-math tex-display">x^2+y^2+z^2=\Big(1+\frac{a(z-1)}{c}\Big)^2+\Big(1+\frac{b(z-1)}{c}\Big)^2+z^2</span> <span class="tex-math tex-display">\Rightarrow\ c^2x^2+c^2y^2-(a^2+b^2)z^2-2(ac+bc-a^2-b^2)z=(c-a)^2+(c-b)^2. \qquad\square</span></p>
<p><strong>2. 旋转曲面方程建立：</strong></p>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/foundations-of-geometry/2025-fall-final-with-answers-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
<div class="minipage">
<p>已知母线 <span class="tex-math">m</span>，轴线 <span class="tex-math">l</span>. 取 <span class="tex-math">M_0(x_0,y_0,z_0)\in l</span>，<span class="tex-math">M'(x',y',z')\in m</span>，<span class="tex-math">M(x,y,z)\in\Gamma</span>.</p>
<p>step 1. <span class="tex-math">\overrightarrow{M'M}\cdot\vec{u}_0=0</span>，用 <span class="tex-math">x,y,z</span> 表示 <span class="tex-math">M'</span>.</p>
<p>step 2. 利用 <span class="tex-math">|\overrightarrow{M_0M'}|=|\overrightarrow{M_0M}|</span> 列方程.</p>
</div>
</div>

## 四、（满分 15 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求实数 <span class="tex-math">\lambda,\mu,\nu</span> 使得 <span class="tex-math">(11,12,21)=\lambda(1,2,0)+\mu(2,0,4)+\nu(0,6,5)</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">(\lambda_1,\lambda_2,\lambda_3)=(3,4,1)</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>考虑 <span class="tex-math">\mathbb{RP}^2</span> 中的点 <span class="tex-math">A_1=(1:0:0)</span>，<span class="tex-math">A_2=(0:1:0)</span>，<span class="tex-math">A_3=(0:0:1)</span>，<span class="tex-math">A_4=(1:2:1)</span> 以及 <span class="tex-math">U=(1:2:0)</span>，<span class="tex-math">S=(2:0:4)</span>，<span class="tex-math">T=(0:6:5)</span>，<span class="tex-math">C=(11:12:21)</span>。求射影变换 <span class="tex-math">\Phi:\mathbb{RP}^2\to\mathbb{RP}^2</span>，使得 <span class="tex-math tex-display">\Phi(A_1)=U,\quad\Phi(A_2)=S,\quad\Phi(A_3)=T,\quad\Phi(A_4)=C</span></p>
<p><strong>【解答】</strong> 射影变换的矩阵 <span class="tex-math">A=\begin{pmatrix}a_{11}&amp;a_{12}&amp;a_{13}\\a_{21}&amp;a_{22}&amp;a_{23}\\a_{31}&amp;a_{32}&amp;a_{33}\end{pmatrix}</span> 作用在齐次坐标上。由于齐次坐标可以整体缩放，前三个条件可以确定各列的比。</p>
<p><strong>1. 由前三点确定列比例</strong></p>
<p><span class="tex-math">(1:0:0)\mapsto(1:2:0)</span> 说明 <span class="tex-math tex-display">A\begin{pmatrix}1\\0\\0\end{pmatrix}=\begin{pmatrix}a_{11}\\a_{21}\\a_{31}\end{pmatrix}</span> 与 <span class="tex-math">(1,2,0)</span> 成比例，设比例系数为 <span class="tex-math">\lambda</span>，则 <span class="tex-math tex-display">a_{11}=\lambda\cdot1,\quad a_{21}=\lambda\cdot2,\quad a_{31}=\lambda\cdot0.</span> 所以第一列：<span class="tex-math">\lambda(1,2,0)^T</span>。<br />
类似地，<span class="tex-math">(0:1:0)\mapsto(2:0:4)</span> 设比例系数 <span class="tex-math">\mu</span>： <span class="tex-math tex-display">a_{12}=\mu\cdot2,\quad a_{22}=\mu\cdot0,\quad a_{32}=\mu\cdot4,</span> 第二列：<span class="tex-math">\mu(2,0,4)^T</span>。<br />
<span class="tex-math">(0:0:1)\mapsto(0:6:5)</span> 设比例系数 <span class="tex-math">\nu</span>： <span class="tex-math tex-display">a_{13}=\nu\cdot0,\quad a_{23}=\nu\cdot6,\quad a_{33}=\nu\cdot5,</span> 第三列：<span class="tex-math">\nu(0,6,5)^T</span>。</p>
<p>因此 <span class="tex-math tex-display">A=\begin{pmatrix}\lambda&amp;2\mu&amp;0\\2\lambda&amp;0&amp;6\nu\\0&amp;4\mu&amp;5\nu\end{pmatrix}.</span></p>
<p><strong>2. 利用第四点定比例</strong></p>
<p><span class="tex-math">(1:2:1)\mapsto(11:12:21)</span> 等价于 <span class="tex-math tex-display">A\begin{pmatrix}1\\2\\1\end{pmatrix}=\begin{pmatrix}\lambda+4\mu\\2\lambda+6\nu\\8\mu+5\nu\end{pmatrix}</span> 与 <span class="tex-math">(11,12,21)</span> 成比例。<br />
设比例为 <span class="tex-math">k</span>，则： <span class="tex-math tex-display">\begin{align*}
\lambda+4\mu&amp;=11k,\qquad\text{(1)}\\
2\lambda+6\nu&amp;=12k,\qquad\text{(2)}\\
8\mu+5\nu&amp;=21k.\qquad\text{(3)}
\end{align*}</span> 根据第一问得 <span class="tex-math">\lambda:\mu:\nu:k=1:\frac23:\frac13=3:2:1:1</span>。<br />
所以所求射影变换的矩阵（相差非零数乘下）为 <span class="tex-math tex-display">\begin{pmatrix}3&amp;4&amp;0\\6&amp;0&amp;6\\0&amp;8&amp;5\end{pmatrix}.</span> <span class="tex-math">\square</span></p>
</dd>
</dl>
</div>

## 五、（满分 15 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>给出 <span class="tex-math">\mathbb{R}^3</span> 上仿射变换的定义。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">\mathcal{S}</span> 为 <span class="tex-math">\mathbb{R}^3</span> 中某双叶双曲面，证明：<span class="tex-math">G(\mathcal{S})=\{\text{仿射变换}\,T:\mathbb{R}^3\to\mathbb{R}^3\mid T(\mathcal{S})=\mathcal{S}\}</span> 在映射复合下构成一个群。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">p,q</span> 为 <span class="tex-math">\mathcal{S}</span> 上任意两点，证明：存在 <span class="tex-math">\pm T\in G(\mathcal{S})</span>，使得 <span class="tex-math">T(p)=q</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="exam-note">（注：参考解答卷中第 (3) 问题干为“证明：存在 <span class="tex-math">T\in G(\mathcal{S})</span>，使得 <span class="tex-math">T(p)=q</span>”）</span></p>
<p>证明. 1,2 略。注意 2 中乘法封闭性、单位元存在性、乘法结合律、逆元存在性必须都验证。</p>
<p>3. <strong>Step 1:</strong> 首先利用仿射变换（或者等距变换）将曲面方程变为 <span class="tex-math">a^2x^2-b^2y^2+c^2z^2+1=0</span>，<span class="tex-math">a,b,c\neq0</span>。进一步利用仿射变换 <span class="tex-math">x\mapsto x/a</span>，<span class="tex-math">y\mapsto y/b</span>，<span class="tex-math">z\mapsto z/c</span> 将曲面方程变为 <span class="tex-math">x^2-y^2+z^2+1=0</span>。只需对这一标准型曲面证明 3 即可（说明原因！）。</p>
<p><strong>Step 2:</strong> 因为曲面 <span class="tex-math">x^2-y^2+z^2+1=0</span> 在绕 <span class="tex-math">y</span> 轴旋转下不变，若 <span class="tex-math">p,q</span> 有相同 <span class="tex-math">y</span> 坐标则第三问可用旋转达成。故可假设 <span class="tex-math">p,q</span> 在 <span class="tex-math">xy</span> 平面上。故问题归结为：设 <span class="tex-math">p,q</span> 为双曲线 <span class="tex-math">C_0: x^2-y^2=1</span> 上的两个点，在存在 <span class="tex-math">\mathbb{R}^2</span> 上的线性变换 <span class="tex-math">T</span> 使得 <span class="tex-math">T(C_0)=C_0</span> 且 <span class="tex-math">T(p)=q</span>。</p>
<p><strong>Step 3:</strong> 进一步做仿射变换使得 <span class="tex-math">C_0</span> 方程变为 <span class="tex-math">xy=1</span>。任取 <span class="tex-math">p,q\in C</span>。证明存在仿射变换 <span class="tex-math">T:\mathbb{R}^2\to\mathbb{R}^2</span>，满足 <span class="tex-math">T(C)=C</span> 且 <span class="tex-math">T(p)=q</span>。</p>
<p><strong>证明</strong></p>
<p><strong>1. 保 <span class="tex-math">C</span> 的线性变换形式</strong></p>
<p>设 <span class="tex-math">T</span> 为线性变换 <span class="tex-math tex-display">\begin{pmatrix}X\\Y\end{pmatrix}=\begin{pmatrix}a&amp;b\\c&amp;d\end{pmatrix}\begin{pmatrix}x\\y\end{pmatrix}.</span> 条件：对任意 <span class="tex-math">(x,y)</span> 满足 <span class="tex-math">xy=1</span>，有 <span class="tex-math">XY=1</span>。<br />
将 <span class="tex-math">y=1/x</span> 代入： <span class="tex-math tex-display">\Big(ax+\frac{b}{x}\Big)\Big(cx+\frac{d}{x}\Big)=1,\quad\forall x\neq0.</span> 展开得 <span class="tex-math tex-display">ac\,x^2+(ad+bc)+\frac{bd}{x^2}=1.</span> 比较系数： <span class="tex-math tex-display">ac=0,\quad bd=0,\quad ad+bc=1.</span> 解得两种可能：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>类型 I：<span class="tex-math">b=c=0</span>，<span class="tex-math">ad=1</span>，即 <span class="tex-math">\begin{pmatrix}a&amp;0\\0&amp;a^{-1}\end{pmatrix}</span>，<span class="tex-math">a\neq0</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>类型 II：<span class="tex-math">a=d=0</span>，<span class="tex-math">bc=1</span>，即 <span class="tex-math">\begin{pmatrix}0&amp;b\\b^{-1}&amp;0\end{pmatrix}</span>，<span class="tex-math">b\neq0</span>。</p>
</dd>
</dl>
<p>容易验证这些矩阵均保 <span class="tex-math">xy=1</span>。</p>
<p><strong>3. 传递性</strong></p>
<p>将 <span class="tex-math">C</span> 参数化为 <span class="tex-math">p(t)=(t,1/t)</span>，<span class="tex-math">t\neq0</span>。设 <span class="tex-math">p=p(t)</span>，<span class="tex-math">q=p(s)</span>。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>若 <span class="tex-math">t,s</span> 同号，取类型 I 中 <span class="tex-math">a=s/t</span>： <span class="tex-math tex-display">\begin{pmatrix}s/t&amp;0\\0&amp;t/s\end{pmatrix}\begin{pmatrix}t\\1/t\end{pmatrix}=\begin{pmatrix}s\\1/s\end{pmatrix}.</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>若 <span class="tex-math">t,s</span> 异号，取类型 II 中 <span class="tex-math">b=ts</span>： <span class="tex-math tex-display">\begin{pmatrix}0&amp;ts\\(ts)^{-1}&amp;0\end{pmatrix}\begin{pmatrix}t\\1/t\end{pmatrix}=\begin{pmatrix}s\\1/s\end{pmatrix}.</span></p>
</dd>
</dl>
<p>因此对任意 <span class="tex-math">p,q\in C</span>，存在 <span class="tex-math">T</span> 在保 <span class="tex-math">C</span> 的线性群中将 <span class="tex-math">p</span> 映至 <span class="tex-math">q</span>。 <span class="tex-math">\square</span></p>
</div>

## 六、（满分 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">T:\mathbb{R}^2\to\mathbb{R}^2</span> 为保定向等距变换（即平面刚体变换）。求证：<span class="tex-math">T</span> 要么是（沿平面某向量的）平移，要么是（以平面某点为中心的）旋转。</p>
<p><strong>【解答】</strong> （以下为原卷手写解答。）</p>
<div class="minipage">
<p>只需证：若 <span class="tex-math">T</span> 不是平移则存在不动点。设 <span class="tex-math">T=\tau_{\vec{b}}\circ S_\theta</span>，<span class="tex-math">\tau_{\vec{b}}</span> 为沿 <span class="tex-math">\vec{b}</span> 的平移，<span class="tex-math">S_\theta</span> 为逆时针旋转 <span class="tex-math">\theta</span> 度，则不动点 <span class="tex-math">P</span> 如图：</p>
<p>作等腰三角形 <span class="tex-math">PQO</span> 满足 <span class="tex-math">\overrightarrow{QP}=\vec{b}</span>，<span class="tex-math">O</span> 为原点，<span class="tex-math">\angle QOP=\theta</span>，<span class="tex-math">|OQ|=|OP|</span>，则 <span class="tex-math">P</span> 为 <span class="tex-math">T</span> 的不动点。</p>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/foundations-of-geometry/2025-fall-final-with-answers-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">T:\mathbb{R}^3\to\mathbb{R}^3</span> 为保定向等距变换（即空间刚体变换）。求证：存在直线 <span class="tex-math">l</span>，使得 <span class="tex-math">T=\tau_a\circ R_{l,\theta}</span>，其中 <span class="tex-math">R_{l,\theta}</span> 表示以直线 <span class="tex-math">l</span> 为轴、（从正向看过去）逆时针旋转角度 <span class="tex-math">\theta</span> 的变换，<span class="tex-math">a</span> 是 <span class="tex-math">\mathbb{R}^3</span> 中一个平行于 <span class="tex-math">l</span> 方向的向量，<span class="tex-math">\tau_a</span> 为沿着向量 <span class="tex-math">a</span> 的平移。</p>
<p>（于是每个空间刚体变换 <span class="tex-math">T</span> 都是绕某个不动轴（即满足 <span class="tex-math">T(L)=L</span> 的直线 <span class="tex-math">L</span>）的“螺旋运动”）</p>
<p><strong>【解答】</strong> 若 <span class="tex-math">T</span> 为平移，则沿平移方向直线为不动轴。</p>
<p>若 <span class="tex-math">T=\tau_{\vec{b}}\circ R_{\omega,\alpha}</span>，作分解 <span class="tex-math">\vec{b}=\vec{b}_1+\vec{b}_2</span>，<span class="tex-math">\vec{b}_1\perp\omega</span>，<span class="tex-math">\vec{b}_2\parallel\omega</span>，则 <span class="tex-math">T=\tau_{\vec{b}_1}\circ\tau_{\vec{b}_2}\circ R_{\omega,\alpha}</span>，由 (1) 知 <span class="tex-math">\tau_{\vec{b}_2}\circ R_{\omega,\alpha}</span> 为绕 <span class="tex-math">(*)</span> 中过 <span class="tex-math">P</span> 且以 <span class="tex-math">\omega</span> 为方向的直线为轴的旋转，(2) 得证。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>考虑空间刚体变换 <span class="tex-math">T=\tau_b\circ R_{\omega,\alpha}</span>，其中 <span class="tex-math">\alpha\in(0,2\pi)</span>，<span class="tex-math">R_{\omega,\alpha}</span> 是“绕过原点且方向为单位向量 <span class="tex-math">\omega</span> 的直线，逆时针转角度 <span class="tex-math">\alpha</span>”的旋转，<span class="tex-math">\tau_b</span> 为沿向量 <span class="tex-math">b</span>（不必是 <span class="tex-math">\omega</span> 方向）的平移。由第 (2) 问知 <span class="tex-math">T</span> 实际上是一个绕某个不动轴 <span class="tex-math">L</span> 的螺旋运动。求证：<span class="tex-math">L</span> 的方程为 <span class="tex-math tex-display">L=\left\{\frac12\left(b+\frac{\omega\times b}{\tan(\alpha/2)}\right)+t\omega\;\middle|\;t\in\mathbb{R}\right\}</span></p>
<p><strong>【解答】</strong> 由 (2) 中知，设 <span class="tex-math">(*)</span> 在 <span class="tex-math">\omega</span> 的法平面上，则 <span class="tex-math">P</span> 过 <span class="tex-math">T</span> 的不动轴，下面求 <span class="tex-math">P</span> 的位置：</p>
<p>由 <span class="tex-math">\|\omega\|=1</span> 知 <span class="tex-math">\vec{b}_1=\vec{b}-(\vec{b},\vec{\omega})\vec{\omega}</span>，由图 <span class="tex-math">(*)</span> 知</p>
<div class="minipage">
<p><span class="tex-math tex-display">\begin{aligned}
\overrightarrow{OP}&amp;=\overrightarrow{OH}+\overrightarrow{HP}\\[4pt]
&amp;=\frac{\|\vec{b}_1\|}{2\tan\frac{\alpha}{2}}\,\frac{\omega\times\vec{b}_1}{\|\omega\times\vec{b}_1\|}+\frac{\vec{b}_1}{2}\\[4pt]
&amp;=\frac{\omega\times\vec{b}}{2\tan\frac{\alpha}{2}}+\frac12\big(\vec{b}-(\vec{b},\omega)\vec{\omega}\big).
\end{aligned}</span></p>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/foundations-of-geometry/2025-fall-final-with-answers-fig-06.svg" alt="图 6" loading="lazy" /></span></div>
</div>
<p>故不动轴方程为 <span class="tex-math">L</span>：<span class="tex-math">\overrightarrow{OP}+t\omega=\dfrac12\left(\vec{b}+\dfrac{\omega\times\vec{b}}{2\tan\frac{\alpha}{2}}\right)+t\omega</span><span class="exam-errata">（勘误：括号内分母应为 <span class="tex-math">\tan\frac{\alpha}{2}</span>（多出系数 <span class="tex-math">2</span>））</span>，<span class="tex-math">t\in\mathbb{R}</span>. <span class="tex-math">\square</span></p>
</dd>
</dl>
</div>
