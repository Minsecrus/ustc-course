---
title: "2023 年秋季学期线性代数 B1 期末试卷"
---

# 2023 年秋季学期线性代数 B1 期末试卷

<div class="exam-links">

**试题** / [答案](/math/linear-algebra-b1/2023-fall-final-answers) / [试题+答案](/math/linear-algebra-b1/2023-fall-final-with-answers) · [下载 PDF（51 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2023-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2023-fall-final/2023-fall-final.tex)

</div>

## 一、填空题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">1 + x + x^2 + x^3</span> 在 <span class="tex-math">\{1, (x - 1), (x - 1)^2, (x - 1)^3\}</span> 下的坐标为：<span class="blank"></span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">A</span> 的特征多项式 <span class="tex-math">(\lambda - 2)(\lambda^2 + 9)</span>，则 <span class="tex-math">\det(I - A)</span> 的值是 <span class="blank"></span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\begin{pmatrix} -1 &amp; 1 \\ -4 &amp; 3 \end{pmatrix}^{2024} = \underline{\hspace{3cm}}</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>二次型 <span class="tex-math">x_1^2 + 2x_2^2 + 2x_3^2 - t x_1 x_2 + 2x_1 x_3 + 2x_2 x_3</span> 正定，<span class="tex-math">t</span> 的取值范围为 <span class="blank"></span></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p><span class="tex-math">V \to V</span> 的线性变换在一组基 <span class="tex-math">\{\alpha_1, \alpha_2, \alpha_3\}</span> 下矩阵为 <span class="tex-math">\begin{pmatrix} 1 &amp; -1 &amp; 2 \\ 3 &amp; 0 &amp; -2 \\ 1 &amp; 1 &amp; 4 \end{pmatrix}</span>，则在 <span class="tex-math">\{\alpha_2, \alpha_3, \alpha_1\}</span> 下矩阵为 <span class="blank"></span></p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p><span class="tex-math">(x, y) \to (x + y, y)</span> 把单位圆变成椭圆，椭圆的长半轴是 <span class="blank"></span></p>
</dd>
</dl>
</div>

## 二、判断题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">A</span> 是 <span class="tex-math">n</span> 阶上三角正交方阵，则 <span class="tex-math">A</span> 是对角阵．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">A</span> 是满足 <span class="tex-math">AA^T = 0</span> 的复矩阵，则 <span class="tex-math">A = 0</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">A</span> 正定，<span class="tex-math">B</span> 对称，则存在正实数 <span class="tex-math">c</span> 使得 <span class="tex-math">cA + B</span> 正定．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>线性空间的子空间 <span class="tex-math">X, Y</span> 满足 <span class="tex-math">X \cup Y</span> 是子空间，则 <span class="tex-math">X \subset Y</span> 或 <span class="tex-math">Y \subset X</span>．</p>
</dd>
</dl>
</div>

## 三、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>三、</span></dt>
<dd>
<p>二次型 <span class="tex-math">Q(x_1, x_2, x_3) = x_1^2 - 2x_2^2 - 2x_3^2 - 4x_1 x_2 + 4x_1 x_3 + a x_2 x_3</span> 经过变换 <span class="tex-math">X = PY</span> 可以变为 <span class="tex-math">b y_1^2 + 2y_2^2 - 7y_3^2</span>．</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">a</span> 和 <span class="tex-math">b</span> 分别是多少</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求出正交矩阵 <span class="tex-math">P</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">Q = 1</span> 是什么类型的曲面？</p>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>对多项式 <span class="tex-math">f, g</span> 定义 <span class="tex-math">(f, g) = \frac{1}{2}\int_{-1}^{1} f(x)g(x)\,\mathrm{d}x</span>．</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明这是一个内积．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>把一组基 <span class="tex-math">\{1, x, x^2, x^3\}</span> 正交化为标准正交基．</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">h(x) = 1 + x^3</span>，<span class="tex-math">W</span> 为 <span class="tex-math">\{x, x^2\}</span> 张成的子空间，求一个 <span class="tex-math">k \in W</span> 使得 <span class="tex-math">|h - k|</span> 最小．</p>
</dd>
</dl>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>记 <span class="tex-math">M = \begin{pmatrix} 7 &amp; 1 \\ 2 &amp; 7 \end{pmatrix}</span>，二阶方阵的线性变换 <span class="tex-math">\mathfrak{U}(X) = MX - XM</span>．</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathfrak{U}</span> 在基 <span class="tex-math">\{E_{11}, E_{12}, E_{21}, E_{22}\}</span> 下的矩阵，其中 <span class="tex-math">E_{ij}</span> 是 <span class="tex-math">i</span> 行 <span class="tex-math">j</span> 列为 <span class="tex-math">1</span> 其他为 <span class="tex-math">0</span> 的矩阵．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathfrak{U}</span> 的特征值和对应的特征向量．</p>
</dd>
</dl>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>实对称方阵 <span class="tex-math">A, B</span>，满足 <span class="tex-math">AB = BA</span>．</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 <span class="tex-math">A, B</span> 存在公共特征向量 <span class="tex-math">v</span>．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明存在正交方阵 <span class="tex-math">P</span> 使得 <span class="tex-math">P^T AP,\ P^T BP</span> 都是对角阵．</p>
</dd>
</dl>
</dd>
</dl>
</div>
