---
title: "2010 年秋季学期概率论与数理统计期末试卷及参考解答"
---

# 2010 年秋季学期概率论与数理统计期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/probability-and-statistics/2010-fall-final) / [答案](/math/probability-and-statistics/2010-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/pdf/2010-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（94 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2010-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2010-fall-final/2010-fall-final.tex)

</div>

## 一、填空判断选择题（每题 3 分，答题请写在试卷上）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>掷 <span class="tex-math">3</span> 个骰子，恰好有两枚点数相同的概率为<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">5/12</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">X_1,\cdots,X_n</span> 为相互独立的 <span class="tex-math">N(0,\sigma^2)</span> 变量，其中 <span class="tex-math">\sigma^2</span> 未知。令 <span class="tex-math">\bar X=\frac1n\sum_{i=1}^n X_i</span>，<span class="tex-math">S^2=\frac1n\sum_{i=1}^n X_i^2</span>，则 <span class="tex-math">\bar X</span> 的分布为<span class="blank"></span>，<span class="tex-math">nS^2/\sigma^2</span> 的分布为<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">N(0,\sigma^2/n)</span>，<span class="tex-math">\chi^2_n</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设随机变量 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 相互独立，同分布于期望为 <span class="tex-math">\frac1\lambda</span> 的指数分布，则 <span class="tex-math">\min\{X,Y\}</span> 服从参数为<span class="blank"></span>的<span class="blank"></span>分布。</p>
<p><strong>【解答】</strong> <span class="tex-math">2\lambda\mathrm{e}^{-2\lambda z}I(z&gt;0)</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">Var(X)=4Var(Y)=1</span>，<span class="tex-math">Cov(X,Y)=0.25</span>，则 <span class="tex-math">X-Y</span> 与 <span class="tex-math">X+Y</span> 的相关系数 <span class="tex-math">\rho_{X-Y,X+Y}=</span><span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">3/\sqrt{21}</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">A,B</span> 为互斥事件，则 <span class="tex-math">A,B</span> 相互独立的充分必要条件为<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">P(A),P(B)</span> 至少一个为 <span class="tex-math">0</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>参数估计量优良性的准则有<span class="blank"></span>（写出至少两个）。</p>
<p><strong>【解答】</strong> 无偏性，相合性，均方误差准则，渐近正态性</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>假设 <span class="tex-math">X,Y</span> 分别服从标准正态分布，则 <span class="tex-math">X+Y</span> 的分布仍为正态分布。该说法<span class="blank"></span>。</p>
<p>(A) 正确(B) 错误</p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>总体参数的置信水平为 <span class="tex-math">95\%</span> 的置信区间是指<span class="blank"></span></p>
<p>(A) 总体参数落在一个特定的样本所构造的区间内的概率为 <span class="tex-math">95\%</span></p>
<p>(B) 总体参数落在一个特定的样本所构造的区间内的概率为 <span class="tex-math">5\%</span></p>
<p>(C) 在用同样方法构造的总体参数的多个区间中，包含总体参数的区间比例为 <span class="tex-math">95\%</span></p>
<p>(D) 在用同样方法构造的总体参数的多个区间中，包含总体参数的区间比例为 <span class="tex-math">5\%</span></p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>设 <span class="tex-math">X_1,\cdots,X_n</span> 为来自于正态总体 <span class="tex-math">N(\mu,1)</span> 的简单随机样本，若要求参数 <span class="tex-math">\mu</span> 的置信系数为 <span class="tex-math">0.95</span> 的置信区间长度不超过 <span class="tex-math">1</span>，则至少需要抽取的样本量 <span class="tex-math">n</span> 为<span class="blank"></span>。</p>
<p>(A) 14(B) 16(C) 18(D) 20</p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>进行 <span class="tex-math">1000</span> 次独立重复实验，每次实验中事件 <span class="tex-math">A</span> 要么发生，要么不发生，且发生的概率为 <span class="tex-math">0.25</span>，则可以近似于 <span class="tex-math">95\%</span> 的概率认为事件 <span class="tex-math">A</span> 发生的频率与概率相差不超过<span class="blank"></span>。</p>
<p>(A) <span class="tex-math">2.12\%</span>(B) <span class="tex-math">2.68\%</span>(C) <span class="tex-math">1.08\%</span>(D) <span class="tex-math">3.24\%</span></p>
<p><strong>【解答】</strong> B</p>
</dd>
</dl>
<dl class="exam-list">
<dt><span>二、</span></dt>
<dd>
<p>（15 分）假定某种病菌在群体中的带菌率为 <span class="tex-math">1\%</span>。在检测时，带菌者和不带菌者被检测出阳性的概率分别为 <span class="tex-math">0.98</span> 和 <span class="tex-math">0.02</span>。</p>
<p>(1) 现有某人被测出呈阳性反应，则他是带菌者的概率是多少？</p>
<p>(2) 为了进一步确认，这个人决定再独立的做一次测试，检测结果依然是阳性，问在两次检测结果都呈阳性反应的情况下，他确实为带菌者的概率是多少？</p>
<p><strong>【解答】</strong> (1) <span class="tex-math">\dfrac{0.98\times1\%}{0.98\times1\%+0.02\times99\%}=\dfrac{49}{148}=0.3311</span></p>
<p>(2) <span class="tex-math">\dfrac{0.98^2\times1\%}{0.98^2\times1\%+0.02^2\times99\%}=0.9604</span></p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（15 分）设随机变量 <span class="tex-math">(X,Y)</span> 服从 <span class="tex-math">A=\{(x,y):|x+y|\leq1,\ |x-y|\leq1\}</span> 内的均匀分布，则</p>
<p>(1) 试求出 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 的边际分布；</p>
<p>(2) <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 是否相互独立？不相关？</p>
<p>(3) 求在 <span class="tex-math">X=x</span> <span class="tex-math">(0&lt;x&lt;1)</span> 时 <span class="tex-math">Y</span> 的条件密度。</p>
<p><strong>【解答】</strong> (1) 由对称性，<span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 有相同的边际密度，<span class="tex-math">f(x)=\begin{cases}x+1, &amp; -1\leq x&lt;0,\\ 1-x, &amp; 0\leq x\leq1.\end{cases}</span></p>
<p>(2) 显然 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 不独立，不相关。</p>
<p>(3) 易得 <span class="tex-math">f(y|x)=\dfrac{1}{2(1-x)}I(x-1\leq Y\leq1-x)</span>，其中 <span class="tex-math">0&lt;x&lt;1</span>。</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（15 分）设总体 <span class="tex-math">X</span> 的分布律为</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">X</span></th>
<th style="text-align: center;"><span class="tex-math">1</span></th>
<th style="text-align: center;"><span class="tex-math">2</span></th>
<th style="text-align: center;"><span class="tex-math">3</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">P</span></td>
<td style="text-align: center;"><span class="tex-math">p</span></td>
<td style="text-align: center;"><span class="tex-math">2p</span></td>
<td style="text-align: center;"><span class="tex-math">1-3p</span></td>
</tr>
</tbody>
</table>
</div>
<p>现从此总体中抽出一样本量为 <span class="tex-math">n</span> 的样本，发现其中 <span class="tex-math">1</span> 出现了 <span class="tex-math">n_1</span> 次，<span class="tex-math">2</span> 出现了 <span class="tex-math">n_2</span> 次，<span class="tex-math">3</span> 出现了 <span class="tex-math">n_3</span> 次。试</p>
<p>(1) 求 <span class="tex-math">p</span> 的极大似然估计量 <span class="tex-math">\hat p</span> 和矩估计量 <span class="tex-math">\tilde p</span>。</p>
<p>(2) 证明所得的估计量均为无偏估计，并说明两个估计量何者最优。</p>
<p><strong>【解答】</strong> (1) <span class="tex-math">\hat p=\dfrac{n_1+n_2}{3n}</span>；<span class="tex-math">\tilde p=\dfrac{3-\bar X}{4}</span>，其中 <span class="tex-math">\bar X=\dfrac{n_1+2*n_2+3*n_3}{n}</span>；</p>
<p>(2) 由于 <span class="tex-math">En_1=np</span>，<span class="tex-math">En_2=2np</span>，<span class="tex-math">En_3=n(1-3p)</span>，故知 <span class="tex-math">\hat p</span> 和 <span class="tex-math">\tilde p</span> 均为无偏估计，容易得到 <span class="tex-math">var(\hat p)=\dfrac{p(1-3p)}{3n}</span>，而 <span class="tex-math">var(\tilde p)=\dfrac{3p-8p^2}{8n}</span>，于是由 <span class="tex-math">var(\hat p)&lt;var(\tilde p)</span> 知似然估计 <span class="tex-math">\hat p</span> 更有效。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（15 分）某针灸减肥机构宣称疗程结束后可以使参加者平均减少体重 5 kg 以上，为检验该广告是否可信，调查人员随机调查跟踪了 <span class="tex-math">10</span> 名参加者，测得他们参加前和参加后的体重（kg）为</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">参加前</th>
<th style="text-align: center;">65.39</th>
<th style="text-align: center;">62.89</th>
<th style="text-align: center;">63.50</th>
<th style="text-align: center;">60.83</th>
<th style="text-align: center;">63.07</th>
<th style="text-align: center;">62.88</th>
<th style="text-align: center;">57.80</th>
<th style="text-align: center;">63.07</th>
<th style="text-align: center;">66.05</th>
<th style="text-align: center;">70.78</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">参加后</td>
<td style="text-align: center;">61.72</td>
<td style="text-align: center;">59.43</td>
<td style="text-align: center;">59.64</td>
<td style="text-align: center;">57.30</td>
<td style="text-align: center;">58.50</td>
<td style="text-align: center;">60.84</td>
<td style="text-align: center;">51.89</td>
<td style="text-align: center;">60.02</td>
<td style="text-align: center;">63.67</td>
<td style="text-align: center;">65.67</td>
</tr>
</tbody>
</table>
</div>
<p>假设参加前和参加后的体重服从正态分布，试</p>
<p>(1) 在显著性水平 <span class="tex-math">0.05</span> 下检验该机构的宣传是否可信。</p>
<p>(2) 给出平均减少体重的 <span class="tex-math">95\%</span> 置信区间。</p>
<p><strong>【解答】</strong> 此为成对检验问题。记 <span class="tex-math">X</span> 表示参加前后的体重差，由题设知 <span class="tex-math">X\sim N(\mu,\sigma^2)</span>。从而从保护消费者角度来看，考虑假设 <span class="tex-math">H_0:\mu\leq5\leftrightarrow H_1:\mu&gt;5</span>，易知此假设的水平 <span class="tex-math">\alpha</span> 检验法则为 <span class="tex-math tex-display">\text{当 } \sqrt n\,\frac{\bar X-5}{S}&gt;t_\alpha(n-1) \text{ 时拒绝原假设，否则不足以拒绝原假设}</span></p>
<p>(1) 当 <span class="tex-math">\alpha=0.05</span> 时，计算得 <span class="tex-math">\bar X=3.758</span>，<span class="tex-math">S=1.184575</span>，<span class="tex-math">n=10</span>，故 <span class="tex-math">\sqrt n\,\frac{\bar X-5}{S}=-3.315577&lt;t_{0.05}(9)=1.833</span>，从而在 <span class="tex-math">0.05</span> 水平下不足以拒绝原假设，即该减肥机构的宣传不足以可信。</p>
<p>(2) 其 <span class="tex-math">95\%</span> 置信区间为 <span class="tex-math">\left[\bar X-\frac{S}{\sqrt n}t_{0.025}(9),\ \bar X+\frac{S}{\sqrt n}t_{0.025}(9)\right]</span>，带入数据得到 <span class="tex-math">[2.91,4.61]</span>。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（10 分）为研究女性和男性在美国选举中的偏好差异，1991 年美国普通社会调查随机调查了 <span class="tex-math">577</span> 名女性和 <span class="tex-math">403</span> 名男性，询问每人是倾向于“支持民主党”，“支持共和党”以及“中立”，得到的调查数据如下：</p>
<div class="center">
<table>
<tbody>
<tr>
<td style="text-align: center;"></td>
<td colspan="3" style="text-align: center;">所支持政党(Party)</td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;">性别(Gender)</td>
<td style="text-align: center;">民主党(0)</td>
<td style="text-align: center;">中立(1)</td>
<td style="text-align: center;">共和党(2)</td>
<td style="text-align: center;">总计</td>
</tr>
<tr>
<td style="text-align: center;">女性(1)</td>
<td style="text-align: center;">279</td>
<td style="text-align: center;">73</td>
<td style="text-align: center;">225</td>
<td style="text-align: center;">577</td>
</tr>
<tr>
<td style="text-align: center;">男性(0)</td>
<td style="text-align: center;">165</td>
<td style="text-align: center;">47</td>
<td style="text-align: center;">191</td>
<td style="text-align: center;">403</td>
</tr>
<tr>
<td style="text-align: center;">总数</td>
<td style="text-align: center;">444</td>
<td style="text-align: center;">120</td>
<td style="text-align: center;">416</td>
<td style="text-align: center;">980</td>
</tr>
</tbody>
</table>
</div>
<p>(1) 为了检验选民政治倾向是否与性别有关，试写出此问题的原假设。</p>
<p>(2) 在显著性水平 <span class="tex-math">0.05</span> 下，可否认为选民的政治倾向与性别无关？</p>
<p><strong>【解答】</strong> (1) 原假设可以表述为“<span class="tex-math">H_0</span>：选民政治倾向与性别无关”。</p>
<p>(2) 在显著性水平 <span class="tex-math">0.05</span> 下，对假设 <span class="tex-math">H_0</span>，根据拟合优度检验方法知 <span class="tex-math tex-display">\begin{align*}
\chi^2 ={}&amp; (279-444*577/980)^2/(444*577/980)+(73-120*577/980)^2/(120*577/980)\\
&amp;+(225-577*416/980)^2/(577*416/980)+(165-403*444/980)^2/(403*444/980)\\
&amp;+(47-120*403/980)^2/(120*403/980)+(191-403*416/980)^2/(403*416/980)\\
={}&amp;7.009544
\end{align*}</span> 自由度为 <span class="tex-math">2</span>，从而有 <span class="tex-math">\chi^2=7.009544&gt;5.99</span>，因而拒绝原假设，即拒绝“选民的政治倾向与性别无关”这一假设。</p>
</dd>
</dl>
<p><strong>附录</strong>分位数：<span class="tex-math">u_{0.025}=1.960</span>，<span class="tex-math">u_{0.05}=1.645</span>，<span class="tex-math">t_{0.025}(10)=2.228</span>，<span class="tex-math">t_{0.025}(9)=2.262</span>，<span class="tex-math">t_{0.05}(10)=1.812</span>，<span class="tex-math">t_{0.05}(9)=1.833</span>，<span class="tex-math">\chi^2_{0.05}(1)=3.841</span>，<span class="tex-math">\chi^2_{0.05}(2)=5.991</span>。</p>
</div>
