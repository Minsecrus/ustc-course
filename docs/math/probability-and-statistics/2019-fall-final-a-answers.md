---
title: "2019 年秋季学期概率论与数理统计（A）期末试卷参考解答"
---

# 2019 年秋季学期概率论与数理统计（A）期末试卷参考解答

<div class="exam-links">

阅读：[试题](/math/probability-and-statistics/2019-fall-final-a) / **答案** / [试题+答案](/math/probability-and-statistics/2019-fall-final-a-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/pdf/2019-fall-final-a-answers.pdf) · [⬇️ 下载 PDF（69 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2019-fall-final-a-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2019-fall-final-a/2019-fall-final-a.tex)

</div>

<div class="exam-body" v-pre>
<div class="center">
<p>（考试时间：2020 年 1 月 9 日下午 2:30–4:30；使用简单计算器）</p>
</div>
</div>

## 一、填空判断选择题（每题 3 分，答题请写在试卷上）：

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1</span></dt>
<dd>
<p><span class="tex-math">\dfrac{1+ts}{\sqrt{(1+t^2)(1+s^2)}}</span>.</p>
</dd>
<dt><span>2</span></dt>
<dd>
<p><span class="tex-math">3/5</span>.</p>
</dd>
<dt><span>3</span></dt>
<dd>
<p>C.</p>
</dd>
<dt><span>4</span></dt>
<dd>
<p><span class="tex-math">\bar X&gt;0.6645</span>，<span class="tex-math">\Phi(0.145)</span>.</p>
</dd>
<dt><span>5</span></dt>
<dd>
<p><span class="tex-math">\dfrac{n}{3(n-3)}</span>.</p>
</dd>
<dt><span>6</span></dt>
<dd>
<p>C.</p>
</dd>
<dt><span>7</span></dt>
<dd>
<p>D.</p>
</dd>
<dt><span>8</span></dt>
<dd>
<p><span class="tex-math">\exp\{\frac1n\sum\ln X_j\}</span>.</p>
</dd>
<dt><span>9</span></dt>
<dd>
<p>A.</p>
</dd>
</dl>
<dl class="exam-list">
<dt><span>二、</span></dt>
<dd>
<p>(1) 令 <span class="tex-math">X_i=I(\text{第}\ i\ \text{题答对})</span>， <span class="tex-math tex-display">\begin{align*}
P\Big(20\le\sum_{i=1}^{100}X_i\le 40\Big)
&amp;=P\bigg(\frac{20-25}{\sqrt{100\ast0.25\ast0.75}}\le\frac{\sum_{i=1}^{100}X_i-25}{\sqrt{100\ast0.25\ast0.75}}\le\frac{40-25}{\sqrt{100\ast0.25\ast0.75}}\bigg)\\
&amp;=\Phi(2\sqrt3)-\Phi(-2/\sqrt3)=0.8785.
\end{align*}</span></p>
<p>(2) 令 <span class="tex-math">Y_i=I(\text{第}\ i\ \text{题答对})</span>， <span class="tex-math tex-display">\begin{align*}
P\Big(\sum_{i=1}^{100}Y_i\ge 90\Big)
&amp;=P\bigg(\frac{\sum_{i=1}^{100}Y_i-85}{\sqrt{100\ast0.85\ast0.15}}\ge\frac{90-85}{\sqrt{100\ast0.85\ast0.15}}\bigg)\\
&amp;=1-\Phi(1.4)=0.08.
\end{align*}</span></p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>(1) 令 <span class="tex-math">Y_i=|X_i|</span>，则 <span class="tex-math">Y_i\sim U(0,\theta)</span>，<span class="tex-math">EY_i=\theta/2</span>.</p>
<p>所以矩估计 <span class="tex-math">\hat\theta_1=2\bar Y</span>.</p>
<p>似然函数 <span class="tex-math">L(y,\theta)=(\frac1\theta)^n\prod_{i=1}^nI(0&lt;Y_i&lt;\theta)=(\frac1\theta)^nI(Y_{(n)}&lt;\theta)</span>.</p>
<p>所以极大似然估计 <span class="tex-math">\hat\theta_2=\max Y_i=Y_{(n)}</span>.</p>
<p>(2) <span class="tex-math">E\hat\theta_1=2EY_1=\theta</span>，所以 <span class="tex-math">\hat\theta_1</span> 是无偏的.</p>
<p><span class="tex-math">\hat\theta_2\sim f(y)=1/\theta(y/\theta)^{n-1}</span>，<span class="tex-math">E\hat\theta_2=\int_0^\theta n(y/\theta)^n\,dy=\frac{n}{n+1}\theta</span>.</p>
<p><span class="tex-math">\hat\theta_2</span> 不是无偏的，修正 <span class="tex-math">\hat\theta_2^*=\frac{n+1}{n}\hat\theta_2</span>.</p>
<p>(3) <span class="tex-math">var(\hat\theta_1)=\frac4n var(Y_1)=\frac{\theta^2}{3n}</span>，</p>
<p><span class="tex-math">var(\hat\theta_2^*)=\frac{(n+1)^2}{n^2}(E\hat\theta_2^2-(E\hat\theta_2)^2)=\frac{\theta^2}{n(n+2)}</span>，</p>
<p><span class="tex-math">var(\hat\theta_1)\ge var(\hat\theta_2)</span>，当且仅当 <span class="tex-math">n=1</span> 时取等，所以修正后极大似然估计更有效.</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>(1) 令 <span class="tex-math">n_i</span> 为死亡人数为 <span class="tex-math">i</span> 的观察数，似然函数 <span class="tex-math">L=\prod_i(e^{-\lambda}\frac{\lambda^i}{i!})^{n_i}=C_1e^{-\lambda\sum_in_i}\lambda^{\sum_iin_i}</span>，</p>
<p>对数似然函数 <span class="tex-math">l=C_2-\lambda\sum_in_i+\sum_iin_ilog\lambda</span>，</p>
<p><span class="tex-math">\hat\lambda=\frac{\sum_iin_i}{n}=0.7</span>.</p>
<p>(2) 重新分组，</p>
<p><span class="tex-math">H_0</span>：服从参数为 0.7 的 Poisson 分布.</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">军团死亡人数</th>
<th style="text-align: center;">0</th>
<th style="text-align: center;">1</th>
<th style="text-align: center;">2</th>
<th style="text-align: center;">3</th>
<th style="text-align: center;"><span class="tex-math">\ge4</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">观察数 <span class="tex-math">\nu_i</span></td>
<td style="text-align: center;">144</td>
<td style="text-align: center;">91</td>
<td style="text-align: center;">32</td>
<td style="text-align: center;">11</td>
<td style="text-align: center;">2</td>
</tr>
<tr>
<td style="text-align: center;">理论频数 <span class="tex-math">np_i</span></td>
<td style="text-align: center;">139.04</td>
<td style="text-align: center;">97.33</td>
<td style="text-align: center;">34.07</td>
<td style="text-align: center;">7.95</td>
<td style="text-align: center;">1.61</td>
</tr>
</tbody>
</table>
</div>
<p><span class="tex-math">\chi^2=\sum_{i=1}^5\frac{(np_i-\nu_i)^2}{np_i}=1.98</span>，<span class="tex-math">\chi^2\le\chi^2_3(0.05)=7.81</span>，无法拒绝 <span class="tex-math">H_0</span>.</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>记红光反应时间为 <span class="tex-math">X_i</span>，绿光反应时间为 <span class="tex-math">Y_i</span>，<span class="tex-math">Z_i=X_i-Y_i</span>，</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">Z</th>
<th style="text-align: center;"><span class="tex-math">-0.13</span></th>
<th style="text-align: center;"><span class="tex-math">-0.09</span></th>
<th style="text-align: center;"><span class="tex-math">-0.17</span></th>
<th style="text-align: center;">0.07</th>
<th style="text-align: center;"><span class="tex-math">-0.03</span></th>
<th style="text-align: center;"><span class="tex-math">-0.05</span></th>
<th style="text-align: center;">0</th>
<th style="text-align: center;"><span class="tex-math">-0.10</span></th>
</tr>
</thead>
<tbody>
</tbody>
</table>
</div>
<p><span class="tex-math">H_0:\mu\ge0</span>，<span class="tex-math">H_1:\mu&lt;0</span>.</p>
<p><span class="tex-math">\bar Z=-0.0625</span>，<span class="tex-math">S^2=0.00585</span>，<span class="tex-math">T=\frac{\sqrt n(\bar Z-\mu_0)}{S}=\frac{\sqrt8(-0.0625)}{\sqrt{0.00585}}=-2.31&lt;-t_7(0.05)=-1.85</span>.</p>
<p>拒绝 <span class="tex-math">H_0</span>，红光反应速度快.</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>(1) <span class="tex-math tex-display">r=\frac{n\sum xy-\sum x\sum y}{\sqrt{n\sum x^2-(\sum x)^2}\sqrt{n\sum y^2-(\sum y)^2}}=0.932.</span></p>
<p>(2) <span class="tex-math tex-display">\begin{gather*}
\hat b=\frac{n\sum xy-\sum x\sum y}{n\sum x^2-(\sum x)^2}=3.654,\\
\hat a=\bar Y-\hat b\bar X=81.738.
\end{gather*}</span> 日本汇率每增长 1，汽车出口数量增加 3.654 万辆.</p>
<p>(3) 提出假设</p>
<p><span class="tex-math">H_0:b=0</span>，<span class="tex-math">H_1:b\ne0</span> <span class="tex-math tex-display">F=\frac{SSR/1}{SSE/(n-2)}=\frac{59179.84}{8933.76/8}=52.99&gt;F_{1,8}(0.05)=5.317.</span> 拒绝 <span class="tex-math">H_0</span>，模型显著.</p>
<p>(4) <span class="tex-math">\hat y_0=81.738+3.654\ast104.8=464.677</span>，</p>
<p><span class="tex-math">Se=\sqrt{\frac{SSE}{n-2}}=33.417</span>，</p>
<p>预测区间为 <span class="tex-math tex-display">\hat y_0\pm t_{0.025}(n-2)Se\sqrt{1+\frac1n+\frac{(x_0-\bar X)^2}{\sum(X_i-\bar X)^2}}</span> <span class="tex-math">[379.03,550.33]</span>.</p>
</dd>
</dl>
<p><strong>附录</strong>分布及分位数：<span class="tex-math">\Phi(3.46)=0.9997</span>，<span class="tex-math">\Phi(-2/\sqrt3)=0.124</span>，<span class="tex-math">\Phi(1.4)=0.92</span>，<span class="tex-math">u_{0.025}=1.960</span>，<span class="tex-math">u_{0.05}=1.645</span>，<span class="tex-math">t_{0.025}(13)=2.16</span>，<span class="tex-math">t_{14}(0.025)=2.145</span>，<span class="tex-math">t_{13}(0.05)=1.771</span>，<span class="tex-math">t_7(0.05)=1.89</span>，<span class="tex-math">t_7(0.025)=2.36</span>，<span class="tex-math">t_8(0.025)=2.306</span>，<span class="tex-math">t_9(0.025)=2.262</span></p>
</div>
