---
title: "第 3 届全国大学生数学竞赛决赛（数学类）试卷及参考解答"
---

# 第 3 届全国大学生数学竞赛决赛（数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-03-final-math) / [答案](/math/cmc/cmc-03-final-math-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-03-final-math-with-answers.pdf) · [⬇️ 下载 PDF（108 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-03-final-math-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-03-final-math/cmc-03-final-math.tex) · [🗂️ 原合集（第 34 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 232-237 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、（本题 15 分）

<div class="exam-body" v-pre>
<p>设有空间中五点 <span class="tex-math tex-display">A(1,0,1),\ B(1,1,2),\ C(1,-1,-2),\ D(3,1,0),\ E(3,1,2).</span> 试求过点 <span class="tex-math">E</span> 且与 <span class="tex-math">A,B,C</span> 所在平面 <span class="tex-math">\Sigma</span> 平行而与直线 <span class="tex-math">AD</span> 垂直的直线方程.</p>
<p><strong>【解答】</strong> 平面 <span class="tex-math">ABC</span> 的法向量 <span class="tex-math">\vec{n}=\overrightarrow{AB}\times\overrightarrow{AC}=(0,1,1)\times(0,-1,-3)=(-2,0,0)</span>. 设所求直线的方向向量为 <span class="tex-math">\vec{l}=(a,b,c)</span>，则由条件得 <span class="tex-math">\vec{l}\cdot\vec{n}=0</span>，<span class="tex-math">\vec{l}\cdot\overrightarrow{AD}=0</span>. 由此可解得 <span class="tex-math">\vec{l}=(0,c,c)\ (c\neq 0)</span>，取 <span class="tex-math">\vec{l}=(0,1,1)</span>. 于是所求直线方程为 <span class="tex-math tex-display">\frac{x-3}{0}=\frac{y-1}{1}=\frac{z-2}{1}.</span></p>
</div>

## 二、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,b]</span> 上有两阶导数，且 <span class="tex-math">f''(x)</span> 在 <span class="tex-math">[a,b]</span> 上黎曼可积. 证明： <span class="tex-math tex-display">f(x)=f(a)+f'(a)(x-a)+\int_a^x (x-t)f''(t)\,\mathrm{d}t,\quad \forall x\in[a,b].</span></p>
<p><strong>【解答】</strong> <strong>【思路一】</strong>：<span class="tex-math">\forall x\in[a,b]</span>，利用牛顿-莱布尼兹公式，得 <span class="tex-math tex-display">\begin{align*}
f(x)&amp;=f(a)+\int_a^x f'(u)\,\mathrm{d}u=f(a)+\int_a^x f'(a)\,\mathrm{d}u+\int_a^x\,\mathrm{d}u\int_a^u f''(t)\,\mathrm{d}t\\
&amp;=f(a)+f'(a)(x-a)+\int_a^x\,\mathrm{d}t\int_t^x f''(t)\,\mathrm{d}u\\
&amp;=f(a)+f'(a)(x-a)+\int_a^x (x-t)f''(t)\,\mathrm{d}t.
\end{align*}</span></p>
<p><strong>【思路二】</strong>：<span class="tex-math">\forall x\in[a,b]</span>，利用分部积分公式，得 <span class="tex-math tex-display">\begin{align*}
\int_a^x (x-t)f''(t)\,\mathrm{d}t&amp;=\Bigl[(x-t)f'(t)\Bigr]_a^x+\int_a^x f'(t)\,\mathrm{d}t\\
&amp;=-f'(a)(x-a)+f(x)-f(a),
\end{align*}</span> 即 <span class="tex-math">f(x)=f(a)+f'(a)(x-a)+\displaystyle\int_a^x (x-t)f''(t)\,\mathrm{d}t</span>.</p>
</div>

## 三、（本题 10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">k_0&lt;k_1&lt;\cdots&lt;k_n</span> 为给定的正整数，<span class="tex-math">A_1,A_2,\cdots,A_n</span> 为实参数，指出函数 <span class="tex-math tex-display">f(x)=\sin k_0x+A_1\sin k_1x+\cdots+A_n\sin k_nx</span> 在 <span class="tex-math">[0,2\pi]</span> 上零点的个数（当 <span class="tex-math">A_1,A_2,\cdots,A_n</span> 变化时）的最小可能值并加以证明.</p>
<p><strong>【解答】</strong> 当 <span class="tex-math">A_1=A_2=\cdots=A_n=0</span> 时，函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,2\pi]</span> 上恰有 <span class="tex-math">2k_0</span> 个零点，下面证明无论 <span class="tex-math">A_1,A_2,\cdots,A_n</span> 取什么值，<span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,2\pi]</span> 上都至少有 <span class="tex-math">2k_0</span> 个零点.</p>
<p>考虑函数 <span class="tex-math">F_1(x)=-\dfrac{1}{k_0^2}\left(\sin k_0x+\displaystyle\sum_{i=1}^n\frac{A_ik_0^2}{k_i^2}\sin k_ix\right)</span>，容易得到 <span class="tex-math tex-display">F_1(0)=F_1(2\pi)=0,\quad F_1''(x)=f(x).</span> 设 <span class="tex-math">F_1(x)</span> 在 <span class="tex-math">[0,2\pi)</span> 上的零点个数为 <span class="tex-math">N</span>，则由罗尔定理知 <span class="tex-math">F_1'(x)</span> 在 <span class="tex-math">(0,2\pi)</span> 上的至少有 <span class="tex-math">N</span> 个零点；从而 <span class="tex-math">F_1''(x)</span> 在 <span class="tex-math">(0,2\pi)</span> 上的至少有 <span class="tex-math">N-1</span> 个零点，于是 <span class="tex-math">F_1''(x)</span> 在 <span class="tex-math">[0,2\pi)</span> 上至少有 <span class="tex-math">N</span> 个零点. 记 <span class="tex-math">F_0(x)=f(x)</span>. 重复上面的过程，得到一系列函数 <span class="tex-math tex-display">F_s(x)=\frac{(-1)^s}{k_0^{2s}}\left(\sin k_0x+\sum_{i=1}^n\frac{A_ik_0^{2s}}{k_i^{2s}}\sin k_ix\right)</span> 满足 <span class="tex-math">F_{s+1}''(x)=F_s(x)</span>，<span class="tex-math">s=0,1,2,\cdots</span>，从而若 <span class="tex-math">F_s(x)</span> 在 <span class="tex-math">[0,2\pi)</span> 上零点个数为 <span class="tex-math">N</span>，则 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,2\pi)</span> 上的零点个数至少为 <span class="tex-math">N</span>. 令 <span class="tex-math tex-display">g(x)=\sin k_0x+\sum_{i=1}^n\frac{A_ik_0^{2s}}{k_i^{2s}}\sin k_ix,</span> 则 <span class="tex-math">F_s(x)=\dfrac{(-1)^s}{k_0^{2s}}g(x)</span>. 由于 <span class="tex-math">k_0&lt;k_1&lt;\cdots&lt;k_n</span>，可取充分大的正整数 <span class="tex-math">s</span>，使得 <span class="tex-math">\displaystyle\sum_{i=1}^n\frac{|A_i|k_0^{2s}}{k_i^{2s}}&lt;\frac{\sqrt2}{2}</span>，从而有 <span class="tex-math tex-display">\left|\sum_{i=1}^n\frac{A_ik_0^{2s}}{k_i^{2s}}\sin k_ix\right|\le\sum_{i=1}^n\frac{|A_i|k_0^{2s}}{k_i^{2s}}&lt;\frac{\sqrt2}{2}.</span> 因此，当 <span class="tex-math">m=1,2,\cdots,2k_0-1</span> 时，或者 <span class="tex-math tex-display">\begin{align*}
g\left(\frac{m\pi+\frac{\pi}{4}}{k_0}\right)&amp;\ge\frac{\sqrt2}{2}-\sum_{i=1}^n\frac{|A_i|k_0^{2s}}{k_i^{2s}}&gt;0,\\
g\left(\frac{m\pi-\frac{\pi}{4}}{k_0}\right)&amp;\le-\frac{\sqrt2}{2}+\sum_{i=1}^n\frac{|A_i|k_0^{2s}}{k_i^{2s}}&lt;0,
\end{align*}</span> 成立，或者 <span class="tex-math tex-display">\begin{align*}
g\left(\frac{m\pi-\frac{\pi}{4}}{k_0}\right)&amp;\ge\frac{\sqrt2}{2}-\sum_{i=1}^n\frac{|A_i|k_0^{2s}}{k_i^{2s}}&gt;0,\\
g\left(\frac{m\pi+\frac{\pi}{4}}{k_0}\right)&amp;\le-\frac{\sqrt2}{2}+\sum_{i=1}^n\frac{|A_i|k_0^{2s}}{k_i^{2s}}&lt;0,
\end{align*}</span> 成立. 不论何种情形，都存在 <span class="tex-math">x_m\in\left(\dfrac{m\pi-\frac{\pi}{4}}{k_0},\dfrac{m\pi+\frac{\pi}{4}}{k_0}\right)</span>，使得 <span class="tex-math tex-display">g(x_m)=0,\quad m=1,2,\cdots,2k_0-1.</span> 由此可知，<span class="tex-math">F_s(x)</span> 在 <span class="tex-math">[0,2\pi)</span> 上零点个数为 <span class="tex-math">N\ge 2k_0</span>，故 <span class="tex-math">f(x)</span> 零点个数的最小可能值为 <span class="tex-math">2k_0</span>.</p>
</div>

## 四、（本题 10 分）

<div class="exam-body" v-pre>
<p>设正数列 <span class="tex-math">a_n</span> 满足 <span class="tex-math tex-display">\lim_{n\to\infty}a_n=1,\quad \lim_{n\to\infty}a_n&lt;+\infty,\quad \lim_{n\to\infty}\sqrt[n]{a_1a_2\cdots a_n}=1.</span> 求证：<span class="tex-math">\displaystyle\lim_{n\to\infty}\frac{a_1+a_2+\cdots+a_n}{n}=1</span>.</p>
<p><span>（原文如此。按题意及解答，前两式应分别为下极限 <span class="tex-math">\varliminf\limits_{n\to\infty}a_n=1</span> 与上极限 <span class="tex-math">\varlimsup\limits_{n\to\infty}a_n&lt;+\infty</span>，原排版中极限号上、下的横线缺失。）</span></p>
<p><strong>【解答】</strong> 令 <span class="tex-math">x_n=\ln a_n</span>，则由题设条件有 <span class="tex-math tex-display">\lim_{n\to\infty}x_n=0\quad \lim_{n\to\infty}x_n&lt;+\infty,\quad \lim_{n\to\infty}\frac1n\sum_{k=1}^n x_k=0.</span> <span>（原文如此，前两式同样应分别为下极限与上极限.）</span></p>
<p>首先假设所有的 <span class="tex-math">x_n\ge 0</span>. 由上面第二式可知存在 <span class="tex-math">A&gt;0</span>，使得所有的 <span class="tex-math">x_n\le A</span>. 容易知道 <span class="tex-math">0\le x\le\ln 2</span> 时，成立不等式 <span class="tex-math">\mathrm{e}^x\le 1+2x</span>. 对于固定的 <span class="tex-math">n</span>，令 <span class="tex-math tex-display">S_n=\{\,i\in Z\mid 1\le i\le n,\ x_i\le\ln 2\,\},</span> 有 <span class="tex-math">\dfrac1n\displaystyle\sum_{k=1}^n x_k\le\frac1n\sum_{k\in T_n}x_k&gt;\frac{|T_n|}{n}\ln 2\ge 2</span>（原文如此），因此 <span class="tex-math">\displaystyle\lim_{n\to\infty}\frac{|T_n|}{n}=0</span>. 由于 <span class="tex-math tex-display">\begin{align*}
\frac1n\sum_{k=1}^n \mathrm{e}^{x_k}&amp;=\frac1n\sum_{k\in S_n}\mathrm{e}^{x_k}+\frac1n\sum_{k\in T_n}\mathrm{e}^{x_k}\le\frac1n\sum_{k\in S_n}(1+2x_k)+\frac{|T_n|}{n}\mathrm{e}^A\\
&amp;\le 1-\frac{|T_n|}{n}(1-\mathrm{e}^A)+\frac2n\sum_{k=1}^n x_k
\end{align*}</span> 并且 <span class="tex-math">\dfrac1n\displaystyle\sum_{k=1}^n \mathrm{e}^{x_k}\ge \mathrm{e}^{\frac1n\sum_{k=1}^n x_k}</span>，由夹逼准则得 <span class="tex-math tex-display">\lim_{n\to\infty}\frac1n\sum_{k=1}^n a_k=\lim_{n\to\infty}\frac1n\sum_{k=1}^n \mathrm{e}^{x_k}=1.</span></p>
<p>对于一般情形，作数列 <span class="tex-math">z_n=\begin{cases}-x_n, &amp; x_n&lt;0\\ 0, &amp; x_n\ge 0\end{cases}</span>，<span class="tex-math">n=1,2,\cdots</span> 则 <span class="tex-math">\displaystyle\lim_{n\to\infty}z_n=0</span>.</p>
<p>令 <span class="tex-math">y_n=x_n+z_n</span>，则 <span class="tex-math">y_n\ge 0</span>，且 <span class="tex-math tex-display">\lim_{n\to\infty}y_n=0\quad \lim_{n\to\infty}y_n&lt;+\infty,\quad \lim_{n\to\infty}\frac1n\sum_{k=1}^n y_k=0.</span> 由上面已经证明的结论，有 <span class="tex-math">\displaystyle\lim_{n\to\infty}\frac1n\sum_{k=1}^n \mathrm{e}^{y_k}=1</span>. 又因为 <span class="tex-math">z_n\ge 0</span>，从而 <span class="tex-math">x_n\le y_n</span>，于是有 <span class="tex-math tex-display">\mathrm{e}^{\frac1n\sum_{k=1}^n x_k}\le\frac1n\sum_{k=1}^n \mathrm{e}^{x_k}\le\frac1n\sum_{k=1}^n \mathrm{e}^{y_k}.</span> 再由夹逼准则，得到 <span class="tex-math">\displaystyle\lim_{n\to\infty}\frac1n\sum_{k=1}^n a_k=\lim_{n\to\infty}\frac1n\sum_{k=1}^n \mathrm{e}^{x_k}=1</span>.</p>
</div>

## 五、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A,B</span> 分别是 <span class="tex-math">3\times 2</span>，<span class="tex-math">2\times 3</span> 实矩阵，若有 <span class="tex-math tex-display">AB=\begin{pmatrix} 8 &amp; 0 &amp; -4\\[2pt] -\dfrac32 &amp; 9 &amp; -6\\[2pt] -2 &amp; 0 &amp; 1\end{pmatrix},</span> 求 <span class="tex-math">BA</span>.</p>
<p><strong>【解答】</strong> 可得 <span class="tex-math">AB</span> 的特征多项式为 <span class="tex-math">\lambda(\lambda-9)^2</span>. 由于 <span class="tex-math">AB</span> 和 <span class="tex-math">BA</span> 有相同的非零特征值（并且重数也相同），可知 <span class="tex-math">BA</span> 的特征值均为 <span class="tex-math">9</span>. 由此可知 <span class="tex-math">BA</span> 可逆，即存在 <span class="tex-math">2</span> 阶矩阵 <span class="tex-math">C</span>，使得 <span class="tex-math">CBA=BAC=I_2</span>，<span class="tex-math">AB</span> 的最小多项式为 <span class="tex-math">\lambda(\lambda-9)</span>，从而 <span class="tex-math tex-display">A(BA-9I_2)B=ABAB-9AB=AB(AB-9I_3)=0,</span> 于是有 <span class="tex-math">BA-9I_2=CB\cdot A(BA-9I_2)B\cdot AC=0</span>，即 <span class="tex-math tex-display">BA=9I_2=\begin{pmatrix}9 &amp; 0\\ 0 &amp; 9\end{pmatrix}.</span></p>
</div>

## 六、（本题 20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\{A_i\}_{i\in I}</span>，<span class="tex-math">\{B_i\}_{i\in I}</span> 是数域 <span class="tex-math">F</span> 上两个矩阵几何（原文如此），称他们在 <span class="tex-math">F</span> 上相似，如果存在 <span class="tex-math">F</span> 上与 <span class="tex-math">i\in I</span> 无关的可逆矩阵 <span class="tex-math">P</span>，使得 <span class="tex-math">P^{-1}A_iP=B_i</span>，<span class="tex-math">\forall i\in I</span>. 证明：有理数域 <span class="tex-math">Q</span> 上两个矩阵集合 <span class="tex-math">\{A_i\}_{i\in I}</span>，<span class="tex-math">\{B_i\}_{i\in I}</span>，如果它们在实数域 <span class="tex-math">R</span> 上相似，则它们在有理数域 <span class="tex-math">Q</span> 上也相似.</p>
<p><strong>【解答】</strong> <span class="tex-math">\forall i\in I</span>，考虑 <span class="tex-math">M_n(R)</span> 的子空间 <span class="tex-math tex-display">U_{i,R}=\{\,T\in M_n(R)\mid A_iT=TB_i\,\}</span> 以及 <span class="tex-math">M_n(Q)</span> 的子空间 <span class="tex-math tex-display">U_{i,Q}=\{\,T\in M_n(Q)\mid A_iT=TB_i\,\}</span> 其中 <span class="tex-math">M_n(R)</span> 和 <span class="tex-math">M_n(Q)</span> 分别表示实数域 <span class="tex-math">R</span> 和有理数域 <span class="tex-math">Q</span> 上全体 <span class="tex-math">n</span> 阶矩阵构成的向量空间.</p>
<p>令 <span class="tex-math">U_R=\displaystyle\bigcap_{i\in I}U_{i,R}</span>，<span class="tex-math">U_Q=\displaystyle\bigcap_{i\in I}U_{i,Q}</span>，由题意 <span class="tex-math">U_R\neq 0</span>. 由于所涉及的向量空间的维数都不超过 <span class="tex-math">n^2</span>，因此 <span class="tex-math">U_R,U_Q</span> 实际上都只能是有限个 <span class="tex-math">U_{i,R},U_{i,Q}</span> 的交集. 求 <span class="tex-math">U_{i,R},U_{i,Q}</span> 的基底实际上就是解线性方程组（这些方程组由 <span class="tex-math">A_iT=TB_i</span> 给出），并且求它们的基础解系的步骤相同，因此可以去到一组公共基底，设为 <span class="tex-math">T_1,T_2,\cdots,T_l</span>. 考虑多项式 <span class="tex-math tex-display">f(t_1,t_2,\cdots,t_l)=\det\left(\sum_{k=1}^l t_kT_k\right),</span> 由 <span class="tex-math">U_R\neq 0</span> 可知，存在一组实数 <span class="tex-math">s_1,s_2,\cdots,s_l</span> 满足 <span class="tex-math">f(s_1,s_2,\cdots,s_l)\neq 0</span>，从而可知 <span class="tex-math">f</span> 作为 <span class="tex-math">Q</span> 上的多项式不是零多项式，因此存在一组有理数 <span class="tex-math">r_1,r_2,\cdots,r_l</span> 满足 <span class="tex-math">f(r_1,r_2,\cdots,r_l)\neq 0</span>，此时矩阵 <span class="tex-math">P=\displaystyle\sum_{k=1}^l r_kT_k\in U_Q</span> 且可逆，即 <span class="tex-math">\forall i\in I</span>，都有 <span class="tex-math">P^{-1}A_iP=B_i</span>.</p>
</div>

## 七、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">F(x),G(x)</span> 是 <span class="tex-math">[0,+\infty)</span> 上的两个非负单调递减函数， <span class="tex-math tex-display">\lim_{x\to+\infty}x\bigl(F(x)+G(x)\bigr)=0.</span></p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>证明：<span class="tex-math">\forall\varepsilon&gt;0</span>，<span class="tex-math">\displaystyle\lim_{x\to+\infty}\int_\varepsilon^{+\infty}xF(xt)\cos t\,\mathrm{d}t=0</span>.</p>
<p><strong>【解答】</strong> 由条件知，<span class="tex-math">\displaystyle\lim_{x\to+\infty}xF(x)=0</span>. 从而 <span class="tex-math">\forall\varepsilon&gt;0</span>，当 <span class="tex-math">x\to+\infty</span>， <span class="tex-math tex-display">\left|\int_\varepsilon^{\frac{\pi}{2}}xF(xt)\cos t\,\mathrm{d}t\right|\le xF(\alpha x)\int_\alpha^\beta|\cos t|\,\mathrm{d}t\to 0,</span> 取 <span class="tex-math">\alpha=\min\left\{\varepsilon,\dfrac{\pi}{2}\right\}</span>，<span class="tex-math">\beta=\max\left\{\varepsilon,\dfrac{\pi}{2}\right\}</span>. 因此下面只需证明 <span class="tex-math tex-display">\lim_{x\to+\infty}\int_{\frac{\pi}{2}}^{+\infty}xF(xt)\cos t\,\mathrm{d}t=0.</span> 由 Dirichlet 判别法可知这个反常积分收敛. 将这个积分做如下变形，有 <span class="tex-math tex-display">\begin{align*}
\int_{\frac{\pi}{2}}^{+\infty}xF(xt)\cos t\,\mathrm{d}t&amp;=\sum_{k=0}^\infty\int_{\frac{\pi}{2}+k\pi}^{\frac{\pi}{2}+(k+1)\pi}xF(xt)\cos t\,\mathrm{d}t\\
&amp;=x\sum_{k=0}^\infty(-1)^k\int_{\frac{\pi}{2}}^{\frac{3\pi}{2}}F\bigl(x(t+k\pi)\bigr)\cos t\,\mathrm{d}t.
\end{align*}</span> 这是一个收敛的交错级数，因此 <span class="tex-math tex-display">\left|\int_{\frac{\pi}{2}}^{+\infty}xF(xt)\cos t\,\mathrm{d}t\right|\le x\left|\int_{\frac{\pi}{2}}^{\frac{3\pi}{2}}F(xt)\cos t\,\mathrm{d}t\right|\le 2xF\Bigl(\frac{\pi x}{2}\Bigr)\to 0,\ x\to+\infty</span> 于是得到 <span class="tex-math">\displaystyle\lim_{x\to+\infty}\int_\varepsilon^{+\infty}xF(xt)\cos t\,\mathrm{d}t=0</span>.</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>若进一步有 <span class="tex-math">\displaystyle\lim_{n\to\infty}\int_0^{+\infty}\bigl(F(t)-G(t)\bigr)\cos\frac{t}{n}\,\mathrm{d}t=0</span>，证明 <span class="tex-math tex-display">\lim_{x\to 0}\int_0^{+\infty}\bigl(F(t)-G(t)\bigr)\cos(xt)\,\mathrm{d}t=0.</span></p>
<p><strong>【解答】</strong> 只需要考虑 <span class="tex-math">x\to 0+</span> 的情形，这等价于证明 <span class="tex-math tex-display">\lim_{x\to+\infty}\int_0^{+\infty}x\bigl(F(xt)-G(xt)\bigr)\cos t\,\mathrm{d}t=0.</span> 由（1）的结论，这又只需证明 <span class="tex-math tex-display">\lim_{x\to+\infty}\int_0^{\varepsilon_0}x\bigl(F(xt)-G(xt)\bigr)\cos t\,\mathrm{d}t=0,\quad 0&lt;\varepsilon_0\le\frac{\pi}{2}.</span> 下面先证明 <span class="tex-math tex-display">\lim_{n\to\infty}\int_0^{\varepsilon_0}n\bigl(G(nt)-G((n+1)t)\bigr)\cos t\,\mathrm{d}t=0.</span> 事实上，有 <span class="tex-math tex-display">\begin{align*}
&amp;\int_0^{\varepsilon_0}n\bigl(G(nt)-G((n+1)t)\bigr)\cos t\,\mathrm{d}t\\
={}&amp;\int_0^{n\varepsilon_0}G(u)\cos\frac{u}{n}\,\mathrm{d}u-\frac{n}{n+1}\int_0^{(n+1)\varepsilon_0}G(u)\cos\frac{u}{n+1}\,\mathrm{d}u\\
={}&amp;\frac{1}{n+1}\int_0^{n\varepsilon_0}G(u)\cos\frac{u}{n}\,\mathrm{d}u+\frac{n}{n+1}\int_0^{n\varepsilon_0}G(u)\left(\cos\frac{u}{n}-\cos\frac{u}{n+1}\right)\,\mathrm{d}u\\
&amp;-\frac{n}{n+1}\int_{n\varepsilon_0}^{(n+1)\varepsilon_0}G(u)\cos\frac{u}{n+1}\,\mathrm{d}u\\
={}&amp;I_1+I_2-I_3,
\end{align*}</span> 由题设条件知 <span class="tex-math">\displaystyle\lim_{x\to+\infty}xG(x)=0</span>，<span class="tex-math">\displaystyle\lim_{x\to+\infty}G(x)=0</span>，从而有 <span class="tex-math tex-display">\begin{align*}
|I_1|&amp;=\frac{1}{n+1}\int_0^{n\varepsilon_0}G(u)\cos\frac{u}{n}\,\mathrm{d}u\le\int_0^{\varepsilon_0}G(nu)\cos u\,\mathrm{d}u\\
&amp;=\int_0^{\frac{1}{\sqrt n}}G(nu)\cos u\,\mathrm{d}u+\int_{\frac{1}{\sqrt n}}^{\varepsilon_0}G(nu)\cos u\,\mathrm{d}u\\
&amp;\le\frac{G(0)}{\sqrt n}+G(\sqrt n)\int_{\frac{1}{\sqrt n}}^{\varepsilon_0}\cos u\,\mathrm{d}u\to 0,\ n\to\infty;\\
|I_2|&amp;=\frac{n}{n+1}\sum_{k=1}^n\int_{(k-1)\varepsilon_0}^{k\varepsilon_0}G(u)\left(\cos\frac{u}{n+1}-\cos\frac{u}{n}\right)\,\mathrm{d}u\\
&amp;\le\frac{n}{n+1}\sum_{k=1}^n G((k-1)\varepsilon_0)\int_{(k-1)\varepsilon_0}^{k\varepsilon_0}\frac{u}{n(n+1)}\,\mathrm{d}u\\
&amp;=\frac{\varepsilon_0}{(n+1)^2}\sum_{k=1}^n(k-1)\varepsilon_0G((k-1)\varepsilon_0)+\frac{\varepsilon_0^2}{2(n+1)^2}\sum_{k=1}^n G((k-1)\varepsilon_0)\\
&amp;=\frac{n\varepsilon_0}{(n+1)^2}\cdot\frac1n\sum_{k=1}^n(k-1)\varepsilon_0G((k-1)\varepsilon_0)+\frac{n\varepsilon_0^2G(0)}{2(n+1)^2}\to 0,\ n\to\infty;\\
|I_3|&amp;=n\int_{\frac{n}{n+1}\varepsilon_0}^{\varepsilon_0}G((n+1)u)\cos u\,\mathrm{d}u\le nG(n\varepsilon_0)\int_{\frac{n}{n+1}\varepsilon_0}^{\varepsilon_0}\cos u\,\mathrm{d}u\\
&amp;\le\frac{n\varepsilon_0G(n\varepsilon_0)}{n+1}\to 0,\ n\to\infty.
\end{align*}</span> 于是得到 <span class="tex-math tex-display">\lim_{n\to\infty}\int_0^{\varepsilon_0}n\bigl(G(nt)-G((n+1)t)\bigr)\cos t\,\mathrm{d}t=0.\tag{$*$}</span> 现在用类似于估计 <span class="tex-math">I_1</span> 的方法易知 <span class="tex-math tex-display">\lim_{x\to+\infty}\int_0^{\varepsilon_0}\bigl(F(xt)-G(xt)\bigr)\cos t\,\mathrm{d}t=0.</span> 从而只需证明 <span class="tex-math">\displaystyle\lim_{x\to+\infty}[x]\int_0^{\varepsilon_0}\bigl(F(xt)-G(xt)\bigr)\cos t\,\mathrm{d}t=0</span>.</p>
<p>这里 <span class="tex-math">[x]</span> 表示不超过 <span class="tex-math">x</span> 的最大整数. 记 <span class="tex-math">[x]=n</span>，由 <span class="tex-math">F(x),G(x)</span> 的非负递减性以及 <span class="tex-math">n\le x\le n+1</span>，可得 <span class="tex-math tex-display">\begin{align*}
&amp;n\int_0^{\varepsilon_0}\bigl(F(xt)-G(xt)\bigr)\cos t\,\mathrm{d}t\\
\le{}&amp;n\int_0^{\varepsilon_0}\bigl(F(nt)-G(nt)\bigr)\cos t\,\mathrm{d}t+n\int_0^{\varepsilon_0}\bigl(G(nt)-G((n+1)t)\bigr)\cos t\,\mathrm{d}t\\
&amp;n\int_0^{\varepsilon_0}\bigl(F(xt)-G(xt)\bigr)\cos t\,\mathrm{d}t\\
\ge{}&amp;n\int_0^{\varepsilon_0}\bigl(F((n+1)t)-G((n+1)t)\bigr)\cos t\,\mathrm{d}t-n\int_0^{\varepsilon_0}\bigl(G(nt)-G((n+1)t)\bigr)\cos t\,\mathrm{d}t
\end{align*}</span> 而由题设条件可知 <span class="tex-math tex-display">\lim_{n\to\infty}n\int_0^{+\infty}\bigl(F(nt)-G(nt)\bigr)\cos t\,\mathrm{d}t=0.</span> 再由（1）的结论得 <span class="tex-math tex-display">\lim_{n\to\infty}n\int_0^{\varepsilon_0}\bigl(F(nt)-G(nt)\bigr)\cos t\,\mathrm{d}t=0.</span> 结合 <span class="tex-math">(*)</span> 式，由夹逼准则得 <span class="tex-math tex-display">\lim_{x\to+\infty}n\int_0^{\varepsilon_0}\bigl(F(xt)-G(xt)\bigr)\cos t\,\mathrm{d}t=0.</span></p>
</dd>
</dl>
</div>
