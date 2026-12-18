---
title: "2021 年秋季学期概率论与数理统计期末试卷参考解答"
---

# 2021 年秋季学期概率论与数理统计期末试卷参考解答

<div class="exam-links">

阅读：[试题](/math/probability-and-statistics/2021-fall-final) / **答案** / [试题+答案](/math/probability-and-statistics/2021-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/pdf/2021-fall-final-answers.pdf) · [⬇️ 下载 PDF（81 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2021-fall-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2021-fall-final/2021-fall-final.tex)

</div>

## 一、（30 分，每小题 3 分）填空题或单选题，答案可以直接写在试卷上.

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\dfrac45</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>A.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>B.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\dfrac{1}{n+1}</span>.</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p><span class="tex-math">\pi</span>.</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>B.</p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p>B.</p>
</dd>
<dt><span>(8)</span></dt>
<dd>
<p>D.</p>
</dd>
<dt><span>(9)</span></dt>
<dd>
<p><span class="tex-math">0.966</span>.</p>
</dd>
<dt><span>(10)</span></dt>
<dd>
<p><span class="tex-math">1-\theta_1^6</span>.</p>
</dd>
</dl>
</div>

## 二、（20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（本大题每小题 5 分.）由 <span class="tex-math tex-display">f_X(x)=\frac{1}{\sqrt{2\pi}}\mathrm{e}^{-\frac{x^2}{2}},\qquad f_{Y|X}(y|x)=\frac{1}{\sqrt{2\pi}}\mathrm{e}^{-\frac{(y-x)^2}{2}},</span> 可知随机向量 <span class="tex-math">(X,Y)</span> 的联合密度为 <span class="tex-math tex-display">f(x,y)=f_X(x)f_{Y|X}(y|x)=\frac{1}{2\pi}\mathrm{e}^{-\frac{x^2+(y-x)^2}{2}}.</span> 从而，随机变量 <span class="tex-math">Y</span> 的密度函数为 <span class="tex-math tex-display">f_Y(y)=\int_{-\infty}^{\infty}f(x,y)dx=\frac{1}{2\sqrt{\pi}}\mathrm{e}^{-\frac{y^2}{4}},</span> 即 <span class="tex-math">Y</span> 服从正态分布 <span class="tex-math">N(0,2)</span>.［没指明具体分布扣 1 分.］</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>由题目条件，<span class="tex-math">\mathrm{E}[XY|X=x]=x\mathrm{E}[Y|X=x]=x^2</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>由 (1) 知 <span class="tex-math">\operatorname{Var}(Y)=2</span>，而由 (2) 知 <span class="tex-math">\mathrm{E}[XY]=\mathrm{E}[\mathrm{E}(XY|X)]=\mathrm{E}[X^2]=1</span>. 从而， <span class="tex-math tex-display">\rho_{X,Y}=\frac{\operatorname{Cov}(X,Y)}{\sqrt{\operatorname{Var}(X)\cdot\operatorname{Var}(Y)}}=\frac{\mathrm{E}[XY]}{\sqrt2}=\frac{\sqrt2}{2}.</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>易知，<span class="tex-math">(aX+Y,aX-Y)</span> 服从二维正态分布，且 <span class="tex-math">\operatorname{Cov}(aX+Y,aX-Y)=a^2-2</span>. 由于二维正态随机向量的不相关性和独立性等价，故所求常数 <span class="tex-math">a=\pm\sqrt2</span>.</p>
</dd>
</dl>
</div>

## 三、（15 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（本大题每小题 5 分.）对任一 <span class="tex-math">y&gt;0</span>，由于 <span class="tex-math tex-display">\mathrm{P}(Y\le y)=\mathrm{P}(-a\ln X_1\le y)=\mathrm{P}(X_1\ge \mathrm{e}^{-y/a})=1-\mathrm{e}^{-y/a},</span> 故 <span class="tex-math">Y</span> 服从参数为 <span class="tex-math">1/a</span> 的指数分布，从而其概率密度函数为 <span class="tex-math tex-display">f_Y(y)=\frac1a\mathrm{e}^{-\frac ya},\quad y&gt;0.\quad\text{［缺少或写错取值范围扣 2 分.］}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>将 <span class="tex-math">(X_1,X_2)</span> 视为单位正方形上的均匀分布，利用几何概型可知，当 <span class="tex-math">0\le z&lt;1</span> 时， <span class="tex-math tex-display">\mathrm{P}(Z\le z)=\mathrm{P}(X_2\le zX_1)=z/2;</span> 而当 <span class="tex-math">z\ge1</span> 时， <span class="tex-math tex-display">\mathrm{P}(Z\le z)=\mathrm{P}(X_2\le zX_1)=1-1/(2z).</span> 故 <span class="tex-math">Z</span> 的分布函数为 <span class="tex-math tex-display">F_Z(z)=\begin{cases}0, &amp; z&lt;0;\\ z/2, &amp; 0\le z&lt;1;\\ 1-1/(2z), &amp; z\ge1.\end{cases}</span> ［漏了 <span class="tex-math">z&lt;0</span> 的部分扣 1 分.］</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>（此小题也可用其它方法计算，但稍繁）由 <span class="tex-math">V:=\ln U=-\sum_{i=1}^3\ln X_i</span> 及 (1) 可知，<span class="tex-math">V</span> 为 3 个独立 <span class="tex-math">\mathrm{Exp}(1)</span> 随机变量之和，故 <span class="tex-math">V</span> 服从 <span class="tex-math">\Gamma(1,3)</span> 分布，即其概率密度函数为 <span class="tex-math tex-display">f_V(v)=\frac12v^2\mathrm{e}^{-v},\quad v&gt;0.</span> 再由 <span class="tex-math">U=\mathrm{e}^V</span> 及密度函数变换公式可知，<span class="tex-math">U</span> 的概率密度函数为 <span class="tex-math tex-display">f_U(u)=\frac{\ln^2u}{2u^2},\quad u&gt;1.\quad\text{［缺少或写错取值范围扣 2 分.］}</span></p>
</dd>
</dl>
</div>

## 四、（20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（本大题第 1 小题 4 分，后面两个小题都涉及两个结论，各 8 分.）由 <span class="tex-math">Y_i\sim N(\beta x_i,\sigma^2)</span>，<span class="tex-math">i=1,2,\cdots,n</span> 及它们相互独立可知， <span class="tex-math tex-display">L(\beta,\sigma^2)=\frac{1}{(\sqrt{2\pi}\sigma)^n}\exp\Bigl\{-\frac{1}{2\sigma^2}\sum_{i=1}^n(y_i-\beta x_i)^2\Bigr\}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>记对数似然函数 <span class="tex-math">l(\beta,\sigma^2)=\ln L(\beta,\sigma^2)</span>，并令 <span class="tex-math">\frac{\partial l}{\partial\beta}=0</span> 可得，<span class="tex-math">\sum_{i=1}^n(y_i-\beta x_i)x_i=0</span>，即 <span class="tex-math">\beta</span> 的极大似然估计量为 <span class="tex-math tex-display">\hat\beta=\frac{\sum_{i=1}^n x_iY_i}{\sum_{i=1}^n x_i^2}.</span> 由 <span class="tex-math">\hat\beta</span> 为一列独立正态随机变量的线性组合，故 <span class="tex-math">\hat\beta</span> 也服从正态分布，且其期望和方差为 <span class="tex-math tex-display">\mathrm{E}(\hat\beta)=\frac{\sum_{i=1}^n\beta x_i^2}{\sum_{i=1}^n x_i^2}=\beta,\qquad \operatorname{Var}(\hat\beta)=\frac{\sigma^2}{\sum_{i=1}^n x_i^2}.</span> 从而 <span class="tex-math">\hat\beta</span> 为 <span class="tex-math">\beta</span> 的一个无偏估计.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>与 <span class="tex-math">\hat\beta</span> 类似，估计量 <span class="tex-math">\hat\beta^*</span> 也是一列独立正态随机变量的线性组合，且 <span class="tex-math tex-display">\mathrm{E}(\hat\beta^*)=\frac{\sum_{i=1}^n\beta x_i}{\sum_{i=1}^n x_i}=\beta,\qquad \operatorname{Var}(\hat\beta^*)=\frac{n\sigma^2}{\bigl(\sum_{i=1}^n x_i\bigr)^2}.</span> 故 <span class="tex-math">\hat\beta^*</span> 也为 <span class="tex-math">\beta</span> 的一个无偏估计，且由 Cauchy-Schwarz 不等式可知，当 <span class="tex-math">x_1,x_2,\cdots,x_n</span> 不全相等时，<span class="tex-math">\operatorname{Var}(\hat\beta)&lt;\operatorname{Var}(\hat\beta^*)</span>，从而 <span class="tex-math">\hat\beta</span> 更有效.</p>
</dd>
</dl>
</div>

## 五、（15 分）

<div class="exam-body" v-pre>
<p>先做一些计算. 杨倩：<span class="tex-math">n_1=15</span>，<span class="tex-math">\bar x=10.333</span>，<span class="tex-math">(n_1-1)S_1^2=1.353</span>；杨皓然：<span class="tex-math">n_2=15</span>，<span class="tex-math">\bar y=10.447</span>，<span class="tex-math">(n_2-1)S_2^2=0.957</span>；<span class="tex-math">S_w^2=0.287^2</span>.［上面的计算 3 分，后面每小题各 6 分.］</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">H_0:\sigma_1^2=\sigma_2^2\leftrightarrow H_1:\sigma_1^2\ne\sigma_2^2</span>. 由 <span class="tex-math tex-display">0.336=\frac{1}{F_{14,14}(0.025)}&lt;\frac{S_1^2}{S_2^2}=1.414&lt;F_{14,14}(0.025)=2.979,</span> 接受 <span class="tex-math">H_0</span>，即可以认为他们的发挥稳定性相同.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">H_0:\mu_1\ge\mu_2\leftrightarrow H_1:\mu_1&lt;\mu_2</span>. 由于 <span class="tex-math tex-display">t=\frac{\overline{X}-\overline{Y}}{S_w\sqrt{\frac{1}{n_1}+\frac{1}{n_2}}}=-1.08&gt;-t_{28}(0.05)=-1.701,</span> 故接受 <span class="tex-math">H_0</span>，即不能认为杨皓然的比赛成绩显著高于杨倩.</p>
</dd>
</dl>
</div>

### 附录
