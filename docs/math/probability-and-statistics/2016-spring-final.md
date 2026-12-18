---
title: "2016 年春季学期概率论与数理统计期末试卷"
---

# 2016 年春季学期概率论与数理统计期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/pdf/2016-spring-final.pdf) · [⬇️ 下载 PDF（85 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2016-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2016-spring-final/2016-spring-final.tex)

</div>

## 一、（10 分）判断题，答案可以直接写在试卷上。

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>若事件 <span class="tex-math">A</span> 和 <span class="tex-math">B</span> 满足 <span class="tex-math">\mathrm{P}(A\,|\,\overline{B})=\mathrm{P}(A)</span>，则 <span class="tex-math">A</span> 和 <span class="tex-math">B</span> 相互独立。（）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>一维连续型随机变量的分布函数是 <span class="tex-math">(-\infty,\infty)</span> 上的连续函数。（）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>若一个参数 <span class="tex-math">\theta</span> 的某个估计量 <span class="tex-math">\hat\theta</span> 的值刚好等于 <span class="tex-math">\theta</span>，则 <span class="tex-math">\hat\theta</span> 为 <span class="tex-math">\theta</span> 的一个无偏估计。（）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>在假设检验中所遵循的原则是哪个假设成立的概率大就接受哪个假设。（）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>在假设检验中接受原假设则一定不会犯第一类错误。（）</p>
</dd>
</dl>
</div>

## 二、（20 分）填空题或单选题，答案可以直接写在试卷上。

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（4 分）主人要外出，委托邻居给花园的花浇水。若不浇水，则花死去的概率为 <span class="tex-math">0.8</span>；若浇水，则花死去的概率为 <span class="tex-math">0.2</span>。假设有 <span class="tex-math">0.9</span> 的把握确定邻居会记得浇水。那么，主人回来时花还活着的概率为<span class="blank"></span>；若主人回来花已死，则邻居忘记浇水的概率为<span class="blank"></span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（3 分）设 <span class="tex-math">X</span> 服从参数为 <span class="tex-math">\lambda</span> 的 Poisson 分布。若已知 <span class="tex-math">\mathrm{E}[(X-1)(X-2)]=1</span>，则 <span class="tex-math">\lambda=</span><span class="blank"></span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（3 分）设随机向量 <span class="tex-math">(X,Y)</span> 的联合分布函数为 <span class="tex-math tex-display">F(x,y)=\begin{cases}
1-\mathrm{e}^{-\frac{x}{2}}-\mathrm{e}^{-\frac{y}{2}}+\mathrm{e}^{-\frac{x+y}{2}}, &amp; x,y&gt;0;\\
0, &amp; \text{其它}.
\end{cases}</span> 那么 <span class="tex-math">X</span> 与 <span class="tex-math">Y</span> 是否相互独立？<span class="blank"></span>（填“是”或“否”）。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（3 分）设随机变量 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 的方差分别是 <span class="tex-math">4</span> 和 <span class="tex-math">9</span>，且它们的相关系数为 <span class="tex-math">-0.5</span>，则 <span class="tex-math">X-Y</span> 的方差为<span class="blank"></span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（3 分）设随机变量 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 均服从标准正态分布，则（）。</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) <span class="tex-math">X+Y</span> 服从正态分布</td>
<td style="text-align: left;">(B) <span class="tex-math">X^2+Y^2</span> 服从 <span class="tex-math">\chi^2</span> 分布</td>
</tr>
<tr>
<td style="text-align: left;">(C) <span class="tex-math">X^2/Y^2</span> 服从 <span class="tex-math">F</span> 分布</td>
<td style="text-align: left;">(D) <span class="tex-math">X^2</span> 和 <span class="tex-math">Y^2</span> 服从 <span class="tex-math">\chi^2</span> 分布</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（4 分）设总体 <span class="tex-math">X</span> 的分布函数为 <span class="tex-math tex-display">F(x)=\begin{cases}
1-x^{-\beta}, &amp; x&gt;1;\\
0, &amp; x\leq 1,
\end{cases}</span> 其中 <span class="tex-math">\beta&gt;1</span> 为未知参数，且 <span class="tex-math">X_1,X_2,\cdots,X_n</span> 是来自总体 <span class="tex-math">X</span> 的一组简单随机样本，样本均值为 <span class="tex-math">\overline{X}</span>。那么，参数 <span class="tex-math">\beta</span> 的矩估计量和极大似然估计量分别是<span class="blank"></span>和<span class="blank"></span>。</p>
</dd>
</dl>
<dl class="exam-list">
<dt><span>三、</span></dt>
<dd>
<p>（18 分）设 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 分别表示两只不同型号的灯泡的寿命，<span class="tex-math">X</span> 服从参数为 <span class="tex-math">\lambda</span> 的指数分布，<span class="tex-math">Y</span> 服从参数为 <span class="tex-math">\mu</span> 的指数分布，且它们相互独立。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求先失效的那只灯泡的寿命（即 <span class="tex-math">Z=\min\{X,Y\}</span>）的分布。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求 <span class="tex-math">U=X/Y</span> 的概率密度函数。</p>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（16 分）某人寿保险公司推出一项团购活动，每个参保人在年初付 <span class="tex-math">150</span> 元保险费，而在该年死亡时家属可从公司获得 <span class="tex-math">5</span> 万元赔偿金。假设有 <span class="tex-math">1</span> 万名几乎同龄和同阶层的人参加该保险，且已知该类人群在一年内死亡的概率是 <span class="tex-math">0.002</span>。利用中心极限定理求在此项业务中，</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>保险公司亏本的概率是多少？</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>保险公司获得的毛利润不少于 <span class="tex-math">50</span> 万的概率是多少？</p>
</dd>
</dl>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（16 分）设总体 <span class="tex-math">X</span> 的期望为 <span class="tex-math">\mu</span>，方差为 <span class="tex-math">\sigma^2</span>。分别抽取容量为 <span class="tex-math">n_1</span> 和 <span class="tex-math">n_2</span> 的两个独立样本，样本均值依次为 <span class="tex-math">\overline{X}_1</span> 和 <span class="tex-math">\overline{X}_2</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>证明：对满足 <span class="tex-math">a+b=1</span> 的任意常数 <span class="tex-math">a</span> 和 <span class="tex-math">b</span>，统计量 <span class="tex-math">Y=a\overline{X}_1+b\overline{X}_2</span> 均为 <span class="tex-math">\mu</span> 的无偏估计。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>试确定 <span class="tex-math">a</span> 和 <span class="tex-math">b</span> 的值使得上述估计量 <span class="tex-math">Y</span> 最有效。</p>
</dd>
</dl>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（20 分）热处理车间工人为提高振动板的硬度，对淬火温度进行试验，在两种淬火温度 A 与 B 中分别测得硬度如下：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">温度 A</th>
<th style="text-align: center;">85.6</th>
<th style="text-align: center;">85.9</th>
<th style="text-align: center;">85.9</th>
<th style="text-align: center;">85.7</th>
<th style="text-align: center;">85.8</th>
<th style="text-align: center;">85.7</th>
<th style="text-align: center;">86.0</th>
<th style="text-align: center;">85.5</th>
<th style="text-align: center;">85.4</th>
<th style="text-align: center;">85.5</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">温度 B</td>
<td style="text-align: center;">86.2</td>
<td style="text-align: center;">85.7</td>
<td style="text-align: center;">86.5</td>
<td style="text-align: center;">86.0</td>
<td style="text-align: center;">85.7</td>
<td style="text-align: center;">85.8</td>
<td style="text-align: center;">86.3</td>
<td style="text-align: center;">86.0</td>
<td style="text-align: center;">86.0</td>
<td style="text-align: center;">85.8</td>
</tr>
</tbody>
</table>
</div>
<p>设振动板的硬度服从正态分布，利用假设检验的知识判断淬火温度的改变是否对振动板的硬度具有显著性影响（显著性水平取 <span class="tex-math">\alpha=0.05</span>）。</p>
</dd>
</dl>
</div>

## 附录

<div class="exam-body" v-pre>
<p><span class="tex-math">u_{0.025}=1.960</span>，<span class="tex-math">u_{0.05}=1.645</span>，<span class="tex-math">\Phi(2.24)=0.9874</span></p>
<p><span class="tex-math">F_{10,10}(0.025)=3.72</span>，<span class="tex-math">F_{9,9}(0.025)=4.03</span>，<span class="tex-math">F_{10,10}(0.05)=2.98</span>，<span class="tex-math">F_{9,9}(0.05)=3.18</span>，</p>
<p><span class="tex-math">t_{20}(0.025)=2.086</span>，<span class="tex-math">t_{19}(0.025)=2.093</span>，<span class="tex-math">t_{18}(0.025)=2.101</span>。</p>
</div>
