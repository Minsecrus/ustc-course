---
title: "第 1 届全国大学生数学竞赛初赛（数学类）试卷及参考解答"
---

# 第 1 届全国大学生数学竞赛初赛（数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-01-prelim-math) / [答案](/math/cmc/cmc-01-prelim-math-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-01-prelim-math-with-answers.pdf) · [⬇️ 下载 PDF（90 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-01-prelim-math-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-01-prelim-math/cmc-01-prelim-math.tex) · [🗂️ 原合集（第 1 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 87-90 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 第一题（15 分）

<div class="exam-body" v-pre>
<p>求经过三平行直线 <span class="tex-math">L_1: x=y=z</span>，<span class="tex-math">L_2: x-1=y=z+1</span>，<span class="tex-math">L_3: x=y+1=z-1</span> 的圆柱面的方程.</p>
<p><strong>【解答】</strong> 先求圆柱面的轴 <span class="tex-math">L_0</span> 的方程. 由已知条件易知，圆柱面母线的方向是 <span class="tex-math">\vec{n}=(1,1,1)</span>，且圆柱面经过点 <span class="tex-math">O(0,0,0)</span>，过点 <span class="tex-math">O(0,0,0)</span> 且垂直于 <span class="tex-math">\vec{n}=(1,1,1)</span> 的平面 <span class="tex-math">\pi</span> 的方程为：<span class="tex-math">x+y+z=0</span>. <span class="tex-math">\pi</span> 与三已知直线的交点分别为 <span class="tex-math tex-display">O(0,0,0),\ P(1,0,-1),\ Q(0,-1,1).</span> 圆柱面的轴 <span class="tex-math">L_0</span> 是到这三点等距离的点的轨迹，即 <span class="tex-math tex-display">\begin{cases}
x^2+y^2+z^2=(x-1)^2+y^2+(z+1)^2,\\
x^2+y^2+z^2=x^2+(y+1)^2+(z-1)^2,
\end{cases}</span> 即 <span class="tex-math">\begin{cases} x-z=1,\\ y-z=-1.\end{cases}</span> 将 <span class="tex-math">L_0</span> 的方程改为标准方程 <span class="tex-math">x-1=y+1=z</span>. 圆柱面的半径即为平行直线 <span class="tex-math">x=y=z</span> 和 <span class="tex-math">x-1=y+1=z</span> 间的距离. <span class="tex-math">P_0(1,-1,0)</span> 为 <span class="tex-math">L_0</span> 上的点. 对圆柱面上任意一点 <span class="tex-math">S(x,y,z)</span>，有 <span class="tex-math tex-display">\frac{|\vec{n}\times\overrightarrow{P_0S}|}{|\vec{n}|}=\frac{|\vec{n}\times\overrightarrow{P_0O}|}{|\vec{n}|},</span> 即 <span class="tex-math tex-display">(-y+z-1)^2+(x-z-1)^2+(-x+y+2)^2=6,</span> 所以，所求圆柱面的方程为： <span class="tex-math tex-display">x^2+y^2+z^2-xy-xz-yz-3x+3y=0.</span></p>
</div>

## 第二题（20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">C^{n\times n}</span> 是 <span class="tex-math">n\times n</span> 复矩阵全体在通常的运算下所构成的复数域 <span class="tex-math">C</span> 上的线性空间， <span class="tex-math tex-display">F=\begin{pmatrix}
0 &amp; 0 &amp; \vdots &amp; 0 &amp; -a_n\\
1 &amp; 0 &amp; \vdots &amp; 0 &amp; -a_{n-1}\\
0 &amp; 1 &amp; \vdots &amp; 0 &amp; -a_{n-2}\\
\vdots &amp; \vdots &amp; \vdots &amp; \vdots &amp; \vdots\\
0 &amp; 0 &amp; \vdots &amp; 1 &amp; -a_1
\end{pmatrix}.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>假设 <span class="tex-math">A=\begin{pmatrix}
a_{11} &amp; a_{12} &amp; \cdots &amp; a_{1n}\\
a_{21} &amp; a_{22} &amp; \cdots &amp; a_{2n}\\
\cdots &amp; \cdots &amp; \cdots &amp; \cdots\\
a_{n1} &amp; a_{n2} &amp; \cdots &amp; a_{nn}
\end{pmatrix}</span>，若 <span class="tex-math">AF=FA</span>，证明： <span class="tex-math tex-display">A=a_{n1}F^{n-1}+a_{n-1\,1}F^{n-2}+\cdots+a_{21}F+a_{11}E;</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">C^{n\times n}</span> 的子空间 <span class="tex-math">C(F)=\left\{X\in C^{n\times n}\mid FX=XF\right\}</span> 的维数.</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 的证明：记 <span class="tex-math tex-display">A=(\alpha_1,\alpha_2,\cdots,\alpha_n),\quad M=a_{n1}F^{n-1}+a_{n-1\,1}F^{n-2}+\cdots+a_{21}F+a_{11}E.</span> 要证明 <span class="tex-math">M=A</span>，只需证明 <span class="tex-math">A</span> 与 <span class="tex-math">M</span> 的各个列向量对应相等即可. 若以 <span class="tex-math">e_i</span> 记第 <span class="tex-math">i</span> 个基本单位列向量. 于是，只需证明：对每个 <span class="tex-math">i</span>，<span class="tex-math">Me_i=Ae_i\,(=\alpha_i)</span>.</p>
<p>记 <span class="tex-math">\beta=(-a_n,-a_{n-1},\cdots,-a_1)^T</span>，则 <span class="tex-math">F=(e_2,e_3,\cdots,e_n,\beta)</span>. 注意到， <span class="tex-math tex-display">\begin{align*}
&amp;Fe_1=e_2,\ F^2e_1=Fe_2=e_3,\ \cdots,\\
&amp;F^{n-1}e_1=F(F^{n-2}e_1)=Fe_{n-1}=e_n \qquad (*)
\end{align*}</span> 由 <span class="tex-math tex-display">\begin{align*}
Me_1&amp;=(a_{n1}F^{n-1}+a_{n-1\,1}F^{n-2}+\cdots+a_{21}F+a_{11}E)e_1\\
&amp;=a_{n1}F^{n-1}e_1+a_{n-1\,1}F^{n-2}e_1+\cdots+a_{21}Fe_1+a_{11}Ee_1\\
&amp;=a_{n1}e_n+a_{n-1\,1}e_{n-1}+\cdots+a_{21}e_2+a_{11}e_1\\
&amp;=\alpha_1=Ae_1,
\end{align*}</span> 知 <span class="tex-math tex-display">\begin{align*}
Me_2&amp;=MFe_1=FMe_1=FAe_1=AFe_1=Ae_2,\\
Me_3&amp;=MF^2e_1=F^2Me_1=F^2Ae_1=AF^2e_1=Ae_3,\\
&amp;\cdots\cdots\\
Me_n&amp;=MF^{n-1}e_1=F^{n-1}Me_1=F^{n-1}Ae_1=AF^{n-1}e_1=Ae_n.
\end{align*}</span> 所以，<span class="tex-math">M=A</span>.</p>
<p>(2) 解：由 (1)，<span class="tex-math">C(F)=\mathrm{span}\{E,F,F^2,\cdots,F^{n-1}\}</span>，设 <span class="tex-math">x_0E+x_1F+x_2F^2+\cdots+x_{n-1}F^{n-1}=O</span>，等式两边同右乘 <span class="tex-math">e_1</span>，利用 <span class="tex-math">(*)</span> 得 <span class="tex-math tex-display">\begin{align*}
\theta=Oe_1&amp;=(x_0E+x_1F+x_2F^2+\cdots+x_{n-1}F^{n-1})e_1\\
&amp;=x_0Ee_1+x_1Fe_1+x_2F^2e_1+\cdots+x_{n-1}F^{n-1}e_1\\
&amp;=x_0e_1+x_1e_2+x_2e_3+\cdots+x_{n-1}e_n.
\end{align*}</span> 因 <span class="tex-math">e_1,e_2,e_3,\cdots,e_n</span> 线性无关，故 <span class="tex-math tex-display">x_0=x_1=x_2=\cdots=x_{n-1}=0,</span> 所以，<span class="tex-math">E,F,F^2,\cdots,F^{n-1}</span> 线性无关.</p>
<p>因此，<span class="tex-math">E,F,F^2,\cdots,F^{n-1}</span> 是 <span class="tex-math">C(F)</span> 的基，特别地，<span class="tex-math">\dim C(F)=n</span>.</p>
</div>

## 第三题（15 分）

<div class="exam-body" v-pre>
<p>假设 <span class="tex-math">V</span> 是复数域 <span class="tex-math">C</span> 上 <span class="tex-math">n</span> 维线性空间（<span class="tex-math">n&gt;0</span>），<span class="tex-math">f,g</span> 是 <span class="tex-math">V</span> 上的线性变换. 如果 <span class="tex-math">fg-gf=f</span>，证明：<span class="tex-math">f</span> 的特征值都是 <span class="tex-math">0</span>，且 <span class="tex-math">f,g</span> 有公共特征向量.</p>
<p><strong>【解答】</strong> 假设 <span class="tex-math">\lambda_0</span> 是 <span class="tex-math">f</span> 的特征值，<span class="tex-math">W</span> 是相应的特征子空间，即 <span class="tex-math">W=\left\{\eta\in V\mid f(\eta)=\lambda_0\eta\right\}</span>. 于是，<span class="tex-math">W</span> 在 <span class="tex-math">f</span> 下是不变的.</p>
<p>下面先证明，<span class="tex-math">\lambda_0=0</span>. 任取非零 <span class="tex-math">\eta\in W</span>，记 <span class="tex-math">m</span> 为使得 <span class="tex-math">\eta,g(\eta),g^2(\eta),\cdots,g^m(\eta)</span> 线性相关的最小的非负整数，于是，当 <span class="tex-math">0\le i\le m-1</span> 时，<span class="tex-math">\eta,g(\eta),g^2(\eta),\cdots,g^i(\eta)</span> 线性无关.</p>
<p><span class="tex-math">0\le i\le m-1</span> 时，令 <span class="tex-math">W_i=\mathrm{span}\{\eta,g(\eta),g^2(\eta),\cdots,g^{i-1}(\eta)\}</span>，其中，<span class="tex-math">W_0=\{\theta\}</span>. 因此，<span class="tex-math">\dim W_i=i\ (1\le i\le m)</span>，并且， <span class="tex-math tex-display">W_m=W_{m+1}=W_{m+2}=\cdots.</span> 显然，<span class="tex-math">g(W_i)\subseteq W_{i+1}</span>，特别地，<span class="tex-math">W_m</span> 在 <span class="tex-math">g</span> 下是不变的.</p>
<p>下面证明，<span class="tex-math">W_m</span> 在 <span class="tex-math">f</span> 下也是不变的.</p>
<p>事实上，由 <span class="tex-math">f(\eta)=\lambda_0\eta</span>，知 <span class="tex-math tex-display">\begin{align*}
fg(\eta)&amp;=gf(\eta)+f(\eta)=\lambda_0g(\eta)+\lambda_0\eta,\\
fg^2(\eta)&amp;=gfg(\eta)+fg(\eta)\\
&amp;=g(\lambda_0g(\eta)+\lambda_0\eta)+(\lambda_0g(\eta)+\lambda_0\eta)\\
&amp;=\lambda_0g^2(\eta)+2\lambda_0g(\eta)+\lambda_0\eta.
\end{align*}</span> 根据 <span class="tex-math tex-display">\begin{align*}
fg^k(\eta)&amp;=gfg^{k-1}(\eta)+fg^{k-1}(\eta)\\
&amp;=g(fg^{k-1})(\eta)+fg^{k-1}(\eta),
\end{align*}</span> 用归纳法不难证明，<span class="tex-math">fg^k(\eta)</span> 一定可以表示成 <span class="tex-math tex-display">\eta,g(\eta),g^2(\eta),\cdots,g^k(\eta)</span> 的线性组合，且表示式中 <span class="tex-math">g^k(\eta)</span> 前的系数为 <span class="tex-math">\lambda_0</span>.</p>
<p>因此，<span class="tex-math">W_m</span> 在 <span class="tex-math">f</span> 下也是不变的，<span class="tex-math">f</span> 在 <span class="tex-math">W_m</span> 上的限制在基 <span class="tex-math tex-display">\eta,g(\eta),g^2(\eta),\cdots,g^{m-1}(\eta)</span> 下的矩阵是上三角矩阵，且对角线元素都是 <span class="tex-math">\lambda_0</span>，因而，这一限制的迹为 <span class="tex-math">m\lambda_0</span>.</p>
<p>由于 <span class="tex-math">fg-gf=f</span> 在 <span class="tex-math">W_m</span> 上仍然成立，而 <span class="tex-math">fg-gf</span> 的迹一定为零，故 <span class="tex-math">m\lambda_0=0</span>，即 <span class="tex-math">\lambda_0=0</span>. 任取 <span class="tex-math">\eta\in W</span>，由于 <span class="tex-math tex-display">f(\eta)=\theta,\quad fg(\eta)=gf(\eta)+f(\eta)=g(\theta)+f(\eta)=\theta,</span> 所以，<span class="tex-math">g(\eta)\in W</span>. 因此，<span class="tex-math">W</span> 在 <span class="tex-math">g</span> 下是不变的. 从而，在 <span class="tex-math">W</span> 中存在 <span class="tex-math">g</span> 的特征向量，这也是 <span class="tex-math">f,g</span> 的公共特征向量.</p>
</div>

## 第四题（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\left\{f_n(x)\right\}</span> 是定义在 <span class="tex-math">[a,b]</span> 上的无穷次可微的函数序列且逐点收敛，并在 <span class="tex-math">[a,b]</span> 上满足 <span class="tex-math">\left|f_n'(x)\right|\le M</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 <span class="tex-math">\left\{f_n(x)\right\}</span> 在 <span class="tex-math">[a,b]</span> 上一致收敛；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">f(x)=\lim\limits_{n\to\infty}f_n(x)</span>，问 <span class="tex-math">f(x)</span> 是否一定在 <span class="tex-math">[a,b]</span> 上处处可导，为什么？</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) <span class="tex-math">\forall\varepsilon&gt;0</span>，将 <span class="tex-math">[a,b]</span> <span class="tex-math">K</span> 等分，分点为 <span class="tex-math tex-display">x_j=a+\frac{j(b-a)}{K},\quad j=0,1,2,\cdots,K,</span> 使得 <span class="tex-math">\dfrac{b-a}{K}&lt;\varepsilon</span>. 由于 <span class="tex-math">\left\{f_n(x)\right\}</span> 在有限个点 <span class="tex-math">\left\{x_j\right\}</span>，<span class="tex-math">j=0,1,2,\cdots,K</span> 上收敛，因此 <span class="tex-math">\exists N</span>，<span class="tex-math">\forall m&gt;n&gt;N</span>，使得 <span class="tex-math">\left|f_m(x_j)-f_n(x_j)\right|&lt;\varepsilon</span> 对每个 <span class="tex-math">j=0,1,2,\cdots,K</span> 成立.</p>
<p>于是 <span class="tex-math">\forall x\in[a,b]</span>，设 <span class="tex-math">x\in[x_j,x_{j+1}]</span>，则 <span class="tex-math tex-display">\begin{align*}
\left|f_m(x)-f_n(x)\right|&amp;\le\left|f_m(x)-f_m(x_j)\right|+\left|f_m(x_j)-f_n(x_j)\right|+\left|f_n(x_j)-f_n(x)\right|\\
&amp;=\left|f_m'(\xi)(x-x_j)\right|+\left|f_m(x_j)-f_n(x_j)\right|+\left|f_n'(\eta)(x-x_j)\right|\\
&amp;&lt;(2M+1)\varepsilon.
\end{align*}</span></p>
<p>(2) 不一定. 令 <span class="tex-math">f_n(x)=\sqrt{x^2+\dfrac{1}{n}}</span>，则 <span class="tex-math">f(x)=\lim\limits_{n\to\infty}f_n(x)</span> 在 <span class="tex-math">[a,b]</span> 上不能保证处处可导.</p>
</div>

## 第五题（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\displaystyle a_n=\int_0^{\frac{\pi}{2}}t\left|\frac{\sin nt}{\sin t}\right|^3\,\mathrm{d}t</span>，证明 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{1}{a_n}</span> 发散.</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{gather*}
\int_0^{\frac{\pi}{2}}t\left|\frac{\sin nt}{\sin t}\right|^3\,\mathrm{d}t=\int_0^{\frac{\pi}{n}}t\left|\frac{\sin nt}{\sin t}\right|^3\,\mathrm{d}t+\int_{\frac{\pi}{n}}^{\frac{\pi}{2}}t\left|\frac{\sin nt}{\sin t}\right|^3\,\mathrm{d}t=I_1+I_2,\\
I_1=\int_0^{\frac{\pi}{n}}t\left|\frac{\sin nt}{\sin t}\right|^3\,\mathrm{d}t&lt;n^3\int_0^{\frac{\pi}{n}}t\,\mathrm{d}t=\frac{\pi^2n}{2},\\
I_2=\int_{\frac{\pi}{n}}^{\frac{\pi}{2}}t\left|\frac{\sin nt}{\sin t}\right|^3\,\mathrm{d}t&lt;\int_{\frac{\pi}{n}}^{\frac{\pi}{2}}t\cdot\left(\frac{\pi}{2t}\right)^3\,\mathrm{d}t=-\frac{\pi^3}{8}\int_{\frac{\pi}{n}}^{\frac{\pi}{2}}\,\mathrm{d}\left(\frac{1}{t}\right)=\frac{\pi^3}{8}\left(\frac{n}{\pi}-\frac{2}{\pi}\right)&lt;\frac{\pi^2n}{8}.
\end{gather*}</span> 因此 <span class="tex-math">\dfrac{1}{a_n}&gt;\dfrac{1}{\pi^2n}</span>，由此得到 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{1}{a_n}</span> 发散.</p>
</div>

## 第六题（15 分）

<div class="exam-body" v-pre>
<p><span class="tex-math">f(x,y)</span> 是 <span class="tex-math">\left\{(x,y)\mid x^2+y^2\le 1\right\}</span> 上二次连续可微函数，满足 <span class="tex-math tex-display">\frac{\partial^2f}{\partial x^2}+\frac{\partial^2f}{\partial y^2}=x^2y^2,</span> 计算积分 <span class="tex-math tex-display">I=\iint_{x^2+y^2\le 1}\left(\frac{x}{\sqrt{x^2+y^2}}\frac{\partial f}{\partial x}+\frac{y}{\sqrt{x^2+y^2}}\frac{\partial f}{\partial y}\right)\,\mathrm{d}x\,\mathrm{d}y.</span></p>
<p><strong>【解答】</strong> 令 <span class="tex-math">x=r\cos\theta</span>，<span class="tex-math">y=r\sin\theta</span>，则 <span class="tex-math tex-display">\begin{align*}
I&amp;=\int_0^1\,\mathrm{d}r\int_0^{2\pi}\left(\cos\theta\cdot\frac{\partial f}{\partial x}+\sin\theta\cdot\frac{\partial f}{\partial y}\right)r\,\mathrm{d}\theta=\int_0^1\,\mathrm{d}r\int_{x^2+y^2=r^2}\left(\frac{\partial f}{\partial x}\,\mathrm{d}y-\frac{\partial f}{\partial y}\,\mathrm{d}x\right)\\
&amp;=\int_0^1\,\mathrm{d}r\iint_{x^2+y^2\le r^2}\left(\frac{\partial f}{\partial x^2}+\frac{\partial f}{\partial y^2}\right)\,\mathrm{d}x\,\mathrm{d}y=\int_0^1\,\mathrm{d}r\iint_{x^2+y^2\le r^2}\left(x^2y^2\right)\,\mathrm{d}x\,\mathrm{d}y\\
&amp;=\int_0^1\,\mathrm{d}r\int_0^r\rho^5\,\mathrm{d}\rho\int_0^{2\pi}\cos^2\theta\sin^2\theta\,\mathrm{d}\theta=\frac{\pi}{168}.
\end{align*}</span></p>
</div>

## 第七题（15 分）

<div class="exam-body" v-pre>
<p>假设函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 上连续，在 <span class="tex-math">(0,1)</span> 内二阶可导，过点 <span class="tex-math">A(0,f(0))</span>，与点 <span class="tex-math">B(1,f(1))</span> 的直线与曲线 <span class="tex-math">y=f(x)</span> 相交于点 <span class="tex-math">C(c,f(c))</span>，其中 <span class="tex-math">0&lt;c&lt;1</span>. 证明：在 <span class="tex-math">(0,1)</span> 内至少存在一点 <span class="tex-math">\xi</span>，使 <span class="tex-math">f''(\xi)=0</span>.</p>
<p><strong>【解答】</strong> 因为 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,c]</span> 上满足拉格朗日 (Lagranger) 中值定理的条件，故存在 <span class="tex-math">\xi_1\in(0,c)</span>，使 <span class="tex-math">f'(\xi_1)=\dfrac{f(c)-f(0)}{c-0}</span>. 由于 <span class="tex-math">c</span> 在弦 <span class="tex-math">AB</span> 上，故有 <span class="tex-math tex-display">\frac{f(c)-f(0)}{c-0}=\frac{f(1)-f(0)}{1-0}=f(1)-f(0).</span> 从而 <span class="tex-math">f'(\xi_1)=f(1)-f(0)</span>.</p>
<p>同理可证，存在 <span class="tex-math">\xi_2\in(c,1)</span>，使 <span class="tex-math">f'(\xi_2)=f(1)-f(0)</span>. 由 <span class="tex-math">f'(\xi_1)=f'(\xi_2)</span>，知在 <span class="tex-math">[\xi_1,\xi_2]</span> 上 <span class="tex-math">f'(x)</span> 满足罗尔 (Rolle) 定理的条件，所以存在 <span class="tex-math">\xi\in(\xi_1,\xi_2)\subset(0,1)</span>，使 <span class="tex-math">f''(\xi)=0</span>.</p>
</div>
