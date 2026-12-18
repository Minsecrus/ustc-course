---
title: "第 6 届全国大学生数学竞赛初赛（数学类）试卷及参考解答"
---

# 第 6 届全国大学生数学竞赛初赛（数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-06-prelim-math) / [答案](/math/cmc/cmc-06-prelim-math-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-06-prelim-math-with-answers.pdf) · [⬇️ 下载 PDF（84 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-06-prelim-math-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-06-prelim-math/cmc-06-prelim-math.tex) · [🗂️ 原合集（第 6 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 108-110 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、（本题 15 分）

<div class="exam-body" v-pre>
<p>已知空间的两条直线： <span class="tex-math tex-display">l_1:\frac{x-4}{1}=\frac{y-3}{-2}=\frac{z-8}{1},\quad l_2:\frac{x+1}{7}=\frac{y+1}{-6}=\frac{z+1}{1},</span></p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>证明 <span class="tex-math">l_1</span> 和 <span class="tex-math">l_2</span> 异面；</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>求 <span class="tex-math">l_1</span> 和 <span class="tex-math">l_2</span> 公垂线的标准方程；</p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p>求连接 <span class="tex-math">l_1</span> 上任一点和 <span class="tex-math">l_2</span> 上的任一点线段中点的轨迹的一般方程。</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) <span class="tex-math">l_1</span> 上有点 <span class="tex-math">r_1=(4,3,8)</span>，方向向量为 <span class="tex-math">v_1=(1,-2,1)</span>；<span class="tex-math">l_2</span> 上有点 <span class="tex-math">r_2=(-1,-1,-1)</span>，方向向量为 <span class="tex-math">v_2=(7,-6,1)</span>. 又 <span class="tex-math tex-display">(r_1-r_2,v_1,v_2)=\begin{vmatrix}5&amp;4&amp;9\\1&amp;-2&amp;1\\7&amp;-6&amp;1\end{vmatrix}\ne0,</span> 所以 <span class="tex-math">l_1</span> 和 <span class="tex-math">l_2</span> 异面.</p>
<p>(2) <span class="tex-math">l_1</span> 上任一点 <span class="tex-math">P_1=r_1+t_1v_1</span> 与 <span class="tex-math">l_2</span> 上的任一点 <span class="tex-math">P_2=r_2+t_2v_2</span> 的连线的方向向量为 <span class="tex-math tex-display">\overrightarrow{P_1P_2}=r_2-r_1+t_2v_2-t_1v_1=(-5+7t_2-t_1,\,-4-6t_2+2t_1,\,-9+t_2-t_1).</span> 公垂线的方向向量为 <span class="tex-math tex-display">v=v_1\times v_2=\begin{vmatrix}i&amp;j&amp;k\\1&amp;-2&amp;1\\7&amp;-6&amp;1\end{vmatrix}=(4,6,8).</span> 由于 <span class="tex-math">\overrightarrow{P_1P_2}\,/\!/\,v</span>，所以 <span class="tex-math">(-5+7t_2-t_1):(-4-6t_2+2t_1):(-9+t_2-t_1)=4:6:8</span>，得 <span class="tex-math">t_1=-1,\ t_2=0</span>，故 <span class="tex-math">r_2+0v_2=(-1,-1,-1)</span> 在公垂线上，从而公垂线的标准方程为 <span class="tex-math tex-display">\frac{x+1}{4}=\frac{y+1}{6}=\frac{z+1}{8}.</span></p>
<p>(3) <span class="tex-math">P_1=r_1+t_1v_1</span>，<span class="tex-math">P_2=r_2+t_2v_2</span> 的中点为 <span class="tex-math tex-display">\frac12\big(3+t_1+7t_2,\,2-2t_1-6t_2,\,7+t_1+t_2\big).</span> 因此中点的轨迹为一个平面，平面的法向量为 <span class="tex-math">v=v_1\times v_2=(4,6,8)</span>. 又 <span class="tex-math">\dfrac12(3,2,7)</span> 在平面上，故轨迹的方程为 <span class="tex-math">4x+6y+8z-40=0</span>.</p>
</div>

## 二、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f\in C[0,1]</span> 是非负的严格单调增函数。</p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>证明：对任意 <span class="tex-math">n\in\mathbb{N}</span>，存在唯一的 <span class="tex-math">x_n\in[0,1]</span>，使得 <span class="tex-math">\big(f(x_n)\big)^n=\displaystyle\int_0^1\big(f(x)\big)^n\,\mathrm{d}x</span>.</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>证明：<span class="tex-math">\displaystyle\lim_{n\to\infty}x_n=1</span>.</p>
</dd>
</dl>
<p><strong>【解答】</strong> 1) <span class="tex-math">f(0)^n\le\displaystyle\int_0^1\big(f(x)\big)^n\,\mathrm{d}x\le f(1)^n</span>，由连续函数的介值性质得到 <span class="tex-math">x_n</span> 的存在性. 由于 <span class="tex-math">f</span> 是严格单调函数，所以 <span class="tex-math">x_n</span> 是唯一的.</p>
<p>2) 对于任意小的 <span class="tex-math">\varepsilon&gt;0</span>，由于 <span class="tex-math">f</span> 的非负性和单调性， <span class="tex-math tex-display">\big(f(x_n)\big)^n\ge\int_{1-\varepsilon}^1\big(f(1-\varepsilon)\big)^n\,\mathrm{d}x=\varepsilon\big(f(1-\varepsilon)\big)^n,</span> 故 <span class="tex-math">f(x_n)\ge\sqrt[n]{\varepsilon}\,f(1-\varepsilon)</span>，从而 <span class="tex-math">\displaystyle\liminf_{n\to\infty}f(x_n)\ge f(1-\varepsilon)</span>.</p>
<p>由 <span class="tex-math">f</span> 的单调性，<span class="tex-math">\displaystyle\liminf_{n\to\infty}x_n\ge1-\varepsilon</span>. 由 <span class="tex-math">\varepsilon</span> 的任意性，有 <span class="tex-math">\displaystyle\lim_{n\to\infty}x_n=1</span>.</p>
</div>

## 三、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">V</span> 为闭区间 <span class="tex-math">[0,1]</span> 上全体实函数构成的实向量空间，其中向量加法和纯量乘法均为通常的。<span class="tex-math">f_1,\cdots,f_n\in V</span>. 证明以下两条等价：</p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p><span class="tex-math">f_1,\cdots,f_n</span> 线性无关；</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p><span class="tex-math">\exists\,a_1,\cdots,a_n\in[0,1]</span> 使得 <span class="tex-math">\det\big[f_i(a_j)\big]\ne0</span>，<span class="tex-math">\det</span> 为求行列式.</p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="tex-math">2)\Rightarrow1)</span>. 考虑方程 <span class="tex-math">\lambda_1f_1+\cdots+\lambda_nf_n=0</span>. 将 <span class="tex-math">a_1,\cdots,a_n</span> 分别代入，得 <span class="tex-math tex-display">\begin{cases}
\lambda_1f_1(a_1)+\cdots+\lambda_nf_n(a_1)=0,\\
\cdots\cdots\\
\lambda_1f_1(a_n)+\cdots+\lambda_nf_n(a_n)=0.
\end{cases}</span> 注意到上述方程组的系数矩阵为 <span class="tex-math">\big(f_i(a_j)\big)^T</span>，因此 <span class="tex-math">\det\big[f_i(a_j)\big]\ne0</span> 直接知道 <span class="tex-math tex-display">\lambda_1=\cdots=\lambda_n=0.</span></p>
<p><span class="tex-math">1)\Rightarrow2)</span>. 用归纳法. 首先，<span class="tex-math">n=1</span> 时显然成立；</p>
<p>其次，设 <span class="tex-math">n=k</span> 时结论成立，则 <span class="tex-math">n=k+1</span> 时，由 <span class="tex-math">f_1,\cdots,f_{k+1}</span> 线性无关知，<span class="tex-math">f_1,\cdots,f_k</span> 线性无关. 因此 <span class="tex-math">\exists\,a_1,\cdots,a_k\in[0,1]</span> 使得 <span class="tex-math">\det\big[f_i(a_j)\big]_{k\times k}\ne0</span>. 观察函数 <span class="tex-math tex-display">F(x)=\det\begin{pmatrix}
f_1(a_1)&amp;\cdots&amp;f_1(a_k)&amp;f_1(x)\\
\vdots&amp;&amp;\vdots&amp;\vdots\\
f_k(a_1)&amp;\cdots&amp;f_k(a_k)&amp;f_k(x)\\
f_{k+1}(a_1)&amp;\cdots&amp;f_{k+1}(a_k)&amp;f_{k+1}(x)
\end{pmatrix}</span> 按最后一列展开得 <span class="tex-math">F(x)=\lambda_1f_1(x)+\cdots+\lambda_kf_k(x)+\lambda_{k+1}f_{k+1}(x)</span>，其中 <span class="tex-math">\lambda_1,\cdots,\lambda_{k+1}</span> 均为常量. 注意到 <span class="tex-math">\lambda_{k+1}\ne0</span>，由 <span class="tex-math">f_1,\cdots,f_{k+1}</span> 线性无关知 <span class="tex-math">F(x)</span> 不恒为 0，从而 <span class="tex-math">\exists\,a_{k+1}\in[0,1]</span> 使得 <span class="tex-math">F(a_{k+1})\ne0</span>. 亦即 <span class="tex-math">a_1,\cdots,a_{k+1}\in[0,1]</span>，<span class="tex-math">\det\big[f_i(a_j)\big]\ne0</span>. 证毕.</p>
</div>

## 四、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">\mathbb{R}</span> 上有二阶导函数，<span class="tex-math">f(x),f'(x),f''(x)</span> 均大于零，假设存在正数 <span class="tex-math">a,b</span>，使得 <span class="tex-math">f''(x)\le af(x)+bf'(x)</span> 对于一切 <span class="tex-math">x\in\mathbb{R}</span> 成立。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求证：<span class="tex-math">\displaystyle\lim_{x\to-\infty}f'(x)=0</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求证：存在常数 <span class="tex-math">c</span> 使得 <span class="tex-math">f'(x)\le cf(x)</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求使上面不等式成立的最小常数 <span class="tex-math">c</span>.</p>
</dd>
</dl>
<p><strong>【解答】</strong> 由条件知 <span class="tex-math">f,f'</span> 是单调递增的正函数，因此 <span class="tex-math">\displaystyle\lim_{x\to-\infty}f(x),\ \lim_{x\to-\infty}f'(x)</span> 都存在. 根据微分中值定理，对任意的 <span class="tex-math">x</span>，存在 <span class="tex-math">\theta_x\in(0,1)</span> 使得 <span class="tex-math tex-display">f(x+1)-f(x)=f'(x+\theta_x)&gt;f'(x)&gt;0.</span> 上式左边当 <span class="tex-math">x\to-\infty</span> 时极限为 0，因而 <span class="tex-math">\displaystyle\lim_{x\to-\infty}f'(x)=0</span>.</p>
<p>设 <span class="tex-math">c=\dfrac{b+\sqrt{b^2+4a}}{2}</span>，则 <span class="tex-math">c&gt;b&gt;0</span>，且 <span class="tex-math">\dfrac{a}{b-c}=-c</span>.</p>
<p>于是根据条件有 <span class="tex-math tex-display">f''(x)-cf'(x)\le(b-c)f'(x)+af(x)=(b-c)\big(f'(x)-cf(x)\big).</span> 这说明函数 <span class="tex-math">\mathrm{e}^{-(b-c)x}\big(f'(x)-cf(x)\big)</span> 是单调递减的. 注意到该函数当 <span class="tex-math">x\to-\infty</span> 时极限为 0，因此 <span class="tex-math">f'(x)-cf(x)\le0</span>，即 <span class="tex-math">f'(x)\le cf(x)</span>.</p>
<p>常数 <span class="tex-math">c</span> 是最佳的，这是因为对函数 <span class="tex-math">f(x)=\mathrm{e}^{cx}</span> 有 <span class="tex-math">f''(x)=af(x)+bf'(x)</span>.</p>
</div>

## 五、（本题 20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">m</span> 为给定的正整数。证明：对任何的正整数 <span class="tex-math">n,l</span>，存在 <span class="tex-math">m</span> 阶方阵 <span class="tex-math">X</span> 使得 <span class="tex-math tex-display">X^n+X^l=I+\begin{pmatrix}
1&amp;0&amp;0&amp;\cdots&amp;0&amp;0\\
2&amp;1&amp;0&amp;\cdots&amp;0&amp;0\\
3&amp;2&amp;1&amp;\cdots&amp;0&amp;0\\
\vdots&amp;\vdots&amp;\vdots&amp;\ddots&amp;\vdots&amp;\vdots\\
m-1&amp;m-2&amp;m-3&amp;\cdots&amp;1&amp;0\\
m&amp;m-1&amp;m-2&amp;\cdots&amp;2&amp;1
\end{pmatrix}.</span></p>
<p><strong>【解答】</strong> (1) 令 <span class="tex-math">H=\begin{pmatrix}0&amp;&amp;&amp;\\1&amp;\ddots&amp;&amp;\\&amp;\ddots&amp;\ddots&amp;\\&amp;&amp;1&amp;0\end{pmatrix}</span>，则所求的方程变为 <span class="tex-math tex-display">X^n+X^l=2I+2H+3H^2+\cdots+mH^{m-1}.</span></p>
<p>(2) 考察形如 <span class="tex-math">\begin{pmatrix}
1&amp;0&amp;0&amp;\cdots&amp;0&amp;0\\
a_1&amp;1&amp;0&amp;\cdots&amp;0&amp;0\\
a_2&amp;a_1&amp;1&amp;\cdots&amp;0&amp;0\\
\vdots&amp;\vdots&amp;\vdots&amp;\ddots&amp;\vdots&amp;\vdots\\
a_{m-1}&amp;a_{m-2}&amp;a_{m-3}&amp;\cdots&amp;1&amp;0\\
a_m&amp;a_{m-1}&amp;a_{m-2}&amp;\cdots&amp;a_1&amp;1
\end{pmatrix}</span> 的矩阵 <span class="tex-math">X</span>，则有 <span class="tex-math tex-display">X=I+a_1H+a_2H^2+\cdots+a_mH^{m-1}.</span> <span class="tex-math tex-display">\begin{aligned}
X^n&amp;=\big(I+a_1H+a_2H^2+\cdots+a_mH^{m-1}\big)^n\\
&amp;=I+(na_1)H+\big(na_2+f_1(a_1)\big)H^2+\cdots+\big(na_m+f_{m-1}(a_1,\cdots,a_{m-1})\big)H^{m-1},
\end{aligned}</span> 其中 <span class="tex-math">f_1(a_1)</span> 由 <span class="tex-math">a_1</span> 确定，<span class="tex-math">\cdots</span>，<span class="tex-math">f_{m-1}(a_1,\cdots,a_{m-1})</span> 由 <span class="tex-math">a_1,\cdots,a_{m-1}</span> 确定.</p>
<p>类似地，有 <span class="tex-math tex-display">X^l=I+(la_1)H+\big(la_2+g_1(a_1)\big)H^2+\cdots+\big(la_m+g_{m-1}(a_1,\cdots,a_{m-1})\big)H^{m-1}.</span></p>
<p>(3) 观察下列方程组 <span class="tex-math tex-display">\begin{cases}
(n+l)a_1=2,\\
(n+l)a_2+\big(f_1(a_1)+g_1(a_1)\big)=3,\\
\cdots\cdots\\
(n+l)a_m+\big(f_{m-1}(a_1,\cdots,a_{m-1})+g_{m-1}(a_1,\cdots,a_{m-1})\big)=m.
\end{cases}</span> 直接可看出该方程组有解. 命题得证.</p>
</div>

## 六、（本题 20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\alpha\in(0,1)</span>，<span class="tex-math">\{a_n\}</span> 是正数列且满足 <span class="tex-math tex-display">\liminf_{n\to\infty}n^{\alpha}\left(\frac{a_n}{a_{n+1}}-1\right)=\lambda\in(0,+\infty).</span> 求证：<span class="tex-math">\displaystyle\lim_{n\to\infty}n^ka_n=0</span>，其中 <span class="tex-math">k&gt;0</span>.</p>
<p><strong>【解答】</strong> 由条件可知从某项开始 <span class="tex-math">\{a_n\}</span> 单调递减. 因此 <span class="tex-math">\displaystyle\lim_{n\to\infty}a_n=a\ge0</span>.</p>
<p>若 <span class="tex-math">a&gt;0</span>，则当 <span class="tex-math">n</span> 充分大时， <span class="tex-math tex-display">\frac{a_n-a_{n+1}}{1/n^{\alpha}}=n^{\alpha}\left(\frac{a_n}{a_{n+1}}-1\right)a_{n+1}=\frac{\lambda a}{2}&gt;0.</span> 因为 <span class="tex-math">\displaystyle\sum_{n+1}^{\infty}\frac{1}{n^{\alpha}}</span> 发散，所以 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}(a_n-a_{n+1})</span> 也发散. 但此级数显然收敛到 <span class="tex-math">a_1-a</span>. 这是矛盾！所以应有 <span class="tex-math">a=0</span>.</p>
<p>令 <span class="tex-math">b_n=n^ka_n</span>，则有 <span class="tex-math tex-display">n^{\alpha}\left(\frac{b_n}{b_{n+1}}-1\right)=\left(\frac{n}{n+1}\right)^k\left[n^{\alpha}\left(\frac{a_n}{a_{n+1}}-1\right)-n^{\alpha}\left(\left(1+\frac1n\right)^k-1\right)\right]</span> 因为 <span class="tex-math">\left(1+\dfrac1n\right)^k-1\sim\dfrac{k}{n}\ (n\to\infty)</span>. 所以由上式及条件可得 <span class="tex-math tex-display">\liminf_{n\to\infty}n^{\alpha}\left(\frac{b_n}{b_{n+1}}-1\right)=\lambda\ (n\to\infty).</span> 因此由开始所证，可得 <span class="tex-math">\displaystyle\lim_{n\to\infty}b_n=0</span>. 即 <span class="tex-math">\displaystyle\lim_{n\to\infty}n^ka_n=0</span>.</p>
</div>
