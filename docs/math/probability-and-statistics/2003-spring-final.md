---
title: "2003 年春季学期概率论与数理统计期末试卷"
---

# 2003 年春季学期概率论与数理统计期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/pdf/2003-spring-final.pdf) · [⬇️ 下载 PDF（62 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2003-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2003-spring-final/2003-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>考虑如图所示的电路图：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/probability-and-statistics/2003-spring-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>其中开关 A、B、C、D、E 是独立工作的，每个开关以概率 <span class="tex-math">p</span> 开着，以概率 <span class="tex-math">q=1-p</span> 关着，求一个输入的信号在输出处被接收到的概率；如果一个信号被接收到，那么开关 E 是开着的条件概率是多少？</p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>设 <span class="tex-math">(X,Y)</span> 的联合密度函数为： <span class="tex-math tex-display">f(x,y)=\begin{cases} c, &amp; |y|&lt;x,\ 0&lt;x&lt;1;\\ 0, &amp; \text{others}\end{cases}</span> 求 (1) 常数 C 的值；(2) 条件密度函数 <span class="tex-math">f_{X|Y}(x|y)</span> 及 <span class="tex-math">f_{Y|X}(y|x)</span>；(3) 讨论 X 与 Y 的独立性和相关性。</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>在一家保险公司里有 10000 个人参加保险，每人每年付 12 元保险费，在一年内一个人死亡的概率为 0.006，死亡时其家属可向保险公司领取 1000 元的保险金，问：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>保险公司亏本的概率多大？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>保险公司一年的利润不少于 40000 元、60000 元的概率各多大？</p>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>设 <span class="tex-math">(X_1,X_2,\cdots,X_n)</span> 是从总体 X 中抽取的一个简单随机样本，已知 X 的概率密度函数为： <span class="tex-math tex-display">f(x)=\begin{cases} \mathrm{e}^{-(x-\theta)}, &amp; x&gt;\theta;\\ 0, &amp; \text{others}\end{cases}</span> 其中 <span class="tex-math">\theta</span> 是未知参数，<span class="tex-math">-\infty&lt;\theta&lt;\infty</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>试求 <span class="tex-math">\theta</span> 的极大似然估计 <span class="tex-math">\hat{\theta}</span> 和矩估计 <span class="tex-math">\tilde{\theta}</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求常数 <span class="tex-math">c_1</span> 和 <span class="tex-math">c_2</span>，使得 <span class="tex-math">c_1\hat{\theta}-c_2</span> 为 <span class="tex-math">\theta</span> 的无偏估计；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求常数 <span class="tex-math">c_3</span> 和 <span class="tex-math">c_4</span>，使得 <span class="tex-math">c_3\tilde{\theta}-c_4</span> 为 <span class="tex-math">\theta</span> 的无偏估计；</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>在均方误差意义下比较这两个无偏估计哪个更优。（注：上述常数可与 <span class="tex-math">n</span> 有关）</p>
</dd>
</dl>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>据信有一种疾病会导致病人的白细胞数目较常人少，假设正常人白细胞数服从均值为 7250（单位：个/立方毫米，下同）的正态分布，现有 16 个病人，其白细胞的样本均值为 4767，样本标准差为 3204，根据这批数据能否认为这种疾病使白细胞数目减少？（显著性水平为 <span class="tex-math">\alpha=0.05</span>）</p>
<div class="center">
<p>自由度为 <span class="tex-math">n</span> 的 <span class="tex-math">t</span> 分布的 <span class="tex-math">p</span> 分位数表<br />
</p>
<table>
<thead>
<tr>
<th style="text-align: left;"><span class="tex-math">n</span> / <span class="tex-math">p</span></th>
<th style="text-align: left;">0.90</th>
<th style="text-align: left;">0.95</th>
<th style="text-align: left;">0.975</th>
<th style="text-align: left;">0.99</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">15</td>
<td style="text-align: left;">1.341</td>
<td style="text-align: left;">1.753</td>
<td style="text-align: left;">2.131</td>
<td style="text-align: left;">2.602</td>
</tr>
<tr>
<td style="text-align: left;">16</td>
<td style="text-align: left;">1.337</td>
<td style="text-align: left;">1.746</td>
<td style="text-align: left;">2.120</td>
<td style="text-align: left;">2.583</td>
</tr>
</tbody>
</table>
</div>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>在 <span class="tex-math">[0,1]</span> 区间上随机独立地投掷两点，设 X 与 Y 分别表示这两点的坐标，试求这两点间距离的概率密度函数、数学期望和方差。</p>
</dd>
</dl>
</div>
