---
title: "2025 年春季学期数学分析 B2 期末试卷参考解答"
---

# 2025 年春季学期数学分析 B2 期末试卷参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2025-spring-final) / **答案** / [试题+答案](/math/mathematical-analysis-b2/2025-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2025-spring-final-answers.pdf) · [⬇️ 下载 PDF（84 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2025-spring-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2025-spring-final/2025-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/2025-spring-final.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>(1) A：<span class="tex-math">\surd</span>；B：<span class="tex-math">\times</span>；C：<span class="tex-math">\times</span>。</p>
<p>(2) A：<span class="tex-math">\surd</span>；B：<span class="tex-math">\surd</span>。</p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>主要是借助 Beta 函数和余元公式。 <span class="tex-math tex-display">\begin{align*}
\text{原式}&amp;=\lim_{n\to\infty}\int_0^1\frac{t^{\frac1n-1}(1-t)^{-\frac1n}}n\,\mathrm{d}t=\lim_{n\to\infty}\frac1nB\left(\frac1n,1-\frac1n\right)\quad\text{（5分）}\\
&amp;=\lim_{n\to\infty}\frac1n\Gamma\left(\frac1n\right)\Gamma\left(1-\frac1n\right)=\lim_{n\to\infty}\frac{\pi/n}{\sin(\pi/n)}=1.\quad\text{（5分）}
\end{align*}</span></p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>第一步：将 <span class="tex-math">f(x)=x</span> 展开成余弦级数，先对 <span class="tex-math">f(x)</span> 进行偶延拓，从而有 <span class="tex-math tex-display">f(x)\sim\frac{a_0}2+\sum_{n=1}^{\infty}a_n\cos(nx),\qquad(\text{对应于 }b_n=0)\quad\text{（2分）}</span> 其中 <span class="tex-math tex-display">a_0=\frac2\pi\int_0^\pi x\,\mathrm{d}x=\frac2\pi\left[\frac{x^2}2\right]_0^\pi=\frac2\pi\cdot\frac{\pi^2}2=\pi,\quad\text{（1分）}</span> <span class="tex-math tex-display">a_n=\frac2\pi\int_0^\pi x\cos(nx)\,\mathrm{d}x=\frac2\pi\left(\frac{(-1)^n}{n^2}-\frac1{n^2}\right)=\frac2\pi\cdot\frac{(-1)^n-1}{n^2},\quad\text{（2分）}</span> 结合 Dirichlet 定理可知，余弦级数为： <span class="tex-math tex-display">x=\frac\pi2-\frac4\pi\sum_{k=1}^{\infty}\frac{\cos((2k-1)x)}{(2k-1)^2},\quad x\in[0,\pi].\quad\text{（2分）}</span> 第二步：把 <span class="tex-math">x=0</span> 代入上式可得 <span class="tex-math tex-display">\sum_{k=1}^{\infty}\frac1{(2k-1)^2}=\frac{\pi^2}8.\quad\text{（2分）}</span> 第三步：利用 Parseval 等式可得： <span class="tex-math tex-display">\frac1\pi\int_0^\pi x^2\,\mathrm{d}x=\frac{a_0^2}4+\frac12\sum_{n=1}^{\infty}a_n^2.\quad\text{（2分）}</span> 从而有： <span class="tex-math tex-display">\sum_{k=1}^{\infty}\frac1{(2k-1)^4}=\frac{\pi^4}{96}.\quad\text{（2分）}</span> 第四步：在 <span class="tex-math">[0,x]</span> 上积分余弦级数化简可得 <span class="tex-math tex-display">\sum_{n=1}^{\infty}\frac{\sin((2n-1)x)}{(2n-1)^3}=\frac\pi4\left(\frac\pi2x-\frac{x^2}2\right)=\frac{\pi^2}8x-\frac\pi8x^2.\quad\text{（3分）}</span></p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>利用 Green 公式和 <span class="tex-math">f(1)=f(4)</span> 可得： <span class="tex-math tex-display">\int_L\frac{f(xy)}y\,\mathrm{d}y=\iint_Df'(xy)\,\mathrm{d}x\,\mathrm{d}y
=\int_{1/2}^1\,\mathrm{d}x\int_{1/x}^{4x}f'(xy)\,\mathrm{d}y+\int_1^2\,\mathrm{d}x\int_x^{4/x}f'(xy)\,\mathrm{d}y=0.</span> 注记：正确使用 Green 公式得5分，正确计算二重积分得7分。二重积分的计算也可以用换元法，如：<span class="tex-math">u=xy</span>，<span class="tex-math">v=\dfrac yx</span> 等。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p><strong>方法一、</strong>直接投影到 <span class="tex-math">xOy</span> 平面有 <span class="tex-math tex-display">I=\iint_{x^2+y^2\le1}\bigl[4(x^2+y^2)-2x(2x+x^2+y^2)\bigr]\,\mathrm{d}x\,\mathrm{d}y=\pi.</span> <strong>方法二、</strong>注意到 <span class="tex-math">\Sigma</span> 不是闭合曲面，需要补上顶面 <span class="tex-math">\Sigma_1</span>：<span class="tex-math">z=1</span> 下侧使其闭合。设 <span class="tex-math">S=\Sigma\cup\Sigma_1</span>，则 <span class="tex-math">S</span> 是闭合曲面，取内侧。由高斯公式： <span class="tex-math tex-display">\iint_S\boldsymbol F\cdot\,\mathrm{d}\boldsymbol S=-\iiint_V6\,\mathrm{d}V=-6\cdot\operatorname{Volume\ of}V=-3\pi,</span> 这是因为：体积 <span class="tex-math">V</span> 是 <span class="tex-math">z=x^2+y^2</span> 从 <span class="tex-math">z=0</span> 到 <span class="tex-math">z=1</span> 之间的部分， <span class="tex-math tex-display">\operatorname{Volume}=\iint_{x^2+y^2\le1}\bigl(1-(x^2+y^2)\bigr)\,\mathrm{d}x\,\mathrm{d}y=\int_0^{2\pi}\int_0^1[(1-r^2)r]\,\mathrm{d}r\,\mathrm{d}\theta=\frac\pi2.</span> 现在计算 <span class="tex-math">\iint_{\Sigma_1}\boldsymbol F\cdot\,\mathrm{d}\boldsymbol S</span>。<span class="tex-math">\Sigma_1</span> 是 <span class="tex-math">z=1</span> 下侧，法向量为 <span class="tex-math">(0,0,-1)</span>，所以： <span class="tex-math tex-display">\iint_{\Sigma_1}\boldsymbol F\cdot\,\mathrm{d}\boldsymbol S=\iint_{\Sigma_1}4z\,\mathrm{d}x\,\mathrm{d}y=-4\iint_{x^2+y^2\le1}1\,\mathrm{d}x\,\mathrm{d}y=-4\pi.</span> 因此 <span class="tex-math tex-display">\iint_\Sigma\boldsymbol F\cdot\,\mathrm{d}\boldsymbol S=\iint_S\boldsymbol F\cdot\,\mathrm{d}\boldsymbol S-\iint_{\Sigma_1}\boldsymbol F\cdot\,\mathrm{d}\boldsymbol S=-3\pi+4\pi=\pi.</span> 注记：(1) 投影正确得6分，答案正确再得6分；(2) 会用 Gauss 公式得6分，答案正确6分。如果计算过程中差一符号，扣2分。</p>
<p>整理注：原答案计算 <span class="tex-math">\Sigma_1</span> 上积分时中间一步系数误作 <span class="tex-math">-2</span>，此处已改为 <span class="tex-math">-4</span>，结果不变。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>注意到 <span class="tex-math">f(x,y)</span> 在 <span class="tex-math">[0,1]\times[0,1]</span> 上连续可微，因此存在常数 <span class="tex-math">M&gt;0</span>，使得 <span class="tex-math tex-display">\frac{\left|\int_0^{x^2}\bigl(f(t,x)-f(0,x)\bigr)\,\mathrm{d}t\right|}{x^3}
\le\frac{\int_0^{x^2}|f'_1(\xi,x)|t\,\mathrm{d}t}{x^3}\le\frac M2x.\quad\text{（3分）}</span> 用洛必达法则可得： <span class="tex-math tex-display">\begin{align*}
I&amp;=\lim_{x\to0^+}\frac{\int_0^{x^2}f(t,x)\,\mathrm{d}t}{x^3e^{-\frac{x^4}4}}
=\lim_{x\to0^+}\frac{\int_0^{x^2}f(t,x)\,\mathrm{d}t}{x^3}\quad\text{（5分）}\\
&amp;=\lim_{x\to0^+}\frac{f(0,x)-f(0,0)}x+\lim_{x\to0^+}\frac{\int_0^{x^2}\bigl(f(t,x)-f(0,x)\bigr)\,\mathrm{d}t}{x^3}=f'_y(0,0).\quad\text{（4分）}
\end{align*}</span> 注：另一版本将分母写作 <span class="tex-math">1-e^{-x^4}</span>；与本卷使用相同的分子且 <span class="tex-math">\lim\limits_{x\to0}\dfrac{1-e^{-x^4/4}}{1-e^{-x^4}}=\dfrac14</span>，故该版本的答案为 <span class="tex-math">\dfrac14f'_y(0,0)</span>。</p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>设曲面 <span class="tex-math">\Sigma</span> 的单位法向量为 <span class="tex-math">\boldsymbol n</span>，由 Stokes 公式和 Cauchy-Schwarz 不等式得： <span class="tex-math tex-display">\begin{align*}
\left|\oint_\Gamma y\,\mathrm{d}x+z\,\mathrm{d}y+x\,\mathrm{d}z\right|
&amp;=\left|\iint_\Sigma\,\mathrm{d}y\,\mathrm{d}z+\,\mathrm{d}z\,\mathrm{d}x+\,\mathrm{d}x\,\mathrm{d}y\right|\quad\text{（4分）}\\
&amp;=\left|\iint_\Sigma(1,1,1)\cdot\boldsymbol n\,\mathrm{d}S\right|\quad\text{（3分）}\\
&amp;\le\left|\iint_\Sigma\|(1,1,1)\|\,\|\boldsymbol n\|\,\mathrm{d}S\right|=\sqrt3\,\sigma(\Sigma).\quad\text{（3分）}
\end{align*}</span></p>
</dd>
<dt><span>八、</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>先把积分拆分成两部分： <span class="tex-math tex-display">\int_1^{+\infty}f(x,\alpha)\,\mathrm{d}x=\int_1^2f(x,\alpha)\,\mathrm{d}x+\int_2^{+\infty}f(x,\alpha)\,\mathrm{d}x.</span> 当 <span class="tex-math">\alpha=0</span> 时，<span class="tex-math">f(x,0)=0</span>，积分显然收敛。不妨设 <span class="tex-math">\alpha&gt;0</span>，注意到</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>当 <span class="tex-math">x\to+\infty</span> 时，<span class="tex-math">f(x,\alpha)\sim\dfrac\pi{2x^3}</span>，积分 <span class="tex-math">\displaystyle\int_2^{+\infty}\frac1{x^3}\,\mathrm{d}x</span> 收敛。 （3分）</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>当 <span class="tex-math">x\to1^+</span> 时，<span class="tex-math">f(x,\alpha)\sim\dfrac{\arctan\alpha}{\sqrt{2(x-1)}}</span>，积分 <span class="tex-math">\displaystyle\int_1^2\frac1{\sqrt{x-1}}\,\mathrm{d}x</span> 是收敛的。 （3分）</p>
</dd>
</dl>
<p>从而知广义积分 <span class="tex-math">\displaystyle\int_1^{+\infty}f(x,\alpha)\,\mathrm{d}x</span> 收敛。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>注意到 <span class="tex-math">\displaystyle\int_1^{+\infty}\frac1{x\sqrt{x^2-1}}\,\mathrm{d}x</span> 收敛且 <span class="tex-math tex-display">\left|\frac{\partial f}{\partial\alpha}\right|=\left|\frac1{x\sqrt{x^2-1}(1+\alpha^2x^2)}\right|\le\frac1{x\sqrt{x^2-1}},</span> 由 Weierstrass 判别法知，含参变量积分 <span class="tex-math">\displaystyle\int_1^{+\infty}\frac{\partial f}{\partial\alpha}\,\mathrm{d}x</span> 在 <span class="tex-math">\alpha\ge0</span> 上一致收敛。 （5分）</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>利用第 (2) 问的结果，可以交换积分和导数的顺序 <span class="tex-math tex-display">\begin{align*}
\psi'(\alpha)&amp;=\int_1^{+\infty}\frac{\partial f}{\partial\alpha}\,\mathrm{d}x=\int_1^{+\infty}\frac1{x\sqrt{x^2-1}(1+\alpha^2x^2)}\,\mathrm{d}x\quad\text{（2分）}\\
&amp;=\int_0^{\pi/2}\frac1{1+\alpha^2\sec^2\theta}\,\mathrm{d}\theta\qquad\text{令 }x=\sec\theta,\ t=\tan\theta\\
&amp;=\int_0^{+\infty}\frac1{1+\alpha^2(1+t^2)}\cdot\frac{\,\mathrm{d}t}{1+t^2}=\frac\pi2\left(1-\frac\alpha{\sqrt{1+\alpha^2}}\right).\quad\text{（3分）}
\end{align*}</span> 结合 <span class="tex-math">\psi(0)=0</span> 有，<span class="tex-math">\psi(\alpha)=\dfrac\pi2\bigl(1+\alpha-\sqrt{1+\alpha^2}\bigr)</span>。 （2分）</p>
</dd>
</dl>
</dd>
</dl>
<p><span>注：另一版本中，第三题分数为 10 分（本卷为 16 分）；第六题定义域为 <span class="tex-math">\mathbb R^2</span>，分母为 <span class="tex-math">1-e^{-x^4}</span>（本卷为 <span class="tex-math">[0,1]\times[0,1]</span> 及 <span class="tex-math">1-e^{-x^4/4}</span>）。</span></p>
</div>
