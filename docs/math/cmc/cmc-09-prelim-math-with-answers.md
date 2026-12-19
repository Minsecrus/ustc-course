---
title: "第 9 届全国大学生数学竞赛初赛（数学类）试卷及参考解答"
---

# 第 9 届全国大学生数学竞赛初赛（数学类）试卷及参考解答

<div class="exam-links">

[试题](/math/cmc/cmc-09-prelim-math) / [答案](/math/cmc/cmc-09-prelim-math-answers) / **试题+答案** · [下载 PDF（103 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-09-prelim-math-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-09-prelim-math/cmc-09-prelim-math.tex)

</div>

## 一、（本题 15 分）

<div class="exam-body" v-pre>
<p>在空间直角坐标系中，设单叶双曲面 <span class="tex-math">\Gamma</span> 的方程为 <span class="tex-math">x^2+y^2-z^2=1</span>. 设 <span class="tex-math">P</span> 为空间中的平面，它交 <span class="tex-math">\Gamma</span> 于一抛物线 <span class="tex-math">C</span>. 求该平面 <span class="tex-math">P</span> 的法线与 <span class="tex-math">z-</span>轴的夹角.</p>
<p><strong>【解答】</strong> <strong>【参考解答】</strong>：设平面 <span class="tex-math">P</span> 上的抛物线 <span class="tex-math">C</span> 的顶点为 <span class="tex-math">X_0=(x_0,y_0,z_0)</span>. 取平面 <span class="tex-math">P</span> 上 <span class="tex-math">X_0</span> 处相互正交的两单位向量 <span class="tex-math">\alpha=(\alpha_1,\alpha_2,\alpha_3)</span> 和 <span class="tex-math">\beta=(\beta_1,\beta_2,\beta_3)</span>，使得 <span class="tex-math">\beta</span> 是抛物线 <span class="tex-math">C</span> 在平面 <span class="tex-math">P</span> 上的对称轴方向，则抛物线的参数方程为 <span class="tex-math tex-display">X(t)=X_0+t\alpha+\lambda t^2\beta,\quad t\in\mathbf{R}</span> <span class="tex-math">\lambda</span> 为不等于 0 的常数.</p>
<p>记 <span class="tex-math">X(t)=(x(t),\ y(t),\ z(t))</span>，则 <span class="tex-math tex-display">x(t)=x_0+\alpha_1t+\lambda\beta_1t^2,\quad y(t)=y_0+\alpha_2t+\lambda\beta_2t^2,\quad z(t)=z_0+\alpha_3t+\lambda\beta_3t^2</span> 因为 <span class="tex-math">X(t)</span> 落在单叶双曲面 <span class="tex-math">\Gamma</span> 上，代入方程 <span class="tex-math">x^2+y^2-z^2=1</span>，得到对任意 <span class="tex-math">t</span> 要满足的方程 <span class="tex-math tex-display">\lambda^2\left(\beta_1^2+\beta_2^2-\beta_3^2\right)t^4+2\lambda\left(\alpha_1\beta_1+\alpha_2\beta_2-\alpha_3\beta_3\right)t^3+A_1t^2+A_2t+A_3=0</span> 其中 <span class="tex-math">A_1,A_2,A_3</span> 是与 <span class="tex-math">X_0,\alpha,\beta</span> 相关的常数. 于是得到 <span class="tex-math tex-display">\beta_1^2+\beta_2^2-\beta_3^2=0,\quad \alpha_1\beta_1+\alpha_2\beta_2-\alpha_3\beta_3=0</span> 因为 <span class="tex-math">\{\alpha,\beta\}</span> 是平面 <span class="tex-math">P</span> 上正交的两单位向量，则有 <span class="tex-math tex-display">\alpha_1^2+\alpha_2^2+\alpha_3^2=1,\quad \beta_1^2+\beta_2^2+\beta_3^2=1,\quad \alpha_1\beta_1+\alpha_2\beta_2+\alpha_3\beta_3=0</span> 于是得到 <span class="tex-math tex-display">\beta_1^2+\beta_2^2=\beta_3^2=\frac12,\quad \alpha_1\beta_1+\alpha_2\beta_2=0,\quad \alpha_3=0,\quad \alpha_1^2+\alpha_2^2=1</span> <span class="tex-math tex-display">\alpha=(\alpha_1,\alpha_2,0),\quad \beta=\left(-\frac{\varepsilon}{\sqrt2}\alpha_2,\frac{\varepsilon}{\sqrt2}\alpha_1,\beta_3\right),\quad \varepsilon=\pm1</span> 于是得到平面 <span class="tex-math">P</span> 的法向量为 <span class="tex-math">n=\alpha\times\beta=\left(A,B,\dfrac{\varepsilon}{\sqrt2}\right)</span>，它与 <span class="tex-math">z-</span>轴方向 <span class="tex-math">e=(0,0,1)</span> 的夹角 <span class="tex-math">\theta</span> 满足 <span class="tex-math">\cos\theta=n\cdot e=\pm\dfrac1{\sqrt2}</span>，所以夹角为 <span class="tex-math">\dfrac\pi4</span> 或 <span class="tex-math">\dfrac{3\pi}4</span>.</p>
</div>

## 二、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\{a_n\}</span> 是递增数列，<span class="tex-math">a_1&gt;1</span>. 求证：级数 <span class="tex-math">\displaystyle\sum_{n=1}^\infty\frac{a_{n+1}-a_n}{a_n\ln a_{n+1}}</span> 收敛的充分必要条件是 <span class="tex-math">\{a_n\}</span> 有界. 又问级数通项分母中的 <span class="tex-math">a_n</span> 是否可以换成 <span class="tex-math">a_{n+1}</span>？</p>
<p><strong>【解答】</strong> <strong>【参考证明】</strong>：充分性：若 <span class="tex-math">\{a_n\}</span> 有界，则可设 <span class="tex-math">a_n\le M</span>. <span class="tex-math tex-display">\sum_{n=1}^m\frac{a_{n+1}-a_n}{a_n\ln a_{n+1}}\le\sum_{n=1}^m\frac{a_{n+1}-a_n}{a_1\ln a_1}=\frac{a_{m+1}-a_1}{a_1\ln a_1}\le\frac{M}{a_1\ln a_1}</span> 由此可知 <span class="tex-math">\displaystyle\sum_{n=1}^\infty\frac{a_{n+1}-a_n}{a_n\ln a_{n+1}}</span> 收敛.</p>
<p>必要性：设 <span class="tex-math">\displaystyle\sum_{n=1}^\infty\frac{a_{n+1}-a_n}{a_n\ln a_{n+1}}</span> 收敛. 由于 <span class="tex-math tex-display">\ln(a_{n+1})-\ln(a_n)=\ln\left(1+\frac{a_{n+1}-a_n}{a_n}\right)\le\frac{a_{n+1}-a_n}{a_n}</span> 所以 <span class="tex-math">\dfrac{b_{n+1}-b_n}{b_{n+1}}\le\dfrac{a_{n+1}-a_n}{a_n\ln a_{n+1}}</span>，其中 <span class="tex-math">b_n=\ln a_n</span>. 因此，级数 <span class="tex-math">\displaystyle\sum_{n=0}^\infty\frac{b_{n+1}-b_n}{b_{n+1}}</span> 收敛.</p>
<p>由 Cauchy 收敛准则，存在自然数 <span class="tex-math">m</span>，使得对一切自然数 <span class="tex-math">p</span>，有 <span class="tex-math tex-display">\frac12&gt;\sum_{n=m}^{m+p}\frac{b_{n+1}-b_n}{b_{n+1}}\ge\sum_{n=m}^{m+p}\frac{b_{n+1}-b_n}{b_{m+p+1}}=\frac{b_{m+p+1}-b_m}{b_{m+p+1}}=1-\frac{b_m}{b_{m+p+1}}</span> 由此可知 <span class="tex-math">\{b_n\}</span> 有界，因为 <span class="tex-math">p</span> 是任意的，因而 <span class="tex-math">\{a_n\}</span> 有界.</p>
<p>题中级数的分母 <span class="tex-math">a_n</span> 不能换成 <span class="tex-math">a_{n+1}</span>. 例如：<span class="tex-math">a_n=e^{n^2}</span> 无界，但 <span class="tex-math">\displaystyle\sum_{n=1}^\infty\frac{a_{n+1}-a_n}{a_{n+1}\ln a_{n+1}}</span> 收敛.</p>
</div>

## 三、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\Gamma=\{W_1,W_2,\dots,W_r\}</span> 为 <span class="tex-math">r</span> 个各不相同的可逆的 <span class="tex-math">n</span> 阶复方阵构成的集合. 若该集合关于矩阵乘法封闭（即 <span class="tex-math">\forall M,N\in\Gamma</span>，有 <span class="tex-math">MN\in\Gamma</span>）. 证明：<span class="tex-math">\sum_{i=1}^rW_i=0</span> 当且仅当 <span class="tex-math">\sum_{i=1}^r\operatorname{tr}(W_i)=0</span>，其中 <span class="tex-math">\operatorname{tr}(W_i)</span> 表示 <span class="tex-math">W_i</span> 的迹.</p>
<p><strong>【解答】</strong> <strong>【参考证明】</strong>：必要性：由迹的性质直接得.</p>
<p>充分性：首先，对于可逆矩阵 <span class="tex-math">W\in\Gamma</span>，有 <span class="tex-math">WW_1,\dots,WW_r</span> 各不相同. 故有 <span class="tex-math tex-display">W\Gamma\equiv\{WW_1,WW_2,\dots,WW_r\}=\{W_1,W_2,\dots,W_r\}</span> 即 <span class="tex-math">W\Gamma=\Gamma,\ \forall W\in\Gamma</span>.</p>
<p>记 <span class="tex-math">S=\sum_{i=1}^rW_i</span>，则 <span class="tex-math">WS=S,\ \forall W\in\Gamma</span>. 进而 <span class="tex-math">S^2=rS</span>，即 <span class="tex-math">S^2-rS=0</span>. 若 <span class="tex-math">\lambda</span> 为 <span class="tex-math">S</span> 的特征值，则 <span class="tex-math">\lambda^2-r\lambda=0</span>，即 <span class="tex-math">\lambda=0</span> 或 <span class="tex-math">r</span>.</p>
<p>结合条件 <span class="tex-math">\sum_{i=1}^r\operatorname{tr}(W_i)=0</span> 知，<span class="tex-math">S</span> 的特征值只能为 0. 因此有 <span class="tex-math">S-rI</span> 可逆（例如取 <span class="tex-math">S</span> 的约当分解就可以直接看出）.</p>
<p>再次注意到 <span class="tex-math">S(S-rI)=S^2-rS=0</span>，此时右乘 <span class="tex-math">(S-rI)^{-1}</span>，即得 <span class="tex-math">S=0</span>. 证毕.</p>
</div>

## 四、（本题 20 分）

<div class="exam-body" v-pre>
<p>给定非零实数 <span class="tex-math">a</span> 及实 <span class="tex-math">n</span> 阶反对称矩阵 <span class="tex-math">A</span>（即 <span class="tex-math">A</span> 的转置 <span class="tex-math">A^T</span> 等于 <span class="tex-math">-A</span>）. 记矩阵有序对集合 <span class="tex-math">T</span> 为：<span class="tex-math">T=\left\{(X,Y)\mid X\in\mathbb{R}^{n\times n},Y\in\mathbb{R}^{n\times n},XY=aI+A\right\}</span>，其中 <span class="tex-math">I</span> 为 <span class="tex-math">n</span> 阶单位阵，<span class="tex-math">\mathbb{R}^{n\times n}</span> 为所有实 <span class="tex-math">n</span> 阶方阵构成的集合. 证明：任取 <span class="tex-math">T</span> 中的两元：<span class="tex-math">(X,Y)</span> 和 <span class="tex-math">(M,N)</span>，必有 <span class="tex-math">XN+Y^TM^T\neq0</span>.</p>
<p><strong>【解答】</strong> <strong>【参考证明】</strong>：反证：若 <span class="tex-math">XN+Y^TM^T=0</span>，则 <span class="tex-math">N^TX^T+MY=0</span>.</p>
<p>另外，由 <span class="tex-math">(X,Y)\in T</span> 得 <span class="tex-math">XY+(XY)^T=2aI</span>，即 <span class="tex-math">XY+Y^TX^T=2aI</span>.</p>
<p>类似有 <span class="tex-math">MN+N^TM^T=2aI</span>. 因此 <span class="tex-math tex-display">\begin{pmatrix}X&amp;Y^T\\M&amp;N^T\end{pmatrix}\begin{pmatrix}Y&amp;N\\X^T&amp;M^T\end{pmatrix}=2a\begin{pmatrix}I&amp;0\\0&amp;I\end{pmatrix}</span> 进而 <span class="tex-math">\dfrac1{2a}\begin{pmatrix}Y&amp;N\\X^T&amp;M^T\end{pmatrix}\begin{pmatrix}X&amp;Y^T\\M&amp;N^T\end{pmatrix}=\begin{pmatrix}I&amp;0\\0&amp;I\end{pmatrix}</span>，得 <span class="tex-math">YY^T+NN^T=0</span>，所以 <span class="tex-math">Y=0,N=0</span>.</p>
<p>导致 <span class="tex-math">XY=0</span>，与 <span class="tex-math">XY=aI+A\neq0</span> 矛盾. 证毕.</p>
</div>

## 五、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)=\arctan x</span>，<span class="tex-math">A</span> 为常数. 若 <span class="tex-math">B=\displaystyle\lim_{n\to\infty}\left(\sum_{k=1}^nf\left(\frac kn\right)-An\right)</span> 存在，求 <span class="tex-math">A,B</span>.</p>
<p><strong>【解答】</strong> <strong>【参考解答】</strong>：<strong>【思路一】</strong>由定积分的定义，有 <span class="tex-math tex-display">\begin{align*}
A&amp;=\lim_{n\to\infty}\frac1n\sum_{k=1}^nf\left(\frac kn\right)=\int_0^1f(x)\,\mathrm{d}x\\
&amp;=x\arctan x\Big|_0^1-\int_0^1\frac{x}{1+x^2}\,\mathrm{d}x=\frac\pi4-\frac{\ln2}2
\end{align*}</span> 对于 <span class="tex-math">x\in\left(\dfrac{k-1}n,\dfrac kn\right)</span>，<span class="tex-math">(1\le k\le n)</span>，由中值定理，存在 <span class="tex-math">\xi_{n,k}\in\left(\dfrac{k-1}n,\dfrac kn\right)</span> 使得 <span class="tex-math tex-display">f(x)=f\left(\frac kn\right)+f'\left(\frac kn\right)\left(x-\frac kn\right)+\frac{f''(\xi_{n,k})}2\left(x-\frac kn\right)^2</span> 于是 <span class="tex-math tex-display">\begin{align*}
&amp;\left|\sum_{k=1}^nf\left(\frac kn\right)-nA+\sum_{k=1}^nn\int_{\frac{k-1}n}^{\frac kn}f'\left(\frac kn\right)\left(x-\frac kn\right)\,\mathrm{d}x\right|\\
={}&amp;\left|\sum_{k=1}^nn\int_{\frac{k-1}n}^{\frac kn}\left[f\left(\frac kn\right)+f\left(\frac kn\right)\left(x-\frac kn\right)-f(x)\right]\,\mathrm{d}x\right|\\
\leqslant{}&amp;M\sum_{k=1}^nn\int_{\frac{k-1}n}^{\frac kn}\left(x-\frac kn\right)^2\,\mathrm{d}x=\frac M{3n}
\end{align*}</span> <span class="exam-errata">（勘误：第二行被积函数中第二项 <span class="tex-math">f\!\left(\frac{k}{n}\right)</span> 应为 <span class="tex-math">f'\!\left(\frac{k}{n}\right)</span>）</span> 其中 <span class="tex-math">M=\dfrac12\max_{x\in[0,1]}|f''(x)|</span>. 因此， <span class="tex-math tex-display">\begin{align*}
\lim_{n\to\infty}\left(\sum_{k=1}^nf\left(\frac kn\right)-An\right)&amp;=-\lim_{n\to\infty}\sum_{k=1}^nn\int_{\frac{k-1}n}^{\frac kn}f'\left(\frac kn\right)\left(x-\frac kn\right)\,\mathrm{d}x\\
&amp;=\lim_{n\to\infty}\frac1{2n}\sum_{k=1}^nf'\left(\frac kn\right)=\frac12\int_0^1f'(x)\,\mathrm{d}x=\frac\pi8
\end{align*}</span></p>
<p><strong>【思路二】</strong>：由定积分的定义，有 <span class="tex-math tex-display">\begin{align*}
A&amp;=\lim_{n\to\infty}\frac1n\sum_{k=1}^nf\left(\frac kn\right)=\int_0^1f(x)\,\mathrm{d}x\\
&amp;=x\arctan x\Big|_0^1-\int_0^1\frac{x}{1+x^2}\,\mathrm{d}x=\frac\pi4-\frac{\ln2}2
\end{align*}</span> 对于 <span class="tex-math">x\in\left(\dfrac{k-1}n,\dfrac kn\right)</span>，<span class="tex-math">(1\le k\le n)</span>，由中值定理，存在 <span class="tex-math">\xi_{n,k}\in\left(\dfrac{k-1}n,\dfrac kn\right)</span> 使得 <span class="tex-math tex-display">f\left(\frac kn\right)=f(x)+f'(x)\left(\frac kn-x\right)+\frac{f''(\xi_{n,k})}2\left(\frac kn-x\right)^2</span> 于是 <span class="tex-math tex-display">\begin{align*}
&amp;\left|\sum_{k=1}^nf\left(\frac kn\right)-nA-\sum_{k=1}^nn\int_{\frac{k-1}n}^{\frac kn}f'(x)\left(\frac kn-x\right)\,\mathrm{d}x\right|\\
={}&amp;\left|\sum_{k=1}^nn\int_{\frac{k-1}n}^{\frac kn}\left[f\left(\frac kn\right)-f(x)-f'(x)\left(\frac kn-x\right)\right]\,\mathrm{d}x\right|\\
\le{}&amp;M\sum_{k=1}^nn\int_{\frac{k-1}n}^{\frac kn}\left(\frac kn-x\right)^2\,\mathrm{d}x=\frac M{3n}
\end{align*}</span> 其中 <span class="tex-math">M=\dfrac12\max_{x\in[0,1]}|f''(x)|</span>. 因此， <span class="tex-math tex-display">\begin{align*}
\lim_{n\to\infty}\left(\sum_{k=1}^nf\left(\frac kn\right)-An\right)&amp;=\lim_{n\to\infty}\sum_{k=1}^nn\int_{\frac{k-1}n}^{\frac kn}f'(x)\left(\frac kn-x\right)\,\mathrm{d}x\\
&amp;=\lim_{n\to\infty}\sum_{k=1}^nnf'(\eta_{n,k})\int_{\frac{k-1}n}^{\frac kn}\left(\frac kn-x\right)\,\mathrm{d}x\\
&amp;=\lim_{n\to\infty}\frac1{2n}\sum_{k=1}^nf'(\eta_{n,k})=\frac12\int_0^1f'(x)\,\mathrm{d}x=\frac\pi8
\end{align*}</span> 其中 <span class="tex-math">\eta_{n,k}\in\left(\dfrac{k-1}n,\dfrac kn\right)</span>.</p>
<p><strong>【思路三】</strong>由定积分的定义，有 <span class="tex-math tex-display">\begin{align*}
A&amp;=\lim_{n\to\infty}\frac1n\sum_{k=1}^nf\left(\frac kn\right)=\int_0^1f(x)\,\mathrm{d}x\\
&amp;=x\arctan x\Big|_0^1-\int_0^1\frac{x}{1+x^2}\,\mathrm{d}x=\frac\pi4-\frac{\ln2}2
\end{align*}</span> 对于 <span class="tex-math">x\in\left(\dfrac{k-1/2}n,\dfrac{k+1/2}n\right)</span>，<span class="tex-math">(1\le k\le n)</span>，由中值定理，存在 <span class="tex-math tex-display">\xi_{n,k}\in\left(\frac{k-1/2}n,\frac{k+1/2}n\right)</span> 使得 <span class="tex-math">f(x)=f\left(\dfrac kn\right)+f'\left(\dfrac kn\right)\left(x-\dfrac kn\right)+\dfrac{f''(\xi_{n,k})}2\left(x-\dfrac kn\right)^2</span>. 于是 <span class="tex-math tex-display">\begin{align*}
&amp;\left|\sum_{k=1}^nf\left(\frac kn\right)-nA-n\int_1^{1+\frac1{2n}}f(x)\,\mathrm{d}x+n\int_0^{\frac1{2m}}f(x)\,\mathrm{d}x\right|\\
={}&amp;\left|\sum_{k=1}^nn\int_{\frac{k-\frac12}n}^{\frac{k+\frac12}n}\left[f\left(\frac kn\right)-f(x)+f'\left(\frac kn\right)\left(\frac kn-x\right)\right]\,\mathrm{d}x\right|\\
\le{}&amp;M\sum_{k=1}^nn\int_{\frac{k-1}n}^{\frac kn}\left(\frac kn-x\right)^2\,\mathrm{d}x=\frac M{3n}
\end{align*}</span> <span class="exam-errata">（勘误：第一行末尾积分上限 <span class="tex-math">\frac{1}{2m}</span> 应为 <span class="tex-math">\frac{1}{2n}</span>）</span> 其中 <span class="tex-math">M=\dfrac12\max_{x\in[0,1]}|f''(x)|</span>. 因此 <span class="tex-math tex-display">\begin{align*}
\lim_{n\to\infty}\left(\sum_{k=1}^nf\left(\frac kn\right)-An\right)&amp;=\lim_{n\to\infty}n\int_1^{1+\frac1{2n}}f(x)\,\mathrm{d}x-\lim_{n\to\infty}n\int_0^{\frac1{2n}}f(x)\,\mathrm{d}x\\
&amp;=\frac{f(1)}2-\frac{f(0)}2=\frac\pi8.
\end{align*}</span></p>
</div>

## 六、（本题 20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)=1-x^2+x^3\ (x\in[0,1])</span>，计算以下极限并说明理由： <span class="tex-math tex-display">\lim_{n\to\infty}\frac{\displaystyle\int_0^1f^n(x)\ln(x+2)\,\mathrm{d}x}{\displaystyle\int_0^1f^n(x)\,\mathrm{d}x}.</span></p>
<p><strong>【解答】</strong> <strong>【参考解答】</strong>：容易知道 <span class="tex-math">f(x)</span> 连续，注意到 <span class="tex-math">f(x)=1-x^2(1-x)</span>，于是有 <span class="tex-math tex-display">0&lt;f(x)&lt;1=f(0)=f(1),\quad\forall x\in(0,1)</span> 任取 <span class="tex-math">\delta\in\left(0,\dfrac12\right)</span>，有 <span class="tex-math">\eta=\eta_\delta\in(0,\delta)</span> 使得 <span class="tex-math tex-display">m_\eta\equiv\min_{x\in[0,\eta]}f(x)&gt;M_\delta\equiv\max_{x\in[\delta,1-\delta]}f(x)</span> 于是当 <span class="tex-math">n\ge\dfrac1{\delta^2}</span> 时， <span class="tex-math tex-display">\begin{align*}
0\le\frac{\int_\delta^1f^n(x)\,\mathrm{d}x}{\int_0^\delta f^n(x)\,\mathrm{d}x}
&amp;=\frac{\int_{1-\delta}^1f^n(x)\,\mathrm{d}x}{\int_0^\delta f^n(x)\,\mathrm{d}x}+\frac{\int_\delta^{1-\delta}f^n(x)\,\mathrm{d}x}{\int_0^\delta f^n(x)\,\mathrm{d}x}\\
&amp;=\frac{\int_0^\delta\left(1-x(1-x)^2\right)^n\,\mathrm{d}x}{\int_0^\delta\left(1-x^2(1-x)\right)^n\,\mathrm{d}x}+\frac{\int_\delta^{1-\delta}f^n(x)\,\mathrm{d}x}{\int_0^\delta f^n(x)\,\mathrm{d}x}\\
&amp;\le\frac{\int_0^\delta\left(1-\frac x4\right)^n\,\mathrm{d}x}{\int_0^\delta\left(1-x^2\right)^n\,\mathrm{d}x}+\frac{\int_\delta^{1-\delta}f^n(x)\,\mathrm{d}x}{\int_0^\eta f^n(x)\,\mathrm{d}x}\\
&amp;\le\frac{\int_0^\delta\left(1-\frac x4\right)^n\,\mathrm{d}x}{\int_0^{\frac1{\sqrt n}}\left(1-\frac x{\sqrt n}\right)^n\,\mathrm{d}x}+\frac{(1-2\delta)M_\delta^n}{\eta m_\eta^n}\\
&amp;=\frac{\dfrac4{n+1}\left(1-\left(1-\dfrac\delta4\right)^{n+1}\right)}{\dfrac{\sqrt n}{n+1}\left(1-\left(1-\dfrac1n\right)^{n+1}\right)}+\frac{(1-\delta)}{\eta}\left(\frac{M_\delta}{m_\eta^n}\right)^n
\end{align*}</span> <span class="exam-errata">（勘误：末行第二项应为 <span class="tex-math">\frac{1-2\delta}{\eta}\left(\frac{M_\delta}{m_\eta}\right)^n</span>）</span> 从而 <span class="tex-math">\displaystyle\lim_{n\to\infty}\frac{\int_\delta^1f^n(x)\,\mathrm{d}x}{\int_0^\delta f^n(x)\,\mathrm{d}x}=0</span>.</p>
<p>对于 <span class="tex-math">\varepsilon\in\left(0,\ln\dfrac54\right)</span>，取 <span class="tex-math">\delta=2\left(e^\varepsilon-1\right)</span>，则 <span class="tex-math">\delta\in\left(0,\dfrac12\right)</span>，<span class="tex-math">\ln\dfrac{2+\delta}2=\varepsilon</span>.</p>
<p>另一方面，由前述结论，存在 <span class="tex-math">N\ge1</span> 使得当 <span class="tex-math">n\ge N</span> 时，有 <span class="tex-math">\dfrac{\int_\delta^1f^n(x)\,\mathrm{d}x}{\int_0^\delta f^n(x)\,\mathrm{d}x}\le\varepsilon</span>.</p>
<p>从而又有 <span class="tex-math tex-display">\begin{align*}
\left|\frac{\int_0^1f^n(x)\ln(x+2)\,\mathrm{d}x}{\int_0^1f^n(x)\,\mathrm{d}x}-\ln2\right|
&amp;=\frac{\int_0^1f^n(x)\ln\frac{x+2}2\,\mathrm{d}x}{\int_0^1f^n(x)\,\mathrm{d}x}\\
&amp;\le\frac{\int_0^\delta f^n(x)\ln\frac{x+2}2\,\mathrm{d}x}{\int_0^\delta f^n(x)\,\mathrm{d}x}+\frac{\int_\delta^1f^n(x)\ln\frac{x+2}2\,\mathrm{d}x}{\int_0^\delta f^n(x)\,\mathrm{d}x}\\
&amp;\le\ln\frac{\delta+2}2+\frac{\ln2\int_\delta^1f^n(x)\,\mathrm{d}x}{\int_0^\delta f^n(x)\,\mathrm{d}x}\le\varepsilon(1+\ln2)
\end{align*}</span> 因此 <span class="tex-math">\displaystyle\lim_{n\to\infty}\frac{\int_0^1f^n(x)\ln(x+2)\,\mathrm{d}x}{\int_0^1f^n(x)\,\mathrm{d}x}=\ln2</span>.</p>
</div>
