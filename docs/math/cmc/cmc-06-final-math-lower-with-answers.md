---
title: "第 6 届全国大学生数学竞赛决赛（数学类低年级组）试卷及参考解答"
---

# 第 6 届全国大学生数学竞赛决赛（数学类低年级组）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-06-final-math-lower) / [答案](/math/cmc/cmc-06-final-math-lower-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-06-final-math-lower-with-answers.pdf) · [⬇️ 下载 PDF（85 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-06-final-math-lower-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-06-final-math-lower/cmc-06-final-math-lower.tex) · [🗂️ 原合集（第 41 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 255-258 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、填空题（本题 20 分，每小题 5 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>实二次型 <span class="tex-math">2x_1x_2-x_1x_3+5x_2x_3</span> 的规范型为<span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">z_1^2+z_2^2-z_3^2</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{n}{3^n}</span> 的和为<span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{3}{4}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>计算 <span class="tex-math">I=\displaystyle\iint\limits_{x^2+y^2+z^2=1}\left(x^2+2y^2+3z^2\right)\,\mathrm{d}S=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">8\pi</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">A=\left(a_{ij}\right)</span> 为 <span class="tex-math">n</span> 阶实对称矩阵 <span class="tex-math">(n&gt;1)</span>，<span class="tex-math">rank(A)=n-1</span>，<span class="tex-math">A</span> 的每行元素之和均为 0. 设 <span class="tex-math">2,3,\cdots,n</span> 为 <span class="tex-math">A</span> 的全部非零特征值. 用 <span class="tex-math">A_{11}</span> 表示 <span class="tex-math">A</span> 的元素 <span class="tex-math">a_{11}</span> 所对应的代数余子式，则有 <span class="tex-math">A_{11}=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">(n-1)!</span>.</p>
<p>秩 <span class="tex-math">A=n-1\Rightarrow</span> 秩 <span class="tex-math">A^*=1</span> 且 <span class="tex-math">Ax=0</span> 的解空间维数为 1. <span class="tex-math tex-display">A\text{ 行和}=0\Rightarrow A\begin{pmatrix}1\\ \vdots\\ 1\end{pmatrix}=0\Rightarrow Ax=0\text{ 的一组基础解系为}\begin{pmatrix}1\\ \vdots\\ 1\end{pmatrix}.</span> 注意到 <span class="tex-math">AA^*=0</span>，从而 <span class="tex-math">A^*</span> 的每一列均形如 <span class="tex-math">a\begin{pmatrix}1\\ \vdots\\ 1\end{pmatrix}</span>，又由于 <span class="tex-math">A</span> 为实对称矩阵，故 <span class="tex-math">A^*</span> 也为实对称矩阵，故 <span class="tex-math tex-display">A^*=\begin{pmatrix}a &amp; \cdots &amp; a\\ \vdots &amp; &amp; \vdots\\ a &amp; \cdots &amp; a\end{pmatrix}.</span> 考虑多项式 <span class="tex-math">f(\lambda)=|\lambda I-A|=\lambda(\lambda-2)\cdots(\lambda-n)</span>，其一次项系数为 <span class="tex-math">(-1)^{n-1}n!</span>. 另一方面，由 <span class="tex-math">f(\lambda)=|\lambda I-A|</span> 又知，其一次项系数为 <span class="tex-math">(-1)^{n-1}\left(A_{11}+\cdots+A_{nn}\right)</span>，结果为 <span class="tex-math">a=(n-1)!</span>.</p>
</dd>
</dl>
</div>

## 二、（本题 15 分）

<div class="exam-body" v-pre>
<p>设空间中定点 <span class="tex-math">P</span> 到一定直线 <span class="tex-math">l</span> 的距离为 <span class="tex-math">p</span>. 一族球面中的每个球面都过点 <span class="tex-math">P</span>，且截直线 <span class="tex-math">l</span> 得到的弦长都是定值 <span class="tex-math">a</span>. 求该球面族的球心的轨迹.</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">l</span> 为 <span class="tex-math">z</span> 轴，以过点 <span class="tex-math">P</span> 且垂直于 <span class="tex-math">z</span> 轴的直线为 <span class="tex-math">x</span> 轴来建立直角坐标系，可以设 <span class="tex-math">P:(p,0,0)</span>，<span class="tex-math">l</span> 的参数方程为：<span class="tex-math">l:x=0,\ y=0,\ z=t</span>.</p>
<p>设球面 <span class="tex-math">C</span> 的球心为 <span class="tex-math">\left(x_0,y_0,z_0\right)</span>，由于 <span class="tex-math">C</span> 过点 <span class="tex-math">P</span>，则 <span class="tex-math tex-display">C:\left(x-x_0\right)^2+\left(y-y_0\right)^2+\left(z-z_0\right)^2=\left(p-x_0\right)^2+{y_0}^2+{z_0}^2.</span> 求 <span class="tex-math">l</span> 与 <span class="tex-math">C</span> 的交点：将 <span class="tex-math">l</span> 的参数方程代入 <span class="tex-math">C</span>，有 <span class="tex-math tex-display">{x_0}^2+{y_0}^2+\left(t-z_0\right)^2=\left(p-x_0\right)^2+{y_0}^2+{z_0}^2.</span> 即 <span class="tex-math tex-display">\begin{equation*}
t^2-2z_0t+\left(2px_0-p^2\right)=0.\tag{1}
\end{equation*}</span> 由此可得两个解为 <span class="tex-math">t_{1,2}=z_0\pm\sqrt{z_0^2-\left(2px_0-p^2\right)}</span>. 故弦长 <span class="tex-math">a=\left|t_1-t_2\right|=2\sqrt{z_0^2-\left(2px_0-p^2\right)}</span>，从而 <span class="tex-math tex-display">\begin{equation*}
z_0^2-2px_0+p^2-\frac{a^2}{4}=0.\tag{2}
\end{equation*}</span> 反之，如果球面 <span class="tex-math">C</span> 的球心满足 (2)，如果 <span class="tex-math">C</span> 过点 <span class="tex-math">P</span>，此时二次方程 (1) 的判别式 <span class="tex-math tex-display">\Delta=4z_0^2-4\left(2px_0-p^2\right)=a^2\geq0,</span> 方程有两个实根 <span class="tex-math">t_{1,2}=z_0\pm\dfrac{a}{2}</span>. 从而 <span class="tex-math">C</span> 和 <span class="tex-math">l</span> 相交，而且截出来弦长为 <span class="tex-math">a</span>. 所以所求轨迹方程为 <span class="tex-math tex-display">z^2-2px+p^2-\frac{a^2}{4}=0.</span></p>
</div>

## 三、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\Gamma=\left\{\begin{pmatrix}z_1 &amp; z_2\\ -\bar{z}_2 &amp; \bar{z}_1\end{pmatrix}\ \middle|\ z_1,z_2\in C\right\}</span>，其中 <span class="tex-math">C</span> 表示复数域. 试证明：<span class="tex-math">\forall A\in\Gamma</span>，<span class="tex-math">A</span> 的 Jordan 标准型 <span class="tex-math">J_A</span> 仍属于 <span class="tex-math">\Gamma</span>；进一步还存在可逆的矩阵 <span class="tex-math">P\in\Gamma</span> 使得 <span class="tex-math">P^{-1}AP=J_A</span>.</p>
<p><strong>【解答】</strong> 对 <span class="tex-math">A=\begin{pmatrix}z_1 &amp; z_2\\ -\bar{z}_2 &amp; \bar{z}_1\end{pmatrix}</span>，且特征方程为 <span class="tex-math tex-display">\begin{align*}
0&amp;=\left|\lambda I-A\right|=\lambda^2-2\operatorname{Re}z_1\lambda+\left|z_1\right|^2+\left|z_2\right|^2\\
\Delta&amp;=4\left(\operatorname{Re}z_1\right)^2-4\left(\left|z_1\right|^2+\left|z_2\right|^2\right)\leq0
\end{align*}</span> 情形 1：<span class="tex-math">\Delta=0</span>. 此时，<span class="tex-math">z_2=0,\ z_1=\operatorname{Re}z_1</span>，从而 <span class="tex-math">A=\begin{pmatrix}\operatorname{Re}z_1 &amp; 0\\ 0 &amp; \operatorname{Re}z_1\end{pmatrix}=J_A\in\Gamma</span>.</p>
<p>取 <span class="tex-math">P=I</span> 即有 <span class="tex-math">P^{-1}AP=J_A</span>.</p>
<p>情形 2：<span class="tex-math">\Delta&lt;0</span>. 此时 <span class="tex-math">A</span> 的特征值为 <span class="tex-math tex-display">\begin{align*}
\lambda_1&amp;=\operatorname{Re}z_1+i\sqrt{\left|z_1\right|^2+\left|z_2\right|^2-\left(\operatorname{Re}z_1\right)^2}\\
\lambda_2&amp;=\operatorname{Re}z_1-i\sqrt{\left|z_1\right|^2+\left|z_2\right|^2-\left(\operatorname{Re}z_1\right)^2}\\
\lambda_2&amp;=\bar{\lambda}_1,\ \lambda_2\neq\lambda_1
\end{align*}</span> 从而 <span class="tex-math">J_A=\begin{pmatrix}\lambda_1 &amp; 0\\ 0 &amp; \lambda_2\end{pmatrix}\in\Gamma</span>.</p>
<p>现取 <span class="tex-math">A</span> 关于 <span class="tex-math">\lambda_1</span> 的一个非零特征向量 <span class="tex-math">\begin{pmatrix}x\\ y\end{pmatrix}</span>，则有 <span class="tex-math tex-display">\begin{pmatrix}z_1 &amp; z_2\\ -\bar{z}_2 &amp; \bar{z}_1\end{pmatrix}\begin{pmatrix}x\\ y\end{pmatrix}=\lambda_1\begin{pmatrix}x\\ y\end{pmatrix}
\Leftrightarrow
\begin{cases}\overline{z_1x}+\overline{z_2y}=\overline{\lambda_1}\bar{x}\\ z_2\bar{x}-z_1\bar{y}=-\overline{\lambda_1}\bar{y}\end{cases}</span> 直接检验知 <span class="tex-math">A\begin{pmatrix}-\bar{y}\\ \bar{x}\end{pmatrix}=\bar{\lambda}_1\begin{pmatrix}-\bar{y}\\ \bar{x}\end{pmatrix}</span>，因此 <span class="tex-math">\begin{pmatrix}-\bar{y}\\ \bar{x}\end{pmatrix}</span> 为 <span class="tex-math">A</span> 关于 <span class="tex-math">\bar{\lambda}_1</span> 的一个非零特征向量. 令 <span class="tex-math">P=\begin{pmatrix}x &amp; -\bar{y}\\ y &amp; \bar{x}\end{pmatrix}</span>，则有 <span class="tex-math">P</span> 可逆，且 <span class="tex-math">P\in\Gamma,\ P^{-1}AP=J_A</span>.</p>
</div>

## 四、（本题 20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)=\begin{cases}x\sin\dfrac{1}{x}, &amp; x\neq0,\\ 0, &amp; x=0.\end{cases}</span> 求最大常数 <span class="tex-math">\alpha</span> 满足 <span class="tex-math tex-display">\sup_{x\neq y}\frac{\left|f(x)-f(y)\right|}{\left|x-y\right|^{\alpha}}&lt;+\infty.</span></p>
<p><strong>【解答】</strong> <span class="tex-math">\alpha</span> 的最大值为 <span class="tex-math">\dfrac{1}{2}</span>.</p>
<p>若 <span class="tex-math">\alpha&gt;\dfrac{1}{2}</span>，取 <span class="tex-math">x_n=(n\pi)^{-1},\ y_n=\left(\left(n+\dfrac{1}{2}\right)\pi\right)^{-1}</span>，则 <span class="tex-math tex-display">\frac{\left|f\left(x_n\right)-f\left(y_n\right)\right|}{\left|x_n-y_n\right|^{\alpha}}=2^{\alpha}\pi^{\alpha-1}n^{2\alpha-1}\left(1+\frac{1}{2n}\right)^{\alpha-1}\to\infty.</span> 下面证明 <span class="tex-math">\displaystyle\sup_{x\neq y}\frac{\left|f(x)-f(y)\right|}{\left|x-y\right|^{\frac{1}{2}}}&lt;+\infty</span>.</p>
<p>由于 <span class="tex-math">f(x)</span> 为偶函数，不妨设 <span class="tex-math">0\leq x&lt;y</span>，令 <span class="tex-math tex-display">z=\sup\left\{u\leq y\mid f(u)=f(x)\right\}</span> 则 <span class="tex-math">z^{-1}\leq y^{-1}+2\pi</span>. <span class="tex-math tex-display">\begin{align*}
\left|f(x)-f(y)\right|&amp;=\left|f(z)-f(y)\right|\leq\int_z^y\left|f'(t)\right|\,\mathrm{d}t\leq\left|y-z\right|^{\frac{1}{2}}\left(\int_z^yf'(t)^2\,\mathrm{d}t\right)^{\frac{1}{2}}\\
&amp;\leq\left|x-y\right|^{\frac{1}{2}}\left(\int_z^y\left(\sin\frac{1}{t}-\frac{1}{t}\cos\frac{1}{t}\right)^2\,\mathrm{d}t\right)^{\frac{1}{2}}\\
&amp;\xlongequal{s=\frac{1}{t}}\left|x-y\right|^{\frac{1}{2}}\left(\int_{y^{-1}}^{z^{-1}}\left(\frac{\sin s}{s}-\cos s\right)^2\,\mathrm{d}s\right)^{\frac{1}{2}}\\
&amp;\leq\left|x-y\right|^{\frac{1}{2}}\left(\int_{y^{-1}}^{y^{-1}+2\pi}4\,\mathrm{d}s\right)^{\frac{1}{2}}=\sqrt{8\pi}\left|x-y\right|^{\frac{1}{2}}.
\end{align*}</span></p>
</div>

## 五、（本题 15 分）

<div class="exam-body" v-pre>
<p><span class="tex-math">a(t),f(t)</span> 为实连续函数，<span class="tex-math">\forall t\in R</span>，有 <span class="tex-math tex-display">f(t)&gt;0,\ a(t)\geq1,\ \int_0^{\infty}f(t)\,\mathrm{d}t=+\infty.</span> 已知 <span class="tex-math">x(t)</span> 满足 <span class="tex-math">x''(t)+a(t)f\bigl(x(t)\bigr)\leq0,\ \forall t\in R</span>. 求证：<span class="tex-math">x(t)</span> 在 <span class="tex-math">[0,+\infty)</span> 有上界.</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">x''(t)\leq-a(t)f\bigl(x(t)\bigr)&lt;0</span>. 故 <span class="tex-math">x(t)</span> 是上凸的. 故 <span class="tex-math">\displaystyle\lim_{t\to\infty}x'(t)</span> 存在或为 <span class="tex-math">-\infty</span>. 若 <span class="tex-math">\displaystyle\varlimsup_{t\to\infty}x(t)=+\infty</span>，则 <span class="tex-math">x'(t)&gt;0</span>，<span class="tex-math">\displaystyle\lim_{t\to\infty}x(t)=+\infty</span>. 故 <span class="tex-math tex-display">x'(t)f\bigl(x(t)\bigr)\leq a(t)x'(t)f\bigl(x(t)\bigr)\leq-x'(t)x''(t),</span> 积分得 <span class="tex-math tex-display">\int_0^tf\bigl(x(s)\bigr)\,\mathrm{d}x(s)\leq\frac{x'(0)^2-x'(t)^2}{2}\leq\frac{x'(0)^2}{2}</span> 令 <span class="tex-math">t\to\infty</span> 得 <span class="tex-math">\displaystyle\int_0^{+\infty}f(x)\,\mathrm{d}x\leq\frac{x'(0)^2}{2}</span> 矛盾.</p>
</div>

## 六、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在区间 <span class="tex-math">[0,1]</span> 上连续可导，且 <span class="tex-math">f(0)=f(1)=0</span>. 求证： <span class="tex-math tex-display">\left[\int_0^1xf(x)\,\mathrm{d}x\right]^2\leq\frac{1}{45}\int_0^1\bigl(f'(x)\bigr)^2\,\mathrm{d}x,</span> 等号当且仅当 <span class="tex-math">f(x)=A\left(x-x^3\right)</span> 时成立，其中 <span class="tex-math">A</span> 是常数.</p>
<p><strong>【解答】</strong> 分部积分可得 <span class="tex-math tex-display">\int_0^1xf(x)\,\mathrm{d}x=\frac{1}{2}x^2f(x)\Big|_0^1-\int_0^1\frac{x^2}{2}f'(x)\,\mathrm{d}x=-\frac{1}{2}\int_0^1x^2f'(x)\,\mathrm{d}x</span> 因此，根据牛顿-莱布尼兹公式，得 <span class="tex-math tex-display">6\int_0^1xf(x)\,\mathrm{d}x=\int_0^1\left(1-3x^2\right)f'(x)\,\mathrm{d}x</span> 再根据 Cauchy 积分不等式，得 <span class="tex-math tex-display">36\left(\int_0^1xf(x)\,\mathrm{d}x\right)^2\leq\int_0^1\left(1-3x^2\right)^2\,\mathrm{d}x\int_0^1\bigl(f'(x)\bigr)^2\,\mathrm{d}x=\frac{4}{5}\int_0^1\bigl(f'(x)\bigr)^2\,\mathrm{d}x</span> 由此可得 <span class="tex-math">\displaystyle\left(\int_0^1xf(x)\,\mathrm{d}x\right)^2\leq\frac{1}{45}\int_0^1\bigl(f'(x)\bigr)^2\,\mathrm{d}x</span>，等号成立当且仅当 <span class="tex-math">f'(x)=A\left(1-3x^2\right)</span>，积分并由 <span class="tex-math">f(0)=f(1)=0</span>，即得 <span class="tex-math">f(x)=A\left(x-x^3\right)</span>.</p>
</div>
