---
title: "2013 年秋季学期概率论与数理统计期末试卷参考解答"
---

# 2013 年秋季学期概率论与数理统计期末试卷参考解答

<div class="exam-links">

阅读：[试题](/math/probability-and-statistics/2013-fall-final) / **答案** / [试题+答案](/math/probability-and-statistics/2013-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/pdf/2013-fall-final-answers.pdf) · [⬇️ 下载 PDF（59 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2013-fall-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2013-fall-final/2013-fall-final.tex)

</div>

## 一、判断选择题（每题 3 分，共 30 分，答题请写在试卷上）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>D</p>
</dd>
</dl>
</div>

## 二、（10 分）

<div class="exam-body" v-pre>
<p>设需要买 <span class="tex-math">X</span> 瓶才能即（原文如此）得到 <span class="tex-math">A</span> 又得到 <span class="tex-math">B</span>，则对 <span class="tex-math">n\ge 2</span> 有 <span class="tex-math tex-display">P(X=n)=0.2^{n-1}\times 0.8+0.8^{n-1}\times 0.2.</span> 于是 <span class="tex-math tex-display">EX=\sum_{n=2}^{\infty}\bigl(n\times 0.2^{n-1}\times 0.8+n\times 0.8^{n-1}\times 0.2\bigr)=5.25.</span> 或者 <span class="tex-math tex-display">EX=0.2E(X|A)+0.8E(X|B)=0.2(1+1/0.8)+0.8(1+1/0.2)=5.25.</span></p>
</div>

## 三、（15 分）

<div class="exam-body" v-pre>
<p>(1) 当 <span class="tex-math">y\ge 0</span> 时有 <span class="tex-math tex-display">F_Y(y)=
\begin{cases}
0, &amp; y&lt;0;\\
0.75y, &amp; 0\le y\le 1;\\
0.5+0.25y, &amp; 1&lt;y&lt;2;\\
1, &amp; y\ge 2.
\end{cases}</span></p>
<p>(2) 容易得出 <span class="tex-math tex-display">\begin{align*}
&amp;EX=1.5,\quad EX^2=0.5(1+4)=2.5,\\
&amp;EY=E(Y|X=1)P(X=1)+E(Y|X=2)P(X=2)=0.5(0.5+1)=0.75,\\
&amp;EY^2=\frac56,\quad E(XY)==1.25\text{（原文如此）}.
\end{align*}</span> 进而 <span class="tex-math tex-display">\operatorname{Var}(X)=EX^2-(EX)^2=\frac14,\quad \operatorname{Var}(Y)=\frac{13}{48},\quad \operatorname{Cov}(X,Y)=EXY-EXEY=\frac18.</span> 最后 <span class="tex-math tex-display">\rho(X,Y)=\frac{\operatorname{Cov}(X,Y)}{\sqrt{\operatorname{Var}(X)\operatorname{Var}(Y)}}=\sqrt{\frac{3}{13}}.</span></p>
</div>

## 四、（20 分）

<div class="exam-body" v-pre>
<p>(1) 由对数似然函数 <span class="tex-math tex-display">l(\theta)\propto -\frac12\sum(X_i-\theta)^2-\frac18\sum(Y_j-\theta)^2</span> 看见其最大值为 <span class="tex-math">\hat\theta=\dfrac{4n}{4n+m}\bar X+\dfrac{m}{4n+m}\bar Y</span>.</p>
<p>(2) 由无偏性知 <span class="tex-math">c+d=1</span>，再由方差 <span class="tex-math tex-display">Var\bigl(c\bar X+(1-c)\bar Y\bigr)=c^2\frac1n+(1-c)^2\frac4m</span> 最小化该方差得到 <span class="tex-math">c=\dfrac{4n}{4n+m}</span><span style="color: red">[据上下文补]</span>，对比 <span class="tex-math">\hat\theta</span> 从而得证.</p>
<p>(3) 由于 <span class="tex-math">\hat\theta\sim N\!\left(\theta,\dfrac{4}{4n+m}\right)</span>，从而 <span class="tex-math">\theta</span> 的 <span class="tex-math">1-\alpha</span> 置信区间为 <span class="tex-math tex-display">\hat\theta\mp u_{\alpha/2}\sqrt{\frac{4}{4n+m}}.</span></p>
</div>

## 五、（15 分）

<div class="exam-body" v-pre>
<p>(1) 考虑假设：<span class="tex-math">H_0:\sigma_1^2=\sigma_2^2\leftrightarrow H_1:\sigma_1^2\ne\sigma_2^2</span>，则使用 <span class="tex-math">F</span> 检验，易知 <span class="tex-math tex-display">F_{0.975}(11,11)=\frac{1}{F_{0.025}(11,11)}&lt;F=S_1^2/S_2^2=14.02/12.63=1.11&lt;F_{0.025}(11,11)</span> 因此不能拒绝 <span class="tex-math">H_0</span>，可以认为两种方法装配时间的方差没有差异.</p>
<p>(2) 考虑假设 <span class="tex-math">H_0:\mu_1=\mu_2\leftrightarrow H_1:\mu_1\ne\mu_2</span>，由题设和 (1) 中的结论知应使用两样本 <span class="tex-math">t</span> 检验. 易知检验统计量值为 <span class="tex-math">2.5722&gt;t_{0.025}(22)</span>，因此拒绝零假设，认为两种方法的平均装配时间有差异.</p>
</div>

## 六、（10 分）

<div class="exam-body" v-pre>
<p>在假设 <span class="tex-math">H_0</span> 下，理论分布为 <span class="tex-math tex-display">P(X=i)=\frac{C_5^iC_3^{3-i}}{C_8^3},\quad i=0,1,2,3</span> 即 <span class="tex-math">P(X=0)=1/56</span>，<span class="tex-math">P(X=1)=15/56</span>，<span class="tex-math">P(X=2)=30/56</span>，<span class="tex-math">P(X=3)=10/56</span>. 从而由拟合优度检验方法 <span class="tex-math tex-display">T=\sum\frac{(O-E)^2}{E}=2.2&lt;\chi^2_{0.05}(3)</span> 因此不能拒绝零假设.</p>
</div>
