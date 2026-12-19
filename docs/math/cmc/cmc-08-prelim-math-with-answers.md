---
title: "第 8 届全国大学生数学竞赛初赛（数学类）试卷及参考解答"
---

# 第 8 届全国大学生数学竞赛初赛（数学类）试卷及参考解答

<div class="exam-links">

[试题](/math/cmc/cmc-08-prelim-math) / [答案](/math/cmc/cmc-08-prelim-math-answers) / **试题+答案** · [下载 PDF（88 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-08-prelim-math-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-08-prelim-math/cmc-08-prelim-math.tex)

</div>

## 一、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">S</span> 是空间中的一个椭球面. 设方向为常向量 <span class="tex-math">V</span> 的一束平行光照射 <span class="tex-math">S</span>，其中部分光线与 <span class="tex-math">S</span> 相切，它们的切点在 <span class="tex-math">S</span> 上形成一条曲线 <span class="tex-math">\Gamma</span>. 证明：<span class="tex-math">\Gamma</span> 落在一张过椭球中心的平面上。</p>
<p><strong>【解答】</strong> <strong>【证明 1】</strong>：在空间中取直角坐标系，记椭球面 <span class="tex-math">S</span> 的方程为： <span class="tex-math tex-display">\frac{x^2}{a^2}+\frac{y^2}{b^2}+\frac{z^2}{c^2}=1,\quad V=(\alpha,\beta,\gamma).</span> 设 <span class="tex-math">(x,y,z)\in\Gamma</span>，则光束中的光线 <span class="tex-math tex-display">l(t)=(x+y+z)+t(\alpha,\beta,\gamma),\quad t\in R</span> <span class="exam-errata">（勘误：上式 <span class="tex-math">(x+y+z)</span> 应为点坐标 <span class="tex-math">(x,y,z)</span>）</span> 是椭球面 <span class="tex-math">S</span> 的切线.</p>
<p>由于每条切线与椭球面有且仅有一个交点，故 <span class="tex-math">t=0</span> 是方程 <span class="tex-math tex-display">\frac{(x+t\alpha)^2}{a^2}+\frac{(y+t\beta)^2}{b^2}+\frac{(z+t\gamma)^2}{c^2}=1</span> 的唯一解. 由于 <span class="tex-math">(x,y,z)\in\Gamma\subset S</span>，上述方程化为 <span class="tex-math tex-display">\left(\frac{\alpha^2}{a^2}+\frac{\beta^2}{b^2}+\frac{\gamma^2}{c^2}\right)t^2+2\left(\frac{\alpha}{a^2}x+\frac{\beta}{b^2}y+\frac{\gamma}{c^2}z\right)t=0</span> 这个方程只有 <span class="tex-math">t=0</span> 的唯一解，当且仅当 <span class="tex-math">\dfrac{\alpha}{a^2}x+\dfrac{\beta}{b^2}y+\dfrac{\gamma}{c^2}z=0</span>. 这是一个过原点的平面方程，故 <span class="tex-math">\gamma</span><span class="exam-errata">（勘误：应为 <span class="tex-math">\Gamma</span>）</span>落在过椭球面中心的一张平面上.</p>
<p><strong>【证明 2】</strong>：在空间中做仿射变换，将椭球面映成圆球面. 这时平行光束映成平行光束，切线映成切线，切点映成切点，椭球中心映成球面中心.</p>
<p>由于平行光束照圆球面的所有切线的切点是一个大圆，它落在过球心的平面上，而放射变换将平面映成平面，故 <span class="tex-math">\Gamma</span> 落在一张椭球面中心的平面上.</p>
</div>

## 二、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">n</span> 为奇数，<span class="tex-math">A,B</span> 为两个实 <span class="tex-math">n</span> 阶方阵，且 <span class="tex-math">BA=0</span>. 记 <span class="tex-math">A+J_A</span> 的特征值集合为 <span class="tex-math">S_1</span>，<span class="tex-math">B+J_B</span> 的特征值集合为 <span class="tex-math">S_2</span>，其中 <span class="tex-math">J_A,J_B</span> 分别表示 <span class="tex-math">A,B</span> 的 Jordan 标准型. 求证：<span class="tex-math">0\in S_1\cup S_2</span>.</p>
<p><strong>【解答】</strong> <strong>【证明】</strong>：由秩不等式 <span class="tex-math">\operatorname{rank}A+\operatorname{rank}B\le\operatorname{rank}(BA)+n</span>，得 <span class="tex-math">\operatorname{rank}A+\operatorname{rank}B\le n</span>. 结果 <span class="tex-math tex-display">\operatorname{rank}A\le\frac n2\ \text{或}\ \operatorname{rank}B\le\frac n2.</span> 注意到 <span class="tex-math">n</span> 为奇数，故有 <span class="tex-math">\operatorname{rank}A&lt;\dfrac n2</span> 或 <span class="tex-math">\operatorname{rank}B&lt;\dfrac n2</span> 成立.</p>
<p>若 <span class="tex-math">\operatorname{rank}A&lt;\dfrac n2</span>，则 <span class="tex-math">\operatorname{rank}(A+J_A)\le\operatorname{rank}A+\operatorname{rank}J_A&lt;n</span>，故 <span class="tex-math">0\in S_1</span>；</p>
<p>或 <span class="tex-math">\operatorname{rank}B&lt;\dfrac n2</span>，则 <span class="tex-math">\operatorname{rank}(B+J_B)\le\operatorname{rank}B+\operatorname{rank}J_B&lt;n</span>，故 <span class="tex-math">0\in S_2</span>.</p>
<p>所以最终有 <span class="tex-math">0\in S_1\cup S_2</span>.</p>
</div>

## 三、（本题 20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A_1,\cdots,A_{2017}</span> 为 2016 阶实方阵. 证明关于 <span class="tex-math">x_1,\cdots,x_{2017}</span> 的方程 <span class="tex-math tex-display">\det\left(x_1A_1+\cdots+x_{2017}A_{2017}\right)=0</span> 至少有一组非零实数解，其中 <span class="tex-math">\det</span> 表示行列式.</p>
<p><strong>【解答】</strong> <strong>【证明】</strong>：记 <span class="tex-math">A_1=\left(p_1^{(1)},\cdots,p_{2016}^{(1)}\right),\cdots,A_{2017}=\left(p_1^{(2017)},\cdots,p_{2016}^{(2017)}\right)</span>. 考虑线性方程组 <span class="tex-math tex-display">x_1p_1^{(1)}+\cdots+x_{2017}p_1^{(2017)}=0.</span> 由于未知数个数大于方程个数，故该线性方程组必有非零解 <span class="tex-math">(c_1,\cdots,c_{2017})</span>. 从而 <span class="tex-math">c_1A_1+\cdots+c_{2017}A_{2017}</span> 的第一列为 0，更有 <span class="tex-math tex-display">\det\left(c_1A_1+\cdots+c_{2017}A_{2017}\right)=0.</span></p>
</div>

## 四、（本题 20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f_0(x),f_1(x)</span> 是 <span class="tex-math">[0,1]</span> 上正连续函数，满足 <span class="tex-math">\displaystyle\int_0^1f_0(x)\,\mathrm{d}x\le\int_0^1f_1(x)\,\mathrm{d}x</span>. 设 <span class="tex-math tex-display">f_{n+1}(x)=\frac{2f_n^2(x)}{f_n(x)+f_{n-1}(x)},\quad n=1,2,\cdots.</span> 求证：数列 <span class="tex-math">a_n=\displaystyle\int_0^1f_n(x)\,\mathrm{d}x</span>，<span class="tex-math">n=1,2,\cdots</span> 单调递增且收敛.</p>
<p><strong>【解答】</strong> <strong>【证明】</strong>：因为 <span class="tex-math tex-display">\begin{align*}
&amp;\int_0^1\frac{f_1^2(x)}{f_1(x)+f_0(x)}\,\mathrm{d}x-\int_0^1\frac{f_0^2(x)}{f_1(x)+f_0(x)}\,\mathrm{d}x\\
={}&amp;\int_0^1\frac{f_1^2(x)-f_0^2(x)}{f_1(x)+f_0(x)}\,\mathrm{d}x=\int_0^1f_1(x)\,\mathrm{d}x-\int_0^1f_0(x)\,\mathrm{d}x\ge0.
\end{align*}</span> 所以 <span class="tex-math tex-display">\begin{align*}
a_2-a_1&amp;=2\int_0^1\frac{f_1^2(x)}{f_1(x)+f_0(x)}\,\mathrm{d}x-\int_0^1f_1(x)\,\mathrm{d}x\\
&amp;=\int_0^1\frac{f_1^2(x)}{f_1(x)+f_0(x)}\,\mathrm{d}x-\int_0^1\frac{f_1(x)f_0(x)}{f_1(x)+f_0(x)}\,\mathrm{d}x\\
&amp;\ge\frac12\int_0^1\frac{f_1^2(x)+f_0^2(x)}{f_1(x)+f_0(x)}\,\mathrm{d}x-\int_0^1\frac{f_1(x)f_0(x)}{f_1(x)+f_0(x)}\,\mathrm{d}x\\
&amp;=\int_0^1\frac{\left[f_1(x)-f_0(x)\right]^2}{2\left[f_1(x)+f_0(x)\right]}\,\mathrm{d}x\ge0.
\end{align*}</span> 归纳地可以证明 <span class="tex-math">a_{n+1}\ge a_n</span>，<span class="tex-math">n=1,2,\cdots</span>.</p>
<p>由于 <span class="tex-math">f_0,f_0</span><span class="exam-errata">（勘误：应为 <span class="tex-math">f_0,f_1</span>）</span>为正的连续函数，可取常数 <span class="tex-math">k\ge1</span>，使得 <span class="tex-math">f_1\le kf_0</span>. 设 <span class="tex-math">c_1=k</span>. 根据递推关系式可以归纳证明 <span class="tex-math tex-display">\begin{equation*}
f_n(x)\le c_nf_{n-1}(x),\tag{1}
\end{equation*}</span> 其中 <span class="tex-math">c_{n+1}=\dfrac{2c_n}{c_n+1}</span>，<span class="tex-math">n=0,1,\cdots</span>. 容易证明 <span class="tex-math">\{c_n\}</span> 单调递减且趋于 1，且 <span class="tex-math tex-display">\frac{c_n}{c_n+1}\le\frac{k}{k+1}.</span> 以下证明 <span class="tex-math">\{a_n\}</span> 收敛. 由 (1) 可得 <span class="tex-math">a_{n+1}\le c_{n+1}a_n</span>. 因此 <span class="tex-math tex-display">c_{n+1}a_{n+1}\le\frac{2c_{n+1}}{c_n+1}c_na_n=\frac{4c_n}{(c_n+1)^2}c_na_n\le c_na_n.</span> 这就说明 <span class="tex-math">\{c_na_n\}</span> 是正单调递减数列，因而收敛. 注意到 <span class="tex-math">\{c_n\}</span> 收敛到 1，可知 <span class="tex-math">\{a_n\}</span> 收敛，且有 <span class="tex-math">\displaystyle\lim_{n\to\infty}a_n\le c_1a_1=ka_1</span>.</p>
</div>

## 五、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\alpha&gt;1</span>. 求证：不存在 <span class="tex-math">[0,+\infty)</span> 上的正可导函数 <span class="tex-math">f(x)</span> 满足 <span class="tex-math tex-display">\begin{equation*}
f'(x)\ge f^{\alpha}(x),\quad x\in[0,+\infty).\tag{1}
\end{equation*}</span></p>
<p><strong>【解答】</strong> <strong>【证明】</strong>：若 <span class="tex-math">f(x)</span> 是这样的函数，则 <span class="tex-math">f'(x)&gt;0</span>. 因此 <span class="tex-math">f(x)</span> 是严格递增函数. （1）可以表示为 <span class="tex-math tex-display">\left(\frac{1}{\alpha-1}f^{1-\alpha}(x)+x\right)'\le0.</span> 这说明 <span class="tex-math">\dfrac{1}{\alpha-1}f^{1-\alpha}(x)+x</span> 是单调递减函数. 因而 <span class="tex-math tex-display">\frac{1}{\alpha-1}f^{1-\alpha}(x+1)+(x+1)\le\frac{1}{\alpha-1}f^{1-\alpha}(x)+x,</span> 即 <span class="tex-math">\alpha-1\le f^{1-\alpha}(x)-f^{1-\alpha}(x+1)&lt;f^{1-\alpha}(x)</span>. 因此有 <span class="tex-math">f^{\alpha-1}(x)&lt;\dfrac{1}{\alpha-1}</span>. 从而 <span class="tex-math">f(x)</span> 是有界函数.</p>
<p>从 <span class="tex-math">f(x)</span> 的严格递增性，可知 <span class="tex-math">\displaystyle\lim_{x\to+\infty}f(x)</span> 收敛. 由微分中值定理，存在 <span class="tex-math">\xi\in(x,x+1)</span>，使得 <span class="tex-math tex-display">f(x+1)-f(x)=f'(\xi)\ge f^{\alpha}(x)\le f^{\alpha}(0)&gt;0.</span> <span class="exam-errata">（勘误：上式 <span class="tex-math">\le f^{\alpha}(0)</span> 应为 <span class="tex-math">\ge f^{\alpha}(0)</span>）</span> 令 <span class="tex-math">x\to+\infty</span>，上式左端趋于 0，可得矛盾！</p>
</div>

## 六、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x),g(x)</span> 是 <span class="tex-math">[0,1]</span> 区间上的单调递增函数，满足 <span class="tex-math tex-display">0\le f(x),g(x)\le1,\quad\int_0^1f(x)\,\mathrm{d}x=\int_0^1g(x)\,\mathrm{d}x.</span> 求证：<span class="tex-math">\displaystyle\int_0^1\bigl|f(x)-g(x)\bigr|\,\mathrm{d}x\le\frac12</span>.</p>
<p><strong>【解答】</strong> <strong>【证明】</strong>：由于 <span class="tex-math">f,g</span> 可用单调阶梯函数逼近，故可不妨设它们都是单调增的阶梯函数. 令 <span class="tex-math">h(x)=f(x)-g(x)</span>，则对 <span class="tex-math">\forall x,y\in[0,1]</span>，有 <span class="tex-math">\bigl|h(x)-g(x)\bigr|\le1</span><span class="exam-errata">（勘误：应为 <span class="tex-math">\bigl|h(x)-h(y)\bigr|\le1</span>）</span>.</p>
<p>事实上，对 <span class="tex-math">x\ge y</span>，我们有 <span class="tex-math tex-display">\begin{align*}
-1\le-\bigl(g(x)-g(y)\bigr)&amp;\le h(x)-h(y)\\
&amp;=f(x)-f(y)-\bigl(g(x)-g(y)\bigr)\le f(x)-f(y)\le1
\end{align*}</span> 对 <span class="tex-math">x&lt;y</span>，有 <span class="tex-math tex-display">-1\le f(x)-f(y)\le h(x)-h(y)\le g(y)-g(x)\le1.</span> 现记 <span class="tex-math tex-display">C_1=\bigl\{x\in[0,1]\bigm| f(x)\ge g(x)\bigr\},\quad C_2=\bigl\{x\in[0,1]\bigm| f(x)&lt;g(x)\bigr\},</span> 则 <span class="tex-math">C_1,C_2</span> 分别为有限个互不相交区间的并，且由 <span class="tex-math">\displaystyle\int_0^1f\,\mathrm{d}x=\int_0^1g\,\mathrm{d}x</span>，有 <span class="tex-math tex-display">\int_{C_1}h\,\mathrm{d}x=-\int_{C_2}h\,\mathrm{d}x.</span> 让 <span class="tex-math">|C_i|\ (i=1,2)</span> 表示 <span class="tex-math">C_i</span> 所含的那些区间的长度之和，则 <span class="tex-math tex-display">|C_1|+|C_2|=1.</span> 于是 <span class="tex-math tex-display">\begin{align*}
2\int_0^1|f-g|\,\mathrm{d}x&amp;=2\left(\int_{C_1}h\,\mathrm{d}x-\int_{C_2}h\,\mathrm{d}x\right)\\
&amp;\le\left(\frac{|C_2|}{|C_1|}\int_{C_1}h\,\mathrm{d}x+\frac{|C_1|}{|C_2|}\int_{C_2}(-h)\,\mathrm{d}x\right)+\int_{C_1}h\,\mathrm{d}x-\int_{C_2}h\,\mathrm{d}x\\
&amp;=\left(\frac{1}{|C_1|}\int_{C_1}h\,\mathrm{d}x+\frac{1}{|C_2|}\int_{C_2}(-h)\,\mathrm{d}x\right)\\
&amp;\le\sup_{C_1}h+\sup_{C_2}(-h)\le1.
\end{align*}</span> 注意，上式中最后一个不等式来自 <span class="tex-math">\bigl|h(x)-h(y)\bigr|\le1</span>，另外，若有某个 <span class="tex-math">|C_i|</span> 等于 0，则结论显然成立.</p>
</div>
