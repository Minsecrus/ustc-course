---
title: "2015 年秋季学期数学分析 A1 期末试卷（回忆版）及参考解答"
---

# 2015 年秋季学期数学分析 A1 期末试卷（回忆版）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a1/2015-fall-final) / [答案](/math/mathematical-analysis-a1/2015-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/pdf/2015-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（78 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a1/pdf/2015-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/latex/2015-fall-final/2015-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/raw/2015-fall-final.pdf)

</div>

### 一、求极限

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to+\infty}\left(\sqrt{n+1}-\sqrt{n-b}\right)</span>。<span style="color: red">[原卷字迹不清：第二个根号内常数暂读为 <span class="tex-math">b</span>]</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to0}\left[\sin\left(\frac\pi2-x\right)\right]^{1/x^2}</span>。<span style="color: red">[原卷字迹不清：指数暂读为 <span class="tex-math">1/x^2</span>]</span></p>
</dd>
</dl>
</div>

### 二

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">f(x)=x^3e^{2x}</span>，求 <span class="tex-math">f^{(n)}(x)</span>。<span style="color: red">[原卷字迹不清：<span class="tex-math">e</span> 的指数系数（2 或 3）与求导阶数暂读]</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>将 <span class="tex-math">f(x)=\ln(1+\sin x)</span> 在 <span class="tex-math">x=0</span> 处展开到4阶，带 Peano 余项。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">u=\sin x=x-\frac{x^3}{6}+O(x^5)</span>。于是 <span class="tex-math tex-display">u^2=x^2-\frac{x^4}{3}+O(x^6),\qquad u^3=x^3+O(x^5),\qquad u^4=x^4+O(x^6).</span> 在零点邻域 <span class="tex-math">1+\sin x&gt;0</span>。将上述各式代入 <span class="tex-math">\ln(1+u)=u-\frac12u^2+\frac13u^3-\frac14u^4+o(u^4)</span>，并利用 <span class="tex-math">u/x\to1</span>，得到 <span class="tex-math tex-display">\boxed{\ln(1+\sin x)=x-\frac{x^2}{2}+\frac{x^3}{6}-\frac{x^4}{12}+o(x^4)}.</span></p>
</dd>
</dl>
</div>

### 三、求积分

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int\frac{\mathrm dx}{1+x^3}</span>；<span style="color: red">[原卷字迹不清：分母中 <span class="tex-math">x</span> 的指数暂读为 3，亦可能为 4]</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int e^x\cos x\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 直接求导得 <span class="tex-math tex-display">\frac{\mathrm d}{\mathrm dx}\left[\frac{e^x}{2}(\sin x+\cos x)\right]
=\frac{e^x}{2}\bigl((\sin x+\cos x)+(\cos x-\sin x)\bigr)=e^x\cos x.</span> 故 <span class="tex-math">\displaystyle\int e^x\cos x\,\mathrm dx=\frac{e^x}{2}(\sin x+\cos x)+C</span>。</p>
</dd>
</dl>
</div>

### 四

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求封闭曲线 <span class="tex-math">x^{2/3}+y^{2/3}=1</span> 长度。</p>
<p><strong>【解答】</strong> 曲线关于两坐标轴对称。第一象限弧可由 <span class="tex-math">x=\cos^3t,\ y=\sin^3t,\ 0\le t\le\pi/2</span> 一次参数化；该参数曲线为 <span class="tex-math">C^1</span>，速度为 <span class="tex-math tex-display">\sqrt{(-3\cos^2t\sin t)^2+(3\sin^2t\cos t)^2}=3\sin t\cos t.</span> 四个象限弧仅在端点相交，故总弧长 <span class="tex-math tex-display">\boxed{L=4\int_0^{\pi/2}3\sin t\cos t\,\,\mathrm{d}t=6.}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求曲线 <span class="tex-math">\displaystyle\frac{x^2}{a^2}-\frac{y^2}{b^2}=1</span>（<span class="tex-math">a\le x\le a+b</span>，<span class="tex-math">a,b&gt;0</span>）绕 <span class="tex-math">x</span> 轴旋转一周的旋转体体积。</p>
</dd>
</dl>
</div>

### 五

<div class="exam-body" v-pre>
<p><span class="tex-math">f(x)</span> 在有界开区间 <span class="tex-math">(a,b)</span> 上一致连续。证明：<span class="tex-math">f(a^+),f(b^-)</span> 存在且有限。举例说明当 <span class="tex-math">b=+\infty</span> 时，结论不一定成立。</p>
<p><strong>【解答】</strong> 给定 <span class="tex-math">\varepsilon&gt;0</span>，由一致连续性取 <span class="tex-math">0&lt;\delta&lt;b-a</span>，使得当 <span class="tex-math">x,y\in(a,b)</span> 且 <span class="tex-math">|x-y|&lt;\delta</span> 时，<span class="tex-math">|f(x)-f(y)|&lt;\varepsilon</span>。若 <span class="tex-math">x,y\in(a,a+\delta)</span>，则这个不等式成立，所以 <span class="tex-math">f</span> 满足趋向 <span class="tex-math">a^+</span> 的 Cauchy 收敛准则，因而 <span class="tex-math">f(a^+)</span> 存在且有限。在 <span class="tex-math">(b-\delta,b)</span> 内同理，得 <span class="tex-math">f(b^-)</span> 存在且有限。若 <span class="tex-math">b=+\infty</span>，例如 <span class="tex-math">f(x)=\sin x</span> 在 <span class="tex-math">(0,+\infty)</span> 上满足 <span class="tex-math">|\sin x-\sin y|\le |x-y|</span>，因而一致连续，但在 <span class="tex-math">+\infty</span> 处没有极限。</p>
</div>

### 六

<div class="exam-body" v-pre>
<p><span class="tex-math">f\in C(\mathbb R)</span> 为周期函数，<span class="tex-math">a\in\mathbb R</span>，<span class="tex-math">\displaystyle F(x)=\int_a^xf(t)\,\mathrm{d}t</span>。证明：<span class="tex-math">F(x)</span> 可表示为线性函数与周期函数之和。</p>
<p><strong>【解答】</strong> 取 <span class="tex-math">f</span> 的一个正周期 <span class="tex-math">T</span>，记 <span class="tex-math">m=T^{-1}\int_0^T f(t)\,\,\mathrm{d}t</span>。 由于 <span class="tex-math">f</span> 连续，函数 <span class="tex-math">H(x)=\int_x^{x+T}f(t)\,\,\mathrm{d}t</span> 可导，且 <span class="tex-math">H'(x)=f(x+T)-f(x)=0</span>，所以 <span class="tex-math">H(x)=H(0)=mT</span>。 于是 <span class="tex-math">F(x+T)-F(x)=mT</span>。令 <span class="tex-math">P(x)=F(x)-mx</span>，则 <span class="tex-math">P(x+T)-P(x)=0</span>，从而 <span class="tex-math tex-display">\boxed{F(x)=mx+P(x),\qquad P(x+T)=P(x).}</span> 这正是线性函数与周期函数之和。</p>
</div>

### 七

<div class="exam-body" v-pre>
<p>有界闭区间 <span class="tex-math">[a,b]</span> 上，<span class="tex-math">f''(x)&gt;0</span>，<span class="tex-math">f(a)&gt;0&gt;f(b)</span>。证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\exists!\ c\in(a,b)</span>，<span class="tex-math">f(c)=0</span>；</p>
<p><strong>【解答】</strong> 由连续性和 <span class="tex-math">f(a)&gt;0&gt;f(b)</span>，介值定理给出 <span class="tex-math">(a,b)</span> 内至少一个零点。由 <span class="tex-math">f''&gt;0</span>，<span class="tex-math">f</span> 严格凸。若 <span class="tex-math">u&lt;v</span> 均为零点，则 <span class="tex-math">a&lt;u&lt;v&lt;b</span>，严格凸性给出 <span class="tex-math tex-display">0=\frac{f(v)-f(u)}{v-u}&lt;\frac{f(b)-f(v)}{b-v}=\frac{f(b)}{b-v},</span> 与 <span class="tex-math">f(b)&lt;0</span> 矛盾。故零点唯一。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">x_0\in(a,b)</span>，<span class="tex-math">f(x_0)&gt;0</span>，<span class="tex-math">\displaystyle x_{n+1}=x_n-\frac{f(x_n)}{f'(x_n)}</span>，则有 <span class="tex-math">\lim\limits_{n\to\infty}x_n=c</span>。<span style="color: red">[原卷字迹不清：初值下标暂读为 0，亦可能为 1]</span></p>
</dd>
</dl>
</div>

### 八

<div class="exam-body" v-pre>
<p><span class="tex-math">f\in R[0,1]</span>，常数 <span class="tex-math">\lambda&gt;0</span>，记 <span class="tex-math tex-display">D_\lambda(f)=\{x\in[0,1]\mid\omega_f(x)\ge\lambda\},</span> <span class="tex-math">\omega_f(x)</span> 为 <span class="tex-math">f</span> 在 <span class="tex-math">x</span> 处的振幅。证明：<span class="tex-math">\forall\varepsilon&gt;0</span>，<span class="tex-math">\exists</span> 有限个开区间 <span class="tex-math">I_1,\ldots,I_m</span>，s.t.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle D_\lambda(f)\subset\bigcup_{i=1}^m I_i</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{i=1}^m|I_i|&lt;\varepsilon</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 给定 <span class="tex-math">\lambda,\varepsilon&gt;0</span>。由黎曼可积性，取分割 <span class="tex-math">0=t_0&lt;\cdots&lt;t_N=1</span>，使 <span class="tex-math">\sum_{i=1}^N\Omega_i(t_i-t_{i-1})&lt;\lambda\varepsilon/2</span>，其中 <span class="tex-math">\Omega_i</span> 是 <span class="tex-math">f</span> 在 <span class="tex-math">[t_{i-1},t_i]</span> 上的振幅。若 <span class="tex-math">x\in D_\lambda(f)</span> 且不是分点，则其所在小区间内可取 <span class="tex-math">x</span> 的充分小邻域，故该区间的振幅 <span class="tex-math">\Omega_i\ge\lambda</span>。于是 <span class="tex-math tex-display">\sum_{\Omega_i\ge\lambda}(t_i-t_{i-1})
\le \lambda^{-1}\sum_{i=1}^N\Omega_i(t_i-t_{i-1})
&lt;\varepsilon/2.</span> 用这些小区间的开内部覆盖 <span class="tex-math">D_\lambda(f)</span> 的非分点，再以有限个总长度小于 <span class="tex-math">\varepsilon/2</span> 的开区间覆盖所有分点，包括两端。两组区间共同覆盖 <span class="tex-math">D_\lambda(f)</span>，总长度严格小于 <span class="tex-math">\varepsilon</span>。</p>
</div>
