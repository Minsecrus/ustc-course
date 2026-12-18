---
title: "2024 年秋季学期几何学基础期中试卷及参考解答"
---

# 2024 年秋季学期几何学基础期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/foundations-of-geometry/2024-fall-midterm) / [答案](/math/foundations-of-geometry/2024-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/foundations-of-geometry/pdf/2024-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（82 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/foundations-of-geometry/pdf/2024-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/foundations-of-geometry/latex/2024-fall-midterm/2024-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/foundations-of-geometry/raw/2024-fall-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>题目 1.</span></dt>
<dd>
<p>试求出下述平面与球相切于一点的系数的充分必要条件： <span class="tex-math tex-display">\begin{gather*}
\Pi\colon ax+by+cz=0\\
\Sigma\colon x^2+y^2+z^2+2Dx+2Ey+2Fz+G=0,\quad (D^2+E^2+F^2-G&gt;0).
\end{gather*}</span></p>
<p><strong>【解答】</strong> 解．平面的法向量为 <span class="tex-math">(a,b,c)</span>．将球面方程改写为 <span class="tex-math tex-display">(x+D)^2+(y+E)^2+(z+F)^2=D^2+E^2+F^2-G,</span> 则这是以 <span class="tex-math">(-D,-E,-F)</span> 为球心，半径为 <span class="tex-math">\sqrt{D^2+E^2+F^2-G}</span> 的球．</p>
<p>球心到平面 <span class="tex-math">\Pi</span> 的距离为 <span class="tex-math tex-display">\frac{|Da+Eb+Fc|}{\sqrt{a^2+b^2+c^2}},</span> 平面与球相切于一点，等价于球心到平面的距离是球的半径，即 <span class="tex-math tex-display">\frac{|Da+Eb+Fc|}{\sqrt{a^2+b^2+c^2}}=\sqrt{D^2+E^2+F^2-G},</span> 这就是所求的等价条件． <span class="tex-math">\blacksquare</span></p>
</dd>
<dt><span>题目 2.</span></dt>
<dd>
<p>求证：三个向量 <span class="tex-math">\bm{a},\bm{b},\bm{c}\in\mathbb{R}^3</span> 共面当且仅当 <span class="tex-math">\begin{vmatrix}
\bm{a}\cdot\bm{a} &amp; \bm{a}\cdot\bm{b} &amp; \bm{a}\cdot\bm{c}\\
\bm{b}\cdot\bm{a} &amp; \bm{b}\cdot\bm{b} &amp; \bm{b}\cdot\bm{c}\\
\bm{c}\cdot\bm{a} &amp; \bm{c}\cdot\bm{b} &amp; \bm{c}\cdot\bm{c}
\end{vmatrix}=0</span>．</p>
<p><strong>【解答】</strong> <strong>证明 1．</strong>由第二次作业习题 10 的 (b)，我们知道 <span class="tex-math tex-display">V(\bm{a},\bm{b},\bm{c})^2=
\begin{vmatrix}
\bm{a}\cdot\bm{a} &amp; \bm{a}\cdot\bm{b} &amp; \bm{a}\cdot\bm{c}\\
\bm{b}\cdot\bm{a} &amp; \bm{b}\cdot\bm{b} &amp; \bm{b}\cdot\bm{c}\\
\bm{c}\cdot\bm{a} &amp; \bm{c}\cdot\bm{b} &amp; \bm{c}\cdot\bm{c}
\end{vmatrix},</span> 其中 <span class="tex-math">V(\bm{a},\bm{b},\bm{c})</span> 表示三个向量的混合积．于是 <span class="tex-math">V(\bm{a},\bm{b},\bm{c})^2=0</span> 等价于 <span class="tex-math">V(\bm{a},\bm{b},\bm{c})=0</span> 等价于三个向量共面． <span class="tex-math">\blacksquare</span></p>
<p><strong>证明 2．</strong>设 <span class="tex-math">\alpha,\beta,\gamma</span> 是向量 <span class="tex-math">\bm{a},\bm{b}</span>，向量 <span class="tex-math">\bm{b},\bm{c}</span>，向量 <span class="tex-math">\bm{a},\bm{c}</span> 之间的夹角，它们均介于 <span class="tex-math">[0,\pi)</span>，则 <span class="tex-math tex-display">\begin{vmatrix}
\bm{a}\cdot\bm{a} &amp; \bm{a}\cdot\bm{b} &amp; \bm{a}\cdot\bm{c}\\
\bm{b}\cdot\bm{a} &amp; \bm{b}\cdot\bm{b} &amp; \bm{b}\cdot\bm{c}\\
\bm{c}\cdot\bm{a} &amp; \bm{c}\cdot\bm{b} &amp; \bm{c}\cdot\bm{c}
\end{vmatrix}
=|\bm{a}|^2|\bm{b}|^2|\bm{c}|^2(1+2\cos\alpha\cos\beta\cos\gamma-\cos^2\alpha-\cos^2\beta-\cos^2\gamma).</span> (<span class="tex-math">\Leftarrow</span>)：若 <span class="tex-math">|\bm{a}|,|\bm{b}|,|\bm{c}|</span> 中有 0，则说明 <span class="tex-math">\bm{a},\bm{b},\bm{c}</span> 中存在零向量，此时显然共面．否则 <span class="tex-math tex-display">\cos^2\alpha-2\cos\beta\cos\gamma\cos\alpha+\cos^2\beta+\cos^2\gamma-1=0.</span> 作为 <span class="tex-math">\cos\alpha</span> 的方程解出 <span class="tex-math tex-display">\cos\alpha=\cos\beta\cos\gamma\pm\sin\beta\sin\gamma=\cos(\beta\pm\gamma),</span> 结合 <span class="tex-math">\alpha,\beta,\gamma\in[0,\pi)</span>，得到 <span class="tex-math">\alpha+\beta+\gamma=2\pi</span> 或 <span class="tex-math">\alpha=\beta+\gamma</span> 或 <span class="tex-math">\gamma=\alpha+\beta</span> 或 <span class="tex-math">\beta=\alpha+\gamma</span>，其中任意一种情形都蕴含 <span class="tex-math">\bm{a},\bm{b},\bm{c}</span> 三者共面．</p>
<p>(<span class="tex-math">\Rightarrow</span>)：若 <span class="tex-math">\bm{a},\bm{b},\bm{c}</span> 中有零向量，则行列式必为 0．若不为零向量，则 <span class="tex-math">\alpha,\beta,\gamma</span> 必满足上述关系中的一个，由此得到行列式为 0． <span class="tex-math">\blacksquare</span></p>
</dd>
<dt><span>题目 3.</span></dt>
<dd>
<p>证明：如果一个四面体有两对对棱互相垂直，则第三对对棱也垂直，并且三对对棱的长度的平方和相等．</p>
<p><strong>【解答】</strong> 证明．设这个四面体的四个顶点为 <span class="tex-math">A,B,C,D</span>．</p>
<p>由第一次作业习题 8 的 (a)，我们知道 <span class="tex-math">\overrightarrow{AB}\cdot\overrightarrow{CD}+\overrightarrow{BC}\cdot\overrightarrow{AD}+\overrightarrow{CA}\cdot\overrightarrow{BD}=0</span>．进而两对对棱垂直蕴含第三对对棱垂直．</p>
<p>在上述假定下，有 <span class="tex-math tex-display">|\overrightarrow{AB}+\overrightarrow{CD}|^2=|\overrightarrow{AB}|^2+|\overrightarrow{CD}|^2,\quad
|\overrightarrow{BC}+\overrightarrow{AD}|^2=|\overrightarrow{BC}|^2+|\overrightarrow{AD}|^2,\quad
|\overrightarrow{AC}+\overrightarrow{BD}|^2=|\overrightarrow{AC}|^2+|\overrightarrow{BD}|^2.</span> 再根据 <span class="tex-math tex-display">\begin{gather*}
\overrightarrow{BA}+\overrightarrow{CD}=\overrightarrow{BC}+\overrightarrow{CA}+\overrightarrow{CB}+\overrightarrow{BD}=\overrightarrow{CA}+\overrightarrow{BD},\\
\overrightarrow{AB}+\overrightarrow{CD}=\overrightarrow{AD}+\overrightarrow{DB}+\overrightarrow{CB}+\overrightarrow{BD}=\overrightarrow{AD}+\overrightarrow{CB},
\end{gather*}</span> 就得到三对对棱的长度的平方和相等． <span class="tex-math">\blacksquare</span></p>
</dd>
<dt><span>题目 4.</span></dt>
<dd>
<p>设五点 <span class="tex-math">(-1,0),(0,1),(1,1),(0,t),(2,0)</span> 经过一条抛物线，求 <span class="tex-math">t</span>．</p>
<p><strong>【解答】</strong> 解．设二次曲线的方程为 <span class="tex-math tex-display">Ax^2+Bxy+Cy^2+Dx+Ey+F=0,</span> 代入五点，解出系数得到 <span class="tex-math tex-display">tx^2+(4t-4)xy+2y^2-tx+(2-2t)y-2t=0.</span> 若方程表示抛物线，则二次项的判别式 <span class="tex-math">\Delta=(4t-4)^2-8t=0</span>，求得 <span class="tex-math">t=2,\frac12</span>．分别代入曲线方程得到 <span class="tex-math tex-display">x^2+2xy+y^2-2x-2y-4=0\quad\Leftrightarrow\quad(x+y)^2-2(x+y)-4=0</span> 与 <span class="tex-math tex-display">x^2-4xy+4y^2-x+2y-2=0\quad\Leftrightarrow\quad(x-2y)^2-(x-2y)-2=0.</span> 两者都不是抛物线，故不存在 <span class="tex-math">t</span> 满足题意． <span class="tex-math">\blacksquare</span></p>
</dd>
<dt><span>题目 5.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>请举例 <span class="tex-math">\mathbb{R}^2</span> 上的刚体变换 <span class="tex-math">T</span> 及子集 <span class="tex-math">S\subset\mathbb{R}^2</span>，满足 <span class="tex-math">T(S)\subset S</span> 但 <span class="tex-math">T(S)\neq S</span>．另外是否能够找到满足这一条件的有界子集 <span class="tex-math">S</span>（如有请举例，如无请给出证明）？</p>
<p><strong>【解答】</strong> 证明．任取一个无理数 <span class="tex-math">t</span>，取 <span class="tex-math">S=\{(\sin(2\pi nt),\cos(2\pi nt)|n=1,2,3,\dots\}</span>，<span class="tex-math">T</span> 为逆时针旋转角度 <span class="tex-math">2\pi t</span>．则 <span class="tex-math">T(S)\subset S</span>，且 <span class="tex-math">(\sin(2\pi t),\cos(2\pi t))\in S\backslash T(S)</span>．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">x_1,x_2,x_3,x_4\in\mathbb{R}^3</span> 为不共面的四点，<span class="tex-math">y_1,y_2,y_3,y_4\in\mathbb{R}^3</span>．求证：存在唯一的满足 <span class="tex-math">T(x_i)=y_i,\ i=1,2,3,4</span> 的仿射变换 <span class="tex-math">T\colon\mathbb{R}^3\to\mathbb{R}^3</span>．</p>
<p><strong>【解答】</strong> <strong>存在性</strong>：设将原点平移到 <span class="tex-math">x_1</span> 的映射为 <span class="tex-math">T_{x_1}</span>，将原点平移到 <span class="tex-math">y_1</span> 的映射为 <span class="tex-math">T_{y_1}</span>．由于平移是刚体变换，自然为仿射变换，于是我们可以先考虑 <span class="tex-math">x_1,y_1</span> 都为原点的情形．</p>
<p>记 <span class="tex-math">a_{i-1}=x_i-x_1,\ b_{i-1}=y_i-y_1,\ i=2,3,4</span>．由于 <span class="tex-math">x_1,x_2,x_3,x_4</span> 不共面，故 <span class="tex-math">a_1,a_2,a_3</span> 三个向量不共面，因此对 <span class="tex-math">\forall x\in\mathbb{R}^3</span>，存在唯一一组实数 <span class="tex-math">u,v,w</span> 使得 <span class="tex-math">x=ua_1+va_2+wa_3</span>．定义映射 <span class="tex-math tex-display">\begin{gather*}
\tilde T\colon\mathbb{R}^3\to\mathbb{R}^3\\
ua_1+va_2+wa_3\mapsto ua_1+va_2+wa_3,\ \text{（原文如此）}
\end{gather*}</span> 则 <span class="tex-math">\tilde T</span> 将 <span class="tex-math">a_1,a_2,a_3</span> 分别映到 <span class="tex-math">b_1,b_2,b_3</span>，且 <span class="tex-math">T_1</span> 为线性变换．于是 <span class="tex-math">T=T_{y_1}\circ\tilde T\circ T_{-x_1}</span> 就是所求的满足要求的仿射变换．</p>
<p><strong>唯一性</strong>（沿用“存在性”证明里的记号）：假设存在两个满足要求的仿射变换 <span class="tex-math">T_1,T_2</span>，我们考虑 <span class="tex-math">\tilde T_i=T_{-y_1}\circ T_i\circ T_{x_1},\ i=1,2</span>．由 <span class="tex-math">T_i</span> 的定义知 <span class="tex-math">\tilde T_i</span> 为线性变换，且 <span class="tex-math">\tilde T_i(a_j)=b_j,\ i=1,2,\ j=1,2,3</span>．则对任意 <span class="tex-math">x\in\mathbb{R}^3</span>， <span class="tex-math tex-display">\tilde T_i(x)=\tilde T_i(ua_1+va_2+wa_3)=u\tilde T_i(a_1)+v\tilde T_i(a_2)+w\tilde T_i(a_3)=ub_1+vb_2+wb_3.</span> 因此对 <span class="tex-math">\forall x\in\mathbb{R}^3</span>，<span class="tex-math">\tilde T_1(x)=\tilde T_2(x)</span>．故 <span class="tex-math">\tilde T_1=\tilde T_2</span>，从而有 <span class="tex-math">T_1=T_2</span>． <span class="tex-math">\blacksquare</span></p>
</dd>
</dl>
</dd>
<dt><span>题目 6.</span></dt>
<dd>
<p>设平面 <span class="tex-math">\mathbb{R}^2</span> 中的圆 <span class="tex-math">\Gamma</span> 与两个圆 <span class="tex-math">\Gamma_i\colon x^2+y^2+2D_ix+2E_iy+F_i=0,\ i=1,2</span> 都正交（交点处切线垂直），请证明 <span class="tex-math">\Gamma</span> 和 <span class="tex-math">\Gamma_1,\Gamma_2</span> 所生成的圆系，即 <span class="tex-math tex-display">k_1(x^2+y^2+2D_1x+2E_1y+F_1)+k_2(x^2+y^2+2D_2x+2E_2y+F_2)=0</span> 中的每一个圆都正交．</p>
<p><strong>【解答】</strong> 证明．首先证明：圆 <span class="tex-math">\Gamma\colon x^2+y^2+2Dx+2Ey+F=0</span> 与圆 <span class="tex-math">\Gamma'\colon x^2+y^2+2D'x+2E'y+F'=0</span> 正交当且仅当 <span class="tex-math">F+F'=2DD'+2EE'</span>．</p>
<p><span class="tex-math">\Gamma</span> 是以 <span class="tex-math">(-D,-E)</span> 为圆心，半径为 <span class="tex-math">\sqrt{D^2+E^2-F}</span> 的圆；<span class="tex-math">\Gamma'</span> 是以 <span class="tex-math">(-D',-E')</span> 为圆心，半径为 <span class="tex-math">\sqrt{(D')^2+(E')^2-F'}</span> 的圆．它们正交当且仅当两圆心连线和两条半径构成以两圆心连线为斜边的直角三角形．于是 <span class="tex-math">D^2+E^2-F+(D')^2+(E')^2-F'=(D-D')^2+(E-E')^2</span>，整理得到结论．</p>
<p>回到原题．<span class="tex-math">\Gamma</span> 与 <span class="tex-math">\Gamma_1,\Gamma_2</span> 正交表明 <span class="tex-math">F+F_i=2DD_i+2EE_i,\ i=1,2</span>．<span class="tex-math">k_1+k_2\neq0</span> 时，可以将圆系方程写为 <span class="tex-math tex-display">x^2+y^2+2\frac{k_1D_1+k_2D_2}{k_1+k_2}x+2\frac{k_1E_1+k_2E_2}{k_1+k_2}y+\frac{k_1F_1+k_2F_2}{k_1+k_2}=0.</span> 要证明 <span class="tex-math">\Gamma</span> 与圆系中的每一个圆都正交，只需验证 <span class="tex-math tex-display">F+\frac{k_1F_1+k_2F_2}{k_1+k_2}=2D\frac{k_1D_1+k_2D_2}{k_1+k_2}+2E\frac{k_1E_1+k_2E_2}{k_1+k_2}.</span> 而这来源于 <span class="tex-math tex-display">\begin{align*}
(k_1+k_2)F+k_1F_1+k_2F_2&amp;=k_1(F+F_1)+k_2(F+F_2)\\
&amp;=k_1(2DD_1+2EE_1)+k_2(2DD_2+2EE_2)\\
&amp;=2D(k_1D_1+k_2D_2)+2E(k_1E_1+k_2E_2),
\end{align*}</span> 两边同时除以 <span class="tex-math">k_1+k_2</span> 即可． <span class="tex-math">\blacksquare</span></p>
</dd>
</dl>
</div>
