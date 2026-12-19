---
title: "2026 年春季学期线性代数 B1 期末试卷及参考解答"
---

# 2026 年春季学期线性代数 B1 期末试卷及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-b1/2026-spring-final) / [答案](/math/linear-algebra-b1/2026-spring-final-answers) / **试题+答案** · [下载 PDF（119 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2026-spring-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2026-spring-final/2026-spring-final.tex)

</div>

## 一、填空题：本题共 8 小题，每题 5 分，共 40 分。

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>记 <span class="tex-math">\mathbb{R}_3[x]</span> 为次数小于或等于 <span class="tex-math">3</span> 的所有实多项式组成的实线性空间. 已知 <span class="tex-math">f_1(x) = x^3 - x^2</span>，<span class="tex-math">f_2(x) = x^2 - x</span>，<span class="tex-math">f_3(x) = x - 1</span>，<span class="tex-math">f_4(x) = 1</span> 为 <span class="tex-math">\mathbb{R}_3[x]</span> 的一组基. 则 <span class="tex-math">x^3</span> 在这组基下的坐标为 <span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">(1, 1, 1, 1)^T</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathcal{A}</span> 为三维欧氏空间上的第二类正交变换. 若 <span class="tex-math">\mathcal{A}</span> 有一个辐角为 <span class="tex-math">\dfrac{\pi}{2}</span> 的复特征值，则线性变换 <span class="tex-math">\mathcal{A} \circ \mathcal{A} + 2\mathcal{A}</span> 的行列式为 <span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">-5</span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>平面 <span class="tex-math">\mathbb{R}^2</span> 上的线性变换 <span class="tex-math">\mathcal{A} : \begin{pmatrix} x \\ y \end{pmatrix} \mapsto \begin{pmatrix} 4 &amp; 1 \\ 1 &amp; -2 \end{pmatrix} \begin{pmatrix} x \\ y \end{pmatrix}</span> 将单位圆 <span class="tex-math">C</span> 变成椭圆 <span class="tex-math">E</span>，则椭圆 <span class="tex-math">E</span> 的长短半轴的长度分别为 <span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\sqrt{10} + 1</span> 和 <span class="tex-math">\sqrt{10} - 1</span>.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>若线性变换在某组基下的矩阵为 <span class="tex-math">\begin{pmatrix} 3 &amp; 0 &amp; -4 \\ x &amp; -1 &amp; 2 \\ 2 &amp; 4 &amp; 1 \end{pmatrix}</span>，在另一组基下矩阵为 <span class="tex-math">\begin{pmatrix} 1 &amp; &amp; \\ &amp; y &amp; \\ &amp; &amp; -1 \end{pmatrix}</span>，则 <span class="tex-math">xy = \underline{\hspace{2cm}}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">-6</span>.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">V = \mathbb{F}^{2\times 2}</span>，记 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 2 \\ 3 &amp; 4 \end{pmatrix}</span>. 若 <span class="tex-math">V</span> 上的线性变换 <span class="tex-math">\mathcal{A}</span> 满足 <span class="tex-math">\mathcal{A}(M) = MA</span>. 则 <span class="tex-math">\mathcal{A}</span> 在基 <span class="tex-math tex-display">\begin{pmatrix} 1 &amp; 0 \\ 0 &amp; 0 \end{pmatrix},\;
\begin{pmatrix} 0 &amp; 1 \\ 0 &amp; 0 \end{pmatrix},\;
\begin{pmatrix} 0 &amp; 0 \\ 1 &amp; 0 \end{pmatrix},\;
\begin{pmatrix} 0 &amp; 0 \\ 0 &amp; 1 \end{pmatrix}</span> 下的矩阵为 <span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\begin{pmatrix} 1 &amp; 3 &amp; 0 &amp; 0 \\ 2 &amp; 4 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; 1 &amp; 3 \\ 0 &amp; 0 &amp; 2 &amp; 4 \end{pmatrix}</span>.</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>二次型 <span class="tex-math">Q(x_1, x_2, x_3) = x_1^2 + x_2^2 + 2x_1 x_2 + 2x_2 x_3</span> 的规范形为 <span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">y_1^2 + y_2^2 - y_3^2</span>.</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathcal{A}</span> 是 <span class="tex-math">4n - 1</span> 维空间上的线性变换，若 <span class="tex-math">\operatorname{rank}\mathcal{A} = 3n</span>，则 <span class="tex-math">\operatorname{rank}\mathcal{A}^3</span> 的取值范围是 <span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">[n + 2,\, 3n]</span>.</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>超定线性方程组 <span class="tex-math">\begin{pmatrix} 1 &amp; 1 \\ 1 &amp; 2 \\ 2 &amp; 1 \end{pmatrix} \mathbf{x} = \begin{pmatrix} 1 \\ 2 \\ 3 \end{pmatrix}</span> 的最小二乘解为 <span class="tex-math">\mathbf{x} = \underline{\hspace{2.5cm}}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\left(\dfrac{14}{11},\, \dfrac{3}{11}\right)^T</span>.</p>
</dd>
</dl>
<p><strong>以下第二到七大题请写出详细解题过程，评分按步骤给分。</strong></p>
</div>

## 二、（10 分）计算题. 请计算矩阵高次幂（要求结果中不能出现根式）.

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\begin{pmatrix} 4 &amp; 6 \\ -3 &amp; -5 \end{pmatrix}^{2026}</span>,</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\begin{pmatrix} 2 &amp; 2 \\ -2 &amp; 0 \end{pmatrix}^{2026}</span>.</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 4 &amp; 6 \\ -3 &amp; -5 \end{pmatrix}</span>. 则其特征多项式为 <span class="tex-math tex-display">P_A(\lambda) = \det(\lambda I - A) = \begin{vmatrix} \lambda - 4 &amp; -6 \\ 3 &amp; \lambda + 5 \end{vmatrix} = (\lambda - 4)(\lambda + 5) + 18 = \lambda^2 + \lambda - 2 = (\lambda - 1)(\lambda + 2).</span> 因此，其特征值为 <span class="tex-math">\lambda_1 = 1,\; \lambda_2 = -2</span>.</p>
<p>解线性方程组 <span class="tex-math">(A - I)X = \begin{pmatrix} 3 &amp; 6 \\ -3 &amp; -6 \end{pmatrix} X = 0</span> 得特征向量 <span class="tex-math">\bm{\xi}_1 = \begin{pmatrix} -2 \\ 1 \end{pmatrix}</span>.</p>
<p>类似地，解线性方程组 <span class="tex-math">(A + 2I)X = \begin{pmatrix} 6 &amp; 6 \\ -3 &amp; -3 \end{pmatrix} X = 0</span> 得特征向量 <span class="tex-math">\bm{\xi}_2 = \begin{pmatrix} -1 \\ 1 \end{pmatrix}</span>.</p>
<p>令 <span class="tex-math">P = \begin{pmatrix} -2 &amp; -1 \\ 1 &amp; 1 \end{pmatrix}</span>，<span class="tex-math">\Lambda = \begin{pmatrix} 1 &amp; 0 \\ 0 &amp; -2 \end{pmatrix}</span>. 则 <span class="tex-math">\det P = -1</span>，故 <span class="tex-math">P^{-1} = \begin{pmatrix} -1 &amp; -1 \\ 1 &amp; 2 \end{pmatrix}</span> 以及 <span class="tex-math">A = P\Lambda P^{-1}</span>. 因此 <span class="tex-math tex-display">\begin{align*}
A^{2026} &amp;= (P\Lambda P^{-1})^{2026} = P\Lambda^{2026} P^{-1} \\
&amp;= \begin{pmatrix} -2 &amp; -1 \\ 1 &amp; 1 \end{pmatrix}
\begin{pmatrix} 1 &amp; 0 \\ 0 &amp; 2^{2026} \end{pmatrix}
\begin{pmatrix} -1 &amp; -1 \\ 1 &amp; 2 \end{pmatrix}
= \begin{pmatrix} 2 - 2^{2026} &amp; 2 - 2^{2027} \\ 2^{2026} - 1 &amp; 2^{2027} - 1 \end{pmatrix}.
\end{align*}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">B = \begin{pmatrix} 1 &amp; 1 \\ -1 &amp; 0 \end{pmatrix}</span>. 直接计算可得 <span class="tex-math tex-display">B^3 = \begin{pmatrix} 1 &amp; 1 \\ -1 &amp; 0 \end{pmatrix}
\begin{pmatrix} 1 &amp; 1 \\ -1 &amp; 0 \end{pmatrix}
\begin{pmatrix} 1 &amp; 1 \\ -1 &amp; 0 \end{pmatrix}
= \begin{pmatrix} -1 &amp; \\ &amp; -1 \end{pmatrix}</span> 因此 <span class="tex-math">B^6 = I</span>.</p>
<p>从而我们有 <span class="tex-math tex-display">\begin{pmatrix} 2 &amp; 2 \\ -2 &amp; 0 \end{pmatrix}^{2026}
= 2^{2026} B^{2026} = 2^{2026} B^{6\times 337 + 4} = 2^{2026} B^4 = -2^{2026} B.</span> 因此，<span class="tex-math">\begin{pmatrix} 2 &amp; 2 \\ -2 &amp; 0 \end{pmatrix}^{2026} = \begin{pmatrix} -2^{2026} &amp; -2^{2026} \\ 2^{2026} &amp; 0 \end{pmatrix}</span>.</p>
<p>注：如果按 (1) 中的方法计算，分值分配同 (1).</p>
</dd>
</dl>
</div>

## 三、（10 分）

<div class="exam-body" v-pre>
<p>记 <span class="tex-math">\mathbb{R}_3[x]</span> 为次数小于或等于 <span class="tex-math">3</span> 的所有实多项式组成的实线性空间. 对任意 <span class="tex-math">f \in \mathbb{R}_3[x]</span>，定义 <span class="tex-math tex-display">\mathcal{D}(f) = -f + xf' + 2f' + f''.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>验证 <span class="tex-math">\mathcal{D}</span> 为实线性空间 <span class="tex-math">\mathbb{R}_3[x]</span> 上的线性变换.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>线性变换 <span class="tex-math">\mathcal{D}</span> 是否可对角化？为什么？</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>只需验证可加性与齐次性. 整理变换表达式： <span class="tex-math tex-display">\mathcal{D}(f) = -f + (x + 2)f' + f''.</span></p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>可加性：任取 <span class="tex-math">f, g \in \mathbb{R}_3[x]</span>， <span class="tex-math tex-display">\begin{align*}
\mathcal{D}(f + g) &amp;= -(f + g) + (x + 2)(f + g)' + (f + g)'' \\
&amp;= -f - g + (x + 2)f' + (x + 2)g' + f'' + g'' \\
&amp;= \bigl[-f + (x + 2)f' + f''\bigr] + \bigl[-g + (x + 2)g' + g''\bigr] = \mathcal{D}(f) + \mathcal{D}(g).
\end{align*}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>齐次性：任取 <span class="tex-math">k \in \mathbb{R}</span>， <span class="tex-math tex-display">\begin{align*}
\mathcal{D}(kf) &amp;= -(kf) + (x + 2)(kf)' + (kf)'' \\
&amp;= -kf + k(x + 2)f' + kf'' = k \cdot \bigl[-f + (x + 2)f' + f''\bigr] = k\mathcal{D}(f).
\end{align*}</span></p>
</dd>
</dl>
<p>可加、齐次均满足，故 <span class="tex-math">\mathcal{D}</span> 是 <span class="tex-math">\mathbb{R}_3[x]</span> 上的线性变换.</p>
<p>这第一问考察基本概念（送分题），只要学生提到要验证这两条性质，就可以给满 <span class="tex-math">4</span> 分.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\mathcal{D}</span> 可对角化.</p>
<p>证明如下：取标准基 <span class="tex-math">1, x, x^2, x^3</span>，对单项式 <span class="tex-math">x^n</span> 计算： <span class="tex-math tex-display">\mathcal{D}(x^n) = -x^n + (x + 2) \cdot nx^{n-1} + n(n - 1)x^{n-2} = (n - 1)x^n + 2nx^{n-1} + n(n - 1)x^{n-2}.</span> 分别代入 <span class="tex-math">n = 0, 1, 2, 3</span>： <span class="tex-math tex-display">\mathcal{D}(1) = -1,\quad \mathcal{D}(x) = 2,\quad \mathcal{D}(x^2) = 2 + 4x + x^2,\quad \mathcal{D}(x^3) = 6x + 6x^2 + 2x^3.</span> 写出变换在基 <span class="tex-math">1, x, x^2, x^3</span> 下的矩阵 <span class="tex-math">M</span>（列向量为各像的坐标）： <span class="tex-math tex-display">M = \begin{pmatrix} -1 &amp; 2 &amp; 2 &amp; 0 \\ 0 &amp; 0 &amp; 4 &amp; 6 \\ 0 &amp; 0 &amp; 1 &amp; 6 \\ 0 &amp; 0 &amp; 0 &amp; 2 \end{pmatrix}.</span> <span class="tex-math">M</span> 为上三角矩阵，对角元是全部特征值：<span class="tex-math">\lambda_1 = -1,\; \lambda_2 = 0,\; \lambda_3 = 1,\; \lambda_4 = 2</span>，四个特征值互不相同. 有限维线性空间上，若线性变换的特征值两两互异，则该变换可对角化.</p>
<p>因此 <span class="tex-math">\mathcal{D}</span> 可对角化.</p>
</dd>
</dl>
</div>

## 四、（10 分）

<div class="exam-body" v-pre>
<p>求矩阵 <span class="tex-math">A = \begin{pmatrix} 2 &amp; 7 &amp; 13 \\ 1 &amp; 1 &amp; -2 \\ 2 &amp; -3 &amp; -3 \end{pmatrix}</span> 的 QR 分解. 即，将 <span class="tex-math">A</span> 分解为正交矩阵和上三角矩阵的乘积.</p>
<p><strong>【解答】</strong> 通过 Gram-Schmidt 正交化对列向量正交化、单位化，逐步构造 <span class="tex-math">Q</span> 和 <span class="tex-math">R</span>. 设矩阵 <span class="tex-math">A = [\alpha_1, \alpha_2, \alpha_3]</span>，其中列向量为： <span class="tex-math tex-display">\alpha_1 = (2, 1, 2)^T,\quad \alpha_2 = (7, 1, -3)^T,\quad \alpha_3 = (13, -2, -3)^T</span> <strong>处理 <span class="tex-math">\alpha_1</span>：</strong>令 <span class="tex-math">\beta_1 = \alpha_1</span>，计算 <span class="tex-math">\beta_1</span> 的模长和单位化： <span class="tex-math tex-display">r_{11} = \|\beta_1\| = \sqrt{2^2 + 1^2 + 2^2} = 3,\quad e_1 = \frac{\beta_1}{r_{11}} = \left(\frac{2}{3},\, \frac{1}{3},\, \frac{2}{3}\right)^T</span> <strong>处理 <span class="tex-math">\alpha_2</span>：</strong>投影系数 <span class="tex-math">r_{12} = (\alpha_2, e_1) = \alpha_2^T e_1 = 3</span>. <span class="tex-math tex-display">\beta_2 := \alpha_2 - r_{12} e_1 = (5, 0, -5)^T</span> 计算 <span class="tex-math">\beta_2</span> 的模长和单位化： <span class="tex-math tex-display">r_{22} = \|\beta_2\| = \sqrt{5^2 + 0^2 + (-5)^2} = 5\sqrt{2},\quad e_2 = \frac{\beta_2}{r_{22}} = \left(\frac{1}{\sqrt{2}},\, 0,\, \frac{-1}{\sqrt{2}}\right)^T</span> <strong>处理 <span class="tex-math">\alpha_3</span>：</strong>投影系数 <span class="tex-math">r_{13} = (\alpha_3, e_1) = \alpha_3^T e_1 = 6</span>，<span class="tex-math">r_{23} = (\alpha_3, e_2) = \alpha_3^T e_2 = 8\sqrt{2}</span> <span class="tex-math tex-display">\beta_3 = \alpha_3 - r_{13} e_1 - r_{23} e_2 = (1, -4, 1)^T.</span> 计算 <span class="tex-math">\beta_3</span> 的模长和单位化： <span class="tex-math tex-display">r_{33} = \|\beta_3\| = \sqrt{1^2 + (-2)^2 + 1^2} = 3\sqrt{2},\quad e_3 = \frac{\beta_3}{r_{33}} = \left(\frac{1}{3\sqrt{2}},\, \frac{-4}{3\sqrt{2}},\, \frac{1}{3\sqrt{2}}\right)^T</span> <span class="exam-errata">（勘误：根号内 <span class="tex-math">(-2)^2</span> 应为 <span class="tex-math">(-4)^2</span>）</span></p>
<p>最终 QR 分解结果：正交矩阵 <span class="tex-math">Q</span>（以 <span class="tex-math">e_1, e_2, e_3</span> 为列向量）为： <span class="tex-math tex-display">Q = \begin{pmatrix}
\dfrac{2}{3} &amp; \dfrac{1}{\sqrt{2}} &amp; \dfrac{1}{3\sqrt{2}} \\[6pt]
\dfrac{1}{3} &amp; 0 &amp; \dfrac{-4}{3\sqrt{2}} \\[6pt]
\dfrac{2}{3} &amp; \dfrac{-1}{\sqrt{2}} &amp; \dfrac{1}{3\sqrt{2}}
\end{pmatrix}</span> 上三角矩阵 <span class="tex-math">R</span>（以 <span class="tex-math">r_{ij}</span> 为矩阵元）为： <span class="tex-math tex-display">R = \begin{pmatrix}
3 &amp; 3 &amp; 6 \\
0 &amp; 5\sqrt{2} &amp; 8\sqrt{2} \\
0 &amp; 0 &amp; 3\sqrt{2}
\end{pmatrix}.</span></p>
</div>

## 五、（10 分）

<div class="exam-body" v-pre>
<p>给定二次曲面在直角坐标系下的方程 <span class="tex-math tex-display">3x_1^2 + 3x_2^2 + 5x_3^2 + 2x_1 x_2 - 2x_1 x_3 - 2x_2 x_3 = 1.</span> 用正交变换将其化为标准方程，并指出这是什么类型的二次曲面.</p>
<p><strong>【解答】</strong> 二次型对应的实对称矩阵为 <span class="tex-math">A = \begin{pmatrix} 3 &amp; 1 &amp; -1 \\ 1 &amp; 3 &amp; -1 \\ -1 &amp; -1 &amp; 5 \end{pmatrix}</span>.</p>
<p>该矩阵的特征多项式 <span class="tex-math">P_A(\lambda) = |\lambda E - A| = \begin{vmatrix} \lambda - 3 &amp; -1 &amp; 1 \\ -1 &amp; \lambda - 3 &amp; 1 \\ 1 &amp; 1 &amp; \lambda - 5 \end{vmatrix} = (\lambda - 2)(\lambda - 3)(\lambda - 6)</span>，解得特征值：<span class="tex-math">\lambda_1 = 2,\; \lambda_2 = 3,\; \lambda_3 = 6</span>.</p>
<p>分别求解齐次线性方程组 <span class="tex-math">(\lambda_i E - A)\bm{x} = \mathbf{0}</span>：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>对 <span class="tex-math">\lambda_1 = 2</span>，得基础解系 <span class="tex-math">\bm{\xi}_1 = (-1, 1, 0)^T</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>对 <span class="tex-math">\lambda_2 = 3</span>，得基础解系 <span class="tex-math">\bm{\xi}_2 = (1, 1, 1)^T</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>对 <span class="tex-math">\lambda_3 = 6</span>，得基础解系 <span class="tex-math">\bm{\xi}_3 = (1, 1, -2)^T</span>.</p>
</dd>
</dl>
<p>将特征向量单位化，构造正交矩阵（实对称矩阵不同特征值的特征向量两两正交，无需额外正交化）： <span class="tex-math tex-display">Q = \left(\frac{\bm{\xi}_1}{\|\bm{\xi}_1\|},\, \frac{\bm{\xi}_2}{\|\bm{\xi}_2\|},\, \frac{\bm{\xi}_3}{\|\bm{\xi}_3\|}\right)
= \begin{pmatrix}
-\dfrac{1}{\sqrt{2}} &amp; \dfrac{1}{\sqrt{3}} &amp; \dfrac{1}{\sqrt{6}} \\[6pt]
\dfrac{1}{\sqrt{2}} &amp; \dfrac{1}{\sqrt{3}} &amp; \dfrac{1}{\sqrt{6}} \\[6pt]
0 &amp; \dfrac{1}{\sqrt{3}} &amp; -\dfrac{2}{\sqrt{6}}
\end{pmatrix},</span> 作正交变换 <span class="tex-math">\bm{x} = Q\bm{y}</span>（其中 <span class="tex-math">\bm{y} = (y_1, y_2, y_3)^T</span>），该变换为直角坐标变换，保持曲面几何形状不变. 将正交变换代入原曲面方程，二次型化为标准形，得到曲面的标准方程： <span class="tex-math tex-display">2y_1^2 + 3y_2^2 + 6y_3^2 = 1.</span> 该曲面为<strong>椭球面</strong>.</p>
</div>

## 六、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A</span> 为实方阵满足 <span class="tex-math">AA^T = A^T A</span>. 证明若存在实可逆矩阵 <span class="tex-math">P</span> 使得 <span class="tex-math">P^{-1}AP</span> 为对角阵，则 <span class="tex-math">A</span> 为对称阵.</p>
<p><strong>【解答】</strong> 证明. 我们分三步完成证明：</p>
<p><strong>步骤 1：提取线性无关的特征向量</strong>设可逆矩阵 <span class="tex-math">P = (\bm{\alpha}_1, \bm{\alpha}_2, \ldots, \bm{\alpha}_n)</span>，其中 <span class="tex-math">\bm{\alpha}_i \in \mathbb{R}^n</span> 是 <span class="tex-math">P</span> 的列向量. 记 <span class="tex-math">\operatorname{diag}(\lambda_1, \lambda_2, \ldots, \lambda_n) := P^{-1}AP</span>，按列展开等式 <span class="tex-math">AP = P\operatorname{diag}(\lambda_1, \lambda_2, \ldots, \lambda_n)</span>，得 <span class="tex-math">\bm{\alpha}_1, \bm{\alpha}_2, \ldots, \bm{\alpha}_n</span> 是 <span class="tex-math">A</span> 的 <span class="tex-math">n</span> 个线性无关的实特征向量，对应实特征值 <span class="tex-math">\lambda_1, \lambda_2, \ldots, \lambda_n</span>.</p>
<p><strong>步骤 2：矩阵 <span class="tex-math">A</span> 与 <span class="tex-math">A^T</span> 有相同的特征值和特征向量</strong>对任意实向量 <span class="tex-math">\bm{x} \in \mathbb{R}^n</span> 和实数 <span class="tex-math">\lambda</span>，分别计算 <span class="tex-math">A\bm{x} - \lambda \bm{x}</span> 与 <span class="tex-math">A^T \bm{x} - \lambda \bm{x}</span> 的欧氏范数平方： <span class="tex-math tex-display">\begin{align*}
\|A\bm{x} - \lambda \bm{x}\|^2 &amp;= (A\bm{x} - \lambda \bm{x})^T(A\bm{x} - \lambda \bm{x}) \\
&amp;= \bm{x}^T A^T A \bm{x} - \lambda \bm{x}^T A^T \bm{x} - \lambda \bm{x}^T A \bm{x} + \lambda^2 \bm{x}^T \bm{x}, \\[4pt]
\|A^T \bm{x} - \lambda \bm{x}\|^2 &amp;= (A^T \bm{x} - \lambda \bm{x})^T(A^T \bm{x} - \lambda \bm{x}) \\
&amp;= \bm{x}^T A A^T \bm{x} - \lambda \bm{x}^T A \bm{x} - \lambda \bm{x}^T A^T \bm{x} + \lambda^2 \bm{x}^T \bm{x}.
\end{align*}</span> 由条件 <span class="tex-math">AA^T = A^T A</span>，且对实向量有 <span class="tex-math">\bm{x}^T A \bm{x} = \bm{x}^T A^T \bm{x}</span>（一阶矩阵转置等于自身），因此两式右端完全相等，即： <span class="tex-math tex-display">\|A\bm{x} - \lambda \bm{x}\|^2 = \|A^T \bm{x} - \lambda \bm{x}\|^2</span> 对特征向量 <span class="tex-math">\bm{\alpha}_i</span>，有 <span class="tex-math">A\bm{\alpha}_i - \lambda_i \bm{\alpha}_i = \mathbf{0}</span>，故 <span class="tex-math">\|A\bm{\alpha}_i - \lambda_i \bm{\alpha}_i\|^2 = 0</span>，代入上式得： <span class="tex-math tex-display">\|A^T \bm{\alpha}_i - \lambda_i \bm{\alpha}_i\|^2 = 0</span> 由欧氏范数的正定性，范数为 <span class="tex-math">0</span> 当且仅当向量为零向量，因此： <span class="tex-math tex-display">A^T \bm{\alpha}_i = \lambda_i \bm{\alpha}_i,\quad i = 1, 2, \ldots, n</span></p>
<p><strong>步骤 3：推出 <span class="tex-math">A</span> 为对称矩阵</strong>由上述结论，对所有 <span class="tex-math">i</span> 有： <span class="tex-math tex-display">(A - A^T)\bm{\alpha}_i = A\bm{\alpha}_i - A^T \bm{\alpha}_i = \lambda_i \bm{\alpha}_i - \lambda_i \bm{\alpha}_i = \mathbf{0}</span> 由于 <span class="tex-math">\bm{\alpha}_1, \ldots, \bm{\alpha}_n</span> 线性无关，构成 <span class="tex-math">\mathbb{R}^n</span> 的一组基；线性变换在一组基上的像全为零向量，当且仅当该变换为零变换. 因此： <span class="tex-math tex-display">A - A^T = O \implies A^T = A</span> 综上，<span class="tex-math">A</span> 为对称矩阵.</p>
</div>

## 七、（10 分）证明题.

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>如果 <span class="tex-math">A</span> 和 <span class="tex-math">B</span> 为同阶的正交方阵，且 <span class="tex-math">\det A = -\det B</span>，证明 <span class="tex-math">A + B</span> 是奇异方阵.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 为满足 <span class="tex-math">A^3 = A</span> 的 <span class="tex-math">n</span> 阶复方阵，证明 <span class="tex-math">A</span> 有 <span class="tex-math">n</span> 个线性无关的特征向量.</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明. 因为正交矩阵均可逆，且正交矩阵的逆矩阵、两个正交矩阵的乘积仍为正交矩阵，故 <span class="tex-math">A^{-1}B</span> 是正交矩阵. 对其计算行列式： <span class="tex-math tex-display">\det(A^{-1}B) = \det(A^{-1}) \cdot \det(B) = -1.</span> 正交矩阵的特征值满足以下性质：所有特征值的模长均为 <span class="tex-math">1</span>；特征多项式的复根以共轭成对的形式出现，任意一对共轭复特征值 <span class="tex-math">\mu</span> 与 <span class="tex-math">\bar{\mu}</span> 的乘积为 <span class="tex-math tex-display">\mu \cdot \bar{\mu} = |\mu|^2 = 1</span> 因此全体非实特征值的乘积为 <span class="tex-math">1</span>. 由于矩阵的行列式等于其所有特征值的乘积，而 <span class="tex-math">\det(A^{-1}B) = -1</span>，因此 <span class="tex-math">A^{-1}B</span> 的全体实特征值的乘积必为 <span class="tex-math">-1</span>. 又因为正交矩阵的实特征值只能取 <span class="tex-math">1</span> 或 <span class="tex-math">-1</span>，故 <span class="tex-math">-1</span> 必然是 <span class="tex-math">A^{-1}B</span> 的一个特征值.</p>
<p>根据特征值定义，<span class="tex-math">-1</span> 是 <span class="tex-math">A^{-1}B</span> 的特征值等价于 <span class="tex-math">\det(I + A^{-1}B) = 0</span>. 对 <span class="tex-math">\det(A + B)</span> 提取公因子 <span class="tex-math">A</span>，代入上式可得： <span class="tex-math tex-display">\det(A + B) = \det\bigl[A(I + A^{-1}B)\bigr] = \det(A) \cdot \det(I + A^{-1}B) = 0</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">\lambda</span> 为特征值，<span class="tex-math">x</span> 为属于 <span class="tex-math">\lambda</span> 的特征向量. 则 <span class="tex-math">0 = (A^3 - A)x = (\lambda^3 - \lambda)x</span>. 由于特征向量非零，<span class="tex-math">\lambda^3 - \lambda = 0</span>. 因此 <span class="tex-math">\lambda</span> 只能取 <span class="tex-math">0</span>，<span class="tex-math">1</span> 或者 <span class="tex-math">-1</span>. 分别在三个特征子空间 <span class="tex-math">V_A(0), V_A(1), V_A(-1)</span> 中取基 <span class="tex-math">\bm{\alpha}_1, \bm{\alpha}_2, \ldots, \bm{\alpha}_r</span>；<span class="tex-math">\bm{\beta}_1, \bm{\beta}_2, \ldots, \bm{\beta}_s</span>；和 <span class="tex-math">\bm{\gamma}_1, \bm{\gamma}_2, \ldots, \bm{\gamma}_t</span>. 将三组向量合并为向量组 <span class="tex-math tex-display">\begin{equation*}
\bm{\alpha}_1, \ldots, \bm{\alpha}_r,\; \bm{\beta}_1, \ldots, \bm{\beta}_s,\; \bm{\gamma}_1, \ldots, \bm{\gamma}_t. \tag{$*$}
\end{equation*}</span> 我们只需证明该向量组构成整个空间的一组基.</p>
<p><strong>该向量组为一组生成元：</strong>由条件 <span class="tex-math">A^3 = A</span>，矩阵满足 <span class="tex-math">f(A) = 0</span>，其中 <span class="tex-math">f(x) = x^3 - x = x(x - 1)(x + 1)</span>. 考察 <span class="tex-math tex-display">f_1(x) = (x - 1)(x + 1),\quad f_2(x) = x(x + 1),\quad f_3(x) = x(x - 1),</span> 显然满足恒等式 <span class="tex-math tex-display">1 = -f_1(x) + \frac{1}{2} f_2(x) + \frac{1}{2} f_3(x).</span> 将矩阵 <span class="tex-math">A</span> 代入，得单位矩阵的如下分解 <span class="tex-math tex-display">I = -f_1(A) + \frac{1}{2} f_2(A) + \frac{1}{2} f_3(A).</span> 对任意 <span class="tex-math">n</span> 维复向量 <span class="tex-math">\bm{\xi}</span>，将上述矩阵等式同时作用于 <span class="tex-math">\bm{\xi}</span>，得： <span class="tex-math tex-display">\bm{\xi} = \bm{\xi}_1 + \bm{\xi}_2 + \bm{\xi}_3</span> 其中 <span class="tex-math">\bm{\xi}_1 = -f_1(A)\bm{\xi}</span>，<span class="tex-math">\bm{\xi}_2 = \frac{1}{2} f_2(A)\bm{\xi}</span>，<span class="tex-math">\bm{\xi}_3 = \frac{1}{2} f_3(A)\bm{\xi}</span>. 由 <span class="tex-math">f(x) = x \cdot f_1(x) = (x - 1) \cdot f_2(x) = (x + 1) \cdot f_3(x)</span> 以及 <span class="tex-math">f(A) = 0</span>，可得 <span class="tex-math tex-display">\begin{align*}
A\bm{\xi}_1 &amp;= A \cdot \bigl(-f_1(A)\bm{\xi}\bigr) = -Af_1(A)\bm{\xi} = \mathbf{0} \\
(A - I)\bm{\xi}_2 &amp;= (A - I) \cdot \left(\frac{1}{2} f_2(A)\bm{\xi}\right) = \frac{1}{2}(A - I)f_2(A)\bm{\xi} = \mathbf{0} \\
(A + I)\bm{\xi}_3 &amp;= (A + I) \cdot \left(\frac{1}{2} f_3(A)\bm{\xi}\right) = \frac{1}{2}(A + I)f_3(A)\bm{\xi} = \mathbf{0}
\end{align*}</span> 即 <span class="tex-math">\bm{\xi}_1 \in V_A(0),\, \bm{\xi}_2 \in V_A(1),\, \bm{\xi}_3 \in V_A(-1)</span>. 由此可得 <span class="tex-math">(*)</span> 生成全空间.</p>
<p><strong>该向量组线性无关：</strong>设存在系数满足 <span class="tex-math">\sum_{i=1}^r k_i \bm{\alpha}_i + \sum_{j=1}^s l_j \bm{\beta}_j + \sum_{k=1}^t m_k \bm{\gamma}_k = \mathbf{0}</span>. 令 <span class="tex-math">\bm{u} = \sum k_i \bm{\alpha}_i</span>，<span class="tex-math">\bm{v} = \sum l_j \bm{\beta}_j</span>，<span class="tex-math">\bm{w} = \sum m_k \bm{\gamma}_k</span>，则 <span class="tex-math">\bm{u} + \bm{v} + \bm{w} = \mathbf{0}</span>. 由于属于不同特征值的特征向量线性无关，必有 <span class="tex-math">\bm{u} = \bm{v} = \bm{w} = \mathbf{0}</span>. 又因每组基本身线性无关，故所有系数 <span class="tex-math">k_i = l_j = m_k = 0</span>，因此合并向量组线性无关.</p>
<p>总而<span class="exam-errata">（勘误：疑为“从而”或“总而言之”）</span>，我们有 <span class="tex-math">n</span> 个线性无关的特征向量.</p>
</dd>
</dl>
</div>
