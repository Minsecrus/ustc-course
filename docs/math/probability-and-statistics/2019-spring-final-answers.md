---
title: "2019 年春季学期概率论与数理统计期末试卷参考解答"
---

# 2019 年春季学期概率论与数理统计期末试卷参考解答

<div class="exam-links">

阅读：[试题](/math/probability-and-statistics/2019-spring-final) / **答案** / [试题+答案](/math/probability-and-statistics/2019-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/pdf/2019-spring-final-answers.pdf) · [⬇️ 下载 PDF（88 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2019-spring-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2019-spring-final/2019-spring-final.tex)

</div>

## 一、简答（写出简要步骤，40分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">X</span> 表示随机抽取一件产品为次品的事件，<span class="tex-math">A</span> 和 <span class="tex-math">B</span> 分别表示产品是由甲，乙工厂生产的事件，则 <span class="tex-math">P(A)=0.6</span>，<span class="tex-math">P(B)=0.4</span>，<span class="tex-math">P(X|A)=0.01</span>，<span class="tex-math">P(X|B)=0.02</span>. 于是有 <span class="tex-math tex-display">P(X)=P(X|A)P(A)+P(X|B)P(B)=0.014.</span> 那么随机抽取一件，发现是次品，而该次品是 <span class="tex-math">A</span> 厂生产的概率是： <span class="tex-math tex-display">P(A|X)=\frac{P(X|A)P(A)}{P(X)}=\frac{3}{7}.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>二月份该公司有 <span class="tex-math">k</span> 个索赔成功的概率是： <span class="tex-math tex-display">\sum_{n=k}^{\infty}\frac{\lambda^n\mathrm{e}^{-\lambda}}{n!}C_n^k p^k(1-p)^{n-k}=\frac{(\lambda p)^k\mathrm{e}^{-\lambda p}}{k!}.</span> 若该月份有 <span class="tex-math">k</span> 个索赔成功，则它受理了 <span class="tex-math">m\ (m\ge k)</span> 个索赔事件的概率是： <span class="tex-math tex-display">\frac{C_m^k p^k(1-p)^{m-k}\frac{\lambda^m\mathrm{e}^{-\lambda}}{m!}}{\sum_{n=k}^{\infty}\frac{\lambda^n\mathrm{e}^{-\lambda}}{n!}C_n^k p^k(1-p)^{n-k}}
=\frac{(\lambda(1-p))^{m-k}\mathrm{e}^{-(\lambda(1-p))}}{(m-k)!}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>由犯第一类错误和犯第二类错误的定义可知，犯第一类错误的概率为 <span class="tex-math tex-display">P(X&gt;1/2|\theta=5)=\int_{1/2}^{1}(1+5)x^5\,\mathrm{d}x=1-\frac{1}{2^6}=0.984375;</span> 犯第二类错误的概率为 <span class="tex-math tex-display">P(X&lt;1/2|\theta=3)=\int_{0}^{1/2}(1+3)x^3\,\mathrm{d}x=\frac{1}{2^4}=0.0625.</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">\mu</span> 的置信水平为 0.95 的置信区间为 <span class="tex-math">[\bar{x}-u_{0.025}/\sqrt{n},\ \bar{x}+u_{0.025}/\sqrt{n}]</span>，即 <span class="tex-math tex-display">\Bigl[40-\frac{1.96}{4},\ 40+\frac{1.96}{4}\Bigr]=[39.51,\ 40.49].</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math tex-display">E\left(\frac{X_1}{\sum_{i=1}^{n}X_i}\right)=\frac{1}{n}.</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设发生故障的设备数为 <span class="tex-math">X</span> 和维修工人人数为 <span class="tex-math">k</span>，则 <span class="tex-math">X\sim B(300,0.01)</span>，由题意可知 <span class="tex-math tex-display">P(X\le k)=\sum_{i=0}^{k}C_{300}^{i}\,0.01^{i}\,0.99^{300-i}\ge 0.99</span> 由泊松分布近似可知 <span class="tex-math tex-display">P(X\le k)\approx\sum_{i=0}^{k}\frac{3^i}{i!}\mathrm{e}^{-3}\ge 0.99</span> 计算可知，<span class="tex-math">k=8</span>，至少需配备 8 工人，才能保证设备发生故障但不能及时维修的概率小于 0.01.</p>
<p>注：此题也可以用正态分布近似计算 <span class="tex-math">k=8</span>。</p>
</dd>
</dl>
</div>

## 二、（20分）

<div class="exam-body" v-pre>
<p>(1) <span class="tex-math">(\xi,\eta)</span> 的联合密度为 <span class="tex-math">p(x,y)=2</span>，<span class="tex-math">0&lt;x\le y&lt;1</span>；<span class="tex-math">p(x,y)=0</span>，其它.</p>
<p>(2) <span class="tex-math">\xi</span> 的边缘密度 <span class="tex-math">p_1(x)=\int_x^1 2\,\mathrm{d}y=2(1-x)</span>，<span class="tex-math">0&lt;x&lt;1</span>； <span class="tex-math">\eta</span> 的边缘密度 <span class="tex-math">p_2(y)=\int_0^y 2\,\mathrm{d}x=2y</span>，<span class="tex-math">0&lt;y&lt;1</span>.</p>
<p>(3) 当 <span class="tex-math">0&lt;y&lt;1</span> 时，条件密度 <span class="tex-math">p(x|\eta=y)=\frac{p(x,y)}{p_2(y)}=\frac{1}{y}</span>，<span class="tex-math">0&lt;x\le y</span>.</p>
<p>(4) <span class="tex-math">E(\xi|\eta=y)=\int_0^y x\,p(x|\eta=y)\,\mathrm{d}x=\int_0^y\frac{x}{y}\,\mathrm{d}x=\frac{y}{2}</span>.</p>
</div>

## 三、（15分）

<div class="exam-body" v-pre>
<p>(1) 由 <span class="tex-math">E(X)=0\times\frac{\theta}{4}+1\times(1-\theta)+2\times\frac{3\theta}{4}=1+\frac{\theta}{2}</span> 可得， <span class="tex-math tex-display">\hat\theta_1=2(\bar{X}-1),</span> 其中 <span class="tex-math">\bar{X}</span> 是样本均值. 代入观测数据可知，<span class="tex-math">\hat\theta_1=0.66</span>.</p>
<p>令 <span class="tex-math">n_i</span> 表示样本中取值为 <span class="tex-math">i</span> 的个数，<span class="tex-math">i=0,1,2</span>，则样本量 <span class="tex-math">n=n_0+n_1+n_2</span>. 那么似然函数为 <span class="tex-math tex-display">L(\theta)=\left(\frac{\theta}{4}\right)^{n_0}(1-\theta)^{n_1}\left(\frac{3\theta}{4}\right)^{n_2}.</span> 于是，解方程 <span class="tex-math tex-display">\frac{\partial\log(L(\theta))}{\partial\theta}=\frac{n_0}{\theta}-\frac{n_1}{1-\theta}+\frac{n_2}{\theta}=0,</span> 得到 <span class="tex-math tex-display">\hat\theta_2=\frac{n-n_1}{n}.</span> 代入观测数据可知，<span class="tex-math">\hat\theta_2=0.67</span>.</p>
<p>(2) <span class="tex-math">E(\hat\theta_1)=E(2(\bar{X}-1))=2(E(\bar{X})-1)=2(E(X)-1)=\theta</span>，由此可知 <span class="tex-math">\hat\theta_1</span> 是 <span class="tex-math">\theta</span> 的无偏估计. <span class="tex-math">E(\hat\theta_2)=E(\frac{n-n_1}{n})=\frac{n-E(n_1)}{n}=\frac{n-n(1-\theta)}{n}=\theta</span>，所以 <span class="tex-math">\hat\theta_2</span> 也是 <span class="tex-math">\theta</span> 的无偏估计.</p>
<p>(3) <span class="tex-math">E(X^2)=0\times\frac{\theta}{4}+1\times(1-\theta)+4\times\frac{3\theta}{4}=1+2\theta</span>，则 <span class="tex-math">Var(X)=E(X^2)-(E(X))^2=1+2\theta-(1+\frac{\theta}{2})^2=\theta-\frac{\theta^2}{4}</span>. 因此， <span class="tex-math tex-display">Var(\hat\theta_1)=Var(2(\bar{X}-1))=4Var(\bar{X})=4Var(X)/n=\frac{4\theta-\theta^2}{n}.</span> 很容易算出 <span class="tex-math">Var(n_1)=n(1-\theta)\theta</span>，则 <span class="tex-math tex-display">Var(\hat\theta_2)=Var\Bigl(\frac{n-n_1}{n}\Bigr)=\frac{Var(n_1)}{n^2}=\frac{\theta-\theta^2}{n}.</span> 因为 <span class="tex-math">Var(\hat\theta_2)&lt;Var(\hat\theta_1)</span>，所以估计 <span class="tex-math">\hat\theta_2</span> 比 <span class="tex-math">\hat\theta_1</span> 更有效.</p>
</div>

## 四、（10分）

<div class="exam-body" v-pre>
<p>设原假设为：作品《理智与情感》，《爱玛》以及《劝导》之间在选择常用词比例没有差异. 在原假设下，《理智与情感》，《爱玛》以及《劝导》选择常用词比例的期望值为 那么，检验统计量为，</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">单词</th>
<th style="text-align: center;">理智与情感</th>
<th style="text-align: center;">爱玛</th>
<th style="text-align: center;">劝导</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">a</td>
<td style="text-align: center;">159.32368</td>
<td style="text-align: center;">190.33299</td>
<td style="text-align: center;">167.34333</td>
</tr>
<tr>
<td style="text-align: center;">an</td>
<td style="text-align: center;">28.04343</td>
<td style="text-align: center;">33.50155</td>
<td style="text-align: center;">29.45502</td>
</tr>
<tr>
<td style="text-align: center;">this</td>
<td style="text-align: center;">31.12513</td>
<td style="text-align: center;">37.18304</td>
<td style="text-align: center;">32.69183</td>
</tr>
<tr>
<td style="text-align: center;">that</td>
<td style="text-align: center;">79.50776</td>
<td style="text-align: center;">94.98242</td>
<td style="text-align: center;">83.50982</td>
</tr>
</tbody>
</table>
</div>
<p><span class="tex-math tex-display">T=\sum_{i=1}^{2}\sum_{j=1}^{3}\frac{(n_{ij}-E(n_{ij}))^2}{E(n_{ij})}=19.722,</span> （求和上限 2 原文如此）自由度为 6. 由于 <span class="tex-math">T&gt;\chi^2_{0.05}(6)=12.591</span>，则拒绝原假设，即作品《理智与情感》，《爱玛》以及《劝导》之间在选择常用词比例有显著差异.</p>
</div>

## 五、（15分）

<div class="exam-body" v-pre>
<p>分别用 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 表示甲和乙两处矿石的含灰率，且由题意知 <span class="tex-math">X\sim N(\mu_1,\sigma_1^2)</span>，<span class="tex-math">Y\sim N(\mu_2,\sigma_2^2)</span>. 利用数据可得，<span class="tex-math">\hat\mu_1=16</span>，<span class="tex-math">\hat\mu_2=19</span>，<span class="tex-math">\hat\sigma_1^2=5.6</span> 和 <span class="tex-math">\hat\sigma_2^2=4</span>.</p>
<p>(1) 假设检验问题为：<span class="tex-math">H_0:\sigma_1^2=\sigma_2^2\longleftrightarrow H_1:\sigma_1^2\ne\sigma_2^2</span>. <span class="tex-math">F</span> 检验统计量为 <span class="tex-math tex-display">F=\frac{\hat\sigma_1^2}{\hat\sigma_2^2}=1.4,</span> 自由度为 <span class="tex-math">(5,5)</span>. 因为 <span class="tex-math">F_{0.025}(5,5)=7.146</span> 和 <span class="tex-math">F_{0.975}(5,5)=1/F_{0.025}(5,5)=0.140</span>，所以 <span class="tex-math">F_{0.975}(5,5)&lt;F&lt;F_{0.025}(5,5)</span>，则接受原假设，即甲和乙两处矿石的含灰率的方差相等.</p>
<p>(2) 假设检验问题为：<span class="tex-math">H_0:\mu_1=\mu_2\longleftrightarrow H_1:\mu_1&lt;\mu_2</span>. 记 <span class="tex-math">S_w^2=(5\hat\sigma_1^2+5\hat\sigma_2^2)/10=4.8</span>，两样本 <span class="tex-math">t</span> 检验统计量为 <span class="tex-math tex-display">T=\frac{\hat\mu_1-\hat\mu_2}{S_w\sqrt{1/6+1/6}}=-2.3717,</span> 自由度为 10. 因为 <span class="tex-math">t_{0.05}(10)=1.812</span>，所以 <span class="tex-math">T&lt;-t_{0.05}(10)</span>，则拒绝原假设，即乙处矿石含灰率的平均量显著地高于甲处矿石含灰率的平均量.</p>
</div>

## 附录

<div class="exam-body" v-pre>
<p>分位数：<span class="tex-math">u_{0.025}=1.960</span>，<span class="tex-math">u_{0.05}=1.645</span>，<span class="tex-math">t_{0.025}(10)=2.228</span>，<span class="tex-math">t_{0.05}(10)=1.812</span>，<span class="tex-math">t_{0.025}(11)=2.201</span>，<span class="tex-math">t_{0.05}(11)=1.796</span>，<span class="tex-math">t_{0.025}(12)=2.178</span>，<span class="tex-math">t_{0.05}(12)=1.782</span>，<span class="tex-math">\chi^2_{0.05}(1)=3.841</span>，<span class="tex-math">\chi^2_{0.05}(2)=5.991</span>，<span class="tex-math">\chi^2_{0.05}(6)=12.591</span>，<span class="tex-math">F_{0.05}(5,5)=5.050</span>，<span class="tex-math">F_{0.025}(5,5)=7.146</span>，<span class="tex-math">F_{0.05}(6,6)=4.284</span>，<span class="tex-math">F_{0.025}(6,6)=5.820</span>.</p>
</div>
