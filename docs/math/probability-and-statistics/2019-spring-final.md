---
title: "2019 年春季学期概率论与数理统计期末试卷"
---

# 2019 年春季学期概率论与数理统计期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/probability-and-statistics/2019-spring-final-answers) / [试题+答案](/math/probability-and-statistics/2019-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/pdf/2019-spring-final.pdf) · [⬇️ 下载 PDF（84 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2019-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2019-spring-final/2019-spring-final.tex)

</div>

## 一、简答（写出简要步骤，40分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（6分）设一批电子产品由甲和乙两工厂共同生产，其中甲，乙两工厂生产的份额分别为 60% 和 40%。根据经验可知甲，乙两工厂生产该产品的次品率分别为 1% 和 2%，现从这批产品中随机抽取一件，发现是次品，则该次品是甲厂生产的概率是多少？</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（6分）设某保险公司每个月受理的索赔事件个数服从参数为 <span class="tex-math">\lambda</span> 的 Poisson 分布，而每个索赔成功的概率为 <span class="tex-math">p</span>，且各个索赔彼此之间没有关系。二月份该公司有 <span class="tex-math">k</span> 个索赔成功的概率是多少？若该月份有 <span class="tex-math">k</span> 个索赔成功，则它受理了 <span class="tex-math">m\ (m\ge k)</span> 个索赔事件的概率是多少？</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（6分）设 <span class="tex-math">X</span> 的概率密度函数为 <span class="tex-math">f(x)=(1+\theta)x^{\theta}</span>，<span class="tex-math">0&lt;x&lt;1</span>. 现考虑假设检验问题 <span class="tex-math">H_0:\theta=5\leftrightarrow H_1:\theta=3</span>. 该检验的否定域为 <span class="tex-math">X&gt;1/2</span>，则犯第一类错误的概率和第二类错误的概率分别为多少？</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（6分）已知一批零件的长度 <span class="tex-math">X</span>（单位：cm）服从正态分布 <span class="tex-math">N(\mu,1)</span>，从中随机抽取 16 个零件，得到长度的平均值为 40 cm，试求 <span class="tex-math">\mu</span> 的置信水平为 0.95 的置信区间？</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（8分）设 <span class="tex-math">X_1,\dots,X_n</span> 是来自总体 <span class="tex-math">X</span> 的独立同分布样本，且都只取正值，试求数学期望： <span class="tex-math tex-display">E\left(\frac{X_1}{\sum_{i=1}^{n}X_i}\right).</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（8分）某工厂为了保证设备正常工作，需配备适量的维修工人（工人配备多了就浪费，配备少了又要影响生产），现有同类型设备 300 台，各台工作是相互独立的，发生故障的概率都是 0.01. 在通常情况下一台设备的故障可由一个人来处理（我们也只考虑这种情况），问至少需配备多少工人，才能保证设备发生故障但不能及时维修的概率小于 0.01？</p>
</dd>
</dl>
</div>

## 二、（20分）

<div class="exam-body" v-pre>
<p>设随机向量 <span class="tex-math">(\xi,\eta)</span> 服从区域 <span class="tex-math">D</span> 上的均匀分布，其中 <span class="tex-math">D</span> 是由直线 <span class="tex-math">y=x</span>，<span class="tex-math">x=0</span>，<span class="tex-math">y=1</span> 所围成的区域. 试求：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">(\xi,\eta)</span> 的联合密度 <span class="tex-math">p(x,y)</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">(\xi,\eta)</span> 的边缘密度 <span class="tex-math">p_1(x)</span> 和 <span class="tex-math">p_2(y)</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>条件密度 <span class="tex-math">p(x|\eta=y)</span>；</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">E(\xi|\eta=y)</span>.</p>
</dd>
</dl>
</div>

## 三、（15分）

<div class="exam-body" v-pre>
<p>设总体 <span class="tex-math">X</span> 的概率分布如下表，其中 <span class="tex-math">0&lt;\theta&lt;1</span> 为未知参数. 现从此总体中随机抽取 100 个样本，发现有 17 个样本取值为 0，33 个样本取值为 1，50 个样本取值为 2.</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">X</span></th>
<th style="text-align: center;">0</th>
<th style="text-align: center;">1</th>
<th style="text-align: center;">2</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">P</span></td>
<td style="text-align: center;"><span class="tex-math">\frac{\theta}{4}</span></td>
<td style="text-align: center;"><span class="tex-math">1-\theta</span></td>
<td style="text-align: center;"><span class="tex-math">\frac{3\theta}{4}</span></td>
</tr>
</tbody>
</table>
</div>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">\theta</span> 的矩估计 <span class="tex-math">\hat\theta_1</span> 和极大似然估计 <span class="tex-math">\hat\theta_2</span>；并分别计算相应的估计值。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\hat\theta_1</span> 和 <span class="tex-math">\hat\theta_2</span> 是否是无偏的？若否，请修正。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>请问修正后的估计那个（原文如此）更有效？</p>
</dd>
</dl>
</div>

## 四、（10分）

<div class="exam-body" v-pre>
<p>简<span class="tex-math">\cdot</span>奥斯汀（1775 - 1817），英国女作家，作品有：《理智与情感》，《傲慢与偏见》，《爱玛》等，在其身后，她的哥哥亨利主持了遗作《劝导》和《诺桑觉寺》两部作品出版。下面表格收集了代表作《理智与情感》，《爱玛》以及《劝导》前两章中常用代表词的出现频数，</p>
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
<td style="text-align: center;">147</td>
<td style="text-align: center;">186</td>
<td style="text-align: center;">184</td>
</tr>
<tr>
<td style="text-align: center;">an</td>
<td style="text-align: center;">25</td>
<td style="text-align: center;">26</td>
<td style="text-align: center;">40</td>
</tr>
<tr>
<td style="text-align: center;">this</td>
<td style="text-align: center;">32</td>
<td style="text-align: center;">39</td>
<td style="text-align: center;">30</td>
</tr>
<tr>
<td style="text-align: center;">that</td>
<td style="text-align: center;">94</td>
<td style="text-align: center;">105</td>
<td style="text-align: center;">59</td>
</tr>
</tbody>
</table>
</div>
<p>请问作品《理智与情感》，《爱玛》以及《劝导》之间在选择常用词比例是否存在差异？（<span class="tex-math">\alpha=0.05</span>）</p>
</div>

## 五、（15分）

<div class="exam-body" v-pre>
<p>为比较甲和乙两处矿石的含灰率（%），分别从甲、乙两处随机抽取矿石 6 块，甲处矿石含灰率数据是：17，14，18，13，19 和 15；而乙处矿石含灰率数据为：16，19，20，22，18 和 19. 假设两处矿石含灰率分别服从正态分布，且总体独立，均值和方差未知. 试根据以上数据判断：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（6 分）在显著水平 0.05 下，甲、乙两处矿石含灰率的方差是否相等？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（9 分）在显著水平 0.05 下，乙处矿石含灰率的平均量是否显著地高于甲处矿石含灰率的平均量？</p>
</dd>
</dl>
</div>

## 附录

<div class="exam-body" v-pre>
<p>分位数：<span class="tex-math">u_{0.025}=1.960</span>，<span class="tex-math">u_{0.05}=1.645</span>，<span class="tex-math">t_{0.025}(10)=2.228</span>，<span class="tex-math">t_{0.05}(10)=1.812</span>，<span class="tex-math">t_{0.025}(11)=2.201</span>，<span class="tex-math">t_{0.05}(11)=1.796</span>，<span class="tex-math">t_{0.025}(12)=2.178</span>，<span class="tex-math">t_{0.05}(12)=1.782</span>，<span class="tex-math">\chi^2_{0.05}(1)=3.841</span>，<span class="tex-math">\chi^2_{0.05}(2)=5.991</span>，<span class="tex-math">\chi^2_{0.05}(6)=12.591</span>，<span class="tex-math">F_{0.05}(5,5)=5.050</span>，<span class="tex-math">F_{0.025}(5,5)=7.146</span>，<span class="tex-math">F_{0.05}(6,6)=4.284</span>，<span class="tex-math">F_{0.025}(6,6)=5.820</span>.</p>
</div>
