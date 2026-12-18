---
title: "第 7 届全国大学生数学竞赛决赛（数学类高年级组）试卷及参考解答"
---

# 第 7 届全国大学生数学竞赛决赛（数学类高年级组）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-07-final-math-upper) / [答案](/math/cmc/cmc-07-final-math-upper-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-07-final-math-upper-with-answers.pdf) · [⬇️ 下载 PDF（115 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-07-final-math-upper-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-07-final-math-upper/cmc-07-final-math-upper.tex) · [🗂️ 原合集（第 45-46 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 270-275 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、填空题（共 4 小题，每小题 5 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">\Gamma</span> 为形如下列形式的 2016 阶矩阵全体：矩阵的每行每列只有一个非零元素，且该非零元素为 1，则 <span class="tex-math">\sum\limits_{A\in\Gamma}|A|=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">0</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>令 <span class="tex-math">a_n=\displaystyle\int_0^{\frac{\pi}{4}}\tan^n x\,\mathrm{d}x</span>. 若 <span class="tex-math">\sum\limits_{n=1}^{\infty}a_n^p</span> 收敛，则 <span class="tex-math">p</span> 取值范围<span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">p&gt;1</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">D:x^2+2y^2\le 2x+4y</span>，则积分 <span class="tex-math">I=\displaystyle\iint\limits_D(x+y)\,\mathrm{d}x\,\mathrm{d}y=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">3\sqrt{2}\pi</span>.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>若实向量 <span class="tex-math">X=(a,b,c)</span> 的三个分量 <span class="tex-math">a,b,c</span> 满足 <span class="tex-math">\begin{pmatrix}a &amp; b\\ 0 &amp; c\end{pmatrix}^{2016}=I_2</span>，则 <span class="tex-math">X=</span><span class="blank"></span>或<span class="blank"></span>或<span class="blank"></span>或<span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">(1,0,1),\ (-1,0,-1),\ (1,t,-1),\ (-1,t,1),\ t\in\mathbb{R}</span>.</p>
</dd>
</dl>
</div>

## 二、（本题 15 分）

<div class="exam-body" v-pre>
<p>在空间直角坐标系中，设 <span class="tex-math">S</span> 为椭圆柱面 <span class="tex-math">x^2+2y^2=1</span>，<span class="tex-math">\sigma</span> 是空间中的平面，它与 <span class="tex-math">S</span> 的交集为一个圆. 求所有这样平面 <span class="tex-math">\sigma</span> 的法向量.</p>
<p><strong>【解答】</strong> 由于形如 <span class="tex-math">\alpha x+\beta y+\gamma=0</span> 的平面与 <span class="tex-math">S</span> 只能交于直线或空集，所以可以设平面 <span class="tex-math">\sigma</span> 的方程为 <span class="tex-math">z=\alpha x+\beta y+\gamma</span>，它与 <span class="tex-math">S</span> 交线为圆.</p>
<p>令 <span class="tex-math">x=\cos\theta,\ y=\dfrac{1}{\sqrt{2}}\sin\theta</span>，则 <span class="tex-math">\sigma</span> 与 <span class="tex-math">S</span> 的交线可表示为 <span class="tex-math tex-display">\Gamma(\theta)=\left(\cos\theta,\ \frac{1}{\sqrt{2}}\sin\theta,\ \alpha\cos\theta+\frac{\beta}{\sqrt{2}}\sin\theta+\gamma\right),\quad \theta\in[0,2\pi].</span> 由于 <span class="tex-math">\Gamma(\theta)</span> 是一个圆，所以它到一个定点 <span class="tex-math">P=(a,b,c)</span> 的距离为常数 <span class="tex-math">R</span>. 于是有恒等式 <span class="tex-math tex-display">(\cos\theta-a)^2+\left(\frac{1}{\sqrt{2}}\sin\theta-b\right)^2+\left(\alpha\cos\theta+\frac{\beta}{\sqrt{2}}\sin\theta+\gamma-c\right)^2=R^2.</span> 利用 <span class="tex-math">\cos^2\theta=\dfrac{1+\cos2\theta}{2},\ \sin^2\theta=\dfrac{1-\cos2\theta}{2}</span>，可以将上式写成 <span class="tex-math tex-display">A\cos2\theta+B\sin2\theta+C\cos\theta+D\sin\theta+E=0,</span> 其中 <span class="tex-math">A,B,C,D,E</span> 为常数. 由于这样的方程对所有的 <span class="tex-math">\theta\in[0,2\pi]</span> 恒成立，所以 <span class="tex-math tex-display">A=B=C=D=E=0.</span> 特别地，我们得到 <span class="tex-math tex-display">A=\frac{1}{2}\left(\alpha^2+1\right)-\frac{1}{4}\left(\beta^2+1\right)=0,\quad B=\frac{1}{\sqrt{2}}\alpha\beta=0.</span> 于是得到 <span class="tex-math">\alpha=0,\ \beta=\pm1</span>，平面 <span class="tex-math">\sigma</span> 的法向量为 <span class="tex-math tex-display">(-\alpha,-\beta,1)=(0,1,1)\ \text{或}\ (0,-1,1)\ \text{的非零倍数}.</span></p>
</div>

## 三、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A,B</span> 为 <span class="tex-math">n</span> 阶实对称矩阵. 证明 <span class="tex-math">\operatorname{tr}\left((AB)^2\right)\le\operatorname{tr}\left(A^2B^2\right)</span>.</p>
<p><strong>【解答】</strong> 存在可逆方阵 <span class="tex-math">T</span> 使得 <span class="tex-math">T^{-1}AT=\tilde{A}</span> 为对角阵. 令 <span class="tex-math">T^{-1}BT=\tilde{B}</span>，则 <span class="tex-math tex-display">\operatorname{tr}\left((AB)^2\right)=\operatorname{tr}\left((\tilde{A}\tilde{B})^2\right),\quad \operatorname{tr}\left(A^2B^2\right)=\operatorname{tr}\left(\tilde{A}^2\tilde{B}^2\right).</span> 令 <span class="tex-math">\tilde{A}=\operatorname{diag}(a_{11},\cdots,a_{nn}),\ \tilde{B}=(b_{ij})_{n\times n}</span>，则 <span class="tex-math tex-display">\begin{align*}
\operatorname{tr}\left((\tilde{A}\tilde{B})^2\right)&amp;=\sum_{i,j=1}^{n}a_{ii}a_{jj}b_{ij}b_{ji}=\sum_{1\le i&lt;j\le n}2a_{ii}a_{jj}b_{ij}^2+\sum_{i=1}^{n}a_{ii}^2b_{ii}^2,\\
\operatorname{tr}\left(\tilde{A}^2\tilde{B}^2\right)&amp;=\sum_{i,j=1}^{n}a_{ii}^2b_{ij}^2=\sum_{1\le i&lt;j\le n}\left(a_{ii}^2+a_{jj}^2\right)b_{ij}^2+\sum_{i=1}^{n}a_{ii}^2b_{ii}^2.
\end{align*}</span> 于是 <span class="tex-math tex-display">\operatorname{tr}\left((\tilde{A}\tilde{B})^2\right)-\operatorname{tr}\left(\tilde{A}^2\tilde{B}^2\right)=-\sum_{1\le i&lt;j\le n}\left(a_{ii}-a_{jj}\right)^2b_{ij}^2\le0.</span></p>
</div>

## 四、（本题 20 分）

<div class="exam-body" v-pre>
<p>设单位圆 <span class="tex-math">\Gamma</span> 的外切 <span class="tex-math">n</span> 边形 <span class="tex-math">A_1A_2\cdots A_n</span> 各边与 <span class="tex-math">\Gamma</span> 分别切于 <span class="tex-math">B_1,B_2,\cdots,B_n</span>. 令 <span class="tex-math">P_A,P_B</span> 分别表示多边形 <span class="tex-math">A_1A_2\cdots A_n</span> 与 <span class="tex-math">B_1,B_2,\cdots,B_n</span> 的周长. 求证：<span class="tex-math">P_A^{\frac{1}{3}}P_B^{\frac{2}{3}}&gt;2\pi</span>.</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">\Gamma</span> 的圆心为 <span class="tex-math">O</span>，<span class="tex-math">\alpha_i=\dfrac{1}{2}\angle B_iOB_{i+1}</span>，<span class="tex-math">B_{n+1}=B_1</span>，则 <span class="tex-math tex-display">P_A=2\sum_{i=1}^{n}\tan\alpha_i,\quad P_B=2\sum_{i=1}^{n}\sin\alpha_i.</span> 先证：当 <span class="tex-math">0&lt;x&lt;\dfrac{\pi}{2}</span> 时，有 <span class="tex-math tex-display">\begin{equation*}
\tan^{\frac{1}{3}}x\sin^{\frac{2}{3}}x&gt;x. \tag{1}
\end{equation*}</span> 令 <span class="tex-math">g(x)=\dfrac{\sin x}{\cos^{\frac{1}{3}}x}-x</span>，则 <span class="tex-math">g(0)=0</span>， <span class="tex-math tex-display">g'(x)=\frac{\cos^{\frac{4}{3}}x+\frac{1}{3}\cos^{-\frac{2}{3}}x\sin^2x}{\cos^{\frac{2}{3}}x}-1
=\frac{2\cos^2x+1}{3\cos^{\frac{4}{3}}x}-1
&gt;\frac{3\sqrt[3]{\cos^2x\cos^2x\cdot1}}{3\cos^{\frac{4}{3}}x}-1=0,</span> 故 <span class="tex-math">g(x)</span> 严格单调递增，因而 <span class="tex-math">g(x)&gt;g(0)=0</span>. (1) 得证. <span class="tex-math tex-display">\begin{align*}
P_A^{\frac{1}{3}}P_B^{\frac{2}{3}}&amp;=2\left(\sum_{i=1}^{n}\tan\alpha_i\right)^{\frac{1}{3}}\left(\sum_{i=1}^{n}\sin\alpha_i\right)^{\frac{2}{3}}
=2\left(\sum_{i=1}^{n}\left(\tan^{\frac{1}{3}}\alpha_i\right)^3\right)^{\frac{1}{3}}\left(\sum_{i=1}^{n}\left(\sin^{\frac{2}{3}}\alpha_i\right)^{\frac{3}{2}}\right)^{\frac{2}{3}}\\
&amp;\ge2\sum_{i=1}^{n}\tan^{\frac{1}{3}}\alpha_i\sin^{\frac{2}{3}}\alpha_i&gt;2\sum_{i=1}^{n}\alpha_i=2\pi.
\end{align*}</span></p>
</div>

## 五、（本题 10 分，抽象代数）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">u_1,v_1,u_2,v_2</span> 为群 <span class="tex-math">G</span> 中的元素，满足 <span class="tex-math tex-display">u_1v_1=v_1u_1=u_2v_2=v_2u_2.</span> 若 <span class="tex-math">u_1,u_2</span> 的阶均为 8，<span class="tex-math">v_1,v_2</span> 的阶均为 13. 证明：<span class="tex-math">u_1u_2</span> 的阶为 4 及 <span class="tex-math">v_1v_2</span> 的阶为 13.</p>
<p><strong>【解答】</strong> 首先，令 <span class="tex-math tex-display">\begin{gather*}
G_1=(u_1),\quad G_2=(v_1),\quad G_3=(u_2),\quad G_4=(v_2),\\
T=\left\{g_1g_2\mid g_1\in G_1,\ g_2\in G_2\right\},\quad H=\left\{g_3g_4\mid g_3\in G_3,\ g_4\in G_4\right\},
\end{gather*}</span> 则 <span class="tex-math">T,H</span> 均为 <span class="tex-math">G</span> 的 Abel 群. 进一步，由 <span class="tex-math">(8,13)=1</span> 可知： <span class="tex-math tex-display">G_1\cap G_2=\{e\},\quad G_3\cap G_4=\{e\},</span> 结果，<span class="tex-math">T=G_1G_2</span> 为内直积分解，<span class="tex-math">H=G_3G_4</span> 为内直积分解.</p>
<p>其次，分别计算 <span class="tex-math">u_1v_1,\ u_2v_2</span> 的阶.</p>
<p>若 <span class="tex-math">(u_1v_1)^x=e</span>，则 <span class="tex-math">u_1^xv_1^x=e</span>，由 <span class="tex-math">T=G_1G_2</span> 为内直积分解，得 <span class="tex-math">u_1^x=e,\ v_1^x=e</span>，从而 <span class="tex-math">8\mid x,\ 13\mid x</span>，故 <span class="tex-math">o(u_1v_1)=8\times13</span>，即有 <span class="tex-math">T=(u_1v_1)</span>. 同理知，<span class="tex-math">o(u_2v_2)=8\times13</span>，即有 <span class="tex-math">H=(u_2v_2)</span>. 注意到 <span class="tex-math">u_1v_1=u_2v_2</span>，故 <span class="tex-math">T=H</span>.</p>
<p>第三，<span class="tex-math">u_2\in G_3\subseteq H=T</span>，故 <span class="tex-math">u_2</span> 可表示为 <span class="tex-math">u_2=g_1g_2,\ g_1\in G_1,\ g_2\in G_2</span>. 结果 <span class="tex-math">u_2^8=g_1^8g_2^8</span>，即 <span class="tex-math">g_2^8=e</span>.</p>
<p>令 <span class="tex-math">g_2=v_1^t</span>，于是 <span class="tex-math">v_1^{8t}=e</span>，得 <span class="tex-math">13\mid 8t</span>，故 <span class="tex-math">g_2=3</span>（原文如此），由此得 <span class="tex-math">u_2\in G_1</span>；同理可知 <span class="tex-math">v_2\in G_2</span>.</p>
<p>第四，在此考虑 <span class="tex-math">u_1v_1=u_2v_2</span> 以及 <span class="tex-math">T=G_1G_2</span> 为内直积分解，因此有 <span class="tex-math">u_1=u_2,\ v_1=v_2</span>.</p>
<p>最后，直接计算可知，<span class="tex-math">u_1u_2</span> 的阶为 4，<span class="tex-math">v_1v_2</span> 的阶为 13.</p>
</div>

## 六、（本题 10 分，实变函数）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">E\subset\mathbb{R}^1</span>，<span class="tex-math">E</span> 是 <span class="tex-math">L-</span>可测的，若 <span class="tex-math">m(E)&gt;a&gt;0</span>，则存在无内点的有界闭集 <span class="tex-math">F\subset E</span>，使得 <span class="tex-math">m(F)=a</span>.</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">E_1=E-Q</span>，其中 <span class="tex-math">Q</span> 是有理数集，则 <span class="tex-math">E_1</span> 无内点且 <span class="tex-math">m(E_1)=m(E)</span>.</p>
<p>1) 存在闭集 <span class="tex-math">E_2\subset E_1</span>，使得 <span class="tex-math">a&lt;m(E_2)&lt;m(E_1)=m(E)</span>.</p>
<p>对 <span class="tex-math">m(E_1)&gt;a+q&gt;a</span> 的正实数 <span class="tex-math">q</span>，由测度的连续性知，<span class="tex-math">\exists A\subset E_1</span>，使得 <span class="tex-math">m(A)=a+q</span>. 由可测集的定义，对 <span class="tex-math">\dfrac{q}{2}</span>，<span class="tex-math">\exists</span> 闭集 <span class="tex-math">E_2\subset A</span>，使得 <span class="tex-math">m(A-E_2)&lt;\dfrac{q}{2}</span>，于是 <span class="tex-math tex-display">m(E_1)=m(A)-m(A-E_2)&gt;a+q-\frac{q}{2}&gt;a+\frac{q}{2}&gt;a. \quad\text{（原文如此）}</span> 又 <span class="tex-math">m(E_2)\le m(A)=a+q&lt;m(E_1)</span>，即 <span class="tex-math tex-display">a&lt;m(E_2)&lt;m(E_1)=m(E).</span></p>
<p>2) 令 <span class="tex-math">f(x)=m\left(E_2\cap[-x,x]\right),\ x\in\mathbb{R}</span>，可证 <span class="tex-math">f(x)</span> 是连续单增函数且 <span class="tex-math tex-display">f(0)=0,\quad \lim_{x\to+\infty}f(x)=m(E_2)&gt;a.</span> 由连续函数的介值性定理知：<span class="tex-math">\exists r&gt;0</span>，使得 <span class="tex-math tex-display">f(r)=m\left(E_2\cap[-r,r]\right)=a.</span> 令 <span class="tex-math">F=E_2\cap[-r,r]</span>，则 <span class="tex-math">F</span> 为无内点的有界闭集且 <span class="tex-math">F\subset E,\ m(F)=a</span>.</p>
</div>

## 七、（本题 10 分，微分几何）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\gamma(s),\ s\in[0,l]</span> 是空间中一条光滑闭曲线，以弧长为参数，且曲率 <span class="tex-math">k&gt;0</span>. 设 <span class="tex-math">\beta:[0,l]\to S^2</span> 为单位球面上由 <span class="tex-math">\gamma(s)</span> 的单位主法向量构成的一条简单闭曲线 <span class="tex-math">B</span>. 证明：<span class="tex-math">B</span> 将球面分成面积相等的两个部分.</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">e_1,e_2,e_3</span> 为曲线 <span class="tex-math">\gamma</span> 的 Frenet 标架： <span class="tex-math tex-display">e_1=\frac{d\gamma}{ds},\quad e_2=\frac{1}{k}\frac{d^2\gamma}{ds^2},\quad e_3=e_1\times e_2.</span> 则有 <span class="tex-math">\dfrac{\mathrm{d}e_1}{\mathrm{d}s}=ke_2,\ \dfrac{\mathrm{d}e_2}{\mathrm{d}s}=-ke_1+\tau e_3,\ \dfrac{\mathrm{d}e_3}{\mathrm{d}s}=-\tau e_2</span>，其中 <span class="tex-math">\tau</span> 为曲线 <span class="tex-math">\gamma</span> 的挠率.</p>
<p>设 <span class="tex-math">\beta=e_2:[0,l]\to S^2</span> 为球面上的简单曲线，它的弧长参数为 <span class="tex-math">\tilde{s}</span>，于是有： <span class="tex-math tex-display">\frac{\mathrm{d}\beta}{\mathrm{d}s}=-ke_1+\tau e_3,\quad \frac{\mathrm{d}\tilde{s}}{\mathrm{d}s}=\sqrt{k^2+\tau^2}.</span> 球面在 <span class="tex-math">\beta(s)</span> 点的单位法向量为 <span class="tex-math">\beta</span>，曲线 <span class="tex-math">\beta(s)</span> 的切向量为 <span class="tex-math">\dfrac{\mathrm{d}\beta}{\mathrm{d}s}=-ke_1+\tau e_3</span>，所以曲线 <span class="tex-math">\beta(s)</span> 的球面上的法向量 <span class="tex-math">\tilde{e}_2</span> 为 <span class="tex-math tex-display">\tilde{e}_2=\frac{\beta\times\dfrac{\mathrm{d}\beta}{\mathrm{d}s}}{\left|\beta\times\dfrac{\mathrm{d}\beta}{\mathrm{d}s}\right|}=\frac{(\tau e_1+ke_3)}{\sqrt{k^2+\tau^2}}.</span> 于是，曲线 <span class="tex-math">\beta</span> 在球面上的测地曲率 <span class="tex-math tex-display">\begin{align*}
k_g&amp;=\frac{\mathrm{d}^2\beta}{\mathrm{d}\tilde{s}^2}\cdot\tilde{e}_2=\left(\frac{\mathrm{d}^2\beta}{\mathrm{d}s^2}\left(\frac{\mathrm{d}s}{\mathrm{d}\tilde{s}}\right)^2+\frac{\mathrm{d}\beta}{\mathrm{d}s}\frac{\mathrm{d}^2s}{\mathrm{d}\tilde{s}^2}\right)\cdot\tilde{e}_2\\
&amp;=\frac{1}{\left(k^2+\tau^2\right)^{3/2}}\left(-\frac{\mathrm{d}k}{\mathrm{d}s}e_1+\frac{\mathrm{d}\tau}{\mathrm{d}s}e_3\right)\cdot\left(\tau e_1+ke_3\right)\\
&amp;=\frac{1}{\left(k^2+\tau^2\right)^{3/2}}\left(k\frac{\mathrm{d}\tau}{\mathrm{d}s}-\tau\frac{\mathrm{d}k}{\mathrm{d}s}\right).
\end{align*}</span> 故有 <span class="tex-math tex-display">\begin{align*}
\int_B k_g\,\mathrm{d}\tilde{s}&amp;=\int_0^l\frac{1}{\left(k^2+\tau^2\right)^{3/2}}\left(k\frac{\mathrm{d}\tau}{\mathrm{d}s}-\tau\frac{\mathrm{d}k}{\mathrm{d}s}\right)\sqrt{k^2+\tau^2}\,\mathrm{d}s\\
&amp;=\int_0^l\frac{1}{k^2+\tau^2}\left(k\frac{\mathrm{d}\tau}{\mathrm{d}s}-\tau\frac{\mathrm{d}k}{\mathrm{d}s}\right)\,\mathrm{d}s=\int_0^l\frac{\mathrm{d}}{\mathrm{d}s}\left(\arg\tan\frac{\tau}{k}\right)\,\mathrm{d}s=\arg\tan\frac{\tau}{k}\bigg|_0^l=0,
\end{align*}</span> 其中用到闭曲线性质：<span class="tex-math">k(0)=k(l),\ \tau(0)=\tau(l)</span>. 由于 <span class="tex-math">B</span> 为简单闭曲线，它围成球面一个单连通区域 <span class="tex-math">D</span>. 由 Gauss-Bonett 定理，有 <span class="tex-math tex-display">\int_B k_g\,\mathrm{d}\tilde{s}=\int_D K\,\mathrm{d}S=2\pi.</span> 对球面而言，Gauss 曲率 <span class="tex-math">K=1</span>，故区域 <span class="tex-math">D</span> 的面积 <span class="tex-math">|D|=2\pi</span>，为球面面积的一半.</p>
</div>

## 八、（本题 10 分，数值分析）

<div class="exam-body" v-pre>
<p>实系数多项式 <span class="tex-math">p(x)</span> 的模 1 范数定义为： <span class="tex-math tex-display">\|p\|_1:=\int_0^1|p(x)|\,\mathrm{d}x.</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求二次实系数多项式 <span class="tex-math">p(x)</span> 使得 <span class="tex-math">p(x)\le x^3</span>，对任意 <span class="tex-math">x\in[0,1]</span> 成立，且 <span class="tex-math">\left\|x^3-p(x)\right\|_1</span> 达到最小.</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">q(x)=x^3-p(x)</span>. 我们证明 <span class="tex-math">q(x)</span> 具有形式：<span class="tex-math">q(x)=xJ^2(x)</span>，其中 <span class="tex-math">J(x)</span> 为一次多项式. 首先说明 <span class="tex-math">q(x)</span> 的根都为实数. 实际上 <span class="tex-math">q(x)</span> 必有一个实根 <span class="tex-math">\alpha_1</span>，如另两个为一对共轭复根，则 <span class="tex-math">q(x)</span> 具有形式： <span class="tex-math tex-display">q(x)=(x-\alpha_1)\left(x^2+ax+b\right),\quad\text{且}\ a^2-4b&lt;0.</span> 由于 <span class="tex-math">q(x)\ge0,\ \alpha_1\le0,\ q(x)&gt;x\left(x+\dfrac{a}{2}\right)^2</span>，<span class="tex-math">\displaystyle\int_0^1q(x)\,\mathrm{d}x&gt;\int_0^1x\left(x+\frac{a}{2}\right)^2\,\mathrm{d}x</span>. 这与 <span class="tex-math">\left\|q(x)\right\|_1</span> 达到最小矛盾！因此，<span class="tex-math">q(x)</span> 三个根都为实数，设为 <span class="tex-math">\alpha_1,\alpha_2,\alpha_3</span>.</p>
<p>若 <span class="tex-math">q(x)</span> 的三个互不相等，则 <span class="tex-math tex-display">\alpha_i\le0,\quad \int_0^1q(x)\,\mathrm{d}x\ge\int_0^1x^3\,\mathrm{d}x&gt;\int_0^1x\left(x-\frac{1}{2}\right)^2\,\mathrm{d}x</span> 矛盾！因此 <span class="tex-math">q(x)</span> 有两个相等，设 <span class="tex-math">\alpha_2=\alpha_3</span>. 故 <span class="tex-math tex-display">q(x)=(x-\alpha_1)(x-\alpha_2)^2,</span> 并且 <span class="tex-math">\alpha_1=0</span> 时 <span class="tex-math">\displaystyle\int_0^1q(x)\,\mathrm{d}x</span> 会更小.</p>
<p>由于 <span class="tex-math">\displaystyle\int_0^1q(x)\,\mathrm{d}x=\frac{1}{12}\left(6\alpha_2^2-8\alpha_2+3\right)</span>，当 <span class="tex-math">\alpha_2=\dfrac{2}{3}</span>，即 <span class="tex-math">p(x)=x^3-q(x)=\dfrac{4}{3}x^2-\dfrac{4}{9}x</span> 时，<span class="tex-math">\left\|x^3-p(x)\right\|_1</span> 最小.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求三次实系数多项式 <span class="tex-math">p(x)</span> 使得 <span class="tex-math">p(x)\le x^4</span>，对任意 <span class="tex-math">x\in[0,1]</span> 成立，且 <span class="tex-math">\left\|x^4-p(x)\right\|_1</span> 达到最小.</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">q(x)=x^4-p(x)</span>. 类似于 1 的分析，<span class="tex-math">q(x)</span> 的根都为实数，且都为重根. 即 <span class="tex-math">q(x)=J^2(x)</span>，其中 <span class="tex-math">J(x)</span> 为二次多项式. 设 <span class="tex-math">J(x)=x^2+ax+b</span>，则 <span class="tex-math tex-display">f(a,b):=\int_0^1q(x)\,\mathrm{d}x=\frac{1}{5}+\frac{1}{2}a+\frac{2}{3}b+\frac{1}{3}a^2+ab+b^2.</span> 由 <span class="tex-math">\dfrac{\partial f}{\partial a}=\dfrac{2}{3}a+b+\dfrac{1}{2}=0,\ \dfrac{\partial f}{\partial b}=a+2b+\dfrac{2}{3}=0</span>，解得 <span class="tex-math">a=-1,\ b=\dfrac{1}{6}</span>，因此得 <span class="tex-math tex-display">p(x)=x^4-\left(x^2-x+\frac{1}{6}\right)^2=2x^3-\frac{4}{3}x^2+\frac{1}{3}x-\frac{1}{36}.</span></p>
</dd>
</dl>
</div>

## 九、（本题 10 分，复变函数）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">D=\left\{z\in\mathbb{C}:|z|&lt;1\right\}</span> 是单位圆盘，<span class="tex-math">f(z)</span> 在 <span class="tex-math">D</span> 上解析，<span class="tex-math">f(0)=0</span>，且在 <span class="tex-math">D</span> 上有 <span class="tex-math">\operatorname{Re}f(z)\le1</span>. 求证：在 <span class="tex-math">D</span> 上有 <span class="tex-math">\operatorname{Re}f(z)\le\dfrac{2|z|}{1+|z|}</span>.</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">\varepsilon&gt;0,\ g(z)=1+\varepsilon-f(z)</span>，则 <span class="tex-math">g(z)</span> 在 <span class="tex-math">D</span> 上解析， <span class="tex-math tex-display">g(0)=1+\varepsilon&gt;0,\quad \operatorname{Re}g(z)=1+\varepsilon-\operatorname{Re}f(z)\ge\varepsilon&gt;0.</span> 因而 <span class="tex-math tex-display">\left|\frac{g(z)-g(0)}{g(z)+g(0)}\right|^2=\frac{|g(z)|^2-2(1+\varepsilon)\operatorname{Re}g(z)+(1+\varepsilon)^2}{|g(z)|^2+2(1+\varepsilon)\operatorname{Re}g(z)+(1+\varepsilon)^2}&lt;1.</span> 所以 <span class="tex-math">\dfrac{g(z)-g(0)}{g(z)+g(0)}</span> 是一个将 <span class="tex-math">D</span> 映入 <span class="tex-math">D</span>，将 0 映到 0 的解析函数，根据 Schwarz 引理，有 <span class="tex-math tex-display">\left|\frac{g(z)-g(0)}{g(z)+g(0)}\right|\le|z|.</span> 令 <span class="tex-math">\varepsilon\to0</span>，得到 <span class="tex-math">\dfrac{|f(z)|}{|2-f(z)|}\le|z|</span>. 两边平方得 <span class="tex-math tex-display">|f(z)|^2\le|z|^2\left(4-4\operatorname{Re}f(z)+|f(z)|^2\right),</span> 即 <span class="tex-math">\left(1-|z|^2\right)|f(z)|^2\le4|z|^2\left(1-\operatorname{Re}f(z)\right)</span>.</p>
<p>由于 <span class="tex-math">\left(\operatorname{Re}f(z)\right)^2\le|f(z)|^2</span>，从上式可得 <span class="tex-math tex-display">\left(\operatorname{Re}f(z)+\frac{2|z|^2}{1-|z|^2}\right)^2\le\frac{4|z|^2}{\left(1-|z|^2\right)^2}.</span> 由此即得 <span class="tex-math tex-display">\operatorname{Re}f(z)\le\frac{2|z|}{1-|z|^2}-\frac{2|z|^2}{1-|z|^2}=\frac{2|z|}{1+|z|}.</span></p>
</div>

## 十、（本题 10 分，概率统计）

<div class="exam-body" v-pre>
<p>甲袋中有 <span class="tex-math">N-1\ (N&gt;1)</span> 个白球和 1 个黑球，乙袋中有 <span class="tex-math">N</span> 个白球，每次从甲乙两袋中分别取出一个球并交换放入另一袋中，这样经过了 <span class="tex-math">n</span> 次，求黑球出现在甲袋中的概率 <span class="tex-math">p_n</span>，并计算 <span class="tex-math">\lim\limits_{n\to\infty}p_n</span>.</p>
<p><strong>【解答】</strong> 用 <span class="tex-math">A_n</span> 表示事件：“经 <span class="tex-math">n</span> 次试验后，黑球出现在甲袋中”，<span class="tex-math">\tilde{A}_n</span> 表示事件“经 <span class="tex-math">n</span> 次试验后，黑球出现在乙袋中”，<span class="tex-math">C_n</span> 表示事件“第 <span class="tex-math">n</span> 次从黑球所在的袋中取出一个白球”. 记 <span class="tex-math tex-display">p_n=P(A_n),\quad q_n=P(\tilde{A}_n)=1-p_n,\quad n=1,2,\cdots</span> 当 <span class="tex-math">n\ge1</span> 时，由全概率公式得 <span class="tex-math tex-display">\begin{align*}
p_n&amp;=P(A_n\mid A_{n-1})P(A_{n-1})+P(A_n\mid\tilde{A}_{n-1})P(\tilde{A}_{n-1})\\
&amp;=P(C_n\mid A_{n-1})P(A_{n-1})+P(\tilde{C}_n\mid\tilde{A}_{n-1})P(\tilde{A}_{n-1})\\
&amp;=p_{n-1}\cdot\frac{N-1}{N}+q_{n-1}\cdot\frac{1}{N}=\frac{N-1}{N}p_{n-1}+\frac{1}{N}\left(1-p_{n-1}\right).
\end{align*}</span> 因此可得递推等式 <span class="tex-math">p_n=\dfrac{N-2}{N}p_{n-1}+\dfrac{1}{N}\ (n\ge1)</span>.</p>
<p>由初始条件 <span class="tex-math">p_0=1</span>，于是由递推关系式并利用等比级数求和公式，得 <span class="tex-math tex-display">\begin{align*}
p_n&amp;=\frac{1}{N}+\frac{1}{N}\cdot\frac{N-2}{N}+\cdots+\frac{1}{N}\left(\frac{N-2}{N}\right)^{n-1}+\left(\frac{N-2}{N}\right)^n\\
&amp;=\frac{1}{N}\cdot\frac{1-\left(\dfrac{N-2}{N}\right)^n}{1-\left(\dfrac{N-2}{N}\right)}+\left(\frac{N-2}{N}\right)^n=\frac{1}{2}+\frac{1}{2}\left(\frac{N-2}{N}\right)^n.
\end{align*}</span> 故黑球出现在甲袋中的概率为 <span class="tex-math">\dfrac{1}{2}+\dfrac{1}{2}\left(\dfrac{N-2}{N}\right)^n</span>. 若 <span class="tex-math">N=2</span>，则对任何 <span class="tex-math">n</span>，有 <span class="tex-math">p_n=\dfrac{1}{2}</span>；若 <span class="tex-math">N&gt;2</span>，则有 <span class="tex-math">\lim\limits_{n\to\infty}p_n=\dfrac{1}{2}</span>.</p>
</div>
