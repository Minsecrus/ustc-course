---
title: "第 12 届全国大学生数学竞赛初赛（数学类 B 卷）试卷及参考解答"
---

# 第 12 届全国大学生数学竞赛初赛（数学类 B 卷）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-12-prelim-math-b) / [答案](/math/cmc/cmc-12-prelim-math-b-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-12-prelim-math-b-with-answers.pdf) · [⬇️ 下载 PDF（89 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-12-prelim-math-b-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-12-prelim-math-b/cmc-12-prelim-math-b.tex) · [🗂️ 原合集（第 15 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 152-157 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、（15 分）

<div class="exam-body" v-pre>
<p>已知椭球面 <span class="tex-math">\Sigma_0:\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}+\dfrac{z^2}{c^2}=1</span>，<span class="tex-math">a&gt;b</span> 的外切柱面 <span class="tex-math">\Sigma_\varepsilon</span>（<span class="tex-math">\varepsilon=1</span> 或 <span class="tex-math">-1</span>）平行于已知直线 <span class="tex-math">l_\varepsilon:\dfrac{x-2}{0}=\dfrac{y-1}{\varepsilon\sqrt{a^2-b^2}}=\dfrac{z-3}{c}</span>. 试求与 <span class="tex-math">\Sigma_\varepsilon</span> 交于一个圆周的平面的法方向.</p>
<p>注：本题中的外切柱面指的是每一条直母线均与已知椭球面相切的柱面.</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">l</span> 是柱面的任意一条直母线，则由假设，<span class="tex-math">l</span> 与已知椭球面 <span class="tex-math">\Sigma_0</span> 相切于一点 <span class="tex-math">M_1(x_1,y_1,z_1)</span>. 因为 <span class="tex-math">l</span> 平行于已知直线 <span class="tex-math">l_\varepsilon</span>，所以，<span class="tex-math">l</span> 的标准方程和参数方程分别是 <span class="tex-math tex-display">\begin{gathered}
\frac{x-x_1}{0}=\frac{y-y_1}{\varepsilon\sqrt{a^2-b^2}}=\frac{z-z_1}{c}\\
x=x_1,\ y=y_1+\varepsilon t\sqrt{a^2-b^2},\ z=z_1+ct.
\end{gathered}</span> 把 <span class="tex-math">l</span> 的参数方程代入曲面 <span class="tex-math">\Sigma_0</span> 的方程整理得 <span class="tex-math tex-display">t^2\left(\frac{a^2-b^2}{b^2}+1\right)+2t\left(\varepsilon\frac{\sqrt{a^2-b^2}}{b^2}y_1+\frac1c z_1\right)+\frac{x_1^2}{a^2}+\frac{y_1^2}{b^2}+\frac{z_1^2}{c^2}-1=0 \tag{1}</span> 其中首项系数 <span class="tex-math">\dfrac{a^2-b^2}{a^2}+1&gt;0</span>.</p>
<p>因为点 <span class="tex-math">M_1</span> 在 <span class="tex-math">\Sigma_0</span> 上，所以 <span class="tex-math">\dfrac{x_1^2}{a^2}+\dfrac{y_1^2}{b^2}+\dfrac{z_1^2}{c^2}-1=0</span>. 又因为 <span class="tex-math">l</span> 与 <span class="tex-math">\Sigma_0</span> 在 <span class="tex-math">M_1</span> 点相切，所以 <span class="tex-math">t=0</span> 是二次方程 (1) 的重根. 因此， <span class="tex-math tex-display">\varepsilon\frac{\sqrt{a^2-b^2}}{b^2}y_1+\frac1c z_1=0,\quad\text{即}\ \varepsilon c\sqrt{a^2-b^2}\,y_1+b^2z_1=0.</span> 此式与 <span class="tex-math">\dfrac{y-y_1}{\varepsilon\sqrt{a^2-b^2}}=\dfrac{z-z_1}{c}</span>，即 <span class="tex-math">\varepsilon cy_1-\sqrt{a^2-b^2}\,z_1=\varepsilon cy-\sqrt{a^2-b^2}\,z</span> 联立解得 <span class="tex-math tex-display">y_1=\frac{b^2}{ca^2}\left(cy-\varepsilon\sqrt{a^2-b^2}\,z\right),\quad z_1=-\varepsilon\frac{\sqrt{a^2-b^2}}{a^2}\left(cy-\varepsilon\sqrt{a^2-b^2}\,z\right)</span> 再把 <span class="tex-math">x_1=x</span> 和上面的两式代入 <span class="tex-math">\Sigma_0</span> 的方程，得到外切柱面 <span class="tex-math">\Sigma_\varepsilon</span> 的方程为 <span class="tex-math tex-display">\frac{x^2}{a^2}+\frac{b^2\left(cy-\varepsilon\sqrt{a^2-b^2}\,z\right)^2}{a^4c^2}+\frac{\left(a^2-b^2\right)\left(cy-\varepsilon\sqrt{a^2-b^2}\,z\right)^2}{a^4c^2}=1.</span> 如果令 <span class="tex-math">z=0</span>，上式化为 <span class="tex-math tex-display">\frac{x^2}{a^2}+\frac{b^2y^2}{a^4}+\frac{\left(a^2-b^2\right)y^2}{a^4}=1,\quad\text{即}\ x^2+y^2=a^2.</span> 所以柱面 <span class="tex-math">\Sigma_\varepsilon</span> 与 <span class="tex-math">xOy</span> 坐标面相交于圆周 <span class="tex-math">\begin{cases}x^2+y^2=a^2\\ z=0\end{cases}</span>. 由于与二次柱面 <span class="tex-math">\Sigma_\varepsilon</span> 的交线为圆周的所有平面都是平行的，故所求的法向量唯一为 <span class="tex-math">xOy</span> 平面的法向量，即方向数为 <span class="tex-math">0,0,1</span>.</p>
</div>

## 二、（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 上连续，且 <span class="tex-math">1\le f(x)\le 3</span>. 证明： <span class="tex-math tex-display">1\le\int_0^1 f(x)\,\mathrm{d}x\int_0^1\frac{\,\mathrm{d}x}{f(x)}\le\frac43.</span></p>
<p><strong>【解答】</strong> 由 Schwarz 不等式，有 <span class="tex-math tex-display">1=\left(\int_0^1\sqrt{f(x)}\,\frac{1}{\sqrt{f(x)}}\,\mathrm{d}x\right)^2\le\int_0^1 f(x)\,\mathrm{d}x\int_0^1\frac{\,\mathrm{d}x}{f(x)}</span> 又由于 <span class="tex-math">(f(x)-1)(f(x)-3)\le0</span>，故 <span class="tex-math">\dfrac{(f(x)-1)(f(x)-3)}{f(x)}\le0</span>，即 <span class="tex-math tex-display">\int_0^1\left(f(x)+\frac{3}{f(x)}\right)\,\mathrm{d}x\le4</span> 由 <span class="tex-math">4ab\le(a+b)^2</span> 得 <span class="tex-math tex-display">\int_0^1 f(x)\,\mathrm{d}x\int_0^1\frac{3}{f(x)}\,\mathrm{d}x\le\frac{\left(\displaystyle\int_0^1 f(x)\,\mathrm{d}x+\int_0^1\frac{3}{f(x)}\,\mathrm{d}x\right)^2}{4}\le4</span> 综上即得 <span class="tex-math">1\le\displaystyle\int_0^1 f(x)\,\mathrm{d}x\int_0^1\frac{\,\mathrm{d}x}{f(x)}\le\frac43</span>.</p>
</div>

## 三、（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A</span> 为 <span class="tex-math">n</span> 阶复方阵，<span class="tex-math">p(x)</span> 为 <span class="tex-math">A</span> 的特征多项式，又设 <span class="tex-math">g(x)</span> 为 <span class="tex-math">m</span> 次复系数多项式，<span class="tex-math">m\ge1</span>. 证明：<span class="tex-math">g(A)</span> 可逆当且仅当 <span class="tex-math">p(x)</span> 与 <span class="tex-math">g(x)</span> 互素.</p>
<p><strong>【解答】</strong> 取 <span class="tex-math">A</span> 的 Jordan 分解为 <span class="tex-math tex-display">A=P\begin{pmatrix}J_1&amp;&amp;\\&amp;\ddots&amp;\\&amp;&amp;J_s\end{pmatrix}P^{-1}</span> 其中 <span class="tex-math">J_i=\begin{pmatrix}\lambda_i&amp;1&amp;&amp;\\&amp;&amp;\ddots&amp;\\&amp;&amp;\ddots&amp;1\\&amp;&amp;&amp;\lambda_i\end{pmatrix}</span> 为 Jordan 块. <span class="tex-math tex-display">g(A)=P\begin{pmatrix}g(J_1)&amp;&amp;\\&amp;\ddots&amp;\\&amp;&amp;g(J_s)\end{pmatrix}P^{-1}=P\begin{pmatrix}g(\lambda_1)&amp;*&amp;*\\&amp;\ddots&amp;*\\&amp;&amp;g(\lambda_s)\end{pmatrix}P^{-1}\quad(*)</span> <span class="tex-math">\Leftarrow</span>)：<span class="tex-math">p(x)</span> 与 <span class="tex-math">g(x)</span> 互素，于是 <span class="tex-math">p(x)</span> 与 <span class="tex-math">g(x)</span> 没有公共根. 注意到 <span class="tex-math">\lambda_1,\cdots,\lambda_s</span> 为 <span class="tex-math">A</span> 的所有互不相同的特征根，故 <span class="tex-math">g(\lambda_1),\cdots,g(\lambda_s)</span> 均不为零，故 <span class="tex-math tex-display">|g(A)|=g(\lambda_1)\cdots g(\lambda_s)\neq0</span> 所以 <span class="tex-math">g(A)</span> 可逆.</p>
<p><span class="tex-math">\Rightarrow</span>)：<span class="tex-math">g(A)</span> 可逆，从而 <span class="tex-math">|g(A)|\neq0</span>. 由 <span class="tex-math">|g(A)|=g(\lambda_1)\cdots g(\lambda_s)</span> 知 <span class="tex-math">g(\lambda_1),\cdots,g(\lambda_s)</span> 均不为零，故 <span class="tex-math">p(x)</span> 与 <span class="tex-math">g(x)</span> 没有公共根. 当然 <span class="tex-math">p(x)</span> 与 <span class="tex-math">g(x)</span> 互素，否则导致 <span class="tex-math">p(x)</span> 与 <span class="tex-math">g(x)</span> 有公共根，矛盾.</p>
</div>

## 四、（20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\sigma</span> 为 <span class="tex-math">n</span> 维复向量空间 <span class="tex-math">\mathbb{C}^n</span> 的一个线性变换. <span class="tex-math">\mathbf{1}</span> 表示恒等变换. 证明以下两条等价：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\sigma=k\mathbf{1}</span>，<span class="tex-math">k\in\mathbb{C}</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>存在 <span class="tex-math">\sigma</span> 的 <span class="tex-math">n+1</span> 个特征向量：<span class="tex-math">v_1,\dots,v_{n+1}</span>，这 <span class="tex-math">n+1</span> 个向量中任何 <span class="tex-math">n</span> 个向量均线性无关.</p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="tex-math">(1)\Rightarrow(2)</span>：取 <span class="tex-math tex-display">v_1=e_1=\begin{pmatrix}1\\0\\\vdots\\0\end{pmatrix},\dots,v_n=e_n=\begin{pmatrix}0\\0\\\vdots\\1\end{pmatrix},v_{n+1}=e_1+\cdots+e_n=\begin{pmatrix}1\\1\\\vdots\\1\end{pmatrix}</span> 则可知 <span class="tex-math">v_1,\dots,v_{n+1}</span> 均是 <span class="tex-math">\sigma</span> 的特征向量. 进一步，该组向量中任何 <span class="tex-math">n</span> 个向量必线性无关. 事实上，不妨设这 <span class="tex-math">n</span> 个向量为：<span class="tex-math">v_1,\dots,v_{i-1},v_{i+1},\dots,v_{n+1}</span>. 于是 <span class="tex-math tex-display">\begin{aligned}
&amp;a_1v_1+\cdots+a_{i-1}v_{i-1}+a_{i+1}v_{i+1}+\cdots+a_{n+1}v_{n+1}=0\\
\Leftrightarrow{}&amp;(a_1+a_{n+1})e_1+\cdots+(a_{i-1}+a_{n+1})e_{i-1}\\
&amp;\quad+a_{n+1}e_i+(a_{i+1}+a_{n+1})e_{i+1}+\cdots\\
&amp;\qquad+(a_n+a_{n+1})e_n=0
\end{aligned}</span> 结果得 <span class="tex-math">a_{n+1}=0</span>，进而 <span class="tex-math">a_1=\cdots=a_{n+1}=0</span>.</p>
<p><span class="tex-math">(2)\Rightarrow(1)</span>：记 <span class="tex-math">\lambda_1,\dots,\lambda_{n+1}</span> 分别是相应于 <span class="tex-math">v_1,\dots,v_{n+1}</span> 的 <span class="tex-math">\sigma</span> 的特征值，其和为 <span class="tex-math">s</span>，即 <span class="tex-math">s=\lambda_1+\cdots+\lambda_{n+1}</span>. 由条件知，<span class="tex-math">v_1,\dots,v_{i-1},v_{i+1},\dots,v_{n+1}</span> 线性无关，因此它可充当 <span class="tex-math">\mathbb{C}^n</span> 的基. <span class="tex-math">\sigma</span> 在此基下的表示矩阵为 <span class="tex-math">A</span>： <span class="tex-math tex-display">\sigma(v_1,\dots,v_{i-1},v_{i+1},\dots,v_{n+1})=(v_1,\dots,v_{i-1},v_{i+1},\dots,v_{n+1})A</span> 从而有 <span class="tex-math">\operatorname{tr}A=s-\lambda_i</span>.</p>
<p>又取 <span class="tex-math">v_1,\dots,v_{j-1},v_{j+1},\dots,v_{n+1}</span>，<span class="tex-math">\sigma</span> 在此基下的表示阵为 <span class="tex-math">B</span>： <span class="tex-math tex-display">\sigma(v_1,\dots,v_{j-1},v_{j+1},\dots,v_{n+1})=(v_1,\dots,v_{j-1},v_{j+1},\dots,v_{n+1})B</span> 从而 <span class="tex-math">\operatorname{tr}B=s-\lambda_j</span>. 注意到 <span class="tex-math">A,B</span> 相似，因为它们是同一线性变换在不同基下的表示阵. 故 <span class="tex-math">s-\lambda_i=s-\lambda_j</span>，<span class="tex-math">\lambda_i=\lambda_j</span>，即 <span class="tex-math">\sigma=k\mathbf{1}</span>，<span class="tex-math">k\in\mathbb{C}</span>.</p>
</div>

## 五、（15 分）

<div class="exam-body" v-pre>
<p>计算广义积分 <span class="tex-math">\displaystyle\int_1^{+\infty}\frac{(x)}{x^3}\,\mathrm{d}x</span>，这里 <span class="tex-math">(x)</span> 表示 <span class="tex-math">x</span> 的小数部分（例如：当 <span class="tex-math">n</span> 为正整数且 <span class="tex-math">x\in[n,n+1)</span> 时，则 <span class="tex-math">(x)=x-n</span>）.</p>
<p><strong>【解答】</strong> 对于任意正整数 <span class="tex-math">\ell&gt;2</span>，有 <span class="tex-math tex-display">\begin{aligned}
\int_1^\ell\frac{(x)}{x^3}\,\mathrm{d}x&amp;=\sum_{n=1}^{\ell-1}\int_n^{n+1}\frac{x-n}{x^3}\\
&amp;=\sum_{n=1}^{\ell-1}\left(\int_n^{n+1}x^{-2}\,\mathrm{d}x-n\int_n^{n+1}x^{-3}\,\mathrm{d}x\right)\\
&amp;=\sum_{n=1}^{\ell-1}\frac{1}{n(n+1)}-\frac12\sum_{n=1}^{\ell-1}\frac{2n+1}{n(n+1)^2}\\
&amp;=\sum_{n=1}^{\ell-1}\frac{1}{n(n+1)}-\frac12\sum_{n=1}^{\ell-1}\left(\frac{2}{n(n+1)}-\frac{1}{n(n+1)^2}\right)\\
&amp;=\frac12\sum_{n=1}^{\ell-1}\frac{1}{n(n+1)^2}-\frac12\sum_{n=1}^{\ell-1}\left(\frac{1}{n(n+1)}-\frac{1}{(n+1)^2}\right)\\
&amp;=\frac12\left(1-\frac1\ell\right)-\frac12\sum_{n=2}^{\ell}\frac{1}{n^2}
\end{aligned}</span> 对于 <span class="tex-math">y\in[\ell,\ell+1]</span>，则有 <span class="tex-math tex-display">\begin{aligned}
\frac12\left(1-\frac1\ell\right)-\frac12\sum_{n=2}^{\ell}\frac{1}{n^2}&amp;=\int_1^\ell\frac{(x)}{x^3}\,\mathrm{d}x\\
&amp;\le\int_1^y\frac{(x)}{x^3}\,\mathrm{d}x\le\int_1^{\ell+1}\frac{(x)}{x^3}\,\mathrm{d}x\\
&amp;=\frac12\left(1-\frac{1}{\ell+1}\right)-\frac12\sum_{n=2}^{\ell+1}\frac{1}{n^2}
\end{aligned}</span> 于是得 <span class="tex-math tex-display">\int_1^{+\infty}\frac{(x)}{x^3}\,\mathrm{d}x=\frac12-\frac12\sum_{n=2}^{\infty}\frac{1}{n^2}=1-\frac{\pi^2}{12}</span></p>
</div>

## 六、（20 分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 上连续，满足对任意 <span class="tex-math">x\in[0,1]</span>，<span class="tex-math">\displaystyle\int_{x^2}^{x}f(t)\,\mathrm{d}t\ge\frac{x^2-x^4}{2}</span>. 证明：<span class="tex-math">\displaystyle\int_0^1 f^2(x)\,\mathrm{d}x\ge\frac{1}{10}</span>.</p>
<p><strong>【解答】</strong> <strong>【思路一】</strong>：注意到 <span class="tex-math tex-display">\begin{aligned}
\int_0^1\,\mathrm{d}x\int_{x^2}^{x}f(t)\,\mathrm{d}t&amp;=\int_0^1\,\mathrm{d}t\int_t^{\sqrt t}f(t)\,\mathrm{d}x\\
&amp;=\int_0^1(\sqrt t-t)f(t)\,\mathrm{d}t
\end{aligned}</span> 于是可得 <span class="tex-math tex-display">\begin{aligned}
\int_0^1(\sqrt t-t)f(t)\,\mathrm{d}t&amp;=\int_0^1\,\mathrm{d}x\int_{x^2}^{x}f(t)\,\mathrm{d}t\\
&amp;\ge\int_0^1\frac{x^2-x^4}{2}\,\mathrm{d}x=\frac{1}{15}
\end{aligned}</span> 因为 <span class="tex-math tex-display">\begin{aligned}
0&amp;\le\int_0^1\bigl(f(t)-(\sqrt t-t)\bigr)^2\,\mathrm{d}t\\
&amp;=\int_0^1 f^2(t)\,\mathrm{d}t-2\int_0^1(\sqrt t-t)f(t)\,\mathrm{d}t+\int_0^1(\sqrt t-t)^2\,\mathrm{d}t
\end{aligned}</span> 所以得 <span class="tex-math tex-display">\begin{aligned}
\int_0^1 f^2(t)\,\mathrm{d}t&amp;\ge2\int_0^1(\sqrt t-t)f(t)\,\mathrm{d}t-\int_0^1(\sqrt t-t)^2\,\mathrm{d}t\\
&amp;\ge\frac{2}{15}-\frac{1}{30}=\frac{1}{10}
\end{aligned}</span></p>
<p><strong>【思路二】</strong>：注意到 <span class="tex-math tex-display">\begin{aligned}
\int_0^1\,\mathrm{d}x\int_{x^2}^{x}f(t)\,\mathrm{d}t&amp;=\int_0^1\,\mathrm{d}t\int_t^{\sqrt t}f(t)\,\mathrm{d}x\\
&amp;=\int_0^1(\sqrt t-t)f(t)\,\mathrm{d}t
\end{aligned}</span> 于是可得 <span class="tex-math tex-display">\begin{aligned}
\int_0^1(\sqrt t-t)f(t)\,\mathrm{d}t&amp;=\int_0^1\,\mathrm{d}x\int_{x^2}^{x}f(t)\,\mathrm{d}t\\
&amp;\ge\int_0^1\frac{x^2-x^4}{2}\,\mathrm{d}x=\frac{1}{15}
\end{aligned}</span> 因为对于任意 <span class="tex-math">\beta\in(0,+\infty)</span>， <span class="tex-math tex-display">\begin{aligned}
0&amp;\le\int_0^1\bigl(\beta f(t)-(\sqrt t-t)\bigr)^2\,\mathrm{d}t\\
&amp;=\int_0^1\beta^2f^2(t)\,\mathrm{d}t-2\beta\int_0^1(\sqrt t-t)f(t)\,\mathrm{d}t+\int_0^1(\sqrt t-t)^2\,\mathrm{d}t
\end{aligned}</span> 所以得 <span class="tex-math tex-display">\begin{aligned}
\int_0^1 f^2(t)\,\mathrm{d}t&amp;\ge\frac{2}{\beta}\int_0^1(\sqrt t-t)f(t)\,\mathrm{d}t-\frac{1}{\beta^2}\int_0^1(\sqrt t-t)^2\,\mathrm{d}t\\
&amp;\ge\frac{2}{15\beta}-\frac{1}{30\beta^2}=\frac{1}{30}\left(4\cdot\frac1\beta-\left(\frac1\beta\right)^2\right)
\end{aligned}</span> 容易得当 <span class="tex-math">\beta\in[1/3,1]</span> 时，有 <span class="tex-math tex-display">\int_0^1 f^2(t)\,\mathrm{d}t\ge\frac{1}{30}\left(4\cdot\frac1\beta-\left(\frac1\beta\right)^2\right)\ge\frac{1}{10}</span> 特别地，当 <span class="tex-math">\beta=\dfrac12</span> 时，有 <span class="tex-math tex-display">\int_0^1 f^2(t)\,\mathrm{d}t\ge\frac{1}{30}\left(4\cdot2-2^2\right)=\frac{2}{15}&gt;\frac{1}{10}</span></p>
<p><strong>【思路三】</strong>：因为对于任意 <span class="tex-math">0&lt;\beta&lt;1</span>，任意正整数 <span class="tex-math">n</span>，有 <span class="tex-math tex-display">\begin{aligned}
\int_{\beta^{2^n}}^{\beta}f(t)\,\mathrm{d}t&amp;=\sum_{k=1}^{n}\int_{\beta^{2^k}}^{\beta^{2^{k-1}}}f(t)\,\mathrm{d}t\\
&amp;\ge\sum_{k=1}^{n}\frac{\beta^{2^k}-\beta^{2^{k+1}}}{2}=\frac12\left(\beta^2-\beta^{2^{n+1}}\right)
\end{aligned}</span> 于是 <span class="tex-math">\displaystyle\int_0^{\beta}f(t)\,\mathrm{d}t=\lim_{n\to\infty}\int_{\beta^{2^n}}^{\beta}f(t)\,\mathrm{d}t\ge\frac{\beta^2}{2}</span>，从而 <span class="tex-math tex-display">\int_0^1 f(t)\,\mathrm{d}t=\lim_{\beta\to1-}\int_0^{\beta}f(t)\,\mathrm{d}t\ge\lim_{\beta\to1-}\frac{\beta^2}{2}=\frac12</span> 最后，由柯西-施瓦兹不等式得 <span class="tex-math tex-display">\frac12\le\int_0^1 f(t)\,\mathrm{d}t\le\left(\int_0^1 1^2\,\mathrm{d}t\right)^{1/2}\left(\int_0^1 f^2(t)\,\mathrm{d}t\right)^{1/2}</span> 于是 <span class="tex-math">\displaystyle\int_0^1 f^2(x)\,\mathrm{d}x\ge\frac14&gt;\frac{1}{10}</span>.</p>
</div>
