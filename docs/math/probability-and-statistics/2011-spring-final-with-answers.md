---
title: "2011 年春季学期概率论与数理统计期末试卷及参考解答"
---

# 2011 年春季学期概率论与数理统计期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/probability-and-statistics/2011-spring-final) / [答案](/math/probability-and-statistics/2011-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/pdf/2011-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（88 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2011-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2011-spring-final/2011-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<div class="center">
<p>（考期：2011 年 6 月 4 日，闭卷，可用计算器）</p>
</div>
</div>

## 一、填空判断选择题。

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>设 <span class="tex-math">A,B,C</span> 是三个相互独立的随机事件，且 <span class="tex-math">0&lt;P(C)&lt;1</span>，则在下列给定的四对事件中，不相互独立的是<span class="blank"></span></p>
<p>(A) <span class="tex-math">\overline{A+B}</span> 和 <span class="tex-math">C</span>(B) <span class="tex-math">\overline{AC}</span> 和 <span class="tex-math">C</span>(C) <span class="tex-math">\overline{A-B}</span> 和 <span class="tex-math">\bar{C}</span>(D) <span class="tex-math">\overline{AB}</span> 和 <span class="tex-math">\bar{C}</span></p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>设 <span class="tex-math">A,B,C</span> 为三个事件，则下面的等式中正确的是<span class="blank"></span></p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) <span class="tex-math">A\cup B-B=A-B</span></td>
<td style="text-align: left;">(B) <span class="tex-math">(A-B)\cup B=A</span></td>
</tr>
<tr>
<td style="text-align: left;">(C) <span class="tex-math">(A\cup B)-C=A\cup(B-C)</span></td>
<td style="text-align: left;">(D) <span class="tex-math">A\cup B=(A\bar{B})\cup(\bar{A}B)</span></td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>设 <span class="tex-math">f(x)</span> 和 <span class="tex-math">g(x)</span> 为两个概率密度函数，则 <span class="tex-math">af(x)+bg(x)</span> 也是概率密度函数的充要条件为<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">a+b=1</span>，<span class="tex-math">af(x)+bg(x)\geq 0,\ \forall x</span></p>
</dd>
<dt><span>（4）</span></dt>
<dd>
<p>随机变量 <span class="tex-math">X</span> 与 <span class="tex-math">Y</span> 不相关，则必有<span class="blank"></span></p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) <span class="tex-math">Var(XY)=Var(X)Var(Y)</span></td>
<td style="text-align: left;">(B) <span class="tex-math">F(x,y)=F_X(x)F_Y(y)</span></td>
</tr>
<tr>
<td style="text-align: left;">(C) <span class="tex-math">X</span> 与 <span class="tex-math">Y</span> 相互独立</td>
<td style="text-align: left;">(D) <span class="tex-math">EXY=EX*EY</span></td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>（5）</span></dt>
<dd>
<p>设 <span class="tex-math">\hat{\theta}_n</span> 为未知参数 <span class="tex-math">\theta</span> 的一个估计量，如果设 <span class="tex-math">\lim\limits_{n\to\infty}E\bigl|\hat{\theta}_n-\theta\bigr|=0</span>，则 <span class="tex-math">\hat{\theta}_n</span> 为 <span class="tex-math">\theta</span> 的<span class="blank"></span></p>
<p>(A) 无偏估计(B) 有效估计(C) 相合估计(D) 渐进正态估计</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>（6）</span></dt>
<dd>
<p>在实验次数无穷大时，某个事件发生的频率就等于其发生的概率，该说法<span class="blank"></span></p>
<p>(A) 正确(B) 错误</p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>（7）</span></dt>
<dd>
<p>连续型随机变量就是取值为连续区间的随机变量，该说法<span class="blank"></span></p>
<p>(A) 正确(B) 错误</p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>（8）</span></dt>
<dd>
<p>设 <span class="tex-math">X_1,\cdots,X_n</span> iid <span class="tex-math">\sim N(\mu,1)</span>，考虑假设检验问题 <span class="tex-math">H_0:\mu=0\leftrightarrow H_1:\mu=1</span>，由 <span class="tex-math">\mu</span> 的极大似然估计可以得到一个水平 <span class="tex-math">\alpha</span> 检验法则为<span class="blank"></span>；该检验法则犯第 II 类错误的概率为<span class="blank"></span></p>
<p><strong>【解答】</strong> 当 <span class="tex-math">\bar{X}&gt;u_\alpha/\sqrt{n}</span> 时拒绝 <span class="tex-math">H_0</span>，否则不足以拒绝。<span class="tex-math">\Phi(u_\alpha-\sqrt{n})</span></p>
</dd>
<dt><span>（9）</span></dt>
<dd>
<p>设基于某组样本得到的总体均值 <span class="tex-math">\mu</span> 的 95% 置信区间为 <span class="tex-math">[0.234,1.03]</span>，则我们可以在显著性水平<span class="blank"></span>下<span class="blank"></span>（接受或拒绝）零假设 <span class="tex-math">H_0:\mu=0</span>。</p>
<p><strong>【解答】</strong> 0.05，拒绝</p>
</dd>
<dt><span>（10）</span></dt>
<dd>
<p>设某种产品的质量等级可以划分为“优”、“合格”和“不合格”，则使用拟合优度检验方法在检验生产此产品的三家工厂的产品没有差异这一假设时，检验统计量服从渐进卡方分布的自由度为<span class="blank"></span></p>
<p><strong>【解答】</strong> 4</p>
</dd>
</dl>
<dl class="exam-list">
<dt><span>二、</span></dt>
<dd>
<p>假设有 4 个罐子，其中第 <span class="tex-math">k</span> 个罐子里有 <span class="tex-math">k-1</span> 个红球和 <span class="tex-math">4-k</span> 个蓝球，<span class="tex-math">k=1,2,3,4</span>。现随机取出一个罐子，然后不放回地从中取两球，求：</p>
<p>（1）取出的两个球颜色不同的概率；</p>
<p>（2）若已知其中一个球为红球，则另外一个球也为红球的概率为多少？</p>
<p><strong>【解答】</strong> （1）<span class="tex-math">\dfrac14\Bigl[0+\dfrac23+\dfrac23+0\Bigr]=\dfrac13</span>；（2）<span class="tex-math">\dfrac12</span>。</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>设二维随机变量 <span class="tex-math">X,Y</span> 的联合概率密度函数为： <span class="tex-math tex-display">f(x,y)=\begin{cases}1, &amp; 0&lt;x&lt;1,\ 0&lt;y&lt;2x,\\ 0, &amp; \text{others}\end{cases}</span></p>
<p>（1）试求出 <span class="tex-math">X,Y</span> 的边际概率密度函数 <span class="tex-math">f_X(x)</span> 和 <span class="tex-math">f_Y(y)</span>；</p>
<p>（2）试求出 <span class="tex-math">Z=2X-Y</span> 的概率密度函数 <span class="tex-math">f_z(z)</span>；</p>
<p>（3）试求 <span class="tex-math">P\left(Y\leq\frac12\,\middle|\,X=\frac12\right)</span>。</p>
<p><strong>【解答】</strong> （1）<span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 的边际密度分别为，<span class="tex-math">f_X(x)=2xI(0&lt;x&lt;1)</span>，<span class="tex-math">f_Y(y)=\bigl[1-\frac{y}{2}\bigr]I(0&lt;y&lt;2)</span>。</p>
<p>（2）<span class="tex-math">f_Z(z)=\bigl[1-\frac{z}{2}\bigr]I(0&lt;z&lt;2)</span>。</p>
<p>（3）<span class="tex-math">1/2</span></p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>某种疾病的发病率为 0.005，现随机调查 1000 人，考虑事件 <span class="tex-math">A=</span>“在调查的人中发病人数在 3 至 7 个人”，试：</p>
<p>（1）使用 Possion（原文如此）逼近方法求 <span class="tex-math">P(A)</span>；</p>
<p>（2）使用中心极限定理求 <span class="tex-math">P(A)</span>。</p>
<p><strong>【解答】</strong> （1）<span class="tex-math">\sum\limits_{k=3}^{7}\dfrac{5^k}{k!}\mathrm{e}^{-5}=0.742</span></p>
<p>（2）<span class="tex-math">2\Phi\Bigl(\dfrac{2}{\sqrt{5\times 0.995}}\Bigr)-1=2\Phi(0.897)-1=0.63</span>。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>设样本 <span class="tex-math">Y_1,\cdots,Y_n</span> 相互独立，<span class="tex-math">Y_i\sim N(a_i\mu,\sigma^2)</span>，<span class="tex-math">i=1,\cdots,n</span>，其中 <span class="tex-math">a_1,\cdots,a_n</span> 为已知不全为零的常数。</p>
<p>（1）求 <span class="tex-math">\mu</span> 和 <span class="tex-math">\sigma^2</span> 的极大似然估计 <span class="tex-math">\hat{\mu}</span> 和 <span class="tex-math">\widehat{\sigma^2}</span>；</p>
<p>（2）<span class="tex-math">\hat{\mu}</span> 是否为 <span class="tex-math">\mu</span> 的无偏估计？</p>
<p>（3）<span class="tex-math">\widehat{\sigma^2}</span> 是否为 <span class="tex-math">\sigma^2</span> 的无偏估计？若是请加以证明，若不是请加以修正。</p>
<p><strong>【解答】</strong> （1）<span class="tex-math">\hat{\mu}=\dfrac{\sum_i a_iy_i}{\sum_i a_i^2}</span>，<span class="tex-math">\widehat{\sigma^2}=\dfrac1n\sum_i(y_i-a_i\hat{\mu})^2</span>。</p>
<p>（2）是无偏估计。</p>
<p>（3）不是无偏估计，由于 <span class="tex-math tex-display">\begin{align*}
E\widehat{\sigma^2}&amp;=\frac1n\sum_i E(y_i-a_i\hat{\mu})^2=\frac1n\sum_i E\bigl(y_i-a_i\mu+a_i(\mu-\hat{\mu})\bigr)^2\\
&amp;=\frac1n\Bigl[\sum_i E(y_i-a_i\mu)^2-\sum_i a_i^2E(\mu-\hat{\mu})^2\Bigr]=\frac1n\Bigl[\sum_i Var(y_i)-\sum_i a_i^2Var(\hat{\mu})\Bigr]=\frac{n-1}{n}\sigma^2.
\end{align*}</span> 从而可以修正为 <span class="tex-math">\overline{\sigma^2}=\dfrac{n}{n-1}\widehat{\sigma^2}</span>。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>为了了解甲乙两企业的职工工资水平，分别从两个企业各随机抽取若干名职工调查，的（原文如此）如下数据（单位：元）：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">甲企业</th>
<th style="text-align: center;">750</th>
<th style="text-align: center;">1060</th>
<th style="text-align: center;">750</th>
<th style="text-align: center;">1820</th>
<th style="text-align: center;">1140</th>
<th style="text-align: center;">1050</th>
<th style="text-align: center;">1000</th>
<th style="text-align: center;"></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">乙企业</td>
<td style="text-align: center;">1000</td>
<td style="text-align: center;">1900</td>
<td style="text-align: center;">900</td>
<td style="text-align: center;">1800</td>
<td style="text-align: center;">1200</td>
<td style="text-align: center;">1700</td>
<td style="text-align: center;">1950</td>
<td style="text-align: center;">1200</td>
</tr>
</tbody>
</table>
</div>
<p>假设两个企业的工资分别服从正态分布，且总体独立而均值方差未知。试根据以上数据判断：</p>
<p>（1）两企业职工工资的方差是否相等（<span class="tex-math">\alpha=0.05</span>）</p>
<p>（2）甲企业职工平均工资是否低于乙企业职工平均工资（<span class="tex-math">\alpha=0.05</span>）</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">X_i,Y_j</span> 分别为甲企业和乙企业的样本，则由 <span class="tex-math">\bar{X}=1081.429</span>，<span class="tex-math">S_X^2=129447.6</span>，<span class="tex-math">\bar{Y}=1456.25</span>，<span class="tex-math">S_Y^2=181026.8</span>，有</p>
<p>（1）假设可以表述为 <span class="tex-math">H_0:\sigma_1^2=\sigma_2^2\leftrightarrow H_1:\sigma_1^2\neq\sigma_2^2</span>。检验统计量 <span class="tex-math">0.175=F_{0.975}(6,7)&lt;T=\dfrac{S_X^2}{S_Y^2}=0.7151&lt;F_{0.025}(6,7)=5.119</span>，故没有足够的理由认为两家企业工人工资方差不同。</p>
<p>（2）由 (1) 的结果，可以认为两组样本方差是相同的，故对假设 <span class="tex-math">H_0:\mu_1\geq\mu_2\leftrightarrow H_1:\mu_1&lt;\mu_2</span>，检验统计量 <span class="tex-math tex-display">T=\frac{\bar{X}-\bar{Y}}{\sqrt{\frac{15}{728}\bigl(6S_X^2+7S_Y^2\bigr)}}=-1.8265&lt;t_{0.05}(13)=1.771\text{（原文如此）}</span> 所以拒绝零假设，故有充足的理由认为甲企业的平均工资低于乙企业的平均工资。</p>
</dd>
</dl>
</div>
