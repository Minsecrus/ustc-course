---
title: "第 2 届全国大学生数学竞赛决赛（数学类）试卷及参考解答"
---

# 第 2 届全国大学生数学竞赛决赛（数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-02-final-math) / [答案](/math/cmc/cmc-02-final-math-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-02-final-math-with-answers.pdf) · [⬇️ 下载 PDF（88 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-02-final-math-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-02-final-math/cmc-02-final-math.tex) · [🗂️ 原合集（第 33 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 227-231 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、（本题 15 分）

<div class="exam-body" v-pre>
<p>求出过原点且和椭球面 <span class="tex-math">4x^2+5y^2+6z^2=1</span> 的交线为一个圆周的所有平面.</p>
<p><strong>【解答】</strong> 过原点的平面 <span class="tex-math">\Sigma</span> 和椭球面 <span class="tex-math tex-display">4x^2+5y^2+6z^2=1</span> 的交线 <span class="tex-math">\Gamma</span> 为圆时，圆心必为原点. 从而 <span class="tex-math">\Gamma</span> 必在以原点为中心的某个球面上. 设该球面方程为 <span class="tex-math">x^2+y^2+z^2=r^2</span>. 在该圆上 <span class="tex-math tex-display">z^2-x^2=5x^2+5y^2+5z^2-5r^2+z^2-x^2=1-5r^2.</span> 即该圆在曲面 <span class="tex-math">H: z^2-x^2=1-5r^2</span> 上.</p>
<p>断言 <span class="tex-math">5r^2=1</span>，否则 <span class="tex-math">H: z^2-x^2=1-5r^2</span> 是一个双曲柱面. 注意到 <span class="tex-math">\Gamma</span> 关于原点中心对称，<span class="tex-math">H</span> 的一叶是另一叶的中心对称的像，所以 <span class="tex-math">\Gamma</span> 和 <span class="tex-math">H</span> 的两叶一定都有交点. 另一方面，<span class="tex-math">\Gamma</span> 又要整个地落在 <span class="tex-math">H</span> 上，这与作为圆周的 <span class="tex-math">\Gamma</span> 是一条连续的曲线矛盾，所以必有 <span class="tex-math">5r^2=1</span>. 从而 <span class="tex-math">\Gamma</span> 在 <span class="tex-math">z^2-x^2=0</span> 上，即 <span class="tex-math">\Gamma</span> 在平面 <span class="tex-math">x-z=0</span> 或 <span class="tex-math">x+z=0</span> 上. 所以 <span class="tex-math">\Sigma</span> 为 <span class="tex-math">x-z=0</span> 或 <span class="tex-math">x+z=0</span>.</p>
<p>反过来，当 <span class="tex-math">\Sigma</span> 为 <span class="tex-math">x-z=0</span> 或 <span class="tex-math">x+z=0</span> 时，<span class="tex-math">\Sigma</span> 和 <span class="tex-math">4x^2+5y^2+6z^2=1</span> 的交线在 <span class="tex-math">5x^2+5y^2+5z^2=1</span> 上，从而为一个圆. 总之，平面 <span class="tex-math">x-z=0</span> 或 <span class="tex-math">x+z=0</span> 即为所求.</p>
</div>

## 二、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">0&lt;f(x)&lt;1</span>，无穷积分 <span class="tex-math">\displaystyle\int_0^{+\infty}f(x)\,\mathrm{d}x</span> 和 <span class="tex-math">\displaystyle\int_0^{+\infty}xf(x)\,\mathrm{d}x</span> 都收敛. 求证： <span class="tex-math tex-display">\int_0^{+\infty}xf(x)\,\mathrm{d}x&gt;\frac12\left(\int_0^{+\infty}f(x)\,\mathrm{d}x\right)^2.</span></p>
<p><strong>【解答】</strong> <strong>【思路一】</strong>：记 <span class="tex-math">a=\displaystyle\int_0^{+\infty}f(x)\,\mathrm{d}x</span>，则 <span class="tex-math">a\in(0,+\infty)</span>. <span class="tex-math tex-display">\begin{aligned}
\int_0^{+\infty}xf(x)\,\mathrm{d}x&amp;\ge a\int_a^{+\infty}f(x)\,\mathrm{d}x=a\left(a-\int_0^a f(x)\,\mathrm{d}x\right)\\
&amp;=a\int_0^a\bigl(1-f(x)\bigr)\,\mathrm{d}x&gt;\int_0^a x\bigl(1-f(x)\bigr)\,\mathrm{d}x
\end{aligned}</span> 从而有 <span class="tex-math">\displaystyle\int_0^{+\infty}xf(x)\,\mathrm{d}x&gt;\int_0^a x\,\mathrm{d}x=\frac{a^2}{2}</span>.</p>
<p><strong>【思路二】</strong>：记 <span class="tex-math">a=\displaystyle\int_0^{+\infty}f(x)\,\mathrm{d}x</span>，则 <span class="tex-math">a\in(0,+\infty)</span>，对于 <span class="tex-math">M\ge1</span>，记 <span class="tex-math">a_M=\displaystyle\int_0^M f(x)\,\mathrm{d}x</span>，则 <span class="tex-math">a_M\in(0,M)</span>. 这样，可令 <span class="tex-math">g_M(x)=\begin{cases}1, &amp; x\in[0,a_M],\\ 0, &amp; x\in(a_M,M].\end{cases}</span> 则易见 <span class="tex-math tex-display">G_M(x)=\int_0^x\bigl(g_M(t)-f(t)\bigr)\,\mathrm{d}t&gt;0,\ \forall x\in(0,M)\ \text{且}\ G_M(M)=0.</span> 进一步注意到 <span class="tex-math">a_M\ge a_1\ (M\ge1)</span>，可知 <span class="tex-math tex-display">G_M(x)=G_1(x),\ \forall x\in[0,a_1],\ \forall M\ge1.</span> 所以 <span class="tex-math tex-display">\begin{aligned}
&amp;\int_0^M x\bigl(g_M(x)-f(x)\bigr)\,\mathrm{d}x\\
={}&amp;xG_M(x)\Big|_0^M-\int_0^M G_M(x)\,\mathrm{d}x\\
={}&amp;-\int_0^M G_M(x)\,\mathrm{d}x\le-\int_0^{a_1}G_M(x)\,\mathrm{d}x\\
={}&amp;-\int_0^{a_1}G_1(x)\,\mathrm{d}x
\end{aligned}</span> 于是 <span class="tex-math tex-display">\begin{aligned}
&amp;\int_0^{+\infty}xf(x)\,\mathrm{d}x\ge\int_0^M xf(x)\,\mathrm{d}x\\
\ge{}&amp;\int_0^M xg_M(x)\,\mathrm{d}x+\int_0^{a_1}G_1(x)\,\mathrm{d}x\\
={}&amp;\frac12a_M^2+\int_0^{a_1}G_1(x)\,\mathrm{d}x,\ \forall M&gt;1.
\end{aligned}</span> 令 <span class="tex-math">M\to+\infty</span> 得到 <span class="tex-math tex-display">\begin{aligned}
\int_0^{+\infty}xf(x)\,\mathrm{d}x&amp;\ge\frac12\left(\int_0^{+\infty}f(x)\,\mathrm{d}x\right)^2+\int_0^{a_1}G_1(x)\,\mathrm{d}x\\
&amp;&gt;\frac12\left(\int_0^{+\infty}f(x)\,\mathrm{d}x\right)^2.
\end{aligned}</span></p>
<p><span><strong>【注】</strong></span>如果 <span class="tex-math">f(x)</span> 连续，则可以采用以下方法证明：</p>
<p>考虑 <span class="tex-math">F(x)=\displaystyle\int_0^x tf(t)\,\mathrm{d}t-\frac12\left(\int_0^x f(t)\,\mathrm{d}t\right)^2,\ \forall x\ge0</span>，则 <span class="tex-math tex-display">F'(x)=f(x)\left(x-\int_0^x f(t)\,\mathrm{d}t\right)&gt;0,\ \forall x&gt;0.</span> 从而 <span class="tex-math">F(x)</span> 在 <span class="tex-math">[0,+\infty)</span> 上严格单调上升. 所以 <span class="tex-math">F(+\infty)&gt;F(0)=0</span>. 即结论成立.</p>
</div>

## 三、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\displaystyle\sum_{n=1}^{+\infty}na_n</span> 收敛，<span class="tex-math">t_n=a_{n+1}+2a_{n+2}+\dots+ka_{n+k}+\dots</span>. 证明： <span class="tex-math tex-display">\lim_{n\to+\infty}t_n=0.</span></p>
<p><strong>【解答】</strong> <span class="tex-math">t_n=\displaystyle\sum_{k=1}^{+\infty}ka_{n+k}=\sum_{k=1}^{+\infty}\frac{k}{n+k}(n+k)a_{n+k}</span>. 由假设，<span class="tex-math">\displaystyle\sum_{k=1}^{+\infty}(n+k)a_{n+k}</span> 收敛，而 <span class="tex-math">\dfrac{k}{n+k}</span> 关于 <span class="tex-math">k</span> 单调且一致有界，从而由 Abel 判别法知 <span class="tex-math">\displaystyle\sum_{k=1}^{+\infty}ka_{n+k}</span> 收敛，即 <span class="tex-math">t_n</span> 有定义.</p>
<p>进一步，<span class="tex-math">\forall\varepsilon&gt;0,\exists N&gt;0</span> 使得当 <span class="tex-math">n&gt;N</span> 时， <span class="tex-math tex-display">S_n=\sum_{k=n}^{+\infty}ka_k\in(-\varepsilon,\varepsilon),</span> 此时对任何 <span class="tex-math">n&gt;N</span> 以及 <span class="tex-math">m&gt;1</span>， <span class="tex-math tex-display">\begin{aligned}
&amp;\sum_{k=1}^m ka_{n+k}=\sum_{k=1}^m\frac{k}{n+k}\bigl(S_{k+n}-S_{k+n+1}\bigr)\\
={}&amp;\sum_{k=1}^m\frac{k}{n+k}S_{k+n}-\sum_{k=2}^{m+1}\frac{k-1}{n+k-1}S_{k+n}\\
={}&amp;\frac{1}{n+1}S_{n+1}-\frac{m}{n+m}S_{m+n+1}\\
&amp;\qquad+\sum_{k=2}^m\left(\frac{k}{n+k}-\frac{k-1}{n+k-1}\right)S_{k+n}.
\end{aligned}</span> 从而有 <span class="tex-math tex-display">\begin{aligned}
&amp;\left|\sum_{k=1}^m ka_{n+k}\right|\le\left(\frac{1}{n+1}+\frac{m}{n+m}\right)\varepsilon+\sum_{k=2}^m\left(\frac{k}{n+k}-\frac{k-1}{n+k-1}\right)\varepsilon\\
={}&amp;\left(\frac{1}{n+1}+2\frac{m}{n+m}-\frac1n\right)\varepsilon\le2\varepsilon.
\end{aligned}</span> 所以 <span class="tex-math">|t_n|\le2\varepsilon,\ \forall n&gt;N</span>，即 <span class="tex-math">\displaystyle\lim_{n\to+\infty}t_n=0</span>.</p>
</div>

## 四、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A\in M_n(\mathbb{C})</span>，定义线性变换 <span class="tex-math tex-display">\sigma_A: M_n(\mathbb{C})\to M_n(\mathbb{C}),\quad \sigma_A(X)=AX-XA.</span> 证明：当 <span class="tex-math">A</span> 可对角化时，<span class="tex-math">\sigma_A</span> 也可对角化. 这里 <span class="tex-math">M_n(\mathbb{C})</span> 是复数域 <span class="tex-math">\mathbb{C}</span> 上 <span class="tex-math">n</span> 阶方阵组成的线性空间.</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">A</span> 可对角化，则有 <span class="tex-math">A</span> 的特征向量 <span class="tex-math">\alpha_1,\cdots,\alpha_n</span> 构成 <span class="tex-math">C^n</span> 的一组基，<span class="tex-math">A\alpha_i=\lambda_i\alpha_i</span>. 对任意的 <span class="tex-math">i,j</span>，令 <span class="tex-math">T_{ij}\in M_n(C)</span>，满足 <span class="tex-math tex-display">T_{ij}\alpha_k=\delta_{ik}\alpha_j\ (\forall k),</span> 则可证 <span class="tex-math">T_{ij},\ i,j=1,\cdots,n</span> 是 <span class="tex-math">M_n(\mathbb{C})</span> 的一组基，为此，只要验证其线性无关性：设 <span class="tex-math">\displaystyle\sum_{ij}\lambda_{ij}T_{ij}=0</span>，注意到 <span class="tex-math tex-display">T_{ij}(\alpha_1,\cdots,\alpha_i,\cdots,\alpha_n)=(0,\cdots,\alpha_j,\cdots,0),</span> 有 <span class="tex-math">\displaystyle\sum_{ij}\lambda_{ij}T_{ij}(\alpha_1,\cdots,\alpha_i,\cdots,\alpha_n)=0</span>. 从而 <span class="tex-math tex-display">\sum_i\sum_j\lambda_{ij}(0,\cdots,0,\alpha_j,0,\cdots,0)=0.</span> 即 <span class="tex-math tex-display">\begin{aligned}
&amp;\left(\sum_j\lambda_{1j}\alpha_j,\cdots,\sum_j\lambda_{ij}\alpha_j,\cdots,\sum_j\lambda_{nj}\alpha_j\right)\\
={}&amp;\sum_j\left(0,,0,\sum_j\lambda_{ij}\alpha_j,0,\cdots,0\right)=0.
\end{aligned}</span> 从而有 <span class="tex-math">\displaystyle\sum_j\lambda_{ij}\alpha_j=0\ (\forall i)</span>，故 <span class="tex-math">\lambda_{ij}=0\ (\forall i,j)</span>. 所以 <span class="tex-math tex-display">T_{ij},\ i,j=1,\cdots,n</span> 是 <span class="tex-math">M_n(C)</span> 的一组基. 又 <span class="tex-math">\sigma_A(T_{ij})=AT_{ij}-T_{ij}A</span>， <span class="tex-math tex-display">\begin{aligned}
&amp;\sigma_A(T_{ij})(\alpha_1,\cdots,\alpha_i,\cdots,\alpha_n)\\
={}&amp;\bigl(0,\cdots,0,(\lambda_j-\lambda_i)\alpha_j,0,\cdots,0\bigr)\\
={}&amp;(\lambda_j-\lambda_i)T_{ij}(\alpha_1,\cdots,\alpha_i,\cdots,\alpha_n).
\end{aligned}</span> 故 <span class="tex-math">\sigma_A(T_{ij})=(\lambda_j-\lambda_i)T_{ij}</span>. 即 <span class="tex-math">T_{ij},\ i,j=1,\cdots,n</span> 是 <span class="tex-math">\sigma_A</span> 的特征向量，所以 <span class="tex-math">\sigma_A</span> 可对角化.</p>
</div>

## 五、（本题 20 分）

<div class="exam-body" v-pre>
<p>设连续函数 <span class="tex-math">f:\mathbb{R}\to\mathbb{R}</span> 满足 <span class="tex-math tex-display">\sup_{x,y\in\mathbb{R}}\bigl|f(x+y)-f(x)-f(y)\bigr|&lt;+\infty.</span> 证明：存在实常数 <span class="tex-math">a</span> 满足 <span class="tex-math">\displaystyle\sup_{x\in\mathbb{R}}\bigl|f(x)-ax\bigr|&lt;+\infty</span>.</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">M=\displaystyle\sup_{x,y\in\mathbb{R}}\bigl|f(x+y)-f(x)-f(y)\bigr|</span>，则 <span class="tex-math tex-display">\begin{aligned}
&amp;|f(2x)-2f(x)|\le M,\\
&amp;|f(3x)-f(2x)-f(x)|\le M,\\
&amp;\cdots\cdots\\
&amp;|f(nx)-f((n-1)x)-f(x)|\le M,\ \forall x\in R,\ n\in N^+.
\end{aligned}</span> 从而 <span class="tex-math tex-display">|f(nx)-nf(x)|\le(n-1)M\le nM,\ \forall x\in R,\ n\in N^+.\tag{1}</span> 上式中 <span class="tex-math">x</span> 用 <span class="tex-math">mx</span> 代入，则有 <span class="tex-math tex-display">|f(mnx)-nf(mx)|\le nM,\ \forall x\in R;\ m,n\in N^+.</span> 把上式中的 <span class="tex-math">m,n</span> 互换，得 <span class="tex-math tex-display">|f(mnx)-mf(nx)|\le mM,\ \forall x\in R;\ m,n\in N^+.</span> 于是有 <span class="tex-math tex-display">\left|\frac{f(mx)}{m}-\frac{f(nx)}{n}\right|\le\left(\frac1n+\frac1m\right)M,\ \forall x\in R;\ m,n\in N^+.\tag{2}</span> 这表明函数行列 <span class="tex-math">\left\{\dfrac{f(nx)}{n}\right\}</span> 是关于 <span class="tex-math">x\in R</span> 一致收敛的. 设其极限为 <span class="tex-math">g(x)</span>，则 <span class="tex-math">g(x)</span> 连续. 由题设，<span class="tex-math">\forall x,y\in R;\ n\in N^+</span>， <span class="tex-math tex-display">\left|\frac{f(n(x+y))}{n}-\frac{f(nx)}{n}-\frac{f(ny)}{n}\right|\le\frac{M}{n}.</span> 取极限即得 <span class="tex-math tex-display">g(x+y)=g(x)+g(y),\ \forall x,y\in R.\tag{3}</span> 而在 (1) 式除以 <span class="tex-math">n</span> 后取极限可以得到 <span class="tex-math tex-display">\bigl|g(x)-f(x)\bigr|\le M,\ \forall x\in R.\tag{4}</span> 从而 <span class="tex-math">\displaystyle\sup_{x\in R}\bigl|g(x)-f(x)\bigr|&lt;+\infty</span>.</p>
<p>下面证明 <span class="tex-math">g(x)=g(1)x</span>. 由 (3) 可得， <span class="tex-math tex-display">g\left(\frac{m}{n}\right)=\frac{m}{n}g(1),\ \forall m\in Z,\ n\in N^+.</span> 由 <span class="tex-math">g(x)</span> 的连续性和有理数的稠密性得到 <span class="tex-math tex-display">g(x)=g(1)x,\ \forall x\in R.</span> 综上所述，要证的结论成立.</p>
<p><span><strong>【注】</strong></span>如果最后由 <span class="tex-math">g(x)</span> 的连续性和 <span class="tex-math">g(x+y)=g(x)+g(y)</span> 得到 <span class="tex-math">g(x)=ax</span>，算全对.</p>
</div>

## 六、（本题 20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\varphi: M_n(\mathbb{R})\to\mathbb{R}</span> 是非零线性映射，满足 <span class="tex-math tex-display">\varphi(XY)=\varphi(YX),\ \forall X,Y\in M_n(\mathbb{R}),</span> 这里 <span class="tex-math">M_n(\mathbb{R})</span> 是实数域 <span class="tex-math">\mathbb{R}</span> 上 <span class="tex-math">n</span> 阶方阵组成的线性空间. 在 <span class="tex-math">M_n(\mathbb{R})</span> 上定义双线性型 <span class="tex-math tex-display">(-,-): M_n(\mathbb{R})\times M_n(\mathbb{R})\to\mathbb{R}\ \text{为}\ (X,Y)=\varphi(XY).</span></p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>证明 <span class="tex-math">(-,-)</span> 是非退化的，即若 <span class="tex-math">(X,Y)=0,\ \forall Y\in M_n(\mathbb{R})</span>，则 <span class="tex-math">X=0</span>.</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>设 <span class="tex-math">A_1,\cdots,A_{n^2}</span> 是 <span class="tex-math">M_n(\mathbb{R})</span> 的一组基，<span class="tex-math">B_1,\cdots,B_{n^2}</span> 是相应的对偶基. 即 <span class="tex-math tex-display">(A_i,B_j)=\delta_{ij}=\begin{cases}0, &amp; \text{当 } i\ne j\\ 1, &amp; \text{当 } i=j\end{cases}.</span> 证明 <span class="tex-math">\displaystyle\sum_{i=1}^{n^2}A_iB_i</span> 是数量矩阵.</p>
</dd>
</dl>
<p><strong>【解答】</strong> 首先证明 <span class="tex-math">\varphi=a\cdot\operatorname{tr}(-)</span>，这里 <span class="tex-math">\operatorname{tr}(-)</span> 是取迹映射： <span class="tex-math tex-display">\varphi(E_{ij})=\varphi(E_{i1}E_{1j})=\varphi(E_{1j}E_{i1})=\delta_{ij}\varphi(E_{11})</span> 其中 <span class="tex-math">E_{ij}</span> 是 <span class="tex-math">(i,j)</span> 位置为 1，其他位置为 0 的矩阵.</p>
<p>取 <span class="tex-math">a=\varphi(E_{11})</span>，则 <span class="tex-math">\varphi(E_{ij})=a\cdot\operatorname{tr}(E_{ij})</span>，故 <span class="tex-math tex-display">\varphi=a\cdot\operatorname{tr}(),\ a\ne0.</span></p>
<p>1．<span class="tex-math">(-,-)</span> 是双线性型，且是对称点（原文如此）.</p>
<p>设 <span class="tex-math">(X,Y)=0,\ \forall Y\in M_n(R)</span>，取 <span class="tex-math">Y=X^t</span>，<span class="tex-math">X</span> 的共轭转置，则 <span class="tex-math">(X,Y)=a\cdot\operatorname{tr}(XX^t)=0</span>. 有 <span class="tex-math">\operatorname{tr}(XX^t)=0</span>，故 <span class="tex-math">X=0</span>.</p>
<p>2．证明 <span class="tex-math">\displaystyle\sum_{i=1}^{n^2}A_iB_i</span> 与任意 <span class="tex-math">A_k</span> 可交换：设 <span class="tex-math tex-display">\begin{aligned}
B_iA_k&amp;=\sum_l x_lB_l,\ x_l=(B_iA_k,A_l);\ A_kA_i\\
&amp;=\sum_l y_lA_l,\ y_l=(A_kA_i,B_l).
\end{aligned}</span> 计算 <span class="tex-math tex-display">\begin{aligned}
\Delta&amp;=\left(\sum_{i=1}^{n^2}A_iB_i\right)A_k-A_k\sum_{i=1}^{n^2}A_iB_i=\sum_{i=1}^{n^2}\bigl(A_iB_iA_k-A_kA_iB_i\bigr)\\
&amp;=\sum_{i=1}^{n^2}\left(A_i\sum_l(B_iA_k,A_l)B_l-\sum_l(A_kA_i,B_l)A_lB_i\right)\\
&amp;=\sum_{i=1}^{n^2}\sum_l\Bigl[(B_iA_k,A_l)A_iB_l-(A_kA_i,B_l)A_lB_i\Bigr]
\end{aligned}</span> 上式中 <span class="tex-math">(A_kA_i,B_l)=(B_lA_k,A_i)</span>. 故 <span class="tex-math">\Delta=0</span>. 从而 <span class="tex-math">\displaystyle\sum_{i=1}^{n^2}A_iB_i</span> 与任意 <span class="tex-math">A_k</span> 可交换，<span class="tex-math">\displaystyle\sum_{i=1}^{n^2}A_iB_i</span> 是数量矩阵.</p>
</div>
