---
title: "2012 年秋季学期概率论与数理统计期末试卷及参考解答"
---

# 2012 年秋季学期概率论与数理统计期末试卷及参考解答

<div class="exam-links">

[试题](/math/probability-and-statistics/2012-fall-final) / [答案](/math/probability-and-statistics/2012-fall-final-answers) / **试题+答案** · [下载 PDF（99 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2012-fall-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2012-fall-final/2012-fall-final.tex)

</div>

## 一、判断选择题（每题 3 分，答题请写在试卷上）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">A,B,C</span> 是三个随机事件，则在下列不正确的是<span class="blank"></span>.</p>
<p>(A) <span class="tex-math">A\cup(B\cap C)=(A\cup B)\cap(A\cup C)</span></p>
<p>(B) <span class="tex-math">(A\cup B)\cap C=A\cup(B\cap C)</span></p>
<p>(C) <span class="tex-math">A\cap(B\cap C)=(A\cap B)\cap C</span></p>
<p>(D) <span class="tex-math">A\cap(\overline{B\cap C})=(A\cap\bar{B})\cup(A\cap\bar{C})</span></p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设事件 <span class="tex-math">A</span> 与自身独立，则 <span class="tex-math">A</span> 的概率为<span class="blank"></span>.</p>
<p>(A) 0(B) 1(C) 0 或 1(D) 1/2</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">f(x)</span> 和 <span class="tex-math">g(x)</span> 为两个概率密度函数，则下述还是密度函数的是<span class="blank"></span>.</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) <span class="tex-math">f(x)/g(x)</span></td>
<td style="text-align: left;">(B) <span class="tex-math">f(x)-g(x)</span></td>
</tr>
<tr>
<td style="text-align: left;">(C) <span class="tex-math">(f(x)+g(x))/2</span></td>
<td style="text-align: left;">(D) <span class="tex-math">(1+f(x))(1-g(x))</span></td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>随机变量 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 独立，<span class="tex-math">Y</span> 和 <span class="tex-math">Z</span> 独立，且都有期望方差，则必有<span class="blank"></span>.</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) <span class="tex-math">X</span> 和 <span class="tex-math">Z</span> 独立</td>
<td style="text-align: left;">(B) <span class="tex-math">X</span> 和 <span class="tex-math">Z</span> 不相关</td>
</tr>
<tr>
<td style="text-align: left;">(C) <span class="tex-math">X</span> 和 <span class="tex-math">Z</span> 相关</td>
<td style="text-align: left;">(D) <span class="tex-math">\mathrm{Cov}(X,Y)=0</span></td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">0&lt;P(B)&lt;1</span>，则 <span class="tex-math">P(A|B)=P(A|\bar{B})</span> 成立的充分必要条件是<span class="blank"></span>.</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) <span class="tex-math">P(AB)=P(A)P(B)</span></td>
<td style="text-align: left;">(B) <span class="tex-math">P(A+B)=P(A)+P(B)</span></td>
</tr>
<tr>
<td style="text-align: left;">(C) <span class="tex-math">P(A)=P(B)</span></td>
<td style="text-align: left;">(D) <span class="tex-math">P(A)=P(\bar{B})</span></td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">X_1,\ldots,X_n</span> 为来自均匀分布 <span class="tex-math">U(-\theta,\theta)</span> 的一组样本，<span class="tex-math">\theta</span> 为未知参数，则下述量为统计量的是<span class="blank"></span>.</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) <span class="tex-math">\bar{X}-\theta</span></td>
<td style="text-align: left;">(B) <span class="tex-math">\max\limits_{1\leq i\leq n}(X_i-\theta)-\min\limits_{1\leq i\leq n}(X_i-\theta)</span></td>
</tr>
<tr>
<td style="text-align: left;">(C) <span class="tex-math">\max\limits_{1\leq i\leq n}(X_i-\theta)</span></td>
<td style="text-align: left;">(D) <span class="tex-math">\min\limits_{1\leq i\leq n}(X_i-\theta)</span></td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>假设从两个独立的正态总体中各得到样本量为 10 的两组样本，若两个总体的方差相同，则使用两样本 <span class="tex-math">t</span> 检验时 <span class="tex-math">t</span> 分布的自由度为<span class="blank"></span>.</p>
<p>(A) 9(B) 10(C) 18(D) 20</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>当原假设 <span class="tex-math">H_0</span> 为真时，检验 <span class="tex-math">\phi</span> 有可能<span class="blank"></span>.</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) 犯一类错误</td>
<td style="text-align: left;">(B) 犯第二类错误</td>
</tr>
<tr>
<td style="text-align: left;">(C) 犯第一类或者第二类错误</td>
<td style="text-align: left;">(D) 同时犯第一类和第二类错误</td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>假设总体密度为 <span class="tex-math">f_\theta(x)</span>，其中 <span class="tex-math">\theta</span> 为参数. 若 <span class="tex-math">X</span> 为来自该总体的样本，则下述不正确的是<span class="blank"></span>.</p>
<p>(A) 固定 <span class="tex-math">x</span> 时 <span class="tex-math">f_\theta(x)</span> 为似然函数(B) 固定 <span class="tex-math">\theta</span> 时 <span class="tex-math">f_\theta(x)</span> 为似然函数</p>
<p>(C) 固定 <span class="tex-math">\theta</span> 时 <span class="tex-math">f_\theta(x)</span> 为密度函数(D) <span class="tex-math">f_\theta(x)</span> 衡量了不同 <span class="tex-math">\theta</span> 下观测到 <span class="tex-math">x</span> 的可能性大小</p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>假设总体 <span class="tex-math">X</span> 为取值 <span class="tex-math">0,1,2</span> 的离散型随机变量，且取各值的概率分别为 <span class="tex-math">P(X=0)=0.5</span>，<span class="tex-math">P(X=1)=p</span>，<span class="tex-math">P(X=2)=0.5-p</span>，其中 <span class="tex-math">0&lt;p&lt;0.5</span> 为参数. 则当使用拟合优度检验时，检验统计量的渐近卡方分布的自由度为<span class="blank"></span>.</p>
<p>(A) 3(B) 2(C) 1(D) 0</p>
<p><strong>【解答】</strong> C</p>
</dd>
</dl>
<dl class="exam-list">
<dt><span>二、</span></dt>
<dd>
<p>（15 分）设昆虫产卵数目服从参数为 1 的 Poisson 分布，而每个卵孵化为幼虫的概率为 <span class="tex-math">p</span>，各卵是否孵化相互独立，试求</p>
<p>（1）一个昆虫产生 <span class="tex-math">m</span> 个幼虫的概率。</p>
<p>（2）若已知某个昆虫产生了 <span class="tex-math">m</span> 个幼虫，求该昆虫产了 <span class="tex-math">n\,(n\geq m)</span> 个卵的概率。</p>
<p><strong>【解答】</strong> （1） <span class="tex-math tex-display">\begin{align*}
P(X=m)&amp;=\sum_{n=m}^{\infty}P(X=m|Y=n)P(Y=n)=\sum_{n=m}^{\infty}\binom{n}{m}p^mq^{n-m}\frac{1}{n!}\mathrm{e}^{-1}\\
&amp;=\frac{p^m}{m!}\mathrm{e}^{-p},\quad m=0,1,2,\ldots
\end{align*}</span></p>
<p>（2） <span class="tex-math tex-display">\begin{align*}
P(Y=n|X=m)&amp;=\frac{P(X=m|Y=n)P(Y=n)}{P(X=m)}\\
&amp;=\frac{q^{n-m}}{(n-m)!}\mathrm{e}^{-q},\quad n=m,m+1,\ldots
\end{align*}</span></p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（15 分）设随机变量 <span class="tex-math">X,Y</span> 相互独立，且 <span class="tex-math">X</span> 服从均匀分布 <span class="tex-math">U(-1,1)</span>，<span class="tex-math">Y</span> 服从均值为 <span class="tex-math">1/2</span> 的指数分布，则</p>
<p>（1）求随机变量 <span class="tex-math">Z=(X+1)Y</span> 和 <span class="tex-math">X</span> 的相关系数.</p>
<p>（2）求条件概率 <span class="tex-math">P(Z&gt;1|X=0)</span>.</p>
<p><strong>【解答】</strong> （1）由于 <span class="tex-math">EZX=E[X(X+1)]EY=1/6</span>，<span class="tex-math">Var(Z)=5/12</span>，因此 <span class="tex-math tex-display">\rho_{Z,X}=[EZX-EZ\cdot EX]\Big/\sqrt{Var(Z)Var(X)}=1/\sqrt{5}</span> 求随机变量 <span class="tex-math">Z=(X+1)Y</span> 的期望和方差.<span class="exam-note">（注：原参考解答此处混入一句未改写的设问）</span></p>
<p>（2）<span class="tex-math">P(Z&gt;1|X=0)=P(Y&gt;1)=\mathrm{e}^{-2}</span>.</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（15 分）当 PM2.5 值全天监测平均在 35 微克/立方米以内时，空气质量属于一级. 现观测到合肥市琥珀山庄过去 10 天的日平均 PM2.5 值分别为 28.24，31.48，33.85，39.34，37.78，30.21，29.92，31.21，30.17，37.84. 若假设琥珀山庄区域日均 PM2.5 值 <span class="tex-math">X</span> 服从正态分布，各天日均 PM2.5 值相互独立. 则</p>
<p>（1）试给出日均 PM2.5 值的 95% 置信上限.</p>
<p>（2）若感兴趣空气质量为一级的概率 <span class="tex-math">p=P(X\leq 35)</span>，试基于观测的日均数据给出 <span class="tex-math">p</span> 的极大似然估计.</p>
<p><strong>【解答】</strong> （1）由于 <span class="tex-math">\bar{x}=33.004</span>，<span class="tex-math">s=3.95</span>，在题设下易知日均 PM2.5 的 95% 置信上限为 <span class="tex-math">\bar{x}+\frac{S}{\sqrt{n}}t_{0.05}(n-1)</span>，带入样本值得到 35.5.</p>
<p>（2）<span class="tex-math">p=P(X\leq 35)=P\bigl(\frac{x-\mu}{\sigma}\leq\frac{35-\mu}{\sigma}\bigr)=\Phi\bigl(\frac{35-\mu}{\sigma}\bigr)</span>，而 <span class="tex-math">\bar{x}</span> 和 <span class="tex-math">\sqrt{(n-1)/ns^2}=\sqrt{9/10}\,s=3.75</span> 为 <span class="tex-math">\mu</span> 和 <span class="tex-math">\sigma</span> 的似然估计值，因此 <span class="tex-math">p</span> 的极大似然估计值为 <span class="tex-math">\hat{p}=\Phi\bigl(\frac{\bar{x}-\hat{\mu}}{\hat{\sigma}}\bigr)</span><span class="exam-errata">（勘误：分子应为 <span class="tex-math">35-\hat{\mu}</span>）</span><span class="tex-math">=\Phi(0.53)=0.70</span>.</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（15 分）设甲乙两家食用盐工厂生产的食盐每袋重量均服从正态分布（忽略重量不可取负值）. 现从这两家工厂产品中各随机抽出 10 件标称为 500 克的袋装食盐，分别测得抽出各袋食盐的重量（单位为克）为</p>
<p>甲厂：495，494，500，502，501，492，495，495，499，503；</p>
<p>乙厂：494，506，496，505，500，508，502，504，502，499.</p>
<p>试问甲乙两家工厂生产这种标称为 500 克的袋装盐重量上有无差异（<span class="tex-math">\alpha=0.05</span>）.</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">N(\mu_1,\sigma_1^2)</span> 和 <span class="tex-math">N(\mu_1,\sigma_1^2)</span><span class="exam-errata">（勘误：第二个分布应为 <span class="tex-math">N(\mu_2,\sigma_2^2)</span>）</span> 分别表示两家工厂袋装盐的重量分布</p>
<p>（1）考虑方差是否一致：对假设 <span class="tex-math">H_0:\sigma_1^2=\sigma_2^2\leftrightarrow H_1:\sigma_1^2\neq\sigma_2^2</span>，由检验统计量 <span class="tex-math">F=S_x^2/S_y^2=14.71/19.6=0.75&gt;F_{0.975}(9,9)=1/F_{0.025}(9,9)=1/4.03=0.25</span>，因此在 0.05 水平下不能拒绝零假设。</p>
<p>（2）考虑均值是否一致：考虑假设 <span class="tex-math">H_0:\mu_1=\mu_2\leftrightarrow H_1:\mu_1\neq\mu_2</span>，由 (1) 结果知可以使用两样本 <span class="tex-math">t</span> 检验，由检验统计量 <span class="tex-math">T=|\bar{x}-\bar{y}|\big/\sqrt{(s_x^2+s_y^2)/10}=2.16&gt;t_{0.025}(18)=2.10</span>，因此拒绝零假设。即在 0.05 水平下拒绝“两家工厂的袋装食盐平均重量一致”这一假设。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（10 分）为研究人们每天阅读电子书的时间 (T) 长短与购买实体书 (Y) 两者之间的关系，随机调查了 210 个人，结果如下</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"></th>
<th style="text-align: center;"><span class="tex-math">t&lt;1</span></th>
<th style="text-align: center;"><span class="tex-math">1&lt;t&lt;3</span></th>
<th style="text-align: center;"><span class="tex-math">t&gt;3</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">购买</td>
<td style="text-align: center;">12</td>
<td style="text-align: center;">70</td>
<td style="text-align: center;">20</td>
</tr>
<tr>
<td style="text-align: center;">不购买</td>
<td style="text-align: center;">40</td>
<td style="text-align: center;">28</td>
<td style="text-align: center;">40</td>
</tr>
</tbody>
</table>
</div>
<p>试在水平 <span class="tex-math">\alpha=0.05</span> 下判断每天阅读电子书的时间长短和购买实体书两者之间是否有关？阅读电子书的时间长短和购买实体书之间呈现何种特点？</p>
<p><strong>【解答】</strong> 假设每天阅读电子书时间长短与购买实体书之间无关，则由 Pearson 卡方检验有 <span class="tex-math">T=\sum\frac{(O-E)^2}{E}=39.60&gt;\chi_{0.05}(2)=5.99</span>，因此在 0.05 水平下拒绝“每天阅读电子书时间长短与购买实体书之间无关”这一假设。注意到在三类阅读时间下，购买实体书人的比例分别为 0.23，0.71 和 0.33，因此每天阅读电子书时间在 1 小时和 3 小时之间的人群购买实体书的比例最高，而当每天阅读电子书时间长于 3 小时后，购买实体书的人比例反而下降为 0.33.</p>
</dd>
</dl>
</div>
