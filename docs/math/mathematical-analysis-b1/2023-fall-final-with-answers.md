---
title: "2023 年秋季学期数学分析 B1 期末试卷及参考解答"
---

# 2023 年秋季学期数学分析 B1 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2023-fall-final) / [答案](/math/mathematical-analysis-b1/2023-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2023-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（84 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2023-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2023-fall-final/2023-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2023-fall-final.pdf) · [🗂️ 原合集（第 5-8 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-2023-fall-midterm-final-answers.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>计算下列各题（<strong>每小题 6 分，共 36 分</strong>）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求不定积分 <span class="tex-math">\displaystyle\int|x|\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\text{原式}=\begin{cases}\frac12x^2,&amp;x\geqslant0\\ -\frac12x^2,&amp;x&lt;0\end{cases}+C</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求不定积分 <span class="tex-math">\displaystyle\int\frac{x+1}{x^2(x-1)}\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">\frac{x+1}{x^2(x-1)}=\frac{-2}{x}+\frac{-1}{x^2}+\frac{2}{x-1}</span>，原式 <span class="tex-math">=-2\ln|x|+\frac1x+2\ln|x-1|+C</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求定积分 <span class="tex-math">\displaystyle\int_{-1}^1\frac{x^2+x^3}{1+\sqrt{1-x^2}}\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\text{原式}=\int_{-1}^1\frac{x^2}{1+\sqrt{1-x^2}}\,\mathrm{d}x
=2\int_0^1\frac{x^2\bigl(1-\sqrt{1-x^2}\bigr)}{1-(1-x^2)}\,\mathrm{d}x
=2-2\int_0^{\frac\pi2}\cos^2x\,\mathrm{d}x=2-\frac\pi2.</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>求极限 <span class="tex-math">\displaystyle\lim_{n\to\infty}\sum_{k=1}^n\frac{\pi}{4n}\sec^2\left(\frac{k\cdot\pi}{4n}\right)</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\displaystyle\text{原式}=\int_0^{\frac\pi4}\sec^2x\,\mathrm{d}x=\tan x\Big|_0^{\frac\pi4}=1</span>。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^{+\infty}x^3\mathrm{e}^{-x^2}\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\displaystyle\text{原式}=\frac12\int_0^{+\infty}t\mathrm{e}^{-t}\,\mathrm{d}t=\frac12</span>。</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>求 <span class="tex-math">(1+x^2)\ln(1+x^2)</span> 的 Maclaurin 级数，并求其收敛半径。</p>
<p><strong>【解答】</strong> <span class="tex-math">\displaystyle\text{原式}=(1+x^2)\sum_{n=0}^{\infty}\frac{(-1)^n}{n+1}x^{2(n+1)}=x^2+\sum_{n=2}^{\infty}\frac{(-1)^n}{(n-1)n}x^{2n}</span>。</p>
<p>收敛半径 <span class="tex-math">\displaystyle R=\lim_{n\to\infty}\frac{1}{\sqrt[n]{1/(n-1)n}}=1</span>。</p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（10 分）求常微分方程 <span class="tex-math">y''-3y'+2y=\mathrm{e}^x</span> 的通解。</p>
<p><strong>【解答】</strong> 对应齐次方程的特征方程为 <span class="tex-math">\lambda^2-3\lambda+2=0\Rightarrow\lambda_1=1,\lambda_2=2</span>。故齐次方程的通解为 <span class="tex-math">y_h=c_1\mathrm{e}^x+c_2\mathrm{e}^{2x}</span>。</p>
<p>根据非齐次项特点，可设原方程有特解 <span class="tex-math">y^*=x\cdot(c\mathrm{e}^x)</span>。代入得： <span class="tex-math tex-display">c\mathrm{e}^x\bigl(x+2-3(x+1)+2x\bigr)=\mathrm{e}^x\Rightarrow c=-1\Rightarrow y^*=-x\mathrm{e}^x.</span> 故所求通解为 <span class="tex-math">y=y_h+y^*=c_1\mathrm{e}^x+c_2\mathrm{e}^{2x}-x\mathrm{e}^x</span>，<span class="tex-math">c_1,c_2</span> 为任意常数。</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（12 分）已知曲线 <span class="tex-math">y=\dfrac{\mathrm{e}^x+\mathrm{e}^{-x}}{2}</span> <span class="tex-math">(0\le x\le1)</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求曲线的长度；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求由给定曲线和直线 <span class="tex-math">x=0</span>，<span class="tex-math">x=1</span>，<span class="tex-math">y=0</span> 围成的平面图形绕 <span class="tex-math">x</span> 轴旋转一周所得立体的体积。</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) <span class="tex-math">\displaystyle s=\int_0^1\sqrt{1+y'^2(x)}\,\mathrm{d}x=\int_0^1\sqrt{1+\left(\frac{\mathrm{e}^x-\mathrm{e}^{-x}}{2}\right)^2}\,\mathrm{d}x=\int_0^1\frac{\mathrm{e}^x+\mathrm{e}^{-x}}{2}\,\mathrm{d}x=\frac{\mathrm{e}^2-1}{2\mathrm{e}}</span>。</p>
<p>(2) <span class="tex-math">\displaystyle V=\int_0^1\pi y^2\,\mathrm{d}x=\pi\int_0^1\left(\frac{2+\mathrm{e}^{2x}+\mathrm{e}^{-2x}}{4}\right)\,\mathrm{d}x=\frac\pi8\left(4+\mathrm{e}^2-\mathrm{e}^{-2}\right)</span>。</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（10 分）求幂级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{x^n}{2n-1}</span> 的收敛域与和函数。</p>
<p><strong>【解答】</strong> 收敛半径为 <span class="tex-math">\dfrac{1}{\lim\limits_{n\to\infty}\sqrt[n]{1/(2n-1)}}=1</span>，收敛域为 <span class="tex-math">[-1,1)</span>。设 <span class="tex-math">S(x)=\displaystyle\sum_{n=1}^{\infty}\frac{x^n}{2n-1}</span>。</p>
<p><span class="tex-math">x\in[0,1)</span> 时，令 <span class="tex-math">x=t^2</span> <span class="tex-math">(t\ge0)</span>，则 <span class="tex-math tex-display">S(t^2)=t\sum_{n=1}^{\infty}\frac{t^{2n-1}}{2n-1}\Rightarrow\left(\frac{S(t^2)}{t}\right)'=\sum_{n=1}^{\infty}t^{2n-2}=\frac{1}{1-t^2}.</span> 由 <span class="tex-math">S'(t^2)|_{t=0}=0</span> 可得：<span class="tex-math">\displaystyle S(t^2)=t\int_0^t\frac{1}{1-u^2}\,\mathrm{d}u=\frac t2\ln\frac{1+t}{1-t}\Rightarrow S(x)=\frac{\sqrt x}{2}\ln\frac{1+\sqrt x}{1-\sqrt x}</span>；</p>
<p><span class="tex-math">x\in[-1,0)</span> 时，令 <span class="tex-math">x=-t^2</span> <span class="tex-math">(t&gt;0)</span>，则 <span class="tex-math tex-display">S(-t^2)=t\sum_{n=1}^{\infty}\frac{(-1)^n}{2n-1}t^{2n-1}\Rightarrow\left(\frac{S(-t^2)}{t}\right)'=\sum_{n=1}^{\infty}(-1)^nt^{2n-2}=-\frac{1}{1+t^2}.</span> 由 <span class="tex-math">S'(t^2)|_{t=0}=0</span> 可得：<span class="tex-math">S(-t^2)=-t\arctan t\Rightarrow S(x)=-\sqrt{-x}\arctan\sqrt{-x}</span>。</p>
<p>综合得，和函数为 <span class="tex-math tex-display">S(x)=\begin{cases}\dfrac{\sqrt x}{2}\ln\dfrac{1+\sqrt x}{1-\sqrt x},&amp;x\in[0,1),\\[8pt] -\sqrt{-x}\arctan\sqrt{-x},&amp;x\in[-1,0).\end{cases}</span> （注：上面“由 <span class="tex-math">S'(t^2)|_{t=0}=0</span>”实际用到的是 <span class="tex-math">\lim\limits_{t\to0}\frac{S(\pm t^2)}{t}=0</span>；<span class="tex-math">x=-1</span> 处的值由 Abel 定理（和函数在收敛端点左连续）得到。）</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（8 分）设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 上二阶导函数连续，<span class="tex-math">f(0)=f(1)=0</span>。证明： <span class="tex-math tex-display">\int_0^1|f''(x)|\,\mathrm{d}x\ge4\max_{x\in[0,1]}|f(x)|.</span></p>
<p><strong>【解答】</strong> 证明：设 <span class="tex-math">|f(x)|</span> 的最大值点为 <span class="tex-math">x_0</span>，不妨设 <span class="tex-math">x_0\ne0,1</span>（否则 <span class="tex-math">f(x)\equiv0</span>，结论显然成立）。由 Lagrange 中值定理，<span class="tex-math">\exists\,\xi_1\in(0,x_0)</span>，<span class="tex-math">\xi_2\in(x_0,1)</span>，s.t. <span class="tex-math tex-display">\begin{cases}f(x_0)-f(0)=f'(\xi_1)x_0\\ f(1)-f(x_0)=f'(\xi_2)(1-x_0)\end{cases}
\Rightarrow\begin{cases}f'(\xi_1)=\dfrac{f(x_0)}{x_0}\\[6pt] f'(\xi_2)=\dfrac{-f(x_0)}{1-x_0}\end{cases}</span> 于是 <span class="tex-math tex-display">\begin{align*}
\int_0^1|f''(x)|\,\mathrm{d}x&amp;\geqslant\int_{\xi_1}^{\xi_2}|f''(x)|\,\mathrm{d}x\geqslant\left|\int_{\xi_1}^{\xi_2}f''(x)\,\mathrm{d}x\right|=|f'(\xi_2)-f'(\xi_1)|\\
&amp;=\left|\frac{f(x_0)}{x_0}+\frac{f(x_0)}{1-x_0}\right|=\frac{|f(x_0)|}{x_0(1-x_0)}\geqslant4|f(x_0)|=4\max_{x\in[0,1]}|f(x)|.
\end{align*}</span></p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（14 分）设 <span class="tex-math">\displaystyle u_n=\int_0^1\frac{\,\mathrm{d}t}{(1+t^2)^n}</span> <span class="tex-math">(n\geqslant1)</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明数列 <span class="tex-math">\{u_n\}</span> 收敛，并求极限 <span class="tex-math">\lim\limits_{n\to\infty}u_n</span>；</p>
<p><strong>【解答】</strong> 证明：显然 <span class="tex-math">u_n</span> 单调递减且有下界 <span class="tex-math">0</span>，故 <span class="tex-math">\{u_n\}</span> 收敛。（2 分）</p>
<p><span class="tex-math">\forall\varepsilon&gt;0</span>，<span class="tex-math">\exists N\in\mathbb{N}</span>，s.t. 当 <span class="tex-math">n&gt;N</span> 时，<span class="tex-math">\frac{1}{(1+\varepsilon^2)^n}&lt;\varepsilon</span>。故当 <span class="tex-math">n&gt;N</span> 时， <span class="tex-math tex-display">0&lt;u_n=\int_0^{\varepsilon}\frac{\,\mathrm{d}t}{(1+t^2)^n}+\int_{\varepsilon}^1\frac{\,\mathrm{d}t}{(1+t^2)^n}&lt;\varepsilon+\frac{1-\varepsilon}{(1+\varepsilon^2)^n}&lt;\varepsilon+\frac{1}{(1+\varepsilon^2)^n}&lt;2\varepsilon.</span> 即 <span class="tex-math">\lim\limits_{n\to\infty}u_n=0</span>。</p>
<p>注：在成功计算极限的情形下，第一句可以是多余的。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}(-1)^nu_n</span> 条件收敛；</p>
<p><strong>【解答】</strong> <span class="tex-math">\{u_n\}</span> 单调递减趋于 <span class="tex-math">0</span>，由 Leibniz 判别法知 <span class="tex-math">\sum\limits_{n=1}^{\infty}(-1)^nu_n</span> 收敛；且当 <span class="tex-math">n\ge2</span> 时， <span class="tex-math tex-display">u_n=\int_0^1\frac{\,\mathrm{d}t}{(1+t^2)^n}\geqslant\int_0^1\frac{\,\mathrm{d}t}{(1+t)^n}=\frac{1}{n-1}\left(1-2^{1-n}\right)\sim\frac1n\ (n\to\infty).</span> <span class="tex-math">\sum\limits_{n=1}^{\infty}\dfrac1n</span> 发散，由比较判别法知 <span class="tex-math">\sum\limits_{n=1}^{\infty}u_n</span> 发散。综合得，<span class="tex-math">\sum\limits_{n=1}^{\infty}(-1)^nu_n</span> 条件收敛。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>证明当 <span class="tex-math">p\ge1</span> 时级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{u_n}{n^p}</span> 收敛，并求级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{u_n}{n}</span> 和。</p>
<p><strong>【解答】</strong> 由比较判别法知，只需证明 <span class="tex-math">\sum\limits_{n=1}^{\infty}\dfrac{u_n}{n}</span> 收敛。 <span class="tex-math tex-display">\begin{align*}
u_n&amp;=\int_0^1\frac{1}{(1+t^2)^n}\,\mathrm{d}t=\frac{t}{(1+t^2)^n}\bigg|_0^1-\int_0^1t\cdot(-n)\cdot\frac{2t}{(1+t^2)^{n+1}}\,\mathrm{d}t=\frac{1}{2^n}+2n\int_0^1\frac{t^2+1-1}{(1+t^2)^{n+1}}\,\mathrm{d}t\\
&amp;=\frac{1}{2^n}+2n(u_n-u_{n+1})\Rightarrow u_{n+1}=\left(1-\frac{1}{2n}\right)u_n+\frac{1}{2n\cdot2^n}\Rightarrow u_{n+1}-u_n=-\frac{u_n}{2n}+\frac{1}{2n\cdot2^n}.\\
&amp;\Rightarrow u_{n+1}-u_1=-\frac12\sum_{k=1}^n\frac{u_k}{k}+\frac12\cdot\sum_{k=1}^n\frac{1}{k\cdot2^k}.
\end{align*}</span> 令 <span class="tex-math">n\to\infty</span>，并由 <span class="tex-math">\sum\limits_{k=1}^{\infty}\dfrac{1}{k\cdot2^k}=\ln2</span> 得 <span class="tex-math">\sum\limits_{k=1}^{\infty}\dfrac{u_k}{k}=2u_1+\ln2=\dfrac\pi2+\ln2</span>。</p>
</dd>
</dl>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>（10 分）证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>函数项级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{(-x\ln x)^n}{n!}</span> 在 <span class="tex-math">(0,1]</span> 上一致收敛。</p>
<p><strong>【解答】</strong> <span class="tex-math">\max\limits_{x\in(0,1]}|x\ln x|=\frac1{\mathrm{e}}</span>。因为 <span class="tex-math">\left|\frac{(-x\ln x)^n}{n!}\right|\leqslant\frac{1}{\mathrm{e}^nn!}</span> 且 <span class="tex-math">\sum\limits_{n=1}^{\infty}\frac{1}{\mathrm{e}^nn!}</span> 收敛，由 Weierstrass 判别法知 <span class="tex-math">\sum\limits_{n=1}^{\infty}\frac{(-x\ln x)^n}{n!}</span> 在 <span class="tex-math">(0,1]</span> 上一致收敛。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^1x^{-x}\,\mathrm{d}x=\sum_{n=1}^{\infty}\frac{1}{n^n}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\int_0^1x^{-x}\,\mathrm{d}x=\int_0^1\mathrm{e}^{-x\ln x}\,\mathrm{d}x=\int_0^1\left(\sum_{n=0}^{\infty}\frac{1}{n!}(-x\ln x)^n\right)\,\mathrm{d}x=\sum_{n=0}^{\infty}\frac{(-1)^n}{n!}\int_0^1x^n\ln^nx\,\mathrm{d}x.</span> 积分与无穷求和可交换次序是因为函数项级数在 <span class="tex-math">[0,1]</span> 上的一致收敛性。</p>
<p>令 <span class="tex-math">I_{m,n}=\displaystyle\int_0^1x^m\ln^nx\,\mathrm{d}x</span>，则 <span class="tex-math tex-display">\begin{align*}
I_{m,n}&amp;=\int_0^1\frac{\ln^nx}{m+1}\mathrm{d}\left(x^{m+1}\right)=\frac{1}{m+1}\left(x^{m+1}\ln^nx\Big|_0^1-\int_0^1x^{m+1}\frac{n\ln^{n-1}x}{x}\,\mathrm{d}x\right)=\frac{-n}{m+1}I_{m,n-1}\\
&amp;=\frac{-n}{m+1}\cdot\frac{-(n-1)}{m+1}I_{m,n-2}=\cdots=\frac{(-1)^nn!}{(m+1)^n}I_{m,0}=\frac{(-1)^nn!}{(m+1)^{n+1}}.
\end{align*}</span> 故 <span class="tex-math">\displaystyle\int_0^1x^n\ln^nx\,\mathrm{d}x=I_{n,n}=\frac{(-1)^nn!}{(n+1)^{n+1}}</span>。代入得 <span class="tex-math tex-display">\int_0^1x^{-x}\,\mathrm{d}x=\sum_{n=0}^{\infty}\frac{(-1)^n}{n!}\frac{(-1)^nn!}{(n+1)^{n+1}}=\sum_{n=0}^{\infty}\frac{1}{(n+1)^{n+1}}=\sum_{n=1}^{\infty}\frac{1}{n^n}.</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
