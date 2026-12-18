---
title: "第 14 届全国大学生数学竞赛初赛（非数学类）试卷及参考解答"
---

# 第 14 届全国大学生数学竞赛初赛（非数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-14-prelim-nonmath) / [答案](/math/cmc/cmc-14-prelim-nonmath-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-14-prelim-nonmath-with-answers.pdf) · [⬇️ 下载 PDF（89 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-14-prelim-nonmath-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-14-prelim-nonmath/cmc-14-prelim-nonmath.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-14-prelim-nonmath.pdf)

</div>

## 一、填空题（本题满分 30 分，每小题 6 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>极限 <span class="tex-math">\displaystyle\lim_{x\to 0}\frac{1-\sqrt{1-x^2}\cos x}{1+x^2-\cos^2 x}=\underline{\hspace{2cm}}</span>.</p>
<p><strong>【解答】</strong> 利用洛必达法则，得 <span class="tex-math tex-display">\text{原式}=\lim_{x\to 0}\frac{\sqrt{1-x^2}\sin x+\dfrac{x\cos x}{\sqrt{1-x^2}}}{2x+2\cos x\sin x}
=\lim_{x\to 0}\frac{\sqrt{1-x^2}\cdot\dfrac{\sin x}{x}+\dfrac{\cos x}{\sqrt{1-x^2}}}{2+2\dfrac{\sin x}{x}\cdot\cos x}=\frac{1}{2}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math tex-display">f(x)=\begin{cases}1, &amp; x&gt;0,\\ 0, &amp; x\le 0,\end{cases}\qquad g(x)=\begin{cases}x-1, &amp; x\ge 1,\\ 1-x, &amp; x&lt;1,\end{cases}</span> 则复合函数 <span class="tex-math">f[g(x)]</span> 的间断点为 <span class="tex-math">x=\underline{\hspace{2cm}}</span>.</p>
<p><strong>【解答】</strong> 显然，复合函数 <span class="tex-math tex-display">f[g(x)]=\begin{cases}1, &amp; g(x)&gt;0,\\ 0, &amp; g(x)\le 0,\end{cases}
=\begin{cases}1, &amp; x\ne 1,\\ 0, &amp; x=1,\end{cases}</span> 所以 <span class="tex-math">f[g(x)]</span> 的惟一间断点为 <span class="tex-math">x=1</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>极限 <span class="tex-math">\displaystyle\lim_{x\to 1^-}(1-x)^3\sum_{n=1}^{\infty}n^2x^n=\underline{\hspace{2cm}}</span>.</p>
<p><strong>【解答】</strong> 易知，<span class="tex-math">\displaystyle\sum_{n=1}^{\infty}n^2x^n</span> 的和函数为：<span class="tex-math">\displaystyle\sum_{n=1}^{\infty}n^2x^n=\frac{x^2+x}{(1-x)^3}</span>，<span class="tex-math">|x|&lt;1</span>，所以 <span class="tex-math tex-display">\lim_{x\to 1^-}(1-x)^3\sum_{n=1}^{\infty}n^2x^n=\lim_{x\to 1^-}(x^2+x)=2.</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>微分方程 <span class="tex-math">\dfrac{\,\mathrm{d}y}{\,\mathrm{d}x}x\ln x\sin y+\cos y(1-x\cos y)=0</span> 的通解为 <span class="blank"></span>.</p>
<p><strong>【解答】</strong> 原方程等价于 <span class="tex-math">\dfrac{\,\mathrm{d}y}{\,\mathrm{d}x}\sin y+\dfrac{1}{x\ln x}\cos y=\dfrac{1}{\ln x}\cos^2 y</span>. 令 <span class="tex-math">u=\cos y</span>，则方程可化为 <span class="tex-math">\dfrac{\,\mathrm{d}u}{\,\mathrm{d}x}-\dfrac{1}{x\ln x}u=-\dfrac{1}{\ln x}u^2</span>. 再令 <span class="tex-math">w=\dfrac{1}{u}</span>，则方程可进一步化为 <span class="tex-math">\dfrac{\,\mathrm{d}w}{\,\mathrm{d}x}+\dfrac{1}{x\ln x}w=\dfrac{1}{\ln x}</span>. 这是一阶线性微分方程，利用求解公式得 <span class="tex-math tex-display">w=\mathrm{e}^{-\int\frac{\,\mathrm{d}x}{x\ln x}}\left(\int\frac{1}{\ln x}\mathrm{e}^{\int\frac{\,\mathrm{d}x}{x\ln x}}\,\mathrm{d}x+C\right)=\frac{1}{\ln x}(x+C).</span> 将变量 <span class="tex-math">w=\dfrac{1}{u}=\dfrac{1}{\cos y}</span> 代回，得 <span class="tex-math tex-display">(x+C)\cos y=\ln x.</span></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>记 <span class="tex-math">D=\left\{(x,y)\,\middle|\,0\le x+y\le\dfrac{\pi}{2},\ 0\le x-y\le\dfrac{\pi}{2}\right\}</span>，则 <span class="tex-math tex-display">\iint_D y\sin(x+y)\,\mathrm{d}x\,\mathrm{d}y=\underline{\hspace{2cm}}.</span></p>
<p><strong>【解答】</strong> （方法 1）利用三角公式：<span class="tex-math">\sin(x+y)=\sin x\cos y+\cos x\sin y</span>，并根据重积分的对称性，得 <span class="tex-math tex-display">\begin{align*}
\text{原式}&amp;=2\int_0^{\frac{\pi}{4}}y\sin y\,\mathrm{d}y\int_y^{\frac{\pi}{2}-y}\cos x\,\mathrm{d}x=2\int_0^{\frac{\pi}{4}}y\sin y(\cos y-\sin y)\,\mathrm{d}y\\
&amp;=\int_0^{\frac{\pi}{4}}y\sin 2y\,\mathrm{d}y+\int_0^{\frac{\pi}{4}}y\cos 2y\,\mathrm{d}y-\int_0^{\frac{\pi}{4}}y\,\mathrm{d}y\\
&amp;=\frac{1}{4}+\left(\frac{\pi}{8}-\frac{1}{4}\right)-\frac{\pi^2}{32}=\frac{\pi}{8}-\frac{\pi^2}{32}.
\end{align*}</span> （方法 2）利用二元变量代换，令 <span class="tex-math">\begin{cases}u=x+y\\ v=x-y\end{cases}</span>，则 <span class="tex-math">\begin{cases}x=\dfrac{1}{2}(u+v)\\[2mm] y=\dfrac{1}{2}(u-v)\end{cases}</span>. 因为 <span class="tex-math tex-display">J=\begin{vmatrix}\dfrac{\partial x}{\partial u} &amp; \dfrac{\partial x}{\partial v}\\[3mm] \dfrac{\partial y}{\partial u} &amp; \dfrac{\partial y}{\partial v}\end{vmatrix}
=\begin{vmatrix}\dfrac{1}{2} &amp; \dfrac{1}{2}\\[3mm] \dfrac{1}{2} &amp; -\dfrac{1}{2}\end{vmatrix}=-\frac{1}{2},</span> 所以 <span class="tex-math tex-display">\begin{align*}
\text{原式}&amp;=|J|\int_0^{\frac{\pi}{2}}\!\!\int_0^{\frac{\pi}{2}}\frac{1}{2}(u-v)\sin u\,\mathrm{d}u\,\mathrm{d}v=\frac{1}{4}\int_0^{\frac{\pi}{2}}\,\mathrm{d}v\int_0^{\frac{\pi}{2}}u\sin u\,\mathrm{d}u-\frac{1}{4}\int_0^{\frac{\pi}{2}}v\,\mathrm{d}v\int_0^{\frac{\pi}{2}}\sin u\,\mathrm{d}u\\
&amp;=\frac{1}{4}\times\frac{\pi}{2}\times 1-\frac{1}{4}\times\frac{\pi^2}{8}\times 1=\frac{\pi}{8}-\frac{\pi^2}{32}.
\end{align*}</span></p>
</dd>
</dl>
</div>

## 二、（本题满分 14 分）

<div class="exam-body" v-pre>
<p>记向量 <span class="tex-math">\overrightarrow{OA}</span> 与 <span class="tex-math">\overrightarrow{OB}</span> 的夹角为 <span class="tex-math">\alpha</span>，<span class="tex-math">\bigl|\overrightarrow{OA}\bigr|=1</span>，<span class="tex-math">\bigl|\overrightarrow{OB}\bigr|=2</span>，<span class="tex-math">\overrightarrow{OP}=(1-\lambda)\overrightarrow{OA}</span>，<span class="tex-math">\overrightarrow{OQ}=\lambda\overrightarrow{OB}</span>，<span class="tex-math">0\le\lambda\le 1</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>问当 <span class="tex-math">\lambda</span> 为何值时，<span class="tex-math">\bigl|\overrightarrow{PQ}\bigr|</span> 取得最小值；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 (1) 中的 <span class="tex-math">\lambda</span> 满足 <span class="tex-math">0&lt;\lambda&lt;\dfrac{1}{5}</span>，求夹角 <span class="tex-math">\alpha</span> 的取值范围.</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 根据余弦定理，并注意到 <span class="tex-math">0\le\alpha\le\pi</span>，得 <span class="tex-math tex-display">\begin{align*}
f(\lambda)=\bigl|\overrightarrow{PQ}\bigr|^2&amp;=(1-\lambda)^2+4\lambda^2-4\lambda(1-\lambda)\cos\alpha\\
&amp;=(5+4\cos\alpha)\lambda^2-2(1+2\cos\alpha)\lambda+1\\
&amp;=(5+4\cos\alpha)\left(\lambda-\frac{1+2\cos\alpha}{5+4\cos\alpha}\right)^2+1-\frac{(1+2\cos\alpha)^2}{5+4\cos\alpha},
\end{align*}</span> 因此，当 <span class="tex-math">\lambda=\dfrac{1+2\cos\alpha}{5+4\cos\alpha}</span> 时，<span class="tex-math">0\le\lambda\le 1</span>，<span class="tex-math">\bigl|\overrightarrow{PQ}\bigr|</span> 取得最小值. <span class="nodecor">------------ 6 分</span></p>
<p>(2) 令 <span class="tex-math">y=\cos\alpha</span>，则 <span class="tex-math">\lambda=\dfrac{1+2y}{5+4y}</span> 的反函数为 <span class="tex-math">g(\lambda)=-\dfrac{1}{2}\times\dfrac{5\lambda-1}{2\lambda-1}</span>. 易知 <span class="tex-math">g(\lambda)</span> 在 <span class="tex-math">\left(0,\dfrac{1}{5}\right)</span> 单调增加，其值域为 <span class="tex-math">\left(-\dfrac{1}{2},0\right)</span>，所以 <span class="tex-math">-\dfrac{1}{2}&lt;\cos\alpha&lt;0</span>，注意到 <span class="tex-math">\cos\alpha</span> 在 <span class="tex-math">[0,\pi]</span> 上单调减，解得 <span class="tex-math">\dfrac{\pi}{2}&lt;\alpha&lt;\dfrac{2\pi}{3}</span>，即夹角 <span class="tex-math">\alpha</span> 的取值范围为 <span class="tex-math">\left(\dfrac{\pi}{2},\dfrac{2\pi}{3}\right)</span>. <span class="nodecor">------------ 8 分</span></p>
</div>

## 三、（本题满分 14 分）

<div class="exam-body" v-pre>
<p><span class="tex-math">f(x)</span> 在 <span class="tex-math">(-1,1)</span> 上二阶可导，<span class="tex-math">f(0)=1</span>，且当 <span class="tex-math">x\ge 0</span> 时，<span class="tex-math">f(x)\ge 0</span>，<span class="tex-math">f'(x)\le 0</span>，<span class="tex-math">f''(x)\le f(x)</span>，证明：<span class="tex-math">f'(0)\ge-\sqrt{2}</span>.</p>
<p><strong>【解答】</strong> 任取 <span class="tex-math">x\in(0,1)</span>，对 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,x]</span> 上利用 Lagrange 中值定理，存在 <span class="tex-math">\xi\in(0,x)</span>，使得 <span class="tex-math">f(x)-f(0)=xf'(\xi)</span>. 因为 <span class="tex-math">f(0)=1</span>，<span class="tex-math">f(x)\ge 0\ (x&gt;0)</span>，所以 <span class="tex-math tex-display">-\frac{1}{x}\le f'(\xi)\le 0. \tag*{\text{-{}-{}-{}-{}-{}-{}-{}-{}-{}-{}-{}-}\ 5 分}</span> 令 <span class="tex-math">F(x)=[f'(x)]^2-[f(x)]^2</span>，则 <span class="tex-math">F(x)</span> 在 <span class="tex-math">(0,1)</span> <span style="color: red">[原卷字迹不清]</span> <span class="tex-math tex-display">F'(x)=2f'(x)[f''(x)-f(x)].</span> 根据题设条件，当 <span class="tex-math">x\ge 0</span> 时，<span class="tex-math">f'(x)\le 0</span>，<span class="tex-math">f''(x)\le f(x)</span>，所以 <span class="tex-math">F'(x)\ge 0</span>. 这表明 <span class="tex-math">F(x)</span> 在 <span class="tex-math">[0,1)</span> 上单调增加，从而有 <span class="tex-math">F(\xi)\ge F(0)</span>，可得 <span class="tex-math tex-display">[f'(\xi)]^2-[f'(0)]^2\ge[f(\xi)]^2-[f(0)]^2\ge-1,</span> 因此 <span class="tex-math">[f'(0)]^2\le[f'(\xi)]^2+1\le 1+\dfrac{1}{x^2}</span>. <span class="nodecor">------------ 7 分</span></p>
<p>由于 <span class="tex-math">\displaystyle\lim_{x\to 1^-}\left(1+\frac{1}{x^2}\right)=2</span>，所以 <span class="tex-math">[f'(0)]^2\le 2</span>，从而有 <span class="tex-math">f'(0)\ge-\sqrt{2}</span>. <span class="nodecor">------------ 2 分</span></p>
</div>

## 四、（本题满分 14 分）

<div class="exam-body" v-pre>
<p>证明：对任意正整数 <span class="tex-math">n</span>，恒有： <span class="tex-math tex-display">\int_0^{\frac{\pi}{2}}x\left(\frac{\sin nx}{\sin x}\right)^4\,\mathrm{d}x\le\left(\frac{n^2}{4}-\frac{1}{8}\right)\pi^2.</span></p>
<p><strong>【解答】</strong> 首先，利用归纳法易证：对 <span class="tex-math">n\ge 1</span>，<span class="tex-math">|\sin nx|\le n\sin x\ \left(0\le x\le\dfrac{\pi}{2}\right)</span>. <span class="nodecor">------------ 2 分</span></p>
<p>又由于 <span class="tex-math">|\sin nx|\le 1</span>，及 <span class="tex-math">\sin x\ge\dfrac{2}{\pi}x\ \left(0\le x\le\dfrac{\pi}{2}\right)</span>，<span class="nodecor">------------ 2 分</span></p>
<p>所以当 <span class="tex-math">n&gt;1</span> 时，得 <span class="tex-math tex-display">\begin{align*}
\int_0^{\frac{\pi}{2}}x\left(\frac{\sin nx}{\sin x}\right)^4\,\mathrm{d}x
&amp;=\int_0^{\frac{\pi}{2n}}x\left(\frac{\sin nx}{\sin x}\right)^4\,\mathrm{d}x+\int_{\frac{\pi}{2n}}^{\frac{\pi}{2}}x\left(\frac{\sin nx}{\sin x}\right)^4\,\mathrm{d}x\\
&amp;\le n^4\int_0^{\frac{\pi}{2n}}x\,\mathrm{d}x+\int_{\frac{\pi}{2n}}^{\frac{\pi}{2}}x\left(\frac{1}{2x/\pi}\right)^4\,\mathrm{d}x
=\frac{n^4}{2}\left(\frac{\pi}{2n}\right)^2+\frac{\pi^4}{16}\int_{\frac{\pi}{2n}}^{\frac{\pi}{2}}\frac{\,\mathrm{d}x}{x^3}\\
&amp;=\frac{n^2\pi^2}{8}+\frac{\pi^4}{16}\cdot\frac{1}{(-2x^2)}\bigg|_{\frac{\pi}{2n}}^{\frac{\pi}{2}}
=\frac{n^2\pi^2}{8}-\frac{\pi^4}{16}\left(\frac{2}{\pi^2}-\frac{2n^2}{\pi^2}\right)=\left(\frac{n^2}{4}-\frac{1}{8}\right)\pi^2.
\end{align*}</span> <span class="nodecor">------------ 8 分</span></p>
<p>当 <span class="tex-math">n=1</span> 时，<span class="tex-math">\displaystyle\int_0^{\frac{\pi}{2}}x\,\mathrm{d}x=\frac{\pi^2}{8}</span>，等号成立. <span class="nodecor">------------ 2 分</span></p>
</div>

## 五、（本题满分 14 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">z=f(x,y)</span> 是区域 <span class="tex-math">D=\{(x,y)\mid 0\le x\le 1,\ 0\le y\le 1\}</span> 上的可微函数，<span class="tex-math">f(0,0)=0</span>，且 <span class="tex-math">\,\mathrm{d}z\big|_{(0,0)}=3\,\mathrm{d}x+2\,\mathrm{d}y</span>，求极限 <span class="tex-math tex-display">\lim_{x\to 0^+}\frac{\displaystyle\int_0^{x^2}\,\mathrm{d}t\int_x^{\sqrt{t}}f(t,u)\,\mathrm{d}u}{1-\sqrt[4]{1-x^4}}.</span></p>
<p><strong>【解答】</strong> 交换二次积分的次序，得 <span class="tex-math">\displaystyle\int_0^{x^2}\,\mathrm{d}t\int_x^{\sqrt{t}}f(t,u)\,\mathrm{d}u=-\int_0^x\,\mathrm{d}u\int_0^{u^2}f(t,u)\,\mathrm{d}t</span>. <span class="nodecor">------------ 3 分</span></p>
<p>由于 <span class="tex-math">f(x,y)</span> 在 <span class="tex-math">D</span> 上可微，所以 <span class="tex-math">f(x,y)</span> 在点 <span class="tex-math">(0,0)</span> 的半径为 <span class="tex-math">1</span> 的扇形域内连续，从而 <span class="tex-math">\varphi(u)=\displaystyle\int_0^{u^2}f(t,u)\,\mathrm{d}t</span> 在 <span class="tex-math">u=0</span> 的某邻域内连续，因此 <span class="tex-math tex-display">\begin{align*}
I&amp;=\lim_{x\to 0^+}\frac{\displaystyle\int_0^{x^2}\,\mathrm{d}t\int_x^{\sqrt{t}}f(t,u)\,\mathrm{d}u}{1-\sqrt[4]{1-x^4}}
=\lim_{x\to 0^+}\frac{-\displaystyle\int_0^x\varphi(u)\,\mathrm{d}u}{\dfrac{x^4}{4}}
=-\lim_{x\to 0^+}\frac{\varphi(x)}{x^3}
=-\lim_{x\to 0^+}\frac{\displaystyle\int_0^{x^2}f(t,x)\,\mathrm{d}t}{x^3}\\
&amp;=-\lim_{x\to 0^+}\frac{f(\xi,x)x^2}{x^3}=-\lim_{x\to 0^+}\frac{f(\xi,x)}{x},\quad 0&lt;\xi&lt;x^2. \tag*{\text{-{}-{}-{}-{}-{}-{}-{}-{}-{}-{}-{}-}\ 6 分}
\end{align*}</span> 因为 <span class="tex-math">\,\mathrm{d}z\big|_{(0,0)}=3\,\mathrm{d}x+2\,\mathrm{d}y</span>，所以 <span class="tex-math">f_x(0,0)=3</span>，<span class="tex-math">f_y(0,0)=2</span>. 又 <span class="tex-math">f(0,0)=0</span>，于是 <span class="tex-math tex-display">f(\xi,x)=f(0,0)+f_x(0,0)\xi+f_y(0,0)x+o\bigl(\sqrt{\xi^2+x^2}\bigr)=3\xi+2x+o\bigl(\sqrt{\xi^2+x^2}\bigr).</span> 注意到 <span class="tex-math">0&lt;\dfrac{\xi}{x}&lt;x</span>，故由夹逼准则知 <span class="tex-math">\displaystyle\lim_{x\to 0^+}\frac{\xi}{x}=0</span>，从而 <span class="tex-math tex-display">\lim_{x\to 0^+}\frac{o\bigl(\sqrt{\xi^2+x^2}\bigr)}{x}=\lim_{x\to 0^+}\frac{o\bigl(\sqrt{\xi^2+x^2}\bigr)}{\sqrt{\xi^2+x^2}}\cdot\sqrt{1+\left(\frac{\xi}{x}\right)^2}=0.</span> 所以 <span class="tex-math tex-display">I=-\lim_{x\to 0^+}\frac{f(\xi,x)}{x}=-\lim_{x\to 0^+}\frac{3\xi+2x+o\bigl(\sqrt{\xi^2+x^2}\bigr)}{x}=-2. \tag*{\text{-{}-{}-{}-{}-{}-{}-{}-{}-{}-{}-{}-}\ 5 分}</span></p>
</div>

## 六、（本题满分 14 分）

<div class="exam-body" v-pre>
<p>设正项级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}a_n</span> 收敛，证明：存在收敛的正项级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}b_n</span>，使得 <span class="tex-math">\displaystyle\lim_{n\to\infty}\frac{a_n}{b_n}=0</span>.</p>
<p><strong>【解答】</strong> 因为 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}a_n</span> 收敛，所以 <span class="tex-math">\forall\varepsilon&gt;0</span>，存在 <span class="tex-math">N\in\mathbf{N}</span>，使得当 <span class="tex-math">n&gt;N</span> 时 <span class="tex-math">\displaystyle\sum_{k=n}^{\infty}a_k&lt;\varepsilon</span>.</p>
<p>特别，对 <span class="tex-math">k=1,2,\cdots</span>，取 <span class="tex-math">\varepsilon=\dfrac{1}{3^k}</span>，则存在 <span class="tex-math">1&lt;n_1&lt;n_2&lt;\cdots&lt;n_{k-1}&lt;n_k</span>，使得 <span class="tex-math">\displaystyle\sum_{l=n_k}^{\infty}a_l&lt;\frac{1}{3^k}</span>. <span class="nodecor">------------ 4 分</span></p>
<p>构造 <span class="tex-math">\{b_n\}</span> 如下：当 <span class="tex-math">1\le n&lt;n_1</span> 时，<span class="tex-math">b_n=a_n</span>；当 <span class="tex-math">n_k\le n&lt;n_{k+1}</span> 时，<span class="tex-math">b_n=2^ka_n</span>，<span class="tex-math">k=1,2,\cdots</span>. <span class="nodecor">------------ 5 分</span></p>
<p>显然，当 <span class="tex-math">n\to\infty</span> 时，<span class="tex-math">k\to\infty</span>，且 <span class="tex-math tex-display">\lim_{n\to\infty}\frac{a_n}{b_n}=\lim_{k\to\infty}\frac{a_n}{2^ka_n}=\lim_{k\to\infty}\frac{1}{2^k}=0.</span> 此时，有 <span class="tex-math tex-display">\begin{align*}
\sum_{n=1}^{\infty}b_n&amp;=\sum_{n=1}^{n_1-1}a_n+\sum_{l=n_1}^{n_2-1}2a_l+\sum_{l=n_2}^{n_3-1}2^2a_l+\cdots\\
&amp;\le\sum_{n=1}^{n_1-1}a_n+2\cdot\frac{1}{3}+2^2\cdot\left(\frac{1}{3}\right)^2+\cdots\\
&amp;=\sum_{n=1}^{n_1-1}a_n+\sum_{k=1}^{\infty}\frac{2^k}{3^k}=\sum_{n=1}^{n_1-1}a_n+2&lt;+\infty
\end{align*}</span> 因此，正项级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}b_n</span> 收敛. <span class="nodecor">------------ 5 分</span></p>
</div>
