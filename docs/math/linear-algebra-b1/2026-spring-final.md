---
title: "2026 年春季学期线性代数 B1 期末试卷"
---

# 2026 年春季学期线性代数 B1 期末试卷

<div class="exam-links">

**试题** / [答案](/math/linear-algebra-b1/2026-spring-final-answers) / [试题+答案](/math/linear-algebra-b1/2026-spring-final-with-answers) · [下载 PDF（63 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2026-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2026-spring-final/2026-spring-final.tex)

</div>

## 一、填空题：本题共 8 小题，每题 5 分，共 40 分。

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>记 <span class="tex-math">\mathbb{R}_3[x]</span> 为次数小于或等于 <span class="tex-math">3</span> 的所有实多项式组成的实线性空间. 已知 <span class="tex-math">f_1(x) = x^3 - x^2</span>，<span class="tex-math">f_2(x) = x^2 - x</span>，<span class="tex-math">f_3(x) = x - 1</span>，<span class="tex-math">f_4(x) = 1</span> 为 <span class="tex-math">\mathbb{R}_3[x]</span> 的一组基. 则 <span class="tex-math">x^3</span> 在这组基下的坐标为 <span class="blank"></span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathcal{A}</span> 为三维欧氏空间上的第二类正交变换. 若 <span class="tex-math">\mathcal{A}</span> 有一个辐角为 <span class="tex-math">\dfrac{\pi}{2}</span> 的复特征值，则线性变换 <span class="tex-math">\mathcal{A} \circ \mathcal{A} + 2\mathcal{A}</span> 的行列式为 <span class="blank"></span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>平面 <span class="tex-math">\mathbb{R}^2</span> 上的线性变换 <span class="tex-math">\mathcal{A} : \begin{pmatrix} x \\ y \end{pmatrix} \mapsto \begin{pmatrix} 4 &amp; 1 \\ 1 &amp; -2 \end{pmatrix} \begin{pmatrix} x \\ y \end{pmatrix}</span> 将单位圆 <span class="tex-math">C</span> 变成椭圆 <span class="tex-math">E</span>，则椭圆 <span class="tex-math">E</span> 的长短半轴的长度分别为 <span class="blank"></span>.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>若线性变换在某组基下的矩阵为 <span class="tex-math">\begin{pmatrix} 3 &amp; 0 &amp; -4 \\ x &amp; -1 &amp; 2 \\ 2 &amp; 4 &amp; 1 \end{pmatrix}</span>，在另一组基下矩阵为 <span class="tex-math">\begin{pmatrix} 1 &amp; &amp; \\ &amp; y &amp; \\ &amp; &amp; -1 \end{pmatrix}</span>，则 <span class="tex-math">xy = \underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">V = \mathbb{F}^{2\times 2}</span>，记 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 2 \\ 3 &amp; 4 \end{pmatrix}</span>. 若 <span class="tex-math">V</span> 上的线性变换 <span class="tex-math">\mathcal{A}</span> 满足 <span class="tex-math">\mathcal{A}(M) = MA</span>. 则 <span class="tex-math">\mathcal{A}</span> 在基 <span class="tex-math tex-display">\begin{pmatrix} 1 &amp; 0 \\ 0 &amp; 0 \end{pmatrix},\;
\begin{pmatrix} 0 &amp; 1 \\ 0 &amp; 0 \end{pmatrix},\;
\begin{pmatrix} 0 &amp; 0 \\ 1 &amp; 0 \end{pmatrix},\;
\begin{pmatrix} 0 &amp; 0 \\ 0 &amp; 1 \end{pmatrix}</span> 下的矩阵为 <span class="blank"></span>.</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>二次型 <span class="tex-math">Q(x_1, x_2, x_3) = x_1^2 + x_2^2 + 2x_1 x_2 + 2x_2 x_3</span> 的规范形为 <span class="blank"></span>.</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathcal{A}</span> 是 <span class="tex-math">4n - 1</span> 维空间上的线性变换，若 <span class="tex-math">\operatorname{rank}\mathcal{A} = 3n</span>，则 <span class="tex-math">\operatorname{rank}\mathcal{A}^3</span> 的取值范围是 <span class="blank"></span>.</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>超定线性方程组 <span class="tex-math">\begin{pmatrix} 1 &amp; 1 \\ 1 &amp; 2 \\ 2 &amp; 1 \end{pmatrix} \mathbf{x} = \begin{pmatrix} 1 \\ 2 \\ 3 \end{pmatrix}</span> 的最小二乘解为 <span class="tex-math">\mathbf{x} = \underline{\hspace{2.5cm}}</span>.</p>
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
</div>

## 四、（10 分）

<div class="exam-body" v-pre>
<p>求矩阵 <span class="tex-math">A = \begin{pmatrix} 2 &amp; 7 &amp; 13 \\ 1 &amp; 1 &amp; -2 \\ 2 &amp; -3 &amp; -3 \end{pmatrix}</span> 的 QR 分解. 即，将 <span class="tex-math">A</span> 分解为正交矩阵和上三角矩阵的乘积.</p>
</div>

## 五、（10 分）

<div class="exam-body" v-pre>
<p>给定二次曲面在直角坐标系下的方程 <span class="tex-math tex-display">3x_1^2 + 3x_2^2 + 5x_3^2 + 2x_1 x_2 - 2x_1 x_3 - 2x_2 x_3 = 1.</span> 用正交变换将其化为标准方程，并指出这是什么类型的二次曲面.</p>
</div>

## 六、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A</span> 为实方阵满足 <span class="tex-math">AA^T = A^T A</span>. 证明若存在实可逆矩阵 <span class="tex-math">P</span> 使得 <span class="tex-math">P^{-1}AP</span> 为对角阵，则 <span class="tex-math">A</span> 为对称阵.</p>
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
</div>
