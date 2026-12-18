---
title: "第 6 届全国大学生数学竞赛决赛（数学类高年级组）试卷及参考解答"
---

# 第 6 届全国大学生数学竞赛决赛（数学类高年级组）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-06-final-math-upper) / [答案](/math/cmc/cmc-06-final-math-upper-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-06-final-math-upper-with-answers.pdf) · [⬇️ 下载 PDF（135 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-06-final-math-upper-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-06-final-math-upper/cmc-06-final-math-upper.tex) · [🗂️ 原合集（第 42-43 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 259-266 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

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
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{3}{4}</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>计算 <span class="tex-math">\displaystyle I=\iint\limits_{x^2+y^2+z^2=1}\left(x^2+2y^2+3z^2\right)\,\mathrm{d}S=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">8\pi</span>.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">A=\left(a_{ij}\right)</span> 为 <span class="tex-math">n</span> 阶实对称矩阵 <span class="tex-math">(n&gt;1)</span>，<span class="tex-math">\operatorname{rank}(A)=n-1</span>，<span class="tex-math">A</span> 的每行元素之和均为 <span class="tex-math">0</span>. 设 <span class="tex-math">2,3,\cdots,n</span> 为 <span class="tex-math">A</span> 的全部非零特征值. 用 <span class="tex-math">A_{11}</span> 表示 <span class="tex-math">A</span> 的元素 <span class="tex-math">a_{11}</span> 所对应的代数余子式，则有 <span class="tex-math">A_{11}=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">(n-1)!</span>.</p>
<p>秩 <span class="tex-math">A=n-1\Rightarrow</span> 秩 <span class="tex-math">A^*=1</span> 且 <span class="tex-math">Ax=0</span> 的解空间维数为 1. <span class="tex-math tex-display">A\ \text{行和}=0\Rightarrow A\begin{pmatrix}1\\ \vdots\\ 1\end{pmatrix}=0\Rightarrow Ax=0\ \text{的一组基础解系为}\begin{pmatrix}1\\ \vdots\\ 1\end{pmatrix}.</span> 注意到 <span class="tex-math">AA^*=0</span>，从而 <span class="tex-math">A^*</span> 的每一列均形如 <span class="tex-math">a\begin{pmatrix}1\\ \vdots\\ 1\end{pmatrix}</span>，又由于 <span class="tex-math">A</span> 为实对称矩阵，故 <span class="tex-math">A^*</span> 也为实对称矩阵，故 <span class="tex-math tex-display">A^*=\begin{pmatrix}a &amp; \cdots &amp; a\\ \vdots &amp; &amp; \vdots\\ a &amp; \cdots &amp; a\end{pmatrix}.</span> 考虑多项式 <span class="tex-math">f(\lambda)=|\lambda I-A|=\lambda(\lambda-2)\cdots(\lambda-n)</span>，其一次项系数为 <span class="tex-math">(-1)^{n-1}n!</span>.</p>
<p>另一方面，由 <span class="tex-math">f(\lambda)=|\lambda I-A|</span> 又知，其一次项系数为 <span class="tex-math">(-1)^{n-1}\left(A_{11}+\cdots+A_{nn}\right)</span>，结果为 <span class="tex-math">a=(n-1)!</span>.</p>
</dd>
</dl>
</div>

## 二、（本题 15 分）

<div class="exam-body" v-pre>
<p>设空间中定点 <span class="tex-math">P</span> 到一定直线 <span class="tex-math">l</span> 的距离为 <span class="tex-math">p</span>. 一族球面中的每个球面都过点 <span class="tex-math">P</span>，且截直线 <span class="tex-math">l</span> 得到的弦长都是定值 <span class="tex-math">a</span>. 求该球面族的球心的轨迹.</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">l</span> 为 <span class="tex-math">z</span> 轴，以过点 <span class="tex-math">P</span> 且垂直于 <span class="tex-math">z</span> 轴的直线为 <span class="tex-math">x</span> 轴来建立直角坐标系，可以设 <span class="tex-math">P:(p,0,0)</span>，<span class="tex-math">l</span> 的参数方程为：<span class="tex-math">l:\ x=0,\ y=0,\ z=t</span>.</p>
<p>设球面 <span class="tex-math">C</span> 的球心为 <span class="tex-math">(x_0,y_0,z_0)</span>，由于 <span class="tex-math">C</span> 过点 <span class="tex-math">P</span>，则 <span class="tex-math tex-display">C:\ (x-x_0)^2+(y-y_0)^2+(z-z_0)^2=(p-x_0)^2+y_0^2+z_0^2.</span> 求 <span class="tex-math">l</span> 与 <span class="tex-math">C</span> 的交点：将 <span class="tex-math">l</span> 的参数方程代入 <span class="tex-math">C</span>，有 <span class="tex-math tex-display">x_0^2+y_0^2+(t-z_0)^2=(p-x_0)^2+y_0^2+z_0^2,</span> 即 <span class="tex-math tex-display">\begin{equation*}
  t^2-2z_0t+\left(2px_0-p^2\right)=0. \tag{1}
\end{equation*}</span> 由此可得两解为 <span class="tex-math">t_{1,2}=z_0\pm\sqrt{z_0^2-\left(2px_0-p^2\right)}</span>. 故弦长 <span class="tex-math tex-display">a=\left|t_1-t_2\right|=2\sqrt{z_0^2-\left(2px_0-p^2\right)},</span> 从而 <span class="tex-math tex-display">\begin{equation*}
  z_0^2-2px_0+p^2-\frac{a^2}{4}=0. \tag{2}
\end{equation*}</span> 反之，如果球面 <span class="tex-math">C</span> 的球心满足 (2)，如果 <span class="tex-math">C</span> 过点 <span class="tex-math">P</span>，此时二次方程 (1) 的判别式 <span class="tex-math tex-display">\Delta=4z_0^2-4\left(2px_0-p^2\right)=a^2\ge 0,</span> 方程有两个实根 <span class="tex-math">t_{1,2}=z_0\pm\dfrac{a}{2}</span>. 从而 <span class="tex-math">C</span> 和 <span class="tex-math">l</span> 相交，而且截出来弦长为 <span class="tex-math">a</span>. 所以所求轨迹方程为 <span class="tex-math tex-display">z^2-2px+p^2-\frac{a^2}{4}=0.</span></p>
</div>

## 三、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\Gamma=\left\{\begin{pmatrix}z_1 &amp; z_2\\ -\bar z_2 &amp; \bar z_1\end{pmatrix}\ \middle|\ z_1,z_2\in\mathbb{C}\right\}</span>，其中 <span class="tex-math">\mathbb{C}</span> 表示复数域. 试证明：<span class="tex-math">\forall A\in\Gamma</span>，<span class="tex-math">A</span> 的 Jordan 标准型 <span class="tex-math">J_A</span> 仍属于 <span class="tex-math">\Gamma</span>；进一步还存在可逆的矩阵 <span class="tex-math">P\in\Gamma</span> 使得 <span class="tex-math">P^{-1}AP=J_A</span>.</p>
<p><strong>【解答】</strong> 对 <span class="tex-math">A=\begin{pmatrix}z_1 &amp; z_2\\ -\bar z_2 &amp; \bar z_1\end{pmatrix}</span>，且特征方程为 <span class="tex-math tex-display">\begin{aligned}
  0&amp;=\left|\lambda I-A\right|=\lambda^2-2\operatorname{Re}z_1\,\lambda+\left|z_1\right|^2+\left|z_2\right|^2,\\
  \Delta&amp;=4\left(\operatorname{Re}z_1\right)^2-4\left(\left|z_1\right|^2+\left|z_2\right|^2\right)\le 0.
\end{aligned}</span> 情形 1：<span class="tex-math">\Delta=0</span>. 此时，<span class="tex-math">z_2=0</span>，<span class="tex-math">z_1=\operatorname{Re}z_1</span>，从而 <span class="tex-math">A=\begin{pmatrix}\operatorname{Re}z_1 &amp; 0\\ 0 &amp; \operatorname{Re}z_1\end{pmatrix}=J_A\in\Gamma</span>，取 <span class="tex-math">P=I</span> 即有 <span class="tex-math">P^{-1}AP=J_A</span>.</p>
<p>情形 2：<span class="tex-math">\Delta&lt;0</span>. 此时 <span class="tex-math">A</span> 的特征值为 <span class="tex-math tex-display">\begin{aligned}
  \lambda_1&amp;=\operatorname{Re}z_1+\mathrm{i}\sqrt{\left|z_1\right|^2+\left|z_2\right|^2-\left(\operatorname{Re}z_1\right)^2},\\
  \lambda_2&amp;=\operatorname{Re}z_1-\mathrm{i}\sqrt{\left|z_1\right|^2+\left|z_2\right|^2-\left(\operatorname{Re}z_1\right)^2},\\
  \lambda_2&amp;=\bar\lambda_1,\quad \lambda_2\ne\lambda_1.
\end{aligned}</span> 从而 <span class="tex-math">J_A=\begin{pmatrix}\lambda_1 &amp; 0\\ 0 &amp; \lambda_2\end{pmatrix}\in\Gamma</span>.</p>
<p>现取 <span class="tex-math">A</span> 关于 <span class="tex-math">\lambda_1</span> 的一个非零特征向量 <span class="tex-math">\begin{pmatrix}x\\ y\end{pmatrix}</span>，则有 <span class="tex-math tex-display">\begin{pmatrix}z_1 &amp; z_2\\ -\bar z_2 &amp; \bar z_1\end{pmatrix}\begin{pmatrix}x\\ y\end{pmatrix}=\lambda_1\begin{pmatrix}x\\ y\end{pmatrix}
  \iff
  \begin{cases}
    \overline{z_1x}+\overline{z_2y}=\bar\lambda_1\bar x,\\
    z_2\bar x-z_1\bar y=-\bar\lambda_1\bar y.
  \end{cases}</span> 直接检验知 <span class="tex-math">A\begin{pmatrix}-\bar y\\ \bar x\end{pmatrix}=\bar\lambda_1\begin{pmatrix}-\bar y\\ \bar x\end{pmatrix}</span>，因此 <span class="tex-math">\begin{pmatrix}-\bar y\\ \bar x\end{pmatrix}</span> 为 <span class="tex-math">A</span> 关于 <span class="tex-math">\bar\lambda_1</span> 的一个非零特征向量. 令 <span class="tex-math">P=\begin{pmatrix}x &amp; -\bar y\\ y &amp; \bar x\end{pmatrix}</span>，则有 <span class="tex-math">P</span> 可逆，且 <span class="tex-math">P\in\Gamma</span>，<span class="tex-math">P^{-1}AP=J_A</span>.</p>
</div>

## 四、（本题 20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)=\begin{cases}x\sin\dfrac{1}{x}, &amp; x\ne 0,\\ 0, &amp; x=0.\end{cases}</span> 求最大常数 <span class="tex-math">\alpha</span> 满足 <span class="tex-math tex-display">\sup_{x\ne y}\frac{\left|f(x)-f(y)\right|}{\left|x-y\right|^{\alpha}}&lt;+\infty.</span></p>
<p><strong>【解答】</strong> <span class="tex-math">\alpha</span> 的最大值为 <span class="tex-math">\dfrac{1}{2}</span>.</p>
<p>若 <span class="tex-math">\alpha&gt;\dfrac{1}{2}</span>，取 <span class="tex-math">x_n=(n\pi)^{-1}</span>，<span class="tex-math">y_n=\left(\left(n+\dfrac{1}{2}\right)\pi\right)^{-1}</span>，则 <span class="tex-math tex-display">\frac{\left|f(x_n)-f(y_n)\right|}{\left|x_n-y_n\right|^{\alpha}}=2^{\alpha}\pi^{\alpha-1}n^{2\alpha-1}\left(1+\frac{1}{2n}\right)^{\alpha-1}\to\infty.</span> 下面证明 <span class="tex-math">\displaystyle\sup_{x\ne y}\frac{\left|f(x)-f(y)\right|}{\left|x-y\right|^{\frac12}}&lt;+\infty</span>.</p>
<p>由于 <span class="tex-math">f(x)</span> 为偶函数，不妨设 <span class="tex-math">0\le x&lt;y</span>，令 <span class="tex-math tex-display">z=\sup\left\{u\le y\mid f(u)=f(x)\right\},</span> 则 <span class="tex-math">z^{-1}\le y^{-1}+2\pi</span>. <span class="tex-math tex-display">\begin{aligned}
  \left|f(x)-f(y)\right|&amp;=\left|f(z)-f(y)\right|\le\int_z^y\left|f'(t)\right|\,\mathrm{d}t\le\left|y-z\right|^{\frac12}\left(\int_z^y f'(t)^2\,\mathrm{d}t\right)^{\frac12}\\
  &amp;\le\left|x-y\right|^{\frac12}\left(\int_z^y\left(\sin\frac1t-\frac1t\cos\frac1t\right)^2\,\mathrm{d}t\right)^{\frac12}\\
  &amp;\xlongequal{s=\frac1t}\left|x-y\right|^{\frac12}\left(\int_{y^{-1}}^{z^{-1}}\left(\frac{\sin s}{s}-\cos s\right)^2\,\mathrm{d}s\right)^{\frac12}\\
  &amp;\le\left|x-y\right|^{\frac12}\left(\int_{y^{-1}}^{y^{-1}+2\pi}4\,\mathrm{d}s\right)^{\frac12}=\sqrt{8\pi}\left|x-y\right|^{\frac12}.
\end{aligned}</span></p>
</div>

## 五、（本题 15 分）

<div class="exam-body" v-pre>
<p><span class="tex-math">a(t)</span>，<span class="tex-math">f(t)</span> 为实连续函数，<span class="tex-math">\forall t\in\mathbb{R}</span>，有 <span class="tex-math tex-display">f(t)&gt;0,\quad a(t)\ge 1,\quad \int_0^{\infty}f(t)\,\mathrm{d}t=+\infty.</span> 已知 <span class="tex-math">x(t)</span> 满足 <span class="tex-math">x''(t)+a(t)f\big(x(t)\big)\le 0</span>，<span class="tex-math">\forall t\in\mathbb{R}</span>. 求证：<span class="tex-math">x(t)</span> 在 <span class="tex-math">[0,+\infty)</span> 有上界.</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">x''(t)\le -a(t)f\big(x(t)\big)&lt;0</span>. 故 <span class="tex-math">x(t)</span> 是上凸的. 故 <span class="tex-math">\displaystyle\lim_{t\to\infty}x'(t)</span> 存在或为 <span class="tex-math">-\infty</span>.</p>
<p>若 <span class="tex-math">\displaystyle\varlimsup_{t\to\infty}x(t)=+\infty</span>，则 <span class="tex-math">x'(t)&gt;0</span>，<span class="tex-math">\displaystyle\lim_{t\to\infty}x(t)=+\infty</span>. 故 <span class="tex-math tex-display">x'(t)f\big(x(t)\big)\le a(t)x'(t)f\big(x(t)\big)\le -x'(t)x''(t),</span> 积分得 <span class="tex-math tex-display">\int_0^t f\big(x(s)\big)\,\mathrm{d}x(s)\le\frac{x'(0)^2-x'(t)^2}{2}\le\frac{x'(0)^2}{2}.</span> 令 <span class="tex-math">t\to\infty</span> 得 <span class="tex-math">\displaystyle\int_0^{+\infty}f(x)\,\mathrm{d}x\le\frac{x'(0)^2}{2}</span> 矛盾.</p>
</div>

## 六、（本题 10 分，复变函数）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">a,b</span> 是两个不同的复数，求满足方程 <span class="tex-math tex-display">\begin{equation*}
  \big(f'(z)\big)^2=\big(f(z)-a\big)\big(f(z)-b\big) \tag{1}
\end{equation*}</span> 的非常数整函数 <span class="tex-math">f(z)</span>.</p>
<p><strong>【解答】</strong> 由 (1) 可得 <span class="tex-math tex-display">\begin{equation*}
  \left(f'-f+\frac{a+b}{2}\right)\left(f'+f-\frac{a+b}{2}\right)=-\left(\frac{a-b}{2}\right)^2. \tag{2}
\end{equation*}</span> 由此可知 <span class="tex-math">f'-f+\dfrac{a+b}{2}</span> 是无零点的整函数. 可设 <span class="tex-math tex-display">\begin{equation*}
  f'-f+\frac{a+b}{2}=\frac{a-b}{2}\mathrm{e}^{\alpha}, \tag{3}
\end{equation*}</span> 其中 <span class="tex-math">\alpha</span> 是一个整函数，由 (2) 得 <span class="tex-math tex-display">\begin{equation*}
  f'+f-\frac{a+b}{2}=-\frac{a-b}{2}\mathrm{e}^{-\alpha}. \tag{4}
\end{equation*}</span> 由 (3)(4) 可得 <span class="tex-math tex-display">\begin{align*}
  f&amp;=\frac{a+b}{2}-\frac{a-b}{4}\mathrm{e}^{\alpha}-\frac{a-b}{4}\mathrm{e}^{-\alpha}. \qquad\text{(5)}\\
  f'&amp;=\frac{a-b}{4}\mathrm{e}^{\alpha}-\frac{a-b}{4}\mathrm{e}^{-\alpha}. \qquad\text{(6)}
\end{align*}</span> 对 (5) 求导得 <span class="tex-math tex-display">\begin{equation*}
  f=\frac{a+b}{2}-\frac{a-b}{4}\mathrm{e}^{\alpha}-\frac{a-b}{4}\mathrm{e}^{-\alpha}. \tag{7}
\end{equation*}</span> （式 (7) 原文如此.）</p>
<p>由 (6)(7) 可得 <span class="tex-math tex-display">\left(\alpha'+1\right)\left(\mathrm{e}^{\alpha}-1\right)\left(\mathrm{e}^{\alpha}+1\right)=0,</span> 因此 <span class="tex-math">\mathrm{e}^{\alpha}-1=0</span> 或者 <span class="tex-math">\mathrm{e}^{\alpha}+1=0</span> 或者 <span class="tex-math">\alpha'+1=0</span>.</p>
<p>若 <span class="tex-math">\mathrm{e}^{\alpha}-1=0</span>，则由 (5) 得到 <span class="tex-math">f=b</span> 是一个常数；同理，若 <span class="tex-math">\mathrm{e}^{\alpha}+1=0</span>，则 <span class="tex-math">f=a</span>，也是一个常数；若 <span class="tex-math">\alpha'+1=0</span>，则 <span class="tex-math">\alpha(z)=-z+C</span>，其中 <span class="tex-math">C</span> 是任意常数，再由 (5) 可得 <span class="tex-math tex-display">f(z)=\frac{a+b}{2}-\frac{a-b}{4}\mathrm{e}^{-z+C}-\frac{a-b}{4}\mathrm{e}^{z-C}=\frac{a+b}{2}-\frac{a-b}{2}\operatorname{ch}(z-C).</span></p>
</div>

## 七、（本题 10 分，实变函数）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 是 <span class="tex-math">\mathbb{R}^1</span> 上的 Lipschitz 函数，Lipschitz 常数为 <span class="tex-math">K</span>，则对任意的可测集 <span class="tex-math">E\subset\mathbb{R}^1</span>，均有 <span class="tex-math">m\big(f(E)\big)\le K\cdot m(E)</span>.</p>
<p><strong>【解答】</strong> <strong>【思路一】</strong> 1) 在题设条件下，对任何可测集 <span class="tex-math">E</span>，有 <span class="tex-math">m^*\big(f(E)\big)\le K\cdot m(E)</span>.</p>
<p>(1) 若 <span class="tex-math">E</span> 为区间，由 <span class="tex-math">f</span> 的连续性知：<span class="tex-math">f(E)</span> 为区间. 又 <span class="tex-math">f(x)</span> 是 Lipschitz 函数，有 <span class="tex-math">\left|f(E)\right|\le K\left|E\right|</span>，即 <span class="tex-math tex-display">m\big(f(E)\big)\le K\cdot m(E).</span> (2) 若 <span class="tex-math">E</span> 为开集，由开集的构造知：<span class="tex-math">E=\bigcup\limits_{n\ge1}(\alpha_n,\beta_n)</span>，其中 <span class="tex-math">\left\{(\alpha_n,\beta_n)\right\}</span> 互不相交. 由 (1) 得： <span class="tex-math tex-display">\begin{aligned}
  m^*\big(f(E)\big)&amp;=m^*\Big(f\Big(\bigcup_{n\ge1}(\alpha_n,\beta_n)\Big)\Big)=m^*\Big(\bigcup_{n\ge1}(\alpha_n,\beta_n)\Big)\le\sum_{n\ge1}m^*f\big((\alpha_n,\beta_n)\big)\\
  &amp;\le K\sum_{n\ge1}m\big((\alpha_n,\beta_n)\big)=K\cdot m\Big(\bigcup_{n\ge1}(\alpha_n,\beta_n)\Big)=K\cdot m(E).
\end{aligned}</span> (3) 若 <span class="tex-math">E</span> 为可测，则 <span class="tex-math">\forall\varepsilon&gt;0</span>，<span class="tex-math">\exists</span> 开集 <span class="tex-math">G\supset E</span>，使得 <span class="tex-math">m(G-E)&lt;\varepsilon</span>. 由 (2) 及 <span class="tex-math">f(G)\supset f(E)</span> 知 <span class="tex-math tex-display">\begin{aligned}
  m^*\big(f(E)\big)&amp;\le m^*\big(f(G)\big)\le K\cdot m(G)=K\cdot m\big(E\cup(G-E)\big)\\
  &amp;\le K\cdot m(E)+K\cdot m(G-E)&lt;K\cdot m(E)+K\cdot\varepsilon.
\end{aligned}</span> 由 <span class="tex-math">\varepsilon</span> 的任意性知：<span class="tex-math">m^*\big(f(E)\big)\le K\cdot m(E)</span>.</p>
<p>2) 在题设条件下，若 <span class="tex-math">E</span> 可测，则 <span class="tex-math">f(E)</span> 可测. <span class="tex-math">E</span> 可测 <span class="tex-math">\Rightarrow\exists F_\sigma</span>-型集 <span class="tex-math">A=\bigcup\limits_{n=1}^{\infty}F_n</span>，<span class="tex-math">F_n</span> 闭集，<span class="tex-math">A\subset E</span>，<span class="tex-math">m(E-A)=0</span>. 又 <span class="tex-math">f(A)=\bigcup\limits_{n=1}^{\infty}f(F_n)</span>，由 <span class="tex-math">f(x)</span> 的连续性知，<span class="tex-math">f(F_n)</span> 闭. 那么 <span class="tex-math">f(A)</span> 是 <span class="tex-math">F_\sigma</span>-型集且 <span class="tex-math">f(A)\subset f(E)</span>. 由 1) 知： <span class="tex-math tex-display">m^*\big(f(E-A)\big)\le K\cdot m(E-A)=0.</span> 即 <span class="tex-math">m\big(f(E-A)\big)=0</span>. 而 <span class="tex-math">f(E-A)\supset f(E)-f(A)</span>，从而有 <span class="tex-math">m\big(f(E)-f(A)\big)=0</span>. 故 <span class="tex-math">f(E)</span> 可测.</p>
<p>综合 1)，2) 可得：对任意的可测集 <span class="tex-math">E</span>，均有 <span class="tex-math">f(E)</span> 可测且 <span class="tex-math">m\big(f(E)\big)\le K\cdot m(E)</span>.</p>
<p><strong>【思路 2】</strong> i) 若 <span class="tex-math">f(x)</span> 为 <span class="tex-math">\mathbb{R}^1</span> 上的绝对连续函数，<span class="tex-math">A\subset\mathbb{R}</span>，<span class="tex-math">m(A)=0</span>，则 <span class="tex-math">m\big(f(A)\big)=0</span>. <span class="tex-math tex-display">f\in AC\left(\mathbb{R}^1\right)\Rightarrow\forall\varepsilon&gt;0,\ \exists\delta&gt;0,</span> 对任意至多可数个互不相交的开区间 <span class="tex-math">\left\{(a_i,b_i)\right\}_{i\ge1}</span>，当 <span class="tex-math">\sum\limits_{i\ge1}(b_i-a_i)&lt;\delta</span> 时，有 <span class="tex-math tex-display">\sum_{i\ge1}\big(f(b_i)-f(a_i)\big)&lt;\varepsilon.</span> 由 <span class="tex-math">m(A)=0</span>，对上 <span class="tex-math">\delta&gt;0</span>，<span class="tex-math">\exists</span> 开集 <span class="tex-math">G\supset A</span>，<span class="tex-math">m(G)&lt;\delta</span>. 令 <span class="tex-math tex-display">G=\bigcup_{k\ge1}(c_k,d_k),\quad m_k=\min_{x\in[c_k,d_k]}f(x)=f(\alpha_k),\quad M_k=\min_{x\in[c_k,d_k]}f(x)=f(\beta_k).</span> （<span class="tex-math">M_k</span> 处的 <span class="tex-math">\min</span> 原文如此.） 因为 <span class="tex-math">\sum\limits_{k\ge1}(\beta_k-\alpha_k)\le\sum\limits_{k\ge1}(d_k-c_k)&lt;\delta</span>，所以 <span class="tex-math">\sum\limits_{k\ge1}\big(f(\beta_k)-f(\alpha_k)\big)&lt;\varepsilon</span>. 而 <span class="tex-math tex-display">m^*f(G)=m^*\Big(\bigcup_{k\ge1}f\big((c_k,d_k)\big)\Big)\le\sum_{k\ge1}\left|f(\beta_k)-f(\alpha_k)\right|&lt;\varepsilon.</span> 又因为 <span class="tex-math">f(G)\supset f(A)</span>，所以 <span class="tex-math">m^*f(A)&lt;\varepsilon</span>，由 <span class="tex-math">\varepsilon</span> 的任意性知 <span class="tex-math">m^*f(A)=0</span>.</p>
<p>ii) 若 <span class="tex-math">f(x)</span> 为 <span class="tex-math">\mathbb{R}^1</span> 上的绝对连续函数，<span class="tex-math">A</span> 可测，则 <span class="tex-math">f(A)</span> 可测. <span class="tex-math tex-display">\begin{gathered}
  A\ \text{可测}\Rightarrow\exists F_\sigma\text{-型集 }B=\bigcup_{n=1}^{\infty}F_n,\ F_n\ \text{闭集},\\
  B\subset A,\ m(A-B)=0\Rightarrow f(B)=\bigcup_{n=1}^{\infty}f(F_n),
\end{gathered}</span> 由 <span class="tex-math">f</span> 的连续性知，<span class="tex-math">f(F_n)</span> 闭. 那么 <span class="tex-math">f(B)</span> 是 <span class="tex-math">F_\sigma</span>-型集，<span class="tex-math">f(B)\subset f(A)</span>. 由 i) 知：<span class="tex-math">m\big(f(A-B)\big)=0</span>. 又因为 <span class="tex-math">f(A-B)\supset f(A)-f(B)</span>，从而有 <span class="tex-math">m\big(f(A)-f(B)\big)=0</span>. 故 <span class="tex-math">f(A)</span> 可测.</p>
<p>iii) 不妨设 <span class="tex-math">E</span> 测度有限. <span class="tex-math">f</span> 为 <span class="tex-math">\mathbb{R}^1</span> 上的 Lipschitz 函数 <span class="tex-math">\Rightarrow f(x)</span> 为 <span class="tex-math">\mathbb{R}^1</span> 上的绝对连续函数 <span class="tex-math">\Rightarrow f'(x)</span> 在 <span class="tex-math">\mathbb{R}^1</span> 上几乎处处存在且 <span class="tex-math">\left|f'(x)\right|\le K</span>，<span class="tex-math">f'</span> 在 <span class="tex-math">E</span> 上是 <span class="tex-math">L</span>-可积，即 <span class="tex-math">\exists Z\subset\mathbb{R}^1</span>，<span class="tex-math">m(Z)=0</span>，<span class="tex-math">f'(x)</span> 存在且 <span class="tex-math tex-display">\left|f'(x)\right|\le K,\quad\forall x\in E-Z.</span> 由 i) 知：<span class="tex-math">mf(Z)=0</span>. 于是 <span class="tex-math tex-display">\begin{aligned}
  m\big(f(E)\big)&amp;\le m\big(f(E-Z)\big)+m\big(f(Z)\big)=m\big(f(E-Z)\big)\le\int_{E-Z}\left|f'(x)\right|\,\mathrm{d}m\\
  &amp;\le\int_{E-Z}K\,\mathrm{d}m\le K\cdot m(E).
\end{aligned}</span> <strong>【注】</strong> 上式的第二个不等式的证明如下：</p>
<p>若 <span class="tex-math">f</span> 在 <span class="tex-math">\mathbb{R}^1</span> 上上绝对连续，<span class="tex-math">f</span> 在 <span class="tex-math">A</span> 上的存在积分，则 <span class="tex-math">mf(A)\le\displaystyle\int_A\left|f'\right|\,\mathrm{d}m</span>.</p>
<p><strong>【证明】</strong> (1) 对任何区间 <span class="tex-math">I</span>，<span class="tex-math">mf(I)\le\displaystyle\int_I\left|f'\right|\,\mathrm{d}m</span>. 令 <span class="tex-math tex-display">\max_{x\in\bar I}f(x)=f(b),\quad\min_{x\in\bar I}f(x)=f(a),\quad a,b\in\bar I.</span> 则 <span class="tex-math">mf(I)=f(b)-f(a)=\left|\displaystyle\int_{(a,b)}f'\,\mathrm{d}m\right|\le\displaystyle\int_{(a,b)}\left|f'\right|\,\mathrm{d}m\le\int_I\left|f'\right|\,\mathrm{d}m</span>.</p>
<p>(2) <span class="tex-math">f'</span> 可积 <span class="tex-math">\Rightarrow\forall\varepsilon&gt;0</span>，<span class="tex-math">\exists\delta&gt;0</span>，<span class="tex-math">\forall e\subset E</span>，若 <span class="tex-math">me&lt;\delta</span>，有 <span class="tex-math">\displaystyle\int_e\left|f'\right|\,\mathrm{d}m&lt;\varepsilon</span>. <span class="tex-math tex-display">A\ \text{可测}\Rightarrow\text{对上 }\delta&gt;0,\ \exists\ \text{开集 }G\supset A,\ m(G-A)&lt;\delta,</span> 于是 <span class="tex-math">\displaystyle\int_{G-A}\left|f'\right|\,\mathrm{d}m&lt;\varepsilon</span>. 令 <span class="tex-math">G=\bigcup\limits_{k\ge1}(\alpha_k,\beta_k)</span>，则 <span class="tex-math tex-display">\begin{aligned}
  m\big(f(A)\big)&amp;\le m\big(f(G)\big)\le\sum_{k\ge1}m\big(f\big((\alpha_k,\beta_k)\big)\big)\\
  &amp;\le\sum_{k\ge1}\int_{(\alpha_k,\beta_k)}\left|f'\right|\,\mathrm{d}m=\int_G\left|f'\right|\,\mathrm{d}m=\int_G\left|f'\right|\,\mathrm{d}m-\varepsilon+\varepsilon\\
  &amp;\le\int_G\left|f'\right|\,\mathrm{d}m-\int_{G-A}\left|f'\right|\,\mathrm{d}m+\varepsilon=\int_A\left|f'\right|\,\mathrm{d}m+\varepsilon.
\end{aligned}</span> 由 <span class="tex-math">\varepsilon</span> 的任意性得 <span class="tex-math">mf(A)\le\displaystyle\int_A\left|f'\right|\,\mathrm{d}m</span>.</p>
</div>

## 八、（本题 10 分，微分几何）

<div class="exam-body" v-pre>
<p>设三维空间的曲面 <span class="tex-math">S</span> 满足：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">P_0=(0,0,-1)\in S</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对任意 <span class="tex-math">P\in S</span>，<span class="tex-math">\left|\overrightarrow{OP}\right|\le 1</span>，其中 <span class="tex-math">O</span> 是原点.</p>
</dd>
</dl>
<p>证明：曲面 <span class="tex-math">S</span> 在 <span class="tex-math">P_0</span> 的 Gauss 曲率 <span class="tex-math">K(P_0)\ge 1</span>.</p>
<p><strong>【解答】</strong> 在 <span class="tex-math">P_0</span> 附近取曲率线坐标 <span class="tex-math">(u,v)</span>，曲面的参数方程设为 <span class="tex-math">\mathbf{r}(u,v)</span>. 不妨设 <span class="tex-math">\mathbf{r}(0,0)=P_0</span>. 用 <span class="tex-math">E,F,G,L,M,N</span> 分别表示曲面 <span class="tex-math">\mathbf{r}(u,v)</span> 的第一基本型、第二基本型系数，则 <span class="tex-math">F=M=0</span>.</p>
<p>令 <span class="tex-math">f(u,v)=\langle\mathbf{r}(u,v),\mathbf{r}(u,v)\rangle</span>，则 <span class="tex-math">f(u,v)</span> 在 <span class="tex-math">(0,0)</span> 点取极大值 1. 于是 <span class="tex-math tex-display">\begin{aligned}
  f_u(0,0)&amp;=2\langle\mathbf{r}_u(0,0),\mathbf{r}(0,0)\rangle=0,\\
  f_v(0,0)&amp;=2\langle\mathbf{r}_v(0,0),\mathbf{r}(0,0)\rangle=0.
\end{aligned}</span> 从而曲面 <span class="tex-math">S</span> 在 <span class="tex-math">P_0</span> 的法向 <span class="tex-math">\vec n(0,0)=\mathbf{r}(0,0)</span>. 又由于 <span class="tex-math tex-display">\begin{aligned}
  &amp;f_{uu}(0,0)=2\big(E(0,0)+L(0,0)\big),\quad f_{uv}(0,0)=0,\\
  &amp;f_{vv}(0,0)=2\big(G(0,0)+N(0,0)\big).
\end{aligned}</span> 根据 <span class="tex-math">f(u,v)</span> 在 <span class="tex-math">(0,0)</span> 点取极大值，<span class="tex-math">f_{uu}(0,0)\le0</span>，<span class="tex-math">f_{vv}(0,0)\le0</span>. 于是 <span class="tex-math tex-display">0&lt;E(0,0)\le -L(0,0),\quad 0&lt;G(0,0)\le -N(0,0),</span> 从而 <span class="tex-math">S</span> 在 <span class="tex-math">P_0</span> 的 Gauss 曲率 <span class="tex-math tex-display">K(P_0)=\frac{L(0,0)N(0,0)}{E(0,0)G(0,0)}\ge 1.</span></p>
</div>

## 九、（本题 10 分，数值分析）

<div class="exam-body" v-pre>
<p>考虑求解线性方程组 <span class="tex-math">Ax=b</span> 的如下迭代格式 <span class="tex-math tex-display">(\alpha D-C)x^{(k+1)}=\big((\alpha-1)D+C^T\big)x^{(k)}+b,</span> 其中 <span class="tex-math">D</span> 为实对称正定方阵，<span class="tex-math">C</span> 是满足 <span class="tex-math">C+C^T=D-A</span> 的实方阵，<span class="tex-math">\alpha</span> 为实数. 若 <span class="tex-math">A</span> 是实对称正定方阵，且 <span class="tex-math">\alpha D-C</span> 可逆，<span class="tex-math">\alpha&gt;\dfrac{1}{2}</span>. 证明：上述迭代格式对任何初始向量 <span class="tex-math">x^{(0)}</span> 收敛.</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">G=(\alpha D-C)^{-1}\big((\alpha-1)D+C^T\big)</span>，<span class="tex-math">\lambda</span> 为 <span class="tex-math">G</span> 的特征值，<span class="tex-math">x</span> 是对应的特征向量，<span class="tex-math">y=(I-G)x</span>，则 <span class="tex-math tex-display">\begin{aligned}
  (\alpha D-C)y&amp;=(\alpha D-C)x-\big((\alpha-1)D+C^T\big)x=\left(D-C-C^T\right)x=Ax,\\
  \left(\alpha D-D+C^T\right)y&amp;=(\alpha D-C-A)y=(\alpha D-C-A)x-(\alpha D-C-A)Gx\\
  &amp;=(\alpha D-C-A)x-\big((\alpha-1)D+C^T\big)x+AGx=AGx=\lambda Ax.
\end{aligned}</span> 以上两个方程两边分别与 <span class="tex-math">y</span> 作内积，得 <span class="tex-math tex-display">\begin{gathered}
  \alpha\langle Dy,y\rangle-\langle Cy,y\rangle=\langle Ax,y\rangle.\\
  \alpha\langle y,Dy\rangle-\langle y,Dy\rangle+\left\langle y,C^Ty\right\rangle=\langle y,\lambda Ax\rangle.
\end{gathered}</span> 以上两式相加得 <span class="tex-math tex-display">\begin{aligned}
  (2\alpha-1)\langle Dy,y\rangle&amp;=\langle Ax,y\rangle+\langle y,\lambda Ax\rangle\\
  &amp;=\left(1-\bar\lambda\right)\langle Ax,x\rangle+\bar\lambda(1-\lambda)\langle x,Ax\rangle=\left(1-|\lambda|^2\right)\langle Ax,x\rangle.
\end{aligned}</span> 由于 <span class="tex-math">\alpha&gt;\dfrac{1}{2}</span>，<span class="tex-math">\langle Dy,y\rangle\ge0</span>，<span class="tex-math">\langle Ax,x\rangle&gt;0</span>，则必有 <span class="tex-math">|\lambda|\le1</span>，若 <span class="tex-math">|\lambda|=1</span>，则 <span class="tex-math">y=0</span>，从而 <span class="tex-math tex-display">Ax=(\alpha D-C)y=0,</span> 进而 <span class="tex-math">x=0</span>，矛盾. 因此 <span class="tex-math">|\lambda|&lt;1</span>，即 <span class="tex-math">\rho(G)&lt;1</span>. 故迭代收敛.</p>
</div>

## 十、（本题 10 分，抽象代数）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">R</span> 为 <span class="tex-math">[0,1]</span> 上的连续函数环，其加法为普通的函数加法，乘法为普通的函数乘法. <span class="tex-math">I</span> 为 <span class="tex-math">R</span> 的一个极大左理想. 证明：<span class="tex-math">\forall f,g\in I</span>，<span class="tex-math">f</span> 与 <span class="tex-math">g</span> 在 <span class="tex-math">[0,1]</span> 上必有公共的零点.</p>
<p><strong>【解答】</strong> 若 <span class="tex-math">f,g</span> 在 <span class="tex-math">[0,1]</span> 上无公共零点，则连续函数 <span class="tex-math">|f|^2+|g|^2</span> 在 <span class="tex-math">[0,1]</span> 上恒大于 0，结果 <span class="tex-math tex-display">\frac{1}{|f|^2+|g|^2}\in R.</span> 注意到 <span class="tex-math">I</span> 为左理想，<span class="tex-math">f\in I</span>，<span class="tex-math">\bar f\in R</span>，从而 <span class="tex-math">|f|^2=\bar f f\in I</span>，同样 <span class="tex-math">|g|^2\in I</span>，故 <span class="tex-math">|f|^2+|g|^2\in I</span>，进而 <span class="tex-math">\dfrac{1}{|f|^2+|g|^2}\left(|f|^2+|g|^2\right)=1\in R</span>，矛盾与 <span class="tex-math">I</span> 为 <span class="tex-math">R</span> 的一个极大左理想.</p>
</div>

## 十一、（本题 10 分，概率统计）

<div class="exam-body" v-pre>
<p>设在国际市场上对我国某种出口商品每年的需求量 <span class="tex-math">X</span>（单位：吨）是随机变量，<span class="tex-math">X</span> 服从 <span class="tex-math">[100,200]</span> 上的均匀分布. 每出售这种商品一吨，可以为国家挣得外汇 3 万元；若销售不出而囤积于仓库，则每吨需要花费保养费用 1 万元. 求：应组织多少吨货源，才能使得国家的收益最大？</p>
<p><strong>【解答】</strong> 设需要组织 <span class="tex-math">t</span> 吨货源预备出口，则国家收益 <span class="tex-math">Y</span>（单位：万元）是随机变量 <span class="tex-math">X</span> 的函数 <span class="tex-math">Y=g(X)</span>，表达式为 <span class="tex-math tex-display">g(X)=\begin{cases}3t, &amp; X\ge t,\\ 3X-(t-X), &amp; X&lt;t.\end{cases}</span> 显然，<span class="tex-math">100\le t\le 200</span>，由已知条件，知 <span class="tex-math">X</span> 的概率密度函数为 <span class="tex-math tex-display">f(x)=\begin{cases}\dfrac{1}{100}, &amp; x\in[100,200],\\[1ex] 0, &amp; x\notin[100,200].\end{cases}</span> 由于 <span class="tex-math">Y</span> 是随机变量，因此，题中所指的国家收益最大可理解为均值最大，因而问题转化为求 <span class="tex-math">Y</span> 的均值，即求 <span class="tex-math">E\big[g(X)\big]</span> 的均值. 简单计算可得 <span class="tex-math tex-display">\begin{aligned}
  E\big[g(X)\big]&amp;=\int_{-\infty}^{+\infty}g(x)f(x)\,\mathrm{d}x=\frac{1}{100}\int_{100}^{200}g(x)\,\mathrm{d}x\\
  &amp;=\frac{1}{100}\int_{100}^{t}\big[3x-(t-x)\big]\,\mathrm{d}x+\frac{1}{100}\int_t^{200}3t\,\mathrm{d}x=\frac{1}{50}\left[-t^2+350t-10000\right].
\end{aligned}</span> 记 <span class="tex-math">h(t)=-t^2+350t-10000</span>. 令 <span class="tex-math">h'(t)=0</span>，得 <span class="tex-math">t=175</span>. 而 <span class="tex-math">h''(t)=-2&lt;0</span>.</p>
<p>因此，当 <span class="tex-math">t=175</span> 时函数 <span class="tex-math">h(t)</span> 达到最大值，亦即 <span class="tex-math">E\big[g(X)\big]</span> 达到最大，故应组织 175 吨这种商品，能使国家获得收益均值最大.</p>
</div>
