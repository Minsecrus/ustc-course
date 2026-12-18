---
title: "2019 年秋季学期概率论与数理统计（A）期末试卷及参考解答"
---

# 2019 年秋季学期概率论与数理统计（A）期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/probability-and-statistics/2019-fall-final-a) / [答案](/math/probability-and-statistics/2019-fall-final-a-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/pdf/2019-fall-final-a-with-answers.pdf) · [⬇️ 下载 PDF（103 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2019-fall-final-a-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2019-fall-final-a/2019-fall-final-a.tex)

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
<p>设 <span class="tex-math">Z(t)=X+Yt</span>，其中 <span class="tex-math">X</span> 与 <span class="tex-math">Y</span> 相互独立，且都服从 <span class="tex-math">N(0,\sigma^2)</span>，则 <span class="tex-math">Z(t)</span> 与 <span class="tex-math">Z(s)\ (s&lt;t)</span> 的相关系数 <span class="tex-math">=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{1+ts}{\sqrt{(1+t^2)(1+s^2)}}</span>.</p>
</dd>
<dt><span>2</span></dt>
<dd>
<p>三人独立地去破译一份密码，已知各人能译出的概率分别为 <span class="tex-math">1/5</span>，<span class="tex-math">1/3</span>，<span class="tex-math">1/4</span>，则破译出密码的概率是<span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">3/5</span>.</p>
</dd>
<dt><span>3</span></dt>
<dd>
<p>设随机变量 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 都服从正态分布，且他们不相关，则<span class="blank"></span></p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) <span class="tex-math">X</span> 与 <span class="tex-math">Y</span> 一定独立</td>
<td style="text-align: left;">(B) <span class="tex-math">(X,Y)</span> 服从二元正态</td>
</tr>
<tr>
<td style="text-align: left;">(C) <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 未必独立</td>
<td style="text-align: left;">(D) <span class="tex-math">X+Y</span> 服从一维正态分布</td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> C.</p>
</dd>
<dt><span>4</span></dt>
<dd>
<p>设 <span class="tex-math">X_1,\dots,X_{16}</span> 服从正态分布 <span class="tex-math">N(\mu,0.16)</span>，检验问题 <span class="tex-math tex-display">H_0:\mu=0.5\leftrightarrow H_1:\mu&gt;0.5,</span> 显著水平为 0.05. 检验的拒绝域是<span class="blank"></span>，<span class="tex-math">\mu=0.65</span> 时犯第二类错误的概率为<span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\bar X&gt;0.6645</span>，<span class="tex-math">\Phi(0.145)</span>.</p>
</dd>
<dt><span>5</span></dt>
<dd>
<p>设 <span class="tex-math">X\sim N(\mu,\sigma^2)</span>，样本 <span class="tex-math">X_1,\cdots,X_n</span> 来自总体 <span class="tex-math">X</span> 的一组样本，<span class="tex-math">\overline{X}</span> 是样本均值，则 <span class="tex-math">c=</span><span class="blank"></span>时，<span class="tex-math">c(X_1+X_2+X_3-3\overline{X})^2</span> 为 <span class="tex-math">\sigma^2</span> 的无偏估计.</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{n}{3(n-3)}</span>.</p>
</dd>
<dt><span>6</span></dt>
<dd>
<p>总体参数 <span class="tex-math">\theta</span> 的置信水平为 95% 的置信区间是指<span class="blank"></span>.</p>
<p>(A) <span class="tex-math">\theta</span> 落在该区间的概率为 95% (B) <span class="tex-math">\theta</span> 落在该区间的概率为 5%</p>
<p>(C) 在用同样方法构造的多个区间中包含 <span class="tex-math">\theta</span> 的区间比例为 95%</p>
<p>(D) 在用同样方法构造的多个区间中包含 <span class="tex-math">\theta</span> 的区间比例为 5%</p>
<p><strong>【解答】</strong> C.</p>
</dd>
<dt><span>7</span></dt>
<dd>
<p>用一组有 30 个观测值的样本去估计模型 <span class="tex-math">y=a+bx+\epsilon</span>. 在 0.05 的显著性水平下对 <span class="tex-math">b</span> 的显著性作 <span class="tex-math">t</span> 检验，则 <span class="tex-math">b</span> 显著不为 0 的条件是其统计量 <span class="tex-math">T</span><span class="blank"></span>.</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) <span class="tex-math">T&gt;t_{29}(0.05)</span></td>
<td style="text-align: left;">(B) <span class="tex-math">|T|&gt;t_{29}(0.025)</span></td>
</tr>
<tr>
<td style="text-align: left;">(C) <span class="tex-math">T&gt;t_{28}(0.05)</span></td>
<td style="text-align: left;">(D) <span class="tex-math">|T|&gt;t_{28}(0.025)</span></td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> D.</p>
</dd>
<dt><span>8</span></dt>
<dd>
<p>设 <span class="tex-math">X_1,\dots,X_n</span> 为来自概率密度函数为 <span class="tex-math">f(x)=\theta x^{\theta-1}I(0&lt;x&lt;1)</span> 的总体的样本，<span class="tex-math">\theta</span> 未知，则 <span class="tex-math">U=e^{-1/\theta}</span> 的极大似然估计为<span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\exp\{\frac1n\sum\ln X_j\}</span>.</p>
</dd>
<dt><span>9</span></dt>
<dd>
<p>设总体 <span class="tex-math">X\sim N(\mu,\sigma^2)</span>，<span class="tex-math">\sigma^2</span> 未知，<span class="tex-math">x_1,\cdots,x_n</span> 为来自 <span class="tex-math">X</span> 的样本值，先对 <span class="tex-math">\mu</span> 进行假设检验。若在显著性水平 <span class="tex-math">\alpha=0.01</span> 下拒绝了 <span class="tex-math">H_0:\mu=\mu_0</span>，则当显著性水平改为 <span class="tex-math">\alpha=0.05</span> 时，下列结论正确的是</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) 必拒绝 <span class="tex-math">H_0</span></td>
<td style="text-align: left;">(B) 必接受 <span class="tex-math">H_0</span></td>
</tr>
<tr>
<td style="text-align: left;">(C) 第一类错误的概率变小</td>
<td style="text-align: left;">(D) 可能接受也可能拒绝 <span class="tex-math">H_0</span></td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> A.</p>
</dd>
</dl>
<dl class="exam-list">
<dt><span>二、</span></dt>
<dd>
<p>（12 分）某次考试共有 100 道选择题，每道题都是 4 选 1.</p>
<p>(1) 设某考生一点也不懂，完全靠蒙，求答对 20 题以上 40 题以下的概率是多少？</p>
<p>(2) 设另一考生平常模拟考试的正确率时（原文如此）85%，求他答对 90 题以上的概率有多大？</p>
<p><strong>【解答】</strong> (1) 令 <span class="tex-math">X_i=I(\text{第}\ i\ \text{题答对})</span>， <span class="tex-math tex-display">\begin{align*}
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
<p>（15 分）设 <span class="tex-math">X_1,\dots,X_n</span> 为来自均匀总体 <span class="tex-math">U(-\theta,\theta)</span> 的简单随机样本，</p>
<p>(1) 求 <span class="tex-math">\theta</span> 的矩估计 <span class="tex-math">\hat\theta_1</span> 和极大似然估计 <span class="tex-math">\hat\theta_2</span>；</p>
<p>(2) <span class="tex-math">\hat\theta_1</span> 和 <span class="tex-math">\hat\theta_2</span> 是否是无偏的？若否，请修正。</p>
<p>(3) 请问修正后的估计那个（原文如此）更有效？</p>
<p><strong>【解答】</strong> (1) 令 <span class="tex-math">Y_i=|X_i|</span>，则 <span class="tex-math">Y_i\sim U(0,\theta)</span>，<span class="tex-math">EY_i=\theta/2</span>.</p>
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
<p>（15 分）博尔特科维茨研究了从 1875 年到 1894 年 20 年间 14 个军团（共计 280 个军团）士兵被马踢死的人数记录如下：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">军团死亡人数</th>
<th style="text-align: center;">0</th>
<th style="text-align: center;">1</th>
<th style="text-align: center;">2</th>
<th style="text-align: center;">3</th>
<th style="text-align: center;">4</th>
<th style="text-align: center;"><span class="tex-math">\ge5</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">观察数</td>
<td style="text-align: center;">144</td>
<td style="text-align: center;">91</td>
<td style="text-align: center;">32</td>
<td style="text-align: center;">11</td>
<td style="text-align: center;">2</td>
<td style="text-align: center;">0</td>
</tr>
</tbody>
</table>
</div>
<p>博尔特科维茨推断这个每年每军团死亡数是服从 Poisson 分布.</p>
<p>(1) 求出 Poisson 分布的参数 <span class="tex-math">\lambda</span> 的极大似然估计.</p>
<p>(2) 试检验在水平 0.05 下博尔特科维茨的推断是否正确？</p>
<p><strong>【解答】</strong> (1) 令 <span class="tex-math">n_i</span> 为死亡人数为 <span class="tex-math">i</span> 的观察数，似然函数 <span class="tex-math">L=\prod_i(e^{-\lambda}\frac{\lambda^i}{i!})^{n_i}=C_1e^{-\lambda\sum_in_i}\lambda^{\sum_iin_i}</span>，</p>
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
<p>（13 分）做一下（原文如此）试验比较人对红光或绿光的反应时间（单位 s）. 随机抽取了 8 人做实验，结果如下：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">红光</th>
<th style="text-align: center;">0.30</th>
<th style="text-align: center;">0.23</th>
<th style="text-align: center;">0.41</th>
<th style="text-align: center;">0.53</th>
<th style="text-align: center;">0.24</th>
<th style="text-align: center;">0.36</th>
<th style="text-align: center;">0.38</th>
<th style="text-align: center;">0.51</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">绿光</td>
<td style="text-align: center;">0.43</td>
<td style="text-align: center;">0.32</td>
<td style="text-align: center;">0.58</td>
<td style="text-align: center;">0.46</td>
<td style="text-align: center;">0.27</td>
<td style="text-align: center;">0.41</td>
<td style="text-align: center;">0.38</td>
<td style="text-align: center;">0.61</td>
</tr>
</tbody>
</table>
</div>
<p>试问是否可以认为人对红光的反应比绿光快？（<span class="tex-math">\alpha=0.05</span>）</p>
<p><strong>【解答】</strong> 记红光反应时间为 <span class="tex-math">X_i</span>，绿光反应时间为 <span class="tex-math">Y_i</span>，<span class="tex-math">Z_i=X_i-Y_i</span>，</p>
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
<p>（15 分）考虑日本汇率与汽车出口数量的数据：（<span class="tex-math">X</span>：汇率（日元/美元），<span class="tex-math">Y</span>：数量（万辆））</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">年度</th>
<th style="text-align: center;">1986</th>
<th style="text-align: center;">1987</th>
<th style="text-align: center;">1988</th>
<th style="text-align: center;">1989</th>
<th style="text-align: center;">1990</th>
<th style="text-align: center;">1991</th>
<th style="text-align: center;">1992</th>
<th style="text-align: center;">1993</th>
<th style="text-align: center;">1994</th>
<th style="text-align: center;">1995</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">X</span></td>
<td style="text-align: center;">168</td>
<td style="text-align: center;">145</td>
<td style="text-align: center;">128</td>
<td style="text-align: center;">138</td>
<td style="text-align: center;">145</td>
<td style="text-align: center;">135</td>
<td style="text-align: center;">127</td>
<td style="text-align: center;">111</td>
<td style="text-align: center;">102</td>
<td style="text-align: center;">94</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">Y</span></td>
<td style="text-align: center;">661</td>
<td style="text-align: center;">631</td>
<td style="text-align: center;">610</td>
<td style="text-align: center;">588</td>
<td style="text-align: center;">583</td>
<td style="text-align: center;">575</td>
<td style="text-align: center;">567</td>
<td style="text-align: center;">502</td>
<td style="text-align: center;">446</td>
<td style="text-align: center;">379</td>
</tr>
</tbody>
</table>
</div>
<p>已知 <span class="tex-math">\sum X_i=1293</span>，<span class="tex-math">\sum Y_i=5542</span>，<span class="tex-math">\sum X_i^2=171617</span>，<span class="tex-math">\sum Y_i^2=3139490</span>，<span class="tex-math">\sum X_iY_i=732776</span>. 满足经典线性回归模型的假设（<span class="tex-math">\alpha=0.05</span>）.</p>
<p>(1) 求 <span class="tex-math">X</span> 与 <span class="tex-math">Y</span> 的样本相关系数.</p>
<p>(2) 求出一元线性回归方程，即求 <span class="tex-math">a</span> 和 <span class="tex-math">b</span> 的最小二乘估计. 试给出参数的经济意义.</p>
<p>(3) 检验回归模型的水平 <span class="tex-math">\alpha</span> 的显著性检验.</p>
<p>(4) 若 1996 年日元对美元是 104.8，预测当年的出口汽车数量和其 <span class="tex-math">1-\alpha</span> 的置信区间.</p>
<p><strong>【解答】</strong> (1) <span class="tex-math tex-display">r=\frac{n\sum xy-\sum x\sum y}{\sqrt{n\sum x^2-(\sum x)^2}\sqrt{n\sum y^2-(\sum y)^2}}=0.932.</span></p>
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
