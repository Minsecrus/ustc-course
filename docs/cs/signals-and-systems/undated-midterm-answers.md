---
title: "信号与系统期中试卷（年份不详）参考解答"
---

# 信号与系统期中试卷（年份不详）参考解答

<div class="exam-links">

阅读：[试题](/cs/signals-and-systems/undated-midterm) / **答案** / [试题+答案](/cs/signals-and-systems/undated-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/undated-midterm-answers.pdf) · [⬇️ 下载 PDF（30 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/undated-midterm-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/undated-midterm/undated-midterm.tex) · [🗂️ 原合集（第 7-8 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-past-papers-collection.pdf) · [🗂️ 原合集](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-midterm-answers.md)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>1）是，<span class="tex-math">T=\dfrac{2\pi}{3}</span>；</p>
<p>2）不是。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
</dd>
<dt><span>3.</span></dt>
<dd>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math tex-display">h[n]=\frac{1}{4}\delta[n-2]-\frac{1}{32}\delta[n-5]</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
</dd>
<dt><span>6.</span></dt>
<dd>
</dd>
<dt><span>7.</span></dt>
<dd>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
</dd>
<dt><span>三、</span></dt>
<dd>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{aligned}
&amp;h(t)=-2e^{-2t}u(t)+\delta(t)\\
&amp;s(t)=h(t)*u(t)=e^{-2t}u(t)
\end{aligned}</span> 以上答案似乎有误，修改如下： <span class="tex-math tex-display">\begin{aligned}
&amp;h(t)=-3e^{-2t}u(t)+\delta(t)\\
&amp;s(t)=h(t)*u(t)=(1.5e^{-2t}-0.5)u(t)
\end{aligned}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{aligned}
&amp;y(t)=[x(t)-x(t-1)]*u(t)\\
&amp;s(t)=tu(t)-(t-1)u(t-1)=t[u(t)-u(t-1)]+u(t-1)
\end{aligned}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>其实可以通过画图看出来，不一定要从头算到尾。 <span class="tex-math tex-display">\begin{aligned}
h(t)&amp;=s'(t)=u(t)-u(t-1)\\
h'(t)&amp;=\delta(t)-\delta(t-1)\\
x(t)*h'(t)&amp;=u(t)-2u(t-0.5)+u(t-1)\\
y(t)&amp;=\int_{-\infty}^{t}x(\tau)*h'(\tau)d\tau\\
&amp;=x(t)*h'(t)*u(t)\\
&amp;=tu(t)-2(t-0.5)u(t-0.5)+(t-1)u(t-1)
\end{aligned}</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
