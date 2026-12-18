---
title: "第 12 届全国大学生数学竞赛决赛（非数学类）试卷及参考解答"
---

# 第 12 届全国大学生数学竞赛决赛（非数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-12-final-nonmath) / [答案](/math/cmc/cmc-12-final-nonmath-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-12-final-nonmath-with-answers.pdf) · [⬇️ 下载 PDF（95 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-12-final-nonmath-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-12-final-nonmath/cmc-12-final-nonmath.tex) · [🗂️ 原合集（第 85-86 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 420-425 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、填空题（本题满分 30 分，每小题 6 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>极限 <span class="tex-math">\displaystyle\lim_{n\to\infty}\sum_{k=1}^{n}\frac{k}{n^2}\sin^2\left(1+\frac{k}{n}\right)=\underline{\hspace{3cm}}</span>.</p>
<p><strong>【解答】</strong> 由等价无穷小和定积分的定义，得 <span class="tex-math tex-display">\begin{aligned}
\lim_{n\to\infty}\sum_{k=1}^{n}\frac{k}{n^2}\sin^2\left(1+\frac{k}{n}\right)&amp;=\int_0^1 x\sin^2(1+x)\,\mathrm{d}x\\
&amp;=\frac{1}{8}(2-2\sin 4-\cos 4+\cos 2).
\end{aligned}</span></p>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>设 <span class="tex-math">P_0(1,1,-1)</span>，<span class="tex-math">P_1(2,-1,0)</span> 为空间的两点，则函数 <span class="tex-math">u=xyz+e^{xyz}</span> 在点 <span class="tex-math">P_0</span> 处沿 <span class="tex-math">\overrightarrow{P_0P_1}</span> 方向的方向导数为<span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\overrightarrow{P_0P_1}</span> 方向的单位向量为 <span class="tex-math">\vec{l}=\dfrac{1}{\sqrt{6}}(1,-2,1)</span>，且 <span class="tex-math tex-display">\begin{aligned}
u_x\big|_{P_0}&amp;=yz\left(1+e^{xyz}\right)\Big|_{P_0}=-\left(1+e^{-1}\right)\\
u_y\big|_{P_0}&amp;=xz\left(1+e^{xyz}\right)\Big|_{P_0}=-\left(1+e^{-1}\right)\\
u_z\big|_{P_0}&amp;=xy\left(1+e^{xyz}\right)\Big|_{P_0}=1+e^{-1}
\end{aligned}</span> 因此方向导数为 <span class="tex-math">\left.\dfrac{\partial u}{\partial l}\right|_{P_0}=\dfrac{2}{\sqrt{6}}\left(1+e^{-1}\right)</span>.</p>
</dd>
<dt><span>3、</span></dt>
<dd>
<p>记空间曲线 <span class="tex-math">\Gamma:\begin{cases}x^2+y^2+z^2=a^2\\ x+y+z=0\end{cases}\ (a&gt;0)</span>，则积分 <span class="tex-math">\displaystyle\oint_\Gamma(1+x)^2\,\mathrm{d}s=\underline{\hspace{2cm}}</span>.</p>
<p><strong>【解答】</strong> 由积分的对称性和被积函数定义在曲线上，得 <span class="tex-math tex-display">\begin{aligned}
\int_\Gamma(1+x)^2\,\mathrm{d}s&amp;=\int_\Gamma\left(1+2x+x^2\right)\,\mathrm{d}s\\
&amp;=\int_\Gamma\,\mathrm{d}s+\frac{2}{3}\int_\Gamma(x+y+z)\,\mathrm{d}s+\frac{1}{3}\int_\Gamma\left(x^2+y^2+z^2\right)\,\mathrm{d}s\\
&amp;=\left(1+\frac{a^2}{3}\right)\int_\Gamma\,\mathrm{d}s=2\pi a\left(1+\frac{a^2}{3}\right)
\end{aligned}</span></p>
</dd>
<dt><span>4、</span></dt>
<dd>
<p>设矩阵 <span class="tex-math">A</span> 的伴随矩阵 <span class="tex-math">A^*=\begin{pmatrix}1&amp;&amp;\\&amp;16&amp;\\&amp;&amp;1\end{pmatrix}</span>，且 <span class="tex-math">|A|&gt;0</span>，<span class="tex-math">ABA^{-1}=BA^{-1}+3I</span>，其中 <span class="tex-math">I</span> 为单位矩阵，则 <span class="tex-math">B=\underline{\hspace{3cm}}</span>.</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">AA^*=|A|I</span> 及 <span class="tex-math">\left|A^*\right|=16</span> 可知，<span class="tex-math">|A|=4</span>. 对 <span class="tex-math tex-display">ABA^{-1}=BA^{-1}+3I</span> 的两边同时左乘 <span class="tex-math">A^{-1}</span> 右乘 <span class="tex-math">A</span>，得 <span class="tex-math">B=A^{-1}B+3I</span>，即 <span class="tex-math">\left(I-A^{-1}\right)B=3I</span>，所以 <span class="tex-math tex-display">B=3\left(I-A^{-1}\right)^{-1}=3\left(I-\frac{1}{4}A^*\right)^{-1}=\begin{pmatrix}4&amp;&amp;\\&amp;-1&amp;\\&amp;&amp;4\end{pmatrix}</span></p>
</dd>
<dt><span>5、</span></dt>
<dd>
<p>函数 <span class="tex-math">u=x_1+\dfrac{x_2}{x_1}+\dfrac{x_3}{x_2}+\dfrac{2}{x_3}\ (x_i&gt;0,\ i=1,2,3)</span> 的所有极值点为<span class="blank"></span>.</p>
<p><strong>【解答】</strong> 利用均值不等式可知，<span class="tex-math">u(x_1,x_2,x_3)\ge 4\sqrt[4]{2}</span>. 另一方面，有 <span class="tex-math tex-display">\frac{\partial u}{\partial x_1}=1-\frac{x_2}{x_1^2},\quad
\frac{\partial u}{\partial x_2}=\frac{1}{x_1}-\frac{x_3}{x_2^2},\quad
\frac{\partial u}{\partial x_3}=\frac{1}{x_2}-\frac{2}{x_3^2}</span> 令 <span class="tex-math">\dfrac{\partial u}{\partial x_k}=0\ (k=1,2,3)</span>，即 <span class="tex-math">1-\dfrac{x_2}{x_1^2}=0</span>，<span class="tex-math">\dfrac{1}{x_1}-\dfrac{x_3}{x_2^2}=0</span>，<span class="tex-math">\dfrac{1}{x_2}-\dfrac{2}{x_3^2}=0</span>. 由此解得 <span class="tex-math">u</span> 在定义域内的唯一驻点 <span class="tex-math">P_0\left(2^{\frac{1}{4}},2^{\frac{1}{2}},2^{\frac{3}{4}}\right)</span>，且 <span class="tex-math">u</span> 在该点取得最小值 <span class="tex-math">u(P_0)=4\sqrt[4]{2}</span>，这是函数唯一的极值. 因此 <span class="tex-math">u</span> 的唯一极值点为 <span class="tex-math">\left(2^{\frac{1}{4}},2^{\frac{1}{2}},2^{\frac{3}{4}}\right)</span>.</p>
<p>【注】也可用通常的充分性条件（海赛矩阵正定）判断驻点 <span class="tex-math">P_0</span> 为极小值点.</p>
</dd>
</dl>
</div>

## 二、（12 分）

<div class="exam-body" v-pre>
<p><span class="tex-math">n</span> 为正整数，求极限 <span class="tex-math tex-display">\lim_{x\to0}\frac{\sqrt{\dfrac{1+x}{1-x}}\sqrt[4]{\dfrac{1+2x}{1-2x}}\sqrt[6]{\dfrac{1+3x}{1-3x}}\cdots\sqrt[2n]{\dfrac{1+nx}{1-nx}}-1}{3\pi\arcsin x-\left(x^2+1\right)\arctan^3 x}.</span></p>
<p><strong>【解答】</strong> 令 <span class="tex-math">f(x)=\sqrt{\dfrac{1+x}{1-x}}\sqrt[4]{\dfrac{1+2x}{1-2x}}\sqrt[6]{\dfrac{1+3x}{1-3x}}\cdots\sqrt[2n]{\dfrac{1+nx}{1-nx}}-1</span>，则 <span class="tex-math">f(0)=1</span>（原文如此），且 <span class="tex-math tex-display">\begin{aligned}
\ln f(x)&amp;=\frac{1}{2}\ln\frac{1+x}{1-x}+\frac{1}{4}\ln\frac{1+2x}{1-2x}+\frac{1}{6}\ln\frac{1+3x}{1-3x}+\cdots+\frac{1}{2n}\ln\frac{1+nx}{1-nx}\\
\frac{f'(x)}{f(x)}&amp;=\frac{1}{2}\left(\frac{1}{1+x}+\frac{1}{1-x}\right)+\frac{1}{4}\left(\frac{2}{1+2x}+\frac{2}{1-2x}\right)+\\
&amp;\qquad\cdots+\frac{1}{2n}\left(\frac{n}{1+nx}+\frac{n}{1-nx}\right)
\end{aligned}</span> 所以 <span class="tex-math">f'(0)=n</span>. 注意到 <span class="tex-math">\displaystyle\lim_{x\to0}\frac{\arcsin x}{x}=1</span>，<span class="tex-math">\displaystyle\lim_{x\to0}\frac{\arctan x}{x}=1</span>，因此 <span class="tex-math tex-display">\text{原式}=\lim_{x\to0}\frac{x}{3\pi\arcsin x-\left(x^2+1\right)\arctan^3 x}\cdot\frac{f(x)-f(0)}{x-0}=\frac{n}{3\pi}</span></p>
</div>

## 三、（12 分）

<div class="exam-body" v-pre>
<p>求幂级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\left[1-n\ln\left(1+\frac{1}{n}\right)\right]x^n</span> 的收敛域.</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">a_n=1-n\ln\left(1+\dfrac{1}{n}\right)</span>，当 <span class="tex-math">n\to\infty</span> 时，<span class="tex-math">a_n\sim\dfrac{1}{2n}</span>. 所以 <span class="tex-math tex-display">R=\lim_{n\to\infty}\frac{a_n}{a_{n+1}}=\lim_{n\to\infty}\frac{n+1}{n}=1</span> 显然级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}a_n</span> 发散. 为了证明 <span class="tex-math">\{a_n\}</span> 是单调递减数列，考虑函数 <span class="tex-math tex-display">f(x)=x\ln\left(1+\frac{1}{x}\right),\quad x\ge1.</span> 利用不等式：当 <span class="tex-math">a&gt;0</span> 时，<span class="tex-math">\ln(1+a)&gt;\dfrac{a}{1+a}</span>，得 <span class="tex-math tex-display">f'(x)=\ln\left(1+\frac{1}{x}\right)-\frac{1}{1+x}&gt;0</span> 即 <span class="tex-math">f(x)</span> 是 <span class="tex-math">[1,+\infty)</span> 上的增函数，所以 <span class="tex-math tex-display">a_n-a_{n+1}=(n+1)\ln\left(1+\frac{1}{n+1}\right)-n\ln\left(1+\frac{1}{n}\right)&gt;0</span> 根据莱布尼兹审敛法，级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}(-1)^n a_n</span> 收敛. 因此 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}a_nx^n</span> 的收敛域为 <span class="tex-math">[-1,1)</span>.</p>
</div>

## 四、（12 分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,b]</span> 上连续，在 <span class="tex-math">(a,b)</span> 内二阶可导，且 <span class="tex-math tex-display">f(a)=f(b)=0,\quad \int_a^b f(x)\,\mathrm{d}x=0</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：存在互不相同的点 <span class="tex-math">x_1,x_2\in(a,b)</span>，使得 <span class="tex-math tex-display">f'(x_i)=f(x_i),\quad i=1,2;</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：存在 <span class="tex-math">\xi\in(a,b)</span>，<span class="tex-math">\xi\ne x_i</span>，<span class="tex-math">i=1,2</span>，使得 <span class="tex-math">f''(\xi)=f(\xi)</span>.</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 令 <span class="tex-math">F(x)=\mathrm{e}^{-x}\displaystyle\int_a^x f(t)\,\mathrm{d}t</span>，则 <span class="tex-math">F(a)=F(b)=0</span>. 对 <span class="tex-math">F(x)</span> 在 <span class="tex-math">[a,b]</span> 上利用洛尔定理，存在 <span class="tex-math">x_0\in(a,b)</span>，使得 <span class="tex-math">F'(x_0)=0</span>，即 <span class="tex-math tex-display">f(x_0)=\int_a^{x_0}f(t)\,\mathrm{d}t.</span> 再令 <span class="tex-math">G(x)=f(x)-\displaystyle\int_a^x f(t)\,\mathrm{d}t</span>，则 <span class="tex-math">G(a)=G(x_0)=G(b)=0</span>. 对 <span class="tex-math">G(x)</span> 分别在 <span class="tex-math">[a,x_0]</span> 与 <span class="tex-math">[x_0,b]</span> 上利用洛尔定理，存在 <span class="tex-math">x_1\in(a,x_0)</span> 及 <span class="tex-math">x_2\in(x_0,b)</span> 使得 <span class="tex-math">G'(x_1)=G'(x_2)=0</span>，即 <span class="tex-math">f'(x_i)=f(x_i)</span>，<span class="tex-math">i=1,2</span> 且 <span class="tex-math">x_1\ne x_2</span>.</p>
<p>(2) 令 <span class="tex-math">\varphi(x)=\mathrm{e}^x\left[f'(x)-f(x)\right]</span>，则 <span class="tex-math">\varphi(x_1)=\varphi(x_2)=0</span>，且 <span class="tex-math tex-display">\begin{aligned}
\varphi'(x)&amp;=\mathrm{e}^x\left[f'(x)-f(x)\right]+\mathrm{e}^x\left[f''(x)-f'(x)\right]\\
&amp;=\mathrm{e}^x\left[f''(x)-f(x)\right]
\end{aligned}</span> 对 <span class="tex-math">\varphi(x)</span> 在 <span class="tex-math">[x_1,x_2]</span> 上利用洛尔定理，存在 <span class="tex-math">\xi\in(x_1,x_2)</span>，使 <span class="tex-math">\varphi'(\xi)=0</span>，即 <span class="tex-math">f''(\xi)=f(\xi)</span>，显然 <span class="tex-math">\xi\ne x_i</span>，<span class="tex-math">i=1,2</span>.</p>
</div>

## 五、（12 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A</span> 是 <span class="tex-math">n</span> 阶实对称矩阵，证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>存在实对称矩阵 <span class="tex-math">B</span>，使得 <span class="tex-math">B^{2021}=A</span>，且 <span class="tex-math">AB=BA</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>存在一个多项式 <span class="tex-math">p(x)</span>，使得上述矩阵 <span class="tex-math">B=p(A)</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>上述矩阵 <span class="tex-math">B</span> 是唯一的.</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 因为 <span class="tex-math">A</span> 是实对称矩阵，所以存在正交矩阵 <span class="tex-math">Q</span>，使得 <span class="tex-math">A=QDQ^{\mathrm{T}}</span>，其中 <span class="tex-math">D=\operatorname{diag}(\lambda_1,\lambda_2,\cdots,\lambda_n)</span>，而 <span class="tex-math">\lambda_i\ (i=1,2,\cdots,n)</span> 为矩阵 <span class="tex-math">A</span> 的特征值. 令 <span class="tex-math tex-display">B=QD^{\frac{1}{2021}}Q^{\mathrm{T}},</span> 其中 <span class="tex-math">D^{\frac{1}{2021}}=\operatorname{diag}\left(\lambda_1^{\frac{1}{2021}},\lambda_2^{\frac{1}{2021}},\cdots,\lambda_n^{\frac{1}{2021}}\right)</span>，则 <span class="tex-math tex-display">B^{2021}=\left(QD^{\frac{1}{2021}}Q^{\mathrm{T}}\right)^{2021}=QDQ^{\mathrm{T}}=A</span> 且满足 <span class="tex-math tex-display">\begin{aligned}
AB&amp;=QDQ^{\mathrm{T}}QD^{\frac{1}{2021}}Q^{\mathrm{T}}=QDD^{\frac{1}{2021}}Q^{\mathrm{T}}\\
&amp;=QD^{\frac{1}{2021}}DQ^{\mathrm{T}}=QD^{\frac{1}{2021}}Q^{\mathrm{T}}QDQ^{\mathrm{T}}=BA
\end{aligned}</span></p>
<p>(2) 设 <span class="tex-math">\lambda_1,\lambda_2,\cdots,\lambda_s</span> 是 <span class="tex-math">A</span> 的所有两两互异的特征值 <span class="tex-math">(1\le s\le n)</span>，利用待定系数法及克拉默法则，存在唯一的 <span class="tex-math">s</span> 次多项式 <span class="tex-math">p(x)=x^s+a_1x^{s-1}+\cdots+a_{s-1}x+a_s</span>，使得 <span class="tex-math tex-display">p(\lambda_i)=\lambda_i^{\frac{1}{2021}},\ (i=1,2,\ldots,s)</span> 因为 <span class="tex-math">p(D)=D^{\frac{1}{2021}}</span>，所以 <span class="tex-math tex-display">p(A)=p\left(QDQ^{\mathrm{T}}\right)=Qp(D)Q^{\mathrm{T}}=QD^{\frac{1}{2021}}Q^{\mathrm{T}}=B.</span></p>
<p>(3) 设另存在 <span class="tex-math">n</span> 阶实对称矩阵 <span class="tex-math">C</span> 使得 <span class="tex-math">C^{2021}=A</span>，则 <span class="tex-math">B=p(A)=p\left(C^{2021}\right)</span>，所以 <span class="tex-math tex-display">BC=p\left(C^{2021}\right)C=Cp\left(C^{2021}\right)=CB.</span> 由于 <span class="tex-math">B,C</span> 都可相似对角化，故存在 <span class="tex-math">n</span> 阶可逆实矩阵 <span class="tex-math">T</span> 及实对角矩阵 <span class="tex-math">D_1,D_2</span>，使得 <span class="tex-math tex-display">B=TD_1T^{-1},\quad C=TD_2T^{-1}</span> 因此 <span class="tex-math">C^{2021}=A=B^{2021}\Rightarrow D_2^{2021}=D_1^{2021}\Rightarrow D_2=D_1\Rightarrow C=B</span>，唯一性得证.</p>
</div>

## 六、（12 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A_n(x,y)=\displaystyle\sum_{k=0}^{n}x^{n-k}y^k</span>，其中 <span class="tex-math">0&lt;x,y&lt;1</span>，证明： <span class="tex-math tex-display">\frac{2}{2-x-y}\le\sum_{n=0}^{\infty}\frac{A_n(x,y)}{n+1}\le\frac{1}{2}\left(\frac{1}{1-x}+\frac{1}{1-y}\right).</span></p>
<p><strong>【解答】</strong> 【思路一】当 <span class="tex-math">x=y</span> 时，<span class="tex-math">\displaystyle\sum_{n=0}^{\infty}\frac{A_n(x,x)}{n+1}=\sum_{n=0}^{\infty}x^n=\frac{1}{1-x}</span>，等式成立.</p>
<p>当 <span class="tex-math">x\ne y</span> 时，注意到 <span class="tex-math">A_n(x,y)=A_n(y,x)</span>，故可设 <span class="tex-math">0&lt;x&lt;y&lt;1</span>，因为 <span class="tex-math tex-display">\sum_{n=0}^{\infty}\frac{A_n(x,y)}{n+1}=\sum_{n=0}^{\infty}\frac{x^n}{n+1}\sum_{k=0}^{n}\left(\frac{y}{x}\right)^k=\frac{1}{y-x}\sum_{n=1}^{\infty}\frac{y^n-x^n}{n}=\frac{1}{y-x}\ln\frac{1-x}{1-y}</span> 所以不等式化为 <span class="tex-math tex-display">\frac{2}{2-x-y}\le\frac{1}{y-x}\ln\frac{1-x}{1-y}\le\frac{1}{2}\left(\frac{1}{1-x}+\frac{1}{1-y}\right).\tag{$*$}</span> 对于 <span class="tex-math">0\le t&lt;1</span>，有 <span class="tex-math tex-display">\frac{1}{2}\ln\frac{1+t}{1-t}=\sum_{n=0}^{\infty}\frac{t^{2n+1}}{2n+1},\quad
\frac{1}{2}\left(\frac{1}{1-t}+\frac{1}{1+t}\right)=\frac{1}{1-t^2}=\sum_{n=0}^{\infty}t^{2n}</span> 所以 <span class="tex-math">t\le\dfrac{1}{2}\ln\dfrac{1+t}{1-t}\le\dfrac{t}{2}\left(\dfrac{1}{1-t}+\dfrac{1}{1+t}\right)</span>. 令 <span class="tex-math">t=\dfrac{y-x}{2-x-y}</span>，则 <span class="tex-math">0&lt;t&lt;1</span>，代入上式即得所证不等式 <span class="tex-math">(*)</span> 成立.</p>
<p>【思路二】因为 <span class="tex-math">\dfrac{2}{2-x-y}=\displaystyle\sum_{n=0}^{\infty}\left(\frac{x+y}{2}\right)^n</span>，<span class="tex-math">\dfrac{1}{1-x}=\displaystyle\sum_{n=0}^{\infty}x^n</span>，所以问题转换为 <span class="tex-math tex-display">\sum_{n=0}^{\infty}\left(\frac{x+y}{2}\right)^n\le\sum_{n=0}^{\infty}\frac{A_n(x,y)}{n+1}\le\sum_{n=0}^{\infty}\frac{1}{2}\left(x^n+y^n\right)</span> 这只需证明：对任意 <span class="tex-math">n\ge0</span>，都有 <span class="tex-math tex-display">\left(\frac{x+y}{2}\right)^n\le\frac{A_n(x,x)}{n+1}\le\frac{1}{2}\left(x^n+y^n\right)\quad\text{（原文如此）}</span> 其中 <span class="tex-math">0&lt;x,y&lt;1</span>.</p>
<p>用数学归纳法. <span class="tex-math">n=0,1</span> 时，显然. 假设 <span class="tex-math">n=p</span> 时，结论成立，当 <span class="tex-math">n=p+1</span> 时， <span class="tex-math tex-display">\begin{aligned}
A_{p+1}(x,y)&amp;=\sum_{k=0}^{p+1}x^{p+1-k}y^k=x^{p+1}+yA_p(x,y)\\
A_{p+1}(x,y)&amp;=\sum_{k=0}^{p+1}x^{p+1-k}y^k=y^{p+1}+xA_p(x,y)
\end{aligned}</span> <span class="tex-math tex-display">\begin{aligned}
A_{p+1}(x,y)&amp;=\frac{1}{2}\left(x^{p+1}+y^{p+1}\right)+\frac{1}{2}(x+y)A_p(x,y)\\
&amp;=\frac{1}{2}\left(x^{p+1}+y^{p+1}\right)+\frac{p+1}{2}(x+y)\frac{A_p(x,y)}{p+1}\\
&amp;\le\frac{1}{2}\left(x^{p+1}+y^{p+1}\right)+\frac{p+1}{2}(x+y)\left(x^p+y^p\right)\\
&amp;\le\frac{1}{2}\left(x^{p+1}+y^{p+1}\right)+\frac{p+1}{2}\left(x^{p+1}+y^{p+1}\right)
\end{aligned}</span> 所以 <span class="tex-math">A_{p+1}(x,y)\le\dfrac{p+2}{2}\left(x^{p+1}+y^{p+1}\right)</span>. 另一方面，仍由上式及归纳假设，可得 <span class="tex-math tex-display">\begin{aligned}
A_{p+1}(x,y)&amp;\ge\left(\frac{x+y}{2}\right)^{p+1}+\frac{p+1}{2}(x+y)\left(\frac{x+y}{2}\right)^p\\
&amp;=(p+2)\left(\frac{x+y}{2}\right)^{p+1}
\end{aligned}</span> 因此，所证不等式对任意 <span class="tex-math">n\ge0</span> 及 <span class="tex-math">0&lt;x,y&lt;1</span> 都成立.</p>
</div>

## 七、（12 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x),g(x)</span> 是 <span class="tex-math">[0,1]\to[0,1]</span> 的连续函数，且 <span class="tex-math">f(x)</span> 单调增加，求证： <span class="tex-math tex-display">\int_0^1 f(g(x))\,\mathrm{d}x\le\int_0^1 f(x)\,\mathrm{d}x+\int_0^1 g(x)\,\mathrm{d}x</span></p>
<p><strong>【解答】</strong> 令 <span class="tex-math">F(x)=f(x)-x</span>，则问题转换为证明 <span class="tex-math tex-display">\int_0^1\left[F\left(g(x)\right)-F(x)\right]\,\mathrm{d}x\le\int_0^1 x\,\mathrm{d}x=\frac{1}{2}</span> 这只需证明 <span class="tex-math tex-display">F_{\max}(x)-\int_0^1 F(x)\,\mathrm{d}x\le\frac{1}{2},\quad\text{即}\quad\int_0^1 F(x)\,\mathrm{d}x\ge F_{\max}(x)-\frac{1}{2}</span> 记 <span class="tex-math">\max F(x)=F(x_0)=a</span>，由于 <span class="tex-math">0\le f(x)\le1</span>，则 <span class="tex-math">-x\le F(x)\le1-x</span>，所以 <span class="tex-math">a\le1</span>. 因为 <span class="tex-math">f(x)</span> 单调增加，当 <span class="tex-math">x\in[x_0,1]</span> 时，<span class="tex-math">f(x)\ge f(x_0)</span>，即 <span class="tex-math tex-display">F(x)+x\ge F(x_0)+x_0=a+x_0</span> 所以 <span class="tex-math tex-display">\begin{aligned}
\int_0^1 F(x)\,\mathrm{d}x&amp;=\int_0^{x_0}F(x)\,\mathrm{d}x+\int_{x_0}^1 F(x)\,\mathrm{d}x\ge\int_0^{x_0}(-x)\,\mathrm{d}x+\int_{x_0}^1\left(a+x_0-x\right)\,\mathrm{d}x\\
&amp;=a-\frac{1}{2}+x_0\left(1-x_0\right)\ge a-\frac{1}{2}=\max F(x)-\frac{1}{2}
\end{aligned}</span></p>
</div>
