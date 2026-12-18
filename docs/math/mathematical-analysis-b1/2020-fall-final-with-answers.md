---
title: "2020 年秋季学期数学分析 B1 期末试卷及参考解答"
---

# 2020 年秋季学期数学分析 B1 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2020-fall-final) / [答案](/math/mathematical-analysis-b1/2020-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2020-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（120 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2020-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2020-fall-final/2020-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2020-fall-final.pdf) · [🗂️ 原合集（第 31 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf)

</div>

## 一、（本题 30 分，每小题 6 分）计算题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int\frac{\sin^3x}{\cos x}\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\int\frac{\sin^3x}{\cos x}\,\mathrm{d}x&amp;=\int(-1)\cdot\frac{1-\cos^2x}{\cos x}\,\mathrm{d}(\cos x)\qquad\text{（2 分）}\\
&amp;=\int\left(\cos x-\frac1{\cos x}\right)\,\mathrm{d}(\cos x)\qquad\text{（4 分）}\\
&amp;=\frac12\cos^2x-\ln|\cos x|+C.\qquad\text{（6 分）}
\end{align*}</span></p>
<p><strong>手写解答（孙旭磊）：</strong> <span class="tex-math">\displaystyle\text{原式}=\int\frac{\sin x(1-\cos^2x)}{\cos x}\,\mathrm{d}x=\int\left(\tan x-\frac12\sin2x\right)\,\mathrm{d}x=-\ln|\cos x|+\frac14\cos2x+C</span>。 （与上式相差一个常数。）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^1\ln x\,\mathrm{d}x</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\int_0^1\ln x\,\mathrm{d}x&amp;=x\cdot\ln x\Big|_{0^+}^1-\int_0^1x\,\mathrm{d}(\ln x)\qquad\text{（2 分）}\\
&amp;=0-0-\int_0^1x\cdot\frac1x\,\mathrm{d}x\qquad\text{（4 分）}\\
&amp;=-\int_0^11\,\mathrm{d}x=-1.\qquad\text{（6 分）}
\end{align*}</span></p>
<p><strong>手写解答（孙旭磊）：</strong><span class="tex-math">\text{原式}=x(\ln x-1)\Big|_0^1=-1</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to0}\frac1{x^3}\int_0^{\tan x}\sin t^2\,\mathrm{d}t</span>；</p>
<p><strong>【解答】</strong> 由 L’Hospital 法则、变限积分求导公式得： <span class="tex-math tex-display">\begin{align*}
\text{题中极限}&amp;=\lim_{x\to0}\frac{\sin(\tan^2x)\cdot\sec^2x}{3x^2}\qquad\text{（2 分）}\\
&amp;=\frac13\lim_{x\to0}\left(\frac{\sin(\tan^2x)}{\tan^2x}\cdot\frac{\tan x}x\cdot\frac{\tan x}x\right)\qquad\text{（4 分）}\\
&amp;=\frac13.\qquad\text{（6 分）}
\end{align*}</span></p>
<p><strong>手写解答（孙旭磊）：</strong><span class="tex-math">\displaystyle\text{原式}=\lim_{x\to0}\frac{\int_0^xt^2\,\mathrm{d}t}{x^3}=\lim_{x\to0}\frac{x^2}{3x^2}=\frac13</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">y'-\dfrac2xy=2x^2</span> 的通解；</p>
<p><strong>【解答】</strong> 其通解为 <span class="tex-math tex-display">\begin{align*}
y&amp;=e^{\int\frac2x\,\mathrm{d}x}\cdot\left(\int e^{-\int\frac2x\,\mathrm{d}x}\cdot2x^2\,\mathrm{d}x+C\right)\qquad\text{（2 分）}\\
&amp;=x^2\cdot\left(\int\frac1{x^2}\cdot2x^2\,\mathrm{d}x+C\right)\qquad\text{（4 分）}\\
&amp;=x^2(C+2x).\qquad\text{（6 分）}
\end{align*}</span></p>
<p><strong>手写解答（孙旭磊）：</strong><span class="tex-math">y'-\dfrac2xy=0\Rightarrow\dfrac{\mathrm dy}y=\dfrac{2\,\mathrm{d}x}x\Rightarrow\ln y=2\ln x+C\Rightarrow y=Cx^2</span>。将 <span class="tex-math">y=ux^2</span> 代入，得 <span class="tex-math">u'x^2=2x^2\Rightarrow u=2x+C</span>，<span class="tex-math">\therefore y=2x^3+Cx^2</span>。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>求级数 <span class="tex-math">\displaystyle\sum_{n=1}^\infty nx^n</span> 的收敛点集及其和函数 <span class="tex-math">S(x)</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">L=\lim\limits_{n\to\infty}\sqrt[n]{|a_n|}=\lim\limits_{n\to\infty}\sqrt[n]n=1</span>，其收敛半径 <span class="tex-math">R=\dfrac1L=\dfrac11=1</span>。易见其收敛点集为区间 <span class="tex-math">(-1,1)</span>。 （2 分）</p>
<p>当 <span class="tex-math">|x|&lt;1</span> 时，和函数 <span class="tex-math tex-display">\begin{align*}
S(x)&amp;=\sum_{n=1}^\infty nx^n=x\cdot\sum_{n=1}^\infty nx^{n-1}=x\cdot\sum_{n=1}^\infty(x^n)'=x\cdot\left(\sum_{n=1}^\infty x^n\right)'=x\cdot\left(\sum_{n=0}^\infty x^n\right)'\qquad\text{（4 分）}\\
&amp;=x\left(\frac1{1-x}\right)'=\frac x{(1-x)^2}.\qquad\text{（6 分）}
\end{align*}</span> （其它解法，大致平行对应给分；上述分数段仅供参考。）</p>
<p><strong>手写解答（孙旭磊）：</strong><span class="tex-math">\displaystyle\sum_{n=0}^\infty x^n=\frac1{1-x}</span> <span class="tex-math">(-1&lt;x&lt;1)</span>，求导，得 <span class="tex-math">\displaystyle\sum_{n=1}^\infty nx^{n-1}=\frac1{(x-1)^2}</span>，即 <span class="tex-math">\displaystyle\sum_{n=1}^\infty nx^n=\frac x{(x-1)^2}</span>。<span class="tex-math">x=\pm1</span> 时不收敛。<span class="tex-math">\therefore</span> 收敛点集 <span class="tex-math">(-1,1)</span>，<span class="tex-math">S(x)=\dfrac x{(x-1)^2}</span>。</p>
</dd>
</dl>
</div>

## 二、（本题 10 分）

<div class="exam-body" v-pre>
<p>求在极坐标平面中 <span class="tex-math">r\le1+\cos\theta</span> <span class="tex-math">(0\le\theta\le\pi)</span> 所表示的平面图形绕极轴旋转一周所产生旋转体的侧面积 <span class="tex-math">S</span>。</p>
<p><strong>【解答】</strong> （以下各题为“解答及参考评分标准”，其它解法，大致平行对应给分。）</p>
<p><strong>解</strong>题中旋转体侧面经线为 <span class="tex-math">r=1+\cos\theta</span>，<span class="tex-math">0\le\theta\le\pi</span>。经线上的弧长微元为 <span class="tex-math tex-display">\,\mathrm{d}l=\sqrt{r^2+r'^2}\cdot\,\mathrm{d}\theta=\sqrt{(1+\cos\theta)^2+\sin^2\theta}\cdot\,\mathrm{d}\theta=\sqrt2\cdot\sqrt{1+\cos\theta}\cdot\,\mathrm{d}\theta.\tag*{（2 分）}</span> 故题中旋转体侧面积为 <span class="tex-math tex-display">\begin{align*}
S&amp;=2\pi\int_\alpha^\beta|y|\,\mathrm{d}l=2\pi\int_0^\pi(1+\cos\theta)\cdot\sin\theta\cdot\sqrt2\cdot\sqrt{1+\cos\theta}\cdot\,\mathrm{d}\theta\qquad\text{（4 分）}\\
&amp;=2\pi\sqrt2\int_0^\pi(1+\cos\theta)^{\frac32}\cdot(-1)\,\mathrm{d}(1+\cos\theta)\qquad\text{（6 分）}\\
&amp;\xlongequal{1+\cos\theta=t}2\pi\sqrt2\int_0^2t^{\frac32}\,\mathrm{d}t\qquad\text{（8 分）}\\
&amp;=\frac{32}5\pi.\qquad\text{（10 分）}
\end{align*}</span></p>
<p><strong>手写解答（孙旭磊）：</strong><span class="tex-math">r=1+\cos\theta</span>， <span class="tex-math tex-display">\begin{align*}
S&amp;=2\pi\int_0^\pi r\sin\theta\sqrt{r^2+r'^2}\,\mathrm{d}\theta=2\pi\int_0^\pi(1+\cos\theta)\sin\theta\sqrt{2+2\cos\theta}\,\mathrm{d}\theta\\
&amp;=2\pi\int_0^\pi2\cos^2\frac\theta2\cdot2\sin\frac\theta2\cos\frac\theta2\cdot2\cos\frac\theta2\,\mathrm{d}\theta
=32\pi\int_\pi^0\cos^4\frac\theta2\,\mathrm{d}\cos\frac\theta2=32\pi\cdot\frac15\cos^5\frac\theta2\Big|_\pi^0=\frac{32}5\pi.
\end{align*}</span></p>
</div>

## 三、（本题 10 分）

<div class="exam-body" v-pre>
<p>求微分方程 <span class="tex-math">y''+4y=9x\sin x</span> 的通解。</p>
<p><strong>【解答】</strong> <strong>解</strong>（题中方程的特征根为 <span class="tex-math">\pm2i</span>）题中方程是如后辅助方程（亦称合成方程）<span class="tex-math">y''+4y=9x\cdot e^{ix}</span> 的虚部。 （1 分）</p>
<p>变量代换 <span class="tex-math">y=z\cdot e^{ix}</span> 将辅助方程转化为方程 <span class="tex-math tex-display">z''+2iz'+3z=9x\quad\cdots\cdots(*).\tag*{（2 分）}</span> 用待定系数法算得方程 <span class="tex-math">(*)</span> 的一个特解 <span class="tex-math">\tilde z=ax+b=3x-2i</span>，因而辅助方程有特解 <span class="tex-math tex-display">\tilde y_0=\tilde z\cdot e^{ix}=(3x-2i)(\cos x+i\sin x).\tag*{（4 分）}</span> 分离出 <span class="tex-math">\tilde y_0</span> 的虚部，就得到题中方程的一个特解 <span class="tex-math">\tilde y=3x\sin x-2\cos x</span>。 （6 分）</p>
<p>对应齐次方程的一个基本解组为 <span class="tex-math">\{\cos2x,\sin2x\}</span>。 （8 分）</p>
<p>综合前述，题中二阶常系数线性方程的通解为 <span class="tex-math tex-display">y=C_1\cos2x+C_2\sin2x+3x\sin x-2\cos x.\tag*{（10 分）}</span></p>
<p><strong>手写解答（孙旭磊）：</strong>设 <span class="tex-math">z=y'-2iy</span>，则 <span class="tex-math">z'+2iz=9x\sin x</span>，<span class="tex-math">(e^{2ix}z)'=9x\sin x\cdot e^{2ix}</span>。（手稿此路未继续，改用下法。）</p>
<p>题中方程为 <span class="tex-math">y''+4y=9xe^{ix}</span> 的虚部。<span class="tex-math">y=z\cdot e^{ix}\Rightarrow z''+2iz'+3z=9x</span>。待定系数法得特解 <span class="tex-math">\tilde z=3x-2i\Rightarrow\tilde y_0=(3x-2i)e^{ix}</span>。分离出虚部，得 <span class="tex-math">\tilde y_0=3x\sin x-2\cos x</span>。对应齐次方程 <span class="tex-math">y''+4y=0</span> 的基本解组为 <span class="tex-math">\{\cos2x,\sin2x\}</span>。<span class="tex-math">\therefore</span> 通解 <span class="tex-math">y=C_1\cos2x+C_2\sin2x+3x\sin x-2\cos x</span>。</p>
</div>

## 四、（本题 10 分）

<div class="exam-body" v-pre>
<p>求积分 <span class="tex-math">I=\displaystyle\int_0^\pi\frac{x\sin x}{\sin x+|\cos x|}\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> （下述分数段仅供参考；其它解法，大致平行对应给分。）</p>
<p><strong>解</strong>利用变量代换 <span class="tex-math">x=\pi-t</span>，得到 <span class="tex-math tex-display">\begin{align*}
I&amp;=\int_0^\pi\frac{x\cdot\sin x}{\sin x+|\cos x|}\,\mathrm{d}x=\int_0^\pi\frac{(\pi-t)\cdot\sin(\pi-t)}{\sin(\pi-t)+|\cos(\pi-t)|}\,\mathrm{d}t\\
&amp;=\int_0^\pi\frac{(\pi-x)\sin x}{\sin x+|\cos x|}\,\mathrm{d}x,\tag*{（2 分）}
\end{align*}</span> 因而 <span class="tex-math tex-display">\begin{align*}
I&amp;=\frac12(I+I)=\frac12\int_0^\pi\frac{(x+(\pi-x))\cdot\sin x}{\sin x+|\cos x|}\,\mathrm{d}x=\frac\pi2\cdot\int_0^\pi\frac{\sin x}{\sin x+|\cos x|}\,\mathrm{d}x\qquad\text{（4 分）}\\
&amp;\xlongequal[\text{代换 }x=\pi-t]{\text{对右半段积分行}}\pi\cdot\int_0^{\pi/2}\frac{\sin x}{\sin x+\cos x}\,\mathrm{d}x\qquad\text{（6 分）}\\
&amp;\xlongequal{x=\frac\pi2-t}\pi\cdot\int_0^{\pi/2}\frac{\cos x}{\cos x+\sin x}\,\mathrm{d}x,\qquad\text{（8 分）}
\end{align*}</span> 故 <span class="tex-math tex-display">I=\frac\pi2\int_0^{\pi/2}\left(\frac{\sin x}{\sin x+\cos x}+\frac{\cos x}{\sin x+\cos x}\right)\,\mathrm{d}x=\frac14\pi^2.\tag*{（10 分）}</span></p>
<p><strong>手写解答（孙旭磊）：</strong> <span class="tex-math tex-display">\begin{align*}
I&amp;=\int_0^{\frac\pi2}\frac{x\sin x}{\sin x+\cos x}\,\mathrm{d}x+\int_{\frac\pi2}^\pi\frac{x\sin x}{\sin x-\cos x}\,\mathrm{d}x
=\int_0^{\frac\pi2}\frac{x\sin x}{\sin x+\cos x}\,\mathrm{d}x+\int_0^{\frac\pi2}\frac{(\pi-x)\sin x}{\sin x+\cos x}\,\mathrm{d}x\\
&amp;=\int_0^{\frac\pi2}\frac{\pi\sin x}{\sin x+\cos x}\,\mathrm{d}x.
\end{align*}</span> 又 <span class="tex-math tex-display">I=\int_0^{\frac\pi2}\frac{\pi\sin(\frac\pi2-x)}{\sin(\frac\pi2-x)+\cos(\frac\pi2-x)}\,\mathrm{d}x=\int_0^{\frac\pi2}\frac{\pi\cos x}{\sin x+\cos x}\,\mathrm{d}x,</span> <span class="tex-math">\therefore2I=\displaystyle\int_0^{\frac\pi2}\pi\,\mathrm{d}x=\frac{\pi^2}2\Rightarrow I=\frac{\pi^2}4</span>。</p>
</div>

## 五、（本题 10 分）

<div class="exam-body" v-pre>
<p>将 <span class="tex-math">f(x)=\dfrac1{x^2+3x+2}</span> 在点 <span class="tex-math">x_0=-4</span> 处展开成 Taylor 幂级数，并指出使展开式成立的 <span class="tex-math">x</span> 的变化范围。</p>
<p><strong>【解答】</strong> <strong>解</strong>我们有 <span class="tex-math">\dfrac1{1-t}=\displaystyle\sum_{n=0}^\infty t^n</span>，<span class="tex-math">-1&lt;t&lt;1</span>。 （2 分） <span class="tex-math tex-display">\begin{align*}
f(x)&amp;=\frac1{x+1}-\frac1{x+2}=\frac1{(x+4)-3}-\frac1{(x+4)-2}\\
&amp;=-\frac13\cdot\frac1{1-\frac{x+4}3}+\frac12\cdot\frac1{1-\frac{x+4}2}\qquad\text{（4 分）}\\
&amp;=-\frac13\sum_{n=0}^\infty\left(\frac{x+4}3\right)^n+\frac12\sum_{n=0}^\infty\left(\frac{x+4}2\right)^n,\qquad\text{（6 分）}
\end{align*}</span> 即得 <span class="tex-math">f(x)</span> 在点 <span class="tex-math">x_0=-4</span> 处的 Taylor 幂级数 <span class="tex-math tex-display">f(x)=\frac1{x^2+3x+2}=\sum_{n=0}^\infty\left(\frac1{2^{n+1}}-\frac1{3^{n+1}}\right)\cdot(x+4)^n.\tag*{（8 分）}</span> 使上述展式成立的 <span class="tex-math">x</span> 的变化范围是：开区间 <span class="tex-math">(-6,-2)</span> （10 分）</p>
<p>（来自 <span class="tex-math">\left|\frac{x+4}3\right|&lt;1</span> 且 <span class="tex-math">\left|\frac{x+4}2\right|&lt;1</span>）。</p>
<p><strong>手写解答（孙旭磊）：</strong> <span class="tex-math tex-display">\begin{align*}
f(x)&amp;=\frac1{x+1}-\frac1{x+2}=\frac1{(x+4)-3}-\frac1{(x+4)-2}=\frac13\cdot\frac1{\frac{x+4}3-1}-\frac12\cdot\frac1{\frac{x+4}2-1}\\
&amp;=-\frac13\sum_{n=0}^\infty\left(\frac{x+4}3\right)^n+\frac12\sum_{n=0}^\infty\left(\frac{x+4}2\right)^n
=\sum_{n=0}^\infty\left(\frac1{2^{n+1}}-\frac1{3^{n+1}}\right)(x+4)^n,\quad(-6,-2).
\end{align*}</span></p>
</div>

## 六、（本题 10 分）

<div class="exam-body" v-pre>
<p>函数项级数 <span class="tex-math">\displaystyle\sum_{n=1}^\infty\frac x{2^{nx}}</span> 在区间 <span class="tex-math">J=(0,+\infty)</span> 中是否逐点收敛？是否一致收敛？要提供相应证明。</p>
<p><strong>【解答】</strong> <strong>解</strong>) 当 <span class="tex-math">x&gt;0</span> 时，<span class="tex-math">0&lt;q=\dfrac1{2^x}&lt;1</span>，因而级数 <span class="tex-math tex-display">\sum_{n=1}^\infty\frac x{2^{nx}}=\frac x{2^x}\cdot\sum_{n=1}^\infty q^{n-1}</span> 收敛，即题中函数项级数在区间 <span class="tex-math">I=(0,+\infty)</span> 中逐点收敛，其和 <span class="tex-math">S(x)=\dfrac x{2^x-1}</span>。 （2 分）</p>
<p>2) 如果 <span class="tex-math">\sum_{n=1}^\infty x\cdot2^{-nx}</span> 在区间 <span class="tex-math">I=(0,+\infty)</span> 中一致收敛，我们将推得矛盾。 （4 分）</p>
<p>实际上，题中级数在 <span class="tex-math">x=0</span> 处显然是收敛的，若它在 <span class="tex-math">I</span> 中一致收敛，便推知它在区间 <span class="tex-math">[0,+\infty)</span> 中一致收敛， （6 分）</p>
<p>结合通项皆在 <span class="tex-math">[0,+\infty)</span> 中是连续的，进而推知和函数 <span class="tex-math">S(x)</span> 在区间 <span class="tex-math">[0,+\infty)</span> 中连续（显见 <span class="tex-math">S(0)=0</span>）， （8 分）</p>
<p>这便推得如右矛盾：<span class="tex-math">\dfrac1{\ln2}=\lim\limits_{x\to0^+}S(x)=S(0)=0</span>。</p>
<p>综上，<span class="tex-math">\sum_{n=1}^\infty x\cdot2^{-nx}</span> 在区间 <span class="tex-math">(0,+\infty)</span> 中不一致收敛。 （10 分）</p>
<p><strong>六、2) 的注释</strong>也可去证明余和 <span class="tex-math tex-display">r_n(x)=\sum_{k=n+1}^\infty u_k(x)=S(x)-S_n(x)=\frac1{2^{nx}}\cdot\frac x{2^x-1}</span> 在区间 <span class="tex-math">(0,+\infty)</span> 中不一致趋近于零，当 <span class="tex-math">n\to\infty</span> 时；利用 <span class="tex-math">\lim\limits_{x\to0^+}r_n(x)=\dfrac1{\ln2}</span>。</p>
<p><strong>手写解答（孙旭磊）：</strong>逐点收敛显然。不一致收敛：</p>
<p>法 I：（和函数在）<span class="tex-math">x=0</span> 处不连续。</p>
<p>法 II：<span class="tex-math">f(x)\triangleq\dfrac x{2^{nx}}</span>，<span class="tex-math">f'(x)=\dfrac{2^{nx}-x\cdot2^{nx}\cdot n\ln2}{(2^{nx})^2}</span>，令 <span class="tex-math">f'(x)=0\Rightarrow x=\dfrac1{n\ln2}</span>。<span class="tex-math">\therefore\lim\limits_{n\to\infty}\sup\limits_{x\in J}|u_n|=\lim\limits_{n\to\infty}u_n\left(\dfrac1{n\ln2}\right)=0</span>。（手稿自注：此法不可行——通项一致趋于零只是级数一致收敛的必要条件。）</p>
</div>

## 七、（本题 10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">a_n=\displaystyle\int_0^1\frac1{(1+t^3)^{2n}}\,\mathrm{d}t</span>。讨论级数 <span class="tex-math">\displaystyle\sum_{n=1}^\infty(-1)^na_n</span> 的收敛性；若收敛，是条件收敛还是绝对收敛？提供相应证明。</p>
<p><strong>【解答】</strong> <strong>解</strong>) 显见 <span class="tex-math">\{a_n\}_{n=1}^\infty</span> 是严格单调递减的正数列。 （2 分）</p>
<p>任给 <span class="tex-math">\varepsilon\in(0,1)</span>，由于 <span class="tex-math">\lim\limits_{n\to\infty}\left(1+\frac18\varepsilon^3\right)^{-2n}=0</span>，因而存在正整数 <span class="tex-math">N_\varepsilon</span> 满足：当 <span class="tex-math">n&gt;N_\varepsilon</span> 时，<span class="tex-math">\left(1+\frac18\varepsilon^3\right)^{-2n}&lt;\frac\varepsilon2</span>。故当 <span class="tex-math">n&gt;N_\varepsilon</span> 时有 <span class="tex-math tex-display">\begin{align*}
0&lt;a_n&amp;=\int_0^{\frac\varepsilon2}\frac{\,\mathrm{d}t}{(1+t^3)^{2n}}+\int_{\frac\varepsilon2}^1\frac{\,\mathrm{d}t}{(1+t^3)^{2n}}
&lt;\frac\varepsilon2+\left(1-\frac\varepsilon2\right)\left(1+\frac18\varepsilon^3\right)^{-2n}\\
&amp;&lt;\frac\varepsilon2+\left(1+\frac18\varepsilon^3\right)^{-2n}&lt;\frac\varepsilon2+\frac\varepsilon2=\varepsilon,
\end{align*}</span> 即得 <span class="tex-math">\lim\limits_{n\to\infty}a_n=0</span>，<span class="tex-math">\sum_{n=1}^\infty(-1)^na_n</span> 是一个 Leibniz 级数，因而它是收敛的。 （4 分）</p>
<p>2) <span class="tex-math tex-display">a_n=\int_0^1(1+t^3)^{-2n}\,\mathrm{d}t&gt;\int_0^1(1+t)^{-2n}\,\mathrm{d}t=\frac1{2n-1}\left(1-\frac1{2^{2n-1}}\right),\tag*{（6 分）}</span> <span class="tex-math">b_n\xlongequal{\text{记}}\dfrac1{2n-1}\left(1-\dfrac1{2^{2n-1}}\right)\sim\dfrac1{2n}</span> <span class="tex-math">(n\to\infty)</span>，故由正项级数比较判别法推知：<span class="tex-math">\sum_{n=1}^\infty b_n</span> 与 <span class="tex-math">\sum_{n=1}^\infty\frac1{2n}</span> 一同发散，进而得知 <span class="tex-math">\sum_{n=1}^\infty a_n</span> 发散。 （8 分）</p>
<p>结合 1) 中结论，推知 <span class="tex-math">\sum_{n=1}^\infty(-1)^na_n</span> 是条件收敛的。 （10 分）</p>
<p>（上述累进分数段仅供参考；其它解法，大致平行对应给分。）</p>
<p><strong>手写解答（孙旭磊，未完成）：</strong>单调 <span class="tex-math">\downarrow\to0\Rightarrow</span> 收敛。 <span class="tex-math tex-display">\sum_{k=1}^na_k=\sum_{k=1}^n\int_0^1\frac{\,\mathrm{d}t}{(1+t^3)^{2k}}=\int_0^1\sum_{k=1}^n\frac{\,\mathrm{d}t}{(1+t^3)^{2k}}\le\int_0^1\frac1{(1+t^3)^2}\cdot\frac1{1-\frac1{(1+t^3)^2}}\,\mathrm{d}t,</span> （手稿此后算得 <span class="tex-math">\int_0^1\frac{\,\mathrm{d}t}{t^3(t^3+1)}</span> 并划去，未给出结论。）</p>
</div>

## 八、（本题 10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x),g(x)</span> 在闭区间 <span class="tex-math">[a,b]</span> 上连续且非负，<span class="tex-math">f(x)</span> 不恒为零，<span class="tex-math">g(x)</span> 恒取正值。对自然数 <span class="tex-math">n</span>，记 <span class="tex-math">I_n=\displaystyle\int_a^b(f(x))^ng(x)\,\mathrm{d}x</span>。试证数列 <span class="tex-math">\left\{\dfrac{I_{n+1}}{I_n}\right\}</span> 是收敛的，且其极限为 <span class="tex-math">\max\limits_{a\le x\le b}f(x)</span>。</p>
<p><strong>【解答】</strong> <strong>证明</strong>令 <span class="tex-math">x_0</span> 是 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,b]</span> 上的一个最大值点，并用 <span class="tex-math">C,D</span> 分别表示 <span class="tex-math">g(x)</span> 在 <span class="tex-math">[a,b]</span> 上的最小值与最大值，则从条件知最大值 <span class="tex-math">M=f(x_0)&gt;0</span>，以及 <span class="tex-math">0&lt;C&lt;D</span>（原文如此，应为 <span class="tex-math">0&lt;C\le D</span>）。</p>
<p>1) 由 Stolz 定理推得：若 <span class="tex-math">x_n&gt;0</span> 且 <span class="tex-math">\lim\limits_{n\to\infty}x_n=l&gt;0</span>，则有 <span class="tex-math tex-display">\lim_{n\to\infty}\sqrt[n]{x_1\cdot x_2\cdots x_n}=\lim_{n\to\infty}\exp\left(\frac{\ln x_1+\ln x_2+\cdots+\ln x_n}n\right)=e^{\ln l}=l.\tag*{（2 分）}</span></p>
<p>2) 显见 <span class="tex-math">I_n&gt;0</span>。由 Schwarz 不等式推得 <span class="tex-math tex-display">\begin{align*}
I_n&amp;=\int_a^b(f(x))^n\cdot g(x)\,\mathrm{d}x\xlongequal{\text{简记}}\int_a^b(f^n\cdot g)=\int_a^b\left(f^{\frac{n-1}2}\sqrt g\cdot f^{\frac{n+1}2}\sqrt g\right)\\
&amp;\le\left(\int_a^bf^{n-1}g\right)^{\frac12}\cdot\left(\int_a^bf^{n+1}g\right)^{\frac12}=I_{n-1}^{\frac12}\cdot I_{n+1}^{\frac12},
\end{align*}</span> 即 <span class="tex-math">I_n^2\le I_{n-1}\cdot I_{n+1}</span>，或 <span class="tex-math">\dfrac{I_n}{I_{n-1}}\le\dfrac{I_{n+1}}{I_n}</span>，自然数 <span class="tex-math">n\ge2</span>。故数列 <span class="tex-math">\left\{\dfrac{I_{n+1}}{I_n}\right\}_{n=1}^\infty</span> 是单调递增的。又 <span class="tex-math tex-display">I_{n+1}\xlongequal{\text{简记}}\int_a^b(f^{n+1}g)=\int_a^b(f\cdot f^ng)\le\int_a^b(Mf^ng)=MI_n,\tag*{（4 分）}</span> 即 <span class="tex-math">\dfrac{I_{n+1}}{I_n}\le M</span>，因而数列 <span class="tex-math">\left\{\dfrac{I_{n+1}}{I_n}\right\}</span> 递增有上界，它是收敛的。利用 1)，我们有 <span class="tex-math tex-display">\lim_{n\to\infty}\sqrt[n]{I_n}=\lim_{n\to\infty}\sqrt[n]{I_1\cdot\frac{I_2}{I_1}\cdot\frac{I_3}{I_2}\cdots\frac{I_n}{I_{n-1}}}=\lim_{n\to\infty}\frac{I_{n+1}}{I_n}.\tag*{（6 分）}</span></p>
<p>3) 用 <span class="tex-math">M_n</span> 表示函数 <span class="tex-math">f(x)</span> 在交区间 <span class="tex-math">[a,b]\cap\left[x_0-\frac{b-a}n,x_0+\frac{b-a}n\right]\xlongequal{\text{记}}U_n</span> 上的最小值，<span class="tex-math">n\in\mathbb N^+</span>，则由 <span class="tex-math">f</span> 的连续性知 <span class="tex-math">\lim\limits_{n\to\infty}M_n=M</span>。注意到，区间 <span class="tex-math">U_n</span> 的长度总是大于或等于 <span class="tex-math">\frac{b-a}n</span>，利用定积分的保序性推得：<span class="tex-math">I_n=\int_a^b(f(x))^n\cdot g(x)\,\mathrm{d}x</span> 满足 <span class="tex-math tex-display">M_n\cdot\left(\frac{b-a}n\right)^{\frac1n}\cdot C^{\frac1n}\le\left(\int_{U_n}M_n^n\cdot C\cdot\,\mathrm{d}x\right)^{\frac1n}\le\sqrt[n]{I_n}\le\left(\int_a^bM^n\cdot D\cdot\,\mathrm{d}x\right)^{\frac1n}=M\cdot(b-a)^{\frac1n}\cdot D^{\frac1n},</span> 上式中令 <span class="tex-math">n\to\infty</span>，并利用夹逼原理得 <span class="tex-math">\lim\limits_{n\to\infty}\sqrt[n]{I_n}=M</span>。 （8 分）</p>
<p>综合上述 1)、2)、3) 得到——数列 <span class="tex-math">\left\{\dfrac{I_{n+1}}{I_n}\right\}</span> 递增有上界，它是收敛的，并且 <span class="tex-math tex-display">\lim_{n\to\infty}\frac{I_{n+1}}{I_n}=\lim_{n\to\infty}\sqrt[n]{I_n}=\max_{a\le x\le b}f(x).\tag*{（10 分）}</span> （上述累进分数段仅供参考；其它解法，大致平行对应给分。）</p>
</div>
