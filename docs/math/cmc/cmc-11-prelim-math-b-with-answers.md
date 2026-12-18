---
title: "第 11 届全国大学生数学竞赛初赛（数学类 B 卷）试卷及参考解答"
---

# 第 11 届全国大学生数学竞赛初赛（数学类 B 卷）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-11-prelim-math-b) / [答案](/math/cmc/cmc-11-prelim-math-b-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-11-prelim-math-b-with-answers.pdf) · [⬇️ 下载 PDF（99 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-11-prelim-math-b-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-11-prelim-math-b/cmc-11-prelim-math-b.tex) · [🗂️ 原合集（第 12-13 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 135-145 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">L_1</span> 和 <span class="tex-math">L_2</span> 是空间中的两条不垂直的异面直线，点 <span class="tex-math">B</span> 是它们公垂线段的中点。点 <span class="tex-math">A_1</span> 和 <span class="tex-math">A_2</span> 分别在 <span class="tex-math">L_1</span> 和 <span class="tex-math">L_2</span> 上滑动，使得 <span class="tex-math">A_1B\perp A_2B</span>. 证明直线 <span class="tex-math">A_1A_2</span> 的轨迹是单叶双曲面。</p>
<p><strong>【解答】</strong> 证明：取公垂线为 <span class="tex-math">z</span> 轴，<span class="tex-math">B</span> 为原点。取 <span class="tex-math">x</span> 轴使得 <span class="tex-math">L_1</span> 和 <span class="tex-math">L_2</span> 与之夹角相同。此时我们有： <span class="tex-math tex-display">L_1:\begin{cases} ax+y=0\\ z=c,\end{cases}\qquad
L_2:\begin{cases} ax-y=0\\ z=-c,\end{cases}</span> 其中 <span class="tex-math">c&gt;0</span>. 由于 <span class="tex-math">L_1</span> 与 <span class="tex-math">L_2</span> 不垂直，<span class="tex-math">a\neq\pm1</span>.</p>
<p><span class="tex-math">\cdots\cdots</span> 4 分</p>
<p>设点 <span class="tex-math">A_1</span> 的坐标为 <span class="tex-math">(x_1,y_1,c)</span>，<span class="tex-math">A_2</span> 的坐标 <span class="tex-math">(x_2,y_2,-c)</span>，则 <span class="tex-math tex-display">\begin{equation}
ax_1+y_1=0,\quad ax_2-y_2=0. \tag{1}
\end{equation}</span> 由 <span class="tex-math">A_1B\perp A_2B</span> 得， <span class="tex-math tex-display">\begin{equation}
x_1x_2+y_1y_2-c^2=0. \tag{2}
\end{equation}</span> 任取 <span class="tex-math">A_1A_2</span> 上的点 <span class="tex-math">M(x,y,z)</span>，有 <span class="tex-math tex-display">\begin{equation}
\frac{x-x_2}{x_1-x_2}=\frac{y-y_2}{y_1-y_2}=\frac{z+c}{2c}. \tag{3}
\end{equation}</span></p>
<p><span class="tex-math">\cdots\cdots</span> 10 分</p>
<p><strong>消去 <span class="tex-math">\bm{x_1,x_2,y_1,y_2}</span>：</strong>令 <span class="tex-math">\frac{z+c}{2c}=k</span>，由 (1,3) 得 <span class="tex-math tex-display">x=kx_1-(k-1)x_2;\quad y=-akx_1-a(k-1)x_2.</span> 由 (1,2)，<span class="tex-math">x_1x_2=\frac{c^2}{1-a^2}</span>. 又 <span class="tex-math">k(k-1)=\frac{z^2-c^2}{4c^2}</span>，从而 <span class="tex-math tex-display">a^2(1-a^2)x^2-(1-a^2)y^2+a^2z^2=a^2c^2,</span> 所以轨迹是单叶双曲面。</p>
<p><span class="tex-math">\cdots\cdots</span> 15 分</p>
</div>

## 二、（本题 10 分）

<div class="exam-body" v-pre>
<p>计算 <span class="tex-math">\displaystyle\int_0^{+\infty}\frac{\,\mathrm{d}x}{(1+x^2)(1+x^{2019})}</span>.</p>
<p><strong>【解答】</strong> 解：我们有 <span class="tex-math tex-display">\int_0^{+\infty}\frac{\,\mathrm{d}x}{(1+x^2)(1+x^{2019})}=\int_0^{1}\frac{\,\mathrm{d}x}{(1+x^2)(1+x^{2019})}+\int_1^{+\infty}\frac{\,\mathrm{d}x}{(1+x^2)(1+x^{2019})}</span></p>
<p><span class="tex-math">\cdots\cdots</span> 3 分</p>
<p>对上式右端的第二个积分做变换 <span class="tex-math">x=\frac1t</span>，得到 <span class="tex-math tex-display">\int_1^{+\infty}\frac{\,\mathrm{d}x}{(1+x^2)(1+x^{2019})}=\int_0^{1}\frac{t^{2019}}{(1+t^2)(1+t^{2019})}\,\mathrm{d}t</span></p>
<p><span class="tex-math">\cdots\cdots</span> 7 分</p>
<p>于是 <span class="tex-math tex-display">\begin{aligned}
\int_0^{+\infty}\frac{\,\mathrm{d}x}{(1+x^2)(1+x^{2019})}
&amp;=\int_0^{1}\frac{\,\mathrm{d}x}{(1+x^2)(1+x^{2019})}+\int_1^{+\infty}\frac{\,\mathrm{d}x}{(1+x^2)(1+x^{2019})}\\
&amp;=\int_0^{1}\frac{\,\mathrm{d}x}{(1+x^2)(1+x^{2019})}+\int_0^{1}\frac{t^{2019}}{(1+t^2)(1+t^{2019})}\,\mathrm{d}t\\
&amp;=\int_0^1\frac{\,\mathrm{d}x}{1+x^2}=\arctan x\Big|_0^1=\frac{\pi}{4}.
\end{aligned}</span></p>
<p><span class="tex-math">\cdots\cdots</span> 10 分</p>
</div>

## 三、（本题 15 分）

<div class="exam-body" v-pre>
<p>设数列 <span class="tex-math">\{x_n\}</span> 满足：<span class="tex-math">x_1&gt;0,\ x_{n+1}=\ln(1+x_n),\ n=1,2,\cdots</span>. 证明：<span class="tex-math">\{x_n\}</span> 收敛并求其极限值.</p>
<p><strong>【解答】</strong> 证明：由于 <span class="tex-math">x_1&gt;0</span>，所以 <span class="tex-math">x_2=\ln(1+x_1)</span>。由数学归纳法，<span class="tex-math">x_n&gt;0,\ n=1,2,\cdots</span>.</p>
<p><span class="tex-math">\cdots\cdots</span> 3 分</p>
<p><span class="tex-math tex-display">\begin{aligned}
x_{n+1}-x_n&amp;=\ln(1+x_n)-x_n=\frac{1}{1+\xi_n}x_n-x_n=\left(\frac{1}{1+\xi_n}-1\right)x_n\\
&amp;=-\frac{\xi_n}{1+\xi_n}x_n&lt;0,
\end{aligned}</span> 这里 <span class="tex-math">\xi_n\in(0,x_n)</span>. 所以数列 <span class="tex-math">\{x_n\}</span> 单调减少。</p>
<p><span class="tex-math">\cdots\cdots</span> 8 分</p>
<p>应用单调有界定理，<span class="tex-math">\{x_n\}</span> 收敛。</p>
<p><span class="tex-math">\cdots\cdots</span> 10 分</p>
<p>设 <span class="tex-math">\lim\limits_{n\to\infty}x_n=a\geq 0</span>. 由 <span class="tex-math">x_{n+1}=\ln(1+x_n)</span>，知 <span class="tex-math">a=\ln(1+a)</span>.</p>
<p>令 <span class="tex-math">f(x)=x-\ln(1+x)</span>，<span class="tex-math">f'(x)=1-\frac{1}{1+x}&gt;0,\ x\in(0,+\infty)</span>，<span class="tex-math">f(0)=0</span>. 从而 <span class="tex-math">x=0</span> 是 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,+\infty)</span> 上的唯一零点，所以 <span class="tex-math">\lim\limits_{n\to\infty}x_n=0</span>.</p>
<p><span class="tex-math">\cdots\cdots</span> 15 分</p>
</div>

## 四、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\{\epsilon_1,\cdots,\epsilon_n\}</span> 是 <span class="tex-math">n</span> 维实线性空间 <span class="tex-math">V</span> 的一组基，令 <span class="tex-math tex-display">\epsilon_1+\epsilon_2+\cdots+\epsilon_n+\epsilon_{n+1}=0</span> 证明：</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>对 <span class="tex-math">i=1,2,\cdots,n+1</span>，<span class="tex-math">\{\epsilon_1,\cdots,\epsilon_{i-1},\epsilon_{i+1},\cdots,\epsilon_{n+1}\}</span> 都构成 <span class="tex-math">V</span> 的基；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p><span class="tex-math">\forall\alpha\in V</span>，在（1）中的 <span class="tex-math">n+1</span> 组基中，必存在一组基使 <span class="tex-math">\alpha</span> 在此基下的坐标分量均非负；</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>若 <span class="tex-math">\alpha=a_1\epsilon_1+a_2\epsilon_2+\cdots+a_n\epsilon_n</span>，且 <span class="tex-math">|a_i|\ (i=1,2,\cdots,n)</span> 互不相同，则在（1）中的 <span class="tex-math">n+1</span> 组基中，满足（2）中非负坐标表示的基是唯一的.</p>
</dd>
</dl>
<p><strong>【解答】</strong> 证明：(1) 若 <span class="tex-math">i=n+1</span>，显然有 <span class="tex-math">\epsilon_1,\cdots,\epsilon_n</span> 是 <span class="tex-math">V</span> 的一组基. 若 <span class="tex-math">1\leq i\leq n</span>，令 <span class="tex-math tex-display">k_1\epsilon_1+k_2\epsilon_2+\cdots+k_{i-1}\epsilon_{i-1}+k_{i+1}\epsilon_{i+1}+\cdots+k_n\epsilon_n+k_{n+1}\epsilon_{n+1}=0.</span> 由于 <span class="tex-math">\epsilon_1+\epsilon_2+\cdots+\epsilon_n+\epsilon_{n+1}=0</span>，所以有 <span class="tex-math tex-display">k_{n+1}(\epsilon_1+\epsilon_2+\cdots+\epsilon_n+\epsilon_{n+1})=0</span></p>
<p><span class="tex-math">\cdots\cdots</span> 2 分</p>
<p>两式相减得 <span class="tex-math tex-display">\begin{gathered}
(k_1-k_{n+1})\epsilon_1+\cdots+(k_{i-1}-k_{n+1})\epsilon_{i-1}-k_{n+1}\epsilon_i\\
+(k_{i+1}-k_{n+1})\epsilon_{i+1}+\cdots+(k_n-k_{n+1})\epsilon_n=0.
\end{gathered}</span> 由于 <span class="tex-math">\epsilon_1,\cdots,\epsilon_n</span> 线性无关，故得 <span class="tex-math tex-display">k_1-k_{n+1}=\cdots=k_{i-1}-k_{n+1}=-k_{n+1}=k_{i+1}-k_{n+1}=\cdots=k_n-k_{n+1}=0</span> 从而有 <span class="tex-math tex-display">k_1=k_2=\cdots=k_{i-1}=k_{i+1}=\cdots=k_n=k_{n+1}=0</span> 因此可得 <span class="tex-math">\epsilon_1,\cdots,\epsilon_{i-1},\epsilon_{i+1},\cdots,\epsilon_{n+1}</span> 线性无关，于是 (1) 得证.</p>
<p><span class="tex-math">\cdots\cdots</span> 5 分</p>
<p>(2) 由于 <span class="tex-math tex-display">(\epsilon_1,\cdots,\epsilon_{i-1},\epsilon_i,\epsilon_{i+1},\cdots,\epsilon_n)=(\epsilon_1,\cdots,\epsilon_{i-1},\epsilon_{i+1},\cdots,\epsilon_{n+1})A</span> 这里 <span class="tex-math tex-display">A=\begin{pmatrix}
1 &amp; &amp; &amp; -1 &amp; &amp; &amp; \\
 &amp; \ddots &amp; &amp; \vdots &amp; &amp; &amp; \\
 &amp; &amp; 1 &amp; -1 &amp; &amp; &amp; \\
 &amp; &amp; &amp; -1 &amp; 1 &amp; &amp; \\
 &amp; &amp; &amp; -1 &amp; &amp; \ddots &amp; \\
 &amp; &amp; &amp; \vdots &amp; &amp; &amp; 1\\
 &amp; &amp; &amp; -1 &amp; &amp; &amp;
\end{pmatrix}</span> 为两组基之间的过渡矩阵.</p>
<p><span class="tex-math">\cdots\cdots</span> 7 分</p>
<p><span class="tex-math">\forall\alpha\in V</span>，设 <span class="tex-math">\alpha=a_1\epsilon_1+a_2\epsilon_2+\cdots+a_n\epsilon_n</span>，若 <span class="tex-math">a_1,a_2,\cdots,a_n\geq 0</span>，则结论正确，否则令 <span class="tex-math">a_i</span> 是负坐标中绝对值最大者，那么 <span class="tex-math tex-display">\begin{aligned}
\alpha&amp;=(\epsilon_1,\epsilon_2,\cdots,\epsilon_n)\begin{pmatrix}a_1\\ a_2\\ \vdots\\ a_n\end{pmatrix}
=(\epsilon_1,\cdots,\epsilon_{i-1},\epsilon_{i+1},\cdots,\epsilon_{n+1})A\begin{pmatrix}a_1\\ a_2\\ \vdots\\ a_n\end{pmatrix}\\
&amp;=(\epsilon_1,\cdots,\epsilon_{i-1},\epsilon_{i+1},\cdots,\epsilon_{n+1})\begin{pmatrix}a_1-a_i\\ \vdots\\ a_{i-1}-a_i\\ a_{i+1}-a_i\\ \vdots\\ a_n-a_i\\ -a_i\end{pmatrix}
\end{aligned}</span> 于是 <span class="tex-math">\epsilon_1,\cdots,\epsilon_{i-1},\epsilon_{i+1},\cdots,\epsilon_{n+1}</span> 即为所求的一组基.</p>
<p><span class="tex-math">\cdots\cdots</span> 10 分</p>
<p>(3) 设 <span class="tex-math">\alpha=a_1\epsilon_1+a_2\epsilon_2+\cdots+a_n\epsilon_n</span>，且 <span class="tex-math">|a_i|\ (i=1,2,\cdots,n)</span> 互不相同. 设 <span class="tex-math">a_i</span> 是负坐标中绝对值最大者，除了基 <span class="tex-math">\epsilon_1,\cdots,\epsilon_{i-1},\epsilon_{i+1},\cdots,\epsilon_{n+1}</span> 之外，可以证明 <span class="tex-math">\alpha</span> 无论在哪一组基下的坐标都有负的分量. 事实上，对任意的 <span class="tex-math">k\neq i</span> 都有 <span class="tex-math tex-display">\alpha=(\epsilon_1,\epsilon_2,\cdots,\epsilon_n)\begin{pmatrix}a_1\\ a_2\\ \vdots\\ a_n\end{pmatrix}
=(\epsilon_1,\cdots,\epsilon_{k-1},\epsilon_{k+1},\cdots,\epsilon_{n+1})\begin{pmatrix}a_1-a_k\\ \vdots\\ a_i-a_k\\ \vdots\\ a_n-a_k\\ -a_k\end{pmatrix}</span> 其中 <span class="tex-math">a_i-a_k&lt;0</span>，于是知满足 (2) 中非负坐标表示的基是唯一的.</p>
<p><span class="tex-math">\cdots\cdots</span> 15 分</p>
</div>

## 五、（本题 20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A</span> 是数域 <span class="tex-math">F</span> 上的 <span class="tex-math">n</span> 阶矩阵，若 <span class="tex-math">A^2=I_n</span>（<span class="tex-math">I_n</span> 表示单位矩阵），则称 <span class="tex-math">A</span> 为对合矩阵. 试证：</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>若 <span class="tex-math">A</span> 是 <span class="tex-math">n</span> 阶对合矩阵，则 <span class="tex-math tex-display">\operatorname{rank}(I_n+A)+\operatorname{rank}(I_n-A)=n;</span></p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p><span class="tex-math">n</span> 阶对合矩阵 <span class="tex-math">A</span> 一定可以对角化，其相似对角形为 <span class="tex-math">\begin{pmatrix} I_r &amp; 0\\ 0 &amp; -I_{n-r}\end{pmatrix}</span>，其中 <span class="tex-math tex-display">r=\operatorname{rank}(I_n+A);</span></p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>若 <span class="tex-math">A,B</span> 均是 <span class="tex-math">n</span> 阶对合矩阵，且 <span class="tex-math">AB=BA</span>，则存在可逆矩阵 <span class="tex-math">P</span>，使得 <span class="tex-math">P^{-1}AP</span> 和 <span class="tex-math">P^{-1}BP</span> 同时为对角矩阵.</p>
</dd>
</dl>
<p><strong>【解答】</strong> 证明：(1) 因为 <span class="tex-math">A^2=I_n</span>，故有 <span class="tex-math">I_n-A^2=0</span> 即 <span class="tex-math">(I_n+A)(I_n-A)=0</span>，于是 <span class="tex-math">\operatorname{rank}(I_n+A)+\operatorname{rank}(I_n-A)\leq n</span>.</p>
<p>又因为 <span class="tex-math">(I_n+A)+(I_n-A)=2I_n</span>，所以 <span class="tex-math">\operatorname{rank}(I_n+A)+\operatorname{rank}(I_n-A)\geq\operatorname{rank}(2I_n)=n</span>.</p>
<p>从而得 <span class="tex-math tex-display">\operatorname{rank}(I_n+A)+\operatorname{rank}(I_n-A)=n.</span></p>
<p><span class="tex-math">\cdots\cdots</span> 5 分</p>
<p>(2) 先证 <span class="tex-math">A</span> 的特征值为 <span class="tex-math">1</span> 或 <span class="tex-math">-1</span>. 设 <span class="tex-math">\lambda</span> 为 <span class="tex-math">A</span> 的任一特征值，则存在非零向量 <span class="tex-math">\alpha</span>，使得 <span class="tex-math">A\alpha=\lambda\alpha</span>，由 <span class="tex-math">A^2=I_n</span> 可得 <span class="tex-math tex-display">\alpha=A^2\alpha=A(A\alpha)=A(\lambda\alpha)=\lambda^2\alpha</span> 由 <span class="tex-math">\alpha\neq 0</span>，可得 <span class="tex-math">\lambda^2-1=0</span>，所以有 <span class="tex-math">\lambda=1</span> 或 <span class="tex-math">\lambda=-1</span>.</p>
<p><span class="tex-math">\cdots\cdots</span> 8 分</p>
<p>下证对合矩阵一定可以对角化. 因为 <span class="tex-math">A^2=I_n</span>，故 <span class="tex-math">x^2-1=(x+1)(x-1)</span> 为 <span class="tex-math">A</span> 的零化多项式，所以 <span class="tex-math">A</span> 的最小多项式一定为数域 <span class="tex-math">F</span> 上互素的一次因式的乘积，从而可知对合矩阵 <span class="tex-math">A</span> 一定可以对角化.</p>
<p><span class="tex-math">\cdots\cdots</span> 10 分</p>
<p>又因为对合矩阵 <span class="tex-math">A</span> 的特征值为 <span class="tex-math">1</span> 或 <span class="tex-math">-1</span>. 由 (1) 知特征值 <span class="tex-math">\lambda=1</span> 的几何重数 <span class="tex-math">r=\operatorname{rank}(I_n+A)</span>，<span class="tex-math">\lambda=-1</span> 的几何重数为 <span class="tex-math">n-r=\operatorname{rank}(I_n-A)</span>，所以其相似对角形为 <span class="tex-math">\begin{pmatrix} I_r &amp; 0\\ 0 &amp; -I_{n-r}\end{pmatrix}</span>.</p>
<p><span class="tex-math">\cdots\cdots</span> 12 分</p>
<p>可对角化另一证明思路：</p>
<p>[对应于特征值 <span class="tex-math">\lambda=1</span>，有 <span class="tex-math">n-\operatorname{rank}(I_n-A)</span> 个线性无关的特征向量，对应于特征值 <span class="tex-math">\lambda=-1</span>，有 <span class="tex-math">n-\operatorname{rank}(-I_n-A)</span> 个线性无关的特征向量，由 (1) 知，<span class="tex-math">A</span> 共有 <span class="tex-math">n-\operatorname{rank}(I_n-A)+n-\operatorname{rank}(-I_n-A)=n</span> 个线性无关的特征向量，从而 <span class="tex-math">A</span> 一定可以对角化，其相似对角形为 <span class="tex-math">\begin{pmatrix} I_r &amp; 0\\ 0 &amp; -I_{n-r}\end{pmatrix}</span>. <span class="tex-math">\cdots\cdots</span> 参照上面证明给分]</p>
<p>(3) 由于 <span class="tex-math">A</span> 为对合矩阵，故存在可逆矩阵 <span class="tex-math">G</span>，使得 <span class="tex-math tex-display">G^{-1}AG=\begin{pmatrix} I_r &amp; 0\\ 0 &amp; -I_{n-r}\end{pmatrix}</span> 又由 <span class="tex-math">AB=BA</span>，则有 <span class="tex-math tex-display">(G^{-1}AG)(G^{-1}BG)=(G^{-1}BG)(G^{-1}AG).</span> 所以 <span class="tex-math">G^{-1}BG=\begin{pmatrix} B_{11} &amp; 0\\ 0 &amp; B_{22}\end{pmatrix}</span> 为一个准对角矩阵.</p>
<p><span class="tex-math">\cdots\cdots</span> 15 分</p>
<p>由于 <span class="tex-math">B^2=I_n</span> 为对合矩阵，故 <span class="tex-math">B_{11}^2=I_r,\ B_{22}^2=I_{n-r}</span> 也是对合矩阵. 由 (2)，存在可逆矩阵 <span class="tex-math">G_1,G_2</span>，使得 <span class="tex-math tex-display">G^{-1}B_{11}G_1=\begin{pmatrix} I_s &amp; 0\\ 0 &amp; -I_{r-s}\end{pmatrix},\quad
G_2^{-1}B_{22}G_2=\begin{pmatrix} I_t &amp; 0\\ 0 &amp; -I_{n-r-t}\end{pmatrix}</span> 为对角矩阵. 令 <span class="tex-math">P=G\begin{pmatrix} G_1 &amp; 0\\ 0 &amp; G_2\end{pmatrix}</span>，则有 <span class="tex-math">P</span> 可逆，且有 <span class="tex-math">P^{-1}AP,\ P^{-1}BP</span> 同时为对角矩阵.</p>
<p><span class="tex-math">\cdots\cdots</span> 20 分</p>
</div>

## 六、（本题 15 分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(x)</span> 为闭区间 <span class="tex-math">[a,b]</span> 上的连续凹函数，满足 <span class="tex-math">f(a)=0,\ f(b)&gt;0</span> 且 <span class="tex-math">f(x)</span> 在 <span class="tex-math">x=a</span> 处存在非零的右导数. 对 <span class="tex-math">n\geq 2</span>，记 <span class="tex-math tex-display">S_n=\left\{\sum_{k=1}^n kx_k:\ \sum_{k=1}^n kf(x_k)=f(b),\ x_k\in[a,b]\right\}</span></p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>证明对 <span class="tex-math">\forall\alpha\in(0,f(b))</span>，存在唯一 <span class="tex-math">x\in(a,b)</span> 使得 <span class="tex-math">f(x)=\alpha</span>；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>求 <span class="tex-math">\lim\limits_{n\to\infty}(\sup S_n-\inf S_n)</span>.</p>
</dd>
</dl>
<p><strong>【解答】</strong> 解：(1) 因为函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,b]</span> 上连续，于是对 <span class="tex-math">\forall\alpha\in(0,f(b))</span> 在 <span class="tex-math">(a,b)</span> 内至少存在一个点 <span class="tex-math">\xi</span> 使得 <span class="tex-math">f(\xi)=\alpha</span>.</p>
<p><span class="tex-math">\cdots\cdots</span> 1 分</p>
<p>下面证明满足上述要求的点是唯一的。假设 <span class="tex-math">\xi,\eta\in(a,b)</span>，满足 <span class="tex-math">\xi&lt;\eta</span> 及 <span class="tex-math">f(\xi)=f(\eta)=\alpha</span>. 则点 <span class="tex-math">(\eta,f(\eta))=(\eta,\alpha)</span> 落在端点为 <span class="tex-math">(\xi,f(\xi))=(\xi,\alpha)</span>，<span class="tex-math">(b,f(b))</span> 的线段的下方，这与函数的凹性矛盾。</p>
<p><span class="tex-math">\cdots\cdots</span> 3 分</p>
<p>(2) 我们记 <span class="tex-math tex-display">T_n=\left\{(x_1,x_2,\cdots,x_n):\ \sum_{k=1}^n kf(x_k)=f(b),\ x_k\in[a,b]\right\},\quad n\geq 2.</span> 现对 <span class="tex-math">\forall(x_1,\cdots,x_n)\in T_n</span>，由函数的凹性有 <span class="tex-math tex-display">\frac{2f(b)}{n(n+1)}=\frac{\sum_{k=1}^n kf(x_k)}{1+2+\cdots+n}\leq f\left(\frac{x_1+2x_2+\cdots+nx_n}{1+2+\cdots+n}\right)</span></p>
<p><span class="tex-math">\cdots\cdots</span> 5 分</p>
<p>于是， <span class="tex-math tex-display">\frac{x_1+2x_2+\cdots+nx_n}{1+2+\cdots+n}\geq f^{-1}\left(\frac{2f(b)}{n(n+1)}\right),</span> 即 <span class="tex-math tex-display">\sum_{k=1}^n kx_k\geq\frac{n(n+1)}{2}f^{-1}\left(\frac{2f(b)}{n(n+1)}\right)</span> 上面不等式当 <span class="tex-math">x_1=x_2=\cdots=x_n=f^{-1}\left(\frac{2f(b)}{n(n+1)}\right)\in[a,b]</span> 时等号成立。而 <span class="tex-math">(x_1,x_2,\cdots,x_n)=\left(f^{-1}\left(\frac{2f(b)}{n(n+1)}\right),f^{-1}\left(\frac{2f(b)}{n(n+1)}\right),\cdots,f^{-1}\left(\frac{2f(b)}{n(n+1)}\right)\right)\in T_n</span>，于是 <span class="tex-math tex-display">\inf S_n=\frac{n(n+1)}{2}f^{-1}\left(\frac{2f(b)}{n(n+1)}\right)</span></p>
<p><span class="tex-math">\cdots\cdots</span> 8 分</p>
<p>另一方面，连接点 <span class="tex-math">(a,f(a))</span> 与点 <span class="tex-math">(b,f(b))</span> 的直线段落在曲线 <span class="tex-math">y=f(x)</span> 的下方。故有对任意 <span class="tex-math">x\in[a,b]</span> <span class="tex-math tex-display">\frac{f(b)}{b-a}(x-a)\leq f(x),</span> 即 <span class="tex-math tex-display">x\leq\frac{b-a}{f(b)}f(x)+a.</span> 于是 <span class="tex-math tex-display">\sum_{k=1}^n kx_k\leq\frac{b-a}{f(b)}\sum_{k=1}^n kf(x_k)+\frac{n(n+1)}{2}a=b-a+\frac{n(n+1)}{2}a</span></p>
<p><span class="tex-math">\cdots\cdots</span> 10 分</p>
<p>注意，上式的等号当 <span class="tex-math">x_1=b,\ x_2=x_3=\cdots=x_n=a</span> 时达到。而 <span class="tex-math">(x_1,x_2,\cdots,x_n)=(b,a,a,\cdots,a)\in T_n</span>，故有 <span class="tex-math tex-display">\sup S_n=b-a+\frac{n(n+1)}{2}a</span></p>
<p><span class="tex-math">\cdots\cdots</span> 12 分</p>
<p>于是 <span class="tex-math tex-display">\begin{aligned}
\lim_{n\to\infty}(\sup S_n-\inf S_n)&amp;=b-a+\lim_{n\to\infty}\frac{n(n+1)}{2}\left(a-f^{-1}\left(\frac{2f(b)}{n(n+1)}\right)\right)\\
&amp;=b-a+f(b)\lim_{n\to\infty}\frac{a-f^{-1}\left(\frac{2f(b)}{n(n+1)}\right)}{\frac{2f(b)}{n(n+1)}}\\
&amp;=b-a+f(b)\lim_{x\to0+}\frac{a-f^{-1}(x)}{x}=b-a+f(b)\lim_{t\to a^+}\frac{a-t}{f(t)}\\
&amp;=b-a-\frac{f(b)}{f'(a)}
\end{aligned}</span></p>
<p><span class="tex-math">\cdots\cdots</span> 15 分</p>
</div>

## 七、（本题 10 分）

<div class="exam-body" v-pre>
<p>设正项级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{1}{a_n}</span> 收敛. 证明级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{n^2a_n}{S_n^2}</span> 收敛，其中 <span class="tex-math">\displaystyle S_n=\sum_{k=1}^n a_k</span>.</p>
<p><strong>【解答】</strong> 证明：记 <span class="tex-math">S_0=0</span>，<span class="tex-math">\sigma=\sum_{n=1}^{\infty}\frac{1}{a_n}</span>. 则 <span class="tex-math tex-display">\begin{align}
\sum_{n=1}^N\frac{n^2a_n}{S_n^2}&amp;=\sum_{n=1}^N\frac{n^2}{S_n^2}(S_n-S_{n-1})=\frac{1}{a_1}+\sum_{n=2}^N\frac{n^2}{S_n^2}(S_n-S_{n-1}) \\
&amp;\leq\frac{1}{a_1}+\sum_{n=2}^N\frac{n^2}{S_nS_{n-1}}(S_n-S_{n-1})=\frac{1}{a_1}+\sum_{n=2}^N\frac{n^2}{S_{n-1}}-\sum_{n=2}^N\frac{n^2}{S_n} \\
&amp;\phantom{{}={}}\frac{1}{a_1}+\sum_{n=1}^{N-1}\frac{(n+1)^2}{S_n}-\sum_{n=2}^N\frac{n^2}{S_n}\leq\frac{5}{a_1}+2\sum_{n=2}^N\frac{n}{S_n}+\sum_{n=2}^N\frac{1}{S_n} \tag{1}
\end{align}</span></p>
<p><span class="tex-math">\cdots\cdots</span> 4 分</p>
<p>由 Cauchy 不等式 <span class="tex-math tex-display">\sum_{n=2}^N\frac{n}{S_n}\leq\sum_{n=2}^N\frac{n}{S_n}\sqrt{a_n}\frac{1}{\sqrt{a_n}}\leq\left(\sum_{n=1}^N\frac{n^2a_n}{S_n^2}\right)^{1/2}\cdot\left(\sum_{n=1}^N\frac{1}{a_n}\right)^{1/2}</span></p>
<p><span class="tex-math">\cdots\cdots</span> 6 分</p>
<p>则由 (1) <span class="tex-math tex-display">\sum_{n=1}^N\frac{n^2a_n}{S_n^2}\leq\frac{5}{a_1}+2\left(\sum_{n=1}^N\frac{n^2a_n}{S_n^2}\right)^{1/2}\cdot\sqrt{\sigma}+\sigma,</span> 从而得到 <span class="tex-math tex-display">\begin{gathered}
\sum_{n=1}^N\frac{n^2a_n}{S_n^2}-2\left(\sum_{n=1}^N\frac{n^2a_n}{S_n^2}\right)^{1/2}\cdot\sqrt{\sigma}+\sigma\leq\frac{5}{a_1}+2\sigma,\\
\left(\sum_{n=1}^N\frac{n^2a_n}{S_n^2}\right)^{1/2}\leq\sqrt{\sigma}+\sqrt{2\sigma+5/a_1}.
\end{gathered}</span> 于是级数 <span class="tex-math">\sum_{n=1}^{\infty}\frac{n^2a_n}{S_n^2}</span> 收敛。</p>
<p><span class="tex-math">\cdots\cdots</span> 10 分</p>
</div>
