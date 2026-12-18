---
title: "第 11 届全国大学生数学竞赛决赛（数学类高年级组）试卷参考解答"
---

# 第 11 届全国大学生数学竞赛决赛（数学类高年级组）试卷参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-11-final-math-upper) / **答案** / [试题+答案](/math/cmc/cmc-11-final-math-upper-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-11-final-math-upper-answers.pdf) · [⬇️ 下载 PDF（137 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-11-final-math-upper-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-11-final-math-upper/cmc-11-final-math-upper.tex) · [🗂️ 原合集（第 59-60 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 324-337 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

<div class="exam-body" v-pre>
<div class="center">
<p>（第一至第四大题是必答题，再从第五至第十大项中任选 3 题）</p>
</div>
</div>

## 一、填空题（每小题 5 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p><span class="tex-math">\dfrac{3\sqrt{3}}{\mathrm{e}}</span>.</p>
</dd>
<dt><span>2、</span></dt>
<dd>
<p><span class="tex-math">1</span>.</p>
</dd>
<dt><span>3、</span></dt>
<dd>
<p>椭圆柱面.</p>
</dd>
<dt><span>4、</span></dt>
<dd>
<p><span class="tex-math">\Lambda=\begin{pmatrix}3 &amp; 0 &amp; 0\\ 0 &amp; \sqrt{3} &amp; 0\\ 0 &amp; 0 &amp; 0\end{pmatrix}</span>.</p>
</dd>
</dl>
</div>

## 二、（本题 15 分）

<div class="exam-body" v-pre>
<p>1、将曲面方程改写为 <span class="tex-math">x^2-y^2=1-z^2</span>，从而有 <span class="tex-math tex-display">(x+y)(x-y)=(1+z)(1-z) \tag{1}</span> 现在引进不全为零的参数 <span class="tex-math">\lambda,\mu</span> 以及不全为零的参数 <span class="tex-math">u,v</span>，得两族直母线方程为 <span class="tex-math tex-display">\begin{cases}\lambda(x+y)=\mu(1+z)\\ \mu(x-y)=\lambda(1-z)\end{cases} \tag{2}</span> 以及 <span class="tex-math tex-display">\begin{cases}u(x+y)=v(1-z)\\ v(x-y)=u(1+z)\end{cases} \tag{3}</span> 以第一族直母线（2）为例证明两条不同直母线是异面直线，取（2）中两条直母线 <span class="tex-math">L_1</span> 与 <span class="tex-math">L_2</span> <span class="tex-math tex-display">L_1:\begin{cases}\lambda_1(x+y)=\mu_1(1+z)\\ \mu_1(x-y)=\lambda_1(1-z)\end{cases} \tag{4}</span> 以及 <span class="tex-math tex-display">L_2:\begin{cases}\lambda_2(x+y)=\mu_2(1+z)\\ \mu_2(x-y)=\lambda_2(1-z)\end{cases} \tag{5}</span> 其中，<span class="tex-math">\lambda_1\mu_2\ne\lambda_2\mu_1</span>. 考虑线性方程组 <span class="tex-math tex-display">\begin{cases}
\lambda_1x+\lambda_1y-\mu_1z-\mu_1=0\\
\mu_1x-\mu_1y+\lambda_1z-\lambda_1=0\\
\lambda_2x+\lambda_2y-\mu_2z-\mu_2=0\\
\mu_2x-\mu_2y+\lambda_2z-\lambda_2=0
\end{cases} \tag{6}</span> 设（6）的系数矩阵为 <span class="tex-math">A</span>，计算可得 <span class="tex-math tex-display">\det(A)=\begin{vmatrix}
\lambda_1 &amp; \lambda_1 &amp; -\mu_1 &amp; -\mu_1\\
\mu_1 &amp; -\mu_1 &amp; \lambda_1 &amp; -\lambda_1\\
\lambda_2 &amp; \lambda_2 &amp; -\mu_2 &amp; -\mu_2\\
\mu_2 &amp; -\mu_2 &amp; \lambda_2 &amp; -\lambda_2
\end{vmatrix}=4\left(\lambda_1\mu_2-\mu_1\lambda_2\right)^2\ne0,</span> 所以 <span class="tex-math">L_1</span> 与 <span class="tex-math">L_2</span> 为异面直线. 对于第二族直母线（3），设两条直母线 <span class="tex-math">L_1'</span>，<span class="tex-math">L_2'</span> <span class="tex-math tex-display">L_1':\begin{cases}u_1(x+y)=v_1(1-z)\\ v_1(x-y)=u_1(1+z)\end{cases} \tag{7}</span> 以及 <span class="tex-math tex-display">L_2':\begin{cases}u_2(x+y)=v_2(1-z)\\ v_2(x-y)=u_2(1+z)\end{cases} \tag{8}</span> 其中 <span class="tex-math">u_1v_2\ne u_2v_1</span>. 考虑方程组 <span class="tex-math tex-display">\begin{cases}
u_1x+u_1y+v_1z-v_1=0\\
v_1x-v_1y-u_1z-u_1=0\\
u_2x+u_2y+v_2z-v_2=0\\
v_2x-v_2y-u_2z-u_2=0
\end{cases} \tag{9}</span> 设方程组（9）的系数矩阵为 <span class="tex-math">B</span>，经计算得到 <span class="tex-math tex-display">\det(B)=\begin{vmatrix}
u_1 &amp; u_1 &amp; v_1 &amp; -v_1\\
v_1 &amp; -v_1 &amp; -u_1 &amp; -u_1\\
u_2 &amp; u_2 &amp; v_2 &amp; -v_2\\
v_2 &amp; -v_2 &amp; -u_2 &amp; -u_2
\end{vmatrix}=-4\left(u_1v_2-u_2v_1\right)^2\ne0,</span> 所以 <span class="tex-math">L_1'</span> 与 <span class="tex-math">L_2'</span> 为异面直线.</p>
<p>2、将 <span class="tex-math">M_1(1,1,1)</span> 点代入（2）中可得 <span class="tex-math">\mu:\lambda=1:1</span>，得直母线 <span class="tex-math">L_3</span> 的方程为 <span class="tex-math tex-display">L_3:\begin{cases}x+y-z=1\\ x-y+z=1\end{cases} \tag{10}</span> 将 <span class="tex-math">M_2(2,2,1)</span> 点代入（2）中可得 <span class="tex-math">\mu:\lambda=2:1</span>，得到直母线 <span class="tex-math">L_4</span> 的方程为 <span class="tex-math tex-display">L_4:\begin{cases}x+y-2z=2\\ 2x-2y+z=1\end{cases} \tag{11}</span> 因为 <span class="tex-math">(1,1,-1)\times(1,-1,1)=(0,-2,-2)</span>，取 <span class="tex-math">L_3</span> 的方向 <span class="tex-math">\overrightarrow{n_3}=(0,1,1)</span>，因为 <span class="tex-math tex-display">(1,1,-2)\times(2,-2,1)=(-3,-5,-4),</span> 取 <span class="tex-math">L_4</span> 的方向 <span class="tex-math">\overrightarrow{n_4}=(3,5,4)</span>，<span class="tex-math">L_3,L_4</span> 的公垂线 <span class="tex-math">L</span> 的方向为 <span class="tex-math tex-display">\vec{n}=\overrightarrow{n_3}\times\overrightarrow{n_4}=(-1,3,-3)</span> 设 <span class="tex-math">M(x,y,z)</span> 为 <span class="tex-math">L</span> 上的任意一点，则 <span class="tex-math">L</span> 的方程满足 <span class="tex-math tex-display">\begin{cases}
\left(\overrightarrow{M_1M},\overrightarrow{n_3},\vec{n}\right)=0\\[1mm]
\left(\overrightarrow{M_2M},\overrightarrow{n_4},\vec{n}\right)=0
\end{cases} \tag{12}</span> 其中 <span class="tex-math tex-display">\begin{gather*}
\left(\overrightarrow{M_1M},\vec{n}_3,\vec{n}\right)=\begin{vmatrix}x-1 &amp; y-1 &amp; z-1\\ 0 &amp; 1 &amp; 1\\ -1 &amp; 3 &amp; -3\end{vmatrix}=0,\\
\left(\overrightarrow{M_2M},\overrightarrow{n_4},\vec{n}\right)=\begin{vmatrix}x-2 &amp; y-2 &amp; z-1\\ 3 &amp; 5 &amp; 4\\ -1 &amp; 3 &amp; -3\end{vmatrix}=0,
\end{gather*}</span> 经化简得到公垂线 <span class="tex-math">L</span> 的方程 <span class="tex-math">\begin{cases}6x+y-z=6\\ 27x-5y-14z=30\end{cases}</span>. <span class="tex-math">L_3,L_4</span> 之间的距离满足 <span class="tex-math tex-display">d=\frac{\left|\overrightarrow{M_1M_2}\cdot\vec{n}\right|}{|\vec{n}|}=\frac{2}{\sqrt{19}}=\frac{2}{19}\sqrt{19},</span> 【注】经计算可得公垂线与两条直母线 <span class="tex-math">L_3,L_4</span> 的交点分别为 <span class="tex-math tex-display">\frac{1}{19}(19,-3,-3)\ \text{和}\ \frac{1}{19}(17,3,-9)</span> 这两点间的距离为 <span class="tex-math">\dfrac{2}{19}\sqrt{19}</span>. 因此，也可以通过计算两点间的距离得到异面直线之间的距离.</p>
<p>将 <span class="tex-math">M_1(1,1,1)</span>，<span class="tex-math">M_2(2,2,1)</span> 分别代入第二族直母线族（3）中可得到同一条直母线 <span class="tex-math">\begin{cases}1-z=0\\ x-y=0\end{cases}</span>，即 <span class="tex-math">M_1,M_2</span> 位于同一条直母线上. 因此，只需考虑 <span class="tex-math">L_3,L_4</span> 的情形.</p>
</div>

## 三、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\dim V_1=m</span>，<span class="tex-math">\dim V_2=n</span>，<span class="tex-math">m,n&gt;0</span>. 分别取 <span class="tex-math">V_1</span> 和 <span class="tex-math">V_2</span> 的各一组标准正交基，它们合起来是 <span class="tex-math">V</span> 的一组基. <span class="tex-math">\varphi</span> 在这组基下的矩阵形如 <span class="tex-math tex-display">A=\begin{pmatrix}I_m &amp; B\\ C &amp; I_n\end{pmatrix}</span> 其中 <span class="tex-math">B</span> 和 <span class="tex-math">C</span> 分别是 <span class="tex-math">p_1\big|_{V_2}:V_2\to V_1</span> 和 <span class="tex-math">p_2\big|_{V_1}:V_1\to V_2</span> 的矩阵，对于 <span class="tex-math tex-display">v_1\in V_1\ \text{和}\ v_2\in V_2,\quad v_1-p_2v_1\in V_2^{\perp}</span> 故 <span class="tex-math">\langle p_2v_1,v_2\rangle=\langle v_1,v_2\rangle</span>. 同理 <span class="tex-math">\langle v_1,p_1v_2\rangle=\langle v_1,v_2\rangle</span>.</p>
<p>由 <span class="tex-math">\langle p_2v_1,v_2\rangle=\langle v_1,p_1v_2\rangle</span>，得 <span class="tex-math">C=B^T</span>. 从而 <span class="tex-math">CB=B^TB</span> 为半正定矩阵，它就是 <span class="tex-math">p_2p_1\big|_{V_2}:V_2\to V_2</span> 的矩阵.</p>
<p>设 <span class="tex-math">\lambda</span> 为 <span class="tex-math">p_2p_1\big|_{V_2}</span> 的一个特征值，<span class="tex-math">v_2\in V_2</span> 是相应的特征向量，则 <span class="tex-math">\lambda\ge0</span>. 由于 <span class="tex-math">v_2\notin V_1</span>，则有 <span class="tex-math">\left\|p_1v_2\right\|&lt;\left\|v_2\right\|</span>，所以 <span class="tex-math tex-display">0\le\lambda\left\|v_2\right\|^2=\langle p_2p_1v_2,v_2\rangle=\langle p_1v_2,p_1v_2\rangle=\left\|p_1v_2\right\|^2&lt;\left\|v_2\right\|^2,</span> 故 <span class="tex-math">0\le\lambda&lt;1</span>.</p>
<p>由于 <span class="tex-math">\varphi</span> 在 <span class="tex-math">V</span> 的一组基下的矩阵为 <span class="tex-math">A</span>，所以 <span class="tex-math tex-display">\det\varphi=\det A=\det\begin{pmatrix}I_m &amp; B\\ C &amp; I_n\end{pmatrix}=\det\left(I_n-CB\right)=\prod_{\lambda}(1-\lambda),</span> 这里 <span class="tex-math">\lambda</span> 取遍矩阵 <span class="tex-math">CB</span> 的所有特征值（记重数）. 由于 <span class="tex-math">CB</span> 的特征值即 <span class="tex-math">p_2p_1\big|_{V_2}</span> 的特征值，故对 <span class="tex-math">CB</span> 的每个特征值 <span class="tex-math">\lambda</span>，有 <span class="tex-math">0\le\lambda&lt;1</span>，从而 <span class="tex-math">0&lt;\det\varphi\le1</span>.</p>
<p>特别地，<span class="tex-math">\det\varphi=1</span> 当且仅当对 <span class="tex-math">CB</span> 的每个特征值 <span class="tex-math">\lambda</span>，均有 <span class="tex-math">\lambda=0</span>，这也等价于 <span class="tex-math tex-display">CB=B^TB=0,\ \text{即}\ B=C=0</span> 所以 <span class="tex-math">\det\varphi=1</span> 的充要条件是 <span class="tex-math">V_1</span> 与 <span class="tex-math">V_2</span> 正交.</p>
</div>

## 四、（本题 20 分）

<div class="exam-body" v-pre>
<p>1、记 <span class="tex-math">g(x)=x^3-3x</span>，那么 <span class="tex-math">g</span> 是奇函数，且 <span class="tex-math">g'(x)=3\left(x^2-1\right)</span>，于是 <span class="tex-math">g</span> 具有如下性质：</p>
<p>（1）在 <span class="tex-math">(-\infty,-1]</span> 和 <span class="tex-math">[1,+\infty)</span> 上严格单调上升，在 <span class="tex-math">[-1,1]</span> 上严格单调下降.</p>
<p>（2）<span class="tex-math">x=-1</span> 是极大值点，极大值为 <span class="tex-math">2</span>；<span class="tex-math">x=1</span> 是极小值点，极小值为 <span class="tex-math">-2</span>.</p>
<p>（3）记 <span class="tex-math">g_1=g\big|_{[-2,-1]}</span>，<span class="tex-math">g_2=g\big|_{[-1,1]}</span>，<span class="tex-math">g_1=g\big|_{[1,2]}</span>（原文如此）. 根据以上性质，<span class="tex-math">g_1,g_2,g_3</span> 分别在其定义的闭区间上严格单调，且值域均为 <span class="tex-math">[-2,2]</span>. 因此，依次有反函数 <span class="tex-math">\varphi_1,\varphi_2,\varphi_3</span>，以 <span class="tex-math">[-2,2]</span> 为定义域，依次以 <span class="tex-math">[-2,-1]</span>，<span class="tex-math">[-1,1]</span>，<span class="tex-math">[1,2]</span> 为值域.</p>
<p>由反函数的连续性得 <span class="tex-math">\varphi_1,\varphi_2,\varphi_3</span> 均为 <span class="tex-math">[-2,2]</span> 上的连续函数，而 <span class="tex-math">g_1,g_2,g_3</span> 依次在 <span class="tex-math">(-2,-1)</span>，<span class="tex-math">(-1,1)</span>，<span class="tex-math">(1,2)</span> 内连续可导，且导数不等于零. 因此，它们的反函数 <span class="tex-math">\varphi_1,\varphi_2,\varphi_3</span> 在 <span class="tex-math">(-2,2)</span> 内连续可微. 另一方面，注意到 <span class="tex-math">g</span> 为奇函数以及 <span class="tex-math">\varphi_1,\varphi_2,\varphi_3</span> 的值域，<span class="tex-math">g_1,g_2,g_3</span> 的定义域，有 <span class="tex-math tex-display">-t=-g_3\left(\varphi_3(t)\right)=-g\left(\varphi_3(t)\right)=g\left(-\varphi_3(t)\right)=g_1\left(-\varphi_3(t)\right),\quad t\in[-2,2],</span> 因此 <span class="tex-math">\varphi_1(-t)=-\varphi_3(t)</span>，<span class="tex-math">t\in[-2,2]</span>. 同理 <span class="tex-math tex-display">-t=-g_2\left(\varphi_2(t)\right)=-g\left(\varphi_2(t)\right)=g\left(-\varphi_2(t)\right)=g_2\left(-\varphi_2(t)\right),\quad t\in[-2,2],</span> 从而 <span class="tex-math">\varphi_2(-t)=-\varphi_2(t)</span>，<span class="tex-math">t\in[-2,2]</span>.</p>
<p>2、根据韦达定理，有 <span class="tex-math">\varphi_1(t)+\varphi_2(t)+\varphi_3(t)=0</span>，<span class="tex-math">\forall t\in[-2,2]</span>，从而 <span class="tex-math tex-display">\varphi_1'(t)+\varphi_2'(t)+\varphi_3'(t)=0,\quad \forall t\in(-2,2),</span> 结合 <span class="tex-math">f</span> 为连续偶函数，得 <span class="tex-math tex-display">\begin{align*}
&amp;2\int_1^2 f\left(x^3-3x\right)\,\mathrm{d}x-2\int_0^1 f\left(x^3-3x\right)\,\mathrm{d}x\\
={}&amp;\int_{-2}^{-1} f\left(x^3-3x\right)\,\mathrm{d}x-\int_{-1}^{1} f\left(x^3-3x\right)\,\mathrm{d}x+\int_1^2 f\left(x^3-3x\right)\,\mathrm{d}x\\
={}&amp;\int_{-2}^{2} f(t)\varphi_1'(t)\,\mathrm{d}t+\int_{-2}^{2} f(t)\varphi_2'(t)\,\mathrm{d}t+\int_{-2}^{2} f(t)\varphi_3'(t)\,\mathrm{d}t=0
\end{align*}</span> 从而结论成立.</p>
</div>

## 五、（本题 10 分）

<div class="exam-body" v-pre>
<p>对 <span class="tex-math">0&lt;\varepsilon&lt;\dfrac12</span> 和 <span class="tex-math">N\ge1</span>，设 <span class="tex-math tex-display">A_N(\varepsilon)=\left\{x\in E:\left|\frac{1}{N}\sum_{n=1}^{N}f_n(x)\right|\ge\varepsilon\right\}</span> 由于 <span class="tex-math">\displaystyle\int_E\left|\frac{1}{N}\sum_{n=1}^{N}f_n(x)\right|^2\,\mathrm{d}m\ge\varepsilon^2\cdot m\left(A_N(\varepsilon)\right)</span>，由题设有 <span class="tex-math">\displaystyle\sum_{N=1}^{\infty}\frac{m\left(A_N(\varepsilon)\right)}{N}&lt;+\infty</span>. 设 <span class="tex-math tex-display">N_1=1,\ N_{k+1}=\left[\frac{N_k}{1-\varepsilon}\right]+1,\quad \forall k\ge1 \tag{1}</span> 又设 <span class="tex-math">m_k</span> 是满足 <span class="tex-math">N_k\le m_k&lt;N_{k+1}</span> 的正整数，且 <span class="tex-math tex-display">\frac{m\left(A_{m_k}(\varepsilon)\right)}{m_k}=\min_{N_k\le N&lt;N_{k+1}}\frac{m\left(A_N(\varepsilon)\right)}{N}</span> 于是 <span class="tex-math tex-display">\sum_{N_k\le N&lt;N_{k+1}}\frac{m\left(A_N(\varepsilon)\right)}{N}\ge\left(N_{k+1}-N_k\right)\frac{m\left(A_{m_k}(\varepsilon)\right)}{m_k}\ge\varepsilon\cdot m\left(A_{m_k}(\varepsilon)\right),</span> 从而，有 <span class="tex-math tex-display">\sum_{k=1}^{\infty}m\left(A_{m_k}(\varepsilon)\right)&lt;+\infty \tag{2}</span> 令 <span class="tex-math">\displaystyle A(\varepsilon)=\varlimsup_{k\to\infty}A_{m_k}(\varepsilon)=\bigcap_{N=1}^{\infty}\bigcup_{k=N}^{\infty}A_{m_k}(\varepsilon)\subset\bigcup_{k=N}^{\infty}A_{m_k}(\varepsilon)</span>，<span class="tex-math">\forall N\ge1</span>. <span class="tex-math tex-display">\Rightarrow m(A(\varepsilon))\le\sum_{k=N}^{\infty}m\left(A_{m_k}(\varepsilon)\right)\overset{(2)}{\Rightarrow}m(A(\varepsilon))=0.</span> 即对 <span class="tex-math">\mathcal{L}-</span> a.e.，<span class="tex-math">x\in E</span> 及充分大的 <span class="tex-math">k</span>，有 <span class="tex-math tex-display">\left|\frac{1}{m_k}\sum_{n=1}^{m_k}f_n(x)\right|&lt;\varepsilon \tag{3}</span> 又 <span class="tex-math">\left\{f_n(x)\right\}_{n\ge1}</span> 在 <span class="tex-math">E</span> 上一致有界，即 <span class="tex-math tex-display">\exists c&gt;0,\forall x\in E,\forall n\ge1,\left|f_n(x)\right|\le c.\ \forall x\in E,N\ge1.</span> 设 <span class="tex-math">k</span> 是唯一满足 <span class="tex-math">N_k\le N&lt;N_{k+1}</span> 的正整数（其中 <span class="tex-math">N_k</span> 由（1）确定）， <span class="tex-math tex-display">\begin{align*}
&amp;\left|\frac{1}{N}\sum_{n=1}^{N}f_n(x)-\frac{1}{m_k}\sum_{n=1}^{m_k}f_n(x)\right|\\
={}&amp;\left|\frac{1}{N}\left(\sum_{n=1}^{N}f_n(x)-\sum_{n=1}^{m_k}f_n(x)\right)+\left(\frac{1}{N}-\frac{1}{m_k}\right)\sum_{n=1}^{m_k}f_n(x)\right|\\
\le{}&amp;2c\frac{N_{k+1}-N_k}{N_k}\le2c\frac{1}{N_k}\left(\frac{N_k}{1-\varepsilon}+1-N_k\right)=\frac{2c\varepsilon}{1-\varepsilon}+\frac{2c}{N_k}
\end{align*}</span> 当 <span class="tex-math">N</span> 充分大时，当然有 <span class="tex-math">k</span> 充分大，此时 <span class="tex-math">\dfrac{2c\varepsilon}{1-\varepsilon}+\dfrac{2c}{N_k}\le5c\varepsilon</span> 及（3），即对 <span class="tex-math">\mathcal{L}-</span> a.e.，<span class="tex-math">x\in E</span>，有 <span class="tex-math">\left|\dfrac{1}{N}\displaystyle\sum_{n=1}^{N}f_n(x)\right|&lt;(1+5c)\varepsilon</span>，故 <span class="tex-math tex-display">\lim_{N\to\infty}\frac{1}{N}\sum_{n=1}^{N}f_n(x)=0,\quad \mathcal{L}-a.e.,x\in E.</span></p>
</div>

## 六、（本题 10 分）

<div class="exam-body" v-pre>
<p>用 <span class="tex-math">z_i\ (1\le i\le n)</span> 表示 <span class="tex-math">F(z)</span> 在圆 <span class="tex-math">|z|\le R/3</span> 内的零点，令 <span class="tex-math tex-display">g(z)=\frac{f(z)}{\displaystyle\prod_{i=1}^{n}\left(1-\frac{z}{z_i}\right)},</span> 则 <span class="tex-math">g(z)</span> 在 <span class="tex-math">|z|\le R</span> 内解析. 因为在 <span class="tex-math">|z|=R</span> 上，对 <span class="tex-math">i=1,2,\cdots,n</span> 都有 <span class="tex-math">\left|\dfrac{z}{z_i}\right|\ge3</span>，于是在 <span class="tex-math">|z|=R</span> 上， <span class="tex-math tex-display">\left|g\left(R\mathrm{e}^{i\theta}\right)\right|\le\frac{M}{\displaystyle\prod_{i=1}^{n}(3-1)}=2^{-n}M</span> 从而在 <span class="tex-math">|z|&lt;R</span> 内，有 <span class="tex-math">|g(z)|\le2^{-n}M</span>. 特别地 <span class="tex-math">|g(0)|\le2^{-n}M</span>. 又 <span class="tex-math">g(0)=f(0)</span>，所以 <span class="tex-math">|f(0)|\le2^{-n}M</span>，即 <span class="tex-math">2^n|f(0)|\le M</span>，对上式两边取对数，得 <span class="tex-math tex-display">n\le\frac{1}{\ln2}\ln\frac{M}{|f(0)|}.</span></p>
</div>

## 七、（本题 10 分）

<div class="exam-body" v-pre>
<p>对于素数 <span class="tex-math">p</span>，用 <span class="tex-math">n_p(G)</span> 表示有限群 <span class="tex-math">G</span> 的 Sylow <span class="tex-math">p-</span>子群个数.</p>
<p><strong>反证法</strong>：设 <span class="tex-math">G</span> 为 <span class="tex-math">180</span> 阶单群，由 <span class="tex-math">180=2^2\cdot3^2\cdot5</span> 和 Sylow 定理，有 <span class="tex-math tex-display">n_3(G)&gt;1,\ n_3(G)\mid20,\ \text{且}\ n_3(G)\equiv1\ (\mathrm{mod}\ 3)</span> 故 <span class="tex-math">n_3(G)=4</span> 或 <span class="tex-math">n_3(G)=10</span>.</p>
<p>若 <span class="tex-math">n_3(G)=4</span>，考虑 <span class="tex-math">G</span> 在它的 Sylow <span class="tex-math">3-</span>子群集合上的共轭作用，由此得到 <span class="tex-math">G</span> 到对称群 <span class="tex-math">S_4</span> 的一个同态，由 <span class="tex-math">G</span> 为单群知这个同态的核只含有单位元，即此同态为单同态，从而 <span class="tex-math">180=|G|\le\left|S_4\right|=24</span>，矛盾，故 <span class="tex-math">n_3(G)=10</span>.</p>
<p>断言 <span class="tex-math">G</span> 的任意两个不同的 Sylow <span class="tex-math">3-</span>子群的交平凡. 若否，设有 <span class="tex-math">G</span> 的两个不同的 Sylow <span class="tex-math">3-</span>子群 <span class="tex-math">S,T</span>，使得 <span class="tex-math">D=S\cap T\ne\{e\}</span>. 由于 <span class="tex-math">S</span> 和 <span class="tex-math">T</span> 都是 <span class="tex-math">9</span> 阶群，它们为交换群，从而 <span class="tex-math">D</span> 为 <span class="tex-math">3</span> 阶群且 <span class="tex-math">D\trianglelefteq S</span>，<span class="tex-math">T</span>. 记 <span class="tex-math tex-display">N=N_G(D)=\left\{g\in G\mid D^g=D\right\}</span> 为 <span class="tex-math">D</span> 在 <span class="tex-math">G</span> 中的正规化子，则有 <span class="tex-math">S,T\le N</span>，这样 <span class="tex-math">S</span> 和 <span class="tex-math">T</span> 都是群 <span class="tex-math">N</span> 的 Sylow <span class="tex-math">3-</span>子群，从而 <span class="tex-math">N</span> 的 Sylow <span class="tex-math">3-</span>子群个数 <span class="tex-math">n_3(N)&gt;1</span>. 由 Sylow 定理，<span class="tex-math">n_3(N)\mid[N:S]</span>（这里 <span class="tex-math">[N:S]</span> 表示 <span class="tex-math">S</span> 在 <span class="tex-math">N</span> 中的指数）和 <span class="tex-math">n_3(N)\equiv1\ (\mathrm{mod}\ 3)</span>，故 <span class="tex-math">n_3(N)\ge4</span> 且与 <span class="tex-math">3</span> 互素. 由 <span class="tex-math">n_3(N)\mid|N|</span> 和 <span class="tex-math">|S|\mid|N|</span>，有 <span class="tex-math">|N|\ge36</span>，进而 <span class="tex-math">[G:N]\le5</span>. 考虑 <span class="tex-math">G</span> 在 <span class="tex-math">N</span> 的左陪集集合上的左乘作用，得到 <span class="tex-math">G</span> 同构于 <span class="tex-math">S_{[G:N]}</span> 的一个子群，但是 <span class="tex-math tex-display">|G|=180&gt;5!\ge\left|S_{[G:N]}\right|</span> 故矛盾.</p>
<p>下面再看 <span class="tex-math">G</span> 的 Sylow <span class="tex-math">5-</span>子群. 由 <span class="tex-math">n_5(G)&gt;1</span>，<span class="tex-math">n_5(G)\mid36</span> 和 <span class="tex-math">n_5(G)\equiv1\ (\mathrm{mod}\ 5)</span> 得到 <span class="tex-math">n_5(G)=6</span> 或者 <span class="tex-math">n_5(G)=36</span>. 由于 <span class="tex-math">G</span> 的 Sylow <span class="tex-math">5-</span>子群为 <span class="tex-math">5</span> 阶群，故 <span class="tex-math">G</span> 的任两个不同的 Sylow <span class="tex-math">5-</span>子群的交平凡. 若 <span class="tex-math">n_5(G)=36</span>，则 <span class="tex-math">G</span> 的 <span class="tex-math">10</span> 个 Sylow <span class="tex-math">3-</span>子群和 <span class="tex-math">36</span> 个 Sylow <span class="tex-math">5-</span>子群至少包含 <span class="tex-math tex-display">10(9-1)+36(5-1)+1=225&gt;180</span> 个元素，矛盾. 故 <span class="tex-math">n_5(G)=6</span>.</p>
<p>考虑 <span class="tex-math">G</span> 在它的 <span class="tex-math">6</span> 个 Sylow <span class="tex-math">5-</span>子群集合上的共轭作用. 类似于前面的讨论，得到一个 <span class="tex-math">G</span> 到对称群 <span class="tex-math">S_6</span> 的单同态，即 <span class="tex-math">G</span> 同构于 <span class="tex-math">S_6</span> 的一个子群. 不妨设 <span class="tex-math">G\le S_6</span>，若 <span class="tex-math">G</span> 中有奇置换，则 <span class="tex-math tex-display">1&lt;\left[G:G\cap A_6\right]=\left[GA_6:A_6\right]\le\left[S_6:A_6\right]=2</span> 即 <span class="tex-math">G\cap A_6</span> 是 <span class="tex-math">G</span> 的指数为 <span class="tex-math">2</span> 的子群，从而 <span class="tex-math">G\cap A_6</span> 是 <span class="tex-math">G</span> 的非平凡正规子群，与 <span class="tex-math">G</span> 为单群矛盾，所以 <span class="tex-math">G\le A_6</span>. 又由 <span class="tex-math tex-display">\left[A_6:G\right]=\left|A_6\right|/|G|=360/180=2,</span> 得到 <span class="tex-math">G\trianglelefteq A_6</span>，与 <span class="tex-math">A_6</span> 为单群矛盾.</p>
</div>

## 八、（本题 10 分）

<div class="exam-body" v-pre>
<p>1、曲面 <span class="tex-math">S</span> 的第一基本形式满足 <span class="tex-math tex-display">\begin{align*}
(\,\mathrm{d}s)^2&amp;=E(\,\mathrm{d}u)^2+2F\,\mathrm{d}u\,\mathrm{d}v+G(\,\mathrm{d}v)^2\\
&amp;=\frac{1}{E}\left[E\,\mathrm{d}u+F\,\mathrm{d}v+\sqrt{F^2-EG}\,\mathrm{d}v\right]\left[E\,\mathrm{d}u+F\,\mathrm{d}v-\sqrt{F^2-EG}\,\mathrm{d}v\right] \tag{1}
\end{align*}</span> 令 <span class="tex-math">l=EG-F^2</span>，则有 <span class="tex-math">\sqrt{F^2-EG}=i\sqrt{l}</span>，<span class="tex-math">i^2=-1</span>. 于是 <span class="tex-math tex-display">E\,\mathrm{d}u+F\,\mathrm{d}v\pm\sqrt{F^2-EG}\,\mathrm{d}v=E\,\mathrm{d}u+F\,\mathrm{d}v\pm i\sqrt{l}\,\mathrm{d}v,</span> 由常微分方程理论可知，存在一个非零（复的）积分因子 <span class="tex-math">\lambda</span>，使得 <span class="tex-math tex-display">\lambda\left(E\,\mathrm{d}u+F\,\mathrm{d}v+i\sqrt{l}\,\mathrm{d}v\right)</span> 为某个（复的）函数 <span class="tex-math">\mu=u_1+iv_1</span> 的全微分，即有 <span class="tex-math tex-display">\lambda\left(E\,\mathrm{d}u+F\,\mathrm{d}v+i\sqrt{l}\,\mathrm{d}v\right)=\,\mathrm{d}\mu=\,\mathrm{d}u_1+i\,\mathrm{d}v_1 \tag{2}</span> 对方程（3）（原文如此）的两边取共轭，得到 <span class="tex-math tex-display">\bar{\lambda}\left(E\,\mathrm{d}u+F\,\mathrm{d}v-i\sqrt{l}\,\mathrm{d}v\right)=\overline{\,\mathrm{d}\mu}=\,\mathrm{d}u_1-i\,\mathrm{d}v_1 \tag{3}</span> 将 (2)，(3) 代入 (1)，得到 <span class="tex-math tex-display">(\,\mathrm{d}s)^2=h\left(u_1,v_1\right)\left[\left(\,\mathrm{d}u_1\right)^2+\left(\,\mathrm{d}v_1\right)^2\right] \tag{4}</span> 其中，<span class="tex-math">h\left(u_1,v_1\right)=\dfrac{1}{E|\lambda|^2}</span>.</p>
<p>另外，令 <span class="tex-math">\lambda=p+iq</span>，<span class="tex-math">p,q</span> 均为实数，由方程 (2) 得到 <span class="tex-math tex-display">(p+iq)\left(E\,\mathrm{d}u+F\,\mathrm{d}v+i\sqrt{l}\,\mathrm{d}v\right)=\,\mathrm{d}u_1+i\,\mathrm{d}v_1 \tag{5}</span> 由方程 (5) 可得 <span class="tex-math tex-display">\begin{cases}
\,\mathrm{d}u_1=p(E\,\mathrm{d}u+F\,\mathrm{d}v)-q\sqrt{l}\,\mathrm{d}v\\
\,\mathrm{d}v_1=q(E\,\mathrm{d}u+F\,\mathrm{d}v)+p\sqrt{l}\,\mathrm{d}v
\end{cases} \tag{6}</span> 由方程组 (6)，该变换的雅可比行列式满足 <span class="tex-math tex-display">\frac{\partial\left(u_1,v_1\right)}{\partial(u,v)}=\left(p^2+q^2\right)E\sqrt{l}&gt;0.</span> 于是 <span class="tex-math">\left(u_1,v_1\right)</span> 是一组新的参数.</p>
<p>2、<strong>【思路一】</strong>对于曲面 <span class="tex-math tex-display">S:r=r(u,v),\ (\,\mathrm{d}s)^2=h(u,v)\left[(\,\mathrm{d}u)^2+(\,\mathrm{d}v)^2\right],</span> 注意到 <span class="tex-math">r_u\cdot r_u=E=G=r_v\cdot r_v=h(u,v)</span>，<span class="tex-math">F=r_u\cdot r_v=r_v\cdot r_u=0</span>，于是有 <span class="tex-math tex-display">r_{uu}\cdot r_v+r_u\cdot r_{uv}=0,\quad r_{uv}\cdot r_v+r_u\cdot r_{vv}=0</span> 将 <span class="tex-math">r_u,r_v</span> 单位化，定义 <span class="tex-math tex-display">e_1=\frac{r_u}{\left|r_u\right|}=\frac{r_u}{\sqrt{E}}=\frac{r_u}{\sqrt{h}},\ e_2=\frac{r_v}{\left|r_v\right|}=\frac{r_v}{\sqrt{G}}=\frac{r_v}{\sqrt{h}},\ n=r_u\times r_v \tag{7}</span> 于是，<span class="tex-math">e_1,e_2,n</span> 构成 <span class="tex-math">\mathbb{R}^3</span> 的标准正交基. 因此 <span class="tex-math">r_{uu},r_{uv},r_{vv}</span> 可由该基表示. 例如，设 <span class="tex-math tex-display">r_{uu}=ae_1+be_2+cn \tag{8}</span> 可以获得 <span class="tex-math tex-display">a=r_{uu}\cdot e_1=\frac{1}{2\sqrt{h}}\frac{\partial h}{\partial u},\ b=r_{uu}\cdot e_2=-\frac{1}{2\sqrt{h}}\frac{\partial h}{\partial v},\ c=r_{uu}\cdot n=L,</span> 即得到 <span class="tex-math tex-display">r_{uu}=\frac{1}{2\sqrt{h}}\frac{\partial h}{\partial u}e_1-\frac{1}{2\sqrt{h}}\frac{\partial h}{\partial v}e_2+Ln \tag{9}</span> 类似地，可以求得 <span class="tex-math tex-display">\begin{align*}
r_{uv}&amp;=\frac{1}{2\sqrt{h}}\frac{\partial h}{\partial v}e_1+\frac{1}{2\sqrt{h}}\frac{\partial h}{\partial u}e_2+Mn \qquad\text{(10)}\\
r_{vv}&amp;=-\frac{1}{2\sqrt{h}}\frac{\partial h}{\partial u}e_1+\frac{1}{2\sqrt{h}}\frac{\partial h}{\partial v}e_2+Nn \qquad\text{(11)}
\end{align*}</span> <span class="tex-math">r_{uu},r_{uv},r_{vv}</span> 在上述标准正交基下的坐标表示为 <span class="tex-math tex-display">\begin{cases}
r_{uu}=\left(\dfrac{1}{2\sqrt{h}}\dfrac{\partial h}{\partial u},-\dfrac{1}{2\sqrt{h}}\dfrac{\partial h}{\partial v},L\right)\\[3mm]
r_{uv}=\left(\dfrac{1}{2\sqrt{h}}\dfrac{\partial h}{\partial v},\dfrac{1}{2\sqrt{h}}\dfrac{\partial h}{\partial u},M\right)\\[3mm]
r_{vv}=\left(-\dfrac{1}{2\sqrt{h}}\dfrac{\partial h}{\partial u},\dfrac{1}{2\sqrt{h}}\dfrac{\partial h}{\partial v},N\right)
\end{cases} \tag{12}</span> 其中，<span class="tex-math">M=r_{uv}\cdot n</span>，<span class="tex-math">N=r_{vv}\cdot n</span>. 注意到 <span class="tex-math">\dfrac12\dfrac{\partial h}{\partial u}=r_{vu}\cdot r_v</span>，得 <span class="tex-math tex-display">\frac12\frac{\partial^2h}{\partial u^2}=r_{vuu}\cdot r_v+r_{vu}\cdot r_{vu}=\frac{\partial}{\partial v}\left(r_{uu}\cdot r_v\right)-r_{uu}\cdot r_{vv}+r_{vu}\cdot r_{vu} \tag{13}</span> 利用 (8)-(12)，得到 <span class="tex-math tex-display">\begin{gather*}
r_{uu}\cdot r_v=-\frac12\frac{\partial h}{\partial v},\quad \frac{\partial}{\partial v}\left(r_{uu}\cdot r_v\right)=-\frac12\frac{\partial h}{\partial v^2}\text{（原文如此）} \qquad\text{(14)}\\
r_{uu}\cdot r_{vv}=-\frac14\left[\left(\frac{\partial h}{\partial u}\right)^2+\left(\frac{\partial h}{\partial v}\right)^2\right]+LN,\quad r_{vu}\cdot r_{vu}=\frac14\left[\left(\frac{\partial h}{\partial u}\right)^2+\left(\frac{\partial h}{\partial v}\right)^2\right]+M^2 \qquad\text{(15)}
\end{gather*}</span> 将 (14)，(15) 代入 (13) 得到 <span class="tex-math tex-display">\frac12\frac{\partial^2h}{\partial u^2}=-\frac12\frac{\partial^2h}{\partial v^2}+\frac{1}{2h}\left[\left(\frac{\partial h}{\partial u}\right)^2+\left(\frac{\partial h}{\partial v}\right)^2\right]+M^2-LN,</span> 或者 <span class="tex-math tex-display">\frac12\Delta h=\frac12\frac{\partial^2h}{\partial u^2}+\frac12\frac{\partial^2h}{\partial v^2}=\frac{1}{2h}\left[\left(\frac{\partial h}{\partial u}\right)^2+\left(\frac{\partial h}{\partial v}\right)^2\right]+M^2-LN \tag{16}</span> 注意到 <span class="tex-math tex-display">\Delta\log h=-\frac{1}{h^2}\left[\left(\frac{\partial h}{\partial u}\right)^2+\left(\frac{\partial h}{\partial v}\right)^2\right]+\frac1h\Delta h \tag{17}</span> 结合 (16) 与 (17)，由高斯曲率满足的公式，得到 <span class="tex-math tex-display">K=\frac{LN-M^2}{EG-F^2}=-\frac{1}{2h}\Delta\log h.</span></p>
<p><strong>【思路二】</strong>当曲面 <span class="tex-math">S</span> 的第一基本形式满足 <span class="tex-math">(\,\mathrm{d}s)^2=E(\,\mathrm{d}u)^2+G(\,\mathrm{d}v)^2</span> 时，可以看出 <span class="tex-math">F=0</span>，根据曲率张量的定义可以证明 <span class="tex-math tex-display">R_{1212}=\sqrt{EG}\left[\frac{\partial}{\partial v}\left(\frac{\frac{\partial\sqrt{E}}{\partial v}}{\sqrt{G}}\right)+\frac{\partial}{\partial u}\left(\frac{\frac{\partial\sqrt{G}}{\partial u}}{\sqrt{E}}\right)\right] \tag{18}</span> 由 (18) 以及高斯曲率的定义，得到 <span class="tex-math tex-display">K=-\frac{R_{1212}}{g_{11}g_{22}-g_{12}^2}=-\frac{R_{1212}}{EG-F^2}=-\frac{1}{\sqrt{EG}}\left[\frac{\partial}{\partial v}\left(\frac{\frac{\partial\sqrt{E}}{\partial v}}{\sqrt{G}}\right)+\frac{\partial}{\partial u}\left(\frac{\frac{\partial\sqrt{G}}{\partial u}}{\sqrt{E}}\right)\right] \tag{19}</span> 其中 <span class="tex-math">g_{11}=E</span>，<span class="tex-math">g_{12}=F</span>，<span class="tex-math">g_{22}=G</span>，既然 <span class="tex-math">E=G=h</span>，<span class="tex-math">F=0</span>，经计算可得 <span class="tex-math tex-display">\frac{\partial}{\partial v}\left(\frac{\frac{\partial\sqrt{E}}{\partial v}}{\sqrt{G}}\right)+\frac{\partial}{\partial u}\left(\frac{\frac{\partial\sqrt{G}}{\partial u}}{\sqrt{E}}\right)=\frac12\Delta\log h \tag{20}</span> 将 (20) 代入 (19)，得到 <span class="tex-math">K=-\dfrac{1}{2h}\Delta\log h</span>.</p>
</div>

## 九、（本题 10 分）

<div class="exam-body" v-pre>
<p>1、由于 <span class="tex-math">\displaystyle\frac1n\sum_{i=1}^{n}\left(X_i-EX_i\right)\xrightarrow{P}0</span>，所以对任意 <span class="tex-math">\varepsilon&gt;0</span>， <span class="tex-math tex-display">P\left(\left|\frac1n\sum_{i=1}^{n}\left(X_i-EX_i\right)\right|\ge\varepsilon\right)\to0,</span> 于是 <span class="tex-math tex-display">P\left(\left|\frac1n\sum_{i=1}^{n}\left(X_i-EX_i\right)\right|\ge\varepsilon\right)=1-P\left(\frac{\left|\displaystyle\sum_{i=1}^{n}\left(X_i-EX_i\right)\right|}{\sqrt{\displaystyle\sum_{k=1}^{n}\mathrm{Var}\left(X_k\right)}}&lt;\frac{n\varepsilon}{\sqrt{\displaystyle\sum_{k=1}^{n}\mathrm{Var}\left(X_k\right)}}\right)\to0</span> 由 <span class="tex-math">\dfrac{\sum_{i=1}^{n}\left(X_i-EX_i\right)}{\sqrt{\sum_{k=1}^{n}\mathrm{Var}\left(X_k\right)}}\xrightarrow{d}N(0,1)</span> 得 <span class="tex-math">\dfrac{n\varepsilon}{\sqrt{\sum_{k=1}^{n}\mathrm{Var}\left(X_k\right)}}\to\infty</span>，故有 <span class="tex-math tex-display">\lim_{n\to\infty}\frac{1}{n^2}\sum_{k=1}^{n}\mathrm{Var}\left(X_k\right)=0.</span></p>
<p>2、记 <span class="tex-math">Y_{ni}=X_iI\left(\left|X_i\right|\le n\right)</span>，则 <span class="tex-math tex-display">\frac1n\sum_{i=1}^{n}X_i-\mu_n=\frac1n\sum_{i=1}^{n}\left(Y_{ni}-\mu_n\right)+\frac1n\sum_{i=1}^{n}X_iI\left(\left|X_i\right|&gt;n\right),</span> 对任意 <span class="tex-math">\varepsilon&gt;0</span>， <span class="tex-math tex-display">P\left(\left|\frac1n\sum_{i=1}^{n}X_iI\left(\left|X_i\right|&gt;n\right)\right|\ge\varepsilon\right)\le\sum_{i=1}^{n}P\left(\left|X_i\right|&gt;n\right)=nP\left(\left|X_1\right|&gt;n\right)\to0,</span> 所以 <span class="tex-math">\displaystyle\frac1n\sum_{i=1}^{n}X_iI\left(\left|X_i\right|&gt;n\right)\xrightarrow{P}0</span>. 于是证明 <span class="tex-math">\displaystyle\frac1n\sum_{i=1}^{n}X_i-\mu_n\xrightarrow{P}0</span>，只需证明 <span class="tex-math tex-display">P\left(\left|\frac1n\sum_{i=1}^{n}\left(Y_{ni}-\mu_n\right)\right|\ge\varepsilon\right)\to0.</span> 事实上 <span class="tex-math tex-display">P\left(\left|\frac1n\sum_{i=1}^{n}\left(Y_{ni}-\mu_n\right)\right|\ge\varepsilon\right)=P\left(\left|\frac1n\sum_{i=1}^{n}\left(Y_{ni}-EY_{ni}\right)\right|\ge\varepsilon\right)\le\frac{\mathrm{Var}\left(Y_{n1}\right)}{n\varepsilon^2}\le\frac{EY_{n1}^2}{n\varepsilon^2}.</span> <strong>【方法一】</strong>：应用分步积分法，得 <span class="tex-math tex-display">\begin{align*}
\frac{EY_{n1}^2}{n}&amp;=\frac1nE\left[X_1^2I\left(\left|X_1\right|\le n\right)\right]\\
&amp;=\frac1n\int_0^n x^2\,\mathrm{d}P\left(\left|X_1\right|\le x\right)=-\frac1n\int_0^n x^2\,\mathrm{d}P\left(\left|X_1\right|&gt;x\right)\\
&amp;=\frac2n\int_0^n xP\left(\left|X_1\right|&gt;x\right)\,\mathrm{d}x-nP\left(\left|X_1\right|&gt;n\right)\\
&amp;=\frac2n\sum_{k=1}^{n}\int_{k-1}^{k}xP\left(\left|X_1\right|&gt;x\right)\,\mathrm{d}x-nP\left(\left|X_1\right|&gt;n\right)\\
&amp;\le\frac2n\left(1+\sum_{k=2}^{n}kP\left(\left|X_1\right|&gt;k/2\right)\right)-nP\left(\left|X_1\right|&gt;n\right)
\end{align*}</span> 由于 <span class="tex-math">nP\left(\left|X_1\right|&gt;n\right)\to0</span>，所以存在 <span class="tex-math">N</span>，当 <span class="tex-math">k&gt;N</span> 时，<span class="tex-math">kP\left(\left|X_1\right|&gt;k/2\right)&lt;\varepsilon</span>，于是当 <span class="tex-math">n</span> 较大时， <span class="tex-math tex-display">\begin{align*}
&amp;\frac1n\left(1+\sum_{k=2}^{n}kP\left(\left|X_1\right|&gt;k/2\right)\right)\\
={}&amp;\frac1n\left(1+\sum_{k=2}^{N}kP\left(\left|X_1\right|&gt;k/2\right)+\sum_{k=N+1}^{n}kP\left(\left|X_1\right|&gt;k/2\right)\right)&lt;2\varepsilon
\end{align*}</span> 则 <span class="tex-math">\dfrac{EY_{n1}^2}{n}\to0</span>，故 <span class="tex-math">\displaystyle\frac1n\sum_{i=1}^{n}X_i-\mu_n\xrightarrow{P}0</span>.</p>
<p><strong>【方法二】</strong>： <span class="tex-math tex-display">\begin{align*}
\frac{EY_{n1}^2}{n}&amp;=\frac1nE\left[X_1^2I\left(\left|X_1\right|\le n\right)\right]=\frac1n\sum_{j=1}^{n}E\left[X_1^2I\left(j-1&lt;\left|X_1\right|\le j\right)\right]\\
&amp;\le\frac1n\sum_{j=1}^{n}j^2P\left(j-1&lt;\left|X_1\right|\le j\right)=\frac2n\sum_{j=1}^{n}P\left(j-1&lt;\left|X_1\right|\le j\right)\int_0^j x\,\mathrm{d}x\\
&amp;=\frac2n\sum_{j=1}^{n}P\left(j-1&lt;\left|X_1\right|\le j\right)\sum_{k=1}^{j}\int_{k-1}^{k}x\,\mathrm{d}x\\
&amp;\le\frac2n\sum_{j=1}^{n}P\left(j-1&lt;\left|X_1\right|\le j\right)\sum_{k=1}^{j}k=\frac2n\sum_{k=1}^{n}k\sum_{j=k}^{n}P\left(j-1&lt;\left|X_1\right|\le j\right)\\
&amp;\le\frac2n\sum_{k=1}^{n}kP\left(\left|X_1\right|&gt;k-1\right)\le\frac2n\left(1+\sum_{k=2}^{n}kP\left(\left|X_1\right|&gt;k/2\right)\right)
\end{align*}</span> 由于 <span class="tex-math">nP\left(\left|X_1\right|&gt;n\right)\to0</span>，所以存在 <span class="tex-math">N</span>，当 <span class="tex-math">k&gt;N</span> 时，<span class="tex-math">kP\left(\left|X_1\right|&gt;k/2\right)&lt;\varepsilon</span>，于是当 <span class="tex-math">n</span> 较大时， <span class="tex-math tex-display">\begin{align*}
&amp;\frac1n\left(1+\sum_{k=2}^{n}kP\left(\left|X_1\right|&gt;k/2\right)\right)\\
={}&amp;\frac1n\left(1+\sum_{k=2}^{N}kP\left(\left|X_1\right|&gt;k/2\right)+\sum_{k=N+1}^{n}kP\left(\left|X_1\right|&gt;k/2\right)\right)&lt;2\varepsilon
\end{align*}</span> 则 <span class="tex-math">\dfrac{EY_{n1}^2}{n}\to0</span>，故 <span class="tex-math">\displaystyle\frac1n\sum_{i=1}^{n}X_i-\mu_n\xrightarrow{P}0</span>.</p>
</div>

## 十、（本题 10 分）

<div class="exam-body" v-pre>
<p>线性方程组 <span class="tex-math">Ax=b</span> 的 Gauss-Seidel 迭代格式可写为 <span class="tex-math tex-display">x_{k+1}=(D-L)^{-1}L^Tx_k+(D-L)^{-1}b,</span> 其中 <span class="tex-math">A=D-L-L^T</span>，<span class="tex-math">D=\operatorname{diag}\left(a_{11},a_{22},\cdots,a_{nn}\right)</span>， <span class="tex-math tex-display">L=\begin{pmatrix}
0 &amp; &amp; &amp; &amp; \\
-a_{21} &amp; 0 &amp; &amp; &amp; \\
-a_{31} &amp; -a_{32} &amp; 0 &amp; &amp; \\
\vdots &amp; \vdots &amp; \ddots &amp; \ddots &amp; \\
-a_{n1} &amp; -a_{n2} &amp; \cdots &amp; -a_{n,n-1} &amp; 0
\end{pmatrix}</span> 将 Gauss-Seidel 格式改写为 <span class="tex-math tex-display">(D-L)x_{k+1}=L^Tx_k+b.</span> 对任意初始值 <span class="tex-math">x_0</span>，<span class="tex-math">Ax=b</span> 的 Gauss-Seidel 迭代法都收敛，设其解收敛到 <span class="tex-math">x^*</span>，记 <span class="tex-math tex-display">y_k=x_k-x^*,</span> 则有 <span class="tex-math">(D-L)y_{k+1}=L^Ty_k</span>. 令 <span class="tex-math">\varepsilon_k=y_k-y_{k+1}</span>，注意到 <span class="tex-math">(D-L)=A+L^T</span>，那么 <span class="tex-math">(D-L)\varepsilon_k=Ay_k</span>，<span class="tex-math">Ay_{k+1}=L^T\varepsilon_k</span>. 于是 <span class="tex-math tex-display">\begin{align*}
&amp;y_k^TAy_k-y_{k+1}^TAy_{k+1}=y_k^T(D-L)\varepsilon_k-y_{k+1}^TL^T\varepsilon_k\\
={}&amp;\varepsilon_k^TDy_k-\varepsilon_k^TL^Ty_k-\varepsilon_k^TLy_{k+1}\\
={}&amp;\varepsilon_k^TD\varepsilon_k+\varepsilon_k^T(D-L)y_{k+1}-\varepsilon_k^TL^Ty_k
\end{align*}</span> 又因 <span class="tex-math">(D-L)y_{k+1}=L^Ty_k</span>，所以 <span class="tex-math tex-display">y_k^TAy_k-y_{k+1}^TAy_{k+1}=\varepsilon_k^TD\varepsilon_k</span> 由题设可知 <span class="tex-math">D</span> 是正定的，因此 <span class="tex-math tex-display">y_k^TAy_k&gt;y_{k+1}^TAy_{k+1},\quad k\ge0.</span> 下面采用反证法证明：若 Gauss-Seidel 迭代收敛，则 <span class="tex-math">A</span> 正定.</p>
<p><strong>反证</strong>法：假设 <span class="tex-math">A</span> 不正定，不妨设 <span class="tex-math">b=0</span>. 则可找到一个 <span class="tex-math">x_0\ne0</span>，使得 <span class="tex-math">x_0^TAx_0&lt;0</span>，则 <span class="tex-math">y_0^TAy_0&lt;0</span>. 由 Gauss-Seidel 迭代产生的序列 <span class="tex-math">\left\{y_n\right\}</span> 满足 <span class="tex-math tex-display">0&gt;y_0^TAy_0&gt;y_1^TAy_1&gt;y_2^TAy_2&gt;\cdots&gt;y_n^TAy_n&gt;\cdots</span> 显然该数列不收敛于 <span class="tex-math">0</span>，这与题设矛盾，因此假设不成立，即 <span class="tex-math">A</span> 正定.</p>
</div>
