---
title: "第 7 届全国大学生数学竞赛初赛（数学类）试卷及参考解答"
---

# 第 7 届全国大学生数学竞赛初赛（数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-07-prelim-math) / [答案](/math/cmc/cmc-07-prelim-math-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-07-prelim-math-with-answers.pdf) · [⬇️ 下载 PDF（79 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-07-prelim-math-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-07-prelim-math/cmc-07-prelim-math.tex) · [🗂️ 原合集（第 7 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 111-114 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">L_1</span> 和 <span class="tex-math">L_2</span> 是空间中两异面直线。设在标准直角坐标系下直线 <span class="tex-math">L_1</span> 过坐标为 <span class="tex-math">a</span> 的点，以单位向量 <span class="tex-math">v</span> 为直线方向；直线 <span class="tex-math">L_2</span> 过坐标为 <span class="tex-math">b</span> 的点，以单位向量 <span class="tex-math">w</span> 为直线方向；</p>
<p>1) 证明：存在唯一点 <span class="tex-math">P\in L_1</span> 和 <span class="tex-math">Q\in L_2</span> 使得两点连线 <span class="tex-math">PQ</span> 同时垂直于 <span class="tex-math">L_1</span> 和 <span class="tex-math">L_2</span>。</p>
<p><strong>【解答】</strong> (1)：过直线 <span class="tex-math">L_2</span> 上一点和线性无关向量 <span class="tex-math">v</span> 和 <span class="tex-math">w</span> 作平面 <span class="tex-math">\sigma</span>，则直线 <span class="tex-math">L_2</span> 落在平面 <span class="tex-math">\sigma</span> 上，且直线 <span class="tex-math">L_1</span> 平行于平面 <span class="tex-math">\sigma</span>. 过 <span class="tex-math">L_1</span> 作平面 <span class="tex-math">\tau</span> 垂直于 <span class="tex-math">\sigma</span>，记两平面的交线为 <span class="tex-math">L_1^*</span>. 设两直线 <span class="tex-math">L_1^*</span> 和 <span class="tex-math">L_2</span> 的交点为 <span class="tex-math">Q</span>，过 <span class="tex-math">Q</span> 做平面 <span class="tex-math">\sigma</span> 的法线，交直线 <span class="tex-math">L_1</span> 为 <span class="tex-math">P</span>，则 <span class="tex-math">PQ</span> 同时垂直于 <span class="tex-math">L_1</span> 和 <span class="tex-math">L_2</span>.</p>
<p>设 <span class="tex-math">X=P+sv\in L_1</span>，<span class="tex-math">Y=Q+tw\in L_2</span> 也使得 <span class="tex-math">XY</span> 同时垂直于 <span class="tex-math">L_1</span> 和 <span class="tex-math">L_2</span>，则有 <span class="tex-math tex-display">\overrightarrow{XY}=\overrightarrow{PQ}-sv+tw</span> 垂直于 <span class="tex-math">v</span> 和 <span class="tex-math">w</span>，故有 <span class="tex-math tex-display">-s+(v\cdot w)t=0\ \text{和}\ -s(v\cdot w)+t=0.</span> 由于 <span class="tex-math">(v.w)^2&lt;1</span>，我们得到 <span class="tex-math">s=t=0</span>，即 <span class="tex-math">X=P</span>，<span class="tex-math">Y=Q</span>，这样 <span class="tex-math">P,Q</span> 存在且唯一.</p>
<p>2) 求 <span class="tex-math">P</span> 点和 <span class="tex-math">Q</span> 点的坐标（用 <span class="tex-math">a,b,v,w</span> 表示）。</p>
<p><strong>【解答】</strong> (2)：设 <span class="tex-math">P=a+sv\in L_1</span>，<span class="tex-math">Q=b+tw\in L_2</span>，因为 <span class="tex-math tex-display">\overrightarrow{PQ}=\lambda v\times w\Rightarrow (b-a)-sv+tw=\lambda v\times w.</span> 于是有 <span class="tex-math tex-display">(b-a)\cdot v-s+t(v\cdot w)=0,\quad (b-a)\cdot w-s(v\cdot w)+t=0,</span> 故有 <span class="tex-math tex-display">s=\frac{(b-a)\cdot\bigl(v-(v\cdot w)w\bigr)}{1-(v\cdot w)^2},\quad t=\frac{(b-a)\cdot\bigl(w-(v\cdot w)v\bigr)}{1-(v\cdot w)^2}</span> 得到 <span class="tex-math tex-display">P=a+\frac{(b-a)\cdot\bigl(v-(v\cdot w)w\bigr)}{1-(v\cdot w)^2}\,v,\quad Q=b+\frac{(b-a)\cdot\bigl(w-(v\cdot w)v\bigr)}{1-(v\cdot w)^2}\,w.</span></p>
</div>

## 二、（本题 20 分）

<div class="exam-body" v-pre>
<p><span class="tex-math">A</span> 为 4 阶复方阵，它满足关于迹的关系式 <span class="tex-math">\operatorname{tr}A^i=i,\ i=1,2,3,4</span>. 求 <span class="tex-math">A</span> 的行列式。</p>
<p><strong>【解答】</strong> <span class="tex-math">|A|=\dfrac{1}{24}</span>. 过程如下：</p>
<p>首先，记 <span class="tex-math">A</span> 的 4 个特征值为 <span class="tex-math">\lambda_1,\lambda_2,\lambda_3,\lambda_4</span>，<span class="tex-math">A</span> 的特征多项式为 <span class="tex-math tex-display">p(\lambda)=\lambda^4+a_3\lambda^3+a_2\lambda^2+a_1\lambda+a_0,</span> 则由 <span class="tex-math">p(\lambda)=(\lambda-\lambda_1)(\lambda-\lambda_2)(\lambda-\lambda_3)(\lambda-\lambda_4)</span> 可知 <span class="tex-math tex-display">\begin{cases}
a_3=-(\lambda_1+\lambda_2+\lambda_3+\lambda_4),\\
a_2=\lambda_1\lambda_2+\lambda_1\lambda_3+\lambda_1\lambda_4+\lambda_2\lambda_3+\lambda_2\lambda_4+\lambda_3\lambda_4,\\
a_1=-(\lambda_1\lambda_2\lambda_3+\lambda_1\lambda_2\lambda_4+\lambda_1\lambda_3\lambda_4+\lambda_4\lambda_2\lambda_3),\\
a_0=|A|=\lambda_1\lambda_2\lambda_3\lambda_4.
\end{cases}</span> 齐次，由于迹在相似变换下保持不变，故由 <span class="tex-math">A</span> 的约当标准型（或 Schur 分解），有 <span class="tex-math tex-display">\begin{cases}
\lambda_1+\lambda_2+\lambda_3+\lambda_4=1 &amp; \cdots\cdots\cdots\cdots(1)\\
\lambda_1^2+\lambda_2^2+\lambda_3^2+\lambda_4^2=2 &amp; \cdots\cdots\cdots\cdots(2)\\
\lambda_1^3+\lambda_2^3+\lambda_3^3+\lambda_4^3=3 &amp; \cdots\cdots\cdots\cdots(3)\\
\lambda_1^4+\lambda_2^4+\lambda_3^4+\lambda_4^4=4 &amp; \cdots\cdots\cdots\cdots(4)
\end{cases}</span> 由(1)和(2)得 <span class="tex-math">a_2=\lambda_1\lambda_2+\lambda_1\lambda_3+\lambda_1\lambda_4+\lambda_2\lambda_3+\lambda_2\lambda_4+\lambda_3\lambda_4=-\dfrac12</span>. 由(1)两边立方得 <span class="tex-math tex-display">\begin{align*}
1={}&amp;\lambda_1^3+\lambda_2^3+\lambda_3^3+\lambda_4^3+3\lambda_1^2(\lambda_2+\lambda_3+\lambda_4)\\
&amp;+3\lambda_2^2(\lambda_1+\lambda_3+\lambda_4)+3\lambda_3^2(\lambda_1+\lambda_2+\lambda_4)+3\lambda_4^2(\lambda_1+\lambda_2+\lambda_3)-6a_1
\end{align*}</span> 再由(1)(2)(3)，可以得到 <span class="tex-math tex-display">1=3+3\bigl(\lambda_1^2+\lambda_2^2+\lambda_3^2+\lambda_4^2\bigr)-3\bigl(\lambda_1^3+\lambda_2^3+\lambda_3^3+\lambda_4^3\bigr)-6a_1,\quad a_1=-\frac16</span> 最后，由 <span class="tex-math">p(\lambda)=\lambda^4-\lambda^3-\dfrac12\lambda^2-\dfrac16\lambda+a_0</span>，得 <span class="tex-math">\begin{cases}p(\lambda_1)=0\\ \quad\vdots\\ p(\lambda_4)=0\end{cases}</span> 相加得 <span class="tex-math tex-display">4-3-\frac12\times 2-\frac16\times 1+4a_0=0\Rightarrow a_0=\frac{1}{24},</span> 即 <span class="tex-math">|A|=\dfrac{1}{24}</span>.</p>
</div>

## 三、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A</span> 为 <span class="tex-math">n</span> 阶方阵，其 <span class="tex-math">n</span> 个特征值皆为偶数。试证明关于 <span class="tex-math">X</span> 的矩阵方程 <span class="tex-math tex-display">X+AX-XA^2=0</span> 只有零解。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">C=I+A</span>，<span class="tex-math">B=A^2</span>，<span class="tex-math">A</span> 的 <span class="tex-math">n</span> 个特征值为 <span class="tex-math">\lambda_1,\lambda_2,\cdots,\lambda_n</span>，则 <span class="tex-math">B</span> 的 <span class="tex-math">n</span> 个特征值为 <span class="tex-math">\lambda_1^2,\lambda_2^2,\cdots,\lambda_n^2</span>；<span class="tex-math">C</span> 的 <span class="tex-math">n</span> 个特征值为 <span class="tex-math">\mu_1=\lambda_1+1,\ \mu_2=\lambda_2+1,\ \cdots,\ \mu_n=\lambda_n+1</span>；<span class="tex-math">C</span> 的特征多项式为 <span class="tex-math tex-display">p_C(\lambda)=(\lambda-\mu_1)(\lambda-\mu_2)\cdots(\lambda-\mu_n).</span> 若 <span class="tex-math">X</span> 为 <span class="tex-math">X+AX-XA^2=0</span> 的解，则有 <span class="tex-math">CX=XB</span>；进而有 <span class="tex-math tex-display">C^2X=XB^2,\ \cdots,\ C^kX=XB^k,\ \cdots,</span> 结果有 <span class="tex-math">0=p_C(C)X=Xp_C(B)=X(B-\mu_1I)\cdots(B-\mu_nI)</span>. 注意到 <span class="tex-math">B</span> 的 <span class="tex-math">n</span> 个特征值皆为偶数，而 <span class="tex-math">C</span> 的 <span class="tex-math">n</span> 个特征值皆为奇数，所以 <span class="tex-math">B-\mu_1I,\cdots,B-\mu_nI</span> 皆为可逆矩阵，结果由 <span class="tex-math tex-display">0=X(B-\mu_1I)\cdots(B-\mu_nI)</span> 立即可得 <span class="tex-math">X=0</span>.</p>
</div>

## 四、（本题 15 分）

<div class="exam-body" v-pre>
<p>数量 <span class="tex-math">\{a_n\}</span> 满足关系式 <span class="tex-math">a_{n+1}=a_n+\dfrac{n}{a_n}</span>，<span class="tex-math">a_1&gt;0</span>。</p>
<p>求证：<span class="tex-math">\displaystyle\lim_{n\to\infty}n(a_n-n)</span> 存在。</p>
<p><strong>【解答】</strong> <span class="tex-math">a_2=a_1+\dfrac{1}{a_1}\ge 2</span>，若 <span class="tex-math">a_n\ge n</span>，则 <span class="tex-math tex-display">a_{n+1}-(n+1)=a_n+\frac{n}{a_n}-n-1=\left(1-\frac{1}{a_n}\right)(a_n-n)\ge 0</span> 故 <span class="tex-math">a_n\ge n</span>，<span class="tex-math">\forall n\ge 2</span> 且 <span class="tex-math">a_n-n</span> 单调递减.</p>
<p>令 <span class="tex-math">b_n=n(a_n-n)</span>，则 <span class="tex-math tex-display">\begin{align*}
b_{n+1}&amp;=(n+1)(a_{n+1}-n-1)=(n+1)\left(a_n+\frac{n}{a_n}-n-1\right)\\
&amp;=(a_n-n)(n+1)\left(1-\frac{1}{a_n}\right)=\left(1+\frac1n\right)\left(1-\frac{1}{a_n}\right)b_n\\
&amp;=\left(1+\frac{a_n-n}{na_n}-\frac{1}{na_n}\right)b_n=(1+R_n)b_n
\end{align*}</span> 其中 <span class="tex-math">R_n=\dfrac{a_n-n}{na_n}-\dfrac{1}{na_n}</span>，从而 <span class="tex-math">b_n=b_2\displaystyle\prod_{k=2}^{n-1}(1+R_k)</span>. 考察 <span class="tex-math">R_n</span>. <span class="tex-math tex-display">|R_n|\le\left|\frac{a_n-n}{na_n}\right|+\frac{1}{na_n}\le\frac{1+|a_2-2|}{n^2},\quad n\ge 2.</span> 结果由 <span class="tex-math">\displaystyle\lim\prod_{k=2}^{n-1}(1+R_k)</span> 存在知 <span class="tex-math">\displaystyle\lim_{n\to\infty}n(a_n-n)</span> 存在.</p>
</div>

## 五、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 是 <span class="tex-math">[0,+\infty)</span> 上有界连续函数，<span class="tex-math">h(x)</span> 是 <span class="tex-math">[0,+\infty)</span> 上连续函数，且 <span class="tex-math tex-display">\int_0^{+\infty}|h(t)|\,\mathrm{d}t=a&lt;1.</span> 构造函数序列： <span class="tex-math tex-display">\begin{equation*}
g_0(x)=f(x),\quad g_n(x)=f(x)+\int_0^x h(t)g_{n-1}(t)\,\mathrm{d}t,\quad n=1,2,\cdots \tag{1}
\end{equation*}</span> 求证：<span class="tex-math">\{g_n(x)\}</span> 收敛于一个连续函数，并求极限函数。</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">M=\sup|f(x)|</span>. 因而 <span class="tex-math">|g_0(x)|\le M</span>. 假设 <span class="tex-math tex-display">|g_{n-1}(x)|\le\bigl(1+a+\cdots+a^{n-1}\bigr)M.</span> 由(1)可得 <span class="tex-math tex-display">\begin{align*}
|g_n(x)|&amp;\le|f(x)|+\int_0^x|h(t)|\,|g_{n-1}(t)|\,\mathrm{d}t\\
&amp;\le M+\int_0^{+\infty}|h(t)|\bigl(1+a+\cdots+a^{n-1}\bigr)M\,\mathrm{d}t\\
&amp;=M+a\bigl(1+a+\cdots+a^{n-1}\bigr)M=\bigl(1+a+\cdots+a^{n-1}+a^n\bigr)M
\end{align*}</span> 因此 <span class="tex-math">|g_n(x)|\le\dfrac{1-a^{n+1}}{1-a}M</span>. 由(1)可得 <span class="tex-math tex-display">g_n(x)-g_{n-1}(x)=\int_0^x h(t)\bigl[g_{n-1}(t)-g_{n-2}(t)\bigr]\,\mathrm{d}t,</span> 由此可得 <span class="tex-math">\sup|g_n(x)-g_{n-1}(x)|\le a\sup|g_{n-1}(t)-g_{n-2}(t)|</span>，从而 <span class="tex-math tex-display">\sup|g_n(x)-g_{n-1}(x)|\le a^{n-1}\sup|g_1(t)-g_0(t)|\le a^nM</span> 由于 <span class="tex-math">a\in[0,1)</span>，从上面的这个式子可以知道函数项级数 <span class="tex-math">\displaystyle\sum_{n=1}^{+\infty}\bigl(g_n(x)-g_{n-1}(x)\bigr)</span> 在 <span class="tex-math">[0,+\infty)</span> 上一致收敛，即函数列 <span class="tex-math">\{g_n(x)\}</span> 在 <span class="tex-math">[0,+\infty)</span> 上一致收敛. 因为函数列的每一项都连续，因而其极限函数 <span class="tex-math">g(x)</span> 也是连续函数.</p>
<p>在(1)的两边取极限，有 <span class="tex-math tex-display">\begin{equation*}
g(x)=f(x)+\int_0^x h(t)g(t)\,\mathrm{d}t, \tag{2}
\end{equation*}</span> 记 <span class="tex-math">\varphi(x)=\displaystyle\int_0^x h(t)g(t)\,\mathrm{d}t</span>，<span class="tex-math">H(x)=\displaystyle\int_0^x h(t)\,\mathrm{d}t</span> 则两个函数可导，且 <span class="tex-math tex-display">\varphi'(x)=h(x)g(x),\quad H'(x)=h(x).</span> 由(2)可得 <span class="tex-math tex-display">\varphi'(x)-h(x)\varphi(x)=h(x)f(x).</span> 因而 <span class="tex-math">\bigl[e^{-H(x)}\varphi(x)\bigr]'=e^{-H(x)}h(x)f(x)</span>. 两边同时积分，得 <span class="tex-math tex-display">e^{-H(x)}\varphi(x)=\int_0^x e^{-H(t)}h(t)f(t)\,\mathrm{d}t.</span> 即 <span class="tex-math">\varphi(x)=e^{H(x)}\displaystyle\int_0^x e^{-H(t)}h(t)f(t)\,\mathrm{d}t</span>. 将其代入(2)就可以得到 <span class="tex-math tex-display">g(x)=f(x)+e^{H(x)}\int_0^x e^{-H(t)}h(t)f(t)\,\mathrm{d}t.</span></p>
</div>

## 六、（本题 20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 是 <span class="tex-math">R</span> 上有下界或者有上界的连续函数且存在正数 <span class="tex-math">a</span> 使得 <span class="tex-math tex-display">f(x)+a\int_{x-1}^x f(t)\,\mathrm{d}t\quad\text{为常数。}</span> 求证：<span class="tex-math">f(x)</span> 必为常数。</p>
<p><strong>【解答】</strong> 不妨设 <span class="tex-math">f(x)</span> 有下界. 设 <span class="tex-math tex-display">m=\inf_{x\in R}f(x),\quad g(x)=f(x)-m,</span> 则 <span class="tex-math">g(x)</span> 为非负连续函数，且 <span class="tex-math tex-display">\begin{equation*}
A=g(x)+a\int_{x-1}^x g(t)\,\mathrm{d}t \tag{1}
\end{equation*}</span> 为非负函常数.</p>
<p>由(1)知 <span class="tex-math">g(x)</span> 时可微函数，且 <span class="tex-math tex-display">g'(x)+a\bigl(g(x)-g(x-1)\bigr)=0.</span> 由此，<span class="tex-math">\bigl[e^{ax}g(x)\bigr]'=ae^{ax}g(x-1)\ge 0</span>. 这说明 <span class="tex-math">e^{ax}g(x)</span> 是递增函数. 由(1)可得 <span class="tex-math tex-display">\begin{align*}
A&amp;=g(x)+a\int_{x-1}^x e^{at}g(t)e^{-at}\,\mathrm{d}t\le g(x)+ae^{ax}g(x)\int_{x-1}^x e^{-at}\,\mathrm{d}t\\
&amp;=g(x)+e^{ax}g(x)\left(e^{-a(x-1)}-e^{-ax}\right)=e^ag(x)
\end{align*}</span> 由此可得 <span class="tex-math">g(x)\ge Ae^{-a}</span>.</p>
<p>由 <span class="tex-math">g(x)</span> 的定义可知，<span class="tex-math">g(x)</span> 的下确界为 0，因此 <span class="tex-math">A=0</span>. 再根据(1)可知 <span class="tex-math">g(x)</span> 恒等于 0，即 <span class="tex-math">f(x)</span> 为常数.</p>
</div>
