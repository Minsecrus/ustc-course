---
title: "2024 年春季学期数学分析 A2 第二次小测试卷及参考解答"
---

# 2024 年春季学期数学分析 A2 第二次小测试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2024-spring-quiz2) / [答案](/math/mathematical-analysis-a2/2024-spring-quiz2-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2024-spring-quiz2-with-answers.pdf) · [⬇️ 下载 PDF（119 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2024-spring-quiz2-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2024-spring-quiz2/2024-spring-quiz2.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2024-spring-quiz2.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>计算累次积分。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^{2\pi}\,\mathrm{d}x\int_x^{2\pi}\frac{x\sin^2y}{y^2}\,\mathrm{d}y</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^2\,\mathrm{d}x\int_0^{\sqrt{2x-x^2}}\,\mathrm{d}y\int_0^{\sqrt{x^2+y^2}}z\sqrt{x^2+y^2}\,\mathrm{d}z</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) <span class="tex-math tex-display">\begin{aligned}
\int_0^{2\pi}\,\mathrm{d}x\int_x^{2\pi}\frac{x\sin^2y}{y^2}\,\mathrm{d}y
&amp;=\int_0^{2\pi}\int_0^y\frac{x\sin^2y}{y^2}\,\mathrm{d}x\,\mathrm{d}y\\
&amp;=\frac12\int_0^{2\pi}\sin^2y\,\mathrm{d}y=\frac\pi2.
\end{aligned}</span> (2) <span class="tex-math tex-display">\begin{aligned}
&amp;\int_0^2\,\mathrm{d}x\int_0^{\sqrt{2x-x^2}}\,\mathrm{d}y\int_0^{\sqrt{x^2+y^2}}z\sqrt{x^2+y^2}\,\mathrm{d}z\\
&amp;=\frac12\int_0^2\int_0^{\sqrt{2x-x^2}}(x^2+y^2)^{3/2}\,\mathrm{d}y\,\mathrm{d}x\\
&amp;=\frac12\iint_{x^2+y^2-2x\le0,\,y\ge0}(x^2+y^2)^{3/2}\,\mathrm{d}y\,\mathrm{d}x\\
&amp;=\frac12\int_0^{\pi/2}\int_0^{2\cos\theta}r^4\,\mathrm{d}r\,\mathrm{d}\theta
=\frac{16}5\int_0^{\pi/2}\cos^5\theta\,\mathrm{d}\theta=\frac{128}{75}.
\end{aligned}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">B</span> 是 <span class="tex-math">\mathbb{R}^2</span> 上的一个零测集，证明集合 <span class="tex-math">B</span> 没有内点。并举例说明此命题的逆命题不成立。</p>
<p><strong>【解答】</strong> 若 <span class="tex-math">B</span> 有内点，则含某个开圆盘，从而含一个正面积的闭小正方形。测度的单调性与 <span class="tex-math">m(B)=0</span> 矛盾。</p>
<p>反例取 <span class="tex-math">E=([0,1]\setminus\mathbb{Q})\times[0,1]</span>。任意开圆盘内有横坐标为有理数的点，故 <span class="tex-math">E</span> 无内点。单位正方形与 <span class="tex-math">E</span> 之差是可数条竖线段的并，测度为零，故 <span class="tex-math">m(E)=1</span>，<span class="tex-math">E</span> 不是零测集。</p>
<p><strong>原评分说明：</strong></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>这个题改的比较严格，证明占 4 分，举例占 3 分，对于例子的证明，无内点占 1 分，不零测占 2 分。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>对于证明部分，如果没有出现覆盖等字眼基本上就是 0 分，有的同学拿积分进行证明，对集合 <span class="tex-math">B</span> 甚至可能没有办法定义其面积，需要注意和零面积集进行区分；不为零面积则不零测这种论断显然是错误的；出现了记号错误等细节问题一律扣 1 分，如 <span class="tex-math">\sigma(B)</span>，<span class="tex-math">\sum_iI_i</span>；如果用有限个矩形进行覆盖，也基本上是 0 分；使用外测度等实分析内容酌情扣分，尤其是不写明符号意义的。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>对于例子，错误例子 6 分不得分。如 Cantor 集，但是其 Lebesgue 测度为 0，可以使用 fat-cantor 但是没有同学这么做；Peano 曲线也不对。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>对于证明，不可数则一定不零测是经典的错误。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>利用二重积分，计算极限 <span class="tex-math">\displaystyle\lim_{n\to\infty}\frac1n\sum_{i=1}^n\sum_{j=1}^n\frac i{i^2+j^2}</span>。</p>
<p><strong>【解答】</strong> 将式子凑成黎曼和的形式，即 <span class="tex-math tex-display">\frac1n\sum_{i=1}^n\sum_{j=1}^n\frac i{i^2+j^2}=\frac1{n^2}\sum_{i=1}^n\sum_{j=1}^n\frac{i/n}{(i/n)^2+(j/n)^2}.</span> 令 <span class="tex-math">g(x,y)=x/(x^2+y^2)</span>（原点以外），原式即 <span class="tex-math">S_n=\dfrac1{n^2}\sum_{i,j=1}^n g(i/n,j/n)</span>。由于 <span class="tex-math">g</span> 在原点附近无界，需说明黎曼和仍收敛到反常积分：</p>
<p>固定 <span class="tex-math">0&lt;\delta&lt;1</span>，将 <span class="tex-math">\max(i,j)\le\lfloor n\delta\rfloor</span> 的项分出。对固定 <span class="tex-math">m=\max(i,j)</span>，至多有 <span class="tex-math">2m-1</span> 项，且 <span class="tex-math">i/(i^2+j^2)\le 1/m</span>，故分出部分在原式中的贡献不超过 <span class="tex-math">2\lfloor n\delta\rfloor/n\le 2\delta</span>。其余各项是有界函数 <span class="tex-math">g\,\mathbf 1_{\{\max(x,y)&gt;\delta\}}</span> 的格点和，该函数在切分边界以外连续，故这些项趋于其二重积分。另一方面，在第一象限 <span class="tex-math">0\le g\le 1/\sqrt{x^2+y^2}</span>，从而 <span class="tex-math">[0,\delta]^2</span> 内的反常积分不超过 <span class="tex-math">\pi\sqrt2\,\delta/2</span>。先令 <span class="tex-math">n\to\infty</span>，再令 <span class="tex-math">\delta\downarrow0</span>，即得 <span class="tex-math tex-display">\lim_{n\to\infty}S_n=\iint_{[0,1]\times[0,1]}\frac{x}{x^2+y^2}\,\mathrm{d}x\,\mathrm{d}y.</span> 对所求积分做极坐标换元 <span class="tex-math tex-display">\begin{aligned}
\iint_{[0,1]\times[0,1]}\frac{x}{x^2+y^2}\,\mathrm{d}x\,\mathrm{d}y
&amp;=\int_0^{\pi/4}\int_0^{\sec\theta}\cos\theta\,\mathrm{d}r\,\mathrm{d}\theta+\int_{\pi/4}^{\pi/2}\int_0^{\csc\theta}\cos\theta\,\mathrm{d}r\,\mathrm{d}\theta\\
&amp;=\int_0^{\pi/4}\,\mathrm{d}\theta+\int_{\pi/4}^{\pi/2}\cot\theta\,\mathrm{d}\theta
=\frac\pi4+\left(\ln\sin\theta\right)\Big|_{\pi/4}^{\pi/2}
=\frac\pi4+\frac{\ln2}{2}.
\end{aligned}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>计算三重积分 <span class="tex-math">\displaystyle\iiint_\Omega\frac{xyz}{x^2+y^2}\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z</span>，其中 <span class="tex-math">\Omega</span> 是由曲面 <span class="tex-math">(x^2+y^2+z^2)^2=2xy</span> 所围成的闭区域在第一卦限部分。</p>
<p><strong>【解答】</strong> 在第一卦限取 <span class="tex-math tex-display">x=\rho\sin\varphi\cos\theta,\quad
y=\rho\sin\varphi\sin\theta,\quad
z=\rho\cos\varphi,\qquad0\le\theta,\varphi\le\pi/2.</span> 边界给出 <span class="tex-math">\rho^4=\rho^2\sin^2\varphi\sin2\theta</span>，所以 <span class="tex-math">0\le\rho\le\sin\varphi\sqrt{\sin2\theta}</span>。被积式为 <span class="tex-math">\rho\cos\varphi\cos\theta\sin\theta</span>，乘雅可比后积分得 <span class="tex-math tex-display">\begin{aligned}
I&amp;=\int_0^{\pi/2}\int_0^{\pi/2}
\int_0^{\sin\varphi\sqrt{\sin2\theta}}
\rho^3\sin\varphi\cos\varphi\cos\theta\sin\theta
\,\,\mathrm{d}\rho\,\mathrm{d}\varphi\,\mathrm{d}\theta\\
&amp;=\left(\int_0^{\pi/2}\sin^5\varphi\cos\varphi\,\,\mathrm{d}\varphi\right)
\left(\int_0^{\pi/2}\sin^3\theta\cos^3\theta\,\,\mathrm{d}\theta\right)\\
&amp;=\frac16\int_0^1u^3(1-u^2)\,\,\mathrm{d}u
=\frac16\left(\frac14-\frac16\right)=\frac1{72}.
\end{aligned}</span> 区域内分母为零仅可能在原点；由 <span class="tex-math">0\le xyz/(x^2+y^2)\le z/2</span>，在原点补值 <span class="tex-math">0</span> 不影响积分。</p>
<p><strong>原评分说明：</strong></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>这个题改的相当松，参数 <span class="tex-math">\theta</span> 与 <span class="tex-math">\phi</span> 的范围一个 1 分，<span class="tex-math">r</span> 的范围 3 分，换元公式的正确性 3 分，积分结果 2 分。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>如果没有用到极坐标换元但是算错了的基本上没什么分。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>计算正确即得满分。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>答案 <span class="tex-math">\dfrac1{72}</span>。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>证明：曲面 <span class="tex-math">z=4+x^2+y^2</span> 上任一点处的切平面与曲面 <span class="tex-math">z=x^2+y^2</span> 所围成立体的体积为定值。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">F(x,y,z)=x^2+y^2+4-z</span>，则曲面上任一点 <span class="tex-math">P(x_0,y_0,z_0)</span> 处的切平面的法向量为 <span class="tex-math">(2x_0,2y_0,-1)</span>，从而 <span class="tex-math">P</span> 点处的切平面方程为 <span class="tex-math">2x_0(x-x_0)+2y_0(y-y_0)-(z-z_0)=0</span>，化简得 <span class="tex-math">2x_0x+2y_0y-z+4-x_0^2-y_0^2=0</span>。联立 <span class="tex-math tex-display">\begin{cases}2x_0x+2y_0y-z+4-x_0^2-y_0^2=0,\\z=x^2+y^2.\end{cases}</span> 消去 <span class="tex-math">z</span>，得方程 <span class="tex-math">(x-x_0)^2+(y-y_0)^2=4</span>。令区域 <span class="tex-math">D=\{(x,y):(x-x_0)^2+(y-y_0)^2\le4\}</span>，则所求立体体积为 <span class="tex-math tex-display">\begin{aligned}
V&amp;=\iiint\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z
=\iint_D\,\mathrm{d}x\,\mathrm{d}y\int_{x^2+y^2}^{2x_0x+2y_0y+4-x_0^2-y_0^2}\,\mathrm{d}z\\
&amp;=\iint_D\bigl(4-(x-x_0)^2-(y-y_0)^2\bigr)\,\mathrm{d}x\,\mathrm{d}y
=\int_0^{2\pi}\int_0^2(4-r^2)r\,\mathrm{d}r\,\mathrm{d}\theta=8\pi.
\end{aligned}</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">f</span> 是单变量函数，证明： <span class="tex-math tex-display">\int_0^1\,\mathrm{d}x_1\int_0^{x_1}\,\mathrm{d}x_2\cdots\int_0^{x_{n-1}}f(x_n)\,\mathrm{d}x_n
=\frac1{(n-1)!}\int_0^1f(t)(1-t)^{n-1}\,\mathrm{d}t.</span></p>
<p><strong>【解答】</strong> （以下设 <span class="tex-math">f</span> 在 <span class="tex-math">[0,1]</span> 上黎曼可积。）左端是 <span class="tex-math">0\le x_n\le\cdots\le x_1\le1</span> 上 <span class="tex-math">f(x_n)</span> 的积分。可积性保证在这个单纯形上可换序。固定 <span class="tex-math">x_n=t</span>，其余 <span class="tex-math">n-1</span> 个坐标在 <span class="tex-math">[t,1]^{n-1}</span> 中按大小排序。各排列给出等体积的 <span class="tex-math">(n-1)!</span> 块，公共边界由对角超平面构成，测度为零。相应截面体积为 <span class="tex-math">(1-t)^{n-1}/(n-1)!</span>，再对 <span class="tex-math">t\in[0,1]</span> 积分即得；<span class="tex-math">n=1</span> 时直接成立。</p>
<p><strong>原评分说明：</strong></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>这是课本的问题原题。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>如果没有彰显出换序这一步，一般得分很低，这都已经是很简单的题目了，再跳过换序这一步真不知道还有什么得分点。只写了一步换序的同学会有 4 分左右过程分。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>利用 <span class="tex-math">n</span> 维单形但是存在 gap 的同学扣了 2 分过程分。</p>
</dd>
</dl>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>设函数 <span class="tex-math">f(x,y)</span> 在单位圆盘域上有连续的一阶偏导数，且在圆盘的边界上函数值恒为 <span class="tex-math">0</span>，证明 <span class="tex-math tex-display">\lim_{\varepsilon\to0^+}-\frac1{2\pi}\iint_D\frac{xf_x'+yf_y'}{x^2+y^2}\,\mathrm{d}x\,\mathrm{d}y=f(0,0),</span> 其中 <span class="tex-math">D</span> 为圆盘域：<span class="tex-math">\varepsilon^2\le x^2+y^2\le1</span>。</p>
<p><strong>【解答】</strong> 作极坐标换元，再由链式法则可得 <span class="tex-math tex-display">\begin{cases}\dfrac{\partial f}{\partial r}=\dfrac{\partial f}{\partial x}\cos\theta+\dfrac{\partial f}{\partial y}\sin\theta,\\[2mm]
\dfrac{\partial f}{\partial\theta}=\dfrac{\partial f}{\partial x}(-r\sin\theta)+\dfrac{\partial f}{\partial y}r\cos\theta.\end{cases}</span> 代入式中化简得 <span class="tex-math tex-display">\begin{aligned}
I&amp;=\iint_D\frac{xf_x'+yf_y'}{x^2+y^2}\,\mathrm{d}x\,\mathrm{d}y
=\iint_D\frac{r\frac{\partial f}{\partial r}}{r^2}r\,\mathrm{d}r\,\mathrm{d}\theta
=\iint_D\frac{\partial f}{\partial r}\,\mathrm{d}r\,\mathrm{d}\theta\\
&amp;=\int_0^{2\pi}\,\mathrm{d}\theta\int_\varepsilon^1\frac{\partial f}{\partial r}\,\mathrm{d}r\\
&amp;=\int_0^{2\pi}f(\cos\theta,\sin\theta)\,\mathrm{d}\theta-\int_0^{2\pi}f(\varepsilon\cos\theta,\varepsilon\sin\theta)\,\mathrm{d}\theta\\
&amp;=-\int_0^{2\pi}f(\varepsilon\cos\theta,\varepsilon\sin\theta)\,\mathrm{d}\theta\\
&amp;=-2\pi f(\varepsilon\cos\theta_0,\varepsilon\sin\theta_0),\qquad\theta_0\in[0,2\pi].
\end{aligned}</span> 故 <span class="tex-math tex-display">\lim_{\varepsilon\to0^+}-\frac1{2\pi}\iint_D\frac{xf_x'+yf_y'}{x^2+y^2}\,\mathrm{d}x\,\mathrm{d}y
=\lim_{\varepsilon\to0^+}f(\varepsilon\cos\theta_0,\varepsilon\sin\theta_0)=f(0,0).</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>证明： <span class="tex-math tex-display">\frac{\sqrt\pi}2\bigl(1-\mathrm{e}^{-a^2}\bigr)^{1/2}&lt;\int_0^a\mathrm{e}^{-x^2}\,\mathrm{d}x&lt;\frac{\sqrt\pi}2\bigl(1-\mathrm{e}^{-\frac4\pi a^2}\bigr)^{1/2},</span> 其中 <span class="tex-math">a</span> 是任一正数。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">I=\int_0^a\mathrm{e}^{-x^2}\,\mathrm{d}x&gt;0</span>，<span class="tex-math">Q=[0,a]^2</span>。则 <span class="tex-math">I^2=\iint_Q\mathrm{e}^{-x^2-y^2}\,\mathrm{d}x\,\mathrm{d}y</span>。记第一象限内半径 <span class="tex-math">R</span> 的四分之一圆盘为 <span class="tex-math">D_R</span>。极坐标积分给出 <span class="tex-math tex-display">\iint_{D_R}\mathrm{e}^{-x^2-y^2}\,\mathrm{d}x\,\mathrm{d}y=\frac\pi4\bigl(1-\mathrm{e}^{-R^2}\bigr).</span> <strong>左侧不等式。</strong>由于 <span class="tex-math">D_a\subset Q</span> 且 <span class="tex-math">Q\setminus D_a</span> 有正面积、被积函数严格为正，故 <span class="tex-math">I^2&gt;\frac\pi4(1-\mathrm{e}^{-a^2})</span>。取正平方根得左式。</p>
<p><strong>右侧不等式。</strong>取 <span class="tex-math">R=2a/\sqrt\pi</span>，则 <span class="tex-math">|D_R|=|Q|=a^2</span>，且 <span class="tex-math">a&lt;R&lt;\sqrt2a</span>。两差集 <span class="tex-math">D_R\setminus Q</span> 与 <span class="tex-math">Q\setminus D_R</span> 均有相同的正面积。前者上除了边界外被积函数大于 <span class="tex-math">\mathrm{e}^{-R^2}</span>，后者上小于 <span class="tex-math">\mathrm{e}^{-R^2}</span>。因此 <span class="tex-math tex-display">\iint_{D_R\setminus Q}\mathrm{e}^{-x^2-y^2}\,\mathrm{d}x\,\mathrm{d}y &gt;
\iint_{Q\setminus D_R}\mathrm{e}^{-x^2-y^2}\,\mathrm{d}x\,\mathrm{d}y.</span> 加上公共部分即 <span class="tex-math">I^2&lt;\frac\pi4(1-\mathrm{e}^{-4a^2/\pi})</span>，取正平方根得右式。两式在题设 <span class="tex-math">a&gt;0</span> 时均无等号。</p>
<p><strong>原评分说明：</strong></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>这是经典的概率积分，在 tip 里面也强调过了。本题评分标准与隔壁班几乎相同。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>将该积分转化为二重积分得 2 分，不等式的一边得 4 分，一般半径正确就可以得到这 4 分，对于不等式右边的放缩原因说明不充分，没有指明函数的径向增减关系的扣 1 分。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>有同学利用了求导的办法完成了这个题的一部分，同样是不等式的一边得 4 分。</p>
</dd>
</dl>
</dd>
</dl>
</div>
