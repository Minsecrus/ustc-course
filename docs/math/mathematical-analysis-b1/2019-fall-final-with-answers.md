---
title: "2019 年秋季学期数学分析 B1 期末试卷及参考解答"
---

# 2019 年秋季学期数学分析 B1 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2019-fall-final) / [答案](/math/mathematical-analysis-b1/2019-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2019-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（135 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2019-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2019-fall-final/2019-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2019-fall-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2019-fall-final-2.pdf) · [🗂️ 原合集（第 29-30 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf)

</div>

## 一、（本题 30 分，每小题 6 分）计算题（给出必要的计算步骤）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int\frac1{1-x^4}\,\mathrm{d}x</span></p>
<p><strong>【解答】</strong> <strong>解</strong> <span class="tex-math tex-display">\begin{align*}
\int\frac1{1-x^4}\,\mathrm{d}x&amp;=\frac12\int\frac{(1+x^2)+(1-x^2)}{(1+x^2)(1-x^2)}\,\mathrm{d}x
=\frac12\left(\frac12\int\frac{(1+x)+(1-x)}{(1+x)(1-x)}\,\mathrm{d}x+\int\frac1{1+x^2}\,\mathrm{d}x\right)\\
&amp;=\frac12\left(\frac12\bigl(-\ln|1-x|+\ln|1+x|\bigr)+\arctan x\right)+C
=\frac14\ln\left|\frac{1+x}{1-x}\right|+\frac12\arctan x+C.
\end{align*}</span> <strong>说明</strong>不加绝对值扣 1 分，遗漏积分常数 <span class="tex-math">C</span> 扣 1 分。</p>
<p><strong>评分稿：</strong> <span class="tex-math tex-display">\begin{align*}
\int\frac1{1-x^4}\,\mathrm{d}x&amp;=-\frac12\int\left(\frac1{x^2-1}-\frac1{x^2+1}\right)\,\mathrm{d}x
=-\frac12\int\left[\frac12\left(\frac1{x-1}-\frac1{x+1}\right)-\frac1{x^2+1}\right]\,\mathrm{d}x\\
&amp;=-\frac14\ln\left|\frac{x-1}{x+1}\right|+\frac12\arctan x+C.
\end{align*}</span> 不加绝对值扣 1 分，不加 <span class="tex-math">C</span> 扣 1 分。</p>
<p><strong>手写解答（孙旭磊）：</strong> <span class="tex-math tex-display">\begin{align*}
\text{原式}&amp;=\frac12\int\left(-\frac1{x^2-1}+\frac1{x^2+1}\right)\,\mathrm{d}x
=-\frac14\int\left(\frac1{x-1}-\frac1{x+1}\right)+\frac12\int\frac1{x^2+1}\,\mathrm{d}x\\
&amp;=-\frac14\bigl[\ln(x-1)-\ln(x+1)\bigr]+\frac12\arctan x+C.
\end{align*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^4\frac1{1+\sqrt x}\,\mathrm{d}x</span></p>
<p><strong>【解答】</strong> <strong>解</strong>记 <span class="tex-math">\sqrt x\to t\Rightarrow x=t^2\Rightarrow\,\mathrm{d}x=2t\,\mathrm{d}t</span>。 <span class="tex-math tex-display">\int_0^4\frac1{1+\sqrt x}\,\mathrm{d}x=\int_0^2\frac{2t}{1+t}\,\mathrm{d}t=\int_0^2\left(2-\frac2{1+t}\right)\,\mathrm{d}t=4-2\ln|1+t|\Big|_0^2=4-2\ln3.</span></p>
<p><strong>评分稿：</strong><span class="tex-math">\displaystyle\int_0^4\frac1{1+\sqrt x}\,\mathrm{d}x=\int_0^2\frac{2u}{1+u}\,\mathrm{d}u=\int_0^2\left(2-\frac2{1+u}\right)\,\mathrm{d}u=4-2\ln3</span>。</p>
<p><strong>手写解答（孙旭磊）：</strong><span class="tex-math">t\triangleq\sqrt x</span>，<span class="tex-math">x=t^2</span>， <span class="tex-math">\displaystyle\text{原式}=\int_0^2\frac{2t}{1+t}\,\mathrm{d}t=\int_0^2\left(2-\frac2{1+t}\right)\,\mathrm{d}t=\bigl[2t-2\ln(1+t)\bigr]\Big|_0^2=4-2\ln3</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^{+\infty}e^{-x}\cos x\,\mathrm{d}x</span></p>
<p><strong>【解答】</strong> <strong>解</strong>先证明上述广义积分的收敛性。 <span class="tex-math tex-display">0\le\int_0^{+\infty}\bigl|e^{-x}\cos x\bigr|\,\mathrm{d}x\le\int_0^{+\infty}e^{-x}\,\mathrm{d}x=-e^{-x}\Big|_0^{+\infty}=1.</span> 故积分 <span class="tex-math">\int_0^{+\infty}e^{-x}\cos x\,\mathrm{d}x</span> 绝对收敛，从而收敛。下面计算 <span class="tex-math">\int_0^{+\infty}e^{-x}\cos x\,\mathrm{d}x</span>。 <span class="tex-math tex-display">\begin{align*}
I_1&amp;=\int_0^{+\infty}e^{-x}\cos x\,\mathrm{d}x=\int_0^{+\infty}e^{-x}\,\mathrm{d}(\sin x)=e^{-x}\sin x\Big|_0^{+\infty}+\int_0^{+\infty}\sin x\,e^{-x}\,\mathrm{d}x\\
&amp;=\int_0^{+\infty}e^{-x}\sin x\,\mathrm{d}x,\\
I_2&amp;=\int_0^{+\infty}e^{-x}\sin x\,\mathrm{d}x=-\int_0^{+\infty}e^{-x}\,\mathrm{d}(\cos x)\\
&amp;=-\left(e^{-x}\cos x\Big|_0^{+\infty}+\int_0^{+\infty}\cos x\,e^{-x}\,\mathrm{d}x\right)=1-\int_0^{+\infty}\cos x\,e^{-x}\,\mathrm{d}x
\end{align*}</span> <span class="tex-math tex-display">\Rightarrow\begin{cases}I_1=I_2,\\I_2=1-I_1\end{cases}\Rightarrow I_1=I_2=\frac12.</span></p>
<p><strong>评分稿：</strong> <span class="tex-math tex-display">\begin{align*}
I&amp;=\int_0^{+\infty}e^{-x}\cos x\,\mathrm{d}x=-e^{-x}\cos x\Big|_0^{+\infty}-\int_0^{+\infty}\sin x\,e^{-x}\,\mathrm{d}x\\
&amp;=1-\left(-e^{-x}\sin x\Big|_0^{+\infty}+\int_0^{+\infty}e^{-x}\cos x\,\mathrm{d}x\right)=1-I\Rightarrow I=\frac12.
\end{align*}</span></p>
<p><strong>手写解答（孙旭磊）：</strong> <span class="tex-math tex-display">\begin{align*}
I&amp;=-\int_0^{+\infty}\cos x\,\mathrm{d}e^{-x}=-\cos x\cdot e^{-x}\Big|_0^{+\infty}+\int_0^{+\infty}e^{-x}\,\mathrm{d}\cos x\\
&amp;=1+\int_0^{+\infty}\sin x\,\mathrm{d}e^{-x}=1+\sin x\cdot e^{-x}\Big|_0^{+\infty}-\int_0^{+\infty}e^{-x}\cos x\,\mathrm{d}x=1-I,
\end{align*}</span> <span class="tex-math">\therefore I=\dfrac12</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int|\ln x|\,\mathrm{d}x</span></p>
<p><strong>【解答】</strong> <strong>解</strong><span class="tex-math">1^\circ</span> 当 <span class="tex-math">0&lt;x\le1</span> 时，<span class="tex-math">\ln x\le0</span>，<span class="tex-math">|\ln x|=-\ln x</span>， <span class="tex-math tex-display">\int|\ln x|\,\mathrm{d}x=-\int\ln x\,\mathrm{d}x=-\left(x\ln x-\int\,\mathrm{d}x\right)=-x\ln x+x+C_1.</span> <span class="tex-math">2^\circ</span> 当 <span class="tex-math">x\ge1</span> 时，<span class="tex-math">\ln x\ge0</span>，<span class="tex-math">|\ln x|=\ln x</span>， <span class="tex-math tex-display">\int|\ln x|\,\mathrm{d}x=\int\ln x\,\mathrm{d}x=x\ln x-\int\,\mathrm{d}x=x\ln x-x+C_2.</span> 又 <span class="tex-math">x=1</span> 时，<span class="tex-math">-x\ln x+x+C_1=x\ln x-x+C_2\Rightarrow2+C_1=C_2</span>。从而 <span class="tex-math tex-display">\int|\ln x|\,\mathrm{d}x=\begin{cases}-x\ln x+x+C,&amp;0&lt;x\le1,\\x\ln x-x+C+2,&amp;x&gt;1.\end{cases}</span> <strong>说明</strong>注意函数在 <span class="tex-math">x=1</span> 处的连续性将得出两个积分常数的约束关系（2 分）。</p>
<p><strong>评分稿：</strong><span class="tex-math">x\ge1</span>，<span class="tex-math">\int|\ln x|\,\mathrm{d}x=x\ln x-x+C_1</span>；<span class="tex-math">x&lt;1</span>，<span class="tex-math">\int|\ln x|\,\mathrm{d}x=-x\ln x+x+C_2</span>。原函数在 <span class="tex-math">x=1</span> 连续：<span class="tex-math">-1+C_1=1+C_2\Rightarrow C_2=C_1-2</span>（2 分）。</p>
<p><strong>手写解答（孙旭磊）：</strong>当 <span class="tex-math">x\ge1</span> 时，<span class="tex-math">\text{原式}=\int\ln x\,\mathrm{d}x=x(\ln x-1)+C_1</span>；当 <span class="tex-math">x&lt;1</span> 时，<span class="tex-math">\text{原式}=-\int\ln x\,\mathrm{d}x=-x(\ln x-1)+C_2=-x(\ln x-1)+C_1-2</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>已知 <span class="tex-math">f(x)=e^{x^p}</span>，<span class="tex-math">p</span> 是常数，<span class="tex-math">p&gt;0</span>，求 <span class="tex-math">\displaystyle\lim_{n\to\infty}\bigl[f(1)f(2)\cdots f(n)\bigr]^{\frac1{n^{p+1}}}</span>。</p>
<p><strong>【解答】</strong> <strong>解</strong>由题意得： <span class="tex-math tex-display">\left(\prod_{i=1}^nf(i)\right)^{\frac1{n^{p+1}}}=e^{\sum_{i=1}^n\frac{i^p}{n^{p+1}}}.</span> 下面考虑极限 <span class="tex-math">\displaystyle\lim_{n\to\infty}\sum_{i=1}^n\frac{i^p}{n^{p+1}}</span>。 <span class="tex-math tex-display">\sum_{i=1}^n\frac{i^p}{n^{p+1}}=\sum_{i=1}^n\left(\frac in\right)^p\cdot\frac1n\to\int_0^1x^p\,\mathrm{d}x=\frac1{p+1}x^{p+1}\Big|_0^1=\frac1{p+1}\quad(n\to\infty).</span> 其中，上式已运用积分 <span class="tex-math">\int_0^1f(x)\,\mathrm{d}x</span> 的 Riemann 和的定义。故原极限 <span class="tex-math tex-display">\lim_{n\to\infty}\bigl[f(1)f(2)\cdots f(n)\bigr]^{\frac1{n^{p+1}}}=e^{\frac1{p+1}}.</span></p>
<p><strong>评分稿：</strong> <span class="tex-math">\displaystyle\lim_{n\to\infty}\bigl[f(1)f(2)\cdots f(n)\bigr]^{\frac1{n^{p+1}}}=\lim_{n\to\infty}e^{\frac{1^p+\cdots+n^p}{n^{p+1}}}=\lim_{n\to\infty}e^{\int_0^1x^p\,\mathrm{d}x}=e^{\frac1{p+1}}</span>。 用二项式定理的要注意到 <span class="tex-math">p</span> 不一定是整数。</p>
<p><strong>手写解答（孙旭磊）：</strong> <span class="tex-math tex-display">\begin{align*}
\text{原式}&amp;=\lim_{n\to\infty}e^{(1^p+2^p+\cdots+n^p)\cdot\frac1{n^{p+1}}}=\exp\left(\lim_{n\to\infty}\frac1n\sum_{i=1}^n\left(\frac in\right)^p\right)\\
&amp;=\exp\left(\int_0^1x^p\,\mathrm{d}x\right)=\exp\left(\frac{x^{p+1}}{p+1}\Big|_0^1\right)=e^{\frac1{p+1}}.
\end{align*}</span></p>
</dd>
</dl>
</div>

## 二、（本题 10 分）

<div class="exam-body" v-pre>
<p>已知曲线 <span class="tex-math">y=y(x)</span> 经过原点，且在原点的切线平行直线 <span class="tex-math">2x-y-5=0</span>，而 <span class="tex-math">y(x)</span> 满足微分方程 <span class="tex-math">y''-6y'+9y=e^{3x}</span>，求曲线 <span class="tex-math">y=y(x)</span>。</p>
<p><strong>【解答】</strong> <strong>解</strong>由题意得：<span class="tex-math">y(0)=0</span>，<span class="tex-math">y'(0)=2</span>。</p>
<p>考虑二阶常系数齐次线性方程 <span class="tex-math">y''-6y'+9y=0</span>。 <span class="tex-math tex-display">\lambda^2-6\lambda+9=0\Rightarrow\lambda_1=\lambda_2=3\Rightarrow y_1=e^{3x},\ y_2=xe^{3x}\Rightarrow y_{\mathrm h}=C_1e^{3x}+C_2xe^{3x}\quad(C_1,C_2\in\mathbb R).</span> <span class="tex-math tex-display">y_1'=3e^{3x},\ y_2'=(3x+1)e^{3x}\Rightarrow W(x)=(3x+1)e^{6x}-3xe^{6x}=e^{6x}</span> <span class="tex-math tex-display">\Rightarrow\begin{cases}C_1(x)=-\displaystyle\int\frac{xe^{3x}\cdot e^{3x}}{e^{6x}}\,\mathrm{d}x=-\frac12x^2+C,\\[2mm]
C_2(x)=\displaystyle\int\frac{e^{3x}\cdot e^{3x}}{e^{6x}}\,\mathrm{d}x=x+C\end{cases}\Rightarrow y_{\mathrm p}=C_1(x)y_1+C_2(x)y_2</span> <span class="tex-math tex-display">\Rightarrow y=y_{\mathrm h}+y_{\mathrm p}=\left(-\frac12x^2+C_1\right)e^{3x}+(x+C_2)xe^{3x}=\left(\frac12x^2+C_2x+C_1\right)e^{3x}.</span> <span class="tex-math tex-display">\begin{cases}y(0)=0\\y'(0)=2\end{cases}\Rightarrow\begin{cases}C_1=0\\C_2=2\end{cases}\Rightarrow y=\left(\frac12x^2+2x\right)e^{3x}.</span></p>
<p><strong>评分稿：</strong><span class="tex-math">\lambda^2-6\lambda+9=0\Rightarrow\lambda_1=\lambda_2=3</span>。通解 <span class="tex-math">y=(C_1+C_2x)e^{3x}</span>——3 分；特解 <span class="tex-math">y=\frac12x^2e^{3x}</span>——3 分；初值 <span class="tex-math">y(0)=0</span>，<span class="tex-math">y'(0)=2</span>——3 分；<span class="tex-math">y=\left(2x+\frac12x^2\right)e^{3x}</span>——1 分。</p>
<p><strong>手写解答（孙旭磊）：</strong><span class="tex-math">y'(0)=2</span>，<span class="tex-math">y(0)=0</span>。设 <span class="tex-math">z=y'-3y</span>，则 <span class="tex-math">z(0)=2</span>， <span class="tex-math tex-display">z'-3z=e^{3x}\quad(*).</span> <span class="tex-math">z'-3z=0\Rightarrow z=Ce^{3x}</span>。将 <span class="tex-math">z=ue^{3x}</span> 代入 <span class="tex-math">(*)</span> 得 <span class="tex-math">u'e^{3x}=e^{3x}\Rightarrow u=x+C</span>，<span class="tex-math">\therefore z=(x+C)e^{3x}</span>，<span class="tex-math">z(0)=C=2</span>。<span class="tex-math">\therefore y'-3y=(x+2)e^{3x}</span>， <span class="tex-math tex-display">y=e^{3x}\left(\int(x+2)\,\mathrm{d}x+C\right)=e^{3x}\left(\frac12x^2+2x+C\right),\qquad\therefore y=x\left(\frac12x+2\right)e^{3x}.</span></p>
</div>

## 三、（本题 10 分）

<div class="exam-body" v-pre>
<p>求由方程 <span class="tex-math">|\ln x|+|\ln y|=1</span> 所表示的平面曲线所围成的平面图形的面积。</p>
<p><strong>【解答】</strong> <strong>解</strong>此图形由下列四条曲线围成： <span class="tex-math tex-display">\begin{cases}xy=e,&amp;x\ge1,\ y\ge1,\\[1mm]y=\dfrac xe,&amp;x\ge1,\ 0&lt;y&lt;1,\\[1mm]y=ex,&amp;0&lt;x&lt;1,\ y\ge1,\\[1mm]xy=\dfrac1e,&amp;0&lt;x&lt;1,\ 0&lt;y&lt;1.\end{cases}</span> 所围的图形如图所示。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/mathematical-analysis-b1/2019-fall-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>所以，面积为 <span class="tex-math tex-display">\int_{\frac1e}^1\left(ex-\frac1{ex}\right)\,\mathrm{d}x+\int_1^e\left(\frac ex-\frac xe\right)\,\mathrm{d}x=e-\frac1e.</span></p>
<p><strong>评分稿：</strong><span class="tex-math">\frac1e\le x,y\le e</span>（附区域草图：由 <span class="tex-math">y=ex</span>、<span class="tex-math">xy=e</span>、<span class="tex-math">y=\frac1ex</span>、<span class="tex-math">xy=\frac1e</span> 围成）。正确标区域得 6 分，积分正确得 4 分（<span class="tex-math">e-\frac1e</span>）。</p>
<p><strong>手写解答（孙旭磊）：</strong><span class="tex-math">x,y&gt;0</span>。</p>
<p>当 <span class="tex-math">x,y&gt;1</span> 时，<span class="tex-math">\ln x+\ln y=1\Rightarrow xy=e</span>，<span class="tex-math">S_1=\displaystyle\int_1^e\left(\frac ex-1\right)\,\mathrm{d}x=(e\ln x-x)\Big|_1^e=1</span>；</p>
<p>当 <span class="tex-math">x&gt;1</span>，<span class="tex-math">y&lt;1</span> 时，<span class="tex-math">\ln x-\ln y=1\Rightarrow y=\dfrac xe</span>，<span class="tex-math">S_2=\dfrac12\left(1-\dfrac1e\right)(e-1)=\dfrac{(e-1)^2}{2e}</span>；</p>
<p>当 <span class="tex-math">x&lt;1</span>，<span class="tex-math">y&gt;1</span> 时，<span class="tex-math">S_3=S_2</span>；</p>
<p>当 <span class="tex-math">x,y&lt;1</span> 时，<span class="tex-math">-\ln x-\ln y=1\Rightarrow xy=\dfrac1e</span>，<span class="tex-math">S_4=\displaystyle\int_{\frac1e}^1\left(1-\frac1{ex}\right)\,\mathrm{d}x=\left(x-\frac1e\ln x\right)\Big|_{\frac1e}^1=1-\frac2e</span>。</p>
<p><span class="tex-math">\therefore S=1+\dfrac{(e-1)^2}e+1-\dfrac2e=e-\dfrac1e</span>。</p>
</div>

## 四、（本题 10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\alpha,\beta</span> 为实数。函数 <span class="tex-math">f(x)=\begin{cases}x^\alpha\sin\dfrac1{x^\beta},&amp;x\in(0,1],\\0,&amp;x=0.\end{cases}</span></p>
<p>问当且仅当 <span class="tex-math">\alpha,\beta</span> 取何值时，<span class="tex-math">f(x)</span> 在区间 <span class="tex-math">[0,1]</span> 上可积（需说明理由）？</p>
<p>（注：此处的可积是指有通常意义的积分，不包含反常积分。）</p>
<p><strong>【解答】</strong> <strong>解</strong>(1) 当 <span class="tex-math">\alpha&gt;0</span> 时， <span class="tex-math tex-display">\left|x^\alpha\sin\frac1{x^\beta}\right|\le|x^\alpha|\to0\ (x\to0)\Rightarrow\lim_{x\to0}f(x)=0=f(0)\Rightarrow f\in C[0,1]\Rightarrow f\in R[0,1].</span> (2) 当 <span class="tex-math">\alpha=0</span> 时，<span class="tex-math">\left|\sin\dfrac1{x^\beta}\right|\le1\Rightarrow f(x)</span> 有界，且至多只有 <span class="tex-math">x=0</span> 一个间断点，故 <span class="tex-math">f\in R[0,1]</span>。</p>
<p>(3) 当 <span class="tex-math">\alpha&lt;0</span> 时，</p>
<p><span class="tex-math">1^\circ</span> <span class="tex-math">\beta\ge0</span>，<span class="tex-math">f(x)</span> 在 <span class="tex-math">x=0</span> 附近无界，<span class="tex-math">f(x)</span> 不可积；</p>
<p><span class="tex-math">2^\circ</span> <span class="tex-math">\beta&lt;0</span>，<span class="tex-math">x^\alpha\sin\dfrac1{x^\beta}\sim x^{\alpha-\beta}</span> <span class="tex-math">(x\to0)</span>，则当且仅当 <span class="tex-math">\alpha-\beta\ge0</span> 时，<span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 上有界，且至多只有 <span class="tex-math">x=0</span> 一个间断点，故 <span class="tex-math">f\in R[0,1]</span>。</p>
<p>综上，当且仅当 <span class="tex-math">\alpha\ge0</span> 或 <span class="tex-math">\beta\le\alpha&lt;0</span> 时，<span class="tex-math">f(x)</span> 在区间 <span class="tex-math">[0,1]</span> 上可积。</p>
<p><strong>说明</strong>本题也可以将 <span class="tex-math">\beta</span> 的符号作为依据进行分类讨论，得出 <span class="tex-math">\beta\ge0,\ \alpha\ge0</span> 或 <span class="tex-math">\beta&lt;0,\ \alpha\ge\beta</span> 的条件。</p>
<p><strong>评分稿（法一）：</strong><span class="tex-math">1^\circ</span> <span class="tex-math">\alpha&gt;0</span>，<span class="tex-math">\displaystyle\lim_{x\to0}f(x)=0\Rightarrow f(x)</span> 连续 <span class="tex-math">\Rightarrow</span> 可积（3 分）。 <span class="tex-math">2^\circ</span> <span class="tex-math">\alpha=0</span>，<span class="tex-math">f(x)\le1</span> 且只有 <span class="tex-math">0</span> 一个间断点 <span class="tex-math">\Rightarrow</span> 可积（2 分）。 <span class="tex-math">3^\circ</span> <span class="tex-math">\alpha&lt;0</span>：<span class="tex-math">1^\circ</span> <span class="tex-math">\beta&gt;0</span>，<span class="tex-math">f(x)</span> 在 <span class="tex-math">0</span> 附近无界，不可积；<span class="tex-math">2^\circ</span> <span class="tex-math">\beta&lt;0</span>，<span class="tex-math">x^\alpha\sin\frac1{x^\beta}\sim x^{\alpha-\beta}</span> <span class="tex-math">(x\to0)</span>，若 <span class="tex-math">\alpha&lt;\beta</span>，<span class="tex-math">f(x)</span> 无界，不可积；若 <span class="tex-math">\alpha\ge\beta</span>，<span class="tex-math">f(x)</span> 有界且最多一个间断点 <span class="tex-math">\Rightarrow</span> 可积（5 分；<span class="tex-math">\alpha=\beta</span> 漏掉扣 1 分）。 综上 <span class="tex-math">\alpha\ge0</span> 或 <span class="tex-math">\beta\le\alpha&lt;0</span>。</p>
<p><strong>评分稿（法二）：</strong><span class="tex-math">1^\circ</span> <span class="tex-math">\beta\ge0</span>：1. <span class="tex-math">\alpha&gt;0</span>，<span class="tex-math">f(x)</span> 连续 <span class="tex-math">\Rightarrow</span> 可积（3 分）；2. <span class="tex-math">\alpha=0</span>，<span class="tex-math">f(x)</span> 有界，最多一个间断 <span class="tex-math">\Rightarrow</span> 可积（2 分）；3. <span class="tex-math">\alpha&lt;0</span>，<span class="tex-math">f(x)</span> 无界 <span class="tex-math">\Rightarrow</span> 不可积。 <span class="tex-math">2^\circ</span> <span class="tex-math">\beta&lt;0</span>：<span class="tex-math">x^\alpha\sin\frac1{x^\beta}\sim x^{\alpha-\beta}</span> <span class="tex-math">(x\to0)</span>。1. <span class="tex-math">\alpha\ge\beta</span>，<span class="tex-math">f(x)</span> 有界，最多一个间断 <span class="tex-math">\Rightarrow</span> 可积（5 分；<span class="tex-math">\alpha=\beta</span> 不写扣 1 分）；2. <span class="tex-math">\alpha&lt;\beta</span>，<span class="tex-math">f(x)</span> 无界 <span class="tex-math">\Rightarrow</span> 不可积。 综上 <span class="tex-math">\beta\ge0,\ \alpha\ge0</span> 或 <span class="tex-math">\beta&lt;0,\ \alpha\ge\beta</span>。</p>
<p><strong>手写解答（孙旭磊）：</strong><span class="tex-math">\alpha&gt;0</span> 或（<span class="tex-math">\beta&lt;0</span> 且 <span class="tex-math">\alpha&gt;\beta</span>）时：<span class="tex-math">f(0^+)=0</span>，连续 <span class="tex-math">\Rightarrow</span> 可积； <span class="tex-math">\alpha=0</span> 时（或 <span class="tex-math">\beta&lt;0</span> 且 <span class="tex-math">\alpha=\beta</span>）：有界 <span class="tex-math">+</span> 至多有限个间断点 <span class="tex-math">\Rightarrow</span> 可积； 否则：无界 <span class="tex-math">\Rightarrow</span> 不可积。</p>
</div>

## 五、（本题 12 分，每小题 6 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设实数 <span class="tex-math">\alpha&gt;0</span>，讨论正项级数 <span class="tex-math">\displaystyle\sum_{n=1}^\infty\frac1{n^2}\left(\sum_{k=1}^n\frac1{k^\alpha}\right)</span> 的敛散性。</p>
<p><strong>【解答】</strong> <strong>解 (1)</strong><span class="tex-math">1^\circ</span> 当 <span class="tex-math">0&lt;\alpha&lt;1</span> 时， <span class="tex-math tex-display">\sum_{k=1}^n\frac1{k^\alpha}=\sum_{k=1}^n\int_{k-1}^k\frac1{k^\alpha}\,\mathrm{d}x&lt;\sum_{k=1}^n\int_{k-1}^k\frac1{x^\alpha}\,\mathrm{d}x=\int_0^n\frac1{x^\alpha}\,\mathrm{d}x=\frac1{1-\alpha}x^{1-\alpha}\Big|_0^n=\frac1{1-\alpha}n^{1-\alpha}</span> <span class="tex-math tex-display">\Rightarrow\frac1{n^2}\left(\sum_{k=1}^n\frac1{k^\alpha}\right)&lt;\frac1{n^2}\cdot\frac1{1-\alpha}n^{1-\alpha}=\frac1{1-\alpha}\cdot\frac1{n^{1+\alpha}}.</span> 由于级数 <span class="tex-math">\sum_{n=1}^\infty\frac1{n^{1+\alpha}}</span> <span class="tex-math">(\alpha&gt;0)</span> 收敛，由上式及比较判别法知，正项级数 <span class="tex-math">\sum_{n=1}^\infty\frac1{n^2}\left(\sum_{k=1}^n\frac1{k^\alpha}\right)</span> <span class="tex-math">(0&lt;\alpha&lt;1)</span> 收敛。</p>
<p><span class="tex-math">2^\circ</span> 当 <span class="tex-math">\alpha\ge1</span> 时， <span class="tex-math tex-display">\frac1{n^2}\left(\sum_{k=1}^n\frac1{k^\alpha}\right)\le\frac1{n^2}\left(\sum_{k=1}^n\frac1{k^{\frac12}}\right).</span> 由 (1) 的结论及比较判别法知，正项级数 <span class="tex-math">\sum_{n=1}^\infty\frac1{n^2}\left(\sum_{k=1}^n\frac1{k^\alpha}\right)</span> <span class="tex-math">(\alpha\ge1)</span> 收敛。</p>
<p>综上，正项级数 <span class="tex-math">\sum_{n=1}^\infty\frac1{n^2}\left(\sum_{k=1}^n\frac1{k^\alpha}\right)</span> <span class="tex-math">(\alpha&gt;0)</span> 收敛。</p>
<p><strong>解 (2)</strong>一、先证：对 <span class="tex-math">\forall m\in\mathbb N^*</span>，<span class="tex-math">\sum_{n=1}^\infty\frac1{n^2}\left(\sum_{k=1}^n\frac1{k^{\frac1m}}\right)</span> 收敛。</p>
<p>由 Hölder 不等式， <span class="tex-math tex-display">\begin{gather*}
\left(\sum_{k=1}^n\frac1{k^{\frac1m}}\right)^m\le\sum_{k=1}^n\frac1k\cdot(\underbrace{1+1+\cdots+1}_n)^{m-1}=\sum_{k=1}^n\frac1k\cdot n^{m-1}\\
\Rightarrow\sum_{k=1}^n\frac1{k^{\frac1m}}\le\sqrt[m]{\sum_{k=1}^n\frac1k\cdot n^{m-1}}=\left(\sum_{k=1}^n\frac1k\right)^{\frac1m}\cdot n^{\frac{m-1}m}\cdots(*)
\end{gather*}</span> 又 <span class="tex-math tex-display">\sum_{k=1}^n\frac1k=\sum_{k=1}^n\frac1{\frac kn}\cdot\frac1n\sim\int_{\frac1n}^{\frac{n+1}n}\frac1x\,\mathrm{d}x=\ln x\Big|_{\frac1n}^{\frac{n+1}n}=\ln(n+1)\quad(n\to\infty).</span> 从而 <span class="tex-math">\exists M&gt;0</span>，使得 <span class="tex-math">\sum_{k=1}^n\frac1k\le\ln(n+1)+M</span> <span class="tex-math">(n=1,2,\cdots)</span>，代入 <span class="tex-math">(*)</span> 得： <span class="tex-math tex-display">\sum_{k=1}^n\frac1{k^{\frac1m}}\le\bigl(\ln(n+1)+M\bigr)^{\frac1m}\cdot n^{\frac{m-1}m}\Rightarrow\frac1{n^2}\left(\sum_{k=1}^n\frac1{k^{\frac1m}}\right)\le\frac{\bigl(\ln(n+1)+M\bigr)^{\frac1m}}{n^{\frac{m+1}m}}.</span> 由于级数 <span class="tex-math">\sum_{n=1}^\infty\frac{(\ln(n+1)+M)^{\frac1m}}{n^{\frac{m+1}m}}</span> 收敛，从而由比较判别法知，正项级数 <span class="tex-math">\sum_{n=1}^\infty\frac1{n^2}\left(\sum_{k=1}^n\frac1{k^{\frac1m}}\right)</span> 收敛。</p>
<p>二、对 <span class="tex-math">\forall\alpha&gt;0</span>，<span class="tex-math">\exists m\in\mathbb N^*</span>，使得 <span class="tex-math">\alpha\ge\frac1m&gt;0</span>，从而 <span class="tex-math tex-display">\frac1{n^2}\left(\sum_{k=1}^n\frac1{k^\alpha}\right)\le\frac1{n^2}\left(\sum_{k=1}^n\frac1{k^{\frac1m}}\right).</span> 由上式及比较判别法知，正项级数 <span class="tex-math">\sum_{n=1}^\infty\frac1{n^2}\left(\sum_{k=1}^n\frac1{k^\alpha}\right)</span> <span class="tex-math">(\alpha&gt;0)</span> 收敛。</p>
<p><strong>评分稿：</strong> <span class="tex-math tex-display">\sum_{k=1}^n\frac1{k^\alpha}&lt;\int_1^{n+1}\frac1{x^\alpha}\,\mathrm{d}x=\begin{cases}\dfrac1{1-\alpha}\bigl[(n+1)^{1-\alpha}-1\bigr],&amp;\alpha\ne1,\\[2mm]\ln(n+1),&amp;\alpha=1.\end{cases}</span> （原文如此：此处不等号方向有误，应为 <span class="tex-math">\sum_{k=1}^n\frac1{k^\alpha}&lt;1+\int_1^n\frac{\,\mathrm{d}x}{x^\alpha}</span>，不影响收敛的结论。）</p>
<p><span class="tex-math">1^\circ</span> <span class="tex-math">\alpha\ne1</span> 时，<span class="tex-math">\displaystyle\forall N,\ \sum_{n=1}^N\frac1{n^2}\left(\sum_{k=1}^n\frac1{k^\alpha}\right)&lt;\sum_{n=1}^\infty\frac1{1-\alpha}\left(\frac1{n^{1+\alpha}}-\frac1{n^2}\right)=\frac1{1-\alpha}\left(\sum_{n=1}^\infty\frac1{n^{1+\alpha}}-\sum_{n=1}^\infty\frac1{n^2}\right)&lt;+\infty\Rightarrow</span> 收敛。</p>
<p><span class="tex-math">2^\circ</span> <span class="tex-math">\alpha=1</span> 时，<span class="tex-math">\displaystyle\frac1{n^2}\sum_{k=1}^n\frac1k&lt;\frac1{n^2}\sum_{k=1}^n\frac1{k^{\frac12}}\Rightarrow\forall N,\ \sum_{n=1}^N\frac1{n^2}\sum_{k=1}^n\frac1k&lt;\sum_{n=1}^\infty\frac1{n^2}\sum_{k=1}^n\frac1{k^{\frac12}}&lt;+\infty\Rightarrow</span> 收敛。</p>
<p>综上 <span class="tex-math">\alpha&gt;0</span> 时收敛。</p>
<p>方法非常多，不一一例举。证出 <span class="tex-math">\alpha&gt;1</span> 时收敛——（2 分），<span class="tex-math">\alpha=1</span> 时收敛——（3 分），<span class="tex-math">\alpha&lt;1</span> 时收敛——（4 分）；本问共 6 分。因为由上面 <span class="tex-math">2^\circ</span> 可知，由 <span class="tex-math">\alpha&lt;1</span> 推出 <span class="tex-math">\alpha=1</span>，由 <span class="tex-math">\alpha=1</span> 推出 <span class="tex-math">\alpha&gt;1</span> 非常容易。全部证出得 6 分。</p>
<p><strong>手写解答（孙旭磊）：</strong> <span class="tex-math tex-display">\frac1{(k-1)^{\alpha-1}}-\frac1{k^{\alpha-1}}=\frac{\alpha-1}{(k-\theta)^\alpha}&gt;\frac{\alpha-1}{k^\alpha}\quad\text{（见第 35 套 T5）},</span> <span class="tex-math tex-display">\therefore\sum_{k=1}^n\frac1{k^\alpha}&lt;\left(1+1-\frac1{n^{\alpha-1}}\right)\cdot\frac1{\alpha-1}=\frac1{\alpha-1}\left(2-\frac1{n^{\alpha-1}}\right)\quad(n\ge2),</span> <span class="tex-math tex-display">\sum_{n=1}^\infty\frac1{n^2}\cdot\frac1{\alpha-1}\left(2-\frac1{n^{\alpha-1}}\right)=\sum_{n=1}^\infty\frac1{\alpha-1}\left(\frac2{n^2}-\frac1{n^{\alpha+1}}\right)\text{ 收敛},\quad\therefore\text{收敛}.</span> （手稿此处只处理了 <span class="tex-math">\alpha&gt;1</span> 的情形。）</p>
<p><strong>补充解法（整理者）：</strong>有限和换序得到 <span class="tex-math tex-display">\sum_{n=1}^N\frac1{n^2}\sum_{k=1}^n\frac1{k^\alpha}=\sum_{k=1}^N\frac1{k^\alpha}\sum_{n=k}^N\frac1{n^2}\le2\sum_{k=1}^N\frac1{k^{1+\alpha}},</span> 其中 <span class="tex-math">\sum_{n=k}^\infty n^{-2}\le k^{-2}+\int_k^\infty t^{-2}\,\mathrm{d}t\le2/k</span>。因 <span class="tex-math">\alpha&gt;0</span>，右端有统一上界，且原级数部分和递增，故对全部题设允许的 <span class="tex-math">\alpha</span> 均收敛。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设实数 <span class="tex-math">A&gt;0</span>，讨论函数项级数 <span class="tex-math">\displaystyle\sum_{n=1}^\infty\left(\frac xn-\sin\frac xn\right)</span> 在闭区间 <span class="tex-math">[-A,A]</span> 上的一致收敛性。</p>
<p><strong>【解答】</strong> <strong>解 (1)</strong>由于函数 <span class="tex-math">f_n(x)=\frac xn-\sin\frac xn</span> 是奇函数，故只需讨论函数项级数 <span class="tex-math">\sum_{n=1}^\infty\left(\frac xn-\sin\frac xn\right)</span> 在 <span class="tex-math">[0,A]</span> 上的一致收敛性。</p>
<p>对于某个取定的 <span class="tex-math">A&gt;0</span>，取 <span class="tex-math">N=[A]+1\in\mathbb N^*</span>，则原函数项级数的一致收敛性与 <span class="tex-math">\sum_{n=N}^\infty\left(\frac xn-\sin\frac xn\right)</span> 相同。</p>
<p>由于 <span class="tex-math">n\ge N&gt;A\Rightarrow\frac xn&lt;1\Rightarrow0\le\frac xn-\sin\frac xn&lt;\frac1{3!}\cdot\left(\frac xn\right)^3\le\frac16\cdot\left(\frac An\right)^3</span>，由级数 <span class="tex-math">\sum_{n=N}^\infty\frac1{n^3}</span> 收敛及 Weierstrass 判别法知，函数项级数 <span class="tex-math">\sum_{n=N}^\infty\left(\frac xn-\sin\frac xn\right)</span> 在 <span class="tex-math">[0,A]</span> 上一致收敛。从而原函数项级数 <span class="tex-math">\sum_{n=1}^\infty\left(\frac xn-\sin\frac xn\right)</span> 在 <span class="tex-math">[-A,A]</span> 上一致收敛。</p>
<p><strong>说明</strong>事实上，若注意到函数 <span class="tex-math">f(x)=x-\sin x</span> 在 <span class="tex-math">(-\infty,+\infty)</span> 上的单调性，立即得出以下证法。</p>
<p><strong>解 (2)</strong>注意到奇函数 <span class="tex-math">f_n(x)=\frac xn-\sin\frac xn</span> 在 <span class="tex-math">[-A,A]</span> 上单调递增，则有 <span class="tex-math tex-display">\left|\frac xn-\sin\frac xn\right|\le\frac An-\sin\frac An.</span> 又 <span class="tex-math">\frac An-\sin\frac An\sim\frac16\cdot\left(\frac An\right)^3</span>，从而级数 <span class="tex-math">\sum_{n=1}^\infty\left(\frac An-\sin\frac An\right)</span> 与级数 <span class="tex-math">\sum_{n=1}^\infty\frac1{n^3}</span> 同收敛，由 Weierstrass 判别法知，函数项级数 <span class="tex-math">\sum_{n=1}^\infty\left(\frac xn-\sin\frac xn\right)</span> 在 <span class="tex-math">[-A,A]</span> 上一致收敛。</p>
<p><strong>评分稿：</strong><span class="tex-math">\frac xn-\sin\frac xn</span> 在 <span class="tex-math">[-A,A]</span> 上单调 <span class="tex-math">\Rightarrow\left|\frac xn-\sin\frac xn\right|&lt;\frac An-\sin\frac An</span>…（2 分）； <span class="tex-math">\frac An-\sin\frac An\sim\frac1{n^3}</span>，且 <span class="tex-math">\sum_{n=1}^\infty\frac1{n^3}</span> 收敛 <span class="tex-math">\Rightarrow\sum_{n=1}^\infty\left(\frac An-\sin\frac An\right)</span> 收敛（4 分）； <span class="tex-math">\sum_{n=1}^\infty\left(\frac xn-\sin\frac xn\right)</span> 一致收敛。（只证明 <span class="tex-math">\sum_{n=1}^\infty\left(\frac xn-\sin\frac xn\right)</span> 收敛得 2 分。）</p>
<p><strong>手写解答（孙旭磊）：</strong><span class="tex-math">n\to\infty</span> 时，<span class="tex-math">\frac xn-\sin\frac xn\sim\frac xn-\frac xn+O\left(\left(\frac xn\right)^3\right)=O\left(\left(\frac xn\right)^3\right)</span>，而 <span class="tex-math">\sum_{n=1}^\infty\frac{x^3}{n^3}</span> 一致收敛，<span class="tex-math">\therefore</span> 一致收敛。</p>
</dd>
</dl>
</div>

## 六、（本题 8 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 是 <span class="tex-math">(-\infty,+\infty)</span> 上的可微函数且有反函数，已知 <span class="tex-math">F(x)</span> 是 <span class="tex-math">f(x)</span> 的一个原函数，求 <span class="tex-math">\displaystyle\int f^{-1}(x)\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> <strong>解</strong>记 <span class="tex-math">t=f^{-1}(x)\Rightarrow f(t)=x\Rightarrow f'(t)\,\mathrm{d}t=\,\mathrm{d}x</span>，代入得： <span class="tex-math tex-display">\int f^{-1}(x)\,\mathrm{d}x=\int t\,\mathrm{d}f(t)=tf(t)-\int f(t)\,\mathrm{d}t=tf(t)-F(t)+C=xf^{-1}(x)-F\bigl(f^{-1}(x)\bigr)+C.</span></p>
<p><strong>评分稿（共 8 分）：</strong>令 <span class="tex-math">y=f^{-1}(x)</span>，<span class="tex-math">\int y\,\mathrm{d}(f(y))</span>…2 分；分部 <span class="tex-math">=yf(y)-\int f(y)\,\mathrm{d}y</span>…3 分；<span class="tex-math">=yf(y)-F(y)+C=xf^{-1}(x)-F(f^{-1}(x))+C</span>，其中函数式 2 分，常数 <span class="tex-math">C</span> 1 分。</p>
<p><strong>手写解答（孙旭磊）：</strong>设 <span class="tex-math">x=f(t)</span>，<span class="tex-math">t=f^{-1}(x)</span>，则 <span class="tex-math tex-display">\int f^{-1}(x)\,\mathrm{d}x=\int t\,\mathrm{d}x=tx-\int x\,\mathrm{d}t=tx-\int f(t)\,\mathrm{d}t=tx-F(t)+C=xf^{-1}(x)-F\bigl(f^{-1}(x)\bigr)+C.</span></p>
</div>

## 七、（本题 12 分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(x)</span> 是以 <span class="tex-math">T</span> 为周期的连续函数，<span class="tex-math">F(x)</span> 是 <span class="tex-math">f(x)</span> 的一个原函数。</p>
<p>证明：<span class="tex-math">F(x)</span> 是以 <span class="tex-math">T</span> 为周期的连续函数的充分必要条件是 <span class="tex-math">\displaystyle\int_0^Tf(x)\,\mathrm{d}x=0</span>。</p>
<p><strong>【解答】</strong> <strong>证明</strong><span class="tex-math">F(x)</span> 是 <span class="tex-math">f(x)</span> 的一个原函数 <span class="tex-math">\Rightarrow F(x)=\displaystyle\int_0^xf(t)\,\mathrm{d}t+C</span>。 <span class="tex-math tex-display">F(x)\text{ 以 }T\text{ 为周期}\Longleftrightarrow F(x+T)=F(x)\Longleftrightarrow F(x+T)-F(x)=0\Longleftrightarrow\int_x^{x+T}f(t)\,\mathrm{d}t=0\cdots(*)</span> 由 <span class="tex-math">f(x)</span> 是以 <span class="tex-math">T</span> 为周期的连续函数知， <span class="tex-math tex-display">\int_x^{x+T}f(t)\,\mathrm{d}t=\int_x^Tf(t)\,\mathrm{d}t+\int_T^{x+T}f(t)\,\mathrm{d}t=\int_x^Tf(t)\,\mathrm{d}t+\int_0^xf(u+T)\,\mathrm{d}u=\int_0^Tf(t)\,\mathrm{d}t.</span> 从而，<span class="tex-math">(*)\Longleftrightarrow\displaystyle\int_0^Tf(x)\,\mathrm{d}x=0</span>。</p>
<p><strong>评分稿（共 12 分）：</strong><span class="tex-math">F</span> 为 <span class="tex-math">f</span> 的原函数 <span class="tex-math">\Rightarrow F(x)=\int_0^xf(t)\,\mathrm{d}t+C</span>。</p>
<p>“<span class="tex-math">\Rightarrow</span>”：<span class="tex-math">F</span> 以 <span class="tex-math">T</span> 为周期 <span class="tex-math">\Rightarrow F(T)-F(0)=0\Rightarrow\int_0^Tf(x)\,\mathrm{d}x=0</span>。</p>
<p>“<span class="tex-math">\Leftarrow</span>”： <span class="tex-math tex-display">\begin{align*}
F(x+T)-F(x)&amp;=\int_x^{x+T}f(t)\,\mathrm{d}t=\int_x^Tf(t)\,\mathrm{d}t+\int_T^{x+T}f(t)\,\mathrm{d}t\\
&amp;\xlongequal{t=T+u}\int_x^Tf(u)\,\mathrm{d}u+\int_{u=0}^{u=x}f(u+T)\,\mathrm{d}u\\
&amp;=\int_x^Tf(u)\,\mathrm{d}u+\int_0^xf(u)\,\mathrm{d}u=\int_0^Tf(u)\,\mathrm{d}u=0.
\end{align*}</span></p>
<p><strong>手写解答（孙旭磊）：</strong>必要性：<span class="tex-math">\int_0^Tf(x)\,\mathrm{d}x=F(T)-F(0)=0</span>。</p>
<p>充分性： <span class="tex-math tex-display">\begin{align*}
0&amp;=\int_0^{x_0}f(x)\,\mathrm{d}x+\int_{x_0}^Tf(x)\,\mathrm{d}x=\int_0^{x_0}f(x+T)\,\mathrm{d}x+\int_{x_0}^Tf(x)\,\mathrm{d}x\\
&amp;=\int_{x_0}^{T+x_0}f(x)\,\mathrm{d}x=F(x_0+T)-F(x_0),\quad\forall x_0,
\end{align*}</span> <span class="tex-math">\therefore</span> 以 <span class="tex-math">T</span> 为周期。</p>
</div>

## 八、（本题 8 分）

<div class="exam-body" v-pre>
<p>设数列 <span class="tex-math">\{a_n\}</span> 为有界数列，级数 <span class="tex-math">\displaystyle\sum_{n=1}^\infty a_n</span> 发散。证明：幂级数 <span class="tex-math">\displaystyle\sum_{n=1}^\infty a_nx^n</span> 的收敛半径为 <span class="tex-math">1</span>。</p>
<p><strong>【解答】</strong> <strong>证明</strong>设幂级数 <span class="tex-math">\sum_{n=1}^\infty a_nx^n</span> 的收敛半径为 <span class="tex-math">R</span>。</p>
<p><span class="tex-math">1^\circ</span> 当 <span class="tex-math">x=1</span> 时，<span class="tex-math">\sum_{n=1}^\infty a_nx^n=\sum_{n=1}^\infty a_n</span> 发散，从而当 <span class="tex-math">|x|&gt;1</span> 时，级数 <span class="tex-math">\sum_{n=1}^\infty a_nx^n</span> 发散 <span class="tex-math">\Rightarrow R\le1\cdots(1)</span>。</p>
<p><span class="tex-math">2^\circ</span> 当 <span class="tex-math">|x|&lt;1</span> 时，由数列 <span class="tex-math">\{a_n\}</span> 有界 <span class="tex-math">\Rightarrow\exists M&gt;0</span>，<span class="tex-math">|a_n|\le M</span> <span class="tex-math">(n=1,2,\cdots)</span>， <span class="tex-math tex-display">\Rightarrow\sum_{n=1}^\infty|a_nx^n|\le M\sum_{n=1}^\infty|x^n|=M\cdot\frac{|x|}{1-|x|}.</span> 从而级数 <span class="tex-math">\sum_{n=1}^\infty a_nx^n</span> 绝对收敛，故收敛 <span class="tex-math">\Rightarrow R\ge1\cdots(2)</span>。</p>
<p>由 (1)(2) 知，幂级数 <span class="tex-math">\sum_{n=1}^\infty a_nx^n</span> 的收敛半径 <span class="tex-math">R=1</span>。</p>
<p>（原参考答案 <span class="tex-math">2^\circ</span> 写作“当 <span class="tex-math">x&lt;1</span> 时”，应为 <span class="tex-math">|x|&lt;1</span>。）</p>
<p><strong>评分稿（8 分）：</strong><span class="tex-math">a_n</span> 有界 <span class="tex-math">\Rightarrow\exists M&gt;0</span> s.t. <span class="tex-math">|a_n|&lt;M</span>。<span class="tex-math">|x|&lt;1</span> 时，<span class="tex-math">\sum_{n=1}^\infty|a_nx^n|\le M\sum_{n=1}^\infty|x|^n=M\cdot\frac{|x|}{1-|x|}</span> <span class="tex-math">\Rightarrow\sum_{n=1}^\infty a_nx^n</span> 收敛，<span class="tex-math">|x|&lt;1</span> 时…4 分 <span class="tex-math">\Rightarrow</span> 收敛半径 <span class="tex-math">\ge1</span>。 <span class="tex-math">x=1</span> 时，<span class="tex-math">\sum_{n=1}^\infty a_nx^n=\sum_{n=1}^\infty a_n</span> 发散 <span class="tex-math">\Rightarrow</span> 收敛半径 <span class="tex-math">\le1</span>…4 分。<span class="tex-math">\Rightarrow</span> 收敛半径 <span class="tex-math">=1</span>。</p>
<p><strong>手写解答（孙旭磊）：</strong><span class="tex-math">x=1</span> 时发散。由 Abel 定理知 <span class="tex-math">|x|&gt;1</span> 时也发散。<span class="tex-math">|x|&lt;1</span> 时：设 <span class="tex-math">|a_n|\le M</span>，<span class="tex-math">\forall n</span>；对于给定的 <span class="tex-math">x\in(-1,1)</span>，<span class="tex-math">\forall\varepsilon&gt;0</span>，<span class="tex-math">\exists N=\left[\log_x\frac{\varepsilon(1-x)}M\right]</span>，<span class="tex-math">\forall n&gt;N</span>，<span class="tex-math">p&gt;0</span>，有 <span class="tex-math tex-display">\begin{align*}
\bigl|a_{n+1}x^{n+1}+a_{n+2}x^{n+2}+\cdots+a_{n+p}x^{n+p}\bigr|
&amp;\le\bigl|Mx^{n+1}+Mx^{n+2}+\cdots+Mx^{n+p}\bigr|\\
&amp;=Mx^{n+1}\cdot\frac{1-x^p}{1-x}&lt;\frac{Mx^{n+1}}{1-x}&lt;\varepsilon.
\end{align*}</span> 由 Cauchy 收敛准则知其收敛。</p>
</div>
